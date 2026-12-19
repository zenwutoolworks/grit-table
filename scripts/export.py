#!/usr/bin/env python3
"""Generate or verify exports/grit-table.json and exports/grit-table.csv from data/."""
from __future__ import annotations

import argparse
import collections
import csv
import datetime
import io
import json
import math
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:
    raise SystemExit("Missing dependency: pyyaml. Run: pip install pyyaml jsonschema") from exc

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
EXPORTS_DIR = ROOT / "exports"
BASE_URL = "https://grit.zenwutoolworks.com/"
LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"

# Canonical slugs and display names matching https://grit.zenwutoolworks.com/.
SPECIAL_LINES = {
    "standards/jis-r6001.yaml": ("grit-jis", "JIS R6001"),
    "standards/fepa-p.yaml": ("grit-fepa-p", "FEPA-P"),
    "standards/cami.yaml": ("grit-cami", "CAMI / ANSI"),
    "standards/iso-8486-f.yaml": ("grit-iso-8486-f", "ISO 8486-2 / FEPA-F"),
    "standards/fepa-d.yaml": ("grit-fepa-d", "FEPA-D / ISO 6106"),
    "standards/fepa-b.yaml": ("grit-fepa-b", "FEPA-B"),
    "abrasives/sandpaper/fepa-p-wetdry.yaml": ("grit-sandpaper", "FEPA-P wet/dry sandpaper"),
    "abrasives/waterstone/shapton-glass.yaml": ("grit-shapton-glass", "Shapton Glass HR"),
    "abrasives/diamond/dmt.yaml": ("grit-dmt", "DMT diamond plates"),
    "abrasives/film/3m-lapping-film.yaml": ("grit-3m-film", "3M lapping film"),
    "abrasives/diamond/atoma.yaml": ("grit-atoma", "Atoma diamond plates"),
    "abrasives/oilstone/arkansas.yaml": ("grit-arkansas", "Arkansas oilstones"),
    "abrasives/waterstone/naniwa-chosera.yaml": ("grit-naniwa-chosera", "Naniwa Chosera"),
    "abrasives/waterstone/norton-waterstone.yaml": ("grit-norton", "Norton waterstones"),
    "abrasives/waterstone/shapton-pro.yaml": ("grit-shapton-pro", "Shapton Pro (Kuromaku)"),
    "abrasives/waterstone/naniwa-superstone.yaml": ("grit-naniwa-superstone", "Naniwa Super Stone"),
    "abrasives/waterstone/naniwa-snow-white.yaml": ("grit-naniwa-snow-white", "Naniwa Snow White"),
    "abrasives/waterstone/king.yaml": ("grit-king", "King (Matsunaga)"),
    "abrasives/waterstone/suehiro-gokumyo.yaml": ("grit-suehiro-gokumyo", "Suehiro Gokumyo"),
    "abrasives/oilstone/india.yaml": ("grit-india", "India oilstones"),
    "abrasives/oilstone/crystolon.yaml": ("grit-crystolon", "Crystolon oilstones"),
    "abrasives/oilstone/washita.yaml": ("grit-washita", "Washita oilstone"),
    "abrasives/compound/diamond-paste.yaml": ("grit-diamond-paste", "Diamond paste and spray"),
    "abrasives/compound/dia-paste.yaml": ("grit-dia-paste", "DMT and Lee Valley diamond paste"),
    "abrasives/compound/chromium-oxide.yaml": ("grit-chromium-oxide", "Chromium-oxide and honing compounds"),
    "abrasives/natural/japanese-awasedo.yaml": ("grit-awasedo", "Japanese natural stones"),
    "abrasives/diamond/zensharp.yaml": ("grit-zensharp", "ZenSharp diamond cards"),
    "abrasives/film/3m-trizact.yaml": ("grit-3m-trizact", "3M Trizact"),
    "abrasives/wheel/cbn-wheels.yaml": ("grit-cbn-wheels", "CBN grinding wheels"),
    "abrasives/natural/belgian-coticule.yaml": ("grit-belgian-coticule", "Belgian Coticule"),
}

FINE_TAIL_RE = re.compile(r"ds-?(75|80) (?:= )?([0-9.]+)")


YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def load_yaml(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return yaml.load(fh, Loader=YAML_LOADER)


def load_entries(path: Path) -> tuple[dict, list[dict]]:
    doc = load_yaml(path)
    meta = doc.get("meta") or {}
    ds = meta.get("default_source") or {}
    out = []
    for entry in doc.get("entries") or []:
        row = dict(entry)
        row["_tier"] = (entry.get("source") or {}).get("tier", ds.get("tier"))
        out.append(row)
    return meta, out


def display_name(meta: dict, stem: str) -> str:
    brand = (meta.get("brand") or "").strip()
    line = (meta.get("line") or "").strip()
    if brand and line:
        if line.lower().startswith(brand.lower()):
            return line
        b0 = brand.split()[0].lower()
        lparts = line.split(None, 1)
        if lparts and lparts[0].lower() == b0 and len(lparts) == 2:
            return f"{brand} {lparts[1]}"
        return f"{brand} {line}"
    return (brand or line) or stem.replace("-", " ").title()


def build_dataset(root: Path = ROOT, generated_at: str | None = None) -> dict:
    data_dir = root / "data"
    standards: dict[str, dict] = {}
    for path in sorted((data_dir / "standards").glob("*.yaml")):
        _, entries = load_entries(path)
        for entry in entries:
            standards[entry["id"]] = entry

    def resolve_size(entry: dict) -> dict:
        if entry.get("size"):
            return entry["size"]
        conforms = entry.get("conforms_to")
        if conforms and conforms.get("basis") in ("graded-to", "maker-claimed"):
            return standards[conforms["ref"]]["size"]
        raise ValueError(f"Unresolved size for entry {entry['id']}")

    _, ref_entries = load_entries(data_dir / "standards" / "atlas-reference.yaml")
    ref_pts = sorted(
        (entry["size"]["central"]["um"], float(re.sub(r"[^0-9]", "", entry["label"])))
        for entry in ref_entries
    )

    def ref_grit(um: float) -> int:
        lg = math.log10
        if um <= ref_pts[0][0]:
            a, b = ref_pts[0], ref_pts[1]
        elif um >= ref_pts[-1][0]:
            a, b = ref_pts[-2], ref_pts[-1]
        else:
            a, b = ref_pts[0], ref_pts[1]
            for i in range(len(ref_pts) - 1):
                if ref_pts[i][0] <= um <= ref_pts[i + 1][0]:
                    a, b = ref_pts[i], ref_pts[i + 1]
                    break
        (u1, g1), (u2, g2) = a, b
        g = 10 ** (lg(g1) + (lg(g2) - lg(g1)) / (lg(u2) - lg(u1)) * (lg(um) - lg(u1)))
        return int(round(g / 10) * 10) if g < 1000 else int(round(g / 50) * 50)

    def bounds(entry: dict, size: dict):
        sp = size["spread"]
        if sp["kind"] == "range":
            return sp["min"], sp["max"], None
        if sp["kind"] == "percentile":
            ref = (entry.get("conforms_to") or {}).get("ref", entry["id"])
            tail = 95 if ref.startswith("fepa-p") else 94
            low = sp.get("d94")
            if low is None:
                note = standards[ref]["notes"]
                point = FINE_TAIL_RE.search(note)
                if not point:
                    raise ValueError(f"Missing fine percentile for {ref}")
                tail, low = int(point[1]), float(point[2])
            return low, sp["d3"], tail
        return None

    def export_line(path: Path, slug: str | None, name: str, category: str) -> dict:
        meta, grades = load_entries(path)
        rows = []
        for entry in grades:
            size = resolve_size(entry)
            spread = dict(size["spread"])
            limits = bounds(entry, size)
            if limits:
                low, high, tail = limits
                spread.update(low_um=low, high_um=high)
                if tail:
                    spread.pop("d94", None)
                    spread[f"d{tail}"] = low
                    spread["percentiles"] = f"ds3 / ds{tail}"
            row = dict(entry)
            row["tier"] = row.pop("_tier")
            row["source"] = entry.get("source") or meta["default_source"]
            row["size"] = dict(size, spread=spread)
            row["approx_ref_grit"] = ref_grit(size["central"]["um"])
            rows.append(row)
        return {
            "slug": slug,
            "name": name,
            "category": category,
            "meta": meta,
            "entries": rows,
        }

    lines = []
    yaml_files = sorted(data_dir.rglob("*.yaml"), key=lambda p: p.relative_to(root).as_posix())
    for path in yaml_files:
        if path.stem == "atlas-reference":
            continue
        rel = path.relative_to(data_dir).as_posix()
        meta, grades = load_entries(path)
        category = "standard" if rel.startswith("standards/") else meta["type"]
        if not grades:
            slug = None
            name = display_name(meta, path.stem)
        elif rel in SPECIAL_LINES:
            slug, name = SPECIAL_LINES[rel]
        else:
            slug = "grit-" + path.stem
            name = display_name(meta, path.stem)
        lines.append(export_line(path, slug, name, category))

    reference_scale = export_line(
        data_dir / "standards" / "atlas-reference.yaml",
        "grit-reference",
        "Reference scale (extended JIS)",
        "reference",
    )
    tier_counts = dict(collections.Counter(entry["tier"] for line in lines for entry in line["entries"]))
    ts = generated_at or datetime.datetime.now(datetime.timezone.utc).isoformat()
    return {
        "schema_version": 1,
        "generated_at": ts,
        "license": "CC BY 4.0",
        "license_url": LICENSE_URL,
        "publisher": "Zen-Wu Toolworks",
        "source_url": BASE_URL,
        "unit": "\u00b5m",
        "tier_counts": tier_counts,
        "lines": lines,
        "reference_scale": reference_scale,
    }


def flat_rows(dataset: dict):
    for line in [*dataset["lines"], dataset["reference_scale"]]:
        meta = line["meta"]
        for entry in line["entries"]:
            size = entry["size"]
            source = entry["source"]
            spread = size["spread"]
            yield {
                "category": line["category"],
                "slug": line["slug"],
                "brand": meta.get("brand"),
                "line": line["name"],
                "grade_id": entry["id"],
                "label": entry["label"],
                "entry_brand": entry.get("brand"),
                "model": entry.get("model"),
                "bond": entry.get("bond", meta.get("bond")),
                "central_um": size["central"]["um"],
                "central_stat": size["central"]["stat"],
                "spread_kind": spread["kind"],
                "spread_low_um": spread.get("low_um"),
                "spread_high_um": spread.get("high_um"),
                "percentiles": spread.get("percentiles"),
                "approx_ref_grit": entry["approx_ref_grit"],
                "tier": entry["tier"],
                "source_ref": source["ref"],
                "source_url": source.get("url"),
            }


def render_json(dataset: dict) -> str:
    return json.dumps(dataset, ensure_ascii=False, indent=2) + "\n"


def render_csv(dataset: dict) -> bytes:
    buf = io.StringIO()
    rows = iter(flat_rows(dataset))
    first = next(rows)
    writer = csv.DictWriter(buf, fieldnames=list(first))
    writer.writeheader()
    writer.writerow(first)
    writer.writerows(rows)
    return buf.getvalue().encode("utf-8")


def without_generated_at(dataset: dict) -> dict:
    return {k: v for k, v in dataset.items() if k != "generated_at"}


def write_exports(root: Path = ROOT, generated_at: str | None = None) -> tuple[Path, Path, dict]:
    exports_dir = root / "exports"
    exports_dir.mkdir(parents=True, exist_ok=True)
    json_path = exports_dir / "grit-table.json"
    csv_path = exports_dir / "grit-table.csv"

    dataset = build_dataset(root, generated_at=generated_at)
    # Preserve existing generated_at if the exported content is unchanged.
    if generated_at is None and json_path.exists():
        try:
            existing = json.loads(json_path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            existing = None
        if (
            isinstance(existing, dict)
            and isinstance(existing.get("generated_at"), str)
            and without_generated_at(existing) == without_generated_at(dataset)
        ):
            dataset["generated_at"] = existing["generated_at"]

    json_path.write_text(render_json(dataset), encoding="utf-8")
    csv_path.write_bytes(render_csv(dataset))
    return json_path, csv_path, dataset


def check_exports(root: Path = ROOT) -> int:
    json_path = root / "exports" / "grit-table.json"
    csv_path = root / "exports" / "grit-table.csv"
    if not json_path.exists() or not csv_path.exists():
        print("ERROR: exports/grit-table.json or exports/grit-table.csv is missing. Run: python3 scripts/export.py", file=sys.stderr)
        return 1

    raw_json_text = json_path.read_text(encoding="utf-8")
    try:
        actual_json = json.loads(raw_json_text)
    except ValueError as exc:
        print(f"ERROR: exports/grit-table.json is not valid JSON: {exc}", file=sys.stderr)
        return 1

    generated_at = actual_json.get("generated_at")
    if not isinstance(generated_at, str) or not generated_at:
        print("ERROR: exports/grit-table.json is missing generated_at.", file=sys.stderr)
        return 1
    try:
        datetime.datetime.fromisoformat(generated_at.replace("Z", "+00:00"))
    except ValueError as exc:
        print(f"ERROR: invalid generated_at timestamp {generated_at!r}: {exc}", file=sys.stderr)
        return 1

    expected_json = build_dataset(root, generated_at=generated_at)
    if without_generated_at(actual_json) != without_generated_at(expected_json):
        print("ERROR: exports/grit-table.json is out of date with data/. Run: python3 scripts/export.py", file=sys.stderr)
        return 1
    if raw_json_text != render_json(expected_json):
        print("ERROR: exports/grit-table.json formatting differs from canonical output. Run: python3 scripts/export.py", file=sys.stderr)
        return 1

    actual_csv = csv_path.read_bytes()
    expected_csv = render_csv(expected_json)
    if actual_csv != expected_csv:
        print("ERROR: exports/grit-table.csv is out of date with data/. Run: python3 scripts/export.py", file=sys.stderr)
        return 1

    if re.search(rb"(?<!\r)\n|\r(?!\n)", actual_csv):
        print("ERROR: exports/grit-table.csv must use RFC 4180 CRLF line endings.", file=sys.stderr)
        return 1

    with csv_path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, strict=True))
    n_lines = len(expected_json["lines"])
    n_grades = sum(len(line["entries"]) for line in expected_json["lines"])
    n_ref = len(expected_json["reference_scale"]["entries"])
    if len(rows) != n_grades + n_ref or len({r["grade_id"] for r in rows}) != len(rows):
        print("ERROR: exports/grit-table.csv row count or grade_id uniqueness check failed.", file=sys.stderr)
        return 1

    print(
        f"OK: exports/grit-table.json and exports/grit-table.csv are up to date "
        f"({n_lines} lines, {n_grades} grades + {n_ref} reference = {len(rows)} CSV rows)."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Export or check Grit Table JSON and CSV artifacts.")
    parser.add_argument("--check", action="store_true", help="Verify committed exports match data/ without writing.")
    parser.add_argument("--generated-at", help="Override generated_at ISO-8601 UTC timestamp when writing.")
    args = parser.parse_args()
    if args.check:
        return check_exports()
    json_path, csv_path, dataset = write_exports(generated_at=args.generated_at)
    n_lines = len(dataset["lines"])
    n_grades = sum(len(line["entries"]) for line in dataset["lines"])
    n_ref = len(dataset["reference_scale"]["entries"])
    print(
        f"Wrote {json_path.relative_to(ROOT)} and {csv_path.relative_to(ROOT)} "
        f"({n_lines} lines, {n_grades} grades + {n_ref} reference = {n_grades + n_ref} CSV rows)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

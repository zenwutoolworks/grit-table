#!/usr/bin/env python3
"""Validate all Grit Table YAML data files against schema and domain invariants."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:
    raise SystemExit("Missing dependency: pyyaml. Run: pip install pyyaml jsonschema") from exc

try:
    import jsonschema
except ImportError as exc:
    raise SystemExit("Missing dependency: jsonschema. Run: pip install pyyaml jsonschema") from exc

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
SCHEMA_PATH = ROOT / "schema" / "abrasive.schema.json"

VALID_TYPES = {
    "waterstone",
    "diamond",
    "film",
    "compound",
    "oilstone",
    "sandpaper",
    "wheel",
    "ceramic",
    "natural",
}
VALID_TIERS = {
    "A-standard",
    "B-manufacturer",
    "C-estimated",
    "none-published",
    "seed-schwarz",
}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FINE_TAIL_RE = re.compile(r"ds-?(75|80) (?:= )?([0-9.]+)")
DISALLOWED_DASHES = ("\u2014", "\u2013")


YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def load_yaml(path: Path) -> object:
    with path.open(encoding="utf-8") as fh:
        return yaml.load(fh, Loader=YAML_LOADER)


def validate_repo(root: Path = ROOT) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    data_dir = root / "data"
    schema_path = root / "schema" / "abrasive.schema.json"

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator_cls = getattr(jsonschema, "Draft202012Validator", jsonschema.Draft7Validator)
    validator = validator_cls(schema)

    yaml_files = sorted(data_dir.rglob("*.yaml"), key=lambda p: p.relative_to(root).as_posix())
    if not yaml_files:
        return ["No YAML files found under data/"], {}

    # Pass 1: load standard entries by id for conforms_to resolution.
    standards: dict[str, dict] = {}
    for path in sorted((data_dir / "standards").glob("*.yaml")):
        doc = load_yaml(path)
        if not isinstance(doc, dict):
            continue
        for entry in doc.get("entries") or []:
            if isinstance(entry, dict) and isinstance(entry.get("id"), str):
                standards[entry["id"]] = entry

    # Pass 2: validate every YAML file and every entry.
    seen_ids: dict[str, str] = {}
    ref_entries = 0
    line_entries = 0

    for path in yaml_files:
        rel = path.relative_to(root).as_posix()
        raw_text = path.read_text(encoding="utf-8")
        for dash in DISALLOWED_DASHES:
            if dash in raw_text:
                errors.append(f"{rel}: contains disallowed dash U+{ord(dash):04X}")

        doc = load_yaml(path)
        if not isinstance(doc, dict):
            errors.append(f"{rel}: top-level YAML must be a mapping")
            continue

        meta = doc.get("meta")
        entries = doc.get("entries")
        if not isinstance(meta, dict):
            errors.append(f"{rel}: missing or invalid meta mapping")
            continue
        if not isinstance(entries, list):
            errors.append(f"{rel}: missing or invalid entries list")
            continue

        if meta.get("type") not in VALID_TYPES:
            errors.append(f"{rel}: invalid meta.type={meta.get('type')!r}")

        default_source = meta.get("default_source")
        if not isinstance(default_source, dict):
            errors.append(f"{rel}: missing or invalid meta.default_source")
            default_source = {}
        else:
            if default_source.get("tier") not in VALID_TIERS:
                errors.append(f"{rel}: invalid meta.default_source.tier={default_source.get('tier')!r}")
            if not isinstance(default_source.get("ref"), str) or not default_source["ref"].strip():
                errors.append(f"{rel}: missing meta.default_source.ref")
            if default_source.get("verified") is not None and not DATE_RE.match(str(default_source["verified"])):
                errors.append(f"{rel}: invalid meta.default_source.verified={default_source['verified']!r}")

        is_ref_scale = path.stem == "atlas-reference"
        for idx, entry in enumerate(entries):
            if not isinstance(entry, dict):
                errors.append(f"{rel}[{idx}]: entry must be a mapping")
                continue

            eid = entry.get("id")
            if not isinstance(eid, str) or not eid:
                errors.append(f"{rel}[{idx}]: missing string id")
                continue

            if eid in seen_ids:
                errors.append(f"{rel} [{eid}]: duplicate id (already defined in {seen_ids[eid]})")
            else:
                seen_ids[eid] = rel

            for err in sorted(validator.iter_errors(entry), key=lambda e: list(e.path)):
                loc = ".".join(str(p) for p in err.path)
                suffix = f" at {loc}" if loc else ""
                errors.append(f"{rel} [{eid}]: schema error{suffix}: {err.message}")

            if not isinstance(entry.get("label"), str) or not entry["label"].strip():
                errors.append(f"{rel} [{eid}]: missing non-empty label")

            source = entry.get("source") or default_source
            if not isinstance(source, dict):
                errors.append(f"{rel} [{eid}]: missing source")
            else:
                if source.get("tier") not in VALID_TIERS:
                    errors.append(f"{rel} [{eid}]: invalid resolved source.tier={source.get('tier')!r}")
                if not isinstance(source.get("ref"), str) or not source["ref"].strip():
                    errors.append(f"{rel} [{eid}]: missing resolved source.ref")
                if source.get("verified") is not None and not DATE_RE.match(str(source["verified"])):
                    errors.append(f"{rel} [{eid}]: invalid source.verified={source['verified']!r}")

            conforms = entry.get("conforms_to")
            if conforms is not None:
                ref_id = conforms.get("ref")
                if ref_id not in standards:
                    errors.append(f"{rel} [{eid}]: conforms_to.ref={ref_id!r} not found in data/standards/")

            size = entry.get("size")
            if size is None and isinstance(conforms, dict) and conforms.get("basis") in ("graded-to", "maker-claimed"):
                std_entry = standards.get(conforms.get("ref", ""))
                if std_entry:
                    size = std_entry.get("size")

            if not isinstance(size, dict):
                errors.append(f"{rel} [{eid}]: entry has no size and cannot inherit one via conforms_to")
                continue

            central = size.get("central")
            if not isinstance(central, dict) or not isinstance(central.get("um"), (int, float)) or central["um"] <= 0:
                errors.append(f"{rel} [{eid}]: size.central.um must be a positive number")
                continue

            um = float(central["um"])
            spread = size.get("spread")
            if not isinstance(spread, dict):
                errors.append(f"{rel} [{eid}]: missing size.spread")
                continue

            kind = spread.get("kind")
            if kind == "range":
                low = spread.get("min")
                high = spread.get("max")
                if low is None or high is None:
                    errors.append(f"{rel} [{eid}]: range spread requires min and max")
                elif not (0 < float(low) <= um <= float(high)):
                    errors.append(f"{rel} [{eid}]: range spread invariant violated (min={low}, um={um}, max={high})")
            elif kind == "percentile":
                d3 = spread.get("d3")
                d50 = spread.get("d50")
                d94 = spread.get("d94")
                if d3 is None or d50 is None:
                    errors.append(f"{rel} [{eid}]: percentile spread requires d3 and d50")
                else:
                    low = d94
                    if low is None:
                        ref_id = (conforms or {}).get("ref", eid)
                        std_note = (standards.get(ref_id) or {}).get("notes", "")
                        match = FINE_TAIL_RE.search(std_note)
                        if not match:
                            errors.append(f"{rel} [{eid}]: percentile spread missing d94 and ds75/ds80 note")
                        else:
                            low = float(match.group(2))
                    if abs(float(d50) - um) > 1e-9:
                        errors.append(f"{rel} [{eid}]: size.central.um ({um}) != spread.d50 ({d50})")
                    if low is not None and not (0 < float(low) <= float(d50) <= float(d3)):
                        errors.append(
                            f"{rel} [{eid}]: percentile spread invariant violated (low={low}, d50={d50}, d3={d3})"
                        )
            elif kind == "geometric-sd":
                gsd = spread.get("gsd")
                if gsd is None or float(gsd) <= 1:
                    errors.append(f"{rel} [{eid}]: geometric-sd requires gsd > 1")
            elif kind == "none":
                if set(spread.keys()) != {"kind"}:
                    errors.append(f"{rel} [{eid}]: spread kind=none must not carry extra keys")
            else:
                errors.append(f"{rel} [{eid}]: unknown spread.kind={kind!r}")

            if is_ref_scale:
                ref_entries += 1
            else:
                line_entries += 1

    # Pass 3: check documentation and schema files for disallowed dashes.
    for doc_rel in ("README.md", "CONTRIBUTING.md", "REFERENCES.md", "schema/abrasive.schema.json"):
        doc_path = root / doc_rel
        if doc_path.exists():
            text = doc_path.read_text(encoding="utf-8")
            for dash in DISALLOWED_DASHES:
                if dash in text:
                    errors.append(f"{doc_rel}: contains disallowed dash U+{ord(dash):04X}")

    stats = {
        "files": len(yaml_files),
        "total_entries": len(seen_ids),
        "line_entries": line_entries,
        "reference_entries": ref_entries,
    }
    return errors, stats


def main() -> int:
    errors, stats = validate_repo()
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print(
        f"OK: {stats['files']} YAML files, {stats['total_entries']} entries validated "
        f"({stats['line_entries']} abrasive/standard + {stats['reference_entries']} reference), 0 errors."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

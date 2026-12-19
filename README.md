# Grit Table

A micron-spined abrasive dataset maintained by [Zen-Wu Toolworks](https://zenwutoolworks.com) and published live at [grit.zenwutoolworks.com](https://grit.zenwutoolworks.com).

Every grit number is a label inside a specific grading system. At the fine end those systems disagree sharply: FEPA P400 has a median diameter of 35 µm, JIS #400 is 30 µm, CAMI 400 is 23.6 µm, and ISO 8486-2 F400 is 17.3 µm. This dataset treats particle diameter in microns (µm) as the single physical join key and records both the source confidence and the particle-size distribution where published.

## What is in this repository

- `data/standards/`: 6 published grading standards (JIS R6001, FEPA-P, CAMI / ANSI, ISO 8486-2 / FEPA-F, FEPA-D / ISO 6106, FEPA-B) plus `atlas-reference.yaml`, a 21-rung extended JIS reading scale.
- `data/abrasives/`: 98 product-line YAML files across 9 categories (waterstones, diamond plates, sandpaper, lapping film, stropping compounds, oilstones, natural stones, grinding wheels, ceramic stones). 4 lines (Nubatama Bamboo / Ume, Suehiro Debado, Suehiro Ouka, Suehiro Rika) carry empty `entries` lists where no citable particle size is published.
- `schema/abrasive.schema.json`: JSON Schema contract for individual entries.
- `exports/grit-table.json` and `exports/grit-table.csv`: machine-readable exports built from the YAML sources (104 lines, 100 populated with 587 grades, plus 21 reference-scale rungs; 608 rows in CSV). These match the downloads served at `https://grit.zenwutoolworks.com/data/grit-table.json` and `https://grit.zenwutoolworks.com/data/grit-table.csv`.
- `REFERENCES.md`: primary standards, metrology literature, and peer-reviewed studies cited in the dataset.
- `scripts/validate.py` and `scripts/export.py`: standalone validation and export scripts with no external site dependencies.

## Data model and confidence tiers

Each entry separates two kinds of uncertainty:

1. **Source confidence (`source.tier`)**
   - `A-standard` (132 grades): defined by a published grading standard or an independent peer-reviewed measurement.
   - `B-manufacturer` (242 grades): particle size stated directly by the maker. Publishing a value in microns does not raise the tier to `A-standard`.
   - `C-estimated` (172 grades): estimate from a secondary source or documented comparison, with reasoning in `notes`.
   - `none-published` (41 grades): inferred placement where the maker publishes no grit or particle size.
2. **Particle-size spread (`size.spread`)**
   - Standards and range-graded media carry either percentile tails (`ds3` / `ds50` / `ds94`, `ds95`, `ds80`, or `ds75`) or sieve bands (`min` / `max`).
   - `kind: none` means no distribution is published, not that all grains share one diameter.
3. **Standard conformance (`conforms_to`)**
   - Set only when a product is genuinely graded to a standard (for example FEPA-P wet/dry paper inheriting its standard distribution), not when a product merely borrows a familiar grit number.

Zen-Wu Toolworks makes the ZenSharp diamond cards listed in `data/abrasives/diamond/zensharp.yaml`. Their entries use the same source rules and confidence tiers as every other maker.

## Using the data

In `exports/grit-table.csv`, filter out `category == "reference"` when computing product and standard totals (587 grades across 100 populated lines; 608 rows including the 21-rung extended JIS reference scale).

```python
import csv

with open("exports/grit-table.csv", newline="", encoding="utf-8") as fh:
    rows = [r for r in csv.DictReader(fh) if r["category"] != "reference"]

print(len(rows), "grades loaded")
```

To validate the YAML sources and check the exported files locally:

```bash
pip install pyyaml jsonschema
python3 scripts/validate.py
python3 scripts/export.py --check
```

After editing any file under `data/`, regenerate the exports before committing:

```bash
python3 scripts/export.py
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for sourcing standards and pull-request checks, or email [info@zenwutoolworks.com](mailto:info@zenwutoolworks.com) with manufacturer datasheets or corrections.

## License and attribution

This repository uses a dual license (see [LICENSE](LICENSE)):

- Dataset and documentation (`data/`, `schema/`, `exports/`, `README.md`, `REFERENCES.md`, `CONTRIBUTING.md`): Creative Commons Attribution 4.0 International ([LICENSE-DATA](LICENSE-DATA)).
- Scripts and workflows (`scripts/`, `.github/workflows/`): MIT License ([LICENSE-CODE](LICENSE-CODE)).

When reusing the data, credit Zen-Wu Toolworks and link to [grit.zenwutoolworks.com](https://grit.zenwutoolworks.com).

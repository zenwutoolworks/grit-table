# Contributing to Grit Table

Thank you for helping improve the dataset behind [grit.zenwutoolworks.com](https://grit.zenwutoolworks.com). Corrections, manufacturer technical sheets, and newly sourced product lines are welcome by pull request or by email to [info@zenwutoolworks.com](mailto:info@zenwutoolworks.com).

## Data principles

1. **Microns are the only physical spine.** Never link two products by grit number or guess a micron value from another brand's chart.
2. **Every number needs a source and an honest tier.**
   - `A-standard`: defined by a published grading standard (ISO, FEPA, JIS, ANSI/CAMI) or an independent peer-reviewed measurement.
   - `B-manufacturer`: stated directly by the maker on a datasheet, catalog, or product page. Writing a size in microns does not raise a maker figure to `A-standard`.
   - `C-estimated`: secondary retailer chart or documented estimate, with the reasoning recorded in `notes`.
   - `none-published`: inferred placement where the maker states no grit number or particle size.
3. **Never pad gaps.** If a maker publishes no particle size and no citable measurement exists, leave `entries: []` (as done for Nubatama, Suehiro Debado, Suehiro Ouka, and Suehiro Rika) rather than fabricating numbers.
4. **Record distributions when known.** Use `spread.kind: percentile` or `spread.kind: range` whenever a standard or maker publishes limits. Leave `spread: { kind: none }` when only a central value is published; that means no distribution was stated, not that the distribution has zero width.
5. **Use `conforms_to` only for real conformance.** Only set `conforms_to` when a product is actually graded to a standard in `data/standards/`, not when it merely prints a familiar grit number.
6. **Keep prose plain and factual.** Write notes in concise English and avoid em-dashes and en-dashes.

## Editing workflow

1. Edit or add a YAML file under `data/abrasives/<category>/` or `data/standards/`, following `schema/abrasive.schema.json`.
2. Include `source.ref`, a public `source.url` where available, and a `verified` date (`YYYY-MM-DD`).
3. Run validation and regenerate the machine-readable exports locally:

```bash
pip install pyyaml jsonschema
python3 scripts/validate.py
python3 scripts/export.py
python3 scripts/export.py --check
```

4. Commit both the YAML changes and the updated `exports/grit-table.json` and `exports/grit-table.csv` files, then open a pull request with links to your sources.

## Licensing of contributions

By submitting a contribution to this repository, you agree that data and documentation changes are licensed under CC BY 4.0 (`LICENSE-DATA`) and script or workflow changes are licensed under the MIT License (`LICENSE-CODE`).

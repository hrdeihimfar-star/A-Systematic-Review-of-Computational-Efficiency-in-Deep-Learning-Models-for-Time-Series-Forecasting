# Computational-efficiency reporting in deep-learning time-series forecasting

This repository contains a **partial reproducibility package** for a systematic review of reporting practices. It describes the retained review corpus, not all literature in the field. The retained flow reports 286 eligible studies, including 202 with at least one extractable quantitative efficiency measure and 84 without one. The existing workbook covers the 202-study subset only.

## What can be reproduced?

| Output | Input and evidence level |
|---|---|
| Publication-year counts (`publication_year_counts.csv`, `year_trend.png`) | Calculated directly from the 202 bibliographic workbook rows. The 2026 window is partial under the reported June 15 cutoff. These are not annual metric reporting rates. |
| Reporting rates and efficiency-reporting status | Arithmetic on the retained manuscript tallies in `data/manuscript_aggregates.json`; no study-level verification. Rates for accuracy indicators use only the 202-study denominator. Computational and environmental rates are supplied for both denominators as reported in the manuscript. |
| Code and data availability | Arithmetic and figure redraw from four mutually exclusive retained counts in `data/manuscript_aggregates.json`; no independent availability audit. “Neither reported” does not establish unavailability. |
| Study-selection flow | Arithmetic checks and figure redraw from aggregate counts only. Original database execution and per-source counts are not verified. |

Counts are counts of studies or records as defined in each output. Reporting rates do not compare measured model performance. The PNGs are reproducible redraws, not pixel-identical publisher artwork. See [evidence and limitations](docs/evidence.md) and [documentary search variants](docs/search-variants.md).

## Run locally

Tested on Python 3.11. From the repository root, with a new virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/reproduce.py
python -m unittest discover -s tests -v
```

Use `python scripts/reproduce.py --tables-only --output build/tables` to make only CSVs and the provenance record. A normal run creates six CSVs, four PNGs and `provenance.json` under `build/`. Use a fresh output directory when switching modes; existing files are not removed. No database credentials, API calls, or LLM access are used by the scripts. `provenance.json` records SHA-256 hashes of both inputs.

## Repository layout

- `data/included_studies_public.xlsx`: existing bibliographic workbook, unchanged.
- `data/manuscript_aggregates.json`: transcribed aggregate figures used in the revised manuscript; not a per-study extraction table.
- `scripts/reproduce.py`: input checks, tables and figure redraws.
- `tests/`: automated checks for counts, denominators, outputs and fail-closed validation.
- `docs/`: evidence provenance, exclusions, and documentary search variants.
- `code/`: legacy files preserved for history only. `calculate_quality_score` is **not** a validated reconstruction of historical scoring and cannot be used with the bibliographic workbook for that purpose. `screening_gpt4o.py` is an empty placeholder, not an executable reconstruction of screening. Neither is used in this package.

The repository does not substantiate annual trends, domain or architecture comparisons, bootstrap score intervals, or accuracy–efficiency trade-offs. It does not provide dated execution logs, original exports, screening decisions, a harmonized extraction table, or a verified historical scoring implementation. A rerun would constitute new evidence, not proof of the historical search.

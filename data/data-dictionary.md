# Data dictionary

## Public Excel input

`data/included_studies_public.xlsx`, sheet `Sheet1`, covers the 202-record efficiency-reporting subset. There is no roster for all 286 eligible studies in the package. The workbook contains bibliographic and descriptive metadata, not a binary study-by-metric matrix. This release uses only the first three fields below for validation and counting.

| Field | Type | Meaning and permitted use in this release |
|---|---|---|
| `Final_ID` | Integer | Study-row identifier within this workbook version; not a source record ID or a screening-log key. Checked for uniqueness and completeness. |
| `DOI` | Text | DOI as stored. Case/whitespace-normalized for a syntax and duplicate check, not checked against registries. |
| `Publication_Year` | Integer | Year as stored; counted once per workbook row. The 2026 window is partial under the reported June 15 cutoff. |
| `First_Author_et_al` | Text | Abbreviated authorship string for the included publication; not a complete author list. |
| `Full_Title` | Text | Publication title as stored. |
| `Venue` | Text | Venue label as stored. |
| `Publication_Type` | Text | Workbook label, not a verified category count for the eligible pool. |
| `Application_Domain` | Text | Retained application description. Not used for analytic subgroup counts or rates. |
| `Standard_Domain` | Text | Retained domain label. No verified crosswalk to the earlier subgroup tabulations. |
| `Model_Family` | Text | Retained architecture label. No verified study-to-model or model-to-metric linkage. |

## Retained aggregate JSON

| Key | Structure and definition |
|---|---|
| `schema_version` | Integer schema identifier. |
| `source` | Text describing the source manuscript sections and the validation limit. |
| `flow` | Dictionary of reported stage totals, reasons and analytic-sample sizes. Identification and screening totals refer to records; the full-text stage refers to articles; eligibility and analytic subset totals refer to studies. |
| `artifacts` | Dictionary of four mutually exclusive study counts (`both`, `code_only`, `dataset_only`, `neither_reported`) within the efficiency-reporting subset. Counts refer to retained reported status, not current access or successful code execution. |
| `metrics` | Rows of `[category, indicator, count]`, with `category` in `accuracy`, `efficiency`, `environment`. `count` refers to studies, not extracted measurements. Indicators can co-occur; do not add counts to get a unique number of studies. |

## CSV outputs

- Counts and denominators are integer study or record counts as labeled in the output.
- Percentages are `100 × count / denominator`, displayed to one decimal. Exclusive categories may not sum to exactly 100.0% after rounding.
- Blank `eligible_n` and `eligible_percent` for accuracy mean **not estimated**, not zero. Accuracy was not systematically coded outside the efficiency-reporting subset.
- The workbook has no records dated 2018; this is a zero within the workbook only, not proof of no eligible 2018 publications.
- `provenance.json` distinguishes workbook-derived outputs from calculations and redraws based on aggregate input.

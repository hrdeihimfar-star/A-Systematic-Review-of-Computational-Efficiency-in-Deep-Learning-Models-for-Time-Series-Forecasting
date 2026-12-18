# Claim-to-evidence crosswalk

This is a navigation aid, not a new analysis or a PRISMA compliance certificate. Section names refer to the revised manuscript. The PRISMA checklist in that manuscript remains the reporting checklist of record.

| Claim or reporting item | Manuscript location | Public artifact or reproducibility check | Limit |
|---|---|---|---|
| Selection counts and analysis populations (PRISMA 16a) | Methods: PRISMA Study-Selection Flow | `prisma_flow_counts.csv`, `prisma_flow_diagram_final.png`, `efficiency_reporting_status.csv` | Only retained totals and their arithmetic can be checked. No verifiable source split or record-by-record flow. |
| Full-text exclusion reasons (16b) | Methods: PRISMA Study-Selection Flow | Reason totals in `prisma_flow_counts.csv` | No citation list of near-eligible exclusions. Do not invent one from aggregate reasons. |
| Search syntax and information sources (6–7) | Methods: Information Sources and Search Strategy; Appendix B | [Documentary search variants](search-variants.md) | Text variants are not dated execution histories. An exact query, interface filters and source-to-screened linkage cannot be established. |
| Screening and extraction (8–10) | Methods: Study Selection and Screening; Data Collection and Extraction; relevant appendices | [Evidence boundaries](evidence.md) | Manuscript describes procedures. The public workbook does not expose screening decisions, model-run settings or a study-level extraction matrix. |
| Descriptive reporting proportions (12–13, 20) | Methods: Data Synthesis and Analysis; Results: Overall Computational Efficiency Reporting Rates | `reporting_rates.csv`, `reporting_rates.png` | Arithmetic on retained tallies. Primary prevalence for the computational and environmental indicators uses all 286 eligible studies; the conditional denominator is 202. Accuracy indicators are restricted to 202. |
| Reported reproducibility artifacts | Results: Code and Data Availability | `code_data_availability.csv`, `artifact_marginals.csv`, `code_data_availability.png` | Retained classification counts, not a current accessibility or successful-reproduction audit. |
| Publication-year coverage (not temporal trends) | Results: Publication-Year Coverage and Limits on Trend Analysis | `publication_year_counts.csv`, `year_trend.png`; regenerated from the original public workbook | Conditional on the 202-record workbook only. Partial coverage of 2026; no extrapolation or annual reporting-rate test. |
| Subgroups, sensitivity analyses and scores (13e–f, 20c–d) | Results: Limits of Subgroup Comparisons; Historical Reporting-Completeness Assessment | No result artifact | Omitted or not established. Their omission is not evidence of equality, stability, or robustness. |
| Data and code availability (27) | Data and Code Availability | [Data dictionary](data-dictionary.md), [README](../README.md), [tests](../tests/) | Partial reproducibility only; program checks cannot substitute for missing research records. |

All generated artifacts are placed in `build/` by `python scripts/reproduce.py`. `python -m unittest discover -s tests -v` checks the bibliographic year counts, denominator handling, file generation and rejection of inconsistent inputs. Neither command runs a database search or verifies eligibility decisions.

# Release validation notes

## Checks performed for this package

| Check | Scope and result |
|---|---|
| Bibliographic workbook identity | Existing public workbook preserved byte-for-byte. The script checks its SHA-256, the expected sheet and identifiers, year range, and DOI syntax and uniqueness. It then counts publication years directly from the workbook. |
| Reporting-rate table concordance | All 17 indicator rows were compared with the revised manuscript tables for numerical concordance: five accuracy rows, nine computational rows and three environmental rows. Counts and all applicable one-decimal percentages matched. Accuracy percentages for all eligible studies are intentionally not supplied. |
| Artifact availability | The four exclusive counts and their percentages and the three marginal percentages matched the manuscript text. |
| Selection flow and subset | Retained totals, full-text exclusion-reason sums, and the eligible-to-subset split reconciled. This tests arithmetic, not historical record linkage. |
| Local reproducibility | The complete CLI run generated six CSVs, four PNGs and a provenance record. The test suite passed, including the workbook-integrity and inconsistent-flow rejection checks. |

Run from the repository root:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/reproduce.py
```

The check against the revised manuscript was performed during package preparation. The manuscript itself is deliberately not bundled, so GitHub Actions tests the public package, not concordance against unpublished source. These checks establish internal consistency and regeneration from the stated inputs only. They do not verify historical search execution, screening decisions, study-level metric coding, or completeness of retrieval. If a future revision changes the data or denominators, review the manuscript tables and this package together before releasing any new results.

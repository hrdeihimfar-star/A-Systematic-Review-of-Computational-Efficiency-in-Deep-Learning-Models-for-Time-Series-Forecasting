# Evidence, limitations, and release boundaries

## Existing workbook

- Path: `data/included_studies_public.xlsx`; worksheet: `Sheet1`.
- Source: the public repository at commit `bb32ae67002547ea1157e5ae8d880382ea34e72f`. The input is byte-for-byte unchanged.
- SHA-256: `c5b860c0804d1bdba9e5e393055bd700037e306473f90d0cc46a3dc80c5cbd21`.
- The script checks unique record IDs and DOI syntax/uniqueness, then counts `Publication_Year`. This does **not** verify DOIs against registries, paper eligibility or search completeness. Other workbook fields do not validate analytical classifications.

## Aggregate values

- The JSON transcribes counts from the manuscript sections on study-selection flow, code and data availability, and overall reporting rates. It contains no synthetic study records. Checks of sums and denominators do not validate the underlying records.
- 286 is the retained eligible denominator; 202 is the efficiency-reporting subset. The 84 remaining studies still belong to the eligible pool. Accuracy and artifact rates apply only to the subset. A study may contribute to multiple metric numerators. The four artifact categories are mutually exclusive.
- The retained flow reports prescreening retraction removals; it does not establish per-source retrieval counts, deduplication history or which documentary search variant was executed. The reported final database search date is not a verified execution timestamp. Designated registration was retrospective, not evidence of prospective registration or which queries ran.

## Not available or not validated for historical reconstruction

| Item | Evidence required |
|---|---|
| Historical search and flow | Dated database histories (exact syntax and applied limits), raw exports per source and run, separate citation-chaining records, deduplication map and linkage to screened IDs. |
| Screening and exclusions | Record-level decisions and stages, full-text exclusion codes, review/adjudication records, and permitted logs or model settings if documenting AI assistance. Do not substitute reconstructed scripts or model names for execution logs. |
| Metric rates by year or subgroup | Verified eligible roster, harmonized study/metric coding with evidence locations, missingness rules, stable group assignment and explicit denominators. Rules for studies with multiple model families must be declared. |
| Reporting scores and intervals | Versioned rubric and anchors, study-level ratings/evidence, applicable-item handling, and resampling code with the design and random seed. Legacy code is not sufficient. |
| Code and dataset checks | Study-linked outcomes and evidence locations, status rules and verification dates; do not interpret a missing report as a failed access check. |

If evidence is recovered, retain originals and checksums separately. Complete permissions and disclosure review before releasing any record-level file. Do not publish licensed full text, restricted database exports, credentials, private author notes, editor-only materials or anonymized submission source in this identified repository. An updated search, reclassification or new rubric scoring must be separately versioned and labeled as new work. No new license is asserted for third-party material here.

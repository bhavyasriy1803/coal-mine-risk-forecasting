# Row-level source decision ledger summary

**Prepared:** 2026-10-27  
**Scope:** eight CIL subsidiaries, 1999–2025, four measures; CIL aggregate rows are retained separately as source controls. This is not a model-training dataset.

## Inputs reviewed

- Source-selection policy and conflict register in `model_readiness_review_20261027/`.
- Candidate panel and source-observation ledger in `historical_expansion_20261026/`.
- Comparison reports/CSVs covering 1999–2004, 2005–2008, 2009–2012, 2013–2016, 2017–2019 and 2020–2023; the separate 2010–2011 source-vintage CSV; and the 2022 lineage trace.
- No broad source search, downloads, model training or pipeline execution. Existing audit evidence was used as recorded.

## Overall validation

- Candidate panel has **216 subsidiary entity-years × 4 measures = 864 candidate entity-year-measure keys** (8 subsidiaries × 27 years, 1999–2025).
- Long-form ledger: **2489 rows**, comprising 2321 candidate-linked source-vintage records and 168 separate CIL aggregate-control records. Each source version is preserved; these rows are not independent observations.
- Candidate keys: **864 unique / 864 expected**; duplicate candidate keys: **0**. Every entity has all 27 candidate years and all four measure columns.
- Candidate blank measure cells: **1**: NEC serious accidents, 2005. It remains missing, not zero.
- Source evidence found for **864/864** candidate keys; no candidate key lacks a source-observation/comparison record. Some evidence remains inherited or period/status limited. Local source paths are populated only when an existing source copy is present; temporary paths that no longer exist are left blank while the official URL and audit-ledger path are retained.
- Repeated identical source cells from the same publication edition were consolidated; distinct source table locators remain in the ledger. Different values in the same report edition remain separate.
- Same source-edition/year/entity/measure with multiple published values: **1 groups**. They are treated as internal source conflicts, not duplicate accident observations.

## Decision totals

- Eligible for consideration as a forecasting outcome across any one measure: **447 / 864** candidate measure observations.
- Eligible fatal-accident-count target candidates: **113 / 216** subsidiary-year observations. These are data-level eligibility only; feature availability and temporal evaluation readiness are not certified.
- Unresolved source conflicts: **205** measure observations.
- Partial-year exclusions: **96**.
- Confirmed extraction/lineage errors: **32** (all 32 subsidiary cells for 2022).
- Provisional/reconciliation exclusions: **51**.
- Period-unverified: **32**.
- Missing candidate value: **1**. Remaining excluded rows appear by key and reason in the unresolved and exclusion-log files.

## Year coverage and decisions

| Year | Candidate keys | Eligible | Conflict | Partial | Lineage error | Other excluded |
|---|---|---|---|---|---|---|
| 1999 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2000 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2001 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2002 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2003 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2004 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2005 | 32 | 27 | 4 | 0 | 0 | 1 |
| 2006 | 32 | 20 | 12 | 0 | 0 | 0 |
| 2007 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2008 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2009 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2010 | 32 | 13 | 19 | 0 | 0 | 0 |
| 2011 | 32 | 8 | 24 | 0 | 0 | 0 |
| 2012 | 32 | 0 | 0 | 0 | 0 | 32 |
| 2013 | 32 | 0 | 13 | 0 | 0 | 19 |
| 2014 | 32 | 8 | 24 | 0 | 0 | 0 |
| 2015 | 32 | 9 | 23 | 0 | 0 | 0 |
| 2016 | 32 | 21 | 11 | 0 | 0 | 0 |
| 2017 | 32 | 0 | 0 | 32 | 0 | 0 |
| 2018 | 32 | 9 | 23 | 0 | 0 | 0 |
| 2019 | 32 | 6 | 26 | 0 | 0 | 0 |
| 2020 | 32 | 6 | 26 | 0 | 0 | 0 |
| 2021 | 32 | 0 | 0 | 32 | 0 | 0 |
| 2022 | 32 | 0 | 0 | 0 | 32 | 0 |
| 2023 | 32 | 32 | 0 | 0 | 0 | 0 |
| 2024 | 32 | 0 | 0 | 0 | 0 | 32 |
| 2025 | 32 | 0 | 0 | 32 | 0 | 0 |

## Entity and measure counts

| Entity | Candidate keys | Eligible | Conflict | Other excluded |
|---|---|---|---|---|
| BCCL | 108 | 47 | 37 | 24 |
| CCL | 108 | 59 | 21 | 28 |
| ECL | 108 | 48 | 34 | 26 |
| MCL | 108 | 57 | 24 | 27 |
| NCL | 108 | 56 | 26 | 26 |
| NEC | 108 | 79 | 0 | 29 |
| SECL | 108 | 52 | 30 | 26 |
| WCL | 108 | 49 | 33 | 26 |

| Measure | Candidate keys | Eligible | Conflict | Other excluded |
|---|---|---|---|---|
| fatal_accidents | 216 | 113 | 48 | 55 |
| fatalities | 216 | 123 | 38 | 55 |
| serious_accidents | 216 | 101 | 64 | 51 |
| serious_injuries | 216 | 110 | 55 | 51 |

## Source counts and statuses

| Source edition | Candidate-linked rows | Eligible attached keys | Conflicts attached |
|---|---|---|---|
| Annual Report 2021-22, Safety in Coal Mines | 64 | 6 | 26 |
| Annual Report 2022-23, Chapter 14: Safety in Coal Mines | 96 | 6 | 26 |
| Annual Report 2023-24, Chapter 14: Safety in Coal Mines | 96 | 32 | 0 |
| Annual Report 2024-25, Chapter 14: Safety in Coal Mines | 96 | 32 | 0 |
| Annual Report 2025-26, Chapter 14: Safety in Coal Mines | 64 | 32 | 0 |
| DGMS Annual Report 2006 | 256 | 239 | 16 |
| DGMS Annual Report 2008 | 128 | 128 | 0 |
| DGMS Annual Report 2012 | 256 | 164 | 59 |
| DGMS Annual Report 2013 | 32 | 0 | 13 |
| DGMS Annual Report 2014 | 64 | 8 | 37 |
| DGMS SANKET: Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016-2022 | 192 | 21 | 75 |
| DGMS Standard Note 2016 | 32 | 6 | 26 |
| DGMS Standard Note 2019 | 80 | 15 | 33 |
| DGMS Statistics of Mines in India, Volume I (Coal), 2015 | 32 | 9 | 23 |
| Ministry of Coal Annual Report 2010-2011 | 32 | 32 | 0 |
| Ministry of Coal Annual Report 2011-2012 | 128 | 85 | 43 |
| Ministry of Coal Annual Report 2013-2014 | 32 | 0 | 13 |
| Ministry of Coal Annual Report 2016-2017 | 64 | 29 | 35 |
| Ministry of Coal Annual Report 2017-2018 | 96 | 30 | 34 |
| Ministry of Coal Annual Report 2018-2019 | 96 | 30 | 34 |
| Ministry of Coal Annual Report 2019-2020 | 96 | 15 | 49 |
| Ministry of Coal Annual Report 2022-2023 | 96 | 6 | 26 |
| Ministry of Coal Annual Report 2023-2024 | 32 | 32 | 0 |
| Ministry of Coal Annual Report 2024-2025 | 32 | 0 | 0 |
| Ministry of Coal Annual Report 2025-2026 | 32 | 0 | 0 |
| MoC Annual Report 2010-11 | 33 | 13 | 20 |
| MoC Annual Report 2011-12 | 64 | 21 | 43 |

Source-row counts are not counts of unique entity-years. CIL aggregate rows are excluded from these counts.

| Source reporting-period status | Rows |
|---|---|
| complete_year_as_reported | 2065 |
| partial_year | 256 |

| Source provisional/revision status | Rows |
|---|---|
| not_stated | 1152 |
| provisional | 753 |
| subject_to_reconciliation | 416 |

| Source verification status | Rows |
|---|---|
| directly_verified_source_cell | 160 |
| directly_verified_rendered_source_page | 1993 |
| inherited_or_unverified | 92 |
| not_reported | 32 |
| not_listed | 12 |
| confirmed_extraction_error | 32 |

## Duplicate, missing and conflict findings

- Candidate entity-year-measure keys are unique. Repeated source rows for one candidate are expected when separate publication vintages are available. Exact duplicate same-edition, same-value rows are consolidated; source tables/pages are retained together in the locator fields.
- There are **1** source-edition/entity-year-measure groups with multiple published numeric values in a single report edition. The key internal example is the 2010 MoC Annual Report 2010–11 WCL serious-injury cell: Table 9.3.1 and Table 9.3.2 differ (61 vs 41 in the recorded ledger). See the long-form CSV for exact page/source entries.
- Source conflicts across DGMS and MoC remain unresolved for affected cell-measures; candidate match does not select a winner. CIL aggregate totals are separate controls and are never treated as subsidiary observations.
- The 2022 inherited values are invalid as outcomes. The inherited source-ledger cells are retained only as lineage evidence and are not represented as published measure values; the Ministry table’s actual through-November values and later full-year vintages remain separate. 2017, 2021 and 2025 candidate values remain partial; 2024 candidate period remains unverified.
- Fatal accidents, fatalities, serious accidents and serious injuries are separate measures. No blank, dash, unreported, or unlisted value was converted to zero.

## Files created

- `row_level_source_decision_ledger.csv`
- `decision_ledger_summary.md` (this report)
- `coverage_by_year_entity_measure.csv`
- `unresolved_observations.csv`
- `source_lineage_and_exclusion_log.csv`

## Temporal validation implication

The prior candidate split (1999–2016 training, 2017–2023 testing) is **not currently supported as a complete, continuous annual test panel** by these decisions. The 2017 and 2021 candidate rows are partial-year, all 2022 candidate outcomes are invalid due to the mapping error, and 2023 is the only year in 2017–2023 with all eight subsidiaries eligible for the fatal-accident target. Some cells from 2018–2020 remain eligible, but other cells conflict or remain qualified. The 113 eligible fatal-accident observations therefore cannot be described as a fully source-clean 1999–2025 series or used to claim a complete seven-year out-of-time test without resolving or explicitly narrowing the evaluation design.

## Recommended next action

Review the fatal-accident exclusions for 2010–2016 and the 2021–2022 period/lineage cases using the exact locators in the ledger. Resolve only with an official correction/reconciliation or source-cell evidence already available. Then determine whether the remaining complete-year outcomes have enough contiguous years and pre-period predictors for the proposed chronological evaluation before creating a separate modelling table.

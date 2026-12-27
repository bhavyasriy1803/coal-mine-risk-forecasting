# Indian coal safety data workspace

This directory is the source and audit archive for MineSight’s Indian-only data work. It contains original source documents, extracted tables, candidate datasets, policy-filtered views, and dated verification reports. It is **not** one finalized modelling dataset.

## Start here

0. [Evaluation on target v3, 2026-10-28](evaluation_v3_20261028/EVALUATION_V3_REPORT.md) — 2010–2022 hindcast (n = 100): rolling means best; ML on lagged counts no better than persistence; exposure model ahead of rolling mean but not significant (2013–2016).
0. [Fatal-accident target table v3, 2026-10-28](fatal_accident_target_table_v3_20261028/target_table_v3_build_report.md) — 186 rows (v2 + 43 SANKET rows under Amendment A2, WCL 2016 superseded); ≥ 7 subsidiaries every year 2006–2022. Used by the v3 evaluation and the application.
0. [SANKET 2016–2022 extraction, 2026-10-28](sanket_2016_2022_extraction_20261028/SANKET_2016_2022_REPORT.md) — company tables for 2016–2022 verified (392/392 cross-checks; back-series matches statutory volumes); Amendment A2 approved and applied in target v3.
0. [Exposure-offset model results, 2026-10-28](evaluation_exposure_models_20261028/EXPOSURE_MODEL_RESULTS.md) — Poisson GLM with manshift offset on v2: beats persistence, not yet distinguishable from a 3-year rolling mean; subsidiary rate ratios.
0. [Fatal-accident target table v2, 2026-10-28](fatal_accident_target_table_v2_20261028/target_table_v2_build_report.md) — 143 rows (v1's 110 unchanged + 33 under policy Amendment A1, DGMS statutory precedence); all 8 subsidiaries 2007–2015.
0. [DGMS Statistics of Mines Vol. I 2010–2015, 2026-10-28](dgms_statistics_of_mines_vol1_20261028/SOM_VOL1_2010_2015_REPORT.md) — statutory subsidiary-year outcomes, employment, manshifts and gassy-seam counts; verification and agreement with existing editions.
0. [SA/SI verification and source discovery, 2026-10-28](sa_si_verification_20261028/SA_SI_AND_SOURCE_DISCOVERY_REPORT_20261028.md) — serious-accident/injury eligibility, conflict register, new Indian source inventory and recommended dataset strategy.
0. [Handover audit, 2026-10-28](evaluation_audit_20261028/AUDIT_REPORT_20261028.md) — verifies the 200-row panel and its metrics, lists integrity errors, and compares rolling-origin results on the 200-row panel and the 110-row policy target.
1. [Latest inventory and status report](indian_only_data_inventory_v1_20261027/indian_only_inventory_and_data_status_report.md) — coverage, quality, recent sources, modelling readiness, and open decisions.
2. [Dataset inventory](indian_only_data_inventory_v1_20261027/dataset_inventory.csv) — file-level row/column counts, grain, source, limits, and checksums.
3. [Source-selection policy](model_readiness_review_20261027/source_selection_policy.md) — how to handle source conflicts, periods, revisions, missing values, and aggregation levels.
4. [Current fatal-accident target view](fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv) — 110 policy-eligible subsidiary-year outcomes; sparse and not a complete model-ready panel.
5. [Mine-level Q181 dataset](mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv) — 502 reported mine/state/year rows for 2020–2024; not a complete operating-mine roster.

## Folder map

| Area | Contents | Use |
|---|---|---|
| `expanded_collection/` | Expanded Indian safety CSV, source PDFs, extracted Ministry/SANKET tables, production candidates | Historical and contextual source material; mixed grains require filtering. |
| `historical_company_safety/` | 2000–2016 file and 1999–2025 subsidiary source vintages/candidate panels | Company/subsidiary outcomes and source versions; conflicts remain. |
| `historical_expansion_20261026/` | National, subsidiary, mine-year and exposure candidate tables | Research-era candidate datasets; preserve their original grain and provenance. |
| `mine_level/` | Q181 mine-year extraction, raw PDF, extraction test | Reported mine-level observations; do not infer zeros from absent rows. |
| `fatal_accident_target_table_v1_20261027/` | Policy-filtered fatal-accident outcome and coverage summaries | Eligible target view v1; 110 rows, not a continuous panel. Preserved unchanged. |
| `fatal_accident_target_table_v2_20261028/` | v1 + Amendment A1 rows, A1 decision log, other-measure views | Current target view v2; 143 rows. |
| `dgms_statistics_of_mines_vol1_20261028/` | DGMS SOM Vol. I 2010–2014 PDFs, extraction, checks, candidate panel | Statutory outcomes, employment, manshifts, gassy-seam counts. |
| `fatal_accident_source_reconstruction_2021_2022_20261027/` | MoC/DGMS/SANKET source-edition comparisons | Preserve agreements, conflicts, partial years, and lineage error separately. |
| `row_level_source_decisions_20261027/` | Row-level source decisions and evidence | Detailed source and inclusion/exclusion record. |
| `subsidiary_source_verification_*` | Year-batched DGMS/MoC checks and visual reviews | Historical company-source verification. |
| `project_audit_*`, `model_readiness_review_*`, `predictor_availability_audit_*`, `fatal_accident_exclusion_review_*` | Dated audits, feasibility work, policy and discrepancy registers | Research decisions and known limitations. |
| `indian_only_data_inventory_v1_20261027/` | Versioned snapshot tables, latest national/state additions, PDFs, checksums and inventory | Reproducible source-preserving package; copies are not new independent observations. |
| `predictor_source_screening_20261027/` | PDF/table keyword screening, predictor register, and visually checked machinery-related candidate tables | Predictor source review; candidates remain separate from model inputs. |
| `capstone_submission_*` | Submission-specific outputs and target snapshots | Presentation/submission materials; check their version and scope before use. |

## Keep these data grains separate

- National totals, state totals, CIL aggregate, subsidiary/company rows, mine-year rows, and accident-event narratives are different observation units.
- CIL aggregate rows overlap its subsidiaries. Never count both as independent subsidiary observations.
- Source editions can repeat the same underlying year/entity/measure. Source rows are provenance, not additional accidents.
- Keep fatal accidents, fatalities, serious accidents, and each serious-injury measure distinct.
- Preserve blanks, dashes, unlisted entities, partial-year observations, and provisional values. None means zero unless the source explicitly reports a numeric zero.
- Use the current target view only as a candidate outcome set. It does not by itself establish forecasting readiness or justify a performance claim.

## File catalog

[Open `project_file_catalog.csv`](project_file_catalog.csv) for a searchable index of files, file types, CSV row/column counts where readable, and folder roles. The catalog is descriptive; it does not independently verify source values.

## Preservation note

Existing files were left at their original paths because earlier reports, scripts, citations, and the application may reference them. This index improves navigation without breaking those links. Keep future additions in a new dated/versioned folder and update the catalog after adding files.

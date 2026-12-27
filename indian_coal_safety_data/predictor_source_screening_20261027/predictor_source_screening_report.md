# Predictor-oriented screening of existing Indian coal-safety PDFs and tables

**Audit date:** 2026-10-27  
**Scope:** Files already present under `indian_coal_safety_data/`. No additional reports were downloaded. Existing PDFs, CSVs, reports, code, target data, and application files were left unchanged. The only new data transcriptions are separate candidate tables in this audit folder.

## Executive findings

The folder contains useful predictor-adjacent information, including machinery-related dangerous-occurrence counts, a one-year subsidiary-level roof-drilling equipment inventory, production, sparse employment/output benchmarks, and raw Star Rating records. The audit did **not** find a complete mine roster or a consistent mine/subsidiary-year panel of equipment failures, workforce/man-shifts, operating conditions, or measured safety controls.

Two machinery-related datasets can be identified in existing official sources:

1. DGMS SANKET Table 2.6 reports national coal-mine **dangerous occurrences by cause** for 2013–2022. Three categories relate to winding equipment or machinery parts. I visually checked the original table at printed page 16 / PDF page 30 and preserved 30 cause-year values in `machinery_dangerous_occurrence_candidates.csv`. These are cause-coded dangerous-occurrence counts, not equipment maintenance logs, not mine-level failures, and not all machinery-related accidents.
2. The Ministry of Coal Annual Report 2013–14 has a mechanized roof-drilling equipment table at printed page 76 / PDF page 5. I visually checked and transcribed it to `mechanized_roof_drilling_inventory_2013_14.csv`. It is a single reporting-period snapshot with subsidiary rows for six companies and a separate CIL aggregate. There are internal subtotal differences and two subsidiaries are not listed, so it is not ready as a clean predictor panel.

These data can strengthen **descriptive and source-aware analysis**. They do not by themselves enable credible mine-level risk prediction. A historical value published in a later report cannot be treated as information available at an earlier forecast date. The SANKET volume was published in 2024, after the 2013–2022 observations it summarizes.

## Screening performed

- Parsed text and metadata from **102 local PDF copies**, representing **67 unique SHA-256 contents**. Duplicate copies are identified in `pdf_source_screening.csv`; in particular, the 2013–14 Chapter 9 file and safety-chapter file are byte-identical copies.
- **17 PDF paths (12 unique contents)** had no extractable embedded text. These need OCR or visual review before treating a keyword search as evidence of absence.
- Screened **798 existing CSV files** for candidate predictor/context terminology and recorded schemas and basic size information in `extracted_table_screening.csv`. It flagged 210 files; many flags are audit reports, catalogues, duplicated tables, or source ledgers—not usable predictors. A keyword hit is not source verification.
- Reused `predictor_availability_audit_20261027/` and its source reports. Relevant findings are summarized below; this task did not repeat the prior source reconciliation or target review.

This was a file and table screening, not a visual audit of every page in every PDF. The exact keyword-hit page lists and searchable-text status are in the PDF screening CSV. PDF copies with no embedded text remain unresolved for text screening.

## Verified machinery-related table

**Source:** DGMS, *SANKET: Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016–2022*, Table 2.6, “Cause wise trend in dangerous occurrences in coal mines,” printed p.16, PDF p.30. Official PDF: <https://www.dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf>. The page image was rendered and visually inspected. Existing extracted table: `indian_coal_safety_data/sanket_table_p30_t0.csv`.

| Cause category as published | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Breakage of winding rope | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Breakdown of winding engine, crank shaft, bearing etc. | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| Breakage, fracture or failure of essential parts of machinery or apparatus whereby safety of persons was endangered | 0 | 1 | 6 | 0 | 0 | 1 | 2 | 1 | 0 | 4 |

All three rows are retained separately; the new CSV contains **30 values**. Explicit zeros match the source’s printed zeros. The full 18-cause table’s annual sums were checked against its printed totals (47, 55, 31, 19, 26, 24, 8, 20, 15, 33). This validates transcription of the table totals, not the underlying DGMS event classification or completeness.

**Use limit:** This is national, cause-level, annual retrospective data. It cannot distinguish subsidiaries or mines, and it does not describe equipment outage frequency, asset age, maintenance history, operating hours, or failure risk. It may support descriptive discussion of dangerous-occurrence causes. It could be considered as a lagged national context feature only if a forecast origin and publication availability date make it available beforehand; the 2024 SANKET source does not support pretending that the historical table was known contemporaneously.

## Verified machinery inventory snapshot

**Source:** Ministry of Coal, *Annual Report 2013–14*, “Status of Mechanized Roof Drilling M/Cs in CIL” and “Type of roof drilling M/C being in use in CIL,” printed p.76 / PDF p.5. Local PDF: `indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2013-14_safety_ch8_1.pdf`; the source inventory links to <https://coal.gov.in/sites/default/files/2019-11/Chap9AnRep1314.pdf>. The page image was visually inspected.

The new long-form table contains 77 published cells: 11 variables for ECL, BCCL, CCL, WCL, SECL, MCL, and the separately labelled CIL aggregate. Variables include districts, roof-bolting machines required/available, procurement programme, six machine types, and the table’s total. The source provides no NCL or NEC subsidiary rows. The `-` entries remain source dashes; they are not converted to zero.

The published numbers do not all reconcile internally:

- Subsidiary roof-bolting requirement counts sum to 606 while the CIL aggregate is 600.
- Subsidiary machine-type sums: SECL’s listed types sum to 100 while its reported total is 110; MCL’s listed types sum to 36 while its reported total is 23. The six subsidiary reported totals do sum to CIL’s 419.
- Across subsidiaries, UDM counts sum to 148 versus CIL’s 147; pneumatic counts sum to 58 versus CIL’s 59; the CIL machine-type components sum to 422 versus the reported total of 419.

These values are preserved as printed and flagged; no correction is inferred. The table is one FY snapshot, has no clear within-year measurement date, and is not a time series. It may be cited descriptively after noting the discrepancies; it should not enter a forecasting feature table without source-owner clarification and further years.

## Other useful source families found

| Candidate information | Existing source/table | Coverage and grain | Finding for forecasting |
|---|---|---|---|
| Company production | `historical_expansion_20261026/D1_company_fiscal_year_production_candidate_2018_19_2024_25.csv` and `expanded_collection/coal_production_by_entity_year.csv` | 77 subsidiary/FY records, 2018–19 to 2024–25, including aggregate controls | Same values are duplicated in two project representations. Financial year differs from calendar-year target. The 2024–25 source period is partial. Only a candidate exposure after alignment and as-of-date verification. |
| Employment, output, productivity | `historical_expansion_20261026/D2_dgms_national_employment_production_benchmarks.csv`; DGMS Annual Reports/Statistics tables | 11 sparse national benchmark records | Not an annual subsidiary or mine panel. Context only. |
| Operating mine counts | `historical_expansion_20261026/D3_operating_mine_counts_and_production_2024.csv`; DGMS 2024 Table 13 cited in prior audit | Four company/group rows for 2024 | No mine names or year-specific operating roster; previous audit records an internal 500-versus-542 total discrepancy. Do not use as mine-years. |
| Star Rating | `expanded_collection/star_rating_mine_level.csv`, `historical_expansion_20261026/D4_star_rating_raw_mine_candidate.csv`, and local Star Rating PDFs | 1,099 raw rows across FY 2018–19, 2019–20, 2022–23, 2023–24, and 2024–25 | Raw records are not normalized to stable mine IDs/features. Rating criteria may incorporate prior accident outcomes; parse criteria and publication dates before using to avoid target leakage. |
| Safety procedures, training, roof/gas/machinery controls | Ministry annual report safety chapters, including 2013–14 through 2025–26; DGMS SANKET | Mostly narrative or one-off descriptions, not a complete repeated mine-year measure | Useful background or future qualitative coding. A report mentioning a control does not establish its use at every mine or in each year. |
| Mine-wise outcomes | Lok Sabha Q181 mine-wise annexure / current 502-row table | 2020–2024 reported mine rows | Outcomes, not predictors. The source does not establish a complete roster; absent mine/year rows cannot be treated as no accidents. |

## Extracted table with unresolved source lineage

The project has two identical extracted table files: `expanded_collection/extracted_tables/ch9_2013-14_p5_t3.csv` and `ch9_2013-14_p6_t3.csv`. They report company mine counts by OC/mixed and UG and mines where training is imparted, with subsidiary and CIL rows. However, the available 2013–14 MoC PDF files’ page 5/6 content is the mechanized roof-drilling inventory, and a full-text search of the local PDF copies did not locate the extracted training-table heading. The source PDF/table/page crosswalk is therefore **unverified**. Do not use these training coverage values until the exact official source page is found; duplicate extracts are not two observations.

## Candidate disposition

- **Potential descriptive variables:** dangerous-occurrence cause counts from SANKET Table 2.6; the 2013–14 roof-drilling inventory after explicitly noting its internal discrepancies; production by financial year; sparse national exposure benchmarks; raw mine-rating results only after normalization and source checks.
- **Not currently eligible as model predictors:** same-year accident causes and rates; source publications issued after the forecast period; incomplete/ambiguous training table extraction; narrative mentions without mine/year coverage; aggregate national features in a subsidiary-level model; and features with unresolved IDs, periods, or definitions.
- **No complete machinery-failure dataset found:** the available SANKET values are dangerous occurrences by broad cause category. No annual mine/subsidiary-level equipment breakdown, asset identity, maintenance, uptime, or exposure logs were found in this screening.

## Validation and limitations

- PDF screening ledger: 102 local paths, 67 unique file contents; duplicates recorded by SHA-256.
- Extracted-table screening ledger: 798 existing CSV files; 210 keyword-flagged files, including non-data audit artifacts and duplicate representations.
- Machinery dangerous-occurrence extraction: 30 rows; unique year/cause keys; each value visually checked against Table 2.6; complete table annual sums reconcile to printed totals.
- Roof-drilling equipment extraction: 77 rows; unique reporting-period/entity/variable keys; values visually checked against printed p.76; explicit zeros and dashes retained; CIL aggregate kept separate.
- 12 unique PDF contents have no embedded text in the local files and require OCR/visual inspection for reliable table discovery.
- No exhaustive page-by-page visual inspection of all 67 unique documents was performed. Search hits locate candidates; absence of a keyword hit does not prove absence of a useful table.
- No new sources were downloaded; source PDFs, datasets, audit reports, application code, and models were not modified. The Indian-data README and file catalog were updated only to link this new audit folder. No modeling pipeline was run and no model was trained.

## Recommended next step

Use the two verified candidate tables for a small exploratory description of machinery-related dangerous occurrences and reported roof-drilling capacity, with their source limitations displayed. In parallel, obtain or verify a multi-year, subsidiary-aligned exposure series with publication dates. Keep searching within already downloaded official reports for repeated mine-level roster and workforce tables only when the source provides stable mine identities and complete coverage. Do not add the cause counts or 2013–14 inventory to the current model input yet.

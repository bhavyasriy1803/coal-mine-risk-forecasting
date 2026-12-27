# MineSight complete Indian data audit

**Audit date:** 2026-10-27  
**Project:** Explainable AI-Based Coal Mine Risk Forecasting and Safety Decision Support System  
**Scope:** Inventory and quality review of existing Indian coal-safety research assets; reuse of prior audits; targeted checks of current 2021–2025 records and project data lineage. No download, extraction, model training, pipeline execution, or existing-file modification was performed.

## Executive summary

The project has a substantial Indian source archive, but it is not one clean training dataset. Before this audit package was added, `indian_coal_safety_data/` contained **1,033 files**: 811 CSVs, 102 PDF copies, 73 Markdown documents, 30 page images, 10 Python scripts, 4 JSON files, 2 serialized model artifacts, and 1 text report. The 811 CSVs were structurally profiled; 798 already had a prior screening entry and 13 additional CSVs were not in that screen. Existing PDF screening covered all 102 Indian-archive PDF paths. I reused it rather than rereading every page.

The 102 PDF paths contain **67 unique SHA-256 contents**. Exact-copy analysis found 30 duplicate PDF groups with 35 extra copies. For CSVs, 811 files contain 623 unique hashes, 114 duplicate groups, and 188 extra copies. The current project catalog has 1,023 entries versus the 1,033 existing files in the Indian data folder; it misses 10 files (the prior recent-audit outputs and the catalog file itself). A catalog addendum is included here; the existing catalog was not changed.

The latest prior inventory has 23 data artifacts. Grouping source copies and derived views by subject yields **13 potentially useful data families**: national accident series; state accident series; subsidiary/company source vintages; policy-filtered subsidiary target; mine-year accidents; selected fatal-event records; production; employment/man-shifts; operating-mine counts; Star Rating; machinery dangerous occurrences; mechanized roof-drilling equipment; and narrative safety controls. These are not 13 independent datasets. Several are overlapping versions or descriptive-only candidates.

**No genuinely new source table was extracted in this audit.** The worthwhile machinery-related extractions already exist in the prior predictor-screening package, so a new copy would be redundant. The current package links to them and records their caveats. No new 2021–2025 observations became eligible for the primary subsidiary target.

## Inventory and source-document findings

The full file-level index is `complete_dataset_inventory.csv`; it records path, type, size, hashes where calculated, CSV rows/columns/blank cells, period clues, grain, verification caveats, and usage lineage. The document/table index is `source_document_table_index.csv`.

- The Indian archive has 102 PDF copies and 67 unique binary contents. **17 paths representing 12 unique contents have no extractable embedded text** in the prior screen. Those documents need OCR or visual review before a keyword search can establish whether they contain usable tables.
- Sixteen research-paper PDFs were cataloged as literature only. No non-Indian paper dataset was imported into the final research data.
- The existing `project_file_catalog.csv` has 1,023 rows and is short by 10 entries against the pre-audit folder census. The supplement here preserves that catalog rather than rewriting it.
- Exact file duplicates are documented separately from different source editions. Different report editions can publish different values and remain separate even when they cover the same year.

### Source-table verification count

No table was newly extracted or newly verified during this audit (**0 new extractions; 0 new source-page rechecks**). Prior project reports explicitly document visual/manual checks for **9 named table/annexure units**: DGMS SANKET Table 2.6; two Ministry of Coal 2013–14 roof-drilling tables; the Q181 multi-page mine-wise table; Q181 annual and grand totals; Ministry 2025–26 Tables 3 and 4; and the Q4211 state annexure. These are carried-forward checks, not rechecks in this task.

Separately, the row-level source decision ledger contains **59 distinct document/table/printed-page/PDF-page locator combinations** with a direct-verification status. These are citation locators, not 59 unique tables; they overlap the named units above. The project does not have a normalized global table-verification counter, so these counts must not be added together or presented as a count of every table in every PDF.

## Highest-value existing data

| Dataset family | Current evidence | Responsible use and limitation |
|---|---|---|
| Subsidiary historical outcomes | 252 source-vintage observations in the 1999–2025 source ledger; a separate 153-row 2000–2016 panel; policy target v1 has 110 eligible subsidiary-year fatal-accident outcomes through 2020, with gaps. | Preserve source editions. Historical conflicts/revisions remain. CIL aggregate rows are controls, not a ninth subsidiary. |
| Mine-year accidents | Lok Sabha Q181 has 502 listed mine-year rows for 2020–2024 and five distinct measures. | Prior report records page-batch visual checks and annual/grand-total reconciliation. 2024 is provisional; 10 name flags remain; document does not establish a complete operating-mine roster. Listed zero cells are explicit source values; absent mine rows are unknown. |
| Mixed expanded safety table | 155 rows × 19 columns, 2007–2024, with mixed entity levels; 2012 absent. Its timestamped backup has 137 rows, all exact subsets of the current file, plus 18 current-only rows. | Exploratory lookup only after separating grains/measures. Do not use as a flat training panel. |
| Production | 77 entity/FY rows, 2018–19 to 2024–25; eight CIL subsidiaries appear in all seven years. An identical 77-row copy exists under `expanded_collection/`. | Financial-year series. FY2024–25 is provisional Apr–Dec 2024. The source candidate lacks publication dates and official URLs at row level; do not join automatically to calendar-year outcomes. |
| Employment and man-shifts | DGMS Statistics of Mines 2015 Statements 1.3 and 1.5: 18 rows (eight subsidiaries plus CIL control × two measures). | One year only; report warns returns may be late or absent. No annual exposure panel. |
| Operating mine counts | DGMS Annual Report 2024 Table 13: four group-level rows; CIL 375, total 542. | Provisional, after the reference year, no subsidiary roster. Existing audit notes report prose saying 500; 500-versus-542 remains unresolved. |
| Star Rating | 1,099 raw rows across five discontinuous FY labels; two CSVs have identical row matrices. | Not normalized; stable identities, publication timing, and possible accident-outcome leakage remain unresolved. Not a ready predictor. |
| Machinery dangerous occurrences | DGMS SANKET Table 2.6: 30 values for three machinery/winding cause categories, 2013–2022. | Visually transcribed in earlier audit, with printed annual table totals checked. National cause counts are not maintenance logs or mine-level failure predictors; report published in 2024. |
| Mechanized roof drilling | Ministry of Coal 2013–14 snapshot: 77 cells, six subsidiary rows plus CIL aggregate. | Visually transcribed earlier; dashes preserved; NCL/NEC absent; component and aggregate sums conflict. Descriptive snapshot only. |
| Fatal-event narratives and safety controls | Existing selected event candidates and report narratives. | Not a complete census, not a measured mine-year predictor panel. Do not treat selected fatal events or narrative mentions as all incidents or implemented controls. |

The detailed source quality and verification decisions are in `dataset_quality_and_verification_register.csv`; predictor coverage and point-in-time limitations are in `predictor_readiness_register.csv`.

## Recent records, 2021–2025

Recent records are linked through `recent_records_2021_2025.csv` and retained in separate grain-specific files. They are not merged into one observation table.

- **Subsidiary/CIL source evidence:** 168 fatal-accident source records are preserved in the prior predictor audit, including repeated report editions and aggregate controls. The separate 40-row subsidiary-year eligibility matrix has **0 eligible primary outcomes** for 2021–2025.
  - 2021: partial-year Ministry values, later full-year-as-reported Ministry values, and provisional DGMS SANKET values. Conflicts persist for BCCL, CCL, ECL and MCL; NEC is explicit zero in Ministry but unlisted by DGMS. Agreements for some subsidiaries do not independently establish finality.
  - 2022: the inherited candidate has a confirmed year/column mapping error and is excluded. Other source vintages are retained; CCL differs and NEC has explicit-zero versus unlisted evidence.
  - 2023: full-year-as-reported Ministry observations exist, but remain subject to reconciliation; no edition is automatically selected.
  - 2024: the Ministry 2025–26 report has a full-calendar-year Table 4; subsidiary fatal-accident values sum to CIL's 22. The table is still subject to DGMS reconciliation. The earlier through-November table and the inherited extraction are preserved as separate vintages.
  - 2025: Ministry values through November total 25 CIL fatal accidents and are subject to reconciliation. A Standing Committee table indexed in an existing report gives 27, but its exact cutoff/finality and rendered page are unverified; do not call it a same-period conflict until that is resolved.
- **Mine level:** 399 Q181 listed mine-year rows for 2021–2024 (121, 114, 86, 78). These are suitable for carefully labeled descriptive analysis of listed records, not a complete risk population. 2024 is provisional. The source has no 2025 mine-level records and does not establish that all operating mines are listed.
- **National level:** 12 2021–2025 source-vintage rows are retained separately; the 2025 national values are provisional.
- **State level:** 40 Q4211 fatal-accident rows cover listed state-year combinations from 2022–2025. The answer was issued in March 2026; unlisted state-years are not zero. State and national values are different aggregation levels and are not reconciled by addition here.

## Predictor factors: what exists and what is missing

**Some Indian evidence exists:** prior-year fatal accidents (sparse target history), subsidiary financial-year production, one-year workforce/man-shifts, one-year group mine counts, national dangerous-occurrence causes, one-year roof-drilling equipment counts, raw Star Rating rows, and mine-level outcomes for listed Q181 rows.

**Major gaps remain:** repeated subsidiary-year workforce/man-shifts; complete subsidiary-year operating mine counts; a complete mine roster including non-event mines; stable mine identifiers across years; equipment maintenance/failure and outage logs; structured Indian mine-level inspection/violation records; repeated measured geological/environmental conditions; and publication/as-of dates for many predictors. Safety rates are outcome-derived and can leak the target. Financial-year production cannot be treated as a calendar-year lag without a predeclared alignment rule.

## Application and model lineage

- `ml/india_pipeline.py` is a separate Indian-only company-level research pipeline and references Indian company/source files. It was inspected but not run.
- `backend/india_app.py` is a separate Indian prototype. It reads the policy-filtered fatal-accident target and existing Indian hindcast artifacts; its current forecast endpoint rejects current-year forecasts and limits exploratory hindcast years to 2007–2009.
- The default legacy `backend/app/main.py`, frontend pages, and `ml/preprocessing/data_loader.py` / `data_integrator.py` still reference the `data/raw/` MSHA files and legacy `data/processed/` outputs. The 29 legacy raw/processed/sample/model-result files were identified by path and code lineage, not read or used. They remain untouched and are prohibited for the final Indian-only dataset, training, validation, evaluation, comparisons, or reported results.

Therefore the repository is **not yet end-to-end Indian-only in its default application path**. This audit did not change the application or its model inputs.

## Research readiness decision

The evidence supports source-aware descriptive analysis and a limited retrospective company-level hindcast demonstration using the existing eligible data, with explicit coverage and source caveats. It does **not** support a robust prospective or generalizable chronological forecasting claim with the current predictors. The target is sparse; recent subsidiary outcomes are not yet eligible; exposure variables are not a temporally aligned panel; and predictor publication dates are missing. The 87 adjacent-year pairs in the latest audit are retrospective pairs, not proven point-in-time features.

### Recommended next action

Keep the policy-eligible Indian target and grain-separated source archive frozen. Before making any prediction claim, complete a narrowly scoped point-in-time audit for the exact historical hindcast years used by the Indian prototype: verify each lag value's publication date and each target's source status, then document the small sample size and comparison baseline. Treat the 2021–2025 source issues and missing exposure panel as explicit study limitations; do not expand the model input by substituting foreign data or imputing missing mines/years.

## Preservation and limits

Only this new audit folder was created. Existing datasets, source PDFs, backups, reports, code, model outputs, application files, and Git state were not edited. No data were downloaded, no PDFs were newly extracted, and no model or pipeline was run. Some PDF files lack searchable text; many prior extracted tables have only candidate or inherited verification; not every PDF page or every Markdown report was reread in this audit. Exact bibliographic uniqueness is not fully normalized: 67 is a count of unique PDF file contents, not necessarily 67 distinct publication titles.

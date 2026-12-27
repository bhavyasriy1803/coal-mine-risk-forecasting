# Indian-only MineSight data inventory

**Audit date:** 2026-10-26  
**Scope:** Existing Indian coal-safety datasets, source ledgers, extracted tables, reports and source files visible in the project. This is an inventory and source-of-truth plan, not a new extraction, merged dataset, or modeling pipeline. The companion CSV records dataset families, dimensions, levels, measures, source status, risks and pipeline-reference status.

## Executive summary

The project has useful Indian data, but it is **not yet a single analysis-ready panel**. The strongest mine-year artifact is the 502-row Lok Sabha Question 181 extraction for 2020–2024. Its extraction report documents visual page checks and reconciliation to source totals; the 2024 values are explicitly provisional and the source does not prove that every operating mine is listed. Historical company data provide longer coverage, but competing official publication vintages remain for several years. The 155-row expanded file mixes organization levels and contains a 2012 gap. The 1999–2025 expansion preserves many source observations and conflicts, but much of 2000–2023 is inherited from earlier tables rather than fully reverified.

A scan for references to Indian dataset paths in `run_pipeline.py`, `ml`, `backend`, and `frontend` found none. This is a path-reference scan only; no application or modeling code was run. Accordingly, no existing pipeline use of these Indian datasets was established.

## Dataset inventory by level

| Data product | Actual coverage and size | Level / measures | Verification and limitations |
|---|---|---|---|
| `mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv` | 502 rows × 13 columns; 2020–2024 | Mine × state × year; five distinct measures: fatal accidents, fatalities, serious injuries associated with fatal accidents, serious accidents, and serious injuries associated with serious accidents | Full extraction report says source pp. 4–17 were checked visually, each batch reviewed, all five annual totals and five-year grand totals reconciled. 2024 is provisional. Ten name-review rows in five groups; Jhilimili, Jamuna 1&2 and Muraidih variants have documented cross-year links; Kalyan Khani same-year duplicate candidate unresolved. The source does not establish a complete mine roster; absent mines are unknown, not zero. See extraction and name-review reports. |
| `historical_company_safety/historical_company_safety_2000_2016.csv` | 153 rows × 13 columns; full 2000–2016 grid, 9 entities/year | Eight CIL subsidiaries plus CIL aggregate; fatal accidents, fatalities, serious accidents, serious injuries | Source locators exist but prior audit found page-reference errors and major value conflicts; not all values independently verified. Its companion `historical_company_safety_source_ledger.csv` is a duplicate copy, not independent corroboration. |
| `historical_company_safety/expansion_1999_2025/historical_company_safety_reconciled_1999_2025.csv` | 243 rows × 12 columns; 1999–2025, 9 entities/year | Subsidiary rows plus CIL aggregate; four core measures and source-selection status | Longest company panel assembled. Companion source-observation ledger (252 × 25), coverage matrix (252 × 24), 8-row discrepancy ledger and 27-row annual coverage summary retain source vintages. Many 2000–2023 observations are inherited, not individually reverified. `_v2` copies also exist and should not be treated as independent evidence. |
| `expanded_collection/expanded_indian_safety_data.csv` | 155 rows × 19 columns; 2007–2024, missing 2012 | Mixed subsidiaries, company aggregates (CIL, SCCL, NLCIL), and national rows; core counts, rates, production/workforce/mine-category fields | Update report documents 18 added 2020–21 records (8 subsidiaries + CIL aggregate each year), cross-checked against two MoC vintages. Still mixed-grain, and 155/155 production and workforce entries are blank. Outcome/other blanks exist. Backup is a distinct pre-update 137-row snapshot; never stack it with the updated file. |
| `indian_coal_safety_data.csv` | 42 rows × 16; 2013–2025 | National and company/subsidiary-like rows mixed; outcomes, production, fatality rate, workforce fields | 30 blank cells in each of the four outcome columns. “All Mines India (Coal+Non-Coal)” scope is not supported by the SANKET source reviewed; it appears to be coal-only and overlaps coal totals elsewhere. 2025 entries include partial-year status. Requires row-level provenance review. |
| `expanded_collection/star_rating_mine_level.csv` | 1,099 rows × 4; FY 2018–19, 2019–20, 2022–23, 2023–24, 2024–25 | Mine rating results/raw source fragments, not accident outcomes | Selected fiscal-year results; missing intervening cycles; not a complete operating mine-year roster. Useful only as a cautious mine-name/context crosswalk, not as zero-accident evidence. |
| `expanded_collection/coal_production_by_entity_year.csv` | 77 rows × 9; FY 2018–19 to 2024–25 | Company/subsidiary and India Total production, Mt | Potential exposure denominator only at organizational level. Align fiscal/calendar periods and source status before rate calculation; not mine-level exposure. |
| `expanded_collection/sanket_causes_by_year.csv` | 180 rows × 4 | Cause × year aggregate occurrences | Aggregate cause counts, not mine-year observations or a fatal-event census. Validate year/cause keys and table scope before use. |
| `sanket_table_p19_t0.csv`, `sanket_table_p20_t0.csv`, related `sanket_table_*` | Fragment extracts; p19 and p20 files each have 10 data rows | DGMS SANKET national annual tables and other extracted report fragments | Overlaps annual figures reported elsewhere. Treat each fragment as a transcription artifact tied to its source PDF page/table, not an independent record. Some extracted tables have malformed/blank headers. |
| `mine_level/extraction_test/lok_sabha_q181_sample_20261026.csv` | 13 rows × 10 | Mine-year sample, same Q181 source | Earlier extraction test only; it overlaps the complete 502-row extraction. Do not append the sample to the full file. |

The CSV inventory also records source catalogues, backup, audit/research reports, raw Question 181 PDF and groups of extracted table fragments. The project contains many page-level extraction artifacts; they are not all canonical datasets. Source URLs, publication dates, exact page/table locators, and verification states should be taken from the linked source ledger/report for each row. Where the local inventory does not establish an item, it is marked unverified rather than inferred.

## Source documents and source-ledger families

- **Lok Sabha Question 181 Annexure I**, dated 12 March 2025, official PDF: [sansad.in annexure](https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals). Mine/state/year records span printed pp. 4–17; annual totals are published separately and a 2024 provisional note applies. The local unchanged source copy and SHA-256 are documented in `mine_level/lok_sabha_q181_full_extraction_report_20261026.md`.
- **DGMS SANKET, _Key Evaluation of Trends in Coal Mine Accidents 2016–2022_ (2024)**: [official DGMS PDF](https://www.dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf). National trend/cause tables overlap later parliamentary and ministry series. It is not a mine-year census.
- **DGMS Annual Reports and Statistics of Mines in India, Volume I (Coal)**: local historical-source research identifies company-wise series from 1999 (DGMS Annual Report 2006, Tables 2.8–2.9), national annual observations and selected fatal-event material. Official links/page detail and known unresolved leads are catalogued in `full_historical_coverage_research_report.md`, `historical_data_source_research_report_20261026.md`, and `historical_mine_level_source_verification_20261026.md`. These products have different units and should not be concatenated.
- **Ministry of Coal annual reports**: local PDFs and extracted tables cover multiple vintages, including Annual Reports 2022–23, 2024–25 and 2025–26. The 2022–23 safety tables on printed p.195 (Tables 4–5) support the 2020–21 subsidiary update; 2021–22 p.177 cross-checks those values. The 2024–25 and 2025–26 reports create competing 2024/2025 company vintages.
- **Parliamentary answers and committee reports**: 2024–2026 publications provide later totals/revisions and partial-period reporting. Exact source references and verification limits are in the recent follow-up report and discrepancy register.
- **Star Rating portal reports**: mine-level names and rating information for selected financial years; useful contextual identifiers, but neither accident outcome records nor proof of a complete operating roster.

## Overlap and independence

1. **CIL aggregate and subsidiaries:** the CIL row is generally the aggregate of eight subsidiary rows. Never count both as nine independent organizational observations in one training set. Compare CIL against subsidiary sums as a validation check only, preserving a mismatch if published.
2. **Mine rows and national totals:** Question 181 mine-level rows roll up to its published state/annual totals. These are the same underlying outcomes at different levels, not extra independent examples.
3. **Company panels across files:** the 2000–2016 panel, 1999–2025 reconciled file and expanded mixed dataset overlap years/entities. The latter two may select or repeat source vintages. Do not concatenate them as independent rows.
4. **SANKET, Ministry and parliamentary totals:** overlapping years can refer to the same accidents with different publication dates, scope, cutoffs, definitions or revisions. Preserve each source observation with its vintage; do not average or silently overwrite.
5. **Q181 sample and full extract:** 13-row sample is a validation artifact and is wholly contained in the complete extraction’s scope; do not append.
6. **Extracted page tables:** page-level CSVs can duplicate an annual report table from another extraction or repeat tables across report years. They are source artifacts, not additional observations unless a page/table has been identified and its values checked.

## Known discrepancy register (summary)

| Topic | Competing published/project values | Current assessment |
|---|---|---|
| 2005 CIL serious accidents | CIL 304 vs subsidiary sum 305; DGMS table versions also differ on NEC | Unresolved one-count source/version discrepancy. Preserve both source forms. |
| 2010 | MoC AR 2010–11: 77/95/165/183; MoC AR 2011–12: 75/93/187/206; DGMS AR 2012: 75/94/189/208 (FA/fatalities/SA/serious injuries) | Publication-vintage disagreement; do not select a universal corrected value without source-resolution documentation. |
| 2011 | MoC: 55/56/173/187; DGMS: 50/52/234/252 | Large source disagreement, including likely reporting/definition or transcription/revision differences; unresolved in prior audit. |
| 2015 CIL | MoC AR 2015–16: 37/37/134/141; later AR 2017–18: 38/38/132/140 | Conflicting reported vintage; retain both. |
| 2016 CIL fatalities | Earlier MoC table 56 vs later MoC tables 61; ECL 26 vs 31 explains the difference | Later vintages repeat 61 but no formal revision note located; treat as published revision candidate, not fully explained. |
| 2024 CIL | Expanded file: 17/19/26/32; MoC AR 2024–25 through Nov: 22/24/28/34; MoC AR 2025–26 full-year comparator: 22/25/31/37 | Existing expanded entry conflicts with directly inspected Ministry tables. The competing cutoff and vintages must remain explicit. |
| 2024 national | Q181: 42 fatal accidents / 53 fatalities (mine rows sum; Q181 says provisional); 4 Feb 2026 parliamentary reply: 38/49 | Later revision/comparator lacks a formal reconciliation note; retain both source vintages. Q181 also reports serious accidents, so measure coverage differs. |
| 2025 CIL | MoC AR 2025–26 through November: 25/32/26/29; earlier expansion report had 25/34/26/34 and was corrected; Standing Committee indexed table: 27/35/28/31, not visually rendered in prior review | Cutoff/finality unresolved for the committee table; do not report a definitive final annual CIL 2025 series from these values. |
| 2025 national | Parliamentary answer: 44 fatal accidents / 54 fatalities, provisional | Provisional and incomplete for other measures; not a final national annual series. |

Measure order in the slash-separated company values is **fatal accidents / fatalities / serious accidents / serious injuries**. Serious injuries may include persons injured in fatal accidents in some DGMS series, so they are not necessarily mutually exclusive with fatalities. Read each source’s definition before deriving totals.

## Prediction data still not established

- **Complete operating mine-year roster**, including mine openings/closures, ownership, type, state, and years with explicitly reported zero outcomes. Current Question 181 data lists mines with reported incidents but does not establish roster completeness. Star-rating lists are selected fiscal years and have a different purpose.
- **Mine-level exposure denominators**, such as worker-hours, man-shifts, workforce, production, or operating days, aligned to each mine and the outcome period. Company production cannot be used as mine exposure.
- **Pre-period predictors** with clear availability dates (e.g. prior-year production, workforce, mine type, method, depth, safety inspections/violations, and prior safety history) and provenance. No systematic mine-year feature table is established.
- A formally defined prediction target and horizon (e.g. any fatal accident next calendar year versus count/rate), explicit outcome period, and rules for source revisions and provisional targets.
- Stable mine IDs or adjudicated name crosswalks. Several cross-year mappings are supported, but the same-year Kalyan Khani duplicate candidate is unresolved.
- Coverage and censoring logic. Missing mine row cannot mean zero unless a complete roster and source definition confirm zero reporting.

## Recommended next actions

1. Freeze raw source vintages and maintain source IDs, publication dates, page/table, extraction method and checksum in an append-only source ledger.
2. Resolve the company-level discrepancies by locating/visually reviewing exact official table pages and recording each publication vintage; do not overwrite prior candidates.
3. Decide the thesis unit of analysis. For mine-risk prediction, keep the Q181 mine-level table separate from subsidiary and national totals and first establish roster/exposure availability.
4. Build a documented mine identity crosswalk with confidence and evidence fields; retain source names and unresolved duplicates.
5. Only after these steps define a mine-year modeling frame and missingness rules. Do not train yet.

## Existing file preservation

Only the three new outputs in this audit folder were created for this task. Existing datasets, backups, reports, extracted source PDFs, scripts, models and application files were not edited, renamed, moved or deleted. No data were downloaded, and no modeling pipeline was run.

# Indian Coal Safety Data Expansion and Source Audit

**Audit date:** 26 October 2026  
**Project:** MineSight  
**Scope:** Free official Indian sources and existing project material. No foreign mine data or paid source was used. No model or application code was run.

## Executive summary

This package assembles separate **candidate** tables from existing project sources and directly inspected official DGMS/Parliament sources. It is not a final reconciled training dataset.

- A national-coal source-vintage table has 50 source observations across every year in the envelope 1990–2025. It preserves parallel report vintages. This does **not** mean every year has all four measures: fatalities are missing for 2012–2019 in the assembled sources, and serious-injury totals are not in the 2025 parliamentary annual table.
- A subsidiary candidate contains 216 rows for eight CIL subsidiaries, 1999–2025. It excludes CIL aggregate rows. Only 8 rows are marked `verified_single_source` in the inherited source file; 191 are inherited and not independently rechecked in this task, 16 are partial-period rows, and one carries an unresolved conflict.
- The mine candidate is a copy of the existing 502-row 2020–2024 Lok Sabha extraction. It has no complete operating-mine panel and cannot provide defensible zero-accident mine-years. Ten mine-name review flags remain.
- Exposure/operational sources exist at different levels and periods: 77 company/FY production rows (2018–19–2024–25), 11 sparse national workforce/production benchmark years from DGMS, 2024 provisional company-group operating-mine counts, and 1,099 raw Star Rating extraction rows across five non-contiguous FY labels. These are separate tables and are not joined to safety outcomes here.

**Decision:** historical expansion is materially improved as a source inventory and candidate collection, but it is **not ready for training**. Primary-source page-image review and source-vintage reconciliation remain necessary. No value was interpolated or inferred from absent rows.

As of 26 October 2026, the latest national annual outcome located is 2025, reported provisionally by Parliament. The latest Ministry company table is only through November 2025. No complete 2026 annual outcome can yet exist because the calendar year is still in progress; individual incident alerts are not a year-to-date accident census.

## Candidate data package

| File | Rows | Coverage / level | Verification and limitations |
|---|---:|---|---|
| `A_national_coal_safety_source_observations.csv` | 50 | National coal source-vintage observations, year envelope 1990–2025 | 138 populated count cells plus 28 populated rate cells were transcribed from official searchable PDF/answer text. Multiple source-vintage rows are intentional. Six count cells are blank where the source did not provide the measure or year. No page-image review in this task. |
| `B_cil_subsidiary_candidate_1999_2025.csv` | 216 | 8 CIL subsidiaries × 27 years, 1999–2025 | No entity-year duplicate; CIL aggregate excluded. 8 rows are marked single-source verified in inherited provenance; 191 inherited, 16 partial-period, 1 unresolved conflict. One serious-accident value and one source ID are blank. |
| `B_subsidiary_source_observations_1999_2025.csv` | 252 | All retained source observations, including CIL aggregate and competing vintages | Provenance ledger copy. Do not treat as one row per entity-year; source-vintage duplicates are deliberate. |
| `B_source_discrepancy_and_revision_ledger.csv` | 8 | Existing discrepancy register copy | Preserves prior findings for 2005, 2010, 2011, 2015, 2016, 2024 and 2025. Additions and clarifications appear below. |
| `C_mine_year_accident_candidate_2020_2024.csv` | 502 | Mine/state/year rows, 2020–2024 | Copied without transformation. Source extraction report documents 502/502 visually reviewed and annual/grand total reconciliation. The source does not establish all operating mines or zero-event rows. Ten name-review flags remain. |
| `D1_company_fiscal_year_production_candidate_2018_19_2024_25.csv` | 77 | Entity/FY production, 2018–19–2024–25 | Copied unchanged from existing project file. It includes aggregate and subsidiary entities; keep entity level explicit and do not mix fiscal-year production with calendar-year safety counts without a documented alignment. |
| `D2_dgms_national_employment_production_benchmarks.csv` | 11 | National coal benchmark years 1951, 1961, 1971, 1981, 1991, 2001, 2011, 2021–2024 | Direct transcription of DGMS AR2024 Table 15. It is sparse, not annual coverage. 2024 is provisional. Employment/output are not mine- or subsidiary-level features. |
| `D3_operating_mine_counts_and_production_2024.csv` | 4 | CIL, SCCL, Others, and total for 2024 | Direct transcription of DGMS AR2024 Table 13; provisional. This is grouped mine-count/production data, not a named mine roster. DGMS report text says 500 operating mines while Table 13 totals 542; unresolved internal discrepancy. |
| `D4_star_rating_raw_mine_candidate.csv` | 1,099 | Raw mine-related Star Rating table rows for 2018–19, 2019–20, 2022–23, 2023–24, 2024–25 | Copied as-is. `raw_data` is unnormalized text; the periods are discontinuous and the file is not a consistent annual accident-outcome panel. |

The generation script is `build_candidates.py`. It reads existing project files and writes only this new folder. Candidate files are not merged across aggregation levels.

## Source inventory and observed coverage

The row-level inventory is `official_indian_source_inventory.csv`. It lists DGMS annual reports 2005–2014, Ministry of Coal annual reports 2009–10 through 2025–26, and relevant DGMS, parliamentary, CIL, production and Star Rating sources. A catalogue listing proves a report is available; it does not prove its tables were extracted or verified. For reports not inspected in this task, table/year coverage remains report-specific and marked unverified.

### Directly inspected source tables

| Source | Exact tables/pages | Findings used |
|---|---|---|
| DGMS, *Annual Report 2005* — [official PDF](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2005.pdf) | Tables 17–18, printed pp. 12–13 (PDF pp. 13–14) | National coal fatal accidents/fatalities from 1991–2005 (with sparse earlier benchmark points), and serious accidents/serious injuries 1990–2005. 2005 rows are provisional. |
| DGMS, *Annual Report 2011* — [official PDF](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2011636047836071159547-11.pdf) | Tables 17–18, printed pp. 10–11 (PDF pp. 11–12) | National coal fatal accidents/fatalities and serious accidents/injuries, 2001–2011; 2011 is provisional in Table 17, and 2009–2011 are marked provisional in Table 18. This vintage conflicts with the 2005 report for 2005 and with earlier project figures for 2010–2011. |
| DGMS, *Annual Report 2024* — [official PDF](https://dgms.gov.in/writereaddata/UploadFile/AR_2024_Final_16122025.pdf), [DGMS annual-report library](https://www.dgms.gov.in/UserView/index?mid=1651) | Tables 17–18, printed pp. 18–19 (PDF pp. 19–20); Table 19, printed p. 20 (PDF p. 21); Tables 20–21, printed pp. 21–22 (PDF pp. 22–23); Table 13 printed p. 16; Table 15 printed p. 17 | Table 19 gives fatal and serious accident counts and rates in 2011–2024. Tables 17, 18, 20 and 21 provide fatality/injury counts for subsets/periods. Serious-injury counts include people injured in fatal accidents. Latest 2024 data is provisional. Table 15 has sparse employment/output points, not continuous annual features. Table 13 gives grouped operating-mine counts and production. |
| Rajya Sabha Starred Question 99, answered 9 Feb 2026 — [official annexure](https://sansad.in/getFile/annex/270/AS99_AZkXv8.pdf?source=pqars) | Statement, PDF p. 1 | National coal 2022–2025 fatal accidents, fatalities and serious accidents; 2025 is provisional. It does not provide annual serious-injury totals. |
| Lok Sabha Starred Question 181, answered 12 Mar 2025 — [official annexure](https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals) | Annual totals p. 2; mine tables printed pp. 4–17; grand totals p. 17 | 502 mine/state/year rows, 2020–2024, five distinct accident measures. Existing report documents visual validation and reconciliation. 2024 is provisional; completeness of the mine roster is not established. |
| Ministry of Coal, *Annual Report 2025–26*, Chapter 14 — [official chapter PDF](https://coal.gov.in/sites/default/files/2026-02/chap14AnnualReport2026en.pdf), [catalogue](https://coal.gov.in/index.php/public-information/reports/annual-reports/annual-report-2025-26) | Safety tables printed pp. 186–188; 2025 columns through Nov 2025 | CIL/subsidiary accident tables extend through November 2025, not a full year. Company aggregate and subsidiaries have unresolved arithmetic/reconciliation issues in the existing ledger. |
| DGMS, *SANKET: Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016–2022* — [official PDF](https://www.dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf) | Tables/case analyses vary by section | Useful national/cause/event source, but selected narratives are not a complete mine-year roster. Existing SANKET extracts are not revalidated as a full series here. |
| Coal Controller Organization, *Star Rating of Coal Mine* results — [official results page](https://coalcontroller.gov.in/results) | Results posted by base/reporting year; existing project raw table covers five non-contiguous years | Mine-wise performance ratings and source-table indicators, not a uniform accident-outcome dataset. Official PDFs exist locally for the selected years listed in the inventory. |

DGMS’s [official annual-report library](https://www.dgms.gov.in/UserView/index?mid=1651) lists reports for 2005–2014 and 2024. It is the source lead for the reports not yet inspected here. Existing local Ministry chapter PDFs are in `indian_coal_safety_data/expanded_collection/downloads/`; project source files are not proof that every report cell was checked.

## Coverage by data category

| Category | Earliest/latest in candidate materials | Continuity and modeling status |
|---|---|---|
| National coal fatal accidents | Candidate source-year envelope 1991–2025; 1990 is absent for fatal accidents | A fatal-accident count is available for every year 1991–2025 in the assembled source observations, but several years have multiple report vintages. Source values have not been reconciled across vintages. 2025 is provisional. |
| National coal fatalities | Sparse 1991–2025, source-dependent | Not complete annually: DGMS AR2005/2011 provide annual counts through 2011; DGMS AR2024 provides selected years including 2020–2024; Rajya Sabha Q99 supplies 2022–2025. Missing source-year cells remain blank. |
| National serious accidents | 1990–2025 in at least one source observation each year | The 1990 point is only serious measures; the series from 2011 onward is supported by DGMS AR2024 Table 18/19 and Parliament through 2025. Multiple vintages and definition/revision differences remain. |
| National serious injuries | 1990–2024, with gaps/vintages; unavailable in Q99 for 2025 | Serious-injury values may include persons injured in fatal accidents. Definitions must be preserved by source. |
| CIL subsidiaries | Candidate 1999–2025, 8 entities | Full year/entity grid in candidate file, but a full grid is not the same as verified values. 191/216 rows inherited; 16 partial-period rows; 1 unresolved conflict. CIL aggregate is excluded from candidate panel and retained in separate source ledger. |
| Mine-year | 2020–2024; 502 listed records | Accident-reported cases only, not a complete mine-year universe. No reliable zeros or stable all-years mine IDs. |
| Operating mine roster/counts | Company/group counts for 2024 only in directly inspected DGMS table | Table 13 groups mines by operator and mining method; it does not identify all mines and has an internal 500-versus-542 total conflict. |
| Production | Company/entity fiscal-year values 2018–19–2024–25; sparse national historical benchmark years through 2024 | Different period and grain from calendar-year company accident tables. DGMS AR2024 Table 15 series is not continuous. |
| Workforce/exposure | National coal average daily employment benchmark years 1951–2011 and 2021–2024 | Sparse total/place-level exposure only. No consistent mine-year or subsidiary-year man-shifts/workforce panel was established. |
| Star Rating/safety context | 5 non-contiguous FY labels, 2018–19 through 2024–25 | Raw extracted table entries; not a normalized annual feature table and not an accident target. |
| Fatal-accident event records | Selected annual reports and DGMS event narratives; varied years | Event/case material, not complete event census. Do not infer yearly zero events from absence. |

## Discrepancy and reporting register

The copied full register is `B_source_discrepancy_and_revision_ledger.csv`. The following are priority issues visible in the assembled evidence:

| Period | Conflict / limitation | Status |
|---|---|---|
| 2005 national | DGMS AR2005 reports fatal accidents/fatalities 99/120 and serious accidents/injuries 985/1,017, marked provisional. DGMS AR2011 reports 96/117 and 1,106/1,138 for 2005. | Competing official vintages retained; no correction notice or cause established. |
| 2005 CIL | Existing company audit records serious-accident CIL total 304 while subsidiary rows sum to 305; NEC differs by vintage. | Unresolved in inherited register. |
| 2010–2011 company | Ministry and DGMS tables differ for company/subsidiary counts; DGMS AR2011 national coal totals are 2010 97/118/480/511 and 2011 65/67/486/508 for fatal accidents/fatalities/serious accidents/serious injuries. The prior company audit records conflicting Ministry/DGMS vintages. | Keep source and level separate; underlying revision/scope issue unresolved. |
| 2015–2016 CIL | 2015 CIL report vintages differ (37 vs 38 fatal accidents; other measures also vary). 2016 fatalities are reported as 56 in one vintage and 61 in later reports. | No explicit correction notice located in prior audits. |
| 2021–2022 CIL subsidiaries | 2021 Ministry vintages show CIL fatal-accident totals 23 vs 27. Six candidate 2022 subsidiary values do not match the inspected annual-report table. | Unresolved; candidate rows must be source-versioned before evaluation. |
| 2024 national | DGMS AR2024 reports 38 fatal accidents and 119 serious accidents; the mine-wise Q181 extraction sums to 42 and 115, respectively. | Conflicting official sources/period vintages; both preserved. Do not average or silently select. |
| 2024 CIL | Subsidiary fatal accidents total 23 while CIL aggregate is 22 in a later Ministry table. | Unresolved internal non-reconciliation. |
| 2024 DGMS operating mines | Report prose says 500 operating coal mines; Table 13 totals 542 (375 CIL + 52 SCCL + 115 Others). | Internal contradiction in the same official report; table and prose values must both be retained until clarified. |
| 2025 | Rajya Sabha Q99 provides provisional full-year national counts of 44 fatal accidents, 54 fatalities, 118 serious accidents; Ministry company figures are through November and have subsidiary/aggregate mismatch for some measures. | Do not treat the Ministry partial period as full year. Serious-injury national total is absent from Q99. |

## Validation results and source-verification percentages

- **A national source table:** 50 source rows; 36 distinct calendar years, 1990–2025. Source-version duplicates intentionally retained. Of 144 possible count cells (4 measures × 36 source rows), 6 are blank because the corresponding measure is not available in that source row; 138 populated count values were directly transcribed from official searchable PDF/answer text. Table 19 adds 28 rate values directly read from the DGMS PDF. These are text-layer checks, not page-image verification. Thus 100% of populated A values have an official source locator, but they are not all reconciled or final.
- **B subsidiary panel:** 216 rows, 8 entities, 27 years, no duplicate subsidiary-year keys. Row status from inherited provenance: 8 `verified_single_source` (3.7%), 191 `inherited_prior_audit_not_rechecked_here` (88.4%), 16 `partial_reporting_period` (7.4%), 1 `unresolved_source_conflict` (0.5%). One serious-accident value and one selected-source ID are blank. Status describes source review, not quality of every individual measure.
- **C mine candidate:** 502 rows, no duplicate case-insensitive `(state, year, mine_name)` keys in the prior extraction validation. Core fields (state, year, mine name, five measures, page/table/status) have no blanks; optional footnote/review-note fields are blank where not applicable or not flagged. Prior report says 502/502 records and 2,510 measure cells checked visually against PDF; 10 name-review flags remain. The current task copied the CSV unchanged and did not repeat the 2,510 visual checks.
- **D1 production:** 77 rows, entity/fiscal-year values; no duplicate entity-FY key in the current check. `coal_production_mt` and other core identifiers/units are present; four optional `notes` cells are blank. It was copied unchanged here, not re-audited against all original PDFs.
- **D2:** 11 source rows, all Table 15 sparse benchmark years; 2024 provisional. No annual interpolation.
- **D3:** 4 rows including total; counts reconcile arithmetically within Table 13 (375+52+115=542), but conflict with the report prose count of 500.
- **D4:** 1,099 nonempty raw rows, five non-contiguous FY labels. A simple `(year, raw_data)` key yields 424 duplicate candidates, largely repeated empty-column/header fragments and repeated rating-category rows; this raw file has no valid observation key yet, so these are not confirmed duplicate mine observations. It is not validated as normalized features.

## Safe integration architecture

Keep separate tables keyed and versioned at their native levels:

1. `national_safety_source_observation`: reference year, measure, source document/table/page, source vintage, reporting status, value.
2. `company_safety_source_observation`: company/operator and year, source vintage, calendar/FY period, four accident measures, source locator.
3. `subsidiary_safety_source_observation`: subsidiary/year, same measure/provenance fields; CIL aggregate has a distinct entity level and is excluded from subsidiary training rows.
4. `mine_accident_record`: original mine name, state, year, five measures, source row/page, alias-review status; no synthesized non-event rows.
5. `mine_roster` and `exposure_observation`: only when official mine identifiers and complete period-specific roster/exposure evidence become available. Never create absent mine-year rows as zero.
6. `production_observation`: preserve entity and fiscal-year period. Join only under an explicit date/coverage design, with source vintage retained.
7. `source_document` and `source_observation_version`: store source URL, local file hash, publication date, table/page, retrieval date, status, and corrections. Conflicting published figures remain parallel records with a discrepancy link.

For modeling, select one aggregation level and one documented source policy per experiment. Use calendar-year outcomes with predictors known before that year. Keep national or CIL aggregates out of subsidiary rows; keep mine event records out of company panels. Preserve all source vintages so future corrections can be audited.

## Priority next work

1. Visually inspect and record printed/PDF pages of DGMS AR2005 Tables 17–18, AR2011 Tables 17–18, and AR2024 Tables 13, 15, 17–21. The current new transcriptions were checked in the official searchable PDF text but not page images.
2. Download only the DGMS annual reports needed for 2006–2014 from the official DGMS library, preserve original files and checksums, and extract year/table measures with source locators. Do not treat the catalogue listing as verification.
3. Compare every overlapping national value across DGMS report vintages and Ministry/parliamentary tables, especially 2005, 2010–2011 and 2024. Preserve all versions; look for explicit correction notes.
4. Independently verify subsidiary values for all years 1999–2025, not just known conflict years. Resolve partial years and 2025's through-November status before constructing a final company panel.
5. Resolve mine identity flags and determine whether any official source supplies a complete annual operating-mine roster with explicit zero-accident reporting. Until then, keep mine data descriptive/event-reported only.
6. Build company- and mine-level exposure tables only from sources with matching period, entity level and stable identifiers. The available 2024 DGMS mine counts are grouped totals, and production is FY company-level.
7. Only after those checks should the team freeze an analysis-ready dataset and reconsider model evaluation. This task did not train or evaluate models.

## Preservation

All new work is contained in `indian_coal_safety_data/historical_expansion_20261026/`. Existing datasets, backups, application code, models, reports outside this folder and Git state were not intentionally modified. No new source PDF was downloaded; official PDFs were inspected online, and locally existing CSV/PDF material was copied into separate candidate files only where stated above.

# Predictor availability and recent fatal-accident eligibility audit

**Audit date:** 2026-10-27  
**Scope:** Existing Indian-only MineSight data and source audits. No new source data were downloaded, no models were run, and no production model or model inputs were changed.

## Existing evidence reused

This audit reused the existing predictor audit (`predictor_availability_audit_20261027/forecast_feasibility_report.md` and its CSVs), the source screening report, source-selection policy and conflict register, the row-level source decision ledger, the 2021–2022 reconstruction, the eligible fatal-accident target v1, the DGMS 2015 exposure extract, D1/D3 exposure candidates, and the completed Lok Sabha Q181 mine-level extraction report. The 2024–2025 CIL evidence reuses `project_audit_20261026/standing_committee_2025_cil_table_review.md` and `safety_data_audit_correction_2025_cil.md`. The source files and reports were not edited; carried-forward evidence is labeled as such below.

## Executive finding

The project has authentic candidate covariates, but the available evidence does **not** establish a temporally aligned subsidiary-year forecasting panel. Subsidiary production exists for seven financial years, 2018–19 through 2024–25. The target is calendar-year; the production source rows do not retain publication/as-of dates, and the latest financial year is identified in prior work as partial through December 2024. Workforce/man-shifts are available only as a one-year 2015 DGMS snapshot. Operating-mine counts are a single 2024 company/group table with no subsidiary roster. Prior-year eligible fatal-accident outcomes yield **87 adjacent same-subsidiary year pairs**, but the target source ledger does not establish that each lag value had been published before the forecast date. These are retrospective pairs, not point-in-time-ready model rows.

The 2021–2025 evidence table preserves source vintages separately. **No subsidiary-year observation from 2021–2025 is admitted to the eligible target view by this audit.** 2021–23 retain reconciliation/provisional issues; 2024 has full-year values in a later Ministry report with a reconciliation caveat; and 2025 has a Ministry through-November snapshot plus a separate Standing Committee table whose period cutoff/finality and page rendering remain unverified.

## Predictor availability

| Candidate predictor | Existing evidence | Period and granularity | Availability and current decision |
|---|---|---|---|
| Coal production | 77 rows in the existing D1 panel: 11 entities per fiscal year, including the eight CIL subsidiaries, CIL, India Total, and SCCL (kept as a separate Indian company, not a CIL subsidiary). | FY 2018–19 through FY 2024–25; table/page locators are retained in the source rows. | Source publication/as-of dates are not established in the panel. Financial-year windows do not equal calendar-year targets; an FY ending during the target calendar year would overlap the target. The 2024–25 row is marked partial through December 2024 by the earlier audit. Not currently eligible as a point-in-time predictor. |
| Workforce | 18 DGMS records: average daily employment including contract employment and total man-shifts for eight subsidiaries plus CIL. | Calendar 2015. Statement 1.3 printed p.5/PDF p.16; Statement 1.5 printed p.8/PDF p.19. The source notes that returns may be late or absent. | Only one year; publication/as-of date not established. Same-year 2015 measures cannot be presumed available before a 2016 forecast. Not a usable panel. |
| Operating-mine counts | 4 DGMS Annual Report 2024 company/group rows; Table 13, printed p.16/PDF p.17. CIL row reports 375 operating mines; TOTAL row reports 542. | Single reference year 2024; no subsidiary-level counts or named mine roster. | Report status is provisional. Earlier project materials also contain a 500-versus-542 discrepancy; the extracted Table 13 value is 542, but the source discrepancy should be reconciled against the original report before deriving a count. Publication timing is after the reference year. Not usable as subsidiary-year predictor. |
| Prior-year fatal accidents | 87 adjacent year pairs built only where both years exist in the eligible target table. | Same subsidiary, calendar-year fatal-accident counts; no gaps were filled. Pair target years: 2000: 8, 2001: 8, 2002: 8, 2003: 8, 2004: 8, 2005: 6, 2006: 6, 2007: 7, 2008: 8, 2009: 8, 2010: 4, 2014: 3, 2015: 1, 2016: 1, 2019: 2, 2020: 1. | Historical source publication/as-of dates are unknown. Candidate lag feature only; not approved for point-in-time forecasting until availability dates and forecast origin are documented. |
| Mine characteristics / other predictors | Existing predictor audit found no complete stable mine-year panel. Star-rating data are from discontinuous financial years and lack stable mine identity; accident rates are derived from outcomes. | Discontinuous mine records; no complete operating-mine roster. | Not currently eligible. Absence of an accident row is not evidence of zero accidents. |

Row-level predictor records, source pages, periods, status, limitations and pre-forecast availability are in `predictor_observation_availability.csv`. The 87 adjacent outcome pairs are in `prior_year_safety_outcome_pairs.csv`.

## National and state fatal-accident observations (separate grains)

Existing national source-observation rows for 2021–2025 are preserved separately in `national_fatal_accident_source_observations_2021_2025.csv`, including DGMS Annual Report 2024 vintages and the 2026 Rajya Sabha Question 99 answer. These are national totals and are not subsidiary outcomes. The 2025 national values are provisional in the source evidence. State-level fatal-accident values from Lok Sabha Question 4211 are preserved in `state_fatal_accident_source_observations_2022_2025.csv`; the annexure begins at 2022 and only printed state/year records appear. Unlisted states are unavailable, not zero. The state records are not a complete national mine roster and cannot be added to national or subsidiary observations.

## Mine-level recent observations (separate grain)

The existing Lok Sabha Question 181 extraction contributes **399 listed mine-year rows for 2021–2024**: 121 (2021), 114 (2022), 86 (2023), and 78 (2024). The new `mine_level_safety_records_2021_2024.csv` preserves the original row values, all five accident measures, state, mine name, page/row locators, footnotes, and status. It is a separate mine-level table, not additional subsidiary-year observations. The prior full-extraction report records manual page-image checks, zero missing values in extracted fields, and exact reconciliation of annual fatal-accident and serious-accident counts to the source’s published totals; 2024 is explicitly provisional. This audit reuses that validation and did not re-render the PDF.

The source does not establish that every operating mine is listed or how unlisted mines are treated. Therefore, explicit numeric zeroes in listed rows remain source values, but absent mine rows are unknown. Ten mine-name review flags remain unresolved; names were not normalized or linked across years here. The annexure covers 2020–2024 only, so it supplies no 2025 mine-level observations.

## Recent fatal-accident source evidence

The evidence file contains **168 records**: 150 source-edition records from the existing row-level decision ledger, 9 previously audited full-year 2024 Ministry values (eight subsidiaries plus CIL control), and 9 2025 Standing Committee indexed-text candidates (eight subsidiaries plus CIL control). Repeated source editions are provenance records, not independent outcomes. CIL is kept as a control and is never counted as a ninth subsidiary. The 40-row eligibility grid is one row per subsidiary-year for 2021–2025; no absent record is imputed.

| Year | Source evidence retained | Decision |
|---|---|---|
| 2021 | Ministry through-November records; later Ministry full-year-as-reported vintages; DGMS SANKET provisional values. Existing reconstruction reports source agreements for NCL, SECL, and WCL; conflicts for BCCL, CCL, ECL, and MCL; NEC has Ministry explicit zero while DGMS is unlisted. | Exclude from primary targets pending reconciliation. Source agreement does not itself remove the reports’ qualifications. Do not treat inherited partial-year values as annual outcomes. |
| 2022 | Ministry partial-year and later full-year source editions plus DGMS/SANKET evidence. CCL conflict and NEC explicit-zero versus unlisted distinction are retained. | Exclude the inherited candidate because prior audit confirmed a year/column mapping error. Preserve separate full-year source values pending reconciliation. |
| 2023 | Full-year-as-reported Ministry source editions retained in the source ledger. | Exclude pending reconciliation/finality. No source vintage is automatically preferred. |
| 2024 | Ministry AR 2024–25 Table 3 through-November values and AR 2025–26 Table 4 full-calendar-year values. The latter subsidiary values sum to its printed CIL fatal-accident total of 22. Older inherited values remain a distinct extraction vintage. | Full-year source evidence exists, but is marked subject to DGMS reconciliation; not admitted as a primary target. The November snapshot is partial. |
| 2025 | Ministry AR 2025–26 Table 3 through-November values total 25 fatal accidents across subsidiaries, matching the CIL total. Standing Committee section 3.45, p.40 indexed table gives 27 across subsidiaries/CIL, but exact cutoff and finality are unknown and the page image has not been inspected. | No complete-year verified target. Keep Ministry as a partial snapshot and Committee values as period-unverified. Do not call this a direct same-period conflict until the cutoff is established. |

The MoC 2025–26 annual report’s 2024 full-year and 2025 through-November tables are at printed pp.187–188/PDF pp.21–22, official URL [Annual Report 2025–26](https://coal.gov.in/sites/default/files/2026-02/chap14AnnualReport2026en.pdf). The Standing Committee review points to [the official report PDF, p.40](https://eparlib.sansad.in/bitstream/123456789/3018994/1/18_Coal_Mines_and_Steel_18.pdf); that page is still an indexed-text candidate in the existing audit, not a visually verified source cell in this task.

## Calendar-year versus financial-year alignment

Fatal-accident outcomes are calendar-year observations; production is reported by financial year (April–March). An FY ending in March of the target year contains months inside the target year and would leak future exposure if joined to a January–December outcome forecast. A prior FY ending before the outcome year could avoid that overlap, but no alignment rule has been validated, and publication timing remains unknown. Preserve both period bases and do not automatically join them.

## Chronological forecasting decision

**The current evidence does not support a defensible chronological forecasting experiment yet.** There is no established contiguous evaluation period with complete target coverage for all eight subsidiaries and verified point-in-time predictors. The previously proposed 2017–2023 test window remains unsuitable: target coverage is sparse, 2021–23 source decisions remain qualified, and 2024–25 are full-year-but-unreconciled, partial, or period-uncertain. The 87 retrospective lag pairs are fragmented, and source availability dates are missing.

### Minimum requirements before forecasting

1. Resolve or formally retain source-vintage decisions for 2021–24; inspect the Standing Committee p.40 source page and establish its 2025 cutoff/finality and cited underlying source.
2. Capture publication dates and reporting cutoffs for both targets and predictors; define information available at each forecast origin.
3. Predeclare and substantiate a calendar/FY alignment for production, and establish a multi-year comparable subsidiary exposure panel. Verify the 2015 workforce definitions and obtain repeated years from existing official sources where available.
4. Obtain subsidiary-year operating-mine/exposure denominators if exposure-adjusted risk is claimed; group counts are insufficient.
5. Recalculate contiguous train/test coverage after those source decisions are frozen. Do not fill gaps or use a random split to compensate.

## Validation performed

- Production: 77 source rows; FY 2018–19 to FY 2024–25; 11 entities per FY, including eight CIL subsidiaries, CIL aggregate, SCCL and India Total; the period coverage table counts only the eight CIL subsidiaries.
- Production missingness/traceability: all 77 numeric values and source page/table/local PDF fields are populated; all 77 source URL fields and publication dates are absent from the candidate panel. Four original optional note cells are blank; report-level notes were retained where present.
- Production panel coverage: all eight CIL subsidiaries appear in each of seven FYs. This does not establish calendar-year alignment or point-in-time availability.
- Workforce: all 18 value and source locator fields are populated; there are no repeat years, and source return completeness is caveated.
- Workforce: 18 source rows; 9 entities × 2 measures in 2015; CIL is aggregate control.
- Operating-mine counts: 4 rows; 2024 only, four company/group categories.
- Lag pairs: 87 rows and 87 unique subsidiary-outcome-year keys.
- National evidence: 12 national source-vintage rows for 2021–2025; state Q4211 evidence: 40 listed state-year fatal-accident rows for 2022–2025. These stay separate from CIL and mine-level data.
- Mine-level recent data: 399 listed mine-year rows for 2021–2024, kept separate from company data; 2025 mine-level records are absent from this source.
- Mine-level validation reused from the completed extraction audit: 399 rows have all key/five measure values present and zero duplicate state-year-mine keys; 2024 rows are provisional. Mine absence remains unknown.
- Source duplicate check: zero duplicate complete keys across source year/entity/measure/document/table/page/value. One repeated 2024 CIL source edition is distinct by table and reporting period, and is retained.
- Recent eligibility grid: 40 rows, eight subsidiaries × five years; eligible primary subsidiary target rows: 0.
- Recent evidence: 168 rows, including repeated editions and aggregate controls. One same-year/entity/edition repeat for 2024 CIL is preserved because it refers to a different source table and period (inherited extraction versus Table 3 through November); the full key including table/page is distinct.
- Existing project files were read only; no production model, its inputs, application code, or pipeline was changed.

## Remaining uncertainty

Some source publication dates are absent from local ledgers. Production citations include source document/page but not always URL/table number. DGMS 2015 exposure is a one-year source extract, not a panel. The DGMS mine-count total discrepancy (500 vs 542) needs source-page reconciliation. The 2025 Committee table requires visual page inspection and its period definition needs confirmation. Mine-level 2021–2024 extraction is retained from the prior complete-extraction report; absent mine rows remain unknown. This audit does not claim independent visual reinspection of all carried-forward 2021–25 source cells.

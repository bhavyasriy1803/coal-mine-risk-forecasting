# Indian-only MineSight data inventory and validation report

**Version:** v1, 2026-10-27  
**Purpose:** Source-preserving inventory and readiness assessment. This package is not a single merged training table. Existing data files and audits were copied unchanged where designated; source vintages and aggregation levels remain separate.

## Executive finding

The project contains Indian coal-safety material at national, company/subsidiary, state, mine-year, selected fatal-event, and operational-feature grains. This inventory preserves the material even where it cannot enter one modelling experiment. The current policy-filtered fatal-accident target view has **110 eligible subsidiary-year observations** across sparse years 1999–2020. It has no eligible 2021–2025 rows. The evidence does **not** currently support a defensible forecasting claim: observations are sparse, the candidate future test window has very limited coverage, and consistent predictors available before the forecast year are not established.

New official evidence adds state-level 2022–2026* records and national 2025 provisional values. It also confirms that 2025 source vintages disagree. Both are preserved rather than reconciled by assumption.

## Historical reach and data grain

| Evidence | Available span found | Grain | Limits |
|---|---|---|---|
| Historical DGMS benchmarks and averages | National benchmarks include 1951; ten-year averages extend to 1901–1910 | National annual points / period averages | Early years are sparse points or averages, not annual continuous observations. Selected major fatal-event lists can reach 1901; they are event selections, not a census. |
| National annual observations | DGMS annual series runs from 1991; project source-vintage table labels 1990–2025 with measure-specific gaps; new DGMS bulletin reports 2025 | National coal | Vintages and definitions can differ; 2025 provisional. Not yet a reconciled annual series. |
| CIL subsidiary observations | 1999–2025 published source candidates | Eight subsidiaries, plus CIL aggregate and source controls in source ledgers | Candidate panels include gaps, provisional/revised values and conflicts; do not treat as verified full coverage. |
| Eligible fatal-accident view | 1999–2020 sparse eligible records, 110 rows | Subsidiary-year | Only fatal accidents. Not continuous; no eligible outcomes 2021–25. Missing keys are not zeroes. |
| Mine-year accident table | 2020–2024, 502 rows | Reported mine/state/year | Five measures retained. Q181 extraction was checked; 2024 provisional. No complete operating-mine roster or explicit zero-event mine-years. |
| State annual data | 2022–2026* | State-year | Q4211 2025 and 2026 rows provisional. 2026 cutoff is not stated. Only listed states are transcribed. |
| Exposure/context | Sparse national employment/output; company fiscal-year production 2018-19–2024-25; 2024 group mine counts; five discontinuous Star Rating FY cohorts | National/company/group/mine depending file | Calendar accident targets and fiscal-year features do not align automatically; no complete named operating mine roster. |

Historical event narratives and fatal-event records must remain a separate event dataset. Neither an event list nor a threshold-based historic disaster list establishes annual mine-year zeros.

## Newly inspected official source evidence

**DGMS Bulletin, 7 January 2026.** The original PDF is preserved at `sources/dgms_bulletin_2026-01-07.pdf` (SHA-256 `689abfeb950ef84e1b0435002d6758f5ee0b6fdc39970fb013ac993a0dfbd80e`). Rendered tables on printed pp. 4 and 6 (PDF pp. 8 and 10) were checked. For 2025, DGMS reports 44 fatal accidents, 54 fatalities, 6 serious injuries associated with fatal accidents, 118 serious accidents, and 121 persons seriously injured in serious accidents. Its 2024 comparator is 38, 49, 6, 119, and 120. The printed footnote says fatal-event injuries are excluded from the serious-accident comparison, so the two injury measures remain distinct. The bulletin section’s heading says provisional statistical information for 1 April–31 December 2025, while the comparative table labels January–December; this ambiguity is retained.

Official PDF: [DGMS Bulletin](https://www.dgms.gov.in/writereaddata/UploadFile/dgms_bulletin_07012026.pdf).

**Lok Sabha Unstarred Question 4211, answered 18 March 2026.** The unchanged official PDF is at `sources/lok_sabha_q4211_2026-03-18.pdf` (SHA-256 `df70bf9819a95c5f3ff37ecedcee2f611973731ea6195681f2d1650f82b7d716`). The annexure pages were visually checked. It states calendar-year state data for 2022–2026; 2025* and 2026* are marked provisional. The transcribed table has **47 listed state-year rows and 188 state-year-measure values** (four measures each). Its listed-state sums are: 2022 **24/28/181/190**, 2023 **38/41/117/130**, 2024 **38/49/119/126**, 2025* **42/52/118/125**, 2026* **7/7/10/10** (fatal accidents/fatalities/serious accidents/seriously injured). 2026 is an incomplete current-year observation with no cutoff date stated. A state not listed for a year has no row and is unavailable, not zero.

Official PDF: [Lok Sabha Q4211 annexure](https://sansad.in/getFile/loksabhaquestions/annex/187/AU4211_bE4P5J.pdf?source=pqals).

For 2025, DGMS and Q4211 disagree: fatal accidents 44 vs 42, fatalities 54 vs 52, and serious-injury counts 121 vs 125 (DGMS separately reports 6 injuries associated with fatal accidents). Serious accidents agree at 118. The exact period/definition explanation is unresolved; both editions remain separate. Q4211’s 2024 state sums match the DGMS annual fatal/serious accident totals in the existing audit, but this is aggregate corroboration, not mine-level linkage.

## Existing project data and overlaps

Exact copied file paths, row/column counts, blank cells, source descriptions and checksums are in `dataset_inventory.csv`; `package_manifest.csv` records each original/copy SHA-256 comparison. The inventory includes separate snapshots for national sources, subsidiary/source-vintage data, mine-year data, exposure candidates, target views, and legacy mixed-grain data. Copies are unchanged; repeated datasets are marked as overlapping editions or representations.

| Existing table | Actual structure and coverage | Status/use |
|---|---|---|
| National source observations | 50 rows, 21 columns; labeled 1990–2025 with gaps by measure | Preserve source vintages; not a complete/fully visually verified series. Sparse benchmarks back to 1951 and averages back to 1901–10 are documented in the historical coverage report, not expanded into annual rows. |
| Subsidiary source observations v2 | 252 source rows, 25 columns, 1999–2025 | Multiple publication editions and entity controls; evidence records, not independent observations. |
| Reconciled subsidiary candidate v2 | 243 rows, 12 columns; 8 subsidiaries plus 27 CIL aggregate rows | A candidate representation, not a verified final panel. Keep aggregate separate. |
| Historical 2000–2016 company CSV | 153 rows; 8 subsidiaries plus CIL aggregate × 17 years | Four separate measures; source conflicts and revisions remain. |
| Expanded 155-row CSV | 155 rows, 19 columns, 2007–2024; 2012 absent | Mixed aggregation: national, state, company/subsidiary and CIL/SCCL/NLCIL-type rows. Not a single panel. |
| Q181 mine-year CSV | 502 rows, 13 columns, 2020–2024 | Mine name/state/year, five measures; 2024 provisional; 10 mine-name review flags; missing mines cannot be read as zero. |
| Q4211 state table | 188 measure rows, 4 measures, 2022–2026* | State-level source vintage only; provisional 2025/26. |
| DGMS 2026 bulletin extraction | 10 national measure rows for 2024/25 | National provisional bulletin vintage; period-header caveat retained. |
| Company production candidate | 77 rows, FY 2018-19–2024-25 | Financial-year production, not automatically a pre-year predictor for calendar outcomes. It overlaps another project production copy. |
| DGMS exposure benchmarks | 11 sparse national rows | Employment, output, productivity; not consistent subsidiary-year exposures. |
| Mine counts and Star Rating | 4 group-level 2024 rows; 1,099 raw mine rating rows for five discontinuous FY cohorts (two overlapping representations) | Neither provides a complete named annual operating roster with historical zero outcomes. |
| Row-level source decision evidence | 2,489 source-evidence rows; four measures, 1999–2025 | Repeated per source edition. These are not unique accident observations. `source_decision_counts.csv` groups them by year, source, entity, measure and decision status. |
| Fatal target candidate grid | 216 subsidiary-year keys, 1999–2025 | Eight subsidiaries × 27 years; current v1 eligibility is joined in `fatal_target_status_by_year_entity.csv`. |
| 2021–2022 reconstruction | 80 source-edition observations | Source vintages retained; not 80 unique subsidiary-years. Nine numeric agreements do not automatically satisfy the policy; four 2021 disagreements, one 2022 CCL disagreement and DGMS-unlisted NEC remain. |

### Eligible target coverage

Current v1: **110 eligible**, **106 excluded from the eligible view**, out of 216 candidate subsidiary-years. Eligible counts by year: 1999=8, 2000=8, 2001=8, 2002=8, 2003=8, 2004=8, 2005=6, 2006=7, 2007=8, 2008=8, 2009=8, 2010=4, 2013=7, 2014=3, 2015=1, 2016=4, 2018=2, 2019=2, 2020=2. Eligible counts by entity: BCCL=10, CCL=15, ECL=12, MCL=14, NCL=15, NEC=19, SECL=13, WCL=12. Complete 8/8 eligible coverage occurs only in 1999, 2000, 2001, 2002, 2003, 2004, 2007, 2008, 2009.

The current target build report classifies the 106 exclusions as 48 source conflicts, 24 partial-year, 10 provisional, 8 subject-to-reconciliation, 8 confirmed lineage errors and 8 period-unverified records. Those are candidate subsidiary-year keys, not accident counts. The full row-level ledger has 2,489 source-evidence rows; its older summary and the 72-row focused exclusion-review file are not equivalent to the current target view. In particular, earlier audit summaries include 2023 candidates which the current target excludes under the reconciliation rule. Use the current target CSV/build report for the 110-row eligible view; do not rewrite earlier audit artifacts silently.

## Exploratory, training and testing suitability

**Exploratory analysis is possible now**, if source-vintage, reporting period, grain and provisional/final status accompany each result. Responsible work includes plotting observed national annual series without filling gaps; comparing competing official publications; describing eligible subsidiary fatal-accident outcomes; summarizing reported Q181 mine rows; and describing Q4211 state aggregates. Historical benchmarks, averages, selected fatal events and annual outcomes must not be conflated.

**Training:** the 110-row fatal-accident target table is the only existing view explicitly filtered by the source-selection policy. Its sparse coverage and unresolved source context elsewhere mean it is a candidate, not a ready production training panel. No other data should be automatically appended. CIL aggregates cannot be counted with subsidiaries.

**Chronological testing:** proposed 2017–2023 contains only six eligible outcomes, in 2018–2020 (two per year), and none in 2021–2023. That is insufficient for a robust temporal test across eight entities. 2024–2025 cannot repair coverage: 2024 is period/status disputed at subsidiary level; MoC 2025 is through November; official national/state 2025 sources disagree; committee cutoff/finality is unclear.

**Mine-level prediction:** not supported by current evidence. Q181 supplies listed mine-year reports but not the complete operating-mine roster, zero-event years, stable cross-year mine identifiers or pre-outcome exposure/features. Omitted mine rows remain unknown.

## Current unresolved years 2021–2026

- **2021:** MoC full-year and DGMS/SANKET editions include agreements and disagreements, with provisional/reconciliation qualifications. No v1-eligible outcome; partial-through-November values stay partial.
- **2022:** six subsidiary numeric agreements, one CCL conflict, NEC absent from DGMS table; inherited 2022 candidate has confirmed year/column mapping error. No v1-eligible outcome.
- **2023:** eight inherited candidates remain excluded under the policy because reconciliation qualification is not documented as resolved. State aggregates do not certify subsidiary values.
- **2024:** Q181 mine table is provisional; company/aggregate discrepancy remains. National/state aggregate values do not resolve mine identities or subsidiary counts.
- **2025:** Ministry company table only through November; DGMS annual bulletin and Q4211 state totals conflict for several measures; 2026 committee table cutoff/finality not established.
- **2026:** only provisional state-level records through an unspecified current-year cutoff and selected DGMS alerts; no full annual series.

## Validation performed

- 21 original project CSVs copied to the versioned package; all matching source/copy SHA-256 checks are recorded in `package_manifest.csv`.
- Existing target v1: 110 rows, 110 unique entity-year keys, fatal accidents only.
- Full candidate status matrix: 216 rows, 216 unique subsidiary-year keys.
- Existing row-level source evidence: 2,489 rows. It is counted as source evidence, not unique outcomes.
- New national source-vintage table: 10 rows, unique year-measure keys.
- New Q4211 state table: 188 rows, unique state-year-measure keys; explicit numeric zeroes retained, omitted state-year rows absent.
- Q4211 state sums were recalculated from all transcribed rows and match the published table totals above.
- Downloaded original PDFs are separately preserved with checksums. No existing dataset, report, code, application, model output or Git state was altered by this inventory task.

## Decisions needing approval before changing modelling inputs

1. Confirm whether the primary target remains fatal accidents only, or whether separate studies should be created for fatalities, serious accidents and injury measures. Do not combine outcomes.
2. Approve any source precedence for unresolved DGMS/Ministry/parliamentary vintages only if supported by official correction/reconciliation evidence; none is inferred here.
3. Decide whether provisional/reconciliation-qualified 2021–2023 outcomes remain excluded until formal status evidence is found.
4. Keep national, state, subsidiary, CIL aggregate and mine-year tables as separate analytical grains (recommended). Approve only documented, grain-specific experiments.
5. Decide whether to proceed with descriptive/exploratory analysis while additional verified outcomes and pre-year features are sought.

## Recommendation

The maximum authentic Indian evidence currently available is preserved here as separate tables and source vintages. Use it now for source-aware descriptive analysis and keep the 110-row table as a candidate target view. Do **not** claim reliable forecasting performance or change the model input yet. Before any predictive experiment, resolve outcome policy for recent years, establish a sufficiently populated chronological test period, and obtain calendar-aligned pre-year exposures/features. No model was trained and no pipeline or application was run.

## Source-evidence status counts and 2021–2022 details

`source_decision_counts.csv` supplies cross-tabulated counts by reporting year, source organization/document/edition, entity, measure, final decision, and source verification status. Those are counts of **source-evidence rows** in the inherited 2,489-row ledger. One candidate observation can appear more than once because it has multiple source vintages; therefore these counts must not be presented as independent events or unique outcomes.

Overall ledger decision-status counts are: 991 `eligible_verified_complete_year` source-evidence rows; 631 unresolved-conflict rows; 384 partial-year exclusions; 192 confirmed extraction-error rows; 168 aggregate-control-only rows; 89 provisional/reconciliation exclusions; 32 period-unverified rows; and 2 missing-candidate-value rows. These counts sum to 2,489 evidence rows. Source-verification-status counts are 2,013 directly checked against rendered pages, 172 directly checked source cells, 68 verified in a prior audit, 160 inherited/unverified, 32 not reported, 32 confirmed extraction errors, and 12 not listed. Verification labels describe the source evidence, not the eligibility of an outcome; e.g., an accurately transcribed partial-year number is still not a full-year target.

For the separate 2021–2022 reconstruction, nine subsidiary-year fatal-accident values agree numerically across the compared source editions: 2021 NCL=3, SECL=7, WCL=6; 2022 BCCL=4, ECL=2, MCL=0, NCL=1, SECL=8, WCL=1. The current policy excludes all nine because agreement alone does not establish final/reconciled status. Four 2021 subsidiary disagreements and one 2022 CCL disagreement remain; NEC is unlisted in DGMS for both years. The inherited 2021 candidate values are partial through November, and the inherited 2022 candidate values have a confirmed year/column mapping error.

## Pre-1999 evidence and its limits

No pre-1999 annual subsidiary panel or complete mine-year dataset was found among the project’s existing data files. The historical coverage report identifies national DGMS benchmarks (including 1951 and benchmark decades) and ten-year averages back to 1901–1910. DGMS historical major-accident lists and selected fatal-event narratives may contain named events as early as 1901, but the project does not contain a verified complete annual event census for those years. Those records can support carefully bounded historical context or event-description work only; they cannot be expanded into missing mine-year or subsidiary-year counts.

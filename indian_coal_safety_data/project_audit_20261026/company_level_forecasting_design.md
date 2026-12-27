# Company-level forecasting design for Indian coal safety

**Assessment date:** 2026-10-26  
**Scope:** Read-only review of the project’s Indian company/subsidiary annual safety data for a one-year-ahead prediction task. No model was trained, no pipeline was run, and no files other than this new report were created.

## Executive decision

**Decision: feasible after specified data verification.** The most defensible prediction task available in the current evidence is a **one-calendar-year-ahead forecast of fatal-accident counts for each of the eight Coal India subsidiaries**, using only information available by the forecast origin. Exclude the CIL aggregate from the modeling rows because it overlaps the eight subsidiaries.

Fatal accidents are the preferred target among the three candidates: the subsidiary-year values are present throughout the core historical grid, the known 2005 issue is specific to serious accidents, and the documented 2016 change concerns fatalities. Fatal accidents still have substantial unresolved 2010–2011 and 2015 source-vintage differences, so this is **not ready to model now**. Fatalities is a reasonable secondary sensitivity target after resolving its 2016 revision. Serious accidents have the 2005 NEC missing/conflict plus the same broader vintage issues; serious injuries have definition and vintage comparability risks.

The prediction unit would be a **CIL subsidiary × calendar year**, not an individual mine and not CIL plus its subsidiaries. This supports a small organizational count-forecasting study, not mine-level risk estimation or a claim of individual mine risk. The panel has at most eight independent organizations and a short annual time series per organization. Use simple forecasting baselines first; machine learning should proceed only if the source audit and out-of-time baselines justify it.

## Files and evidence inspected

Read the requested inventory Markdown/CSV, source-of-truth plan, prior prediction feasibility report, 2000–2016 dataset and duplicate source ledger, historical validation/audit reports, 1999–2025 reconciled panel, source-observation and source-coverage ledgers, discrepancy register, annual coverage summary, expansion validation report and source inventory. Also checked the current rows and statuses in those CSVs.

### Observed time-series coverage

| File / period | Actual organization-level coverage | Data-quality status relevant to forecasting |
|---|---|---|
| `historical_company_safety_2000_2016.csv` | 153 rows = 17 calendar years × 9 entities; eight subsidiaries plus CIL. All four measures populated and no duplicate entity-year keys. For subsidiary-only forecasting, this gives 136 rows, or 17 years × 8 subsidiaries. | The prior audit compared all 612 reported measure cells across all entities with their cited tables and found agreement with those cited vintages. It also found 29 rows in unresolved source-vintage/reconciliation groups, 45 incorrect printed-page locators, and 18 rows (2009 and 2011) whose status metadata understates a source provisional note. Value agreement with one cited vintage does not prove a unique final value. |
| `historical_company_safety_reconciled_1999_2025.csv` | 243 rows = 27 years × 9 entities, 1999–2025. Removing the aggregate leaves 216 subsidiary rows (27 × 8). Per subsidiary, 27 year labels are present. | 1999 has 8 directly inspected subsidiary rows. 2000–2016 has 136 subsidiary rows inherited from the audited panel. 2017–2023 has 56 inherited rows that the expansion report says require individual page-level recheck. 2024 and 2025 each have 8 subsidiary rows marked partial-period. Across the full 216 subsidiary rows, fatal accidents and fatalities have 216 nonblank values; serious accidents has 215 (NEC 2005 blank); serious injuries has 216. Do not count 2024–25 partial-period values as full-year labels. |
| `historical_company_safety_source_observations.csv` and source coverage matrix | 252 source observations/coverage entries, including different vintages and duplicated source representations by design. | 1999 rows are directly inspected. A large inherited portion is marked as prior audit comparison, not re-rendered in this task; 2017–2023 is explicitly not page-by-page rechecked; direct 2024–25 readings have different cutoffs/statuses. These are provenance artifacts, not 252 independent examples. |
| `expanded_indian_safety_data.csv` | 155 mixed-level rows, years 2007–2024 with 2012 absent; subsidiaries, company aggregates and national rows. | Not a consistent forecasting panel. Production and workforce are blank for every row in this file. The 2024 CIL value conflicts with Ministry sources. Do not stack it with the historical panel. |

The 2000–2016 ledger file is an exact copy of its dataset, not an independent source of alternative values or revisions. The reconciliation panel’s 243 rows are also not 243 independent samples: 27 CIL values summarize the same eight subsidiary rows.

## Target comparison and eligible observation counts

The counts below distinguish **values present** from **values suitable after conservative screening**. The full-year candidate window is 1999–2023 because the available 2024–2025 rows are partial-period or otherwise not established as full-year comparables. Eight subsidiaries × 25 years gives 200 full-year candidate outcomes per measure at most.

| Candidate target, one year ahead | Present full-year labels in 1999–2023 (subsidiary only) | Conservative source-conflict screen inside directly checked 1999–2016 window | Relative assessment |
|---|---:|---:|---|
| **Fatal accidents** | 200/200 nonblank | 120 of 144 subsidiary-year labels remain if all subsidiaries in 2010, 2011 and 2015 are withheld (144 = 8 × 18 years, 1999–2016). This is a screening count, not a finalized training set. | **Preferred target:** full count coverage; no separately identified 2005 or 2016 fatal-accident revision, but 2010–11 and 2015 remain material cross-vintage conflicts. |
| Fatalities | 200/200 nonblank | 119/144 under the same screen, additionally withholding ECL 2016 (the earlier MoC vintage shows 26 versus later 31). | Strongly measured but has the documented 2016 revision in addition to broad disputed years. |
| Serious accidents | 199/200 nonblank; NEC 2005 is blank in the reconciled panel | 119/144 under the same screen, additionally withholding NEC 2005 because the 2005 CIL total/subsidiary sum and NEC source vintage conflict. | Less suitable than fatal accidents: missing 2005 subsidiary value and extra aggregation inconsistency. |

These conservative counts exclude whole disputed years for 2010, 2011 and 2015 to avoid cherry-picking entity rows. They do **not** mean the remaining inherited observations are already fully verified for modeling. The expansion audit says only 9 rows are marked `verified_single_source`; 210 are inherited/not rechecked, 16 are partial-period, and 8 are marked unresolved conflict at the reconciled-panel level. The status counts cover the full 243-row panel including CIL and are not target-specific.

For a supervised one-year lag design, each target year also needs a preceding-year feature available at the forecast origin. The maximum fully reported target window of 2000–2023 provides at most 192 subsidiary-year prediction pairs (24 years × 8), before source-conflict screening, publication-timing checks, and any data exclusions. The 1999 observation can supply a lag feature for 2000 but has no 1998 lag in the project files. No number in this section is a count of fully model-ready examples.

## Company-by-company audit

Each of the eight subsidiaries—BCCL, CCL, ECL, MCL, NCL, NEC, SECL and WCL—has 27 row labels in the reconciled panel from 1999 through 2025. The first 25 years (1999–2023) are the candidate full-year envelope; the 2024 and 2025 rows are marked partial reporting period. No subsidiary has a year missing from the reconciled grid, but completeness of row labels is not equivalent to final, comparable values.

| Subsidiary | Candidate full-year labels | Specific concerns requiring review |
|---|---:|---|
| BCCL | 1999–2023 (25) | 2010–11 and 2015 cross-vintage coverage; 2017–23 inherited and not individually page-checked; 2024–25 partial. |
| CCL | 1999–2023 (25) | Same shared source-vintage / inherited-period concerns. |
| ECL | 1999–2023 (25) | Same; fatality revision for 2016 (26 vs 31 in different MoC vintages). |
| MCL | 1999–2023 (25) | Same shared source-vintage / inherited-period concerns. |
| NCL | 1999–2023 (25) | Same shared source-vintage / inherited-period concerns. |
| NEC | 1999–2023 (25) | Same; serious accidents blank in reconciled 2005 row; DGMS 2006 gives 1 versus later Ministry value 0. |
| SECL | 1999–2023 (25) | Same shared source-vintage / inherited-period concerns. |
| WCL | 1999–2023 (25) | Same shared source-vintage / inherited-period concerns. |

The complete row grid includes zeros where explicitly stored; those zeros must still be checked against the cited table and should not be confused with missing years or omitted entities.

## Source conflicts, reporting period and comparability

- **2005:** DGMS AR 2006 reports CIL serious accidents = 304 while subsidiary rows sum to 305; NEC is 1 in that vintage and 0 in a later Ministry vintage. The NEC 2005 serious-accident outcome is blank in the reconciled panel. Do not derive it from the CIL aggregate.
- **2010:** CIL values differ across MoC AR 2010–11, MoC AR 2011–12 and DGMS AR 2012. The candidate full four-measure values are 77/95/165/183, 75/93/187/206, and 75/94/189/208 respectively.
- **2011:** MoC AR 2011–12 reports 55/56/173/187 and marks 2009–2011 provisional in the cited table; DGMS AR 2012 reports 50/52/234/252.
- **2015:** MoC AR 2015–16 reports CIL 37/37/134/141; later AR 2017–18 reports 38/38/132/140. No formal correction basis was established.
- **2016:** MoC AR 2016–17 reports CIL fatalities 56 (ECL 26); AR 2017–18 and AR 2018–19 report 61 (ECL 31). Later repetition is evidence of a changed vintage, but no formal corrigendum was found.
- **2024:** project CIL entry 17/19/26/32 conflicts with Ministry 2024–25 through-November 22/24/28/34 and later full-2024 comparator 22/25/31/37.
- **2025:** MoC AR 2025–26 rows are through November; CIL 25/32/26/29 does not match subsidiary sums for fatalities/serious injuries. Another official committee table is reported in project research, but its page was not visually verified; do not call a definitive final annual value.
- Historical reports describe annual calendar-year tables, but each row must retain the exact reporting period from its source. Financial-year production and partial-year safety outcomes cannot be aligned to calendar-year accident counts without an explicit transformation and justification.
- Serious-injury definitions can include injuries associated with fatal accidents in some DGMS/MoC series. Do not assume measures are mutually exclusive or harmonized across all vintages.

## Unit, feature availability and leakage controls

**Unit:** one CIL subsidiary in one calendar year. Exclude CIL aggregate from fitted rows. Use CIL only as an external aggregate check against subsidiary sums where period and definitions align. Do not include mine-level or national observations in this panel.

**Primary target:** `fatal_accidents` in year *t+1*, predicted at a documented forecast origin after year-*t* outcomes become available. This is a count forecast, not a mine-level probability or exposure-normalized risk rate.

**Currently available predictors:** the most defensible candidate is the same subsidiary’s lagged fatal-accident counts (possibly two prior years) after a vintage audit. Entity identity can be categorical, but there are only eight entities. Production and workforce are not complete, not consistently subsidiary-year aligned in the historical panel, and some related exposure files are financial-year data. No systematic pre-period mine, workforce, production, inspection, or safety-feature history is established.

**Leakage controls:**

1. Freeze a forecast origin and permit only values actually published by that date. An outcome for calendar year *t* may not have been published at the start of *t+1*; if it was unavailable, it cannot be used as a feature for a real-time *t+1* forecast.
2. Create each lag only within the same subsidiary after period and source vintage have been verified. Never use a later revision, full-year comparator, or source-derived total that became available after the forecast origin.
3. Fit transformations, feature selection and any calibration on training years only. Keep all subsidiaries in the same year on the same side of a time split to avoid leaking common-year shocks.
4. Do not use CIL totals as predictor rows while also training on the eight component subsidiaries; do not use same-year target aggregates as a feature.
5. Report performance as subsidiary-year count error, and do not describe it as mine-level risk or a causal safety effect.

## Proposed chronological evaluation and simple baselines

A chronological evaluation becomes defensible only after source values and publication availability are checked. A candidate protocol is:

- **Development/training:** use earlier full-year subsidiary observations only after verifying source tables and deciding how to treat disputed 2005, 2010, 2011, 2015 and 2016 values.
- **Out-of-time evaluation:** reserve later years, preferably 2017–2023, only after all eight subsidiaries’ values are independently verified against the exact official table pages and periods. This offers at most 7 held-out calendar years × 8 subsidiaries = 56 predictions; years, not rows, are the temporal folds. The current inherited values do not yet qualify as verified holdout labels.
- **Recent years:** do not use 2024–25 as full-year test targets while records are partial or status/vintage is unresolved. Add them only when a complete annual source is published and reconciled.
- Use rolling-origin one-step-ahead evaluation, with all subsidiaries for a test year withheld together. Avoid random row splitting. Report errors by year and subsidiary as well as pooled; acknowledge only eight independent organizations and serial dependence.

Compare simple baselines first:

1. **Persistence:** forecast the last available verified fatal-accident count for that subsidiary.
2. **Trailing mean:** average the last 3–5 verified calendar-year counts, using only history available at each origin.
3. **Pooled historical mean:** a subsidiary-specific or common mean estimated on training data only; compare both to persistence.
4. If a count model is later justified, compare a low-complexity Poisson or negative-binomial regression with lagged counts and subsidiary indicators against these baselines. Check dispersion and residuals before choosing the family; do not assume a complex ensemble is better.

Use MAE as an interpretable primary error for counts, alongside a count-appropriate deviance measure where defined. Report baseline-relative improvement with uncertainty across year folds. With seven possible test years, uncertainty remains large; avoid claims of stable generalization based on one aggregate score.

## Criteria before machine learning

Proceed beyond baselines only if all of the following are met:

- Primary source table values and reporting periods are rechecked for every selected subsidiary-year, especially the five conflict years and all 2017–2023 holdout years. Record source vintage and publication availability date.
- A predeclared vintage policy resolves or explicitly excludes each conflict without overwriting published values. The model input table contains no unresolved target values.
- The target definition is fixed (recommended: next-calendar-year fatal-accident **count**); full-year labels and source coverage are established.
- Lag features could actually have been known at each forecast origin. Any future-only publication is excluded.
- Rolling-origin evaluation has enough verified test years and beats persistence/trailing-mean baselines consistently, not just in one year; errors are stable enough to be useful.
- Model complexity is constrained by eight entities and the number of verified year transitions. If a simple baseline is competitive, retain it. Do not add Random Forest, XGBoost, neural networks, SHAP, or feature-rich models without a supported sample and meaningful pre-period features.
- The thesis describes this as **subsidiary-level count forecasting**, not mine-level accident-risk prediction. If the thesis title requires mine-level risk, obtain the additional mine data below first.

## Additional Indian evidence required

1. Page-verified annual CIL subsidiary tables for the selected training and test periods, with source publication dates and any official revisions/corrigenda. Priority: verify 2017–2023, then reconcile 2005, 2010, 2011, 2015 and 2016.
2. A coherent annual exposure series by subsidiary (production, workforce/man-shifts or another documented denominator) aligned to the accident period. Required if interpreting forecasts as rates or risk rather than raw counts.
3. For a mine-level risk thesis: complete official operating-mine rosters by year, stable mine identifiers, explicit zero-event reporting semantics, mine-level exposure, and pre-period predictors. The current mine table alone does not provide these.
4. Official definitions and reporting-period documentation for serious injuries and status (provisional/final/partial) across source vintages.
5. Publication dates/availability for all lagged outcome vintages, so a historical forecast can be reconstructed without hindsight leakage.

## Final decision

**Company-level fatal-accident count forecasting is feasible after specified data verification, but not supported for a defensible result yet.** The data have enough calendar-year rows to test a simple one-step-ahead subsidiary forecast in principle, but the core historical panel contains source conflicts and the later candidate holdout is inherited and unverified. Until those checks are complete, the appropriate output is a forecast-design proposal—not model performance. The strongest current prediction framing is eight-subsidiary annual count forecasting; mine-level risk forecasting remains unsupported by the available evidence.

Existing datasets, ledgers, reports, code, models and Git state were not modified. No data were downloaded, and no pipeline or model was run.

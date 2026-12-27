# Predictor availability and forecast feasibility audit

**Audit date:** 2026-10-27  
**Scope:** Existing Indian coal-safety data and its existing audits/ledgers only. No model was trained and no pipeline was run.

## Executive summary

The eligible fatal-accident target table contains **110 subsidiary-year outcomes** for eight CIL subsidiaries across 1999–2020, with substantial gaps. It is not a balanced panel: only 1999–2004 and 2007–2009 contain all eight subsidiaries. The proposed 2017–2023 evaluation window contains only **6 target outcomes** (2 each in 2018, 2019 and 2020; none in 2017 or 2021–2023).

The only predictor with directly compatible subsidiary-year grain is a lagged safety outcome, especially prior-year fatal accidents. The table provides **87 adjacent same-subsidiary year pairs** across all eligible years, but this does not establish that the source value was published before the next-year forecast date. Production exists only for seven financial years from 2018–19 to 2024–25, has an April–March versus calendar-year mismatch, includes a partial 2024–25 period, and is retrospective. Workforce/exposure is only a sparse national benchmark; no complete mine-year roster or structured mine-characteristic panel was found in the audited files.

**Decision:** A defensible forecasting experiment is **not supported now**. A narrow retrospective backtest around 2007–2009 is a candidate for further design review (24 complete-year outcomes across eight subsidiaries), but source availability timing and a predeclared baseline/evaluation protocol must first be established. The current proposed 2017–2023 test window is not adequate. Proceed with a historical descriptive/exploratory analysis using the verified observations while obtaining the minimum evidence below; preserve the prediction objective as a later phase rather than claiming predictive performance now.

## What was inspected

- Eligible target: `indian_coal_safety_data/fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv` and its build report.
- Source selection rules: `indian_coal_safety_data/model_readiness_review_20261027/source_selection_policy.md` and conflict register.
- Historical company source-observation ledger and reconciled panel under `indian_coal_safety_data/historical_company_safety/expansion_1999_2025/`.
- Company production candidate and its extraction/validation reports under `indian_coal_safety_data/expanded_collection/`.
- DGMS national employment/output benchmarks, DGMS grouped operating-mine counts, Star Rating raw candidate, 2020–2024 Lok Sabha mine accident table, and the 155-row expanded company/subsidiary table.
- Existing target build, source verification and expansion audit reports. No broad source search or new source download was performed.

## Candidate predictor assessment

| Candidate | Evidence and coverage | Assessment for forecasting |
|---|---|---|
| Prior-year fatal-accident count | Same eight subsidiary IDs; target table has 110 eligible outcomes and 87 adjacent same-entity year pairs. | Strongest candidate; only valid as a one-year lag when both outcomes are eligible and the prior-year source vintage was available before forecast origin. Availability dates are not established. Sparse panel prevents the proposed 2017–2023 test. |
| Prior-year fatalities, serious accidents, serious injuries | Historical source ledger has multiple published observations, but no policy-filtered, directly comparable lag panel was established. Distinct outcomes and definitions must remain separate. | Not ready until source conflicts, period, status, and inclusion decisions are carried through per measure. |
| Coal production | 77 entity-FY rows, 2018–19 to 2024–25, including the eight subsidiaries and aggregate rows. | Candidate exposure only after a documented temporal alignment and vintage/as-of date. Financial-year values cannot simply be equated to calendar-year accident outcomes. 2024–25 is partial (Apr–Dec 2024), though `data_type` says Actual. Exclude aggregates for subsidiary models. |
| Workforce / employment | DGMS Annual Report 2024 Table 15: 11 national benchmark years (1951–2011 at decade points and 2021–2024). | Not matchable to subsidiary targets; too sparse for annual forecasts. No consistent subsidiary-year workforce or man-shifts panel was found. |
| Output per manshift | Same DGMS national benchmark years, national grain. | Descriptive context only; not a subsidiary predictor. |
| Operating mine counts | DGMS 2024 Table 13, four grouped rows for CIL, SCCL, Others and total; provisional. | Not a mine roster or subsidiary-year series; report prose says 500 while Table 13 totals 542, an unresolved internal discrepancy. |
| Mine-year accident measures | Lok Sabha Q181 table: 502 listed mine-year rows, 2020–2024, 259 distinct name strings, five accident measures; 2024 provisional. | Event/listed-record evidence, not complete mine-year coverage. No absent mine-year may be treated as zero. Ten mine-name flags and no complete operating-mine roster prevent a reliable lagged mine-risk panel. |
| Star Rating | 1,099 raw rows, five non-contiguous FY labels (2018–19, 2019–20, 2022–23, 2023–24, 2024–25). | Raw text is not normalized into stable mine features or IDs. Rating publication/as-of timing is not established; not ready. |
| Derived fatality/injury rates | Expanded 155-row table has 91–93 nonblank cells per rate field; production and workforce columns are blank in all 155 rows. | Not a safe same-year predictor because rates incorporate safety outcomes and denominator/vintage provenance is uneven. Could only be considered as a lag after verifying source formula, denominator and availability date. |
| Mine characteristics / complete roster | No qualifying structured mine-characteristics or complete annual operating-mine roster file identified in audited project files. | Missing critical evidence for mine-level risk prediction. The accident-list table cannot supply negative/zero cases. |
| `mine_category` descriptor | Populated in expanded table but only two labels (`Lignite/OC`, `Mixed`) across mixed company/subsidiary/national records. | Definition and relevance to subsidiary rows are not established; do not treat as a mine-specific risk feature. |

Detailed variable records and period-level coverage are in `predictor_inventory.csv` and `predictor_year_coverage.csv`.

## Option A — forecast future annual fatal-accident counts

**Target:** next calendar-year fatal-accident count by CIL subsidiary. **Unit:** one subsidiary-year, excluding CIL aggregate. **Horizon:** one year ahead.

The target table contains 110 observations, but years are fragmented. Full eight-subsidiary years are: 1999, 2000, 2001, 2002, 2003, 2004, 2007, 2008, 2009. Eligible outcomes in the proposed test window 2017–2023: 6 total, distributed as 2017: 0, 2018: 2, 2019: 2, 2020: 2, 2021: 0, 2022: 0, 2023: 0. These counts are not enough for a stable eight-subsidiary temporal evaluation. There are no eligible outcomes for 2021–2025, so later years cannot currently test recent forecasting performance.

A possible historical chronological split for later consideration is training through 2006 and testing 2007–2009. The latter is a contiguous full-coverage segment with 24 target observations; 2005 and 2006 are incomplete training years. This is only a **candidate retrospective design**, not an established forecast experiment: the audits do not establish that each prior-year predictor was published by the date a forecast for the next year would have been issued. It also gives only three held-out years and eight related subsidiaries, so uncertainty would be high. No test period should be selected based on model results.

### Minimum baseline and evaluation plan if evidence is obtained

1. Freeze a forecast origin rule and source-vintage cutoff for every year. A lag feature is available only if its publication date is on or before that cutoff.
2. Use the prior-year fatal-accident count as the primary simple baseline/feature; compare against a predeclared historical mean or no-change baseline. Do not use contemporaneous rates or production as predictors.
3. Use expanding-window chronological evaluation only; report each held-out year and subsidiary, count errors and uncertainty. Do not random-split entity-year rows.
4. Do not proceed to complex machine learning unless a materially longer, sufficiently complete, version-resolved target series and pre-forecast predictors are established. Small sample size cannot support a large feature set or credible explainability claims.

## Option B — historical descriptive / exploratory study

This is feasible with the existing evidence if every chart/table preserves source year, entity level, reporting status and gaps. Responsible analyses include: fatal-accident trends for the eligible subsidiary-year observations; comparisons among subsidiaries only within supported years; source-vintage/discrepancy analysis; and separate descriptive summaries of mine accident-listed records for 2020–2024. Do not describe missing years or unlisted mine-years as zero. Keep CIL aggregate, national totals, subsidiaries and mine records in separate tables and figures. Production can be described by fiscal year separately from calendar-year safety outcomes.

## Coverage and validity limits

- Target coverage by year is defined by the eligible target table; its build report records 110 rows, no duplicate subsidiary-year keys, and exclusions for conflicts, partial years, provisional/reconciliation-qualified rows, lineage errors and period-unknown observations.
- The proposed 2017–2023 test set has only six outcomes and incomplete entity coverage; the 2024–2025 holdout has zero eligible target rows.
- Production is on a different reporting calendar, its latest period is partial, and values are published retrospectively; its current presence does not establish point-in-time availability.
- Workforce and mine-count sources are aggregate and sparse; there is no exposure denominator aligned to each subsidiary-year target.
- The mine-level accident table is not a complete mine-year population. A classifier/risk model trained on listed rows alone would confuse “not listed” with “no accident.”
- The historical source-observation ledger includes multiple editions and does not by itself represent a source-selected modelling feature table.

## Minimum remaining requirements

1. Resolve or explicitly exclude all target-year gaps and conflicts under the existing policy; do not fill them with zero. Extend eligible complete-year targets through a contiguous recent block if primary sources permit.
2. For each proposed lag predictor, document publication date and data-availability cutoff. “Prior year” is insufficient if the source was published after the forecast origin.
3. Obtain a consistent subsidiary-year exposure panel (production, employment/man-shifts or another justified denominator), with source edition, reporting dates, revision status and a defensible calendar alignment. Keep FY and CY distinct unless the source supports a justified transformation.
4. For mine-level prediction, obtain an official stable mine identifier, a complete year-specific operating-mine roster, explicit non-event/zero reporting, and pre-forecast mine characteristics/exposure. The current accident-listed table does not meet these conditions.
5. Pre-register the forecast origin, target definition, eligible years, chronological split and simple baseline before any model training. Keep subsidiaries and CIL aggregates separate.

## Recommendation

**Do not proceed to model training now.** Use the verified Indian records for a carefully qualified descriptive/exploratory chapter while resolving the minimum company-level evidence. A narrowly scoped 2007–2009 historical backtest may be reassessed once point-in-time predictor availability and a defensible origin are documented; the proposed 2017–2023 test window is not currently supportable. Mine-level risk forecasting is not supported by the available roster, exposure, identity and zero-event evidence.

## Validation of new audit outputs

- Target read: 110 rows; unique `(entity_id, reporting_year)` keys: 110; duplicate target keys: 0.
- Adjacent eligible same-subsidiary year pairs: 87. This is a coverage count, not a model sample size or proof of predictor availability at forecast time.
- Predictor inventory rows: 20; predictor-year coverage rows: 273.
- Historical ledger source-key duplicates: 0 duplicate `(source_id, reporting_year, entity_name)` keys; these indicate repeated source records/vintages to inspect, not automatically duplicate observations.
- No original dataset, ledger, report, application code, model, dashboard or Git state was changed. No model or pipeline was run.

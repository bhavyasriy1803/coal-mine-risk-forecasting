# Prioritized checklist before any model training

## Gate 1 — Lock the target panel and vintage policy

- [ ] Confirm one target: recommended first target is next-calendar-year fatal-accident count per subsidiary. Keep fatalities and serious accidents as secondary outcomes, not substitutes.
- [ ] Keep only the eight CIL subsidiaries as fitted units. Exclude CIL aggregate, national rows, and mine rows from this model. Keep CIL/national totals as separate reconciliation tables.
- [ ] Preserve raw A/B/C/D versions, backup and `_v2` files unchanged. Build only a new versioned analytical view with source-observation IDs.
- [ ] Record a source-vintage decision for every target value, with source report/table/printed page/PDF page, reporting period, publication date, status and reason. Never overwrite candidate published values.

## Gate 2 — Verify company outcomes and periods

- [ ] Recheck each subsidiary-year fatal-accident value for 1999–2016 against the cited rendered table; repair page locators in a new derived ledger, not original CSV.
- [ ] Reconcile source-vintage conflicts for 2010 and 2011 and the 2015 competing CIL totals; determine whether subsidiary-year alternatives also change. If no official revision basis is found, exclude affected target-years or preserve a sensitivity panel.
- [ ] Preserve 2005 CIL 304 vs subsidiary sum 305 for serious accidents and NEC 1 vs 0 by source vintage. This does not authorize reconstructing NEC from the CIL total.
- [ ] Resolve/represent the 2016 fatality change 56→61, including ECL 26→31, if fatalities is tested.
- [ ] Verify every one of eight subsidiaries in every 2017–2023 test year against the original primary table and exact calendar/fiscal period. The expansion report explicitly marks these inherited rows as not individually checked.
- [ ] Verify 2024 and 2025 full-year outcomes before ever using them as targets. Do not treat through-November values as annual observations.
- [ ] Check serious-injury definition and whether injury counts overlap fatal-event injuries before selecting that measure.

## Gate 3 — Validate prediction-time information

- [ ] Define forecast origin dates and record when each past-year table became available. A past outcome released after the origin is not an eligible predictor.
- [ ] Use only lagged information available at each origin; no same-year target, later revision, or full-period aggregate may enter the features.
- [ ] Establish whether one or more lags are available consistently. Do not impute missing histories or interpolate conflicting counts.
- [ ] If forecasts are to represent rates/risk rather than counts, obtain verified subsidiary-year exposure with matched period and scope. Existing D workforce/production are blank; B source exposure columns are blank.

## Gate 4 — Establish mine-level readiness separately

- [ ] Obtain official complete operating-mine rosters for each year, including opening/closure and entity/owner changes.
- [ ] Obtain stable official mine identifiers and source-backed alias decisions; retain raw names.
- [ ] Resolve the two Kalyan Khani 2022 rows at event/record level before treating them as separate mines or summing as separate operations.
- [ ] Establish how zero-accident mine-years are explicitly reported. Missing Q181 rows remain unknown until completeness/zero semantics are proven.
- [ ] Obtain aligned mine-year exposure and pre-period features (production, workforce/man-shifts, mine type, operations, inspections or other documented predictors).
- [ ] Obtain more verified years than Q181’s five-year 2020–2024 window for meaningful chronological mine-level evaluation.

## Gate 5 — Evaluation and model complexity

- [ ] Keep 1999–2016 / 2017–2023 as a candidate chronological split; do not random-split rows. Hold all subsidiaries from a year together.
- [ ] Compare persistence and trailing-mean baselines first; report per-year errors and uncertainty.
- [ ] Proceed to a low-complexity count model only if it beats simple baselines across multiple verified future-year folds. Eight subsidiaries and at most seven proposed test folds sharply constrain complexity.
- [ ] Freeze the input table, source policy, split years and metrics before any training; retain the audit manifest and checksum.
- [ ] Verify the resulting pipeline reads only approved Indian data for thesis analysis. Do not use any foreign safety dataset or foreign-derived performance results.

**Current gate status:** Not passed. Company forecasting is conditionally assessable after Gates 1–3 and source verification. Mine-level prediction also requires Gate 4. No training is authorized by this assessment.

# Limitations and future scope

## Current limitations

1. **Aggregation level:** the fitted demonstration forecasts CIL subsidiary-year counts. It is not a mine-level model.
2. **Small panel:** eight independent subsidiaries and 25 calendar-year observations per subsidiary. The 200 rows are repeated measures, not 200 independent entities.
3. **Source vintages:** official DGMS and Ministry of Coal publications differ for several years. The modeling panel uses an explicit source-selection rule and retains alternatives; it does not reconcile them.
4. **Exposure:** no complete, consistently aligned workforce/man-shift or production denominator was used. Outputs are event counts, not per-worker or per-production rates.
5. **Forecast issue time:** annual report publication dates are incomplete, preventing a fully operational forecast-origin claim.
6. **Mine coverage:** the Question 181 file lists accident records but does not establish a complete operating-mine roster, zero-event rows or stable mine IDs across every year. Missing mine rows cannot be treated as safe/zero.
7. **2024/2025:** 2024 full-year subsidiary values do not reconcile arithmetically to the Ministry CIL aggregate. 2025 values are through November in the available source. Both are excluded from evaluation.
8. **Model result:** persistence has better MAE/RMSE; Poisson regression has better Poisson deviance. No robust superiority claim is justified.
9. **Explanation:** coefficient explanations are model associations, not causal effects.

## Required evidence before a stronger claim

- Official correction/reconciliation records for 2005, 2010–2011, 2014–2015, 2021 and 2022, including source-vintage status.
- Verified publication availability dates to define operational forecast origins.
- Aligned subsidiary-year workforce/man-shifts and production from Indian official sources if risk rates/exposure adjustment are desired.
- For mine-level forecasting: stable DGMS mine identifiers, annual operating-mine rosters, source-defined zero-event mine-years, more years of outcomes, exposure denominators and pre-period covariates.
- Additional held-out years and repeated rolling-origin evaluation before selecting a production model.

## Responsible next phase

Use the current bundle for a clearly labelled academic demonstration and source-aware defense. Before operational use, collect and reconcile the additional evidence above, freeze a versioned label panel, and evaluate multiple rolling chronological cutoffs. Do not import non-Indian data to increase sample size.

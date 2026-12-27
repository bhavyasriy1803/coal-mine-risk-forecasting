# Methodology and model selection

## Research question

Can the next calendar year's fatal-accident count for a CIL subsidiary be forecast from its previous calendar year's fatal-accident count and subsidiary identity, using Indian government-published observations?

This is a **company/subsidiary-level count forecast**, not a mine-level risk model and not an exposure-adjusted rate forecast.

## Unit, target and source policy

- Unit: one CIL subsidiary × target calendar year; eight subsidiaries.
- Target: `fatal_accidents_next_year`, a count of fatal accident events.
- Fatalities, serious accidents and serious injuries are not used as substitutes for this target.
- CIL aggregate is excluded as it overlaps the eight subsidiaries.
- Training candidate targets are 2000–2016; testing candidate targets are 2017–2023; 2024–2025 remain unscored held-out candidates.
- Historical A-panel rows use their audited cited source table. 2017–2023 rows use the inspected direct Ministry source value. For 2021 the later MoC vintage is selected, and for 2022 the direct MoC annual-table values replace the stale candidate values. Every alternative remains in `source_vintage_exceptions.csv`.

The source policy is reproducible, but does not resolve official DGMS/Ministry conflicts. Evaluation claims are conditional on this selected report-vintage series.

## Features and leakage controls

Only two feature groups are used: a categorical subsidiary identity and that same subsidiary's fatal-accident count for calendar year *t*. The target is year *t+1*. No target-year values, mine-level rows, company aggregate, future report data, or manually fabricated exposure fields are used. Each lag is joined on an exact `(subsidiary, year-1)` key. Categorical encoding and standardization are fitted on the training split only.

The evaluation is retrospective chronological validation. Exact publication dates and public-availability dates of historical annual values are not complete enough to claim that each lag was available at a real-world forecast issuance date. Operational lead time remains unverified.

## Chronological validation

| Partition | Target years | Rows | Treatment |
|---|---:|---:|---|
| Training candidate | 2000–2016 | 136 | Fit transforms and model only here for evaluation. |
| Out-of-time test candidate | 2017–2023 | 56 | Predict once from prior-year outcomes; no random split. |
| Held-out candidate | 2024–2025 | Not scored | Keep outside evaluation; 2024 has a source sum discrepancy and 2025 is through November in the available vintage. |

The selected test labels include unresolved published-source differences (notably 2021 and 2022). Scores are reproducible for the selected Ministry table vintages, not proof that those counts are uniquely authoritative.

## Models

1. **Persistence baseline:** next-year forecast equals the previous year's count.
2. **Pooled Poisson regression:** log-linear count model with subsidiary one-hot features and a standardized one-year lag count; regularization alpha 1.0.

This data supports only a very small, transparent model comparison. Eight independent subsidiaries and 25 years do not support a high-complexity learner. The prior Random Forest, XGBoost, LightGBM, ensemble and associated metrics were produced by the legacy foreign-data pipeline; they are excluded from all Indian results and are not reused.

## Model selection decision

The Poisson model has lower mean Poisson deviance than persistence but worse MAE and RMSE. The evidence does not establish a consistent advantage. Persistence remains the reference forecast; the Poisson regression is retained as an explainable model demonstration, not as a proven superior forecasting system.

## Explainability

The Poisson model is log-linear, so coefficients and per-observation additive contributions on the log expected-count scale are available directly. The report and application use this exact decomposition instead of SHAP. These values describe how the fitted model forms a forecast. They are associations, not causal effects and not intervention recommendations.

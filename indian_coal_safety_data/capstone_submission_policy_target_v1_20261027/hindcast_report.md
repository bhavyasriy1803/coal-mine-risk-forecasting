# Policy-target Indian fatal-accident hindcast

**Run date:** 2026-10-27  
**Status:** Exploratory retrospective chronological experiment; not a validated operational forecast.

## Data and construction

- Input: indian_coal_safety_data/fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv
- Input SHA-256 is recorded in pipeline_manifest.json.
- The input contains 110 eligible complete-year fatal-accident counts for eight CIL subsidiaries, covering 1999–2020 with gaps. The target table's source status and locators are retained. CIL aggregate observations are excluded.
- Exact one-year lag construction produced 87 samples. A sample exists only when both consecutive calendar years are eligible for the same subsidiary. No missing-year bridging or zero imputation was used.
- Training period: target years 2000–2006, 52 samples.
- Test period: target years 2007–2009, 23 samples (7 in 2007, 8 in 2008, 8 in 2009). WCL is not scored in 2007 because its eligible 2006 lag is absent.
- Target: fatal-accident event count, not fatalities and not an exposure-adjusted risk rate.
- Features: subsidiary identity and the prior calendar year's eligible fatal-accident count. No production, workforce, national, mine-level, or foreign data enters this experiment.

## Chronological test results

| Model | Test n | MAE | RMSE | Mean Poisson deviance |
|---|---:|---:|---:|---:|
| Persistence (prior-year count) | 23 | 2.0435 | 2.5281 | 4.4950 |
| Training-period global mean | 23 | 3.5192 | 4.1185 | 2.9367 |
| Pooled Poisson (subsidiary + prior-year count) | 23 | 1.8296 | 2.5153 | 1.2354 |

On this one small test window, Poisson has lower values for all three metrics. This does not establish generalization or reliable model superiority: there are only 23 repeated observations from eight subsidiaries over three years, and no second independent temporal test block. The earlier proposed 2017–2023 split is not used because its eligible outcomes are too sparse.

For mean Poisson deviance, predictions are clipped to a small positive epsilon because the metric requires strictly positive predictions; this affects the persistence baseline where its prior count is zero.

## Explainability

The fitted Poisson model is log-linear. model_coefficients.csv and hindcast_feature_contributions.csv decompose model predictions on the log expected-count scale. This is a transparent model-specific explanation, not SHAP. Contributions describe model associations, not causes, and do not identify effective safety interventions. The system does not create risk categories or thresholds.

## Key limitations and remaining work

1. Publication dates for the lagged values have not been established. This is a retrospective temporal hindcast; it does not prove that each input was available at a historical forecast origin.
2. No eligible outcomes exist after 2020. The app therefore offers no current-year forecast.
3. No consistent subsidiary-year workforce/man-shifts or calendar-aligned production predictor is available.
4. The sample contains eight repeated subsidiaries; the small test block has high uncertainty and cannot support strong publication or operational claims.
5. Mine-level accident rows remain separate and do not define a complete mine-year risk set. No mine-level prediction is made.
6. Conflicts, provisional/partial values and lineage errors remain excluded under the existing source-selection policy. This experiment does not alter the target table or resolve source conflicts.

This provides a reproducible Indian-only predictive prototype and a limited chronological comparison. It is not an operationally validated forecasting system. Additional verified recent outcomes and point-in-time predictor evidence are required before stronger claims.

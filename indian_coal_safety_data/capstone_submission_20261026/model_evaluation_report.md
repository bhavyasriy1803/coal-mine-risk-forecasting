# Model evaluation results

## Evaluation setup

The target is the next-calendar-year fatal-accident count for a CIL subsidiary. The evaluation is chronological: 136 target observations from 2000–2016 are used for fitting; 56 observations from 2017–2023 are scored. The eight CIL subsidiaries are the only entities. No CIL aggregate rows are included. 2024–2025 are not scored.

The test values come from the directly inspected Ministry of Coal table vintages recorded in the fatal-accident source-verification ledger. Known alternative DGMS/Ministry values and the 2022 candidate mismatch remain recorded separately. Consequently, these are **source-vintage-conditional metrics**, not an adjudication of competing official sources.

## Results

| Model | Test rows | MAE | RMSE | Mean Poisson deviance |
|---|---:|---:|---:|---:|
| Persistence: previous year's count | 56 | 1.9643 | 2.7839 | 6.2815 |
| Pooled Poisson regression: subsidiary + lag-1 count | 56 | 2.5859 | 2.9963 | 2.5420 |

The Poisson model's mean Poisson deviance is lower, while persistence has lower MAE and RMSE. There is no across-metric winner. The evidence does **not** support claiming that the fitted model improves typical absolute count error over a simple persistence forecast. Results and row-level predictions are in `model_comparison.csv` and `out_of_time_predictions.csv`.

## 2024 forecast demonstration

The final refit uses the selected subsidiary-year rows through 2023 and produces expected counts for 2024. `next_year_forecast_demo.csv` contains both Poisson expected-count outputs and persistence values. These are model outputs, not observed outcomes. The 2024 values are not scored or used for fitting; the year remains held out because the Ministry full-year subsidiary sum is 23 while the CIL aggregate is 22 and DGMS values are provisional/different.

## Validity limits

- Eight companies create very few independent units; repeated years do not create independent companies.
- Historical conflicts and provisional/reconciliation notes can change labels. Metrics depend on the explicit Ministry/DGMS source-selection policy.
- Annual source publication dates are not consistently known, so real-world issue-time availability is not established.
- The target is a count, not accident probability or exposure-adjusted risk.
- No mine-level predictions are evaluated.
- No random split is used. No foreign-data metrics are reported.

## Artifacts

- `model_comparison.csv`: actual test metrics.
- `out_of_time_predictions.csv`: 56 row-level source-linked predictions and errors.
- `pipeline_manifest.json`: split, feature, source policy and checksums.
- `india_company_fatal_accident_poisson.joblib`: final Indian-only refit for the application demonstration.
- `next_year_forecast_demo.csv`: 2024 point estimates from the final refit; held-out outcomes are not scored.

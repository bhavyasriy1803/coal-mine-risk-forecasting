# Explainable AI results

## Method

The Indian model is a Poisson regression with a log link. Its linear predictor is:

`log(expected fatal-accident count) = intercept + subsidiary terms + standardized previous-year count term`.

The application computes the model's actual coefficient contributions for a selected subsidiary-year input. This is a model-faithful explanation for this linear estimator. It is simpler and more stable for this small sample than applying a post-hoc explainer to a more complex model. The legacy SHAP outputs belong to the excluded foreign-data pipeline and are not presented as Indian explanations.

## Learned model terms

The fitted log-mean coefficient for standardized lag-1 fatal accidents is **0.3194**. Holding the subsidiary encoding fixed, a one-standard-deviation increase in the previous-year count is associated with a multiplicative factor of `exp(0.3194)` in the model's expected count. This is a model association, not a causal effect. The subsidiary indicators are relative to the dropped reference category and use the model's regularized fit.

`model_coefficients.csv` records every coefficient; `feature_contributions.csv` records mean absolute linear-predictor contribution on test rows. Per-forecast local contributions are returned by the Indian API and shown in the forecast page.

## Interpretation cautions

- Feature contribution does not establish that changing the feature would change real-world safety.
- The model uses only previous-year fatal-accident count and subsidiary identity. It has no exposure, production, workforce or operational hazards.
- The count outcome and source-vintage issues constrain conclusions.
- A forecast is a subsidiary-level expected count, not a mine-specific probability or a decision to alter operations.

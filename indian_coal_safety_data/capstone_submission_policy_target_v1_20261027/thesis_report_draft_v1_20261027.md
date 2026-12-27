# Explainable AI-Based Accident Risk Prediction and Safety Decision Support for Indian Coal Mines

## Abstract

MineSight is a research prototype for Indian coal-mine safety analysis and fatal-accident count forecasting. The project combines a source-policy-eligible subsidiary-year target table with a separate mine-wise accident-record explorer. A regularized Poisson regression uses the previous calendar year's fatal-accident count and subsidiary identity to produce historical one-year hindcasts. The eligible target contains 110 observations for eight Coal India Limited (CIL) subsidiaries from 1999 through 2020, with substantial year gaps. Exact adjacent-year pairing yields 87 model samples. A chronological experiment trains on 52 samples with target years 2000–2006 and tests on 23 samples from 2007–2009. On this single small test block, Poisson regression has lower MAE, RMSE and mean Poisson deviance than the persistence and training-period mean baselines. The result is exploratory, not evidence of reliable future performance: publication-time availability of lagged data is unverified, the test block is small and historical, and there are no eligible targets after 2020. The system therefore exposes historical hindcasts and provenance but does not offer a current-year forecast or mine-level risk classification. MineSight preserves Indian-only data, source vintages and uncertainty, and keeps subsidiary and mine records separate.

**Keywords:** Indian coal mines, fatal accidents, count forecasting, temporal validation, Poisson regression, explainable AI, data provenance, safety decision support.

## 1. Introduction

Coal mining remains a safety-critical activity. Historical accident records can help researchers and safety professionals understand patterns and examine whether past counts contain information about later outcomes. A data-driven system must also communicate the source, reporting period and uncertainty behind each value.

MineSight's central objective is a prediction-based safety decision-support system for Indian coal mines. The initial modeling unit is the CIL subsidiary-year because available company records are more suitable for repeated annual outcomes than the current mine-level annexure. The system is not a certified safety product and is not intended to replace statutory reporting, inspections or professional judgment.

## 2. Problem statement and objectives

### Problem statement

Indian coal-safety information is published across DGMS, Ministry of Coal and parliamentary documents. Values may be provisional, revised, reported for partial periods or different across source editions. The project also has sparse year coverage and limited aligned predictors. A model that ignores those conditions may produce precise-looking but unsupported forecasts.

### Objectives

1. Preserve Indian coal-safety observations with source and reporting-period provenance.
2. Define fatal accidents as a distinct count target, separate from fatalities, serious accidents and serious injuries.
3. Evaluate a simple next-year subsidiary-level count model using chronological separation and simple baselines.
4. Explain the fitted model's historical predictions without implying causality.
5. Present the data, historical hindcast and limitations in the MineSight interface.
6. Identify the evidence required before making current-year or mine-level prediction claims.

## 3. Scope

The active experiment uses Indian coal-mine data only. The model unit is one CIL subsidiary in one calendar year. CIL aggregate rows are excluded because they overlap the subsidiary observations. National statistics and mine-level accident-listed records are kept separate.

The current model target is the number of fatal accidents, not the number of people killed, not serious accidents, and not an accident probability or exposure-adjusted rate. The application does not assign low/medium/high risk categories.

The repository retains earlier non-Indian files and a legacy MSHA implementation. They are excluded from the active MineSight Indian pipeline, API, app outputs and this research experiment.

## 4. Data sources and construction

### 4.1 Eligible company/subsidiary target

The active target is the versioned file:

indian_coal_safety_data/fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv

It contains 110 policy-eligible complete-year fatal-accident observations for BCCL, CCL, ECL, MCL, NCL, NEC, SECL and WCL across 1999–2020. It is incomplete. Full eight-subsidiary coverage occurs in 1999–2004 and 2007–2009. Missing entity-years remain absent rather than being converted to zero. The rows retain source document, edition, table, page locator, source status, verification status, URL and supporting evidence.

The project's existing source-selection policy excludes unresolved conflicts, partial-year values, confirmed extraction errors and other values that fail the stated eligibility criteria. This experiment does not modify that table or select a winner among conflicting official publications.

### 4.2 Mine-level descriptive records

A separate Lok Sabha Question 181 annexure extraction contains 502 listed mine/state/year records for 2020–2024 with five accident measures: fatal accidents, fatalities, serious injuries associated with fatal accidents, serious accidents, and serious injuries associated with serious accidents. It is displayed separately. The source does not establish a complete operating-mine-year roster or verified zero-event observations. An unlisted mine-year is therefore unknown, not a zero. Mine-name review flags and incomplete identity linkage also prevent mine-level longitudinal risk modeling.

### 4.3 Candidate explanatory data

The project includes financial-year coal production for 2018–19 through 2024–25, sparse national DGMS employment/output benchmarks, grouped operating-mine counts for 2024, raw Star Rating entries and historical company safety measures. They are not used as predictors in this experiment because their grain, period alignment, publication timing, continuity, or provenance is insufficient for the selected calendar-year subsidiary model. Financial-year production is not silently mapped to a calendar-year outcome. Workforce is not available as a consistent subsidiary-year series.

## 5. Source and missing-data policy

The active eligible target follows the existing source-selection policy:

- Preserve each source edition and its exact reported value.
- Do not prefer DGMS or Ministry of Coal globally when publications conflict.
- Distinguish a confirmed numeric zero from a blank, dash, missing, unlisted, provisional, conflicting or partial-period observation.
- Do not interpret absent mine rows as zero-event records.
- Keep CIL aggregates separate from the eight subsidiaries.
- Keep fatal accidents, fatalities, serious accidents and serious injuries as separate measures.
- Exclude the known inherited 2022 lineage-error values from actual 2022 outcomes.
- Do not treat through-November or otherwise partial values as annual totals.

## 6. Prediction target and feature design

For subsidiary i and calendar year t, the model estimates the fatal-accident count in year t using:

- subsidiary identity; and
- the eligible fatal-accident count for the same subsidiary in calendar year t−1.

A sample is created only if both adjacent years are present in the eligible target. The pipeline does not bridge gaps, interpolate missing counts, or add CIL aggregate observations. This construction produces 87 exact-lag samples from 110 target observations.

The model does not use production, workforce, mine-level entries, same-year injury or fatality measures, or any data from outside India. The one-year lag's historical publication date has not been established, so it cannot yet be asserted that every predictor would have been available at a real forecast issue date.

## 7. Forecasting methodology

### 7.1 Chronological design

The experiment uses one fixed historical split:

- Training target years: 2000–2006, 52 exact-lag samples.
- Test target years: 2007–2009, 23 exact-lag samples (7 in 2007, 8 in 2008, and 8 in 2009).

The missing WCL 2006 value means its 2007 outcome has no eligible lag and is omitted from the test sample. The 2017–2023 proposal is not used because the policy-eligible target has only six values in that period, all from 2018–2020. No random row split is used.

This is a retrospective chronological hindcast. It is not a real-time historical forecast replay because source-publication dates and as-of availability are not fully recorded.

### 7.2 Models and metrics

The baseline models are:
1. Persistence: use the prior-year fatal-accident count unchanged.
2. Training-period global mean: use the mean target count in the training samples.

The candidate model is a pooled Poisson regression with an L2 penalty (alpha 1.0), one-hot subsidiary identity and a standardized prior-year count. Preprocessing is fit on the training samples only.

Metrics are mean absolute error (MAE), root mean squared error (RMSE) and mean Poisson deviance. For deviance computation, predictions are clipped to a small positive epsilon because the metric requires positive predictions.

### 7.3 Results

| Model | Test n | MAE | RMSE | Mean Poisson deviance |
|---|---:|---:|---:|---:|
| Persistence (prior-year count) | 23 | 2.0435 | 2.5281 | 4.4950 |
| Training-period global mean | 23 | 3.5192 | 4.1185 | 2.9367 |
| Pooled Poisson | 23 | 1.8296 | 2.5153 | 1.2354 |

On this test block, Poisson regression scores lower for all three measures. This single result does not establish stable superiority, future-year performance, or operational validity. The sample is small, consists of repeated observations from eight subsidiaries, and has no second independent temporal test block.

## 8. Explainable AI

The chosen Poisson model is a log-linear model. MineSight exposes its fitted coefficients and an additive decomposition of each historical prediction on the log expected-count scale. These are model-specific explanations, not SHAP values. They describe how the fitted model combines its inputs; they do not establish that a feature causes accidents or that changing it would reduce accidents.

SHAP has not been added to the active model. The project will consider it only if it provides a useful and technically correct explanation for the final validated model. No feature-importance values are fabricated.

## 9. Safety decision-support application

The active application consists of:

- React frontend: frontend/src/IndiaApp.jsx.
- FastAPI backend: backend/india_app.py.
- Source-policy hindcast pipeline: ml/india_policy_target_pipeline.py.

The interface has Overview, Historical Hindcast, Subsidiary Data, Mine Records, and Methods & Sources pages. The API serves the 110 eligible rows, source metadata, separate mine records and predictions for supported historical hindcast cases. Current-year prediction requests are rejected because the evidence does not support a current forecast. A missing exact lag is rejected rather than bridged.

The system presents a predicted count and observed historical count, with the persistence value, source details and model contributions. It does not display a probability of mine accident, a mine-level classification, or an unsupported uncertainty interval.

## 10. Software testing and reproducibility

The policy-target pipeline writes versioned outputs under:

indian_coal_safety_data/capstone_submission_policy_target_v1_20261027/

The pipeline manifest records the target input path and SHA-256, sample counts, train/test years, features and the evaluation limitations. It refuses to overwrite a non-empty output directory. The API and source target are exercised through the targeted Indian capstone tests.

Verification completed for this version:
- Four targeted API/data tests passed.
- The frontend production build succeeded.
- Python syntax compilation succeeded.
- FastAPI TestClient exercised health, overview, subsidiary data, a valid hindcast, rejection of a missing-lag case, and rejection of current-year prediction.

The frontend was not manually inspected in a browser after this update. Vite reported a large bundle warning; the build still succeeded.

## 11. Limitations

1. Only 110 eligible target rows and 87 exact-lag samples are available.
2. The only test block contains 23 observations for 2007–2009.
3. Target coverage is incomplete and has no eligible observations after 2020.
4. Publication-time availability of lagged source values is not established.
5. The model uses no aligned exposure measure, so it predicts a count rather than exposure-adjusted risk.
6. No complete mine-year roster, zero-event mine-year records, stable all-year mine identifiers, or matched pre-period mine predictors are established.
7. Source conflicts and reporting qualifications remain unresolved for excluded observations.
8. Coefficient contributions are associations and not causal explanations.
9. The experiment is not a safety-critical deployment and should not guide mine operations.

## 12. Future work

1. Verify official source editions, reporting periods and publication dates for excluded and recent subsidiary-year outcomes.
2. Extend the eligible target through a contiguous recent block if source evidence supports it; retain unresolved conflicts rather than forcing a single value.
3. Identify consistent subsidiary-year workforce/man-shifts or production data with source vintage and defensible period alignment.
4. Predefine a forecast issue date and point-in-time availability rules.
5. Evaluate multiple expanding-window chronological blocks when adequate data becomes available.
6. Investigate a complete official mine roster with stable identifiers, explicit non-event records and pre-period mine characteristics before attempting mine-level risk prediction.
7. Reassess model complexity and SHAP only after a credible test design is available.
8. Complete literature review, academic citation formatting, supervisor review, final presentation slides and manual UI review.

## References and source links

- Directorate General of Mines Safety. Annual Report 2006, Tables 2.8–2.9. Official source: https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2006.pdf
- Directorate General of Mines Safety. Annual Report 2012, Tables 2.8–2.9. Official source: https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf
- Directorate General of Mines Safety. Annual report library: https://www.dgms.gov.in/UserView/index?mid=1651
- Lok Sabha. Starred Question 181 annexure, 12 March 2025. Official source: https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals
- Ministry of Coal. Annual report archive: https://coal.gov.in/public-information/reports/annual-reports
- Project source policy and row-level decisions: indian_coal_safety_data/model_readiness_review_20261027/source_selection_policy.md and indian_coal_safety_data/row_level_source_decisions_20261027/row_level_source_decision_ledger.csv

## Conclusion

MineSight now has a reproducible Indian-only Poisson hindcast prototype connected to the active API and dashboard. It preserves the prediction-based thesis direction and provides model-specific explanations for historical estimates. The evidence supports only a narrow exploratory historical comparison, not a reliable current forecast or mine-level risk prediction. Additional recent source-verified outcomes, point-in-time feature evidence and exposure data are required for stronger research claims.

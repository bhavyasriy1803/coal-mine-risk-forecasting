# MineSight implementation status — 2026-10-27

## Executive status

The active MineSight path is now aligned to the source-policy-eligible Indian fatal-accident target rather than the earlier 200-row demonstration panel. It provides a historical one-year hindcast experiment and an API/dashboard for examining the forecast against its observed target.

This is a **research prototype**, not a current-year or operationally validated safety forecasting system. The model's only test block is 23 subsidiary-year hindcasts across 2007–2009. Availability dates for the prior-year source values are not established. No eligible target years exist after 2020, and there is no complete mine-year risk set.

The earlier model files and reports remain preserved. The active API no longer loads the old 200-row model or its 2017–2023 metrics.

## Acceptance criteria

| Requirement | Status | Evidence / limitation |
|---|---|---|
| Indian-only final data path | Implemented for active hindcast | Pipeline reads only the eligible target table; mine records are a separate descriptive API. The pipeline manifest sets foreign_data_used to false. Legacy MSHA files/code remain in the repository but are not imported by the active India API or pipeline. |
| Source-traceable preprocessing | Implemented | Exact-lag samples retain feature and target observation IDs, source document, edition, table, page, status, verification status and URL. Manifest records input SHA-256. |
| Defined forecasting target | Implemented | Calendar-year fatal-accident event count per CIL subsidiary, one year ahead. Fatalities and serious accidents/injuries are not substituted for the target. |
| Predictive model | Implemented as exploratory prototype | Regularized Poisson regression uses subsidiary identity and exact prior-year fatal-accident count. No exposure-adjusted rate or mine-level risk score is estimated. |
| Chronological evaluation and baselines | Implemented, limited | Train: 52 lagged samples, target years 2000–2006. Test: 23 samples, target years 2007–2009. Persistence and training-period global mean baselines are included. No random split. The held-out block is too small for reliability claims. |
| Model explanations | Implemented with model-specific decomposition | Poisson coefficient contributions on log expected-count scale. They are not SHAP values and do not imply causality. |
| Prediction API | Implemented for historical hindcasts | /api/india/hindcast recomputes the estimate from the saved model and eligible prior-year input. /api/india/predict returns a conflict response because current-year forecasting is unsupported. |
| MineSight integration | Implemented | Active React UI is frontend/src/IndiaApp.jsx; it displays eligible company data, historical hindcasts, metrics, provenance and separate mine records. |
| Historical charts and records | Implemented with gaps retained | Company chart inserts nulls for absent target years and does not connect across missing years. Mine explorer retains the source-listed rows; absent mines are not treated as zero. |
| Automated tests and error handling | Targeted tests passed | tests/test_india_capstone.py: 4 passed. Covers target eligibility, exact lags, saved evaluation, API health, hindcast, and missing-lag rejection. Input checks reject wrong target grain/measure, duplicates and non-eligible rows. |
| Reproducible setup | Updated | Root README documents the active policy-target script and API/frontend launch. Pipeline refuses to overwrite a non-empty versioned output directory. |
| Research documentation | Drafts created; final academic packaging incomplete | thesis_report_draft_v1_20261027.md, presentation_outline_v1_20261027.md, this status report and hindcast_report.md match the active experiment. The earlier draft remains archived but reflects the superseded 200-row model. Final citation review, institutional formatting, slide deck creation and supervisor review remain. |

## Current hindcast results

| Model | n | MAE | RMSE | Mean Poisson deviance |
|---|---:|---:|---:|---:|
| Persistence (prior-year count) | 23 | 2.0435 | 2.5281 | 4.4950 |
| Training-period global mean | 23 | 3.5192 | 4.1185 | 2.9367 |
| Pooled Poisson | 23 | 1.8296 | 2.5153 | 1.2354 |

Poisson scores lower on this single test block for these metrics. The result is exploratory; it does not establish performance on other years or future periods.

## Validation performed

- venv/bin/python ml/india_policy_target_pipeline.py completed and produced 110 target rows, 87 exact-lag samples, 52 train samples, and 23 test samples.
- venv/bin/pytest tests/test_india_capstone.py -q: 4 passed. Two dependency deprecation warnings were emitted by Starlette/httpx.
- npm run build in frontend/: succeeded. Vite reported a large JavaScript bundle warning (about 595 kB minified); this does not block build.
- python3 -m py_compile ml/india_policy_target_pipeline.py backend/india_app.py: passed.
- API behavior was exercised through FastAPI TestClient. A manual browser visual/accessibility review was not performed.
- A separate live Uvicorn smoke test could not be completed: port 8001 was occupied by an existing process, while an in-sandbox HTTP request could not connect. The existing process was left untouched.
- Joblib emitted a local CPU-core detection warning during pipeline execution; it fell back to logical-core detection and the run completed.

## Remaining blockers before a stronger forecasting claim

1. Verify publication dates/as-of availability for each prior-year predictor.
2. Obtain a contiguous recent block of eligible complete-year outcomes from official Indian sources, preserving conflicts and reporting qualifications.
3. Establish consistent subsidiary-year exposure information and a defensible calendar alignment if estimating accident rates or risk.
4. Predefine and evaluate more than one chronological test block when data permits.
5. Revise the final thesis manuscript, presentation and screenshots to describe this policy-eligible prototype and its limitations.
6. Do not activate mine-level risk prediction until a complete annual mine roster, stable mine IDs, explicit zero/non-event observations and matched pre-period exposure/features are available.

## Preservation

New pipeline code is ml/india_policy_target_pipeline.py; new model and evaluation outputs are in this versioned folder. The earlier 200-row panel, model artifacts, source files and reports were not overwritten or deleted. The legacy pipeline was not run. No foreign data entered the active experiment.

# MineSight: Indian Coal Mine Safety Forecasting Research Prototype

**Project title:** Explainable AI-Based Accident Risk Prediction and Safety Decision Support System for Coal Mines  
**Capstone scope:** Indian coal-safety data only for the final data panel, model, evaluation, explanations, application predictions and results.

## Research objective

To develop an explainable system that uses historical information about Indian coal mine safety and related operational conditions to analyse safety risks, and to forecast future risk where the available data supports defensible forecasting. Where the evidence does not support reliable forecasting, the project reports that limitation rather than changing the objective. (Confirmed by the project owner, 2026-10-28.)

Draft research questions, **pending owner approval**:

1. Which Indian coal mine safety records can be verified and aligned at a consistent observation level, and with what coverage?
2. Do exposure-adjusted subsidiary fatal-accident rates differ, and which differences are statistically supported?
3. Do models using historical safety and operational information predict fatal-accident counts better than persistence and rolling-average baselines in a temporal hindcast?
4. Which factors (e.g. serious-accident history, exposure, mine characteristics) add predictive value, and how can predictions be explained without causal claims?

MineSight provides a source-policy-filtered, **exposure-adjusted CIL subsidiary-level fatal-accident analysis**: subsidiary risk profiles (fatal accidents per million manshifts), a 2013–2016 retrospective hindcast, an exposure scenario calculator, and a separate mine-wise accident-record explorer. It does not offer current-year operational forecasts or claim to predict mine-level risk.

> **Target v3, 2026-10-28.** Amendment A2 (DGMS SANKET 2016–2022) was approved and [target table v3](indian_coal_safety_data/fatal_accident_target_table_v3_20261028/target_table_v3_build_report.md) built: 186 subsidiary-years, at least 7 subsidiaries in every year 2006–2022. The app now uses v3, with a calibrated Risk Outlook tab and full evaluation metrics ([v3 evaluation](indian_coal_safety_data/evaluation_v3_20261028/EVALUATION_V3_REPORT.md)).

> **Status, 2026-10-28.** The app was moved from the superseded 200-row panel to **target table v2** and the **exposure-offset Poisson model**. The 200-row app is archived unchanged in `archive/superseded_indian_versions/` (see [archive/README.md](archive/README.md)). Background: [handover audit](indian_coal_safety_data/evaluation_audit_20261028/AUDIT_REPORT_20261028.md), [target v2](indian_coal_safety_data/fatal_accident_target_table_v2_20261028/target_table_v2_build_report.md), [model results](indian_coal_safety_data/evaluation_exposure_models_20261028/EXPOSURE_MODEL_RESULTS.md).

## Important data boundary

Legacy non-Indian/MSHA files, code, database records and model/evaluation artifacts have been preserved in [`archive/phase2_msha_us_data/`](archive/README.md) (moved 2026-10-29). **They are excluded from the active Indian research pipeline and application.** A map of every folder is in [PROJECT_GUIDE.md](PROJECT_GUIDE.md). The active UI is `frontend/src/IndiaApp.jsx`; its backend is `backend/india_app.py`.

No MSHA values, metrics, SHAP outputs or model artifacts are used by the Indian pipeline or Indian app.

## Indian data used

- **Target table v2:** 143 complete-year fatal-accident observations across eight CIL subsidiaries, 1999–2020 with gaps; all eight subsidiaries in 1999–2004 and 2007–2015.
  - 110 rows are the original v1 eligibility decisions, unchanged.
  - 33 rows for 2010–2015 come from DGMS *Statistics of Mines in India, Vol. I (Coal)* under source-policy [Amendment A1](indian_coal_safety_data/model_readiness_review_20261027/source_selection_policy.md) (DGMS statutory precedence).
  - CIL aggregate rows are excluded. Every row keeps its source edition, page and checksum.
- **Exposure:** manshifts worked by subsidiary, 2010–2015, from the same DGMS volumes ([extraction and verification](indian_coal_safety_data/dgms_statistics_of_mines_vol1_20261028/SOM_VOL1_2010_2015_REPORT.md)).
- **Mine-level descriptive data:** 502 accident-listed mine/state/year rows from the [Lok Sabha Question 181 annexure](https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals), 2020–2024. Missing mine rows are not zeros; not used for modelling.
- The original 155-row expanded dataset, the 200-row demonstration panel and all source files remain unchanged as historical artifacts. The 200-row panel is **superseded**: it includes 90 rows outside the source policy and 10 rows that splice conflicting source editions.

## Prediction task and actual result

- **Target:** fatal-accident count per CIL subsidiary per calendar year (target v2).
- **Model:** Poisson GLM with log(prior-year manshifts) offset and subsidiary effects; penalty fixed in advance.
- **Evaluation:** rolling-origin retrospective hindcast, 2013–2016 (27 rows), year-clustered bootstrap intervals. All predictors come from the previous year.
- **Results:**

  | Model | MAE |
  |---|---|
  | Exposure model | **1.573** |
  | 3-year rolling mean | 1.716 |
  | Persistence | 1.926 |

  The exposure model is reliably better than persistence (95% CI of the difference −0.52 to −0.12). It is **not** demonstrably better than the 3-year rolling mean (−0.48 to +0.22).
- **Explanation:** subsidiary rate ratios with exact 95% intervals (e.g. MCL 0.57× the CIL average). These are descriptive, not causal, and not SHAP.
- **Limits:**
  - Exposure data end in 2015.
  - DGMS publication dates are unverified, so results are hindcasts, not forecasts.
  - There are no eligible outcomes for 2017 or 2021–2025.

The earlier v1 experiment (persistence MAE 2.04 vs Poisson 1.83 on 23 rows, 2007–2009) is preserved in the [v1 hindcast report](indian_coal_safety_data/capstone_submission_policy_target_v1_20261027/hindcast_report.md) as a historical result.

## Setup and run

### Python environment

The project already contains a `venv/`. To install or refresh dependencies in that environment:

```bash
cd "/Users/bhavyadavid/Desktop/coal-mine-safety-risk-forecasting"
venv/bin/python -m pip install -r requirements.txt
```

If setting up on another computer, create a virtual environment first (`python3 -m venv venv`) and then install the requirements.

### Rebuild the active data and model outputs

```bash
venv/bin/python -m ml.build_target_v2
venv/bin/python -m ml.evaluation.exposure_models
```

These rebuild target table v2 and the exposure-model results from the archived DGMS extractions. They write only to their own dated folders.

Re-extracting the DGMS volumes needs `pdfplumber`, which this venv lacks; see `indian_coal_safety_data/dgms_statistics_of_mines_vol1_20261028/extract_som_vol1.py`.

### Quick start for a demo

```bash
./start_demo.sh
```

Starts the API on port 8002 and the UI on port 5174 (open http://localhost:5174). It uses separate ports so an older API process on 8001 cannot be shown by mistake. Stop with Ctrl+C.

### Start the Indian API

In terminal 1:

```bash
venv/bin/uvicorn backend.india_app:app --host 127.0.0.1 --port 8001
```

Health check: `http://127.0.0.1:8001/api/india/health`  
API docs: `http://127.0.0.1:8001/docs`

### Start the frontend

In terminal 2:

```bash
cd frontend
npm run dev
```

Open `http://localhost:5173`. Vite proxies `/api` to the Indian-only API on port 8001 (override with `MINESIGHT_API=http://127.0.0.1:<port> npm run dev`).

If an older API process is already on port 8001, stop and restart it: uvicorn loads the code at start-up, so an old process keeps serving the old app.

## Verification commands

```bash
venv/bin/python -m pytest -q tests/test_india_capstone.py tests/test_data_integrity.py tests/test_sa_si_eligibility.py tests/test_som_panel.py tests/test_target_v2.py tests/test_exposure_models.py
cd frontend && npm run build
```

These are the Indian research tests (26 tests; verified from a clean clone on 2026-10-28). The full suite (`venv/bin/python -m pytest -q`) also runs the legacy MSHA tests, which need `bcrypt` and the git-ignored MSHA database; they are not part of the Indian research.

Use `venv/bin/python` directly: `source venv/bin/activate` currently activates the Antigravity scratch environment instead.

The capstone demo checklist is [here](indian_coal_safety_data/capstone_submission_20261026/demonstration_checklist.md). It explains how to present the forecast and the limits without overstating the evidence.

## Deliverables

Active outputs:

- `indian_coal_safety_data/fatal_accident_target_table_v2_20261028/`: target table v2, Amendment A1 decision log, other-measure views.
- `indian_coal_safety_data/dgms_statistics_of_mines_vol1_20261028/`: DGMS source PDFs, cell-level extraction, arithmetic checks.
- `indian_coal_safety_data/evaluation_exposure_models_20261028/`: hindcast predictions, summary, pairwise comparisons, subsidiary rates.

Earlier v1 experiment outputs (historical) are under `indian_coal_safety_data/capstone_submission_policy_target_v1_20261027/`:

- `eligible_fatal_accident_target.csv` and `exact_lag_samples.csv`
- `model_comparison.csv`, `out_of_time_predictions.csv`, `pipeline_manifest.json`
- `poisson_hindcast_model.joblib`, `model_coefficients.csv`, `hindcast_feature_contributions.csv`
- `hindcast_report.md`

## Source and interpretation notes

Fatal accidents are events; fatalities are persons. Serious accidents and the two serious-injury measures in the mine annexure are separate. Company aggregates, subsidiaries and mine records are not combined as independent observations. DGMS and Ministry tables show unresolved differences for several years; all published vintages and limitations remain documented. Model explanations are associations, not causal effects.

The application is a research prototype. The current target does not support current-year forecasting or operational safety decisions.

# Archive — material not used in the Indian research

Moved here on 2026-10-29 to keep the project folder clear. Nothing was deleted or changed; only locations moved.
None of these files are used by the MineSight Indian dataset, models, tests or application.

## `phase2_msha_us_data/` — Phase-2 prototype on US (MSHA) data

The earlier prototype built on US Mine Safety and Health Administration data, before the project moved to Indian data only.

| Old location | New location |
|---|---|
| `data/` (raw MSHA files, samples, processed data, 3.2 GB; raw and processed files are not in git) | `phase2_msha_us_data/data/` |
| `models/` (trained classifiers, SHAP outputs) | `phase2_msha_us_data/models/` |
| `database/` (SQLite database, setup script, schema) | `phase2_msha_us_data/database/` |
| `notebooks/Model_Evaluation.ipynb` | `phase2_msha_us_data/notebooks/` |
| `docs/` (Phase-2 progress report and meeting guide) | `phase2_msha_us_data/docs/` |
| `scripts/` (sample-data and report generators) | `phase2_msha_us_data/scripts/` |
| `run_pipeline.py` | `phase2_msha_us_data/run_pipeline.py` |
| `backend/app/`, `backend/routes/`, `backend/services/`, `backend/utils/`, `backend/auth.py` | `phase2_msha_us_data/backend/` |
| `ml/config.py`, `ml/features/`, `ml/models/`, `ml/prediction/`, `ml/preprocessing/` | `phase2_msha_us_data/ml/` |
| `ml/evaluation/model_evaluator.py`, `ml/explainability/shap_explainer.py` | `phase2_msha_us_data/ml/evaluation/`, `…/ml/explainability/` |
| `tests/test_api.py`, `test_forecasting.py`, `test_features.py`, `test_models.py`, `test_target.py` | `phase2_msha_us_data/tests/` |
| `frontend/src/App.jsx`, `api.js`, `featureLabels.js`, `pages/` | `phase2_msha_us_data/frontend_src/` |

The code here expects its original locations, so it will not run from the archive without moving it back.

## `superseded_indian_versions/` — earlier Indian versions replaced by the current app

| Old location | New location |
|---|---|
| `backend/india_app_backup.py`, `backend/india_app_enhanced_200row_archive.py` | `superseded_indian_versions/backend/` |
| `ml/india_pipeline.py`, `ml/india_enhanced_pipeline.py` | `superseded_indian_versions/ml/` |
| `frontend/src/IndiaApp_backup.jsx`, `IndiaApp_backup.css`, `IndiaApp_enhanced_200row_archive.jsx` | `superseded_indian_versions/frontend_src/` |

The 200-row panel these used is superseded (rows outside the source policy and spliced source editions); see `indian_coal_safety_data/evaluation_audit_20261028/AUDIT_REPORT_20261028.md`.

## Other


Audit inventories written before 2026-10-29 (e.g. `indian_coal_safety_data/project_audit_20261026/project_artifact_inventory.csv`) list these files at their old locations; use the tables above to find them.

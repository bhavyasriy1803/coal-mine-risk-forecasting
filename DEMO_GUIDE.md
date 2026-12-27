# Demo guide: where everything is (click a link)

Open this file in VS Code and press **Cmd + Shift + V** (preview). Every blue link opens the file.

## Start / run
| Task | Command (type in the VS Code terminal) |
|---|---|
| Start the app | `./start_demo.sh` → open http://localhost:5174 |
| Run all 62 tests | `venv/bin/python -m pytest tests -v` |
| Run the model (back-test, safe: reproduces the same results) | `venv/bin/python -m ml.evaluation.evaluate_v3` |
| List / add / remove users | `venv/bin/python -m backend.india_auth list-users` · `add-user ravi --name "Ravi Kumar"` · `remove-user ravi` |
| Never type | `source venv/bin/activate` |

## 1. Data: sources and how the dataset was built
| If asked about | Open |
|---|---|
| Source PDFs and SHA-256 checksums | [source_pdf_manifest.csv](source_pdf_manifest.csv) |
| Data extraction (SANKET 2016–2022) | [extract_sanket.py](indian_coal_safety_data/sanket_2016_2022_extraction_20261028/extract_sanket.py) |
| Data extraction (Statistics of Mines 2010–2015) | [extract_som_vol1.py](indian_coal_safety_data/dgms_statistics_of_mines_vol1_20261028/extract_som_vol1.py) |
| Verification checks (812 / 812) | [sanket_cause_table_checks.csv](indian_coal_safety_data/sanket_2016_2022_extraction_20261028/sanket_cause_table_checks.csv) |
| Rule book (source-selection policy, A1, A2) | [source_selection_policy.md](indian_coal_safety_data/model_readiness_review_20261027/source_selection_policy.md) |
| Dataset build code | [build_target_v3.py](ml/build_target_v3.py) → `def build` |
| **The dataset (186 rows)** | [fatal_accident_target_table.csv](indian_coal_safety_data/fatal_accident_target_table_v3_20261028/fatal_accident_target_table.csv) |

## 2. Model: features, training, evaluation
| If asked about | Open |
|---|---|
| Feature extraction (X = subsidiary + last year, Y = fatal accidents) | [india_policy_target_pipeline.py](ml/india_policy_target_pipeline.py) → `def make_exact_lag_samples` (line 68) |
| **Training / back-test (6 methods)** | [rolling_origin.py](ml/evaluation/rolling_origin.py) → line 85 `train, test` |
| Scoring (MAE, RMSE, Poisson deviance, bias) | [evaluate_v3.py](ml/evaluation/evaluate_v3.py) → `def full_metrics` |
| **Evaluation results (report)** | [EVALUATION_V3_REPORT.md](indian_coal_safety_data/evaluation_v3_20261028/EVALUATION_V3_REPORT.md) |
| Scores of the 6 methods | [A_v3_lagFA_2010_2022_metrics.csv](indian_coal_safety_data/evaluation_v3_20261028/A_v3_lagFA_2010_2022_metrics.csv) |
| All 600 predictions (actual vs predicted) | [A_v3_lagFA_2010_2022_predictions.csv](indian_coal_safety_data/evaluation_v3_20261028/A_v3_lagFA_2010_2022_predictions.csv) |
| 90% range held 91% | [outlook_interval_calibration.csv](indian_coal_safety_data/evaluation_v3_20261028/outlook_interval_calibration.csv) |
| Why the error is ~2, not 0 (noise floor) | [noise_floor README](indian_coal_safety_data/noise_floor_20261129/README.md) |

## 3. Hypotheses and SHAP
| If asked about | Open |
|---|---|
| Hypothesis test code | [hypothesis_tests.py](ml/analysis/hypothesis_tests.py) |
| **Hypothesis results (report)** | [HYPOTHESIS_TESTS_REPORT.md](indian_coal_safety_data/hypothesis_tests_20261102/HYPOTHESIS_TESTS_REPORT.md) |
| SHAP code | [shap_v3.py](ml/explainability/shap_v3.py) |
| SHAP for 2023 (SECL breakdown) | [shap_outlook_2023.csv](indian_coal_safety_data/explainability_shap_20261028/shap_outlook_2023.csv) |

## 4. Application
| If asked about | Open |
|---|---|
| **Prediction logic** (3-year average, Poisson ranges) | [india_app.py](backend/india_app.py) → `def outlook` (line 252) |
| Risk by cause | [india_app.py](backend/india_app.py) → `def future_causes` (line 423) |
| Sign-in, password hashing, lockout | [india_auth.py](backend/india_auth.py) |
| Frontend pages | [IndiaApp.jsx](frontend/src/IndiaApp.jsx) |
| Sign-in tests | [test_india_auth.py](tests/test_india_auth.py) |
| Libraries | [requirements.txt](requirements.txt) |
| Start script | [start_demo.sh](start_demo.sh) |

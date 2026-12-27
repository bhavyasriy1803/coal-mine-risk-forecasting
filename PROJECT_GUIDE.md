# MineSight — project folder guide

**Project:** Explainable AI-based coal mine safety risk assessment and forecasting, using Indian data only (DGMS and Ministry of Coal).
**Unit analysed:** fatal accidents per CIL subsidiary per calendar year, 1999–2022 (eight subsidiaries: BCCL, CCL, ECL, MCL, NCL, NEC, SECL, WCL).

This page explains what every top-level folder is for and where to find the key results. Folder layout last organised 2026-10-29.

## How the project fits together

```
Official Indian sources (DGMS, Ministry of Coal, Parliament answers)
      │  find, download, record checksum            → source_pdf_manifest.csv
      ▼
Extraction and verification (per period, per source) → indian_coal_safety_data/  (stages 1–4 below)
      │  source-selection policy + conflict decisions
      ▼
Dataset: fatal-accident target table v3 (186 rows)  → indian_coal_safety_data/fatal_accident_target_table_v3_20261028/
      │
      ▼
Models and back-testing (ml/)                       → indian_coal_safety_data/evaluation_v3_20261028/
Explainable AI, SHAP (ml/explainability/)           → indian_coal_safety_data/explainability_shap_20261028/
      │
      ▼
Application: API (backend/) + website (frontend/)   → ./start_demo.sh, then http://localhost:5174
Tests (tests/): 62 automated checks of data, models, statistics, API and sign-in
```

## Top-level folders and files

| Folder / file | What it is |
|---|---|
| `indian_coal_safety_data/` | **All research data**: source documents, extraction, verification, audits, the final dataset, evaluation results and SHAP outputs. See the map below. |
| `ml/` | Python code that builds the dataset and runs the models and evaluation. |
| `backend/` | The API that serves results to the website (`india_app.py`) and the sign-in system (`india_auth.py`). |
| `frontend/` | The website (React). Main screen `src/IndiaApp.jsx`, sign-in `src/LoginPage.jsx`. |
| `tests/` | Automated tests (`pytest`, 62). Run: `venv/bin/python -m pytest tests -q` |
| `research papers/` | Literature reviewed for the project (methods only; no foreign data is used). |
| `archive/` | Earlier work **not used** in the Indian research: Phase-2 MSHA (US data) prototype and superseded Indian versions. See `archive/README.md`. |
| `config/` | Sign-in accounts (passwords stored only as hashes). Not in git. |
| `start_demo.sh` | Starts the application. |
| `README.md` | Main research record (objective, data, results history). |
| `source_pdf_manifest.csv` | Every source PDF: path, size, SHA-256 checksum. |
| `requirements.txt`, `venv/` | Python packages and the project's Python environment. |

## Code: which file does what

| Stage | File |
|---|---|
| Extract DGMS Statistics of Mines (2010–2015) | `ml/som_panel.py` |
| Extract DGMS SANKET (2016–2022) | `ml/sanket_panel.py`, `indian_coal_safety_data/sanket_2016_2022_extraction_20261028/extract_sanket*.py` |
| Serious accidents / injuries eligibility | `ml/sa_si_eligibility.py` |
| Build the dataset (target v3) | `ml/build_target_v3.py` (earlier: `build_target_v2.py`, `india_policy_target_pipeline.py`) |
| Data integrity checks | `ml/data_integrity.py` |
| Models and rolling back-test (2010–2022) | `ml/evaluation/evaluate_v3.py`, `rolling_origin.py` |
| Exposure model (rate × manshifts, 2013–2016) | `ml/evaluation/exposure_models.py` |
| Explainable AI (SHAP) | `ml/explainability/shap_v3.py` |
| Hypothesis tests (7 statistical tests) | `ml/analysis/hypothesis_tests.py` |
| API: predictions, causes, trends, SHAP | `backend/india_app.py` |
| Sign-in | `backend/india_auth.py` |
| Website | `frontend/src/IndiaApp.jsx`, `LoginPage.jsx`, `session.js` |

## `indian_coal_safety_data/` map (in the order the work was done)

Folder names end in the date they were created (YYYYMMDD). Each folder has its own report (`.md`). Folders are never overwritten: a newer version gets a new folder.

**Start here:** `README.md` (data index) · current dataset `fatal_accident_target_table_v3_20261028/` · current results `evaluation_v3_20261028/EVALUATION_V3_REPORT.md`.

### 1. Finding sources and first collection (26–27 Oct)
| Item | Contents |
|---|---|
| `historical_data_source_research_report_20261026.md`, `full_historical_coverage_research_report.md`, `historical_mine_level_source_verification_20261026.md` | Which Indian sources exist and what years they cover |
| `source_inventory.csv`, `project_file_catalog.csv`, `dgms_pdf_discovery.json` | Lists of sources and files found |
| `historical_expansion_20261026/`, `expanded_collection/`, `historical_company_safety/` | First collected and audited data |
| `indian_only_data_inventory_v1_20261027/` | Inventory confirming Indian-only data |
| `mine_level/` | Mine-wise accident records (Lok Sabha Question 181, 2020–2024); shown in the app, not used for modelling |
| Source PDFs at the top (`DGMS_SANKET_2024.pdf`, `Data 2015.pdf`, `MoC_AR_*.pdf`) | Original documents; listed with checksums in `source_pdf_manifest.csv` |
| `moc_ch8_*.csv`, `sanket_table_p*.csv`, `extract_and_compile.py`, `indian_coal_safety_data.csv`, `data_quality_report.md` | Early table extractions from those PDFs (kept as a record; superseded by the verified extractions in stage 3) |

### 2. Verifying values against sources, period by period (26–28 Oct)
| Folder | Period / topic |
|---|---|
| `subsidiary_source_verification_20261026/` | First verification pass |
| `subsidiary_source_verification_1999_2004_20261027/` | 1999–2004 |
| `subsidiary_source_verification_2005_2006_dgms_vintage_20261027/`, `subsidiary_source_verification_2005_2008_20261026/` | 2005–2008 |
| `subsidiary_source_verification_2013_2016_20261027/` | 2013–2016 |
| `subsidiary_source_verification_2017_2019_20261027/` | 2017–2019 (also holds the SANKET 2016–2022 PDF) |
| `subsidiary_source_verification_2020_2023_20261027/`, `fatal_accident_source_reconstruction_2021_2022_20261027/` | 2020–2023 |
| `dgms_2015_source_assessment_20261027/` | DGMS 2015 source check |
| `sa_si_verification_20261028/` | Serious accidents and serious injuries |

### 3. Extracting the statutory DGMS publications (28 Oct)
| Folder | Contents |
|---|---|
| `dgms_statistics_of_mines_vol1_20261028/` | DGMS Statistics of Mines Vol. I, 2010–2015: accidents and manshifts |
| `sanket_2016_2022_extraction_20261028/` | DGMS SANKET 2016–2022: accidents by company, and cause-wise tables (812/812 arithmetic checks pass) |

### 4. Audits, rules and decisions (26–28 Oct)
| Folder | Contents |
|---|---|
| `project_audit_20261026/` and its three `_…` follow-ups | Whole-project audit, DGMS discrepancies, fatal-accident verification, integration |
| `complete_data_audit_20261027/` | Complete dataset audit and source table index |
| `model_readiness_review_20261027/` | **Source-selection policy** (`source_selection_policy.md`, Amendments A1/A2) and conflict register |
| `row_level_source_decisions_20261027/` | Decision for every subsidiary-year |
| `fatal_accident_exclusion_review_20261027/` | Which rows were excluded and why |
| `predictor_availability_audit_20261027/`, `predictor_source_screening_20261027/`, `predictor_and_recent_target_audit_20261027/` | Which predictors exist in Indian sources and whether forecasting is feasible |
| `evaluation_audit_20261028/` | Handover audit of the earlier model results |

### 5. Dataset versions
| Folder | Status |
|---|---|
| `fatal_accident_target_table_v1_20261027/` | v1: 110 rows (superseded) |
| `fatal_accident_target_table_v2_20261028/` | v2: 143 rows, adds DGMS 2010–2015 (superseded) |
| **`fatal_accident_target_table_v3_20261028/`** | **v3: 186 rows, adds SANKET 2016–2022. Used by the app.** |

### 6. Models, results and explanations
| Folder | Status |
|---|---|
| `capstone_submission_20261026/`, `enhanced_model_output/` | Earliest results on the 200-row panel (superseded) |
| `capstone_submission_policy_target_v1_20261027/` | Back-test on target v1 (historical result) |
| `evaluation_exposure_models_20261028/` | Exposure model on target v2 (historical result) |
| **`evaluation_v3_20261028/`** | **Current results: rolling back-test 2010–2022, horizon errors, calibration** |
| **`explainability_shap_20261028/`** | **Current SHAP explanations** |
| **`hypothesis_tests_20261102/`** | **Seven hypothesis tests: results table, details and report** |

## Key results at a glance

- Dataset: 186 verified subsidiary-years, 1999–2022; at least 7 of 8 subsidiaries every year 2006–2022.
- Best predictor (back-test 2010–2022): 3-year average, MAE 2.17 fatal accidents, versus Gradient Boosting 2.46 and persistence 2.54.
- 90% prediction ranges contained 91% of actual outcomes.
- Application: risk prediction 2023–2026 with ranges, future risk by DGMS cause, cause trends, exposure-adjusted risk profile, accident causes, SHAP explanations.

## Running the application

```bash
./start_demo.sh
```

Open http://localhost:5174 and sign in. The first run asks you to create an account; add more with `venv/bin/python -m backend.india_auth add-user <username> --name "Full name"`.

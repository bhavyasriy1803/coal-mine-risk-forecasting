# Coal Mine Safety Risk Forecasting System
## Phase 2 — Progress Report

**Project Title:** Coal Mine Safety Risk Forecasting using Machine Learning  
**Date:** 11 September 2026  
**Phase:** Phase 2 — Implementation & Model Development

---

## 1. Project Overview

This project builds a machine learning-based system to **forecast safety risk levels at coal mines** using historical data from the U.S. Mine Safety and Health Administration (MSHA). The system predicts whether a mine will have **Low**, **Medium**, or **High** risk in a given year, enabling proactive safety interventions.

---

## 2. What Has Been Completed in Phase 2

### ✅ 2.1 Data Collection & Organization

- Downloaded **8 datasets** from the MSHA Open Data Portal covering 2000–2025:

| Dataset | Records | Size | Description |
|---------|--------:|-----:|-------------|
| Accidents | ~274,000 | 218 MB | Every accident/injury at US mines |
| Mines | ~92,000 | 38 MB | Mine registry (location, type, status) |
| Production (Yearly) | ~659,000 | 57 MB | Employment hours, coal production |
| Inspections | ~1,157,000 | 331 MB | MSHA inspection events |
| Violations | ~3,098,000 | 1.3 GB | Safety violations, penalties |
| Coal Dust Samples | ~3,022,000 | 1.0 GB | Respirable dust measurements |
| Area Samples | ~8,700 | 2.3 MB | Air quality samples |
| 107(a) Orders | ~3,900 | 595 KB | Imminent danger closure orders |

- Additionally collected **weather data** for 8 coal mining regions (2000–2024) from the Open-Meteo API.
- Created **sample CSV files** (200 rows each) for every dataset for easy viewing.
- Created comprehensive **data documentation** (`data/README.md`).

---

### ✅ 2.2 Data Preprocessing & Integration

**Module:** `ml/preprocessing/`

| File | Purpose |
|------|---------|
| `data_loader.py` | Reads pipe-delimited MSHA text files, handles encoding, cleans string columns, filters to coal mines |
| `data_integrator.py` | Aggregates all datasets to mine-year level and merges them into one integrated dataset |

**What was done:**
- Read raw pipe-delimited (`|`) text files with `latin-1` encoding
- Filtered all datasets to **coal mines only** (`COAL_METAL_IND = 'C'`)
- Aggregated individual records to **mine-year level** (one row per mine per year):
  - Accidents → total count, fatalities, serious injuries, days lost, hazard categories
  - Production → total employee hours, employees, coal tonnage, mine type (underground/surface)
  - Inspections → inspection count and hours
  - Violations → total violations, S&S violations, penalties
- Merged all datasets on `MINE_ID + CAL_YR` using production as the base table
- Joined static mine info (coordinates, gas category, status)
- Integrated weather data, coal dust samples, and closure orders
- Calculated **MSHA-standard accident rate** (per 200,000 employee hours)
- Applied filters: year range 2000–2025, minimum 2,000 employee hours/year

**Output:** `integrated_mine_year.csv` — **~52,000 mine-year records** with **50+ columns**

---

### ✅ 2.3 Feature Engineering

**Module:** `ml/features/temporal_features.py`

Designed **97 features** across 4 categories, ensuring **no future information leakage** (all features for year T use only data from years before T):

| Feature Category | Count | Examples |
|-----------------|------:|---------|
| **Lag Features** (t-1, t-2) | ~40 | Previous year's accidents, violations, inspections, hazard counts |
| **Rolling Statistics** (3-year) | ~14 | 3-year rolling mean & max of accidents, violations, accident rate |
| **Trend Features** | ~16 | Year-over-year change in accidents, violations, employees, production |
| **Rate Features** | ~6 | Violation rate, S&S violation rate, inspection rate, severity rate |
| **Mine Characteristics** | ~5 | Mine type (Underground/Surface), gas category, methane liberation |
| **Current Year Context** | ~16 | Employee hours, employees, production, inspections, violations |

**Output:** `featured_mine_year.csv` — **~52,000 rows × 100+ columns**

---

### ✅ 2.4 Target Variable Construction

**Module:** `ml/features/target_construction.py`

- **Target:** Risk category (Low / Medium / High) based on accident incidence rate
- **Formula:** `accident_rate = (total_accidents × 200,000) / total_employee_hours`
- **Method:** Percentile-based thresholds computed **only from training data** (to prevent data leakage)
  - LOW: accident rate ≤ 0.0 (zero accidents)
  - MEDIUM: 0.0 < accident rate ≤ 4.83
  - HIGH: accident rate > 4.83
- Built-in **validation checks** for class balance and missing values

---

### ✅ 2.5 Model Training

**Module:** `ml/models/train_models.py`

Trained **3 classification models** using a strict **temporal train/test split**:

| Parameter | Value |
|-----------|-------|
| Training period | 2003 – 2020 (26,849 samples) |
| Testing period | 2021 – 2024 (3,307 samples) |
| Number of features | 97 |
| Feature scaling | StandardScaler |

**Models trained:**

| # | Model | Description |
|---|-------|-------------|
| 1 | **Logistic Regression** | Baseline model, interpretable, good for establishing performance floor |
| 2 | **Random Forest** | Ensemble of decision trees, handles non-linearity and feature interactions |
| 3 | **XGBoost** | Gradient boosted trees, typically strong on tabular data |

All trained models are saved as `.pkl` files in the `models/` directory.

---

### ✅ 2.6 Model Evaluation

**Module:** `ml/evaluation/model_evaluator.py`

Comprehensive evaluation with **safety-critical focus** (emphasis on detecting High-risk mines):

| Metric | Logistic Regression | Random Forest | XGBoost |
|--------|:------------------:|:-------------:|:-------:|
| **Accuracy** | 74.6% | 74.2% | 72.9% |
| **F1-Score (Macro)** | 0.663 | 0.678 | 0.663 |
| **F1-Score (Weighted)** | 0.739 | 0.743 | 0.730 |
| **ROC-AUC (Macro)** | 0.861 | **0.880** | 0.879 |
| **High Risk — Recall** | 40.2% | **49.2%** | 47.7% |
| **High Risk — Precision** | 60.8% | 59.5% | 56.4% |
| **High Risk — F1** | 48.4% | **53.9%** | 51.7% |

> **Best Model: Random Forest** — highest ROC-AUC (0.880) and best at detecting High-risk mines (49.2% recall, 53.9% F1).

Evaluation results saved in `models/evaluation/` (per-model JSON metrics + comparison CSV).

---

### ✅ 2.7 Model Explainability (SHAP)

**Module:** `ml/explainability/shap_explainer.py`

- Implemented **SHAP (SHapley Additive exPlanations)** for model interpretability
- Supports all 3 model types:
  - `TreeExplainer` for Random Forest and XGBoost
  - `LinearExplainer` for Logistic Regression
- Can generate:
  - **Global feature importance** (which features matter most overall)
  - **Per-mine explanations** (why a specific mine was predicted as high risk)
- Uses careful language — SHAP shows model reasoning, not causal proof

---

### ✅ 2.8 What-If Scenario Engine

**Module:** `ml/prediction/whatif_engine.py`

- Allows users to modify input conditions and see how predicted risk changes
- Example: "What if we increase inspections by 50%? Does the predicted risk go down?"
- Validates inputs against training data ranges
- Returns risk probabilities for all three classes (Low, Medium, High)

---

### ✅ 2.9 Database Layer

**Module:** `database/setup_db.py`

- Created **SQLite database** (`coal_mine_safety.db`, ~3.8 MB)
- Schema includes:
  - `mines` table — static mine information
  - `mine_years` table — core mine-year analytical records
- Database seeded from the processed integrated dataset

---

### ✅ 2.10 Backend API

**Module:** `backend/app/main.py`

- Built a **FastAPI REST API** (659 lines) serving the React dashboard
- Key API endpoints cover:
  - Dashboard statistics & summary data
  - Mine search & exploration
  - Risk prediction for individual mines
  - Trend analysis
  - Hazard breakdown
  - Model performance metrics
  - What-If scenario analysis
- CORS enabled for frontend communication

---

### ✅ 2.11 Frontend Dashboard

**Module:** `frontend/` (React + Vite)

Built **8 interactive pages**:

| Page | File | Description |
|------|------|-------------|
| Dashboard | `Dashboard.jsx` | Overview statistics, risk distribution, key metrics |
| Mine Explorer | `MineExplorer.jsx` | Search and browse mines with filters |
| Mine Detail | `MineDetail.jsx` | Detailed view of individual mine history |
| Risk Prediction | `RiskPrediction.jsx` | Predict risk for a selected mine |
| Risk Trends | `Trends.jsx` | Historical trend analysis and charts |
| Hazard Analysis | `HazardAnalysis.jsx` | Breakdown by hazard categories |
| Model Performance | `ModelPerformance.jsx` | Compare model metrics and accuracy |
| What-If Analysis | `WhatIf.jsx` | Interactive scenario testing |

---

### ✅ 2.12 End-to-End Pipeline

**File:** `run_pipeline.py`

A single master script that runs the **complete ML pipeline end-to-end**:

```
Step 1: Data Integration     → Load & merge all MSHA datasets
Step 2: Feature Engineering  → Create 97 temporal features
Step 3: Target Construction  → Build risk labels (Low/Medium/High)
Step 4: Temporal Split       → Train (2003-2020) / Test (2021-2024)
Step 5: Feature Preparation  → Scale features
Step 6: Model Training       → Train 3 models
Step 7: Model Evaluation     → Evaluate & compare
Step 8: Save Everything      → Models, metrics, metadata
```

Run with: `python run_pipeline.py`

---

## 3. Project Structure

```
coal-mine-safety-risk-forecasting/
│
├── data/
│   ├── raw/                     # 8 MSHA datasets (~3 GB total)
│   ├── samples/                 # Clean CSV samples (200 rows each)
│   ├── processed/               # Integrated & featured datasets
│   └── README.md                # Complete data documentation
│
├── ml/
│   ├── preprocessing/
│   │   ├── data_loader.py       # Reads raw MSHA files
│   │   └── data_integrator.py   # Merges all data to mine-year level
│   ├── features/
│   │   ├── temporal_features.py # 97 engineered features
│   │   └── target_construction.py # Risk label construction
│   ├── models/
│   │   └── train_models.py      # Trains LR, RF, XGBoost
│   ├── evaluation/
│   │   └── model_evaluator.py   # Evaluation metrics
│   ├── explainability/
│   │   └── shap_explainer.py    # SHAP-based explanations
│   └── prediction/
│       └── whatif_engine.py     # What-If scenario analysis
│
├── models/                      # Saved trained models (.pkl)
│   ├── logistic_regression.pkl
│   ├── random_forest.pkl
│   ├── xgboost.pkl
│   ├── scaler.pkl
│   └── evaluation/              # Model comparison results
│
├── database/
│   ├── setup_db.py              # SQLite DB creation & seeding
│   └── coal_mine_safety.db      # Database file
│
├── backend/
│   └── app/main.py              # FastAPI REST API
│
├── frontend/                    # React + Vite dashboard
│   └── src/
│       ├── App.jsx              # Main app with routing
│       └── pages/               # 8 dashboard pages
│
├── scripts/
│   └── generate_data_samples.py # Sample CSV generator
│
├── run_pipeline.py              # Master pipeline script
└── requirements.txt             # Python dependencies
```

---

## 4. Technologies Used

| Category | Technologies |
|----------|-------------|
| **Language** | Python 3.14, JavaScript (React) |
| **Data Processing** | Pandas, NumPy |
| **Machine Learning** | Scikit-learn, XGBoost |
| **Explainability** | SHAP |
| **Backend** | FastAPI, Uvicorn |
| **Frontend** | React, Vite, Lucide Icons |
| **Database** | SQLite |
| **Visualization** | Plotly, Matplotlib, Seaborn |

---

## 5. Key Results Summary

- **Dataset:** ~52,000 mine-year records from 2000–2025 covering all US coal mines
- **Features:** 97 engineered features with strict no-future-leakage guarantee
- **Best Model:** Random Forest — **74.2% accuracy**, **0.880 ROC-AUC**
- **High-Risk Detection:** 49.2% recall for identifying high-risk mines (safety-critical metric)
- **Full-Stack System:** End-to-end pipeline from raw data → trained models → REST API → interactive dashboard

---

## 6. What Remains (Phase 3 / Future Work)

- [ ] Improve High-risk recall through hyperparameter tuning or ensemble methods
- [ ] Add cross-validation for more robust evaluation
- [ ] Complete frontend integration testing
- [ ] Deploy the application (cloud hosting)
- [ ] Add more visualization charts to the dashboard
- [ ] Write unit tests
- [ ] Final project documentation and report

---

*Prepared by: Bhavya David*  
*Project: Coal Mine Safety Risk Forecasting System*

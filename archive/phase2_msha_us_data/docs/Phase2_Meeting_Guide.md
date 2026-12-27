# Guide Meeting Preparation

## What To Discuss With Dr. Thenmozhi S — Phase 2 Update

---

## Step 1: Opening (Keep It Simple)

> "Ma'am, I've made significant progress on the Coal Mine Safety project since our last meeting. I've completed the full ML pipeline — from raw data all the way to trained models and a working dashboard. Let me show you."

---

## Step 2: Show the Data Organization

Open your laptop with the `data/` folder visible and explain:

> "First, I organized all the raw data properly. I collected 8 official MSHA government datasets — over 8 million records total — and created clean sample CSVs so everything is easy to view."

Open the `data/samples/` folder and show a few CSV files in Excel/VS Code:

| # | Dataset | What It Contains | Records | Why It's Useful for Risk Prediction |
|---|---------|-----------------|--------:|--------------------------------------|
| 1 | **Accidents** | Who got hurt, severity, hazard type | 274K+ | This is our **target variable** — we predict future accident rates from past patterns. Also gives us lag features like "how many accidents did this mine have last year?" |
| 2 | **Violations** | Safety violations, penalties, S&S flags | 3.1M+ | Mines with more violations (especially S&S — Significant & Substantial) tend to have more accidents. Strong leading indicator of risk |
| 3 | **Inspections** | Inspection dates, hours spent | 1.2M+ | More inspections = more oversight. Helps the model learn whether inspection frequency correlates with fewer accidents |
| 4 | **Production** | Employee hours, coal output, employees | 659K+ | Used to normalize rates (accidents per 200K hours). Also, larger mines or mines with sudden workforce changes may have different risk profiles |
| 5 | **Mines** | Location, type (underground/surface), gas category | 92K+ | Underground mines are inherently riskier than surface mines. Gas category indicates methane explosion risk. Location links to weather data |
| 6 | **Coal Dust** | Respirable dust concentration levels | 3.0M+ | High dust = respiratory hazards + explosion risk. Mines with dust exceedances are less safe |
| 7 | **107(a) Orders** | Imminent danger shutdown orders | 3.9K+ | The most severe enforcement action — mine was so dangerous MSHA shut it down immediately. Strong signal of a high-risk mine |
| 8 | **Weather** | Temperature, rainfall, snowfall, storms | 200 | Extreme weather (flooding, freeze-thaw cycles, storms) can cause roof collapses, equipment failures, and transportation hazards |

> "These are small 200-row samples. The actual raw files are over 3 GB total — too large to open directly, so I wrote a script to generate these clean samples."

Also open `data/README.md` and scroll through it:

> "I also created full documentation for all the data — what each file contains, column descriptions, how everything connects."

---

## Step 3: Explain the Data Integration

Open `data/processed/integrated_mine_year.csv` in VS Code (just show the columns):

> "I merged all 8 datasets into one integrated file. Each row is one mine in one year. The final dataset has about 52,000 mine-year records with 50+ columns covering accidents, production, inspections, violations, dust levels, weather, and mine characteristics."

**If she asks how you merged them:**

> "I used MINE_ID and year as the join keys. Production data is the base table — it tells us which mines were active each year. Then I left-joined accidents, inspections, violations, dust samples, and weather data. Mines with no accidents in a year get zero, not missing values."

Show her the pipeline flow:

```
8 Raw .txt Files (pipe-delimited, 3 GB)
        ↓
   data_loader.py (reads, cleans, filters to coal mines)
        ↓
   data_integrator.py (aggregates to mine-year, merges all)
        ↓
   integrated_mine_year.csv (52,000 rows × 50 columns)
        ↓
   temporal_features.py (97 engineered features)
        ↓
   featured_mine_year.csv (52,000 rows × 100+ columns)
```

---

## Step 4: Show the Feature Engineering

> "I engineered 97 features from the integrated data. The key thing is — I made sure there's no data leakage. To predict risk for year 2023, I only use data from 2022 and earlier. Never the current year."

**Feature categories (if she asks for details):**

| Category | What It Is | Example |
|----------|-----------|---------|
| Lag Features (t-1, t-2) | Last year's and 2-years-ago values | "This mine had 5 accidents last year" |
| Rolling Averages (3-year) | 3-year moving average | "Average 3.2 accidents over past 3 years" |
| Trend Features | Year-over-year change | "Accidents increased by 40% from last year" |
| Rate Features | Normalized per 200K hours | "15 violations per 200K employee hours" |
| Mine Characteristics | Static mine info | Underground vs Surface, gas category |

---

## Step 5: Show the Model Results (Most Important Part)

> "I trained 3 classification models to predict whether a mine will have Low, Medium, or High risk. I used a temporal split — training on 2003–2020 data and testing on 2021–2024. This simulates real forecasting."

Show this comparison table:

| Model | Accuracy | ROC-AUC | High-Risk Recall | High-Risk F1 |
|-------|:--------:|:-------:|:-----------------:|:------------:|
| Logistic Regression | 74.6% | 0.861 | 40.2% | 48.4% |
| **Random Forest** | **74.2%** | **0.880** | **49.2%** | **53.9%** |
| XGBoost | 72.9% | 0.879 | 47.7% | 51.7% |

> "Random Forest performed best overall. It has 0.88 ROC-AUC and detects about 49% of high-risk mines correctly. For a safety system, recall for high-risk mines is the most important metric — we don't want to miss dangerous mines."

**If she asks why accuracy isn't higher:**

> "This is a 3-class problem with imbalanced data, and we're using a strict temporal split — predicting the actual future, not random cross-validation. 74% accuracy with 0.88 AUC is solid for this kind of real-world forecasting task."

---

## Step 6: Show the Full-Stack System

> "I also built the full application stack — a FastAPI backend, SQLite database, and React dashboard."

Mention the **8 dashboard pages** you built:

| Page | What It Does |
|------|-------------|
| Dashboard | Overview stats — total mines, accidents, risk distribution |
| Mine Explorer | Search and browse mines with filters |
| Mine Detail | Deep-dive into a single mine's history |
| Risk Prediction | Predict risk level for any mine |
| Risk Trends | Charts showing trends over time |
| Hazard Analysis | Breakdown by hazard type (roof falls, machinery, etc.) |
| Model Performance | Compare all 3 models side-by-side |
| What-If Analysis | "What if we increase inspections?" scenario testing |

> "I also implemented SHAP explainability — so the system can explain WHY it predicted a mine as high-risk, not just give a label."

---

## Step 7: Show the Project Structure

> "The entire project is well-organized and modular:"

```
coal-mine-safety-risk-forecasting/
├── data/           → Raw data, samples, processed CSVs, documentation
├── ml/             → All ML code (preprocessing, features, models, evaluation, explainability)
├── models/         → Saved trained models (.pkl files)
├── database/       → SQLite DB with schema
├── backend/        → FastAPI REST API
├── frontend/       → React dashboard (8 pages)
├── scripts/        → Utility scripts
├── docs/           → Project reports
└── run_pipeline.py → Runs everything end-to-end
```

> "You can run the entire pipeline with one command: `python run_pipeline.py`"

---

## Step 8: What's Next (Phase 3)

> "For the next phase, I'm planning to:"

- [ ] Improve high-risk detection with hyperparameter tuning
- [ ] Add cross-validation for more robust evaluation
- [ ] Complete the frontend testing and polish the UI
- [ ] Deploy the application online
- [ ] Write the final project report

---

## Quick Summary Card (If She Asks for Numbers)

| What | Number |
|------|--------|
| Raw datasets collected | 8 |
| Total raw records | 8+ million |
| Integrated mine-year records | ~52,000 |
| Features engineered | 97 |
| Models trained | 3 (Logistic Regression, Random Forest, XGBoost) |
| Best accuracy | 74.2% |
| Best ROC-AUC | 0.880 |
| Training period | 2003 – 2020 |
| Testing period | 2021 – 2024 |
| Dashboard pages | 8 |
| API endpoints | 10+ |
| Python modules written | 10 |
| Total lines of code | ~3,500+ |

---

## ⚠️ Questions She Might Ask & Your Answers

**Q: "Why did you choose these 3 models?"**
> "Logistic Regression is the baseline — simple and interpretable. Random Forest handles non-linear patterns and feature interactions. XGBoost is known to be the best for tabular data. Together they give us a good comparison from simple to complex."

**Q: "What is temporal train-test split?"**
> "Instead of random splitting, I split by time — train on 2003–2020, test on 2021–2024. This simulates real-world forecasting where we predict the future using only past data. It's harder than random split but more realistic."

**Q: "What is SHAP?"**
> "SHAP stands for SHapley Additive exPlanations. It tells us which features contributed most to each prediction. For example, it might say 'this mine was predicted high-risk because it had 12 violations last year and increasing accident trend.' It makes the model interpretable."

**Q: "How do you handle data leakage?"**
> "All features for predicting year T use only data from year T-1 and earlier. I use lag features, rolling windows, and trend calculations — all shifted by at least one year. The target thresholds are also computed only from training data."

**Q: "What is the target variable?"**
> "It's the accident incidence rate — total accidents × 200,000 divided by employee hours. This is the standard MSHA metric. I then classify it into Low, Medium, and High risk using percentile thresholds from the training data."

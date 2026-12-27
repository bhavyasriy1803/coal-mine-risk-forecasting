# Rolling-origin evaluation on target v3 (2026-10-28)

**Status:** exploratory retrospective hindcast on fatal-accident target table v3 (186 rows). Not wired into the application. v2 results are unchanged.
**Reproduce:** `venv/bin/python -m ml.evaluation.evaluate_v3`; tests in `tests/test_evaluate_v3.py`.

## Design (fixed before running)
- **Target:** fatal accidents per CIL subsidiary per calendar year (target v3).
- **Method:**
  - Rolling origin: for each test year, every model is refitted only on earlier target years.
  - Predictors come from the previous year.
  - Year-clustered bootstrap, 2,000 resamples, seed 42.
- **Settings:** models, penalties and seeds are unchanged from `rolling_origin.py` and `exposure_models.py`. Nothing was tuned on test years.
- **Experiments:**
  - **A:** lagged fatal accidents. Primary window 2010–2022; secondary 2005–2022; the same window on v2 for reference.
  - **B:** A plus lagged serious accidents and serious injuries (v3 outcome views).
  - **C:** exposure-offset GLMs. Exposure (DGMS manshifts) exists only for 2010–2015, so targets run 2011–2016.

## Results

**A. Lagged fatal accidents, test 2010–2022 (n = 100, 13 years)**

| Model | MAE | vs persistence [95% CI] |
|---|---|---|
| Rolling 5-year mean | **2.165** | −0.375 [−0.762, −0.045] |
| Rolling 3-year mean | **2.173** | −0.367 [−0.696, −0.071] |
| Poisson GLM | 2.456 | −0.084 [−0.419, 0.161] |
| Gradient Boosting | 2.459 | −0.081 [−0.412, 0.251] |
| Persistence | 2.540 | — |
| Expanding subsidiary mean | 3.055 | +0.515 [−0.080, 1.080] |

**Against the 3-year mean** (`pairwise_vs_rolling_3yr.csv`):
- Gradient Boosting: +0.285 [0.024, 0.527], **reliably worse**.
- Poisson: +0.283 [−0.016, 0.556].

**Secondary window 2005–2022** (n = 135): same ranking, and both ML models are reliably worse than the 3-year mean (Gradient Boosting +0.335 [0.104, 0.569]; Poisson +0.308 [0.057, 0.546]).

**Robustness**
- The 3-year mean beats Gradient Boosting in 10 of 13 test years (`A_v3_lagFA_2010_2022_mae_by_year.csv`).
- Dropping any single year leaves Gradient Boosting worse by 0.22–0.37, including without 2016 (the ECL disaster year) and without 2021.

**B. Adding serious-accident and serious-injury lags (n = 99)**

| Model | MAE | vs 3-year mean [95% CI] |
|---|---|---|
| Rolling 5-year mean | 2.179 | — |
| Rolling 3-year mean | 2.185 | — |
| Gradient Boosting | 2.296 | +0.110 [−0.188, 0.430] |
| Poisson GLM | 2.373 | +0.188 [−0.215, 0.582] |

On identical rows, the lags improve Gradient Boosting by 0.179 [−0.529, 0.116] and Poisson by 0.075 [−0.358, 0.121]. This is the same direction seen on the 200-row panel, on policy-clean v1 data and now on v3, but **it is not statistically demonstrated**. With the lags, the ML models reach parity with the 3-year mean, not superiority.

**C. Exposure-offset models, test 2013–2016 (n = 31)**

| Model | MAE | vs persistence [95% CI] |
|---|---|---|
| GLM offset: subsidiary effects | **1.591** | −0.409 [−0.618, −0.126] |
| GLM offset: subsidiary + lag FA rate + lag SA rate | 1.608 | −0.392 [−0.628, 0.048] |
| Rolling 3-year mean | 1.774 | −0.226 [−0.400, −0.022] |
| Persistence | 2.000 | — |

- The subsidiary-effects model vs the 3-year mean: −0.198 [−0.475, 0.128], ahead but not significant.
- Dispersion 0.70 (no overdispersion). v3 adds four 2016 rows to this test (v2: 27 rows); conclusions are unchanged.

**v2 vs v3, same start year (2010):**
- v2 tested 55 rows over 2010–2020 with gaps; v3 tests 100 rows over 2010–2022 with almost complete coverage.
- MAE levels differ because the test rows differ, so they are not directly comparable.
- The ranking is identical: rolling means first, ML models no better than persistence.

## What the evidence supports
1. **On 17 years of policy-eligible data, a subsidiary's recent average fatal-accident count is the best available predictor of next year's count.** It is reliably better than repeating last year's count, under every window and with any single year removed.
2. **ML models using only past fatal-accident counts add nothing.** They are no better than persistence and reliably worse than a rolling mean. This is a substantive, reportable result, not a failure: at subsidiary-year level, year-to-year variation is largely Poisson noise around a slowly changing rate.
3. **Serious-accident history is a plausible but unproven lead indicator.** It consistently helps ML models, but only up to the level of the rolling mean.
4. **Exposure-adjusted modelling is the most promising direction.** It is the only approach whose point estimate beats the rolling mean, but it is limited to four test years because DGMS manshift data ends in 2015.

## Implications
- No result here supports claiming that an ML model forecasts subsidiary fatal accidents better than a simple average. The thesis should report the rolling mean as the benchmark the models failed to beat.
- Obtaining DGMS manshifts for 2016–2022 (e.g. by RTI) is the step most likely to change conclusion 4. It would extend experiment C from 4 to up to 10 test years.
- All results are retrospective hindcasts: SANKET (2024) and the SOM volumes post-date most target years.

## Files
- Per experiment: `*_predictions.csv`, `*_summary.csv`, `*_mae_by_year.csv`.
- `pairwise_vs_rolling_3yr.csv`, `manifest.json` (design, rows by year, dispersion).

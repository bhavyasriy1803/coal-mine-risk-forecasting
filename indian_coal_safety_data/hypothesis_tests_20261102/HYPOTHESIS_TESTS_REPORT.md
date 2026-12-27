# Hypothesis tests on the verified Indian data

Run: `venv/bin/python -m ml.analysis.hypothesis_tests` (2026-11-02). 4 of 7 hypotheses supported at alpha = 0.05.

**Method.** Shapiro-Wilk decides between parametric and rank-based tests for continuous and paired data; counts use Poisson models or exact tests; categories use chi-square. Holm's correction is applied across H1-H5 and H7. H6 is supported when calibration is not rejected, so it is reported with exact confidence intervals instead.

**Honesty notes.** The hypotheses were written after the data and models were known, so these are confirmatory tests on existing data, not pre-registered ones. Associations are not causal claims. Only verified Indian data are used; missing subsidiary-years are left out, never set to zero.

| | Hypothesis | Test | p | Holm p | Decision |
|---|---|---|---|---|---|
| H1 | Safety has improved over time | Mann-Kendall trend test | 1.32e-06 | 6.59e-06 | **Supported** |
| H2 | Risk differs between subsidiaries | Likelihood-ratio chi-square test | 0.0722 | 0.145 | **Not supported** |
| H3 | Serious accidents are a warning sign | Poisson regression (Wald test) | 0.137 | 0.145 | **Not supported** |
| H4 | Fatal and serious accidents have different causes | Chi-square test of independence | 1.51e-15 | 9.04e-15 | **Supported** |
| H5 | A 3-year average predicts better than ML | Paired t-test / Wilcoxon signed-rank | 0.0483 | 0.145 | **Not supported** |
| H6 | The prediction ranges are reliable | Exact binomial test | 0.868 | — | **Supported** |
| H7 | Fatal and serious accidents happen in different places | Chi-square test of independence | 2.99e-06 | 1.2e-05 | **Supported** |

## H1. Safety has improved over time

*Fatal accidents and serious accidents in CIL subsidiaries decreased from 1999 to 2022.*

- **H0:** There is no trend in yearly fatal or serious accidents.
- **H1:** Both fatal and serious accidents show a decreasing trend.
- **Data:** CIL yearly totals for years with all eight subsidiaries verified: fatal accidents 19 years, serious accidents 18 years.
- **Test:** Mann-Kendall trend test (Kendall's tau against year); Poisson regression on year for the size of the change
- **Why this test:** Short yearly series of counts; Mann-Kendall needs no normality. Both measures must decline, so the larger p-value is used.
- **Result:** tau = -0.814 (fatal), -0.895 (serious); p = 1.319e-06, Holm-adjusted p = 6.594e-06
- **Effect:** Fatal accidents -3.4% per year (95% CI -4.3 to -2.5); serious accidents -9.9% per year (95% CI -11.3 to -8.4).
- **Decision:** Supported
- **Meaning:** Safety has improved; recent years carry the most relevant risk level, which is why the outlook averages the latest years and slightly over-predicts.

## H2. Risk differs between subsidiaries

*After allowing for the amount of work done, fatal-accident rates differ between subsidiaries.*

- **H0:** All subsidiaries have the same fatal-accident rate per million manshifts.
- **H1:** At least one subsidiary's rate differs.
- **Data:** Fatal accidents in target years 2011-2016 and prior-year manshifts (DGMS Statistics of Mines), 48 subsidiary-years.
- **Test:** Likelihood-ratio (G) chi-square test of equal rates in a Poisson model with manshift exposure
- **Why this test:** Accident counts with different amounts of work; a Poisson rate comparison is the standard test for this.
- **Result:** G = 13.00, df = 7 (Pearson chi-square = 12.44); p = 0.07217, Holm-adjusted p = 0.1448
- **Effect:** CIL rate 0.579 per million manshifts; lowest MCL 0.56x, highest NEC 1.5x the CIL rate.
- **Decision:** Not supported
- **Meaning:** With six years of exposure data the overall difference between subsidiaries is not statistically established; only individual comparisons such as MCL's lower rate stand out.

## H3. Serious accidents are a warning sign

*More serious accidents in a year go with more fatal accidents in the next year, beyond each subsidiary's usual level.*

- **H0:** Previous-year serious accidents do not increase next-year fatal accidents once subsidiary and year are accounted for.
- **H1:** More previous-year serious accidents go with more next-year fatal accidents.
- **Data:** 168 subsidiary-year pairs, 2000-2022, both years verified.
- **Test:** Poisson regression of fatal accidents on previous-year serious accidents with subsidiary and year terms (one-sided Wald test)
- **Why this test:** Fatal accidents are counts, so a Poisson model is used (Pearson dispersion 1.07, no overdispersion). Subsidiary terms stop large subsidiaries from creating the link; year terms remove the decline shared by all. Serious-accident numbers are very skewed (Shapiro-Wilk p 0.000), so subtracting averages for a rank correlation is unreliable here; rank results are shown only for comparison.
- **Result:** coefficient z = 1.09; for comparison, Spearman rho = 0.79 without adjustment and 0.33 after subtracting subsidiary and year averages; p = 0.1369, Holm-adjusted p = 0.1448
- **Effect:** 10 more serious accidents in a year: +1.4% expected fatal accidents next year (95% CI -1.1 to +3.9), within the same subsidiary and year.
- **Decision:** Not supported
- **Meaning:** Subsidiaries with many serious accidents also have many fatal accidents (rank correlation 0.79), but a rise in serious accidents within a subsidiary does not reliably warn of more fatal accidents the next year. Serious accidents mark which subsidiaries carry more risk rather than when, which is also how the SHAP model uses them.

## H4. Fatal and serious accidents have different causes

*The causes of fatal accidents differ from the causes of serious accidents.*

- **H0:** Fatal and serious accidents have the same distribution of causes.
- **H1:** The cause distributions differ.
- **Data:** DGMS SANKET cause-wise statements X.5 and X.6, all CIL subsidiaries, 2016-2022.
- **Test:** Chi-square test of independence (cause x accident type), Cramer's V for strength
- **Why this test:** Two categorical variables; every expected count is at least 5 (smallest 6.4), so the chi-square approximation is valid.
- **Result:** chi-square = 90.2, df = 9, Cramer's V = 0.377; p = 1.507e-15, Holm-adjusted p = 9.045e-15
- **Effect:** More common in fatal accidents: Trucks (16.1% of fatal vs 2.9% of serious), Dumpers (14.1% of fatal vs 6.1% of serious). More common in serious accidents: Fall of Persons (7.1% of fatal vs 30.3% of serious).
- **Decision:** Supported
- **Meaning:** Some hazards mainly kill while others mainly injure, so prevention for fatal risk should target the over-represented causes.

## H5. A 3-year average predicts better than ML

*The 3-year average predicts next-year fatal accidents more accurately than persistence, Poisson regression and Gradient Boosting.*

- **H0:** The 3-year average's prediction error is not lower than each other method's.
- **H1:** The 3-year average has lower prediction error than every other method.
- **Data:** 100 back-test predictions, 2010-2022, the same subsidiary-years for every method; each model trained only on earlier years.
- **Test:** Paired test of absolute errors for each comparison (one-sided): paired t-test if the differences pass Shapiro-Wilk, otherwise Wilcoxon signed-rank
- **Why this test:** Errors are paired (same cases). Shapiro-Wilk p: Persistence (prior year) 0.0009, Gradient Boosting 0.5778, Poisson GLM 0.3573. All three comparisons must hold, so the largest p-value is used.
- **Result:** vs Persistence (prior year): Wilcoxon signed-rank, p = 0.0483; vs Gradient Boosting: paired t-test, p = 0.0374; vs Poisson GLM: paired t-test, p = 0.0331; p = 0.04827, Holm-adjusted p = 0.1448
- **Effect:** Mean absolute error lower by 14.4% vs Persistence (prior year), 11.6% vs Gradient Boosting, 11.5% vs Poisson GLM (3-year average MAE 2.173).
- **Decision:** Not supported
- **Meaning:** The 3-year average had the lowest error, but the advantage is not statistically established after correction. The machine-learning models show no evidence of being better, so the simpler, explainable method is kept.

## H6. The prediction ranges are reliable

*The 90% prediction ranges contain the real outcome about 90% of the time.*

- **H0:** The ranges are calibrated: the share of outcomes inside the 90% range equals 90% (and 80% for the 80% range).
- **H1:** The ranges are miscalibrated (coverage differs from the stated level).
- **Data:** 100 back-test predictions (3-year average, one year ahead), 2010-2022.
- **Test:** Exact two-sided binomial test of coverage, with the exact (Clopper-Pearson) 95% interval
- **Why this test:** Each outcome is either inside or outside its range, a yes/no count; the exact binomial test fits that with no approximation.
- **Result:** 90% range: 91/100 inside; 80% range: 85/100 inside; p = 0.8681
- **Effect:** Coverage 91% for the 90% range (95% CI 84-96%) and 85% for the 80% range (95% CI 76-91%).
- **Decision:** Supported
- **Meaning:** No evidence that the ranges are miscalibrated one year ahead, so they can be used to plan for a bad year. Longer horizons were not tested here.

## H7. Fatal and serious accidents happen in different places

*Fatal and serious accidents differ in where they happen: below ground, opencast or above ground.*

- **H0:** Fatal and serious accidents have the same distribution by place of work.
- **H1:** The distributions differ.
- **Data:** DGMS SANKET statements X.5 and X.6 place rows, all CIL subsidiaries, 2016-2022.
- **Test:** Chi-square test of independence (place x accident type), Cramer's V for strength
- **Why this test:** Two categorical variables; smallest expected count 51.0 (at least 5 needed).
- **Result:** chi-square = 25.4, df = 2, Cramer's V = 0.2; p = 2.989e-06, Holm-adjusted p = 1.195e-05
- **Effect:** Opencast: 49.8% of fatal vs 30.0% of serious; Belowground: 33.7% of fatal vs 47.6% of serious; Aboveground: 16.5% of fatal vs 22.4% of serious.
- **Decision:** Supported
- **Meaning:** Where people work changes how deadly accidents are, so prevention should differ between opencast, underground and surface work.

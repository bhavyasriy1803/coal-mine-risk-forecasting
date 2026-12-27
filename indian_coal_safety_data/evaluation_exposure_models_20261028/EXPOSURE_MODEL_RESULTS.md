# Exposure-offset count models — results (2026-10-28)

**Status:** exploratory retrospective hindcast. Not a forecast; not yet wired into the application.
**Reproduce:** `python -m ml.evaluation.exposure_models`; tests in `tests/test_exposure_models.py`.

## Design (fixed before evaluation)

- **Target:** fatal accidents per CIL subsidiary per calendar year, from target table v2 (policy incl. Amendment A1).
- **Exposure:** manshifts worked in year *t−1* (DGMS *Statistics of Mines Vol. I*, Statement 1.5). This is the prior year, so the offset is never taken from the outcome year.
- **Predictors:** all from *t−1* — fatal-accident rate, serious-accident rate (v2 outcome view), below-ground share of manshifts.
- **Samples:** 44 targets (2011–2015: 8 per year; 2016: 4). Exposure exists only for 2010–2015 because SOM editions after 2015 are not held.
- **Evaluation:**
  - Rolling origin, refitted each year on earlier target years only.
  - Test years 2013–2016, 27 rows common to all models. NEC 2014 is dropped because its 2013 serious-accident count is not listed by DGMS.
  - Year-clustered bootstrap (2,000 resamples) for intervals.
- **Model:** Poisson GLM with log(exposure) offset, implemented as a rate target with exposure weights. Exposure is rescaled to mean 1, so the loss is the ordinary count deviance.
- **Penalty:** α = 1 on standardised covariates and subsidiary indicators, fixed in advance.

## Results (test 2013–2016, n = 27)

| Model | MAE | Δ vs persistence [95% CI] |
|---|---|---|
| GLM offset: subsidiary + lag FA rate + lag SA rate | **1.558** | −0.368 [−0.631, 0.048] |
| **GLM offset: subsidiary effects** | **1.573** | **−0.353 [−0.517, −0.116]** |
| GLM offset: lag FA rate + lag SA rate + BG share | 1.704 | −0.222 [−0.619, 0.249] |
| Rolling 3-year mean | 1.716 | −0.210 [−0.424, 0.000] |
| Exposure-scaled 3-year rate | 1.736 | −0.190 [−0.531, 0.045] |
| GLM offset: pooled rate | 1.811 | −0.115 [−0.438, 0.242] |
| Rolling 5-year mean | 1.859 | −0.067 [−0.361, 0.297] |
| Persistence | 1.926 | — |

**Pairwise** (`pairwise_comparisons.csv`, model minus comparator):

| Comparison | Δ MAE [95% CI] |
|---|---|
| Subsidiary-effects vs pooled rate | −0.238 [−0.374, −0.068] |
| Subsidiary-effects vs rolling 3-year mean | −0.143 [−0.475, 0.221] |
| + lag rates vs rolling 3-year mean | −0.158 [−0.638, 0.406] |

**Penalty sensitivity** (`penalty_sensitivity.csv`; reported, not used to choose a model):

| α | Subsidiary-effects MAE |
|---|---|
| 0.01 | 1.563 |
| 0.1 | 1.522 |
| 1 | 1.573 |
| 10 | 1.762 |

The model leads the rolling 3-year mean (1.716) for α ≤ 1 and loses only under heavy shrinkage towards the pooled rate.

**Dispersion:** Pearson χ²/df = 0.70 for the unpenalised subsidiary-effects model on all 44 samples. There is no overdispersion, so a Poisson model is adequate and a negative-binomial model is not needed.

## Interpretation

1. **Exposure plus subsidiary identity is the only specification that reliably beats persistence.** It is the first model in this project to do so on policy-eligible data.
2. **It is not demonstrably better than the subsidiary's own 3-year average count.** The point estimate favours the model by 0.14 MAE, but with four test years the interval includes zero.
3. **Subsidiary differences are real once exposure is accounted for.** The subsidiary-effects model beats the pooled-rate model reliably.
4. **Serious-accident history adds no demonstrable predictive value here.** This is consistent with every earlier test on policy-clean data. The lead-indicator hypothesis remains unproven, not refuted.

Thesis wording should claim (1) and (3), state (2) explicitly, and present (4) as an open question.

## Explanation output (`subsidiary_rate_estimates_2011_2016.csv`)

Fatal accidents per million manshifts, 2011–2016 targets with prior-year exposure. These are the unpenalised model rates, identical to the closed-form maximum-likelihood rates; exact Poisson 95% intervals.

| Subsidiary | Rate | 95% CI | Rate ratio vs CIL (0.565) |
|---|---|---|---|
| NEC | 0.866 | 0.177–2.505 | 1.53 (too uncertain to interpret) |
| NCL | 0.809 | 0.546–1.154 | **1.43** |
| WCL | 0.637 | 0.466–0.850 | 1.13 |
| BCCL | 0.616 | 0.446–0.830 | 1.09 |
| SECL | 0.611 | 0.460–0.795 | 1.08 |
| CCL | 0.554 | 0.365–0.805 | 0.98 |
| ECL | 0.428 | 0.306–0.583 | 0.76 |
| MCL | 0.321 | 0.171–0.549 | **0.57** |

NCL (entirely opencast) and MCL (largely opencast) sit at opposite ends. Working method alone therefore does not explain the differences. This is descriptive and must not be read causally.

## Defects found and fixed during this run

1. **Offset scaling.** Raw manshift weights made sklearn's normalised loss ~10⁻⁷ of the count deviance. The fixed penalty then shrank every model to the pooled rate (all GLMs scored 1.811).
   - Fixed with exposure rescaled to mean 1.
   - Verified against a direct offset-likelihood fit (test) and against the closed-form rates (exact match).
2. **Sensitivity harness.** `glm()` bound α at definition time, so the first sensitivity run varied nothing. Now read at call time, with a test.

## Limits

- 27 test rows over 4 years: intervals are wide, and pairwise differences among the better models are not resolved.
- Exposure and covariates stop at 2015. Extending needs SOM editions after 2015.
- Publication dates of SOM editions are unverified. Results are retrospective hindcasts; *t−1* predictors may not have been public at the start of *t*.
- Gassy-seam covariates were prepared (`load_history`), but no model uses them yet: 2015 is not published owner-wise, so lagged values exist only for 2011–2015 targets.

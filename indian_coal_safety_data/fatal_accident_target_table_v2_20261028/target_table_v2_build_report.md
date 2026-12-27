# Fatal-accident target table v2 — build report

**Build date:** 2026-10-28.
**Policy:** `model_readiness_review_20261027/source_selection_policy.md`, including **Amendment A1 (DGMS statutory precedence)**, approved by the project owner on 2026-10-28.
**Builder:** `ml/build_target_v2.py` (`python -m ml.build_target_v2`). Tests: `tests/test_target_v2.py`.
**v1 is unchanged:** `fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv`, SHA-256 `ad3b47f0…c236`, verified by test.

## Result

| | v1 | v2 |
|---|---|---|
| Subsidiary-year outcomes | 110 | **143** (110 from v1 unchanged + 33 via A1) |
| Exact adjacent-year lag samples | 87 | **130** |
| Years with all 8 subsidiaries | 1999–2004, 2007–2009 | 1999–2004, **2007–2015** |
| Longest contiguous fully covered block | 6 years | **9 years (2007–2015)** |

Coverage by year changed only in 2010–2015 (v1 → v2): 2010 4→8, 2011 0→8, 2012 0→8, 2013 7→8, 2014 3→8, 2015 1→8. Other years are identical. Still without eligible outcomes: 2017, 2021–2025; sparse: 2016 (4), 2018–2020 (2 each).

## How A1 was applied

- **Candidates.** 46 subsidiary-year fatal-accident values from DGMS *Statistics of Mines Vol. I* Statement 5.7a, 2010–2015. That is 48 keys minus NEC 2013 and 2015, where NEC is not listed. Not listed is not zero, so the v1 decisions for those two rows stand.
- **Rows excluded before applying A1.** A SOM row whose 5.7a internal totals failed would be excluded. None did.
- **Blocking check.** A key would stay unresolved if any DGMS edition **not documented as provisional** printed a different value. None did, so all 46 were admitted.
  - Because the inherited ledger's normalised status is unreliable, provisional DGMS edition-years are listed explicitly in code: DGMS AR 2012 for 2011–2012 (its table notes); DGMS Standard Note 2016 for 2014–2015.
- **No reversals.** For the 13 keys that v1 already held, the SOM value equals the v1 value. The builder raises an error otherwise, and a test confirms this.
- **New rows.** The 33 new rows keep the v1 schema and add `admitted_by`. Each carries SOM statement, PDF page, URL, SHA-256 and a `selection_basis` listing every superseded and agreeing edition with its value.
- **Audit trail.** `amendment_a1_decisions.csv` records all 184 key-measure decisions.

## Other measures (`other_outcome_views_v2.csv`)

Fatalities, serious accidents and serious injuries are kept as **separate** measures. Each uses the ledger rules plus A1. Eligible subsidiary-years: fatalities 147, serious accidents 134, serious injuries 142. A1 never contradicted a ledger-eligible value; the builder checks this. These are outcome/predictor views, not additional targets.

## Exploratory evaluation (not a results claim)

Rolling-origin hindcast with fatal-accident lag only, the same method as `ml/evaluation/rolling_origin.py`. Files: `exploratory_rolling_origin_2010_2020_*.csv`.

| Model | MAE, test 2005–2020 (n = 90) | MAE, test 2010–2020 (n = 55) |
|---|---|---|
| Rolling 3-year mean | 2.013 | **1.970** |
| Rolling 5-year mean | **2.006** | 1.991 |
| Gradient Boosting | 2.426 | 2.342 |
| Poisson GLM | 2.480 | 2.491 |
| Persistence | 2.556 | 2.527 |

Rolling means are reliably better than persistence: the year-clustered 95% CIs of the difference exclude zero in both windows. Neither ML model is. With prior-year fatal accidents as the only predictor, the subsidiary's recent average is the defensible benchmark. Whether exposure (manshifts), serious-accident history and gassy-seam covariates improve on it is the next experiment.

## Limits

- Publication dates of the SOM editions are not established, so v2 outcomes support **retrospective hindcasting**. Predictors must be lagged and the point-in-time caveat stated.
- 2016–2025 coverage is unchanged and sparse. Post-2015 SOM editions are needed to extend the contiguous block.
- `ml/india_policy_target_pipeline.py`, `backend/india_app_backup.py` and `tests/test_india_capstone.py` still read v1 (they assert 110 rows). v2 is not yet wired into any pipeline or the app.

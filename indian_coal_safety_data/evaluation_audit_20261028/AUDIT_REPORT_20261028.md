# MineSight handover audit — 2026-10-28

**Scope:** independent check of the Antigravity handover claims (200-row panel, Gradient Boosting MAE 1.494, working app), done before any further modelling.
**Changes made:** additive only. No dataset, source document, earlier audit, model artifact or existing code was modified.

## 1. Verdict

| Claim in handover | Verified? | Finding |
|---|---|---|
| 200-row panel, 8 subsidiaries × 1999–2023 | Yes, shape | Rebuilt by `ml/india_enhanced_pipeline.py`; values match the saved CSV exactly. |
| "All values verified against official reports" | **No** | Only **110/200** rows are policy-eligible (`fatal_accident_target_table_v1_20261027`). The other 90 are rows the project's own policy excludes (conflict, partial-year, provisional, reconciliation-qualified, period-unverified). All 110 eligible values match the panel exactly. |
| Metrics 1.964 / 2.586 / 2.444 / 1.494 | Yes, reproduced exactly | Same 56 test rows (2017–2023). But **50 of the 56 test outcomes are policy-excluded**; no eligible outcome exists for 2017, 2021, 2022 or 2023. |
| Gradient Boosting is the deployed model | **No** | The API loads `enhanced_poisson_model.joblib` (Poisson, test MAE 2.444, *worse* than persistence at 1.964). GBR is trained only for the comparison table and never saved. |
| "Build passes", "8 endpoints working" | Yes | `npm run build` succeeds; all 9 India endpoints return 200 via TestClient. |
| Active app reflects the README | **No** | The root README says the 200-row panel is *superseded* and the app serves the 110-row policy hindcast. `backend/india_app.py` was later rewritten back onto the 200-row panel; the policy version survives as `backend/india_app_backup.py`. `tests/test_india_capstone.py` fails for this reason. |

## 2. Data-integrity findings (reproducible: `python -m ml.data_integrity`)

**10 logically impossible rows** in the 200-row panel:
- 5 rows with fewer fatalities than fatal accidents (2017 MCL; 2021 SECL, WCL; 2022 BCCL, CCL).
- 4 rows with fewer serious injuries than serious accidents (2022 ECL, MCL, NCL, WCL).
- 2022 MCL: 0 fatal accidents but 4 fatalities.

**Cause:** for 2017–2023 the pipeline takes fatal accidents from the verification ledger (`fatal_accident_count_direct_source`) but fatalities, serious accidents and serious injuries from `expanded_indian_safety_data.csv`. In **10 rows (2017 MCL, three 2021 rows, six 2022 rows)** the two sources disagree on the fatal-accident count, so each row splices measures from different source editions. For 2022 the expanded rows are the ones the earlier audit found to carry a **confirmed year/column mapping error**. The 2022 fatal-accident *target* itself uses the directly inspected values, so the error enters through the **predictors** (lag-1 serious accidents/injuries for the 2023 test rows) and through fatalities shown in the app.

Two further 2010 disagreements (BCCL, WCL) are plain source conflicts between the historical and expanded files, not splices.

## 3. Evaluation findings (reproducible: `python -m ml.evaluation.rolling_origin`)

Expanding-window rolling-origin hindcast: for each test year, models are refitted only on earlier target years. CIs are year-clustered bootstrap (2,000 resamples) for *model MAE − persistence MAE*; a CI entirely below 0 means reliably better than persistence.

**Superseded 200-row panel** (112 test rows, 2010–2023):

| Model | MAE | Δ vs persistence [95% CI] |
|---|---|---|
| Gradient Boosting (FA, SA, SI lags + trend) | 1.885 | −0.357 [−0.619, −0.100] |
| Rolling 3-year mean | 2.009 | −0.232 [−0.628, 0.155] |
| Poisson GLM | 2.236 | −0.005 [−0.389, 0.303] |
| Persistence | 2.241 | — |

**Policy-eligible 110-row target** (47 test rows, 2005–2020 with gaps; fatal-accident lag only):

| Model | MAE | Δ vs persistence [95% CI] |
|---|---|---|
| Rolling 5-year mean | 1.872 | −0.447 [−0.783, −0.102] |
| Rolling 3-year mean | 1.918 | −0.401 [−0.704, −0.067] |
| Persistence | 2.319 | — |
| Gradient Boosting | 2.455 | +0.136 [−0.352, 0.655] |
| Poisson GLM | 2.543 | +0.224 [−0.174, 0.832] |

**Interpretation.**
- On policy-compliant data, no ML model beats a rolling mean of the subsidiary's own past fatal accidents. That baseline must appear in any thesis results table.
- On the 200-row panel, an ad-hoc ablation shows GBR's advantage comes from the **serious-accident / serious-injury lags**: with the fatal-accident lag only, GBR scores 2.429 (worse than persistence). Serious-accident history is therefore a promising leading indicator, but the current evidence for it rests on predictor values that include the 2022 mapping error and source splices. It must be re-tested on policy-vetted SA/SI values before it can be claimed.
- The 2017–2023 single split flatters GBR relative to rolling-origin (1.494 vs 1.885); single-split numbers on 56 rows should not be headline results.
- Point-in-time availability of lag values (was year *t−1* published before year *t* began?) is still unverified. All results are retrospective hindcasts, not forecasts.

## 4. Other code issues found (not yet fixed)

- `india_enhanced_pipeline.py`: `pred_a[:len(test_b)]` aligns Model A predictions by truncation, not by index. Harmless today (no rows dropped) but wrong if any test row has missing SA/SI.
- `india_enhanced_pipeline.py`: production is joined by fiscal-year start onto calendar-year outcomes; unused by models, but displayed.
- `india_app.py` `/predict` and `/what-if`: produce a 2024 "forecast" with `year_trend` outside the training range; HIGH/MEDIUM/LOW thresholds (5, 2) are undocumented; the what-if text asserts a causal effect ("fewer near-misses means fewer fatalities") that the model cannot support, and serious accidents are not near-misses.
- `india_app.py` `/model-info` and `/source-info` return hard-coded counts (192 samples, 102 PDFs, 819 CSVs) rather than values read from files.
- `venv/bin/python` resolves into `~/.gemini/antigravity-ide/scratch/...`. The project environment depends on an Antigravity scratch folder; if that folder is cleaned, the venv breaks.
- The legacy MSHA pipeline (`run_pipeline.py`, `backend/app/main.py`, `ml/config.py`, `data/raw`, `data/processed`, most of `tests/`) is still present and its tests still run. It is not used by the India app, but its presence in the test suite and the repo should be stated clearly in the thesis.

## 5. Indian sources not yet covered by earlier research (unverified by this audit)

A keyword scan of the existing reports found no coverage of the following. Each needs provenance, period, grain and availability checks before use:

| Source | Why it matters | Likely limits |
|---|---|---|
| Coal Controller's Organisation — *Coal Directory of India*, *Provisional Coal Statistics* | Subsidiary-level production, UG/OC split, manpower, OMS: the missing **exposure denominator** | Fiscal-year basis; needs explicit alignment rule |
| CIL and subsidiary Annual / Sustainability Reports; SEBI **BRSR** (FY2022-23 onward) | Manpower, LTIFR, safety expenditure, training; may fill 2021–2023 | Company-reported; recent years only for BRSR |
| data.gov.in (Open Government Data Platform) | Machine-readable DGMS / MoC tables; may resolve transcription questions | Often re-publishes parliamentary annexures; check lineage |
| Indian Bureau of Mines — *Indian Minerals Yearbook* (coal & lignite chapter) | Independent production/structure cross-check | Not safety data |
| DGMS Courts of Inquiry and major-accident investigation reports | Event-level causes for case studies and the cause-category explainer | Events, not annual counts; selective |
| IMD district rainfall series | Monsoon / inundation context for mine- or state-level analysis | Needs mine→district mapping; only fits Q181/state grain |

## 6. Recommended decisions (need the project owner's approval)

1. **Which dataset is the research basis?** Recommended: the 110-row policy-eligible target, with the 200-row results reported only as a superseded sensitivity analysis.
2. **Restore the policy app?** Recommended: make `india_app_backup.py` (policy hindcast) the active backend again, keeping the enhanced app as a clearly labelled archive, and port the newer UI tabs onto it.
3. **Build policy-vetted SA/SI predictors** using the same source-selection rules, then re-test the serious-accident lead-indicator hypothesis.

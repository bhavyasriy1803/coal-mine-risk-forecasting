# Serious-accident / serious-injury verification and Indian source discovery — 2026-10-28

**Status:** analysis and proposals only. No target table, policy, model or application was changed. All outputs are in this folder.
**Reproduce:** `python -m ml.sa_si_eligibility` (views, conflict register, coverage); `pytest tests/test_sa_si_eligibility.py`.

## 1. Serious accidents (SA) and serious injuries (SI): what the evidence shows

Source: the existing 2,489-row row-level decision ledger (`indian_only_data_inventory_v1_20261027/data/target_views/row_level_source_decision_evidence_1999_2025.csv`), which already holds SA and SI evidence for every source edition the project checked.

**Eligibility under the unchanged policy.** I applied the same rules and the same documented year overrides used for the 110-row fatal-accident table (2023 reconciliation exclusion; 2011–2012 provisional exclusion). As a check, these rules give 103 fatal-accident rows. The published table has 110 because of one further, documented admission (seven 2013 rows supported by two DGMS editions).

| Measure | Eligible subsidiary-years (of 216) | Years with 8/8 coverage |
|---|---|---|
| Serious accidents | **91** | 1999–2004, 2007–2009 |
| Serious injuries | **100** | 1999–2005, 2007–2009, 2016 |

After 2010, eligible SA/SI coverage is 0–2 subsidiaries per year (2016 SI excepted). Files: `serious_accidents_eligibility_view.csv`, `serious_injuries_eligibility_view.csv`.

**Nature of the conflicts** (`source_conflict_register_all_measures.csv`: every subsidiary-year-measure where usable editions print different numbers):

| Measure | Conflicting keys | DGMS-vs-MoC | Same publisher | Later edition higher / lower | Sign-test p |
|---|---|---|---|---|---|
| Fatal accidents | 48 | 40 | 8 | 23 / 13 | 0.13 |
| Fatalities | 38 | 33 | 5 | 24 / 12 | 0.07 |
| Serious accidents | 65 | **47** | 18 | 25 / 26 | 1.00 |
| Serious injuries | 55 | **45** | 10 | 25 / 25 | 1.00 |

- SA/SI conflict more often than fatal measures, and most conflicts are **between publishers** (DGMS vs Ministry of Coal), not revisions within one publisher.
- There is no systematic upward revision. An initial reading suggested late-reported injuries were being added in later editions, but that came from mis-ordering the SANKET edition (published 2023). With correct ordering the direction is balanced. The hypothesis is withdrawn.
- MoC editions carry the qualifications "provisional" or "subject to DGMS reconciliation". Their own wording names DGMS as the reconciling authority.
- **Concrete test (2013).** The newly read DGMS *Statistics of Mines in India Vol. I (Coal) 2013*, Statement 5.7a, matches DGMS Annual Reports 2013 and 2014 in **all 28** CIL-subsidiary cells (FA, fatalities, SA, SI). Every 2013 conflict is therefore three agreeing DGMS publications against one MoC Annual Report 2013-14. Example: ECL serious accidents 36 (DGMS ×3) vs 61 (MoC); NCL 3 vs 17.

**Integrity issues already documented** (see `../evaluation_audit_20261028/AUDIT_REPORT_20261028.md`). The 200-row panel's 2017–2023 SA/SI values come from the `expanded` file, including the confirmed 2022 mapping error. Four 2022 rows have fewer serious injuries than serious accidents. None of these values enter the eligibility views above.

**Lead-indicator test on policy-clean data.** 77 eligible fatal-accident targets have eligible prior-year FA, SA and SI values; 45 of them are testable rolling-origin, nearly all in 2004–2010.

| Model (rolling origin, 45 test rows) | MAE |
|---|---|
| Rolling 3-year mean of FA | **1.852** |
| Rolling 5-year mean of FA | 1.909 |
| Gradient Boosting, FA + SA + SI lags | 1.987 |
| Persistence | 2.422 |
| Gradient Boosting, FA lag only | 2.461 |

Adding SA/SI lags helps Gradient Boosting (2.461 → 1.987), the same direction as in the 200-row panel, so the signal is not only a contamination artefact. It still does **not** beat a rolling mean, and 45 rows cannot establish it. **Status: suggestive, unproven.**

## 2. Source discovery

13 source families are documented in `new_source_inventory_20261028.csv` (publisher, link/local path, variables, years, grain, verification status, definitions, limitations, use, inclusion decision, leakage note). The most important finding:

### DGMS *Statistics of Mines in India, Vol. I (Coal)*: the strongest available source

- **What it is.** The annual statutory compilation from mine returns under the Coal Mines Regulations 1957, supplemented by DGMS's enquiry into every fatal accident. It uses a calendar reference year and lists each CIL subsidiary as an owner.
- **What it holds in one document** (verified in the 2013 edition):
  - outcomes: fatal accidents, serious accidents, persons killed and seriously injured by below-ground/opencast/above-ground and sex (Stmt 5.7a)
  - exposure: average daily employment by working type (1.3), manshifts (1.5)
  - operations: output by mechanisation (1.12, 1.14), productivity (1.19), mine-size classes (1.6, 1.15)
  - geological hazard: below-ground mines by gassy-seam degree I/II/III (2.3, 2.5)
  - explosives and machinery (3.3, 4.x)
- **Why it matters.**
  - Outcomes and predictors come from one publisher, one definition set and one calendar year, which removes the DGMS-vs-MoC conflicts and the fiscal-vs-calendar misalignment in one step.
  - It supplies the exposure denominator the project lacks, so models can predict rates (accidents per million manshifts) rather than raw counts. This is more meaningful across subsidiaries of very different sizes (NEC ≈ 1,700 employees vs ECL ≈ 57,000 in 2013).
  - It adds real mine-characteristic predictors: underground share, mechanisation, gassiness.
- **Availability.** Editions for 2010–2015 appear on dgms.gov.in, with 2015 already in the project. Print editions back to at least 1995 are catalogued in Indian libraries (IGIDR, CRL). Editions after 2015 were not found online.
- **Extracted now** (source-observation file, not a target): `dgms_statistics_of_mines_vol1_2013_cil_subsidiary_extraction.csv`, 284 source cells from Statements 1.3, 2.3 and 5.7a. "--" and unlisted entities are preserved (NEC absent from 5.7a; NCL has no below-ground mines in 2.3). Status: text-layer extraction checked against the printed table text; **visual page check still required**. The source PDF (SHA-256 `7df93d85…cbcd2`) is held only in the session scratch folder and is **not yet saved into the project**.

### Other sources

| Source | Decision |
|---|---|
| MoC Annual Report Ch. 5, subsidiary manpower "as on 31.12" | Recommended secondary exposure measure; calendar year-end, known before the next year starts. Verify PDFs. |
| Coal Controller's *Coal Directory of India* | Conditional: financial-year basis, so needs an explicit FY→CY rule. Prefer DGMS calendar-year output. |
| Parliamentary Q&A (inspections, violations, prosecutions) | Context only: national or zone-level and discontinuous. No subsidiary-level inspection series was found. |
| SANKET 2016–2022 and its Dataful mirror | Already held. The mirror is a re-keyed copy, so use it only to cross-check extraction, never as a separate vintage. |
| DGMS fatal-accident enquiry narratives (used in three recent NLP papers) | Candidate for the cause-explanation layer, not for counts. |
| Star Rating | Excluded from modelling (voluntary, FY-based, post-dates most outcomes); descriptive only. |
| SCCL | Only via DGMS SOM, flagged: 313 serious accidents in 2013 vs 3–38 per CIL subsidiary indicates a different reporting regime. |
| Remote sensing (Jharia/Raniganj fires, subsidence); IMD rainfall | Context only; not meaningful at subsidiary-year grain. |
| Indiastat | Do not cite; trace to the original. |
| Academic series (e.g. Mohanty & Nimaje 2023, 1951–2020 national) | Literature and baseline comparison only; data provenance not confirmed. |

**Undocumented prior work found.** `~/.gemini/antigravity-ide/scratch/` contains `weather_state_level.py`, `retry_weather.py` and `integrate_additional_features.py`, outside the project and outside its audit trail. None of their outputs should be used until they are reviewed.

## 3. Can new sources resolve conflicts or add eligible observations?

**A. Under the current policy, no automatic gain.** The policy requires an official correction or documented reconciliation to choose between disagreeing publishers.

**B. Proposed rule (not applied): "DGMS statutory precedence".** Proposed wording: *when a MoC value is explicitly qualified as provisional or subject to DGMS reconciliation, and the DGMS complete-calendar-year publications for the same entity, year and measure agree with each other, the DGMS value is the controlling outcome.* The project already applied this logic once (the 2013 fatal-accident admission). Candidates are listed in `dgms_precedence_candidates_not_applied.csv`:

| Variant | Measure-observations recovered | Years |
|---|---|---|
| P1a: DGMS value not marked provisional | 19 | 2010 |
| P1b: ≥2 DGMS editions agree (provisional allowed) | 57 | 2013, 2014, 2017, 2018 |
| Only one provisional DGMS edition: **not recoverable** without a final DGMS volume | 260 | 2011–2021 |

**C. Obtaining the DGMS SOM Vol. I editions** for 2010–2015 (and earlier or later editions from libraries or DGMS) is the step that can turn the 260 single-edition cases into adjudicated, statutory complete-year observations, while adding exposure and hazard covariates.

## 4. Temporal leakage assessment for new data

- **Publication lag.** The SOM volume for year *t* is published after *t* (exact dates still to be recorded per edition). For a genuine forecast of *t+1* made at the start of *t+1*, only predictors published by then may be used. A true real-time design probably means lag-2 predictors. A retrospective hindcast may use lag-1 values if this is stated explicitly.
- **Target-vintage leakage.** Using later corrected values as predictors is a form of look-ahead. The thesis should state that predictors are final statutory values, not the real-time vintage.
- **Structural covariates** (gassy-mine counts, underground share, mechanisation) change slowly. Lagging them by 1–2 years costs little information and keeps them leakage-safe.
- **Manpower as on 31 Dec of year *t−1*** is known before year *t*: safe.
- **Coal Directory (financial year).** FY *t−1/t* ends 31 March *t*, so it is not available at the start of *t* and must not be used as a lag-1 predictor for calendar year *t*.

## 5. Recommended dataset and modelling strategy

1. **Primary dataset:** a new, versioned *DGMS-statutory subsidiary-year panel* built only from DGMS SOM Vol. I (outcomes + exposure + hazard covariates), one publisher and one year basis. Keep MoC/SANKET values as source vintages for sensitivity analysis only. Keep the 110-row fatal-accident table as the policy reference and report agreement between the two.
2. **Target:** fatal accidents (primary). Serious accidents and serious injuries are **separate** studies, not inputs combined with the target, because of the large between-company reporting differences.
3. **Model:** a count model with an exposure offset (Poisson/negative-binomial GLM with log(manshifts) offset, subsidiary effects, lagged FA/SA/SI and structural covariates). Gradient Boosting is a comparison, not the headline. With ~8 entities × ≤20 years, a regularised GLM is more defensible and directly explainable.
4. **Evaluation:** rolling-origin hindcast with rolling-mean and persistence baselines and year-clustered bootstrap intervals (`ml/evaluation/rolling_origin.py`). Report it as *retrospective hindcasting*. Claim *forecasting* only for a design that uses predictors published before the forecast year.
5. **Explanation:** coefficient-based explanations (rate ratios) from the GLM, plus cause-mix description from SANKET and DGMS enquiry narratives.

## 6. Decisions needing the project owner's approval

1. Permission to download DGMS SOM Vol. I 2010, 2011, 2012 and 2014 (≈9–10 MB each, from dgms.gov.in) into a new dated `sources/` folder, and to save the already-fetched 2013 PDF there.
2. Whether to adopt the DGMS statutory-precedence rule (P1a only, P1a + P1b, or neither) as a documented amendment to `source_selection_policy.md`.
3. Whether serious accidents and serious injuries become separate secondary outcome studies.
4. Whether to request post-2015 SOM volumes and pre-2010 print editions (DGMS, RTI or library).

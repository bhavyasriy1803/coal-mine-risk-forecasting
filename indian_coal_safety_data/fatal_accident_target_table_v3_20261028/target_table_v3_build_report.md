# Fatal-accident target table v3 — build report

**Build date:** 2026-10-28.
**Policy:** `model_readiness_review_20261027/source_selection_policy.md`, including Amendments A1 and **A2 (SANKET statutory precedence, 2016–2022)**. A2 was approved by the project owner on 2026-10-28 together with the WCL 2016 supersession and NEC exclusion; the 2016 secondary-measure supersessions were approved the same day.
**Builder:** `ml/build_target_v3.py` (`venv/bin/python -m ml.build_target_v3`). Tests: `tests/test_target_v3.py`.
**Earlier versions unchanged** (checksums verified by test):
- v1: `ad3b47f0…c236`
- v2: `4c75654f…9947`

## Result

| | v1 | v2 | **v3** |
|---|---|---|---|
| Subsidiary-year outcomes | 110 | 143 | **186** |
| Exact adjacent-year lag samples | 87 | 130 | **175** |
| Longest run with all 8 subsidiaries | 1999–2004 (6 yrs) | 2007–2015 (9 yrs) | 2007–2016 (10 yrs) |
| Longest run with ≥ 7 subsidiaries | 1999–2004 (6 yrs) | 2006–2015 (10 yrs) | **2006–2022 (17 yrs)** |

Composition of v3 (`admitted_by`):

| Origin | Rows |
|---|---|
| v1 rules | 109 |
| Amendment A1 (DGMS *Statistics of Mines*, 2010–2015) | 33 |
| Amendment A2 (DGMS SANKET, 2016–2022) | 43 |
| A2 supersession of a v1 value | 1 |

### Coverage by year

| Year | 1999–2004 | 2005 | 2006 | 2007–2015 | 2016 | 2017 | 2018–2020 | 2021 | 2022 | 2023–2025 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2 | 8 each | 6 | 7 | 8 each | 4 | 0 | 2 each | 0 | 0 | 0 |
| **v3** | 8 each | 6 | 7 | 8 each | **8** | **7** | **8 each** | **7** | **7** | 0 |

- 2017, 2021 and 2022 have 7 subsidiaries because NEC is not listed in SANKET and was not admitted, as the owner decided.
- NEC rows for 2016 and 2018–2020 are the existing v1-rule values, unchanged.
- Rows by subsidiary: BCCL 23, CCL 24, ECL 24, MCL 24, NCL 24, NEC 21, SECL 24, WCL 22.

## How A2 was applied
- **Candidates:** 49 SANKET subsidiary-years (7 subsidiaries × 2016–2022, NEC excluded). All passed: internal and cross-table checks pass, and no DGMS edition **not** documented as provisional disagrees.
  - The only other DGMS edition for these years is Standard Note 2019 (2016–2018), provisional by heading.
- **Existing v2 values in 2016–2022 that SANKET also covers:** 5 agree and stay unchanged.
- **WCL 2016:** v2 = 5 (Ministry of Coal; DGMS Standard Note 2019, provisional); SANKET = 6, corroborated by its cause-wise Statement 3.5. Superseded as approved: v3 = 6, with `superseded_value` = 5 and the reason in `selection_basis`.
- **Guard:** any other disagreement with an existing value raises an error. A test confirms this.
- **Audit trail:** `amendment_a2_decisions.csv` holds all 196 key-measure decisions.

## Other measures (`other_outcome_views_v3.csv`)
Fatalities, serious accidents and serious injuries remain separate measures; eligible subsidiary-years in v3 are fatalities 185, serious accidents 182, serious injuries 183.

**11 Ministry-of-Coal-only 2016 values superseded by SANKET** (owner decision 2026-10-28, recorded as the A2 addendum in the source policy), so each measure is a single-publisher DGMS series:
- **Fatalities:** BCCL 6→12, CCL 4→6, SECL 9→11, WCL 5→6.
- **Serious injuries:** BCCL 5→6, CCL 8→7, ECL 44→20, MCL 7→4, NCL 13→11, SECL 27→24, WCL 14→17.

These values had been eligible only because three Ministry editions agreed when no DGMS edition existed. Ministry and DGMS figures differ systematically, so the two are treated as different scopes.

- **Record:** previous values are kept in `superseded_value`; status is `…_A2_supersedes_moc_only`.
- **Guards:** the builder fails if any approved supersession is not applied. A new, unapproved conflict in these measures is not resolved: the existing value is kept and the conflict is written to the pending file for an owner decision.
- **Pending:** `other_measure_conflicts_pending_decision.csv` is now empty (no pending conflicts).

## Not yet done
- No model, evaluation or application uses v3. The app and the exposure model still use v2.
- No exposure (manshifts) exists for 2016–2022, so the exposure-offset model cannot use the new years. Models without exposure can.
- SANKET was published in 2024, so these values support **retrospective hindcasting** only.

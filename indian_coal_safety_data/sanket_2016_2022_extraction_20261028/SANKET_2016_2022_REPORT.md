# DGMS SANKET 2016–2022: extraction, verification and proposed Amendment A2

**Date:** 2026-10-28. **Status:** evidence and proposal only. No target table, policy, model or application was changed.
**Reproduce:**
- `extract_sanket.py` (needs `pdfplumber`; see its docstring)
- `venv/bin/python -m ml.sanket_panel`
- `venv/bin/python -m pytest tests/test_sanket_panel.py`

## Source

| Field | Value |
|---|---|
| Title | *SANKET: Statistical Analysis & Numbers — Key Evaluation of Trends in Coal Mine Accidents 2016–2022* |
| Publisher | DGMS (Ministry of Labour & Employment), 2024 |
| Local copy | `subsidiary_source_verification_2017_2019_20261027/sources/DGMS_SANKET_Coal_Accidents_2016-2022.pdf` |
| Size / checksum | 316 pages; SHA-256 `9fb5c1a4…13b1`, listed in `source_pdf_manifest.csv` |
| Official URL | https://dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf |

For each year 2016–2022 it contains:
- **Statement X.2**, company-wise fatal and serious accidents with persons killed and seriously injured. Its title and 14-column layout are identical to Statement 5.7a of *Statistics of Mines in India, Vol. I*, the source admitted under Amendment A1.
- **Statements X.5 and X.6**, cause-wise fatal and serious accidents by company.

No statement in the document is marked provisional. Statement X.1 is state/district-wise; **SANKET contains no employment or manshift data**, so the exposure gap after 2015 remains.

## What was extracted
`sanket_source_cells_2016_2022.csv`: 805 printed cells.
- 49 subsidiary-years (7 subsidiaries × 7 years) from X.2, each with 14 fields.
- X.5 / X.6 company totals for all 8 subsidiaries.
- National 2013–2022 decadal series (PDF pp. 19–20).

NEC is absent from X.2 in all seven years. It is recorded as **not listed**, never zero, although X.5 and X.6 print an explicit `0` for NEC each year (kept as a separate field).

## Verification

| Check | Result |
|---|---|
| X.2 internal totals: killed parts = total; injured parts = total | 98/98 pass |
| X.2 vs cause tables: fatal accidents = X.5 total; killed = X.5 killed; serious accidents = X.6 total; seriously injured = X.6 injured + X.5 injured-in-fatal | 196/196 pass |
| Sum of subsidiaries = printed `TOTAL : CIL`, every column, every year | 98/98 pass |
| **Total cross-checks** | **392/392 pass** (`sanket_cross_checks.csv`) |
| Visual check of rendered pages (2020 Stmt 7.2, 2022 Stmt 9.2) against extracted values | all rows read match |
| Earlier audit's independent transcription of SANKET 2017–2022 (ledger) | **140/140 cells agree** |
| **SANKET's 2013–2015 national back-series vs the statutory volumes' all-India totals** | **12/12 identical** (e.g. 2013: 77 / 82 / 456 / 468) |

The last row is the key finding. Where SANKET overlaps years covered by DGMS's statutory *Statistics of Mines* compilation, it reproduces the statutory figures exactly. That is direct evidence that SANKET is a retrospective compilation of final DGMS figures, not a provisional snapshot.

## Comparison with other editions (`sanket_vs_ledger_2016_2022.csv`)

**DGMS editions:**
- Standard Note 2019, published January 2019 and explicitly provisional, agrees with SANKET in all 7 fatal-accident cells for 2017 and in 2 of 7 for 2018.
- This matches the 2012 and 2014 pattern: early provisional notes revised by DGMS's later compilation.

**Ministry of Coal**, complete-year tables, difference MoC − SANKET per cell:

| Measure | 2016–2021 |
|---|---|
| Fatal accidents | 0 higher, 26 equal, 65 lower |
| Fatalities | 0 higher, 26 equal, 65 lower |
| Serious accidents | 76 higher, 5 equal, 10 lower; all higher in 2017–2020 |
| Serious injuries | 74 higher, 4 equal, 13 lower |

The direction is consistent and *opposite* between fatal and serious measures. That points to a definitional or scope difference between Ministry/CIL reporting and DGMS statutory reporting, not to random error. The two publishers' series must not be combined.

## Proposed Amendment A2 (needs owner approval)
Extend Amendment A1's statutory precedence to SANKET Statement X.2 for 2016–2022, under the same conditions as A1:
- entity listed;
- internal totals pass;
- archived source with checksum;
- no non-provisional DGMS edition disagreeing (none found).

**Coverage effect (fatal accidents):** 43 new subsidiary-years.

| Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 |
|---|---|---|---|---|---|---|---|
| New rows | 4 | 7 | 6 | 6 | 6 | 7 | 7 |

- Hypothetical v3: 186 rows; exact-lag samples 130 → 175.
- At least 7 of 8 subsidiaries in every year 1999–2022 except 2005.

## Decisions for the owner
1. **Adopt A2?** This adds the 43 rows above, plus the same years for the other three measures as separate outcome views.
2. **WCL 2016 conflicts with an accepted v1 value.**
   - v1 = **5**, supported by MoC and DGMS Standard Note 2019 (provisional).
   - SANKET = **6**, corroborated by its own cause table.
   - Options: (a) keep 5; (b) supersede with 6 in v3, documented, with v1 unchanged; (c) mark unresolved and exclude.
   - Recommendation: (b), consistent with A1's logic, but it changes previously accepted data.
3. **NEC 2016–2022.** X.2 omits NEC; X.5/X.6 print explicit zeros.
   - Options: (a) accept as explicit printed zeros, labelled with their cause-table origin; (b) keep NEC excluded.
   - Accepting adds 7 zero-count rows; NEC's very small workforce makes these informative but low-weight.

## Limits that remain
- **No exposure for 2016–2022.** The exposure-offset model cannot use these years until manshifts are obtained, e.g. by an RTI request to DGMS. Models without exposure, including the rolling-mean benchmark, can.
- **Hindcast only.** SANKET was published in 2024, so its values were not available when 2017–2022 forecasts would have been made.
- **2023 onward** has no SANKET-type compilation yet.

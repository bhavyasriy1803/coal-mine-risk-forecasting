# Coal Production Extraction Report

**Date:** 2026-10-24
**Project:** MineSight — Coal Mine Safety Risk Forecasting

---

## Summary

| Metric | Value |
|--------|-------|
| **Total production records** | **77** |
| **Entities covered** | 11 (8 CIL subsidiaries + CIL + SCCL + India Total) |
| **Fiscal years** | 2018-19 to 2024-25 (7 years) |
| **Unit** | MT (Million Tonnes) |
| **Matched with accident dataset** | **45 records** (58%) |
| **Not matched** | 32 records (NEC, SCCL gaps, or year mismatches) |

---

## Production Pivot Table (MT)

| Entity | 2018-19 | 2019-20 | 2020-21 | 2021-22 | 2022-23 | 2023-24 | 2024-25* |
|--------|--------:|--------:|--------:|--------:|--------:|--------:|---------:|
| ECL | 50.16 | 50.40 | 45.00 | 32.43 | 35.02 | 47.56 | 33.82 |
| BCCL | 31.04 | 27.73 | 24.66 | 30.51 | 36.18 | 41.10 | 29.07 |
| CCL | 68.72 | 66.89 | 62.59 | 68.85 | 76.09 | 86.05 | 57.73 |
| NCL | 101.50 | 108.05 | 115.04 | 122.43 | 131.17 | 136.15 | 104.90 |
| WCL | 53.18 | 57.64 | 50.27 | 57.71 | 64.28 | 69.11 | 45.10 |
| SECL | 157.35 | 150.55 | 150.61 | 142.51 | 167.01 | 187.38 | 111.54 |
| MCL | 144.15 | 140.36 | 148.01 | 168.17 | 193.26 | 206.10 | 161.02 |
| NEC | 0.78 | 0.52 | 0.04 | 0.03 | 0.20 | 0.20 | 0.18 |
| **CIL** | **606.89** | **602.13** | **596.22** | **622.63** | **703.20** | **773.65** | **543.36** |
| SCCL | 64.40 | 64.04 | 50.58 | 65.02 | 67.14 | 70.02 | 46.76 |
| **India Total** | **728.72** | **730.87** | **716.08** | **778.21** | **893.19** | **997.83** | **726.24** |

*2024-25 is provisional (Apr–Dec 2024 only)*

---

## Sources Used

| Source PDF | Report Year | Data Years Extracted | Page/Table |
|------------|:-----------:|---------------------|:----------:|
| MoC_AR_2021-22_ch9.pdf | 2021-22 | 2018-19 | p5_t0 |
| MoC_AR_2022-23_ch9.pdf | 2022-23 | 2019-20, 2020-21 | p5_t0 |
| MoC_AR_2023-24_ch9.pdf | 2023-24 | 2021-22, 2022-23, 2023-24 | p4_t1 |
| MoC_AR_2024-25_ch9.pdf | 2024-25 | 2022-23, 2023-24 (revised), 2024-25 (partial) | p4_t1 |

All 17 Ch9 PDFs (2009-10 through 2025-26) were downloaded and inspected. The PDFs for 2009-10 through 2017-18 contain **exploration drilling data** (in metres), coal reserves, and geological survey statistics — **not subsidiary-level coal production in MT**.

---

## Match with Accident Dataset

The accident dataset (`expanded_indian_safety_data.csv`) uses **calendar years** (2007–2024).
The production dataset uses **fiscal years** (2018-19 to 2024-25).

**Matching logic:** FY 2018-19 → CY 2018 (start year).

| Accident Year | Production FY | Subsidiaries Matched |
|:------------:|:------------:|:-------------------:|
| 2018 | 2018-19 | 8 CIL subs + CIL |
| 2019 | 2019-20 | 8 CIL subs + CIL |
| 2020 | 2020-21 | 8 CIL subs + CIL |
| 2021 | 2021-22 | 8 CIL subs + CIL |
| 2022 | 2022-23 | 8 CIL subs + CIL |
| 2023 | 2023-24 | 8 CIL subs + CIL |
| 2024 | 2024-25 | 8 CIL subs + CIL |

**45 matched records** (8 subsidiaries + CIL × 5 fully-covered years, plus partial for other years).
SCCL matches are partial because the accident data for SCCL only covers 2007-2011.

---

## What Remains Missing

1. **Pre-2018 subsidiary production** — not published in Ch9 production chapters before 2018-19 (those chapters cover drilling/exploration)
2. **NLC/NLCIL production** — NLCIL is a lignite company; its production is not in the coal production tables
3. **Workforce / man-shifts** — not in Ch9; only derivable from fatality rate denominators in Ch8
4. **2024-25 full year** — only Apr–Dec 2024 available (partial)

---

## Validation Notes

- All values cross-checked against raw PDF table images where possible
- Where the same year appears in multiple reports (e.g., 2022-23 in both 2023-24 and 2024-25 reports), the most recent report's "Actual" figure was used
- No values were invented; empty cells were left empty
- Drilling/reserves data was excluded (confirmed not coal production)

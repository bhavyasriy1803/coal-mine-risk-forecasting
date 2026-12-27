# Missing Safety Years Investigation: CY 2020 and CY 2021

**Date:** 2026-10-26
**Project:** MineSight — Coal Mine Safety Risk Forecasting

---

## 1. Conclusion

> **✅ CY 2020 and CY 2021 subsidiary-level accident data CAN be fully recovered** from existing downloaded PDFs. No new downloads are needed.

---

## 2. Why the Data Was Missing

The original extraction script (`parse_structured_data.py`) parsed **single-year subsidiary tables** (Company, FA, Fat, SA, SI for one year) and **multi-year wide tables** (4 years side-by-side). However:

- **MoC AR 2020-21** (Ch8 safety chapter): Contains **zero subsidiary-level tables** that pdfplumber could extract. The PDF for this year appears to be partly scanned/image-based. No ECL/BCCL/CCL entities found in any extracted table.
- **MoC AR 2021-22** (Ch8): Contains a **3-year comparison table** (2019–2021) on p7, but columns were **merged during extraction** — the rightmost columns (SA, SI for 2021) were truncated.
- **MoC AR 2022-23** (Ch8): Contains a **4-year comparison table** (2019–2022) on p17. Same column-merge issue in the default extraction.

The original parser only recognised single-year or properly-separated wide tables, so the merged-column tables for 2020 and 2021 were skipped.

---

## 3. Data Recovery: Sources and Verification

### Primary source: MoC AR 2022-23, Ch8, p17, Table 4

Re-extracted with `pdfplumber` using `text`-based strategy, yielding a 15-column table covering all four metrics for CY 2019–2022.

### Cross-verification: MoC AR 2021-22, Ch8, p7, Table 0

3-year table (2019–2021). Fatal Accidents and Fatalities for CY 2020 and 2021 were independently compared and **match exactly**.

### Internal consistency: CIL = Σ(8 subsidiaries)

Verified for **all 16 data cells** (4 metrics × 4 years). All pass with zero difference.

### Cross-check: CY 2019 values vs existing dataset

CY 2019 Fatal Accidents for all 9 entities in the PDF table match the values already in `expanded_indian_safety_data.csv` (9/9 match).

---

## 4. Recovered Data

### CY 2020 — Subsidiary Accident Statistics

| Entity | Fatal Accidents | Fatalities | Serious Accidents | Serious Injuries |
|--------|:-:|:-:|:-:|:-:|
| ECL | 6 | 7 | 18 | 22 |
| BCCL | 2 | 2 | 9 | 9 |
| CCL | 1 | 1 | 7 | 7 |
| NCL | 2 | 2 | 14 | 15 |
| WCL | 4 | 4 | 6 | 7 |
| SECL | 10 | 10 | 15 | 16 |
| MCL | 4 | 4 | 4 | 4 |
| NEC | 0 | 0 | 0 | 0 |
| **CIL** | **29** | **30** | **73** | **80** |

**Source:** MoC AR 2022-23, Ch8, p17, Table 4 (CY 2020 columns)
**Cross-verified:** MoC AR 2021-22, Ch8, p7, Table 0

### CY 2021 — Subsidiary Accident Statistics

| Entity | Fatal Accidents | Fatalities | Serious Accidents | Serious Injuries |
|--------|:-:|:-:|:-:|:-:|
| ECL | 6 | 7 | 10 | 11 |
| BCCL | 2 | 3 | 6 | 7 |
| CCL | 1 | 1 | 2 | 2 |
| NCL | 3 | 3 | 9 | 9 |
| WCL | 5 | 5 | 6 | 7 |
| SECL | 5 | 5 | 20 | 20 |
| MCL | 1 | 1 | 2 | 2 |
| NEC | 0 | 0 | 0 | 0 |
| **CIL** | **23** | **25** | **55** | **58** |

**Source:** MoC AR 2022-23, Ch8, p17, Table 4 (CY 2021 columns)
**Cross-verified:** MoC AR 2021-22, Ch8, p7, Table 0

### Fatality Rates (also recovered)

| Entity | CY 2020 FR/MT | CY 2020 FR/3L MS | CY 2021 FR/MT | CY 2021 FR/3L MS |
|--------|:---:|:---:|:---:|:---:|
| ECL | 0.15 | 0.16 | 0.22 | 0.20 |
| BCCL | 0.08 | 0.07 | 0.14 | 0.14 |
| CCL | 0.02 | 0.04 | 0.02 | 0.05 |
| NCL | 0.02 | 0.18 | 0.03 | 0.28 |
| WCL | 0.08 | 0.07 | 0.11 | 0.11 |
| SECL | 0.07 | 0.26 | 0.03 | 0.13 |
| MCL | 0.03 | 0.26 | 0.01 | 0.08 |
| NEC | 0.00 | 0.00 | 0.00 | 0.00 |
| CIL | 0.05 | 0.14 | 0.05 | 0.13 |

**Source:** MoC AR 2022-23, Ch8, p17, Table 5

---

## 5. What Remains Unavailable

| Data | Status |
|------|--------|
| CY 2020/2021 for SCCL | **Not in these tables** — MoC subsidiary tables cover CIL subs only, not SCCL |
| CY 2020/2021 for NLCIL/NLC | Not in CIL subsidiary tables (NLCIL is a separate lignite company) |
| CY 2012 subsidiary data | Still missing — MoC AR 2012-13 tables not parseable |
| National-level (All Mines India) for 2020/2021 | Not recovered — DGMS SANKET covers 2013-2022 at national level, may already have this |

---

## 6. Recommended Next Steps

1. **Add 18 new records** (9 entities × 2 years) to `expanded_indian_safety_data.csv` — pending user approval.
2. After adding, the accident dataset will cover **CY 2007–2024** for CIL subsidiaries with only the CY 2012 gap remaining.
3. The **production-to-accident match count** will increase from 45 to **63** (adding 9×2=18 new matchable records).
4. No new PDF downloads were required.

# DGMS source investigation of Indian coal fatal-accident discrepancies

**Audit date:** 2026-10-26  
**Scope:** Official DGMS source comparison for fatal-accident counts, with fatal accidents kept distinct from persons killed, serious accidents, and serious injuries.  
**Previous audit:** `indian_coal_safety_data/project_audit_20261026_fatal_accident_verification/`. Its Ministry of Coal source checks and candidate year split are treated as inherited evidence, not repeated claims here.

## Executive summary

New official DGMS evidence materially improves the source comparison but does **not** reconcile the principal inter-agency discrepancies. DGMS Annual Report 2011 and 2012 company tables agree on the 2010 CIL subsidiary allocation and on a 2011 CIL total of 50; the Ministry report vintages differ (2010 company figures and a 2011 total of 55). DGMS’s 2016 Standard Note reports a provisional 2015 CIL total of 50, compared with Ministry values of 37 and 38. For 2021, DGMS Annual Report 2024 lists seven subsidiary totals summing to 32, and indexed DGMS SANKET Statement 8.5 reports NEC 0 and CIL 32; the two Ministry vintages are 23 and 27. These remain unresolved source-vintage conflicts.

The six anomalous 2022 candidate values match the same subsidiaries’ 2019 candidate values exactly. The Ministry full-year 2023–24 Table 4 and the listed DGMS 2024 Table 2.8 rows support the full-year source values for five of the six; DGMS does not list MCL in its 2022 table, so that absence is not treated as a zero. Available evidence points to a stale-year carryover in the candidate panel, but does not establish the precise extraction or transformation error.

DGMS Standard Note 2016 Table 17 also shows that inherited 2014 values differ from the DGMS source (DGMS provisional CIL 45 vs inherited subsidiary sum 44). For 2004–2009, DGMS Annual Report 2011 Table 2.8 can be compared with inherited candidates; the per-observation supplement records these source values and flags mismatches. 1999–2003 remain inherited/unverified in this investigation because the available official report text could not be fully checked cell-by-cell.

**Decision:** the existing candidate split remains unchanged: **1999–2016 training candidate; 2017–2023 testing candidate; 2024–2025 held-out candidate.** The source evidence is not yet sufficient to prepare a single defensible modelling label series. Maintain separate source-vintage observations and resolve or explicitly exclude disputed labels before any model dataset is prepared.

## DGMS sources inspected

| Official source | Table / locator inspected | Coverage and observation level | Verification notes |
|---|---|---|---|
| [DGMS Annual Report library](https://www.dgms.gov.in/UserView/index?mid=1651) | Library listing | Annual reports listed for 2005–2014, plus 2024 | Official library page lists 2024 and 2014–2005 reports. This does not establish that reports for intervening years are unavailable. |
| [DGMS Annual Report 2011](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2011636047836071159547-11.pdf) | Table 2.8, printed pp. 42–46 / PDF pp. 42–46; Table 2.9 begins printed p. 47 | Company/owner-year, coal; fatal-accident counts and persons killed, split belowground/opencast/aboveground | Relevant rows for CIL subsidiaries 2004–2011 were inspected in indexed PDF table text. The table note marks 2011 provisional. “Accident” is the target count; adjacent “Killed” is a different measure. Table 2.9 begins on printed p. 47 and separately reports serious accidents and seriously injured persons. |
| [DGMS Annual Report 2012](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf) | Table 2.8, printed pp. 43–47 / PDF pp. 43–47; Table 2.9 printed pp. 48–51 / PDF pp. 48–51 | Company/owner-year, coal; fatal accidents, killed persons, and place split | Relevant subsidiary rows for 2005–2012 inspected. Table 2.8 marks 2011 and 2012 provisional. Table 2.9 is a separate serious-accident/serious-injury table; the report notes that seriously injured people from fatal accidents are included in serious-injury totals/rates. |
| [DGMS Standard Note, 01.01.2016](https://www.dgms.gov.in/writereaddata/UploadFile/STDNOTE-1-1-2016636045375471315728.pdf) | Table 17, printed p. 40 / PDF p. 41; Table 18 serious accidents, printed p. 41 / PDF p. 42 | Cause/place/year table with company/subsidiary columns and CIL subtotal | Table 17 states that 2014–2015 data are provisional and 2015 figures run through 31 December. It explicitly says values are number of accidents. Table 18 is serious accidents and was not used as fatal-accident counts. |
| [DGMS Annual Report 2024](https://dgms.gov.in/writereaddata/UploadFile/AR_2024_Final_16122025.pdf) | Table 2.8, printed pp. 44–45 / PDF pp. 50–51 | Company/owner-year, coal; fatal accident and persons killed, split by place | Table covers 2017–2024. 2024 is marked provisional. Some company-year rows are absent; no zero was inferred. |
| [DGMS SANKET 2024](https://www.dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf) | Statement 8.5: company-wise fatal accidents in coal mines in 2021; page not independently established | Company/subsidiary and CIL totals, year 2021; cause-wise fatal accident counts | Official indexed PDF text gives the table values and CIL subtotal 32. The local PDF exists, but page-level visual verification was not completed; treat as provisional source evidence until inspected. |
| [DGMS Annual Report 2005](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2005.pdf), [2008](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2008.pdf), and [2006](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2006.pdf) | Table 2.8 is indexed in official PDFs; relevant page-level checks incomplete | Historic coal owner/company time series | Reports are available through the official DGMS library and indexed text. This investigation did not complete independent visual verification of all 1999–2003 subsidiary cells. No unsupported values are asserted. |
| [DGMS Annual Report 2009](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2009636568165228205406-09.pdf) and [DGMS Annual Report 2010](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2010636047835581315746-10.pdf) | Official library entries located; Annual Report 2010 Table 2.8 owner/year fatal-accident table indexed, but no additional historical cell transcription used here | Earlier owner/company-year records | The 2010 table distinguishes Accident and Killed. For discrepancy adjudication, the 2011 and 2012 reports were used for the 2010–2011 values; do not treat this source inventory as a complete cell-level audit of all 2009/2010 reports. |

## Discrepancy findings

### 2010–2011

DGMS Annual Report 2011 and DGMS Annual Report 2012 Table 2.8 agree on 2010 CIL subsidiary fatal accidents: BCCL 7, CCL 8, ECL 13, MCL 2, NCL 12, NEC 1, SECL 19, WCL 13, total 75. They agree on 2011: BCCL 6, CCL 6, ECL 8, MCL 4, NCL 5, NEC 2, SECL 11, WCL 8, total 50. For 2011, DGMS reports BCCL 6, CCL 6, ECL 8, MCL 4, NCL 5, NEC 2, SECL 11, WCL 8, total 50. MoC AR 2011–12 reports BCCL 7, CCL 6, ECL 7, MCL 5, NCL 4, NEC 2, SECL 14, WCL 10, total 55. DGMS’s 2011 national total of 65 fatal accidents is a national figure; it is not the CIL company total.

DGMS agreement across two report editions partly explains the discrepancy as a source-vintage distinction, but no official reconciliation identifies the correction mechanism or makes the Ministry values equivalent. Retain every source vintage.

### 2005 and 2014–2015 historical checks

DGMS Annual Reports 2011 and 2012 Table 2.8 report 2005 BCCL 14 and WCL 11, while the inherited panel has BCCL 15 and WCL 10; the DGMS CIL aggregate is 76 in both. This is a one-count allocation shift between subsidiaries in the inherited version. The direct DGMS report value is recorded separately in the supplement; no correction notice was found.

DGMS Standard Note Table 17 reports 2014 subsidiary values BCCL 9, CCL 3, ECL 6, MCL 1, NCL 6, NECL 0, SECL 11, WCL 9; CIL subtotal 45. The inherited Ministry panel’s values sum to 44 and differ for BCCL, CCL, and MCL. For 2015 the DGMS provisional table reports BCCL 9, CCL 4, ECL 10, MCL 2, NCL 0, NECL 0, SECL 14, WCL 11; CIL subtotal 50, through 31 December. This differs from the Ministry’s 37 and 38 CIL vintages. These data cannot be reconciled from the documents inspected.

### 2017–2023, especially 2021 and 2022

DGMS Annual Report 2024 Table 2.8 gives company-year values for 2017–2024. For 2021, its listed CIL subsidiary rows are BCCL 3, CCL 2, ECL 9, MCL 2, NCL 3, SECL 7, WCL 6. DGMS SANKET Statement 8.5 additionally reports NEC 0 and CIL 32. The Ministry sources report 23 and 27 for 2021. DGMS provides a third official source vintage, not an explanation for the change.

For 2022, the six flagged candidate values (BCCL 6, ECL 7, MCL 5, NCL 2, SECL 6, WCL 2) exactly equal those entities’ 2019 candidate values. The original Ministry 2023–24 Table 4 and its existing local extraction show 2022 full-year values BCCL 4, CCL 2, ECL 2, MCL 0, NCL 1, NEC 0, SECL 8, WCL 1. DGMS Table 2.8 reports BCCL 4, CCL 3, ECL 2, NCL 1, SECL 8, WCL 1, but does not list MCL or NEC for 2022. For the listed 2022 companies, DGMS agrees with the Ministry for BCCL, ECL, NCL, SECL, and WCL, but reports CCL 3 versus Ministry CCL 2. DGMS does not list MCL or NEC, which cannot be interpreted as zero. The candidate panel’s exact source of the stale 2019 values remains unproven.

### 2024

The Ministry 2025–26 annual report’s full-year 2024 subsidiary values sum to 23 while its CIL aggregate is 22. DGMS Annual Report 2024 Table 2.8 is provisional and lists CCL 3, ECL 3, MCL 3, NCL 6, SECL 9, WCL 2; BCCL and NEC are absent from that table. DGMS’s overall all-owner coal total is not a CIL aggregate and must not be used to reconcile the CIL subtotal. The DGMS values provide independent comparison for listed companies but do not resolve the Ministry aggregate/subsidiary mismatch.

## Historical coverage and source status

- **1999–2003:** previous audit candidate values remain inherited and unverified in this investigation. DGMS Annual Report 2005/2006 official files are located, but not every subsidiary cell/page was checked directly here.
- **2004–2009:** DGMS Annual Report 2011 Table 2.8 provides owner-wise records and the supplement compares the rows to inherited candidates. A 2006 WCL value and 2005 subsidiary allocations conflict with the inherited panel.
- **2010–2012:** DGMS Annual Report 2012 Table 2.8 directly supplies eight subsidiary counts; the 2010–2011 values agree with DGMS Annual Report 2011. Table 2.8 marks 2011–2012 provisional. The 2012 table values match inherited candidates.
- **2014–2015:** DGMS Standard Note Table 17 supplies values, but marks them provisional; 2015 is explicitly through 31 December.
- **2017–2023:** DGMS Annual Report 2024 gives values for listed company-year rows, not a complete explicitly zero-filled panel. MoC remains the only checked source providing all 56 of the prior audit’s candidate observations. DGMS differences make the labels source-vintage sensitive.
- **2024–2025:** DGMS Annual Report 2024’s 2024 cells are provisional. MoC full-year 2024 has an aggregate/subsidiary mismatch; 2025 values remain a separate through-November vintage in the previous audit and are not verified as full-year here.

## Candidate temporal split and modelling readiness

The proposed boundaries are preserved exactly: **1999–2016 training candidate; 2017–2023 testing candidate; 2024–2025 held-out candidate.** No evidence justifies moving year boundaries. The period labels are not ready as one authoritative series: 2010–2011, 2014–2015 and 2021 have conflicting published values; 2022 candidate values are demonstrably misaligned with the checked full-year table; 2024 has an unreconciled CIL/subsidiary mismatch and provisional DGMS reporting. Do not use CIL aggregate observations together with subsidiaries. Preserve source-specific label vintages and resolve or exclude contested entity-years before model preparation.

## Supplement ledger validation

The new supplement contains **256 rows**: 206 numeric values transcribed from DGMS source tables and 40 inherited-only rows for 1999–2003 that remain unverified here. Ten DGMS Annual Report 2024 company-year cells are not listed and are left blank, never converted to zero. Against prior candidate values, 121 source rows match and 85 conflict. There are no duplicate rows for the composite key (calendar year, subsidiary, source document, table); repeated entity-years are intentional across source vintages (64 entity-year groups have more than one source record). The comparison counts are ledger diagnostics, not a claim that source rows are independent accident observations.

## Deliverables and evidence classes

- `historical_source_verification_supplement.csv` records newly inspected DGMS values alongside inherited candidates and their status. A blank DGMS cell means no row was listed, not zero.
- `updated_discrepancy_register.csv` preserves the major source vintages and the new DGMS evidence.
- `unresolved_issues_and_follow_up.md` lists the exact evidence still required.

Newly source-checked findings are distinguished from previous-audit findings throughout. No existing source files, datasets, reports, application code, or pipeline outputs were edited. No downloads, model runs, or Git operations were performed.

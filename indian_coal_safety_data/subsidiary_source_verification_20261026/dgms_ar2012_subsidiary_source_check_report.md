# Subsidiary-year source verification: DGMS 2009–2012 batch

**Audit date:** 26 October 2026  
**Source:** Directorate General of Mines Safety (DGMS), *Annual Report 2012*, official PDF: <https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf>  
**Scope:** Eight CIL subsidiaries, calendar years 2009–2012, comparing the existing candidate panel with DGMS owner-wise tables. This is a new verification supplement; it does not replace or edit any existing dataset or earlier audit.

## Findings

I checked 32 subsidiary-year rows and all four measures in each row (128 value comparisons) against the table text in the official DGMS PDF. Full four-measure row matches: 2009 8/8, 2010 3/8, 2011 1/8, and 2012 8/8. Differences are conflicts between official source vintages, not proof that either source is erroneous.

| Calendar year | Candidate rows matching all four DGMS measures | DGMS CIL total (fatal accidents / fatalities / serious accidents / serious injuries) | DGMS reporting note |
|---|---:|---|---|
| 2009 | 8 of 8 | 55 / 62 / 249 / 262 | No provisional note shown for 2009 in these table notes |
| 2010 | 3 of 8 | 75 / 94 / 189 / 208 | No provisional note shown for 2010 in these table notes |
| 2011 | 1 of 8 | 50 / 52 / 234 / 252 | Explicitly provisional |
| 2012 | 8 of 8 | 57 / 60 / 199 / 208 | Explicitly provisional |

DGMS's subsidiary component values sum to the DGMS CIL totals in the four years above. Candidate component sums are 2009 55 / 62 / 249 / 262, 2010 75 / 93 / 187 / 206, 2011 55 / 56 / 173 / 187, and 2012 57 / 60 / 199 / 208 (measure order: fatal accidents / fatalities / serious accidents / serious injuries). The CIL rows are comparison controls only and are not included as subsidiary observations.

### Main conflicts surfaced

- **2010:** Differences include fatal-accident/fatality counts for BCCL, ECL and WCL; fatal-accident count for SECL; and serious-accident/injury values for MCL and SECL. Other measures match and are marked individually in the CSV ledger. DGMS subsidiary values sum to its CIL total (75 / 94 / 189 / 208); candidate components sum to 75 / 93 / 187 / 206.
- **2011:** DGMS reports CIL totals of 50 fatal accidents and 52 fatalities, versus the candidate component sums of 55 and 56. DGMS serious accidents/injuries total 234 / 252; the candidate components differ. DGMS labels 2011 provisional. No official correction/reconciliation explaining the differences was found in this check.
- **2009 and 2012:** All four measures for all eight subsidiaries match this DGMS vintage. 2012 is still provisional, so agreement does not make it final.

## Source interpretation and limits

- Table 2.8 reports fatal accidents and persons killed separately. Table 2.9 reports serious accidents and serious injuries separately. DGMS states that serious-injury totals include persons seriously injured in fatal accidents.
- Table 2.8 is on printed pages 43–44 (PDF pages 43–44); Table 2.9 is on printed pages 48–49 (PDF pages 48–49).
- Verification used the searchable text/table layer of the original official PDF. I did not render and compare page images; classify these as directly text-layer checked, not visually page-checked.
- Only the eight subsidiaries are compared. Other owner rows and the separate CIL aggregate are not treated as subsidiaries.
- This does not resolve which source vintage should be selected for 2010 or 2011. Do not overwrite candidate values or use either conflicting vintage without a documented source policy.

## Deliverables and next verification work

- `dgms_ar2012_subsidiary_source_check_2009_2012.csv` contains the 32 row-level comparisons and source locators. It has 32 records, 23 columns, 20 rows matching all four measures, and 93/128 measure cells matching.
- The full 1999–2025 candidate panel remains only partially verified. Next, directly inspect the original DGMS and Ministry source tables for 1999–2008 and 2013–2025, then compare all four measures measure by measure. Resolve 2010–2011 conflicts only if an official correction or reconciliation is located. Render pages where extraction is uncertain.

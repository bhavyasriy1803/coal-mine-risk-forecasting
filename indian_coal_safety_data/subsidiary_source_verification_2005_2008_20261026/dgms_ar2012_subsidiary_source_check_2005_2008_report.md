# DGMS Annual Report 2012 verification: CIL subsidiaries, 2005–2008

**Audit date:** 26 October 2026  
**Scope:** Eight CIL subsidiaries × four reporting years × four measures, compared with the existing candidate panel.  
**Primary source:** DGMS, *Annual Report 2012*, Tables 2.8 and 2.9, [official PDF](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf).  
**Comparison panel:** `indian_coal_safety_data/historical_expansion_20261026/B_cil_subsidiary_candidate_1999_2025.csv` (read only).

## Result

- **32 subsidiary-year rows** checked across all four measures.
- **23 rows** match DGMS on all four measures.
- **8 rows** contain one or more differing values.
- **1 row** has a candidate measure that is blank and therefore cannot be compared.
- Of the 128 possible measure cells, **127** candidate values were present; **111 matched** and **16 differed**. The one blank was not treated as zero.
- The comparison is against the 2012 DGMS publication vintage. Differences are preserved as source-vintage conflicts; this report does not choose a preferred value or alter candidate data.

## Method and source inspection

I visually inspected the rendered original PDF pages: Table 2.8 on printed/PDF pages 43–44 and Table 2.9 on printed/PDF pages 48–49. The table headings distinguish fatal accidents from fatalities and serious accidents from serious injuries. The rows for all eight subsidiaries and years 2005–2008 were read from these page images; the ledger records the applicable page for each table and entity. The DGMS table notes identify 2011–2012 as provisional; 2005–2008 are not marked provisional in these tables.

## Row-level discrepancies

- **2005 BCCL:** candidate fatal accidents/fatalities **15/20**; DGMS 2012 **14/19**.
- **2005 WCL:** candidate fatal accidents/fatalities **10/10**; DGMS 2012 **11/11**.
- **2005 NEC:** candidate serious accidents is **blank**; DGMS reports **0**. This is incomplete, not a confirmed numerical disagreement, and the candidate blank remains blank.
- **2006 BCCL:** serious accidents/injuries candidate **32/35**, DGMS **34/37**.
- **2006 CCL:** **12/12** vs **19/19**.
- **2006 ECL:** **71/74** vs **97/100**.
- **2006 NCL:** **9/9** vs **13/13**.
- **2006 SECL:** **50/53** vs **69/72**.
- **2006 WCL:** fatal accidents/fatalities candidate **14/14**; DGMS **13/13**.

These comparisons establish that the candidate and the 2012 DGMS tables differ; they do **not** establish whether the differences arose from revisions, reporting-period changes, or transcription in the inherited candidate source. The candidate provenance records DGMS Annual Report 2006 for 2005–2006, but that earlier source vintage was not reopened and visually checked in this task. It remains the key follow-up for resolving those conflicts. For 2007–2008, the candidate cites Ministry of Coal annual-report tables; the values match the visually inspected DGMS 2012 tables.

## CIL aggregate reconciliation

The CIL figures below are aggregate controls, not additional subsidiary observations. Summing the eight subsidiary rows transcribed from DGMS Tables 2.8/2.9 reproduces the separately published CIL aggregate in each year:

| Year | Subsidiary sum (fatal accidents / fatalities / serious accidents / serious injuries) | DGMS CIL aggregate | Reconciles |
|---|---|---|---|
| 2005 | 76 / 97 / 304 / 328 | 76 / 97 / 304 / 328 | Yes |
| 2006 | 51 / 106 / 290 / 311 | 51 / 106 / 290 / 311 | Yes |
| 2007 | 59 / 61 / 344 / 364 | 59 / 61 / 344 / 364 | Yes |
| 2008 | 59 / 71 / 274 / 291 | 59 / 71 / 274 / 291 | Yes |

The inherited candidate subsidiaries also reproduce their cited CIL aggregate values in 2005–2008 where all measures are present; in 2005 the candidate NEC serious-accident value is blank, so that particular candidate component sum cannot be independently computed without imputing a value. No CIL aggregate is included as a subsidiary row in the comparison ledger.

## Interpretation and limits

- Fatal accidents, fatalities, serious accidents, and serious injuries are four separate measures. No measure was substituted for another.
- A printed zero in the official source remains zero; an absent candidate value remains blank.
- The ledger preserves both candidate and DGMS 2012 values. It does not overwrite, average, or select among source versions.
- The comparison verifies what the DGMS 2012 tables publish. It does not independently verify the earlier candidate source vintage for 2005–2006, and it does not resolve why those vintages differ.
- No datasets, prior verification files, application code, or models were changed; no model training was performed.

## Recommended next verification period

Proceed to **1999–2004** using original DGMS reports, while first reopening the cited DGMS Annual Report 2006 pages for 2005–2006 as a targeted source-vintage check. That will test whether the 2005–2006 candidate discrepancies reflect a later DGMS revision or an inherited transcription/provenance issue before those years are used in a training panel. Retain the 2005–2006 conflicts until the original earlier edition and any official reconciliation are examined.

## Files created

- `indian_coal_safety_data/subsidiary_source_verification_2005_2008_20261026/dgms_ar2012_subsidiary_source_check_2005_2008.csv` — 32 subsidiary-year comparisons, including source locators, candidate provenance, individual measure comparisons, and separate CIL aggregate comparator values.
- `indian_coal_safety_data/subsidiary_source_verification_2005_2008_20261026/dgms_ar2012_subsidiary_source_check_2005_2008_report.md` — this report.

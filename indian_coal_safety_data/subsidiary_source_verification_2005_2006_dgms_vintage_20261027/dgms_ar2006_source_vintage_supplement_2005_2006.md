# DGMS source-vintage check: Annual Report 2006 versus Annual Report 2012, 2005–2006

**Audit date:** 27 October 2026  
**Scope:** Eight CIL subsidiaries × two years × four separate measures. Candidate-panel values were compared with both original DGMS editions. No candidate data was changed.  
**DGMS Annual Report 2006:** [official PDF](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2006.pdf), preserved unchanged at `indian_coal_safety_data/subsidiary_source_verification_2005_2006_dgms_vintage_20261027/sources/DGMS_AR_2006.pdf`. SHA-256: `1c71a8082336e5bdd6911354e66a48364b58b8773fdd7ecabb82a22a9481443`.  
**DGMS Annual Report 2012:** [official PDF](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf).

## Reconciliation of the 2005–2008 report counts

I recalculated the statuses directly from the earlier row-level CSV. Its summary counts were correct; no correction to that report was needed. Year-level row counts are:

| Year | Matches all four | Conflicting rows | Incomplete candidate row |
|---|---:|---:|---:|
| 2005 | 5 | 2 | 1 |
| 2006 | 2 | 6 | 0 |
| 2007 | 8 | 0 | 0 |
| 2008 | 8 | 0 | 0 |

The totals are **23 all-four matches, 8 conflicting rows, and 1 incomplete row** (32 total). The apparent discrepancy was due to counting measure-level differences as if each were a separate row: some rows have two differing measures but are still one conflicting row.

## Inspection method and locators

The original 2006 PDF was downloaded from the DGMS official domain, its checksum recorded, and the relevant pages rendered and visually inspected. I checked Table 2.8 on printed/PDF pages 44–45 and Table 2.9 on printed/PDF pages 49–50. The source layout was readable; the owner headings and continuing year rows align correctly across page breaks. I also checked the already-rendered DGMS 2012 pages: Table 2.8, pp. 43–44, and Table 2.9, pp. 48–49. The ledger stores one row per subsidiary-year-measure, with exact table/page/value in both editions.

DGMS Annual Report 2006 marks **2006 figures provisional** in the table notes; 2005 is not marked provisional there. The 2012 tables do not mark 2005–2006 provisional. Fatal accidents, fatalities, serious accidents, and serious injuries remain separate measures. Serious-injury totals include serious injuries associated with fatal accidents, as DGMS explains in its report.

## Findings

- **Candidate panel versus DGMS Annual Report 2006:** 63 candidate metric cells are present and all 63 equal the 2006 edition. The candidate panel’s 2005 NEC serious-accident cell is blank, so that one cell cannot be compared. The separate source-observation ledger records 1 for that cell, matching DGMS 2006; the candidate-panel blank is therefore an internal panel/provenance inconsistency. It remains blank in the panel.
- **DGMS 2006 versus DGMS 2012:** Of 64 numeric source-to-source comparisons, 47 match and **17 differ**. These are direct differences between published official editions; the 2006 edition is explicit that 2006 results were provisional. The reports do not explain the specific revisions or restatements, so no causal explanation beyond the edition-to-edition difference is asserted.
- **2005 differences:** BCCL fatal accidents/fatalities are 15/20 in DGMS 2006 and 14/19 in DGMS 2012. WCL is 10/10 versus 11/11. NEC serious accidents are 1 in DGMS 2006 and 0 in DGMS 2012; serious injuries are 1 in both. The candidate panel matches DGMS 2006 where populated, but its NEC serious-accident value is blank.
- **2006 differences:** DGMS 2012 reports one fewer fatal accident and one fewer fatality for WCL (13/13 versus DGMS 2006’s provisional 14/14). For serious accidents/injuries, DGMS 2012 versus DGMS 2006 reports: BCCL 34/37 vs 32/35; CCL 19/19 vs 12/12; ECL 97/100 vs 71/74; NCL 13/13 vs 9/9; SECL 69/72 vs 50/53. Other 2006 subsidiary measures match.

The observed conflicts are **published source-vintage differences**, not candidate transcription errors for populated 2005–2006 cells: the original 2006 tables visually reproduce those candidate values. Because the 2006 source itself labels the year provisional, later differences may be revisions, but the reviewed reports do not provide a specific correction/reconciliation record. Treat the differences as unresolved for source selection.

## CIL aggregate check

CIL aggregate values are controls, not additional subsidiary observations. In DGMS 2006, the eight subsidiary rows sum to its reported CIL totals for 2005 (76 fatal accidents, 97 fatalities; 304 serious accidents, 328 serious injuries) and 2006 (52, 107; 232, 253). DGMS 2012 also reconciles its subsidiary rows to its CIL aggregates: 2005 (76, 97; 304, 328) and 2006 (51, 106; 290, 311). The inter-edition CIL differences in 2006 are therefore consistent with the subsidiary-level source differences; they are not an aggregation arithmetic error.

## Ledger and unresolved issues

The comparison ledger contains **64 rows** (one for each subsidiary-year-measure), **64 unique keys**, and separate candidate, source-observation-ledger, DGMS 2006, and DGMS 2012 values. One candidate value is blank. The 17 DGMS-edition conflicts are retained row by row. No blanks were filled and no source vintage was selected as authoritative.

Remaining unresolved points:

1. DGMS did not provide a located correction note explaining the particular 2005/2006 changes between editions.
2. Candidate panel 2005 NEC serious accidents is blank even though its source-observation ledger and DGMS 2006 table report 1; do not silently repair it.
3. A modeling source-of-truth policy is still needed for provisional 2006 values and subsequent published values. Preserve both vintages until the policy is justified by source documentation.

## Controlled plan for 1999–2004

1. Use the DGMS Annual Report 2006 Tables 2.8 and 2.9 as a starting source for 1999–2004 (the tables include owner-wise annual rows for the eight subsidiaries and CIL aggregate). Inspect every original page image, including continuation pages; do not rely only on extracted text.
2. Create a long-form ledger with one row per year × subsidiary × measure, preserving source edition, table, printed and PDF page, reported/provisional status, and literal source value. Keep separate CIL aggregate rows only as reconciliation controls.
3. Compare all 1999–2004 candidate values to the original tables; distinguish true zero, dash/blank, and unavailable observations according to the source legend. Do not turn absent rows into zero.
4. Check subsidiary sums against CIL aggregates for each year and measure, then compare overlapping years against later DGMS/Ministry report vintages. Keep all competing vintages where values differ.
5. Verify report footnotes and changes in definitions/reporting periods before adding any records to a training panel. Do not modify candidate datasets as part of this source audit.

This is a source-verification supplement, not a completed 1999–2025 validation. No models were trained and no original datasets, prior verification files, or application code were changed.

## Files created

- `indian_coal_safety_data/subsidiary_source_verification_2005_2006_dgms_vintage_20261027/dgms_ar2006_ar2012_candidate_comparison_2005_2006.csv`
- `indian_coal_safety_data/subsidiary_source_verification_2005_2006_dgms_vintage_20261027/dgms_ar2006_source_vintage_supplement_2005_2006.md`
- `indian_coal_safety_data/subsidiary_source_verification_2005_2006_dgms_vintage_20261027/sources/DGMS_AR_2006.pdf` (unchanged source copy)

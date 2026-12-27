# DGMS source verification: CIL subsidiaries, 1999–2004

**Audit date:** 27 October 2026  
**Scope:** Eight CIL subsidiaries × six reporting years × four distinct measures. This is a source-verification supplement; it does not certify the full 1999–2025 panel.

## Sources and inspection

- DGMS, *Annual Report 2006*, Tables 2.8 (fatal accidents/fatalities) and 2.9 (serious accidents/serious injuries). [Official PDF](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2006.pdf). The original source copy is at `indian_coal_safety_data/subsidiary_source_verification_2005_2006_dgms_vintage_20261027/sources/DGMS_AR_2006.pdf` (SHA-256 `1c71a8082336e5bdd6911354e66a48364b58b8773fdd7ecabb82a22a9481443e`). The rendered tables and continuation pages were visually inspected: printed/PDF pp. 44–45 for Table 2.8 and pp. 49–50 for Table 2.9.
- DGMS, *Annual Report 2008*, Tables 2.8 and 2.9, overlapping reporting years 2001–2004. [Official PDF](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2008.pdf). An unchanged copy is at `indian_coal_safety_data/subsidiary_source_verification_1999_2004_20261027/sources/DGMS_AR_2008.pdf` (SHA-256 `60570a4a4cab55c1de46e33f44f0e286884626efe7704b80171adc94fec75ff7`). Rendered pages A-54/A-55 (PDF pp. 54–55) and A-58/A-59 (PDF pp. 58–59) were visually inspected, including continuation pages.

The extraction comparison is based on visual reading of the rendered tables, with the project candidate and source-observation ledgers used only to retrieve the candidate values and provenance. All target table cells in this slice are printed numeric values. Numeric zero is retained as `0`; no target cell is represented by a dash or blank. The tables do not mark these 1999–2004 observations provisional; this is reported as “not marked provisional,” not as proof of finality.

## Results

The separate long-form ledger contains **192 rows** (unique key: reporting year × subsidiary × measure), covering 1999–2004, all eight subsidiaries, and all four measures.

- Candidate versus DGMS Annual Report 2006: **192 matching**, **0 conflicting**, **0 incomplete** measure cells.
- DGMS Annual Report 2006 versus DGMS Annual Report 2008 for 2001–2004: **128 overlapping measure cells; all match** on the inspected tables. The later publication therefore supplies a second publication vintage for these years, but no revision conflict was found in this overlap. DGMS 2008 does not cover 1999–2000 in this comparison.
- All six years × four measures: the eight subsidiary values sum to the separately published CIL aggregate in DGMS 2006 (**24/24 reconciliations**). The CIL aggregates are comparator fields only and are not separate subsidiary rows.
- Missing candidate values: none. Source blanks/dashes/unavailable values among the 192 target cells: none.

## Year-by-year CIL reconciliation

| Year | Fatal accidents | Fatalities | Serious accidents | Serious injuries |
|---:|---|---|---|---|
| 1999 | 93 = 93 (reconciles) | 102 = 102 (reconciles) | 467 = 467 (reconciles) | 502 = 502 (reconciles) |
| 2000 | 80 = 80 (reconciles) | 100 = 100 (reconciles) | 547 = 547 (reconciles) | 583 = 583 (reconciles) |
| 2001 | 70 = 70 (reconciles) | 105 = 105 (reconciles) | 529 = 529 (reconciles) | 564 = 564 (reconciles) |
| 2002 | 62 = 62 (reconciles) | 69 = 69 (reconciles) | 482 = 482 (reconciles) | 509 = 509 (reconciles) |
| 2003 | 60 = 60 (reconciles) | 64 = 64 (reconciles) | 447 = 447 (reconciles) | 467 = 467 (reconciles) |
| 2004 | 66 = 66 (reconciles) | 70 = 70 (reconciles) | 491 = 491 (reconciles) | 508 = 508 (reconciles) |

## Discrepancies and limitations

No candidate-to-DGMS 2006 value discrepancy was found in this 1999–2004 slice, and no 2001–2004 difference was found between the inspected DGMS 2006 and 2008 tables. There are therefore no unresolved numeric discrepancies in the checked records.

This does not resolve source-vintage issues elsewhere in the historical panel (including previously documented years), establish that every annual observation from 1999–2025 is verified, or establish stable definitions across all report editions. The comparison verifies the four printed measures in the specified tables only. It does not infer exposure, operating-mine coverage, or zero accidents for mines absent from other datasets. The serious-injury measure remains distinct from serious accidents; DGMS definitions and footnotes should be preserved when constructing any model target.

The AR2008 comparison covers 2001–2004 only. It is an overlapping official publication check, not an independent correction note. Both editions agree for this overlap. No Ministry vintage comparison is asserted by this supplement.

## Validation

- Expected and actual ledger rows: **192**.
- Unique year–subsidiary–measure keys: **192**.
- Years: **1999–2004** (six).
- Subsidiaries: **8/8** (BCCL, CCL, ECL, MCL, NCL, NEC, SECL, WCL).
- Measures: **4/4** (fatal accidents, fatalities, serious accidents, serious injuries).
- Candidate/source cells complete: **192/192**.
- DGMS 2006 comparisons: **192/192 match**.
- DGMS 2008 overlap: **128/128 match** for 2001–2004.
- CIL aggregate reconciliations: **24/24 reconcile**.
- CIL rows in ledger as subsidiary observations: **0**; aggregates appear only as reconciliation columns.

## Recommended next period

Proceed next to a controlled verification of **2013–2016** using the corresponding original DGMS annual reports and Ministry source vintages. This period is useful because it directly investigates previously recorded 2015 and 2016 conflicts. Preserve every publication vintage and report final/provisional status before considering any single value for modeling.

## Files created and preservation

- `dgms_ar2006_candidate_comparison_1999_2004.csv` — long-form ledger.
- `dgms_ar2006_source_verification_report_1999_2004.md` — this report.
- `sources/DGMS_AR_2008.pdf` — unchanged official source copy for the overlap check.

The candidate panel, source-observation ledger, prior verification reports, and application/model files were read only. No model or pipeline was run.

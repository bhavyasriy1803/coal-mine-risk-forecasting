# Historical company/subsidiary coal safety series, 2000–2016

Prepared 26 October 2026. This is a new, source-led annual series for the eight CIL subsidiaries and the separately identified CIL aggregate. It does not include mine-level observations. The CIL aggregate is retained as a distinct row for source completeness and must not be added to the eight subsidiaries in the same modelling population.

## Files

- `historical_company_safety_2000_2016.csv` — annual measure table.
- `historical_company_safety_source_ledger.csv` — one source and provenance entry per output row, with the same reported measures and status notes.

## Source inventory and use

| Official report | Data used and coverage | Table / printed pages | Status and limitations |
|---|---|---|---|
| [DGMS Annual Report 2006](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2006.pdf) | Owner/company rows for BCCL, CCL, ECL, MCL, NCL, NEC, SECL, WCL and CIL; calendar years 2000–2006. Fatal accidents, fatalities, serious accidents and serious injuries are available as total measures (the source also splits underground, opencast and aboveground). | Tables 2.8 and 2.9, printed pp. 44–45 and 49–50. | The report explicitly marks 2006 figures provisional. It is a historical report vintage; later DGMS tables revise some overlapping years. NEC is transcribed as printed, including the unusual 2005 serious row (zero serious accidents, one injury in later DGMS reporting; the 2006 vintage reports one/one). |
| [Ministry of Coal Annual Report 2010–11, Safety in Coal Mines](https://coal.gov.in/sites/default/files/2019-11/xchap9.pdf) | CIL subsidiaries and CIL aggregate, calendar year 2007 (table also covers 2008–2010). Four measures. | Table 9.3.2, printed p. 61. | The report says 2009 and 2010 are provisional / subject to DGMS reconciliation. 2007 is not so labelled in the table. |
| [Ministry of Coal Annual Report 2011–12, Safety in Coal Mines](https://coal.gov.in/sites/default/files/2019-11/nchap9.pdf) | CIL subsidiaries and CIL aggregate, calendar years 2008–2011. Four measures. | Table 9.3.2, printed p. 54. | Calendar-year series. The publication notes provisional/reconciliation status for current-year figures. DGMS's 2012 report contains different later values for several overlapping rows; these are flagged rather than silently reconciled. |
| [DGMS Annual Report 2012](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf) | CIL subsidiaries and CIL aggregate; calendar year 2012 extracted from eight-year owner-wise series. Four measures. | Tables 2.8 and 2.9, printed pp. 43–44 and 48–49. | DGMS states 2011 and 2012 fatal figures are provisional. 2012 measures are therefore marked provisional. The report also supplies revised values for 2005–2011, which are used for conflict checks, not substituted into the selected MoC vintage series. |
| [Ministry of Coal Annual Report 2013–14](https://coal.gov.in/sites/default/files/2019-11/Chap9AnRep1314.pdf) | Company/subsidiary and CIL aggregate values for calendar year 2013. Four measures. | Table 9.8.3, printed p. 86. | Report says figures are provisional and subject to reconciliation with DGMS. |
| [Ministry of Coal Annual Report 2016–17](https://coal.nic.in/sites/default/files/2019-11/chap11AnnualReport1617en.pdf) | Company/subsidiary and CIL aggregate values for calendar year 2014. Four measures. | Table 4, printed p. 90. | 2014 fatal accident/fatality values were also checked against the official 40th Standing Committee on Safety in Coal Mines agenda (2016 meeting). |
| [Ministry of Coal Annual Report 2017–18](https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1718en.pdf) | Company/subsidiary and CIL aggregate values for calendar years 2015–2016. Four measures. | “Company-wise Accident Statistics during the period 2015 to 2017”, printed p. 90. | Used as the later published vintage. It differs from earlier official publications for 2015–2016; these rows remain explicitly flagged as conflicting revisions. |
| [Ministry of Coal Annual Report 2015–16](https://coal.gov.in/index.php/public-information/reports/annual-reports/annual-report-2015-16) | Used as an aggregate cross-check only; reports 2014 and 2015 coal-sector figures. | Safety statistics table (annual report chapter). | Its 2015 figures (37/37/134/141) do not match the later CIL aggregate row (38/38/132/140). Scope and revision basis are unresolved; it is not used as a substitute for the company-wise rows. |

The [DGMS annual-report catalogue](https://www.dgms.gov.in/UserView/index?mid=1491) and [Ministry of Coal annual-report catalogue](https://coal.gov.in/index.php/public-information/reports/annual-reports) are the official discovery points for the source series. The annual tables report calendar years; these were not converted from financial years or multi-year averages.

## Extracted coverage and structure

- **Rows:** 153 (17 calendar years × 9 entities).
- **Years:** every year 2000 through 2016 is represented.
- **Entities:** ECL, BCCL, CCL, NCL, WCL, SECL, MCL, NEC, and CIL.
- **Measures:** fatal accidents, fatalities, serious accidents, serious injuries.
- **Missing measure cells:** none in the selected rows. Explicitly published zeros remain zero; absent/unavailable years were not turned into zeros.
- **Duplicate entity-year keys:** none (key: `reference_year` + `company_or_subsidiary`).
- **Types:** year and measures are integer-valued; source/provenance/status columns are text.

The output preserves the report's company labels and observations. `aggregation_level` labels CIL as `company_aggregate` and the other eight as `subsidiary`. Do not sum the CIL row with its constituent subsidiary rows; use one aggregation level per analysis.

## Validation findings

### Internal checks

- All 153 expected entity-year keys are present, with no duplicate keys.
- No required measure field is blank.
- The CIL aggregate equals the sum of the eight subsidiary rows for all four measures in every year **except 2005 serious accidents**, where the DGMS 2006 vintage reports CIL = 304 and subsidiaries sum to 305. Both published figures are retained unchanged; the one-count discrepancy is unresolved.
- In all other years in this file, CIL and subsidiary sums reconcile measure by measure. This is a check on arithmetic, not evidence that the two aggregation levels are interchangeable.

### Cross-report conflicts and provisional values

- DGMS 2012 Table 2.8 gives CIL fatal accidents/fatalities of **75/94 for 2010** and **50/52 for 2011**; the selected Ministry of Coal 2010–11 / 2011–12 tables give **77/95** and **55/56** respectively. DGMS Table 2.9 likewise differs from the Ministry serious-accident/injury totals for those overlapping years (for example, 2011 CIL 234/252 in DGMS versus 173/187 in the selected MoC report). These are material source-vintage or reconciliation conflicts, not resolved values. The CSV retains the Ministry annual-series values for 2010–2011 and marks their status/notes.
- DGMS marks 2012 fatal values provisional; the 2012 rows remain marked provisional.
- MoC 2013–14 marks 2013 values provisional and subject to DGMS reconciliation.
- For 2015, MoC AR 2015–16's coal-sector aggregate is 37/37/134/141, while the company-wise CIL aggregate in the later MoC AR 2017–18 table is 38/38/132/140. The source scope/revision distinction is unresolved; selected row comes from the later company-wise table and is flagged.
- For 2016, MoC AR 2016–17 reports CIL fatalities 56 (its company rows sum to 56); MoC AR 2017–18 later reports 61, including ECL 31 rather than 26. The later table value (61) is selected and the row is flagged as a conflicting revision.
- Serious injury definitions may include serious injuries associated with fatal accidents in some Ministry series; do not interpret `serious_injuries` as an injury count disjoint from fatalities without verifying the source's definition for the particular report. Rates were not extracted or harmonized.

These overlaps have been checked as source comparisons, but not every company-year cell across every overlapping report has been fully reconciled to DGMS. The ledger records the selected source for each row; unresolved discrepancies are listed here instead of being concealed.

## Limitations and recommended handling

1. Treat this as a **source-vintage dataset**, not a single harmonized final DGMS series. In particular, years 2005–2012 have multiple official vintages and 2010–2011 show material disagreements.
2. Preserve the source ledger and status flags in any downstream use. For sensitivity analysis, compare alternative source values rather than overwriting the selected values.
3. Keep CIL aggregate observations separate from the eight subsidiary observations in training/evaluation to avoid double-counting.
4. Confirm the definition of serious injuries and the final/provisional status with the relevant report notes before using injury counts as targets.
5. This dataset is company/subsidiary-level. It cannot be appended to the separate mine-level accident dataset as though the records represented the same observational unit.

No existing data, backups, PDFs, reports, code, models, or configuration files were intentionally edited. Existing project-file integrity was checked against the pre-task SHA-256 manifest; the only new project files from this task are the CSV, ledger CSV, and this report under `historical_company_safety/`.

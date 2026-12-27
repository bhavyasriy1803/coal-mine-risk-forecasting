# Fatal-accident source verification (read-only)

**Audit folder:** `indian_coal_safety_data/project_audit_20261026_fatal_accident_verification`  
**Scope:** Indian CIL subsidiary fatal-accident counts; eight subsidiaries, 1999–2025. No data or code was changed.

## Executive findings

The original Ministry of Coal reports directly inspected for 2017–2023 establish the annual table values for all 56 subsidiary-year cells. Compared with the inherited candidate panel, **all 56 primary-source table cells were checked; 46 candidate observations agree with the selected full-year source values, 3 are conflicting 2021 source vintages, 6 are unresolved 2022 candidate/source mismatches, and 1 (MCL 2017) is a November-only candidate against a full-year source value**. The 2021 disagreement is between official reports; the 2022 mismatch cause is not established.

The 2017–2023 split remains a **candidate** and its boundaries are preserved. However, the existing test labels are not ready to score as-is. Keep the years in that candidate period, preserve source vintages, and resolve/flag 2017 MCL, 2021 and 2022 before any evaluation. 2024 now has a full-year table in the 2025–26 Annual Report, but its eight subsidiary values sum to 23 versus CIL aggregate 22; 2025 remains through November only.

The 1999–2016 rows are mostly inherited from earlier project panels and audits. Direct source inspection in this task was limited to available Ministry tables for 2010, 2011, 2013, 2015 and 2016; DGMS reports for much of the earlier period are not present in project downloads. The ledger explicitly marks inherited/unrechecked values.

## Direct source evidence

| Reporting year(s) | Original source and locator | Finding |
|---|---|---|
| 2010–2011 | Ministry of Coal Annual Report 2011–12, Tables 9.3.1–9.3.2, printed pp. 54–55, PDF pp. 4–5 | Directly inspected; 2010 BCCL/WCL differ between the 2010–11 and 2011–12 reports. 2011 is labelled provisional. DGMS 2012 aggregate conflict is listed in the earlier audit but original PDF is unavailable locally here. |
| 2013 | Ministry of Coal Annual Report 2013–14, Table 9.8.3, printed p. 87/PDF p. 15 | Directly inspected; source says subject to reconciliation with DGMS. |
| 2015–2016 | Ministry of Coal Annual Report 2017–18, Table 4, printed p. 90/PDF p. 5 | Directly inspected. 2015 subsidiary values sum to CIL 38, conflicting with the 37 CIL total in Annual Report 2015–16. 2016 fatal-accident count is 38; the known revision is in fatalities (56 vs 61), not this measure. |
| 2017–2018 | Ministry of Coal Annual Report 2018–19, Table 4, printed p. 94/PDF p. 6 | Directly inspected; 2017 full-year subsidiary fatal-accident counts sum to 34; 2018 sum to 33. |
| 2019 | Ministry of Coal Annual Report 2019–20, Table 4, printed p. 108/PDF p. 10 | Directly inspected; subsidiary values sum to 30. |
| 2020–2021 | Ministry of Coal Annual Report 2021–22, Table 4, printed p. 177/PDF p. 7 | Directly inspected. 2020 values sum to 29; the table’s 2021 vintage sums to 23. |
| 2021–2022 | Ministry of Coal Annual Report 2022–23, Table 4, printed p. 195/PDF p. 17 | Directly inspected source vintage: 2021 sum 23; 2022 through November sum 17. |
| 2021–2024 | Ministry of Coal Annual Report 2023–24, Tables 3–4, printed pp. 195–196/PDF pp. 17–18 | Directly inspected: 2021 sum 27 (conflicts with earlier 23); 2022 sum 18; 2023 sum 26; the 2024-25 report’s 2024 column only through March (4 CIL fatal accidents); the later 2025-26 report provides a full-year 2024 comparator, with a subsidiary/CIL mismatch of 23 vs 22. |

All checked counts are fatal **accidents**, not fatalities, serious accidents or serious injuries. A report title’s financial year does not change the calendar-year reference of these tables. Publication day was not stated in the local copies consulted; the ledger records “not stated” rather than guessing.

## Historical coverage and confidence

The ledger contains 216 subsidiary-year candidate rows (8 subsidiaries × 27 years, 1999–2025), without CIL aggregate rows. 1999 and 2000–2009 values rely on earlier project source citations; original DGMS PDFs were not locally available for this reinspection. 2012 relies on the earlier audit’s DGMS citation, not a locally re-opened report. 2014 is inherited from the existing panel and is not independently verified here. 2010, 2011, 2013, 2015 and 2016 have local Ministry source inspection as detailed in the ledger.

The 2024–25 report contains partial 2024 values; the later 2025–26 report supplies full-year 2024 values, with a one-accident subsidiary/CIL sum mismatch. The 2025 values are through November only. Missing source rows are not interpreted as zero.

## Candidate temporal split

Keep **1999–2016 training candidate**, **2017–2023 testing candidate**, and **2024–2025 held-out candidate** unchanged. This audit does not justify shifting the year boundaries. It does show that source verification is a prerequisite to using all rows: exclude or separately version the partial 2017 value, unresolved 2021 source vintages and 2022 mismatched candidate values until documented. Do not include CIL aggregate observations alongside subsidiaries as independent training cases.

## Limitations and exact follow-up

- Obtain/inspect the official DGMS Annual Report 2012 and its Tables 2.8–2.9 to resolve 2010–2011 values and compare subsidiary details, not merely CIL totals.
- Obtain/inspect DGMS Annual Reports 2001–2011 (or official source files cited in the older ledger) for direct primary-source checks of 1999–2009 and 2010–2011.
- Locate the official correction/reconciliation notice for 2010–2011, 2015 and 2024; neither a revision nor its cause is established by the reports inspected.
- Locate a source explanation for the 2021 change (23 to 27) and validate 2022 candidate panel row alignment against its original extraction inputs.
- Reconcile the 2024 full-year CIL/subsidiary mismatch against DGMS; obtain a full-year 2025 publication after year end and reconciliation.
- Exact 2017–2023 inspection pages are listed per row in the ledger. The specific unresolved page/source review is the missing DGMS AR 2012 tables and any correction/reconciliation documents for 2010–11, 2015 and 2021–22.

## Files and preservation

- `indian_coal_safety_data/project_audit_20261026_fatal_accident_verification/fatal_accident_source_verification_ledger_1999_2025.csv`
- `indian_coal_safety_data/project_audit_20261026_fatal_accident_verification/fatal_accident_discrepancy_register_1999_2025.csv`
- `indian_coal_safety_data/project_audit_20261026_fatal_accident_verification/fatal_accident_source_verification_report.md`
- `indian_coal_safety_data/project_audit_20261026_fatal_accident_verification/manual_source_inspection_needed.md`

Only new files in this audit folder were created. Existing datasets, backups, reports, source PDFs, application files and Git state were left unchanged.

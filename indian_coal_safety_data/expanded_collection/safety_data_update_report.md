# Safety Data Update Report

**Updated:** 2026-10-26 13:46:09 IST
 
## Files

- Dataset updated: `indian_coal_safety_data/expanded_collection/expanded_indian_safety_data.csv`
- Original CSV backup: `indian_coal_safety_data/expanded_collection/expanded_indian_safety_data_backup_20261026_134609_IST.csv`

## Records added

Added 18 rows: for each of CY 2020 and CY 2021, one record for each of ECL, BCCL, CCL, NCL, WCL, SECL, MCL, NEC, and the CIL aggregate. CIL uses `aggregation_level=Company`; the eight subsidiaries use `aggregation_level=Subsidiary`.

Accident counts (fatal accidents, fatalities, serious accidents, serious injuries):

| Year | Entity | FA | Fatalities | SA | Serious injuries |
|---:|---|---:|---:|---:|---:|
| 2020 | ECL | 6 | 7 | 18 | 22 |
| 2020 | BCCL | 2 | 2 | 9 | 9 |
| 2020 | CCL | 1 | 1 | 7 | 7 |
| 2020 | NCL | 2 | 2 | 14 | 15 |
| 2020 | WCL | 4 | 4 | 6 | 7 |
| 2020 | SECL | 10 | 10 | 15 | 16 |
| 2020 | MCL | 4 | 4 | 4 | 4 |
| 2020 | NEC | 0 | 0 | 0 | 0 |
| 2020 | CIL | 29 | 30 | 73 | 80 |
| 2021 | ECL | 6 | 7 | 10 | 11 |
| 2021 | BCCL | 2 | 3 | 6 | 7 |
| 2021 | CCL | 1 | 1 | 2 | 2 |
| 2021 | NCL | 3 | 3 | 9 | 9 |
| 2021 | WCL | 5 | 5 | 6 | 7 |
| 2021 | SECL | 5 | 5 | 20 | 20 |
| 2021 | MCL | 1 | 1 | 2 | 2 |
| 2021 | NEC | 0 | 0 | 0 | 0 |
| 2021 | CIL | 23 | 25 | 55 | 58 |

Rates were also populated from Table 5 of the primary source: fatality rate per MT, fatality rate per 3 lakh man-shifts, serious-injury rate per MT, and serious-injury rate per 3 lakh man-shifts. Production and workforce remain blank because those values are not supplied by these tables.

## Verification and validation

- Primary source: local MoC Annual Report 2022-23, Chapter 8, printed page 195 / extracted page 17, Tables 4 and 5. The page image was inspected directly.
- Cross-check: local MoC Annual Report 2021-22, Chapter 8, printed page 177 / extracted page 7, Tables 4 and 5; reported accident counts and fatality rates match.
- Existing target-year `(year, entity_name)` records for the 18 requested CIL entries before update: 0; all 18 were added, none skipped.
- Original row count: 137. Added: 18. Final row count: 155. Expected and observed final count: 155.
- Expected 2020/2021 entity-year combinations present: 18/18. Duplicate entity-year records among the requested combinations: 0.
- Missing cells among added rows: `coal_production_mt` and `workforce` for all 18 rows; left blank as unavailable. No accident or rate values are blank.
- All original parsed records remain unchanged and in their original order; existing NLCIL, national-level, SCCL, and all other rows were preserved.

## Limitations

- The source tables cover the eight CIL subsidiaries and CIL aggregate. They do not provide SCCL or NLCIL values for these years.
- CIL aggregate rows are explicitly marked `Company`; downstream subsidiary-only modeling should filter to `aggregation_level=Subsidiary` to avoid mixing aggregate and subsidiary counts.

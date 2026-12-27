import csv
from pathlib import Path


OUT = Path(__file__).parent
PANEL = Path(__file__).parents[1] / "historical_expansion_20261026" / "B_cil_subsidiary_candidate_1999_2025.csv"
ENTITIES = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]

# Transcribed from DGMS Annual Report 2012, Tables 2.8 and 2.9.
# Measure order: fatal accidents, fatalities, serious accidents, serious injuries.
SOURCE = {
    2009: {
        "BCCL": [14, 18, 41, 44], "CCL": [6, 6, 6, 8], "ECL": [8, 9, 110, 112],
        "MCL": [3, 3, 6, 6], "NCL": [4, 4, 2, 2], "NEC": [0, 0, 0, 0],
        "SECL": [9, 9, 46, 51], "WCL": [11, 13, 38, 39],
    },
    2010: {
        "BCCL": [7, 7, 25, 29], "CCL": [8, 10, 8, 9], "ECL": [13, 13, 57, 57],
        "MCL": [2, 2, 6, 6], "NCL": [12, 12, 10, 10], "NEC": [1, 1, 0, 0],
        "SECL": [19, 33, 43, 53], "WCL": [13, 16, 40, 44],
    },
    2011: {
        "BCCL": [6, 7, 36, 42], "CCL": [6, 6, 16, 16], "ECL": [8, 8, 84, 88],
        "MCL": [4, 4, 10, 10], "NCL": [5, 5, 5, 6], "NEC": [2, 2, 0, 0],
        "SECL": [11, 11, 41, 42], "WCL": [8, 9, 42, 48],
    },
    2012: {
        "BCCL": [12, 12, 24, 26], "CCL": [5, 6, 9, 9], "ECL": [11, 11, 87, 91],
        "MCL": [2, 2, 9, 9], "NCL": [7, 7, 6, 6], "NEC": [1, 1, 0, 0],
        "SECL": [10, 11, 33, 34], "WCL": [9, 10, 31, 33],
    },
}
AGGREGATES = {
    2009: [55, 62, 249, 262],
    2010: [75, 94, 189, 208],
    2011: [50, 52, 234, 252],
    2012: [57, 60, 199, 208],
}

with PANEL.open(encoding="utf-8-sig", newline="") as stream:
    candidate = {(int(row["reporting_year"]), row["entity_name"]): row for row in csv.DictReader(stream)}

fields = [
    "reporting_year", "subsidiary", "candidate_fatal_accidents", "DGMS_fatal_accidents", "fatal_accidents_match",
    "candidate_fatalities", "DGMS_fatalities", "fatalities_match", "candidate_serious_accidents",
    "DGMS_serious_accidents", "serious_accidents_match", "candidate_serious_injuries",
    "DGMS_serious_injuries", "serious_injuries_match", "row_classification", "source_title",
    "source_tables", "printed_pages", "pdf_pages", "reporting_status", "source_url", "verification_method", "notes",
]
rows = []
candidate_keys = ["fatal_accidents", "fatalities", "serious_accidents", "serious_injuries"]
for year, companies in SOURCE.items():
    for company in ENTITIES:
        old = candidate[(year, company)]
        candidate_values = [int(old[key]) for key in candidate_keys]
        source_values = companies[company]
        matches = [candidate_values[i] == source_values[i] for i in range(4)]
        rows.append({
            "reporting_year": year,
            "subsidiary": company,
            "candidate_fatal_accidents": candidate_values[0],
            "DGMS_fatal_accidents": source_values[0],
            "fatal_accidents_match": str(matches[0]).lower(),
            "candidate_fatalities": candidate_values[1],
            "DGMS_fatalities": source_values[1],
            "fatalities_match": str(matches[1]).lower(),
            "candidate_serious_accidents": candidate_values[2],
            "DGMS_serious_accidents": source_values[2],
            "serious_accidents_match": str(matches[2]).lower(),
            "candidate_serious_injuries": candidate_values[3],
            "DGMS_serious_injuries": source_values[3],
            "serious_injuries_match": str(matches[3]).lower(),
            "row_classification": "all_four_measures_match" if all(matches) else "candidate_conflicts_with_DGMS_vintage",
            "source_title": "DGMS Annual Report 2012",
            "source_tables": "Table 2.8 (fatal accidents/fatalities); Table 2.9 (serious accidents/injuries)",
            "printed_pages": "43-44; 48-49",
            "pdf_pages": "43-44; 48-49",
            "reporting_status": "2011 and 2012 explicitly provisional; 2009 and 2010 not flagged provisional in table notes",
            "source_url": "https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf",
            "verification_method": "Direct inspection of official PDF text/table layer; rendered page images not reviewed in this batch",
            "notes": "DGMS CIL aggregate comparator (FA/fatalities/SA/SI): " + "/".join(map(str, AGGREGATES[year])) + ". CIL is not counted as a subsidiary row.",
        })

ledger = OUT / "dgms_ar2012_subsidiary_source_check_2009_2012.csv"
with ledger.open("w", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

fully_matching = sum(row["row_classification"] == "all_four_measures_match" for row in rows)
metric_matches = sum(row[key] == "true" for row in rows for key in [
    "fatal_accidents_match", "fatalities_match", "serious_accidents_match", "serious_injuries_match"
])
year_matches = {
    year: sum(row["reporting_year"] == year and row["row_classification"] == "all_four_measures_match" for row in rows)
    for year in [2009, 2010, 2011, 2012]
}
year_candidate_sums = {
    year: [sum(int(row[key]) for row in rows if row["reporting_year"] == year) for key in [
        "candidate_fatal_accidents", "candidate_fatalities", "candidate_serious_accidents", "candidate_serious_injuries"
    ]]
    for year in [2009, 2010, 2011, 2012]
}

report = f"""# Subsidiary-year source verification: DGMS 2009–2012 batch

**Audit date:** 26 October 2026  
**Source:** Directorate General of Mines Safety (DGMS), *Annual Report 2012*, official PDF: <https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf>  
**Scope:** Eight CIL subsidiaries, calendar years 2009–2012, comparing the existing candidate panel with DGMS owner-wise tables. This is a new verification supplement; it does not replace or edit any existing dataset or earlier audit.

## Findings

I checked 32 subsidiary-year rows and all four measures in each row (128 value comparisons) against the table text in the official DGMS PDF. Full four-measure row matches: 2009 {year_matches[2009]}/8, 2010 {year_matches[2010]}/8, 2011 {year_matches[2011]}/8, and 2012 {year_matches[2012]}/8. Differences are conflicts between official source vintages, not proof that either source is erroneous.

| Calendar year | Candidate rows matching all four DGMS measures | DGMS CIL total (fatal accidents / fatalities / serious accidents / serious injuries) | DGMS reporting note |
|---|---:|---|---|
| 2009 | 8 of 8 | 55 / 62 / 249 / 262 | No provisional note shown for 2009 in these table notes |
| 2010 | {year_matches[2010]} of 8 | 75 / 94 / 189 / 208 | No provisional note shown for 2010 in these table notes |
| 2011 | {year_matches[2011]} of 8 | 50 / 52 / 234 / 252 | Explicitly provisional |
| 2012 | 8 of 8 | 57 / 60 / 199 / 208 | Explicitly provisional |

DGMS's subsidiary component values sum to the DGMS CIL totals in the four years above. Candidate component sums are 2009 {" / ".join(map(str, year_candidate_sums[2009]))}, 2010 {" / ".join(map(str, year_candidate_sums[2010]))}, 2011 {" / ".join(map(str, year_candidate_sums[2011]))}, and 2012 {" / ".join(map(str, year_candidate_sums[2012]))} (measure order: fatal accidents / fatalities / serious accidents / serious injuries). The CIL rows are comparison controls only and are not included as subsidiary observations.

### Main conflicts surfaced

- **2010:** Differences include fatal-accident/fatality counts for BCCL, ECL and WCL; fatal-accident count for SECL; and serious-accident/injury values for MCL and SECL. Other measures match and are marked individually in the CSV ledger. DGMS subsidiary values sum to its CIL total (75 / 94 / 189 / 208); candidate components sum to {" / ".join(map(str, year_candidate_sums[2010]))}.
- **2011:** DGMS reports CIL totals of 50 fatal accidents and 52 fatalities, versus the candidate component sums of 55 and 56. DGMS serious accidents/injuries total 234 / 252; the candidate components differ. DGMS labels 2011 provisional. No official correction/reconciliation explaining the differences was found in this check.
- **2009 and 2012:** All four measures for all eight subsidiaries match this DGMS vintage. 2012 is still provisional, so agreement does not make it final.

## Source interpretation and limits

- Table 2.8 reports fatal accidents and persons killed separately. Table 2.9 reports serious accidents and serious injuries separately. DGMS states that serious-injury totals include persons seriously injured in fatal accidents.
- Table 2.8 is on printed pages 43–44 (PDF pages 43–44); Table 2.9 is on printed pages 48–49 (PDF pages 48–49).
- Verification used the searchable text/table layer of the original official PDF. I did not render and compare page images; classify these as directly text-layer checked, not visually page-checked.
- Only the eight subsidiaries are compared. Other owner rows and the separate CIL aggregate are not treated as subsidiaries.
- This does not resolve which source vintage should be selected for 2010 or 2011. Do not overwrite candidate values or use either conflicting vintage without a documented source policy.

## Deliverables and next verification work

- `dgms_ar2012_subsidiary_source_check_2009_2012.csv` contains the 32 row-level comparisons and source locators. It has {len(rows)} records, {len(fields)} columns, {fully_matching} rows matching all four measures, and {metric_matches}/128 measure cells matching.
- The full 1999–2025 candidate panel remains only partially verified. Next, directly inspect the original DGMS and Ministry source tables for 1999–2008 and 2013–2025, then compare all four measures measure by measure. Resolve 2010–2011 conflicts only if an official correction or reconciliation is located. Render pages where extraction is uncertain.
"""
(OUT / "dgms_ar2012_subsidiary_source_check_report.md").write_text(report, encoding="utf-8")
print(f"ledger_rows={len(rows)} fully_matching_rows={fully_matching} matching_measure_cells={metric_matches}/128 conflicting_rows={len(rows)-fully_matching}")

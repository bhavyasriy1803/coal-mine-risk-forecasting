import csv
from pathlib import Path

OUT = Path(__file__).parent
COMPANIES = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL", "CIL"]

# Values are in the source's order: fatal accidents, fatalities, serious accidents, serious injuries.
# CIL is retained as a separate aggregate comparator, never as a ninth subsidiary.
DATA = {
    ("MoC Annual Report 2010-11", "Table 9.3.1", 2010): {
        "BCCL": [9, 9, 21, 26], "CCL": [8, 10, 8, 9], "ECL": [12, 12, 53, 53],
        "MCL": [2, 2, 3, 3], "NCL": [12, 12, 7, 7], "NEC": [1, 1, 0, 0],
        "SECL": [20, 33, 36, 44], "WCL": [13, 16, 37, 61], "CIL": [77, 95, 165, 183],
    },
    ("MoC Annual Report 2010-11", "Table 9.3.2", 2010): {
        "BCCL": [9, 9, 21, 26], "CCL": [8, 10, 8, 9], "ECL": [12, 12, 53, 53],
        "MCL": [2, 2, 3, 3], "NCL": [12, 12, 7, 7], "NEC": [1, 1, 0, 0],
        "SECL": [20, 33, 36, 44], "WCL": [13, 16, 37, 41], "CIL": [77, 95, 165, 183],
    },
    ("MoC Annual Report 2011-12", "Table 9.3.2", 2010): {
        "BCCL": [8, 8, 25, 29], "CCL": [8, 10, 8, 9], "ECL": [12, 12, 57, 57],
        "MCL": [2, 2, 5, 5], "NCL": [12, 12, 10, 10], "NEC": [1, 1, 0, 0],
        "SECL": [20, 33, 42, 52], "WCL": [12, 15, 40, 44], "CIL": [75, 93, 187, 206],
    },
    ("MoC Annual Report 2011-12", "Table 9.3.2", 2011): {
        "BCCL": [7, 8, 33, 38], "CCL": [6, 6, 14, 14], "ECL": [7, 7, 35, 38],
        "MCL": [5, 5, 8, 8], "NCL": [4, 4, 5, 6], "NEC": [2, 2, 0, 0],
        "SECL": [14, 14, 38, 39], "WCL": [10, 10, 40, 44], "CIL": [55, 56, 173, 187],
    },
    ("DGMS Annual Report 2012", "Tables 2.8 and 2.9", 2010): {
        "BCCL": [7, 7, 25, 29], "CCL": [8, 10, 8, 9], "ECL": [13, 13, 57, 57],
        "MCL": [2, 2, 6, 6], "NCL": [12, 12, 10, 10], "NEC": [1, 1, 0, 0],
        "SECL": [19, 33, 43, 53], "WCL": [13, 16, 40, 44], "CIL": [75, 94, 189, 208],
    },
    ("DGMS Annual Report 2012", "Tables 2.8 and 2.9", 2011): {
        "BCCL": [6, 7, 36, 42], "CCL": [6, 6, 16, 16], "ECL": [8, 8, 84, 88],
        "MCL": [4, 4, 10, 10], "NCL": [5, 5, 5, 6], "NEC": [2, 2, 0, 0],
        "SECL": [11, 11, 41, 42], "WCL": [8, 9, 42, 48], "CIL": [50, 52, 234, 252],
    },
}

SOURCE_INFO = {
    "MoC Annual Report 2010-11": {
        "url": "https://coal.gov.in/sites/default/files/2019-11/xchap9.pdf",
        "local_file": "indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2010-11_safety_ch8_1.pdf",
        "pages": "printed 61; PDF 5",
        "status": "2010 figures updated as of 31 December 2010 and provisional; Table 9.3.2 also says subject to reconciliation with DGMS",
    },
    "MoC Annual Report 2011-12": {
        "url": "https://coal.gov.in/sites/default/files/2019-11/nchap9.pdf",
        "local_file": "indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2011-12_safety_ch8_1.pdf",
        "pages": "printed 55; PDF 5",
        "status": "2009–2011 figures provisional in Table 9.3.2; source says calendar-year reporting and subject to DGMS reconciliation",
    },
    "DGMS Annual Report 2012": {
        "url": "https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf",
        "local_file": "/tmp/DGMS_AR_2012_visual_check.pdf (temporary visual-review copy)",
        "pages": "Tables 2.8 printed/PDF 43–44; Table 2.9 printed/PDF 48–49",
        "status": "Table notes mark 2011 and 2012 provisional; 2010 not marked provisional in these table notes",
    },
}

rows = []
for (title, table, year), entities in DATA.items():
    for entity in COMPANIES:
        values = entities[entity]
        info = SOURCE_INFO[title]
        rows.append({
            "reporting_year": year,
            "entity": entity,
            "entity_level": "CIL aggregate" if entity == "CIL" else "subsidiary",
            "source_title": title,
            "source_table": table,
            "fatal_accidents": values[0],
            "fatalities": values[1],
            "serious_accidents": values[2],
            "serious_injuries": values[3],
            "printed_and_pdf_pages": info["pages"],
            "reporting_status": info["status"],
            "official_url": info["url"],
            "local_source_file": info["local_file"],
            "review_status": "visually inspected table page" if title.startswith("DGMS") or title.endswith("2011-12") else "visually inspected table page",
        })

with (OUT / "official_source_vintages_2010_2011.csv").open("w", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

report = """# Visual review supplement: DGMS Annual Report 2012 Tables 2.8–2.9

**Review date:** 26 October 2026  
**Scope:** Visual check of the DGMS 2009–2012 comparison ledger and investigation of official 2010–2011 source-vintage differences. This supplement adds findings without changing the earlier report, ledger, or candidate datasets.

## Visual inspection result

The original official DGMS Annual Report 2012 was downloaded unchanged to a temporary file for page rendering. I rendered and visually inspected PDF pages 43–44 (printed pages 43–44, Table 2.8) and PDF pages 48–49 (printed pages 48–49, Table 2.9), then compared all eight subsidiary rows for 2009–2012 with the existing row-level verification CSV.

**Result:** the DGMS values in the row-level CSV agree with the visible source tables for all 32 subsidiary-year rows and all four measures. No DGMS-side transcription, table-row alignment, or table-extraction error was found in this batch. The mismatch is between official publications/source vintages, not a misread of the rendered DGMS table.

## Source-version comparison

I also rendered Ministry of Coal Annual Report 2010–11, printed p. 61/PDF p. 5, and Ministry of Coal Annual Report 2011–12, printed p. 55/PDF p. 5. The candidate panel values for 2010–2011 match the figures printed in the 2011–12 Table 9.3.2. The DGMS figures in the existing comparison CSV match the visually inspected DGMS Tables 2.8 and 2.9. Therefore the candidate-to-DGMS differences for 2010–2011 are supported as differences between published source versions, not a transcription error in either of those checked tables.

The new `official_source_vintages_2010_2011.csv` preserves the eight subsidiary rows and the CIL aggregate separately for each inspected source/table. It includes every competing value, table locator, status note, URL, and local source path.

### 2010 source observations

| Source/table | CIL published total (fatal accidents / fatalities / serious accidents / serious injuries) | Notes |
|---|---|---|
| MoC Annual Report 2010–11, Table 9.3.1 | 77 / 95 / 165 / 183 | WCL serious injuries are printed as 61; the eight subsidiary rows then sum to 203 serious injuries, so the table's subsidiary components do not reconcile to its CIL total. |
| MoC Annual Report 2010–11, Table 9.3.2 | 77 / 95 / 165 / 183 | WCL serious injuries are printed as 41; subsidiary rows sum to the CIL aggregate. This is an internal table-to-table discrepancy in the same report. |
| MoC Annual Report 2011–12, Table 9.3.2 | 75 / 93 / 187 / 206 | Candidate panel's source vintage; figures remain provisional/subject to DGMS reconciliation. |
| DGMS Annual Report 2012, Tables 2.8–2.9 | 75 / 94 / 189 / 208 | DGMS subsidiary rows sum to this aggregate. The source table does not mark 2010 provisional. |

The MoC 2010–11 WCL serious-injury value of 61 in Table 9.3.1 is confirmed as printed in the rendered page; the value of 41 in Table 9.3.2 is also confirmed as printed. This is not caused by our extraction. No correction notice establishing which internal table is authoritative was found in this review.

### 2011 source observations

| Source/table | CIL published total (fatal accidents / fatalities / serious accidents / serious injuries) | Notes |
|---|---|---|
| MoC Annual Report 2011–12, Table 9.3.2 | 55 / 56 / 173 / 187 | Candidate panel's source vintage; explicitly provisional and subject to DGMS reconciliation. Subsidiary components sum to the published aggregate. |
| DGMS Annual Report 2012, Tables 2.8–2.9 | 50 / 52 / 234 / 252 | Explicitly provisional in DGMS table notes. Subsidiary components sum to the published aggregate. |

The figures differ materially across the two official publications, especially for serious accidents and serious injuries. The inspected tables do not explain the cause, and this review did not locate an official correction/reconciliation notice. Both versions remain unresolved; neither is selected as the corrected value.

## Interpretation and limitations

- Fatal accidents, fatalities, serious accidents, and serious injuries remain separate measures. DGMS Table 2.9 notes that serious-injury totals include persons seriously injured in fatal accidents.
- The report titles are financial-year publications, but these accident tables use calendar-year reporting. The Ministry table notes explicitly describe calendar-year reporting; its observations for 2009–2011 are provisional.
- CIL aggregate rows are retained only as aggregate consistency controls and must not be counted as subsidiary observations.
- DGMS Tables 2.8–2.9 and both Ministry pages were visually checked. The new source-vintage ledger records CIL aggregates separately. No values were edited in the original panel or prior verification CSV.
- The temporary downloaded DGMS PDF SHA-256 is `8f978d6170adff7ee300a3f4adaed6f34e420d19f5ed1a89d56a04f5fe049da3`.

## Recommended next historical period

Verify **2005–2008** next. DGMS Annual Report 2012 Tables 2.8–2.9 already cover those years and can be checked against the eight-subsidiary candidate panel. Keep the 2010–2011 competing vintages unresolved unless DGMS or the Ministry publishes a correction or reconciliation.
"""
(OUT / "dgms_ar2012_visual_review_and_source_vintage_supplement.md").write_text(report, encoding="utf-8")
print(f"created source-vintage rows={len(rows)}; entities per source-year=9 including distinct CIL aggregate")

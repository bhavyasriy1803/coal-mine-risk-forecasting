# Visual review supplement: DGMS Annual Report 2012 Tables 2.8–2.9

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

# Targeted Indian-data and source discrepancy audit

**Audit date:** 2026-10-26. Read-only; no models run and no existing data edited.

## Mine-level Question 181 extraction

The local CSV has **502 rows and 13 columns**, spanning 2020–2024. Recomputed sums from the actual rows:

| Year | Mine rows | Fatal accidents | Fatalities | Serious injuries tied to fatal accidents | Serious accidents | Serious injuries tied to serious accidents |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 103 | 48 | 53 | 18 | 117 | 120 |
| 2021 | 121 | 43 | 51 | 2 | 186 | 191 |
| 2022 | 114 | 24 | 28 | 3 | 181 | 187 |
| 2023 | 86 | 38 | 41 | 6 | 117 | 124 |
| 2024* | 78 | 42 | 53 | 3 | 115 | 116 |

The fatal-accident and serious-accident sums match the official Q181 annual coal table for all five years; 2020–2024 totals are explicitly present in the question. Mine-row fatalities sum to 2026/2023 outcomes where a comparator exists. This is an aggregate check, not a re-performance of the prior 502-row manual name/page/measure review. Q181 explicitly labels 2024 provisional. The source does not establish a complete mine roster; no absent mine-year is a zero.

## National annual figures and scope

A scope correction is material: the local DGMS SANKET PDF is titled *Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016–2022*. Its directly read Tables 2.1–2.2 report 2020–2022 fatal accident/fatality and serious accident/injury totals of 48/53 and 117/138; 43/51 and 186/193; 24/28 and 181/190. These values match the coal-only Question 181 data and component sums. The `All Mines India (Coal+Non-Coal)` wording found on a separate project CSV is not supported for these SANKET rows; treat that field label as erroneous pending a controlled reviewed correction.

For 2023, official parliamentary vintages differ: Rajya Sabha Q678 (29 July 2024) reports 37 fatal and 117 serious accidents; Lok Sabha Q181 (12 March 2025) reports 38 and 117, and its mine-level rows sum to 38 fatal accidents and 41 fatalities. A later Lok Sabha answer (4 February 2026) reports 2023 as 38 fatal accidents and 41 fatalities. The newer figures corroborate the Q181 mine-row sums, but no explicit revision notice was located; retain the earlier 37 value as a distinct source vintage.

For 2024, Q181 reports 42 fatal and 115 serious accidents and marks the year provisional; its mine rows sum to 42 fatal accidents, 53 fatalities, and 115 serious accidents. The 4 February 2026 parliamentary answer reports 38 fatal accidents and 49 fatalities for 2024. This is a material later-vintage difference. Do not force reconciliation or describe the Q181 values as final.

The 2024-25 Ministry annual report's state table is for **financial year 2023-24** (37 fatal accidents/40 fatalities and 109 serious accidents/116 serious injuries) and cannot be directly equated with a calendar-year 2023 or 2024 table.

For 2025, a 4 February 2026 parliamentary answer reports **44 fatal accidents and 54 fatalities, provisional**. A Parliamentary Standing Committee report search-indexed table (p.40) reports CIL 2025 as 27 fatal accidents/35 fatalities and 28 serious accidents/31 serious injuries. The latter is an official-source lead, but the PDF page was not independently rendered in this audit. The MoC AR2025-26 table is only CIL through November (25/32/26/29); its eight subsidiary rows **sum exactly** to that aggregate. The earlier project audit’s claimed 25/34/26/34 component sum is an arithmetic error and is corrected in `safety_data_audit_correction_2025_cil.md`.

## Company/subsidiary discrepancy status

- **2005:** DGMS AR2006 Table 2.9 reports CIL 304 serious accidents while subsidiary components sum to 305; NEC is 1/1 in that table versus 0/1 in later reporting. Keep source values distinct.
- **2010:** MoC AR2010-11 gives CIL 77/95/165/183; MoC AR2011-12 gives 75/93/187/206; DGMS AR2012 gives 75/94/189/208. No single source vintage is selected.
- **2011:** MoC AR2011-12 gives 55/56/173/187 and marks 2009–2011 provisional; DGMS AR2012 gives 50/52/234/252. Unresolved.
- **2015:** MoC AR2015-16 reports 37/37/134/141; MoC AR2017-18 reports 38/38/132/140. Both describe CIL/company values, not national totals. Unresolved revision history.
- **2016:** MoC AR2016-17 reports CIL 38/56/113/118 (ECL fatalities 26); AR2017-18 and AR2018-19 report CIL 38/61/113/118 (ECL fatalities 31). Later vintage is repeated, but no correction notice was located.
- **2024 CIL:** Direct text inspection of MoC AR2024-25 printed Table 3 (pp.186–187, through November) gives CIL 22/24/28/34 and subsidiary rows that reconcile to it. The existing expanded CSV stores 17/19/26/32 for CIL under that report; this is a confirmed extraction/transcription discrepancy in the project record. Preserve the existing CSV until a reviewed correction is approved.

The full candidate values and source locators are in `targeted_data_discrepancy_register.csv`. The existing 2000–2016 source ledger is byte-identical to the dataset; it does not independently resolve these source-vintage questions. The historical expansion's reconciled file inherits most 2000–2023 values and does not make them newly verified.

## Model/data suitability

- **Current active pipeline:** Not Indian-only. `run_pipeline.py` imports the MSHA integrator; `data_loader.py` reads US MSHA files; `data_integrator.py` creates production-defined US mine-years and fills unmatched accident records with zero. The processed data sample has US mine IDs/state abbreviations. Saved models/evaluation artifacts are therefore not evidence about Indian mines.
- **Mine-level forecasting:** Not defensible from the Q181 accident-only table alone. No verified complete operating-mine-year frame or exposure denominators are present. Mine names have unresolved identity and duplicate-event candidates; the Kalyan Khani same-year pair must not be treated as separate mines absent event-level proof.
- **Company/subsidiary descriptive trends:** Possible with source vintage and provisional status shown, CIL kept separate from its subsidiaries, and disputed values not forced into one canonical value.
- **Prediction:** Defer. First settle source vintages and identify a defensible Indian observation frame, exposure, target, and chronological evaluation design. If no complete mine roster/denominator can be obtained, revise the research question toward descriptive/organizational safety analysis rather than labeling absent mines zero.

## Official sources referenced

- [DGMS SANKET 2016–2022 source page](https://www.dgms.gov.in/UserView/index?mid=1650) and local PDF `indian_coal_safety_data/DGMS_SANKET_2024.pdf`.
- [Lok Sabha Q181, 12 March 2025, Annexure I](https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals).
- [Rajya Sabha Q678, 29 July 2024](https://sansad.in/getFile/annex/265/AU678_j29jZi.pdf?source=pqars).
- [Lok Sabha answer, 4 February 2026, official eParliament PDF](https://eparlib.sansad.in/bitstream/123456789/3018691/1/lsd_18_VII_04-02-2026_original_corrected.pdf).
- [Standing Committee on Coal, Mines and Steel report](https://eparlib.sansad.in/bitstream/123456789/3018994/1/18_Coal_Mines_and_Steel_18.pdf), p.40 search-indexed excerpt only; not rendered in this audit.
- [Ministry of Coal AR2024-25 safety chapter](https://coal.gov.in/sites/default/files/2025-02/chap14AnnualReport2025en2.pdf).
- [Ministry of Coal AR2025-26 safety chapter](https://coal.gov.in/sites/default/files/2026-02/chap14AnnualReport2026en.pdf).

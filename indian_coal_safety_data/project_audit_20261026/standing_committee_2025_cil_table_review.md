# Follow-up review: 2025 CIL safety table

**Review date:** 2026-10-26  
**Purpose:** Compare the 2025 CIL figures in the official Standing Committee report with the Ministry of Coal 2025 through-November table. This is a new read-only audit note; no existing dataset or report was changed.

## Official source and verification level

The official Standing Committee on Coal, Mines and Steel report, section 3.45, page 40, contains a table titled for fatal and serious accidents and corresponding injuries in CIL and subsidiaries over 2021–2025. The official eParliament PDF search-indexed extraction exposes the table text and values. The PDF endpoint itself timed out when opened for page rendering in this review, so **the values below are verified against the official indexed table text, but not independently visually checked against the rendered page image**. Treat this as strong source evidence with a remaining page-render check before using it as a finalized thesis citation.

Source: [Standing Committee on Coal, Mines and Steel report, p. 40](https://eparlib.sansad.in/bitstream/123456789/3018994/1/18_Coal_Mines_and_Steel_18.pdf).

## 2025 CIL table values

| CIL company | Fatal accidents | Fatalities | Serious accidents | Serious injuries |
|---|---:|---:|---:|---:|
| ECL | 2 | 2 | 3 | 3 |
| BCCL | 4 | 9 | 0 | 0 |
| CCL | 8 | 9 | 4 | 6 |
| NCL | 4 | 4 | 5 | 5 |
| WCL | 1 | 3 | 9 | 9 |
| SECL | 6 | 6 | 5 | 6 |
| MCL | 2 | 2 | 2 | 2 |
| NEC | 0 | 0 | 0 | 0 |
| **CIL total, as printed** | **27** | **35** | **28** | **31** |
| **Sum of eight subsidiaries** | **27** | **35** | **28** | **31** |
| **Difference** | **0** | **0** | **0** | **0** |

The four component sums reconcile exactly to the CIL totals in this indexed table.

## Comparison with Ministry 2025 through-November values

Ministry of Coal Annual Report 2025–26, Tables 2–3, reports CIL through November as **25 fatal accidents, 32 fatalities, 26 serious accidents, and 29 serious injuries**. Re-summing the eight subsidiary rows in the local extracted table gives **25/32/26/29**, exactly matching the reported CIL aggregate. Thus the Ministry through-November table has no component-sum discrepancy.

| Measure | MoC through November | Committee report 2025 table | Change |
|---|---:|---:|---:|
| Fatal accidents | 25 | 27 | +2 |
| Fatalities | 32 | 35 | +3 |
| Serious accidents | 26 | 28 | +2 |
| Serious injuries | 29 | 31 | +2 |

The Committee table appears to provide a later 2025 company-year report than the Ministry’s through-November snapshot. Its subsidiary values reconcile to its CIL total. The indexed page text does not expose a provisional/final label or the precise reporting cutoff; therefore this review does **not** assert that the Committee figures are finalized. The national parliamentary answer dated 4 February 2026 reports 2025 national coal totals of 44 fatal accidents and 54 fatalities, explicitly provisional; this is a different aggregation level and must not be merged with CIL observations.

**Calculation correction:** The preceding project expansion report and first-pass targeted audit stated that the Ministry through-November subsidiary rows summed to 25/34/26/34. Direct recomputation from `moc_MoC_AR_2025-26_safety_ch8_1_p21_t1.csv` shows that statement was wrong: the correct sum is **25/32/26/29**. This correction applies to the audit claim only; no prior project dataset or report was edited.

## Conclusion and next action

For CIL 2025, retain two distinct source observations: the Ministry’s through-November snapshot and the Committee report’s 2025 table. The latter’s arithmetic is internally consistent and its counts exceed the November snapshot, but its finality and exact cutoff remain unverified. Do not replace either observation in the existing dataset during this audit.

Before incorporating the Committee values into a canonical 2025 series, render and inspect PDF page 40, read the surrounding note for reporting cutoff/status, and compare with the underlying Ministry/CIL annual reply cited by the Committee. Keep national (44/54 provisional) and CIL totals separate.

Related evidence: [MoC Annual Report 2025–26](https://coal.gov.in/sites/default/files/2026-02/chap14AnnualReport2026en.pdf); [Lok Sabha answer, 4 February 2026](https://eparlib.sansad.in/bitstream/123456789/3018691/1/lsd_18_VII_04-02-2026_original_corrected.pdf).

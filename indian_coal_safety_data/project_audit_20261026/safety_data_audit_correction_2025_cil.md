# Correction: 2025 CIL through-November component sums

**Date:** 2026-10-26  
**Applies to:** the arithmetic assertion in the existing historical expansion validation/discrepancy reports and the first-pass targeted audit. The original files remain untouched.

## Correct recomputation

The Ministry of Coal Annual Report 2025–26 through-November table contains these CIL subsidiary values, in measure order fatal accidents / fatalities / serious accidents / serious injuries:

- ECL 2/2/3/3
- BCCL 4/9/0/0
- CCL 6/6/4/6
- NCL 4/4/5/5
- WCL 1/3/9/9
- SECL 6/6/4/5
- MCL 2/2/1/1
- NEC 0/0/0/0

Summing each measure gives **25/32/26/29**, exactly equal to the Ministry's printed CIL aggregate. The earlier assertion that the subsidiary sums were 25/34/26/34 was an arithmetic error. No internal subsidiary/CIL discrepancy is supported by this table.

The local extracted source table is `indian_coal_safety_data/expanded_collection/extracted_tables/moc_MoC_AR_2025-26_safety_ch8_1_p21_t1.csv`; the corresponding local source PDF is `indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2025-26_safety_ch8_1.pdf`, printed table in the 2025-26 Ministry report. The public PDF is [here](https://coal.gov.in/sites/default/files/2026-02/chap14AnnualReport2026en.pdf).

## Relation to the later 2025 table

The official Standing Committee report's indexed page-40 table gives the 2025 CIL total as **27/35/28/31**, and its eight subsidiary rows sum to those values. This differs from the Ministry's through-November snapshot and is consistent with later reporting accumulation. The page PDF could not be rendered during this review; the provisional/final status and exact reporting cutoff remain to be checked from the visual page and the underlying reply. Keep the two source observations separate.

The national provisional 2025 values (44 fatal accidents, 54 fatalities) are another aggregation level and are not a CIL reconciliation target.

## Preservation

This correction does not modify the prior expansion dataset, validation report, discrepancy ledger, or source tables. Use this addendum together with [the targeted data audit](targeted_indian_data_audit.md) and [the Standing Committee table review](standing_committee_2025_cil_table_review.md) when interpreting the old 2025 arithmetic claim.

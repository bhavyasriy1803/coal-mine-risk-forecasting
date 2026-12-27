import csv
import hashlib
from pathlib import Path

ROOT=Path.cwd()
OUT=ROOT/'indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027'
MEASURES=['fatal_accidents','fatalities','serious_accidents','serious_injuries']
SUBS=['BCCL','CCL','ECL','MCL','NCL','NEC','SECL','WCL']
FA={
 'BCCL':{2019:6,2020:2,2021:2,2022:3}, 'CCL':{2019:2,2020:1,2021:1,2022:2},
 'ECL':{2019:7,2020:6,2021:6,2022:2}, 'MCL':{2019:5,2020:4,2021:1,2022:0},
 'NCL':{2019:2,2020:2,2021:3,2022:1}, 'NEC':{2019:0,2020:0,2021:0,2022:0},
 'SECL':{2019:6,2020:10,2021:5,2022:8}, 'WCL':{2019:2,2020:4,2021:5,2022:1},
 'CIL':{2019:30,2020:29,2021:23,2022:17}}
T2022={
 'BCCL':(3,4,2,5),'CCL':(2,2,3,3),'ECL':(2,2,9,9),'MCL':(0,0,4,4),
 'NCL':(1,1,7,7),'NEC':(0,0,0,0),'SECL':(8,8,25,26),'WCL':(1,2,10,12),'CIL':(17,19,60,66)}
paths={
 'candidate_panel':'indian_coal_safety_data/historical_expansion_20261026/B_cil_subsidiary_candidate_1999_2025.csv',
 'source_observation_ledger':'indian_coal_safety_data/historical_expansion_20261026/B_subsidiary_source_observations_1999_2025.csv',
 'upstream_panel_v1':'indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_reconciled_1999_2025.csv',
 'upstream_panel_v2':'indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_reconciled_1999_2025_v2.csv',
 'upstream_source_ledger_v2':'indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_source_observations_v2.csv',
 'extracted_table_csv':'indian_coal_safety_data/expanded_collection/extracted_tables/moc_MoC_AR_2022-23_safety_ch8_1_p17_t0.csv',
 'official_pdf_copy':'indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/sources/MoC_AR_2022-23_safety_ch8_1.pdf'}
def read_rows(path):
    with (ROOT/path).open(newline='',encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def keyed(path):
    return {(int(r['reporting_year']),r['entity_name']):r for r in read_rows(path)}
candidate=keyed(paths['candidate_panel'])
obs=keyed(paths['source_observation_ledger'])
v1=keyed('indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_reconciled_1999_2025.csv')
v2=keyed('indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_reconciled_1999_2025_v2.csv')
trace=[]
for entity in SUBS+['CIL']:
    r=obs[(2022,entity)] if entity=='CIL' else candidate[(2022,entity)]
    for i,field in enumerate(MEASURES):
        value=int(r[field]); source_year=2019+i; source_value=FA[entity][source_year]; actual=T2022[entity][i]
        upstream1=v1[(2022,entity)][field]; upstream2=v2[(2022,entity)][field]
        trace.append({'trace_id':f'2022_{entity}_{field}','candidate_reference_year':2022,'entity_name':entity,'entity_level':'CIL aggregate (check only)' if entity=='CIL' else 'subsidiary','candidate_measure_field':field,'candidate_value':value,'candidate_source_id':r.get('selected_source_id',r.get('source_id','')),'candidate_source_vintage':r.get('source_vintage',''),'candidate_source_locator':r.get('printed_page','')+'; '+r.get('table_number_or_heading',''),'upstream_panel_v1_value':upstream1,'upstream_panel_v2_value':upstream2,'candidate_source_verification_status':r.get('verification_status',r.get('reconciliation_status','')),'source_table':'MoC Annual Report 2022-23, Table 4 (company-wise, 2019–2022; 2022 upto November)','printed_page':195,'pdf_page_1_based':17,'source_table_measure':'fatal_accidents','source_table_year_column':source_year,'source_fatal_accident_value':source_value,'source_2022_same_measure_value':actual,'candidate_matches_mapped_fatal_accident_cell':str(value==source_value).lower(),'candidate_vs_2022_same_measure':'MATCH' if value==actual else 'CONFLICT','source_url':'https://coal.gov.in/sites/default/files/2023-03/chap14AnnualReport2023en.pdf','local_source_pdf':'sources/MoC_AR_2022-23_safety_ch8_1.pdf','rendered_source_page':'rendered/moc_2022_23_p17.png','notes':'CIL aggregate row is a check only, never a subsidiary training record.' if entity=='CIL' else 'Candidate field contains the fatal-accident count for the mapped year column, not the labelled 2022 measure.'})
assert len(trace)==36
assert all(r['candidate_matches_mapped_fatal_accident_cell']=='true' for r in trace)
assert all(r['upstream_panel_v1_value']==str(r['candidate_value'])==r['upstream_panel_v2_value'] for r in trace)
assert sum(r['candidate_vs_2022_same_measure']=='MATCH' for r in trace)==6
assert sum(r['candidate_vs_2022_same_measure']=='CONFLICT' for r in trace)==30
tracefile=OUT/'candidate_2022_lineage_trace.csv'
with tracefile.open('x',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(trace[0])); w.writeheader(); w.writerows(trace)
hashes={k:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for k,p in paths.items()}
subsums={m:sum(int(candidate[(2022,e)][m]) for e in SUBS) for m in MEASURES}
report=f'''# Addendum: lineage trace for inherited 2022 CIL subsidiary values

**Audit date:** 2026-10-27  
**Scope:** trace the 2022 values in the inherited panel through upstream source files and the Ministry table. This addendum does not modify or replace any dataset.

## Finding

The inherited 2022 row has a confirmed **year-column-to-measure-column misassignment**. For each of the eight subsidiaries, its four values under `fatal_accidents`, `fatalities`, `serious_accidents`, and `serious_injuries` exactly equal its **fatal-accident counts for 2019, 2020, 2021, and 2022**, respectively, in Ministry of Coal Annual Report 2022–23 Table 4. The same mapping holds for the separate CIL aggregate row in the source-observation ledger.

Example: the BCCL candidate row for 2022 contains **6, 2, 2, 3**. The table’s BCCL fatal-accident columns show **2019=6, 2020=2, 2021=2, 2022=3**. Those year values were assigned to the four different measure fields under reporting year 2022. The trace CSV establishes this exact pattern for all eight subsidiaries and CIL aggregate.

## Lineage findings

- The 2022 values are identical in the historical panel’s original and v2 files and in the expanded candidate panel. No later candidate-building step changed them.
- The source-observation ledger gives the rows IDs `PROJECT_EXTRACT_2022_*`, cites MoC Annual Report 2022–23 and locates them at `p17_t0`. Its verification note says the primary table had not been checked for those rows and page-level rechecking was still required. It contains no cell-level mapping or extraction script.
- The project builder `indian_coal_safety_data/historical_expansion_20261026/build_candidates.py` copies the reconciled panel and source ledger; it does not calculate or remap the 2022 values. The misassignment therefore predates that builder.
- The saved extracted table CSV is `indian_coal_safety_data/expanded_collection/extracted_tables/moc_MoC_AR_2022-23_safety_ch8_1_p17_t0.csv`. Its flattened cells contain multiple year columns. The rendered original PDF table on printed p.195/PDF p.17 confirms the years and row alignment. The extracted table is consistent with the source; the inherited panel's measure labels are not.
- No upstream transformation script that introduced the bad field mapping was found. The exact numerical pattern confirms the misassignment, but the responsible earlier code line or manual operation cannot be identified from surviving project artifacts.

## Published values and aggregate check

Table 4’s 2019–2022 fatal-accident aggregates are **{FA['CIL'][2019]}, {FA['CIL'][2020]}, {FA['CIL'][2021]}, {FA['CIL'][2022]}**. The inherited 2022 CIL aggregate fields repeat this sequence. The inherited 2022 subsidiary sums are **{', '.join(str(subsums[m]) for m in MEASURES)}**. The table’s actual 2022 subsidiary measures sum to and are published as CIL totals **17 fatal accidents, 19 fatalities, 60 serious accidents, and 66 serious injuries**. The 2022 column is explicitly “upto Nov.”, so these are partial-year values and must not be presented as full-year outcomes.

Of the 32 subsidiary candidate cells, **26 conflict** with the actual 2022 measure cells and **6 happen to match** (BCCL serious accidents, CCL fatal accidents, and NEC’s four explicit zeros). The separate CIL aggregate candidate conflicts with all four actual 2022 aggregate measures. The apparent six matches do not validate the corrupted row.

## Trace ledger and validation

`candidate_2022_lineage_trace.csv` has **36 rows**: 8 subsidiaries × 4 fields plus 4 separate CIL aggregate trace rows. All 36 candidate cells exactly match the corresponding 2019–2022 fatal-accident value in the source table. Keys are unique; upstream v1 and v2 values match the candidate values; numeric zeroes in NEC remain source-reported zeroes. The CSV records the true 2022 measure value separately from the mapped fatal-accident source cell.

Input SHA-256 checksums at audit time:

| Input | SHA-256 |
|---|---|
'''+''.join(f"| `{k}` (`{p}`) | `{hashes[k]}` |\n" for k,p in paths.items())+'''

## Handling

The inherited 2022 fields are confirmed invalid as 2022 outcomes. No candidate dataset, source ledger, previous report, code, model, or pipeline was changed. No corrected modeling panel was created. Any future derived dataset should use separately documented 2022 source values and retain their up-to-November coverage, while preserving the original corrupted rows in their original files.

## Output

- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/candidate_2022_lineage_trace.csv`
- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/candidate_2022_lineage_trace_report.md`
'''
with (OUT/'candidate_2022_lineage_trace_report.md').open('x',encoding='utf-8') as f: f.write(report)
print('trace rows',len(trace),'mapped source fatal-accident matches',sum(r['candidate_matches_mapped_fatal_accident_cell']=='true' for r in trace),'same-year measure matches',sum(r['candidate_vs_2022_same_measure']=='MATCH' for r in trace),'same-year conflicts',sum(r['candidate_vs_2022_same_measure']=='CONFLICT' for r in trace))
print('candidate 2022 subsidiary totals:',subsums)
print('created',tracefile,'and',OUT/'candidate_2022_lineage_trace_report.md')

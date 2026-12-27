import csv
import hashlib
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
ENTITIES = ['BCCL','CCL','ECL','MCL','NCL','NEC','SECL','WCL']
MEASURES = ['fatal_accidents','fatalities','serious_accidents','serious_injuries']

def table(rows):
    return {e: dict(zip(MEASURES, v)) for e,v in rows.items()}

v2020 = table({'BCCL':(2,2,9,9),'CCL':(1,1,7,7),'ECL':(6,7,18,22),'MCL':(4,4,4,4),'NCL':(2,2,14,15),'NEC':(0,0,0,0),'SECL':(10,10,15,16),'WCL':(4,4,6,7)})
v2021p = table({'BCCL':(2,3,6,7),'CCL':(1,1,2,2),'ECL':(6,7,10,11),'MCL':(1,1,2,2),'NCL':(3,3,9,9),'NEC':(0,0,0,0),'SECL':(5,5,20,20),'WCL':(5,5,6,7)})
v2022p = table({'BCCL':(3,4,2,5),'CCL':(2,2,3,3),'ECL':(2,2,9,9),'MCL':(0,0,4,4),'NCL':(1,1,7,7),'NEC':(0,0,0,0),'SECL':(8,8,25,26),'WCL':(1,2,10,12)})
v2021 = table({'BCCL':(2,3,6,7),'CCL':(1,1,3,4),'ECL':(7,8,10,11),'MCL':(1,1,2,2),'NCL':(3,3,9,9),'NEC':(0,0,0,0),'SECL':(7,7,21,21),'WCL':(6,6,6,7)})
v2022 = table({'BCCL':(4,5,2,3),'CCL':(2,2,3,3),'ECL':(2,2,9,9),'MCL':(0,0,4,4),'NCL':(1,1,8,8),'NEC':(0,0,0,0),'SECL':(8,8,25,26),'WCL':(1,2,10,12)})
v2023 = table({'BCCL':(5,6,4,4),'CCL':(4,4,0,0),'ECL':(4,4,3,6),'MCL':(6,8,1,4),'NCL':(2,2,12,16),'NEC':(0,0,0,0),'SECL':(3,3,11,12),'WCL':(2,2,3,3)})
sanket = {
 2020:table({'BCCL':(4,4,5,10),'CCL':(2,2,1,1),'ECL':(7,8,8,14),'MCL':(5,5,2,2),'NCL':(2,2,5,8),'SECL':(12,12,7,7),'WCL':(5,5,4,4)}),
 2021:table({'BCCL':(3,4,7,9),'CCL':(2,2,2,2),'ECL':(9,10,10,11),'MCL':(2,2,3,3),'NCL':(3,3,7,7),'SECL':(7,7,19,19),'WCL':(6,6,5,6)}),
 2022:table({'BCCL':(4,5,5,6),'CCL':(3,3,3,3),'ECL':(2,2,9,9),'MCL':(0,0,4,4),'NCL':(1,1,8,8),'SECL':(8,8,27,28),'WCL':(1,2,10,12)})
}

def source(sid, org, title, edition, url, local, original, table_name, printed, pdf, years, status, aggregates, rendered, notes=''):
    return dict(id=sid,org=org,title=title,edition=edition,url=url,local=local,original=original,table=table_name,printed=printed,pdf=pdf,years=years,status=status,aggregates=aggregates,rendered=rendered,notes=notes)

MOC='Ministry of Coal, Government of India'
SOURCES=[
source('MOC_AR_2021_22',MOC,'Annual Report 2021-22, Safety in Coal Mines','2021-22','https://coal.gov.in/sites/default/files/2023-01/annual-report-safety2021-22.pdf','sources/MoC_AR_2021-22_safety_ch8_1.pdf','indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2021-22_safety_ch8_1.pdf','Tables 2-4, company-wise Table 4: 2019-21* (Nov)','176-177','6-7',{2020:v2020,2021:v2021p},{2020:'Full calendar-year values as shown; subject to DGMS reconciliation',2021:'Explicitly partial through November 2021'},{2020:(29,30,73,80),2021:(23,25,55,58)},'rendered/moc_2021_22_p6.png; rendered/moc_2021_22_p7.png','Table 2/3 on printed p.176/PDF p.6 and company Table 4 on printed p.177/PDF p.7; 2021* is marked through November.'),
source('MOC_AR_2022_23',MOC,'Annual Report 2022-23, Chapter 14: Safety in Coal Mines','2022-23','https://coal.gov.in/sites/default/files/2023-03/chap14AnnualReport2023en.pdf','sources/MoC_AR_2022-23_safety_ch8_1.pdf','indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2022-23_safety_ch8_1.pdf','Table 2 aggregate and Table 4: Company-wise Accident Statistics during 2019 to 2022 (upto Nov.)','194-195','16-17',{2020:v2020,2021:v2021p,2022:v2022p},{2020:'Calendar-year value; subject to DGMS reconciliation',2021:'Repeats the previous explicitly partial values; Table 4 does not mark 2021 partial; ambiguity retained',2022:'Partial through November 2022'},{2020:(29,30,73,80),2021:(23,25,55,58),2022:(17,19,60,66)},'rendered/moc_2022_23_p16.png; rendered/moc_2022_23_p17.png','Table 2 on printed p.194/PDF p.16 reports 2021 aggregate 29/30/73/80 and 2022 aggregate 17/19/60/66; Table 4 on p.195/PDF p.17 gives 2021 23/25/55/58.'),
source('MOC_AR_2023_24',MOC,'Annual Report 2023-24, Chapter 14: Safety in Coal Mines','2023-24','https://coal.gov.in/sites/default/files/2024-07/chap14AnnualReport2024en2.pdf','sources/MoC_AR_2023-24_safety_ch8_1.pdf','indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2023-24_safety_ch8_1.pdf','Table 4: Company-wise Accident Statistics during 2021 to 2024 (upto March); 2023 cross-checked to Table 3','196 (T4); 195 (T3)','18 (T4); 17 (T3)',{2021:v2021,2022:v2022,2023:v2023},{2021:'Calendar-year; subject to DGMS reconciliation',2022:'Calendar-year; subject to DGMS reconciliation',2023:'Calendar-year; subject to DGMS reconciliation'},{2021:(27,29,57,61),2022:(18,20,61,65),2023:(26,29,34,45)},'rendered/moc_2023_24-18.png; rendered/moc_2023_24-17.png','Table 4 marks only 2024 as through March; 2023 Table 3 independently repeats the 2023 values.'),
source('MOC_AR_2024_25',MOC,'Annual Report 2024-25, Chapter 14: Safety in Coal Mines','2024-25','https://coal.gov.in/sites/default/files/2025-02/chap14AnnualReport2025en2.pdf','sources/MoC_AR_2024-25_safety_ch8_1.pdf','indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2024-25_safety_ch8_1.pdf','Table 4: Company-wise Accident Statistics during 2021 to 2024 (upto November)','187','19',{2021:v2021,2022:v2022,2023:v2023},{2021:'Calendar-year; subject to DGMS reconciliation',2022:'Calendar-year; subject to DGMS reconciliation',2023:'Calendar-year; subject to DGMS reconciliation'},{2021:(27,29,57,61),2022:(18,20,61,65),2023:(26,29,34,45)},'rendered/moc_2024_25_p19.png','2024 is through November; earlier 2021-23 columns are repeated calendar-year values.'),
source('MOC_AR_2025_26',MOC,'Annual Report 2025-26, Chapter 14: Safety in Coal Mines','2025-26','https://coal.gov.in/sites/default/files/2026-02/chap14AnnualReport2026en.pdf','sources/MoC_AR_2025-26_safety_ch8_1.pdf','indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2025-26_safety_ch8_1.pdf','Table 4: Company-wise Accident Statistics from 2022 to 2025 (upto November)','187-188','21-22',{2022:v2022,2023:v2023},{2022:'Calendar-year; subject to DGMS reconciliation',2023:'Calendar-year; subject to DGMS reconciliation'},{2022:(18,20,61,65),2023:(26,29,34,45)},'rendered/moc_2025_26_p21.png; rendered/moc_2025_26_p22.png','Table 4 spans two PDF pages; source values for 2022-23 retained as another publication vintage.'),
source('DGMS_SANKET_2024','Directorate General of Mines Safety, Government of India','SANKET: Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016-2022','2024 publication; statements 2020-22','https://dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf','sources/DGMS_SANKET_2024.pdf','indian_coal_safety_data/DGMS_SANKET_2024.pdf','Statements 7.2 (2020), 8.2 (2021), 9.2 (2022)','189, 226, 263','203, 240, 277',sanket,{y:'Calendar-year; table page states no provisional/final status' for y in sanket},{2020:(37,38,32,46),2021:(32,34,53,57),2022:(19,21,66,70)},'rendered/dgms_sanket_p203.png; rendered/dgms_sanket_p240.png; rendered/dgms_sanket_p277.png','NEC is not listed in company rows. CIL aggregate is kept only as a separate arithmetic check.')]

with (ROOT/'indian_coal_safety_data/historical_expansion_20261026/B_cil_subsidiary_candidate_1999_2025.csv').open(newline='',encoding='utf-8-sig') as f:
    candidates={(int(r['reporting_year']),r['entity_name']):r for r in csv.DictReader(f) if r['entity_name'] in ENTITIES and 2020<=int(r['reporting_year'])<=2023}
with (ROOT/'indian_coal_safety_data/historical_expansion_20261026/B_subsidiary_source_observations_1999_2025.csv').open(newline='',encoding='utf-8-sig') as f:
    observations={(int(r['reporting_year']),r['entity_name']):r for r in csv.DictReader(f) if r['entity_name'] in ENTITIES and 2020<=int(r['reporting_year'])<=2023}
assert len(candidates)==len(observations)==32

comparison=[]
aggregates=[]
for s in SOURCES:
    for year, data in s['years'].items():
        for entity in ENTITIES:
            for measure in MEASURES:
                cand=candidates[(year,entity)]
                obs=observations[(year,entity)]
                if entity not in data:
                    val=''; raw=''; result='NOT_LISTED_IN_SOURCE'; val_status='NOT_LISTED'; note='Entity has no source row; omission is not zero.'
                else:
                    val=data[entity][measure]; raw=str(val)
                    result='MATCH' if int(cand[measure])==val else 'CONFLICT'
                    val_status='NUMERIC'; note='Compared to value visually read from the rendered source table.'
                comparison.append({'source_id':s['id'],'reporting_year':year,'subsidiary':entity,'measure':measure,'candidate_value':cand[measure],'candidate_source_id':cand['selected_source_id'],'candidate_source_vintage':obs['source_vintage'],'candidate_source_verification_status':obs['verification_status'],'candidate_source_url':obs['source_url'],'source_value_raw':raw,'source_value':val,'source_value_status':val_status,'comparison_result':result,'source_organization':s['org'],'source_document':s['title'],'publication_edition':s['edition'],'reporting_period':f'calendar year {year}','reporting_status_note':s['status'][year],'table_number_or_heading':s['table'],'printed_page':s['printed'],'pdf_page_1_based':s['pdf'],'source_url':s['url'],'local_source_file':s['local'],'rendered_check_file':s['rendered'],'comparison_notes':note+(' Candidate is inherited; this conflict does not adjudicate the authoritative value.' if result=='CONFLICT' else '')})
        listed=data
        for measure in MEASURES:
            subsum=sum(listed[e][measure] for e in listed)
            total=s['aggregates'][year][MEASURES.index(measure)]
            complete=len(listed)==8
            aggregates.append({'source_id':s['id'],'reporting_year':year,'measure':measure,'listed_subsidiary_count':len(listed),'expected_subsidiary_count':8,'coverage_complete':str(complete).lower(),'listed_subsidiary_sum':subsum,'published_cil_aggregate':total,'difference_sum_minus_aggregate':subsum-total,'reconciliation_status':'RECONCILES_ARITHMETICALLY' if subsum==total else 'DOES_NOT_RECONCILE','source_document':s['title'],'table_number_or_heading':s['table'],'printed_page':s['printed'],'pdf_page_1_based':s['pdf'],'source_url':s['url'],'local_source_file':s['local'],'rendered_check_file':s['rendered'],'notes':'NEC is not listed in SANKET; the printed CIL total matches listed rows but coverage is incomplete.' if not complete else 'Arithmetic check only; agreement does not establish source correctness.'})

# Separate aggregate-only Table 2 of the 2022-23 report, whose 2021 aggregate conflicts with its Table 4.
s=next(x for x in SOURCES if x['id']=='MOC_AR_2022_23')
for year,total in [(2021,(29,30,73,80)),(2022,(17,19,60,66))]:
    for measure,val in zip(MEASURES,total):
        aggregates.append({'source_id':'MOC_AR_2022_23_TABLE2_AGGREGATE','reporting_year':year,'measure':measure,'listed_subsidiary_count':'','expected_subsidiary_count':8,'coverage_complete':'not_applicable','listed_subsidiary_sum':'','published_cil_aggregate':val,'difference_sum_minus_aggregate':'','reconciliation_status':'AGGREGATE_ONLY_NO_COMPANYWISE_SUM','source_document':s['title'],'table_number_or_heading':'Table 2: Overall Accident Statistics in 2022 (upto Nov) vis-a-vis 2021 in CIL','printed_page':'194','pdf_page_1_based':'16','source_url':s['url'],'local_source_file':s['local'],'rendered_check_file':'rendered/moc_2022_23_p16.png','notes':'Aggregate-only figure; for 2021 Table 2 differs from Table 4. No subsidiary sum assigned to this aggregate table.'})

manifest=[]
for s in SOURCES:
    p=OUT/s['local']; blob=p.read_bytes()
    manifest.append({'source_id':s['id'],'issuing_authority':s['org'],'exact_title':s['title'],'publication_edition':s['edition'],'accident_years_used':';'.join(map(str,sorted(s['years']))),'source_url':s['url'],'local_source_path':s['local'],'original_project_source_path':s['original'],'tables_and_page_locators':s['table']+'; printed '+s['printed']+'; PDF '+s['pdf'],'rendered_page_paths':s['rendered'],'file_bytes':len(blob),'sha256':hashlib.sha256(blob).hexdigest(),'copy_check':'Byte-identical copy from an existing project-local official PDF; no PDF downloaded for this audit.'})
# Context-only sampled pages from the 2020-21 Ministry report; not used as value evidence.
context=OUT/'sources/MoC_AR_2020-21_safety_ch8_1.pdf'
context_blob=context.read_bytes()
manifest.append({'source_id':'MOC_AR_2020_21_CONTEXT_ONLY','issuing_authority':MOC,'exact_title':'Annual Report 2020-21, Safety in Coal Mines','publication_edition':'2020-21','accident_years_used':'2020 context only','source_url':'https://www.coal.gov.in/sites/default/files/2021-03/chap13AnnualReport2021en.pdf','local_source_path':'sources/MoC_AR_2020-21_safety_ch8_1.pdf','original_project_source_path':'indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2020-21_safety_ch8_1.pdf','tables_and_page_locators':'Sampled narrative pages printed 137-142; no values transcribed','rendered_page_paths':'rendered/moc_2020_21-03.png; rendered/moc_2020_21-04.png; rendered/moc_2020_21-05.png; rendered/moc_2020_21-06.png; rendered/moc_2020_21-07.png; rendered/moc_2020_21-08.png','file_bytes':len(context_blob),'sha256':hashlib.sha256(context_blob).hexdigest(),'copy_check':'Context-only copy from existing project-local PDF; sampled pages are narrative and were not used to populate comparisons.'})

def write_csv(name, rows):
    path=OUT/name
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
write_csv('subsidiary_2020_2023_source_comparison.csv',comparison)
write_csv('cil_aggregate_reconciliation.csv',aggregates)
write_csv('source_manifest.csv',manifest)

status=Counter(r['comparison_result'] for r in comparison)
by_source=defaultdict(Counter); by_year=defaultdict(Counter); by_measure=defaultdict(Counter)
for r in comparison:
    by_source[r['source_id']][r['comparison_result']]+=1
    by_year[r['reporting_year']][r['comparison_result']]+=1
    by_measure[r['measure']][r['comparison_result']]+=1
source_rows='\n'.join(f"| {k} | {sum(v.values())} | {v['MATCH']} | {v['CONFLICT']} | {v['NOT_LISTED_IN_SOURCE']} |" for k,v in by_source.items())
year_rows='\n'.join(f"| {k} | {sum(v.values())} | {v['MATCH']} | {v['CONFLICT']} | {v['NOT_LISTED_IN_SOURCE']} |" for k,v in sorted(by_year.items()))
measure_rows='\n'.join(f"| {k} | {sum(v.values())} | {v['MATCH']} | {v['CONFLICT']} | {v['NOT_LISTED_IN_SOURCE']} |" for k,v in by_measure.items())
groups=defaultdict(list)
for r in comparison:
    if r['comparison_result']=='CONFLICT': groups[(r['source_id'],r['reporting_year'])].append(r)
conflict_rows='\n'.join(f"| {s} | {y} | {len(v)} / 32 | {', '.join(sorted({r['subsidiary'] for r in v}))} |" for (s,y),v in groups.items())
recon=Counter(r['reconciliation_status'] for r in aggregates)

report=f'''# CIL subsidiary source verification: 2020–2023

**Audit date:** 2026-10-27  
**Scope:** eight CIL subsidiaries × 2020–2023 × four distinct measures, compared against relevant Ministry of Coal and DGMS source editions.

## Executive summary

The source comparison ledger contains **{len(comparison)} source-edition cells**: **{status['MATCH']} match** the inherited candidate, **{status['CONFLICT']} conflict**, and **{status['NOT_LISTED_IN_SOURCE']} are not listed** (NEC in DGMS SANKET; omission is not zero). The comparison cells represent repeated publication values, not independent accident observations.

2020 candidate values match the Ministry tables. The 2021 candidate values match earlier values explicitly labelled through November, but later Ministry full-year tables and DGMS SANKET publish different figures. Inherited 2022 values conflict with 26 of the 32 cells in the cited Ministry 2022–23 Table 4; six cells happen to match, including all four explicit NEC zeros. The candidate's 2022 subsidiary sums still differ from all four CIL aggregates. The 2023 candidate matches the Ministry 2023–24 company table. DGMS SANKET disagrees with Ministry data for 2020–2022. No conflicting source value was silently selected or changed.

## Existing inputs and method

Read-only inputs inspected: `indian_coal_safety_data/historical_expansion_20261026/B_cil_subsidiary_candidate_1999_2025.csv` (216 rows, 12 columns) and `B_subsidiary_source_observations_1999_2025.csv` (252 rows, 25 columns), plus prior verification reports. The candidate panel contains 32 scoped subsidiary-year rows. The builder was inspected but not executed. Candidate values and their source IDs are retained exactly as inherited.

The source pages were rendered and visually inspected. Table titles, year headings, subsidiary rows, CIL totals and relevant notes were checked. Rendered images are in `rendered/`; copies of source PDFs are in `sources/`. The copies are byte-identical to existing local PDF copies; no download or pipeline/model run occurred.

## Source editions inspected

| Edition | Table and locator | Reporting coverage/status |
|---|---|---|
| Ministry of Coal Annual Report 2021–22, *Safety in Coal Mines* | Table 4; printed p.177, PDF p.7 | 2020 full calendar year; 2021 through November. Calendar-year statistics, subject to DGMS reconciliation. |
| Ministry of Coal Annual Report 2022–23, Chapter 14 | Table 4; printed p.195, PDF p.17; Table 2 aggregate cross-check printed p.194/PDF p.16 | 2020; 2021 values repeat the prior partial values but Table 4 does not mark 2021 partial; 2022 through November. Table 2 separately reports 2021 aggregate values that conflict with Table 4. |
| Ministry of Coal Annual Report 2023–24, Chapter 14 | Table 4; printed p.196, PDF p.18; 2023 cross-check Table 3, printed p.195/PDF p.17 | 2021–23 calendar year; 2024 through March. Statistics subject to DGMS reconciliation. |
| Ministry of Coal Annual Report 2024–25, Chapter 14 | Table 4; printed p.187, PDF p.19 | 2021–23 repeated calendar-year columns; 2024 through November. Subject to DGMS reconciliation. |
| Ministry of Coal Annual Report 2025–26, Chapter 14 | Table 4; printed pp.187–188, PDF pp.21–22 | 2022–23 repeated calendar-year columns; 2025 through November. Subject to DGMS reconciliation. |
| DGMS, *SANKET: Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016–2022* | Statements 7.2, 8.2, 9.2; printed pp.189, 226, 263; PDF pp.203, 240, 277 | 2020–22 calendar-year statement tables; no provisional/final status on these pages; NEC not listed. |

Exact official URLs, source copy paths, checksums, byte sizes and visual-image paths are in `source_manifest.csv`. The Ministry Annual Report 2020–21 safety chapter was sampled for context (printed pp.137–142); those sampled pages contain narrative safety material and were not used as numeric evidence. Report publication dates are not printed on the inspected table pages; editions are identified by the report title/year.

## Comparison counts

### By publication edition

| Source edition | Cells | Match | Conflict | Not listed |
|---|---:|---:|---:|---:|
{source_rows}

### By year

| Year | Cells | Match | Conflict | Not listed |
|---:|---:|---:|---:|---:|
{year_rows}

### By measure

| Measure | Cells | Match | Conflict | Not listed |
|---|---:|---:|---:|---:|
{measure_rows}

### Conflict grouping

| Source edition | Year | Conflicting cells | Subsidiaries affected |
|---|---:|---:|---|
{conflict_rows}

## Findings and unresolved discrepancies

### 2020

MoC 2021–22 Table 4 reports 29/30/73/80 for the CIL aggregate (fatal accidents/fatalities/serious accidents/serious injuries); the 8 subsidiaries sum to those values and match the inherited candidate in 32/32 cells. MoC 2022–23 repeats these values. DGMS SANKET Statement 7.2 reports a separate CIL total of 37/38/32/46. Its seven listed subsidiaries sum to that printed total; NEC is unlisted. The DGMS–MoC discrepancy is unresolved.

### 2021

MoC 2021–22 Table 4 labels 2021*(Nov) and gives 23/25/55/58; inherited values match all 32 cells. MoC 2022–23 Table 4 repeats the same values, while its Table 2 reports 29/30/73/80 for 2021. This is an internal source-edition conflict; Table 4's caption does not identify 2021 as partial, though the figures match the prior partial table. Later MoC reports (2023–24, 2024–25 and 2025–26) publish 27/29/57/61 for full calendar 2021. DGMS SANKET Statement 8.2 gives 32/34/53/57. The source pages do not explain differences. The inherited candidate should not be treated as a full-year 2021 outcome.

### 2022

The inherited panel cites MoC Annual Report 2022–23. **Twenty-six of 32 candidate cells conflict** with rendered Table 4; six happen to match (BCCL serious accidents, CCL fatal accidents, and the four NEC cells). The actual 2022-up-to-November table lists all eight subsidiaries and sums to 17/19/60/66. The inherited panel sums to 30/29/23/17, so all four candidate totals disagree with the published CIL aggregate. The mismatch is confirmed; its cause (source selection, extraction/transcription, or another assembly issue) is not established from the audited evidence. Later MoC editions report full-year 2022 as 18/20/61/65; DGMS SANKET reports 19/21/66/70. The later-source differences remain unresolved.

### 2023

The candidate matches all 32 cells in MoC Annual Report 2023–24 Table 4. Table 3 separately repeats the year-specific values. The eight subsidiaries sum to the CIL total 26/29/34/45. The 2024–25 and 2025–26 reports repeat these same company values; those repetitions are source-vintage checks, not new observations.

## Aggregate reconciliation

`cil_aggregate_reconciliation.csv` contains **{len(aggregates)} rows**: {recon['RECONCILES_ARITHMETICALLY']} source table sums match the published CIL aggregate arithmetically; {recon['DOES_NOT_RECONCILE']} do not; {recon['AGGREGATE_ONLY_NO_COMPANYWISE_SUM']} are aggregate-only values with no subsidiary sum in that table. The file explicitly retains the 2022–23 Table 2 versus Table 4 2021 aggregate conflict. Ministry tables list all eight subsidiaries. SANKET omits NEC; its displayed aggregate equals the sum of seven listed rows, but that does not demonstrate complete entity coverage. CIL aggregate rows are never treated as subsidiaries.

## Status interpretation and limitations

- `MATCH` means only that the candidate equals one printed source value; it is not adjudication or proof of finality.
- `CONFLICT` preserves both values. No averaging or source precedence is applied.
- `NOT_LISTED_IN_SOURCE` is not numeric zero.
- Ministry notes say calendar-year statistics are subject to DGMS reconciliation. SANKET table pages do not label values provisional/final.
- The 2021 reporting cutoff and internal aggregate conflict, DGMS/MoC differences, and the confirmed 2022 candidate mismatch block an unqualified analysis-ready claim.

## Recommended next action

Keep the original candidate and ledgers unchanged. Before modeling, trace the inherited 2022 cells back to their prior extraction/source assembly, and adopt a versioned source policy that retains MoC and DGMS values as parallel observations where unreconciled. Treat 2021 partial and full-year vintages as separate versions; do not combine CIL aggregate totals with subsidiary rows. A derived modeling panel should be prepared only after those data-governance decisions are documented.

## Deliverables

- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/subsidiary_2020_2023_source_comparison.csv`
- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/cil_aggregate_reconciliation.csv`
- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/source_manifest.csv`
- Source PDFs: `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/sources/`
- Rendered table pages: `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/rendered/`
- This report: `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/subsidiary_2020_2023_source_verification_report.md`
'''
with (OUT/'subsidiary_2020_2023_source_verification_report.md').open('w',encoding='utf-8') as f:
    f.write(report)
print('comparison cells:',len(comparison),dict(status))
print('aggregate rows:',len(aggregates),dict(recon))

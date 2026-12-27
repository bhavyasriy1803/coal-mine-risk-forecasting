#!/usr/bin/env python3
"""
Parse structured safety data from extracted MoC tables.
Focus on subsidiary-level accident tables that appear consistently across years.
"""
import csv, os, re, json
from pathlib import Path

BASE = Path(__file__).parent
EXTRACTED = BASE / "extracted_tables"
output_records = []

def add_record(year, entity, fatal_acc, fatalities, serious_acc, serious_inj,
               source_doc, source_page, notes="", 
               fatality_rate_mt="", fatality_rate_ms="",
               serious_rate_mt="", serious_rate_ms="",
               coal_production="", workforce="", mine_category="Mixed"):
    output_records.append({
        "year": year,
        "aggregation_level": "Subsidiary" if entity in ["BCCL","CCL","ECL","MCL","NCL","NEC","SECL","WCL"] else 
                            "Company" if entity in ["CIL","SCCL","NLC","NLCIL"] else "National",
        "entity_name": entity,
        "fatal_accidents": fatal_acc,
        "fatalities": fatalities,
        "serious_accidents": serious_acc,
        "serious_injuries": serious_inj,
        "coal_production_mt": coal_production,
        "fatality_rate_per_mt": fatality_rate_mt,
        "fatality_rate_per_3lac_ms": fatality_rate_ms,
        "serious_injury_rate_per_mt": serious_rate_mt,
        "serious_injury_rate_per_3lac_ms": serious_rate_ms,
        "mine_category": mine_category,
        "workforce": workforce,
        "source_document": source_doc,
        "source_page": source_page,
        "reporting_period": f"CY {year}",
        "data_status": "extracted_from_pdf",
        "notes": notes
    })

def clean_val(v):
    """Clean a value: strip, handle None/empty, convert to number if possible."""
    if v is None: return ""
    v = str(v).strip().replace('\n',' ').replace('\r','')
    if v in ('', '-', 'None', 'Nil'): return ""
    return v

def try_float(v):
    v = clean_val(v)
    if not v: return ""
    try: return float(v.replace(',',''))
    except: return ""

def try_int(v):
    v = clean_val(v)
    if not v: return ""
    try: return int(float(v.replace(',','')))
    except: return ""

# ---- Parse 2010-11 report: subsidiary data for 2007-2010 ----
def parse_2010_11():
    """MoC AR 2010-11 ch8 p5_t1: subsidiary accident data for 2007-2010"""
    fp = EXTRACTED / "moc_MoC_AR_2010-11_safety_ch8_1_p5_t1.csv"
    if not fp.exists(): return
    with open(fp) as f:
        rows = list(csv.reader(f))
    # Header row has reversed year digits (7002=2007, 8002=2008, etc.)
    years_map = {"7002": 2007, "8002": 2008, "9002": 2009, "0102": 2010}
    # Columns: Company, FA2007, FA2008, FA2009, FA2010, Fat2007..., SA2007..., SI2007...
    for row in rows[2:]:  # skip header rows
        if len(row) < 16: continue
        entity = clean_val(row[0])
        if not entity or entity.lower() in ('total',''): continue
        for yi, yr_key in enumerate(["7002","8002","9002","0102"]):
            yr = years_map[yr_key]
            fa = try_int(row[1+yi])
            fat = try_int(row[5+yi])
            sa = try_int(row[9+yi])
            si = try_int(row[13+yi])
            add_record(yr, entity, fa, fat, sa, si,
                      "MoC AR 2010-11 Ch8", "p5_t1",
                      "From 4-year comparison table")
    print(f"  2010-11 report: parsed subsidiary data for 2007-2010")

# ---- Parse 2011-12 report: subsidiary data for 2008-2011 ----
def parse_2011_12():
    fp = EXTRACTED / "moc_MoC_AR_2011-12_safety_ch8_1_p5_t0.csv"
    if not fp.exists(): return
    with open(fp) as f:
        rows = list(csv.reader(f))
    years_map = {"8002": 2008, "9002": 2009, "0102": 2010, "1102": 2011}
    for row in rows[2:]:
        if len(row) < 16: continue
        entity = clean_val(row[0])
        if not entity or entity.lower() in ('total',''): continue
        for yi, yr_key in enumerate(["8002","9002","0102","1102"]):
            yr = years_map[yr_key]
            fa = try_int(row[1+yi])
            fat = try_int(row[5+yi])
            sa = try_int(row[9+yi])
            si = try_int(row[13+yi])
            add_record(yr, entity, fa, fat, sa, si,
                      "MoC AR 2011-12 Ch8", "p5_t0",
                      "From 4-year comparison table")
    print(f"  2011-12 report: parsed subsidiary data for 2008-2011")

# ---- Parse single-year subsidiary tables (2012-13 onwards) ----
def parse_single_year_table(filepath, report_year, year_data, page_ref):
    """Parse a table with columns: Company, Fatal Acc, Fatalities, Serious Acc, Serious Inj, [rates]"""
    if not filepath.exists(): return False
    with open(filepath) as f:
        rows = list(csv.reader(f))
    if len(rows) < 3: return False
    
    parsed = 0
    for row in rows[1:]:
        if len(row) < 5: continue
        entity = clean_val(row[0])
        if not entity: continue
        # Skip header-like rows
        if any(kw in entity.lower() for kw in ['company','particulars','parameter','time period','year']): continue
        if entity.lower() in ('total','grand total',''): continue
        
        fa = try_int(row[1])
        fat = try_int(row[2])
        sa = try_int(row[3])
        si = try_int(row[4])
        
        fr_mt = try_float(row[5]) if len(row) > 5 else ""
        fr_ms = try_float(row[6]) if len(row) > 6 else ""
        sr_mt = try_float(row[7]) if len(row) > 7 else ""
        sr_ms = try_float(row[8]) if len(row) > 8 else ""
        
        if fa != "" or fat != "" or sa != "" or si != "":
            add_record(year_data, entity, fa, fat, sa, si,
                      f"MoC AR {report_year} Ch8", page_ref,
                      fatality_rate_mt=fr_mt, fatality_rate_ms=fr_ms,
                      serious_rate_mt=sr_mt, serious_rate_ms=sr_ms)
            parsed += 1
    
    if parsed > 0:
        print(f"  {report_year}: {parsed} records from {filepath.name}")
    return parsed > 0

# ---- Find and parse all single-year subsidiary tables ----
def parse_all_single_year():
    """Find tables with Company/Fatal Accidents/Fatalities/Serious columns"""
    # Map report year to data year
    report_to_data = {
        "2013-14": 2013, "2014-15": 2014, "2015-16": 2015,
        "2016-17": 2016, "2017-18": 2017, "2018-19": 2018,
        "2019-20": 2019, "2020-21": 2020, "2021-22": 2021,
        "2022-23": 2022, "2023-24": 2023, "2024-25": 2024,
        "2025-26": 2025,
    }
    
    for report_yr, data_yr in report_to_data.items():
        # Find files matching this report year
        pattern = f"moc_MoC_AR_{report_yr}_safety_ch8_*"
        candidates = sorted(EXTRACTED.glob(pattern))
        
        for fp in candidates:
            with open(fp) as f:
                content = f.read()
            # Check if it looks like a subsidiary accident table
            if re.search(r'(BCCL|CCL|ECL|MCL|SECL|WCL|SCCL)', content):
                if re.search(r'Fatal.*Acc|Fatalit', content, re.IGNORECASE):
                    # Check if it's a single-year or multi-year table
                    if not re.search(r'200[0-9]|201[0-9]', content):
                        # Likely single-year - try parsing
                        parse_single_year_table(fp, report_yr, data_yr, fp.stem.split('_')[-2] + '_' + fp.stem.split('_')[-1])

# ---- Parse multi-year comparison tables (2017-18 format) ----
def parse_multi_year_wide(filepath, report_year, years_list, page_ref):
    """Parse wide-format table: Company, FA_yr1, FA_yr2, ..., Fat_yr1, Fat_yr2, ..."""
    if not filepath.exists(): return
    with open(filepath) as f:
        rows = list(csv.reader(f))
    if len(rows) < 3: return
    
    n_years = len(years_list)
    for row in rows[2:]:
        entity = clean_val(row[0])
        if not entity or entity.lower() in ('total',''): continue
        if any(kw in entity.lower() for kw in ['company','parameter']): continue
        
        if len(row) >= 1 + 4*n_years:
            for yi, yr in enumerate(years_list):
                fa = try_int(row[1+yi])
                fat = try_int(row[1+n_years+yi])
                sa = try_int(row[1+2*n_years+yi])
                si = try_int(row[1+3*n_years+yi])
                add_record(yr, entity, fa, fat, sa, si,
                          f"MoC AR {report_year} Ch8", page_ref,
                          "From multi-year comparison table")

# Parse the fatality rate tables too
def parse_rate_table(filepath, report_year, years_list, page_ref):
    """Parse rate tables: Company, FR_MT_yr1..., FR_MS_yr1..., SR_MT_yr1..., SR_MS_yr1..."""
    if not filepath.exists(): return
    with open(filepath) as f:
        rows = list(csv.reader(f))
    if len(rows) < 3: return
    
    n = len(years_list)
    for row in rows[2:]:
        entity = clean_val(row[0])
        if not entity or entity.lower() in ('total',''): continue
        if any(kw in entity.lower() for kw in ['company','parameter']): continue
        entity = entity.lstrip('@ *#')
        
        if len(row) >= 1 + 4*n:
            for yi, yr in enumerate(years_list):
                fr_mt = try_float(row[1+yi])
                fr_ms = try_float(row[1+n+yi])
                sr_mt = try_float(row[1+2*n+yi])
                sr_ms = try_float(row[1+3*n+yi])
                # Find existing record and update rates
                for rec in output_records:
                    if rec['year'] == yr and rec['entity_name'] == entity:
                        rec['fatality_rate_per_mt'] = fr_mt
                        rec['fatality_rate_per_3lac_ms'] = fr_ms
                        rec['serious_injury_rate_per_mt'] = sr_mt
                        rec['serious_injury_rate_per_3lac_ms'] = sr_ms
                        break

# ---- Parse NLCIL data from MoC Safety Stats page ----
def add_nlcil():
    years =        [2017, 2018, 2019, 2020, 2021, 2022]
    fa =           [1,    1,    2,    0,    0,    0]
    fat =          [1,    1,    2,    0,    0,    0]
    sa =           [0,    0,    0,    0,    1,    1]
    si =           [0,    0,    0,    0,    1,    1]
    for i, yr in enumerate(years):
        add_record(yr, "NLCIL", fa[i], fat[i], sa[i], si[i],
                  "MoC Safety Statistics webpage", "HTML table",
                  mine_category="Lignite/OC",
                  notes="NLCIL (NLC India Ltd) lignite mines")
    print(f"  NLCIL: 6 records from MoC website")

# ---- Parse DGMS SANKET national data ----
def add_sanket_national():
    fp = EXTRACTED / "sanket_deep_p19_t0.csv"
    if not fp.exists():
        fp = Path(__file__).parent.parent / "sanket_table_p19_t0.csv"
    if not fp.exists(): return
    
    with open(fp) as f:
        rows = list(csv.reader(f))
    for row in rows[1:]:
        if len(row) < 3: continue
        yr = try_int(row[0])
        fa = try_int(row[1])
        fat = try_int(row[2])
        if yr and yr >= 2000:
            add_record(yr, "All Mines India (Coal+Non-Coal)", fa, fat, "", "",
                      "DGMS SANKET 2024", f"p19",
                      notes="ALL mines incl non-coal; from SANKET fatal accidents table")
    
    # Serious accidents from p20
    fp2 = EXTRACTED / "sanket_deep_p20_t0.csv"
    if not fp2.exists():
        fp2 = Path(__file__).parent.parent / "sanket_table_p20_t0.csv"
    if fp2.exists():
        with open(fp2) as f:
            rows2 = list(csv.reader(f))
        for row in rows2[1:]:
            if len(row) < 3: continue
            yr = try_int(row[0])
            sa = try_int(row[1])
            si = try_int(row[2])
            if yr and yr >= 2000:
                # Update existing record
                for rec in output_records:
                    if rec['year'] == yr and 'All Mines' in rec['entity_name']:
                        rec['serious_accidents'] = sa
                        rec['serious_injuries'] = si
                        break
    print(f"  SANKET national: added national-level data")

# ---- Parse DGMS SANKET cause-by-year table ----
def parse_sanket_causes():
    fp = EXTRACTED / "sanket_deep_p30_t0.csv"
    if not fp.exists():
        fp = Path(__file__).parent.parent / "sanket_table_p30_t0.csv"
    if not fp.exists(): return
    
    cause_data = []
    with open(fp) as f:
        rows = list(csv.reader(f))
    if len(rows) < 3: return
    
    # Header: Sl No, Cause, 2013, 2014, ..., 2022
    header = rows[0]
    years = []
    for h in header[2:]:
        yr = try_int(h)
        if yr and yr >= 2000: years.append(yr)
    
    for row in rows[1:]:
        if len(row) < 3: continue
        cause = clean_val(row[1])
        if not cause or cause.lower() in ('total',''): continue
        for yi, yr in enumerate(years):
            if 2+yi < len(row):
                count = try_int(row[2+yi])
                if count != "":
                    cause_data.append({
                        "year": yr,
                        "cause": cause,
                        "reportable_occurrences": count,
                        "source": "DGMS SANKET 2024 p30"
                    })
    
    if cause_data:
        outpath = BASE / "sanket_causes_by_year.csv"
        keys = list(cause_data[0].keys())
        with open(outpath, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            w.writerows(cause_data)
        print(f"  SANKET causes: {len(cause_data)} cause-year records")

# ---- MAIN ----
def main():
    print("="*60)
    print("Parsing structured safety data")
    print("="*60)
    
    # SANKET national data
    add_sanket_national()
    
    # NLCIL data
    add_nlcil()
    
    # Multi-year subsidiary tables
    parse_2010_11()  # 2007-2010
    parse_2011_12()  # 2008-2011
    
    # Parse rate tables for 2010-11
    parse_rate_table(EXTRACTED / "moc_MoC_AR_2010-11_safety_ch8_1_p6_t0.csv",
                    "2010-11", [2007,2008,2009,2010], "p6_t0")
    parse_rate_table(EXTRACTED / "moc_MoC_AR_2011-12_safety_ch8_1_p5_t1.csv",
                    "2011-12", [2008,2009,2010,2011], "p5_t1")
    
    # Single-year subsidiary tables
    parse_all_single_year()
    
    # SANKET causes
    parse_sanket_causes()
    
    # Deduplicate: keep the record with the most data for each (year, entity)
    seen = {}
    for rec in output_records:
        key = (rec['year'], rec['entity_name'])
        if key not in seen:
            seen[key] = rec
        else:
            # Keep the one with more non-empty fields
            existing = sum(1 for v in seen[key].values() if v != "" and v is not None)
            new = sum(1 for v in rec.values() if v != "" and v is not None)
            if new > existing:
                seen[key] = rec
    
    deduped = list(seen.values())
    deduped.sort(key=lambda r: (r['year'], r['aggregation_level'], r['entity_name']))
    
    # Write expanded dataset
    flds = ['year','aggregation_level','entity_name',
            'fatal_accidents','fatalities','serious_accidents','serious_injuries',
            'coal_production_mt','fatality_rate_per_mt','fatality_rate_per_3lac_ms',
            'serious_injury_rate_per_mt','serious_injury_rate_per_3lac_ms',
            'mine_category','workforce','source_document','source_page',
            'reporting_period','data_status','notes']
    
    outpath = BASE / "expanded_indian_safety_data.csv"
    with open(outpath, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=flds, extrasaction='ignore')
        w.writeheader()
        w.writerows(deduped)
    
    print(f"\n{'='*60}")
    print(f"RESULTS")
    print(f"{'='*60}")
    print(f"  Total raw records: {len(output_records)}")
    print(f"  After dedup: {len(deduped)}")
    
    # Breakdown
    levels = {}
    for r in deduped:
        lv = r['aggregation_level']
        levels[lv] = levels.get(lv, 0) + 1
    for lv, cnt in sorted(levels.items()):
        print(f"    {lv}: {cnt}")
    
    years = sorted(set(r['year'] for r in deduped))
    print(f"  Year range: {min(years)} - {max(years)}")
    print(f"  Entities: {len(set(r['entity_name'] for r in deduped))}")
    
    # Count non-empty accident fields
    with_acc = sum(1 for r in deduped if r['fatal_accidents'] != "" or r['fatalities'] != "")
    with_rates = sum(1 for r in deduped if r['fatality_rate_per_mt'] != "")
    print(f"  Records with accident data: {with_acc}")
    print(f"  Records with fatality rates: {with_rates}")

if __name__ == "__main__":
    main()

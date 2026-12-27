#!/usr/bin/env python3
"""Download Ch9 PDFs and extract coal production data by entity and year."""
import csv, json, os, re, sys, time, traceback
from pathlib import Path

import requests
import pdfplumber

BASE = Path(__file__).parent
DL = BASE / "downloads"
EXT = BASE / "extracted_tables"
DL.mkdir(exist_ok=True)
EXT.mkdir(exist_ok=True)

PARENT = BASE.parent  # indian_coal_safety_data/

# All Ch9 URLs discovered from coal.gov.in
CH9_URLS = {
    "2025-26": "https://coal.gov.in/sites/default/files/2026-02/chap9AnnualReport2026en.pdf",
    "2024-25": "https://coal.gov.in/sites/default/files/2025-02/chap9AnnualReport2025en2.pdf",
    "2023-24": "https://coal.gov.in/sites/default/files/2024-07/chap9AnnualReport2024en2.pdf",
    "2022-23": "https://coal.gov.in/sites/default/files/2023-03/chap9AnnualReport2023en.pdf",
    "2021-22": "https://coal.gov.in/sites/default/files/2022-11/chap9AnnualReport2022en.pdf",
    "2020-21": "https://coal.gov.in/sites/default/files/2021-03/chap9AnnualReport2021en.pdf",
    "2019-20": "https://coal.gov.in/sites/default/files/2020-09/Chapter9-en.pdf",
    "2018-19": "https://coal.gov.in/sites/default/files/2019-11/chap9AnnualReport1819en.pdf",
    "2017-18": "https://coal.gov.in/sites/default/files/2019-11/chap9AnnualReport1718en.pdf",
    "2016-17": "https://coal.gov.in/sites/default/files/2019-11/chap9AnnualReport1617en.pdf",
    "2015-16": "https://coal.gov.in/sites/default/files/2019-11/chap9AnnualReport1516en.pdf",
    "2014-15": "https://coal.gov.in/sites/default/files/2019-11/chap9AnnualReport1415en.pdf",
    "2013-14": "https://coal.gov.in/sites/default/files/2019-11/Chap9AnRep1314.pdf",
    "2012-13": "https://coal.gov.in/sites/default/files/2019-11/chap9.pdf",
    "2011-12": "https://coal.gov.in/sites/default/files/2019-11/nchap9.pdf",
    "2010-11": "https://coal.gov.in/sites/default/files/2019-11/xchap9.pdf",
    "2009-10": "https://coal.gov.in/sites/default/files/2019-11/bchap9_0.pdf",
}

# Also check parent folder for already downloaded Ch9
EXISTING_CH9 = {
    "2022-23_parent": PARENT / "MoC_AR_2022-23_chap9AnnualReport2023en.pdf",
    "2023-24_parent": PARENT / "MoC_AR_2023-24_chap9AnnualReport2024en2.pdf",
    "2024-25_parent": PARENT / "MoC_AR_2024-25_Chapter9.pdf",
}

# Known entity name variants
ENTITY_MAP = {
    "ecl": "ECL", "eastern coalfields": "ECL",
    "bccl": "BCCL", "bharat coking coal": "BCCL",
    "ccl": "CCL", "central coalfields": "CCL",
    "wcl": "WCL", "western coalfields": "WCL",
    "secl": "SECL", "south eastern coalfields": "SECL",
    "mcl": "MCL", "mahanadi coalfields": "MCL",
    "ncl": "NCL", "northern coalfields": "NCL",
    "nec": "NEC", "north eastern coalfields": "NEC",
    "cil": "CIL", "coal india": "CIL", "coal india limited": "CIL",
    "cil total": "CIL", "total cil": "CIL", "cil (total)": "CIL",
    "sccl": "SCCL", "singareni": "SCCL", "singareni collieries": "SCCL",
    "nlc": "NLC", "nlcil": "NLCIL", "nlc india": "NLCIL",
    "total": "India Total", "all india": "India Total",
    "grand total": "India Total", "india total": "India Total",
    "all india total": "India Total",
    "others": "Others", "captive": "Captive/Others",
}

TARGETS = {"ECL","BCCL","CCL","WCL","SECL","MCL","NCL","NEC","CIL","SCCL","NLCIL","NLC","India Total","Others","Captive/Others"}

def normalise_entity(raw):
    s = raw.strip().rstrip('*@#').strip()
    sl = s.lower().strip()
    # Direct lookup
    if sl in ENTITY_MAP:
        return ENTITY_MAP[sl]
    # Partial match
    for key, val in ENTITY_MAP.items():
        if key in sl:
            return val
    return s

def try_float(v):
    if v is None: return None
    s = str(v).strip().replace('\n',' ').replace('\r','')
    s = re.sub(r'[*@#†‡§]', '', s).strip()
    if s in ('', '-', 'Nil', 'None', '--', '—'): return None
    s = s.replace(',','')
    # Handle parenthesized negatives
    if s.startswith('(') and s.endswith(')'):
        s = '-' + s[1:-1]
    try:
        return float(s)
    except:
        return None

# ========== DOWNLOAD ==========
def download_ch9():
    print("="*60)
    print("Downloading Ch9 (Production) PDFs")
    print("="*60)
    downloaded = {}
    for yr, url in CH9_URLS.items():
        fname = f"MoC_AR_{yr}_ch9.pdf"
        fpath = DL / fname
        if fpath.exists() and fpath.stat().st_size > 1000:
            print(f"  [SKIP] {fname} ({fpath.stat().st_size} bytes)")
            downloaded[yr] = fpath
            continue
        try:
            r = requests.get(url, timeout=30, headers={'User-Agent': 'Mozilla/5.0'})
            if r.status_code == 200 and len(r.content) > 500:
                fpath.write_bytes(r.content)
                print(f"  [OK]   {fname}: {len(r.content)} bytes")
                downloaded[yr] = fpath
            else:
                print(f"  [FAIL] {fname}: HTTP {r.status_code}")
        except Exception as e:
            print(f"  [ERR]  {fname}: {e}")
        time.sleep(0.5)
    # Also include parent-folder PDFs
    for key, path in EXISTING_CH9.items():
        yr = key.split("_")[0]
        if path.exists() and yr not in downloaded:
            print(f"  [EXIST] {path.name} (parent folder)")
            downloaded[yr] = path
    return downloaded

# ========== EXTRACT ==========
def extract_production_tables(downloaded):
    print("\n" + "="*60)
    print("Extracting production tables from Ch9 PDFs")
    print("="*60)
    
    all_records = []
    
    for report_yr in sorted(downloaded.keys()):
        pdf_path = downloaded[report_yr]
        print(f"\n--- {report_yr}: {pdf_path.name} ---")
        
        try:
            with pdfplumber.open(str(pdf_path)) as pdf:
                for pn, page in enumerate(pdf.pages):
                    tables = page.extract_tables()
                    if not tables:
                        continue
                    for ti, table in enumerate(tables):
                        if not table or len(table) < 3:
                            continue
                        
                        # Save raw table
                        of = EXT / f"ch9_{report_yr}_p{pn+1}_t{ti}.csv"
                        with open(of, 'w', newline='') as f:
                            w = csv.writer(f)
                            for row in table:
                                w.writerow([str(c).strip() if c else "" for c in row])
                        
                        # Check if this is a production table
                        flat = " ".join([str(c) for r in table for c in r if c]).lower()
                        if not any(kw in flat for kw in ['production','coal','mt','million','tonne','target','actual']):
                            continue
                        # Must have entity names
                        if not any(ent in flat for ent in ['ecl','bccl','ccl','mcl','ncl','secl','wcl','sccl','cil']):
                            continue
                        
                        print(f"  [PROD] p{pn+1}_t{ti}: {len(table)} rows")
                        
                        # Parse: find year columns from header
                        header = table[0]
                        if header is None:
                            continue
                        header_str = [str(h).strip().replace('\n',' ') if h else "" for h in header]
                        
                        # Detect year columns: look for fiscal year patterns
                        year_cols = {}  # col_index -> year string
                        for ci, h in enumerate(header_str):
                            # Match patterns: 2007-08, 2019-20, FY 2020, etc.
                            ym = re.search(r'(20\d{2})[\s-]+(\d{2})', h)
                            if ym:
                                fy = f"{ym.group(1)}-{ym.group(2)}"
                                year_cols[ci] = fy
                            else:
                                ym2 = re.search(r'(20\d{2})', h)
                                if ym2 and ci > 0:  # avoid matching entity column
                                    year_cols[ci] = ym2.group(1)
                        
                        # Sometimes years are in second row
                        if not year_cols and len(table) > 1 and table[1]:
                            row1 = [str(c).strip().replace('\n',' ') if c else "" for c in table[1]]
                            for ci, h in enumerate(row1):
                                ym = re.search(r'(20\d{2})[\s-]+(\d{2})', h)
                                if ym:
                                    year_cols[ci] = f"{ym.group(1)}-{ym.group(2)}"
                        
                        if not year_cols:
                            # Try: maybe column headers are like "Actual", "Target" 
                            # with years in multi-row header
                            continue
                        
                        # Parse data rows
                        start_row = 1
                        # Skip additional header rows
                        for ri in range(1, min(4, len(table))):
                            row = table[ri]
                            if row and row[0]:
                                rs = str(row[0]).strip().lower()
                                if any(kw in rs for kw in ['sl','no','company','source','unit','particulars']):
                                    start_row = ri + 1
                        
                        for row in table[start_row:]:
                            if not row or not row[0]:
                                continue
                            entity_raw = str(row[0]).strip()
                            entity = normalise_entity(entity_raw)
                            
                            if entity not in TARGETS:
                                continue
                            
                            for ci, fy in year_cols.items():
                                if ci < len(row):
                                    val = try_float(row[ci])
                                    if val is not None:
                                        all_records.append({
                                            "entity_name": entity,
                                            "fiscal_year": fy,
                                            "coal_production_mt": val,
                                            "unit": "MT (Million Tonnes)",
                                            "source_pdf": pdf_path.name,
                                            "source_page": pn + 1,
                                            "source_table": ti,
                                            "report_year": report_yr,
                                            "entity_raw": entity_raw,
                                        })
        except Exception as e:
            print(f"  [ERR] {e}")
            traceback.print_exc()
    
    return all_records

# ========== DEDUP & VALIDATE ==========
def dedup_records(records):
    """Keep best record for each (entity, fiscal_year) pair."""
    seen = {}
    for r in records:
        key = (r['entity_name'], r['fiscal_year'])
        if key not in seen:
            seen[key] = r
        else:
            # Prefer the record from the most recent report year
            if r['report_year'] > seen[key]['report_year']:
                seen[key] = r
    deduped = sorted(seen.values(), key=lambda r: (r['fiscal_year'], r['entity_name']))
    return deduped

# ========== MATCH ==========
def match_with_accidents(records):
    """Check how many production records match the accident dataset."""
    acc_path = BASE / "expanded_indian_safety_data.csv"
    if not acc_path.exists():
        print("  Accident dataset not found")
        return [], []
    
    acc_keys = set()
    with open(acc_path) as f:
        for row in csv.DictReader(f):
            yr = row.get('year', '')
            ent = row.get('entity_name', '')
            acc_keys.add((str(yr), ent))
    
    # Map fiscal year to calendar year for matching
    # FY 2007-08 → CY 2007 (production year start)
    matched = []
    unmatched = []
    for r in records:
        fy = r['fiscal_year']
        # Extract start year from fiscal year
        ym = re.match(r'(20\d{2})', fy)
        if ym:
            cy = ym.group(1)
        else:
            cy = fy
        
        ent = r['entity_name']
        if (cy, ent) in acc_keys:
            matched.append(r)
        else:
            unmatched.append(r)
    
    return matched, unmatched

# ========== MAIN ==========
def main():
    downloaded = download_ch9()
    print(f"\n  Ch9 PDFs available: {len(downloaded)}")
    
    raw_records = extract_production_tables(downloaded)
    print(f"\n  Raw production records: {len(raw_records)}")
    
    records = dedup_records(raw_records)
    print(f"  After dedup: {len(records)}")
    
    # Write CSV
    if records:
        flds = ['entity_name','fiscal_year','coal_production_mt','unit',
                'source_pdf','source_page','source_table','report_year','entity_raw']
        out = BASE / "coal_production_by_entity_year.csv"
        with open(out, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=flds)
            w.writeheader()
            w.writerows(records)
        print(f"  Wrote {len(records)} records to coal_production_by_entity_year.csv")
    
    # Match with accidents
    matched, unmatched = match_with_accidents(records)
    
    # Summary
    entities = sorted(set(r['entity_name'] for r in records))
    years = sorted(set(r['fiscal_year'] for r in records))
    
    print(f"\n{'='*60}")
    print("PRODUCTION EXTRACTION SUMMARY")
    print(f"{'='*60}")
    print(f"  Total records: {len(records)}")
    print(f"  Entities ({len(entities)}): {', '.join(entities)}")
    print(f"  Years ({len(years)}): {years[0]} to {years[-1]}")
    print(f"  Unit: MT (Million Tonnes)")
    print(f"  Matched with accident data: {len(matched)}")
    print(f"  Not matched: {len(unmatched)}")
    
    # Entity breakdown
    print(f"\n  Records per entity:")
    for ent in entities:
        cnt = sum(1 for r in records if r['entity_name'] == ent)
        yrs = sorted(set(r['fiscal_year'] for r in records if r['entity_name'] == ent))
        print(f"    {ent:20s}: {cnt:3d} records ({yrs[0]} to {yrs[-1]})")

if __name__ == "__main__":
    main()

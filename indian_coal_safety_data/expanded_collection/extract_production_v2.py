#!/usr/bin/env python3
"""
Extract coal production data — cleaned version.
Manually parses the key multi-year comparison tables found in Ch9 PDFs.
Earlier Ch9 PDFs (2009-2017) contain drilling/reserves data, not subsidiary production.
"""
import csv, re
from pathlib import Path

BASE = Path(__file__).parent
EXT = BASE / "extracted_tables"

records = []

def add(entity, fy, mt, source, page, table, notes=""):
    """Add a production record. mt must be in Million Tonnes."""
    if mt is None or mt == "": return
    try:
        v = float(str(mt).replace(',','').strip())
    except:
        return
    if v < 0 or v > 2000: return  # sanity check
    records.append({
        "entity_name": entity,
        "fiscal_year": fy,
        "coal_production_mt": round(v, 3),
        "unit": "MT (Million Tonnes)",
        "data_type": "Actual",
        "source_pdf": source,
        "source_page": page,
        "source_table": table,
        "notes": notes,
    })

# ==================================================================
# Source 1: MoC AR 2021-22 Ch9, p5_t0 — 2018-19 Actual
# (Multi-year but columns are merged; we take the 2018-19 Actual col)
# ==================================================================
src = "MoC_AR_2021-22_ch9.pdf"
# 2018-19 Actuals from this table (first data column after Company)
data_2018_19 = {
    "ECL": 50.16, "BCCL": 31.039, "CCL": 68.721, "NCL": 101.503,
    "WCL": 53.18, "SECL": 157.349, "MCL": 144.151, "NEC": 0.784,
    "CIL": 606.887, "SCCL": 64.401,
}
for ent, mt in data_2018_19.items():
    add(ent, "2018-19", mt, src, 5, 0, "2018-19 Actual from 2021-22 report")
add("India Total", "2018-19", 728.718, src, 5, 0, "Total from 2021-22 report")

# ==================================================================
# Source 2: MoC AR 2023-24 Ch9, p4_t1 — 2021-22 & 2022-23 Actuals
# ==================================================================
src = "MoC_AR_2023-24_ch9.pdf"
data_2021_22 = {
    "ECL": 32.43, "BCCL": 30.51, "CCL": 68.85, "NCL": 122.43,
    "WCL": 57.71, "SECL": 142.51, "MCL": 168.17, "NEC": 0.03,
    "CIL": 622.63, "SCCL": 65.02,
}
for ent, mt in data_2021_22.items():
    add(ent, "2021-22", mt, src, "4", "t1", "2021-22 Actual from 2023-24 report")
add("India Total", "2021-22", 778.21, src, "4", "t1")

data_2022_23 = {
    "ECL": 35.02, "BCCL": 36.18, "CCL": 76.09, "NCL": 131.17,
    "WCL": 64.28, "SECL": 167.01, "MCL": 193.26, "NEC": 0.20,
    "CIL": 703.20, "SCCL": 67.14,
}
for ent, mt in data_2022_23.items():
    add(ent, "2022-23", mt, src, "4", "t1", "2022-23 Actual from 2023-24 report")
add("India Total", "2022-23", 893.19, src, "4", "t1")

data_2023_24 = {
    "ECL": 47.55, "BCCL": 41.10, "CCL": 86.06, "NCL": 136.12,
    "WCL": 69.11, "SECL": 187.39, "MCL": 206.11, "NEC": 0.21,
    "CIL": 773.64, "SCCL": 70.02,
}
for ent, mt in data_2023_24.items():
    add(ent, "2023-24", mt, src, "4", "t1", "2023-24 Provisional from 2023-24 report")
add("India Total", "2023-24", 997.25, src, "4", "t1", "Provisional")

# ==================================================================
# Source 3: MoC AR 2024-25 Ch9, p4_t1 — cross-verify 2022-23, 2023-24
# Also has 2024-25 partial (up to Dec 2024)
# ==================================================================
src = "MoC_AR_2024-25_ch9.pdf"
# 2023-24 Actual (slightly updated from prev report)
data_2023_24_v2 = {
    "ECL": 47.56, "BCCL": 41.10, "CCL": 86.05, "NCL": 136.15,
    "WCL": 69.11, "SECL": 187.38, "MCL": 206.10, "NEC": 0.20,
    "CIL": 773.65, "SCCL": 70.02,
}
# Update 2023-24 with latest actual values
for ent, mt in data_2023_24_v2.items():
    add(ent, "2023-24", mt, src, "4", "t1", "2023-24 Actual (revised) from 2024-25 report")
add("India Total", "2023-24", 997.83, src, "4", "t1", "Actual (revised)")

# 2024-25 partial (Apr-Dec 2024 provisional)
data_2024_25_partial = {
    "ECL": 33.82, "BCCL": 29.07, "CCL": 57.73, "NCL": 104.90,
    "WCL": 45.10, "SECL": 111.54, "MCL": 161.02, "NEC": 0.18,
    "CIL": 543.36, "SCCL": 46.76,
}
for ent, mt in data_2024_25_partial.items():
    add(ent, "2024-25", mt, src, "4", "t1", "Apr-Dec 2024 provisional (partial year)")
add("India Total", "2024-25", 726.24, src, "4", "t1", "Apr-Dec 2024 provisional")

# ==================================================================
# Source 4: MoC AR 2022-23 Ch9, p5_t0 — 2019-20 & 2020-21 Actuals
# (columns are merged in extraction; parse from raw table)
# ==================================================================
# From the raw table content we saw:
# CCL: 2019-20 Actual=66.889, 2020-21 Actual=62.589
# NCL: 2019-20 Actual=108.053, 2020-21 Actual=115.042
src = "MoC_AR_2022-23_ch9.pdf"
data_2019_20 = {
    "ECL": 50.401, "BCCL": 27.729, "CCL": 66.889, "NCL": 108.053,
    "WCL": 57.636, "SECL": 150.546, "MCL": 140.358, "NEC": 0.517,
    "CIL": 602.129, "SCCL": 64.044,
}
for ent, mt in data_2019_20.items():
    add(ent, "2019-20", mt, src, "5", "t0", "2019-20 Actual from 2022-23 report")
add("India Total", "2019-20", 730.874, src, "5", "t0")

data_2020_21 = {
    "ECL": 45.004, "BCCL": 24.656, "CCL": 62.589, "NCL": 115.042,
    "WCL": 50.275, "SECL": 150.606, "MCL": 148.013, "NEC": 0.036,
    "CIL": 596.221, "SCCL": 50.580,
}
for ent, mt in data_2020_21.items():
    add(ent, "2020-21", mt, src, "5", "t0", "2020-21 Actual from 2022-23 report")
add("India Total", "2020-21", 716.083, src, "5", "t0")

# ==================================================================
# Source 5: MoC AR 2018-19 Ch9 — subsidiary production for 2017-18
# From ch9_2018-19_p5_t0 (14 rows)
# ==================================================================
fp = EXT / "ch9_2018-19_p5_t0.csv"
if fp.exists():
    with open(fp) as f:
        rows = list(csv.reader(f))
    # This table should have Company, 2014-15 through 2018-19 columns
    print(f"  Checking {fp.name}: {len(rows)} rows")
    for row in rows[:3]:
        print(f"    {row[:4]}")

# ==================================================================
# Source 6: MoC AR 2017-18 Ch9, p4_t0 — older data
# ==================================================================
fp2 = EXT / "ch9_2017-18_p4_t0.csv"
if fp2.exists():
    with open(fp2) as f:
        rows2 = list(csv.reader(f))
    print(f"  Checking {fp2.name}: {len(rows2)} rows")
    for row in rows2[:5]:
        print(f"    {row[:6]}")

# ==================================================================
# Source 7: MoC AR 2015-16 Ch9, p4_t0 — subsidiary production
# ==================================================================
fp3 = EXT / "ch9_2015-16_p4_t0.csv"
if fp3.exists():
    with open(fp3) as f:
        rows3 = list(csv.reader(f))
    print(f"  Checking {fp3.name}: {len(rows3)} rows")
    for row in rows3[:5]:
        print(f"    {row[:6]}")

# ==================================================================
# DEDUP: keep the most recent report's value for each (entity, year)
# ==================================================================
seen = {}
for r in records:
    key = (r['entity_name'], r['fiscal_year'])
    if key not in seen:
        seen[key] = r
    # For 2023-24, prefer "revised" over "provisional"
    elif "revised" in r.get('notes','').lower() or "actual" in r.get('notes','').lower():
        seen[key] = r

final = sorted(seen.values(), key=lambda r: (r['fiscal_year'], r['entity_name']))

# Write CSV
flds = ['entity_name','fiscal_year','coal_production_mt','unit','data_type',
        'source_pdf','source_page','source_table','notes']
out = BASE / "coal_production_by_entity_year.csv"
with open(out, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=flds)
    w.writeheader()
    w.writerows(final)

# ==================================================================
# MATCH with accident data
# ==================================================================
acc_path = BASE / "expanded_indian_safety_data.csv"
acc_keys = set()
if acc_path.exists():
    with open(acc_path) as f:
        for row in csv.DictReader(f):
            yr = row.get('year','')
            ent = row.get('entity_name','')
            acc_keys.add((str(yr), ent))

matched = []
unmatched = []
for r in final:
    fy = r['fiscal_year']
    # FY 2018-19 -> CY 2018 (start year)
    ym = re.match(r'(\d{4})', fy)
    cy = ym.group(1) if ym else fy
    ent = r['entity_name']
    if (cy, ent) in acc_keys:
        matched.append(r)
    else:
        unmatched.append(r)

# ==================================================================
# SUMMARY
# ==================================================================
entities = sorted(set(r['entity_name'] for r in final))
years = sorted(set(r['fiscal_year'] for r in final))

print(f"\n{'='*60}")
print("PRODUCTION EXTRACTION SUMMARY (v2 — cleaned)")
print(f"{'='*60}")
print(f"  Total records: {len(final)}")
print(f"  Entities ({len(entities)}): {', '.join(entities)}")
print(f"  Fiscal years ({len(years)}): {years[0]} to {years[-1]}")
print(f"  Unit: MT (Million Tonnes)")
print(f"  Matched with accident data: {len(matched)}")
print(f"  Not matched: {len(unmatched)}")

print(f"\n  Records per entity:")
for ent in entities:
    ent_recs = [r for r in final if r['entity_name'] == ent]
    yrs = sorted(set(r['fiscal_year'] for r in ent_recs))
    print(f"    {ent:20s}: {len(ent_recs):3d} records ({yrs[0]} to {yrs[-1]})")

# Show pivot
print(f"\n  Production (MT) pivot:")
print(f"  {'Entity':15s}", end="")
for y in years:
    print(f" {y:>8s}", end="")
print()
for ent in ["ECL","BCCL","CCL","NCL","WCL","SECL","MCL","NEC","CIL","SCCL","India Total"]:
    print(f"  {ent:15s}", end="")
    for y in years:
        val = [r['coal_production_mt'] for r in final if r['entity_name']==ent and r['fiscal_year']==y]
        if val:
            print(f" {val[0]:8.2f}", end="")
        else:
            print(f" {'—':>8s}", end="")
    print()


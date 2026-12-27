#!/usr/bin/env python3
"""
Download and extract Indian coal mine safety data from official government sources.
Sources:
1. Ministry of Coal Annual Reports - Safety chapters
2. Coal Mine Star Rating Portal - Mine-level star rating PDFs
3. MoC Safety Statistics page - NLCIL HTML table data
4. DGMS SANKET 2024 - Deep table extraction
"""
import os, sys, csv, json, re, time, traceback
from pathlib import Path

try:
    import requests
except ImportError:
    print("ERROR: requests not installed"); sys.exit(1)
try:
    import pdfplumber
except ImportError:
    print("ERROR: pdfplumber not installed"); sys.exit(1)

BASE_DIR = Path(__file__).parent
PARENT_DIR = BASE_DIR.parent
DOWNLOADS_DIR = BASE_DIR / "downloads"
EXTRACTED_DIR = BASE_DIR / "extracted_tables"
DOWNLOADS_DIR.mkdir(exist_ok=True)
EXTRACTED_DIR.mkdir(exist_ok=True)

download_log = []

def log_dl(url, fn, status, notes=""):
    download_log.append({"url": url, "filename": fn, "status": status, "notes": notes})

def safe_download(url, filepath, timeout=60):
    fname = os.path.basename(filepath)
    if os.path.exists(filepath) and os.path.getsize(filepath) > 1000:
        print(f"  [SKIP] {fname} ({os.path.getsize(filepath)} bytes)")
        log_dl(url, fname, "already_exists", f"{os.path.getsize(filepath)} bytes")
        return True
    for attempt in range(3):
        try:
            print(f"  [GET]  {fname} (attempt {attempt+1})...")
            r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; academic-research)'}, timeout=timeout, allow_redirects=True)
            if r.status_code == 200 and len(r.content) > 500:
                with open(filepath, 'wb') as f: f.write(r.content)
                print(f"  [OK]   {fname}: {len(r.content)} bytes")
                log_dl(url, fname, "downloaded", f"{len(r.content)} bytes")
                return True
            else:
                print(f"  [FAIL] HTTP {r.status_code}, size={len(r.content)}")
                log_dl(url, fname, f"http_{r.status_code}", f"size={len(r.content)}")
        except Exception as e:
            print(f"  [ERR]  {e}")
            log_dl(url, fname, "error", str(e))
        time.sleep(2)
    return False

def download_moc_reports():
    print("\n" + "="*70)
    print("PART 1: MoC Annual Reports - Safety Chapters")
    print("="*70)
    report_slugs = [
        ("2025-26", "annual-report-2025-26"),
        ("2024-25", "annual-report-2024-25"),
        ("2023-24", "annual-report-2023-24"),
        ("2022-23", "annual-report-2022-23"),
        ("2021-22", "annual-report-2021-22"),
        ("2020-21", "annual-report-2020-21"),
        ("2019-20", "annual-report-2019-20"),
        ("2018-19", "annual-report-2018-19"),
        ("2017-18", "annual-report-2017-18"),
        ("2016-17", "annual-report-2016-17"),
        ("2015-16", "annual-report-2015-16"),
        ("2014-15", "annual-report-2014-15"),
        ("2013-14", "annual-report-2013-14"),
        ("2012-13", "annual-report-2012-13"),
        ("2011-12", "annual-report-2011-12"),
        ("2010-11", "annual-report-2010-11"),
        ("2009-10", "annual-report-2009-10"),
    ]
    pdf_links_found = {}
    for year, slug in report_slugs:
        url = f"https://coal.gov.in/index.php/public-information/reports/annual-reports/{slug}"
        print(f"\n--- {year}: {slug} ---")
        try:
            r = requests.get(url, timeout=30, headers={'User-Agent': 'Mozilla/5.0'})
            if r.status_code != 200:
                print(f"  [FAIL] HTTP {r.status_code}")
                log_dl(url, f"page_{year}", f"http_{r.status_code}", "landing page")
                continue
            pdf_pattern = r'href=["\']([^"\']*\.pdf)["\']'
            matches = re.findall(pdf_pattern, r.text, re.IGNORECASE)
            all_links = []
            safety_links = []
            for m in matches:
                if m.startswith('/'): full = f"https://coal.gov.in{m}"
                elif m.startswith('http'): full = m
                else: full = f"https://coal.gov.in/{m}"
                all_links.append(full)
                ml = full.lower()
                if any(kw in ml for kw in ['chap8','chapter8','chapter_8','ch8','safety','chap-8']):
                    safety_links.append(full)
            # Context search for Chapter 8 / Safety near PDF links
            ctx = re.findall(r'(?:safety|chapter[\s-]*8)[^<]{0,200}?href=["\']([^"\']*\.pdf)["\']|href=["\']([^"\']*\.pdf)["\'][^<]{0,200}?(?:safety|chapter[\s-]*8)', r.text, re.IGNORECASE)
            for m1, m2 in ctx:
                link = m1 or m2
                if link.startswith('/'): link = f"https://coal.gov.in{link}"
                elif not link.startswith('http'): link = f"https://coal.gov.in/{link}"
                if link not in safety_links: safety_links.append(link)
            print(f"  PDFs: {len(all_links)} total, {len(safety_links)} safety-related")
            pdf_links_found[year] = {"all": all_links, "safety": safety_links}
            targets = safety_links if safety_links else all_links[:15]
            for i, link in enumerate(targets):
                tag = "safety_ch8" if safety_links else f"ch{i}"
                fname = f"MoC_AR_{year}_{tag}_{i}.pdf"
                safe_download(link, str(DOWNLOADS_DIR / fname))
        except Exception as e:
            print(f"  [ERR] {e}")
            log_dl(url, f"page_{year}", "error", str(e))
        time.sleep(1)
    return pdf_links_found

def download_star_ratings():
    print("\n" + "="*70)
    print("PART 2: Coal Mine Star Rating PDFs")
    print("="*70)
    urls = {
        "2024-25": "https://starrating.coal.gov.in/policy/result-star-rating-coal-lignite-base-2024-25.pdf",
        "2023-24": "https://starrating.coal.gov.in/policy/result-star-rating-coal-lignite-base-2023-24.pdf",
        "2022-23": "https://starrating.coal.gov.in/policy/result-star-rating-coal-lignite-base-2022-23.pdf",
        "2021-22": "https://starrating.coal.gov.in/policy/result-star-rating-coal-lignite-base-2021-22.pdf",
        "2020-21": "https://starrating.coal.gov.in/policy/result-star-rating-coal-lignite-base-2020-21.pdf",
        "2019-20": "https://starrating.coal.gov.in/policy/result-star-rating-coal-lignite-base-2019-20.pdf",
        "2018-19": "https://starrating.coal.gov.in/policy/Star-Rating-2018-19.pdf",
        "2024-25_overall": "https://starrating.coal.gov.in/policy/result-star-rating2024-25.pdf",
    }
    for yr, url in urls.items():
        safe_download(url, str(DOWNLOADS_DIR / f"StarRating_{yr}.pdf"))
        time.sleep(1)

def extract_nlcil_data():
    print("\n" + "="*70)
    print("PART 3: NLCIL Safety Statistics")
    print("="*70)
    years =            [2017, 2018, 2019, 2020, 2021, 2022]
    fatal_acc =        [1,    1,    2,    0,    0,    0]
    fatalities_v =     [1,    1,    2,    0,    0,    0]
    serious_acc =      [0,    0,    0,    0,    1,    1]
    serious_inj =      [0,    0,    0,    0,    1,    1]
    data = []
    for i, yr in enumerate(years):
        data.append({
            "year": yr, "aggregation_level": "Company",
            "entity_name": "NLCIL (NLC India Limited)",
            "fatal_accidents": fatal_acc[i], "fatalities": fatalities_v[i],
            "serious_accidents": serious_acc[i], "serious_injuries": serious_inj[i],
            "coal_production_mt": "", "fatality_rate_per_mt": "",
            "mine_category": "Lignite/OC", "workforce": "",
            "source_document": "MoC Safety Statistics webpage",
            "source_url": "https://www.coal.gov.in/safety-coal-mines/safety-staistics",
            "source_page": "HTML table", "reporting_period": f"CY {yr}" if yr < 2022 else f"CY {yr} (up to Nov 2022)",
            "data_status": "verified_from_html",
            "notes": "NLCIL (formerly NLC) lignite mines; *2022 updated till Nov22"
        })
    op = EXTRACTED_DIR / "nlcil_safety_statistics.csv"
    keys = list(data[0].keys())
    with open(op, 'w', newline='') as f:
        csv.DictWriter(f, fieldnames=keys).writeheader()
        csv.DictWriter(f, fieldnames=keys).writerows(data)
    print(f"  Wrote {len(data)} NLCIL records")
    return data

def extract_sanket_deep():
    print("\n" + "="*70)
    print("PART 4: Deep SANKET 2024 extraction")
    print("="*70)
    sp = PARENT_DIR / "DGMS_SANKET_2024.pdf"
    if not sp.exists():
        print(f"  [SKIP] Not found: {sp}"); return []
    tables_found = []
    with pdfplumber.open(str(sp)) as pdf:
        print(f"  Pages: {len(pdf.pages)}")
        for pn in range(len(pdf.pages)):
            page = pdf.pages[pn]
            tbls = page.extract_tables()
            if tbls:
                for ti, tbl in enumerate(tbls):
                    if tbl and len(tbl) > 1:
                        of = EXTRACTED_DIR / f"sanket_deep_p{pn+1}_t{ti}.csv"
                        with open(of, 'w', newline='') as f:
                            w = csv.writer(f)
                            for row in tbl:
                                w.writerow([str(c).strip() if c else "" for c in row])
                        flat = " ".join([str(c) for r in tbl for c in r if c]).lower()
                        if any(kw in flat for kw in ['fatal','accident','death','injur','coal','mine','worker','manshift','production','person','killed']):
                            tables_found.append({"page": pn+1, "table_idx": ti, "rows": len(tbl), "file": of.name})
                            print(f"  [TABLE] p{pn+1}_t{ti}: {len(tbl)} rows (safety)")
    print(f"  Safety tables: {len(tables_found)}")
    return tables_found

def extract_moc_tables():
    print("\n" + "="*70)
    print("PART 5: MoC PDF table extraction")
    print("="*70)
    tables_found = []
    for pp in sorted(DOWNLOADS_DIR.glob("MoC_AR_*.pdf")):
        print(f"  {pp.name} ({pp.stat().st_size} bytes)")
        try:
            with pdfplumber.open(str(pp)) as pdf:
                for pn in range(len(pdf.pages)):
                    tbls = pdf.pages[pn].extract_tables()
                    if tbls:
                        for ti, tbl in enumerate(tbls):
                            if tbl and len(tbl) > 1:
                                of = EXTRACTED_DIR / f"moc_{pp.stem}_p{pn+1}_t{ti}.csv"
                                with open(of, 'w', newline='') as f:
                                    w = csv.writer(f)
                                    for row in tbl: w.writerow([str(c).strip() if c else "" for c in row])
                                flat = " ".join([str(c) for r in tbl for c in r if c]).lower()
                                if any(kw in flat for kw in ['fatal','accident','death','injur','serious','safety','manpower','workforce','training','inspection','production','coal','mine']):
                                    tables_found.append({"source": pp.name, "page": pn+1, "ti": ti, "rows": len(tbl), "file": of.name})
                                    print(f"    [TABLE] p{pn+1}_t{ti}: {len(tbl)} rows")
        except Exception as e:
            print(f"    [ERR] {e}")
    print(f"  Safety tables: {len(tables_found)}")
    return tables_found

def extract_star_tables():
    print("\n" + "="*70)
    print("PART 6: Star Rating table extraction")
    print("="*70)
    records = []
    for pp in sorted(DOWNLOADS_DIR.glob("StarRating_*.pdf")):
        ym = re.search(r'(\d{4}-\d{2})', pp.name)
        yr = ym.group(1) if ym else "unknown"
        print(f"  {pp.name} ({pp.stat().st_size} bytes)")
        try:
            with pdfplumber.open(str(pp)) as pdf:
                for pn in range(len(pdf.pages)):
                    tbls = pdf.pages[pn].extract_tables()
                    if tbls:
                        for ti, tbl in enumerate(tbls):
                            if tbl and len(tbl) > 1:
                                of = EXTRACTED_DIR / f"star_{pp.stem}_p{pn+1}_t{ti}.csv"
                                with open(of, 'w', newline='') as f:
                                    w = csv.writer(f)
                                    for row in tbl: w.writerow([str(c).strip() if c else "" for c in row])
                                for row in tbl[1:]:
                                    if row and len(row) >= 2:
                                        records.append({"year": yr, "raw": [str(c).strip() if c else "" for c in row], "src": pp.name, "page": pn+1})
        except Exception as e:
            print(f"    [ERR] {e}")
    print(f"  Total raw records: {len(records)}")
    return records

def compile_dataset(nlcil, sanket_t, moc_t, star_r):
    print("\n" + "="*70)
    print("PART 7: Compile expanded dataset")
    print("="*70)
    recs = []
    for r in nlcil: recs.append(r)
    existing = PARENT_DIR / "indian_coal_safety_data.csv"
    if existing.exists():
        with open(existing) as f:
            for row in csv.DictReader(f):
                row['source_url'] = ''
                recs.append(row)
    flds = ['year','aggregation_level','entity_name','fatal_accidents','fatalities',
            'serious_accidents','serious_injuries','coal_production_mt','fatality_rate_per_mt',
            'mine_category','workforce','source_document','source_url','source_page',
            'reporting_period','data_status','notes']
    op = BASE_DIR / "expanded_indian_safety_data.csv"
    with open(op, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=flds, extrasaction='ignore')
        w.writeheader(); w.writerows(recs)
    print(f"  Wrote {len(recs)} records to expanded_indian_safety_data.csv")
    if star_r:
        op2 = BASE_DIR / "star_rating_mine_level.csv"
        with open(op2, 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(["year","raw_data","source_pdf","page"])
            for r in star_r: w.writerow([r['year'], "|".join(r['raw']), r['src'], r['page']])
        print(f"  Wrote {len(star_r)} star rating records")
    return recs

def write_inventory():
    op = BASE_DIR / "expanded_source_inventory.csv"
    with open(op, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=["source_type","url","filename","status","notes"])
        w.writeheader()
        for e in download_log:
            w.writerow({
                "source_type": "MoC" if "coal.gov.in" in e['url'] else "StarRating" if "starrating" in e['url'] else "DGMS" if "dgms" in e['url'] else "Other",
                "url": e['url'], "filename": e['filename'], "status": e['status'], "notes": e['notes']
            })
    print(f"  Wrote {len(download_log)} entries to expanded_source_inventory.csv")

def main():
    print("="*70)
    print("Indian Coal Mine Safety Data - Expanded Collection")
    print("="*70)
    pl = download_moc_reports()
    download_star_ratings()
    nlcil = extract_nlcil_data()
    sanket = extract_sanket_deep()
    moc = extract_moc_tables()
    star = extract_star_tables()
    recs = compile_dataset(nlcil, sanket, moc, star)
    write_inventory()
    with open(BASE_DIR / "download_log.json", 'w') as f: json.dump(download_log, f, indent=2)
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    ok = [e for e in download_log if e['status'] in ('downloaded','already_exists')]
    fail = [e for e in download_log if e['status'] not in ('downloaded','already_exists')]
    print(f"  Downloaded/existing: {len(ok)}")
    print(f"  Failed: {len(fail)}")
    print(f"  NLCIL records: {len(nlcil)}")
    print(f"  SANKET tables: {len(sanket)}")
    print(f"  MoC tables: {len(moc)}")
    print(f"  Star Rating records: {len(star)}")
    print(f"  Expanded records: {len(recs)}")

if __name__ == "__main__":
    main()

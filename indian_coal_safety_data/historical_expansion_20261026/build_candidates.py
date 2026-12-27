from __future__ import annotations

import csv
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent


def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def official_national_rows():
    rows = []

    def add(year, source, source_url, table, printed_page, pdf_page, vals, status, note=""):
        rows.append({
            "reference_year": year,
            "aggregation_level": "national_coal",
            "source_organization": "DGMS" if source.startswith("DGMS") else "Ministry of Coal / Parliament",
            "source_document": source,
            "source_url": source_url,
            "local_source_path": "",
            "source_table": table,
            "printed_page": printed_page,
            "pdf_page_1_based": pdf_page,
            "reporting_period": "calendar year",
            "fatal_accidents": vals[0],
            "fatalities": vals[1],
            "serious_accidents": vals[2],
            "serious_injuries": vals[3],
            "fatality_rate_per_1000_employed": "",
            "serious_injury_rate_per_1000_employed": "",
            "fatality_rate_per_100000_manshifts": "",
            "fatality_rate_per_million_tonnes": "",
            "reporting_status": status,
            "verification_status": "directly checked in official searchable PDF text; page image not independently rendered in this task",
            "notes": note,
        })

    dgms05 = "https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2005.pdf"
    # Annual values shown in DGMS Annual Report 2005, Tables 17 and 18.
    fatal05 = {
        1991:(138,143), 1992:(165,183), 1993:(156,176), 1994:(156,241),
        1995:(137,219), 1996:(131,146), 1997:(143,165), 1998:(128,146),
        1999:(127,138), 2000:(117,144), 2001:(105,141), 2002:(81,97),
        2003:(83,113), 2004:(87,96), 2005:(99,120),
    }
    serious05 = {
        1990:(893,983), 1991:(803,854), 1992:(810,894), 1993:(854,903),
        1994:(717,775), 1995:(757,813), 1996:(677,723), 1997:(678,726),
        1998:(523,560), 1999:(595,650), 2000:(661,707), 2001:(667,720),
        2002:(629,665), 2003:(563,590), 2004:(962,991), 2005:(985,1017),
    }
    for y in sorted(set(fatal05) | set(serious05)):
        f = fatal05.get(y, ("", "")); s = serious05.get(y, ("", ""))
        add(y, "DGMS Annual Report 2005", dgms05, "Tables 17 and 18", "12-13", "13-14",
            (f[0], f[1], s[0], s[1]), "2005 provisional; earlier entries as table reports",
            "The source marks 2005* provisional. Blank cells mean the corresponding fatal series does not include 1990 in Table 17.")

    dgms11 = "https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2011636047836071159547-11.pdf"
    fatal11 = {
        2001:(105,141), 2002:(81,97), 2003:(83,113), 2004:(87,96),
        2005:(96,117), 2006:(78,137), 2007:(76,78), 2008:(80,93),
        2009:(83,93), 2010:(97,118), 2011:(65,67),
    }
    serious11 = {
        2001:(667,720), 2002:(629,665), 2003:(563,590), 2004:(962,991),
        2005:(1106,1138), 2006:(861,891), 2007:(923,951), 2008:(686,709),
        2009:(636,660), 2010:(480,511), 2011:(486,508),
    }
    for y in sorted(set(fatal11) | set(serious11)):
        f, s = fatal11.get(y, ("", "")), serious11.get(y, ("", ""))
        add(y, "DGMS Annual Report 2011", dgms11, "Tables 17 and 18", "10-11", "11-12",
            (f[0], f[1], s[0], s[1]), "2011 provisional; other years as reported",
            "A separate source vintage is retained for all overlapping years; 2005 values conflict with DGMS Annual Report 2005.")

    dgms24 = "https://dgms.gov.in/writereaddata/UploadFile/AR_2024_Final_16122025.pdf"
    vals24 = {
        2020:(48,53,117,138), 2021:(43,51,186,193), 2022:(24,28,181,190),
        2023:(38,41,117,130), 2024:(38,49,119,126),
    }
    for y, v in vals24.items():
        add(y, "DGMS Annual Report 2024", dgms24, "Tables 20 and 21", "21-22", "22-23", v,
            "2024 provisional; 2020-2023 as reported in 2024 vintage",
            "Serious-injury count includes persons seriously injured during fatal accidents; parentheses in source are people, not accidents.")

    # DGMS AR 2024 Table 19 supplies annual fatal/serious accident counts and rates from 2011-2024.
    # Keep it as a separate source row from Tables 17/18/20/21 and later Parliament vintages.
    table19 = {
        2011:(65,.18,533,1.52), 2012:(79,.23,536,1.53), 2013:(77,.23,456,1.31),
        2014:(59,.17,379,1.11), 2015:(54,.16,302,.93), 2016:(67,.28,269,.82),
        2017:(56,.18,266,.80), 2018:(49,.18,265,.82), 2019:(51,.16,193,.60),
        2020:(48,.16,117,.41), 2021:(43,.15,186,.57), 2022:(24,.08,181,.56),
        2023:(38,.12,117,.38), 2024:(38,.14,119,.37),
    }
    for y, (fa, fr, sa, sr) in table19.items():
        add(y,"DGMS Annual Report 2024",dgms24,"Table 19","20","21",
            (fa,"",sa,""),"2024 provisional; earlier years as reported in 2024 vintage",
            "Table 19 reports rates in parentheses, not fatalities/injury counts. Rates are in persons per 1,000 employed as titled.")
        rows[-1]["fatality_rate_per_1000_employed"] = fr
        rows[-1]["serious_injury_rate_per_1000_employed"] = sr

    rs99 = "https://sansad.in/getFile/annex/270/AS99_AZkXv8.pdf?source=pqars"
    for y, v in {2022:(24,28,181,""), 2023:(38,41,117,""), 2024:(38,49,119,""), 2025:(44,54,118,"")}.items():
        add(y, "Rajya Sabha Starred Question 99, answered 09-02-2026", rs99,
            "Statement (annual totals)", "not printed in extracted view", "1", v,
            "2025 provisional; prior years as stated in answer",
            "Source does not publish serious-injury totals in this annual table.")
    return rows


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    # A: retain each official national source vintage as a separate observation.
    nat = official_national_rows()
    nat_fields = list(nat[0])
    write_csv(OUT / "A_national_coal_safety_source_observations.csv", nat_fields, nat)

    # B: candidate subsidiary panel, excluding CIL aggregate rows.
    src_b = ROOT / "indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_reconciled_1999_2025_v2.csv"
    subs = [r for r in read_csv(src_b) if r.get("entity_level", "").lower().startswith("subsidiary") and r.get("entity_name", "").upper() != "CIL"]
    b_fields = list(subs[0])
    write_csv(OUT / "B_cil_subsidiary_candidate_1999_2025.csv", b_fields, subs)
    shutil.copy2(ROOT / "indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_source_observations_v2.csv",
                 OUT / "B_subsidiary_source_observations_1999_2025.csv")
    shutil.copy2(ROOT / "indian_coal_safety_data/historical_company_safety/expansion_1999_2025/source_discrepancy_and_revision_ledger_v2.csv",
                 OUT / "B_source_discrepancy_and_revision_ledger.csv")

    # C: byte-preserving copy of already extracted official mine-wise candidate.
    src_c = ROOT / "indian_coal_safety_data/mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv"
    shutil.copy2(src_c, OUT / "C_mine_year_accident_candidate_2020_2024.csv")

    # D1: fiscal-year production remains a separate entity/period table.
    src_d = ROOT / "indian_coal_safety_data/expanded_collection/coal_production_by_entity_year.csv"
    shutil.copy2(src_d, OUT / "D1_company_fiscal_year_production_candidate_2018_19_2024_25.csv")

    # D2: direct table transcription from DGMS AR 2024 Table 15; sparse benchmark years, not annual continuity.
    points = [
        (1951,178,30199,36,4784,138,352,34983,0.35),
        (1961,230,44887,60,10822,121,411,55709,0.45),
        (1971,228,58552,43,17090,111,382,75642,0.67),
        (1981,302,76205,55,51120,156,513,127325,0.81),
        (1991,316,70731,67,167206,171,554,237757,1.40),
        (2001,239,64134,69,277379,130,438,341513,2.51),
        (2011,178,69032,86,538240,102,366,607272,5.15),
        (2021,90,31340,129,829962,59,277,861302,7.30),
        (2022,85,33100,134,915316,61,281,948417,8.04),
        (2023,80,32762,148,1015955,56,284,1048717,8.89),
        (2024,75,30310,147,1091576,60,282,1121886,9.51),
    ]
    ops = []
    for y,bge,bgo,oce,oco,age,te,to,opm in points:
        ops.append({"reference_year":y,"aggregation_level":"national coal","belowground_average_daily_employment_thousands":bge,
                    "belowground_output_thousand_tonnes":bgo,"opencast_average_daily_employment_thousands":oce,
                    "opencast_output_thousand_tonnes":oco,"aboveground_average_daily_employment_thousands":age,
                    "total_average_daily_employment_thousands":te,"total_output_thousand_tonnes":to,
                    "output_per_manshift_tonnes":opm,"source_document":"DGMS Annual Report 2024",
                    "source_table":"Table 15","printed_page":17,"pdf_page_1_based":18,
                    "source_url":"https://dgms.gov.in/writereaddata/UploadFile/AR_2024_Final_16122025.pdf",
                    "reporting_status":"2024 provisional; earlier years as reported in 2024 vintage",
                    "verification_status":"directly checked in official searchable PDF text; page image not independently rendered in this task",
                    "notes":"Sparse benchmark-year series, not annual coverage; employment and output units are as printed in Table 15."})
    write_csv(OUT / "D2_dgms_national_employment_production_benchmarks.csv", list(ops[0]), ops)

    mine_counts = [
        {"reference_year":2024,"company_or_group":"Coal India Limited","belowground_mines":165,"opencast_mines":172,"both_mines":38,"total_operating_mines":375,"production_million_tonnes":821.92},
        {"reference_year":2024,"company_or_group":"Singareni Collieries Company Limited","belowground_mines":27,"opencast_mines":23,"both_mines":2,"total_operating_mines":52,"production_million_tonnes":65.48},
        {"reference_year":2024,"company_or_group":"Others","belowground_mines":29,"opencast_mines":78,"both_mines":8,"total_operating_mines":115,"production_million_tonnes":234.36},
        {"reference_year":2024,"company_or_group":"TOTAL","belowground_mines":221,"opencast_mines":273,"both_mines":48,"total_operating_mines":542,"production_million_tonnes":1121.76},
    ]
    for r in mine_counts:
        r.update({"aggregation_level":"company/group aggregate","source_document":"DGMS Annual Report 2024","source_table":"Table 13",
                  "printed_page":16,"pdf_page_1_based":17,"source_url":"https://dgms.gov.in/writereaddata/UploadFile/AR_2024_Final_16122025.pdf",
                  "reporting_status":"provisional","notes":"Company/group counts only; no named mine roster."})
    write_csv(OUT/"D3_operating_mine_counts_and_production_2024.csv",list(mine_counts[0]),mine_counts)
    shutil.copy2(ROOT/"indian_coal_safety_data/expanded_collection/star_rating_mine_level.csv",
                 OUT/"D4_star_rating_raw_mine_candidate.csv")

    # Inventory: distinct source families and actual local candidates, with gaps stated rather than assumed.
    inventory = []
    def inv(title, authority, url, local, pub, years, level, measures, status, extract, verify, notes):
        inventory.append({"source_title":title,"issuing_authority":authority,"official_source_url":url,
            "local_file_path":local,"publication_year":pub,"accident_or_reference_years":years,
            "observation_level":level,"measures_or_fields":measures,"reporting_status":status,
            "extraction_status":extract,"verification_status":verify,"known_gaps_or_notes":notes})
    catalog="https://www.dgms.gov.in/UserView/index?mid=1651"
    for y in range(2005,2015):
        title=f"DGMS Annual Report {y}"
        url={2005:"https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2005.pdf",
             2011:"https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2011636047836071159547-11.pdf",
             2014:catalog}.get(y,catalog)
        local="indian_coal_safety_data/historical_expansion_20261026/DGMS_AR_2024.pdf" if False else ""
        inv(title,"Directorate General of Mines Safety",url,local,y,
            "annual report covers its stated reporting year; exact table-year span varies by table and requires per-report inspection",
            "national coal; company/owner tables may appear in selected years; fatal-event narratives in some reports",
            "fatal accidents, fatalities, serious accidents, serious injuries, rates, employment/output or event details where tabled",
            "latest-year values often provisional; source-specific", "catalogue-listed; only 2005, 2011 and 2014/2024 report pages examined in this task",
            "report-level source availability verified; not every year/table cell independently inspected",
            "DGMS catalogue lists 2005-2014 reports; reports are not a guaranteed homogeneous annual panel. Downloaded files were not added.")
    inv("DGMS Annual Report 2024","DGMS","https://dgms.gov.in/writereaddata/UploadFile/AR_2024_Final_16122025.pdf","",2024,
        "Tables 17-21: annual series vary by measure; Table 19 fatal/serious counts 2011-2024; Table 15 sparse benchmarks 1951-2024",
        "national coal; company/owner tables elsewhere in report; mine-level event narratives",
        "fatal/serious accidents, fatalities/injuries/rates, causes/places; operating mine counts, production, average daily employment, output per man-shift",
        "2024 provisional", "PDF text inspected; selected tables directly transcribed to candidates",
        "textually verified for cited tables; no page-image check in this task",
        "Table 15 is sparse benchmark years, not a continuous annual workforce series. Table 20/21 serious-injury count includes fatal-event injuries.")
    moc_catalog="https://coal.gov.in/index.php/public-information/reports/annual-reports/annual-report-2025-26"
    for start in range(2009,2026):
        end=str((start+1)%100).zfill(2)
        fy=f"{start}-{end}"
        candidates=[ROOT/f"indian_coal_safety_data/expanded_collection/downloads/MoC_AR_{fy}_safety_ch8_0.pdf",
                    ROOT/f"indian_coal_safety_data/expanded_collection/downloads/MoC_AR_{fy}_safety_ch8_1.pdf"]
        local="; ".join(str(p.relative_to(ROOT)) for p in candidates if p.exists())
        if start==2025:
            local="; ".join(str(p.relative_to(ROOT)) for p in [ROOT/"indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2025-26_safety_ch8_0.pdf",ROOT/"indian_coal_safety_data/expanded_collection/downloads/MoC_AR_2025-26_safety_ch8_1.pdf"] if p.exists())
        inv(f"Ministry of Coal Annual Report {fy} (Safety in Coal Mines chapter)","Ministry of Coal",moc_catalog,local,fy,
            "table-specific; usually calendar-year accident tables; 2025-26 safety table through November 2025",
            "CIL aggregate/subsidiary and selected other company; table-specific",
            "fatal accidents, fatalities, serious accidents, serious injuries, rates; production tables maintained separately",
            "report-specific; 2025 through November is partial",
            "local PDF chapter availability recorded in path; extracted tables available for selected years",
            "source-specific prior audits; individual cells not all independently rechecked in this task",
            "Often subject to DGMS reconciliation. Preserve each report vintage; financial-year title does not mean accident table is fiscal-year data.")
    inv("Lok Sabha Starred Question 181, Accidents in Coal Mines (12 Mar 2025)","Lok Sabha",
        "https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals",
        "indian_coal_safety_data/mine_level/raw/lok_sabha_q181_coal_mine_accidents_20261026.pdf",2025,
        "2020-2024","mine-year reported rows; state headings","fatal accidents, fatalities, serious injuries linked to fatal accidents, serious accidents, serious injuries linked to serious accidents; mine/state/year",
        "2024 provisional","502-row extraction exists","prior report documents 502/502 rows and 2,510 measure cells visually checked; totals reconcile",
        "No complete operating-mine roster; omitted mines remain unknown, not zero. Ten mine-name review flags remain.")
    inv("Rajya Sabha Starred Question 99, Accidents in Coal Mines (09 Feb 2026)","Rajya Sabha",
        "https://sansad.in/getFile/annex/270/AS99_AZkXv8.pdf?source=pqars","",2026,"2022-2025",
        "national coal","fatal accidents, fatalities, serious accidents; event causes in Annexure I",
        "2025 provisional","official searchable PDF text checked; totals included in candidate A",
        "directly text-checked; no local PDF/page-image QA","No annual serious-injury total; 2025 is provisional.")
    inv("DGMS SANKET: Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016-2022","DGMS",
        "https://www.dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf","indian_coal_safety_data/DGMS_SANKET_2024.pdf",2024,
        "2016-2022 trend and event analyses","national/coal-wide trend and selected fatal events",
        "fatal and serious accidents, fatalities/injuries, causes and case narratives","varies by chapter/source data",
        "PDF present and extracted tables exist","prior source audit; not all pages rechecked here",
        "Narratives are event-focused, not a complete mine-year roster; check labels and table definitions before extracting.")
    inv("Coal production by entity and fiscal year","Ministry of Coal annual report chapters / official source tables",
        "https://coal.gov.in/index.php/public-information/reports/annual-reports/annual-report-2025-26",
        "indian_coal_safety_data/expanded_collection/coal_production_by_entity_year.csv",2026,
        "FY 2018-19 to FY 2024-25","company/subsidiary/CIL/SCCL/national as listed",
        "coal production (million tonnes)","annual actuals as table labels; entity/source vintage varies",
        "77 rows copied as a separate table","prior project validation report reports no duplicate entity-FY keys/missing values; raw-source spot-checking limited",
        "Financial-year production cannot be silently joined to calendar-year safety outcomes; aggregate entities overlap subsidiaries.")
    inv("Star Rating results / mine-level safety and operating indicators (2018-19, 2019-20, 2022-23, 2023-24, 2024-25)","Ministry of Coal / Coal Controller Organization",
        "https://coalcontroller.gov.in/results","indian_coal_safety_data/expanded_collection/star_rating_mine_level.csv; indian_coal_safety_data/expanded_collection/downloads/StarRating_2018-19.pdf; indian_coal_safety_data/expanded_collection/downloads/StarRating_2019-20.pdf; indian_coal_safety_data/expanded_collection/downloads/StarRating_2022-23.pdf; indian_coal_safety_data/expanded_collection/downloads/StarRating_2023-24.pdf; indian_coal_safety_data/expanded_collection/downloads/StarRating_2024-25.pdf",2025,
        "2018-19, 2019-20, 2022-23, 2023-24, 2024-25","mine-level scoring / raw extracted table rows",
        "star rating and source-table indicators; row schema in project file is raw_data text, not normalized variables",
        "period-specific","1,099 extracted raw rows copied as-is to candidate; uneven year coverage",
        "not independently source-rechecked in this task","Does not constitute an annual accident outcome series or complete mine roster; parse and verify each underlying result-year table before modeling.")
    inv("Coal India Limited public production portal","Coal India Limited",
        "https://apps.coalindia.in/ords/f?p=139:1","",2026,"historical portal years shown; current view dynamic",
        "CIL/company and subsidiary production","coal production, overburden, dispatch; portal appears to expose latest-five-year views",
        "dynamic current portal","not extracted","not independently saved or stabilized",
        "Use only after retrieval timestamp, query parameters and a stable export are recorded; not used in candidate tables.")
    inv("Coal India Limited Annual Reports","Coal India Limited","https://www.coalindia.in/","", "varies",
        "not systematically inventoried in this task","company and subsidiary; mine-specific detail varies",
        "production, workforce and safety narrative/statistics in selected reports","report-specific",
        "source lead only","not inspected for this audit","Use as an additional source vintage, not as automatic correction of DGMS or Ministry figures.")

    inv_fields=list(inventory[0])
    write_csv(OUT/"official_indian_source_inventory.csv", inv_fields, inventory)

    # Basic validation summary.
    keydups = len(subs)-len({(r["reporting_year"],r["entity_name"]) for r in subs})
    years=sorted({int(r["reporting_year"]) for r in subs})
    mine=read_csv(OUT/"C_mine_year_accident_candidate_2020_2024.csv")
    prods=read_csv(OUT/"D1_company_fiscal_year_production_candidate_2018_19_2024_25.csv")
    with (OUT/"expansion_validation_summary.txt").open("w",encoding="utf-8") as f:
        f.write(f"B rows={len(subs)}; years={min(years)}-{max(years)}; entities={len({r['entity_name'] for r in subs})}; duplicate subsidiary-year keys={keydups}; CIL aggregate excluded.\n")
        f.write(f"C rows={len(mine)}; years={min(int(r['year']) for r in mine)}-{max(int(r['year']) for r in mine)}; mine/state/year candidate key duplicates={len(mine)-len({(r['state'].casefold(),r['year'],r['mine_name'].casefold()) for r in mine})}; copied without transformation.\n")
        f.write(f"D1 rows={len(prods)}; fiscal years={min(r['fiscal_year'] for r in prods)}-{max(r['fiscal_year'] for r in prods)}; copied without transformation.\n")
        f.write(f"A source observations={len(nat)}; source-version duplicates intentionally retained; 2025 is provisional and serious injuries unavailable in Q99.\n")
        ay=sorted({int(r["reference_year"]) for r in nat})
        f.write(f"A national source-year envelope={min(ay)}-{max(ay)}; unique years present={len(ay)}; years without any candidate source row={sorted(set(range(min(ay),max(ay)+1))-set(ay))}.\n")
        obs=read_csv(OUT/"B_subsidiary_source_observations_1999_2025.csv")
        f.write(f"B source-observation ledger rows={len(obs)}; includes aggregate rows and competing source vintages; do not use it as a one-row-per-entity-year panel.\n")
        gaps=sorted(set(range(1999,2026))-set(years))
        f.write(f"B candidate year gaps={gaps}; rows have explicit statuses/limitations; no missing row was filled.\n")
        f.write("No model was trained. No existing source file was modified.\n")


if __name__ == "__main__":
    build()

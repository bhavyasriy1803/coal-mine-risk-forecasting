"""Extract CIL-subsidiary tables from DGMS SANKET 2016-2022 and cross-check them.

Source: DGMS, "SANKET: Statistical Analysis & Numbers - Key Evaluation of Trends in
Coal Mine Accidents 2016-2022" (Ministry of Labour & Employment, 2024), local copy
subsidiary_source_verification_2017_2019_20261027/sources/DGMS_SANKET_Coal_Accidents_2016-2022.pdf.

For each year it reads:
  X.2  company-wise accidents, persons killed / seriously injured (same layout as
       Statistics of Mines Vol. I Statement 5.7a)
  X.5  cause-wise fatal accidents by company (TOTAL row + killed/injured row)
  X.6  cause-wise serious accidents by company (TOTAL row + seriously injured row)
plus the national 2013-2022 decadal series (PDF pp. 19-20).

Values are copied as printed. Entities absent from X.2 are recorded as not listed,
never zero; the explicit zeros printed in X.5/X.6 are recorded separately.
Nothing here changes any target table.

Needs pdfplumber (not in the project venv); run read-only with the Antigravity venv:
  ~/.gemini/antigravity-ide/scratch/coal-mine-safety-risk-forecasting/venv/bin/python -I \
      indian_coal_safety_data/sanket_2016_2022_extraction_20261028/extract_sanket.py
"""
from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

import pdfplumber

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
REL = "subsidiary_source_verification_2017_2019_20261027/sources/DGMS_SANKET_Coal_Accidents_2016-2022.pdf"
PDF = INDIA / REL
URL = "https://dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf"
SUBS = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]
CAUSE_COLS = SUBS + ["CIL", "SCCL", "IISCO", "NLC", "TISCO", "OTHERS", "TOTAL"]
# year -> (statement number prefix, PDF page of X.2, X.5, X.6)
PAGES = {2016: (3, 42, 46, 47), 2017: (4, 88, 92, 93), 2018: (5, 127, 131, 132), 2019: (6, 166, 170, 171),
         2020: (7, 203, 207, 208), 2021: (8, 240, 244, 245), 2022: (9, 277, 281, 282)}
X2_FIELDS = ["fatal_accidents", "serious_accidents",
             "killed_bg_male", "killed_oc_male", "killed_oc_female", "killed_ag_male", "killed_ag_female", "killed_total",
             "seriously_injured_bg_male", "seriously_injured_oc_male", "seriously_injured_oc_female",
             "seriously_injured_ag_male", "seriously_injured_ag_female", "seriously_injured_total"]


def _lines(page) -> list[str]:
    text = re.sub(r"\(cid:(\d+)\)", lambda m: chr(int(m.group(1)) + 29), page.extract_text() or "")
    return [l.strip() for l in text.split("\n") if l.strip()]


def _title_year(lines: list[str]) -> int | None:
    m = re.search(r"companies in (\d{4})", " ".join(lines[:3]))
    return int(m.group(1)) if m else None


def company_table(pdf, page: int, year: int):
    lines = _lines(pdf.pages[page - 1])
    if _title_year(lines) != year:
        raise ValueError(f"p{page}: title year {_title_year(lines)} != {year}")
    rows, cil = {}, None
    for l in lines:
        tok = l.split()
        if tok and tok[0] in SUBS and tok[0] not in rows:
            if len(tok) != 15:
                raise ValueError(f"p{page}: {tok[0]} has {len(tok) - 1} values")
            rows[tok[0]] = [int(v) for v in tok[1:]]
        elif l.startswith("TOTAL : CIL"):
            cil = [int(v) for v in l.split()[3:]]
    return rows, cil


def cause_totals(pdf, page: int, year: int):
    """TOTAL row and the persons row printed under it, per company column."""
    for n in (page, page + 1):
        lines = _lines(pdf.pages[n - 1])
        for i, l in enumerate(lines):
            if l.startswith("TOTAL "):
                total = [int(v) for v in l.split()[1:]]
                persons = lines[i + 1].split(":", 1)[1].split()
                if len(total) != len(CAUSE_COLS) or len(persons) != len(CAUSE_COLS):
                    raise ValueError(f"p{n}: unexpected cause-table width")
                return n, dict(zip(CAUSE_COLS, total)), dict(zip(CAUSE_COLS, persons))
    raise ValueError(f"p{page}: TOTAL row not found")


def national_series(pdf) -> dict[int, dict]:
    out = {}
    for page, keys in ((19, ("fatal_accidents", "fatalities")), (20, ("serious_accidents", "seriously_injured"))):
        for l in _lines(pdf.pages[page - 1]):
            m = re.match(r"^(20(?:1[3-9]|2[0-2]))\s+(\d+)\s+(\d+)\s+[\d.]+$", l)
            if m:
                out.setdefault(int(m.group(1)), {})[keys[0]] = int(m.group(2))
                out[int(m.group(1))][keys[1]] = int(m.group(3))
    return out


def run() -> None:
    pdf = pdfplumber.open(PDF)
    cells, checks, notes = [], [], []

    def check(year, ent, what, lhs, rhs):
        checks.append([year, ent, what, lhs, rhs, "pass" if lhs == rhs else "FAIL"])

    for year, (sno, p2, p5, p6) in PAGES.items():
        rows, cil = company_table(pdf, p2, year)
        p5n, fat_tot, fat_persons = cause_totals(pdf, p5, year)
        p6n, ser_tot, ser_persons = cause_totals(pdf, p6, year)
        for ent in SUBS:
            if ent not in rows:
                cells.append([year, ent, f"{sno}.2", "", "", "entity_not_listed", p2])
                notes.append(f"{year} {ent}: not listed in Statement {sno}.2; Statement {sno}.5 prints fatal={fat_tot[ent]}, "
                             f"Statement {sno}.6 prints serious={ser_tot[ent]} (explicit cause-table values)")
                continue
            vals = dict(zip(X2_FIELDS, rows[ent]))
            cells += [[year, ent, f"{sno}.2", f, v, "numeric_value", p2] for f, v in vals.items()]
            killed_fat, inj_fat = (int(x) for x in fat_persons[ent].split("-"))
            check(year, ent, "killed parts = killed total", sum(rows[ent][2:7]), vals["killed_total"])
            check(year, ent, "injured parts = injured total", sum(rows[ent][8:13]), vals["seriously_injured_total"])
            check(year, ent, f"{sno}.2 fatal accidents = {sno}.5 TOTAL", vals["fatal_accidents"], fat_tot[ent])
            check(year, ent, f"{sno}.2 killed = {sno}.5 killed", vals["killed_total"], killed_fat)
            check(year, ent, f"{sno}.2 serious accidents = {sno}.6 TOTAL", vals["serious_accidents"], ser_tot[ent])
            check(year, ent, f"{sno}.2 injured = {sno}.6 injured + {sno}.5 injured in fatal",
                  vals["seriously_injured_total"], int(ser_persons[ent]) + inj_fat)
        if cil is not None:
            listed = [rows[e] for e in SUBS if e in rows]
            for j, f in enumerate(X2_FIELDS):
                check(year, "CIL", f"sum of subsidiaries = TOTAL : CIL ({f})", sum(r[j] for r in listed), cil[j])
        cells += [[year, ent, f"{sno}.5", "fatal_accidents_cause_table_total", fat_tot[ent], "numeric_value", p5n] for ent in SUBS]
        cells += [[year, ent, f"{sno}.6", "serious_accidents_cause_table_total", ser_tot[ent], "numeric_value", p6n] for ent in SUBS]

    nat = national_series(pdf)
    with open(HERE / "sanket_source_cells_2016_2022.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["reference_year", "entity_name", "statement", "field", "value_as_printed", "value_representation", "pdf_page"])
        w.writerows(cells)
    with open(HERE / "sanket_cross_checks.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["reference_year", "entity_name", "check", "lhs", "rhs", "result"])
        w.writerows(checks)
    with open(HERE / "sanket_national_2013_2022.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["reference_year", "fatal_accidents", "fatalities", "serious_accidents", "seriously_injured", "pdf_pages"])
        for y in sorted(nat):
            w.writerow([y, nat[y]["fatal_accidents"], nat[y]["fatalities"], nat[y]["serious_accidents"], nat[y]["seriously_injured"], "19-20"])
    with open(HERE / "sanket_source_manifest.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["local_path", "source_url", "sha256", "bytes", "pdf_pages"])
        w.writerow([f"indian_coal_safety_data/{REL}", URL, hashlib.sha256(PDF.read_bytes()).hexdigest(),
                    PDF.stat().st_size, len(pdf.pages)])
    (HERE / "sanket_extraction_notes.txt").write_text("\n".join(notes) + "\n")

    fails = [c for c in checks if c[-1] != "pass"]
    print(f"{len(cells)} cells; {len(checks)} cross-checks, {len(fails)} failed; national years {sorted(nat)}")
    for c in fails:
        print("  FAIL", c)
    print("\n".join(notes))


if __name__ == "__main__":
    run()

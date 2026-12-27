"""Extract DGMS SANKET 2016-2022 cause-wise accident tables (Statements X.5 and X.6).

X.5: cause-wise number of FATAL accidents by company, with persons killed / seriously injured.
X.6: cause-wise number of SERIOUS accidents by company, with persons seriously injured.
Causes are DGMS's classification from its enquiry into each accident. Rows are read
as printed; cause names are taken from the table, not assumed. Each table is
checked: causes sum to TOTAL, places (below ground / opencast / above ground) sum
to TOTAL, the eight CIL subsidiaries sum to the CIL column, and company columns
sum to the TOTAL column.

Needs pdfplumber; run read-only with the Antigravity venv, like extract_sanket.py:
  ~/.gemini/antigravity-ide/scratch/coal-mine-safety-risk-forecasting/venv/bin/python -I \
      indian_coal_safety_data/sanket_2016_2022_extraction_20261028/extract_sanket_causes.py
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

import pdfplumber

HERE = Path(__file__).resolve().parent
PDF = HERE.parent / "subsidiary_source_verification_2017_2019_20261027/sources/DGMS_SANKET_Coal_Accidents_2016-2022.pdf"
COLS = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL", "CIL", "SCCL", "IISCO", "NLC", "TISCO", "OTHERS", "TOTAL"]
SUBS = COLS[:8]
NON_CIL = ["SCCL", "IISCO", "NLC", "TISCO", "OTHERS"]
PLACES = {"Belowground", "Opencast", "Aboveground"}
# year -> (statement prefix, PDF page of X.5, PDF page of X.6)
PAGES = {2016: (3, 46, 47), 2017: (4, 92, 93), 2018: (5, 131, 132), 2019: (6, 170, 171),
         2020: (7, 207, 208), 2021: (8, 244, 245), 2022: (9, 281, 282)}
ROW = re.compile(r"^(?P<label>[A-Za-z][A-Za-z ,&()/.\-]*?)\s+(?P<vals>(?:\d+\s+){14}\d+)$")


def _lines(page) -> list[str]:
    text = re.sub(r"\(cid:(\d+)\)", lambda m: chr(int(m.group(1)) + 29), page.extract_text() or "")
    return [l.strip() for l in text.split("\n") if l.strip()]


def parse_table(pdf, page: int, kind: str, year: int) -> list[dict]:
    lines = _lines(pdf.pages[page - 1])
    if str(year) not in " ".join(lines[:3]):
        raise ValueError(f"p{page}: year {year} not in title")
    rows, i = [], 0
    while i < len(lines):
        m = ROW.match(lines[i])
        if not m:
            i += 1
            continue
        label, vals = m.group("label").strip(), [int(v) for v in m.group("vals").split()]
        persons = lines[i + 1].split(":", 1)[1].split() if i + 1 < len(lines) and ":" in lines[i + 1] else None
        if persons is None or len(persons) != len(COLS):
            raise ValueError(f"p{page}: no persons row under '{label}'")
        row_type = "total" if label == "TOTAL" else "place" if label in PLACES else "cause"
        for c, v, pr in zip(COLS, vals, persons):
            killed, injured = (pr.split("-") + [None])[:2] if kind == "fatal" else (None, pr)
            rows.append({"reference_year": year, "table": kind, "statement": "", "pdf_page": page, "row_type": row_type,
                         "label": label, "company": c, "accidents": v,
                         "persons_killed": None if killed is None else int(killed),
                         "persons_seriously_injured": int(injured)})
        i += 2
        if label == "TOTAL":
            break
    if not any(r["row_type"] == "total" for r in rows):
        raise ValueError(f"p{page}: TOTAL row not found")
    return rows


def checks(rows: list[dict]) -> list[list]:
    out = []
    by = {}
    for r in rows:
        by.setdefault((r["reference_year"], r["table"]), []).append(r)
    for (year, kind), rs in by.items():
        for c in COLS:
            col = [r for r in rs if r["company"] == c]
            total = sum(r["accidents"] for r in col if r["row_type"] == "total")
            out.append([year, kind, c, "causes sum to TOTAL", sum(r["accidents"] for r in col if r["row_type"] == "cause"), total])
            out.append([year, kind, c, "places sum to TOTAL", sum(r["accidents"] for r in col if r["row_type"] == "place"), total])
        for label in {r["label"] for r in rs}:
            row = {r["company"]: r["accidents"] for r in rs if r["label"] == label}
            out.append([year, kind, label, "subsidiaries sum to CIL", sum(row[s] for s in SUBS), row["CIL"]])
            out.append([year, kind, label, "companies sum to TOTAL column", row["CIL"] + sum(row[s] for s in NON_CIL), row["TOTAL"]])
    return [c + ["pass" if c[4] == c[5] else "FAIL"] for c in out]


def run() -> None:
    pdf = pdfplumber.open(PDF)
    rows = []
    for year, (sno, p5, p6) in PAGES.items():
        for kind, page, stmt in (("fatal", p5, f"{sno}.5"), ("serious", p6, f"{sno}.6")):
            for r in parse_table(pdf, page, kind, year):
                r["statement"] = stmt
                rows.append(r)
    chk = checks(rows)
    fields = list(rows[0])
    with open(HERE / "sanket_cause_tables_2016_2022.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    with open(HERE / "sanket_cause_table_checks.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["reference_year", "table", "column_or_row", "check", "computed", "printed", "result"])
        w.writerows(chk)
    fails = [c for c in chk if c[-1] != "pass"]
    labels = sorted({(r["table"], r["label"]) for r in rows if r["row_type"] == "cause"})
    print(f"{len(rows)} cells; {len(chk)} checks, {len(fails)} failed")
    for c in fails[:20]:
        print("  FAIL", c)
    for t in ("fatal", "serious"):
        print(t, "causes:", [l for k, l in labels if k == t])


if __name__ == "__main__":
    run()

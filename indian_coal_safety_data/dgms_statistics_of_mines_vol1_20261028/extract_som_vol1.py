"""Extract CIL-subsidiary rows from DGMS Statistics of Mines in India, Vol. I (Coal), 2010-2015.

Source cells are copied as printed. Dashes stay dashes; entities absent from
a statement are recorded as not listed, never as zero. The only transformation
is decoding the 2012 PDF's shifted glyph codes ("(cid:n)" -> chr(n + 29)),
which is a font-encoding artefact, not a value change.

Each row is checked against the table's own printed totals (e.g. below-ground +
opencast + above-ground = total). Dashes count as 0 inside those checks only.

Needs pdfplumber, which the project venv does not have; run with the
Antigravity venv (read-only use), from outside the sources folder:
  ~/.gemini/antigravity-ide/scratch/coal-mine-safety-risk-forecasting/venv/bin/python -I \
      indian_coal_safety_data/dgms_statistics_of_mines_vol1_20261028/extract_som_vol1.py
"""
from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

import pdfplumber

HERE = Path(__file__).resolve().parent
INDIA = HERE.parent
SUBS = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]
BASE_URL = "https://www.dgms.gov.in/writereaddata/UploadFile/"

VOLUMES = {
    2010: ("dgms_statistics_of_mines_vol1_20261028/sources/DGMS_SOM_Vol1_Coal_2010.pdf", "MERGED_COAL10.pdf"),
    2011: ("dgms_statistics_of_mines_vol1_20261028/sources/DGMS_SOM_Vol1_Coal_2011.pdf", "MERGED_COAL11.pdf"),
    2012: ("dgms_statistics_of_mines_vol1_20261028/sources/DGMS_SOM_Vol1_Coal_2012.pdf", "vol1_2012.pdf"),
    2013: ("dgms_statistics_of_mines_vol1_20261028/sources/DGMS_SOM_Vol1_Coal_2013.pdf", "vol1_2013.pdf"),
    2014: ("dgms_statistics_of_mines_vol1_20261028/sources/DGMS_SOM_Vol1_Coal_2014.pdf", "VOLUME-I-(COAL)%202014636129985100886136.pdf"),
    2015: ("subsidiary_source_verification_2013_2016_20261027/sources/DGMS_Statistics_of_Mines_Coal_2015.pdf", "Coal_2015.pdf"),
}

# (statement label as printed, PDF pages) per year; None = not published owner-wise in that edition.
PAGES = {
    "1.3":  {2010: [17], 2011: [17], 2012: [17], 2013: [17], 2014: [17], 2015: [16]},
    "1.5":  {2010: [20], 2011: [18], 2012: [22], 2013: [21], 2014: [20], 2015: [19]},
    "2.3":  {2010: [67], 2011: [65], 2012: [72], 2013: [67], 2014: [60], 2015: None},
    "5.7a": {2010: [123], 2011: [124], 2012: [125], 2013: [111], 2014: [99], 2015: [78]},
}

FIELDS = {
    "1.3": ["no_of_mines", "total_employment_incl_contract", "contract_employment",
            "bg_overmen_sirdars", "bg_miners_loaders", "bg_other_face_workers", "bg_total_incl_others",
            "oc_overmen_sirdars", "oc_miners_loaders", "oc_other_face_workers", "oc_total_incl_others",
            "ag_clerical_supervisory", "ag_others", "ag_total", "overall_men", "overall_women"],
    "1.5": ["manshifts_belowground", "manshifts_opencast", "manshifts_aboveground", "manshifts_total"],
    "2.3": ["gassy_deg_I_only", "gassy_deg_II_only", "gassy_deg_III_only", "gassy_deg_I_and_II",
            "gassy_deg_I_and_III", "gassy_deg_II_and_III", "gassy_deg_I_II_III", "gassy_bg_mines_total"],
    "5.7a": ["fatal_accidents", "serious_accidents",
             "killed_bg_male", "killed_oc_male", "killed_oc_female", "killed_ag_male", "killed_ag_female", "killed_total",
             "seriously_injured_bg_male", "seriously_injured_oc_male", "seriously_injured_oc_female",
             "seriously_injured_ag_male", "seriously_injured_ag_female", "seriously_injured_total"],
}
TITLES = {
    "1.3": "Average daily employment in coal mines, owner-wise",
    "1.5": "Manshifts worked in coal mines, owner-wise",
    "2.3": "Classification of below-ground mines by degree of gassy seams, owner-wise",
    "5.7a": "Number of accidents and place-wise casualties / seriously injured persons, company-wise",
}

# Identities printed tables must satisfy: (description, parts, total)
CHECKS = {
    "1.3": [("bg+oc+ag = total employment", ["bg_total_incl_others", "oc_total_incl_others", "ag_total"], "total_employment_incl_contract"),
            ("men+women = total employment", ["overall_men", "overall_women"], "total_employment_incl_contract"),
            ("ag clerical+others = ag total", ["ag_clerical_supervisory", "ag_others"], "ag_total")],
    "1.5": [("bg+oc+ag = total manshifts", ["manshifts_belowground", "manshifts_opencast", "manshifts_aboveground"], "manshifts_total")],
    "2.3": [("degree classes = total", FIELDS["2.3"][:7], "gassy_bg_mines_total")],
    "5.7a": [("killed parts = killed total", FIELDS["5.7a"][2:7], "killed_total"),
             ("injured parts = injured total", FIELDS["5.7a"][8:13], "seriously_injured_total")],
}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _decode(text: str) -> str:
    return re.sub(r"\(cid:(\d+)\)", lambda m: chr(int(m.group(1)) + 29), text)


def _num(token: str) -> int:
    return 0 if token == "--" else int(token)


def subsidiary_rows(pdf, pages: list[int], width: int) -> tuple[dict[str, list[str]], list[str]]:
    """First CIL-block row per subsidiary; later rows with a colliding owner code are reported, not used."""
    found, notes = {}, []
    for n in pages:
        for line in _decode(pdf.pages[n - 1].extract_text() or "").split("\n"):
            tok = line.split()
            if not tok or tok[0] not in SUBS:
                continue
            if tok[0] in found:
                notes.append(f"p{n}: second row printed as '{tok[0]}' ignored (owner-code collision): {' '.join(tok[1:])}")
                continue
            if len(tok) != width + 1:
                raise ValueError(f"p{n}: {tok[0]} has {len(tok) - 1} values, expected {width}")
            found[tok[0]] = tok[1:]
    return found, notes


def run() -> None:
    cells, checks, notes, manifest = [], [], [], []
    for year, (rel, remote) in VOLUMES.items():
        path = INDIA / rel
        pdf = pdfplumber.open(path)
        manifest.append({"reference_year": year, "local_path": f"indian_coal_safety_data/{rel}", "source_url": BASE_URL + remote,
                         "sha256": _sha256(path), "bytes": path.stat().st_size, "pdf_pages": len(pdf.pages)})
        for st, by_year in PAGES.items():
            pages = by_year[year]
            if pages is None:
                notes.append(f"{year} {st}: not published owner-wise in this edition (state/district only)")
                continue
            rows, collision = subsidiary_rows(pdf, pages, len(FIELDS[st]))
            notes += [f"{year} {st} {c}" for c in collision]
            for ent in SUBS:
                if ent not in rows:
                    cells.append([year, ent, st, TITLES[st], "", "", "entity_not_listed", pages[0], f"indian_coal_safety_data/{rel}"])
                    continue
                vals = dict(zip(FIELDS[st], rows[ent]))
                for field, v in vals.items():
                    cells.append([year, ent, st, TITLES[st], field, v, "dash_printed" if v == "--" else "numeric_value",
                                  pages[0], f"indian_coal_safety_data/{rel}"])
                for desc, parts, total in CHECKS[st]:
                    lhs, rhs = sum(_num(vals[p]) for p in parts), _num(vals[total])
                    checks.append([year, ent, st, desc, lhs, rhs, "pass" if lhs == rhs else "FAIL"])

    with open(HERE / "som_vol1_source_cells_2010_2015.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["reference_year", "entity_name", "statement", "statement_title", "field", "value_as_printed",
                    "value_representation", "pdf_page", "local_source_file"])
        w.writerows(cells)
    with open(HERE / "som_vol1_arithmetic_checks.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["reference_year", "entity_name", "statement", "identity", "sum_of_parts", "printed_total", "result"])
        w.writerows(checks)
    with open(HERE / "som_vol1_source_manifest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(manifest[0]))
        w.writeheader()
        w.writerows(manifest)
    (HERE / "som_vol1_extraction_notes.txt").write_text("\n".join(notes) + "\n")

    fails = [c for c in checks if c[-1] == "FAIL"]
    print(f"{len(cells)} source cells; {len(checks)} arithmetic checks, {len(fails)} failed")
    for c in fails:
        print("  FAIL", c)
    print("\n".join(notes))


if __name__ == "__main__":
    run()

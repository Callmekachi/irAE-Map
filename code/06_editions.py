#!/usr/bin/env python3
"""06_editions.py: split the full curation files into a public and a subscriber edition.

Plain-language note: the MedDRA MSSO (ticket 208801, 12 December 2026) confirmed
that irAE-Map may publish CTCAE v6.0 term names openly if no MedDRA codes or
hierarchy are included, and may share the FAERS reaction terms only with
verified MedDRA subscribers. This script takes the full review workbook (which
holds both) and writes:

  public edition (stays in this repository, CC BY 4.0)
    data/curation/irAE-Map_review.xlsx   no FAERS sheet; CTCAE rows keyed by term,
                                         no MedDRA LLT code, no MedDRA SOC
    data/curation/candidates_ctcae.csv   same rule
    data/curation/candidates_icd10cm.csv unchanged
    data/curation/candidate_summary.csv  FAERS rows removed
    data/curation/map_id_registry.csv    every map_id ever issued; the key of a
                                         subscriber-only row is left blank

  subscriber edition (written to --subscriber-dir; never committed here)
    data/curation/irAE-Map_review.xlsx   the full workbook, unchanged
    data/curation/candidates_*.csv       full candidate lists, including FAERS
    data/curation/map_id_registry.csv    with every key filled in

It changes no mapping decision. Run it only with the full workbook in place:

  python code/06_editions.py --full-workbook PATH --registry-from PATH_TO_RELEASED_TABLE \
      --subscriber-dir DIR
"""

import argparse
import shutil
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import write_review_workbook  # noqa: E402

CUR = ROOT / "data" / "curation"
FAERS = "FAERS MedDRA PT"


def registry(table: pd.DataFrame, public: bool) -> pd.DataFrame:
    key = table["term"].where(table["vocabulary"] != "ICD-10-CM FY2027", table["code"])
    reg = pd.DataFrame({"map_id": table["map_id"], "irae_category_id": table["irae_category_id"],
                        "vocabulary": table["vocabulary"], "key": key})
    if public:
        reg.loc[reg["vocabulary"] == FAERS, "key"] = ""
    return reg.sort_values("map_id")


def public_ctcae(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["source_id"] = df["source_term"]
    return df.drop(columns=[c for c in ("soc",) if c in df.columns])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full-workbook", required=True, type=Path)
    ap.add_argument("--full-candidates-dir", required=True, type=Path)
    ap.add_argument("--registry-from", required=True, type=Path, help="released full table (irae_map_v1.0.csv)")
    ap.add_argument("--subscriber-dir", required=True, type=Path)
    a = ap.parse_args()

    xl = pd.ExcelFile(a.full_workbook)
    if "FAERS" not in xl.sheet_names:
        raise SystemExit("This is not the full workbook (no FAERS sheet).")
    sheets = {s: pd.read_excel(xl, sheet_name=s, dtype=str).fillna("") for s in ("Categories", "CTCAE", "ICD-10-CM", "FAERS")}
    table = pd.read_csv(a.registry_from, dtype=str).fillna("")

    # ---- subscriber edition: full files, unchanged
    sub = a.subscriber_dir / "data" / "curation"
    sub.mkdir(parents=True, exist_ok=True)
    shutil.copy2(a.full_workbook, sub / "irAE-Map_review.xlsx")
    for f in ("candidates_ctcae.csv", "candidates_icd10cm.csv", "candidates_faers.csv", "candidate_summary.csv"):
        shutil.copy2(a.full_candidates_dir / f, sub / f)
    registry(table, public=False).to_csv(sub / "map_id_registry.csv", index=False)

    # ---- public edition
    parts = {"CTCAE": public_ctcae(sheets["CTCAE"]), "ICD-10-CM": sheets["ICD-10-CM"]}
    write_review_workbook.write(CUR / "irAE-Map_review.xlsx", sheets["Categories"], parts, None)
    public_ctcae(pd.read_csv(a.full_candidates_dir / "candidates_ctcae.csv", dtype=str).fillna("")) \
        .to_csv(CUR / "candidates_ctcae.csv", index=False)
    shutil.copy2(a.full_candidates_dir / "candidates_icd10cm.csv", CUR / "candidates_icd10cm.csv")
    summ = pd.read_csv(a.full_candidates_dir / "candidate_summary.csv", dtype=str)
    summ[summ["source"] != "FAERS"].to_csv(CUR / "candidate_summary.csv", index=False)
    (CUR / "candidates_faers.csv").unlink(missing_ok=True)
    registry(table, public=True).to_csv(CUR / "map_id_registry.csv", index=False)
    print("public and subscriber curation files written; no mapping decision changed")


if __name__ == "__main__":
    main()

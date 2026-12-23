#!/usr/bin/env python3
"""Cluster C162 Step 3: Deep Raw-Evidence Verification (0% FP Gate) on R1.

Inspects raw OOXML cell contexts (row/column headers, formulas, XML legends) for:
  - PMC12500850 (BJST_ORTHO, D6/D1)
  - PMC12808304 (SH9H_SJTU, D6)
  - PMC13376765 (SH9H_SJTU, D6/D1)
  - PMC13434305 (SH9H_SJTU, D6/D1)
  - PMC13408485 (WCHS_SCU, D1)
  - PMC13645793 (WCHS_SCU, D1)
  - PMC13187191 (WCHS_SCU, D2)
  - PMC13385907 (SH9H_SJTU, D2/D1)
  - PMC10938697 (WCHS_SCU, D11)
  - PMC12317061 (WCHS_SCU, D1)
  - PMC13039547 (SH9H_SJTU, ICLAC L-02 / L02)
Plus live PubMed esummary + Crossref updated-by check for all key papers!
"""

from __future__ import annotations

import json
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List

import openpyxl
import requests

WORK = Path.home() / "audit_C162_specialty_quartet"
MANIFEST = json.loads((WORK / "manifest_c162.json").read_text(encoding="utf-8"))
PAPER_MAP = {p["pmcid"]: p for h in MANIFEST["hubs"] for p in h["papers"]}


def dump_xlsx_rows(path: Path, sheet_name: str, rows: List[int], max_cols: int = 16) -> List[List[str]]:
    wb = openpyxl.load_workbook(str(path), data_only=True, read_only=True)
    if sheet_name not in wb.sheetnames:
        wb.close()
        return []
    ws = wb[sheet_name]
    out = []
    wanted = set(rows)
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=max(rows) + 1, max_col=max_cols, values_only=True), 1):
        if r_idx in wanted:
            out.append([f"R{r_idx}"] + ["" if v is None else str(v)[:28] for v in row])
    wb.close()
    return out


def dump_xlsx_formulas(path: Path, sheet_name: str, max_rows: int = 60, max_cols: int = 20) -> int:
    wb = openpyxl.load_workbook(str(path), data_only=False, read_only=True)
    if sheet_name not in wb.sheetnames:
        wb.close()
        return -1
    ws = wb[sheet_name]
    fc = 0
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=max_rows, max_col=max_cols, values_only=True), 1):
        for v in row:
            if isinstance(v, str) and v.startswith("="):
                fc += 1
    wb.close()
    return fc


def check_xml_iclac(pmcid: str, term: str = "L02") -> Dict[str, Any]:
    p = PAPER_MAP.get(pmcid)
    if not p or not p.get("xml_path"):
        return {}
    raw = Path(p["xml_path"]).read_text(encoding="utf-8", errors="replace")
    root = ET.fromstring(raw)
    body = root.find(".//body")
    body_txt = " ".join("".join(body.itertext()).split()) if body is not None else ""
    pat = re.compile(r"\bL[-\s]?02\b|\bHL[-\s]?7702\b", re.I)
    matches = []
    for m in pat.finditer(body_txt):
        s = max(0, m.start() - 100)
        e = min(len(body_txt), m.end() + 100)
        matches.append(body_txt[s:e])
    disc_pat = re.compile(r"\b(?:STR|short tandem repeat|ICLAC|Cellosaurus|misidentif\w*|cross[-\s]?contaminat\w*|HeLa\s+contaminat\w*)\b", re.I)
    discs = [body_txt[max(0, m.start()-80):min(len(body_txt), m.end()+80)] for m in disc_pat.finditer(body_txt)]
    return {
        "pmcid": pmcid,
        "pmid": p["pmid"],
        "doi": p["doi"],
        "title": p["title"],
        "last_author": p["last_author"],
        "last_author_affil": p["last_author_affil"],
        "n_inbody_matches": len(matches),
        "sample_contexts": matches[:8],
        "n_str_iclac_disclosures": len(discs),
        "disclosure_contexts": discs[:5],
    }


def check_live_status(pmid: str, doi: str) -> Dict[str, Any]:
    out = {"pmid": pmid, "doi": doi, "pubmed_pubtypes": [], "retracted_pubmed": False, "crossref_updated_by": []}
    try:
        if pmid:
            r = requests.get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
                params={"db": "pubmed", "id": pmid, "retmode": "json"},
                timeout=15,
            )
            if r.status_code == 200:
                rec = r.json().get("result", {}).get(pmid, {})
                pts = rec.get("pubtype", [])
                out["pubmed_pubtypes"] = pts
                out["retracted_pubmed"] = any("retract" in str(x).lower() for x in pts)
    except Exception as e:
        out["pubmed_err"] = str(e)[:80]
    try:
        if doi:
            r = requests.get(f"https://api.crossref.org/works/{doi}", timeout=15, headers={"User-Agent": "IntegrityAudit/1.0"})
            if r.status_code == 200:
                msg = r.json().get("message", {})
                ub = msg.get("updated-by", [])
                out["crossref_updated_by"] = [{"type": x.get("type"), "label": x.get("label"), "doi": x.get("DOI")} for x in ub]
    except Exception as e:
        out["crossref_err"] = str(e)[:80]
    return out


def find_file(pmcid: str, fname: str) -> Path | None:
    p = PAPER_MAP.get(pmcid)
    if not p:
        return None
    for f in p.get("downloaded_files", []):
        if Path(f).name == fname:
            return Path(f)
    return None


def main():
    report: Dict[str, Any] = {}

    # 1) ICLAC L-02 verification for PMC13039547
    print("=== 1) ICLAC PMC13039547 (L02 / L-02) ===")
    iclac_res = check_xml_iclac("PMC13039547")
    iclac_res["live_status"] = check_live_status(iclac_res.get("pmid", ""), iclac_res.get("doi", ""))
    report["PMC13039547_ICLAC"] = iclac_res
    print(json.dumps(iclac_res, indent=2, ensure_ascii=False)[:2500])

    # 2) Inspect D6 row-clone candidates
    d6_checks = [
        ("PMC12500850", "41598_2025_18824_MOESM6_ESM.xlsx", "Sheet1", [1, 2, 57, 58, 63, 64, 65, 69, 70]),
        ("PMC12500850", "41598_2025_18824_MOESM7_ESM.xlsx", "Sheet1", [1, 2, 27, 28, 33, 34]),
        ("PMC12808304", "41467_2025_67246_MOESM7_ESM.xlsx", "Figure 3", [1, 2, 6, 7, 8, 11, 12, 24, 25, 28, 33, 36]),
        ("PMC13376765", "42003_2026_10232_MOESM3_ESM.xlsx", "Fig 1L-1O", [1, 2, 16, 17, 19, 20]),
        ("PMC13434305", "41467_2026_74520_MOESM15_ESM.xlsx", "Fig S6", [1, 2, 3, 26, 27]),
    ]
    report["d6_checks"] = []
    for pmc, fn, sn, rows in d6_checks:
        fp = find_file(pmc, fn)
        if not fp or not fp.exists():
            continue
        print(f"\n=== D6: {pmc} | {fn} | {sn} ===")
        r_dump = dump_xlsx_rows(fp, sn, rows, max_cols=12)
        fc = dump_xlsx_formulas(fp, sn)
        for r in r_dump:
            print("  ", r[:10])
        print(f"  formula_count={fc}")
        report["d6_checks"].append({"pmcid": pmc, "file": fn, "sheet": sn, "formula_count": fc, "rows": r_dump})

    # 3) Inspect D1 cross-figure clone candidates
    d1_checks = [
        ("PMC13408485", "41467_2026_74348_MOESM4_ESM.xlsx", "Figure 5", [27, 28, 29, 30, 31, 32, 33, 41, 42, 43, 44, 45, 46, 47]),
        ("PMC13408485", "41467_2026_74348_MOESM4_ESM.xlsx", "Figure 6", [27, 28, 29, 30, 31, 32, 33]),
        ("PMC13645793", "41467_2026_77383_MOESM10_ESM.xlsx", "Fig. 1c", [1, 2, 3, 4, 5, 6, 7]),
        ("PMC13645793", "41467_2026_77383_MOESM10_ESM.xlsx", "Fig. 1e", [1, 2, 3, 4, 5, 6]),
        ("PMC12317061", "41467_2025_62540_MOESM10_ESM.xlsx", "Fig.3a", [1, 2, 14, 15, 16, 17, 18, 19]),
        ("PMC12317061", "41467_2025_62540_MOESM10_ESM.xlsx", "Fig.4a", [1, 2, 14, 15, 16, 17, 18, 19]),
        ("PMC13187191", "41467_2026_71137_MOESM5_ESM.xlsx", "Fig. S77-S83", [1, 2, 3, 4, 5, 6]),
    ]
    report["d1_checks"] = []
    for pmc, fn, sn, rows in d1_checks:
        fp = find_file(pmc, fn)
        if not fp or not fp.exists():
            continue
        print(f"\n=== D1/D2: {pmc} | {fn} | {sn} ===")
        r_dump = dump_xlsx_rows(fp, sn, rows, max_cols=16)
        fc = dump_xlsx_formulas(fp, sn)
        for r in r_dump[:10]:
            print("  ", r[:10])
        print(f"  formula_count={fc}")
        report["d1_checks"].append({"pmcid": pmc, "file": fn, "sheet": sn, "formula_count": fc, "rows": r_dump})

    # 4) Live PubMed/Crossref status for PMC12500850, PMC12808304, PMC13376765, PMC13434305, PMC13408485, PMC13645793, PMC10938697, PMC13385907, PMC13187191
    report["live_statuses"] = {}
    for pmc in ["PMC13039547", "PMC12500850", "PMC12808304", "PMC13376765", "PMC13434305", "PMC13408485", "PMC13645793", "PMC10938697", "PMC13385907", "PMC13187191", "PMC12317061"]:
        p = PAPER_MAP.get(pmc)
        if p:
            time.sleep(0.3)
            report["live_statuses"][pmc] = check_live_status(p["pmid"], p["doi"])

    out_path = WORK / "verify_candidates_c162.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[DONE] Saved {out_path}")


if __name__ == "__main__":
    main()

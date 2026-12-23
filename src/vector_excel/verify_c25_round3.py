#!/usr/bin/env python3
"""Round-3 verification: real >=4dp 0.1-tail-lock filter, PMC XML .zip/.xls discovery,
35953472 Fig4 vs Fig6, 37069246 FigS10, 38832035 cohort math, 32796851 horiz, ALL statcheck DEC_ERR."""
import json
import math
import re
import socket
import sys
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path
import openpyxl
from openpyxl.utils import get_column_letter

_orig = socket.getaddrinfo
socket.getaddrinfo = lambda h, p, f=0, t=0, pr=0, fl=0: _orig(h, p, socket.AF_INET, t, pr, fl)

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu")
XLSX_ROOT = BASE / "downloads/xlsx"
XML_ROOT = BASE / "downloads/xml"


def real_dp(v):
    s = f"{float(v):.10f}".rstrip("0").rstrip(".")
    return len(s.split(".")[1]) if "." in s else 0


def main():
    p1 = json.loads((BASE / "c25_phase1_portfolio.json").read_text())
    p2 = json.loads((BASE / "c25_phase2_audit_complete.json").read_text())
    tl = json.loads((BASE / "c25_zips_and_taillock.json").read_text())

    # 1. Filter real >=4dp 0.1-multiple tail-lock hits!
    print("=== 1. REAL >=4DP 0.1-MULTIPLE TAIL-LOCK HITS (ALL 162 C25 XLSX, EXCL C7 BRIDGE) ===")
    real_tl = []
    for h in tl["taillock_01_hits"]:
        good = [x for x in h["samples"] if real_dp(x[2]) >= 4 and real_dp(x[3]) >= 4]
        if len(good) >= 3:
            real_tl.append((h["lab_id"][:10], h["pmid"], h["file"], h["sheet"], h["col1"], h["col2"], h["n_rows"], good[:5]))
    print(f"Count: {len(real_tl)}")
    for x in real_tl:
        print(" ", x)

    # 2. Scan ALL 325 local PMC XMLs for .zip / .xls / .xlsx supplementary links on papers WITHOUT xlsx_audited!
    print("\n=== 2. PMC XML SUPPLEMENTARY .ZIP / .XLS / .XLSX ON PAPERS WITHOUT XLSX ===")
    got_xlsx = {str(pr["pmid"]) for pr in p2["paper_results"] if pr["xlsx_audited"]}
    meta_by_pmid = {}
    for lab, rows in p1["lab_portfolios"].items():
        for r in rows:
            meta_by_pmid[str(r["pmid"])] = (lab, r)
    zip_xml_cands = []
    for xp in sorted(XML_ROOT.glob("*.xml")):
        pmid = xp.stem
        if pmid in got_xlsx:
            continue
        txt = xp.read_text(encoding="utf-8", errors="replace")
        hrefs = re.findall(r'xlink:href="([^"]+\.(?:zip|xls|xlsx))"', txt, re.I)
        if hrefs:
            lab, r = meta_by_pmid.get(pmid, ("?", {}))
            zip_xml_cands.append((lab, pmid, r.get("pub_year"), r.get("iso_journal"), r.get("doi"), r.get("pmcid"), hrefs))
            print(f"  [{lab[:10]}] PMID {pmid} ({r.get('pub_year')} {r.get('iso_journal')}, {r.get('pmcid')}): {hrefs[:5]}")
    print(f"Total PMC XML papers without xlsx that mention .zip/.xls/.xlsx: {len(zip_xml_cands)}")

    # 3. Inspect 35953472 Fig. 4 vs Fig. 6 (7 shared 4-digit tails)
    print("\n=== 3. PMID 35953472 Fig. 4 vs Fig. 6 SHARED 4-DIGIT TAILS ===")
    fp35 = XLSX_ROOT / "C25A_ZusenFan_IBP/35953472/41467_2022_32322_MOESM4_ESM.xlsx"
    wb = openpyxl.load_workbook(fp35, data_only=True)
    tails4 = {}
    for r in range(1, wb["Fig. 4"].max_row + 1):
        for c in range(1, wb["Fig. 4"].max_column + 1):
            v = wb["Fig. 4"].cell(r, c).value
            if isinstance(v, float):
                frac = f"{v:.6f}".split(".")[1]
                if frac[-4:] != "0000" and frac[-3:] != "000":
                    tails4.setdefault(frac[-4:], []).append((f"{get_column_letter(c)}{r}", v, wb["Fig. 4"].cell(r, 2).value))
    for r in range(1, wb["Fig. 6"].max_row + 1):
        for c in range(1, wb["Fig. 6"].max_column + 1):
            v = wb["Fig. 6"].cell(r, c).value
            if isinstance(v, float):
                frac = f"{v:.6f}".split(".")[1]
                if frac[-4:] in tails4:
                    print(f"  Fig.6!{get_column_letter(c)}{r}={v} (lbl={wb['Fig. 6'].cell(r,2).value}) <-> Fig.4: {tails4[frac[-4:]]}")

    # 4. Inspect 37069246 Fig. S10 exact headers for Col G (around R166) and Col Z (around R52)
    print("\n=== 4. PMID 37069246 Fig. S10 EXACT HEADERS & LEGEND ===")
    fp37 = XLSX_ROOT / "C25C1_JianJunYang_ZZU_Anesth/37069246/41467_2023_37968_MOESM3_ESM.xlsx"
    wb = openpyxl.load_workbook(fp37, data_only=True)
    ws = wb["Fig. S10"]
    print("  Fig. S10 top rows (R1-R10, cols A-AD):")
    for r in range(1, 10):
        items = [f"{get_column_letter(c)}={repr(ws.cell(r, c).value)[:30]}" for c in range(1, min(32, ws.max_column + 1)) if ws.cell(r, c).value is not None]
        if items:
            print(f"    R{r:3d}: " + " | ".join(items))
    # Find ALL non-numeric header rows in Fig. S10!
    print("  Fig. S10 text label rows:")
    for r in range(1, ws.max_row + 1):
        txts = [f"{get_column_letter(c)}={repr(ws.cell(r, c).value)[:35]}" for c in range(1, min(32, ws.max_column + 1)) if isinstance(ws.cell(r, c).value, str)]
        if txts:
            print(f"    R{r:3d}: " + " | ".join(txts[:10]))
    # Check how many cells match between G166:G205 and Z52:Z91 in Fig. S10!
    eq_cnt = 0
    for k in range(45):
        v1 = ws.cell(166 + k, 7).value
        v2 = ws.cell(52 + k, 26).value
        if isinstance(v1, (int, float)) and isinstance(v2, (int, float)) and abs(v1 - v2) < 1e-6:
            eq_cnt += 1
        elif k < 42:
            print(f"    mismatch at k={k}: G{166+k}={v1} vs Z{52+k}={v2}")
    print(f"  Fig. S10 G166:G210 vs Z52:Z96 exact matches: {eq_cnt}/45 (max_row={ws.max_row})")
    # Check also adjacent cols D,E,F vs W,X,Y!
    for dc, name in [(-3, "D vs W"), (-2, "E vs X"), (-1, "F vs Y"), (0, "G vs Z")]:
        c1, c2 = 7 + dc, 26 + dc
        vals1 = [ws.cell(166 + k, c1).value for k in range(10)]
        vals2 = [ws.cell(52 + k, c2).value for k in range(10)]
        print(f"    {name}: G-block={vals1[:5]} | Z-block={vals2[:5]}")

    # 5. Inspect 38832035 (PeerJ 2024) exact Methods cohort math & ALL-sheet patient overlap!
    print("\n=== 5. PMID 38832035 (PeerJ 2024) FULL COHORT MATH & OVERLAP ===")
    xp38 = XML_ROOT / "38832035.xml"
    if xp38.exists():
        clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xp38.read_text(encoding="utf-8", errors="replace")))
        m = re.search(r"A set of 744 human serum samples.{0,1200}", clean)
        if m:
            print("  METHODS:", m.group(0))
    fp38 = XLSX_ROOT / "C25C3_LieYu_ChenxiGu_JianxiangShi_ZZU/38832035/peerj-12-17494-s004.xlsx"
    wb = openpyxl.load_workbook(fp38, data_only=True)
    sheet_sets = {}
    for sn in wb.sheetnames:
        ws = wb[sn]
        hdrs = [ws.cell(1, c).value for c in range(1, min(12, ws.max_column + 1))]
        # Find AGE and AFP cols
        age_c, afp_c = None, None
        for idx, h in enumerate(hdrs, 1):
            if h and "AGE" in str(h).upper():
                age_c = idx
            if h and "AFP(NG/ML)" in str(h).upper():
                afp_c = idx
        n_rows = sum(1 for r in range(2, ws.max_row + 1) if ws.cell(r, 1).value is not None)
        pts = set()
        if age_c:
            for r in range(2, ws.max_row + 1):
                a = ws.cell(r, age_c).value
                f = ws.cell(r, afp_c).value if afp_c else None
                if isinstance(a, (int, float)):
                    pts.add((round(float(a), 6), round(float(f), 4) if isinstance(f, (int, float)) else None))
        sheet_sets[sn] = (n_rows, pts)
        print(f"  Sheet '{sn}': rows={n_rows}, unique_pts={len(pts)}, hdrs={hdrs[:6]}")
    # Pairwise overlap between all sheets!
    snames = list(sheet_sets.keys())
    for i in range(len(snames)):
        for j in range(i + 1, len(snames)):
            s1, s2 = snames[i], snames[j]
            ov = {p for p in (sheet_sets[s1][1] & sheet_sets[s2][1]) if p[0] != int(p[0])}  # fractional exact age!
            if ov:
                print(f"  EXACT FRACTIONAL-AGE OVERLAP: '{s1}' <-> '{s2}': {len(ov)} patients!")

    # 6. ALL statcheck DEC_ERR & top inconsistencies across ALL 325 C25 XMLs (using actual schema!)
    print("\n=== 6. ALL STATCHECK DEC_ERR & INCONSISTENCIES ACROSS ALL 325 C25 XMLs ===")
    sample_sc = next((pr["xml_statcheck"] for pr in p2["paper_results"] if pr.get("xml_statcheck")), None)
    print("  xml_statcheck keys:", list(sample_sc.keys()) if sample_sc else None)
    for pr in p2["paper_results"]:
        sc = pr.get("xml_statcheck") or {}
        dec = sc.get("decision_errors") or sc.get("n_decision_errors") or 0
        inc = sc.get("inconsistencies") or sc.get("n_inconsistent") or 0
        # Check nested lists
        hits = sc.get("findings") or sc.get("results") or sc.get("details") or sc.get("items") or []
        dec_hits = [h for h in hits if h.get("decision_error") or h.get("tier") == "L1"]
        inc_hits = [h for h in hits if h.get("inconsistent") or h.get("tier") in ("L1", "L2")]
        if dec or dec_hits or len(inc_hits) >= 4 or inc >= 4:
            print(f"  [{pr['lab_id'][:10]}] PMID {pr['pmid']} ({pr['pub_year']} {pr['iso_journal']}): keys={ {k: v for k, v in sc.items() if not isinstance(v, list)} } len_dec={len(dec_hits)} len_inc={len(inc_hits)}")
            for h in dec_hits[:10]:
                print("    DEC_ERR:", h)
            if str(pr["pmid"]) == "36906561":
                print(f"    [36906561 ALL {len(inc_hits)} INCONS]:")
                for h in inc_hits:
                    print("     ", h)

    # 7. Check 32796851 horizontal offsets from c25_phase2_audit_complete.json
    print("\n=== 7. PMID 32796851 HORIZONTAL OFFSETS & 41565615 RAW_T1 ===")
    for pr in p2["paper_results"]:
        if str(pr["pmid"]) in ("32796851", "41565615", "42778550"):
            print(f"  PMID {pr['pmid']} ({pr['pub_year']} {pr['iso_journal']}):")
            for k in ("xlsx_tier1_exact", "xlsx_tier2_offset", "xlsx_horiz_exact", "xlsx_horiz_offset", "xlsx_midpoint"):
                arr = pr.get(k) or []
                if arr:
                    print(f"    {k} (n={len(arr)}): {arr[:4]}")


if __name__ == "__main__":
    main()

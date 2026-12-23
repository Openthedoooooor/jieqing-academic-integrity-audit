#!/usr/bin/env python3
"""Round-4 final verification gate before generating Cluster C25 deliverables."""
import json
import re
from pathlib import Path
import openpyxl
from openpyxl.utils import get_column_letter

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu")
XLSX_ROOT = BASE / "downloads/xlsx"
XML_ROOT = BASE / "downloads/xml"


def main():
    p1 = json.loads((BASE / "c25_phase1_portfolio.json").read_text())
    p2 = json.loads((BASE / "c25_phase2_audit_complete.json").read_text())

    # 1. ALL statcheck_inconsistent across ALL 325 XMLs!
    print("=== 1. ALL STATCHECK DECISION ERRORS & HIGH-INCONSISTENCY PAPERS (325 XMLs) ===")
    for pr in p2["paper_results"]:
        inc = pr.get("statcheck_inconsistent") or []
        decs = [x for x in inc if x.get("decision_error") or x.get("tier") == "L1"]
        if decs or len(inc) >= 4:
            print(f"  [{pr['lab_id'][:10]}] PMID {pr['pmid']} ({pr['pub_year']} {pr['journal']}): total={pr.get('statcheck_total')} incons={len(inc)} dec_err={len(decs)}")
            for x in decs:
                print("    DEC_ERR:", x)
            if str(pr["pmid"]) == "36906561":
                print(f"    [36906561 ALL {len(inc)} INCONS]:")
                for x in inc:
                    print("      ", x.get("tier"), x.get("test_type"), x.get("raw_match"), "recomp_p=", x.get("recomputed_p"))

    # 2. PMID 37069246: Check authorship, Fig. S10G vs Fig. S10C completely, AND all XML mentions!
    print("\n=== 2. PMID 37069246 (Nat Commun 2023) AUTHORSHIP & Fig. S10 FULL CHECK ===")
    xp37 = XML_ROOT / "37069246.xml"
    if xp37.exists():
        txt = xp37.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"<contrib-group>.*?</contrib-group>", txt, re.S)
        if m:
            print("  Authors:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0)))[:800])
        clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt))
        for m2 in list(re.finditer(r"Supplementary Fig\.\s*10", clean, re.I))[:4]:
            print("  XML FigS10:", clean[max(0, m2.start()-60):m2.end()+240])
    fp37 = XLSX_ROOT / "C25C1_JianJunYang_ZZU_Anesth/37069246/41467_2023_37968_MOESM3_ESM.xlsx"
    wb = openpyxl.load_workbook(fp37, data_only=True)
    ws = wb["Fig. S10"]
    # Check ALL 40 rows of G166:G205 vs E166:E205 (how many have G < E vs G > E?!)
    g_lt_e, g_gt_e, g_eq_e = 0, 0, 0
    for r in range(166, 206):
        e, g = ws.cell(r, 5).value, ws.cell(r, 7).value
        if g < e - 1e-9:
            g_lt_e += 1
        elif g > e + 1e-9:
            g_gt_e += 1
        else:
            g_eq_e += 1
    print(f"  In G166:G205 (matched 40/40 to Z52:Z91): G<E (decreased!)={g_lt_e}, G>E (increased)={g_gt_e}, G==E={g_eq_e}")
    # Also check where Z2:Z51 come from in Fig. S10C!
    z_all = [ws.cell(r, 26).value for r in range(2, 92)]
    g_all = [ws.cell(r, 7).value for r in range(2, 209)]
    e_all = [ws.cell(r, 5).value for r in range(2, 209)]
    # Check if Z2:Z51 matches G-E for G>E rows in order!
    inc_rows = [(r, ws.cell(r, 5).value, ws.cell(r, 7).value, round(ws.cell(r, 7).value - ws.cell(r, 5).value, 6))
                for r in range(2, 209) if ws.cell(r, 7).value > ws.cell(r, 5).value + 1e-9]
    print(f"  Total G>E rows in Fig.S10C: {len(inc_rows)}; first 10 (r, E, G, G-E): {inc_rows[:10]}")
    print(f"  Z2:Z11: {z_all[:10]}")
    print(f"  Z46:Z60: {z_all[44:59]}")
    # Check if Z2:Z51 equals G[r] for some slice of G!
    for start in range(len(g_all) - 10):
        if all(abs(g_all[start + k] - z_all[k]) < 1e-5 for k in range(10)):
            print(f"  Z2:Z11 EXACTLY matches G{start+2}:G{start+11}!")
    # Check where G166..G205 vs E166..E205 came from: check if G166:G205 are ALL multiples of 0.2!
    print("  Sample R166:R180 (E, G, Z[r-114]):")
    for r in range(166, 181):
        print(f"    R{r}: E={ws.cell(r,5).value} | G={ws.cell(r,7).value} | Z{r-114}={ws.cell(r-114,26).value}")

    # 3. PMID 38832035 (PeerJ 2024): Verify validation(Zhengzhou-NC) <-> evaluation phase-NC (20 overlaps) on SEX & BIRC5!
    print("\n=== 3. PMID 38832035 (PeerJ 2024) VALIDATION-NC <-> EVALUATION-NC OVERLAP DETAILS ===")
    fp38 = XLSX_ROOT / "C25C3_LieYu_ChenxiGu_JianxiangShi_ZZU/38832035/peerj-12-17494-s004.xlsx"
    wb38 = openpyxl.load_workbook(fp38, data_only=True)
    ws_vn = wb38["validation (Zhengzhou-NC）"]
    ws_en = wb38["evaluation phase-NC"]
    vn_map = {}
    for r in range(2, ws_vn.max_row + 1):
        a = ws_vn.cell(r, 2).value
        if isinstance(a, (int, float)) and abs(a - round(a)) > 1e-4:
            vn_map[round(float(a), 6)] = (r, ws_vn.cell(r, 1).value, a, ws_vn.cell(r, 5).value, ws_vn.cell(r, 6).value)
    same_birc5, diff_birc5 = 0, 0
    for r in range(2, ws_en.max_row + 1):
        a = ws_en.cell(r, 2).value
        if isinstance(a, (int, float)) and round(float(a), 6) in vn_map:
            vr, vsex, vage, vafp, vbirc = vn_map[round(float(a), 6)]
            esex, eafp, ebirc = ws_en.cell(r, 1).value, ws_en.cell(r, 5).value, ws_en.cell(r, 6).value
            if isinstance(vbirc, (int, float)) and isinstance(ebirc, (int, float)) and abs(vbirc - ebirc) < 1e-6:
                same_birc5 += 1
            else:
                diff_birc5 += 1
            if same_birc5 + diff_birc5 <= 8:
                print(f"    ValNC R{vr}(sex={vsex}, age={vage}, afp={vafp}, BIRC5={vbirc}) <-> EvalNC R{r}(sex={esex}, age={a}, afp={eafp}, BIRC5={ebirc})")
    print(f"  ValNC<->EvalNC fractional-age overlaps: total={same_birc5+diff_birc5}, identical_BIRC5={same_birc5}, diff_BIRC5={diff_birc5}")

    # 4. PMID 30224759 (Nat Cell Biol 2018): Check Fig.4!E20:E35 vs Fig.S6!I6:I20 AND all 4 core_findings!
    print("\n=== 4. PMID 30224759 (Nat Cell Biol 2018) ALL 4 CORE FINDINGS & Fig.4 vs Fig.S6 ===")
    for pr in p2["paper_results"]:
        if str(pr["pmid"]) == "30224759":
            for cf in pr.get("core_findings", []):
                print(" ", cf["finding_id"], cf["title"], cf["evidence"])
    fp30 = XLSX_ROOT / "C25A_ZusenFan_IBP/30224759/41556_2018_194_MOESM6_ESM.xlsx"
    wb30 = openpyxl.load_workbook(fp30, data_only=True)
    ws4, wss6 = wb30["Fig.4"], wb30["Fig.S6"]
    print("  Fig.4!E21:E32 vs Fig.S6!I8:I19 (10*E + 23):")
    for k in range(12):
        ve = ws4.cell(21 + k, 5).value
        vi = wss6.cell(8 + k, 9).value
        print(f"    E{21+k}={ve} (10*E+23={10*ve+23 if isinstance(ve,(int,float)) else None}) | I{8+k}={vi}")

    # 5. PMID 42778550 (Nat Commun 2026, Dongxin Lin): Check FigS9!R1:W15!
    print("\n=== 5. PMID 42778550 FigS9!Q1:W15 ===")
    fp42 = XLSX_ROOT / "C25B_JianZheng_DongxinLin_SYSUCC/42778550/41467_2026_76940_MOESM9_ESM.xlsx"
    if fp42.exists():
        wb42 = openpyxl.load_workbook(fp42, data_only=True)
        ws42 = wb42["FigS9"]
        for r in range(1, 15):
            items = [f"{get_column_letter(c)}={repr(ws42.cell(r,c).value)[:24]}" for c in range(17, 24) if ws42.cell(r,c).value is not None]
            if items:
                print(f"    R{r:2d}: " + " | ".join(items))

    # 6. PMID 41565615 (Nat Commun 2026, Zusen Fan): Check non-PSMs core findings in MOESM9!
    print("\n=== 6. PMID 41565615 MOESM9 (Source Data) ONLY FINDINGS ===")
    for pr in p2["paper_results"]:
        if str(pr["pmid"]) == "41565615":
            m9 = [cf for cf in pr.get("core_findings", []) if "MOESM9" in str(cf.get("location", ""))]
            print(f"  MOESM9 core_findings count: {len(m9)}")
            for cf in m9[:10]:
                print("   ", cf["finding_id"], cf["title"], cf["evidence"])

    # 7. PMID 32796851 (Nat Commun 2020, Zusen Fan): Check ALL 13 core findings + v12_extensions!
    print("\n=== 7. PMID 32796851 ALL CORE FINDINGS & v12_extensions ===")
    for pr in p2["paper_results"]:
        if str(pr["pmid"]) == "32796851":
            for cf in pr.get("core_findings", []):
                print("   CF:", cf["finding_id"], cf["title"], cf["evidence"])
            for k, v in (pr.get("v12_extensions") or {}).items():
                if v:
                    print("   V12:", k, v[:4] if isinstance(v, list) else v)


if __name__ == "__main__":
    main()

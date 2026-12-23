#!/usr/bin/env python3
"""Deep cell-by-cell & XML manual verification of Cluster C25 hot leads on R2."""
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
import openpyxl
from openpyxl.utils import get_column_letter

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu")
XLSX_ROOT = BASE / "downloads/xlsx"
XML_ROOT = BASE / "downloads/xml"


def dump_core(fp: Path):
    meta = {}
    with zipfile.ZipFile(fp) as zf:
        for nm in ("docProps/core.xml", "docProps/app.xml"):
            if nm in zf.namelist():
                txt = zf.read(nm).decode("utf-8", errors="replace")
                for tag in ("creator", "lastModifiedBy", "created", "modified", "Application"):
                    m = re.search(rf"<[^>]*{tag}[^>]*>(.*?)</[^>]*{tag}>", txt, re.S)
                    if m:
                        meta[tag] = m.group(1).strip()
        wb_xml = zf.read("xl/workbook.xml").decode("utf-8", errors="replace")
        hidden_sh = re.findall(r'name="([^"]+)"[^>]*state="(hidden|veryHidden)"', wb_xml)
        f_cnt = 0
        for nm in zf.namelist():
            if nm.startswith("xl/worksheets/sheet") and nm.endswith(".xml"):
                s = zf.read(nm).decode("utf-8", errors="replace")
                f_cnt += len(re.findall(r"<f[ >]", s))
    meta["hidden_sheets"] = hidden_sh
    meta["formula_count"] = f_cnt
    return meta


def dump_range(ws_val, ws_f, r1, r2, c1, c2, title=""):
    print(f"  --- {title} [{ws_val.title}!{get_column_letter(c1)}{r1}:{get_column_letter(c2)}{r2}] ---")
    for r in range(r1, min(r2, ws_val.max_row) + 1):
        row_items = []
        any_nonempty = False
        for c in range(c1, min(c2, ws_val.max_column) + 1):
            v = ws_val.cell(r, c).value
            fv = ws_f.cell(r, c).value
            if v is not None or fv is not None:
                any_nonempty = True
            col_l = get_column_letter(c)
            if isinstance(fv, str) and fv.startswith("="):
                row_items.append(f"{col_l}={repr(v)}[F:{fv}]")
            elif v is not None:
                s = repr(v) if not isinstance(v, str) else v.replace("\n", " ")[:40]
                row_items.append(f"{col_l}={s}")
        if any_nonempty:
            print(f"    R{r:4d}: " + " | ".join(row_items))


def get_xml_figs(pmid, patterns):
    xp = XML_ROOT / f"{pmid}.xml"
    if not xp.exists():
        print(f"  [No local XML for {pmid}]")
        return
    txt = xp.read_text(encoding="utf-8", errors="replace")
    clean = re.sub(r"<[^>]+>", " ", txt)
    clean = re.sub(r"\s+", " ", clean)
    for pat in patterns:
        ms = list(re.finditer(pat, clean, re.I))
        print(f"  [XML match '{pat}': {len(ms)} hits]")
        for m in ms[:3]:
            s = max(0, m.start() - 80)
            e = min(len(clean), m.end() + 260)
            print("    ...", clean[s:e], "...")


def find_xlsx(lab, pmid, substr):
    d = XLSX_ROOT / lab / str(pmid)
    if not d.exists():
        return None
    for f in sorted(d.glob("*.xlsx")):
        if substr in f.name:
            return f
    return None


def main():
    p1 = json.loads((BASE / "c25_phase1_portfolio.json").read_text())
    meta_by_pmid = {}
    for lab, rows in p1["lab_portfolios"].items():
        for r in rows:
            meta_by_pmid[str(r["pmid"])] = (lab, r)

    def hdr(pmid):
        lab, r = meta_by_pmid.get(str(pmid), ("?", {}))
        print("\n" + "=" * 95)
        print(f"[{lab}] PMID {pmid} | {r.get('pub_year')} | {r.get('iso_journal')} | DOI: {r.get('doi')}")
        print(f"Title: {r.get('title')}")
        auths = [a.get("name", str(a)) if isinstance(a, dict) else str(a) for a in r.get("authors", [])]
        print(f"Authors: {', '.join(auths[:8])} ... LAST: {auths[-1] if auths else ''}")
        print(f"Ret={r.get('is_retracted')} Err={r.get('has_erratum')} PMCID={r.get('pmcid')}")

    # =========================================================================
    # 1. C25A PMID 35953472 (Nat Commun 2022, Zusen Fan)
    # =========================================================================
    hdr("35953472")
    fp = find_xlsx("C25A_ZusenFan_IBP", "35953472", "MOESM4")
    if fp:
        print("  CORE:", dump_core(fp))
        wbv = openpyxl.load_workbook(fp, data_only=True)
        wbf = openpyxl.load_workbook(fp, data_only=False)
        print("  Sheets:", wbv.sheetnames)
        dump_range(wbv["Fig. 4"], wbf["Fig. 4"], 1, 14, 1, 10, "Fig. 4 top")
        dump_range(wbv["Fig. S1"], wbf["Fig. S1"], 28, 54, 1, 10, "Fig. S1 rows 28-54")
        dump_range(wbv["Fig. S4"], wbf["Fig. S4"], 14, 30, 1, 10, "Fig. S4 rows 14-30")
    get_xml_figs("35953472", [r"Fig\.\s*4\b", r"Supplementary Fig\.\s*1", r"Supplementary Fig\.\s*4"])

    # =========================================================================
    # 2. C25A PMID 30224759 (Nat Cell Biol 2018, Zusen Fan)
    # =========================================================================
    hdr("30224759")
    for fp in sorted((XLSX_ROOT / "C25A_ZusenFan_IBP/30224759").glob("*.xlsx")):
        print("  FILE:", fp.name, "CORE:", dump_core(fp))
        if "MOESM6" in fp.name:
            wbv = openpyxl.load_workbook(fp, data_only=True)
            wbf = openpyxl.load_workbook(fp, data_only=False)
            print("  Sheets:", wbv.sheetnames)
            for sname in wbv.sheetnames:
                dump_range(wbv[sname], wbf[sname], 1, 18, 1, 14, f"{fp.name}::{sname}")
    get_xml_figs("30224759", [r"Fig\.\s*5\b", r"Ehf KO"])

    # =========================================================================
    # 3. C25A PMID 41565615 (Nat Commun 2026, Zusen Fan)
    # =========================================================================
    hdr("41565615")
    for fp in sorted((XLSX_ROOT / "C25A_ZusenFan_IBP/41565615").glob("*.xlsx")):
        print("  FILE:", fp.name, "CORE:", dump_core(fp))
        if "MOESM9" in fp.name:
            wbv = openpyxl.load_workbook(fp, data_only=True)
            wbf = openpyxl.load_workbook(fp, data_only=False)
            print("  Sheets:", wbv.sheetnames)
            dump_range(wbv["FigS5"], wbf["FigS5"], 1, 38, 1, 12, "FigS5 rows 1-38")

    # =========================================================================
    # 4. C25A PMID 32796851 (Nat Commun 2020, Zusen Fan)
    # =========================================================================
    hdr("32796851")
    for fp in sorted((XLSX_ROOT / "C25A_ZusenFan_IBP/32796851").glob("*.xlsx")):
        print("  FILE:", fp.name, "CORE:", dump_core(fp))
        wbv = openpyxl.load_workbook(fp, data_only=True)
        wbf = openpyxl.load_workbook(fp, data_only=False)
        if "Fig. 1" in wbv.sheetnames:
            dump_range(wbv["Fig. 1"], wbf["Fig. 1"], 42, 54, 1, 10, "Fig. 1 rows 42-54")
        if "Fig. 3" in wbv.sheetnames:
            dump_range(wbv["Fig. 3"], wbf["Fig. 3"], 15, 27, 1, 12, "Fig. 3 rows 15-27")

    # =========================================================================
    # 5. C25A PMID 39112443 (Nat Commun 2024, Zusen Fan)
    # =========================================================================
    hdr("39112443")
    fp = find_xlsx("C25A_ZusenFan_IBP", "39112443", "MOESM8")
    if fp:
        print("  CORE:", dump_core(fp))
        wbv = openpyxl.load_workbook(fp, data_only=True)
        wbf = openpyxl.load_workbook(fp, data_only=False)
        dump_range(wbv["Fig.2"], wbf["Fig.2"], 17, 30, 1, 16, "Fig.2 rows 17-30")

    # =========================================================================
    # 6. C25B PMID 34158490 (Nat Commun 2021, Jian Zheng & Dongxin Lin)
    # =========================================================================
    hdr("34158490")
    fp = find_xlsx("C25B_JianZheng_DongxinLin_SYSUCC", "34158490", "MOESM7")
    if fp:
        print("  CORE:", dump_core(fp))
        wbv = openpyxl.load_workbook(fp, data_only=True)
        wbf = openpyxl.load_workbook(fp, data_only=False)
        print("  Sheets:", wbv.sheetnames)
        dump_range(wbv["Fig S12"], wbf["Fig S12"], 74, 92, 1, 12, "Fig S12 rows 74-92 (tail-lock +40/+60/+70)")
        dump_range(wbv["Fig 2"], wbf["Fig 2"], 76, 86, 11, 18, "Fig 2 N80:N83 (-1.23456)")
        dump_range(wbv["Fig S10"], wbf["Fig S10"], 25, 36, 16, 23, "Fig S10 S29:S32 (-1.23456)")
        dump_range(wbv["Fig S9"], wbf["Fig S9"], 35, 45, 14, 21, "Fig S9 R39:R42 (+21.3456)")
        dump_range(wbv["Fig S10"], wbf["Fig S10"], 6, 18, 17, 24, "Fig S10 U11:U14 (+21.3456)")
        dump_range(wbv["Fig S3"], wbf["Fig S3"], 53, 64, 1, 9, "Fig S3 E58:F61 (+4.1369 / -12.4642)")
        dump_range(wbv["Fig S12"], wbf["Fig S12"], 41, 52, 26, 33, "Fig S12 AC46:AD49 (+4.1369 / -12.4642)")
        dump_range(wbv["Fig 3"], wbf["Fig 3"], 1, 24, 17, 30, "Fig 3 S5:AA21 (r=0.99992)")
    get_xml_figs("34158490", [r"Fig\.\s*2\b", r"Supplementary Fig\.\s*10", r"Supplementary Fig\.\s*12", r"Supplementary Fig\.\s*9", r"Supplementary Fig\.\s*3"])

    # =========================================================================
    # 7. C25B PMID 33033616 (Clin Transl Immunol 2020, Jian Zheng & Dongxin Lin)
    # =========================================================================
    hdr("33033616")
    fp = find_xlsx("C25B_JianZheng_DongxinLin_SYSUCC", "33033616", "s002")
    if fp:
        print("  CORE:", dump_core(fp))
        wbv = openpyxl.load_workbook(fp, data_only=True)
        wbf = openpyxl.load_workbook(fp, data_only=False)
        dump_range(wbv["Supplementary table 13"], wbf["Supplementary table 13"], 1, 4, 1, 10, "SuppTable13 header")
        dump_range(wbv["Supplementary table 13"], wbf["Supplementary table 13"], 188, 195, 1, 10, "SuppTable13 SRR5125489/490/807703")
        dump_range(wbv["Supplementary table 6"], wbf["Supplementary table 6"], 1, 3, 1, 8, "SuppTable6 header")
        dump_range(wbv["Supplementary table 6"], wbf["Supplementary table 6"], 33, 39, 1, 8, "SuppTable6 Adherens vs LTP")

    # =========================================================================
    # 8. C25B PMID 34462423 (STTT 2021, Jian Zheng & Dongxin Lin)
    # =========================================================================
    hdr("34462423")
    fp = find_xlsx("C25B_JianZheng_DongxinLin_SYSUCC", "34462423", "MOESM2")
    if fp:
        print("  CORE:", dump_core(fp))
        wbv = openpyxl.load_workbook(fp, data_only=True)
        wbf = openpyxl.load_workbook(fp, data_only=False)
        print("  Sheets:", wbv.sheetnames)
        dump_range(wbv["PDX-1"], wbf["PDX-1"], 1, 6, 1, 12, "PDX-1 header")
        dump_range(wbv["PDX-1"], wbf["PDX-1"], 23, 31, 1, 10, "PDX-1 rows 23-31")
        dump_range(wbv["PDX-4"], wbf["PDX-4"], 1, 6, 7, 15, "PDX-4 header")
        dump_range(wbv["PDX-4"], wbf["PDX-4"], 27, 34, 7, 15, "PDX-4 rows 27-34")

    # =========================================================================
    # 9. C25C1 PMID 37069246 (Nat Commun 2023, Jian-Jun Yang)
    # =========================================================================
    hdr("37069246")
    fp = find_xlsx("C25C1_JianJunYang_ZZU_Anesth", "37069246", "MOESM3")
    if fp:
        print("  CORE:", dump_core(fp))
        wbv = openpyxl.load_workbook(fp, data_only=True)
        wbf = openpyxl.load_workbook(fp, data_only=False)
        print("  Sheets:", wbv.sheetnames)
        dump_range(wbv["All Figures"], wbf["All Figures"], 760, 778, 1, 12, "All Figures G766:G805 (SNI+light)")
        dump_range(wbv["All Figures"], wbf["All Figures"], 646, 665, 22, 30, "All Figures Z652:Z691 (SNI)")

    # =========================================================================
    # 10. C25C1 PMID 36906561 (J Neuroinflammation 2023, Jian-Jun Yang - statcheck)
    # =========================================================================
    hdr("36906561")
    xp = XML_ROOT / "36906561.xml"
    if xp.exists():
        txt = xp.read_text(encoding="utf-8", errors="replace")
        clean = re.sub(r"<[^>]+>", " ", txt)
        clean = re.sub(r"\s+", " ", clean)
        for pat in [r"1\.981", r"1\.198", r"3\.115", r"3\.991", r"6\.120", r"0\.9504", r"0\.9527"]:
            for m in re.finditer(pat, clean):
                s = max(0, m.start() - 120)
                e = min(len(clean), m.end() + 180)
                print(f"  [36906561 XML '{pat}']: ...{clean[s:e]}...")

    # =========================================================================
    # 11. C25C3 PMID 38832035 (PeerJ 2024, Jianxiang Shi / Lie Yu / Chenxi Gu)
    # =========================================================================
    hdr("38832035")
    fp = find_xlsx("C25C3_LieYu_ChenxiGu_JianxiangShi_ZZU", "38832035", "s004")
    if fp:
        print("  CORE:", dump_core(fp))
        wbv = openpyxl.load_workbook(fp, data_only=True)
        wbf = openpyxl.load_workbook(fp, data_only=False)
        print("  Sheets:", wbv.sheetnames)
        dump_range(wbv["discovery phase(ANHCC)"], wbf["discovery phase(ANHCC)"], 1, 5, 1, 10, "discovery header")
        dump_range(wbv["discovery phase(ANHCC)"], wbf["discovery phase(ANHCC)"], 20, 29, 1, 10, "discovery rows 20-29")
        dump_range(wbv["evaluation phase-HCC"], wbf["evaluation phase-HCC"], 1, 5, 1, 10, "evaluation header")
        dump_range(wbv["evaluation phase-HCC"], wbf["evaluation phase-HCC"], 216, 226, 1, 10, "evaluation rows 216-226")
        # Count total overlapping (AGE, AFP) pairs across discovery vs evaluation!
        disc_sh = wbv["discovery phase(ANHCC)"]
        eval_sh = wbv["evaluation phase-HCC"]
        disc_pts = {}
        for r in range(2, disc_sh.max_row + 1):
            pid = disc_sh.cell(r, 1).value
            age = disc_sh.cell(r, 3).value
            afp = disc_sh.cell(r, 5).value
            if age is not None and afp is not None:
                disc_pts[(round(float(age), 6), round(float(afp), 4))] = (r, pid)
        ov = []
        for r in range(2, eval_sh.max_row + 1):
            pid = eval_sh.cell(r, 1).value
            age = eval_sh.cell(r, 2).value
            afp = eval_sh.cell(r, 5).value
            if isinstance(age, (int, float)) and isinstance(afp, (int, float)):
                k = (round(float(age), 6), round(float(afp), 4))
                if k in disc_pts:
                    ov.append((disc_pts[k], (r, pid), k))
        print(f"  TOTAL exact (AGE_6dp, AFP_4dp) patient overlap between discovery(n={len(disc_pts)}) and evaluation: {len(ov)}")
        for x in ov[:15]:
            print("    OVERLAP:", x)


if __name__ == "__main__":
    main()

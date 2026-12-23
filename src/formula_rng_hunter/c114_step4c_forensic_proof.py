#!/usr/bin/env python3
"""
Cluster C114 Step 4c: Surgical Full-Sheet & Raw-OOXML Forensic Proof Script
Inspects exact headers, full row/column blocks, raw XML <v>/<f> strings (15-17 digits),
exact corresponding-author / target-PI attribution, and live publisher HTML/Corrections
across ALL 19 shortlisted candidate papers so our final L1/L2 classification has 0% FP!
"""
import json
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
import openpyxl
import xlrd

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1 = json.loads((OUT_DIR / "step1_c114_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c114_harvest_manifest.json").read_text(encoding="utf-8"))
PM_META = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

lines = []
def log(s=""):
    lines.append(s)

def get_file(pmid, substr):
    files = S2["final_disk_by_pmid"][pmid]["files"]
    for fp in files:
        if f"{substr}_" in Path(fp).name or Path(fp).name.startswith(substr):
            return Path(fp)
    for fp in files:
        if substr in Path(fp).name:
            return Path(fp)
    return None

def dump_xlsx_block(fp: Path, sheet: str, r1: int, r2: int, c1: int, c2: int):
    """1-indexed inclusive dump from openpyxl (values)."""
    if fp is None:
        log(f"    [MISSING FILE for {sheet}]")
        return
    wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
    if sheet not in wb.sheetnames:
        log(f"    [SHEET '{sheet}' NOT IN {fp.name}: {wb.sheetnames[:15]}]")
        wb.close()
        return
    ws = wb[sheet]
    rows = list(ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    wb.close()
    for i, r in enumerate(rows, r1):
        vals = [round(v, 6) if isinstance(v, float) else v for v in r]
        if any(v is not None for v in vals):
            log(f"    R{i:03d}: {vals}")

def dump_xls_block(fp: Path, sheet: str, r1: int, r2: int, c1: int, c2: int):
    """1-indexed inclusive dump from xlrd."""
    book = xlrd.open_workbook(str(fp))
    sh = book.sheet_by_name(sheet)
    for r in range(r1 - 1, min(r2, sh.nrows)):
        vals = [sh.cell_value(r, c) for c in range(c1 - 1, min(c2, sh.ncols))]
        vals = [round(v, 6) if isinstance(v, float) else v for v in vals]
        if any(v != "" and v is not None for v in vals):
            log(f"    R{r+1:03d}: {vals}")

def raw_xml_cells(fp: Path, sheet: str, refs: list):
    if not zipfile.is_zipfile(fp):
        return {}
    with zipfile.ZipFile(fp) as zf:
        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_root if "Id" in r.attrib}
        tpart = None
        for sh in wb_root.iter():
            if sh.tag.endswith("}sheet") and sh.attrib.get("name") == sheet:
                for k, v in sh.attrib.items():
                    if k.endswith("}id"):
                        t = rmap.get(v, "").lstrip("/")
                        tpart = t if t.startswith("xl/") else "xl/" + t
        if not tpart or tpart not in zf.namelist():
            return {}
        want = set(refs)
        out = {}
        sroot = ET.fromstring(zf.read(tpart))
        for c in sroot.iter():
            if c.tag.endswith("}c") and c.attrib.get("r") in want:
                f_el = next((ch for ch in c if ch.tag.endswith("}f")), None)
                v_el = next((ch for ch in c if ch.tag.endswith("}v")), None)
                out[c.attrib["r"]] = (f_el.text if f_el is not None else None, v_el.text if v_el is not None else None)
        return out

def fetch_nature_meta(doi):
    if not doi:
        return {}
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", "14", "-A", UA, f"https://doi.org/{doi}"], capture_output=True, text=True)
    html = r.stdout or ""
    corrs = re.findall(r'Correspondence to\s*<[^>]+>([^<]+)<', html, re.I)
    if not corrs:
        corrs = re.findall(r'corresp[^>]*>([^<]{3,120})<', html, re.I)[:4]
    # Also grab <meta name="dc.creator"> or correspondence section
    m_corr = re.search(r'Corresponding authors?.*?</div>', html, re.S | re.I)
    corr_blk = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m_corr.group(0))).strip()[:260] if m_corr else ""
    notices = []
    for pat in (r'Author Correction[^<]{0,200}', r'Publisher Correction[^<]{0,200}', r'Retraction Note[^<]{0,200}', r'Correction to:[^<]{0,200}'):
        for x in re.findall(pat, html, re.I):
            x = re.sub(r"\s+", " ", x).strip()
            if x not in notices:
                notices.append(x)
    # Grab links to corrections
    corr_links = re.findall(r'href="([^"]*(?:correction|retract|errat)[^"]*)"', html, re.I)[:4]
    return {"corrs": corrs[:6], "corr_blk": corr_blk, "notices": notices[:5], "corr_links": corr_links}

def hdr_paper(pmid, note=""):
    pm = PM_META[pmid]
    aus = [a["full_name"] for a in pm.get("authors", [])]
    meta = fetch_nature_meta(pm.get("doi", ""))
    log("\n" + "=" * 95)
    log(f"PMID={pmid} | {pm['hub']} | {pm['year']} {pm['journal_iso']} | DOI={pm['doi']} {note}")
    log(f"  Title: {pm['title']}")
    log(f"  Authors ({len(aus)}): {aus}")
    log(f"  Live Corr: {meta.get('corr_blk') or meta.get('corrs')}")
    log(f"  Live Notices: {meta.get('notices')} | Links: {meta.get('corr_links')}")

# 1. ShanghaiTech: PMID 42248902 (Jingpeng Ge, Nat Commun 2026) - cell9 == cell10
hdr_paper("42248902", "[ShanghaiTech Arm1]")
fp = get_file("42248902", "MOESM4")
log("  -- Figure1 cols A..N, rows 1..15 --")
dump_xlsx_block(fp, "Figure1", 1, 15, 1, 14)
log("  -- Raw XML J4:J12 vs K4:K12 --")
refs = [f"J{r}" for r in range(4, 13)] + [f"K{r}" for r in range(4, 13)]
log(f"    {raw_xml_cells(fp, 'Figure1', refs)}")

# 2. ShanghaiTech: PMID 41730905 (Jian Li, Nat Commun 2026) - Supp Fig 11a vs 11b (-0.015), 11b == 13e, Fig 4a vs 4b
hdr_paper("41730905", "[ShanghaiTech Arm1]")
fp = get_file("41730905", "MOESM4")
for sh in ("Supplementary Figure 11a", "Supplementary Figure 11b", "Supplementary Figure 13e"):
    log(f"  -- {sh} rows 1..13 cols A..H --")
    dump_xlsx_block(fp, sh, 1, 13, 1, 8)
log("  -- Raw XML formulas/values in 11a!C6:F11 vs 11b!C6:F11 --")
log(f"    11a: {raw_xml_cells(fp, 'Supplementary Figure 11a', ['C6','D6','E6','F6','C7','D7','E7','F7'])}")
log(f"    11b: {raw_xml_cells(fp, 'Supplementary Figure 11b', ['C6','D6','E6','F6','C7','D7','E7','F7'])}")
log("  -- Figure 4a rows 25..32 cols A..M --")
dump_xlsx_block(fp, "Figure 4a", 25, 32, 1, 13)
log("  -- Figure 4b rows 16..25 cols A..M --")
dump_xlsx_block(fp, "Figure 4b", 16, 25, 1, 13)
log("  -- Figure 3e rows 1..10 cols A..H & Supplementary Figure 14 rows 1..10 cols A..H --")
dump_xlsx_block(fp, "Figure 3e", 1, 10, 1, 8)
dump_xlsx_block(fp, "Supplementary Figure 14", 1, 10, 1, 8)

# 3. ShanghaiTech: PMID 42115176 (Beili Wu / Wenqing Shui, Nat Commun 2026) - Fig 5b D vs F, Fig 5j vs 5k
hdr_paper("42115176", "[ShanghaiTech Arm1]")
fp = get_file("42115176", "MOESM10")
log("  -- Fig. 5b rows 1..12 cols A..M --")
dump_xlsx_block(fp, "Fig. 5b", 1, 12, 1, 13)
log("  -- Raw XML Fig. 5b D2:D9 vs F2:F9 --")
log(f"    {raw_xml_cells(fp, 'Fig. 5b', [f'D{r}' for r in range(2,10)] + [f'F{r}' for r in range(2,10)])}")
log("  -- Fig. 5j vs Fig. 5k top 4 rows cols A..Z --")
dump_xlsx_block(fp, "Fig. 5j", 1, 4, 1, 26)
dump_xlsx_block(fp, "Fig. 5k", 1, 4, 1, 26)
fp7 = get_file("42115176", "MOESM7")
log("  -- Fig. 2f vs Fig. 2g top 3 rows cols A..Z --")
dump_xlsx_block(fp7, "Fig. 2f", 1, 3, 1, 26)
dump_xlsx_block(fp7, "Fig. 2g", 1, 3, 1, 26)

# 4. ShanghaiTech: PMID 41951736 (Jia Chen, Nature 2026)
hdr_paper("41951736", "[ShanghaiTech Arm1]")
fp5 = get_file("41951736", "MOESM5")
log("  -- MOESM5 Fig.3 rows 1..28 cols A..L --")
dump_xlsx_block(fp5, "Fig.3", 1, 28, 1, 12)
fp4 = get_file("41951736", "MOESM4")
log("  -- MOESM4 Fig.2 rows 1..44 cols A..E --")
dump_xlsx_block(fp4, "Fig.2", 1, 44, 1, 5)
fp3 = get_file("41951736", "MOESM3")
log("  -- MOESM3 Fig.1 rows 1..7 & 60..66 & 164..172 cols A..L --")
dump_xlsx_block(fp3, "Fig.1", 1, 7, 1, 12)
dump_xlsx_block(fp3, "Fig.1", 60, 66, 1, 12)
dump_xlsx_block(fp3, "Fig.1", 164, 172, 1, 12)
fp6 = get_file("41951736", "MOESM6")
log("  -- MOESM6 Fig.4 rows 1..18 & 188..194 cols A..L --")
dump_xlsx_block(fp6, "Fig.4", 1, 18, 1, 12)
dump_xlsx_block(fp6, "Fig.4", 188, 194, 1, 12)

# 5. ShanghaiTech: PMID 42178306 (Huiyong Yin, STTT 2026) - Supp Table 7 N48:N61 == P48:P61
hdr_paper("42178306", "[ShanghaiTech Arm1]")
fp = get_file("42178306", "MOESM10")
log("  -- Supplementary table 7 rows 1..5 & 46..62 cols A..Q --")
dump_xlsx_block(fp, "Supplementary table 7", 1, 5, 1, 17)
dump_xlsx_block(fp, "Supplementary table 7", 46, 55, 1, 17)

# 6. ShanghaiTech: PMID 43079083 (Guanjun Gao, Nat Chem Biol 2026) - Fig 2 == ED Fig 5, Fig 3 == ED Fig 8
hdr_paper("43079083", "[ShanghaiTech Arm1]")
fp = get_file("43079083", "MOESM6")
log("  -- Figure 2 rows 1..11 cols A..O --")
dump_xlsx_block(fp, "Figure 2", 1, 11, 1, 15)
log("  -- ED Figure 5 rows 1..13 cols A..O --")
dump_xlsx_block(fp, "ED Figure 5", 1, 13, 1, 15)
log("  -- Figure 3 rows 1..18 cols A..N --")
dump_xlsx_block(fp, "Figure 3", 1, 18, 1, 14)
log("  -- ED Figure 8 rows 1..12 cols A..H --")
dump_xlsx_block(fp, "ED Figure 8", 1, 12, 1, 8)

# 7. ShanghaiTech: PMID 42286270 (Mingyue Zheng, Nat Chem Biol 2026) - hidden rows
hdr_paper("42286270", "[ShanghaiTech Arm1]")
dump_xlsx_block(get_file("42286270", "MOESM5"), "Supplementary Data 2", 1, 14, 1, 10)
dump_xlsx_block(get_file("42286270", "MOESM8"), "Supplementary Data 6", 24, 33, 1, 10)

# 8. ShanghaiTech: PMID 40701178 (Ling-Ling Chen, Nature 2025) - ED Fig 10b & Fig 2e
hdr_paper("40701178", "[ShanghaiTech Arm1]")
fp17 = get_file("40701178", "MOESM17")
log("  -- MOESM17 ED Fig. 10b rows 1..10 cols A..L --")
dump_xlsx_block(fp17, "ED Fig. 10b", 1, 10, 1, 12)
fp6 = get_file("40701178", "MOESM6")
log("  -- MOESM6 Fig. 2e rows 1..5 & 532..540 & 572..580 cols A..M --")
dump_xlsx_block(fp6, "Fig. 2e", 1, 4, 1, 13)
dump_xlsx_block(fp6, "Fig. 2e", 533, 539, 9, 13)
dump_xlsx_block(fp6, "Fig. 2e", 573, 579, 9, 13)

# 9. WIV CAS: PMID 42270942 (Han Xia / Zhiming Yuan, Commun Biol 2026) - Fig 2H mouse weights!
hdr_paper("42270942", "[WIV CAS Arm1]")
fp = get_file("42270942", "MOESM5")
log("  -- Source data for Figure 2H rows 1..25 cols A..M --")
dump_xlsx_block(fp, " Source data for Figure 2H", 1, 25, 1, 13)
log("  -- Raw XML E15:E22 vs I15:I22 --")
log(f"    {raw_xml_cells(fp, ' Source data for Figure 2H', [f'E{r}' for r in range(15,23)] + [f'I{r}' for r in range(15,23)])}")

# 10. WIV CAS: PMID 39122688 (Yangbo Hu / Shiyun Chen, Nat Commun 2024) - Fig S6 R7 == R19 & Fig 2 R49 vs R50
hdr_paper("39122688", "[WIV CAS Arm1]")
fp = get_file("39122688", "MOESM4")
log("  -- Fig. S6 rows 1..25 cols A..R --")
dump_xlsx_block(fp, "Fig. S6", 1, 25, 1, 18)
log("  -- Raw XML Fig. S6 R7 vs R19 cols B..Q --")
cols_bq = [chr(ord('B')+i) for i in range(16)]
log(f"    R7 : {raw_xml_cells(fp, 'Fig. S6', [f'{c}7' for c in cols_bq])}")
log(f"    R19: {raw_xml_cells(fp, 'Fig. S6', [f'{c}19' for c in cols_bq])}")
log("  -- Fig. 2 rows 45..53 cols A..Q --")
dump_xlsx_block(fp, "Fig. 2", 45, 53, 1, 17)

# 11. WIV CAS: PMID 38216565 (Wuxiang Guan, Cell Death Dis 2024) - MOESM5 Sheet2
hdr_paper("38216565", "[WIV CAS Arm1]")
fp = get_file("38216565", "MOESM5")
log("  -- Sheet2 rows 139..147 & 160..175 cols A..N --")
dump_xlsx_block(fp, "Sheet2", 139, 147, 1, 14)
dump_xlsx_block(fp, "Sheet2", 160, 175, 1, 14)

# 12. Arm 2 CAMS Pingping Li: PMID 38342927 (Nat Commun 2024) - Figure S7 Hsp90a == Hsp90b (96 cells!) + Fig S1 == Fig S5!
hdr_paper("38342927", "[Arm2 CAMS PingpingLi]")
fp = get_file("38342927", "MOESM4")
log("  -- Figure S7 rows 1..23 cols A..Z --")
dump_xlsx_block(fp, "Figure S7", 1, 23, 1, 26)
log("  -- Raw XML Figure S7 B6:I6 vs B16:I16 --")
log(f"    R6 : {raw_xml_cells(fp, 'Figure S7', [f'{c}6' for c in 'BCDEFGHI'])}")
log(f"    R16: {raw_xml_cells(fp, 'Figure S7', [f'{c}16' for c in 'BCDEFGHI'])}")
log("  -- Figure S1 rows 108..120 cols A..F --")
dump_xlsx_block(fp, "Figure S1", 108, 120, 1, 6)
log("  -- Figure S5 rows 36..50 cols A..F --")
dump_xlsx_block(fp, "Figure S5", 36, 50, 1, 6)

# 13. Arm 2 AHMU Gangqiao Zhou: PMID 38071238 (Commun Biol 2023) - Fig1c 74 mouse weights!
hdr_paper("38071238", "[Arm2 AHMU GangqiaoZhou]")
fp = get_file("38071238", "MOESM4")
log("  -- Fig1c rows 1..15 & 70..80 & 204..216 & 275..286 cols A..F --")
dump_xlsx_block(fp, "Fig1c", 1, 15, 1, 6)
dump_xlsx_block(fp, "Fig1c", 70, 80, 1, 6)
dump_xlsx_block(fp, "Fig1c", 204, 216, 1, 6)
dump_xlsx_block(fp, "Fig1c", 275, 286, 1, 6)
log("  -- Raw XML Fig1c C2:C9 vs C207:C214 --")
log(f"    C2..9   : {raw_xml_cells(fp, 'Fig1c', [f'C{r}' for r in range(2,10)])}")
log(f"    C207..14: {raw_xml_cells(fp, 'Fig1c', [f'C{r}' for r in range(207,215)])}")

# 14. Arm 2 AHMU Gangqiao Zhou: PMID 40043709 (Cell Genom 2025) - mmc10 R33==R34 & R40==R41!
hdr_paper("40043709", "[Arm2 AHMU GangqiaoZhou]")
fp10 = get_file("40043709", "mmc10")
log("  -- mmc10 Sheet1 rows 1..5 & 31..43 cols A..R --")
dump_xlsx_block(fp10, "Sheet1", 1, 5, 1, 18)
dump_xlsx_block(fp10, "Sheet1", 31, 43, 1, 18)
fp11 = get_file("40043709", "mmc11")
log("  -- mmc11 Sheet1 rows 1..14 & 42..55 cols A..F --")
dump_xlsx_block(fp11, "Sheet1", 1, 14, 1, 6)
dump_xlsx_block(fp11, "Sheet1", 42, 55, 1, 6)

# 15. Arm 2 AHMU Gangqiao Zhou: PMID 37903783 (Nat Commun 2023) - Fig 2l (-27.7013) & Fig S3e R85==R88!
hdr_paper("37903783", "[Arm2 AHMU GangqiaoZhou]")
fp6 = get_file("37903783", "MOESM6")
log("  -- MOESM6 Fig. 2l rows 1..12 cols A..L --")
dump_xlsx_block(fp6, "Fig. 2l", 1, 12, 1, 12)
log("  -- Raw XML Fig. 2l R4 vs R7 --")
log(f"    R4: {raw_xml_cells(fp6, 'Fig. 2l', [f'{c}4' for c in 'BCDEFG'])}")
log(f"    R7: {raw_xml_cells(fp6, 'Fig. 2l', [f'{c}7' for c in 'BCDEFG'])}")
log("  -- MOESM6 Fig. S3e rows 81..92 cols A..L --")
dump_xlsx_block(fp6, "Fig. S3e", 81, 92, 1, 12)

# 16. Arm 2 Fudan Yan Lu / Duojiao Wu: PMID 36050503 (Nat Metab 2022) & PMID 38319415 (Cell Biol Toxicol 2024) & PMID 42230551 (ICLAC!)
hdr_paper("36050503", "[Arm2 Fudan YanLu]")
fp32 = get_file("36050503", "MOESM32")
log("  -- MOESM32 ex7a rows 1..15 cols A..K --")
dump_xlsx_block(fp32, "ex7a", 1, 15, 1, 11)
log("  -- MOESM32 ex7c rows 1..15 cols A..K --")
dump_xlsx_block(fp32, "ex7c", 1, 15, 1, 11)
fp3 = get_file("36050503", "MOESM3")
log("  -- MOESM3 sf1g rows 1..12 & 48..65 cols A..J --")
dump_xlsx_block(fp3, "sf1g", 1, 12, 1, 10)
dump_xlsx_block(fp3, "sf1g", 48, 65, 1, 10)

hdr_paper("38319415", "[Arm2 Fudan DuojiaoWu]")
fp1 = get_file("38319415", "MOESM1")
log("  -- Table S6 rows 1..28 cols A..K --")
dump_xlsx_block(fp1, "Table S6", 1, 28, 1, 11)
log("  -- Table S12 rows 1..5 & 52..62 cols A..K --")
dump_xlsx_block(fp1, "Table S12", 1, 5, 1, 11)
dump_xlsx_block(fp1, "Table S12", 52, 62, 1, 11)

hdr_paper("42230551", "[Arm2 Fudan DuojiaoWu - ICLAC SPC-A1]")
xp = Path(S2["pmc_xmls"]["42230551"]["path"])
xtxt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xp.read_text(encoding="utf-8", errors="ignore")))
log(f"  HeLa mentioned in XML? {bool(re.search(r'hela|misidentif|contaminat|iclac|str profil', xtxt, re.I))}")
for m in re.finditer(r"hela|misidentif|contaminat|iclac|str\b|authenticat", xtxt, re.I):
    log(f"    [CTX]: ...{xtxt[max(0,m.start()-90):min(len(xtxt),m.end()+110)]}...")

# 17. Arm 2 ION Zhen Liu / Qiang Sun: PMID 34887590 (Nat Neurosci 2022 - 7 .xls files!)
hdr_paper("34887590", "[Arm2 ION ZhenLiu_QiangSun]")
for mo, sh, blocks in [
    ("MOESM13", "Wang_SourceData_ED_Fig7", [(109, 136, 1, 12)]),
    ("MOESM8",  "Wang_SourceData_ED_Fig 1", [(115, 143, 1, 12)]),
    ("MOESM11", "Wang_SourceData_ED_Fig5", [(1, 14, 15, 22), (31, 44, 1, 8)]),
    ("MOESM12", "Wang_SourceData_ED_Fig6", [(1, 14, 8, 16), (16, 28, 8, 16), (25, 29, 1, 7), (172, 176, 1, 7)]),
    ("MOESM10", "Wang_SourceData_ED_Fig4", [(139, 160, 1, 9), (163, 184, 1, 9)]),
    ("MOESM5",  "Wang_SourceData_Fig4", [(1, 8, 30, 42), (32, 38, 14, 24)]),
    ("MOESM16", "Wang_SourceData_ED_Fig10", [(82, 98, 1, 16)]),
]:
    fp = get_file("34887590", mo)
    log(f"  -- {fp.name} :: {sh} --")
    for r1, r2, c1, c2 in blocks:
        dump_xls_block(fp, sh, r1, r2, c1, c2)

# 18. Arm 2 ION Zhen Liu / Qiang Sun: PMID 37157031 (Nat Metab 2023 - Clinical cohort MOESM2 + MOESM15!)
hdr_paper("37157031", "[Arm2 ION ZhenLiu_QiangSun]")
fp2 = get_file("37157031", "MOESM2")
log("  -- MOESM2 Sheet1 rows 1..15, 25..33, 49, 99, 108..112, 239..245, 338, 359 cols A..S --")
dump_xlsx_block(fp2, "Sheet1", 1, 15, 1, 19)
for rr in (25, 26, 30, 31, 32, 49, 99, 109, 110, 239, 241, 244, 338, 359):
    dump_xlsx_block(fp2, "Sheet1", rr, rr, 1, 19)
fp15 = get_file("37157031", "MOESM15")
log("  -- MOESM15 Sheet1 rows 1..20 cols A..J & AA..AJ --")
dump_xlsx_block(fp15, "Sheet1", 1, 20, 1, 10)
dump_xlsx_block(fp15, "Sheet1", 1, 15, 27, 36)

# 19. Arm 2 ION Zhen Liu / Qiang Sun: PMID 40550877 (Nat Aging 2025) & PMID 35418686 (Nature 2022)
hdr_paper("40550877", "[Arm2 ION ZhenLiu_QiangSun]")
fp9 = get_file("40550877", "MOESM9")
log("  -- MOESM9 Regional_Slope_PET_MRI_Vs_Plasm rows 1..12 & 40..44 cols A..Y --")
dump_xlsx_block(fp9, "Regional_Slope_PET_MRI_Vs_Plasm", 1, 5, 1, 25)
dump_xlsx_block(fp9, "Regional_Slope_PET_MRI_Vs_Plasm", 9, 11, 1, 25)
dump_xlsx_block(fp9, "Regional_Slope_PET_MRI_Vs_Plasm", 41, 43, 1, 25)

hdr_paper("35418686", "[Arm2 ION ZhenLiu_QiangSun]")
fp5 = get_file("35418686", "MOESM5")
log("  -- MOESM5 2d_Stromal cell rows 1..5, 110..118, 130..138, 315..323, 571..579 cols A..G --")
dump_xlsx_block(fp5, "2d_Stromal cell", 1, 5, 1, 7)
dump_xlsx_block(fp5, "2d_Stromal cell", 110, 118, 1, 7)
dump_xlsx_block(fp5, "2d_Stromal cell", 130, 138, 1, 7)
dump_xlsx_block(fp5, "2d_Stromal cell", 315, 323, 1, 7)
dump_xlsx_block(fp5, "2d_Stromal cell", 571, 579, 1, 7)

out_p = OUT_DIR / "step4c_forensic_proof.txt"
out_p.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {out_p} ({len(lines)} lines, {out_p.stat().st_size} bytes)")

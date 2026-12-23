#!/usr/bin/env python3
"""
Cluster C73 Step 4c: Deep Cell-by-Cell & Raw-XML Verification for Hub B (Tao Xu / Huisheng Liu).
Zero-FP manual inspection across all flagged Hub B workbooks!
"""
import json
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C73_hust_qkwang_chem_gzlab_taoxu")
S2 = json.loads((OUT_DIR / "step2_c73_harvest_manifest.json").read_text(encoding="utf-8"))
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def dump_formulas(fp: Path, max_show: int = 35):
    print(f"  [RAW FORMULAS] {fp.name}:")
    with zipfile.ZipFile(fp, "r") as zf:
        rid_map = {}
        if "xl/_rels/workbook.xml.rels" in zf.namelist():
            rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            for rel in rr:
                t = rel.attrib.get("Target", "").lstrip("/")
                rid_map[rel.attrib.get("Id", "")] = t if t.startswith("xl/") else "xl/" + t
        sheets = []
        wr = ET.fromstring(zf.read("xl/workbook.xml"))
        for sh in wr.iter(f"{{{NS}}}sheet"):
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
            tgt = rid_map.get(rid, "")
            if tgt in zf.namelist():
                sheets.append((sh.attrib.get("name", ""), tgt))
        for sn, tgt in sheets:
            fs = []
            with zf.open(tgt) as fobj:
                for _, el in ET.iterparse(fobj, events=("end",)):
                    if el.tag == f"{{{NS}}}c":
                        fe = el.find(f"{{{NS}}}f")
                        if fe is not None and (fe.text or "").strip():
                            ve = el.find(f"{{{NS}}}v")
                            fs.append((el.attrib.get("r", ""), (fe.text or "").strip(), (ve.text or "").strip() if ve is not None else ""))
                        el.clear()
            if fs:
                print(f"    Sheet '{sn}': {len(fs)} formulas (first {min(len(fs), max_show)}):")
                for ref, ftxt, vtxt in fs[:max_show]:
                    print(f"      {ref:8s}: ={ftxt:45s}  [v={vtxt}]")


def peek_sheet(fp: Path, sn: str, r1: int, r2: int, c1: int = 1, c2: int = 14):
    wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
    if sn not in wb.sheetnames:
        print(f"  [MISSING SHEET] {sn} in {fp.name}; available={wb.sheetnames[:15]}")
        wb.close()
        return
    ws = wb[sn]
    print(f"  [PEEK] {fp.name} :: '{sn}' R{r1}:R{r2} C{c1}:C{c2}")
    for ri, row in enumerate(ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True), start=r1):
        vals = [("" if v is None else (f"{v:.6g}" if isinstance(v, float) else str(v)[:20])) for v in row]
        if any(vals):
            print(f"    R{ri:3d}: " + " | ".join(vals))
    wb.close()


def get_files(pmid: str):
    return [Path(x) for x in S2["final_disk_by_pmid"].get(pmid, {}).get("files", [])]


print("==================== HUB B: 31974378 (2020 Nat Commun, Tao Xu / Li Bai) ====================")
f319 = get_files("31974378")[0]
peek_sheet(f319, "fig4o", 1, 15, 1, 14)
peek_sheet(f319, "fig4l", 1, 15, 1, 6)
peek_sheet(f319, "fig4l", 65, 78, 1, 6)
peek_sheet(f319, "fig2a", 1, 12, 1, 6)
peek_sheet(f319, "sup fig5a", 1, 12, 1, 6)
peek_sheet(f319, "fig2i", 1, 10, 1, 6)
peek_sheet(f319, "fig4e", 1, 10, 1, 6)

print("\n==================== HUB B: 32826924 (2020 Nat Commun, Tao Xu / Ling Chen, COVID vaccine) ====================")
f328 = get_files("32826924")[0]
dump_formulas(f328, max_show=20)
peek_sheet(f328, "Figure 2", 1, 16, 1, 14)
peek_sheet(f328, "Figure 2", 45, 55, 1, 14)
peek_sheet(f328, "Figure 3", 30, 56, 1, 14)

print("\n==================== HUB B: 34081703 (2021 PLoS Genet, Tao Xu / Rongying Zhang) ====================")
f340 = get_files("34081703")[0]
dump_formulas(f340, max_show=20)
peek_sheet(f340, "Fig 2", 124, 150, 1, 14)
peek_sheet(f340, "Fig 2", 183, 210, 1, 14)

print("\n==================== HUB B: 34848728 (2021 Nat Commun, Tao Xu / Zonghong Li) ====================")
f348 = get_files("34848728")[0]
peek_sheet(f348, "Fig4d", 1, 15, 1, 8)
peek_sheet(f348, "Fig4d", 200, 222, 1, 8)

print("\n==================== HUB B: 36289206 (2022 Nat Commun, Tao Xu / Jianfeng Liu) ====================")
f362 = get_files("36289206")[0]
peek_sheet(f362, "Figure 6d", 1, 14, 1, 10)
peek_sheet(f362, "Supp Figure 10g", 1, 14, 24, 34)
peek_sheet(f362, "Supp Figure 8b", 1, 22, 1, 10)
peek_sheet(f362, "Supp Figure 8b", 1, 22, 23, 30)
peek_sheet(f362, "Figure 6c", 1, 22, 1, 10)

print("\n==================== HUB B: 36806755 (2023 Commun Med) & 39695269 (2025 J Hum Genet) ====================")
f368 = get_files("36806755")[0]
peek_sheet(f368, "Sheet1", 1, 6, 1, 14)
peek_sheet(f368, "Sheet1", 135, 142, 1, 14)
peek_sheet(f368, "Sheet1", 20, 30, 1, 10)
f396 = get_files("39695269")[0]
peek_sheet(f396, "Sheet1", 1, 24, 1, 15)

print("\n==================== HUB B: 38278946 (2024 Nat Metab, Huisheng Liu / Tao Xu / Liangyi Chen) ====================")
for fp in get_files("38278946"):
    nm = fp.name
    if "MOESM13" in nm:
        peek_sheet(fp, "Figure5l", 1, 18, 1, 6)
        peek_sheet(fp, "Figure5m", 1, 12, 1, 8)
    elif "MOESM18" in nm:
        peek_sheet(fp, "Extended figure3a", 1, 10, 1, 8)
        peek_sheet(fp, "Extended figure3a", 25, 58, 1, 8)
        peek_sheet(fp, "Extended figure3b", 1, 36, 1, 8)
    elif "MOESM11" in nm:
        peek_sheet(fp, "Figure3h", 1, 16, 1, 8)
        peek_sheet(fp, "Figure3i", 1, 28, 1, 6)
        peek_sheet(fp, "Figure3c", 1, 10, 1, 10)
        peek_sheet(fp, "Figure3e", 1, 10, 1, 6)
    elif "MOESM12" in nm:
        dump_formulas(fp, max_show=15)
        peek_sheet(fp, "Figure4m", 1, 15, 1, 8)
    elif "MOESM15" in nm:
        peek_sheet(fp, "Figure7a", 1, 40, 1, 14)
    elif "MOESM23" in nm:
        peek_sheet(fp, "Extended figure 8a", 1, 6, 1, 14)
        peek_sheet(fp, "Extended figure 8a", 20, 35, 1, 14)
        peek_sheet(fp, "Extended figure 8b", 1, 22, 1, 15)
    elif "MOESM9" in nm:
        peek_sheet(fp, "Figure1f", 1, 35, 1, 8)
        peek_sheet(fp, "Figure1f", 60, 78, 1, 8)
    elif "MOESM10" in nm:
        dump_formulas(fp, max_show=15)
        peek_sheet(fp, "Figure2l", 1, 25, 1, 16)
    elif "MOESM14" in nm:
        dump_formulas(fp, max_show=15)
        peek_sheet(fp, "Figure6a", 1, 10, 1, 6)
    elif "MOESM20" in nm:
        peek_sheet(fp, "Extended figure5b", 1, 6, 1, 12)
        peek_sheet(fp, "Extended figure5b", 205, 220, 1, 12)

print("\n==================== HUB B: 37660175 & 38182717 & 37485370 ====================")
for fp in get_files("37660175"):
    if "MOESM9" in fp.name:
        peek_sheet(fp, "Sheet1", 1, 10, 1, 8)
    elif "MOESM6" in fp.name:
        peek_sheet(fp, "Sheet1", 1, 8, 1, 8)
peek_sheet(get_files("38182717")[0], "Table S8", 1, 22, 1, 8)
for fp in get_files("37485370"):
    if "mmc5" in fp.name:
        dump_formulas(fp, max_show=15)

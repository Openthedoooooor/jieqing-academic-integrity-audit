#!/usr/bin/env python3
"""
Cluster C73 Step 4b: Deep Cell-by-Cell & Raw-XML Verification for Hub A (Qing K. Wang / Chengqi Xu / Yufeng Yao)
and Hub C (Jintao Zhu / Caili Huang). Zero-FP manual inspection!
"""
import json
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C73_hust_qkwang_chem_gzlab_taoxu")
S2 = json.loads((OUT_DIR / "step2_c73_harvest_manifest.json").read_text(encoding="utf-8"))
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def dump_formulas(fp: Path, max_show: int = 80):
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
                print(f"    Sheet '{sn}': {len(fs)} formulas (showing up to {max_show}):")
                for ref, ftxt, vtxt in fs[:max_show]:
                    print(f"      {ref:8s}: ={ftxt:45s}  [v={vtxt}]")


def peek_sheet(fp: Path, sn: str, r1: int, r2: int, c1: int = 1, c2: int = 16):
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


print("==================== HUB C: 39824804 (2025 Nat Commun, Zhong'an Li / Jintao Zhu) ====================")
f398 = get_files("39824804")[0]
dump_formulas(f398, max_show=60)
peek_sheet(f398, "Fig5g", 1, 30, 1, 18)
peek_sheet(f398, "Fig7d", 1, 35, 1, 14)
peek_sheet(f398, "Fig7c", 1, 12, 18, 38)
peek_sheet(f398, "Fig2f", 1, 15, 1, 12)

print("\n==================== HUB C: 41760645 (2026 Nat Commun, Jintao Zhu / Shin-Hyun Kim) ====================")
f417 = get_files("41760645")[0]
peek_sheet(f417, "Fig.3", 1, 10, 1, 14)
peek_sheet(f417, "Supplementary Fig. 3", 1, 10, 1, 14)

print("\n==================== HUB C: 42816511 (2026 Nat Commun, Jintao Zhu) ====================")
f428 = get_files("42816511")[0]
peek_sheet(f428, "Fig.4", 1, 16, 1, 20)
peek_sheet(f428, "Fig.3", 1, 14, 1, 12)

print("\n==================== HUB C: 39341839 (2024 Nat Commun, Jintao Zhu) ====================")
for fp in get_files("39341839"):
    if "manuscript" in fp.name:
        peek_sheet(fp, "Fig. 2f", 1, 32, 1, 12)
        peek_sheet(fp, "Fig, 3f", 1, 12, 1, 10)
    else:
        peek_sheet(fp, "Supplementary Fig. 7", 1, 10, 1, 10)
        peek_sheet(fp, "Supplementary Fig.31", 1, 10, 1, 10)

print("\n==================== HUB C: 31501424 (2019 Nat Commun) & 36774360 (2023 Nat Commun) ====================")
peek_sheet(get_files("31501424")[0], "Figure 7", 1, 15, 1, 14)
peek_sheet(get_files("31501424")[0], "Supplementary Fig. 8", 1, 22, 1, 10)
peek_sheet(get_files("36774360")[0], "Fig. 2g", 1, 10, 1, 12)
peek_sheet(get_files("36774360")[0], "Fig. 2g", 196, 204, 1, 12)

print("\n==================== HUB A: 32312989 (2020 Nat Commun, Qing K. Wang / Chenhui Wang) ====================")
f323 = get_files("32312989")[0]
peek_sheet(f323, "Figure 7", 26, 56, 1, 10)
peek_sheet(f323, "Figure 7", 26, 56, 20, 28)

print("\n==================== HUB A: 38459023 (2024 Nat Commun, Chengqi Xu) ====================")
f384 = get_files("38459023")[0]
dump_formulas(f384, max_show=30)
peek_sheet(f384, "Figure S2", 1, 35, 1, 10)
peek_sheet(f384, "Figure S8", 1, 35, 1, 10)

print("\n==================== HUB A: 39580475 (2024 Nat Commun, Qing K. Wang / Yufeng Yao) ====================")
for fp in get_files("39580475"):
    if "Statistical_Source_Data" in fp.name:
        peek_sheet(fp, "Figure 1", 32, 44, 1, 17)
        peek_sheet(fp, "Figure S1", 1, 12, 1, 17)
        peek_sheet(fp, "Figure 4", 20, 44, 1, 8)
        peek_sheet(fp, "Figure S4", 1, 32, 1, 8)
    elif "SA-PBS_vs_WT-PBS" in fp.name:
        peek_sheet(fp, "Sheet1", 1, 2, 1, 14)
        peek_sheet(fp, "Sheet1", 19, 28, 1, 10)

print("\n==================== HUB A: 32902410 (2020 Aging, Chengqi Xu) ====================")
peek_sheet(get_files("32902410")[0], "Sheet1", 1, 22, 1, 12)
peek_sheet(get_files("32902410")[0], "Sheet1", 328, 343, 1, 12)

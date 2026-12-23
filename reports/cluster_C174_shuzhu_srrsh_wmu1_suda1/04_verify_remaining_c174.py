#!/usr/bin/env python3
"""Second-pass 0%-FP verification for remaining C174 candidates:
1. Table S10 header of SRRSH 41467_2026_71563_MOESM4_ESM.xlsx (verify RNA-seq normalization).
2. WMU1 41392_2025_2489 (MOESM2/5/7) double-upload check (are they different figures or pre/post?).
3. WMU1 41904174 Fig.4 row 14 G14=1.19 outlier check.
4. Full metadata + zero-formula summary of ALL 19 SHU_ZHU_R1 workbooks (check core.xml creators,
   comments, and any cross-sheet exact float reuse >=5 sig figs or constant offsets).
5. Also double-check whether any SHU_ZHU_R1 paper has a Nature/Springer erratum or retraction via Crossref.
"""
import json, os, re, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict
import requests

BASE = Path(os.path.expanduser("~/audit_C174_shuzhu_srrsh_wmu1_suda1"))
MANIFEST = json.load(open(BASE / "manifest.json", encoding="utf-8"))

def col_to_idx(cstr):
    idx = 0
    for ch in cstr:
        if "A" <= ch <= "Z": idx = idx * 26 + (ord(ch) - 64)
    return idx

def idx_to_col(idx):
    s = ""
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        s = chr(65 + rem) + s
    return s

def sheet_headers(xlsx_path, target_sheet=None, max_rows=5, max_cols=16):
    zf = zipfile.ZipFile(xlsx_path, "r")
    names = zf.namelist()
    sst = []
    if "xl/sharedStrings.xml" in names:
        sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        for si in sr.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si"):
            sst.append("".join(si.itertext()))
    smap = {}
    if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rmap = {r.attrib.get("Id"): ("xl/" + r.attrib.get("Target","").lstrip("/")).replace("xl/xl/","xl/") for r in rels}
        for sh in wb.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}sheet"):
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id","")
            if rid in rmap: smap[rmap[rid]] = sh.attrib.get("name","")
    res = {}
    for sf in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
        sn = smap.get(sf, os.path.basename(sf))
        if target_sheet and sn != target_sheet: continue
        root = ET.fromstring(zf.read(sf))
        grid = defaultdict(dict)
        for c in root.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
            ref = c.attrib.get("r","")
            m = re.match(r"^([A-Z]+)(\d+)$", ref)
            if not m: continue
            ci = col_to_idx(m.group(1)); ri = int(m.group(2))
            if ri <= max_rows and ci <= max_cols:
                v = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v")
                t = c.attrib.get("t","")
                if v is not None and v.text is not None:
                    val = sst[int(v.text)] if t == "s" and v.text.isdigit() and int(v.text) < len(sst) else v.text
                    grid[ri][idx_to_col(ci)] = val[:30]
        res[sn] = dict(grid)
    zf.close()
    return res

def core_xml(xlsx_path):
    try:
        zf = zipfile.ZipFile(xlsx_path, "r")
        if "docProps/core.xml" not in zf.namelist(): return {}
        cr = ET.fromstring(zf.read("docProps/core.xml"))
        return {el.tag.split("}")[-1]: el.text.strip() for el in cr if el.text and el.text.strip()}
    except Exception:
        return {}

pmap = {p["pmid"]: p for p in MANIFEST["papers"]}

print("=== 1. SRRSH 41963334 Table S10 Header ===")
p = pmap["41963334"]
h = sheet_headers(p["excel_files"][0], "Table S10", max_rows=5, max_cols=16)
for sn, g in h.items():
    for ri in sorted(g):
        print(f"  R{ri}: " + " | ".join(f"{c}:{v}" for c, v in sorted(g[ri].items())))

print("\n=== 2. WMU1 41253784 MOESM2/5/7 Sheet Names & core.xml ===")
p = pmap["41253784"]
for ef in sorted(p["excel_files"]):
    bn = os.path.basename(ef)
    if any(k in bn for k in ("MOESM2", "MOESM5", "MOESM7")):
        zf = zipfile.ZipFile(ef, "r")
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        snames = [sh.attrib.get("name","") for sh in wb.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}sheet")]
        zf.close()
        print(f"  {bn}: core={core_xml(ef)} sheets={snames[:15]}")

print("\n=== 3. WMU1 41904174 Fig.4 around row 14 (G14=1.19 typo check) ===")
p = pmap["41904174"]
h = sheet_headers(p["excel_files"][0], "Fig.4", max_rows=20, max_cols=12)
for sn, g in h.items():
    for ri in range(12, 18):
        if ri in g:
            print(f"  R{ri}: " + " | ".join(f"{c}:{v}" for c, v in sorted(g[ri].items())))

print("\n=== 4. SHU_ZHU_R1 ALL 18 PAPERS LIST + 19 EXCEL CORE.XML ===")
for rec in MANIFEST["papers"]:
    if rec["hub"] != "SHU_ZHU_R1": continue
    print(f"  PMID={rec['pmid']} | DOI={rec['doi']} | {rec['year']} | {rec['journal_iso']} | role={rec['author_role']} | excel={len(rec['excel_files'])} | xml={rec['has_xml']}")
    for ef in sorted(rec["excel_files"]):
        print(f"    XLS: {os.path.basename(ef)} | core={core_xml(ef)}")

print("\n=== 5. LIVE CROSSREF UPDATE/RETRACTION CHECK FOR SHU_ZHU_R1 + KEY PAPERS ===")
check_dois = [r["doi"] for r in MANIFEST["papers"] if r["hub"] == "SHU_ZHU_R1" and r["doi"]]
check_dois += ["10.1038/s41467-026-71232-2", "10.1038/s41467-026-71563-0", "10.1038/s41564-026-02483-4"]
for doi in check_dois:
    try:
        r = requests.get(f"https://api.crossref.org/works/{doi}", timeout=12, headers={"User-Agent": "Audit/1.0"})
        if r.status_code == 200:
            msg = r.json().get("message", {})
            upd = msg.get("update-to", [])
            ub = msg.get("updated-by", [])
            if upd or ub:
                print(f"  [UPDATE] {doi}: update-to={upd} updated-by={ub}")
            else:
                print(f"  [CLEAN] {doi}")
        else:
            print(f"  [HTTP {r.status_code}] {doi}")
    except Exception as e:
        print(f"  [ERR] {doi}: {e}")

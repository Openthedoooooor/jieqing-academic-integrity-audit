import json
import os
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl
import fitz  # PyMuPDF

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs")
HARVEST = BASE / "harvest_manifest.json"
PORTFOLIOS = BASE / "c8_portfolios_and_errata.json"
OUT = BASE / "audit_results" / "step5e_final_checks.txt"

with open(HARVEST) as f:
    hm = json.load(f)

def find_paper_dir(key_substr):
    for lab, pmap in hm.get("papers", {}).items():
        for k, v in pmap.items():
            if key_substr in k or key_substr in str(v.get("pmcid", "")) or key_substr in str(v.get("pmid", "")) or key_substr in str(v.get("doi", "")):
                return lab, k, v
    # try searching directories on disk
    for p in (BASE / "harvest").rglob("*"):
        if p.is_dir() and key_substr in p.name:
            return p.parent.name, p.name, {"dir": str(p)}
    return None, None, None

def get_raw_xml_cells(xlsx_path, sheet_name, target_cells):
    """Read exact raw <v> and <f> XML text for specific cells (e.g., ['B12','B32'])."""
    res = {}
    with zipfile.ZipFile(xlsx_path, "r") as z:
        wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
        ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
              "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
        rels_xml = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {}
        for rel in rels_xml:
            rid_to_target[rel.attrib["Id"]] = rel.attrib["Target"]
        sheet_target = None
        for sh in wb_xml.findall(".//m:sheet", ns):
            if sh.attrib.get("name") == sheet_name:
                rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                sheet_target = "xl/" + rid_to_target[rid].lstrip("/")
                if sheet_target.startswith("xl/xl/"):
                    sheet_target = sheet_target[3:]
                break
        if not sheet_target:
            return {"error": f"sheet {sheet_name} not found"}
        # Shared strings
        sst = []
        if "xl/sharedStrings.xml" in z.namelist():
            sst_xml = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in sst_xml.findall(".//m:si", ns):
                sst.append("".join(t.text or "" for t in si.findall(".//m:t", ns)))
        sh_xml = ET.fromstring(z.read(sheet_target))
        target_set = set(target_cells)
        for c in sh_xml.findall(".//m:c", ns):
            ref = c.attrib.get("r", "")
            if ref in target_set:
                t = c.attrib.get("t", "")
                v_el = c.find("m:v", ns)
                f_el = c.find("m:f", ns)
                v_txt = v_el.text if v_el is not None else None
                f_txt = f_el.text if f_el is not None else None
                if t == "s" and v_txt is not None and v_txt.isdigit():
                    v_str = f"STR:{sst[int(v_txt)]}"
                else:
                    v_str = v_txt
                res[ref] = {"t": t, "v": v_str, "f": f_txt}
    return res

def extract_pdf_snippets(pdf_path, patterns, window=450):
    hits = []
    doc = fitz.open(pdf_path)
    for pno in range(len(doc)):
        txt = doc[pno].get_text("text")
        for pat in patterns:
            for m in re.finditer(pat, txt, re.IGNORECASE):
                start = max(0, m.start() - 120)
                end = min(len(txt), m.end() + window)
                hits.append((pno + 1, pat, txt[start:end].replace("\n", " ")))
    doc.close()
    return hits

lines = []
def log(s=""):
    lines.append(str(s))

# ==============================================================================
# CHECK 1: PMC12909977 (Yanan Du 2026 Nat Commun) raw XML & full-workbook scan
# ==============================================================================
log("=" * 80)
log("CHECK 1: PMC12909977 (Yanan Du 2026 Nat Commun) - Raw XML + All-Sheet Offset/Tail Scan")
log("=" * 80)
p_dir = list((BASE / "harvest").rglob("*PMC12909977*"))
log(f"Dirs: {p_dir}")
xlsx_129 = list((BASE / "harvest").rglob("*41467_2025_68033*xlsx"))
if not xlsx_129:
    for d in p_dir:
        xlsx_129.extend(d.rglob("*.xlsx"))
log(f"XLSX files: {xlsx_129}")
if xlsx_129:
    xf = xlsx_129[0]
    cells = [f"B{r}" for r in range(1, 42)] + [f"A{r}" for r in range(1, 42)] + [f"C{r}" for r in range(1, 42)]
    raw_2d = get_raw_xml_cells(xf, "Figure 2D", cells)
    log("\n--- Figure 2D Raw XML (B1..B39) ---")
    for r in range(1, 40):
        a = raw_2d.get(f"A{r}", {})
        b = raw_2d.get(f"B{r}", {})
        c = raw_2d.get(f"C{r}", {})
        log(f"Row {r:2d} | A={a.get('v')} (f={a.get('f')}) | B={b.get('v')} (f={b.get('f')}) | C={c.get('v')} (f={c.get('f')})")

    # Scan ALL sheets in this workbook for: (a) identical float sequences len>=4, (b) fractional-digit matches (diff is exact integer != 0) len>=3
    wb = openpyxl.load_workbook(xf, data_only=True)
    log(f"\nTotal sheets in {xf.name}: {len(wb.sheetnames)} -> {wb.sheetnames}")
    for sname in wb.sheetnames:
        ws = wb[sname]
        rows = list(ws.iter_rows(values_only=True))
        # Check column-wise pairs for fractional-digit preservation (values with decimals, diff = exact integer)
        ncols = max((len(r) for r in rows), default=0)
        col_floats = []
        for ci in range(ncols):
            vals = []
            for ri, row in enumerate(rows):
                v = row[ci] if ci < len(row) else None
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    vals.append((ri + 1, float(v)))
            col_floats.append(vals)
        # Check exact repeating float chunks within same column (O(N) hash, len>=4, non-trivial decimals)
        for ci, vals in enumerate(col_floats):
            if len(vals) < 8 or len(vals) > 500:
                continue
            seen_exact = {}
            seen_frac = {}
            for i in range(len(vals) - 3):
                seq1 = tuple(round(vals[i+k][1], 5) for k in range(4))
                if len(set(seq1)) < 3 or sum(1 for x in seq1 if abs(x - round(x)) > 1e-4) < 3:
                    continue
                if seq1 in seen_exact:
                    prev_i = seen_exact[seq1]
                    if i >= prev_i + 4:
                        log(f"  [INTRA-COL EXACT] {sname} col {ci+1} rows {vals[prev_i][0]}..{vals[prev_i+3][0]} == rows {vals[i][0]}..{vals[i+3][0]}: {list(seq1)}")
                else:
                    seen_exact[seq1] = i
                frac1 = tuple(round(x - int(x), 4) for x in seq1)
                if frac1 in seen_frac:
                    prev_i = seen_frac[frac1]
                    if i >= prev_i + 4:
                        seq_p = tuple(round(vals[prev_i+k][1], 5) for k in range(4))
                        if seq_p != seq1 and all(abs((seq1[k]-seq_p[k]) - round(seq1[k]-seq_p[k])) < 1e-4 for k in range(4)):
                            diffs = [round(seq1[k]-seq_p[k], 4) for k in range(4)]
                            log(f"  [INTRA-COL INT-SHIFT] {sname} col {ci+1} rows {vals[prev_i][0]}..{vals[prev_i+3][0]} vs {vals[i][0]}..{vals[i+3][0]} diffs={diffs} | {list(seq_p)} vs {list(seq1)}")
                else:
                    seen_frac[frac1] = i
        # Check cross-column fractional-digit preservation within sheet
        if ncols <= 30 and len(rows) <= 500:
            for c1 in range(ncols):
                for c2 in range(c1 + 1, ncols):
                    map1 = {r: v for r, v in col_floats[c1]}
                    map2 = {r: v for r, v in col_floats[c2]}
                    common = sorted(set(map1) & set(map2))
                    if len(common) < 4:
                        continue
                    match_rows = []
                    for r in common:
                        v1, v2 = map1[r], map2[r]
                        if abs(v1 - round(v1)) > 1e-3 and abs(v2 - round(v2)) > 1e-3:
                            d = v2 - v1
                            if abs(d - round(d)) < 1e-4 and abs(d) > 0.5:
                                match_rows.append((r, v1, v2, round(d)))
                    if len(match_rows) >= 3:
                        log(f"  [CROSS-COL INT-SHIFT] {sname} col {c1+1} vs col {c2+1}: {match_rows[:10]}")
    # Also inspect Figure 2C completely
    if "Figure 2C" in wb.sheetnames:
        ws2c = wb["Figure 2C"]
        log("\n--- Figure 2C full dump ---")
        for ri, row in enumerate(ws2c.iter_rows(values_only=True), 1):
            if any(x is not None for x in row):
                log(f"R{ri:2d}: {list(row[:12])}")
    wb.close()

# ==============================================================================
# CHECK 2: PMC9592609 (Dali Li co-author 9/23, Nat Commun 2022) PDF & XML check
# ==============================================================================
log("\n" + "=" * 80)
log("CHECK 2: PMC9592609 (Dali Li co-author, Nat Commun 2022) - Fig 7h vs ED Fig 15c & ED Fig 4c")
log("=" * 80)
pdfs_959 = list((BASE / "harvest").rglob("*PMC9592609*/*.pdf"))
xlsx_959 = list((BASE / "harvest").rglob("*PMC9592609*/*.xlsx"))
xmls_959 = list((BASE / "harvest").rglob("*PMC9592609*/*.xml"))
log(f"PDFs: {pdfs_959}\nXLSXs: {xlsx_959}\nXMLs: {xmls_959}")
if pdfs_959:
    snips = extract_pdf_snippets(pdfs_959[0], [r"Fig\.\s*7", r"Extended Data Fig\.\s*15", r"Extended Data Fig\.\s*4", r"D21", r"D30", r"D23", r"D32"], window=600)
    log(f"PDF snippet hits: {len(snips)}")
    for pno, pat, txt in snips[:25]:
        log(f"  [p.{pno} | {pat}] {txt}")
if xmls_959:
    xtxt = xmls_959[0].read_text(errors="ignore")
    for pat in [r"Fig\.\s*7", r"Extended Data Fig\.\s*15", r"Extended Data Fig\.\s*4", r"D21", r"D30"]:
        ms = list(re.finditer(pat, xtxt, re.IGNORECASE))
        log(f"  XML '{pat}' matches: {len(ms)}")
        for m in ms[:5]:
            log("    " + re.sub(r"<[^>]+>", " ", xtxt[max(0, m.start()-150):m.end()+400]).replace("\n", " "))
if xlsx_959:
    wb = openpyxl.load_workbook(xlsx_959[0], data_only=True)
    for sn in ["Extended Data Figure 4c", "Figure 7h", "Extended Data Figure 15c"]:
        if sn in wb.sheetnames:
            log(f"\n--- Sheet: {sn} ---")
            ws = wb[sn]
            for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
                if any(x is not None for x in row):
                    log(f"R{ri:2d}: {list(row[:16])}")
    wb.close()
    # Raw XML check for ED Fig 4c
    raw_4c = get_raw_xml_cells(xlsx_959[0], "Extended Data Figure 4c", [f"C{r}" for r in range(1,12)] + [f"J{r}" for r in range(1,12)])
    log("\n--- Raw XML Extended Data Figure 4c C vs J ---")
    for r in range(1, 11):
        log(f"R{r:2d}: C={raw_4c.get(f'C{r}')} | J={raw_4c.get(f'J{r}')}")

# ==============================================================================
# CHECK 3: PMC13031901 (Dali Li co-senior 17/19, Nat Commun 2026) raw XML precision
# ==============================================================================
log("\n" + "=" * 80)
log("CHECK 3: PMC13031901 (Dali Li co-senior, Nat Commun 2026) - Fig 5b & Supp Fig 9 raw XML")
log("=" * 80)
xlsx_130 = list((BASE / "harvest").rglob("*PMC13031901*/*.xlsx"))
log(f"XLSXs: {xlsx_130}")
for xf in xlsx_130:
    wb = openpyxl.load_workbook(xf, data_only=True)
    log(f"File {xf.name} sheets: {wb.sheetnames}")
    for sn in wb.sheetnames:
        if any(k in sn.lower() for k in ["fig 5", "fig5", "fig 9", "fig9"]):
            ws = wb[sn]
            log(f"\n--- {xf.name} :: {sn} ---")
            for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
                if ri <= 25 and any(x is not None for x in row):
                    log(f"R{ri:2d}: {list(row[:16])}")
            # Raw XML check
            cols = [f"{col}{r}" for col in ["G","H","I","J","K","L","M"] for r in range(1, 20)]
            raw = get_raw_xml_cells(xf, sn, cols)
            if "5" in sn:
                log("Raw XML J/K/L rows 6..15:")
                for r in range(6, 16):
                    log(f"  R{r:2d}: J={raw.get(f'J{r}')} | K={raw.get(f'K{r}')} | L={raw.get(f'L{r}')}")
            if "9" in sn:
                log("Raw XML G/H/I rows 1..15:")
                for r in range(1, 16):
                    log(f"  R{r:2d}: G={raw.get(f'G{r}')} | H={raw.get(f'H{r}')} | I={raw.get(f'I{r}')}")
    wb.close()

# Also check PMC9452296 (Dali Li Nature 2022) raw XML for Fig. 2g
log("\n" + "=" * 80)
log("CHECK 3B: PMC9452296 (Dali Li Nature 2022) - Fig. 2g raw XML")
log("=" * 80)
xlsx_945 = list((BASE / "harvest").rglob("*PMC9452296*/*.xlsx"))
log(f"XLSXs: {xlsx_945}")
for xf in xlsx_945:
    wb = openpyxl.load_workbook(xf, data_only=True)
    for sn in wb.sheetnames:
        if "2g" in sn.lower():
            log(f"Found {xf.name} :: {sn}")
            ws = wb[sn]
            for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
                if any(x is not None for x in row):
                    log(f"R{ri:2d}: {list(row[:15])}")
            raw = get_raw_xml_cells(xf, sn, [f"{c}{r}" for c in ["A","B","C","D","E","F","G","H","I","J"] for r in range(1, 10)])
            for r in range(1, 9):
                log(f"  RAW R{r}: " + " | ".join(f"{c}={raw.get(f'{c}{r}',{}).get('v')}(f={raw.get(f'{c}{r}',{}).get('f')})" for c in ["A","B","C","D","E","F","G","H"]))
    wb.close()

# ==============================================================================
# CHECK 4: PMC11707242 (Yang Yu co-author 23/26, STTT 2025) - Metabolome Isomer Check!
# ==============================================================================
log("\n" + "=" * 80)
log("CHECK 4: PMC11707242 (Yang Yu co-author, STTT 2025) - Metabolome Row 452 vs Row 626 Isomer Check")
log("=" * 80)
xlsx_117 = list((BASE / "harvest").rglob("*PMC11707242*/*.xlsx"))
log(f"XLSXs: {xlsx_117}")
for xf in xlsx_117:
    wb = openpyxl.load_workbook(xf, data_only=True, read_only=True)
    for sn in wb.sheetnames:
        if "metabolome" in sn.lower() or "9a" in sn.lower():
            ws = wb[sn]
            log(f"File {xf.name} :: {sn}")
            want = {1, 2, 3, 451, 452, 453, 625, 626, 627}
            for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
                if ri in want:
                    log(f"  R{ri:3d}: {list(row[:20])}")
                if ri > 630:
                    break
    wb.close()

# ==============================================================================
# CHECK 5: PMC6677882 (Yanan Du 2019 Sfigure23 ÷4.5) & PMC11695936 (Yanan Du 2025 Fig.2 vs Fig.S1, Fig.5 vs Fig.S5/S12)
# ==============================================================================
log("\n" + "=" * 80)
log("CHECK 5A: PMC6677882 (Yanan Du 2019) - Sfigure23 & Sfigure20a vs Sfigure22b")
log("=" * 80)
xlsx_667 = list((BASE / "harvest").rglob("*PMC6677882*/*.xlsx"))
pdfs_667 = list((BASE / "harvest").rglob("*PMC6677882*/*.pdf"))
log(f"XLSXs: {xlsx_667}, PDFs: {pdfs_667}")
for xf in xlsx_667:
    wb = openpyxl.load_workbook(xf, data_only=True)
    for sn in wb.sheetnames:
        if any(k in sn.lower() for k in ["23", "20", "22"]):
            ws = wb[sn]
            log(f"\n--- {xf.name} :: {sn} ---")
            for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
                if ri <= 25 and any(x is not None for x in row):
                    log(f"  R{ri:2d}: {list(row[:12])}")
    wb.close()
if pdfs_667:
    snips = extract_pdf_snippets(pdfs_667[0], [r"Supplementary Fig\.\s*23", r"Supplementary Figure\s*23", r"Fig\.\s*S23", r"4\.5", r"Supplementary Fig\.\s*20", r"Supplementary Fig\.\s*22"], window=350)
    for pno, pat, txt in snips[:12]:
        log(f"  [p.{pno} | {pat}] {txt}")

log("\n" + "=" * 80)
log("CHECK 5B: PMC11695936 (Yanan Du 2025) - Fig.2 vs Fig.S1 (Chive vs Autoclaved chive) & Fig.5 vs S5/S12")
log("=" * 80)
xlsx_1169 = list((BASE / "harvest").rglob("*PMC11695936*/*.xlsx"))
pdfs_1169 = list((BASE / "harvest").rglob("*PMC11695936*/*.pdf"))
xmls_1169 = list((BASE / "harvest").rglob("*PMC11695936*/*.xml"))
log(f"XLSXs: {xlsx_1169}, PDFs: {pdfs_1169}, XMLs: {xmls_1169}")
for xf in xlsx_1169:
    wb = openpyxl.load_workbook(xf, data_only=True)
    log(f"Sheets in {xf.name}: {wb.sheetnames}")
    for sn in wb.sheetnames:
        if any(k in sn.lower() for k in ["fig. 2", "fig 2", "s1", "fig. 5", "fig 5", "s5", "s12"]):
            ws = wb[sn]
            log(f"\n--- {xf.name} :: {sn} ---")
            for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
                if ri <= 15 and any(x is not None for x in row):
                    log(f"  R{ri:2d}: {list(row[:12])}")
    wb.close()
if pdfs_1169:
    snips = extract_pdf_snippets(pdfs_1169[0], [r"autoclaved", r"Fig\.\s*S1\b", r"Fig\.\s*S5\b", r"Fig\.\s*S12\b", r"Fig\.\s*2\b", r"Fig\.\s*5\b"], window=400)
    for pno, pat, txt in snips[:18]:
        log(f"  [p.{pno} | {pat}] {txt}")

# ==============================================================================
# CHECK 6: Check PMC13470269 (Dali Li co-author, Comm Med 2026) raw XML for Fig 6.D-F & Fig S4.C
# ==============================================================================
log("\n" + "=" * 80)
log("CHECK 6: PMC13470269 (Dali Li co-author, Comm Med 2026) - Raw XML Fig 6.D-F & Fig S4.C + PDF captions")
log("=" * 80)
xlsx_134 = list((BASE / "harvest").rglob("*PMC13470269*/*.xlsx"))
pdfs_134 = list((BASE / "harvest").rglob("*PMC13470269*/*.pdf"))
log(f"XLSXs: {xlsx_134}, PDFs: {pdfs_134}")
if xlsx_134:
    raw_6 = get_raw_xml_cells(xlsx_134[0], "Fig 6.D-F", [f"{c}{r}" for c in ["A","I","J","K","L","M","N","O","P","Q","R","S","T","U","V"] for r in [12, 13, 37, 38, 39, 40]])
    for r in [12, 13, 37, 38, 39, 40]:
        vals = [f"{c}={raw_6.get(f'{c}{r}',{}).get('v')}(f={raw_6.get(f'{c}{r}',{}).get('f')})" for c in ["A","I","J","K","L","M","N","O","P","Q","R","S","T","U","V"]]
        log(f"  Fig 6.D-F R{r:2d}: " + " | ".join(vals))
    raw_s4 = get_raw_xml_cells(xlsx_134[0], "Fig S4.C", [f"{c}{r}" for c in ["A","B","C","D","E","L","M","N","O"] for r in range(1, 15)])
    for r in range(1, 14):
        vals = [f"{c}={raw_s4.get(f'{c}{r}',{}).get('v')}(f={raw_s4.get(f'{c}{r}',{}).get('f')})" for c in ["A","B","C","D","E","L","M","N","O"]]
        log(f"  Fig S4.C R{r:2d}: " + " | ".join(vals))

# ==============================================================================
# CHECK 7: Check PMC6744433 (Dali Li co-author, Nat Commun 2019) raw XML for Figure 3 & Supp Fig 1b
# ==============================================================================
log("\n" + "=" * 80)
log("CHECK 7: PMC6744433 (Dali Li co-author, Nat Commun 2019) - Raw XML Figure 3")
log("=" * 80)
xlsx_674 = list((BASE / "harvest").rglob("*PMC6744433*/*.xlsx"))
if xlsx_674:
    raw_3 = get_raw_xml_cells(xlsx_674[0], "Figure 3", [f"{c}{r}" for c in ["A","B","C","D","E","F","G","H"] for r in range(16, 36)])
    for r in range(16, 36):
        vals = [f"{c}={raw_3.get(f'{c}{r}',{}).get('v')}(f={raw_3.get(f'{c}{r}',{}).get('f')})" for c in ["A","B","C","D","E","F","G"]]
        if any("None(f=None)" not in x for x in vals):
            log(f"  Figure 3 R{r:2d}: " + " | ".join(vals))

# ==============================================================================
# CHECK 8: Check if Yang Yu is an author on Agent 20's PKU3H Nat Metab 2024 10.1038/s42255-024-01041-8
# ==============================================================================
log("\n" + "=" * 80)
log("CHECK 8: PKU3H Ring 3 cross-link (10.1038/s42255-024-01041-8) vs Yang Yu portfolio")
log("=" * 80)
with open(PORTFOLIOS) as f:
    pf = json.load(f)
found_pku = False
for lab, pdata in (pf.items() if isinstance(pf, dict) else []):
    plist = pdata.get("papers", []) if isinstance(pdata, dict) else (pdata if isinstance(pdata, list) else [])
    for p in plist:
        if isinstance(p, dict) and "s42255-024-01041-8" in str(p.get("doi", "")).lower():
            log(f"FOUND in {lab}: {p.get('pmid')} | {p.get('title')}")
            found_pku = True
if not found_pku:
    log("10.1038/s42255-024-01041-8 is NOT in Yang Yu's 2016-2026 author portfolio (distinct PKU3H group: Rong Li / Changtao Jiang / Jie Qiao / Yanli Pang, NSFC 31925021; Ring 3 institutional context only).")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {OUT} ({len(lines)} lines)")

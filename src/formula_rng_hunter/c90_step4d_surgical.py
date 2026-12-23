#!/usr/bin/env python3
"""
Cluster C90 Step 4d: Surgical Deep Verification (Raw 15-dec OOXML, docProps, Full Block Dumps,
PMC XML Figure Legends, Live Publisher Retraction/Author HTML Checks, Exact Statcheck Recomputations,
and Historical Errata Titles).
"""
import json
import math
import re
import subprocess
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl
import numpy as np
from scipy import stats

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c90_sweep_results.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
WB_MAP = {(w["pmid"], w["file"]): Path(w["path"]) for w in S3["workbooks"]}

def find_wb(pmid, substr):
    for (pm, fn), p in WB_MAP.items():
        if pm == pmid and substr in fn:
            return p
    return None

def get_all_wbs(pmid):
    return sorted([(fn, p) for (pm, fn), p in WB_MAP.items() if pm == pmid])

def get_docprops(path):
    out = {}
    try:
        with zipfile.ZipFile(path) as zf:
            if "docProps/core.xml" in zf.namelist():
                txt = zf.read("docProps/core.xml").decode("utf-8", errors="ignore")
                for tag in ("creator", "lastModifiedBy", "created", "modified"):
                    m = re.search(rf"<[^:>]*:?{tag}[^>]*>([^<]+)<", txt)
                    if m:
                        out[tag] = m.group(1)
    except Exception as e:
        out["err"] = str(e)
    return out

def raw_sheet_cells(path, sheet_name, cell_refs):
    """Read exact raw OOXML <f> and <v> strings for specific cell coordinates."""
    res = {}
    try:
        with zipfile.ZipFile(path) as zf:
            wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
            rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_xml}
            sst = []
            if "xl/sharedStrings.xml" in zf.namelist():
                sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                for si in sroot:
                    sst.append("".join(t.text or "" for t in si.iter() if t.tag.endswith("}t")))
            target = None
            for sh in wb_xml.iter():
                if sh.tag.endswith("}sheet"):
                    nm = sh.attrib.get("name", "")
                    if nm == sheet_name or nm.strip() == sheet_name.strip():
                        rid = next((v for k, v in sh.attrib.items() if k.endswith("}id")), None)
                        if rid and rid in rmap:
                            target = rmap[rid].lstrip("/")
                            if not target.startswith("xl/"):
                                target = "xl/" + target
                        break
            if not target or target not in zf.namelist():
                return {"_err": f"sheet {sheet_name} not found"}
            wanted = set(cell_refs)
            root = ET.fromstring(zf.read(target))
            for c in root.iter():
                if c.tag.endswith("}c"):
                    ref = c.attrib.get("r", "")
                    if ref in wanted:
                        t = c.attrib.get("t", "")
                        f_txt = None
                        v_txt = None
                        for ch in c:
                            if ch.tag.endswith("}f"):
                                f_txt = ch.text or ""
                            elif ch.tag.endswith("}v"):
                                v_txt = ch.text or ""
                        if t == "s" and v_txt is not None and v_txt.isdigit():
                            v_txt = f"STR:{sst[int(v_txt)]}"
                        res[ref] = {"f": f_txt, "v": v_txt}
    except Exception as e:
        res["_err"] = str(e)
    return res

def dump_grid(path, sheet_name, r1, r2, c1=1, c2=20, prec=6):
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    sn = sheet_name if sheet_name in wb.sheetnames else next((s for s in wb.sheetnames if s.strip() == sheet_name.strip()), None)
    if not sn:
        print(f"  [WARN] {sheet_name} not in {wb.sheetnames}")
        wb.close()
        return
    ws = wb[sn]
    print(f"  GRID {path.name}::{sn} R{r1}..{r2} C{c1}..{c2}:")
    for r_idx, row in enumerate(ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True), r1):
        vals = [round(v, prec) if isinstance(v, float) else (str(v)[:24] if v is not None else "") for v in row]
        while vals and vals[-1] == "":
            vals.pop()
        if vals:
            print(f"    R{r_idx:3d}: {vals}")
    wb.close()

def xml_find_all(pmid, pat, max_hits=4, before=80, after=320):
    p = PMAP.get(pmid, {})
    xp = XML_DIR / f"{p.get('pmcid','')}.xml"
    if not xp.exists():
        return []
    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xp.read_text(encoding="utf-8", errors="ignore")))
    return [txt[max(0, m.start()-before):m.end()+after] for m in list(re.finditer(pat, txt, re.I))[:max_hits]]

def check_publisher_live(pmid):
    p = PMAP.get(pmid, {})
    doi = p.get("doi", "")
    url = f"https://doi.org/{doi}" if doi else ""
    info = {"pmid": pmid, "doi": doi, "retracted": False, "correction": False, "corr_authors": [], "affil_check": ""}
    if not doi:
        return info
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", "15", "-A", "Mozilla/5.0", url], capture_output=True, text=True)
    html = r.stdout
    info["html_len"] = len(html)
    # Check retraction / correction banners
    if re.search(r"Retraction Note|This article has been retracted|RETRACTED ARTICLE", html, re.I):
        info["retracted"] = True
    corr_m = re.findall(r"(Author Correction|Publisher Correction|Corrigendum|Erratum)[^<]{0,120}", html, re.I)
    if corr_m:
        info["correction"] = list(dict.fromkeys(corr_m))[:3]
    # Extract corresponding authors from Nature/Springer HTML
    ca = re.findall(r'Correspondence to\s*<[^>]+>([^<]+)<', html)
    if not ca:
        ca = re.findall(r'id="corresp-c\d+"[^>]*>([^<]+)<', html)
    if ca:
        info["corr_authors"] = list(dict.fromkeys([c.strip() for c in ca]))
    # Also check PMC XML <corresp>
    xp = XML_DIR / f"{p.get('pmcid','')}.xml"
    if xp.exists():
        xtxt = xp.read_text(encoding="utf-8", errors="ignore")
        cm = re.findall(r"<corresp[^>]*>(.*?)</corresp>", xtxt, re.S)
        if cm:
            info["xml_corresp"] = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c)).strip()[:240] for c in cm[:3]]
        # Author list with positions
        aus = [a["full_name"] for a in p.get("authors", [])]
        info["n_authors"] = len(aus)
        info["first_last"] = f"{aus[0]} ... {aus[-1]}" if aus else ""
    return info

# ==============================================================================
# 0. REAL SERVER DATE & 42067188 LIVE BIOPROJECT LOCKOUT
# ==============================================================================
print("==================== 0. REAL DATE & PMID 42067188 LOCKOUT ====================")
r_dt = subprocess.run(["curl", "-sI", "--max-time", "10", "https://www.ncbi.nlm.nih.gov/"], capture_output=True, text=True)
for line in r_dt.stdout.splitlines():
    if line.lower().startswith("date:"):
        print("  NCBI HTTP", line)
r_bp = subprocess.run(["curl", "-sSL", "--max-time", "15", "https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1438973"], capture_output=True, text=True)
bp_txt = re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", r_bp.stdout, flags=re.S))
for kw in ("PRJNA1438973", "No items found", "not found", "error", "BioProject"):
    m = re.search(kw, bp_txt, re.I)
    if m:
        print(f"  BioProject HTML [{kw}]:", bp_txt[max(0, m.start()-40):m.end()+140])
        break
print("  42067188 meta:", json.dumps(check_publisher_live("42067188"), ensure_ascii=False))
p4206 = PMAP["42067188"]
for i, a in enumerate(p4206.get("authors", []), 1):
    print(f"    au#{i}: {a['full_name']} | {a.get('affiliations',[])[:1]}")

# ==============================================================================
# 1. A1a USTC LI BAI: PMID 38332012 (Full audit of ALL 14 xlsx + XML legends)
# ==============================================================================
print("\n==================== 1. PMID 38332012 (USTC Li Bai*) ====================")
print("  LIVE:", json.dumps(check_publisher_live("38332012"), ensure_ascii=False))
for fn, p in get_all_wbs("38332012"):
    dp = get_docprops(p)
    # Check exact dup runs >= 5 in every column of every sheet
    wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
    dups = []
    for sn in wb.sheetnames:
        ws = wb[sn]
        cols = {}
        for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=600, max_col=30, values_only=True), 1):
            for c_idx, v in enumerate(row, 1):
                if isinstance(v, (int, float)) and not isinstance(v, bool) and v != 0:
                    cols.setdefault(c_idx, []).append((r_idx, float(v)))
        for c_idx, arr in cols.items():
            # self-duplicate blocks length >= 8
            n = len(arr)
            seen = {}
            for i in range(n - 7):
                sig = tuple(round(arr[k][1], 5) for k in range(i, i + 8))
                if len(set(sig)) >= 5:
                    if sig in seen and i >= seen[sig] + 8:
                        dups.append((sn, f"C{c_idx}", f"R{arr[seen[sig]][0]}==R{arr[i][0]}", sig[:3]))
                        break
                    elif sig not in seen:
                        seen[sig] = i
    wb.close()
    if dups or fn in ("Fig.1_source_data.xlsx", "Fig.3_source_data.xlsx", "Fig.6_source_data.xlsx", "Fig.8_source_data.xlsx"):
        print(f"  {fn} | docProps={dp} | dups={dups[:5]}")
# Verify exact 15-decimal XML for Fig.1 v, Fig.3 j, Fig.6 g, Fig.8 q
for fn, sh, refs in [
    ("Fig.1_source_data.xlsx", "v", ["A112", "A152", "A113", "A153", "A151", "A191"]),
    ("Fig.3_source_data.xlsx", "j", ["B70", "B93", "B84", "B107", "B167", "B180", "B179", "B192", "B85", "B193"]),
    ("Fig.6_source_data.xlsx", "g", ["A2", "A19", "A35", "A17", "A34", "A50", "B20", "B56", "B55", "B91"]),
    ("Fig.8_source_data.xlsx", "q", ["A3", "D3", "A7", "D7"]),
]:
    wbp = find_wb("38332012", fn)
    if wbp:
        print(f"  RAW_XML {fn}::{sh}:", raw_sheet_cells(wbp, sh, refs))
for pat in (r"Fig\.\s*1[^\n]{0,40}v|v\s+Speed|Periphery", r"Fig\.\s*3[^\n]{0,40}j|Lyz2", r"ZCL278", r"Anti-VCAM1|Anti-CD49d"):
    for h in xml_find_all("38332012", pat, 1, 40, 220):
        print(f"  XML[{pat[:15]}]:", h)

# ==============================================================================
# 2. A1b AHMU HUA WANG: PMID 40045031 & PMID 41547848
# ==============================================================================
print("\n==================== 2. PMID 40045031 (Nat Immunol 2025, Hua Wang co-au) ====================")
print("  LIVE:", json.dumps(check_publisher_live("40045031"), ensure_ascii=False))
for i, a in enumerate(PMAP["40045031"].get("authors", []), 1):
    if "Hua Wang" in a["full_name"] or i in (1, len(PMAP["40045031"]["authors"])):
        print(f"    au#{i}/{len(PMAP['40045031']['authors'])}: {a['full_name']} | {a.get('affiliations',[])[:1]}")
print("  RAW MOESM6::4i Ddx18 vs Hspd1:", raw_sheet_cells(find_wb("40045031", "MOESM6"), "4i", ["A111","B111","C111","G111","A116","B116","C116","G116"]))
print("  RAW MOESM14::4a Dctpp1 vs Atp5k:", raw_sheet_cells(find_wb("40045031", "MOESM14"), "4a", ["B39","C39","D39","H39","B49","C49","D49","H49"]))
print("  RAW MOESM15::5d vs 5e:", raw_sheet_cells(find_wb("40045031", "MOESM15"), "5d", ["A3","B3","C3","B6","C6"]), "||", raw_sheet_cells(find_wb("40045031", "MOESM15"), "5e", ["A3","B3","C3","B6","C6"]))
print("  docProps MOESM6/14/15:", get_docprops(find_wb("40045031", "MOESM6")), get_docprops(find_wb("40045031", "MOESM15")))
for h in xml_find_all("40045031", r"AmCyan|Extended Data Fig\.\s*5|Fig\.\s*4i", 2, 40, 220):
    print("  XML:", h)

print("\n==================== 3. PMID 41547848 (Nat Commun 2026, Hua Wang co-au) ====================")
print("  LIVE:", json.dumps(check_publisher_live("41547848"), ensure_ascii=False))
for i, a in enumerate(PMAP["41547848"].get("authors", []), 1):
    if "Hua Wang" in a["full_name"] or i in (1, len(PMAP["41547848"]["authors"])):
        print(f"    au#{i}/{len(PMAP['41547848']['authors'])}: {a['full_name']} | {a.get('affiliations',[])[:1]}")
wbp = find_wb("41547848", "MOESM12")
print("  docProps MOESM12:", get_docprops(wbp))
dump_grid(wbp, "Fig.3e", 1, 5, 1, 20)
dump_grid(wbp, "Supplementary Figure 7b", 1, 5, 1, 40)
dump_grid(wbp, "Supplementary Figure 7c", 1, 5, 1, 40)
print("  RAW Fig.3e B2/L2 B14/L14:", raw_sheet_cells(wbp, "Fig.3e", ["B2","L2","B8","L8","B14","L14"]))
print("  RAW SF7b vs SF7c AH2:AJ2:", raw_sheet_cells(wbp, "Supplementary Figure 7b", ["AH2","AI2","AJ2","AH13","AJ13"]), "||", raw_sheet_cells(wbp, "Supplementary Figure 7c", ["AH2","AI2","AJ2","AH13","AJ13"]))
for h in xml_find_all("41547848", r"Supplementary Fig\.\s*7|Fig\.\s*3e", 2, 40, 240):
    print("  XML:", h)

# ==============================================================================
# 3. A3 PKU LIANGYI CHEN (WITHOUT TaoXu/HuishengLiu): 38693121, 38514666, 39003281, 41387403, 32989318
# ==============================================================================
print("\n==================== 4. PMID 38693121 (Nat Commun 2024 Pingping Li / Liangyi Chen) ====================")
print("  LIVE:", json.dumps(check_publisher_live("38693121"), ensure_ascii=False))
for i, a in enumerate(PMAP["38693121"].get("authors", []), 1):
    if "Liangyi" in a["full_name"] or "Pingping" in a["full_name"] or i == 1:
        print(f"    au#{i}/{len(PMAP['38693121']['authors'])}: {a['full_name']}")
wbp = find_wb("38693121", "MOESM4")
print("  docProps:", get_docprops(wbp))
dump_grid(wbp, "Fig3c", 1, 10, 1, 18)
dump_grid(wbp, "Fig4c", 1, 11, 1, 16)
# Check full extent of Fig6o duplication
wb_o = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
ws_o = wb_o["Fig6o"]
rows_o = [list(r) for r in ws_o.iter_rows(min_row=1, max_row=65, max_col=50, values_only=True)]
wb_o.close()
print("  Fig6o headers R1..R5 (cols 1..8):", [[str(x)[:16] if x is not None else "" for x in rows_o[i][:8]] for i in range(5)])
eq_pairs = []
for i in range(len(rows_o)):
    for j in range(i+1, len(rows_o)):
        v1 = [round(x,5) for x in rows_o[i][3:49] if isinstance(x,(int,float))]
        v2 = [round(x,5) for x in rows_o[j][3:49] if isinstance(x,(int,float))]
        if len(v1) >= 20 and v1 == v2:
            eq_pairs.append((i+1, rows_o[i][2], j+1, rows_o[j][2], len(v1)))
print(f"  Fig6o identical 46-col rows ({len(eq_pairs)} pairs):", eq_pairs[:15])
print("  RAW Fig3c M4:M9 vs Fig4c J5:J10:", raw_sheet_cells(wbp, "Fig3c", ["M4","M5","M9","Q5","Q9"]), "||", raw_sheet_cells(wbp, "Fig4c", ["J5","J6","J10","N6","N10"]))
for h in xml_find_all("38693121", r"Clodronate|Fig\.\s*3c|Fig\.\s*4c|Fig\.\s*6o", 3, 40, 220):
    print("  XML:", h)

print("\n==================== 5. PMID 38514666 (Nat Commun 2024 Pingping Li / Liangyi Chen) ====================")
print("  LIVE:", json.dumps(check_publisher_live("38514666"), ensure_ascii=False))
for h in xml_find_all("38514666", r"Fig\.\s*1[^\n]{0,120}b|Fig\.\s*1[^\n]{0,120}j|db/db", 3, 40, 260):
    print("  XML:", h)

print("\n==================== 6. PMID 39003281 (Nat Commun 2024 Kieffer / Liangyi Chen) ====================")
print("  LIVE:", json.dumps(check_publisher_live("39003281"), ensure_ascii=False))
dump_grid(find_wb("39003281", "MOESM7"), "Suppl Fig. 3b-3d", 1, 42, 1, 10)
print("  RAW ISL1 R18 vs R35:", raw_sheet_cells(find_wb("39003281", "MOESM7"), "Suppl Fig. 3b-3d", ["A18","B18","D18","G18","A35","B35","D35","G35"]))
for h in xml_find_all("39003281", r"Supplementary Fig\.\s*3|ISL1", 2, 40, 240):
    print("  XML:", h)

print("\n==================== 7. PMID 41387403 (Nat Commun 2025 Zhixing Chen / Liangyi Chen) ====================")
print("  LIVE:", json.dumps(check_publisher_live("41387403"), ensure_ascii=False))
wbp = find_wb("41387403", "Fig5")
wb_5 = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
for sn in ("Figure 5c", "Figure 5d"):
    ws = wb_5[sn]
    vals = [(r_idx, r[2], r[3]) for r_idx, r in enumerate(ws.iter_rows(min_row=1, max_row=320, max_col=6, values_only=True), 1) if len(r) >= 4 and r[2] is not None]
    print(f"  {sn}: total_nonempty={len(vals)}, first={vals[:2]}, last={vals[-2:]}")
wb_5.close()
for h in xml_find_all("41387403", r"Fig\.\s*5c|Fig\.\s*5d|distance", 2, 40, 260):
    print("  XML:", h)

print("\n==================== 8. PMID 32989318 (Nat Methods 2020 Yulong Li / Liangyi Chen) ====================")
print("  LIVE:", json.dumps(check_publisher_live("32989318"), ensure_ascii=False))
wbp = find_wb("32989318", "MOESM7")
dump_grid(wbp, "extended data fig4b", 1, 35, 1, 8)
print("  RAW ED Fig4b R3,R15,R20,R21:", raw_sheet_cells(wbp, "extended data fig4b", ["B3","D3","C3","E3","B20","D20","B21","D21"]))
for h in xml_find_all("32989318", r"Extended Data Fig\.\s*4|GFP-M3R", 2, 40, 260):
    print("  XML:", h)

# ==============================================================================
# 4. HUB B1: CAS ION / CEBSIT SHANGHAI
# ==============================================================================
print("\n==================== 9. PMID 41339550 (2026 Nature, Zhen Liu*) ====================")
print("  LIVE:", json.dumps(check_publisher_live("41339550"), ensure_ascii=False))
wbp = find_wb("41339550", "MOESM38")
print("  docProps MOESM38:", get_docprops(wbp))
print("  RAW ED Fig 2j ITGA5(R4) vs TP63(R9) vs NR2F2(R12):", raw_sheet_cells(wbp, "Extended Data Fig. 2j",
    ["A4","B4","C4","D4","E4","F4","G4","A9","B9","C9","D9","E9","F9","G9","A12","C12","D12","E12"]))
# Check log2 values of ED Fig 2j!
wb_z = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
for r_idx, row in enumerate(wb_z["Extended Data Fig. 2j"].iter_rows(min_row=3, max_row=13, max_col=7, values_only=True), 3):
    l2 = [round(math.log2(x), 4) if isinstance(x, (int, float)) and x > 0 else x for x in row[1:7]]
    print(f"    R{r_idx:2d} {str(row[0]):6s} log2={l2}")
wb_z.close()

print("\n==================== 10. PMID 40664653 (2025 Nat Commun, Zhen Liu*) ====================")
print("  LIVE:", json.dumps(check_publisher_live("40664653"), ensure_ascii=False))
wbp = find_wb("40664653", "MOESM6")
print("  docProps MOESM6:", get_docprops(wbp))
dump_grid(wbp, "Fig. 4E", 70, 83, 7, 13)
dump_grid(wbp, "Fig. 5B", 5, 18, 20, 25)
print("  RAW Fig.4E K72..K80:", raw_sheet_cells(wbp, "Fig. 4E", ["H72","J72","K72","H73","J73","K73","H80","J80","K80"]))
print("  RAW Fig.5B X7..X15:", raw_sheet_cells(wbp, "Fig. 5B", ["U7","W7","X7","U8","W8","X8","U9","W9","X9"]))

print("\n==================== 11. PMID 39779911 (2025 Nat Aging, Haibo Zhou*) ====================")
print("  LIVE:", json.dumps(check_publisher_live("39779911"), ensure_ascii=False))
wbp = find_wb("39779911", "MOESM19")
print("  docProps MOESM19:", get_docprops(wbp))
dump_grid(wbp, "Extended Data Fig. 6b", 1, 35, 1, 14)
print("  RAW ED Fig 6b LCN2(B) vs GFAP(H):", raw_sheet_cells(wbp, "Extended Data Fig. 6b",
    ["B3","H3","B4","H4","B7","H7","B16","H16","B17","H17","B18","H18","B30","H30","B31","H31","B32","H32","B33","H33"]))

print("\n==================== 12. PMID 40877834 (2025 BMC Biol, Fuqiang Xu*) ====================")
print("  LIVE:", json.dumps(check_publisher_live("40877834"), ensure_ascii=False))
wbp = find_wb("40877834", "MOESM2")
print("  docProps MOESM2:", get_docprops(wbp))
print("  RAW ENE-type #1(R3) vs #17(R19), #2(R4) vs #19(R21), #3(R5) vs #18(R20):",
      raw_sheet_cells(wbp, "ENE-type", ["B3","I3","M3","B19","I19","M19","B4","C4","G4","B21","C21","G21","B5","C5","I5","T5","B20","C20","I20","T20"]))
# Check if any other sheets in MOESM2 have row clones!
wb_f = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
print("  MOESM2 sheets:", wb_f.sheetnames)
for sn in wb_f.sheetnames:
    ws = wb_f[sn]
    seen = {}
    hits = []
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=100, max_col=25, values_only=True), 1):
        nums = tuple(round(v, 4) for v in row if isinstance(v, (int, float)) and not isinstance(v, bool))
        if len(nums) >= 6 and len(set(nums)) >= 4:
            if nums in seen:
                hits.append((seen[nums], r_idx, row[1] if len(row)>1 else ""))
            else:
                seen[nums] = r_idx
    if hits:
        print(f"    Sheet {sn} exact row clones:", hits)
wb_f.close()

print("\n==================== 13. PMID 40835610 (2025 Nat Commun, Jiu-Lin Du*) ====================")
print("  LIVE:", json.dumps(check_publisher_live("40835610"), ensure_ascii=False))
wbp = find_wb("40835610", "MOESM18")
dump_grid(wbp, "Fig5", 1, 10, 17, 42)
for h in xml_find_all("40835610", r"Fig\.\s*5h|Ipsi", 2, 40, 260):
    print("  XML:", h)

print("\n==================== 14. PMID 40114026 (2025 Nat Metab, Zhe Zhang*) ====================")
print("  LIVE:", json.dumps(check_publisher_live("40114026"), ensure_ascii=False))
wbp3 = find_wb("40114026", "MOESM3")
print("  docProps MOESM3:", get_docprops(wbp3))
dump_grid(wbp3, "fig2q", 1, 12, 1, 28)
dump_grid(wbp3, "fig2b", 1, 8, 1, 12)
dump_grid(wbp3, "fig2c", 1, 8, 1, 12)
print("  RAW fig2q F7:J8 vs T4:X5:", raw_sheet_cells(wbp3, "fig2q", ["F2","F7","G7","J7","F8","J8","T2","T4","U4","X4","T5","X5"]))
for h in xml_find_all("40114026", r"Fig\.\s*2b|Fig\.\s*2c|Fig\.\s*2q", 3, 40, 240):
    print("  XML:", h)

print("\n==================== 15. CAS ION CLEARANCE CHECKS (42660953, 41981336, 42271064, 41365899, 41285817) ====================")
wbp = find_wb("42660953", "MOESM4")
dump_grid(wbp, "Figure 4", 142, 166, 1, 6)
dump_grid(wbp, "Figure 4", 198, 212, 1, 6)
dump_grid(wbp, "Supplement 9", 246, 254, 5, 14)
print("  42660953 LIVE:", json.dumps(check_publisher_live("42660953"), ensure_ascii=False))
for h in xml_find_all("42271064", r"10\s*s bias|-1 bias|panel f|panel g|inter-trial", 2, 40, 240):
    print("  42271064 XML:", h)
dump_grid(find_wb("41365899", "MOESM9"), "Fig. 4", 1, 5, 1, 20)
dump_grid(find_wb("41285817", "MOESM4"), "Fig 2", 54, 65, 9, 17)
# Check 41981336 Fig3 M28:M88 vs O4:O64
wb_m = openpyxl.load_workbook(find_wb("41981336", "MOESM2"), data_only=True, read_only=True)
ws_m = wb_m["Fig3"]
rows_m = [list(r) for r in ws_m.iter_rows(min_row=1, max_row=90, max_col=18, values_only=True)]
wb_m.close()
print("  41981336 Fig3 headers R1..R4 cols 10..16:", [[r[i] for i in range(9, min(16, len(r)))] for r in rows_m[:4]])
print("  41981336 Fig3 M28..M33 vs O4..O9:", [rows_m[r][12] for r in range(27, 33)], "vs", [rows_m[r][14] for r in range(3, 9)])

# ==============================================================================
# 5. HUB B2: AHMU HEFEI RING-3
# ==============================================================================
print("\n==================== 16. PMID 40595466 (2025 Nat Commun, Gangqiao Zhou / AHMU) ====================")
print("  LIVE:", json.dumps(check_publisher_live("40595466"), ensure_ascii=False))
for i, a in enumerate(PMAP["40595466"].get("authors", []), 1):
    aff = " | ".join(a.get("affiliations", []))
    if "Anhui" in aff or i in (1, len(PMAP["40595466"]["authors"])):
        print(f"    au#{i}/{len(PMAP['40595466']['authors'])}: {a['full_name']} | {aff[:120]}")
wbp = find_wb("40595466", "MOESM17")
print("  docProps MOESM17:", get_docprops(wbp))
dump_grid(wbp, "Fig.4f", 1, 46, 1, 13)
dump_grid(wbp, "Fig.4s", 1, 46, 1, 13)
print("  RAW Fig.4s PLT(R20,R25) vs RBC(R37,R42):", raw_sheet_cells(wbp, "Fig.4s", ["B19","C20","L20","C25","L25","B36","C37","L37","C42","L42"]))
print("  RAW Fig.4f WBC(R7,R8) vs R41,R42:", raw_sheet_cells(wbp, "Fig.4f", ["B2","C7","L7","C8","L8","B36","C41","L41","C42","L42"]))

print("\n==================== 17. PMID 41436871 (2025 Commun Biol, Jiajie Tu* AHMU) ====================")
print("  LIVE:", json.dumps(check_publisher_live("41436871"), ensure_ascii=False))
wbp = find_wb("41436871", "MOESM3")
print("  docProps MOESM3:", get_docprops(wbp))
dump_grid(wbp, "Figure S6", 37, 49, 1, 18)
print("  RAW Fig S6-B R40,R43,R44:", raw_sheet_cells(wbp, "Figure S6", ["C40","D40","H40","J40","K40","O40","C44","D44","H44","J44","K44","O44"]))
# Compute exact difference matrix (Vehicle control(IL-21) - Vehicle control) for Days 0..24!
wb_j = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
ws_j = wb_j["Figure S6"]
print("  Fig S6-B Exact Diff Matrix [Veh(IL-21) - Veh] across 7 mice x 9 days:")
for r_idx, row in enumerate(ws_j.iter_rows(min_row=39, max_row=47, min_col=2, max_col=16, values_only=True), 39):
    day = row[0]
    a = row[1:8]
    b = row[8:15]
    diffs = [round(float(y)-float(x), 2) if isinstance(x,(int,float)) and isinstance(y,(int,float)) else None for x,y in zip(a,b)]
    exact_cnt = sum(1 for d in diffs if d == 0.0)
    int_cnt = sum(1 for d in diffs if d is not None and abs(d - round(d)) < 1e-6)
    print(f"    Day {str(day):2s}: diffs={diffs} | exact_0={exact_cnt}/7, exact_int={int_cnt}/7")
wb_j.close()

print("\n==================== 18. PMID 42711296 (2026 Nat Commun, Zongwei Li* / AHMU) ====================")
print("  LIVE:", json.dumps(check_publisher_live("42711296"), ensure_ascii=False))
for i, a in enumerate(PMAP["42711296"].get("authors", []), 1):
    aff = " | ".join(a.get("affiliations", []))
    if "Anhui" in aff or i in (1, len(PMAP["42711296"]["authors"])):
        print(f"    au#{i}/{len(PMAP['42711296']['authors'])}: {a['full_name']} | {aff[:120]}")
wbp = find_wb("42711296", "MOESM8")
print("  docProps MOESM8:", get_docprops(wbp))
dump_grid(wbp, "Supplementary Fig. 6", 1, 28, 1, 14)
dump_grid(wbp, "Fig.6_replicates", 15, 30, 1, 14)
print("  RAW SF6 ARP1(R19,R20) vs RPMI(R23,R24) vs Fig6_rep(R26,R27):",
      raw_sheet_cells(wbp, "Supplementary Fig. 6", ["D19","F19","G19","J19","D23","F23","G23","J23","D20","G20","J20","D24","G24","J24"]),
      "||", raw_sheet_cells(wbp, "Fig.6_replicates", ["E25","H25","E26","I26","J26","E27","G27","I27","J27"]))
for h in xml_find_all("42711296", r"Supplementary Fig\.\s*6|Fig\.\s*6|CHX|cycloheximide", 3, 40, 240):
    print("  XML:", h)

print("\n==================== 19. PMID 42893998 (2026 Nat Commun, Xuesheng Liu* AHMU) - STATCHECK + FIG S3/S14 ====================")
print("  LIVE:", json.dumps(check_publisher_live("42893998"), ensure_ascii=False))
wbp = find_wb("42893998", "MOESM4")
dump_grid(wbp, "Figure 1", 34, 47, 1, 26)
# Recompute 2-way RM ANOVA / 2-way ANOVA & Week 12 t-test for Fig 1i & Fig 1j!
wb_x = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
ws_x = wb_x["Figure 1"]
rows_x = [list(r) for r in ws_x.iter_rows(min_row=1, max_row=55, max_col=30, values_only=True)]
wb_x.close()
for name, hdr_r, r_start in [("Fig 1i (Open arm time%)", 35, 36), ("Fig 1j (Time in center)", 42, 43)]:
    # Find CD and HFD columns
    hdr = rows_x[hdr_r - 1]
    print(f"  {name} hdr:", [(i+1, x) for i, x in enumerate(hdr) if x is not None])
    cd_mat = np.array([[float(rows_x[r][c]) for c in range(3, 13)] for r in range(r_start-1, r_start+3)])
    # Find HFD start col
    hfd_c = next((i for i, x in enumerate(hdr) if isinstance(x, str) and "HFD" in x), 13)
    hfd_mat = np.array([[float(rows_x[r][c]) for c in range(hfd_c, hfd_c+10)] for r in range(r_start-1, r_start+3)])
    # Subject means across 4 weeks -> between-subjects Diet F(1, 18)!
    cd_sub = cd_mat.mean(axis=0)
    hfd_sub = hfd_mat.mean(axis=0)
    f_diet, p_diet = stats.f_oneway(cd_sub, hfd_sub)
    t_w12, p_w12 = stats.ttest_ind(cd_mat[3], hfd_mat[3], equal_var=True)
    # Also Sidak/Bonferroni adjusted across 4 weeks:
    p_w12_bonf = min(1.0, p_w12 * 4)
    p_w12_sidak = 1.0 - (1.0 - p_w12) ** 4
    print(f"    RECOMPUTED {name}: RM-ANOVA Diet F(1,18)={f_diet:.4f} (p={p_diet:.5f}) | Week-12 t(18)={t_w12:.4f} raw_p={p_w12:.5f} sidak4_p={p_w12_sidak:.5f} bonf4_p={p_w12_bonf:.5f}")
for h in xml_find_all("42893998", r"Supplementary Fig\.\s*3d|Supplementary Fig\.\s*14|Supplementary Fig\.\s*3", 3, 40, 240):
    print("  XML:", h)
dump_grid(wbp, "Figure S3", 1, 14, 1, 12)
dump_grid(wbp, "Figure S14", 1, 14, 1, 12)
dump_grid(wbp, "Figure 4", 98, 120, 14, 28)

print("\n==================== 20. PMID 38461326 (2024 Commun Biol, Qiu Zhang* AHMU) & 42218253, 42381062, 38615060 ====================")
print("  38461326 LIVE:", json.dumps(check_publisher_live("38461326"), ensure_ascii=False))
for h in xml_find_all("38461326", r"Fig\.\s*1b|Fig\.\s*4k|siDYRK1A|wound", 3, 40, 240):
    print("  38461326 XML:", h)
dump_grid(find_wb("38461326", "MOESM4"), "Fig. 1", 15, 25, 1, 18)
dump_grid(find_wb("38461326", "MOESM4"), " Fig. 4", 14, 22, 1, 16)
print("  38615060 Total headers & POS1098/3737:", )
dump_grid(find_wb("38615060", "MOESM7"), "Total", 1, 4, 1, 20)
dump_grid(find_wb("38615060", "MOESM7"), "Total", 56, 58, 1, 20)
# Check 42381062 Fig.2a vs Fig.3a normalization check
wb_p = openpyxl.load_workbook(find_wb("42381062", "MOESM1"), data_only=True, read_only=True)
ws2a = wb_p["Fig.2a"]
ws3a = wb_p["Fig.3a"]
sle_2a = [r[1] for r in ws2a.iter_rows(min_row=2, max_row=50, max_col=3, values_only=True) if isinstance(r[1], (int, float))]
ds_neg = [r[8] for r in ws3a.iter_rows(min_row=2, max_row=50, max_col=14, values_only=True) if isinstance(r[8], (int, float))]
ds_pos = [r[9] for r in ws3a.iter_rows(min_row=2, max_row=50, max_col=14, values_only=True) if isinstance(r[9], (int, float))]
wb_p.close()
print(f"  42381062 Fig2a SLE n={len(sle_2a)} mean={np.mean(sle_2a):.4f} | Fig3a dsDNA- n={len(ds_neg)} mean={np.mean(ds_neg):.4f} | dsDNA+ n={len(ds_pos)} | ratios[:9]={[round(ds_neg[i]/sle_2a[i],4) for i in range(9)]}")

# ==============================================================================
# 6. HISTORICAL PUBMED ERRATA TITLES ACROSS ALL C90 HUBS
# ==============================================================================
print("\n==================== 21. HISTORICAL PUBMED ERRATA ACROSS C90 ====================")
err_pmids = []
for hub, plist in S1["hub_papers"].items():
    for p in plist:
        if p.get("errata_pmids"):
            for ep in p["errata_pmids"]:
                err_pmids.append((hub, p["pmid"], p["year"], p["journal_iso"], ep))
print(f"  Total errata records across C90: {len(err_pmids)}")
if err_pmids:
    ids = ",".join(sorted(set(x[4] for x in err_pmids)))
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={ids}&retmode=json"
    r = subprocess.run(["curl", "-sSL", "--max-time", "15", url], capture_output=True, text=True)
    try:
        js = json.loads(r.stdout)["result"]
        for hub, pm, yr, jn, ep in err_pmids:
            t = js.get(ep, {}).get("title", "")
            dt = js.get(ep, {}).get("pubdate", "")
            print(f"    [{hub[:20]}] PMID={pm} ({yr} {jn}) -> Erratum PMID={ep} ({dt}): {t[:120]}")
    except Exception as e:
        print("  Errata fetch err:", e)

print("\n=== STEP 4D DONE ===")

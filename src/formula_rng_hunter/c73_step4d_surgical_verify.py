#!/usr/bin/env python3
"""
Cluster C73 Step 4d: Surgical Cell-by-Cell, Formula, Metadata & Legend Verification
across EVERY remaining candidate hit (zero-FP gate!).
"""
import json
import re
import subprocess
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import openpyxl
from scipy import stats

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C73_hust_qkwang_chem_gzlab_taoxu")
S1 = json.loads((OUT_DIR / "step1_c73_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c73_harvest_manifest.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"


def get_files(pmid: str):
    return [Path(x) for x in S2["final_disk_by_pmid"].get(pmid, {}).get("files", [])]


def fetch_nature_meta(doi: str):
    if not doi or not doi.lower().startswith("10.1038/"):
        return {}
    slug = doi.lower().split("10.1038/", 1)[1]
    try:
        cp = subprocess.run(
            ["curl", "-sSL", "--http1.1", "--max-time", "18", "-A", UA, f"https://www.nature.com/articles/{slug}"],
            capture_output=True, text=True, timeout=22,
        )
        txt = cp.stdout
        retracted = bool(re.search(r"Retraction Note|This article has been retracted", txt, re.I))
        corr_banner = bool(re.search(r"Author Correction|Publisher Correction|Erratum", txt, re.I))
        corresp = re.findall(r"Correspondence to[^<]{0,200}", re.sub(r"<[^>]+>", " ", txt), re.I)
        return {"retracted": retracted, "has_correction": corr_banner, "corresp": corresp[:2]}
    except Exception as e:
        return {"err": str(e)[:60]}


def get_xml_text(pmid: str):
    p = PMAP.get(pmid, {})
    pmcid = p.get("pmcid", "")
    if not pmcid:
        return ""
    xp = XML_DIR / f"{pmcid}.xml"
    return xp.read_text(encoding="utf-8", errors="ignore") if xp.exists() else ""


def print_paper_hdr(pmid: str):
    p = PMAP[pmid]
    aus = [f"{i+1}.{a['full_name']}" for i, a in enumerate(p["authors"])]
    print(f"\n================================================================================")
    print(f"PMID={pmid} | {p['year']} {p['journal_iso']} | DOI={p['doi']} | PMCID={p['pmcid']} | Hub={p['hub']} | sublab={p['sublab']}")
    print(f"Title: {p['title']}")
    print(f"Authors ({len(aus)}): {', '.join(aus)}")
    if p["doi"].lower().startswith("10.1038/"):
        print(f"Nature live check: {fetch_nature_meta(p['doi'])}")
    xtxt = get_xml_text(pmid)
    if xtxt:
        cor = re.findall(r"<corresp[^>]*>.*?</corresp>", xtxt, re.S)
        for c in cor[:3]:
            print(f"XML corresp: {re.sub(r'<[^>]+>', ' ', c).strip()[:200]}")


# -------------------------------------------------------------------------
# 1. PMID 31974378 (2020 Nat Commun, Tao Xu / Li Bai)
# -------------------------------------------------------------------------
print_paper_hdr("31974378")
f319 = get_files("31974378")[0]
wb = openpyxl.load_workbook(f319, data_only=True, read_only=True)
print("Sheets:", wb.sheetnames)
ws = wb["fig4o"]
print("--- fig4o ALL rows ---")
for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
    if any(v is not None for v in row):
        print(f"  R{ri:2d}: {[v for v in row[:10]]}")
ws2 = wb["fig4l"]
rows4l = [list(r[:6]) for r in ws2.iter_rows(values_only=True)]
print(f"--- fig4l total rows={len(rows4l)} ---")
c_col = [r[2] for r in rows4l[1:] if len(r) > 2 and isinstance(r[2], (int, float))]
print(f"  Col C (Activated+T007) count={len(c_col)}, first half vs second half (65 vs 65):")
matches_65 = sum(1 for a, b in zip(c_col[:65], c_col[65:130]) if abs(a - b) < 1e-9)
print(f"  Exact matches C[0:65] == C[65:130]: {matches_65}/65 | len(c_col)={len(c_col)}")
for ci, cname in enumerate(["A(Ctrl)", "B(Activated)", "C(Act+T007)", "D(Act+PIO)"]):
    vals = [r[ci] for r in rows4l[1:] if len(r) > ci and isinstance(r[ci], (int, float))]
    print(f"  Col {cname}: n={len(vals)}, mean={np.mean(vals):.4f}, std={np.std(vals, ddof=1):.4f}")
# Check if any other sheets in 31974378 have exact internal self-duplication or +const row shifts
for sn in wb.sheetnames:
    w = wb[sn]
    m = [list(r[:20]) for r in w.iter_rows(values_only=True)]
    for ci in range(min(15, max((len(r) for r in m), default=0))):
        col = [r[ci] for r in m[1:] if ci < len(r) and isinstance(r[ci], (int, float))]
        if len(col) >= 20 and len(col) % 2 == 0:
            half = len(col) // 2
            if sum(1 for a, b in zip(col[:half], col[half:]) if abs(a - b) < 1e-9) >= half - 1:
                print(f"  [HALF-DUP] {sn} col {ci+1}: {half}+{half} exact!")
wb.close()
x319 = get_xml_text("31974378")
for pat in (r"Fig\.\s*4[lo][^<]{0,300}", r"4o[^<]{0,250}", r"4l[^<]{0,250}"):
    ms = re.findall(pat, re.sub(r"<[^>]+>", " ", x319))
    if ms:
        print(f"  XML mention ({pat[:12]}): {ms[0][:220]}")

# -------------------------------------------------------------------------
# 2. PMID 34081703 (2021 PLoS Genet, Tao Xu / Rongying Zhang)
# -------------------------------------------------------------------------
print_paper_hdr("34081703")
f340 = get_files("34081703")[0]
wb = openpyxl.load_workbook(f340, data_only=True, read_only=True)
print("Sheets:", wb.sheetnames)
ws = wb["Fig 2"]
rows_f2 = [list(r[:22]) for r in ws.iter_rows(values_only=True)]
print(f"Fig 2 rows={len(rows_f2)}, Header R1..R5 cols I..N:")
for ri in range(5):
    print(f"  R{ri+1}: {rows_f2[ri][8:14]}")
# Parse ALL Worm/Crop blocks in Col I (index 8) and Col K (index 10)
for col_idx, col_lbl in ((8, "Col I"), (10, "Col K")):
    blocks = []
    cur_worm, cur_crop, cur_vals = "?", "?", []
    for ri, r in enumerate(rows_f2, 1):
        v = r[col_idx] if col_idx < len(r) else None
        if isinstance(v, str):
            vs = v.strip()
            if vs.lower().startswith("worm"):
                if cur_vals:
                    blocks.append((cur_worm, cur_crop, cur_vals))
                    cur_vals = []
                cur_worm = vs
            elif vs.lower().startswith("crop"):
                if cur_vals:
                    blocks.append((cur_worm, cur_crop, cur_vals))
                    cur_vals = []
                cur_crop = vs
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            cur_vals.append((ri, v))
    if cur_vals:
        blocks.append((cur_worm, cur_crop, cur_vals))
    print(f"  Parsed {len(blocks)} blocks in {col_lbl}:")
    for b in blocks:
        vals_only = [x[1] for x in b[2]]
        print(f"    {b[0]:8s} {b[1]:8s} (R{b[2][0][0]}:R{b[2][-1][0]}, n={len(vals_only):2d}): {vals_only}")
    # Check exact block duplicates
    for i in range(len(blocks)):
        for j in range(i + 1, len(blocks)):
            v1 = [x[1] for x in blocks[i][2]]
            v2 = [x[1] for x in blocks[j][2]]
            if v1 == v2 and len(v1) >= 4:
                print(f"    >>> EXACT BLOCK CLONE in {col_lbl}: {blocks[i][0]} {blocks[i][1]} (R{blocks[i][2][0][0]}:R{blocks[i][2][-1][0]}) == {blocks[j][0]} {blocks[j][1]} (R{blocks[j][2][0][0]}:R{blocks[j][2][-1][0]}) [n={len(v1)}]")
wb.close()

# -------------------------------------------------------------------------
# 3. PMID 32312989 (2020 Nat Commun, Qing K. Wang / Chenhui Wang)
# -------------------------------------------------------------------------
print_paper_hdr("32312989")
f323 = get_files("32312989")[0]
wb = openpyxl.load_workbook(f323, data_only=True, read_only=True)
print("Sheets:", wb.sheetnames)
ws = wb["Figure 7"]
rows7 = [list(r) for r in ws.iter_rows(values_only=True)]
for ri in (26, 27, 28, 29, 34, 41, 43, 44, 49):
    if ri < len(rows7):
        nz = [(ci + 1, v) for ci, v in enumerate(rows7[ri]) if v is not None]
        if nz:
            print(f"  R{ri+1}: {nz[:12]}")
# Check exact column duplicates WITHIN each genotype block in Figure 7 (rows 30..33 + 36..39, and rows 45..48 + 51..54)
for blk_name, r_idx_list in [("Fig6D (R30:33 + R36:39)", [29, 30, 31, 32, 35, 36, 37, 38]), ("Fig6E (R45:48 + R51:54)", [44, 45, 46, 47, 50, 51, 52, 53])]:
    maxc = max(len(rows7[r]) for r in r_idx_list if r < len(rows7))
    vecs = {}
    hdr_row = rows7[r_idx_list[0] - 1]
    cur_grp = ""
    col_grp = {}
    for ci in range(maxc):
        if ci < len(hdr_row) and hdr_row[ci] is not None and str(hdr_row[ci]).strip():
            cur_grp = str(hdr_row[ci]).strip()
        col_grp[ci] = cur_grp
        vals = [rows7[r][ci] if ci < len(rows7[r]) else None for r in r_idx_list]
        if all(isinstance(x, (int, float)) for x in vals):
            vecs[ci] = (cur_grp, tuple(round(float(x), 6) for x in vals))
    print(f"  {blk_name}: {len(vecs)} numeric donor columns")
    by_vec = defaultdict(list)
    for ci, (g, tup) in vecs.items():
        by_vec[tup].append((ci + 1, g))
    for tup, occs in by_vec.items():
        if len(occs) >= 2:
            print(f"    >>> EXACT 8-VAL DONOR CLONE in {blk_name}: cols={occs} vals={tup}")
    # Also check 4-val half-clones (just first 4 or last 4)
    for half_lbl, sl in [("Top4", slice(0, 4)), ("Bot4", slice(4, 8))]:
        bh = defaultdict(list)
        for ci, (g, tup) in vecs.items():
            bh[tup[sl]].append((ci + 1, g))
        for tup, occs in bh.items():
            if len(occs) >= 2:
                # only print if not already full 8-val clone
                if len(by_vec[vecs[occs[0][0] - 1][1]]) < 2:
                    print(f"    >>> EXACT 4-VAL HALF-CLONE ({half_lbl}) in {blk_name}: cols={occs} vals={tup}")
wb.close()

# -------------------------------------------------------------------------
# 4. PMID 36806755 (2023 Commun Med, Tao Xu / Kaixin Zhou)
# -------------------------------------------------------------------------
print_paper_hdr("36806755")
f368 = get_files("36806755")[0]
wb = openpyxl.load_workbook(f368, data_only=True, read_only=True)
ws = wb["Sheet1"]
rows368 = [list(r[:15]) for r in ws.iter_rows(values_only=True)]
row_map = defaultdict(list)
for ri, r in enumerate(rows368[2:], 3):
    nums = [x for x in r[2:] if isinstance(x, (int, float))]
    if len(nums) >= 6 and any(abs(x - round(x)) > 1e-6 for x in nums):
        row_map[tuple(r[:13])].append(ri)
print(f"  Total data rows: {len(rows368)-2}; Exact full-row duplicates with decimal values (>=6 visits):")
for tup, ris in row_map.items():
    if len(ris) >= 2:
        print(f"    Rows {ris}: {tup}")
wb.close()

# -------------------------------------------------------------------------
# 5. PMID 38278946 (2024 Nat Metab, Huisheng Liu / Tao Xu / Liangyi Chen)
# -------------------------------------------------------------------------
print_paper_hdr("38278946")
sqrt_nm1_err, range_mismatch_err, weird_formulas = [], [], []
for fp in get_files("38278946"):
    with zipfile.ZipFile(fp, "r") as zf:
        rid_map = {}
        if "xl/_rels/workbook.xml.rels" in zf.namelist():
            for rel in ET.fromstring(zf.read("xl/_rels/workbook.xml.rels")):
                t = rel.attrib.get("Target", "").lstrip("/")
                rid_map[rel.attrib.get("Id", "")] = t if t.startswith("xl/") else "xl/" + t
        wr = ET.fromstring(zf.read("xl/workbook.xml"))
        for sh in wr.iter(f"{{{NS}}}sheet"):
            sn = sh.attrib.get("name", "")
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
            tgt = rid_map.get(rid, "")
            if tgt not in zf.namelist():
                continue
            with zf.open(tgt) as fobj:
                for _, el in ET.iterparse(fobj, events=("end",)):
                    if el.tag == f"{{{NS}}}c":
                        fe = el.find(f"{{{NS}}}f")
                        if fe is not None and (fe.text or "").strip():
                            ft = (fe.text or "").strip()
                            ref = el.attrib.get("r", "")
                            # Check STDEV(A1:A10)/SQRT(k)
                            m = re.match(r"^STDEVA?\(([A-Z]+)(\d+):([A-Z]+)(\d+)\)/SQRT\((\d+)\)$", ft, re.I)
                            if m:
                                c1, r1, c2, r2, k = m.group(1), int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))
                                if c1 == c2:
                                    n_cells = r2 - r1 + 1
                                elif r1 == r2:
                                    def c2i(c):
                                        v = 0
                                        for ch in c:
                                            v = v * 26 + ord(ch) - 64
                                        return v
                                    n_cells = c2i(c2) - c2i(c1) + 1
                                else:
                                    n_cells = 0
                                if n_cells > 1 and k == n_cells - 1:
                                    sqrt_nm1_err.append((fp.name, sn, ref, ft, n_cells, k))
                            elif not re.match(r"^(?:AVERAGE|STDEVA?|_xlfn\.T\.TEST|TTEST|FTEST|_xlfn\.F\.TEST|SUM|COUNT|MEDIAN)\(", ft, re.I) and not re.match(r"^\d+/\d+$", ft):
                                weird_formulas.append((fp.name, sn, ref, ft))
                        el.clear()
print(f"  38278946 formula audit: STDEV/SQRT(N-1) bugs = {len(sqrt_nm1_err)} across {len(set((x[0],x[1]) for x in sqrt_nm1_err))} sheets!")
print(f"    Samples: {sqrt_nm1_err[:6]}")
print(f"  38278946 non-standard/weird formulas ({len(weird_formulas)}): {weird_formulas[:20]}")

# -------------------------------------------------------------------------
# 6. PMID 37485370 (2023 iScience, Tao Xu last) — check mmc2 & mmc5 overlapping column bug!
# -------------------------------------------------------------------------
print_paper_hdr("37485370")
for fp in get_files("37485370"):
    if fp.name in ("mmc2.xlsx", "mmc5.xlsx"):
        wb = openpyxl.load_workbook(fp, data_only=False, read_only=True)
        for sn in wb.sheetnames:
            ws = wb[sn]
            rows = [list(r[:20]) for _, r in zip(range(4), ws.iter_rows(values_only=True))]
            print(f"  {fp.name} :: '{sn}' first 3 rows:")
            for ri, r in enumerate(rows[:3], 1):
                print(f"    R{ri}: {r}")
        wb.close()

# -------------------------------------------------------------------------
# 7. PMID 40054457 (2025 Cell Rep Med, Tao Xu / Huan Wang) — SGC-7901 ICLAC Table 1!
# -------------------------------------------------------------------------
print_paper_hdr("40054457")
x400 = get_xml_text("40054457")
clean400 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x400))
for m in re.finditer(r"SGC-?7901", clean400, re.I):
    s0 = max(0, m.start() - 160)
    s1 = min(len(clean400), m.end() + 200)
    print(f"  [SGC-7901 mention]: ...{clean400[s0:s1]}...")

# -------------------------------------------------------------------------
# 8. Quick 0%-FP final sanity checks: 39580475, 41760645, 36289206, 37045857, 41629890, 39824804
# -------------------------------------------------------------------------
print("\n==================== 0% FP SANITY CHECKS ====================")
# 39580475 Figure 4 vs Figure S4
for fp in get_files("39580475"):
    if "Statistical_Source_Data" in fp.name:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        print("39580475 Figure 4 R1:R19:")
        for ri, r in enumerate(wb["Figure 4"].iter_rows(min_row=1, max_row=19, max_col=8, values_only=True), 1):
            if any(r):
                print(f"  R{ri:2d}: {list(r)}")
        wb.close()

# 41760645 Fig.3 vs Supp Fig 3 legends
print_paper_hdr("41760645")
x417 = get_xml_text("41760645")
clean417 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x417))
for pat in (r"Fig\.\s*3[^.]{0,200}", r"Supplementary Fig\.\s*3[^.]{0,200}"):
    ms = re.findall(pat, clean417)
    if ms:
        print(f"  41760645 {pat[:18]}: {ms[:2]}")

# 36289206 Figure 6d vs Supp Figure 10g
print_paper_hdr("36289206")
x362 = get_xml_text("36289206")
clean362 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x362))
for pat in (r"Supplementary Fig\.\s*10[^.]{0,220}", r"Supplementary Fig\.\s*8[^.]{0,220}"):
    ms = re.findall(pat, clean362)
    if ms:
        print(f"  36289206 {pat[:22]}: {ms[:2]}")

# 37045857 S9 headers
wb = openpyxl.load_workbook(get_files("37045857")[0], data_only=True, read_only=True)
print("37045857 S9 R1:R12:")
for ri, r in enumerate(wb["S9"].iter_rows(min_row=1, max_row=12, max_col=12, values_only=True), 1):
    print(f"  R{ri:2d}: {list(r)}")
wb.close()

# 41629890 Table 2 Row 25 vs Row 155
for fp in get_files("41629890"):
    if "MOESM1" in fp.name:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        ws = wb["Table 2"]
        rows = [list(r[:14]) for _, r in zip(range(160), ws.iter_rows(values_only=True))]
        print("41629890 Table 2 R1, R25, R155:")
        for idx in (0, 24, 154):
            if idx < len(rows):
                print(f"  R{idx+1}: {rows[idx]}")
        wb.close()

# 39824804 Supp Fig 21f vs Fig 5g
f398 = get_files("39824804")[0]
wb = openpyxl.load_workbook(f398, data_only=True, read_only=True)
print("39824804 Supplementary Fig. 21f R1:R10 C1:C14:")
for ri, r in enumerate(wb["Supplementary Fig. 21f"].iter_rows(min_row=1, max_row=10, max_col=14, values_only=True), 1):
    if any(r):
        print(f"  R{ri:2d}: {list(r)}")
wb.close()

# Space-tolerant statcheck across all 172 PMC XMLs!
pat_t = re.compile(r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)")
pat_f = re.compile(r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)")
sc_n, sc_err = 0, []
for xp in sorted(XML_DIR.glob("*.xml")):
    raw = xp.read_text(encoding="utf-8", errors="ignore")
    body = re.split(r"<back\b|<ref-list\b", raw, maxsplit=1)[0]
    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", body))
    for m in pat_t.finditer(txt):
        df, tv, op, pv = float(m.group(1)), abs(float(m.group(2))), m.group(3), float(m.group(4))
        if df >= 1 and pv <= 1:
            sc_n += 1
            cp = float(2 * stats.t.sf(tv, df))
            if (op in ("<", "≤") and pv <= 0.05 and cp > 0.08) or (op == "=" and abs(cp - pv) > 0.05 and (pv < 0.05) != (cp < 0.05)):
                sc_err.append((xp.stem, m.group(0), round(cp, 5)))
    for m in pat_f.finditer(txt):
        d1, d2, fv, op, pv = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), float(m.group(5))
        if d1 >= 1 and d2 >= 1 and pv <= 1:
            sc_n += 1
            cp = float(stats.f.sf(fv, d1, d2))
            if (op in ("<", "≤") and pv <= 0.05 and cp > 0.08) or (op == "=" and abs(cp - pv) > 0.05 and (pv < 0.05) != (cp < 0.05)):
                sc_err.append((xp.stem, m.group(0), round(cp, 5)))
print(f"\nImproved tag-stripped statcheck across 172 XMLs: checked={sc_n}, gross_errors={len(sc_err)} -> {sc_err[:10]}")

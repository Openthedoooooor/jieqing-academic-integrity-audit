#!/usr/bin/env python3
"""
Cluster C114 Step 4d: Final Surgical Verification of All Remaining Open Questions (0% FP Gate!)
"""
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
import openpyxl
import xlrd

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1 = json.loads((OUT_DIR / "step1_c114_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c114_harvest_manifest.json").read_text(encoding="utf-8"))
PM_META = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}

lines = []
def log(s=""):
    lines.append(s)

def get_file(pmid, substr):
    for fp in S2["final_disk_by_pmid"][pmid]["files"]:
        if f"{substr}_" in Path(fp).name or Path(fp).name.startswith(substr):
            return Path(fp)
    for fp in S2["final_disk_by_pmid"][pmid]["files"]:
        if substr in Path(fp).name:
            return Path(fp)
    return None

# 1. PMID 42248902: Check Fig.1c rectification ratios for 0.29109 appearing twice!
log("=== 1. PMID 42248902 (ShanghaiTech Jingpeng Ge) Fig.1c ===")
fp = get_file("42248902", "MOESM4")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
ws = wb["Figure1"]
for i, r in enumerate(ws.iter_rows(min_row=14, max_row=32, max_col=10, values_only=True), 14):
    if any(x is not None for x in r):
        log(f"  R{i:02d}: {[round(v,6) if isinstance(v,float) else v for v in r[:6]]}")
wb.close()

# 2. PMID 41730905 (ShanghaiTech Jian Li): XML captions for Fig 4 & Supp Fig 11/13 + diffs of 11a vs 11b
log("\n=== 2. PMID 41730905 (ShanghaiTech Jian Li) XML Captions & 11a vs 11b Diffs ===")
xp = Path(S2["pmc_xmls"]["41730905"]["path"])
xtxt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xp.read_text(encoding="utf-8", errors="ignore")))
for kw in ("Supplementary Fig. 11", "Supplementary Fig. 13", "Supplementary Figure 11", "Supplementary Figure 13", "Fig. 4"):
    hits = [xtxt[max(0, m.start()-40):min(len(xtxt), m.end()+240)] for m in re.finditer(re.escape(kw), xtxt)]
    if hits:
        log(f"  [{kw}] ({len(hits)} mentions): {hits[:3]}")
fp = get_file("41730905", "MOESM4")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
r11a = list(wb["Supplementary Figure 11a"].iter_rows(min_row=6, max_row=11, min_col=2, max_col=7, values_only=True))
r11b = list(wb["Supplementary Figure 11b"].iter_rows(min_row=6, max_row=11, min_col=2, max_col=7, values_only=True))
r13e = list(wb["Supplementary Figure 13e"].iter_rows(min_row=6, max_row=11, min_col=2, max_col=7, values_only=True))
wb.close()
for k in range(6):
    diffs = [round(r11a[k][c] - r11b[k][c], 12) for c in range(1, 4)]
    eq13 = all(abs(r11b[k][c] - r13e[k][c]) < 1e-12 for c in range(1, 5))
    log(f"  conc={r11a[k][0]}mM | 11a-11b diffs(Rep1..3)={diffs} | 11b==13e? {eq13}")
# Also check Fig 4a vs 4b full headers
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
for sh in ("Figure 4a", "Figure 4b"):
    log(f"  {sh} top 6 rows:")
    for i, r in enumerate(wb[sh].iter_rows(min_row=1, max_row=6, max_col=13, values_only=True), 1):
        if any(x is not None for x in r):
            log(f"    R{i}: {list(r)}")
wb.close()

# 3. PMID 42115176 (ShanghaiTech Wenqing Shui / Beili Wu): Check ALL duplicate columns in MOESM10 (Fig 5b, 5j, 5k) + author affils
log("\n=== 3. PMID 42115176 (ShanghaiTech Wenqing Shui / Beili Wu) ===")
for au in PM_META["42115176"]["authors"]:
    if au["last_name"] in ("Shui", "Wu", "Zhao", "Lin"):
        log(f"  Author: {au['full_name']} | Affs: {au['affiliations']}")
fp = get_file("42115176", "MOESM10")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
for sn in wb.sheetnames:
    ws = wb[sn]
    mat = [list(r) for r in ws.iter_rows(min_row=1, max_row=35, max_col=30, values_only=True)]
    # Check duplicate columns within same sheet (at least 6 floats)
    cols = []
    ncols = max((len(r) for r in mat), default=0)
    for c in range(ncols):
        vals = [round(float(mat[r][c]), 6) for r in range(1, min(len(mat), 15)) if c < len(mat[r]) and isinstance(mat[r][c], (int, float))]
        if len(vals) >= 6 and len(set(vals)) >= 5:
            cols.append((c, mat[0][c] if c < len(mat[0]) else None, vals))
    for i in range(len(cols)):
        for j in range(i+1, len(cols)):
            if cols[i][2] == cols[j][2]:
                log(f"  IN-SHEET EXACT COL DUP in {sn}: col {cols[i][0]+1} ({cols[i][1]}) == col {cols[j][0]+1} ({cols[j][1]}) | len={len(cols[i][2])} | {cols[i][2][:5]}")
wb.close()

# 4. PMID 41951736 (Jia Chen, Nature 2026): Check OT103 vs OT108 across ALL MOESM workbooks!
log("\n=== 4. PMID 41951736 (Jia Chen, Nature 2026) OT103 vs OT108 check ===")
for fp_s in S2["final_disk_by_pmid"]["41951736"]["files"]:
    fp = Path(fp_s)
    wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
    for sn in wb.sheetnames:
        for i, r in enumerate(wb[sn].iter_rows(min_row=1, max_row=400, max_col=15, values_only=True), 1):
            if r and str(r[0]).strip() in ("OT103", "OT108"):
                log(f"  {fp.name}::{sn}!R{i}: {[x for x in r if x is not None][:12]}")
    wb.close()

# 5. PMID 43079083 (Guanjun Gao, Nat Chem Biol 2026): Fig 3c vs ED Fig 8a raw XML!
log("\n=== 5. PMID 43079083 (Guanjun Gao) Fig 3c vs ED Fig 8a ===")
fp = get_file("43079083", "MOESM6")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
log("  Fig 3c rows 14..18:")
for i, r in enumerate(wb["Figure 3"].iter_rows(min_row=14, max_row=18, min_col=2, max_col=14, values_only=True), 14):
    log(f"    R{i}: {list(r)}")
log("  ED Fig 8a rows 7..12:")
for i, r in enumerate(wb["ED Figure 8"].iter_rows(min_row=7, max_row=12, min_col=2, max_col=10, values_only=True), 7):
    log(f"    R{i}: {list(r)}")
wb.close()

# 6. PMID 37903783 (Gangqiao Zhou, Nat Commun 2023): Full Fig. S3e audit + raw XML formulas!
log("\n=== 6. PMID 37903783 (Gangqiao Zhou) Full MOESM6::Fig. S3e Audit ===")
fp6 = get_file("37903783", "MOESM6")
wb = openpyxl.load_workbook(fp6, data_only=True, read_only=True)
ws = wb["Fig. S3e"]
rows_s3e = [list(r) for r in ws.iter_rows(min_row=1, max_row=140, max_col=12, values_only=True)]
wb.close()
for i, r in enumerate(rows_s3e, 1):
    if i <= 10 or (78 <= i <= 105):
        if any(x is not None for x in r):
            log(f"  R{i:03d}: {[round(x,6) if isinstance(x,float) else x for x in r[:11]]}")
# Scan ALL rows of Fig. S3e for exact value sharing in Col B (col idx 1) or Col C (col idx 2)
b_map, c_map = defaultdict(list), defaultdict(list)
for i, r in enumerate(rows_s3e, 1):
    if len(r) > 2 and isinstance(r[1], (int, float)) and r[1] > 10:
        b_map[round(float(r[1]), 6)].append((i, r[0]))
    if len(r) > 2 and isinstance(r[2], (int, float)) and r[2] > 10:
        c_map[round(float(r[2]), 6)].append((i, r[0]))
log(f"  Fig. S3e duplicate Ct values in Col B: {[(v, occ) for v, occ in b_map.items() if len(occ) >= 2][:20]}")
log(f"  Fig. S3e duplicate Ct values in Col C: {[(v, occ) for v, occ in c_map.items() if len(occ) >= 2][:20]}")
# Also dump raw XML <f> and <v> for Fig. S3e rows 84..89!
with zipfile.ZipFile(fp6) as zf:
    wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
    rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_root if "Id" in r.attrib}
    tpart = None
    for sh in wb_root.iter():
        if sh.tag.endswith("}sheet") and sh.attrib.get("name") == "Fig. S3e":
            for k, v in sh.attrib.items():
                if k.endswith("}id"):
                    t = rmap.get(v, "").lstrip("/")
                    tpart = t if t.startswith("xl/") else "xl/" + t
    sroot = ET.fromstring(zf.read(tpart))
    for rr in range(84, 90):
        want = {f"{c}{rr}" for c in "BCDEFGHJ"}
        rec = {}
        for c in sroot.iter():
            if c.tag.endswith("}c") and c.attrib.get("r") in want:
                f_el = next((ch for ch in c if ch.tag.endswith("}f")), None)
                v_el = next((ch for ch in c if ch.tag.endswith("}v")), None)
                rec[c.attrib["r"]] = (f_el.text if f_el is not None else None, v_el.text if v_el is not None else None)
        log(f"  RAW XML R{rr}: {rec}")

# 7. PMID 36050503 (Yan Lu, Nat Metab 2022): Check ALL sheets of MOESM32!
log("\n=== 7. PMID 36050503 (Yan Lu) All Sheets of MOESM32 ===")
fp32 = get_file("36050503", "MOESM32")
wb = openpyxl.load_workbook(fp32, data_only=True, read_only=True)
for sn in wb.sheetnames:
    ws = wb[sn]
    rows = [list(r) for r in ws.iter_rows(min_row=1, max_row=12, max_col=6, values_only=True)]
    log(f"  Sheet {sn}:")
    for i, r in enumerate(rows[:10], 1):
        if any(x is not None for x in r):
            log(f"    R{i}: {[round(x,6) if isinstance(x,float) else x for x in r[:5]]}")
wb.close()

# 8. PMID 38319415 (Duojiao Wu, Cell Biol Toxicol 2024): Check Neutrophils-9 vs Neutrophils-12 across S11..S16!
log("\n=== 8. PMID 38319415 (Duojiao Wu) Neutrophils-9 vs Neutrophils-12 in S11..S16 ===")
fp1 = get_file("38319415", "MOESM1")
wb = openpyxl.load_workbook(fp1, data_only=True, read_only=True)
for sn in ("Table S11", "Table S12", "Table S14", "Table S15", "Table S16"):
    if sn in wb.sheetnames:
        log(f"  {sn}:")
        for i, r in enumerate(wb[sn].iter_rows(min_row=1, max_row=90, max_col=10, values_only=True), 1):
            if r and str(r[0]).strip() in ("Neutrophils-9", "Neutrophils-12"):
                log(f"    R{i:02d}: {list(r)}")
wb.close()

# 9. PMID 37157031 (Nat Metab 2023): Check Qiang Sun exact affiliation + FULL MOESM2 duplicate & +1 drag-fill count!
log("\n=== 9. PMID 37157031 (Nat Metab 2023) Author Affiliations + Full MOESM2 Audit ===")
for au in PM_META["37157031"]["authors"]:
    if au["last_name"] in ("Sun", "Jiang", "Qin", "Gu", "Zhao"):
        log(f"  Author: {au['full_name']} | Affs: {au['affiliations']}")
fp2 = get_file("37157031", "MOESM2")
wb = openpyxl.load_workbook(fp2, data_only=True, read_only=True)
ws = wb["Sheet1"]
all_rows = [list(r) for r in ws.iter_rows(min_row=3, max_row=500, max_col=19, values_only=True)]
wb.close()
lab_map = defaultdict(list)
plus1_runs = []
valid_rows = []
for idx, r in enumerate(all_rows, 3):
    if not r[0]:
        continue
    labs = tuple(r[9:18])  # J..R (9 blood biochemistry analytes!)
    if all(isinstance(x, (int, float)) for x in labs):
        lab_map[labs].append((idx, r[0], r[1], r[2], r[5], r[6]))
        valid_rows.append((idx, r[0], r[1], r[2], labs))
dup_groups = [(labs, occs) for labs, occs in lab_map.items() if len(occs) >= 2]
for k in range(len(valid_rows) - 1):
    i1, id1, g1, a1, l1 = valid_rows[k]
    i2, id2, g2, a2, l2 = valid_rows[k+1]
    if i2 == i1 + 1:
        diffs = [round(l2[c] - l1[c], 4) for c in range(9)]
        n_plus1 = sum(1 for d in diffs if abs(d - 1.0) < 1e-4)
        if n_plus1 >= 5:
            plus1_runs.append((f"R{i1}({id1})->R{i2}({id2})", n_plus1, diffs))
log(f"  MOESM2 total valid patient rows: {len(valid_rows)}")
log(f"  EXACT 9-ANALYTE BLOOD-LAB DUPLICATE PATIENT GROUPS: {len(dup_groups)} groups covering {sum(len(o) for _, o in dup_groups)} patients!")
for labs, occs in dup_groups[:25]:
    log(f"    LABS={list(labs)} -> {occs}")
log(f"  CONSECUTIVE +1.00 EXCEL DRAG-FILL PAIRS (>=5/9 labs shifted by +1.0): {len(plus1_runs)}")
for x in plus1_runs:
    log(f"    {x}")

# 10. PMID 34887590 (Nat Neurosci 2022): Check Zhen Liu & corr author affiliations + exact cell counts across MOESM13/8/12!
log("\n=== 10. PMID 34887590 (Nat Neurosci 2022) Author Affiliations + Exact Cloned Cell Counts ===")
for au in PM_META["34887590"]["authors"]:
    if au["last_name"] in ("Liu", "Cheng", "Wang", "Chen"):
        log(f"  Author: {au['full_name']} | Affs: {au['affiliations']}")
for mo, sh, r1a, r2a, r1b, r2b, c1, c2 in [
    ("MOESM13", "Wang_SourceData_ED_Fig7", 113, 121, 125, 133, 2, 45),
    ("MOESM8",  "Wang_SourceData_ED_Fig 1", 119, 126, 133, 140, 2, 30),
    ("MOESM12", "Wang_SourceData_ED_Fig6", 4, 11, 19, 26, 10, 26),
]:
    fp = get_file("34887590", mo)
    book = xlrd.open_workbook(str(fp))
    s = book.sheet_by_name(sh)
    eq, tot = 0, 0
    for dr in range(r2a - r1a + 1):
        for c in range(c1 - 1, min(c2, s.ncols)):
            va = s.cell_value(r1a - 1 + dr, c)
            vb = s.cell_value(r1b - 1 + dr, c)
            if isinstance(va, float) or isinstance(vb, float):
                tot += 1
                if va == vb:
                    eq += 1
    log(f"  {fp.name}::{sh} rows {r1a}..{r2a} vs {r1b}..{r2b}: EXACT FLOAT MATCHES = {eq}/{tot}!")

# 11. PMID 35418686 (Nature 2022): Check 2d_Stromal cell R112..117 vs R317..322 & R132..140 vs R573..581
log("\n=== 11. PMID 35418686 (Nature 2022) MOESM5::2d_Stromal cell ===")
fp5 = get_file("35418686", "MOESM5")
wb = openpyxl.load_workbook(fp5, data_only=True, read_only=True)
ws = wb["2d_Stromal cell"]
for label, a, b in [("R315..323", 315, 323), ("R571..579", 571, 579)]:
    log(f"  {label}:")
    for i, r in enumerate(ws.iter_rows(min_row=a, max_row=b, max_col=7, values_only=True), a):
        log(f"    R{i}: {[round(x,6) if isinstance(x,float) else x for x in r]}")
wb.close()

out_p = OUT_DIR / "step4d_final_checks.txt"
out_p.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {out_p} ({len(lines)} lines, {out_p.stat().st_size} bytes)")

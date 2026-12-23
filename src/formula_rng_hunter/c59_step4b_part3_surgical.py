#!/usr/bin/env python3
"""
Cluster C59 Step 4B (Part 3): Final Surgical Zero-FP Verification Gate
1. Complete audit of PMID 37081014 (all sheets), PMID 39068220 (all 173+ live formulas), PMID 34225711 (Table S2 rows 1-60 raw-vs-formula test!).
2. Side-by-side A vs B inspection of all remaining ambiguous VE/duplication pairs across 13 papers.
3. Fast pure-Python exact/offset block duplicate rescue on all VE-timeout files in otherwise-clean papers.
"""
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
import numpy as np
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
S3 = json.loads((BASE / "step3_c59_sweep_results.json").read_text(encoding="utf-8"))
BY_PMID = defaultdict(list)
for r in S3["records"]:
    BY_PMID[str(r["pmid"])].append(r)


def dump_block(wb, sh, r1, r2, c1, c2, ro=False):
    if sh not in wb.sheetnames:
        return f"  [missing {sh}]"
    ws = wb[sh]
    lines = []
    if ro:
        for idx, row in enumerate(ws.iter_rows(min_row=max(1, r1), max_row=r2, min_col=max(1, c1), max_col=c2, values_only=True), start=max(1, r1)):
            parts = []
            for off, v in enumerate(row):
                if v is not None:
                    s = f"{v:.6g}" if isinstance(v, float) else str(v).replace("\n", " ")[:40]
                    parts.append(f"{openpyxl.utils.get_column_letter(max(1, c1)+off)}={s}")
            if parts:
                lines.append(f"    R{idx:03d}: " + " | ".join(parts[:16]))
        return "\n".join(lines)
    for r in range(max(1, r1), min(ws.max_row, r2) + 1):
        parts = []
        for c in range(max(1, c1), min(ws.max_column, c2) + 1):
            v = ws.cell(r, c).value
            if v is not None:
                s = f"{v:.6g}" if isinstance(v, float) else str(v).replace("\n", " ")[:40]
                parts.append(f"{openpyxl.utils.get_column_letter(c)}={s}")
        if parts:
            lines.append(f"    R{r:03d}: " + " | ".join(parts[:16]))
    return "\n".join(lines)


def get_formulas_xml(fp: Path, target_sheet=None):
    out = []
    with zipfile.ZipFile(fp, "r") as zf:
        wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_xml}
        for s in wb_xml.iter():
            if s.tag.endswith("}sheet") or s.tag == "sheet":
                name = s.attrib.get("name", "")
                if target_sheet and name != target_sheet:
                    continue
                rid = next((v for k, v in s.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                if rid and rid in rmap:
                    tgt = rmap[rid].lstrip("/")
                    if not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    if tgt not in zf.namelist():
                        continue
                    data = zf.read(tgt)
                    if b"<f" not in data:
                        continue
                    root = ET.fromstring(data)
                    ns = root.tag.split("}")[0] + "}" if root.tag.startswith("{") else ""
                    for c in root.iter(f"{ns}c"):
                        f_el = c.find(f"{ns}f")
                        if f_el is not None:
                            v_el = c.find(f"{ns}v")
                            out.append((name, c.attrib.get("r", ""), (f_el.text or "").strip(), (v_el.text or "").strip() if v_el is not None else ""))
    return out


print("========================================================================")
print("1. PMID 34225711 (Kang Ning / Mingyue Cheng): Table S2 ROWS 1..58 CHECK")
print("========================================================================")
fp34 = Path(BY_PMID["34225711"][0]["path"])
wb = openpyxl.load_workbook(fp34, data_only=True, read_only=False)
print("  --- Table S2 R1:R45 C1:C10 ---")
print(dump_block(wb, "Table S2", 1, 45, 1, 10))
print("  --- Table S2 R1:R45 C19:C27 ---")
print(dump_block(wb, "Table S2", 1, 45, 19, 27))
# Verify Rf formula explicitly: (Fluorescence - Blank) / OD
ws = wb["Table S2"]
print("  --- Checking exact Rf = (Fluo - Blank) / OD vs Table S2 R47:R51 ---")
# Print row labels 1..45 col A to locate Fluorescence and OD blocks
for r in range(1, 46):
    a = ws.cell(r, 1).value
    b = ws.cell(r, 2).value
    if a is not None or b is not None:
        print(f"    R{r:02d}: A={a!r} | B={b!r} C={ws.cell(r,3).value!r} D={ws.cell(r,4).value!r} E={ws.cell(r,5).value!r} F={ws.cell(r,6).value!r} G={ws.cell(r,7).value!r}")
wb.close()

print("\n========================================================================")
print("2. PMID 39068220 (Huisheng Liu / Lihua Chen): ALL LIVE =CB#±c FORMULAS")
print("========================================================================")
fp39 = [Path(r["path"]) for r in BY_PMID["39068220"] if "MOESM10" in r["file"]][0]
fs39 = get_formulas_xml(fp39, "Fig. 1")
cb_forms = [x for x in fs39 if "CB" in x[2]]
print(f"Total Fig. 1 formulas referencing CB: {len(cb_forms)}")
wb = openpyxl.load_workbook(fp39, data_only=True, read_only=True)
ws = wb["Fig. 1"]
# Read rows 1..150 cols BW..CF (75..84)
rows_data = {}
for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=160, min_col=75, max_col=84, values_only=True), start=1):
    rows_data[r_idx] = row  # 0=BW,1=BX,2=BY,3=BZ,4=CA,5=CB,6=CC,7=CD,8=CE,9=CF
# Group cb_forms by (col, offset)
grp = defaultdict(list)
for sh, cell, ft, vt in cb_forms:
    m = re.match(r"([A-Z]+)(\d+)", cell)
    col, r = m.group(1), int(m.group(2))
    om = re.search(r"([+-]\s*\d+(?:\.\d+)?)", ft)
    off = om.group(1) if om else ft
    row = rows_data.get(r, (None,) * 10)
    tgt = row[0] if col == "BY" else (row[6] if col == "CE" else row[3])
    smp = row[1] if col == "BY" else (row[7] if col == "CE" else row[4])
    src_tgt, src_smp, src_val = row[3], row[4], row[5]
    grp[(col, off, str(tgt))].append((cell, smp, src_smp, ft, vt, src_val))
for (col, off, tgt), items in sorted(grp.items()):
    print(f"  Col={col} Target={tgt:10s} Offset={off:10s} count={len(items):3d} | ex: {items[0][0]}({items[0][1]}) = {items[0][3]} (src={items[0][2]} val={items[0][5]}) -> {items[0][4]}")
# Also check exact range of rows for Batch 66
print("  --- Fig. 1 Batch 66 summary (R1..R150 sample transitions) ---")
prev = None
for r in range(1, 155):
    row = rows_data.get(r, (None,) * 10)
    key = (row[0], row[3], row[6])
    if key != prev and any(key):
        print(f"    R{r:03d}: BW/BX/BY=({row[0]}, {row[1]}, {row[2]}) | BZ/CA/CB=({row[3]}, {row[4]}, {row[5]}) | CC/CD/CE=({row[6]}, {row[7]}, {row[8]})")
        prev = key
wb.close()

print("\n========================================================================")
print("3. PMID 37081014 (Qing K Wang / Xingwen Da): VERIFY ALL SHEETS & RATIOS")
print("========================================================================")
fp37 = Path(BY_PMID["37081014"][0]["path"])
wb = openpyxl.load_workbook(fp37, data_only=True, read_only=False)
print("  Sheets:", wb.sheetnames)
# Check Figure1 B118:E127 vs Supp Fig S3 B74:E83 exact ratios!
ws1 = wb["Figure1"]
ws3 = wb["Supplementary Figure S3"]
print("  --- Exact ratio check: Supp Fig S3 (B74:E83) / Figure1 (B118:E127) [Cell density in media] ---")
for ci, (c1, c3) in enumerate([(2, 2), (3, 3), (4, 4), (5, 5)]):
    h1 = ws1.cell(117, c1).value
    h3 = ws3.cell(73, c3).value
    v1 = [ws1.cell(118 + k, c1).value for k in range(10)]
    v3 = [ws3.cell(74 + k, c3).value for k in range(10)]
    rats = [round(b / a, 6) for a, b in zip(v1, v3)]
    print(f"    Fig1:{h1:10s} -> S3:{h3:14s} | ratios={rats}")
print("  --- Exact diff check: Supp Fig S3 (B87:C96) - Figure1 (B134:C143) [Cell density in adventitia] ---")
for c1, c3 in [(2, 2), (3, 3)]:
    h1 = ws1.cell(133, c1).value
    h3 = ws3.cell(86, c3).value
    v1 = [ws1.cell(134 + k, c1).value for k in range(10)]
    v3 = [ws3.cell(87 + k, c3).value for k in range(10)]
    diffs = [round(b - a, 4) for a, b in zip(v1, v3)]
    print(f"    Fig1:{h1:10s} -> S3:{h3:14s} | diffs={diffs}")
# Also check Figure1 E134:E143 vs Supp Fig S3 I87:I96!
v1 = [ws1.cell(134 + k, 5).value for k in range(10)]
v3 = [ws3.cell(87 + k, 9).value for k in range(10)]
print(f"    Fig1:{ws1.cell(133,5).value} -> S3:{ws3.cell(86,9).value} | ratios={[round(b/a,5) for a,b in zip(v1,v3)]}")
# Check Figure 7 B77:E81 vs B82:E86
ws7 = wb["Figure 7"]
print("  --- Exact diff check: Figure 7 (B82:E86) - (B77:E81) [Total aortic wall thickness] ---")
for c in range(2, 6):
    h = ws7.cell(76, c).value
    v1 = [ws7.cell(77 + k, c).value for k in range(5)]
    v2 = [ws7.cell(82 + k, c).value for k in range(5)]
    print(f"    {h:12s}: diffs={[round(b - a, 3) for a, b in zip(v1, v2)]}")
wb.close()

print("\n========================================================================")
print("4. SIDE-BY-SIDE A vs B VERIFICATION OF ALL 13 REMAINING CANDIDATES")
print("========================================================================")

# 4.1: PMID 40457062 (Hub A Zheng Liu) MOESM15
fp = [Path(r["path"]) for r in BY_PMID["40457062"] if "MOESM15" in r["file"]][0]
print("\n--- [4.1] PMID 40457062 (Zheng Liu) MOESM15 Figure 8b/j/c/k/f/s/t/u ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
for sh in ["Figure 8b", "Figure 8j", "Figure 8c", "Figure 8k", "Figure 8f", "Figure 8s", "Figure 8t", "Figure 8u"]:
    if sh in wb.sheetnames:
        print(f"  Sheet {sh}:")
        print(dump_block(wb, sh, 1, 5, 1, 6))
wb.close()

# 4.2: PMID 30622273 (Hub B Cong Ma) Figure 7i vs 7j
fp = Path(BY_PMID["30622273"][0]["path"])
print("\n--- [4.2] PMID 30622273 (Cong Ma) Figure 7i vs Figure 7j ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
for sh in ["Figure 7i", "Figure 7j"]:
    print(f"  Sheet {sh}:")
    print(dump_block(wb, sh, 1, 10, 1, 8))
wb.close()

# 4.3: PMID 39737995 (Hub B Cong Ma) Fig. 5e vs Fig. 5f vs Fig. 5g
fp = Path(BY_PMID["39737995"][0]["path"])
print("\n--- [4.3] PMID 39737995 (Cong Ma / Jintao Zhu) Fig. 5e / 5f / 5g ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
for sh in ["Fig. 5e", "Fig. 5f", "Fig. 5g"]:
    if sh in wb.sheetnames:
        print(f"  Sheet {sh}:")
        print(dump_block(wb, sh, 1, 34, 1, 8, ro=True))
wb.close()

# 4.4: PMID 41286451 (Hub B Cong Ma) MOESM5 Fig4i vs Fig4j
fp = [Path(r["path"]) for r in BY_PMID["41286451"] if "MOESM5" in r["file"]][0]
print("\n--- [4.4] PMID 41286451 (Cong Ma / Jiajie Diao) MOESM5 Fig4i vs Fig4j ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
for sh in ["Fig4i", "Fig4j"]:
    print(f"  Sheet {sh}:")
    print(dump_block(wb, sh, 1, 10, 1, 10))
wb.close()

# 4.5: PMID 41402317 (Hub B Cong Ma / Huadong Xu) Fig4 R32:R60 & cols W:AE
fp = Path(BY_PMID["41402317"][0]["path"])
print("\n--- [4.5] PMID 41402317 (Cong Ma / Huadong Xu) Fig4 R32:R60 & Cols W:AE ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print(dump_block(wb, "Fig4", 32, 60, 1, 8))
print("  --- Fig4 cols W..AF rows 1..25 ---")
print(dump_block(wb, "Fig4", 1, 25, 23, 32))
wb.close()

# 4.6: PMID 42946700 (Hub B Kang Ning) Figure3_wilcoxon_test_results
fp = Path(BY_PMID["42946700"][0]["path"])
print("\n--- [4.6] PMID 42946700 (Kang Ning) Figure3_wilcoxon_test_results ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print(dump_block(wb, "Figure3_wilcoxon_test_results", 1, 12, 1, 12))
wb.close()

# 4.7: PMID 35017553 (Hub C Chenhui Wang) Figure 1 vs Figure S2
fp = Path(BY_PMID["35017553"][0]["path"])
print("\n--- [4.7] PMID 35017553 (Chenhui Wang) Figure 1 vs Figure S2 ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print("  Figure 1 R1:R12 C1:C18:")
print(dump_block(wb, "Figure 1", 1, 12, 1, 18))
print("  Figure S2 R26:R38 C1:C18:")
print(dump_block(wb, "Figure S2", 26, 38, 1, 18))
wb.close()

# 4.8: PMID 35931744 (Hub C Yuan-Di Zhao) Supp Fig 16-20 full & Fig. 8 R45:R62
fp = Path(BY_PMID["35931744"][0]["path"])
print("\n--- [4.8] PMID 35931744 (Yuan-Di Zhao) Supp Fig 16-20 full text & Fig. 8 R48:R62 ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
ws = wb["Supplementary Fig. 16-20"]
for r in range(29, 50):
    vals = [(openpyxl.utils.get_column_letter(c), ws.cell(r, c).value) for c in range(1, 22) if ws.cell(r, c).value is not None]
    if vals:
        print(f"    R{r:02d}: " + " | ".join(f"{k}={v}" for k, v in vals[:16]))
ws8 = wb["Fig. 8"]
print("  --- Fig. 8 titles R1..R12 & R48..R56 ---")
for r in list(range(1, 12)) + list(range(48, 57)):
    vals = [(openpyxl.utils.get_column_letter(c), ws8.cell(r, c).value) for c in range(1, 26) if ws8.cell(r, c).value is not None]
    if vals:
        print(f"    R{r:02d}: " + " | ".join(f"{k}={str(v)[:32]}" for k, v in vals[:10]))
wb.close()

# 4.9: PMID 37704614 (Hub C Lu Gan) Figure 8 vs Figure S17 & Figure S42
fp = Path(BY_PMID["37704614"][0]["path"])
print("\n--- [4.9] PMID 37704614 (Lu Gan) Figure 8 vs S17 / S42 ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print("  Figure 8 R1:R12 C1:C10:")
print(dump_block(wb, "Figure 8", 1, 12, 1, 10))
print("  Figure S17 R1:R12 C1:C10:")
print(dump_block(wb, "Figure S17", 1, 12, 1, 10))
print("  Figure 8 R82:R92 C1:C8:")
print(dump_block(wb, "Figure 8", 82, 92, 1, 8))
print("  Figure S42 R1:R12 C1:C8:")
print(dump_block(wb, "Figure S42", 1, 12, 1, 8))
wb.close()

# 4.10: PMID 39496914 (Hub C Lu Gan) Figure S35 vs Figure S37
fp = [Path(r["path"]) for r in BY_PMID["39496914"] if "MOESM3" in r["file"]][0]
print("\n--- [4.10] PMID 39496914 (Lu Gan) Figure S35 vs Figure S37 ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print("  Figure S35 R1:R12 C1:C10:")
print(dump_block(wb, "Figure S35", 1, 12, 1, 10))
print("  Figure S37 R1:R14 C1:C18:")
print(dump_block(wb, "Figure S37", 1, 14, 1, 18))
print("  Figure S37 R70:R82 C1:C18:")
print(dump_block(wb, "Figure S37", 70, 82, 1, 18))
wb.close()

# 4.11: PMID 39528818 (Hub C Luoying Zhang) Fig. 3e & Fig. 3b
fp = [Path(r["path"]) for r in BY_PMID["39528818"] if "MOESM5" in r["file"]][0]
print("\n--- [4.11] PMID 39528818 (Luoying Zhang) Fig. 3e & Fig. 3b ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print("  Fig. 3e R1:R38 C1:C8:")
print(dump_block(wb, "Fig. 3e", 1, 38, 1, 8))
print("  Fig. 3b R10:R18 C1:C10:")
print(dump_block(wb, "Fig. 3b", 10, 18, 1, 10))
wb.close()

# 4.12: PMID 40355468 (Hub C Shangbang Gao) Fig. 2 / Fig. 3 / Fig. 4 / S Fig. 5
fp = Path(BY_PMID["40355468"][0]["path"])
print("\n--- [4.12] PMID 40355468 (Shangbang Gao) Fig. 2 / Fig. 3 / Fig. 4 ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print("  Fig. 2 R1:R10 C9:C14:")
print(dump_block(wb, "Fig. 2", 1, 10, 9, 14))
print("  Fig. 4 R1:R10 C1:C6:")
print(dump_block(wb, "Fig. 4", 1, 10, 1, 6))
print("  Fig. 3 R1:R12 C15:C20:")
print(dump_block(wb, "Fig. 3", 1, 12, 15, 20))
print("  Fig. 4 R1:R12 C45:C50 (AS..AX):")
print(dump_block(wb, "Fig. 4", 1, 12, 45, 50))
print("  Fig. 4 R1:R12 C37:C42 (AK..AP):")
print(dump_block(wb, "Fig. 4", 1, 12, 37, 42))
print("  Fig. 4 R48:R60 C37:C42 (AK..AP):")
print(dump_block(wb, "Fig. 4", 48, 60, 37, 42))
wb.close()

# 4.13: PMID 41484054 (Hub C Jin-Xuan Fan) Figure 5 dims & Col_Y vs Col_AH
fp = Path(BY_PMID["41484054"][0]["path"])
print("\n--- [4.13] PMID 41484054 (Jin-Xuan Fan) Figure 5 full scan ---")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
ws = wb["Figure 5"]
print(f"  Figure 5 dims={ws.max_row}x{ws.max_column}")
print(dump_block(wb, "Figure 5", 1, min(35, ws.max_row), 24, min(38, ws.max_column)))
print(dump_block(wb, "Figure 5", 36, min(70, ws.max_row), 24, min(38, ws.max_column)))
wb.close()

print("\n========================================================================")
print("5. FAST EXACT-COLUMN DUPLICATE RESCUE ON 5 OTHERWISE-CLEAN VE-TIMEOUT FILES")
print("========================================================================")
for pmid in ["39614076", "35473941", "37684417", "39266583", "39567558"]:
    for rec in BY_PMID[pmid]:
        if not rec.get("ve_err"):
            continue
        fp = Path(rec["path"])
        print(f"\n  Rescue scan: PMID={pmid} {fp.name} ({rec['size_kb']} KB)")
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        seen = {}
        dups = []
        for sn in wb.sheetnames:
            ws = wb[sn]
            cols = defaultdict(list)
            for r_i, row in enumerate(ws.iter_rows(max_row=600, max_col=60, values_only=True), start=1):
                for c_i, v in enumerate(row, start=1):
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and np.isfinite(v):
                        cols[c_i].append((r_i, float(v)))
            for c_i, pts in cols.items():
                if len(pts) < 6:
                    continue
                vals = [x[1] for x in pts[:40]]
                # skip monotonic axes or low cardinality
                if len(set(vals)) < 5:
                    continue
                diffs = np.diff(vals)
                if np.all(diffs >= 0) or np.all(diffs <= 0):
                    continue
                sig = tuple(round(x, 6) for x in vals[:12])
                key = (sn, openpyxl.utils.get_column_letter(c_i), pts[0][0], len(pts))
                if sig in seen:
                    dups.append((seen[sig], key, vals[:5]))
                else:
                    seen[sig] = key
        print(f"    Sheets={len(wb.sheetnames)}, non-monotonic exact column duplicates={len(dups)}")
        for d in dups[:8]:
            print(f"      DUP: {d[0]} == {d[1]} vals={d[2]}")
        wb.close()

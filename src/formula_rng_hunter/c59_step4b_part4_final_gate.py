#!/usr/bin/env python3
"""
Cluster C59 Step 4B (Part 4): Final 100% Certainty Verification Gate
1. PMID 34225711 (Kang Ning): Prove exact algebraic reverse-engineering of "Raw Synergy H1 Fluorescence" from D47 = B53*3-B47-C47!
2. PMID 39737995 (Cong Ma / Jintao Zhu): Compute exact r, slope, intercept, max_err across ALL 15 mice & 8 standards for Fig. 5e (IL-1β) vs Fig. 5f (IL-6) vs Fig. 5g (TNF-α), plus check PubMed corresponding authors/affiliations!
3. PMID 39068220 (Huisheng Liu): Check full author list & Lihua Chen role + all batches in Fig. 1!
4. PMID 41484054 (Jin-Xuan Fan / Yuan-Di Zhao): Full Figure 5 mouse body-weight matrix (ALL groups) exact diff/lockstep analysis!
5. Final benign-vs-real checks on: 41286451 (Fig4i vs 4j), 39528818 (Fig 3e ACTIN), 37704614 (Fig 8 vs S17), 35931744 (Fig 8 R53:R60), 37684417 (Fig1 A), 39266583 (Fig 6c/6d), 39567558 (Fig 6c/6d).
"""
import json
import re
from collections import defaultdict
from pathlib import Path
import numpy as np
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
S1 = json.loads((BASE / "step1_c59_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((BASE / "step3_c59_sweep_results.json").read_text(encoding="utf-8"))
META = {str(p["pmid"]): p for plist in S1["hub_papers"].values() for p in plist}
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
            parts = [f"{openpyxl.utils.get_column_letter(max(1,c1)+off)}={f'{v:.6g}' if isinstance(v,float) else str(v).replace(chr(10),' ')[:36]}" for off, v in enumerate(row) if v is not None]
            if parts:
                lines.append(f"    R{idx:03d}: " + " | ".join(parts[:16]))
        return "\n".join(lines)
    for r in range(max(1, r1), min(ws.max_row, r2) + 1):
        parts = [f"{openpyxl.utils.get_column_letter(c)}={f'{ws.cell(r,c).value:.6g}' if isinstance(ws.cell(r,c).value,float) else str(ws.cell(r,c).value).replace(chr(10),' ')[:36]}" for c in range(max(1, c1), min(ws.max_column, c2) + 1) if ws.cell(r, c).value is not None]
        if parts:
            lines.append(f"    R{r:03d}: " + " | ".join(parts[:16]))
    return "\n".join(lines)


print("========================================================================")
print("1. PMID 34225711 (Kang Ning): REVERSE-ENGINEERED SYNERGY H1 FLUORESCENCE PROOF")
print("========================================================================")
fp34 = Path(BY_PMID["34225711"][0]["path"])
wb_val = openpyxl.load_workbook(fp34, data_only=True)
wb_frm = openpyxl.load_workbook(fp34, data_only=False)
ws_v, ws_f = wb_val["Table S2"], wb_frm["Table S2"]
# Check block (a) cII & pRE: OD in R13:17, Blank OD in R20 (mean 0.0515?), Fluo in R35:39, Blank Fluo in R42 (mean 309.66667?), Rf in R47:51
blank_od_a = np.mean([ws_v.cell(20, c).value for c in range(2, 8)])
blank_fl_a = np.mean([ws_v.cell(42, c).value for c in range(2, 8)])
print(f"  Block (a) mean blank OD={blank_od_a:.6f} (text H20={ws_v['H20'].value!r}), mean blank Fluo={blank_fl_a:.6f} (text H42={ws_v['H42'].value!r})")
for ri, r_od, r_fl, r_rf in [(0, 13, 35, 47), (1, 14, 36, 48), (2, 15, 37, 49), (3, 16, 38, 50), (4, 17, 39, 51)]:
    for col in [2, 3, 4, 5, 6, 7]:
        od = ws_v.cell(r_od, col).value
        fl = ws_v.cell(r_fl, col).value
        rf = ws_v.cell(r_rf, col).value
        rf_f = ws_f.cell(r_rf, col).value
        # Test blank_od=0.052 vs per-col blank vs mean
        rf_calc_mean = (fl - blank_fl_a) / (od - blank_od_a)
        rf_calc_rnd = (fl - 309.67) / (od - 0.052)
        rf_calc_col = (fl - ws_v.cell(42, col).value) / (od - ws_v.cell(20, col).value)
        if ri < 2 or col in (4, 7):
            cl = openpyxl.utils.get_column_letter(col)
            print(f"    {cl}{r_rf} (frm={rf_f}): Rf={rf:.6f} | Fluo={fl!r} | calc_rnd={rf_calc_rnd:.6f} (err={abs(rf-rf_calc_rnd):.2e}) | calc_mean={rf_calc_mean:.6f} (err={abs(rf-rf_calc_mean):.2e}) | calc_col={rf_calc_col:.6f} (err={abs(rf-rf_calc_col):.2e})")
# Also check Block (b) cols K..P (11..16) and Block (c) cols T..Y (20..25)
print("  --- Block (b) cI & pR (cols K..P) R34:R58 ---")
print(dump_block(wb_val, "Table S2", 34, 58, 10, 17))
print("  --- Check exact decimal places of raw Fluorescence in Blocks (a), (b), (c) ---")
for lbl, cols in [("Block (a) cII/pRE B..G", range(2, 8)), ("Block (b) cI/pR K..P", range(11, 17)), ("Block (c) cro/pRM T..Y", range(20, 26))]:
    decs = []
    for r in range(35, 40):
        for c in cols:
            v = ws_v.cell(r, c).value
            if isinstance(v, float):
                s = repr(v)
                decs.append(len(s.split(".")[1]) if "." in s else 0)
            elif isinstance(v, int):
                decs.append(0)
    print(f"    {lbl}: decimal digit counts of 'raw Synergy H1 Fluorescence' = {decs}")
wb_val.close(); wb_frm.close()

print("\n========================================================================")
print("2. PMID 39737995 (Cong Ma / Jintao Zhu): Fig. 5e (IL-1b) vs 5f (IL-6) vs 5g (TNF-a)")
print("========================================================================")
m397 = META.get("39737995", {})
print("  Full metadata:", json.dumps({k: m397.get(k) for k in ("pmid", "doi", "title", "journal_iso", "year", "authors")}, ensure_ascii=False)[:900])
fp397 = Path(BY_PMID["39737995"][0]["path"])
wb = openpyxl.load_workbook(fp397, data_only=True, read_only=True)
def get_col(sh, col_idx, r1, r2):
    ws = wb[sh]
    return [row[0] for row in ws.iter_rows(min_row=r1, max_row=r2, min_col=col_idx, max_col=col_idx, values_only=True)]

std_5e = np.array(get_col("Fig. 5e", 1, 3, 10), dtype=float)
std_5f = np.array(get_col("Fig. 5f", 1, 3, 10), dtype=float)
std_5g = np.array(get_col("Fig. 5g", 1, 3, 10), dtype=float)
od_5e = np.array(get_col("Fig. 5e", 3, 18, 32), dtype=float)
od_5f = np.array(get_col("Fig. 5f", 3, 16, 30), dtype=float)
od_5g = np.array(get_col("Fig. 5g", 3, 18, 32), dtype=float)
conc_5e = np.array(get_col("Fig. 5e", 4, 18, 32), dtype=float)
conc_5f = np.array(get_col("Fig. 5f", 4, 16, 30), dtype=float)
conc_5g = np.array(get_col("Fig. 5g", 4, 18, 32), dtype=float)

for name, x, y in [
    ("Standard Curve OD: 5e(IL-1b) vs 5f(IL-6) [n=8]", std_5e, std_5f),
    ("Standard Curve OD: 5e(IL-1b) vs 5g(TNF-a) [n=8]", std_5e, std_5g),
    ("Standard Curve OD: 5f(IL-6) vs 5g(TNF-a) [n=8]", std_5f, std_5g),
    ("15 Mice OD: 5e(IL-1b) vs 5f(IL-6) [n=15]", od_5e, od_5f),
    ("15 Mice OD: 5e(IL-1b) vs 5g(TNF-a) [n=15]", od_5e, od_5g),
    ("15 Mice OD: 5f(IL-6) vs 5g(TNF-a) [n=15]", od_5f, od_5g),
    ("15 Mice Conc: 5e(IL-1b) vs 5f(IL-6) [n=15]", conc_5e, conc_5f),
    ("15 Mice Conc: 5e(IL-1b) vs 5g(TNF-a) [n=15]", conc_5e, conc_5g),
]:
    r = float(np.corrcoef(x, y)[0, 1])
    a, b = np.polyfit(x, y, 1)
    resid = np.abs(y - (a * x + b))
    print(f"  {name:48s}: r={r:.10f} | y = {a:.8f}*x + {b:.8f} | max_err={resid.max():.2e}")
    # Also check per-point residuals for TNF-a
    if "TNF-a" in name and "15 Mice OD" in name:
        print("    Per-mouse residuals (5g - (a*5e+b)):", [round(float(v), 6) for v in (y - (a * x + b))])
        # Check excluding Mouse 5 (idx 4)
        mask = np.arange(15) != 4
        r2 = float(np.corrcoef(x[mask], y[mask])[0, 1])
        a2, b2 = np.polyfit(x[mask], y[mask], 1)
        res2 = np.max(np.abs(y[mask] - (a2 * x[mask] + b2)))
        print(f"    Excluding Mouse #5 (n=14/15): r={r2:.10f} | y = {a2:.8f}*x + {b2:.8f} | max_err={res2:.2e}")
wb.close()

print("\n========================================================================")
print("3. PMID 39068220 (Huisheng Liu): METADATA & BATCHES IN Fig. 1")
print("========================================================================")
m390 = META.get("39068220", {})
print("  Metadata:", json.dumps({k: m390.get(k) for k in ("pmid", "doi", "title", "journal_iso", "year", "authors")}, ensure_ascii=False)[:1000])

print("\n========================================================================")
print("4. PMID 41484054 (Jin-Xuan Fan / Yuan-Di Zhao): FULL Figure 5 BODY-WEIGHT LOCKSTEP")
print("========================================================================")
fp414 = Path(BY_PMID["41484054"][0]["path"])
wb = openpyxl.load_workbook(fp414, data_only=True)
ws = wb["Figure 5"]
print("  --- Figure 5 R38:R57 C1:C23 (A..W) ---")
print(dump_block(wb, "Figure 5", 38, 57, 1, 23))
# Extract all mouse body-weight columns (rows 42..56, 15 timepoints)
bw_cols = {}
for c in range(1, ws.max_column + 1):
    vals = [ws.cell(r, c).value for r in range(42, 57)]
    if all(isinstance(v, (int, float)) for v in vals):
        # skip Day columns (0, 2, 4, ...)
        if vals[:4] == [0, 2, 4, 6]:
            continue
        hdr = ws.cell(41, c).value or ws.cell(40, c).value or ""
        bw_cols[openpyxl.utils.get_column_letter(c)] = (str(hdr), np.array(vals, dtype=float))
print(f"  Found {len(bw_cols)} mouse body-weight series (15 timepoints each): {list(bw_cols.keys())}")
keys = list(bw_cols.keys())
for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        k1, k2 = keys[i], keys[j]
        v1, v2 = bw_cols[k1][1], bw_cols[k2][1]
        diffs = np.round(v2 - v1, 2)
        vals_u, cnts = np.unique(diffs, return_counts=True)
        mx_i = int(np.argmax(cnts))
        if cnts[mx_i] >= 8 or np.std(diffs) < 0.15:
            print(f"    LOCKSTEP {k1} vs {k2}: mode_diff={vals_u[mx_i]:+.1f} ({cnts[mx_i]}/15 days), std(diff)={np.std(diffs):.4f}, diffs={diffs.tolist()}")
wb.close()

print("\n========================================================================")
print("5. FINAL BENIGN-VS-REAL CHECKS (41286451, 39528818, 37704614, 35931744, 37684417, 39266583, 39567558)")
print("========================================================================")
# 5.1: 41286451 PMC XML caption for Figure 4i/4j
xml_dir = BASE / "pmc_xml_cache"
for pmid_chk in ["41286451", "39737995", "39068220", "37081014", "34225711", "41484054"]:
    m = META.get(pmid_chk, {})
    pmcid = m.get("pmcid", "")
    xf = xml_dir / f"{pmcid}.xml" if pmcid else None
    print(f"  XML check PMID={pmid_chk} PMCID={pmcid} exists={xf.exists() if xf else False}")
    if xf and xf.exists():
        txt = xf.read_text(encoding="utf-8", errors="ignore")
        # extract emails / corresp
        emails = sorted(set(re.findall(r"[\w\.\-]+@[\w\.\-]+\.\w+", txt)))
        print(f"    Emails in XML: {emails}")
        if pmid_chk == "41286451":
            for mcap in re.findall(r"Fig(?:ure)?\.?\s*4[^<]{0,200}?\bi\b[^<]{0,200}", txt, re.I)[:2]:
                print("    Fig4i text:", mcap[:220])
        if pmid_chk == "39068220":
            for mcap in re.findall(r"Lihua Chen[^<]{0,120}", txt, re.I)[:2]:
                print("    Lihua Chen text:", mcap)

# 5.2: 39528818 Fig. 3e exact formulas / all sheets check
fp = [Path(r["path"]) for r in BY_PMID["39528818"] if "MOESM5" in r["file"]][0]
wb_f = openpyxl.load_workbook(fp, data_only=False)
print("\n  --- [5.2] PMID 39528818 MOESM5 Fig. 3e formulas R23:R36 ---")
print(dump_block(wb_f, "Fig. 3e", 22, 36, 2, 8))
wb_f.close()

# 5.3: 37704614 Figure 8 vs S17 rows 15..35 (CD86 & MHC II)
fp = Path(BY_PMID["37704614"][0]["path"])
wb = openpyxl.load_workbook(fp, data_only=True)
print("\n  --- [5.3] PMID 37704614 Figure 8 R15:R21 vs Figure S17 R15:R21 ---")
print(dump_block(wb, "Figure 8", 15, 21, 1, 11))
print(dump_block(wb, "Figure S17", 15, 21, 1, 11))
wb.close()

# 5.4: 37684417 (Cong Ma) Fig1 A cols A..L rows 1..10
fp = Path(BY_PMID["37684417"][0]["path"])
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
print("\n  --- [5.4] PMID 37684417 Fig1 A R1:R10 C1:C12 ---")
print(dump_block(wb, "Fig1 A", 1, 10, 1, 12, ro=True))
wb.close()

# 5.5: 39266583 (Zhiqiang Luo) Fig. 6c vs 6d & Fig. 2d vs Supp Fig. 6a
fp = Path(BY_PMID["39266583"][0]["path"])
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
print("\n  --- [5.5] PMID 39266583 Fig. 6c vs 6d ---")
print(dump_block(wb, "Fig. 6c", 1, 8, 1, 8, ro=True))
print(dump_block(wb, "Fig. 6d", 1, 8, 1, 8, ro=True))
wb.close()

# 5.6: 39567558 (Yuan-Di Zhao) Fig 6c vs Fig 6d
fp = Path(BY_PMID["39567558"][0]["path"])
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
print("\n  --- [5.6] PMID 39567558 Fig 6c vs Fig 6d ---")
print(dump_block(wb, "Fig 6c", 1, 8, 1, 12, ro=True))
print(dump_block(wb, "Fig 6d", 1, 8, 1, 12, ro=True))
wb.close()

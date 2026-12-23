#!/usr/bin/env python3
"""R2 script: Surgical, hostile Red-Team verification of ALL 12 Wave3_NaturePortfolio_SourceData
papers directly against raw downloaded Excel workbooks (openpyxl + raw OOXML <f> tags)."""

import json
import math
import os
import re
import zipfile
import openpyxl
import numpy as np

BASE = os.path.expanduser("~/adv8_work")
W3_DIR = os.path.join(BASE, "wave3")

def wb_dir(doi):
    return os.path.join(W3_DIR, doi.split("/")[-1])

def get_file(doi, substr):
    d = wb_dir(doi)
    for fn in sorted(os.listdir(d)):
        if substr.lower() in fn.lower() and fn.lower().endswith(".xlsx"):
            return os.path.join(d, fn)
    return None

def load_wb(path):
    wb_val = openpyxl.load_workbook(path, data_only=True, read_only=False)
    wb_f = openpyxl.load_workbook(path, data_only=False, read_only=False)
    return wb_val, wb_f

def count_formulas(wb_f):
    tot = 0
    per = {}
    for sn in wb_f.sheetnames:
        ws = wb_f[sn]
        c = 0
        for row in ws.iter_rows():
            for cell in row:
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    c += 1
        per[sn] = c
        tot += c
    return tot, per

def fnum(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
        return float(v)
    return None

out = []
def log(msg):
    print(msg)
    out.append(msg)

# ----------------------------------------------------------------------
# W3-L1-01: 10.1038/s41556-021-00639-4 (Nature Cell Biology 2021)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-01 | 10.1038/s41556-021-00639-4 | Nature Cell Biology (2021)")
for moesm in ["MOESM5", "MOESM15", "MOESM7"]:
    p = get_file("10.1038/s41556-021-00639-4", moesm)
    if p:
        wv, wf = load_wb(p)
        tot, per = count_formulas(wf)
        backsolve = []
        for sn in wf.sheetnames:
            ws = wf[sn]
            for row in ws.iter_rows():
                for cell in row:
                    if isinstance(cell.value, str) and re.search(r"3\s*\*\s*[A-Z]+\$?\d+\s*-", cell.value):
                        backsolve.append((sn, cell.coordinate, cell.value, wv[sn][cell.coordinate].value))
        log(f"  {os.path.basename(p)}: wb_total_f={tot}, per_sheet={per}, n_backsolve_3x={len(backsolve)}")
        for s in backsolve[:12]:
            log(f"    BACKSOLVE {s}")

# ----------------------------------------------------------------------
# W3-L1-02: 10.1038/s41467-024-45101-9 (Nature Communications 2024)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-02 | 10.1038/s41467-024-45101-9 | Nature Communications (2024)")
p = get_file("10.1038/s41467-024-45101-9", "MOESM4")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames}")
    for sn in wv.sheetnames:
        if "5b" in sn.lower() or "s5" in sn.lower() or "5" in sn.lower():
            ws = wv[sn]
            log(f"  Sheet '{sn}': {ws.max_row}x{ws.max_column}")
            if ws.max_row >= 50 and ws.max_column >= 10:
                cols = []
                hdrs = []
                for c in range(1, ws.max_column+1):
                    vals = [fnum(ws.cell(r, c).value) for r in range(1, min(ws.max_row+1, 610))]
                    nums = [v for v in vals if v is not None]
                    if len(nums) >= 400:
                        cols.append((c, vals))
                        hdrs.append((c, [ws.cell(r, c).value for r in range(1, 5)]))
                log(f"    Numeric cols >=400 rows: {len(cols)}, sample headers: {hdrs[:6]}")
                if len(cols) >= 4:
                    # Check ratio of col j to col 2 (skip col 1 wavelength)
                    base_idx = 1
                    base = np.array([v if v is not None else np.nan for v in cols[base_idx][1]])
                    exact_ratios = []
                    for j in range(2, min(len(cols), 22)):
                        arr = np.array([v if v is not None else np.nan for v in cols[j][1]])
                        mask = np.isfinite(base) & np.isfinite(arr) & (np.abs(base) > 1e-6)
                        if mask.sum() > 100:
                            rat = arr[mask] / base[mask]
                            r_corr = np.corrcoef(base[mask], arr[mask])[0, 1]
                            exact_ratios.append((cols[j][0], int(mask.sum()), round(float(np.median(rat)), 6), round(float(np.std(rat)/abs(np.median(rat))), 6), round(float(r_corr), 7)))
                    log(f"    Col ratios vs col {cols[base_idx][0]}: {exact_ratios[:12]}")

# ----------------------------------------------------------------------
# W3-L1-03: 10.1038/s41590-020-0699-0 (Nature Immunology 2020)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-03 | 10.1038/s41590-020-0699-0 | Nature Immunology (2020)")
for moesm in ["MOESM5", "MOESM9"]:
    p = get_file("10.1038/s41590-020-0699-0", moesm)
    if p:
        wv, wf = load_wb(p)
        tot, per = count_formulas(wf)
        log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames}")
        for sn in wv.sheetnames:
            ws = wv[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
            for r in range(1, min(ws.max_row+1, 30)):
                row_v = [ws.cell(r, c).value for c in range(1, min(ws.max_column+1, 14))]
                if any(v is not None for v in row_v):
                    log(f"      R{r:02d}: {row_v}")

# ----------------------------------------------------------------------
# W3-L1-04: 10.1038/s41467-022-32505-8 (Nature Communications 2022)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-04 | 10.1038/s41467-022-32505-8 | Nature Communications (2022)")
p = get_file("10.1038/s41467-022-32505-8", "MOESM4")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames}")
    for sn in wv.sheetnames:
        if any(k in sn.lower() for k in ["s4", "fig 4", "fig4", "s12", "12b", "supp fig 4", "supp fig 12"]):
            ws = wv[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
            for r in range(1, min(ws.max_row+1, 70)):
                row_v = [ws.cell(r, c).value for c in range(1, min(ws.max_column+1, 12))]
                if any(v is not None for v in row_v):
                    if r <= 30 or r >= 55 or "s12" in sn.lower() or "12" in sn.lower():
                        log(f"      R{r:02d}: {row_v}")

# ----------------------------------------------------------------------
# W3-L1-05: 10.1038/s41587-022-01281-7 (Nature Biotechnology 2022)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-05 | 10.1038/s41587-022-01281-7 | Nature Biotechnology (2022)")
p = get_file("10.1038/s41587-022-01281-7", "MOESM6")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames[:10]}")
    for sn in wv.sheetnames:
        if "1" in sn and "b" in sn.lower():
            ws = wv[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
            r36 = [ws.cell(36, c).value for c in range(1, 10)]
            r42 = [ws.cell(42, c).value for c in range(1, 10)]
            log(f"      R36: {r36}")
            log(f"      R42: {r42}")
            diffs = []
            for c in range(2, 10):
                a, b = fnum(r36[c-1]), fnum(r42[c-1])
                if a is not None and b is not None:
                    diffs.append(round(b - a, 8))
            log(f"      R42-R36 diffs (cols B..I): {diffs}")

# ----------------------------------------------------------------------
# W3-L1-06: 10.1038/s41467-023-44464-9 (Nature Communications 2024)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-06 | 10.1038/s41467-023-44464-9 | Nature Communications (2024)")
p = get_file("10.1038/s41467-023-44464-9", "MOESM5")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, per_sheet={per}")
    for sn in wv.sheetnames:
        if "4b" in sn.lower() or "3e" in sn.lower():
            ws = wv[sn]
            wsf = wf[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}, f={per.get(sn)}):")
            for r in range(1, min(ws.max_row+1, 25)):
                vals = [ws.cell(r, c).value for c in range(1, min(ws.max_column+1, 12))]
                forms = [wsf.cell(r, c).value for c in range(1, min(ws.max_column+1, 12)) if isinstance(wsf.cell(r, c).value, str) and wsf.cell(r, c).value.startswith("=")]
                if any(v is not None for v in vals):
                    log(f"      R{r:02d}: {vals} | f={forms[:3]}")

# ----------------------------------------------------------------------
# W3-L1-07: 10.1038/s41467-021-23659-y (Nature Communications 2021)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-07 | 10.1038/s41467-021-23659-y | Nature Communications (2021)")
p = get_file("10.1038/s41467-021-23659-y", "MOESM4")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames[:15]}")
    for sn in wv.sheetnames:
        if "1b" in sn.lower() or sn.lower().strip() in ("fig 1b", "figure 1b", "fig. 1b", "fig.1b", "fig1b", "figure 1"):
            ws = wv[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
            for r in range(1, min(ws.max_row+1, 30)):
                rv = [ws.cell(r, c).value for c in range(1, min(ws.max_column+1, 18))]
                if any(v is not None for v in rv):
                    log(f"      R{r:02d}: {rv}")

# ----------------------------------------------------------------------
# W3-L1-08: 10.1038/s42255-020-00324-0 (Nature Metabolism 2020)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-08 | 10.1038/s42255-020-00324-0 | Nature Metabolism (2020)")
p = get_file("10.1038/s42255-020-00324-0", "MOESM3")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames}")
    for sn in wv.sheetnames:
        if "1b" in sn.lower() or "fig. 1" in sn.lower() or "1" in sn:
            ws = wv[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
            for r in range(1, min(ws.max_row+1, 16)):
                rv = [ws.cell(r, c).value for c in range(1, min(ws.max_column+1, 10))]
                if any(v is not None for v in rv):
                    e, f_v = fnum(rv[4]) if len(rv)>4 else None, fnum(rv[5]) if len(rv)>5 else None
                    d = round(f_v - e, 9) if (e is not None and f_v is not None) else None
                    log(f"      R{r:02d}: {rv} | F-E={d}")

# ----------------------------------------------------------------------
# W3-L1-09: 10.1038/s41467-020-18680-6 (Nature Communications 2020)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-09 | 10.1038/s41467-020-18680-6 | Nature Communications (2020)")
p = get_file("10.1038/s41467-020-18680-6", "MOESM4")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames}")
    for sn in wv.sheetnames:
        if "s4" in sn.lower() or "table s4" in sn.lower():
            ws = wv[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
            for r in range(1, min(ws.max_row+1, 10)):
                rv = [ws.cell(r, c).value for c in range(1, min(ws.max_column+1, 14))]
                if any(v is not None for v in rv):
                    log(f"      R{r:02d}: {rv}")
            # Compute R4 - R3 on E..L (cols 5..12)
            diffs = []
            for c in range(5, 13):
                a, b = fnum(ws.cell(3, c).value), fnum(ws.cell(4, c).value)
                diffs.append(repr(b - a) if (a is not None and b is not None) else None)
            log(f"      R4-R3 (E..L): {diffs}")

# ----------------------------------------------------------------------
# W3-L1-10: 10.1038/s43018-026-01284-2 (Nature Cancer 2026)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-10 | 10.1038/s43018-026-01284-2 | Nature Cancer (2026)")
for moesm in ["MOESM2", "MOESM3"]:
    p = get_file("10.1038/s43018-026-01284-2", moesm)
    if p:
        wv, wf = load_wb(p)
        tot, per = count_formulas(wf)
        log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames}")
        for sn in wv.sheetnames:
            if "7j" in sn.lower() or "7" in sn:
                ws = wv[sn]
                log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
                for r in range(1, min(ws.max_row+1, 25)):
                    rv = [ws.cell(r, c).value for c in range(1, min(ws.max_column+1, 14))]
                    if any(v is not None for v in rv):
                        log(f"      R{r:02d}: {rv}")

# ----------------------------------------------------------------------
# W3-L1-11: 10.1038/s41594-026-01949-7 (Nature Struct Mol Biol 2026)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-11 | 10.1038/s41594-026-01949-7 | NSMB (2026)")
p = get_file("10.1038/s41594-026-01949-7", "MOESM3")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets_with_f={ {k:v for k,v in per.items() if v>0} }")
    for sn in wv.sheetnames:
        if "5b" in sn.lower():
            ws = wv[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
            for r in range(1, min(ws.max_row+1, 15)):
                rv = [ws.cell(r, c).value for c in [1,2,4,14,17] if c <= ws.max_column]
                log(f"      R{r:02d} (cols A,B,D,N,Q): {rv}")
            # Fit 1-y = a*(1-x) for (D, N) and (B, Q)
            for (cx, cy, label) in [(4, 14, "D->N"), (2, 17, "B->Q")]:
                xs = [fnum(ws.cell(r, cx).value) for r in range(2, 13)]
                ys = [fnum(ws.cell(r, cy).value) for r in range(2, 13)]
                pairs = [(1-x, 1-y) for x, y in zip(xs, ys) if x is not None and y is not None and abs(1-x)>1e-9]
                if len(pairs) >= 5:
                    u = np.array([p[0] for p in pairs])
                    v = np.array([p[1] for p in pairs])
                    a = float(np.dot(u, v)/np.dot(u, u))
                    res = float(np.max(np.abs(v - a*u)))
                    corr = float(np.corrcoef(u, v)[0, 1])
                    log(f"      FIT {label} (1-y=a*(1-x)): n={len(pairs)}, a={a:.9f}, r={corr:.10f}, max_res={res:.2e}")

# ----------------------------------------------------------------------
# W3-L1-12: 10.1038/s41467-020-20723-x (Nature Communications 2021)
# ----------------------------------------------------------------------
log("\n" + "="*85)
log("W3-L1-12 | 10.1038/s41467-020-20723-x | Nature Communications (2021)")
p = get_file("10.1038/s41467-020-20723-x", "MOESM4")
if p:
    wv, wf = load_wb(p)
    tot, per = count_formulas(wf)
    log(f"  {os.path.basename(p)}: wb_total_f={tot}, sheets={wv.sheetnames}")
    for sn in wv.sheetnames:
        if "5" in sn:
            ws = wv[sn]
            log(f"    Sheet '{sn}' ({ws.max_row}x{ws.max_column}):")
            # Find row mentioning 5c
            for r in range(1, ws.max_row+1):
                rv = [ws.cell(r, c).value for c in range(1, min(ws.max_column+1, 10))]
                if any(isinstance(v, str) and "5c" in v.lower() for v in rv):
                    log(f"      Found 5c at row {r}:")
                    for rr in range(r, min(r+25, ws.max_row+1)):
                        row_vals = [ws.cell(rr, c).value for c in range(1, min(ws.max_column+1, 14))]
                        if any(v is not None for v in row_vals):
                            log(f"        R{rr:02d}: {row_vals}")
                    break

out_p = os.path.join(BASE, "wave3_deep_all12.txt")
with open(out_p, "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print(f"\nSaved {out_p} ({os.path.getsize(out_p)} bytes)")

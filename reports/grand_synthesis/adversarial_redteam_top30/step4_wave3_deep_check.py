import os, json, re, zipfile, math
from collections import defaultdict
import openpyxl

R = os.path.expanduser("~/adv1_top30/esm_files")
def is_num(v):
    return (not isinstance(v, bool)) and isinstance(v, (int, float)) and math.isfinite(v)

def dp_of(v):
    s = f"{float(v):.10f}".rstrip("0")
    return len(s.split(".")[1]) if "." in s else 0

def col_let(i):
    s = ""; n = i + 1
    while n > 0: n, r = divmod(n-1, 26); s = chr(65+r)+s
    return s

out = {}

# Check #10 Fig.1e full density columns + formulas
p10 = os.path.join(R, "r10", "41586_2024_7669_MOESM3_ESM.xlsx")
wb = openpyxl.load_workbook(p10, data_only=True, read_only=True)
r10 = [list(r[:12]) for i, r in enumerate(wb["Fig.1e"].iter_rows(values_only=True)) if i < 15]
wb.close()
lac90 = [r10[i][4] for i in range(2, 10) if i < len(r10)]
lac120 = [r10[i][6] for i in range(2, 10) if i < len(r10)]
out["10_fig1e"] = {"lac90_E3_E10": lac90, "lac120_G3_G10": lac120,
                   "exact_match": sum(1 for a,b in zip(lac90,lac120) if is_num(a) and is_num(b) and abs(a-b)<1e-9)}

# Check #22 Fig.4f exact +90 and +300 step diffs
p22 = os.path.join(R, "r22", "41590_2023_1738_MOESM8_ESM.xlsx")
wb = openpyxl.load_workbook(p22, data_only=True, read_only=True)
r22 = [list(r[:20]) for i, r in enumerate(wb["Fig. 4f"].iter_rows(values_only=True)) if i < 20]
wb.close()
d_veh_7_9 = [round(r22[3][c]-r22[2][c], 8) for c in range(2, 10) if is_num(r22[2][c]) and is_num(r22[3][c])]
out["22_fig4f"] = {"r2_day": r22[2][1], "r3_day": r22[3][1], "Vehicle_d9_minus_d7": d_veh_7_9, "all_rows_labels": [(i, r[0], r[1]) for i, r in enumerate(r22) if r[0] or r[1]]}

# Deep biological clone check (skipping monotonic x-axes, constant-ratio dilution grids, and small-int k/m quantization!) for #12, #20, #23, #25, #30
for rk in (12, 20, 23, 25, 30):
    pdir = os.path.join(R, f"r{rk:02d}")
    wbs = sorted([os.path.join(pdir, f) for f in os.listdir(pdir) if f.endswith(".xlsx") and not f.startswith("~$")])
    # Collect non-monotonic, >=3dp column vectors (len >= 5) excluding known same-data summary sheets
    vecs = []
    for xp in wbs:
        bn = os.path.basename(xp)
        wb = openpyxl.load_workbook(xp, data_only=True, read_only=True)
        for sn in wb.sheetnames:
            ws = wb[sn]
            rows = [list(r[:50]) for i, r in enumerate(ws.iter_rows(values_only=True)) if i < 250]
            nc = max((len(r) for r in rows), default=0)
            for c in range(min(nc, 45)):
                run = []
                for r in range(len(rows)):
                    v = rows[r][c] if c < len(rows[r]) else None
                    if is_num(v): run.append((r, float(v), dp_of(v)))
                    else:
                        if len(run) >= 5: vecs.append((bn, sn, c, run, rows))
                        run = []
                if len(run) >= 5: vecs.append((bn, sn, c, run, rows))
        wb.close()
    tmap = defaultdict(list)
    for bn, sn, c, run, rows in vecs:
        vals = [round(x[1], 7) for x in run]
        dps = [x[2] for x in run]
        # Skip strictly monotonic sequences (X-axes, time, wavelength, dilution)
        inc = all(vals[i] < vals[i+1] for i in range(len(vals)-1))
        dec = all(vals[i] > vals[i+1] for i in range(len(vals)-1))
        if inc or dec:
            continue
        # Skip if fewer than 4 distinct values or fewer than 4 high-dp values (>=3dp)
        for k in range(len(vals) - 4):
            sub = tuple(vals[k:k+5])
            if len(set(sub)) < 4: continue
            if sum(1 for d in dps[k:k+5] if d >= 3) < 4: continue
            # Skip known small-integer ratios like k/7.125 (common differences!)
            s_diffs = sorted(set(round(b-a, 5) for a, b in zip(sorted(set(sub)), sorted(set(sub))[1:])))
            if len(s_diffs) == 1:
                continue
            r0 = run[k][0]
            hdr = str([rows[rr][c] for rr in range(max(0,r0-3), r0) if c < len(rows[rr]) and rows[rr][c] is not None and not is_num(rows[rr][c])])[:50]
            tmap[sub].append((bn, sn, f"{col_let(c)}{r0+1}:{col_let(c)}{run[k+4][0]+1}", hdr))
    clones = []
    seen = set()
    for sub, locs in tmap.items():
        if len(locs) >= 2:
            # Prefer distinct column headers or sheets
            for i in range(len(locs)):
                for j in range(i+1, len(locs)):
                    a, b = locs[i], locs[j]
                    if (a[0], a[1], a[2]) == (b[0], b[1], b[2]): continue
                    key = (a[1], a[2], b[1], b[2])
                    if key in seen: continue
                    seen.add(key)
                    clones.append({"a": f"{a[0]}::{a[1]}!{a[2]} [{a[3]}]", "b": f"{b[0]}::{b[1]}!{b[2]} [{b[3]}]", "vals": list(sub)})
                    if len(clones) >= 10: break
                if len(clones) >= 10: break
        if len(clones) >= 10: break
    out[f"w3_{rk}"] = {"wbs": len(wbs), "non_monotonic_5pt_highdp_clones": len(clones), "samples": clones[:5]}

with open(os.path.expanduser("~/adv1_top30/step4_wave3_deep.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2, default=str)
print(json.dumps(out, ensure_ascii=False, indent=2, default=str)[:4000])

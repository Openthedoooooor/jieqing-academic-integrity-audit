import json
import math
from collections import defaultdict
from pathlib import Path
import numpy as np
import openpyxl

BASE_DIR = Path("/home/auditor/10T3/paper_audit/benchmarks_real/case1_nature_2025_sourcedata")
xlsx_files = sorted(BASE_DIR.glob("*.xlsx")) + sorted((BASE_DIR / "moesm4_extracted").rglob("*.xlsx"))


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def col_letter(i):
    s = ""
    while i > 0:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


print("=== WORKBOOK & SHEET STRUCTURE ===")
all_sheets_data = []
for xf in xlsx_files:
    rel = str(xf.relative_to(BASE_DIR))
    wb = openpyxl.load_workbook(xf, data_only=True, read_only=True)
    info = []
    for sn in wb.sheetnames:
        ws = wb[sn]
        rows = list(ws.iter_rows(values_only=True))
        nr = len(rows)
        nc = max((len(r) for r in rows), default=0)
        n_nums = sum(1 for r in rows for v in r if is_num(v))
        info.append(f"{sn}({nr}x{nc},nums={n_nums})")
        all_sheets_data.append((rel, sn, rows))
    wb.close()
    print(f"  {rel}: " + ", ".join(info))

# Check within each sheet: pairwise column-column and row-row difference analysis (including len>=3 and short replicates!)
# Also check exact +/-0.2, +/-0.3, +/-0.1, +/-0.5, +/-1, +/-2, +/-10, +/-20, +/-26, etc.
# AND check transposed (col vs row) or formula cells (data_only=False)!
print("\n=== CHECKING FORMULAS (data_only=False) ===")
formula_count = 0
formula_samples = []
for xf in xlsx_files:
    rel = str(xf.relative_to(BASE_DIR))
    wb = openpyxl.load_workbook(xf, data_only=False, read_only=True)
    for sn in wb.sheetnames:
        ws = wb[sn]
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            for c_idx, v in enumerate(row, start=1):
                if isinstance(v, str) and v.startswith("="):
                    formula_count += 1
                    if len(formula_samples) < 30:
                        formula_samples.append((rel, sn, f"{col_letter(c_idx)}{r_idx}", v))
    wb.close()
print(f"Total formula cells across 21 workbooks: {formula_count}")
for fs in formula_samples[:20]:
    print("  FORMULA:", fs)

# Now inspect constant-offset pairs WITHIN each sheet for ANY two columns (even len=3..4 or with tiny gaps)
# and specifically check for fractional offsets like 0.1, 0.2, 0.3, 0.4, 0.5, etc.
print("\n=== SCANNING WITHIN-SHEET & CROSS-SHEET FRACTIONAL & INTEGER OFFSETS (len>=3, non-trivial floats) ===")
frac_offset_hits = []
all_offset_hits = []

for rel, sn, rows in all_sheets_data:
    if not rows:
        continue
    nr = len(rows)
    nc = max(len(r) for r in rows)
    # Build numeric dict per column: col -> {row_idx: val}
    col_maps = {}
    for c in range(nc):
        mp = {}
        for r in range(nr):
            v = rows[r][c] if c < len(rows[r]) else None
            if is_num(v):
                mp[r] = float(v)
        if len(mp) >= 3:
            col_maps[c] = mp
    cols = sorted(col_maps.keys())
    for i in range(len(cols)):
        c1 = cols[i]
        m1 = col_maps[c1]
        for j in range(i + 1, len(cols)):
            c2 = cols[j]
            m2 = col_maps[c2]
            common_rows = sorted(set(m1.keys()) & set(m2.keys()))
            if len(common_rows) < 3:
                continue
            diffs = [m2[r] - m1[r] for r in common_rows]
            # Look for contiguous runs in common_rows where diff is constant (tol 1e-4) AND non-zero
            k = 0
            while k < len(common_rows):
                d0 = diffs[k]
                end = k + 1
                while end < len(common_rows) and abs(diffs[end] - d0) < 1e-4:
                    end += 1
                run_len = end - k
                if run_len >= 3 and abs(d0) > 1e-6:
                    sub_r = common_rows[k:end]
                    vals1 = [m1[r] for r in sub_r]
                    vals2 = [m2[r] for r in sub_r]
                    # Filter trivial constant or arithmetic progression
                    u1 = len(set(round(x, 5) for x in vals1))
                    if u1 >= 3:
                        d1 = np.diff(vals1)
                        is_ap = np.all(np.abs(d1 - d1[0]) < 1e-5)
                        has_frac = sum(1 for x in vals1 if abs(x - round(x)) > 1e-6) >= 2
                        if not is_ap and (has_frac or run_len >= 5):
                            rec = {
                                "orient": "col_same_rows",
                                "file": rel,
                                "sheet": sn,
                                "c1": col_letter(c1 + 1),
                                "c2": col_letter(c2 + 1),
                                "rows": f"{sub_r[0]+1}-{sub_r[-1]+1}",
                                "len": run_len,
                                "offset": round(d0, 6),
                                "v1": [round(x, 5) for x in vals1[:6]],
                                "v2": [round(x, 5) for x in vals2[:6]],
                            }
                            all_offset_hits.append(rec)
                            if abs(d0 - round(d0)) > 1e-4:
                                frac_offset_hits.append(rec)
                k = end

    # Same for ROW pairs (aligned on same columns)
    row_maps = {}
    for r in range(nr):
        mp = {}
        for c in range(len(rows[r])):
            v = rows[r][c]
            if is_num(v):
                mp[c] = float(v)
        if len(mp) >= 3:
            row_maps[r] = mp
    rlist = sorted(row_maps.keys())
    if len(rlist) <= 400:
        for i in range(len(rlist)):
            r1 = rlist[i]
            m1 = row_maps[r1]
            for j in range(i + 1, len(rlist)):
                r2 = rlist[j]
                m2 = row_maps[r2]
                common_cols = sorted(set(m1.keys()) & set(m2.keys()))
                if len(common_cols) < 3:
                    continue
                diffs = [m2[c] - m1[c] for c in common_cols]
                k = 0
                while k < len(common_cols):
                    d0 = diffs[k]
                    end = k + 1
                    while end < len(common_cols) and abs(diffs[end] - d0) < 1e-4:
                        end += 1
                    run_len = end - k
                    if run_len >= 3 and abs(d0) > 1e-6:
                        sub_c = common_cols[k:end]
                        vals1 = [m1[c] for c in sub_c]
                        vals2 = [m2[c] for c in sub_c]
                        u1 = len(set(round(x, 5) for x in vals1))
                        if u1 >= 3:
                            d1 = np.diff(vals1)
                            is_ap = np.all(np.abs(d1 - d1[0]) < 1e-5)
                            has_frac = sum(1 for x in vals1 if abs(x - round(x)) > 1e-6) >= 2
                            if not is_ap and (has_frac or run_len >= 5):
                                rec = {
                                    "orient": "row_same_cols",
                                    "file": rel,
                                    "sheet": sn,
                                    "r1": r1 + 1,
                                    "r2": r2 + 1,
                                    "cols": f"{col_letter(sub_c[0]+1)}-{col_letter(sub_c[-1]+1)}",
                                    "len": run_len,
                                    "offset": round(d0, 6),
                                    "v1": [round(x, 5) for x in vals1[:6]],
                                    "v2": [round(x, 5) for x in vals2[:6]],
                                }
                                all_offset_hits.append(rec)
                                if abs(d0 - round(d0)) > 1e-4:
                                    frac_offset_hits.append(rec)
                    k = end

print(f"Total aligned constant-offset hits (len>=3): {len(all_offset_hits)}")
print(f"Fractional (non-integer) constant-offset hits (len>=3): {len(frac_offset_hits)}")
frac_hist = defaultdict(int)
for h in frac_offset_hits:
    frac_hist[round(abs(h["offset"]), 4)] += 1
print("Top fractional |offset| values:", sorted(frac_hist.items(), key=lambda x: -x[1])[:20])

print("\n--- SAMPLE FRACTIONAL OFFSET HITS (sorted by len desc) ---")
for h in sorted(frac_offset_hits, key=lambda x: -x["len"])[:30]:
    print(" ", h)

# Also check specifically for differences around 0.2 or 0.3 WITH small jitter (e.g., 0.19..0.21 or 0.29..0.31)
# OR check if Fig 3 (MOESM7) / Supp Fig 8 has constant offsets at len>=3 with +/-0.2 / +/-0.3!
print("\n=== CHECKING SPECIFICALLY +/-0.1, +/-0.2, +/-0.3, +/-0.02, +/-0.03 (exact or approx tol=0.01) ===")
target_hits = []
for rel, sn, rows in all_sheets_data:
    if not rows:
        continue
    nr = len(rows)
    nc = max(len(r) for r in rows)
    col_maps = {}
    for c in range(nc):
        mp = {r: float(rows[r][c]) for r in range(nr) if c < len(rows[r]) and is_num(rows[r][c])}
        if len(mp) >= 4:
            col_maps[c] = mp
    cols = sorted(col_maps.keys())
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            c1, c2 = cols[i], cols[j]
            m1, m2 = col_maps[c1], col_maps[c2]
            common = sorted(set(m1.keys()) & set(m2.keys()))
            if len(common) < 4:
                continue
            diffs = np.array([m2[r] - m1[r] for r in common])
            for target in [0.1, -0.1, 0.2, -0.2, 0.3, -0.3]:
                mask = np.abs(diffs - target) < 1e-3
                if np.sum(mask) >= 4:
                    # check values are non-trivial floats
                    idx = np.where(mask)[0]
                    vals1 = [m1[common[k]] for k in idx]
                    vals2 = [m2[common[k]] for k in idx]
                    if len(set(round(x, 4) for x in vals1)) >= 4:
                        target_hits.append({
                            "file": rel, "sheet": sn, "c1": col_letter(c1+1), "c2": col_letter(c2+1),
                            "target_offset": target, "matched_count": int(np.sum(mask)), "total_common": len(common),
                            "v1_sample": [round(x, 5) for x in vals1[:6]],
                            "v2_sample": [round(x, 5) for x in vals2[:6]],
                        })
print(f"Found {len(target_hits)} column pairs with >=4 aligned cells differing by exact +/-0.1/0.2/0.3:")
for th in sorted(target_hits, key=lambda x: -x["matched_count"])[:30]:
    print(" ", th)

# Also check MULTIPLICATIVE constant ratios (e.g., B = k * A)
print("\n=== CHECKING CONSTANT RATIO / SCALING DUPLICATIONS (len>=5) ===")
ratio_hits = []
for rel, sn, rows in all_sheets_data:
    if not rows:
        continue
    nr = len(rows)
    nc = max(len(r) for r in rows)
    col_maps = {c: {r: float(rows[r][c]) for r in range(nr) if c < len(rows[r]) and is_num(rows[r][c]) and abs(float(rows[r][c])) > 1e-9} for c in range(nc)}
    cols = [c for c, mp in col_maps.items() if len(mp) >= 5]
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            c1, c2 = cols[i], cols[j]
            m1, m2 = col_maps[c1], col_maps[c2]
            common = sorted(set(m1.keys()) & set(m2.keys()))
            if len(common) < 5:
                continue
            ratios = [m2[r] / m1[r] for r in common]
            k = 0
            while k < len(common):
                r0 = ratios[k]
                end = k + 1
                while end < len(common) and abs(ratios[end] - r0) < 1e-4:
                    end += 1
                if end - k >= 5 and abs(r0 - 1.0) > 1e-4:
                    vals1 = [m1[common[x]] for x in range(k, end)]
                    if len(set(round(v, 4) for v in vals1)) >= 4 and sum(1 for v in vals1 if abs(v - round(v)) > 1e-6) >= 3:
                        ratio_hits.append({
                            "file": rel, "sheet": sn, "c1": col_letter(c1+1), "c2": col_letter(c2+1),
                            "len": end - k, "ratio": round(r0, 6),
                            "v1": [round(v, 5) for v in vals1[:5]],
                            "v2": [round(m2[common[x]], 5) for x in range(k, min(end, k+5))],
                        })
                k = end
print(f"Found {len(ratio_hits)} constant-ratio column pairs (len>=5):")
for rh in sorted(ratio_hits, key=lambda x: -x["len"])[:20]:
    print(" ", rh)

with open(BASE_DIR / "case1_deep_inspect.json", "w", encoding="utf-8") as f:
    json.dump({
        "formula_count": formula_count,
        "formula_samples": formula_samples,
        "frac_offset_hits": sorted(frac_offset_hits, key=lambda x: -x["len"])[:200],
        "all_offset_hits_count": len(all_offset_hits),
        "target_01_02_03_hits": sorted(target_hits, key=lambda x: -x["matched_count"])[:100],
        "ratio_hits": sorted(ratio_hits, key=lambda x: -x["len"])[:100],
    }, f, indent=2)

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


# Inspect what values look like in Fig 3 (MOESM7), Fig 1 (MOESM5), Ext Data Fig 4 (MOESM13), Supp Fig 8
for fname in [
    "41586_2025_8835_MOESM7_ESM.xlsx",
    "41586_2025_8835_MOESM13_ESM.xlsx",
    "moesm4_extracted/2023-12-22794B-s4/2023-12-22794B-Source Data Supplementary Figure 8.xlsx",
]:
    p = BASE_DIR / fname
    wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
    print(f"\n=== SAMPLE OF {fname} ===")
    for sn in wb.sheetnames[:3]:
        ws = wb[sn]
        rows = list(ws.iter_rows(values_only=True))
        print(f"  Sheet '{sn}': {len(rows)} rows x {max(len(r) for r in rows)} cols")
        for r_idx in range(min(8, len(rows))):
            non_empty = [(col_letter(c+1), rows[r_idx][c]) for c in range(len(rows[r_idx])) if rows[r_idx][c] is not None]
            print(f"    Row {r_idx+1} (n={len(non_empty)}): {non_empty[:10]}")
    wb.close()

# Now scan EVERY numeric cell block (both row-wise AND col-wise, even across DIFFERENT column ranges in the same row,
# or across different sheets/files!) with window=4 and tolerance=0.002 to catch ANY +0.2 / +0.3 / +0.1 / integer offset!
# Note: First check why some cells have differences of 0.2 or 0.3 across ANY two rows/cols in ALL 21 workbooks!
print("\n=== CHECKING ALL ROW PAIRS & BLOCK PAIRS FOR +/-0.1, +/-0.2, +/-0.3, +/-0.5, +/-1, +/-2, +/-10, +/-20, +/-26, +/-38, +/-40 ===")
# Extract all horizontal runs of length >= 4 (split by None/non-numeric)
h_runs = []
for xf in xlsx_files:
    rel = str(xf.relative_to(BASE_DIR))
    wb = openpyxl.load_workbook(xf, data_only=True, read_only=True)
    for sn in wb.sheetnames:
        ws = wb[sn]
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            run = []
            sc = None
            for c_idx, v in enumerate(row, start=1):
                if is_num(v):
                    if sc is None:
                        sc = c_idx
                    run.append(float(v))
                else:
                    if len(run) >= 4:
                        h_runs.append((rel, sn, r_idx, sc, run))
                    run = []
                    sc = None
            if len(run) >= 4:
                h_runs.append((rel, sn, r_idx, sc, run))
    wb.close()

print(f"Total horizontal runs (len>=4): {len(h_runs)}")

# Hash 4-element diff vectors (rounded to 3 decimals) to catch offset matches even with 3-decimal rounding!
W = 4
h_idx = defaultdict(list)
for i, (rel, sn, r_idx, sc, vals) in enumerate(h_runs):
    diffs = [round(vals[k+1] - vals[k], 3) for k in range(len(vals)-1)]
    for pos in range(len(vals) - W + 1):
        sub = vals[pos:pos+W]
        if len(set(round(x, 4) for x in sub)) < 3:
            continue
        dkey = tuple(diffs[pos:pos+W-1])
        if len(set(dkey)) <= 1:
            continue
        # require at least 2 fractional values OR values > 10
        if sum(1 for x in sub if abs(x - round(x)) > 1e-6) < 2 and max(abs(x) for x in sub) <= 10:
            continue
        h_idx[dkey].append((i, pos))

offset_summary = defaultdict(list)
seen = set()
for dkey, occs in h_idx.items():
    if len(occs) < 2 or len(occs) > 100:
        continue
    for a in range(len(occs)):
        i1, p1 = occs[a]
        v1 = h_runs[i1][4]
        for b in range(a+1, len(occs)):
            i2, p2 = occs[b]
            if i1 == i2 and abs(p1 - p2) < W:
                continue
            v2 = h_runs[i2][4]
            c0 = v2[p2] - v1[p1]
            if abs(c0) < 1e-6:
                continue
            lp1, lp2 = p1, p2
            while lp1 > 0 and lp2 > 0 and abs((v2[lp2-1] - v1[lp1-1]) - c0) < 2e-3:
                lp1 -= 1
                lp2 -= 1
            rp1, rp2 = p1 + W, p2 + W
            while rp1 < len(v1) and rp2 < len(v2) and abs((v2[rp2] - v1[rp1]) - c0) < 2e-3:
                rp1 += 1
                rp2 += 1
            rlen = rp1 - lp1
            canon = (i1, lp1, i2, lp2, rlen)
            if canon in seen:
                continue
            seen.add(canon)
            sub1 = v1[lp1:rp1]
            sub2 = v2[lp2:rp2]
            if len(set(round(x, 4) for x in sub1)) < 3:
                continue
            offs = [sub2[k] - sub1[k] for k in range(rlen)]
            moff = float(np.mean(offs))
            merr = float(np.max(np.abs(np.array(offs) - moff)))
            # filter pure integers unless rlen >= 6
            frac_cnt = sum(1 for x in sub1 if abs(x - round(x)) > 1e-6)
            if frac_cnt < 2 and rlen < 6:
                continue
            key_off = round(abs(moff), 3)
            offset_summary[key_off].append((rlen, moff, merr, i1, lp1, rp1, i2, lp2, rp2))

print("\nHorizontal (row-wise) constant-offset histogram (len>=4, tol=2e-3):")
for koff, items in sorted(offset_summary.items(), key=lambda x: (-max(it[0] for it in x[1]), -len(x[1])))[:30]:
    best = max(items, key=lambda it: it[0])
    rlen, moff, merr, i1, lp1, rp1, i2, lp2, rp2 = best
    r1 = h_runs[i1]
    r2 = h_runs[i2]
    print(f"  |offset|={koff} (n_pairs={len(items)}, max_len={rlen}, off={moff:+.5f}, err={merr:.2e}): "
          f"{r1[0]}[{r1[1]}!R{r1[2]}:{col_letter(r1[3]+lp1)}-{col_letter(r1[3]+rp1-1)}] vs "
          f"{r2[0]}[{r2[1]}!R{r2[2]}:{col_letter(r2[3]+lp2)}-{col_letter(r2[3]+rp2-1)}]")
    print(f"     A={r1[4][lp1:lp1+6]}")
    print(f"     B={r2[4][lp2:lp2+6]}")

# ALSO check if any values in MOESM7 (Fig 3) / MOESM13 / MOESM5 / Supp Fig 8 have sorted-set constant offset
# (e.g., if the values are sorted in ascending order or permuted!)
print("\n=== CHECKING EXACT MULTISETS / SORTED COLUMN & ROW CONSTANT-OFFSET (catching permuted blocks!) ===")
# For each sheet, compare rows of same length >= 10 after sorting!
sorted_offset_hits = []
by_len = defaultdict(list)
for i, (rel, sn, r_idx, sc, vals) in enumerate(h_runs):
    if len(vals) >= 10 and len(set(round(x, 4) for x in vals)) >= 8:
        sv = sorted(vals)
        # hash diffs of sorted values (first 8 diffs)
        dkey = tuple(round(sv[k+1] - sv[k], 3) for k in range(8))
        if len(set(dkey)) > 1:
            by_len[(len(vals), dkey)].append((i, sv))

for (L, dkey), items in by_len.items():
    if len(items) < 2:
        continue
    for a in range(len(items)):
        for b in range(a+1, len(items)):
            i1, sv1 = items[a]
            i2, sv2 = items[b]
            diffs = np.array(sv2) - np.array(sv1)
            if np.max(np.abs(diffs - diffs[0])) < 1e-3:
                sorted_offset_hits.append((L, float(diffs[0]), h_runs[i1][:4], h_runs[i2][:4]))

print(f"Found {len(sorted_offset_hits)} full-row sorted exact/offset matches (len>=10):")
for hit in sorted_offset_hits[:25]:
    print(" ", hit)

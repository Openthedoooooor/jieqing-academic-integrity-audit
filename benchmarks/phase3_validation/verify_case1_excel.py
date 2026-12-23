import hashlib
import json
import math
import zipfile
from collections import defaultdict
from pathlib import Path
import numpy as np
import openpyxl
import requests

BASE_DIR = Path("/home/auditor/10T3/paper_audit/benchmarks_real/case1_nature_2025_sourcedata")
ZIP_URL = "https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-025-08835-0/MediaObjects/41586_2025_8835_MOESM4_ESM.zip"
ZIP_PATH = BASE_DIR / "41586_2025_8835_MOESM4_ESM.zip"
ZIP_EXTRACT_DIR = BASE_DIR / "moesm4_extracted"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# 1. Download MOESM4_ESM.zip if not present
if not ZIP_PATH.exists():
    r = requests.get(ZIP_URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=120, stream=True)
    r.raise_for_status()
    with open(ZIP_PATH, "wb") as f:
        for chunk in r.iter_content(65536):
            if chunk:
                f.write(chunk)
    print(f"Downloaded {ZIP_PATH.name}: {ZIP_PATH.stat().st_size} bytes | sha256={sha256_file(ZIP_PATH)}")
else:
    print(f"Already exists {ZIP_PATH.name}: {ZIP_PATH.stat().st_size} bytes")

ZIP_EXTRACT_DIR.mkdir(exist_ok=True)
with zipfile.ZipFile(ZIP_PATH, "r") as zf:
    zf.extractall(ZIP_EXTRACT_DIR)
    print(f"Extracted {len(zf.namelist())} entries from MOESM4 zip:")
    for name in zf.namelist():
        print("  zip entry:", name)

# Collect all xlsx files
xlsx_files = sorted(BASE_DIR.glob("*.xlsx")) + sorted(ZIP_EXTRACT_DIR.rglob("*.xlsx"))
print(f"\nScanning {len(xlsx_files)} Excel workbooks...")


def is_number(v):
    if isinstance(v, bool) or v is None:
        return False
    if isinstance(v, (int, float)):
        return math.isfinite(v)
    return False


def is_trivial_seq(vals):
    """Filter out trivial monotonic index/time/constant sequences like [0,1,2,3,4] or [1,1,1,1,1]."""
    arr = np.array(vals, dtype=float)
    if len(set(np.round(arr, 6))) <= 2:
        return True
    diffs = np.diff(arr)
    # Uniform arithmetic progression (e.g., timepoints 0, 5, 10, 15, 20 or 1, 2, 3, 4, 5)
    if np.all(np.abs(diffs - diffs[0]) < 1e-7):
        return True
    # Pure small integer sequence like ranks/counts 0..10 with low decimal entropy
    if np.all(np.abs(arr - np.round(arr)) < 1e-9) and np.max(np.abs(arr)) <= 10:
        return True
    return False


def has_fractional_precision(vals, min_frac_count=3):
    """Prefer real experimental floats (not just integer indices)."""
    frac = sum(1 for v in vals if abs(v - round(v)) > 1e-9)
    return frac >= min_frac_count


def col_letter(idx_1based: int) -> str:
    s = ""
    n = idx_1based
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


# Extract every contiguous numeric column segment (len >= 5) from every sheet
segments = []  # list of dicts
workbook_inventory = []

for xfile in xlsx_files:
    rel = str(xfile.relative_to(BASE_DIR))
    wb = openpyxl.load_workbook(xfile, data_only=True, read_only=True)
    sheet_names = wb.sheetnames
    wb_num_cells = 0
    for sname in sheet_names:
        ws = wb[sname]
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            continue
        max_cols = max(len(r) for r in rows)
        for c in range(max_cols):
            # Extract contiguous numeric runs down column c
            run_vals = []
            run_start_row = None
            header_hint = ""
            for r_idx, row in enumerate(rows, start=1):
                v = row[c] if c < len(row) else None
                if is_number(v):
                    wb_num_cells += 1
                    if run_start_row is None:
                        run_start_row = r_idx
                        # capture up to 2 header rows above
                        hdrs = []
                        for hr in range(max(1, r_idx - 3), r_idx):
                            hv = rows[hr - 1][c] if c < len(rows[hr - 1]) else None
                            if hv is not None and not is_number(hv):
                                hdrs.append(str(hv).strip())
                        header_hint = " / ".join(hdrs)
                    run_vals.append(float(v))
                else:
                    if len(run_vals) >= 5:
                        segments.append({
                            "file": rel,
                            "sheet": sname,
                            "col": col_letter(c + 1),
                            "col_idx": c + 1,
                            "start_row": run_start_row,
                            "end_row": run_start_row + len(run_vals) - 1,
                            "header": header_hint,
                            "values": run_vals,
                        })
                    run_vals = []
                    run_start_row = None
            if len(run_vals) >= 5:
                segments.append({
                    "file": rel,
                    "sheet": sname,
                    "col": col_letter(c + 1),
                    "col_idx": c + 1,
                    "start_row": run_start_row,
                    "end_row": run_start_row + len(run_vals) - 1,
                    "header": header_hint,
                    "values": run_vals,
                })
    wb.close()
    workbook_inventory.append({
        "file": rel,
        "size_bytes": xfile.stat().st_size,
        "sha256": sha256_file(xfile),
        "sheets": sheet_names,
        "numeric_cells": wb_num_cells,
    })

print(f"Extracted {len(segments)} numeric column segments (len >= 5) across {len(xlsx_files)} workbooks.")

# 2. Detect EXACT and CONSTANT-OFFSET duplicated windows using first-difference hashing!
# Key insight: If B[j : j+W] = A[i : i+W] + c (for ANY constant offset c, including c=0!),
# then the first-difference vector diff(B[j:j+W]) == diff(A[i:i+W])!
# Rounding diffs to 6 decimal places hashes ALL exact AND constant-offset matches in O(N)!

WINDOW = 5
diff_index = defaultdict(list)  # tuple of rounded diffs -> list of (seg_idx, offset_in_seg)

for seg_idx, seg in enumerate(segments):
    vals = seg["values"]
    if len(vals) < WINDOW:
        continue
    diffs = [round(vals[k + 1] - vals[k], 5) for k in range(len(vals) - 1)]
    for pos in range(len(vals) - WINDOW + 1):
        sub = vals[pos:pos + WINDOW]
        if is_trivial_seq(sub):
            continue
        key = tuple(diffs[pos:pos + WINDOW - 1])
        # Skip if all diffs are 0 or identical
        if len(set(key)) <= 1:
            continue
        diff_index[key].append((seg_idx, pos))

# Merge maximal matching runs between pairs of segments
# For any pair of occurrences (s1, p1), (s2, p2) with (s1, p1) < (s2, p2), extend right & left!
seen_maximal = set()
exact_matches = []
offset_matches = []

for key, occs in diff_index.items():
    if len(occs) < 2 or len(occs) > 200:  # ignore ultra-common template axis columns if any
        continue
    for a_i in range(len(occs)):
        s1, p1 = occs[a_i]
        v1 = segments[s1]["values"]
        for b_i in range(a_i + 1, len(occs)):
            s2, p2 = occs[b_i]
            if s1 == s2 and abs(p1 - p2) < WINDOW:
                continue
            v2 = segments[s2]["values"]
            # Compute initial offset
            c0 = v2[p2] - v1[p1]
            # Check left extension to find true start of maximal match
            lp1, lp2 = p1, p2
            while lp1 > 0 and lp2 > 0 and abs((v2[lp2 - 1] - v1[lp1 - 1]) - c0) < 1e-4:
                lp1 -= 1
                lp2 -= 1
            # Extend right
            rp1, rp2 = p1 + WINDOW, p2 + WINDOW
            while rp1 < len(v1) and rp2 < len(v2) and abs((v2[rp2] - v1[rp1]) - c0) < 1e-4:
                rp1 += 1
                rp2 += 1
            run_len = rp1 - lp1
            canon = (s1, lp1, s2, lp2, run_len)
            if canon in seen_maximal:
                continue
            seen_maximal.add(canon)

            sub1 = v1[lp1:rp1]
            sub2 = v2[lp2:rp2]
            if is_trivial_seq(sub1):
                continue
            offsets = [sub2[k] - sub1[k] for k in range(run_len)]
            mean_off = float(np.mean(offsets))
            max_err = float(np.max(np.abs(np.array(offsets) - mean_off)))
            # Require high precision match
            if max_err > 1e-4:
                continue
            # Filter out matches that are purely small integers with no decimal precision unless len >= 8
            if not has_fractional_precision(sub1, min_frac_count=3) and run_len < 8:
                continue

            seg1 = segments[s1]
            seg2 = segments[s2]
            rec = {
                "run_len": run_len,
                "offset": round(mean_off, 6),
                "max_residual": round(max_err, 9),
                "type": "EXACT_DUPLICATION" if abs(mean_off) < 1e-6 else "CONSTANT_OFFSET_DUPLICATION",
                "a": {
                    "file": seg1["file"],
                    "sheet": seg1["sheet"],
                    "range": f"{seg1['col']}{seg1['start_row'] + lp1}:{seg1['col']}{seg1['start_row'] + rp1 - 1}",
                    "header": seg1["header"],
                    "sample_vals": [round(x, 6) for x in sub1[:8]],
                },
                "b": {
                    "file": seg2["file"],
                    "sheet": seg2["sheet"],
                    "range": f"{seg2['col']}{seg2['start_row'] + lp2}:{seg2['col']}{seg2['start_row'] + rp2 - 1}",
                    "header": seg2["header"],
                    "sample_vals": [round(x, 6) for x in sub2[:8]],
                },
            }
            if rec["type"] == "EXACT_DUPLICATION":
                exact_matches.append(rec)
            else:
                offset_matches.append(rec)

# Also check HORIZONTAL (row-wise) exact & offset duplications (some sheets lay out replicates across rows!)
row_segments = []
for xfile in xlsx_files:
    rel = str(xfile.relative_to(BASE_DIR))
    wb = openpyxl.load_workbook(xfile, data_only=True, read_only=True)
    for sname in wb.sheetnames:
        ws = wb[sname]
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            run_vals = []
            run_start_col = None
            for c_idx, v in enumerate(row, start=1):
                if is_number(v):
                    if run_start_col is None:
                        run_start_col = c_idx
                    run_vals.append(float(v))
                else:
                    if len(run_vals) >= 5:
                        row_segments.append({
                            "file": rel, "sheet": sname, "row": r_idx,
                            "start_col": run_start_col, "values": run_vals,
                        })
                    run_vals = []
                    run_start_col = None
            if len(run_vals) >= 5:
                row_segments.append({
                    "file": rel, "sheet": sname, "row": r_idx,
                    "start_col": run_start_col, "values": run_vals,
                })
    wb.close()

row_diff_index = defaultdict(list)
for seg_idx, seg in enumerate(row_segments):
    vals = seg["values"]
    diffs = [round(vals[k + 1] - vals[k], 5) for k in range(len(vals) - 1)]
    for pos in range(len(vals) - WINDOW + 1):
        sub = vals[pos:pos + WINDOW]
        if is_trivial_seq(sub):
            continue
        key = tuple(diffs[pos:pos + WINDOW - 1])
        if len(set(key)) <= 1:
            continue
        row_diff_index[key].append((seg_idx, pos))

row_seen = set()
row_exact = []
row_offset = []
for key, occs in row_diff_index.items():
    if len(occs) < 2 or len(occs) > 200:
        continue
    for a_i in range(len(occs)):
        s1, p1 = occs[a_i]
        v1 = row_segments[s1]["values"]
        for b_i in range(a_i + 1, len(occs)):
            s2, p2 = occs[b_i]
            if s1 == s2 and abs(p1 - p2) < WINDOW:
                continue
            v2 = row_segments[s2]["values"]
            c0 = v2[p2] - v1[p1]
            lp1, lp2 = p1, p2
            while lp1 > 0 and lp2 > 0 and abs((v2[lp2 - 1] - v1[lp1 - 1]) - c0) < 1e-4:
                lp1 -= 1
                lp2 -= 1
            rp1, rp2 = p1 + WINDOW, p2 + WINDOW
            while rp1 < len(v1) and rp2 < len(v2) and abs((v2[rp2] - v1[rp1]) - c0) < 1e-4:
                rp1 += 1
                rp2 += 1
            run_len = rp1 - lp1
            canon = (s1, lp1, s2, lp2, run_len)
            if canon in row_seen:
                continue
            row_seen.add(canon)
            sub1 = v1[lp1:rp1]
            sub2 = v2[lp2:rp2]
            if is_trivial_seq(sub1):
                continue
            offsets = [sub2[k] - sub1[k] for k in range(run_len)]
            mean_off = float(np.mean(offsets))
            max_err = float(np.max(np.abs(np.array(offsets) - mean_off)))
            if max_err > 1e-4:
                continue
            if not has_fractional_precision(sub1, min_frac_count=3) and run_len < 8:
                continue
            seg1 = row_segments[s1]
            seg2 = row_segments[s2]
            rec = {
                "run_len": run_len,
                "offset": round(mean_off, 6),
                "max_residual": round(max_err, 9),
                "type": "ROW_EXACT_DUPLICATION" if abs(mean_off) < 1e-6 else "ROW_CONSTANT_OFFSET_DUPLICATION",
                "a": {
                    "file": seg1["file"], "sheet": seg1["sheet"],
                    "range": f"{col_letter(seg1['start_col'] + lp1)}{seg1['row']}:{col_letter(seg1['start_col'] + rp1 - 1)}{seg1['row']}",
                    "sample_vals": [round(x, 6) for x in sub1[:8]],
                },
                "b": {
                    "file": seg2["file"], "sheet": seg2["sheet"],
                    "range": f"{col_letter(seg2['start_col'] + lp2)}{seg2['row']}:{col_letter(seg2['start_col'] + rp2 - 1)}{seg2['row']}",
                    "sample_vals": [round(x, 6) for x in sub2[:8]],
                },
            }
            if abs(mean_off) < 1e-6:
                row_exact.append(rec)
            else:
                row_offset.append(rec)

exact_matches.sort(key=lambda x: -x["run_len"])
offset_matches.sort(key=lambda x: -x["run_len"])
row_exact.sort(key=lambda x: -x["run_len"])
row_offset.sort(key=lambda x: -x["run_len"])

print("\n================ CASE 1 FORENSIC RESULTS ================")
print(f"Column EXACT duplications (len>=5):           {len(exact_matches)}")
print(f"Column CONSTANT-OFFSET duplications (len>=5): {len(offset_matches)}")
print(f"Row EXACT duplications (len>=5):              {len(row_exact)}")
print(f"Row CONSTANT-OFFSET duplications (len>=5):    {len(row_offset)}")

# Summarize constant offset histogram!
offset_hist = defaultdict(int)
for m in offset_matches + row_offset:
    offset_hist[round(abs(m["offset"]), 4)] += 1
print("\nTop |offset| values detected:")
for off_val, cnt in sorted(offset_hist.items(), key=lambda kv: -kv[1])[:15]:
    print(f"  |offset| = {off_val}: {cnt} blocks")

print("\n--- TOP 15 COLUMN CONSTANT-OFFSET MATCHES ---")
for m in offset_matches[:15]:
    print(f"  len={m['run_len']} offset={m['offset']:+.6f} err={m['max_residual']:.2e} | "
          f"{m['a']['file']}[{m['a']['sheet']}!{m['a']['range']}] vs {m['b']['file']}[{m['b']['sheet']}!{m['b']['range']}]")
    print(f"    A: {m['a']['sample_vals']}")
    print(f"    B: {m['b']['sample_vals']}")

print("\n--- TOP 15 COLUMN EXACT DUPLICATIONS ---")
for m in exact_matches[:15]:
    print(f"  len={m['run_len']} | {m['a']['file']}[{m['a']['sheet']}!{m['a']['range']}] vs {m['b']['file']}[{m['b']['sheet']}!{m['b']['range']}]")
    print(f"    A: {m['a']['sample_vals']}")

print("\n--- TOP 10 ROW CONSTANT-OFFSET MATCHES ---")
for m in row_offset[:10]:
    print(f"  len={m['run_len']} offset={m['offset']:+.6f} err={m['max_residual']:.2e} | "
          f"{m['a']['file']}[{m['a']['sheet']}!{m['a']['range']}] vs {m['b']['file']}[{m['b']['sheet']}!{m['b']['range']}]")

# Per-file breakdown
per_file = defaultdict(lambda: {"col_exact": 0, "col_offset": 0, "row_exact": 0, "row_offset": 0, "offsets_seen": set()})
for m in exact_matches:
    per_file[m["a"]["file"]]["col_exact"] += 1
for m in offset_matches:
    per_file[m["a"]["file"]]["col_offset"] += 1
    per_file[m["a"]["file"]]["offsets_seen"].add(round(abs(m["offset"]), 4))
for m in row_exact:
    per_file[m["a"]["file"]]["row_exact"] += 1
for m in row_offset:
    per_file[m["a"]["file"]]["row_offset"] += 1
    per_file[m["a"]["file"]]["offsets_seen"].add(round(abs(m["offset"]), 4))

print("\n--- PER-FILE SUMMARY ---")
for fn, st in sorted(per_file.items()):
    offs = sorted(list(st["offsets_seen"]))[:10]
    print(f"  {fn}: col_exact={st['col_exact']}, col_offset={st['col_offset']}, row_exact={st['row_exact']}, row_offset={st['row_offset']}, sample_|offsets|={offs}")

report = {
    "doi": "10.1038/s41586-025-08835-0",
    "workbooks_scanned": len(xlsx_files),
    "workbook_inventory": workbook_inventory,
    "summary": {
        "col_exact_count": len(exact_matches),
        "col_offset_count": len(offset_matches),
        "row_exact_count": len(row_exact),
        "row_offset_count": len(row_offset),
        "offset_histogram_top20": sorted(offset_hist.items(), key=lambda kv: -kv[1])[:20],
    },
    "col_exact_matches": exact_matches[:200],
    "col_offset_matches": offset_matches[:200],
    "row_exact_matches": row_exact[:100],
    "row_offset_matches": row_offset[:100],
}
out_json = BASE_DIR / "case1_self_contained_repro.json"
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2, ensure_ascii=False)
print(f"\nSaved full Case 1 report to {out_json}")

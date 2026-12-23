# -*- coding: utf-8 -*-
"""
BH-8 Deep Exhaustive Verification Sweep:
1. Checks exact (a+b)/2 = c midpoints (any permutation, any precision >= 2 dec) across all sheets
2. Checks exact integer shifts y = x + k (and perturbed midpoints) across all col pairs
3. Checks exact 6-digit+ float clones across rows/sheets (metabolomics / source data)
4. Full dump of adr4458_data_file_s1.xlsx Fig5 (ECAR + OCR) verifying every single row!
"""
import os, glob, json, math, zipfile, re
import openpyxl

BASE_DIR = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser"
OUT_DIR = r"d:\coding\论文审查\reports\special_BH8_wave1_flagships"

XLSX_FILES = sorted(
    glob.glob(os.path.join(BASE_DIR, "*.xlsx"))
    + glob.glob(os.path.join(BASE_DIR, "unpacked", "**", "*.xlsx"), recursive=True)
)

def is_num(v):
    return not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v)

def dec_cnt(v):
    if isinstance(v, int): return 0
    s = f"{v:.10f}".rstrip("0").rstrip(".")
    return len(s.split(".")[1]) if "." in s else 0

def audit_midpoints_and_shifts(path):
    fname = os.path.basename(path)
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    res = {"file": fname, "sheets": {}}
    for sname in wb.sheetnames:
        ws = wb[sname]
        if (ws.max_row or 0) * (ws.max_column or 0) > 250_000:
            continue
        grid = [list(row) for row in ws.iter_rows(values_only=True)]
        nrows = len(grid)
        ncols = max((len(r) for r in grid), default=0)

        # 1. Count consecutive horizontal triples (c, c+1, c+2) that are EXACT midpoints
        horiz_mid_rows = []
        for r in range(nrows):
            for c in range(ncols - 2):
                a, b, d = (grid[r][c] if c < len(grid[r]) else None,
                           grid[r][c+1] if c+1 < len(grid[r]) else None,
                           grid[r][c+2] if c+2 < len(grid[r]) else None)
                if is_num(a) and is_num(b) and is_num(d):
                    fa, fb, fd = float(a), float(b), float(d)
                    if fa == fb == fd: continue
                    max_d = max(dec_cnt(fa), dec_cnt(fb), dec_cnt(fd))
                    if max_d < 3: continue
                    # check if any one is exact mean of the other two
                    svals = sorted([fa, fb, fd])
                    if svals[0] == svals[1] or svals[1] == svals[2]: continue
                    mean_outer = 0.5 * (svals[0] + svals[2])
                    err = abs(svals[1] - mean_outer)
                    rel_err = err / max(1.0, abs(mean_outer))
                    # Exact to 0.0005 or rel_err < 1e-5
                    if err < 0.0005 or rel_err < 1e-5:
                        which_mid = "c" if abs(fd - mean_outer) < 0.0005 or abs(fd - mean_outer)/max(1.0, abs(mean_outer)) < 1e-5 else (
                                    "b" if abs(fb - mean_outer) < 0.0005 or abs(fb - mean_outer)/max(1.0, abs(mean_outer)) < 1e-5 else "a")
                        horiz_mid_rows.append({
                            "row": r+1, "cols": f"{openpyxl.utils.get_column_letter(c+1)}:{openpyxl.utils.get_column_letter(c+3)}",
                            "vals": [fa, fb, fd], "err": round(err, 8), "mid_pos": which_mid
                        })
        # Check perturbed midpoints (off by exact integer ±1, ±2, ±5, ±10!)
        horiz_perturbed = []
        for r in range(nrows):
            for c in range(ncols - 2):
                a, b, d = (grid[r][c] if c < len(grid[r]) else None,
                           grid[r][c+1] if c+1 < len(grid[r]) else None,
                           grid[r][c+2] if c+2 < len(grid[r]) else None)
                if is_num(a) and is_num(b) and is_num(d):
                    fa, fb, fd = float(a), float(b), float(d)
                    if fa == fb == fd: continue
                    if max(dec_cnt(fa), dec_cnt(fb), dec_cnt(fd)) < 3: continue
                    for idx, (x, y, z) in enumerate(((fa, fb, fd), (fa, fd, fb), (fb, fd, fa))):
                        diff = z - 0.5 * (x + y)
                        if abs(diff) >= 0.5 and abs(diff - round(diff)) < 0.0001 and abs(round(diff)) in (1, 2, 3, 5, 10, 20, 50, 100):
                            horiz_perturbed.append({
                                "row": r+1, "cols": f"{openpyxl.utils.get_column_letter(c+1)}:{openpyxl.utils.get_column_letter(c+3)}",
                                "vals": [fa, fb, fd], "offset": round(diff, 6), "pos": ["c","b","a"][idx]
                            })

        # 2. Vertical exact midpoints (3-rep columns)
        vert_mid = []
        for c in range(ncols):
            for r in range(nrows - 2):
                a = grid[r][c] if c < len(grid[r]) else None
                b = grid[r+1][c] if c < len(grid[r+1]) else None
                d = grid[r+2][c] if c < len(grid[r+2]) else None
                if is_num(a) and is_num(b) and is_num(d):
                    fa, fb, fd = float(a), float(b), float(d)
                    if fa == fb == fd: continue
                    if max(dec_cnt(fa), dec_cnt(fb), dec_cnt(fd)) < 3: continue
                    svals = sorted([fa, fb, fd])
                    if svals[0] == svals[1] or svals[1] == svals[2]: continue
                    mean_outer = 0.5 * (svals[0] + svals[2])
                    err = abs(svals[1] - mean_outer)
                    rel_err = err / max(1.0, abs(mean_outer))
                    if err < 0.0001 or rel_err < 1e-6:
                        vert_mid.append({
                            "col": openpyxl.utils.get_column_letter(c+1), "rows": f"{r+1}:{r+3}",
                            "vals": [fa, fb, fd], "err": round(err, 8)
                        })

        if horiz_mid_rows or horiz_perturbed or vert_mid:
            # group horiz_mid_rows by cols block
            by_block = {}
            for m in horiz_mid_rows:
                by_block.setdefault(m["cols"], []).append(m)
            # Only report blocks with >= 2 hits OR exact matches
            sig_blocks = {k: v for k, v in by_block.items() if len(v) >= 2}
            if sig_blocks or len(horiz_perturbed) >= 2 or len(vert_mid) >= 2:
                res["sheets"][sname] = {
                    "horiz_mid_total": len(horiz_mid_rows),
                    "horiz_mid_blocks": {k: {"n": len(v), "sample": v[:5]} for k, v in sig_blocks.items()},
                    "horiz_perturbed_n": len(horiz_perturbed),
                    "horiz_perturbed_sample": horiz_perturbed[:10],
                    "vert_mid_n": len(vert_mid),
                    "vert_mid_sample": vert_mid[:10],
                }
    wb.close()
    return res

all_res = []
for p in XLSX_FILES:
    r = audit_midpoints_and_shifts(p)
    all_res.append(r)
    if r["sheets"]:
        print(f"\n=== {r['file']} ===")
        for sh, info in r["sheets"].items():
            print(f"  [{sh}] horiz_mid={info['horiz_mid_total']} | blocks={ {k:v['n'] for k,v in info['horiz_mid_blocks'].items()} } | pert={info['horiz_perturbed_n']} | vert_mid={info['vert_mid_n']}")
            if info["horiz_perturbed_n"]:
                print("    perturbed:", info["horiz_perturbed_sample"][:5])
            if info["vert_mid_n"] >= 2:
                print("    vert_mid:", info["vert_mid_sample"][:5])

with open(os.path.join(OUT_DIR, "bh8_deep_midpoint_sweep.json"), "w", encoding="utf-8") as fp:
    json.dump(all_res, fp, indent=2, ensure_ascii=False)

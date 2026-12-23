# -*- coding: utf-8 -*-
"""
BH-8 Complete 12-Detector OOXML Forensic Battery for Wave-1 Bo Huang Non-OA Excel Workbooks.
Runs lightweight, OMP_NUM_THREADS=1, 0% FP strict forensic screening.
"""
import os
import re
import glob
import json
import math
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict, Counter
from decimal import Decimal, InvalidOperation

import openpyxl

BASE_DIR = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser"
OUT_DIR = r"d:\coding\论文审查\reports\special_BH8_wave1_flagships"
os.makedirs(OUT_DIR, exist_ok=True)

# Find all xlsx/xls files recursively
XLSX_FILES = sorted(
    glob.glob(os.path.join(BASE_DIR, "*.xlsx"))
    + glob.glob(os.path.join(BASE_DIR, "unpacked", "**", "*.xlsx"), recursive=True)
    + glob.glob(os.path.join(BASE_DIR, "*.xls"))
    + glob.glob(os.path.join(BASE_DIR, "unpacked", "**", "*.xls"), recursive=True)
)

PAPER_MAP = {
    "scitranslmed.abq6024_data_file_s1.xlsx": ("2023 Sci Transl Med", "10.1126/scitranslmed.abq6024"),
    "scitranslmed.abq6024_tables_s1_to_s6.xlsx": ("2023 Sci Transl Med", "10.1126/scitranslmed.abq6024"),
    "adr4458_data_file_s1.xlsx": ("2025 Sci Transl Med", "10.1126/scitranslmed.adr4458"),
    "adr4458_data_file_s2.xlsx": ("2025 Sci Transl Med", "10.1126/scitranslmed.adr4458"),
    "mmc2.xlsx": ("2022 Molecular Cell", "10.1016/j.molcel.2022.06.002"),
    "mmc3.xlsx": ("2022 Molecular Cell", "10.1016/j.molcel.2022.06.002"),
    "mmc2_1.xlsx": ("2018 Cancer Cell", "10.1016/j.ccell.2018.02.005"),
}

NS_MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_CORE = "{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}"
NS_DC = "{http://purl.org/dc/elements/1.1/}"
NS_CP = "{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}"
NS_DCT = "{http://purl.org/dc/terms/}"
NS_EP = "{http://schemas.openxmlformats.org/officeDocument/2006/extended-properties}"

KB_PATTERNS = ("54321", "65432", "65421", "76543", "87654", "98765", "43210", "12345", "23456", "34567", "45678", "56789")
ROUND_SHIFTS = {1, 2, 3, 5, 10, 20, 30, 50, 90, 100, 150, 200, 300, 400, 500, 600, 1000}


def extract_provenance_and_xml_stats(path):
    info = {
        "core": {},
        "app": {},
        "formula_count": 0,
        "formula_samples": [],
        "ieee_artifacts": [],
        "sheet_xml_count": 0,
        "comments_count": 0,
        "revisions_present": False,
        "calcChain_present": False,
        "hidden_sheets": [],
    }
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            info["calcChain_present"] = any("calcChain" in n for n in names)
            info["revisions_present"] = any("revision" in n.lower() for n in names)
            info["comments_count"] = sum(1 for n in names if "comment" in n.lower() and n.endswith(".xml"))

            if "docProps/core.xml" in names:
                root = ET.fromstring(zf.read("docProps/core.xml"))
                for elem in root:
                    tag = elem.tag.split("}")[-1]
                    if elem.text and elem.text.strip():
                        info["core"][tag] = elem.text.strip()

            if "docProps/app.xml" in names:
                root = ET.fromstring(zf.read("docProps/app.xml"))
                for elem in root:
                    tag = elem.tag.split("}")[-1]
                    if elem.text and elem.text.strip():
                        info["app"][tag] = elem.text.strip()

            if "xl/workbook.xml" in names:
                root = ET.fromstring(zf.read("xl/workbook.xml"))
                for sh in root.iter(f"{NS_MAIN}sheet"):
                    if sh.attrib.get("state") in ("hidden", "veryHidden"):
                        info["hidden_sheets"].append(sh.attrib.get("name", ""))

            sheet_xmls = sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
            info["sheet_xml_count"] = len(sheet_xmls)
            for sxml in sheet_xmls:
                data = zf.read(sxml)
                # Skip huge sheets for regex scanning? No, parse iteratively with iterparse to stay fast
                f_in_sheet = 0
                raw_text = data.decode("utf-8", errors="ignore")
                # Fast formula count
                f_matches = re.findall(r"<f[^>]*>(.*?)</f>", raw_text)
                if f_matches:
                    f_in_sheet += len(f_matches)
                    info["formula_count"] += len(f_matches)
                    if len(info["formula_samples"]) < 40:
                        for fm in f_matches[:15]:
                            info["formula_samples"].append((sxml, fm[:120]))
                # Also self-closing shared formula <f t="shared" si="0"/>
                f_sc = re.findall(r"<f\b[^/>]*/>", raw_text)
                info["formula_count"] += len(f_sc)

                # IEEE-754 artifact check in numeric <v> tags (e.g., 99999999 or 00000000 in long decimals)
                if len(data) < 5_000_000:
                    for m in re.finditer(r"<c r=\"([A-Z]+\d+)\"(?:\s+[^>]*)?>(?:(?!</c>).)*?<v>([-+]?\d+\.\d*(?:999999|000000)\d+)</v>", raw_text):
                        coord, val = m.group(1), m.group(2)
                        if len(info["ieee_artifacts"]) < 80:
                            info["ieee_artifacts"].append((sxml, coord, val))
    except Exception as e:
        info["error"] = str(e)
    return info


def is_float_num(v):
    if isinstance(v, bool) or v is None:
        return False
    return isinstance(v, (int, float)) and math.isfinite(v)


def has_frac(v):
    return isinstance(v, float) and abs(v - round(v)) > 1e-11


def decimals_count(v):
    if isinstance(v, int):
        return 0
    s = f"{v:.10f}".rstrip("0").rstrip(".")
    if "." in s:
        return len(s.split(".")[1])
    return 0


def frac_part(v):
    return round(abs(v) - math.floor(abs(v)), 8)


def scan_numeric_blocks(ws, sheet_name, is_huge=False):
    """Scan a single worksheet for Bo Huang Signatures A, B, C, D, clones, kb_walk."""
    findings = []
    max_r = ws.max_row or 0
    max_c = ws.max_column or 0
    if is_huge or (max_r * max_c > 250_000):
        # Huge omics table — skip pairwise micro-pattern scan to avoid FP & slowness, record size only
        return findings, {"rows": max_r, "cols": max_c, "skipped_huge_omics": True}

    grid = []
    for row in ws.iter_rows(values_only=True):
        grid.append(list(row))

    nrows = len(grid)
    ncols = max((len(r) for r in grid), default=0)

    def get_cell(r, c):
        if 0 <= r < nrows and 0 <= c < len(grid[r]):
            return grid[r][c]
        return None

    # Helper: try extract header string above/left
    def col_header(r_start, c):
        for rr in range(max(0, r_start - 1), max(-1, r_start - 4), -1):
            val = get_cell(rr, c)
            if isinstance(val, str) and val.strip():
                return val.strip()[:60]
        return ""

    # 1. Exact/near keyboard walk decimal checks (e.g. .54321, .65432, ascending 2-dp)
    kb_hits = []
    for r in range(nrows):
        for c in range(len(grid[r])):
            v = grid[r][c]
            if is_float_num(v) and has_frac(v):
                s = f"{v:.10f}".rstrip("0")
                if "." in s:
                    dec = s.split(".")[1]
                    for pat in KB_PATTERNS:
                        if pat in dec and len(dec) >= 5:
                            kb_hits.append((openpyxl.utils.get_column_letter(c + 1) + str(r + 1), v, pat))
                            break
    if kb_hits:
        findings.append({
            "type": "SIG_D_KB_WALK_DECIMAL",
            "sheet": sheet_name,
            "count": len(kb_hits),
            "examples": kb_hits[:12],
        })

    # 2. Extract contiguous numeric runs along columns (len >= 3) and rows (len >= 3)
    col_runs = []
    for c in range(ncols):
        run = []
        for r in range(nrows):
            v = get_cell(r, c)
            if is_float_num(v):
                run.append((r, c, float(v)))
            else:
                if len(run) >= 3:
                    col_runs.append(run)
                run = []
        if len(run) >= 3:
            col_runs.append(run)

    row_runs = []
    for r in range(nrows):
        run = []
        for c in range(ncols):
            v = get_cell(r, c)
            if is_float_num(v):
                run.append((r, c, float(v)))
            else:
                if len(run) >= 3:
                    row_runs.append(run)
                run = []
        if len(run) >= 3:
            row_runs.append(run)

    def coord_str(r, c):
        return f"{openpyxl.utils.get_column_letter(c + 1)}{r + 1}"

    # SIG A: any_position_midpoint [M-d, M, M+d] (in non-integer triples with decimal precision)
    # Check both contiguous runs of length 3-6 (typical replicate groups) AND sliding 3-windows
    midpoints_exact = []
    midpoints_2dp = []
    for orientation, runs in (("col", col_runs), ("row", row_runs)):
        for run in runs:
            vals = [x[2] for x in run]
            # Exact midpoint on sorted triple if run has 3 <= len <= 12
            if 3 <= len(vals) <= 12:
                # Only meaningful if at least 2 have fractional parts (not pure integer timepoints like 0, 2, 4)
                if sum(1 for v in vals if has_frac(v)) >= 2:
                    # Check exact adjacent triples and 3-element runs
                    for i in range(len(vals) - 2):
                        sub = sorted(vals[i:i+3])
                        if sub[0] == sub[1] or sub[1] == sub[2]:
                            continue
                        d1 = sub[1] - sub[0]
                        d2 = sub[2] - sub[1]
                        if d1 <= 0:
                            continue
                        diff = abs(d1 - d2)
                        # Avoid trivial 1-decimal numbers (like 0.1, 0.2, 0.3)
                        max_dec = max(decimals_count(x) for x in sub)
                        if max_dec >= 2:
                            if diff < 1e-8 and d1 > 1e-5:
                                midpoints_exact.append({
                                    "orient": orientation,
                                    "range": f"{coord_str(run[i][0], run[i][1])}:{coord_str(run[i+2][0], run[i+2][1])}",
                                    "vals": vals[i:i+3],
                                    "sorted": sub,
                                    "delta": round(d1, 8),
                                    "max_dec": max_dec,
                                    "hdr": col_header(run[i][0], run[i][1]),
                                })
                            elif max_dec >= 3 and diff < 0.0005 and d1 > 0.01:
                                midpoints_2dp.append({
                                    "orient": orientation,
                                    "range": f"{coord_str(run[i][0], run[i][1])}:{coord_str(run[i+2][0], run[i+2][1])}",
                                    "vals": vals[i:i+3],
                                    "delta1": round(d1, 6),
                                    "delta2": round(d2, 6),
                                    "hdr": col_header(run[i][0], run[i][1]),
                                })
    # Only flag if high-precision (max_dec >= 3) or >= 2 midpoints in a sheet
    hp_mid = [m for m in midpoints_exact if m["max_dec"] >= 3]
    if hp_mid or len(midpoints_exact) >= 3:
        findings.append({
            "type": "SIG_A_MIDPOINT_EXACT",
            "sheet": sheet_name,
            "count_all": len(midpoints_exact),
            "count_hp_3dec": len(hp_mid),
            "examples": (hp_mid if hp_mid else midpoints_exact)[:20],
        })
    if len(midpoints_2dp) >= 2:
        findings.append({
            "type": "SIG_A_MIDPOINT_NEAR",
            "sheet": sheet_name,
            "count": len(midpoints_2dp),
            "examples": midpoints_2dp[:15],
        })

    # SIG D: Autofill Arithmetic Progression (len >= 4, decimal/non-trivial step)
    ap_hits = []
    for orientation, runs in (("col", col_runs), ("row", row_runs)):
        for run in runs:
            vals = [x[2] for x in run]
            # Check sub-runs of len >= 4
            i = 0
            while i <= len(vals) - 4:
                step = vals[i+1] - vals[i]
                if abs(step) < 1e-9:
                    i += 1
                    continue
                j = i + 2
                while j < len(vals) and abs((vals[j] - vals[j-1]) - step) < 1e-7:
                    j += 1
                run_len = j - i
                if run_len >= 4:
                    seg = vals[i:j]
                    # Filter out trivial integer index sequences like 0,1,2,3 or 0,2,4,6 or 10,20,30,40
                    all_int = all(abs(x - round(x)) < 1e-9 for x in seg)
                    if not (all_int and abs(step) in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 24, 25, 30, 50, 60, 100)):
                        # Also filter trivial 0.1, 0.2, 0.3...
                        if not (abs(step) in (0.1, 0.2, 0.25, 0.5, 1.5, 2.5) and run_len <= 5):
                            ap_hits.append({
                                "orient": orientation,
                                "range": f"{coord_str(run[i][0], run[i][1])}:{coord_str(run[j-1][0], run[j-1][1])}",
                                "len": run_len,
                                "step": round(step, 8),
                                "vals": seg[:8],
                                "hdr": col_header(run[i][0], run[i][1]),
                            })
                    i = j
                else:
                    i += 1
    if ap_hits:
        findings.append({
            "type": "SIG_D_AUTOFILL_AP",
            "sheet": sheet_name,
            "count": len(ap_hits),
            "examples": ap_hits[:20],
        })

    # SIG D: (+1 mod 10) fractional drag-fill or ascending/descending decimal sequence
    mod10_hits = []
    for orientation, runs in (("col", col_runs), ("row", row_runs)):
        for run in runs:
            if len(run) < 4:
                continue
            # Check trailing digit at 2dp or 3dp cycling +1 mod 10
            for prec in (2, 3, 4):
                digits = []
                valid = True
                for _, _, v in run:
                    if decimals_count(v) == prec:
                        digits.append(int(round(abs(v) * (10 ** prec))) % 10)
                    else:
                        digits.append(None)
                i = 0
                while i <= len(digits) - 5:
                    if digits[i] is None:
                        i += 1
                        continue
                    j = i + 1
                    while j < len(digits) and digits[j] is not None and (digits[j] - digits[j-1]) % 10 == 1:
                        j += 1
                    if j - i >= 5:
                        mod10_hits.append({
                            "orient": orientation,
                            "prec": prec,
                            "range": f"{coord_str(run[i][0], run[i][1])}:{coord_str(run[j-1][0], run[j-1][1])}",
                            "len": j - i,
                            "vals": [x[2] for x in run[i:j]],
                            "digits": digits[i:j],
                        })
                        i = j
                    else:
                        i += 1
    if mod10_hits:
        findings.append({
            "type": "SIG_D_MOD10_DRAGFILL",
            "sheet": sheet_name,
            "count": len(mod10_hits),
            "examples": mod10_hits[:15],
        })

    # SIG B: Exact decimal tail locks & exact integer/round shifts across column pairs / row pairs
    # Build column-segment vectors (only non-integer segments len >= 3)
    # Check pairs of equal-length columns or rows with exact same fractional parts
    tail_locks = []
    round_shifts = []
    exact_clones = []
    affine_hits = []

    def compare_pair(label_a, vals_a, label_b, vals_b, mode):
        n = min(len(vals_a), len(vals_b))
        if n < 3:
            return
        # Only analyze decimal-bearing data
        frac_a = sum(1 for v in vals_a if has_frac(v))
        frac_b = sum(1 for v in vals_b if has_frac(v))
        if frac_a < 2 or frac_b < 2:
            return
        # Exact clone check (len >= 4, at least 3 distinct values)
        if n >= 4 and len(set(vals_a)) >= 3:
            if all(abs(a - b) < 1e-9 for a, b in zip(vals_a, vals_b)):
                exact_clones.append({
                    "mode": mode, "a": label_a, "b": label_b, "len": n, "vals": vals_a[:8]
                })
                return
        # Exact difference array
        diffs = [round(b - a, 8) for a, b in zip(vals_a, vals_b)]
        # Constant shift check (e.g. y = x + c, c != 0)
        if n >= 3 and len(set(vals_a)) >= 2:
            if max(diffs) - min(diffs) < 1e-7 and abs(diffs[0]) > 1e-7:
                affine_hits.append({
                    "mode": mode, "kind": "const_shift", "a": label_a, "b": label_b,
                    "len": n, "shift": diffs[0], "va": vals_a[:6], "vb": vals_b[:6]
                })
                return
        # Exact decimal tail lock (differences are all exact integers, not all same)
        int_diffs = [abs(d - round(d)) < 1e-7 for d in diffs]
        if n >= 3 and all(int_diffs) and len(set(round(d) for d in diffs)) >= 2:
            # Ensure values actually have >= 2 decimals so integer diffs aren't trivial
            if max(decimals_count(v) for v in vals_a + vals_b) >= 2:
                # Check if shifts are in ROUND_SHIFTS
                rshifts = [int(round(d)) for d in diffs]
                round_hit = sum(1 for s in rshifts if abs(s) in ROUND_SHIFTS)
                if round_hit >= 2 or n >= 4:
                    tail_locks.append({
                        "mode": mode, "a": label_a, "b": label_b, "len": n,
                        "diffs": rshifts[:10], "va": vals_a[:6], "vb": vals_b[:6]
                    })
                    return
        # Individual pair round-shift matches (e.g. ±1, ±3, ±10, ±90, ±100, ±300, ±600)
        rs_count = sum(
            1 for d in diffs
            if abs(d - round(d)) < 1e-7 and abs(int(round(d))) in ROUND_SHIFTS
        )
        if rs_count >= 3 and max(decimals_count(v) for v in vals_a + vals_b) >= 2:
            round_shifts.append({
                "mode": mode, "a": label_a, "b": label_b, "len": n,
                "rs_count": rs_count, "diffs": diffs[:8], "va": vals_a[:6], "vb": vals_b[:6]
            })
        # Constant ratio check y = k*x (len >= 3, k != 1, CV < 1e-4)
        if n >= 3 and all(abs(a) > 1e-9 for a in vals_a) and len(set(vals_a)) >= 3:
            ratios = [b / a for a, b in zip(vals_a, vals_b)]
            mean_r = sum(ratios) / len(ratios)
            if abs(mean_r) > 1e-6 and abs(mean_r - 1.0) > 1e-5:
                sd = math.sqrt(sum((x - mean_r) ** 2 for x in ratios) / len(ratios))
                cv = sd / abs(mean_r)
                if cv < 1e-4:
                    affine_hits.append({
                        "mode": mode, "kind": "const_ratio", "a": label_a, "b": label_b,
                        "len": n, "ratio": round(mean_r, 8), "cv": cv,
                        "va": vals_a[:6], "vb": vals_b[:6]
                    })

    # Compare col runs sharing row indices (limit to avoid O(N^2) blowup on wide tables)
    if len(col_runs) <= 120:
        for i in range(len(col_runs)):
            ra = {r: v for r, c, v in col_runs[i]}
            for j in range(i + 1, len(col_runs)):
                rb = {r: v for r, c, v in col_runs[j]}
                common = sorted(set(ra.keys()) & set(rb.keys()))
                if len(common) >= 3:
                    la = f"{coord_str(common[0], col_runs[i][0][1])}:{coord_str(common[-1], col_runs[i][0][1])}"
                    lb = f"{coord_str(common[0], col_runs[j][0][1])}:{coord_str(common[-1], col_runs[j][0][1])}"
                    compare_pair(la, [ra[k] for k in common], lb, [rb[k] for k in common], "col_pair")

    if len(row_runs) <= 150:
        for i in range(len(row_runs)):
            ca = {c: v for r, c, v in row_runs[i]}
            for j in range(i + 1, len(row_runs)):
                cb = {c: v for r, c, v in row_runs[j]}
                common = sorted(set(ca.keys()) & set(cb.keys()))
                if len(common) >= 3:
                    la = f"{coord_str(row_runs[i][0][0], common[0])}:{coord_str(row_runs[i][0][0], common[-1])}"
                    lb = f"{coord_str(row_runs[j][0][0], common[0])}:{coord_str(row_runs[j][0][0], common[-1])}"
                    compare_pair(la, [ca[k] for k in common], lb, [cb[k] for k in common], "row_pair")

    if exact_clones:
        findings.append({"type": "EXACT_VECTOR_CLONE", "sheet": sheet_name, "count": len(exact_clones), "examples": exact_clones[:20]})
    if affine_hits:
        findings.append({"type": "SIG_C_CONST_RATIO_OR_SHIFT", "sheet": sheet_name, "count": len(affine_hits), "examples": affine_hits[:20]})
    if tail_locks:
        findings.append({"type": "SIG_B_DECIMAL_TAIL_LOCK", "sheet": sheet_name, "count": len(tail_locks), "examples": tail_locks[:20]})
    if round_shifts:
        findings.append({"type": "SIG_B_ROUND_SHIFT", "sheet": sheet_name, "count": len(round_shifts), "examples": round_shifts[:20]})

    # Last-digit distribution check for >= 30 float values with >= 2 decimals
    last_digits = []
    for r in range(nrows):
        for c in range(len(grid[r])):
            v = grid[r][c]
            if is_float_num(v) and decimals_count(v) >= 2:
                s = f"{abs(v):.6f}".rstrip("0")
                if "." in s and len(s.split(".")[1]) >= 2:
                    last_digits.append(int(s[-1]))
    ld_summary = None
    if len(last_digits) >= 30:
        cnt = Counter(last_digits)
        exp = len(last_digits) / 10.0
        chi2 = sum((cnt.get(d, 0) - exp) ** 2 / exp for d in range(10))
        ld_summary = {"n": len(last_digits), "chi2": round(chi2, 2), "counts": dict(sorted(cnt.items()))}
        if chi2 > 30.0:
            findings.append({"type": "LAST_DIGIT_BIAS", "sheet": sheet_name, "n": len(last_digits), "chi2": round(chi2, 2), "counts": dict(sorted(cnt.items()))})

    return findings, {
        "rows": nrows, "cols": ncols,
        "num_col_runs": len(col_runs), "num_row_runs": len(row_runs),
        "last_digit": ld_summary,
        "skipped_huge_omics": False,
    }


def main():
    print(f"Found {len(XLSX_FILES)} Excel files to audit:")
    for p in XLSX_FILES:
        print("  ", p)

    all_results = []
    for path in XLSX_FILES:
        fname = os.path.basename(path)
        paper, doi = PAPER_MAP.get(fname, ("Unknown", ""))
        print(f"\n==================== {fname} ({paper}) ====================")
        prov = extract_provenance_and_xml_stats(path)
        print("  core.xml:", prov["core"])
        print("  app.xml:", {k: prov["app"][k] for k in prov["app"] if k in ("Application", "AppVersion", "Company")})
        print(f"  formulas={prov['formula_count']} | calcChain={prov['calcChain_present']} | hidden={prov['hidden_sheets']} | ieee_artifacts={len(prov['ieee_artifacts'])}")
        if prov["formula_samples"]:
            print("  formula samples:", prov["formula_samples"][:5])
        if prov["ieee_artifacts"]:
            print("  IEEE-754 artifacts:", prov["ieee_artifacts"][:8])

        wb_res = {
            "file": fname,
            "path": path,
            "size_bytes": os.path.getsize(path),
            "paper": paper,
            "doi": doi,
            "provenance": prov,
            "sheets": [],
            "findings": [],
        }

        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        for sname in wb.sheetnames:
            ws = wb[sname]
            s_findings, s_stats = scan_numeric_blocks(ws, sname, is_huge=(os.path.getsize(path) > 3_000_000 and (ws.max_row or 0) > 1000))
            wb_res["sheets"].append({"name": sname, **s_stats, "n_findings": len(s_findings)})
            wb_res["findings"].extend(s_findings)
            status = "SKIP(huge)" if s_stats.get("skipped_huge_omics") else f"hits={len(s_findings)}"
            print(f"  Sheet '{sname}' ({s_stats['rows']}x{s_stats['cols']}): {status}")
            for f in s_findings:
                print(f"    -> [{f['type']}] count={f.get('count', f.get('n'))}")
        wb.close()
        all_results.append(wb_res)

    out_json = os.path.join(OUT_DIR, "bh8_excel_audit_raw.json")
    with open(out_json, "w", encoding="utf-8") as fp:
        json.dump(all_results, fp, indent=2, ensure_ascii=False, default=str)
    print(f"\nSaved raw audit JSON to {out_json}")


if __name__ == "__main__":
    main()

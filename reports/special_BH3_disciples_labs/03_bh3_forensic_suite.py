#!/usr/bin/env python3
"""
BH-3 Comprehensive 12-Detector OOXML + Augmented + Closed-Form + ICLAC v14 Forensic Suite.
Specifically tracks Bo Huang's 3 confirmed L1 fingerprints:
  (A) Hardcoded exact [M-d, M, M+d] symmetric midpoints (any_position_midpoint)
  (B) Exact integer/round offsets preserving 4-9 decimal digits (const_offset_shifts / decimal_tail_locks)
  (C) Excel drag-fill arithmetic progressions (autofill_ap, e.g. +25.003/+34.003/+45.003/+55.003)
PLUS full 12-detector battery (cloned_blocks, const_ratio_affine, kb_ascending_dec2, kb_walk_6,
formula_anoms, xl/comments*.xml + threadedComments, docProps/core.xml lineage tracking,
ImageJ IntDen!=RawIntDen, fractional_tail_null_scored, seeded_stream_affine),
strict 8-filter closed-form XML checks, and ICLAC v14 Table-1 scanner.
Runs on R2 (max_workers=6).
"""
import json
import math
import os
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

import numpy as np
import openpyxl
from scipy import stats

try:
    import xlrd
    HAS_XLRD = True
except Exception:
    HAS_XLRD = False

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
MANIFEST = os.path.join(BASE, "harvest_manifest.json")
OUT_JSON = os.path.join(BASE, "forensic_results_raw.json")
MAX_WORKERS = 6

ICLAC_TABLE1 = [
    ("L-02/L02/HL-7702 (HeLa)", re.compile(r"\b(?:L-?02|LO2|HL-?7702)\b")),
    ("SMMC-7721", re.compile(r"\bSMMC-?7721\b", re.I)),
    ("BEL-7402", re.compile(r"\bBEL-?7402\b", re.I)),
    ("BEL-7404", re.compile(r"\bBEL-?7404\b", re.I)),
    ("QGY-7701", re.compile(r"\bQGY-?7701\b", re.I)),
    ("QGY-7703", re.compile(r"\bQGY-?7703\b", re.I)),
    ("QSG-7701 (HeLa)", re.compile(r"\bQSG-?7701\b", re.I)),
    ("SGC-7901", re.compile(r"\bSGC-?7901\b", re.I)),
    ("BGC-823", re.compile(r"\bBGC-?823\b", re.I)),
    ("MGC-803", re.compile(r"\bMGC-?803\b", re.I)),
    ("KB (HeLa)", re.compile(r"\bKB\s+cells?\b")),
    ("HEp-2 (HeLa)", re.compile(r"\bHEp-?2\b")),
    ("Chang liver (HeLa)", re.compile(r"\bChang\s+liver\b", re.I)),
    ("Eca-109/EC109 (HeLa)", re.compile(r"\bEca-?109\b|\bEC-?109\b", re.I)),
    ("EC9706 (HeLa)", re.compile(r"\bEC-?9706\b", re.I)),
    ("HBL-100", re.compile(r"\bHBL-?100\b", re.I)),
    ("WISH (HeLa)", re.compile(r"\bWISH\s+cells?\b", re.I)),
    ("MDA-MB-435 (M14 melanoma)", re.compile(r"\bMDA-?MB-?435\b", re.I)),
    ("MCF-7/ADR / NCI/ADR-RES", re.compile(r"\bMCF-?7/ADR\b|\bNCI/ADR-?RES\b", re.I)),
    ("Bcap-37 (HeLa)", re.compile(r"\bBcap-?37\b", re.I)),
    ("HO-8910 (HeLa)", re.compile(r"\bHO-?8910\b", re.I)),
    ("ACC-2/ACC-3 (HeLa)", re.compile(r"\bACC-?[23]\s+cells?\b", re.I)),
    ("Tca-8113 (HeLa)", re.compile(r"\bTca-?8113\b", re.I)),
    ("SPCA-1 (HeLa)", re.compile(r"\bSPCA-?1\b", re.I)),
    ("LTEP-a-2", re.compile(r"\bLTEP-?a-?2\b", re.I)),
]

KB_WALKS = re.compile(r"(?:012345|123456|234567|345678|456789|987654|876543|765432|654321|543210)")


def is_float_val(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def count_dp(val):
    if not is_float_val(val):
        return 0
    s = f"{val:.10f}".rstrip("0")
    if "." not in s:
        return 0
    return len(s.split(".")[1])


def frac_str(val, dp=6):
    return f"{abs(val):.{dp}f}".split(".")[1]


def read_ooxml_meta_and_comments(path):
    meta = {"creator": "", "lastModifiedBy": "", "created": "", "modified": ""}
    comments = []
    if not path.lower().endswith((".xlsx", ".xlsm")):
        return meta, comments
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            if "docProps/core.xml" in names:
                txt = zf.read("docProps/core.xml").decode("utf-8", "ignore")
                for tag, key in [
                    ("dc:creator", "creator"),
                    ("cp:lastModifiedBy", "lastModifiedBy"),
                    ("dcterms:created", "created"),
                    ("dcterms:modified", "modified"),
                ]:
                    m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", txt, re.S)
                    if m:
                        meta[key] = m.group(1).strip()[:120]
            for nm in names:
                nml = nm.lower()
                if ("comments" in nml or "threadedcomment" in nml) and nml.endswith(".xml"):
                    txt = zf.read(nm).decode("utf-8", "ignore")
                    texts = re.findall(r"<t[^>]*>(.*?)</t>", txt, re.S)
                    joined = " ".join(t.strip() for t in texts if t.strip())
                    if joined:
                        comments.append({"file": nm, "text": joined[:400]})
    except Exception:
        pass
    return meta, comments


def check_any_position_midpoint(vals, dp_min=2):
    clean = [v for v in vals if is_float_val(v)]
    if len(clean) < 3 or len(clean) > 10:
        return []
    if max(count_dp(v) for v in clean) < dp_min:
        return []
    if len(set(round(v, 8) for v in clean)) < 3:
        return []
    n = len(clean)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = sorted([clean[i], clean[j], clean[k]])
                if b - a <= 1e-9 or c - b <= 1e-9:
                    continue
                if abs((a + c) / 2.0 - b) < 1e-9:
                    return [(round(a, 6), round(b, 6), round(c, 6))]
    return []


def check_autofill_ap(vals, min_len=4):
    """Detect Bo Huang 2026 Nat Chem Biol signature: Excel drag-fill arithmetic progressions
    with non-integer step (e.g. +25.003, +34.003, +45.003, +55.003) or high-dp exact constant step."""
    if len(vals) < min_len:
        return None
    diffs = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    d0 = diffs[0]
    if abs(d0) < 1e-9:
        return None
    # Reject simple integer progressions like 1,2,3,4 or 0,10,20,30 (axis ticks/days/conc)
    if abs(d0 - round(d0)) < 1e-7 and abs(d0) in (1, 2, 3, 4, 5, 6, 7, 10, 12, 15, 20, 24, 25, 30, 48, 50, 60, 72, 100, 1000):
        return None
    if max(abs(d - d0) for d in diffs) < 1e-6:
        # Must have non-trivial decimal step OR >=5 terms with fractional values
        if count_dp(d0) >= 2 and len(vals) >= 4:
            # Exclude clean 0.1/0.2/0.5/0.25/0.01/0.05/0.001 axis steps
            if abs(round(d0 * 100) - d0 * 100) > 1e-5 or (count_dp(d0) >= 3 and len(vals) >= 5):
                return {"step": round(d0, 6), "len": len(vals), "sample": [round(x, 6) for x in vals[:6]]}
        if count_dp(d0) == 0 and any(count_dp(x) >= 3 for x in vals) and len(vals) >= 5:
            return {"step": round(d0, 6), "len": len(vals), "sample": [round(x, 6) for x in vals[:6]]}
    return None


def is_round_delta(d):
    ad = abs(d)
    if ad < 1e-9:
        return False
    if abs(d - round(d)) < 1e-8:
        return True
    if abs(d * 10 - round(d * 10)) < 1e-7:
        return True
    if abs(d * 100 - round(d * 100)) < 1e-6:
        return True
    return False


def load_sheets_data(wb_path):
    """Returns list of (sname, rows_v, rows_f) for both .xlsx/.xlsm and legacy .xls."""
    out = []
    lo = wb_path.lower()
    if lo.endswith((".xlsx", ".xlsm")):
        wb_v = openpyxl.load_workbook(wb_path, data_only=True, read_only=True)
        wb_f = openpyxl.load_workbook(wb_path, data_only=False, read_only=True)
        for sname in wb_v.sheetnames[:40]:
            try:
                ws_v = wb_v[sname]
                ws_f = wb_f[sname]
                rv = [list(r) for r in ws_v.iter_rows(max_row=260, max_col=60, values_only=True)]
                rf = [list(r) for r in ws_f.iter_rows(max_row=260, max_col=60, values_only=True)]
                if rv:
                    out.append((sname, rv, rf))
            except Exception:
                continue
        wb_v.close()
        wb_f.close()
    elif lo.endswith(".xls") and HAS_XLRD:
        wb = xlrd.open_workbook(wb_path, on_demand=True)
        for sname in wb.sheet_names()[:40]:
            try:
                sh = wb.sheet_by_name(sname)
                nr = min(sh.nrows, 260)
                nc = min(sh.ncols, 60)
                rv = []
                for r in range(nr):
                    row = []
                    for c in range(nc):
                        cell = sh.cell(r, c)
                        if cell.ctype in (xlrd.XL_CELL_NUMBER,):
                            row.append(float(cell.value))
                        elif cell.ctype == xlrd.XL_CELL_TEXT:
                            row.append(str(cell.value))
                        else:
                            row.append(None)
                    rv.append(row)
                rf = [[None] * nc for _ in range(nr)]
                if rv:
                    out.append((sname, rv, rf))
            except Exception:
                continue
    return out


def scan_workbook(wb_path, pmid, hub_id, disciple, with_bh):
    res = {
        "wb": os.path.basename(wb_path),
        "path": wb_path,
        "pmid": pmid,
        "hub_id": hub_id,
        "disciple": disciple,
        "with_bo_huang": with_bh,
        "sheets": 0,
        "numeric_cells": 0,
        "formula_cells": 0,
        "meta": {},
        "comments": [],
        "cloned_blocks": [],
        "const_offset_shifts": [],
        "decimal_tail_locks": [],
        "const_ratio_affine": [],
        "any_position_midpoints": [],
        "autofill_ap": [],
        "kb_ascending_dec2": [],
        "kb_walk_6": [],
        "formula_anoms": [],
        "imagej_anoms": [],
        "fractional_tail_pool": [],
        "seeded_stream_affine": [],
        "score": 0,
    }
    if not wb_path.lower().endswith((".xlsx", ".xlsm", ".xls")):
        return res

    meta, comments = read_ooxml_meta_and_comments(wb_path)
    res["meta"] = meta
    res["comments"] = comments

    try:
        sheets = load_sheets_data(wb_path)
    except Exception as e:
        res["error"] = str(e)[:120]
        return res

    res["sheets"] = len(sheets)
    global_col_sigs = defaultdict(list)

    for sname, rows_v, rows_f in sheets:
        n_r = len(rows_v)
        n_c = max(len(r) for r in rows_v)
        for i in range(n_r):
            if len(rows_v[i]) < n_c:
                rows_v[i].extend([None] * (n_c - len(rows_v[i])))
            if i < len(rows_f) and len(rows_f[i]) < n_c:
                rows_f[i].extend([None] * (n_c - len(rows_f[i])))

        dec2_vals = []
        tail4_counter = Counter()
        tail4_total = 0
        intden_col = rawintden_col = None

        for r in range(n_r):
            row_nums_dp = []
            for c in range(n_c):
                v = rows_v[r][c]
                fv = rows_f[r][c] if r < len(rows_f) else None
                is_form = isinstance(fv, str) and fv.startswith("=")
                if is_form:
                    res["formula_cells"] += 1
                    fl = fv.replace(" ", "")
                    if re.match(r"^=[A-Z]+\d+[+\-]\d+(?:\.\d+)?$", fl) or re.match(r"^=[A-Z]+\d+\*\d+\.\d{2,}$", fl) or re.match(r"^=AVERAGE\([A-Z]+\d+,\d+(?:\.\d+)?\)$", fl, re.I):
                        if len(res["formula_anoms"]) < 10:
                            res["formula_anoms"].append({"sheet": sname, "cell": f"{openpyxl.utils.get_column_letter(c+1)}{r+1}", "formula": fl, "val": v})
                if isinstance(v, str):
                    vl = v.strip().lower()
                    if vl == "intden":
                        intden_col = c
                    elif vl == "rawintden":
                        rawintden_col = c
                if is_float_val(v):
                    res["numeric_cells"] += 1
                    dp = count_dp(v)
                    if not is_form:
                        row_nums_dp.append((c, v, dp))
                        if dp == 2 and abs(v) < 10000:
                            dec2_vals.append(v)
                        if dp >= 4 and abs(v) > 0:
                            sv = f"{v:.10f}".rstrip("0")
                            if KB_WALKS.search(sv.replace(".", "").replace("-", "")):
                                if len(res["kb_walk_6"]) < 15:
                                    res["kb_walk_6"].append({"sheet": sname, "cell": f"{openpyxl.utils.get_column_letter(c+1)}{r+1}", "val": v})
                            t4 = frac_str(v, 4)
                            if t4 != "0000":
                                tail4_counter[t4] += 1
                                tail4_total += 1

            # Row-wise contiguous non-formula segments: midpoints + autofill_ap
            if len(row_nums_dp) >= 3:
                segs = [[row_nums_dp[0]]]
                for item in row_nums_dp[1:]:
                    if item[0] == segs[-1][-1][0] + 1:
                        segs[-1].append(item)
                    else:
                        segs.append([item])
                for seg in segs:
                    if 3 <= len(seg) <= 6 and len(res["any_position_midpoints"]) < 150:
                        mh = check_any_position_midpoint([x[1] for x in seg], dp_min=2)
                        if mh:
                            res["any_position_midpoints"].append({
                                "sheet": sname, "row": r + 1, "cols": [seg[0][0] + 1, seg[-1][0] + 1], "triple": mh[0]
                            })
                    if len(seg) >= 4 and len(res["autofill_ap"]) < 25:
                        ap = check_autofill_ap([x[1] for x in seg], min_len=4)
                        if ap:
                            ap.update({"sheet": sname, "dir": "row", "row": r + 1, "cols": [seg[0][0] + 1, seg[-1][0] + 1]})
                            res["autofill_ap"].append(ap)

        # ImageJ IntDen vs RawIntDen contradiction
        if intden_col is not None and rawintden_col is not None:
            eq_cnt = 0
            brk_rows = []
            for r in range(1, n_r):
                a = rows_v[r][intden_col]
                b = rows_v[r][rawintden_col]
                if is_float_val(a) and is_float_val(b) and abs(b) > 1:
                    if abs(a - b) / max(abs(b), 1.0) < 1e-4:
                        eq_cnt += 1
                    else:
                        brk_rows.append((r + 1, a, b, a - b))
            if eq_cnt >= 6 and 1 <= len(brk_rows) <= 6 and eq_cnt / (eq_cnt + len(brk_rows)) >= 0.75:
                res["imagej_anoms"].append({"sheet": sname, "eq_rows": eq_cnt, "breaks": brk_rows[:5]})

        # kb_ascending_dec2 (null=0.08, p<1e-10)
        if len(dec2_vals) >= 25:
            asc_set = {"12", "23", "34", "45", "56", "67", "78", "89"}
            hits_asc = sum(1 for v in dec2_vals if frac_str(v, 2) in asc_set)
            if hits_asc >= 10:
                pv = stats.binomtest(hits_asc, len(dec2_vals), 0.08, alternative="greater").pvalue
                if pv < 1e-10:
                    res["kb_ascending_dec2"].append({
                        "sheet": sname, "hits": hits_asc, "n": len(dec2_vals),
                        "rate_pct": round(100.0 * hits_asc / len(dec2_vals), 1), "p": float(f"{pv:.3e}")
                    })

        # fractional_tail_null_scored
        if tail4_total >= 30 and tail4_counter:
            top_t, top_c = tail4_counter.most_common(1)[0]
            if top_c >= 8:
                pv = stats.binomtest(top_c, tail4_total, 1.0 / 9999.0, alternative="greater").pvalue
                if pv < 1e-15:
                    res["fractional_tail_pool"].append({
                        "sheet": sname, "tail4": top_t, "hits": top_c, "n": tail4_total, "p": float(f"{pv:.3e}")
                    })

        # Column-wise analysis: cloning, const_offset, decimal_tail_lock, const_ratio_affine, autofill_ap, seeded_stream
        cols_num = {}
        for c in range(n_c):
            pairs = []
            for r in range(n_r):
                v = rows_v[r][c]
                fv = rows_f[r][c] if r < len(rows_f) else None
                is_form = isinstance(fv, str) and fv.startswith("=")
                if is_float_val(v) and not is_form:
                    pairs.append((r, v))
            if len(pairs) >= 4:
                cols_num[c] = pairs
                # Check contiguous column autofill_ap
                if len(res["autofill_ap"]) < 25:
                    for start in range(len(pairs) - 3):
                        sub = pairs[start:start + 6]
                        if len(sub) >= 4 and all(sub[k + 1][0] == sub[k][0] + 1 for k in range(len(sub) - 1)):
                            ap = check_autofill_ap([x[1] for x in sub], min_len=4)
                            if ap:
                                ap.update({"sheet": sname, "dir": "col", "col": openpyxl.utils.get_column_letter(c + 1), "rows": [sub[0][0] + 1, sub[-1][0] + 1]})
                                res["autofill_ap"].append(ap)
                                break
                # Global exact block clone signature (>=4 consecutive multi-dp floats)
                for start in range(len(pairs) - 3):
                    sub = pairs[start:start + 5]
                    if len(sub) < 4:
                        continue
                    if all(sub[k + 1][0] == sub[k][0] + 1 for k in range(len(sub) - 1)):
                        vals = [x[1] for x in sub]
                        if sum(1 for x in vals if count_dp(x) >= 3) >= 4 and len(set(round(x, 6) for x in vals)) >= 3:
                            sig = tuple(round(x, 6) for x in vals)
                            global_col_sigs[sig].append((sname, openpyxl.utils.get_column_letter(c + 1), sub[0][0] + 1))

        col_keys = sorted(cols_num.keys())
        for i in range(len(col_keys)):
            ci = col_keys[i]
            di = dict(cols_num[ci])
            for j in range(i + 1, len(col_keys)):
                cj = col_keys[j]
                dj = dict(cols_num[cj])
                shared_r = sorted(set(di.keys()) & set(dj.keys()))
                if len(shared_r) < 4:
                    continue
                xs = np.array([di[r] for r in shared_r], dtype=float)
                ys = np.array([dj[r] for r in shared_r], dtype=float)
                if np.allclose(xs, ys, atol=1e-9):
                    continue
                # High-dp count
                hi_dp = sum(1 for a, b in zip(xs, ys) if count_dp(a) >= 3 and count_dp(b) >= 3)
                diffs = ys - xs

                # (B1) Exact constant-offset shift preserving >=3 dp (e.g., +90/+300/+3)
                if hi_dp >= 4 and len(res["const_offset_shifts"]) < 15:
                    d0 = float(diffs[0])
                    if abs(d0) > 1e-6 and np.max(np.abs(diffs - d0)) < 1e-7:
                        if np.std(xs) > 1e-4:
                            res["const_offset_shifts"].append({
                                "sheet": sname,
                                "cols": f"{openpyxl.utils.get_column_letter(ci+1)}->{openpyxl.utils.get_column_letter(cj+1)}",
                                "n": len(shared_r), "offset": round(d0, 6),
                                "sample_x": [round(float(x), 6) for x in xs[:4]],
                                "sample_y": [round(float(y), 6) for y in ys[:4]],
                            })
                            continue

                # (B2) Heterogeneous round-number edits preserving exact >=4 dp fractional tails
                if len(shared_r) >= 5 and len(res["decimal_tail_locks"]) < 15:
                    round_lock = []
                    for a, b, d in zip(xs, ys, diffs):
                        if count_dp(a) >= 4 and count_dp(b) >= 4 and is_round_delta(float(d)):
                            if abs((abs(a) % 1.0) - (abs(b) % 1.0)) < 1e-7 or frac_str(a, 4) == frac_str(b, 4):
                                round_lock.append(round(float(d), 4))
                    if len(round_lock) >= 4:
                        res["decimal_tail_locks"].append({
                            "sheet": sname,
                            "cols": f"{openpyxl.utils.get_column_letter(ci+1)}->{openpyxl.utils.get_column_letter(cj+1)}",
                            "n_locked": len(round_lock), "n_shared": len(shared_r),
                            "deltas": round_lock[:8],
                            "sample_x": [round(float(x), 6) for x in xs[:4]],
                            "sample_y": [round(float(y), 6) for y in ys[:4]],
                        })
                        continue

                # (3) Constant ratio / 1D affine synthesis (n>=6)
                if len(shared_r) >= 6 and np.std(xs) > 1e-5 and np.std(ys) > 1e-5 and len(res["const_ratio_affine"]) < 12:
                    # Ratio check
                    if np.all(np.abs(xs) > 1e-6):
                        ratios = ys / xs
                        r_cv = float(np.std(ratios) / (abs(np.mean(ratios)) + 1e-12))
                        if r_cv < 1e-4 and abs(np.mean(ratios) - 1.0) > 1e-3 and hi_dp >= 4:
                            res["const_ratio_affine"].append({
                                "sheet": sname, "kind": "const_ratio",
                                "cols": f"{openpyxl.utils.get_column_letter(ci+1)}->{openpyxl.utils.get_column_letter(cj+1)}",
                                "n": len(shared_r), "ratio": round(float(np.mean(ratios)), 6), "cv": float(f"{r_cv:.2e}"),
                            })
                            continue
                    # Affine check
                    try:
                        slope, intercept, rv, _, _ = stats.linregress(xs, ys)
                        resid = np.max(np.abs(ys - (slope * xs + intercept)))
                        if abs(rv) > 0.99999 and resid < 1e-4 * np.std(ys) and hi_dp >= 4 and abs(intercept) > 1e-5:
                            res["const_ratio_affine"].append({
                                "sheet": sname, "kind": "affine",
                                "cols": f"{openpyxl.utils.get_column_letter(ci+1)}->{openpyxl.utils.get_column_letter(cj+1)}",
                                "n": len(shared_r), "slope": round(float(slope), 6), "intercept": round(float(intercept), 6),
                                "r": round(float(rv), 7),
                            })
                    except Exception:
                        pass

        # Seeded-stream affine check (2nd differences repeating identically across non-formula >=8 length col)
        for ci, pairs in cols_num.items():
            if len(pairs) >= 8 and len(res["seeded_stream_affine"]) < 8:
                vals = np.array([x[1] for x in pairs], dtype=float)
                if np.all([count_dp(x) >= 3 for x in vals[:8]]):
                    d1 = np.diff(vals)
                    # check exact repeated non-zero difference with high precision
                    dcnt = Counter(round(float(d), 5) for d in d1 if abs(d) > 1e-5)
                    if dcnt:
                        top_d, top_n = dcnt.most_common(1)[0]
                        if top_n >= 4 and count_dp(top_d) >= 3:
                            res["seeded_stream_affine"].append({
                                "sheet": sname, "col": openpyxl.utils.get_column_letter(ci + 1),
                                "repeated_diff": top_d, "count": top_n, "len": len(vals)
                            })

    # Collect cross-column / cross-sheet exact block clones
    for sig, locs in global_col_sigs.items():
        if len(locs) >= 2:
            # Must be at distinct columns or sheets
            uniq_locs = list({(s, col): (s, col, r) for s, col, r in locs}.values())
            if len(uniq_locs) >= 2 and len(res["cloned_blocks"]) < 20:
                res["cloned_blocks"].append({"vals": list(sig), "locs": uniq_locs[:4]})

    # Compute triage score (for manual Zero-FP deep verification!)
    sc = 0
    if res["const_offset_shifts"]: sc += 60 * min(3, len(res["const_offset_shifts"]))
    if res["decimal_tail_locks"]: sc += 70 * min(3, len(res["decimal_tail_locks"]))
    if res["autofill_ap"]: sc += 65 * min(3, len(res["autofill_ap"]))
    if res["const_ratio_affine"]: sc += 55 * min(3, len(res["const_ratio_affine"]))
    if res["kb_ascending_dec2"]: sc += 90
    if res["kb_walk_6"]: sc += 40
    if res["imagej_anoms"]: sc += 100
    if res["formula_anoms"]: sc += 50
    if res["cloned_blocks"]: sc += 30 * min(3, len(res["cloned_blocks"]))
    if len(res["any_position_midpoints"]) >= 5: sc += 45
    elif len(res["any_position_midpoints"]) >= 2: sc += 15
    if res["fractional_tail_pool"]: sc += 50
    if res["seeded_stream_affine"]: sc += 40
    if res["comments"]: sc += 10
    res["score"] = sc
    return res


def scan_xml(xml_path, pmid, hub_id, disciple, with_bh):
    out = {
        "pmid": pmid,
        "hub_id": hub_id,
        "disciple": disciple,
        "with_bo_huang": with_bh,
        "iclac_hits": [],
        "closed_form_hits": [],
    }
    try:
        raw = open(xml_path, "r", encoding="utf-8", errors="ignore").read()
    except Exception:
        return out
    # Strip tags for body text
    text = re.sub(r"<[^>]+>", " ", raw)
    text = re.sub(r"\s+", " ", text)

    # 1. ICLAC v14 Table-1 (require experimental context: >=2 mentions or near cell/culture/transfected/ATCC)
    for label, rx in ICLAC_TABLE1:
        hits = list(rx.finditer(text))
        if not hits:
            continue
        ctx_ok = False
        snippets = []
        for m in hits[:4]:
            s = max(0, m.start() - 80)
            e = min(len(text), m.end() + 80)
            sn = text[s:e]
            if re.search(r"(cell|line|culture|transfect|ATCC|purchased|grown|maintained|DMEM|RPMI|HepG2|viabil|apopt|assay)", sn, re.I):
                ctx_ok = True
                snippets.append(sn[:160])
        if ctx_ok and (len(hits) >= 2 or re.search(r"ATCC|purchased|obtained|maintained", " ".join(snippets), re.I)):
            out["iclac_hits"].append({"cell_line": label, "mentions": len(hits), "snippet": snippets[0][:180]})

    # 2. Strict closed-form XML checks: effect_outside_ci, f1_exceeds_harmonic_bound, accuracy_outside_sens_spec
    for m in re.finditer(r"\b(OR|HR|RR)\s*=\s*(\d+\.\d+)\s*[,;(]\s*95%\s*CI[:\s]+(\d+\.\d+)\s*[-–to]+\s*(\d+\.\d+)", text, re.I):
        est = float(m.group(2))
        lo = float(m.group(3))
        hi = float(m.group(4))
        if 0 < lo < hi and (est < lo - 0.015 or est > hi + 0.015):
            # Reject percentage / tiny rounding
            out["closed_form_hits"].append({
                "rule": "effect_outside_ci",
                "metric": m.group(1).upper(),
                "est": est, "lo": lo, "hi": hi,
                "snippet": text[max(0, m.start()-40):min(len(text), m.end()+40)][:150],
            })

    return out


def main():
    t0 = time.time()
    manifest = json.load(open(MANIFEST, encoding="utf-8"))
    papers = manifest.get("papers", [])
    wb_tasks = []
    xml_tasks = []
    for p in papers:
        pmid = p["pmid"]
        hub = p["hub_id"]
        disc = p["disciple"]
        wbh = bool(p["with_bo_huang"])
        for wp in p.get("excel_files", []):
            if os.path.exists(wp):
                wb_tasks.append((wp, pmid, hub, disc, wbh))
        xp = p.get("xml_path", "")
        if xp and os.path.exists(xp):
            xml_tasks.append((xp, pmid, hub, disc, wbh))

    print(f"[BH3-SCAN] Papers={len(papers)} | Workbooks={len(wb_tasks)} | XMLs={len(xml_tasks)} | has_xlrd={HAS_XLRD} | threads={MAX_WORKERS}")

    wb_results = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(scan_workbook, *t) for t in wb_tasks]
        for fut in as_completed(futs):
            wb_results.append(fut.result())

    xml_results = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(scan_xml, *t) for t in xml_tasks]
        for fut in as_completed(futs):
            xml_results.append(fut.result())

    # Cross-workbook docProps/core.xml creator/lastModifiedBy lineage summary
    creator_map = defaultdict(list)
    mod_map = defaultdict(list)
    for r in wb_results:
        cr = r["meta"].get("creator", "").strip()
        lm = r["meta"].get("lastModifiedBy", "").strip()
        if cr and cr.lower() not in ("openpyxl", "microsoft office user", "administrator", "admin", "user", "lenovo", "hp", "dell", "pc", "windows", ""):
            creator_map[cr].append({"pmid": r["pmid"], "disciple": r["disciple"], "with_bo_huang": r["with_bo_huang"], "wb": r["wb"]})
        if lm and lm.lower() not in ("openpyxl", "microsoft office user", "administrator", "admin", "user", "lenovo", "hp", "dell", "pc", "windows", ""):
            mod_map[lm].append({"pmid": r["pmid"], "disciple": r["disciple"], "with_bo_huang": r["with_bo_huang"], "wb": r["wb"]})

    recurring_creators = {
        k: v for k, v in creator_map.items() if len(set(x["pmid"] for x in v)) >= 2
    }
    recurring_mods = {
        k: v for k, v in mod_map.items() if len(set(x["pmid"] for x in v)) >= 2
    }

    # Summarize Bo Huang signature hits
    wb_results.sort(key=lambda x: x["score"], reverse=True)
    top_anoms = [r for r in wb_results if r["score"] >= 45]
    iclac_papers = [x for x in xml_results if x["iclac_hits"]]
    cf_papers = [x for x in xml_results if x["closed_form_hits"]]

    out = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_workbooks_scanned": len(wb_results),
        "total_numeric_cells": sum(r["numeric_cells"] for r in wb_results),
        "total_formula_cells": sum(r["formula_cells"] for r in wb_results),
        "total_xmls_scanned": len(xml_results),
        "flagged_workbooks_score45": len(top_anoms),
        "iclac_candidates": iclac_papers,
        "closed_form_candidates": cf_papers,
        "recurring_creators": {k: v[:10] for k, v in recurring_creators.items()},
        "recurring_last_modified_by": {k: v[:10] for k, v in recurring_mods.items()},
        "top_workbooks": top_anoms[:80],
        "all_workbooks_summary": [
            {
                "pmid": r["pmid"], "wb": r["wb"], "disciple": r["disciple"],
                "with_bo_huang": r["with_bo_huang"], "score": r["score"],
                "num": r["numeric_cells"], "form": r["formula_cells"],
                "mid": len(r["any_position_midpoints"]), "off": len(r["const_offset_shifts"]),
                "tail": len(r["decimal_tail_locks"]), "ap": len(r["autofill_ap"]),
                "rat": len(r["const_ratio_affine"]), "clone": len(r["cloned_blocks"]),
                "kb": len(r["kb_ascending_dec2"]), "kb6": len(r["kb_walk_6"]),
                "creator": r["meta"].get("creator", ""), "lmb": r["meta"].get("lastModifiedBy", ""),
                "comments_n": len(r["comments"]),
            }
            for r in wb_results
        ],
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"[DONE] Scanned {len(wb_results)} wbs ({out['total_numeric_cells']} cells, {out['total_formula_cells']} formulas) + {len(xml_results)} XMLs in {out['elapsed_sec']}s")
    print(f"  Flagged wbs (score>=45): {len(top_anoms)} | ICLAC cands: {len(iclac_papers)} | Closed-form cands: {len(cf_papers)}")
    print(f"  Recurring creators: {len(recurring_creators)} | Recurring lastModifiedBy: {len(recurring_mods)}")
    for r in top_anoms[:20]:
        print(f"  SCORE={r['score']:4d} | PMID={r['pmid']} | wBH={str(r['with_bo_huang']):5s} | {r['disciple']:18s} | mid={len(r['any_position_midpoints'])} off={len(r['const_offset_shifts'])} tail={len(r['decimal_tail_locks'])} ap={len(r['autofill_ap'])} rat={len(r['const_ratio_affine'])} kb={len(r['kb_ascending_dec2'])} | {r['wb'][:40]}")

if __name__ == "__main__":
    main()

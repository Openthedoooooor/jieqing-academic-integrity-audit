#!/usr/bin/env python3
"""
Cluster C163 Full 12-Detector OOXML/BIFF8 + Closed-Form XML + ICLAC v14 Forensic Battery.
Runs on R2 with max_workers=6.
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
import xlrd
from scipy import stats

BASE = os.path.expanduser("~/audit_C163_cams_escalation")
MANIFEST = os.path.join(BASE, "harvest_manifest.json")
OUT_JSON = os.path.join(BASE, "forensic_results_raw.json")
MAX_WORKERS = 6

ASC_DEC2 = {12, 23, 34, 45, 56, 67, 78, 89}
SEQ_PATTERNS = ("123456", "234567", "345678", "456789", "567891", "654321", "765432", "876543", "987654", "543210")

ICLAC_TABLE1 = [
    ("L-02/L02/HL-7702 (HeLa)", re.compile(r"\b(?:L-?02|LO2|HL-?7702)\b")),
    ("SMMC-7721 (HeLa)", re.compile(r"\bSMMC-?7721\b", re.I)),
    ("BEL-7402 (HeLa)", re.compile(r"\bBEL-?7402\b", re.I)),
    ("BEL-7404 (HeLa)", re.compile(r"\bBEL-?7404\b", re.I)),
    ("QGY-7701 (HeLa)", re.compile(r"\bQGY-?7701\b", re.I)),
    ("QGY-7703 (HeLa)", re.compile(r"\bQGY-?7703\b", re.I)),
    ("QSG-7701 (HeLa)", re.compile(r"\bQSG-?7701\b", re.I)),
    ("SGC-7901 (HeLa)", re.compile(r"\bSGC-?7901\b", re.I)),
    ("BGC-823 (HeLa)", re.compile(r"\bBGC-?823\b", re.I)),
    ("MGC-803 (HeLa)", re.compile(r"\bMGC-?803\b", re.I)),
    ("KB cells (HeLa)", re.compile(r"\bKB\s+cells?\b")),
    ("HEp-2 (HeLa)", re.compile(r"\bHEp-?2\b")),
    ("Chang liver (HeLa)", re.compile(r"\bChang\s+liver\b", re.I)),
    ("Eca-109/EC109 (HeLa)", re.compile(r"\bEca-?109\b|\bEC-?109\b", re.I)),
    ("EC9706 (HeLa)", re.compile(r"\bEC-?9706\b", re.I)),
    ("HBL-100", re.compile(r"\bHBL-?100\b", re.I)),
    ("WISH cells (HeLa)", re.compile(r"\bWISH\s+cells?\b", re.I)),
    ("MDA-MB-435 (M14 melanoma)", re.compile(r"\bMDA-?MB-?435\b", re.I)),
    ("MCF-7/ADR or NCI/ADR-RES", re.compile(r"\bMCF-?7/ADR\b|\bNCI/ADR-?RES\b", re.I)),
    ("Bcap-37 (HeLa)", re.compile(r"\bBcap-?37\b", re.I)),
    ("HO-8910 (HeLa)", re.compile(r"\bHO-?8910\b", re.I)),
    ("Tca-8113 (HeLa)", re.compile(r"\bTca-?8113\b", re.I)),
    ("SPCA-1 (HeLa)", re.compile(r"\bSPCA-?1\b", re.I)),
]


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def count_dp(val):
    if not is_num(val):
        return 0
    s = f"{abs(val):.10f}".rstrip("0")
    if "." not in s:
        return 0
    return len(s.split(".")[1])


def round_str(val, dp=6):
    return f"{val:.{dp}f}"


def is_benign_formula(f_str):
    fu = f_str.upper().strip()
    if re.match(r"^=?(SUM|AVERAGE|MEAN|STDEV|STDEV\.S|STDEV\.P|VAR|MEDIAN|MIN|MAX|COUNT|COUNTA|IFERROR|ROUND)\s*\(", fu):
        # Flag AVERAGE(cell, hardcoded_number) e.g. =AVERAGE(I5,90)
        if fu.startswith(("AVERAGE(", "=AVERAGE(")):
            inner = fu[fu.index("(") + 1 : -1] if ")" in fu else ""
            if "," in inner and ":" not in inner and re.search(r",\s*\d+(\.\d+)?\s*$", inner):
                return False
        return True
    # Benign relative normalization like =B2/$B$2 or =B2/AVERAGE($B$2:$B$5) or =B2*100
    if re.match(r"^=?[A-Z]+\d+\s*/\s*\$?[A-Z]+\$?\d+$", fu):
        return True
    if re.match(r"^=?[A-Z]+\d+\s*[\*\/]\s*(10|100|1000|1000000|1\.0)(\.0+)?$", fu):
        return True
    if re.match(r"^=?[A-Z]+\d+\s*-\s*\$?[A-Z]+\$?\d+$", fu):
        return True
    if re.match(r"^=?\(?[A-Z]+\d+\s*-\s*[A-Z]+\d+\)?\s*/\s*", fu):
        return True
    if any(k in fu for k in ("POWER(", "LOG(", "LN(", "EXP(", "TTEST(", "T.TEST(", "SQRT(", "CORREL(", "SLOPE(", "INTERCEPT(", "NORM.", "CHI", "INDEX(", "MATCH(", "VLOOKUP(", "SEM")):
        return True
    return False


def inspect_ooxml_xml(path):
    """Extract core.xml, xl/comments*.xml, and suspicious live <f> formulas from .xlsx/.xlsm."""
    meta = {"creator": "", "lastModifiedBy": "", "created": "", "modified": ""}
    comments = []
    suspicious_formulas = []
    total_formulas = 0
    if not path.lower().endswith((".xlsx", ".xlsm")):
        return meta, comments, suspicious_formulas, total_formulas
    try:
        with zipfile.ZipFile(path, "r") as zf:
            if "docProps/core.xml" in zf.namelist():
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
            for nm in zf.namelist():
                nl = nm.lower()
                if "comments" in nl and nl.endswith(".xml"):
                    txt = zf.read(nm).decode("utf-8", "ignore")
                    texts = re.findall(r"<t[^>]*>(.*?)</t>", txt, re.S)
                    joined = " ".join(t.strip() for t in texts if t.strip())
                    if joined:
                        comments.append({"file": nm, "text": joined[:400]})
                elif nl.startswith("xl/worksheets/sheet") and nl.endswith(".xml"):
                    raw_bytes = zf.read(nm)
                    if b"<f" not in raw_bytes or len(raw_bytes) > 25 * 1024 * 1024:
                        continue
                    try:
                        root = ET.fromstring(raw_bytes)
                    except Exception:
                        continue
                    for c_el in root.iter():
                        if not c_el.tag.endswith("}c") and c_el.tag != "c":
                            continue
                        f_el = None
                        v_el = None
                        for ch in c_el:
                            ct = ch.tag
                            if ct.endswith("}f") or ct == "f":
                                f_el = ch
                            elif ct.endswith("}v") or ct == "v":
                                v_el = ch
                        if f_el is None or not f_el.text:
                            continue
                        total_formulas += 1
                        f_expr = f_el.text.strip()
                        if is_benign_formula(f_expr):
                            continue
                        cell_ref = c_el.attrib.get("r", "")
                        f_val = (v_el.text or "").strip() if v_el is not None else ""
                        if re.match(r"^[A-Z]+\d+\s*[\*\/]\s*\d+\.\d{2,}$", f_expr) or \
                           re.match(r"^[A-Z]+\d+\s*[\+\-]\s*\d+(\.\d+)?$", f_expr) or \
                           re.search(r"AVERAGE\s*\(\s*[A-Z]+\d+\s*,\s*\d+(\.\d+)?\s*\)", f_expr, re.I):
                            suspicious_formulas.append({
                                "sheet_xml": nm,
                                "cell": cell_ref,
                                "formula": f_expr[:120],
                                "cached_val": f_val[:40],
                            })
    except Exception:
        pass
    return meta, comments, suspicious_formulas[:40], total_formulas


def load_workbook_sheets(path):
    """Returns list of dicts: {name, rows (list of lists), formula_cells (set of (r,c))}."""
    sheets = []
    fn = path.lower()
    if fn.endswith((".xlsx", ".xlsm")):
        try:
            wb_val = openpyxl.load_workbook(path, data_only=True, read_only=True)
            for sname in wb_val.sheetnames[:40]:
                ws = wb_val[sname]
                rows = []
                for r_idx, row in enumerate(ws.iter_rows(values_only=True)):
                    if r_idx >= 1500:
                        break
                    rows.append(list(row[:80]))
                if rows:
                    sheets.append({"name": sname, "rows": rows})
            wb_val.close()
        except Exception:
            pass
    elif fn.endswith(".xls"):
        try:
            wb = xlrd.open_workbook(path)
            for sname in wb.sheet_names()[:40]:
                ws = wb.sheet_by_name(sname)
                rows = []
                for r_idx in range(min(ws.nrows, 1500)):
                    rows.append([ws.cell_value(r_idx, c) for c in range(min(ws.ncols, 80))])
                if rows:
                    sheets.append({"name": sname, "rows": rows})
        except Exception:
            pass
    return sheets


def scan_workbook(path):
    wb_name = os.path.basename(path)
    sz_mb = os.path.getsize(path) / (1024 * 1024)
    if sz_mb > 18.0:
        return {
            "workbook": wb_name,
            "path": path,
            "size_mb": round(sz_mb, 1),
            "skipped_large_omics_matrix": True,
            "n_sheets": 0,
            "total_formulas": 0,
            "core_meta": {},
            "comments_count": 0,
            "findings": [],
            "high_dp_fingerprint": 0,
            "sample_set": [],
        }
    meta, comments, susp_formulas, total_formulas = inspect_ooxml_xml(path)
    if path.lower().endswith(".xls"):
        meta = {"creator": "BIFF8_xls", "lastModifiedBy": "BIFF8_xls", "created": "", "modified": ""}
    sheets = load_workbook_sheets(path)

    findings = []
    if susp_formulas:
        # Check if multiple magic-constant formulas or non-trivial multiplier
        findings.append({
            "detector": "live_ooxml_fabrication_formula",
            "severity": "CAND_L1",
            "workbook": wb_name,
            "count": len(susp_formulas),
            "samples": susp_formulas[:10],
        })

    if comments:
        # Only surface comments with suspicious keywords
        for cm in comments:
            if re.search(r"fake|fabricat|synthetic|manual|adjust|change|alter|modify|outlier|replace|delete|造假|合成|修改|异常|删除|替换|改用|手改|p\s*[<>=]|fdr|teaching|教学", cm["text"], re.I):
                findings.append({
                    "detector": "suspicious_comment",
                    "severity": "CAND_L1",
                    "workbook": wb_name,
                    "detail": cm,
                })

    # Extract numeric columns per sheet for cross-column & per-column checks
    all_cols = []  # (sheet_name, col_idx, header, [(row_idx, val, dp), ...])
    col_fp_sigs = defaultdict(list)  # for double-upload diff across workbooks
    all_numeric_cells = set()

    for sh in sheets:
        sname = sh["name"]
        rows = sh["rows"]
        if not rows:
            continue
        max_c = max(len(r) for r in rows)
        # ImageJ IntDen vs RawIntDen check
        hdr_row = None
        for r_idx in range(min(5, len(rows))):
            low = [str(x).strip().lower() if x is not None else "" for x in rows[r_idx]]
            if "intden" in low and "rawintden" in low:
                hdr_row = r_idx
                i_col = low.index("intden")
                r_col = low.index("rawintden")
                eq_cnt, diff_rows = 0, []
                for rr in range(hdr_row + 1, len(rows)):
                    row = rows[rr]
                    if i_col < len(row) and r_col < len(row) and is_num(row[i_col]) and is_num(row[r_col]):
                        v1, v2 = float(row[i_col]), float(row[r_col])
                        if abs(v1 - v2) <= 1e-4:
                            eq_cnt += 1
                        else:
                            diff_rows.append((rr + 1, v1, v2, v1 - v2))
                tot_ij = eq_cnt + len(diff_rows)
                if tot_ij >= 5 and eq_cnt / tot_ij >= 0.75 and 1 <= len(diff_rows) <= 6:
                    findings.append({
                        "detector": "imagej_intden_mismatch",
                        "severity": "CAND_L1",
                        "workbook": wb_name,
                        "sheet": sname,
                        "equal": eq_cnt,
                        "total": tot_ij,
                        "diff_rows": diff_rows[:6],
                    })
                break

        # Collect numeric columns
        for c_idx in range(max_c):
            hdr = ""
            for hr in range(min(3, len(rows))):
                if c_idx < len(rows[hr]) and isinstance(rows[hr][c_idx], str) and rows[hr][c_idx].strip():
                    hdr = (hdr + " " + rows[hr][c_idx].strip())[:60]
            nums = []
            for r_idx, row in enumerate(rows):
                if c_idx < len(row) and is_num(row[c_idx]):
                    v = float(row[c_idx])
                    dp = count_dp(v)
                    nums.append((r_idx, v, dp))
                    if dp >= 4 and v != 0:
                        all_numeric_cells.add(round(v, 6))
            if len(nums) >= 4:
                all_cols.append((sname, c_idx, hdr.strip(), nums))

        # Symmetric any_position_midpoint check (triplets/rows of >=3 floats)
        mp_hits = []
        for r_idx, row in enumerate(rows):
            vals = [(ci, float(x), count_dp(float(x))) for ci, x in enumerate(row) if is_num(x) and float(x) != 0]
            for j in range(len(vals) - 2):
                a, b, c = vals[j][1], vals[j + 1][1], vals[j + 2][1]
                dps = [vals[j][2], vals[j + 1][2], vals[j + 2][2]]
                if min(dps) < 2 or max(dps) < 3:
                    continue
                if len({round(a, 6), round(b, 6), round(c, 6)}) < 3:
                    continue
                s = sorted([a, b, c])
                mid_calc = (s[0] + s[2]) / 2.0
                if abs(s[1] - mid_calc) < 1e-8 and abs(s[2] - s[0]) > 1e-4:
                    mp_hits.append({
                        "row": r_idx + 1,
                        "cols": [vals[j][0] + 1, vals[j + 1][0] + 1, vals[j + 2][0] + 1],
                        "vals": [round(a, 6), round(b, 6), round(c, 6)],
                        "max_dp": max(dps),
                    })
        if len(mp_hits) >= 4:
            findings.append({
                "detector": "any_position_midpoint",
                "severity": "CAND_L1",
                "workbook": wb_name,
                "sheet": sname,
                "count": len(mp_hits),
                "samples": mp_hits[:8],
            })

    # Per-sheet/workbook keyboard walk ascending 2-dec endings (.12,.23,...) & literal seq6
    kb_2dec_total = 0
    kb_2dec_asc = 0
    kb_samples = []
    seq6_hits = []
    tail4_counter = Counter()
    tail4_examples = defaultdict(list)

    for sname, c_idx, hdr, nums in all_cols:
        for r_idx, v, dp in nums:
            av = abs(v)
            if av == 0:
                continue
            if dp == 2:
                frac2 = int(round((av - math.floor(av)) * 100)) % 100
                kb_2dec_total += 1
                if frac2 in ASC_DEC2:
                    kb_2dec_asc += 1
                    if len(kb_samples) < 20:
                        kb_samples.append((sname, r_idx + 1, c_idx + 1, v))
            if dp >= 4:
                s_digits = re.sub(r"[^0-9]", "", f"{av:.8f}".rstrip("0"))
                for pat in SEQ_PATTERNS:
                    if pat in s_digits:
                        seq6_hits.append((sname, r_idx + 1, c_idx + 1, v, pat))
                        break
                t4 = f"{av:.4f}".split(".")[1]
                if t4 not in ("0000", "5000", "2500", "7500", "3333", "6667", "6666"):
                    tail4_counter[t4] += 1
                    if len(tail4_examples[t4]) < 6:
                        tail4_examples[t4].append((sname, r_idx + 1, c_idx + 1, v))

    if kb_2dec_total >= 30 and kb_2dec_asc >= 10:
        pval = float(stats.binomtest(kb_2dec_asc, kb_2dec_total, 0.08, alternative="greater").pvalue)
        if pval < 1e-6:
            findings.append({
                "detector": "keyboard_walk_ascending_dec2",
                "severity": "CAND_L1" if pval < 1e-10 else "WATCH",
                "workbook": wb_name,
                "asc": kb_2dec_asc,
                "total": kb_2dec_total,
                "rate_pct": round(100.0 * kb_2dec_asc / kb_2dec_total, 2),
                "p_value": pval,
                "samples": kb_samples[:15],
            })

    if seq6_hits:
        findings.append({
            "detector": "literal_seq6_walk",
            "severity": "CAND_L1",
            "workbook": wb_name,
            "count": len(seq6_hits),
            "samples": seq6_hits[:10],
        })

    # Fractional tail pool (tail4) check
    total_t4 = sum(tail4_counter.values())
    if total_t4 >= 20:
        top_t4, top_cnt = tail4_counter.most_common(1)[0]
        if top_cnt >= 6:
            pval = float(stats.binomtest(top_cnt, total_t4, 0.0001, alternative="greater").pvalue)
            if pval < 1e-14:
                findings.append({
                    "detector": "fractional_tail_null_scored",
                    "severity": "CAND_L1",
                    "workbook": wb_name,
                    "tail4": top_t4,
                    "count": top_cnt,
                    "total_dp4": total_t4,
                    "p_value": pval,
                    "samples": tail4_examples[top_t4][:6],
                })

    # Pairwise column checks (exact clones, constant-offset tail lock, constant ratio/affine)
    # Index high-dp columns by overlapping row slices
    col_maps = []
    for sname, c_idx, hdr, nums in all_cols:
        hd = {r: (v, dp) for r, v, dp in nums if dp >= 3 and v != 0}
        if len(hd) >= 4:
            col_maps.append((sname, c_idx, hdr, hd))
    # Cap pairwise comparisons per workbook to stay fast
    if len(col_maps) > 120:
        col_maps = col_maps[:120]

    clone_hits, offset_hits, ratio_hits = [], [], []
    for i in range(len(col_maps)):
        s1, c1, h1, d1 = col_maps[i]
        for j in range(i + 1, len(col_maps)):
            s2, c2, h2, d2 = col_maps[j]
            common = sorted(set(d1.keys()) & set(d2.keys()))
            if len(common) < 4:
                continue
            xs = [d1[r][0] for r in common]
            ys = [d2[r][0] for r in common]
            dps = [min(d1[r][1], d2[r][1]) for r in common]
            high_idx = [k for k in range(len(common)) if dps[k] >= 4]
            # Exact block clone (skip identical headers on same sheet)
            if len(high_idx) >= 4:
                eq_k = [k for k in high_idx if abs(xs[k] - ys[k]) < 1e-9]
                if len(eq_k) >= 4 and len({round(xs[k], 6) for k in eq_k}) >= 4:
                    # Only record if not trivially identical entire column duplicated by publisher
                    if len(eq_k) < len(common) or s1 != s2 or (h1.lower() != h2.lower()):
                        clone_hits.append({
                            "s1": s1, "c1": c1 + 1, "h1": h1[:40],
                            "s2": s2, "c2": c2 + 1, "h2": h2[:40],
                            "n_match": len(eq_k),
                            "rows": [common[k] + 1 for k in eq_k[:8]],
                            "vals": [round(xs[k], 6) for k in eq_k[:8]],
                        })
            # Constant-offset shift & decimal-tail lock
            if len(high_idx) >= 4:
                diffs = [ys[k] - xs[k] for k in high_idx]
                nonzero_diffs = [d for d in diffs if abs(d) > 1e-6]
                if len(nonzero_diffs) >= 4:
                    # Case A: exact constant offset c
                    c0 = nonzero_diffs[0]
                    same_c = [d for d in nonzero_diffs if abs(d - c0) < 1e-7]
                    if len(same_c) >= 4 and len(set(round(xs[k], 5) for k in high_idx)) >= 4:
                        offset_hits.append({
                            "type": "exact_constant_offset",
                            "s1": s1, "c1": c1 + 1, "h1": h1[:40],
                            "s2": s2, "c2": c2 + 1, "h2": h2[:40],
                            "offset": round(c0, 6),
                            "n_match": len(same_c),
                            "rows": [common[k] + 1 for k in high_idx[:8]],
                            "x_sample": [round(xs[k], 6) for k in high_idx[:6]],
                            "y_sample": [round(ys[k], 6) for k in high_idx[:6]],
                        })
                    else:
                        # Case B: heterogeneous integer/round offsets preserving >=4-dp tail
                        int_tail = [k for k in high_idx if abs(ys[k] - xs[k]) > 0.05 and abs((ys[k] - xs[k]) - round(ys[k] - xs[k], 1)) < 1e-7]
                        if len(int_tail) >= 5 and len({round(xs[k] - math.floor(xs[k]), 4) for k in int_tail}) >= 4:
                            offset_hits.append({
                                "type": "hetero_round_tail_lock",
                                "s1": s1, "c1": c1 + 1, "h1": h1[:40],
                                "s2": s2, "c2": c2 + 1, "h2": h2[:40],
                                "offsets": [round(ys[k] - xs[k], 4) for k in int_tail[:8]],
                                "n_match": len(int_tail),
                                "rows": [common[k] + 1 for k in int_tail[:8]],
                                "x_sample": [round(xs[k], 6) for k in int_tail[:6]],
                                "y_sample": [round(ys[k], 6) for k in int_tail[:6]],
                            })
            # Constant ratio / affine (n >= 6, distinct non-zero)
            if len(common) >= 6:
                nz = [(xs[k], ys[k]) for k in range(len(common)) if abs(xs[k]) > 1e-6 and abs(ys[k]) > 1e-6 and abs(xs[k] - ys[k]) > 1e-5]
                if len(nz) >= 6:
                    x_arr = np.array([a for a, _ in nz])
                    y_arr = np.array([b for _, b in nz])
                    if np.std(x_arr) > 1e-6 and np.std(y_arr) > 1e-6:
                        ratios = y_arr / x_arr
                        mean_r = float(np.mean(ratios))
                        cv_r = float(np.std(ratios) / abs(mean_r)) if abs(mean_r) > 1e-9 else 1.0
                        # Exclude trivial dilution ratios 0.5, 2, 10, 0.1, 100, 0.01, 1000
                        is_trivial_ratio = any(abs(abs(mean_r) - tr) < 1e-5 for tr in (0.001, 0.01, 0.1, 0.2, 0.25, 0.5, 1.0, 2.0, 4.0, 5.0, 10.0, 100.0, 1000.0))
                        if cv_r < 1e-4 and not is_trivial_ratio:
                            ratio_hits.append({
                                "type": "constant_ratio",
                                "s1": s1, "c1": c1 + 1, "h1": h1[:40],
                                "s2": s2, "c2": c2 + 1, "h2": h2[:40],
                                "ratio": round(mean_r, 8),
                                "cv": float(cv_r),
                                "n": len(nz),
                                "x_sample": [round(float(v), 6) for v in x_arr[:6]],
                                "y_sample": [round(float(v), 6) for v in y_arr[:6]],
                            })
                        else:
                            corr = float(np.corrcoef(x_arr, y_arr)[0, 1])
                            if abs(corr) > 0.999995:
                                slope, intercept = np.polyfit(x_arr, y_arr, 1)
                                max_res = float(np.max(np.abs(y_arr - (slope * x_arr + intercept))))
                                if max_res < 1e-4 * float(np.std(y_arr)) and abs(intercept) > 1e-4 and len(set(round(float(v), 4) for v in x_arr)) >= 5:
                                    ratio_hits.append({
                                        "type": "affine_1d",
                                        "s1": s1, "c1": c1 + 1, "h1": h1[:40],
                                        "s2": s2, "c2": c2 + 1, "h2": h2[:40],
                                        "slope": round(float(slope), 8),
                                        "intercept": round(float(intercept), 8),
                                        "r": round(corr, 8),
                                        "n": len(nz),
                                    })

    if clone_hits:
        findings.append({
            "detector": "exact_block_clone",
            "severity": "CAND_L1",
            "workbook": wb_name,
            "count": len(clone_hits),
            "samples": clone_hits[:6],
        })
    if offset_hits:
        findings.append({
            "detector": "constant_offset_tail_lock",
            "severity": "CAND_L1",
            "workbook": wb_name,
            "count": len(offset_hits),
            "samples": offset_hits[:6],
        })
    if ratio_hits:
        findings.append({
            "detector": "constant_ratio_affine",
            "severity": "CAND_L1",
            "workbook": wb_name,
            "count": len(ratio_hits),
            "samples": ratio_hits[:6],
        })

    return {
        "workbook": wb_name,
        "path": path,
        "n_sheets": len(sheets),
        "total_formulas": total_formulas,
        "core_meta": meta,
        "comments_count": len(comments),
        "findings": findings,
        "high_dp_fingerprint": len(all_numeric_cells),
        "sample_set": list(all_numeric_cells)[:500],
    }


def scan_xml_closed_form_and_iclac(xml_path):
    """ICLAC v14 Table-1 + closed-form effect_outside_ci / reversed_ci / fraction_pct_mismatch."""
    if not xml_path or not os.path.exists(xml_path):
        return {"iclac": [], "closed_form": []}
    try:
        raw = open(xml_path, encoding="utf-8", errors="ignore").read()
        # Focus on body text to avoid reference-list false positives!
        m_body = re.search(r"<body[^>]*>(.*?)</body>", raw, re.S | re.I)
        body = m_body.group(1) if m_body else raw
        plain = re.sub(r"<[^>]+>", " ", body)
        plain = re.sub(r"\s+", " ", plain)
    except Exception:
        return {"iclac": [], "closed_form": []}

    iclac_hits = []
    for label, rx in ICLAC_TABLE1:
        matches = list(rx.finditer(plain))
        if matches:
            snip = plain[max(0, matches[0].start() - 60) : matches[0].end() + 80]
            iclac_hits.append({"alias": label, "mentions": len(matches), "snippet": snip[:180]})

    cf_hits = []
    # effect_outside_ci: OR/HR/RR = x (95% CI: lo-hi)
    for m in re.finditer(r"\b(OR|HR|RR|aOR|aHR)\s*=\s*(\d+\.\d+)\s*[,;]?\s*(?:\(|\[)?\s*95%\s*CI\s*[:=]?\s*(\d+\.\d+)\s*(?:-|–|—|to|,)\s*(\d+\.\d+)", plain, re.I):
        kind, est, lo, hi = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))
        if lo > hi:
            cf_hits.append({"rule": "reversed_ci", "match": m.group(0)[:120]})
        elif lo > 0 and hi > lo and (est < lo - 1e-4 or est > hi + 1e-4):
            cf_hits.append({"rule": "effect_outside_ci", "match": m.group(0)[:120]})

    # fraction_pct_mismatch: X/Y (Z%)
    for m in re.finditer(r"\b(\d+)\s*/\s*(\d+)\s*\(\s*(\d+\.\d+)\s*%\s*\)", plain):
        num, den, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if 10 <= den <= 50000 and num <= den:
            true_pct = 100.0 * num / den
            if abs(true_pct - pct) >= 2.0:
                cf_hits.append({"rule": "fraction_pct_mismatch", "num": num, "den": den, "reported_pct": pct, "true_pct": round(true_pct, 2)})

    return {"iclac": iclac_hits, "closed_form": cf_hits[:10]}


def audit_paper(hub_id, paper):
    wb_results = []
    for wp in paper.get("workbooks", []):
        try:
            wb_results.append(scan_workbook(wp))
        except Exception as e:
            wb_results.append({"workbook": os.path.basename(wp), "error": str(e), "findings": []})

    # Double-upload diff check across >=2 workbooks in same paper
    du_hits = []
    valid_sets = [(w["workbook"], set(w.get("sample_set", []))) for w in wb_results if len(w.get("sample_set", [])) >= 20]
    for i in range(len(valid_sets)):
        for j in range(i + 1, len(valid_sets)):
            n1, s1 = valid_sets[i]
            n2, s2 = valid_sets[j]
            inter = len(s1 & s2)
            denom = min(len(s1), len(s2))
            if denom >= 20 and 0.50 <= inter / denom < 0.995:
                du_hits.append({"wb1": n1, "wb2": n2, "shared": inter, "min_size": denom, "overlap_pct": round(100.0 * inter / denom, 1)})

    # Strip sample_set before saving
    for w in wb_results:
        w.pop("sample_set", None)

    xml_res = scan_xml_closed_form_and_iclac(paper.get("xml_path", ""))
    all_findings = []
    for w in wb_results:
        all_findings.extend(w.get("findings", []))

    return {
        "hub_id": hub_id,
        "doi": paper.get("doi", ""),
        "pmid": paper.get("pmid", ""),
        "pmcid": paper.get("pmcid", ""),
        "year": paper.get("year", ""),
        "journal": paper.get("journal", ""),
        "title": paper.get("title", ""),
        "pi_name": paper.get("pi_name", ""),
        "author_role": paper.get("author_role", ""),
        "n_workbooks": len(wb_results),
        "n_cand_findings": len(all_findings),
        "double_upload_diffs": du_hits,
        "workbooks": wb_results,
        "xml_audit": xml_res,
    }


def main():
    man = json.load(open(MANIFEST, encoding="utf-8"))
    tasks = []
    for h in man["hubs"]:
        for p in h["papers"]:
            tasks.append((h["hub_id"], p))
    print(f"[SCAN] Auditing {len(tasks)} papers with max_workers={MAX_WORKERS}...", flush=True)

    results = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(audit_paper, hid, p) for hid, p in tasks]
        for idx, fut in enumerate(as_completed(futs), 1):
            try:
                res = fut.result()
                results.append(res)
                if res["n_cand_findings"] > 0 or res["xml_audit"]["iclac"] or res["double_upload_diffs"]:
                    print(
                        f"  [{idx}/{len(tasks)}] FLAG {res['hub_id']} | {res['doi']} | "
                        f"cand={res['n_cand_findings']} iclac={len(res['xml_audit']['iclac'])} du={len(res['double_upload_diffs'])}",
                        flush=True,
                    )
            except Exception as e:
                print(f"  [{idx}/{len(tasks)}] ERR: {e}", flush=True)

    out = {
        "cluster_id": "C163",
        "scanned_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_papers": len(results),
        "results": results,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"[DONE] Scanned {len(results)} papers in {out['elapsed_sec']}s -> {OUT_JSON}", flush=True)


if __name__ == "__main__":
    main()

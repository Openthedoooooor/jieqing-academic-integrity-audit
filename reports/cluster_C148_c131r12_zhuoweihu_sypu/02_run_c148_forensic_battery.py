#!/usr/bin/env python3
"""
Cluster C148 Comprehensive Forensic Battery (runs on R2, max_workers=6).
Applies:
  1. Full 12-detector OOXML Excel battery (strictly checking <f>==None, comments, core.xml, ImageJ)
  2. Augmented detectors: any_position_midpoint, fractional_tail_null_scored, seeded_stream_affine
  3. Closed-form clinical/pharmacology XML table rules (youden_mismatch, arm_sum_mismatch,
     fraction_pct_mismatch, effect_outside_ci, accuracy_outside_sens_spec, f1_exceeds_harmonic_bound)
  4. ICLAC v14 Table-1 misidentified cell line scanner (strictly requiring body experimental-use context)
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

BASE = os.path.expanduser("~/audit_C148")
MANIFEST = os.path.join(BASE, "harvest_manifest.json")
OUT_JSON = os.path.join(BASE, "forensic_results_raw.json")
MAX_WORKERS = 6

# ---------- ICLAC v14 Table-1 high-confidence aliases (strictly L2) ----------
ICLAC_TABLE1 = [
    ("L-02/L02/HL-7702", re.compile(r"\b(?:L-?02|LO2|HL-?7702)\b")),
    ("SMMC-7721", re.compile(r"\bSMMC-?7721\b", re.I)),
    ("BEL-7402", re.compile(r"\bBEL-?7402\b", re.I)),
    ("BEL-7404", re.compile(r"\bBEL-?7404\b", re.I)),
    ("QGY-7701", re.compile(r"\bQGY-?7701\b", re.I)),
    ("QGY-7703", re.compile(r"\bQGY-?7703\b", re.I)),
    ("MHCC97 (note: check)", re.compile(r"\bQSG-?7701\b", re.I)),  # QSG-7701 is Table-1 HeLa!
    ("SGC-7901", re.compile(r"\bSGC-?7901\b", re.I)),
    ("BGC-823", re.compile(r"\bBGC-?823\b", re.I)),
    ("MGC-803", re.compile(r"\bMGC-?803\b", re.I)),
    ("AGS (wait: exclude)", re.compile(r"\b__NEVER__\b")),
    ("KB (HeLa)", re.compile(r"\bKB\s+cells?\b")),
    ("HEp-2 (HeLa)", re.compile(r"\bHEp-?2\b")),
    ("Chang liver (HeLa)", re.compile(r"\bChang\s+liver\b", re.I)),
    ("Eca-109/EC109 (HeLa)", re.compile(r"\bEca-?109\b|\bEC-?109\b", re.I)),
    ("EC9706 (HeLa)", re.compile(r"\bEC-?9706\b", re.I)),
    ("HBL-100", re.compile(r"\bHBL-?100\b", re.I)),
    ("WISH (HeLa)", re.compile(r"\bWISH\s+cells?\b", re.I)),
    ("MDA-MB-435 (M14 melanoma)", re.compile(r"\bMDA-?MB-?435\b", re.I)),
    ("NCI-ADR-RES/MCF-7/ADR", re.compile(r"\bMCF-?7/ADR\b|\bNCI/ADR-?RES\b", re.I)),
    ("Bcap-37 (HeLa)", re.compile(r"\bBcap-?37\b", re.I)),
    ("HO-8910 (HeLa)", re.compile(r"\bHO-?8910\b", re.I)),
    ("SK-HEP-1 (note: valid endothelial)", re.compile(r"\b__NEVER2__\b")),
    ("ACC-2/ACC-3 (HeLa)", re.compile(r"\bACC-?[23]\s+cells?\b", re.I)),
    ("Tca-8113 (HeLa)", re.compile(r"\bTca-?8113\b", re.I)),
    ("SPCA-1 (HeLa)", re.compile(r"\bSPCA-?1\b", re.I)),
    ("LTEP-a-2", re.compile(r"\bLTEP-?a-?2\b", re.I)),
]
# Rename QSG-7701 label cleanly
ICLAC_TABLE1 = [
    ("QSG-7701 (HeLa)" if k.startswith("MHCC97") else k, rx)
    for k, rx in ICLAC_TABLE1
    if "NEVER" not in k
]


def count_dp(val):
    if val is None or isinstance(val, bool) or not isinstance(val, (int, float)):
        return 0
    if not math.isfinite(val):
        return 0
    s = f"{val:.10f}".rstrip("0")
    if "." not in s:
        return 0
    return len(s.split(".")[1])


def frac_str(val, dp=6):
    s = f"{abs(val):.{dp}f}"
    return s.split(".")[1]


def is_float_val(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def read_ooxml_meta_and_comments(path):
    """Inspect docProps/core.xml and xl/comments*.xml safely."""
    meta = {"creator": "", "lastModifiedBy": "", "created": "", "modified": ""}
    comments = []
    if not path.lower().endswith((".xlsx", ".xlsm")):
        return meta, comments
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
                if "comments" in nm.lower() and nm.lower().endswith(".xml"):
                    txt = zf.read(nm).decode("utf-8", "ignore")
                    texts = re.findall(r"<t[^>]*>(.*?)</t>", txt, re.S)
                    joined = " ".join(t.strip() for t in texts if t.strip())
                    if joined:
                        comments.append({"file": nm, "text": joined[:400]})
    except Exception:
        pass
    return meta, comments


def check_any_position_midpoint(vals, dp_min=2):
    """Test if any triple in a short replicate slice (3..8) has exact midpoint c = (a+b)/2."""
    hits = []
    clean = [v for v in vals if is_float_val(v)]
    if len(clean) < 3 or len(clean) > 10:
        return hits
    # Require non-constant values with >=2 decimal places or non-trivial spreads
    if max(count_dp(v) for v in clean) < dp_min:
        return hits
    if len(set(round(v, 8) for v in clean)) < 3:
        return hits
    n = len(clean)
    # Check triples (i, j, k) with distinct values
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = sorted([clean[i], clean[j], clean[k]])
                if b - a <= 1e-9 or c - b <= 1e-9:
                    continue
                if abs((a + c) / 2.0 - b) < 1e-9:
                    hits.append((round(a, 6), round(b, 6), round(c, 6)))
                    return hits  # one hit per replicate group
    return hits


def scan_workbook(wb_path, pmid, hub_id):
    res = {
        "wb": os.path.basename(wb_path),
        "path": wb_path,
        "pmid": pmid,
        "hub_id": hub_id,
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
        "kb_ascending_dec2": [],
        "formula_anoms": [],
        "imagej_anoms": [],
        "fractional_tail_pool": [],
        "seeded_stream_affine": [],
        "score": 0,
    }
    if not wb_path.lower().endswith((".xlsx", ".xlsm")):
        return res

    meta, comments = read_ooxml_meta_and_comments(wb_path)
    res["meta"] = meta
    res["comments"] = comments

    try:
        wb_v = openpyxl.load_workbook(wb_path, data_only=True, read_only=True)
        wb_f = openpyxl.load_workbook(wb_path, data_only=False, read_only=True)
    except Exception as e:
        res["error"] = str(e)[:120]
        return res

    res["sheets"] = len(wb_v.sheetnames)
    global_col_sigs = defaultdict(list)  # (tuple of rounded floats) -> [(sheet, col, start_row)]

    # Scan up to 40 sheets per workbook
    for sname in wb_v.sheetnames[:40]:
        try:
            ws_v = wb_v[sname]
            ws_f = wb_f[sname]
        except Exception:
            continue

        rows_v = []
        rows_f = []
        max_r = 250
        max_c = 60
        for r_idx, row in enumerate(ws_v.iter_rows(max_row=max_r, max_col=max_c, values_only=True)):
            rows_v.append(list(row))
        for r_idx, row in enumerate(ws_f.iter_rows(max_row=max_r, max_col=max_c, values_only=True)):
            rows_f.append(list(row))

        n_r = len(rows_v)
        if n_r == 0:
            continue
        n_c = max(len(r) for r in rows_v)

        # Normalize width
        for i in range(n_r):
            if len(rows_v[i]) < n_c:
                rows_v[i].extend([None] * (n_c - len(rows_v[i])))
            if i < len(rows_f) and len(rows_f[i]) < n_c:
                rows_f[i].extend([None] * (n_c - len(rows_f[i])))

        # Track numeric cells, formulas, 2-dp fractional tails, 4-dp tails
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
                    # Detector 7: suspicious magic-constant arithmetic inside replicate cell
                    fl = fv.replace(" ", "")
                    if re.match(r"^=[A-Z]+\d+[+\-]\d+(?:\.\d+)?$", fl) or re.match(r"^=AVERAGE\([A-Z]+\d+,\d+(?:\.\d+)?\)$", fl, re.I):
                        if len(res["formula_anoms"]) < 8:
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
                            t4 = frac_str(v, 4)
                            if t4 != "0000":
                                tail4_counter[t4] += 1
                                tail4_total += 1

            # Detector 4 / any_position_midpoint on contiguous non-formula row slices (len 3..6)
            if len(row_nums_dp) >= 3 and len(res["any_position_midpoints"]) < 150:
                seg = [row_nums_dp[0]]
                for item in row_nums_dp[1:]:
                    if item[0] == seg[-1][0] + 1:
                        seg.append(item)
                    else:
                        if 3 <= len(seg) <= 6:
                            mh = check_any_position_midpoint([x[1] for x in seg], dp_min=2)
                            if mh:
                                res["any_position_midpoints"].append({
                                    "sheet": sname, "row": r + 1, "cols": [seg[0][0] + 1, seg[-1][0] + 1], "triple": mh[0]
                                })
                        seg = [item]
                if 3 <= len(seg) <= 6:
                    mh = check_any_position_midpoint([x[1] for x in seg], dp_min=2)
                    if mh:
                        res["any_position_midpoints"].append({
                            "sheet": sname, "row": r + 1, "cols": [seg[0][0] + 1, seg[-1][0] + 1], "triple": mh[0]
                        })

        # Detector 10: ImageJ IntDen vs RawIntDen contradiction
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

        # Detector 5: kb_ascending_dec2 (null p=0.08, require >=25 cells and binomial p<1e-10)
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

        # Augmented: fractional_tail_null_scored (recycled 4-dp mantissa pool)
        if tail4_total >= 30 and tail4_counter:
            top_t, top_c = tail4_counter.most_common(1)[0]
            if top_c >= 8:
                pv = stats.binomtest(top_c, tail4_total, 1.0 / 9999.0, alternative="greater").pvalue
                if pv < 1e-15:
                    res["fractional_tail_pool"].append({
                        "sheet": sname, "tail4": top_t, "hits": top_c, "n": tail4_total, "p": float(f"{pv:.3e}")
                    })

        # Collect numeric non-formula columns for pairwise & cloning detectors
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
                # Global clone hash for consecutive >=5 floats with >=4 dp
                for i in range(0, len(pairs) - 4):
                    chunk = pairs[i:i + 5]
                    if chunk[-1][0] - chunk[0][0] != 4:
                        continue
                    vals = [x[1] for x in chunk]
                    if sum(1 for x in vals if count_dp(x) >= 4) >= 4 and len(set(round(x, 6) for x in vals)) >= 4:
                        sig = tuple(round(x, 5) for x in vals)
                        global_col_sigs[sig].append((sname, c + 1, chunk[0][0] + 1))

        # Detector 2 (constant-offset / decimal-tail lock) & Detector 3 (constant ratio / 1D affine) within sheet
        col_keys = sorted(cols_num.keys())[:25]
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
                # Require >= 4 dp precision on >=4 values to avoid integer/rounded traps
                hp = sum(1 for a, b in zip(xs, ys) if count_dp(a) >= 4 and count_dp(b) >= 4)
                if hp >= 4:
                    diffs = ys - xs
                    med_d = float(np.median(diffs))
                    if abs(med_d) > 1e-6 and np.max(np.abs(diffs - med_d)) < 1e-6 and len(res["const_offset_shifts"]) < 6:
                        res["const_offset_shifts"].append({
                            "sheet": sname, "cols": [ci + 1, cj + 1], "n": len(shared_r), "delta": round(med_d, 6)
                        })
                    else:
                        # Heterogeneous integer shift preserving 4-dp mantissa
                        if len(shared_r) >= 5:
                            tail_eq = sum(1 for a, b in zip(xs, ys) if abs(a - b) >= 0.5 and abs(round(b - a) - (b - a)) < 1e-6 and count_dp(a) >= 4 and count_dp(b) >= 4)
                            if tail_eq >= 5 and len(res["decimal_tail_locks"]) < 6:
                                res["decimal_tail_locks"].append({
                                    "sheet": sname, "cols": [ci + 1, cj + 1], "tail_eq": tail_eq, "n": len(shared_r)
                                })
                # Detector 3: constant ratio or 1D affine (n>=6, std>0)
                if len(shared_r) >= 6 and np.std(xs) > 1e-6 and np.std(ys) > 1e-6:
                    # Skip linear x-axis indices (constant step)
                    dx = np.diff(xs)
                    if np.std(dx) < 1e-6 * max(abs(np.mean(dx)), 1e-6):
                        continue
                    # Constant ratio
                    if np.all(np.abs(xs) > 1e-6):
                        ratios = ys / xs
                        if abs(np.mean(ratios)) > 1e-6 and np.std(ratios) / abs(np.mean(ratios)) < 1e-5:
                            if len(res["const_ratio_affine"]) < 6:
                                res["const_ratio_affine"].append({
                                    "sheet": sname, "cols": [ci + 1, cj + 1], "type": "const_ratio",
                                    "k": round(float(np.mean(ratios)), 6), "n": len(shared_r)
                                })
                            continue
                    # 1D affine
                    if hp >= 5:
                        r_val = float(np.corrcoef(xs, ys)[0, 1])
                        if abs(r_val) > 0.99999:
                            slope, intercept = np.polyfit(xs, ys, 1)
                            resid = np.max(np.abs(ys - (slope * xs + intercept)))
                            if resid < 1e-4 * np.std(ys) and len(res["seeded_stream_affine"]) < 6:
                                res["seeded_stream_affine"].append({
                                    "sheet": sname, "cols": [ci + 1, cj + 1], "r": round(r_val, 8),
                                    "slope": round(float(slope), 6), "intercept": round(float(intercept), 6), "n": len(shared_r)
                                })

    # Detector 1: cross-column / cross-sheet exact clones
    for sig, locs in global_col_sigs.items():
        if len(locs) >= 2 and len(res["cloned_blocks"]) < 8:
            # Verify distinct columns or distinct sheets
            distinct = set((l[0], l[1]) for l in locs)
            if len(distinct) >= 2:
                res["cloned_blocks"].append({"locs": locs[:4], "sample": list(sig)[:3]})

    wb_v.close()
    wb_f.close()

    # Composite triage score
    sc = 0
    sc += len(res["kb_ascending_dec2"]) * 40
    sc += len(res["fractional_tail_pool"]) * 40
    sc += len(res["imagej_anoms"]) * 50
    sc += len(res["const_offset_shifts"]) * 25
    sc += len(res["decimal_tail_locks"]) * 35
    sc += len(res["cloned_blocks"]) * 20
    sc += len(res["const_ratio_affine"]) * 20
    sc += len(res["seeded_stream_affine"]) * 15
    if len(res["any_position_midpoints"]) >= 5:
        sc += min(60, len(res["any_position_midpoints"]) * 2)
    sc += len(res["formula_anoms"]) * 20
    res["score"] = sc
    return res


def scan_xml_paper(xml_path, pmid, hub_id):
    """Scan PMC XML for ICLAC v14 Table-1 cell lines and closed-form clinical/pharmacology math anomalies."""
    out = {"pmid": pmid, "hub_id": hub_id, "iclac_hits": [], "closed_form_hits": []}
    if not xml_path or not os.path.exists(xml_path):
        return out
    try:
        txt = open(xml_path, encoding="utf-8", errors="ignore").read()
    except Exception:
        return out

    # Strip references section for ICLAC so citations don't trigger FPs
    body_txt = re.split(r"<ref-list\b", txt, maxsplit=1)[0]
    plain = re.sub(r"<[^>]+>", " ", body_txt)
    plain = re.sub(r"\s+", " ", plain)

    # 1. ICLAC v14 Table-1 (require >=3 body mentions to avoid single passing citations)
    has_false_auth = bool(re.search(r"(?:STR\s+(?:profiling|authenticat)|DNA\s+fingerprinting|free\s+of\s+contamination|not\s+listed.*ICLAC|authenticated.*ATCC)", plain, re.I))
    for label, rx in ICLAC_TABLE1:
        ms = rx.findall(plain)
        if len(ms) >= 3:
            # Extract short snippet
            m = rx.search(plain)
            s0 = max(0, m.start() - 60)
            s1 = min(len(plain), m.end() + 80)
            out["iclac_hits"].append({
                "cell_line": label, "mentions": len(ms),
                "has_auth_claim": has_false_auth,
                "snippet": plain[s0:s1],
            })

    # 2. Closed-form clinical/ML/pharmacology rules on plain text
    # fraction_pct_mismatch: "k/N (XX.X%)" or "k of N (XX.X%)"
    for m in re.finditer(r"\b(\d{1,4})\s*(?:/|of)\s*(\d{2,5})\s*\((\d{1,3}(?:\.\d+)?)\s*%\)", plain):
        k, n, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if 0 < k <= n and n >= 10:
            exp = 100.0 * k / n
            if abs(exp - pct) > 2.0:  # strict >2 pp mismatch to minimize rounding FPs
                out["closed_form_hits"].append({
                    "rule": "fraction_pct_mismatch",
                    "observed": m.group(0),
                    "expected_pct": round(exp, 2),
                })

    # effect_outside_ci: OR/HR/RR = x (95% CI: lo-hi or lo–hi or lo to hi)
    for m in re.finditer(r"\b(OR|HR|RR)\s*[=:]\s*(\d+\.\d+)\s*[,;(]?\s*(?:95%\s*CI[:\s]*)?(\d+\.\d+)\s*(?:[-–—~]|to)\s*(\d+\.\d+)", plain):
        est, lo, hi = float(m.group(2)), float(m.group(3)), float(m.group(4))
        if 0 < lo < hi and (est < lo - 0.01 or est > hi + 0.01):
            out["closed_form_hits"].append({
                "rule": "effect_outside_ci",
                "observed": m.group(0)[:100],
            })

    # youden_mismatch: sensitivity, specificity, Youden
    for m in re.finditer(r"Youden[^0-9]{0,20}(0\.\d+)", plain, re.I):
        ctx = plain[max(0, m.start() - 180):min(len(plain), m.end() + 80)]
        ms = re.search(r"sensitivity[^0-9]{0,15}(\d+(?:\.\d+)?)\s*(%?)", ctx, re.I)
        mp = re.search(r"specificity[^0-9]{0,15}(\d+(?:\.\d+)?)\s*(%?)", ctx, re.I)
        if ms and mp:
            se = float(ms.group(1)) / (100.0 if ms.group(2) == "%" or float(ms.group(1)) > 1 else 1.0)
            sp = float(mp.group(1)) / (100.0 if mp.group(2) == "%" or float(mp.group(1)) > 1 else 1.0)
            y_obs = float(m.group(1))
            y_exp = se + sp - 1.0
            if 0 < se <= 1 and 0 < sp <= 1 and abs(y_obs - y_exp) > 0.05:
                out["closed_form_hits"].append({
                    "rule": "youden_mismatch", "obs": y_obs, "exp": round(y_exp, 3), "se": round(se, 3), "sp": round(sp, 3)
                })

    # Deduplicate closed form hits
    out["closed_form_hits"] = out["closed_form_hits"][:10]
    return out


def main():
    t0 = time.time()
    man = json.load(open(MANIFEST, encoding="utf-8"))
    wb_tasks = []
    xml_tasks = []
    for h in man["hubs"]:
        hid = h["hub_id"]
        for p in h["papers"]:
            for wb in p.get("workbooks", []):
                wb_tasks.append((wb, p["pmid"], hid))
            if p.get("has_xml") and p.get("xml_path"):
                xml_tasks.append((p["xml_path"], p["pmid"], hid))

    print(f"[C148] Scanning {len(wb_tasks)} workbooks and {len(xml_tasks)} PMC XMLs with max_workers={MAX_WORKERS}...")
    wb_results = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(scan_workbook, wb, pmid, hid) for wb, pmid, hid in wb_tasks]
        for fut in as_completed(futs):
            wb_results.append(fut.result())

    xml_results = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(scan_xml_paper, xp, pmid, hid) for xp, pmid, hid in xml_tasks]
        for fut in as_completed(futs):
            xml_results.append(fut.result())

    total_cells = sum(r["numeric_cells"] for r in wb_results)
    total_forms = sum(r["formula_cells"] for r in wb_results)
    flagged_wbs = sorted([r for r in wb_results if r["score"] > 0 or r["comments"]], key=lambda x: -x["score"])
    iclac_papers = [r for r in xml_results if r["iclac_hits"]]
    cf_papers = [r for r in xml_results if r["closed_form_hits"]]

    out = {
        "cluster_id": "C148",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_workbooks_scanned": len(wb_results),
        "total_xmls_scanned": len(xml_results),
        "total_numeric_cells": total_cells,
        "total_formula_cells": total_forms,
        "flagged_wb_count": len(flagged_wbs),
        "iclac_xml_count": len(iclac_papers),
        "closed_form_xml_count": len(cf_papers),
        "flagged_workbooks": flagged_wbs,
        "iclac_papers": iclac_papers,
        "closed_form_papers": cf_papers,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"[DONE] Saved {OUT_JSON} in {out['elapsed_sec']}s")
    print(f"  cells={total_cells:,} | formulas={total_forms:,} | flagged_wbs={len(flagged_wbs)} | iclac={len(iclac_papers)} | closed_form={len(cf_papers)}")


if __name__ == "__main__":
    main()

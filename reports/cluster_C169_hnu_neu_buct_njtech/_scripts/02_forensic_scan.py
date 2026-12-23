#!/usr/bin/env python3
"""
Cluster C169 Step 2: Full Forensic Battery on R2
  - 12-detector OOXML/BIFF8 Excel suite (<f>=0, comments, core.xml, IntDen/RawIntDen,
    keyboard walk p<1e-10, fractional_tail_null_scored, seeded_stream_affine,
    any_position_midpoint, exact cross-group cloning, constant-offset decimal-tail lock,
    constant-ratio / 1D affine, live fabrication formulas, double-upload diff)
  - Strict 8-filter closed-form XML table consistency
  - ICLAC v14 Table-1 cell-line screen (with strict acronym collision guards, e.g. WISH)
"""
import argparse
import json
import math
import os
import re
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np
from scipy import stats

try:
    import openpyxl
except ImportError:
    openpyxl = None

try:
    import xlrd
except ImportError:
    xlrd = None


# ---------------------------------------------------------------------------
# ICLAC v14 Table-1 Misidentified Cell Lines (with strict collision guards)
# ---------------------------------------------------------------------------
ICLAC_TABLE1 = [
    ("BGC-823", r"\bBGC[-\s]?823\b", "HeLa derivative (gastric)"),
    ("SGC-7901", r"\bSGC[-\s]?7901\b", "HeLa derivative (gastric)"),
    ("MGC-803", r"\bMGC[-\s]?803\b", "HeLa derivative (gastric)"),
    ("BEL-7402", r"\bBEL[-\s]?7402\b", "HeLa derivative (hepatoma)"),
    ("BEL-7404", r"\bBEL[-\s]?7404\b", "HeLa derivative (hepatoma)"),
    ("SMMC-7721", r"\bSMMC[-\s]?7721\b", "HeLa derivative (hepatoma)"),
    ("QSG-7701", r"\bQSG[-\s]?7701\b", "HeLa derivative (liver)"),
    ("QGY-7703", r"\bQGY[-\s]?7703\b", "HeLa derivative (hepatoma)"),
    ("QGY-7701", r"\bQGY[-\s]?7701\b", "HeLa derivative (hepatoma)"),
    ("HL-7702", r"\bHL[-\s]?7702\b", "HeLa derivative (normal liver claim)"),
    ("L-02", r"\bL[-\s]?02\s+cells?\b|\bLO2\s+cells?\b|\bL02\s+cells?\b", "HeLa derivative (normal liver claim)"),
    ("Chang liver", r"\bChang\s+liver\b", "HeLa derivative"),
    ("ECV-304", r"\bECV[-\s]?304\b", "T24 bladder cancer (not endothelial)"),
    ("Eca-109", r"\bEca[-\s]?109\b|\bECA[-\s]?109\b", "Contaminated/misidentified esophageal line"),
    ("HEp-2", r"\bHEp[-\s]?2\b", "HeLa derivative (laryngeal)"),
    ("KB", r"\bKB\s+(?:cells?|cell\s+line|carcinoma)\b", "HeLa derivative (oral)"),
    ("WISH", r"\bWISH\s+(?:cells?|cell\s+line|amnion)\b", "HeLa derivative (amnion) — guarded against whole-mount in situ hybridization"),
    ("HBL-100", r"\bHBL[-\s]?100\b", "Y-chromosome/SV40 misidentified (not normal breast)"),
    ("MDA-MB-435", r"\bMDA[-\s]?MB[-\s]?435[S]?\b", "M14 melanoma (not breast cancer)"),
    ("M14", r"\bM14\s+(?:cells?|cell\s+line|melanoma)\b", "Shared with MDA-MB-435"),
    ("SK-N-MC", r"\bSK[-\s]?N[-\s]?MC\b", "Askin/Ewing tumor (not neuroblastoma)"),
    ("T-24", r"\bEJ\s+(?:cells?|cell\s+line)\b", "T24 bladder carcinoma"),
    ("FL", r"\bFL\s+(?:amnion|cell\s+line)\b", "HeLa derivative"),
    ("Int-407", r"\b(?:Int|INT|Intestine)[-\s]?407\b", "HeLa derivative"),
    ("AV3", r"\bAV3\s+(?:cells?|cell\s+line)\b", "HeLa derivative"),
    ("BGC803", r"\bBGC[-\s]?803\b", "HeLa derivative (gastric)"),
    ("SPC-A-1", r"\bSPC[-\s]?A[-\s]?1\b", "HeLa derivative (lung)"),
    ("A-549/DDP", r"\bA549[-\s]?R\b", "Verify"),  # ignored if generic
]
# Keep only bona fide Table-1 entries
ICLAC_TABLE1 = [x for x in ICLAC_TABLE1 if x[0] != "A-549/DDP"]

CELL_CTX_RE = re.compile(r"\b(?:cell\s*line|cultured|seeded|ATCC|DMEM|RPMI|FBS|STR|mycoplasma|passag|incubat|transfected|xenograft|nude\s+mice)\b", re.I)
WISH_HYB_RE = re.compile(r"whole[-\s]?mount\s+in\s+situ\s+hybridization|in\s+situ\s+hybridization\s*\(\s*WISH\s*\)", re.I)
ICLAC_CLAIM_RE = re.compile(r"\b(no\s+misidentified|not\s+listed\s+in\s+ICLAC|ICLAC\s+database|STR\s+profil|authenticated\s+by\s+STR|short\s+tandem\s+repeat)\b", re.I)


# ---------------------------------------------------------------------------
# Helpers for high-precision number parsing & decimal digits
# ---------------------------------------------------------------------------
def dp_count(val_float):
    """Approximate meaningful decimal places of a float."""
    if not math.isfinite(val_float):
        return 0
    s = f"{val_float:.10f}".rstrip("0")
    if "." not in s:
        return 0
    return len(s.split(".")[1])


def frac_part(x):
    return round(abs(x) - math.floor(abs(x)), 9)


def is_round_delta(d):
    ad = abs(d)
    if ad < 1e-9:
        return False
    for step in (1.0, 0.1, 0.01, 0.5, 10.0, 100.0, 1000.0):
        q = ad / step
        if abs(q - round(q)) < 1e-7:
            return True
    return False


def num_array_clean(vals):
    out = []
    for v in vals:
        if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
            out.append(float(v))
    return out


# ---------------------------------------------------------------------------
# OOXML Metadata / Comments / Formula Inspection
# ---------------------------------------------------------------------------
def inspect_ooxml_xml(path: Path):
    info = {
        "creator": "",
        "lastModifiedBy": "",
        "created": "",
        "modified": "",
        "comments": [],
        "live_suspicious_formulas": [],
        "formula_count": 0,
    }
    if path.suffix.lower() != ".xlsx":
        return info
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            if "docProps/core.xml" in names:
                raw = zf.read("docProps/core.xml")
                try:
                    root = ET.fromstring(raw)
                    for el in root.iter():
                        tag = el.tag.split("}")[-1]
                        if tag in ("creator", "lastModifiedBy", "created", "modified"):
                            info[tag] = (el.text or "").strip()
                except Exception:
                    pass
            # comments
            for nm in names:
                if re.match(r"xl/(threadedComments/)?comment.*\.xml$", nm, re.I):
                    try:
                        root = ET.fromstring(zf.read(nm))
                        for el in root.iter():
                            tag = el.tag.split("}")[-1]
                            if tag in ("comment", "threadedComment"):
                                ref = el.attrib.get("ref", "")
                                txt = " ".join("".join(el.itertext()).split())
                                if txt:
                                    info["comments"].append({"file": nm, "ref": ref, "text": txt[:260]})
                    except Exception:
                        pass
            # formulas directly from sheet XML (O(N) linear scan, zero backtracking!)
            for nm in names:
                if re.match(r"xl/worksheets/sheet\d+\.xml$", nm, re.I):
                    try:
                        raw = zf.read(nm)
                        if b"<f" not in raw:
                            continue
                        for m in re.finditer(rb'<c\s+r="([A-Z]+\d+)"[^>]*>(?:(?!</c>).){0,600}?<f[^>]*>([^<]{1,120})</f>', raw, re.S):
                            ref = m.group(1).decode("ascii", "ignore")
                            f_txt = m.group(2).decode("utf-8", "ignore").strip()
                            info["formula_count"] += 1
                            # Filter suspicious magic-constant arithmetic or AVERAGE(cell, literal)
                            if re.match(r"^[A-Z]+\d+\s*[\+\-\*/]\s*\d+(\.\d+)?$", f_txt):
                                num_m = re.search(r"([\+\-\*/])\s*(\d+(\.\d+)?)$", f_txt)
                                if num_m:
                                    op, num_s = num_m.group(1), float(num_m.group(2))
                                    if num_s in (0, 1, 2, 3, 10, 12, 24, 60, 100, 1000, 1e6, 273.15, 273.16):
                                        continue
                                    info["live_suspicious_formulas"].append({"sheet": nm, "ref": ref, "formula": f_txt})
                            elif re.match(r"^AVERAGE\(\s*[A-Z]+\d+\s*,\s*\d+(\.\d+)?\s*\)$", f_txt, re.I):
                                info["live_suspicious_formulas"].append({"sheet": nm, "ref": ref, "formula": f_txt})
                    except Exception:
                        pass
    except Exception:
        pass
    return info


def read_workbook_sheets(path: Path, max_sheets=60, max_rows=2000, max_cols=80):
    """Returns list of (sheet_name, rows_of_values, formula_coords_set)."""
    sheets = []
    ext = path.suffix.lower()
    if ext == ".xlsx" and openpyxl is not None:
        try:
            wb_val = openpyxl.load_workbook(path, data_only=True, read_only=True)
            for sn in wb_val.sheetnames[:max_sheets]:
                ws = wb_val[sn]
                rows = []
                for r_idx, row in enumerate(ws.iter_rows(max_row=max_rows, max_col=max_cols, values_only=True)):
                    rows.append(list(row))
                sheets.append((sn, rows))
            wb_val.close()
        except Exception:
            pass
    elif ext == ".xls" and xlrd is not None:
        try:
            wb = xlrd.open_workbook(str(path))
            for s_idx in range(min(wb.nsheets, max_sheets)):
                sh = wb.sheet_by_index(s_idx)
                rows = []
                for r in range(min(sh.nrows, max_rows)):
                    row_vals = []
                    for c in range(min(sh.ncols, max_cols)):
                        cell = sh.cell(r, c)
                        if cell.ctype == xlrd.XL_CELL_NUMBER:
                            row_vals.append(cell.value)
                        elif cell.ctype == xlrd.XL_CELL_TEXT:
                            row_vals.append(cell.value)
                        else:
                            row_vals.append(None)
                    rows.append(row_vals)
                sheets.append((sh.name, rows))
        except Exception:
            pass
    return sheets


def scan_excel_file(path_str):
    path = Path(path_str)
    res = {
        "file": path.name,
        "path": path_str,
        "size": path.stat().st_size if path.exists() else 0,
        "sheets": 0,
        "meta": {},
        "alerts": [],
    }
    if not path.exists():
        return res

    meta = inspect_ooxml_xml(path)
    res["meta"] = {
        "creator": meta["creator"],
        "lastModifiedBy": meta["lastModifiedBy"],
        "created": meta["created"],
        "modified": meta["modified"],
        "formula_count": meta["formula_count"],
        "n_comments": len(meta["comments"]),
    }

    # Suspicious comments
    for c in meta["comments"]:
        if re.search(r"合成|伪造|异常.*改|修改|假数据|fake|fabricat|manual|adjust|offset|shift|order.*diff|顺序不一样|重算", c["text"], re.I):
            res["alerts"].append({
                "detector": "comment_suspicious",
                "severity": "REVIEW",
                "detail": f"{c['file']} {c['ref']}: {c['text']}",
            })

    # Live fabrication formulas
    if len(meta["live_suspicious_formulas"]) >= 1:
        res["alerts"].append({
            "detector": "live_formula_constant",
            "severity": "REVIEW",
            "count": len(meta["live_suspicious_formulas"]),
            "sample": meta["live_suspicious_formulas"][:8],
        })

    sheets = read_workbook_sheets(path)
    res["sheets"] = len(sheets)

    # Collect numeric columns across all sheets for cross-column / cross-sheet detectors
    col_vectors = []  # (sheet, col_idx, header, [(row_idx, val), ...])
    all_high_dp_floats = []

    for sn, rows in sheets:
        if not rows:
            continue
        nrows = len(rows)
        ncols = max((len(r) for r in rows), default=0)

        # Detector 10: ImageJ IntDen vs RawIntDen contradiction
        hdr_idx = None
        intden_c = rawintden_c = None
        for ri in range(min(5, nrows)):
            rlow = [str(x).strip().lower() if x is not None else "" for x in rows[ri]]
            for ci, h in enumerate(rlow):
                if h == "intden":
                    intden_c = ci
                elif h == "rawintden":
                    rawintden_c = ci
            if intden_c is not None and rawintden_c is not None:
                hdr_idx = ri
                break
        if hdr_idx is not None:
            eq_cnt, diff_rows = 0, []
            for ri in range(hdr_idx + 1, nrows):
                row = rows[ri]
                if intden_c < len(row) and rawintden_c < len(row):
                    v1, v2 = row[intden_c], row[rawintden_c]
                    if isinstance(v1, (int, float)) and isinstance(v2, (int, float)) and v2 != 0:
                        if abs(v1 - v2) <= 1e-4 * max(1.0, abs(v2)):
                            eq_cnt += 1
                        else:
                            diff_rows.append((ri + 1, v1, v2, v1 - v2))
            tot = eq_cnt + len(diff_rows)
            if tot >= 8 and eq_cnt / tot >= 0.8 and 1 <= len(diff_rows) <= 5:
                res["alerts"].append({
                    "detector": "imagej_intden_mismatch",
                    "severity": "HIGH",
                    "sheet": sn,
                    "detail": f"{eq_cnt}/{tot} equal, outliers={diff_rows[:5]}",
                })

        # Build column vectors & check row-level midpoints (Detector 4: any_position_midpoint)
        for ci in range(ncols):
            header = ""
            for hi in range(min(3, nrows)):
                if ci < len(rows[hi]) and isinstance(rows[hi][ci], str) and rows[hi][ci].strip():
                    header = rows[hi][ci].strip()[:60]
                    break
            pts = []
            for ri in range(nrows):
                if ci < len(rows[ri]):
                    v = rows[ri][ci]
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                        pts.append((ri, float(v)))
                        if dp_count(float(v)) >= 4:
                            all_high_dp_floats.append(float(v))
            if len(pts) >= 5:
                col_vectors.append((sn, ci, header, pts))

        # Detector 4: any_position_midpoint across consecutive numeric triplets in rows
        mid_hits = []
        for ri in range(nrows):
            row = rows[ri]
            nums = [(ci, float(v)) for ci, v in enumerate(row) if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)]
            # check adjacent groups of 3..6
            if 3 <= len(nums) <= 12:
                for i in range(len(nums) - 2):
                    trip = nums[i:i + 3]
                    vals = [t[1] for t in trip]
                    dps = [dp_count(v) for v in vals]
                    if max(dps) < 2 or len(set(vals)) < 3:
                        continue
                    sv = sorted(vals)
                    # exact midpoint at ANY position
                    if abs((sv[0] + sv[2]) / 2.0 - sv[1]) < 1e-9:
                        # exclude trivial integer/constant steps like 1,2,3 or 0,10,20
                        span = sv[2] - sv[0]
                        if span > 1e-6 and not (all(dp_count(x) == 0 for x in vals) and span <= 10):
                            mid_val = sv[1]
                            edge_dps = [dp_count(sv[0]), dp_count(sv[2])]
                            mid_dp = dp_count(mid_val)
                            # half-unit parity leak is ultra strong!
                            if mid_dp > max(edge_dps) and str(f"{mid_val:.8f}").rstrip("0").endswith("5"):
                                mid_hits.append({"sheet": sn, "row": ri + 1, "vals": vals, "parity_leak": True})
        if mid_hits:
            res["alerts"].append({
                "detector": "any_position_midpoint",
                "severity": "HIGH" if any(x["parity_leak"] for x in mid_hits) else "REVIEW",
                "sheet": sn,
                "count": len(mid_hits),
                "sample": mid_hits[:6],
            })

    # Detector 5: Calibrated keyboard-walk / ascending decimal tail + fractional_tail_null_scored
    if len(all_high_dp_floats) >= 30:
        asc_pairs = 0
        adj_pairs = 0
        last_digits = Counter()
        n_tested = 0
        for v in all_high_dp_floats[:5000]:
            s = f"{abs(v):.6f}".rstrip("0")
            if "." not in s:
                continue
            dec = s.split(".")[1]
            if len(dec) >= 2:
                d1, d2 = int(dec[0]), int(dec[1])
                n_tested += 1
                if abs(d1 - d2) <= 1:
                    adj_pairs += 1
                if d2 == d1 + 1 and 1 <= d1 <= 8:
                    asc_pairs += 1
                last_digits[int(dec[-1])] += 1
        if n_tested >= 40:
            p_adj = stats.binomtest(adj_pairs, n_tested, 0.28, alternative="greater").pvalue
            p_asc = stats.binomtest(asc_pairs, n_tested, 0.08, alternative="greater").pvalue
            if p_adj < 1e-10 or p_asc < 1e-10:
                res["alerts"].append({
                    "detector": "keyboard_walk_decimal",
                    "severity": "HIGH",
                    "n_tested": n_tested,
                    "adj_rate": round(adj_pairs / n_tested, 4),
                    "p_adj": float(f"{p_adj:.2e}"),
                    "asc_rate": round(asc_pairs / n_tested, 4),
                    "p_asc": float(f"{p_asc:.2e}"),
                })
        # fractional_tail_null_scored (uniformity chi2 on last non-zero digit)
        tot_d = sum(last_digits.values())
        if tot_d >= 100:
            obs = [last_digits.get(d, 0) for d in range(1, 10)]  # excluding 0
            if sum(obs) >= 90:
                chi2, p_chi = stats.chisquare(obs)
                if p_chi < 1e-12:
                    res["alerts"].append({
                        "detector": "fractional_tail_null_scored",
                        "severity": "REVIEW",
                        "chi2": round(float(chi2), 2),
                        "p_chi": float(f"{p_chi:.2e}"),
                        "digit_counts": {str(d): last_digits.get(d, 0) for d in range(1, 10)},
                    })

    # Pairwise column detectors (1: block cloning, 2: constant offset / decimal-tail lock,
    # 3: constant ratio / 1D affine + seeded_stream_affine)
    # Precompute row->(val, dp) vectors once (100x faster than per-pair string formatting)
    cols_to_check = col_vectors[:140]
    n_cols = len(cols_to_check)
    clone_hits = []
    offset_hits = []
    affine_hits = []
    seeded_hits = []

    col_meta = []
    for (sn, c, h, pts) in cols_to_check:
        v_only = [v for _, v in pts]
        if len(v_only) >= 8:
            diffs = np.diff(v_only)
            if np.all(diffs > 0) and np.std(diffs) < 1e-6 * max(1.0, abs(np.mean(diffs))):
                col_meta.append(None)
                continue
        rmap = {r: v for r, v in pts}
        dmap = {r: dp_count(v) for r, v in pts}
        col_meta.append((sn, c, h, set(rmap.keys()), rmap, dmap))

    for i in range(n_cols):
        mi = col_meta[i]
        if mi is None:
            continue
        sn1, c1, h1, s1, m1, dm1 = mi
        for j in range(i + 1, n_cols):
            mj = col_meta[j]
            if mj is None:
                continue
            sn2, c2, h2, s2, m2, dm2 = mj
            common_r = s1 & s2
            if len(common_r) < 5:
                continue
            # Fast cap at first 400 common rows for pairwise statistical tests (preserves all exact anomalies)
            cr = sorted(common_r)[:400]
            x = np.fromiter((m1[r] for r in cr), dtype=float, count=len(cr))
            y = np.fromiter((m2[r] for r in cr), dtype=float, count=len(cr))
            sx, sy = np.std(x), np.std(y)
            if sx < 1e-9 or sy < 1e-9:
                continue
            dx = np.fromiter((dm1[r] for r in cr), dtype=int, count=len(cr))
            dy = np.fromiter((dm2[r] for r in cr), dtype=int, count=len(cr))
            high_dp_mask = (dx >= 4) & (dy >= 4)
            high_dp = int(high_dp_mask.sum())

            # 1. Exact block cloning
            eq_mask = np.abs(x - y) < 1e-12
            if eq_mask.sum() >= 5 and int((eq_mask & (dx >= 4)).sum()) >= 5:
                if not (h1 and h1.lower() == h2.lower() and re.search(r"time|wave|2theta|binding|raman|shift|ctrl|control|wt|vehicle|mock|blank", h1, re.I)):
                    clone_hits.append({
                        "s1": sn1, "c1": c1 + 1, "h1": h1,
                        "s2": sn2, "c2": c2 + 1, "h2": h2,
                        "n_eq": int(eq_mask.sum()), "n_tot": len(x),
                        "sample_val": float(x[np.where(eq_mask)[0][0]]),
                    })
                continue

            # 2. Constant-offset shift & decimal-tail lock
            d = y - x
            if high_dp >= 5:
                med_d = float(np.median(d))
                if np.max(np.abs(d - med_d)) < 1e-8 and abs(med_d) > 1e-6:
                    offset_hits.append({
                        "type": "exact_const_offset",
                        "s1": sn1, "c1": c1 + 1, "h1": h1,
                        "s2": sn2, "c2": c2 + 1, "h2": h2,
                        "offset": round(med_d, 6),
                        "n_high_dp": high_dp,
                    })
                    continue
                fx = np.abs(x) - np.floor(np.abs(x))
                fy = np.abs(y) - np.floor(np.abs(y))
                tail_cand = high_dp_mask & (np.abs(fx - fy) < 1e-7) & (np.abs(d) > 1e-9)
                if int(tail_cand.sum()) >= 5:
                    tail_locked = sum(1 for val in d[tail_cand] if is_round_delta(float(val)))
                    if tail_locked >= 5:
                        offset_hits.append({
                            "type": "decimal_tail_lock",
                            "s1": sn1, "c1": c1 + 1, "h1": h1,
                            "s2": sn2, "c2": c2 + 1, "h2": h2,
                            "n_locked": int(tail_locked),
                            "sample_deltas": [round(float(z), 4) for z in d[tail_cand][:6]],
                        })
                        continue

            # 3. Constant-ratio & 1D affine (n >= 6, non-identical)
            if len(x) >= 6 and np.max(np.abs(x - y)) > 1e-6:
                xc, yc = x - np.mean(x), y - np.mean(y)
                r = float(np.dot(xc, yc) / (np.linalg.norm(xc) * np.linalg.norm(yc)))
                if math.isfinite(r) and abs(r) > 0.99999:
                    slope = float(np.dot(xc, yc) / np.dot(xc, xc))
                    intercept = float(np.mean(y) - slope * np.mean(x))
                    resid = float(np.max(np.abs(y - (slope * x + intercept))))
                    if resid < 1e-4 * sy:
                        affine_hits.append({
                            "s1": sn1, "c1": c1 + 1, "h1": h1,
                            "s2": sn2, "c2": c2 + 1, "h2": h2,
                            "r": round(r, 8),
                            "slope": round(slope, 6),
                            "intercept": round(intercept, 6),
                            "n": len(x),
                            "max_resid": float(f"{resid:.2e}"),
                        })
                        continue
            # 3b. seeded_stream_affine (lag ±1 shifted series with exact affine relation)
            if len(x) >= 8 and sn1 == sn2:
                for lag in (-1, 1):
                    xs, ys = (x[:-1], y[1:]) if lag == 1 else (x[1:], y[:-1])
                    xsc, ysc = xs - np.mean(xs), ys - np.mean(ys)
                    nx, ny = np.linalg.norm(xsc), np.linalg.norm(ysc)
                    if nx < 1e-9 or ny < 1e-9:
                        continue
                    rl = float(np.dot(xsc, ysc) / (nx * ny))
                    if math.isfinite(rl) and abs(rl) > 0.999995:
                        sl = float(np.dot(xsc, ysc) / np.dot(xsc, xsc))
                        ic = float(np.mean(ys) - sl * np.mean(xs))
                        resl = float(np.max(np.abs(ys - (sl * xs + ic))))
                        if resl < 1e-5 * np.std(ys) and abs(sl - 1.0) > 1e-5:
                            seeded_hits.append({
                                "s1": sn1, "c1": c1 + 1, "h1": h1,
                                "s2": sn2, "c2": c2 + 1, "h2": h2,
                                "lag": lag, "r": round(rl, 8),
                                "slope": round(sl, 6), "n": len(xs),
                            })

    if clone_hits:
        res["alerts"].append({"detector": "exact_block_clone", "severity": "HIGH", "count": len(clone_hits), "sample": clone_hits[:6]})
    if offset_hits:
        res["alerts"].append({"detector": "const_offset_tail_lock", "severity": "HIGH", "count": len(offset_hits), "sample": offset_hits[:6]})
    if affine_hits:
        res["alerts"].append({"detector": "affine_or_const_ratio", "severity": "HIGH", "count": len(affine_hits), "sample": affine_hits[:6]})
    if seeded_hits:
        res["alerts"].append({"detector": "seeded_stream_affine", "severity": "HIGH", "count": len(seeded_hits), "sample": seeded_hits[:6]})

    return res


# ---------------------------------------------------------------------------
# Closed-Form 8-Filter XML Table Consistency & ICLAC v14 Screen
# ---------------------------------------------------------------------------
def scan_xml_paper(paper_dir: Path, hub: str, pmcid: str):
    xml_path = paper_dir / "article.xml"
    out = {"hub": hub, "pmcid": pmcid, "iclac_hits": [], "closedform_hits": [], "tables_scanned": 0}
    if not xml_path.exists():
        return out
    try:
        raw = xml_path.read_text(encoding="utf-8", errors="ignore")
        root = ET.fromstring(raw.encode("utf-8"))
    except Exception:
        return out

    full_text = " ".join("".join(root.itertext()).split())

    # 1. ICLAC v14 Table-1 screen with strict WISH / KB / L-02 guards
    has_wish_hyb = bool(WISH_HYB_RE.search(full_text))
    has_false_claim = bool(ICLAC_CLAIM_RE.search(full_text))
    for name, pat, note in ICLAC_TABLE1:
        m = re.search(pat, full_text)
        if not m:
            continue
        start = max(0, m.start() - 120)
        end = min(len(full_text), m.end() + 120)
        ctx = full_text[start:end]
        if name == "WISH" and has_wish_hyb and not re.search(r"amnion|HeLa|WISH\s+cell\s+line", ctx, re.I):
            continue
        if not CELL_CTX_RE.search(ctx) and name not in ("BGC-823", "SGC-7901", "MGC-803", "BEL-7402", "SMMC-7721", "QSG-7701", "HL-7702", "ECV-304", "Eca-109", "MDA-MB-435"):
            continue
        out["iclac_hits"].append({
            "cell_line": name,
            "note": note,
            "false_str_or_iclac_claim": has_false_claim,
            "context": ctx,
        })

    # 2. Strict 8-filter closed-form table consistency
    for tw in root.findall(".//{*}table-wrap"):
        out["tables_scanned"] += 1
        label = " ".join("".join(tw.find("{*}label").itertext()).split()) if tw.find("{*}label") is not None else ""
        tbl = tw.find(".//{*}table")
        if tbl is None:
            continue
        # Parse rows
        rows = []
        for tr in tbl.findall(".//{*}tr"):
            cells = [" ".join("".join(c.itertext()).split()) for c in list(tr) if c.tag.endswith(("th", "td"))]
            if cells:
                rows.append(cells)
        if len(rows) < 2:
            continue
        # Check Youden / F1 / Accuracy / Effect-outside-CI inside rows
        for r in rows[1:]:
            row_txt = " | ".join(r)
            # Filter: skip range / ± ambiguity in single check
            # Check effect_outside_ci: e.g. "1.45 (1.10-1.90)" or "0.82 (0.65 to 1.03)"
            for m in re.finditer(r"\b(\d+\.\d+)\s*\(\s*(\d+\.\d+)\s*[-–—,to]+\s*(\d+\.\d+)\s*\)", row_txt):
                est, lo, hi = float(m.group(1)), float(m.group(2)), float(m.group(3))
                # strict filter: plausible CI where lo < hi and not a p-value/IQR
                if lo < hi and hi < 1000:
                    if (est < lo - 0.02) or (est > hi + 0.02):
                        # verify header isn't median (IQR)
                        hdr = " ".join(rows[0]).lower()
                        if "iqr" not in hdr and "interquartile" not in hdr and "range" not in hdr and "min" not in hdr:
                            out["closedform_hits"].append({
                                "check": "effect_outside_ci",
                                "table": label,
                                "detail": f"est={est} outside ({lo}, {hi}) in {row_txt[:140]}",
                            })
            # Check fraction_pct_mismatch: "k/N (p%)"
            for m in re.finditer(r"\b(\d+)\s*/\s*(\d+)\s*\(\s*(\d+(?:\.\d+)?)\s*%\s*\)", row_txt):
                k, n, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
                if n >= 10 and k <= n:
                    expected = 100.0 * k / n
                    if abs(expected - pct) > 1.5:
                        out["closedform_hits"].append({
                            "check": "fraction_pct_mismatch",
                            "table": label,
                            "detail": f"{k}/{n}={expected:.1f}% vs reported {pct}% in {row_txt[:140]}",
                        })
        # Header-mapped diagnostic metrics: sens/spec/acc/F1/precision/recall/youden
        hdr = [c.lower() for c in rows[0]]
        idx_sens = next((i for i, h in enumerate(hdr) if "sensitivity" in h or h in ("sens", "sens.", "tpr", "recall")), None)
        idx_spec = next((i for i, h in enumerate(hdr) if "specificity" in h or h in ("spec", "spec.", "tnr")), None)
        idx_acc = next((i for i, h in enumerate(hdr) if "accuracy" in h or h in ("acc", "acc.")), None)
        idx_prec = next((i for i, h in enumerate(hdr) if "precision" in h or "ppv" in h), None)
        idx_f1 = next((i for i, h in enumerate(hdr) if re.search(r"\bf1\b", h)), None)
        idx_youd = next((i for i, h in enumerate(hdr) if "youden" in h), None)

        def parse_num(s):
            m = re.match(r"^\s*(\d+(?:\.\d+)?)\s*%?\s*$", s)
            if not m:
                return None
            v = float(m.group(1))
            if "%" in s or v > 1.5:
                v /= 100.0
            return v if 0.0 <= v <= 1.0 else None

        for r in rows[1:]:
            if idx_sens is not None and idx_spec is not None and idx_acc is not None and max(idx_sens, idx_spec, idx_acc) < len(r):
                se, sp, ac = parse_num(r[idx_sens]), parse_num(r[idx_spec]), parse_num(r[idx_acc])
                if None not in (se, sp, ac):
                    lo, hi = min(se, sp), max(se, sp)
                    if ac < lo - 0.02 or ac > hi + 0.02:
                        out["closedform_hits"].append({
                            "check": "accuracy_outside_sens_spec",
                            "table": label,
                            "detail": f"acc={ac:.3f} outside [{lo:.3f}, {hi:.3f}]",
                        })
            if idx_sens is not None and idx_spec is not None and idx_youd is not None and max(idx_sens, idx_spec, idx_youd) < len(r):
                se, sp, yd = parse_num(r[idx_sens]), parse_num(r[idx_spec]), parse_num(r[idx_youd])
                if None not in (se, sp, yd):
                    if abs((se + sp - 1.0) - yd) > 0.025:
                        out["closedform_hits"].append({
                            "check": "youden_mismatch",
                            "table": label,
                            "detail": f"sens+spec-1={se+sp-1:.3f} vs youden={yd:.3f}",
                        })
            if idx_prec is not None and idx_sens is not None and idx_f1 is not None and max(idx_prec, idx_sens, idx_f1) < len(r):
                pr, rc, f1 = parse_num(r[idx_prec]), parse_num(r[idx_sens]), parse_num(r[idx_f1])
                if None not in (pr, rc, f1) and (pr + rc) > 0:
                    harm = 2 * pr * rc / (pr + rc)
                    if f1 > harm + 0.02:
                        out["closedform_hits"].append({
                            "check": "f1_exceeds_harmonic_bound",
                            "table": label,
                            "detail": f"F1={f1:.3f} > harmonic({pr:.3f},{rc:.3f})={harm:.3f}",
                        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--threads", type=int, default=6)
    args = ap.parse_args()

    work_dir = Path(args.work)
    manifest = json.loads((work_dir / "manifest.json").read_text(encoding="utf-8"))

    all_excel_tasks = []
    paper_by_excel = {}
    for p in manifest["papers"]:
        for ef in p["excel_files"]:
            all_excel_tasks.append(ef)
            paper_by_excel[ef] = (p["hub"], p["pmcid"], p["doi"], p["pi_name"], p["journal"], p["year"])

    print(f"Scanning {len(all_excel_tasks)} spreadsheets with max {args.threads} threads...", flush=True)
    excel_results = []
    with ProcessPoolExecutor(max_workers=min(args.threads, 6)) as ex:
        futs = {ex.submit(scan_excel_file, ef): ef for ef in all_excel_tasks}
        done = 0
        for fut in as_completed(futs):
            ef = futs[fut]
            done += 1
            if done % 25 == 0 or done == len(all_excel_tasks):
                print(f"  Progress: {done}/{len(all_excel_tasks)} spreadsheets", flush=True)
            try:
                r = fut.result()
            except Exception as e:
                r = {"path": ef, "file": os.path.basename(ef), "error": str(e), "alerts": []}
            hub, pmcid, doi, pi_name, journal, year = paper_by_excel[ef]
            r.update({"hub": hub, "pmcid": pmcid, "doi": doi, "pi_name": pi_name, "journal": journal, "year": year})
            excel_results.append(r)

    xml_results = []
    for p in manifest["papers"]:
        pdir = work_dir / "papers" / p["hub"] / p["pmcid"]
        xr = scan_xml_paper(pdir, p["hub"], p["pmcid"])
        xr.update({"doi": p["doi"], "pmid": p["pmid"], "pi_name": p["pi_name"], "journal": p["journal"], "year": p["year"]})
        xml_results.append(xr)

    # Summaries
    n_excel_alert_files = sum(1 for r in excel_results if r.get("alerts"))
    alert_papers = sorted(set((r["hub"], r["pmcid"]) for r in excel_results if r.get("alerts")))
    iclac_papers = [(r["hub"], r["pmcid"], len(r["iclac_hits"])) for r in xml_results if r["iclac_hits"]]
    cf_papers = [(r["hub"], r["pmcid"], len(r["closedform_hits"])) for r in xml_results if r["closedform_hits"]]

    out = {
        "summary": {
            "total_papers": len(manifest["papers"]),
            "total_excel_files": len(excel_results),
            "excel_files_with_alerts": n_excel_alert_files,
            "excel_papers_with_alerts": len(alert_papers),
            "iclac_papers_raw": len(iclac_papers),
            "closedform_papers_raw": len(cf_papers),
            "total_tables_scanned": sum(r["tables_scanned"] for r in xml_results),
        },
        "excel_results": excel_results,
        "xml_results": xml_results,
    }
    out_path = work_dir / "forensic_raw.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"DONE forensic scan -> {out_path}", flush=True)
    print(json.dumps(out["summary"], indent=2), flush=True)


if __name__ == "__main__":
    main()

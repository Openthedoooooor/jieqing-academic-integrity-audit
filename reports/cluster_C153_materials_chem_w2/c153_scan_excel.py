#!/usr/bin/env python3
"""
Cluster C153 — Download + Unpack (.zip/.rar) + High-Precision Spectroscopy/Physical-Science Excel Forensics Scanner
Runs on R1 with max 6 threads.
Writes:
  - ~/audit_C153_materials_chem_w2/download_log.json
  - ~/audit_C153_materials_chem_w2/scan_results.json
  - ~/audit_C153_materials_chem_w2/candidates_ranked.json
"""
import concurrent.futures as cf
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import time
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
import openpyxl
import requests
from scipy import stats

try:
    import xlrd
except Exception:
    xlrd = None

BASE = Path.home() / "audit_C153_materials_chem_w2"
MANIFEST = BASE / "manifest.json"
DATA_DIR = BASE / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-integrity@example.org)",
}

X_AXIS_RE = re.compile(
    r"^(x|2\s*theta|2θ|theta|angle|degree|deg|wavelength|wave\s*length|nm|wavenumber|wave\s*number|"
    r"cm-1|cm\^-1|binding\s*energy|kinetic\s*energy|energy|ev|kev|raman\s*shift|shift|time|"
    r"min|sec|s|h|hr|hour|day|potential|voltage|current|frequency|freq|hz|khz|mhz|k\s*\(|r\s*\(|"
    r"distance|position|depth|temp|temperature|mass|m/z|retention|rt|chemical\s*shift|ppm|"
    r"number|no\.?|id|index|cycle|cycles|scan|iteration|frame|pixel|lambda|λ|q\s*\(|d-spacing)\b",
    re.I,
)
SUMMARY_HDR_RE = re.compile(
    r"(^|\b)(avg|average|mean|median|std|stdev|sd|sem|se|err|error|error\s*bar|sum|total|min|max|cv|rsd|norm|normalized|fit|fitting|calculated|calc|sim|simulated|model|theoretical|theo|baseline|background|blank|axis|delta|diff|offset)(\b|$)",
    re.I,
)
ROUND_RATIOS = [0.001, 0.01, 0.1, 0.2, 0.25, 0.5, 1.0, 2.0, 4.0, 5.0, 10.0, 100.0, 1000.0, 1e6, 1e-6, 1000.0/1.0, 1.0/1000.0]

def safe_doi_dir(doi):
    return re.sub(r"[^a-zA-Z0-9._-]", "_", doi)

def check_magic(path: Path):
    try:
        head = path.read_bytes()[:8]
        if head.startswith(b"PK\x03\x04"):
            return "zip_or_xlsx"
        if head.startswith(b"\xd0\xcf\x11\xe0"):
            return "ole2_xls"
        if head.startswith(b"Rar!"):
            return "rar"
        if head.startswith(b"\x1f\x8b"):
            return "gzip"
        if head.lstrip().startswith((b"<", b"<!DOC", b"<html", b"<HTML")):
            return "html_stub"
        return "other"
    except Exception:
        return "err"

def download_one(url, out_path: Path):
    if out_path.exists() and out_path.stat().st_size > 1000:
        m = check_magic(out_path)
        if m != "html_stub":
            return {"ok": True, "cached": True, "magic": m, "size": out_path.stat().st_size}
    for attempt in range(2):
        try:
            r = requests.get(url, headers=HEADERS, timeout=45, stream=True)
            if r.status_code != 200:
                return {"ok": False, "status": r.status_code}
            tmp = out_path.with_suffix(out_path.suffix + ".part")
            total = 0
            max_bytes = 120 * 1024 * 1024  # 120 MB cap per file
            with open(tmp, "wb") as f:
                for chunk in r.iter_content(chunk_size=65536):
                    if chunk:
                        f.write(chunk)
                        total += len(chunk)
                        if total > max_bytes:
                            break
            if total > max_bytes:
                tmp.unlink(missing_ok=True)
                return {"ok": False, "status": "too_large"}
            tmp.replace(out_path)
            m = check_magic(out_path)
            if m == "html_stub":
                out_path.unlink(missing_ok=True)
                return {"ok": False, "status": "html_stub"}
            return {"ok": True, "cached": False, "magic": m, "size": total}
        except Exception as e:
            if attempt == 1:
                return {"ok": False, "error": str(e)[:120]}
            time.sleep(1.0)

def unpack_recursive(root: Path, depth=0):
    """Unpack any .zip/.rar archives inside root, returning list of Excel files."""
    excel_files = []
    if depth > 2:
        return excel_files
    for p in list(root.iterdir()):
        if p.is_dir():
            excel_files.extend(unpack_recursive(p, depth + 1))
            continue
        low = p.name.lower()
        if low.startswith("._") or "__macosx" in str(p).lower():
            continue
        magic = check_magic(p)
        if low.endswith(".zip") and magic == "zip_or_xlsx":
            ext_dir = root / (p.stem + "_unpacked")
            if not ext_dir.exists():
                ext_dir.mkdir(parents=True, exist_ok=True)
                try:
                    with zipfile.ZipFile(p, "r") as zf:
                        for info in zf.infolist():
                            if info.is_dir() or info.file_size > 80 * 1024 * 1024:
                                continue
                            # Safe extract (prevent zip slip)
                            name = os.path.basename(info.filename.replace("\\", "/"))
                            if not name or name.startswith("._"):
                                continue
                            if any(name.lower().endswith(ext) for ext in [".xlsx", ".xls", ".xlsm", ".zip", ".rar", ".csv"]):
                                target = ext_dir / f"z{depth}_{info.CRC & 0xffff:04x}_{name}"
                                with zf.open(info) as src, open(target, "wb") as dst:
                                    shutil.copyfileobj(src, dst)
                except Exception:
                    pass
            excel_files.extend(unpack_recursive(ext_dir, depth + 1))
        elif low.endswith(".rar") and magic == "rar":
            ext_dir = root / (p.stem + "_unpacked")
            if not ext_dir.exists():
                ext_dir.mkdir(parents=True, exist_ok=True)
                for cmd in [["unrar", "e", "-o+", str(p), str(ext_dir)], ["7z", "e", "-y", f"-o{ext_dir}", str(p)]]:
                    try:
                        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
                        break
                    except Exception:
                        continue
            excel_files.extend(unpack_recursive(ext_dir, depth + 1))
        elif (low.endswith(".xlsx") or low.endswith(".xlsm")) and magic == "zip_or_xlsx":
            excel_files.append(p)
        elif low.endswith(".xls") and magic == "ole2_xls":
            excel_files.append(p)
    return excel_files

def inspect_ooxml_meta(xlsx_path: Path):
    """Fast raw XML inspection for <f> formulas, comments, and core.xml metadata."""
    info = {"formula_count": 0, "suspicious_formulas": [], "comment_count": 0, "comments": [], "creator": "", "last_modified_by": "", "created": "", "modified": ""}
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            names = zf.namelist()
            if "docProps/core.xml" in names:
                raw = zf.read("docProps/core.xml").decode("utf-8", errors="replace")
                for tag, key in [("creator", "creator"), ("lastModifiedBy", "last_modified_by"), ("created", "created"), ("modified", "modified")]:
                    m = re.search(rf"<[^:>]*:?{tag}[^>]*>([^<]*)</", raw)
                    if m:
                        info[key] = m.group(1).strip()
            for nm in names:
                if re.match(r"xl/(threaded)?comments.*\.xml$", nm, re.I):
                    raw = zf.read(nm).decode("utf-8", errors="replace")
                    texts = re.findall(r"<t[^>]*>([^<]+)</t>", raw)
                    clean = [t.strip() for t in texts if len(t.strip()) > 3]
                    info["comment_count"] += len(clean)
                    for t in clean[:10]:
                        if re.search(r"fake|synth|fabricat|offset|shift|manual|adjust|change|modify|alter|copy|same|p-value|pvalue|sig|fake|改|假|调|复制|合成|模拟|均值", t, re.I):
                            info["comments"].append(f"{nm}: {t[:180]}")
                elif re.match(r"xl/worksheets/sheet\d+\.xml$", nm):
                    # Stream-count <f> tags quickly
                    raw = zf.read(nm)
                    if len(raw) > 25 * 1024 * 1024:
                        continue
                    s = raw.decode("utf-8", errors="replace")
                    fs = re.findall(r"<f[^>]*>([^<]+)</f>", s)
                    info["formula_count"] += len(fs)
                    for fexpr in fs:
                        fl = fexpr.strip()
                        # Flag suspicious constant +/- or * magic float in formulas (exclude trivial /100, *100, /1000, *1000, *1e, +0, -0, summary funcs)
                        if re.match(r"^(AVERAGE|SUM|STDEV|VAR|MEDIAN|MIN|MAX|COUNT|SQRT|LN|LOG|LOG10|ABS|ROUND|IF|IFERROR)\b", fl, re.I):
                            # Flag AVERAGE(cell, literal)
                            m_avg = re.match(r"^AVERAGE\(\s*[A-Z]+\d+\s*,\s*[-+]?\d+\.?\d*\s*\)$", fl, re.I)
                            if m_avg:
                                info["suspicious_formulas"].append(f"{nm}: ={fl}")
                        elif re.match(r"^\$?[A-Z]+\$?\d+\s*[+\-*/]\s*[-+]?\d+\.\d{2,}$", fl):
                            val = float(re.search(r"([-+]?\d+\.\d+)$", fl).group(1))
                            if abs(val) not in (0.5, 1.0, 2.0, 10.0, 100.0, 1000.0, 273.15, 0.059, 0.0592, 0.197, 0.198, 0.241, 0.61):
                                info["suspicious_formulas"].append(f"{nm}: ={fl}")
                        elif re.match(r"^\$?[A-Z]+\$?\d+\s*\*\s*[-+]?\d+\.\d{3,}$", fl):
                            info["suspicious_formulas"].append(f"{nm}: ={fl}")
                        if len(info["suspicious_formulas"]) >= 12:
                            break
    except Exception:
        pass
    return info

def is_linear_ramp(arr: np.ndarray) -> bool:
    """True if array is essentially an evenly spaced x-axis (e.g. 2theta, wavelength, time)."""
    if len(arr) < 6:
        return True
    diffs = np.diff(arr)
    if np.all(diffs >= 0) or np.all(diffs <= 0):
        ad = np.abs(diffs)
        m = np.mean(ad)
        if m > 0 and np.std(ad) / m < 0.02:
            return True
    return False

def decimal_places_of(v: float) -> int:
    s = f"{v:.12f}".rstrip("0")
    if "." in s:
        return len(s.split(".")[1])
    return 0

def scan_sheet_arrays(sheet_name, headers, cols, max_rows, wb_has_formulas=False):
    """
    cols: list of (col_idx, header_str, list_of_(row_idx, float_val))
    Returns list of findings dicts.
    """
    findings = []
    # Filter to substantive numeric series
    series = []
    for ci, hdr, pts in cols:
        if len(pts) < 6:
            continue
        vals = np.array([p[1] for p in pts], dtype=np.float64)
        rows = np.array([p[0] for p in pts], dtype=np.int64)
        if not np.all(np.isfinite(vals)):
            continue
        if np.std(vals) < 1e-12:
            continue
        if X_AXIS_RE.match((hdr or "").strip()):
            continue
        if is_linear_ramp(vals):
            continue
        if SUMMARY_HDR_RE.search(hdr or ""):
            is_summary = True
        else:
            is_summary = False
        # Skip integer 1..N index cols
        if np.all(vals == np.floor(vals)) and len(np.unique(np.diff(vals))) == 1:
            continue
        row_map = dict(zip(rows.tolist(), vals.tolist()))
        series.append({
            "ci": ci,
            "hdr": (hdr or f"col_{ci}").strip()[:60],
            "vals": vals,
            "rows": rows,
            "row_map": row_map,
            "is_summary": is_summary,
            "has_dp": int(np.median([decimal_places_of(v) for v in vals[:30]])),
        })

    # Cap pairwise comparisons on ultra-wide sheets
    non_sum = [s for s in series if not s["is_summary"]]
    if len(non_sum) > 120:
        non_sum = non_sum[:120]

    # Pre-build exact block hash index for fast cross-column clone detection
    seen_exact = set()
    for i in range(len(non_sum)):
        si = non_sum[i]
        # Skip sparse/binary
        if len(np.unique(si["vals"])) < 5:
            continue
        for j in range(i + 1, len(non_sum)):
            sj = non_sum[j]
            if len(np.unique(sj["vals"])) < 5:
                continue
            # Intersect common row indices
            common_rows = sorted(set(si["row_map"]).intersection(sj["row_map"]))
            if len(common_rows) < 8:
                continue
            x = np.array([si["row_map"][r] for r in common_rows], dtype=np.float64)
            y = np.array([sj["row_map"][r] for r in common_rows], dtype=np.float64)
            if np.std(x) < 1e-12 or np.std(y) < 1e-12:
                continue
            # Exclude monotonic ramps within the overlap
            if is_linear_ramp(x) or is_linear_ramp(y):
                continue

            # 1) EXACT CLONE (check max_abs_diff == 0 or near-zero across >= 15 points or >= 6 high-dp points)
            diff = y - x
            n_exact = int(np.sum(np.abs(diff) <= 1e-12))
            if n_exact == len(common_rows) and (len(common_rows) >= 20 or (len(common_rows) >= 6 and max(si["has_dp"], sj["has_dp"]) >= 4)):
                # Confirm it's NOT just all zeros or trivial integers
                if len(np.unique(x)) >= 6 and (si["has_dp"] >= 3 or len(common_rows) >= 50):
                    findings.append({
                        "type": "exact_block_copy",
                        "score": 100.0 + min(len(common_rows), 5000) / 100.0,
                        "sheet": sheet_name,
                        "col_a": f"C{si['ci']+1} ({si['hdr']})",
                        "col_b": f"C{sj['ci']+1} ({sj['hdr']})",
                        "n_pts": len(common_rows),
                        "n_match": n_exact,
                        "max_abs_diff": float(np.max(np.abs(diff))),
                        "median_dp": int(max(si["has_dp"], sj["has_dp"])),
                        "detail": f"{n_exact}/{len(common_rows)} identical rows (max|diff|={np.max(np.abs(diff)):.2e}, sample={x[:3].round(5).tolist()})",
                    })
                    continue

            # 2) CONSTANT OFFSET SHIFT (y = x + c, c != 0) across >= 12 points with noise/peaks!
            med_d = float(np.median(diff))
            abs_med = abs(med_d)
            if abs_med > 1e-6 and len(common_rows) >= 12:
                mad = float(np.max(np.abs(diff - med_d)))
                std_d = float(np.std(diff))
                scale = max(abs_med, float(np.std(x)), 1e-9)
                # Strict: std/scale < 1e-5 AND max|diff-med|/scale < 5e-5 AND real variation in x (not linear)
                if std_d / abs_med < 1e-5 and mad / scale < 5e-5:
                    # Extra check: reject if x and y are pure rounded integers shifted by 1-10000 with small n (e.g. stacked XRD with integer counts) unless n>=50 or dp>=2
                    if len(common_rows) >= 50 or max(si["has_dp"], sj["has_dp"]) >= 3:
                        n_unique_d = len(np.unique(np.round(diff, 6)))
                        findings.append({
                            "type": "constant_offset_shift",
                            "score": 110.0 + min(len(common_rows), 5000) / 100.0 + (20.0 if max(si["has_dp"], sj["has_dp"]) >= 3 else 0.0),
                            "sheet": sheet_name,
                            "col_a": f"C{si['ci']+1} ({si['hdr']})",
                            "col_b": f"C{sj['ci']+1} ({sj['hdr']})",
                            "n_pts": len(common_rows),
                            "offset": med_d,
                            "std_diff": std_d,
                            "max_resid": mad,
                            "n_unique_diff": n_unique_d,
                            "median_dp": int(max(si["has_dp"], sj["has_dp"])),
                            "detail": f"y - x = {med_d:+.6f} (std={std_d:.2e}, max_resid={mad:.2e}, uniq_d={n_unique_d}, n={len(common_rows)})",
                        })
                        continue

            # 3) DECIMAL-TAIL LOCK (heterogeneous round shifts preserving >= 4 dp trailing mantissas)
            if len(common_rows) >= 8 and si["has_dp"] >= 4 and sj["has_dp"] >= 4:
                frac_diff = np.abs(diff - np.round(diff))
                n_int_shift = int(np.sum(frac_diff < 1e-7))
                if n_int_shift >= 6 and n_int_shift / len(common_rows) >= 0.6 and len(np.unique(np.round(diff))) >= 2:
                    if np.sum(np.abs(diff) > 1e-6) >= 5:
                        findings.append({
                            "type": "decimal_tail_lock",
                            "score": 95.0 + n_int_shift,
                            "sheet": sheet_name,
                            "col_a": f"C{si['ci']+1} ({si['hdr']})",
                            "col_b": f"C{sj['ci']+1} ({sj['hdr']})",
                            "n_pts": len(common_rows),
                            "n_locked": n_int_shift,
                            "detail": f"{n_int_shift}/{len(common_rows)} rows integer-shifted with exact >=4dp mantissa lock (deltas={np.unique(np.round(diff))[:6].tolist()})",
                        })
                        continue

            # 4) CONSTANT RATIO (y = k * x, k != 1, non-trivial k)
            nz = np.abs(x) > 1e-9
            if int(np.sum(nz)) >= 12:
                xn, yn = x[nz], y[nz]
                ratio = yn / xn
                if np.all(np.isfinite(ratio)):
                    mr = float(np.median(ratio))
                    if abs(mr) > 1e-9 and abs(mr - 1.0) > 1e-5:
                        cv = float(np.std(ratio) / abs(mr))
                        if cv < 1e-5 and len(np.unique(xn)) >= 10:
                            is_round_scale = any(abs(abs(mr) - rr) / rr < 1e-6 for rr in ROUND_RATIOS)
                            # Still report round scales like 0.5/2.0 only if >= 50 pts (will be visually checked against legend e.g. 'Fe foil x 0.5')
                            if (not is_round_scale) or len(xn) >= 50:
                                findings.append({
                                    "type": "constant_ratio",
                                    "score": (115.0 if not is_round_scale else 55.0) + min(len(xn), 2000) / 100.0,
                                    "sheet": sheet_name,
                                    "col_a": f"C{si['ci']+1} ({si['hdr']})",
                                    "col_b": f"C{sj['ci']+1} ({sj['hdr']})",
                                    "n_pts": int(len(xn)),
                                    "ratio": mr,
                                    "cv_ratio": cv,
                                    "is_round_scale": is_round_scale,
                                    "detail": f"y / x = {mr:.8f} (CV={cv:.2e}, n={len(xn)}, round={is_round_scale})",
                                })

            # 5) 1D AFFINE (y = a*x + b, a!=1, b!=0) for large spectra >= 40 pts
            if len(common_rows) >= 40 and len(np.unique(x)) >= 20:
                slope, intercept = np.polyfit(x, y, 1)
                if abs(slope) > 1e-6 and abs(slope - 1.0) > 1e-4 and abs(intercept) > 1e-6:
                    pred = slope * x + intercept
                    resid = y - pred
                    r_norm = float(np.max(np.abs(resid)) / max(np.std(y), 1e-12))
                    if r_norm < 1e-5:
                        findings.append({
                            "type": "affine_1d",
                            "score": 105.0 + min(len(common_rows), 2000) / 100.0,
                            "sheet": sheet_name,
                            "col_a": f"C{si['ci']+1} ({si['hdr']})",
                            "col_b": f"C{sj['ci']+1} ({sj['hdr']})",
                            "n_pts": len(common_rows),
                            "slope": float(slope),
                            "intercept": float(intercept),
                            "max_resid_norm": r_norm,
                            "detail": f"y = {slope:.6f}*x + {intercept:+.6f} (max_resid/std={r_norm:.2e}, n={len(common_rows)})",
                        })

    # 6) EXACT MIDPOINT TRIPLETS (row-wise across 3 consecutive numeric cells in each row)
    # Build matrix of values by row for non-summary cols
    if len(non_sum) >= 3:
        col_by_ci = {s["ci"]: s for s in non_sum}
        sorted_cis = sorted(col_by_ci.keys())
        # Check sliding consecutive triplet windows
        for k in range(len(sorted_cis) - 2):
            c1, c2, c3 = sorted_cis[k], sorted_cis[k+1], sorted_cis[k+2]
            if c2 != c1 + 1 or c3 != c2 + 1:
                continue
            s1, s2, s3 = col_by_ci[c1], col_by_ci[c2], col_by_ci[c3]
            common = sorted(set(s1["row_map"]) & set(s2["row_map"]) & set(s3["row_map"]))
            if len(common) < 4:
                continue
            n_mid = 0
            n_valid = 0
            examples = []
            for r in common:
                vals3 = sorted([s1["row_map"][r], s2["row_map"][r], s3["row_map"][r]])
                span = vals3[2] - vals3[0]
                if span < 1e-4:
                    continue
                n_valid += 1
                mid_err = abs((vals3[0] + vals3[2]) / 2.0 - vals3[1])
                if mid_err <= max(1e-5, span * 1e-4):
                    n_mid += 1
                    if len(examples) < 3:
                        examples.append(f"r{r+1}:{[round(s1['row_map'][r],5), round(s2['row_map'][r],5), round(s3['row_map'][r],5)]}")
            if n_valid >= 4 and n_mid >= 4 and n_mid / n_valid >= 0.75:
                # Exclude pure linear sequences where step is identical across rows
                spans = [max(s1["row_map"][r], s2["row_map"][r], s3["row_map"][r]) - min(s1["row_map"][r], s2["row_map"][r], s3["row_map"][r]) for r in common]
                if len(set(round(sp, 5) for sp in spans)) <= 1:
                    continue
                findings.append({
                    "type": "exact_midpoint_triplet",
                    "score": 100.0 + n_mid * 2.0,
                    "sheet": sheet_name,
                    "col_a": f"C{c1+1}-C{c3+1}",
                    "col_b": f"({s1['hdr']} / {s2['hdr']} / {s3['hdr']})",
                    "n_pts": n_valid,
                    "n_midpoints": n_mid,
                    "detail": f"{n_mid}/{n_valid} exact symmetric triplets [M-d, M, M+d] ({'; '.join(examples)})",
                })

    # Keep top distinct findings per sheet (avoid spamming identical type pairs)
    findings.sort(key=lambda f: f["score"], reverse=True)
    return findings[:15]

def load_xlsx_sheets(xlsx_path: Path, max_rows=8000, max_cols=160):
    """Stream-read an .xlsx workbook via openpyxl read_only=True."""
    out = []
    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    try:
        for sname in wb.sheetnames[:60]:
            ws = wb[sname]
            headers = {}
            cols = defaultdict(list)
            r_idx = 0
            for row in ws.iter_rows(max_row=max_rows, max_col=max_cols, values_only=True):
                for c_idx, v in enumerate(row):
                    if v is None:
                        continue
                    if isinstance(v, (int, float)) and not isinstance(v, bool):
                        cols[c_idx].append((r_idx, float(v)))
                    elif isinstance(v, str) and r_idx < 5:
                        sv = v.strip()
                        if sv and c_idx not in headers:
                            headers[c_idx] = sv
                r_idx += 1
            if cols:
                col_list = [(ci, headers.get(ci, ""), pts) for ci, pts in sorted(cols.items())]
                out.append((sname, headers, col_list, r_idx))
    finally:
        wb.close()
    return out

def load_xls_sheets(xls_path: Path, max_rows=8000, max_cols=160):
    if xlrd is None:
        return []
    out = []
    wb = xlrd.open_workbook(str(xls_path))
    for sname in wb.sheet_names()[:60]:
        ws = wb.sheet_by_name(sname)
        headers = {}
        cols = defaultdict(list)
        nrows = min(ws.nrows, max_rows)
        ncols = min(ws.ncols, max_cols)
        for r in range(nrows):
            for c in range(ncols):
                ct = ws.cell_type(r, c)
                v = ws.cell_value(r, c)
                if ct == xlrd.XL_CELL_NUMBER:
                    cols[c].append((r, float(v)))
                elif ct == xlrd.XL_CELL_TEXT and r < 5:
                    sv = str(v).strip()
                    if sv and c not in headers:
                        headers[c] = sv
        if cols:
            col_list = [(ci, headers.get(ci, ""), pts) for ci, pts in sorted(cols.items())]
            out.append((sname, headers, col_list, nrows))
    return out

def process_paper(paper):
    doi = paper["doi"]
    pdir = DATA_DIR / safe_doi_dir(doi)
    pdir.mkdir(parents=True, exist_ok=True)
    dl_ok = 0
    for idx, url in enumerate(paper.get("source_data_urls", [])[:12]):
        fname = os.path.basename(url.split("?")[0])
        if not fname:
            fname = f"sd_{idx}.xlsx"
        out_p = pdir / fname
        res = download_one(url, out_p)
        if res.get("ok"):
            dl_ok += 1

    # Unpack .zip/.rar recursively and collect all Excel files
    excel_files = unpack_recursive(pdir)
    wb_results = []
    all_findings = []
    for ef in excel_files:
        try:
            meta = inspect_ooxml_meta(ef) if ef.suffix.lower() in (".xlsx", ".xlsm") else {"formula_count": -1, "suspicious_formulas": [], "comments": [], "creator": "", "last_modified_by": ""}
            if ef.suffix.lower() in (".xlsx", ".xlsm"):
                sheets = load_xlsx_sheets(ef)
            else:
                sheets = load_xls_sheets(ef)
            f_list = []
            for sname, headers, col_list, r_idx in sheets:
                sf = scan_sheet_arrays(sname, headers, col_list, r_idx, wb_has_formulas=(meta["formula_count"] > 0))
                for f in sf:
                    f["workbook"] = ef.name
                    f["rel_path"] = str(ef.relative_to(pdir))
                    f["formula_count"] = meta["formula_count"]
                    f["creator"] = meta.get("creator", "")
                    f["last_modified_by"] = meta.get("last_modified_by", "")
                f_list.extend(sf)
            # Also surface suspicious formulas / confession comments
            for sf_str in meta.get("suspicious_formulas", [])[:5]:
                f_list.append({
                    "type": "suspicious_formula",
                    "score": 90.0,
                    "workbook": ef.name,
                    "rel_path": str(ef.relative_to(pdir)),
                    "sheet": sf_str.split(":")[0],
                    "col_a": "",
                    "col_b": "",
                    "detail": sf_str,
                    "formula_count": meta["formula_count"],
                })
            for cm in meta.get("comments", [])[:5]:
                f_list.append({
                    "type": "comment_alert",
                    "score": 85.0,
                    "workbook": ef.name,
                    "rel_path": str(ef.relative_to(pdir)),
                    "sheet": cm.split(":")[0],
                    "col_a": "",
                    "col_b": "",
                    "detail": cm,
                    "formula_count": meta["formula_count"],
                })
            wb_results.append({
                "name": ef.name,
                "rel_path": str(ef.relative_to(pdir)),
                "sheets": len(sheets),
                "formula_count": meta["formula_count"],
                "creator": meta.get("creator", ""),
                "n_findings": len(f_list),
            })
            all_findings.extend(f_list)
        except Exception as e:
            wb_results.append({"name": ef.name, "error": str(e)[:120]})

    all_findings.sort(key=lambda x: x.get("score", 0), reverse=True)
    return {
        "doi": doi,
        "arm": paper["arm"],
        "hub_id": paper["hub_id"],
        "pi_name": paper["pi_name"],
        "institution": paper["institution"],
        "author_role": paper["author_role"],
        "journal": paper["journal"],
        "year": paper["year"],
        "pub_date": paper.get("pub_date", ""),
        "title": paper.get("title", ""),
        "is_oa": paper.get("is_oa", False),
        "si_pdf_url": paper.get("si_pdf_url"),
        "pdf_url": paper.get("pdf_url"),
        "dl_ok": dl_ok,
        "n_workbooks": len(excel_files),
        "workbooks": wb_results,
        "n_findings": len(all_findings),
        "top_score": all_findings[0]["score"] if all_findings else 0.0,
        "findings": all_findings[:25],
    }

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=str(MANIFEST))
    ap.add_argument("--prefix", default="c153")
    args = ap.parse_args()
    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    papers = manifest["papers"]
    print(f"Starting {args.prefix} download & scan for {len(papers)} papers (6 threads)...")
    t0 = time.time()
    results = []
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(process_paper, p): p for p in papers}
        done = 0
        for fut in cf.as_completed(futs):
            res = fut.result()
            results.append(res)
            done += 1
            if done % 10 == 0 or res["top_score"] >= 95.0:
                flag = f" [FLAG score={res['top_score']:.1f} {res['findings'][0]['type']}]" if res["top_score"] >= 95.0 else ""
                print(f"  [{done}/{len(papers)}] {res['doi']} ({res['journal']}, wbs={res['n_workbooks']}){flag}")

    (BASE / f"{args.prefix}_scan_results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    # Save ranked candidates (top_score >= 55)
    cands = [r for r in results if r["top_score"] >= 55.0]
    cands.sort(key=lambda r: r["top_score"], reverse=True)
    (BASE / f"{args.prefix}_candidates_ranked.json").write_text(json.dumps(cands, indent=2, ensure_ascii=False), encoding="utf-8")

    # Summary stats
    n_wb_papers = sum(1 for r in results if r["n_workbooks"] > 0)
    tot_wbs = sum(r["n_workbooks"] for r in results)
    print(f"\nDONE {args.prefix} in {time.time()-t0:.1f}s! Papers scanned with >=1 workbook: {n_wb_papers}/{len(results)} ({tot_wbs} total workbooks). Candidates (score>=55): {len(cands)}")

if __name__ == "__main__":
    main()

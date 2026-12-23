#!/usr/bin/env python3
"""
Team C37 Step 3: Upgraded Zero-Timeout 20-Core Multi-Engine Forensic Sweep Across All 4 HUST Labs!
Runs:
  1. formula_rng_hunter/excel_formula_rng_hunter.py (F1-F6 incl. live =cell+const/RAND, comments, jitter, SEQ6, SYM_TRIP)
  2. vector_excel/excel_forensics.py (Tier 1 exact, Tier 2 constant-offset, Tier 3 linear, cache mismatch)
  3. NEW C37-D1: |Mean|/SEM == sqrt(N) exact ratio lock
  4. NEW C37-D2: Exact ROUND(a*x+b, 2) affine synthesis (within-sheet & cross-sheet)
  5. NEW C37-D3: Permutation-invariant sorted-row/col constant-shift detector
  6. NEW C37-D4: P0 Clinical CRF synthetic arithmetic progression + lockstep cross-patient visit delta + cross-workbook patient reconciliation
  7. NEW C37-D5: Full-text XML + abstract statcheck p-value consistency audit across all 337 Lab 1-4 papers + GEO sequencing_rng_detector!
"""
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import openpyxl
from scipy import stats

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_harvest_manifest.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
GEO_ROOT = OUT_DIR / "harvested_geo"
VE_SCRIPT = Path("/home/auditor/10T3/paper_audit/vector_excel/excel_forensics.py")
VENV_PY = "/home/auditor/10T3/paper_audit/formula_rng_hunter/venv/bin/python"

# Add sibling verified engines (read-only)
sys.path.insert(0, "/home/auditor/10T3/paper_audit/formula_rng_hunter")
import excel_formula_rng_hunter as frh
import sequencing_rng_detector as srd


def is_monotonic_or_index(arr: np.ndarray) -> bool:
    if len(arr) < 5:
        return True
    diffs = np.diff(arr)
    if np.all(diffs >= -1e-9) or np.all(diffs <= 1e-9):
        return True
    if len(np.unique(np.round(arr, 6))) < max(4, int(0.4 * len(arr))):
        return True
    return False


def has_fractional_precision(arr: np.ndarray, min_frac_ratio: float = 0.4) -> bool:
    frac = np.abs(arr - np.round(arr)) > 1e-6
    return float(np.mean(frac)) >= min_frac_ratio


def extract_sheet_matrices(fp: Path, max_rows: int = 800, max_cols: int = 100):
    """Read sheets safely as raw value matrices (capped for zero-timeout)."""
    sheets = {}
    if fp.suffix.lower() not in (".xlsx", ".xlsm"):
        return sheets
    try:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        for sn in wb.sheetnames[:50]:
            ws = wb[sn]
            mat = []
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=max_rows, max_col=max_cols, values_only=True)):
                mat.append(list(row))
            if mat:
                sheets[sn] = mat
        wb.close()
    except Exception:
        pass
    return sheets


def run_c37_custom_detectors(fp: Path, sheets: dict) -> dict:
    """Run C37-D1 (Mean/SEM lock), D2 (rounded affine), D3 (sorted-row/col shift), D4 (clinical arithmetic/lockstep), plus block hashes."""
    d1_hits = []
    d2_hits = []
    d3_hits = []
    d4_hits = []
    block_hashes = []

    # Collect candidate continuous series across workbook for cross-sheet checks
    series_pool = []  # (sheet, axis_id, arr_float, label)

    for sn, mat in sheets.items():
        nrows = len(mat)
        ncols = max((len(r) for r in mat), default=0)
        if nrows < 3 or ncols < 2:
            continue

        # --- D1: |Mean|/SEM == sqrt(N) lock ---
        for ri in range(min(15, nrows)):
            row = mat[ri]
            for ci in range(len(row) - 1):
                h1 = str(row[ci] or "").strip().lower()
                h2 = str(row[ci + 1] or "").strip().lower()
                if ("mean" in h1 or "avg" in h1) and ("sem" in h2 or "s.e.m" in h2 or "sd" == h2):
                    ratios = []
                    for rr in range(ri + 1, min(nrows, ri + 400)):
                        if ci + 1 < len(mat[rr]):
                            v1, v2 = mat[rr][ci], mat[rr][ci + 1]
                            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)) and not isinstance(v1, bool) and not isinstance(v2, bool):
                                if abs(v1) > 1e-6 and v2 > 1e-9:
                                    ratios.append(abs(float(v1)) / float(v2))
                    if len(ratios) >= 10:
                        arr = np.array(ratios)
                        med = float(np.median(arr))
                        if med > 1.2 and float(np.std(arr)) / med < 1e-3:
                            d1_hits.append({
                                "sheet": sn, "header_cell": f"R{ri+1}C{ci+1}",
                                "n_points": len(ratios), "median_ratio": round(med, 6),
                                "implied_N_if_CV100": round(med * med, 3), "std_ratio": round(float(np.std(arr)), 7),
                            })

        # --- D4: Clinical synthetic arithmetic progression & cross-patient lockstep delta ---
        # Look for header rows containing >= 5 patient labels like P1..P12 or Patient 1..n
        for ri in range(min(40, nrows)):
            row = mat[ri]
            pcols = [ci for ci, v in enumerate(row) if isinstance(v, str) and re.match(r"^(?:P|Pt|Patient|Subject|Case)\s*#?\s*\d{1,3}$", v.strip(), re.I)]
            if len(pcols) >= 5:
                # Extract numeric block below this header until blank row or next header
                block = []
                tp_labels = []
                for rr in range(ri + 1, min(nrows, ri + 35)):
                    rvals = mat[rr]
                    nums_here = []
                    for ci in pcols:
                        v = rvals[ci] if ci < len(rvals) else None
                        nums_here.append(float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)) else np.nan)
                    if all(math.isnan(x) for x in nums_here):
                        if len(block) >= 4:
                            break
                        continue
                    block.append(nums_here)
                    tp_labels.append(str(rvals[0] or f"R{rr+1}")[:15])
                if len(block) >= 5:
                    arr_b = np.array(block, dtype=float)  # (T, P)
                    # Check 1: Arithmetic progression inside individual patient columns (exact constant integer step >= 4 times, step != 0)
                    arith_pts = []
                    for pi_idx in range(arr_b.shape[1]):
                        col = arr_b[:, pi_idx]
                        valid = col[~np.isnan(col)]
                        if len(valid) >= 6:
                            diffs = np.round(np.diff(valid), 4)
                            nonzero = diffs[np.abs(diffs) > 1e-6]
                            if len(nonzero) >= 5:
                                mode_d, cnt = Counter(nonzero).most_common(1)[0]
                                if cnt >= 5 and cnt / len(nonzero) >= 0.7 and abs(mode_d) >= 1.0:
                                    arith_pts.append((str(row[pcols[pi_idx]]), float(mode_d), int(cnt), int(len(nonzero))))
                    # Check 2: Lockstep identical visit delta across >= 5 patients at same time transition!
                    lockstep_visits = []
                    for t in range(arr_b.shape[0] - 1):
                        d_row = arr_b[t + 1, :] - arr_b[t, :]
                        valid_d = np.round(d_row[~np.isnan(d_row)], 4)
                        nonzero_d = valid_d[np.abs(valid_d) > 1e-6]
                        if len(nonzero_d) >= 6:
                            mode_d, cnt = Counter(nonzero_d).most_common(1)[0]
                            if cnt >= 6 and cnt / len(nonzero_d) >= 0.75:
                                lockstep_visits.append((f"{tp_labels[t]}->{tp_labels[t+1]}", float(mode_d), int(cnt), int(len(nonzero_d))))
                    if len(arith_pts) >= 2 or lockstep_visits:
                        d4_hits.append({
                            "sheet": sn, "header_row": ri + 1, "n_patients": len(pcols),
                            "arith_patients": arith_pts[:8], "lockstep_visits": lockstep_visits[:5],
                        })

        # --- Extract non-monotonic continuous column & row series for D2 / D3 / Block hashing ---
        # Columns
        col_vecs = []
        for ci in range(min(ncols, 60)):
            vals = []
            for ri in range(nrows):
                v = mat[ri][ci] if ci < len(mat[ri]) else None
                if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)):
                    vals.append(float(v))
            if 6 <= len(vals) <= 120:
                arr = np.array(vals)
                if not is_monotonic_or_index(arr) and has_fractional_precision(arr, 0.5):
                    lbl = str(mat[0][ci] if ci < len(mat[0]) else "")[:25]
                    col_vecs.append((f"C{ci+1}", arr, lbl))
                    if len(series_pool) < 120:
                        series_pool.append((sn, f"C{ci+1}", arr, lbl))
                    # Block hash of 6-tuples for cross-paper exact matching (high-precision floats only)
                    if len(arr) >= 6 and np.mean(np.abs(arr * 100 - np.round(arr * 100)) > 1e-5) >= 0.5:
                        sig = ",".join(f"{x:.4f}" for x in arr[:6])
                        h = hashlib.md5(sig.encode()).hexdigest()[:16]
                        block_hashes.append((h, sn, f"C{ci+1}", sig))

        # Rows
        row_vecs = []
        for ri in range(min(nrows, 120)):
            vals = [float(v) for v in mat[ri] if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))]
            if 6 <= len(vals) <= 40:
                arr = np.array(vals)
                if not is_monotonic_or_index(arr) and has_fractional_precision(arr, 0.5):
                    lbl = str(mat[ri][0] or "")[:25]
                    row_vecs.append((f"R{ri+1}", arr, lbl))
                    if len(series_pool) < 150:
                        series_pool.append((sn, f"R{ri+1}", arr, lbl))

        # --- D3: Permutation-invariant sorted-row & sorted-col constant-shift within sheet ---
        for vec_list, orient in ((row_vecs, "row"), (col_vecs, "col")):
            n_v = min(len(vec_list), 50)
            for i in range(n_v):
                id1, a1, l1 = vec_list[i]
                for j in range(i + 1, n_v):
                    id2, a2, l2 = vec_list[j]
                    if len(a1) != len(a2) or len(a1) < 8:
                        continue
                    s1 = np.sort(a1)
                    s2 = np.sort(a2)
                    ds = np.round(s2 - s1, 4)
                    mode_d, cnt = Counter(ds).most_common(1)[0]
                    if abs(mode_d) > 1e-4 and cnt >= max(8, int(0.85 * len(a1))):
                        # Guard against trivial 1-decimal small rounding coincidences: require >= 2 decimal digits on >=50% values!
                        if float(np.mean(np.abs(a1 * 10 - np.round(a1 * 10)) > 1e-4)) >= 0.5:
                            in_order = int(np.sum(np.abs((a2 - a1) - mode_d) < 1e-3))
                            d3_hits.append({
                                "sheet": sn, "orient": orient, "pair": f"{id1}({l1}) vs {id2}({l2})",
                                "len": len(a1), "delta": float(mode_d), "sorted_match": int(cnt), "in_order_match": in_order,
                            })
                            if len(d3_hits) >= 25:
                                break
                if len(d3_hits) >= 25:
                    break

    # --- D2: Exact ROUND(a*x + b, 2) affine synthesis across series_pool (within & cross-sheet!) ---
    n_p = min(len(series_pool), 120)
    for i in range(n_p):
        sn1, id1, a1, l1 = series_pool[i]
        if len(a1) < 7 or float(np.std(a1)) < 1e-4:
            continue
        # Require >= 3 decimal digits on X so random affine fits can't happen by chance
        if float(np.mean(np.abs(a1 * 100 - np.round(a1 * 100)) > 1e-4)) < 0.5:
            continue
        for j in range(i + 1, n_p):
            sn2, id2, a2, l2 = series_pool[j]
            L = min(len(a1), len(a2))
            if L < 7 or abs(len(a1) - len(a2)) > 4:
                continue
            # Check aligned prefix of length L (or shifted by up to 4 if lengths differ)
            x = a1[:L]
            y = a2[:L]
            if float(np.std(x)) < 1e-4 or float(np.std(y)) < 1e-4:
                continue
            r = float(np.corrcoef(x, y)[0, 1])
            if not math.isfinite(r) or abs(r) < 0.99998:
                continue
            # Fit linear regression y = a*x + b
            a_coef, b_coef = np.polyfit(x, y, 1)
            # Exclude trivial exact clone (a=1, b=0) or pure scaling by exact power of 10 or negative sign
            if abs(a_coef - 1.0) < 1e-3 and abs(b_coef) < 1e-3:
                continue
            if any(abs(abs(a_coef) - p10) < 1e-3 for p10 in (0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0)) and abs(b_coef) < 1e-3:
                continue
            pred = a_coef * x + b_coef
            max_err = float(np.max(np.abs(y - pred)))
            if max_err < 0.006:
                d2_hits.append({
                    "pair": f"{sn1}!{id1}({l1}) -> {sn2}!{id2}({l2})",
                    "n": L, "r": round(r, 7), "slope": round(float(a_coef), 5),
                    "intercept": round(float(b_coef), 5), "max_err": round(max_err, 6),
                })
                if len(d2_hits) >= 20:
                    break
        if len(d2_hits) >= 20:
            break

    return {
        "d1_mean_sem_lock": d1_hits,
        "d2_rounded_affine": d2_hits,
        "d3_permuted_shift": d3_hits,
        "d4_clinical_arith_lockstep": d4_hits,
        "block_hashes": block_hashes[:40],
    }


def scan_one_workbook(args):
    lab, pmid, fp_str = args
    fp = Path(fp_str)
    rec = {
        "lab": lab, "pmid": pmid, "file": fp.name, "path": fp_str,
        "size_kb": round(fp.stat().st_size / 1024, 1) if fp.exists() else 0,
        "frh_l1": [], "frh_l2": [], "frh_err": "",
        "ve_hits": [], "ve_err": "",
        "c37": {}, "docprops": {}, "formula_count": 0, "elapsed_s": 0.0,
    }
    t0 = time.time()
    # Extract docProps
    try:
        if fp.suffix.lower() in (".xlsx", ".xlsm"):
            with zipfile.ZipFile(fp, "r") as zf:
                if "docProps/core.xml" in zf.namelist():
                    root = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in root.iter():
                        tg = el.tag.split("}")[-1]
                        if tg in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                            rec["docprops"][tg] = el.text.strip()
    except Exception:
        pass

    # 1. Formula/RNG hunter (F1-F6) — expects str path & returns L1_SMOKING_GUN / L2_NEEDS_INSPECTION
    try:
        r_frh = frh.scan_file(fp_str)
        rec["formula_count"] = r_frh.get("stats", {}).get("formulas_total", 0)
        for f in r_frh.get("findings", []):
            sev = f.get("severity", "")
            if sev == "L1_SMOKING_GUN":
                rec["frh_l1"].append(f)
            elif sev == "L2_NEEDS_INSPECTION":
                rec["frh_l2"].append(f)
    except Exception as e:
        rec["frh_err"] = f"{type(e).__name__}: {str(e)[:120]}"

    # 2. Vector Excel Forensics (Tier 1/2/3/cache) via CLI subprocess with 35s zero-timeout guard
    if VE_SCRIPT.exists() and fp.suffix.lower() in (".xlsx", ".xlsm"):
        tmp_json = Path("/tmp") / f"c37_ve_{os.getpid()}_{abs(hash(fp_str)) % 1000000}.json"
        try:
            subprocess.run(
                [VENV_PY, str(VE_SCRIPT), fp_str, "--out-json", str(tmp_json)],
                capture_output=True, text=True, timeout=35,
            )
            if tmp_json.exists():
                vj = json.loads(tmp_json.read_text(encoding="utf-8", errors="replace"))
                for item in (vj if isinstance(vj, list) else [vj]):
                    if isinstance(item, dict):
                        for key in ("findings", "anomalies", "tier1", "tier2", "tier3", "alerts"):
                            val = item.get(key)
                            if isinstance(val, list):
                                for x in val:
                                    if isinstance(x, dict):
                                        sev = str(x.get("severity", x.get("tier", x.get("level", "")))).upper()
                                        if any(k in sev for k in ("HIGH", "CRITICAL", "TIER1", "TIER2", "TIER_1", "TIER_2", "L1", "L2", "MED")):
                                            rec["ve_hits"].append(x)
                rec["ve_hits"] = rec["ve_hits"][:40]
        except Exception as e:
            rec["ve_err"] = f"{type(e).__name__}: {str(e)[:80]}"
        finally:
            tmp_json.unlink(missing_ok=True)

    # 3. Custom C37-D1..D4 detectors
    try:
        sheets = extract_sheet_matrices(fp)
        rec["c37"] = run_c37_custom_detectors(fp, sheets)
    except Exception as e:
        rec["c37_err"] = f"{type(e).__name__}: {str(e)[:120]}"

    rec["elapsed_s"] = round(time.time() - t0, 2)
    return rec


def run_statcheck_on_texts():
    """Run automated statcheck (t, F, r, chi2) across ALL cached PMC XMLs + PubMed abstracts of all 4 labs!"""
    pat_t = re.compile(r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)", re.I)
    pat_f = re.compile(r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)", re.I)
    pat_chi = re.compile(r"(?:χ2|chi2|chi-square)\s*\(\s*(\d+)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)", re.I)

    checked_tuples = 0
    inconsistencies = []
    papers_with_xml = 0

    for lab, plist in S1["lab_papers"].items():
        for p in plist:
            txt = p.get("abstract", "")
            pmcid = p.get("pmcid", "")
            if pmcid:
                xp = XML_DIR / f"{pmcid}.xml"
                if xp.exists():
                    papers_with_xml += 1
                    raw = xp.read_text(encoding="utf-8", errors="ignore")
                    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw))

            for m in pat_t.finditer(txt):
                df, tv, op, pv = float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4))
                if df < 1 or df > 100000 or pv > 1.0:
                    continue
                checked_tuples += 1
                p_calc = float(2.0 * stats.t.sf(abs(tv), df))
                gross = False
                if op in ("<", "≤") and pv <= 0.0501 and p_calc > pv + 0.02 and p_calc > 0.06:
                    gross = True
                elif op == "=" and abs(p_calc - pv) > 0.02 and ((pv < 0.05) != (p_calc < 0.05)):
                    gross = True
                if gross:
                    inconsistencies.append({
                        "lab": lab, "pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"],
                        "test": f"t({df:g})={tv}, p{op}{pv}", "p_recomputed": round(p_calc, 6),
                        "snippet": txt[max(0, m.start()-60):m.end()+60],
                    })

            for m in pat_f.finditer(txt):
                df1, df2, fv, op, pv = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), float(m.group(5))
                if df1 < 1 or df2 < 1 or df2 > 100000 or pv > 1.0:
                    continue
                checked_tuples += 1
                p_calc = float(stats.f.sf(fv, df1, df2))
                gross = False
                if op in ("<", "≤") and pv <= 0.0501 and p_calc > pv + 0.02 and p_calc > 0.06:
                    gross = True
                elif op == "=" and abs(p_calc - pv) > 0.02 and ((pv < 0.05) != (p_calc < 0.05)):
                    gross = True
                if gross:
                    inconsistencies.append({
                        "lab": lab, "pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"],
                        "test": f"F({df1:g},{df2:g})={fv}, p{op}{pv}", "p_recomputed": round(p_calc, 6),
                        "snippet": txt[max(0, m.start()-60):m.end()+60],
                    })

            for m in pat_chi.finditer(txt):
                df, cv, op, pv = float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4))
                if df < 1 or df > 1000 or pv > 1.0:
                    continue
                checked_tuples += 1
                p_calc = float(stats.chi2.sf(cv, df))
                gross = False
                if op in ("<", "≤") and pv <= 0.0501 and p_calc > pv + 0.02 and p_calc > 0.06:
                    gross = True
                elif op == "=" and abs(p_calc - pv) > 0.02 and ((pv < 0.05) != (p_calc < 0.05)):
                    gross = True
                if gross:
                    inconsistencies.append({
                        "lab": lab, "pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"],
                        "test": f"chi2({df:g})={cv}, p{op}{pv}", "p_recomputed": round(p_calc, 6),
                        "snippet": txt[max(0, m.start()-60):m.end()+60],
                    })

    return {"papers_with_fulltext_xml": papers_with_xml, "stat_tuples_checked": checked_tuples, "gross_decision_errors": inconsistencies}


def run_geo_audit():
    """Run sequencing_rng_detector on all downloaded GEO expression matrices."""
    geo_findings = []
    if GEO_ROOT.exists():
        for fp in sorted(GEO_ROOT.rglob("*")):
            if fp.is_file() and fp.stat().st_size > 1000:
                try:
                    res = srd.scan_expression_file(str(fp))
                    geo_findings.append({"file": str(fp.relative_to(GEO_ROOT)), "size_kb": round(fp.stat().st_size/1024, 1), "findings": res.get("findings", []), "stats": res.get("stats", {})})
                except Exception as e:
                    geo_findings.append({"file": str(fp.relative_to(GEO_ROOT)), "err": f"{type(e).__name__}: {str(e)[:120]}"})
    return geo_findings


def main():
    t0 = time.time()
    tasks = []
    for pm, info in sorted(S2.get("final_disk_by_pmid", {}).items()):
        for fstr in info["files"]:
            tasks.append((info["lab"], pm, fstr))

    print(f"Launching 20-core C37 forensic sweep across {len(tasks)} spreadsheets ({len(S2.get('final_disk_by_pmid', {}))} NEW papers across 4 labs)...")
    records = []
    with ProcessPoolExecutor(max_workers=20) as ex:
        futs = {ex.submit(scan_one_workbook, t): t for t in tasks}
        done = 0
        for fut in as_completed(futs):
            rec = fut.result()
            records.append(rec)
            done += 1
            n_l1 = len(rec["frh_l1"])
            c37 = rec.get("c37", {})
            n_c37 = len(c37.get("d1_mean_sem_lock", [])) + len(c37.get("d2_rounded_affine", [])) + len(c37.get("d3_permuted_shift", [])) + len(c37.get("d4_clinical_arith_lockstep", []))
            if n_l1 or n_c37 or len(rec["ve_hits"]) >= 3:
                print(f"  [{done:3d}/{len(tasks)}] SIGNAL {rec['lab']:28s} PMID={rec['pmid']} {rec['file'][:34]:34s} | FRH_L1={n_l1} FRH_L2={len(rec['frh_l2'])} VE={len(rec['ve_hits'])} C37={n_c37} ({rec['elapsed_s']}s)")
            elif done % 25 == 0:
                print(f"  [{done:3d}/{len(tasks)}] progress ({time.time()-t0:.1f}s)...")

    # Cross-paper block matching across all 144 workbooks!
    hash_map = defaultdict(list)
    for rec in records:
        for h, sn, col, sig in rec.get("c37", {}).get("block_hashes", []):
            hash_map[h].append((rec["lab"], rec["pmid"], rec["file"], sn, col, sig))
    cross_paper_matches = []
    for h, items in hash_map.items():
        pmids = {x[1] for x in items}
        if len(pmids) >= 2:
            cross_paper_matches.append({"hash": h, "pmids": sorted(pmids), "occurrences": items[:6]})

    print("\nRunning full-text XML & abstract statcheck across all 4 labs...")
    st_res = run_statcheck_on_texts()
    print(f"  Statcheck: {st_res['papers_with_fulltext_xml']} fulltext XMLs, {st_res['stat_tuples_checked']} stat tuples checked, {len(st_res['gross_decision_errors'])} gross decision errors")

    print("\nRunning sequencing_rng_detector on downloaded GEO matrices...")
    geo_res = run_geo_audit()
    print(f"  GEO matrices scanned: {len(geo_res)}")

    print(f"\n=== SWEEP COMPLETE ({time.time()-t0:.1f}s) ===")
    print(f"  Cross-paper exact float block matches: {len(cross_paper_matches)}")

    # Print per-lab candidate summary
    by_lab_pmids = defaultdict(set)
    cand_pmids = defaultdict(set)
    for r in records:
        by_lab_pmids[r["lab"]].add(r["pmid"])
        c37 = r.get("c37", {})
        if r["frh_l1"] or r["frh_l2"] or r["ve_hits"] or c37.get("d1_mean_sem_lock") or c37.get("d2_rounded_affine") or c37.get("d3_permuted_shift") or c37.get("d4_clinical_arith_lockstep"):
            cand_pmids[r["lab"]].add(r["pmid"])
    for lab in ("Lab1_QiubaiLi_AnbinHuang", "Lab2_PingLiu", "Lab3_NingWu", "Lab4_BiFengLiu_PengChen_YuXue"):
        print(f"  {lab:32s}: audited={len(by_lab_pmids[lab]):2d} papers | candidates_to_manually_verify={len(cand_pmids[lab]):2d} {sorted(cand_pmids[lab])}")

    out = {
        "elapsed_s": round(time.time() - t0, 1),
        "total_workbooks": len(records),
        "records": records,
        "cross_paper_matches": cross_paper_matches,
        "statcheck": st_res,
        "geo_audit": geo_res,
    }
    (OUT_DIR / "step3_sweep_results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print("DONE! Saved step3_sweep_results.json")


if __name__ == "__main__":
    main()

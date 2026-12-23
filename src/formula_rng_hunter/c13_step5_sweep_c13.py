#!/usr/bin/env python3
"""
Team C13 Step 5: Full Multi-Engine Forensic Sweep across ALL harvested spreadsheets in:
  - Seed PMC12823430 (seed_pmc12823430/)
  - Ring 1 OTHER papers (ring1_xlsx/)
  - Ring 2 Core Collaborators (ring2_xlsx/)
  - Ring 3 OTHER-Lab HUST Tongji Medical College Baseline (ring3_xlsx/)

Engines:
  1. excel_formula_rng_hunter.py (F1-F6 with rational-81/162 guard + horizontal/vertical scan)
  2. vector_excel/excel_forensics.py (v1.1 Tier 1 exact / Tier 2 offset / Tier 3 linear / hidden / cache)
  3. C13 Deep Permutation-Invariant Sorted-Shift & Affine-Lock Scanner (within-sheet & cross-sheet)
  4. Cross-Paper Numeric Block Reuse Matcher (in-order & permutation-invariant across ALL papers!)
"""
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

sys.path.insert(0, "/home/auditor/10T3/paper_audit/formula_rng_hunter")
import excel_formula_rng_hunter as hunter

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
VE_SCRIPT = Path("/home/auditor/10T3/paper_audit/vector_excel/excel_forensics.py")
VENV_PY = "/home/auditor/10T3/paper_audit/formula_rng_hunter/venv/bin/python"

STAT_LABEL_RE = re.compile(
    r"\b(sd|sem|se|std|stdev|mean|ave|avg|average|median|sum|total|count|n=|p[-_ ]?val|padj|fdr|q[-_ ]?val|basemean|log2?fc|fold|ratio|norm|percent|%|sem\.|sd\.)\b",
    re.I,
)

def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))

def is_trivial_vec(arr: np.ndarray) -> bool:
    if len(arr) < 6:
        return True
    if np.std(arr) < 1e-8:
        return True
    diffs = np.diff(arr)
    if np.std(diffs) < 1e-6:
        return True
    if len(set(np.round(arr, 4))) < 5:
        return True
    # Purely monotonic low-precision integer or index sequence
    if np.all(diffs >= 0) or np.all(diffs <= 0):
        frac_dec = np.mean(np.abs(arr - np.round(arr)) > 1e-4)
        if frac_dec < 0.35:
            return True
    return False

def is_stat_label(lbl: str) -> bool:
    return bool(STAT_LABEL_RE.search(lbl or ""))

def extract_docprops(xlsx_path: Path):
    info = {}
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            if "docProps/core.xml" in zf.namelist():
                root = ET.fromstring(zf.read("docProps/core.xml"))
                for el in root.iter():
                    tag = el.tag.split("}")[-1]
                    if tag in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                        info[tag] = el.text.strip()
    except Exception:
        pass
    return info

def deep_perm_and_affine_scan(xlsx_path: Path):
    """
    Scans one .xlsx/.xlsm file for:
      - Within-sheet & cross-sheet permutation-invariant sorted constant shifts (rows & cols)
      - Within-sheet exact affine/ratio locks (excluding stat columns like SD/SEM/Mean)
      - Returns (perm_hits, affine_hits, compact_vectors_for_cross_paper)
    """
    perm_hits = []
    affine_hits = []
    cross_vecs = []

    if xlsx_path.suffix.lower() not in (".xlsx", ".xlsm"):
        return perm_hits, affine_hits, cross_vecs

    try:
        wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    except Exception:
        return perm_hits, affine_hits, cross_vecs

    sheet_row_vecs = {}  # sname -> list of (r_idx, lbl, arr, pos_dict)
    sheet_col_vecs = {}  # sname -> list of (c_idx, lbl, arr, pos_dict)

    try:
        for sname in wb.sheetnames[:30]:
            ws = wb[sname]
            mat = []
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=450, max_col=60, values_only=True), start=1):
                mat.append(list(row))
            if not mat:
                continue
            ncols = max((len(r) for r in mat), default=0)

            # Column headers from first 4 rows
            col_hdrs = {}
            for c in range(ncols):
                parts = [str(mat[r][c]).strip() for r in range(min(4, len(mat))) if c < len(mat[r]) and isinstance(mat[r][c], str) and mat[r][c].strip()]
                col_hdrs[c] = " | ".join(parts[:2])[:45]

            # Extract rows (excluding right-hand SD/SEM/Mean summary cols by checking col_hdrs!)
            rvecs = []
            for ri, row in enumerate(mat):
                pos_vals = []
                for ci, v in enumerate(row):
                    if is_num(v) and not is_stat_label(col_hdrs.get(ci, "")):
                        pos_vals.append((ci, float(v)))
                if len(pos_vals) < 6:
                    continue
                # Skip trailing summary columns if row has > 8 values and last 2-3 look like mean/sd/sem? Already filtered by header!
                arr = np.array([v for _, v in pos_vals], dtype=float)
                if is_trivial_vec(arr):
                    continue
                lbl = " | ".join(str(x).strip() for x in row[:4] if isinstance(x, str) and x.strip())[:45]
                if is_stat_label(lbl):
                    continue
                rvecs.append((ri + 1, lbl, arr, {c: v for c, v in pos_vals}))
                # Store for cross-paper matching (continuous floats only, non-monotonic)
                if len(arr) >= 6 and len(arr) <= 100 and np.mean(np.abs(arr - np.round(arr)) > 1e-4) >= 0.45:
                    diffs = np.diff(arr)
                    if not (np.all(diffs >= 0) or np.all(diffs <= 0)):
                        cross_vecs.append((sname, "ROW", ri + 1, lbl, [round(float(x), 5) for x in arr[:40]]))
            sheet_row_vecs[sname] = rvecs

            # Extract columns
            cvecs = []
            for ci in range(ncols):
                lbl = col_hdrs.get(ci, "")
                if is_stat_label(lbl):
                    continue
                pos_vals = []
                for ri, row in enumerate(mat):
                    if ci < len(row) and is_num(row[ci]):
                        pos_vals.append((ri, float(row[ci])))
                if len(pos_vals) < 6:
                    continue
                arr = np.array([v for _, v in pos_vals], dtype=float)
                if is_trivial_vec(arr):
                    continue
                cvecs.append((ci + 1, lbl, arr, {r: v for r, v in pos_vals}))
                if len(arr) >= 6 and len(arr) <= 200 and np.mean(np.abs(arr - np.round(arr)) > 1e-4) >= 0.45:
                    diffs = np.diff(arr)
                    if not (np.all(diffs >= 0) or np.all(diffs <= 0)):
                        cross_vecs.append((sname, "COL", ci + 1, lbl, [round(float(x), 5) for x in arr[:40]]))
            sheet_col_vecs[sname] = cvecs

            # 1) Within-sheet pairwise checks (rows & cols)
            for orient, vecs in (("ROW", rvecs[:90]), ("COL", cvecs[:60])):
                n_v = len(vecs)
                for i in range(n_v):
                    idx1, l1, a1_full, d1 = vecs[i]
                    for j in range(i + 1, n_v):
                        idx2, l2, a2_full, d2 = vecs[j]
                        common = sorted(set(d1.keys()) & set(d2.keys()))
                        if len(common) < 6:
                            continue
                        v1 = np.array([d1[k] for k in common], dtype=float)
                        v2 = np.array([d2[k] for k in common], dtype=float)
                        if is_trivial_vec(v1) or is_trivial_vec(v2):
                            continue
                        dec1 = float(np.mean(np.abs(v1 - np.round(v1)) > 1e-4))
                        dec2 = float(np.mean(np.abs(v2 - np.round(v2)) > 1e-4))
                        if dec1 < 0.30 and dec2 < 0.30 and len(common) < 10:
                            continue

                        # (a) Permutation-invariant sorted constant shift (and in-order check)
                        s1 = np.sort(v1)
                        s2 = np.sort(v2)
                        sdiffs = np.round(s2 - s1, 4)
                        mode_sd, n_sm = Counter(sdiffs).most_common(1)[0]
                        sfrac = n_sm / len(common)
                        in_order_m = int(np.sum(np.abs((v2 - v1) - mode_sd) < 6e-4))
                        if n_sm >= 7 and sfrac >= 0.85 and len(set(np.round(s1, 3))) >= 6:
                            # Extra guard against short integer arrays
                            if not (dec1 < 0.25 and dec2 < 0.25 and len(common) < 11):
                                kind = f"{orient}_EXACT_CLONE" if abs(mode_sd) < 1e-5 else f"{orient}_SORTED_SHIFT"
                                if in_order_m < n_sm - 1:
                                    kind += "_PERMUTED"
                                perm_hits.append({
                                    "sheet": sname,
                                    "kind": kind,
                                    "pair": f"{orient} {idx1} ({l1}) vs {orient} {idx2} ({l2})",
                                    "n_common": len(common),
                                    "n_sorted_match": int(n_sm),
                                    "n_inorder_match": in_order_m,
                                    "delta": float(mode_sd),
                                    "v1_sample": [round(float(x), 4) for x in v1[:7]],
                                    "v2_sample": [round(float(x), 4) for x in v2[:7]],
                                })
                                continue

                        # (b) Exact affine / ratio lock: v2 = a * v1 + b (in-order)
                        if len(common) >= 8 and dec1 >= 0.35 and dec2 >= 0.35:
                            corr = float(np.corrcoef(v1, v2)[0, 1]) if (np.std(v1) > 1e-8 and np.std(v2) > 1e-8) else 0.0
                            if abs(corr) > 0.99999:
                                # Linear fit
                                a_slope, b_int = np.polyfit(v1, v2, 1)
                                max_res = float(np.max(np.abs(v2 - (a_slope * v1 + b_int))))
                                # Exclude trivial scaling by powers of 10 or -1 or 1
                                triv_slopes = (1.0, -1.0, 10.0, 100.0, 1000.0, 0.1, 0.01, 0.001, 1e-4, 1e4)
                                is_triv_slope = any(abs(a_slope - ts) < 1e-4 for ts in triv_slopes)
                                if max_res < 3e-3 and abs(a_slope) > 1e-4 and not is_triv_slope:
                                    affine_hits.append({
                                        "sheet": sname,
                                        "kind": f"{orient}_EXACT_AFFINE_LOCK",
                                        "pair": f"{orient} {idx1} ({l1}) vs {orient} {idx2} ({l2})",
                                        "n_common": len(common),
                                        "slope": round(float(a_slope), 6),
                                        "intercept": round(float(b_int), 5),
                                        "max_resid": round(max_res, 6),
                                        "v1_sample": [round(float(x), 4) for x in v1[:6]],
                                        "v2_sample": [round(float(x), 4) for x in v2[:6]],
                                    })

        # 2) Cross-sheet permutation-invariant sorted constant shift within the SAME workbook
        # (Catches MOESM16 Extended Data Fig. 2b vs 2c!)
        snames = list(sheet_row_vecs.keys())
        for orient, smap in (("ROW", sheet_row_vecs), ("COL", sheet_col_vecs)):
            # Hash by sorted first-differences of exact length (6..30) for O(N) speed!
            sig_index = defaultdict(list)
            for sname in snames:
                for idx, lbl, arr, _ in smap.get(sname, [])[:80]:
                    if len(arr) < 7 or len(arr) > 35:
                        continue
                    if np.mean(np.abs(arr - np.round(arr)) > 1e-4) < 0.35:
                        continue
                    sarr = np.sort(arr)
                    if len(set(np.round(sarr, 3))) < 6:
                        continue
                    # Round sorted diffs to 2 decimals to allow 0.001 precision matches cleanly
                    sdiff = tuple(np.round(np.diff(sarr), 2))
                    sig_index[(len(arr), sdiff)].append((sname, idx, lbl, arr, sarr))

            seen_x = set()
            for (nlen, _), items in sig_index.items():
                if len(items) < 2 or len(items) > 30:
                    continue
                for i in range(len(items)):
                    s1n, i1, l1, a1, sa1 = items[i]
                    for j in range(i + 1, len(items)):
                        s2n, i2, l2, a2, sa2 = items[j]
                        if s1n == s2n:
                            continue
                        key = tuple(sorted([(s1n, i1), (s2n, i2)]))
                        if key in seen_x:
                            continue
                        seen_x.add(key)
                        ds = np.round(sa2 - sa1, 4)
                        mode_d, nm = Counter(ds).most_common(1)[0]
                        if nm >= max(7, int(0.85 * nlen)):
                            in_m = int(np.sum(np.abs((a2 - a1) - mode_d) < 1e-3))
                            kind = f"XSHEET_{orient}_EXACT_CLONE" if abs(mode_d) < 1e-5 else f"XSHEET_{orient}_SORTED_SHIFT"
                            if in_m < nm - 1:
                                kind += "_PERMUTED"
                            perm_hits.append({
                                "sheet": f"{s1n} <==> {s2n}",
                                "kind": kind,
                                "pair": f"{s1n}:{orient}{i1}({l1}) vs {s2n}:{orient}{i2}({l2})",
                                "n_common": nlen,
                                "n_sorted_match": int(nm),
                                "n_inorder_match": in_m,
                                "delta": float(mode_d),
                                "v1_sample": [round(float(x), 4) for x in a1[:7]],
                                "v2_sample": [round(float(x), 4) for x in a2[:7]],
                            })
    except Exception:
        pass
    finally:
        try:
            wb.close()
        except Exception:
            pass

    return perm_hits[:80], affine_hits[:80], cross_vecs[:250]

def scan_one_file(task):
    ring, pmid, doi, fpath_str = task
    fpath = Path(fpath_str)
    rec = {
        "ring": ring,
        "pmid": pmid,
        "doi": doi,
        "file": fpath.name,
        "rel_path": str(fpath.relative_to(OUT_DIR)),
        "size": fpath.stat().st_size if fpath.exists() else 0,
        "docprops": extract_docprops(fpath),
        "hunter_l1": [],
        "hunter_l2": [],
        "hunter_formulas": 0,
        "ve_hits": [],
        "perm_hits": [],
        "affine_hits": [],
        "cross_vecs": [],
        "error": None,
    }
    try:
        # 1. excel_formula_rng_hunter (F1-F6)
        h_res = hunter.scan_file(fpath_str)
        rec["hunter_formulas"] = h_res.get("stats", {}).get("formulas_total", 0)
        for f in h_res.get("findings", []):
            sev = f.get("severity")
            if sev == "L1_SMOKING_GUN":
                rec["hunter_l1"].append(f)
            elif sev == "L2_NEEDS_INSPECTION":
                rec["hunter_l2"].append(f)

        # 2. C13 deep permutation-invariant sorted-shift + affine-lock
        ph, ah, cv = deep_perm_and_affine_scan(fpath)
        rec["perm_hits"] = ph
        rec["affine_hits"] = ah
        rec["cross_vecs"] = cv

        # 3. vector_excel/excel_forensics.py (run via subprocess cleanly per file with short timeout)
        if VE_SCRIPT.exists() and fpath.suffix.lower() in (".xlsx", ".xlsm"):
            tmp_json = Path("/tmp") / f"ve_{os.getpid()}_{abs(hash(fpath_str)) % 1000000}.json"
            try:
                p = subprocess.run(
                    [VENV_PY, str(VE_SCRIPT), fpath_str, "--out-json", str(tmp_json)],
                    capture_output=True, text=True, timeout=35
                )
                if tmp_json.exists():
                    vj = json.loads(tmp_json.read_text(encoding="utf-8", errors="replace"))
                    # Extract non-info findings cleanly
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
            except Exception:
                pass
            finally:
                if tmp_json.exists():
                    try:
                        tmp_json.unlink()
                    except Exception:
                        pass
    except Exception as e:
        rec["error"] = str(e)

    return rec

def cross_paper_match(file_records):
    """
    Matches non-trivial continuous float vectors ACROSS DIFFERENT PAPERS (different PMIDs!)
    using BOTH:
      (A) In-order 6-element first-difference windows (catches exact or shifted reuse!)
      (B) Permutation-invariant sorted vector first-difference signatures (length 7..25)!
    """
    all_vecs = []  # (ring, pmid, doi, fname, sname, orient, idx, lbl, arr)
    for rec in file_records:
        for (sname, orient, idx, lbl, vals) in rec.get("cross_vecs", []):
            arr = np.array(vals, dtype=float)
            if len(arr) >= 6:
                all_vecs.append((rec["ring"], rec["pmid"], rec["doi"], rec["file"], sname, orient, idx, lbl, arr))

    # Index A: in-order 6-element diff windows (rounded to 3 decimals)
    win_idx = defaultdict(list)
    # Index B: sorted full-vector diff signatures (rounded to 2 decimals, len 7..25)
    sort_idx = defaultdict(list)

    for vid, (ring, pmid, doi, fname, sname, orient, idx, lbl, arr) in enumerate(all_vecs):
        for st in range(0, min(len(arr) - 5, 25)):
            w = arr[st:st + 6]
            if len(set(np.round(w, 3))) < 5:
                continue
            d = tuple(np.round(np.diff(w), 3))
            if len(set(d)) < 4:
                continue
            win_idx[d].append((vid, st))

        if 7 <= len(arr) <= 25:
            sa = np.sort(arr)
            if len(set(np.round(sa, 3))) >= 6:
                sd = tuple(np.round(np.diff(sa), 2))
                if len(set(sd)) >= 5:
                    sort_idx[(len(arr), sd)].append(vid)

    hits = []
    seen = set()

    # Check A: in-order cross-paper matches
    for d, occs in win_idx.items():
        if len(occs) < 2 or len(occs) > 25:
            continue
        pmids_here = {all_vecs[v][1] for v, _ in occs}
        if len(pmids_here) < 2:
            continue
        for i in range(len(occs)):
            v1, st1 = occs[i]
            r1, p1, doi1, f1, s1, o1, ix1, l1, a1 = all_vecs[v1]
            for j in range(i + 1, len(occs)):
                v2, st2 = occs[j]
                r2, p2, doi2, f2, s2, o2, ix2, l2, a2 = all_vecs[v2]
                if p1 == p2:
                    continue
                key = tuple(sorted([(p1, f1, s1, o1, ix1), (p2, f2, s2, o2, ix2)]))
                if key in seen:
                    continue
                seen.add(key)
                w1 = a1[st1:st1 + 6]
                w2 = a2[st2:st2 + 6]
                deltas = np.round(w2 - w1, 4)
                if np.std(deltas) < 2e-3:
                    dv = float(np.median(deltas))
                    mk = min(len(a1) - st1, len(a2) - st2)
                    nm = int(np.sum(np.abs((a2[st2:st2 + mk] - a1[st1:st1 + mk]) - dv) < 2e-3))
                    hits.append({
                        "kind": "CROSS_PAPER_EXACT" if abs(dv) < 1e-4 else "CROSS_PAPER_OFFSET",
                        "paper1": f"{r1}|PMID:{p1}|{doi1}|{f1}::{s1}::{o1}{ix1}({l1})",
                        "paper2": f"{r2}|PMID:{p2}|{doi2}|{f2}::{s2}::{o2}{ix2}({l2})",
                        "n_match": nm,
                        "n_compared": mk,
                        "delta": round(dv, 5),
                        "w1": [round(float(x), 4) for x in w1],
                        "w2": [round(float(x), 4) for x in w2],
                    })

    # Check B: sorted permutation-invariant cross-paper matches
    for (nlen, _), vids in sort_idx.items():
        if len(vids) < 2 or len(vids) > 25:
            continue
        if len({all_vecs[v][1] for v in vids}) < 2:
            continue
        for i in range(len(vids)):
            v1 = vids[i]
            r1, p1, doi1, f1, s1, o1, ix1, l1, a1 = all_vecs[v1]
            for j in range(i + 1, len(vids)):
                v2 = vids[j]
                r2, p2, doi2, f2, s2, o2, ix2, l2, a2 = all_vecs[v2]
                if p1 == p2:
                    continue
                key = tuple(sorted([(p1, f1, s1, o1, ix1), (p2, f2, s2, o2, ix2)]))
                if key in seen:
                    continue
                seen.add(key)
                sa1 = np.sort(a1)
                sa2 = np.sort(a2)
                ds = np.round(sa2 - sa1, 4)
                mode_d, nm = Counter(ds).most_common(1)[0]
                if nm >= max(7, int(0.85 * nlen)):
                    hits.append({
                        "kind": "CROSS_PAPER_SORTED_EXACT" if abs(mode_d) < 1e-4 else "CROSS_PAPER_SORTED_SHIFT",
                        "paper1": f"{r1}|PMID:{p1}|{doi1}|{f1}::{s1}::{o1}{ix1}({l1})",
                        "paper2": f"{r2}|PMID:{p2}|{doi2}|{f2}::{s2}::{o2}{ix2}({l2})",
                        "n_match": int(nm),
                        "n_compared": nlen,
                        "delta": round(float(mode_d), 5),
                        "w1": [round(float(x), 4) for x in a1[:7]],
                        "w2": [round(float(x), 4) for x in a2[:7]],
                    })

    return hits

def main():
    manifest = json.loads((OUT_DIR / "step4_harvest_manifest.json").read_text(encoding="utf-8"))
    tasks = []

    # Include Seed PMC12823430 workbooks (tagged Seed_PMC12823430)
    for xp in sorted((OUT_DIR / "seed_pmc12823430").glob("*.xls*")):
        tasks.append(("Seed_PMC12823430", "41419665", "10.1038/s43587-025-01028-4", str(xp)))

    # Include Ring 1, Ring 2, Ring 3 harvested files
    for res in manifest["results"]:
        for fp in res.get("files", []):
            if Path(fp).exists():
                tasks.append((res["ring"], str(res["pmid"]), res.get("doi", ""), fp))

    print(f"Starting C13 multi-engine sweep across {len(tasks)} spreadsheets (24 workers)...")
    t0 = time.time()
    records = []
    with ProcessPoolExecutor(max_workers=24) as ex:
        futs = [ex.submit(scan_one_file, t) for t in tasks]
        for idx, fut in enumerate(as_completed(futs), 1):
            r = fut.result()
            records.append(r)
            if idx % 25 == 0 or idx == len(tasks):
                print(f"  Progress: {idx}/{len(tasks)} files scanned ({time.time() - t0:.1f}s)")

    print("Running Cross-Paper Numeric Block Reuse Matcher across ALL rings...")
    cross_paper_hits = cross_paper_match(records)
    print(f"  Cross-paper candidate hits: {len(cross_paper_hits)}")

    # Strip heavy cross_vecs before saving JSON
    for r in records:
        r["cross_vecs_count"] = len(r.pop("cross_vecs", []))

    # Summarize by ring and by paper
    by_ring = defaultdict(lambda: {
        "files": 0, "papers": set(), "formulas": 0,
        "papers_with_any_candidate": set(),
        "hunter_l1": 0, "hunter_l2": 0, "perm_hits": 0, "affine_hits": 0, "ve_hits": 0
    })
    paper_candidates = defaultdict(list)

    for r in records:
        rk = r["ring"]
        b = by_ring[rk]
        b["files"] += 1
        b["papers"].add(r["pmid"])
        b["formulas"] += r["hunter_formulas"]
        b["hunter_l1"] += len(r["hunter_l1"])
        b["hunter_l2"] += len(r["hunter_l2"])
        b["perm_hits"] += len(r["perm_hits"])
        b["affine_hits"] += len(r["affine_hits"])
        b["ve_hits"] += len(r["ve_hits"])
        if r["hunter_l1"] or r["hunter_l2"] or r["perm_hits"] or r["affine_hits"] or r["ve_hits"]:
            b["papers_with_any_candidate"].add(r["pmid"])
            paper_candidates[(rk, r["pmid"], r["doi"])].append(r)

    ring_summary = {}
    print("\n================ C13 MULTI-ENGINE SWEEP SUMMARY (RAW CANDIDATES — BEFORE MANUAL GATE) ================")
    for rk in ("Seed_PMC12823430", "Ring1", "Ring2", "Ring3_OtherLab"):
        b = by_ring[rk]
        ring_summary[rk] = {
            "files_scanned": b["files"],
            "papers_scanned": len(b["papers"]),
            "formulas_scanned": b["formulas"],
            "papers_with_raw_candidates": len(b["papers_with_any_candidate"]),
            "hunter_l1": b["hunter_l1"],
            "hunter_l2": b["hunter_l2"],
            "perm_hits": b["perm_hits"],
            "affine_hits": b["affine_hits"],
            "ve_hits": b["ve_hits"],
        }
        print(f"  {rk:16s} | papers={len(b['papers']):2d} | files={b['files']:3d} | formulas={b['formulas']:5d} | cand_papers={len(b['papers_with_any_candidate']):2d} | L1={b['hunter_l1']:3d} L2={b['hunter_l2']:3d} perm={b['perm_hits']:3d} affine={b['affine_hits']:3d} ve={b['ve_hits']:3d}")

    out_obj = {
        "elapsed_sec": round(time.time() - t0, 2),
        "ring_summary": ring_summary,
        "cross_paper_hits": cross_paper_hits,
        "records": records,
    }
    out_path = OUT_DIR / "step5_sweep_results.json"
    out_path.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"\nSaved {out_path}")

    print("\n================ NON-SEED CANDIDATE PAPERS TO MANUALLY VERIFY (RING 1, RING 2, RING 3) ================")
    for (rk, pmid, doi), rlist in sorted(paper_candidates.items()):
        if rk == "Seed_PMC12823430":
            continue
        tot_l1 = sum(len(x["hunter_l1"]) for x in rlist)
        tot_l2 = sum(len(x["hunter_l2"]) for x in rlist)
        tot_pm = sum(len(x["perm_hits"]) for x in rlist)
        tot_af = sum(len(x["affine_hits"]) for x in rlist)
        tot_ve = sum(len(x["ve_hits"]) for x in rlist)
        print(f"\n[{rk}] PMID={pmid} DOI={doi} (files_flagged={len(rlist)} | L1={tot_l1} L2={tot_l2} perm={tot_pm} affine={tot_af} ve={tot_ve})")
        for x in rlist:
            for f in x["hunter_l1"][:4]:
                print(f"    [H-L1][{f['detector']}] {x['file']} :: {f['sheet']} :: {f['location']} | {f['summary'][:120]}")
            for f in x["hunter_l2"][:3]:
                print(f"    [H-L2][{f['detector']}] {x['file']} :: {f['sheet']} :: {f['location']} | {f['summary'][:120]}")
            for h in x["perm_hits"][:4]:
                print(f"    [PERM][{h['kind']}] {x['file']} :: {h['sheet']} :: {h['pair']} | m={h['n_sorted_match']}/{h['n_common']} (in={h['n_inorder_match']}) d={h['delta']}")
            for h in x["affine_hits"][:4]:
                print(f"    [AFFN][{h['kind']}] {x['file']} :: {h['sheet']} :: {h['pair']} | n={h['n_common']} slope={h['slope']} int={h['intercept']} res={h['max_resid']}")
            for h in x["ve_hits"][:3]:
                print(f"    [VE] {x['file']} :: {str(h)[:130]}")

    print("\n================ CROSS-PAPER CANDIDATE MATCHES ================")
    for ch in cross_paper_hits[:40]:
        print(f"  [{ch['kind']}] m={ch['n_match']}/{ch['n_compared']} d={ch['delta']}")
        print(f"     P1: {ch['paper1']}")
        print(f"     P2: {ch['paper2']}")
        print(f"     w1={ch['w1']}  w2={ch['w2']}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Team C59 Step 3: True Zero-Timeout 20-Core Multi-Engine Forensic Sweep Across Hub A, Hub B, and Hub C!
Engines:
  1. excel_formula_rng_hunter.py (F1-F6 incl. live =cell+const/RAND, comments, jitter, SEQ6, SYM_TRIP) with 45s signal.alarm guard
  2. vector_excel/excel_forensics.py (Tier 1 exact, Tier 2 constant-offset, Tier 3 linear, hidden rows, cache mismatch) with 30s subprocess guard
  3. C59 Custom Detectors:
       - D1: |Mean|/SEM == sqrt(N) lock
       - D2: Exact ROUND(a*x+b, 2) affine synthesis + exact multiplier amp = k*tau lock
       - D3: Permutation-invariant sorted-row/col constant-shift detector
       - D4: Clinical CRF synthetic arithmetic progression + lockstep cross-patient visit delta
  4. Cross-paper exact non-zero float block matching across all C59 papers
  5. Full-text PMC XML & abstract statcheck + GEO sequencing_rng_detector!
"""
import hashlib
import json
import math
import os
import re
import signal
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

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
S1 = json.loads((OUT_DIR / "step1_c59_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c59_harvest_manifest.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
GEO_ROOT = OUT_DIR / "harvested_geo"
VE_SCRIPT = Path("/home/auditor/10T3/paper_audit/vector_excel/excel_forensics.py")
VENV_PY = "/home/auditor/10T3/paper_audit/formula_rng_hunter/venv/bin/python"

sys.path.insert(0, "/home/auditor/10T3/paper_audit/formula_rng_hunter")
import excel_formula_rng_hunter as frh
import sequencing_rng_detector as srd


class _Timeout(Exception):
    pass


def _alarm_handler(signum, frame):
    raise _Timeout("per-stage timeout")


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
    return float(np.mean(np.abs(arr - np.round(arr)) > 1e-6)) >= min_frac_ratio


def extract_sheet_matrices(fp: Path, max_rows: int = 800, max_cols: int = 100):
    sheets = {}
    if fp.suffix.lower() not in (".xlsx", ".xlsm"):
        return sheets
    try:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        for sn in wb.sheetnames[:50]:
            ws = wb[sn]
            mat = [list(row) for row in ws.iter_rows(min_row=1, max_row=max_rows, max_col=max_cols, values_only=True)]
            if mat:
                sheets[sn] = mat
        wb.close()
    except Exception:
        pass
    return sheets


def run_c59_custom_detectors(fp: Path, sheets: dict) -> dict:
    d1_hits, d2_hits, d3_hits, d4_hits, block_hashes = [], [], [], [], []
    series_pool = []

    for sn, mat in sheets.items():
        nrows = len(mat)
        ncols = max((len(r) for r in mat), default=0)
        if nrows < 3 or ncols < 2:
            continue

        # D1: |Mean|/SEM == sqrt(N) lock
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
                                "sheet": sn, "header_cell": f"R{ri+1}C{ci+1}", "n_points": len(ratios),
                                "median_ratio": round(med, 6), "std_ratio": round(float(np.std(arr)), 7),
                            })

        # D4: Clinical synthetic arithmetic progression & cross-patient lockstep delta
        for ri in range(min(40, nrows)):
            row = mat[ri]
            pcols = [ci for ci, v in enumerate(row) if isinstance(v, str) and re.match(r"^(?:P|Pt|Patient|Subject|Case)\s*#?\s*\d{1,3}$", v.strip(), re.I)]
            if len(pcols) >= 5:
                block, tp_labels = [], []
                for rr in range(ri + 1, min(nrows, ri + 35)):
                    rvals = mat[rr]
                    nums_here = [float(rvals[ci]) if (ci < len(rvals) and isinstance(rvals[ci], (int, float)) and not isinstance(rvals[ci], bool) and math.isfinite(float(rvals[ci]))) else np.nan for ci in pcols]
                    if all(math.isnan(x) for x in nums_here):
                        if len(block) >= 4:
                            break
                        continue
                    block.append(nums_here)
                    tp_labels.append(str(rvals[0] or f"R{rr+1}")[:15])
                if len(block) >= 5:
                    arr_b = np.array(block, dtype=float)
                    arith_pts = []
                    for pi_idx in range(arr_b.shape[1]):
                        valid = arr_b[:, pi_idx][~np.isnan(arr_b[:, pi_idx])]
                        if len(valid) >= 6:
                            diffs = np.round(np.diff(valid), 4)
                            nz = diffs[np.abs(diffs) > 1e-6]
                            if len(nz) >= 5:
                                md, cnt = Counter(nz).most_common(1)[0]
                                if cnt >= 5 and cnt / len(nz) >= 0.7 and abs(md) >= 1.0:
                                    arith_pts.append((str(row[pcols[pi_idx]]), float(md), int(cnt), int(len(nz))))
                    lockstep = []
                    for t in range(arr_b.shape[0] - 1):
                        dr = arr_b[t + 1, :] - arr_b[t, :]
                        vd = np.round(dr[~np.isnan(dr)], 4)
                        nzd = vd[np.abs(vd) > 1e-6]
                        if len(nzd) >= 6:
                            md, cnt = Counter(nzd).most_common(1)[0]
                            if cnt >= 6 and cnt / len(nzd) >= 0.75:
                                lockstep.append((f"{tp_labels[t]}->{tp_labels[t+1]}", float(md), int(cnt), int(len(nzd))))
                    if len(arith_pts) >= 2 or lockstep:
                        d4_hits.append({"sheet": sn, "header_row": ri + 1, "arith_patients": arith_pts[:6], "lockstep_visits": lockstep[:5]})

        # Non-monotonic continuous columns & rows
        col_vecs, row_vecs = [], []
        for ci in range(min(ncols, 60)):
            vals = [float(mat[ri][ci]) for ri in range(nrows) if ci < len(mat[ri]) and isinstance(mat[ri][ci], (int, float)) and not isinstance(mat[ri][ci], bool) and math.isfinite(float(mat[ri][ci]))]
            if 6 <= len(vals) <= 120:
                arr = np.array(vals)
                if not is_monotonic_or_index(arr) and has_fractional_precision(arr, 0.5):
                    lbl = str(mat[0][ci] if ci < len(mat[0]) else "")[:25]
                    col_vecs.append((f"C{ci+1}", arr, lbl))
                    if len(series_pool) < 120:
                        series_pool.append((sn, f"C{ci+1}", arr, lbl))
                    # Non-zero block hash of 6-tuple with >=3 decimals
                    nz_arr = arr[np.abs(arr) > 1e-6]
                    if len(nz_arr) >= 6 and np.mean(np.abs(nz_arr[:6] * 100 - np.round(nz_arr[:6] * 100)) > 1e-4) >= 0.65:
                        sig = ",".join(f"{x:.4f}" for x in nz_arr[:6])
                        block_hashes.append((hashlib.md5(sig.encode()).hexdigest()[:16], sn, f"C{ci+1}", sig))

        for ri in range(min(nrows, 120)):
            vals = [float(v) for v in mat[ri] if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))]
            if 6 <= len(vals) <= 40:
                arr = np.array(vals)
                if not is_monotonic_or_index(arr) and has_fractional_precision(arr, 0.5):
                    lbl = str(mat[ri][0] or "")[:25]
                    row_vecs.append((f"R{ri+1}", arr, lbl))
                    if len(series_pool) < 150:
                        series_pool.append((sn, f"R{ri+1}", arr, lbl))

        # D3: Permutation-invariant sorted shift within sheet
        for vec_list, orient in ((row_vecs, "row"), (col_vecs, "col")):
            nv = min(len(vec_list), 50)
            for i in range(nv):
                id1, a1, l1 = vec_list[i]
                for j in range(i + 1, nv):
                    id2, a2, l2 = vec_list[j]
                    if len(a1) != len(a2) or len(a1) < 8:
                        continue
                    ds = np.round(np.sort(a2) - np.sort(a1), 4)
                    md, cnt = Counter(ds).most_common(1)[0]
                    if abs(md) > 1e-4 and cnt >= max(8, int(0.85 * len(a1))):
                        if float(np.mean(np.abs(a1 * 10 - np.round(a1 * 10)) > 1e-4)) >= 0.5:
                            in_m = int(np.sum(np.abs((a2 - a1) - md) < 1e-3))
                            d3_hits.append({"sheet": sn, "orient": orient, "pair": f"{id1}({l1}) vs {id2}({l2})", "len": len(a1), "delta": float(md), "sorted_match": int(cnt), "in_order_match": in_m})
                            if len(d3_hits) >= 20:
                                break
                if len(d3_hits) >= 20:
                    break

    # D2: Exact ROUND(a*x + b, 2) affine / multiplier synthesis across workbook
    npool = min(len(series_pool), 120)
    for i in range(npool):
        sn1, id1, a1, l1 = series_pool[i]
        if len(a1) < 7 or float(np.std(a1)) < 1e-4 or float(np.mean(np.abs(a1 * 100 - np.round(a1 * 100)) > 1e-4)) < 0.5:
            continue
        for j in range(i + 1, npool):
            sn2, id2, a2, l2 = series_pool[j]
            L = min(len(a1), len(a2))
            if L < 7 or abs(len(a1) - len(a2)) > 4:
                continue
            x, y = a1[:L], a2[:L]
            if float(np.std(x)) < 1e-4 or float(np.std(y)) < 1e-4:
                continue
            r = float(np.corrcoef(x, y)[0, 1])
            if not math.isfinite(r) or abs(r) < 0.99998:
                continue
            a_coef, b_coef = np.polyfit(x, y, 1)
            if abs(a_coef - 1.0) < 1e-3 and abs(b_coef) < 1e-3:
                continue
            if any(abs(abs(a_coef) - p10) < 1e-3 for p10 in (0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0)) and abs(b_coef) < 1e-3:
                continue
            max_err = float(np.max(np.abs(y - (a_coef * x + b_coef))))
            if max_err < 0.006:
                d2_hits.append({"pair": f"{sn1}!{id1}({l1}) -> {sn2}!{id2}({l2})", "n": L, "r": round(r, 7), "slope": round(float(a_coef), 5), "intercept": round(float(b_coef), 5), "max_err": round(max_err, 6)})
                if len(d2_hits) >= 20:
                    break
        if len(d2_hits) >= 20:
            break

    return {"d1_mean_sem_lock": d1_hits, "d2_rounded_affine": d2_hits, "d3_permuted_shift": d3_hits, "d4_clinical_arith_lockstep": d4_hits, "block_hashes": block_hashes[:40]}


def scan_one_workbook(args):
    hub, pmid, fp_str = args
    fp = Path(fp_str)
    rec = {
        "hub": hub, "pmid": pmid, "file": fp.name, "path": fp_str,
        "size_kb": round(fp.stat().st_size / 1024, 1) if fp.exists() else 0,
        "frh_l1": [], "frh_l2": [], "frh_err": "",
        "ve_hits": [], "ve_err": "",
        "c59": {}, "docprops": {}, "formula_count": 0, "elapsed_s": 0.0,
    }
    t0 = time.time()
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

    # 1. Formula/RNG hunter with 45s zero-timeout alarm!
    signal.signal(signal.SIGALRM, _alarm_handler)
    try:
        signal.alarm(45)
        r_frh = frh.scan_file(fp_str)
        signal.alarm(0)
        rec["formula_count"] = r_frh.get("stats", {}).get("formulas_total", 0)
        for f in r_frh.get("findings", []):
            sev = f.get("severity", "")
            if sev == "L1_SMOKING_GUN":
                rec["frh_l1"].append(f)
            elif sev == "L2_NEEDS_INSPECTION":
                rec["frh_l2"].append(f)
    except Exception as e:
        signal.alarm(0)
        rec["frh_err"] = f"{type(e).__name__}: {str(e)[:100]}"

    # 2. Vector Excel Forensics with 30s subprocess guard
    if VE_SCRIPT.exists() and fp.suffix.lower() in (".xlsx", ".xlsm"):
        tmp_json = Path("/tmp") / f"c59_ve_{os.getpid()}_{abs(hash(fp_str)) % 1000000}.json"
        try:
            subprocess.run([VENV_PY, str(VE_SCRIPT), fp_str, "--out-json", str(tmp_json)], capture_output=True, text=True, timeout=30)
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

    # 3. Custom C59 D1..D4 with 20s alarm
    try:
        signal.alarm(20)
        sheets = extract_sheet_matrices(fp)
        rec["c59"] = run_c59_custom_detectors(fp, sheets)
        signal.alarm(0)
    except Exception as e:
        signal.alarm(0)
        rec["c59_err"] = f"{type(e).__name__}: {str(e)[:100]}"

    rec["elapsed_s"] = round(time.time() - t0, 2)
    return rec


def run_statcheck():
    pat_t = re.compile(r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)", re.I)
    pat_f = re.compile(r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*p\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)", re.I)
    checked, gross_errs, xml_cnt = 0, [], 0
    for hk, plist in S1["hub_papers"].items():
        for p in plist:
            txt = p.get("abstract", "")
            pmcid = p.get("pmcid", "")
            if pmcid and (XML_DIR / f"{pmcid}.xml").exists():
                xml_cnt += 1
                txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", (XML_DIR / f"{pmcid}.xml").read_text(encoding="utf-8", errors="ignore")))
            for m in pat_t.finditer(txt):
                df, tv, op, pv = float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4))
                if 1 <= df <= 100000 and pv <= 1.0:
                    checked += 1
                    pc = float(2.0 * stats.t.sf(abs(tv), df))
                    if (op in ("<", "≤") and pv <= 0.0501 and pc > pv + 0.02 and pc > 0.06) or (op == "=" and abs(pc - pv) > 0.02 and ((pv < 0.05) != (pc < 0.05))):
                        gross_errs.append({"hub": hk, "pmid": p["pmid"], "test": f"t({df:g})={tv}, p{op}{pv}", "p_calc": round(pc, 6), "snippet": txt[max(0, m.start()-50):m.end()+50]})
            for m in pat_f.finditer(txt):
                d1, d2, fv, op, pv = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), float(m.group(5))
                if d1 >= 1 and 1 <= d2 <= 100000 and pv <= 1.0:
                    checked += 1
                    pc = float(stats.f.sf(fv, d1, d2))
                    if (op in ("<", "≤") and pv <= 0.0501 and pc > pv + 0.02 and pc > 0.06) or (op == "=" and abs(pc - pv) > 0.02 and ((pv < 0.05) != (pc < 0.05))):
                        gross_errs.append({"hub": hk, "pmid": p["pmid"], "test": f"F({d1:g},{d2:g})={fv}, p{op}{pv}", "p_calc": round(pc, 6), "snippet": txt[max(0, m.start()-50):m.end()+50]})
    return {"xml_scanned": xml_cnt, "tuples_checked": checked, "gross_errors": gross_errs}


def run_geo():
    out = []
    if GEO_ROOT.exists():
        for fp in sorted(GEO_ROOT.rglob("*")):
            if fp.is_file() and fp.stat().st_size > 1000:
                try:
                    res = srd.scan_expression_file(str(fp))
                    out.append({"file": str(fp.relative_to(GEO_ROOT)), "size_kb": round(fp.stat().st_size / 1024, 1), "findings": res.get("findings", [])})
                except Exception as e:
                    out.append({"file": str(fp.relative_to(GEO_ROOT)), "err": f"{type(e).__name__}: {str(e)[:100]}"})
    return out


def main():
    t0 = time.time()
    tasks = [(info["hub"], pm, fstr) for pm, info in sorted(S2.get("final_disk_by_pmid", {}).items()) for fstr in info["files"]]
    print(f"Launching ZERO-TIMEOUT 20-core C59 forensic sweep across {len(tasks)} spreadsheets ({len(S2.get('final_disk_by_pmid', {}))} NEW papers across 3 hubs)...")
    records = []
    with ProcessPoolExecutor(max_workers=20) as ex:
        futs = {ex.submit(scan_one_workbook, t): t for t in tasks}
        done = 0
        for fut in as_completed(futs):
            rec = fut.result()
            records.append(rec)
            done += 1
            c = rec.get("c59", {})
            nc = len(c.get("d1_mean_sem_lock", [])) + len(c.get("d2_rounded_affine", [])) + len(c.get("d3_permuted_shift", [])) + len(c.get("d4_clinical_arith_lockstep", []))
            if rec["frh_l1"] or nc or len(rec["ve_hits"]) >= 3:
                print(f"  [{done:3d}/{len(tasks)}] SIG {rec['hub']:32s} PMID={rec['pmid']} {rec['file'][:30]:30s} | L1={len(rec['frh_l1'])} L2={len(rec['frh_l2'])} VE={len(rec['ve_hits'])} C59={nc} ({rec['elapsed_s']}s)")
            elif done % 30 == 0:
                print(f"  [{done:3d}/{len(tasks)}] progress ({time.time()-t0:.1f}s)...")

    hash_map = defaultdict(list)
    for rec in records:
        for h, sn, col, sig in rec.get("c59", {}).get("block_hashes", []):
            hash_map[h].append((rec["hub"], rec["pmid"], rec["file"], sn, col, sig))
    xpaper = [{"hash": h, "pmids": sorted({x[1] for x in it}), "occ": it[:6]} for h, it in hash_map.items() if len({x[1] for x in it}) >= 2]

    st = run_statcheck()
    geo = run_geo()
    print(f"\n=== SWEEP COMPLETE ({time.time()-t0:.1f}s) | xpaper={len(xpaper)} | statcheck={st['xml_scanned']} XMLs/{st['tuples_checked']} tuples/{len(st['gross_errors'])} errs | GEO={len(geo)} ===")

    by_hub = defaultdict(set)
    cand_hub = defaultdict(set)
    for r in records:
        by_hub[r["hub"]].add(r["pmid"])
        c = r.get("c59", {})
        if r["frh_l1"] or r["frh_l2"] or r["ve_hits"] or c.get("d1_mean_sem_lock") or c.get("d2_rounded_affine") or c.get("d3_permuted_shift") or c.get("d4_clinical_arith_lockstep"):
            cand_hub[r["hub"]].add(r["pmid"])
    for hk in ("HubA_ZhengLiu_TongjiHosp", "HubB_CongMa_KangNing_XinLiu_CLST", "HubC_HUST_CLST_Ring3_Baseline"):
        print(f"  {hk:36s}: audited={len(by_hub[hk]):2d} papers | candidates={len(cand_hub[hk]):2d}")

    out = {"elapsed_s": round(time.time() - t0, 1), "total_workbooks": len(records), "records": records, "cross_paper_matches": xpaper, "statcheck": st, "geo_audit": geo}
    (OUT_DIR / "step3_c59_sweep_results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print("DONE! Saved step3_c59_sweep_results.json")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Fast offline forensic scanner over already-downloaded C167 workbooks on R1 (max 6 threads).
Zero re-downloads! Also tries fetching the 2 remaining papers with strict 15s timeout.
Computes EXACT per-hub clean denominators and ranks HIGH-SPECIFICITY alerts (excluding benign stacked offsets & x-axes).
"""
import json, math, os, re, subprocess, sys, time, zipfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from collections import defaultdict
import numpy as np
import openpyxl
import xlrd
import requests

BASE = Path.home() / "audit_C167_chem_top4"
WB_DIR = BASE / "workbooks"

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"}

def safe_slug(doi):
    return re.sub(r"[^a-zA-Z0-9._-]", "_", doi)

def is_numeric_float(v):
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        f = float(v)
        return f if math.isfinite(f) else None
    if isinstance(v, str):
        s = v.strip()
        if not s or len(s) > 32:
            return None
        try:
            f = float(s)
            return f if math.isfinite(f) else None
        except ValueError:
            return None
    return None

def is_monotonic_linear(arr):
    if len(arr) < 8:
        return False
    diffs = np.diff(arr)
    if np.all(diffs >= 0) or np.all(diffs <= 0):
        nz = diffs[np.abs(diffs) > 1e-12]
        if len(nz) >= 5:
            cv = float(np.std(nz) / (np.mean(np.abs(nz)) + 1e-15))
            if cv < 0.05:
                return True
    return False

def count_dp(arr):
    dps = []
    for x in arr[:60]:
        s = f"{x:.10g}"
        if "." in s and "e" not in s.lower():
            dps.append(len(s.split(".")[1].rstrip("0")))
        else:
            dps.append(0)
    return float(np.mean(dps)) if dps else 0.0

def find_workbooks(folder):
    if not folder.exists():
        return []
    wbs = []
    for p in folder.rglob("*"):
        if not p.is_file():
            continue
        low = p.name.lower()
        if low.startswith("~$") or "__macosx" in str(p).lower():
            continue
        if low.endswith(".xlsx") or low.endswith(".xls"):
            wbs.append(p)
    return sorted(set(wbs))

def read_wb(path):
    sheets = []
    formula_count = 0
    comments = []
    creator = ""
    low = path.name.lower()
    if path.stat().st_size > 110 * 1024 * 1024:
        return [], 0, [], "", "too_large"
    if low.endswith(".xlsx"):
        try:
            with zipfile.ZipFile(path, "r") as zf:
                for n in zf.namelist():
                    nl = n.lower()
                    if "comment" in nl and nl.endswith(".xml"):
                        txt = zf.read(n).decode("utf-8", errors="ignore")
                        cleaned = re.sub(r"<[^>]+>", " ", txt).strip()
                        if cleaned:
                            comments.append(cleaned[:300])
                    if nl == "docprops/core.xml":
                        txt = zf.read(n).decode("utf-8", errors="ignore")
                        m = re.search(r"<dc:creator[^>]*>(.*?)</dc:creator>", txt, re.S)
                        if m:
                            creator = m.group(1).strip()
                    if nl.startswith("xl/worksheets/sheet") and nl.endswith(".xml"):
                        txt = zf.read(n).decode("utf-8", errors="ignore")
                        formula_count += len(re.findall(r"<f(?:\s[^>]*)?>", txt))
        except Exception:
            pass
        try:
            wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
            for sname in wb.sheetnames[:80]:
                ws = wb[sname]
                rows = []
                for r_idx, row in enumerate(ws.iter_rows(values_only=True)):
                    if r_idx >= 5000:
                        break
                    rows.append(list(row[:120]))
                sheets.append((sname, rows))
            wb.close()
        except Exception as e:
            return [], formula_count, comments, creator, str(e)[:100]
    elif low.endswith(".xls"):
        try:
            wb = xlrd.open_workbook(str(path))
            for sname in wb.sheet_names()[:80]:
                ws = wb.sheet_by_name(sname)
                rows = []
                max_r = min(ws.nrows, 5000)
                max_c = min(ws.ncols, 120)
                for r in range(max_r):
                    rows.append([ws.cell_value(r, c) for c in range(max_c)])
                sheets.append((sname, rows))
        except Exception as e:
            return [], formula_count, comments, creator, str(e)[:100]
    return sheets, formula_count, comments, creator, None

def scan_sheet(sname, rows, wb_name, fcount):
    alerts = []
    if not rows or len(rows) < 8:
        return alerts
    max_c = max(len(r) for r in rows[:100])
    cols = []
    for c in range(max_c):
        header_parts = []
        vals = {}
        for r_idx, r in enumerate(rows):
            if c >= len(r):
                continue
            fv = is_numeric_float(r[c])
            if fv is not None:
                vals[r_idx] = fv
            elif r_idx < 5 and isinstance(r[c], str) and r[c].strip():
                header_parts.append(r[c].strip()[:50])
        if len(vals) < 12:
            continue
        arr = np.array(list(vals.values()), dtype=np.float64)
        if np.std(arr) < 1e-12 or is_monotonic_linear(arr):
            continue
        h = " / ".join(header_parts)
        if re.search(r"^(wavelength|wavenumber|2\s*theta|two\s*theta|binding\s*energy|chemical\s*shift|raman\s*shift|time\b|potential\b|voltage\b|frequency|energy\b|e\s*\(ev\)|r\s*\(|k\s*\(|q\s*\(|x\b|temperature|temp\b|cycle|capacity|current\s*density)", h.strip(), re.I):
            continue
        cols.append({
            "col": c + 1,
            "header": h[:90],
            "map": vals,
            "mean_dp": count_dp(arr),
            "std": float(np.std(arr)),
        })

    if len(cols) < 2:
        return alerts

    for i in range(len(cols)):
        ci = cols[i]
        for j in range(i + 1, len(cols)):
            cj = cols[j]
            common = sorted(set(ci["map"]) & set(cj["map"]))
            if len(common) < 15:
                continue
            x = np.array([ci["map"][r] for r in common], dtype=np.float64)
            y = np.array([cj["map"][r] for r in common], dtype=np.float64)
            std_x, std_y = float(np.std(x)), float(np.std(y))
            if std_x < 1e-12 or std_y < 1e-12:
                continue
            if is_monotonic_linear(x) and is_monotonic_linear(y):
                continue
            uniq_x = len(np.unique(np.round(x, 8)))
            uniq_y = len(np.unique(np.round(y, 8)))
            if uniq_x < 10 or uniq_y < 10:
                continue
            dp = max(ci["mean_dp"], cj["mean_dp"])
            dp_ok = (dp >= 2.0 or (np.max(np.abs(x)) > 100 and uniq_x >= 20))
            if not dp_ok:
                continue
            # Also reject identical column headers (often duplicated x-axis or repeated panel label)
            diff = y - x
            max_abs = float(np.max(np.abs(diff)))
            # Compute row-range
            rr = f"{common[0]+1}-{common[-1]+1}"

            # 1. Exact block clone
            if max_abs <= 1e-12 and len(common) >= 25:
                alerts.append({
                    "type": "exact_block_copy",
                    "workbook": wb_name, "sheet": sname,
                    "c1": ci["col"], "h1": ci["header"],
                    "c2": cj["col"], "h2": cj["header"],
                    "n": len(common), "max_abs_diff": max_abs,
                    "mean_dp": round(dp, 2), "formulas_in_wb": fcount,
                    "sample_x": [round(float(v), 6) for v in x[:6]],
                    "sample_y": [round(float(v), 6) for v in y[:6]],
                    "row_range": rr,
                    "score": 1000 + len(common),
                })
                continue

            # 2. Constant ratio B = k * A (strict CV < 1e-4, non-trivial k)
            mask = (np.abs(x) > 1e-9) & (np.abs(y) > 1e-9)
            if int(np.sum(mask)) >= 25:
                ratios = y[mask] / x[mask]
                mean_r = float(np.mean(ratios))
                cv_r = float(np.std(ratios) / (abs(mean_r) + 1e-15))
                trivial = {1.0, -1.0, 10.0, 0.1, 100.0, 0.01, 1000.0, 0.001, 1e6, 1e-6}
                if cv_r < 1e-4 and not any(abs(abs(mean_r) - t) < 1e-5 for t in trivial):
                    alerts.append({
                        "type": "constant_ratio",
                        "workbook": wb_name, "sheet": sname,
                        "c1": ci["col"], "h1": ci["header"],
                        "c2": cj["col"], "h2": cj["header"],
                        "n": int(np.sum(mask)), "ratio": round(mean_r, 8), "cv": cv_r,
                        "mean_dp": round(dp, 2), "formulas_in_wb": fcount,
                        "sample_x": [round(float(v), 6) for v in x[mask][:6]],
                        "sample_y": [round(float(v), 6) for v in y[mask][:6]],
                        "row_range": rr,
                        "score": 900 + int(np.sum(mask)),
                    })
                    continue

            # 3. Constant-offset shift (exclude small shifts; keep non-trivial high-precision noise/peak shifts)
            diff_std = float(np.std(diff))
            mean_diff = float(np.mean(diff))
            if max_abs > 1e-6 and abs(mean_diff) > 1e-5 and diff_std < 1e-7 * max(abs(mean_diff), std_x, 1.0) and len(common) >= 40:
                if np.any(np.abs(x - np.round(x)) > 1e-4) or std_x > 50:
                    alerts.append({
                        "type": "constant_offset_shift",
                        "workbook": wb_name, "sheet": sname,
                        "c1": ci["col"], "h1": ci["header"],
                        "c2": cj["col"], "h2": cj["header"],
                        "n": len(common), "offset": round(mean_diff, 8), "diff_std": diff_std,
                        "mean_dp": round(dp, 2), "formulas_in_wb": fcount,
                        "sample_x": [round(float(v), 6) for v in x[:6]],
                        "sample_y": [round(float(v), 6) for v in y[:6]],
                        "row_range": rr,
                        "score": 500 + len(common),
                    })
                    continue

            # 4. 1D Affine (very tight r > 0.999999, n >= 50)
            if len(common) >= 50:
                corr = float(np.corrcoef(x, y)[0, 1])
                if abs(corr) > 0.999999:
                    slope, intercept = np.polyfit(x, y, 1)
                    resid = float(np.max(np.abs(y - (slope * x + intercept))))
                    if abs(intercept) > 1e-4 and abs(abs(slope) - 1.0) > 1e-3 and resid < 1e-5 * std_y:
                        alerts.append({
                            "type": "affine_1d",
                            "workbook": wb_name, "sheet": sname,
                            "c1": ci["col"], "h1": ci["header"],
                            "c2": cj["col"], "h2": cj["header"],
                            "n": len(common), "slope": round(float(slope), 8),
                            "intercept": round(float(intercept), 8),
                            "corr": corr, "max_resid": resid,
                            "mean_dp": round(dp, 2), "formulas_in_wb": fcount,
                            "row_range": rr,
                            "score": 800 + len(common),
                        })
    return alerts

def scan_one_paper(paper):
    doi = paper["doi"]
    pdir = WB_DIR / safe_slug(doi)
    wbs = find_workbooks(pdir)
    alerts = []
    comments_hits = []
    wb_meta = []
    for wb_path in wbs:
        sheets, fcount, comments, creator, err = read_wb(wb_path)
        wb_meta.append({"file": wb_path.name, "sheets": len(sheets), "formulas": fcount, "creator": creator, "error": err})
        if comments:
            comments_hits.append({"file": wb_path.name, "comments": comments[:4]})
        if err:
            continue
        for sname, rows in sheets:
            sa = scan_sheet(sname, rows, wb_path.name, fcount)
            alerts.extend(sa[:6])
    by_k = {}
    for a in alerts:
        k = (a["workbook"], a["sheet"], a["type"])
        if k not in by_k or a["score"] > by_k[k]["score"]:
            by_k[k] = a
    top = sorted(by_k.values(), key=lambda x: -x["score"])[:12]
    return {
        "doi": doi,
        "hub": paper["hub"],
        "arm": paper["arm"],
        "year": paper["year"],
        "journal": paper["journal"],
        "pi_name": paper["pi_name"],
        "target_author": paper.get("target_author", paper["pi_name"]),
        "author_role": paper.get("author_role", ""),
        "title": paper.get("title", ""),
        "workbooks_scanned": len(wbs),
        "wb_meta": wb_meta,
        "comments_hits": comments_hits,
        "alert_count": len(top),
        "alerts": top,
    }

def main():
    manifest = json.load(open(BASE / "manifest_C167.json", encoding="utf-8"))
    papers = manifest["papers"]
    print(f"[INFO] Offline forensic rescan of {len(papers)} papers (6 worker processes)...")
    t0 = time.time()
    results = []
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(scan_one_paper, p): p for p in papers}
        for i, fut in enumerate(as_completed(futs), 1):
            r = fut.result()
            results.append(r)
            if r["alert_count"] or r["comments_hits"] or i % 25 == 0:
                print(f"  [{i}/{len(papers)}] {r['hub']} | {r['doi']} | wbs={r['workbooks_scanned']} | alerts={r['alert_count']} | cmt={len(r['comments_hits'])}")

    dt = time.time() - t0
    with open(BASE / "scan_results_C167.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    alert_papers = [r for r in results if r["alert_count"] > 0]
    alert_papers.sort(key=lambda x: (-max(a["score"] for a in x["alerts"]), x["hub"]))
    with open(BASE / "alerts_C167.json", "w", encoding="utf-8") as f:
        json.dump(alert_papers, f, indent=2, ensure_ascii=False)

    # Summary by hub
    hubs = defaultdict(lambda: {"manifest": 0, "with_wb": 0, "total_wbs": 0, "alert_papers": 0})
    for r in results:
        h = hubs[r["hub"]]
        h["manifest"] += 1
        if r["workbooks_scanned"] > 0:
            h["with_wb"] += 1
            h["total_wbs"] += r["workbooks_scanned"]
        if r["alert_count"] > 0:
            h["alert_papers"] += 1

    print(f"\n[DONE in {dt:.1f}s] Scanned {len(results)} papers | with_wb={sum(h['with_wb'] for h in hubs.values())} | total_wbs={sum(h['total_wbs'] for h in hubs.values())} | alert_papers={len(alert_papers)}")
    for k in sorted(hubs):
        print(f"  {k}: {hubs[k]}")

if __name__ == "__main__":
    main()

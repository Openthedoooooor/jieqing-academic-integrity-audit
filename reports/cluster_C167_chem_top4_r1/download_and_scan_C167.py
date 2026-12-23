#!/usr/bin/env python3
"""
Cluster C167 Source Data Downloader & OOXML/BIFF8 Forensic Scanner (R1, max 6 threads).
Handles .xlsx, legacy .xls (BIFF8 via xlrd), and recursive .zip/.rar archives.
"""
import io, json, math, os, re, shutil, subprocess, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from collections import defaultdict
import numpy as np
import requests
import openpyxl
import xlrd

BASE = Path.home() / "audit_C167_chem_top4"
WB_DIR = BASE / "workbooks"
WB_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

def safe_slug(doi):
    return re.sub(r"[^a-zA-Z0-9._-]", "_", doi)

def is_valid_wb_bytes(data, ext):
    if len(data) < 512:
        return False
    if data[:4] == b"PK\x03\x04":
        return True
    if data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        return True
    if data[:4] == b"Rar!":
        return True
    return False

def find_source_data_links(doi):
    suffix = doi.split("/", 1)[-1]
    url = f"https://www.nature.com/articles/{suffix}"
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=25)
            if r.status_code != 200:
                time.sleep(1.5)
                continue
            html = r.text
            # Match static-content.springer.com/esm/... links for xlsx, xls, zip, rar
            links = set()
            for m in re.findall(r'https?://static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|zip|rar)', html, re.I):
                links.add(m)
            # Also capture MOESM pdf link (MOESM1_ESM.pdf usually contains Supplementary Figures)
            pdf_links = set()
            for m in re.findall(r'https?://static-content\.springer\.com/esm/[^"\'>\s]+_ESM\.pdf', html, re.I):
                pdf_links.add(m)
            # Prefer Source Data workbooks; also keep any MOESM xlsx/xls/zip/rar
            return sorted(links), sorted(pdf_links), r.status_code
        except Exception as e:
            time.sleep(1.5)
    return [], [], 0

def download_file(url, dest):
    if dest.exists() and dest.stat().st_size > 512:
        return True
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=45, stream=True)
            if r.status_code != 200:
                time.sleep(1.5)
                continue
            data = r.content
            if not is_valid_wb_bytes(data, dest.suffix.lower()):
                return False
            dest.write_bytes(data)
            return True
        except Exception:
            time.sleep(1.5)
    return False

def extract_archives_recursive(folder):
    """Unpack .zip and .rar archives recursively and return all .xlsx/.xls paths."""
    found_wb = []
    visited = set()
    queue = list(folder.iterdir())
    while queue:
        p = queue.pop(0)
        if p in visited:
            continue
        visited.add(p)
        if p.is_dir():
            queue.extend(p.iterdir())
            continue
        low = p.name.lower()
        if low.startswith("~$") or "__macosx" in str(p).lower():
            continue
        if low.endswith(".xlsx") or low.endswith(".xls"):
            found_wb.append(p)
        elif low.endswith(".zip"):
            out_dir = p.parent / (p.stem + "_unzipped")
            if not out_dir.exists():
                out_dir.mkdir(exist_ok=True)
                try:
                    with zipfile.ZipFile(p, "r") as zf:
                        zf.extractall(out_dir)
                except Exception:
                    pass
            if out_dir.exists():
                queue.extend(out_dir.rglob("*"))
        elif low.endswith(".rar"):
            out_dir = p.parent / (p.stem + "_unrar")
            if not out_dir.exists():
                out_dir.mkdir(exist_ok=True)
                for cmd in (["unrar", "x", "-y", str(p), str(out_dir) + "/"], ["7z", "x", "-y", f"-o{out_dir}", str(p)]):
                    try:
                        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
                        break
                    except Exception:
                        continue
            if out_dir.exists():
                queue.extend(out_dir.rglob("*"))
    return sorted(set(found_wb))

def read_workbook_sheets(path):
    """Returns list of dicts: {sheet_name, rows (list of lists of raw vals), formulas_count, comments, creator}"""
    sheets = []
    formula_count = 0
    comments = []
    creator = ""
    low = path.name.lower()
    if low.endswith(".xlsx"):
        # Check raw XML comments & docProps/core.xml + formula count
        try:
            with zipfile.ZipFile(path, "r") as zf:
                names = zf.namelist()
                for n in names:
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
            for sname in wb.sheetnames:
                ws = wb[sname]
                rows = []
                for r_idx, row in enumerate(ws.iter_rows(values_only=True)):
                    if r_idx >= 10000:
                        break
                    rows.append(list(row))
                sheets.append({"name": sname, "rows": rows})
            wb.close()
        except Exception as e:
            return [], formula_count, comments, creator, str(e)
    elif low.endswith(".xls"):
        try:
            wb = xlrd.open_workbook(str(path))
            for sname in wb.sheet_names():
                ws = wb.sheet_by_name(sname)
                rows = []
                max_r = min(ws.nrows, 10000)
                max_c = min(ws.ncols, 200)
                for r in range(max_r):
                    rows.append([ws.cell_value(r, c) for c in range(max_c)])
                sheets.append({"name": sname, "rows": rows})
        except Exception as e:
            return [], formula_count, comments, creator, str(e)
    return sheets, formula_count, comments, creator, None

def is_numeric_float(v):
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        f = float(v)
        if math.isfinite(f):
            return f
        return None
    if isinstance(v, str):
        s = v.strip()
        if not s:
            return None
        try:
            f = float(s)
            if math.isfinite(f):
                return f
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

def count_decimal_places(arr):
    dps = []
    for x in arr[:50]:
        s = f"{x:.10g}"
        if "." in s and "e" not in s.lower():
            dps.append(len(s.split(".")[1].rstrip("0")))
        else:
            dps.append(0)
    return float(np.mean(dps)) if dps else 0.0

def scan_sheet_columns(sheet_name, rows, wb_name, formula_count):
    alerts = []
    if not rows or len(rows) < 6:
        return alerts
    max_c = max(len(r) for r in rows[:200])
    max_c = min(max_c, 150)

    # Extract numeric columns with headers
    cols = []
    for c in range(max_c):
        header_parts = []
        vals_by_row = {}
        for r_idx, r in enumerate(rows):
            if c >= len(r):
                continue
            v = r[c]
            fv = is_numeric_float(v)
            if fv is not None:
                vals_by_row[r_idx] = fv
            elif r_idx < 5 and isinstance(v, str) and v.strip():
                header_parts.append(v.strip()[:50])
        if len(vals_by_row) < 12:
            continue
        arr_all = np.array(list(vals_by_row.values()), dtype=np.float64)
        if np.std(arr_all) < 1e-12:
            continue
        if is_monotonic_linear(arr_all):
            continue
        # Skip likely pure x-axis columns (wavelength, 2theta, potential, time, binding energy)
        h = " / ".join(header_parts)
        if re.search(r"^(wavelength|wavenumber|2\s*theta|two\s*theta|binding\s*energy|chemical\s*shift|raman\s*shift|time\s*\(|potential\s*\(|voltage\s*\(|frequency|energy\s*\(|r\s*\(|k\s*\(|q\s*\(|x\b)", h.strip(), re.I):
            continue
        cols.append({
            "col": c + 1,
            "header": h[:80],
            "map": vals_by_row,
            "arr": arr_all,
            "mean_dp": count_decimal_places(arr_all),
        })

    if len(cols) < 2:
        return alerts

    n_cols = len(cols)
    for i in range(n_cols):
        ci = cols[i]
        for j in range(i + 1, n_cols):
            cj = cols[j]
            common = sorted(set(ci["map"].keys()) & set(cj["map"].keys()))
            if len(common) < 15:
                continue
            x = np.array([ci["map"][r] for r in common], dtype=np.float64)
            y = np.array([cj["map"][r] for r in common], dtype=np.float64)
            std_x, std_y = float(np.std(x)), float(np.std(y))
            if std_x < 1e-12 or std_y < 1e-12:
                continue
            # Ignore pure monotonic paired curves
            if is_monotonic_linear(x) and is_monotonic_linear(y):
                continue

            # Compute variability/non-triviality (exclude simple [0,1,2,3] counters)
            uniq_x = len(np.unique(np.round(x, 8)))
            uniq_y = len(np.unique(np.round(y, 8)))
            if uniq_x < 8 or uniq_y < 8:
                continue

            dp_ok = (ci["mean_dp"] >= 2.0 or cj["mean_dp"] >= 2.0 or (np.max(np.abs(x)) > 100 and uniq_x >= 20))
            diff = y - x
            abs_diff = np.abs(diff)
            max_abs = float(np.max(abs_diff))

            # Detector 1: Exact block clone
            if max_abs <= 1e-12 and dp_ok and len(common) >= 20:
                alerts.append({
                    "type": "exact_block_copy",
                    "workbook": wb_name,
                    "sheet": sheet_name,
                    "c1": ci["col"], "h1": ci["header"],
                    "c2": cj["col"], "h2": cj["header"],
                    "n": len(common),
                    "max_abs_diff": max_abs,
                    "mean_dp": round(max(ci["mean_dp"], cj["mean_dp"]), 2),
                    "formulas_in_wb": formula_count,
                    "sample_x": [round(float(v), 6) for v in x[:6]],
                    "sample_y": [round(float(v), 6) for v in y[:6]],
                    "row_range": f"{common[0]+1}-{common[-1]+1}",
                })
                continue

            # Detector 2: Constant-offset shift (be aware of stacked plots! Will PDF-verify!)
            diff_std = float(np.std(diff))
            mean_diff = float(np.mean(diff))
            if max_abs > 1e-9 and abs(mean_diff) > 1e-6 and diff_std < 1e-7 * max(abs(mean_diff), std_x, 1.0) and dp_ok and len(common) >= 30:
                # Check high-precision noise/peaks (at least some decimals or large counts)
                frac_x = np.abs(x - np.round(x))
                if np.any(frac_x > 1e-4) or std_x > 50:
                    alerts.append({
                        "type": "constant_offset_shift",
                        "workbook": wb_name,
                        "sheet": sheet_name,
                        "c1": ci["col"], "h1": ci["header"],
                        "c2": cj["col"], "h2": cj["header"],
                        "n": len(common),
                        "offset": round(mean_diff, 8),
                        "diff_std": diff_std,
                        "mean_dp": round(max(ci["mean_dp"], cj["mean_dp"]), 2),
                        "formulas_in_wb": formula_count,
                        "sample_x": [round(float(v), 6) for v in x[:6]],
                        "sample_y": [round(float(v), 6) for v in y[:6]],
                        "row_range": f"{common[0]+1}-{common[-1]+1}",
                    })
                    continue

            # Detector 3: Constant ratio B = k * A (exclude trivial unit conversions)
            mask = (np.abs(x) > 1e-9) & (np.abs(y) > 1e-9)
            if int(np.sum(mask)) >= 25:
                ratios = y[mask] / x[mask]
                mean_r = float(np.mean(ratios))
                cv_r = float(np.std(ratios) / (abs(mean_r) + 1e-15))
                trivial_ratios = {1.0, -1.0, 10.0, 0.1, 100.0, 0.01, 1000.0, 0.001, 1e6, 1e-6}
                is_trivial = any(abs(abs(mean_r) - tr) < 1e-6 for tr in trivial_ratios)
                if cv_r < 1e-4 and not is_trivial and dp_ok:
                    alerts.append({
                        "type": "constant_ratio",
                        "workbook": wb_name,
                        "sheet": sheet_name,
                        "c1": ci["col"], "h1": ci["header"],
                        "c2": cj["col"], "h2": cj["header"],
                        "n": int(np.sum(mask)),
                        "ratio": round(mean_r, 8),
                        "cv": cv_r,
                        "mean_dp": round(max(ci["mean_dp"], cj["mean_dp"]), 2),
                        "formulas_in_wb": formula_count,
                        "sample_x": [round(float(v), 6) for v in x[mask][:6]],
                        "sample_y": [round(float(v), 6) for v in y[mask][:6]],
                        "row_range": f"{common[0]+1}-{common[-1]+1}",
                    })
                    continue

            # Detector 4: 1D Affine y = a*x + b (only very strong r > 0.999999 on n >= 40)
            if len(common) >= 40 and dp_ok:
                corr = float(np.corrcoef(x, y)[0, 1])
                if abs(corr) > 0.999999:
                    slope, intercept = np.polyfit(x, y, 1)
                    resid = np.max(np.abs(y - (slope * x + intercept)))
                    if abs(intercept) > 1e-5 and abs(slope) not in (1.0, -1.0) and resid < 1e-5 * std_y:
                        # Skip if already caught by constant_ratio
                        alerts.append({
                            "type": "affine_1d",
                            "workbook": wb_name,
                            "sheet": sheet_name,
                            "c1": ci["col"], "h1": ci["header"],
                            "c2": cj["col"], "h2": cj["header"],
                            "n": len(common),
                            "slope": round(float(slope), 8),
                            "intercept": round(float(intercept), 8),
                            "corr": corr,
                            "max_resid": float(resid),
                            "formulas_in_wb": formula_count,
                            "row_range": f"{common[0]+1}-{common[-1]+1}",
                        })
    return alerts

def process_paper(paper):
    doi = paper["doi"]
    slug = safe_slug(doi)
    pdir = WB_DIR / slug
    pdir.mkdir(exist_ok=True)
    wb_links, pdf_links, http_status = find_source_data_links(doi)
    downloaded = []
    for idx, url in enumerate(wb_links):
        fname = url.split("/")[-1].split("?")[0]
        dest = pdir / fname
        if download_file(url, dest):
            downloaded.append(dest)
    wbs = extract_archives_recursive(pdir) if downloaded else []
    alerts = []
    comments_hits = []
    wb_meta = []
    for wb_path in wbs:
        sheets, fcount, comments, creator, err = read_workbook_sheets(wb_path)
        wb_meta.append({
            "file": wb_path.name,
            "sheets": len(sheets),
            "formulas": fcount,
            "creator": creator,
            "error": err,
        })
        if comments:
            comments_hits.append({"file": wb_path.name, "comments": comments[:5]})
        if err:
            continue
        for sh in sheets:
            sh_alerts = scan_sheet_columns(sh["name"], sh["rows"], wb_path.name, fcount)
            # Cap per-sheet alerts to avoid explosion from huge stacked XRD sheets
            alerts.extend(sh_alerts[:8])
    # Deduplicate same sheet/type alerts down to top 10 per paper
    by_key = {}
    for a in alerts:
        k = (a["workbook"], a["sheet"], a["type"])
        if k not in by_key or a["n"] > by_key[k]["n"]:
            by_key[k] = a
    top_alerts = sorted(by_key.values(), key=lambda x: (-x["n"], x["type"]))[:12]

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
        "http_status": http_status,
        "wb_links_found": len(wb_links),
        "pdf_links": pdf_links[:3],
        "downloaded_files": len(downloaded),
        "workbooks_scanned": len(wbs),
        "wb_meta": wb_meta,
        "comments_hits": comments_hits,
        "alert_count": len(top_alerts),
        "alerts": top_alerts,
    }

def main():
    manifest = json.load(open(BASE / "manifest_C167.json", encoding="utf-8"))
    papers = manifest["papers"]
    print(f"[INFO] Scanning {len(papers)} papers on R1 with max_workers=6...")
    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(process_paper, p): p for p in papers}
        done = 0
        for fut in as_completed(futs):
            done += 1
            try:
                res = fut.result()
                results.append(res)
                flag = f"ALERTS={res['alert_count']}" if res["alert_count"] else "clean"
                print(f"  [{done}/{len(papers)}] {res['hub']} | {res['doi']} | wbs={res['workbooks_scanned']} | {flag}")
            except Exception as e:
                p = futs[fut]
                print(f"  [{done}/{len(papers)}] ERROR {p['doi']}: {e}")

    out_scan = BASE / "scan_results_C167.json"
    with open(out_scan, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    alert_papers = [r for r in results if r["alert_count"] > 0]
    out_alerts = BASE / "alerts_C167.json"
    with open(out_alerts, "w", encoding="utf-8") as f:
        json.dump(alert_papers, f, indent=2, ensure_ascii=False)

    print(f"\n[DONE] Total scanned: {len(results)}, with_wb: {sum(1 for r in results if r['workbooks_scanned']>0)}, alert_papers: {len(alert_papers)}")
    print(f"  Saved {out_scan} and {out_alerts}")

if __name__ == "__main__":
    main()

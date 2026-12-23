#!/usr/bin/env python3
"""
Cluster C177 Source Data Downloader & OOXML/BIFF8 Forensic Scanner (R1, max_workers=6).
Supports:
- Nature-portfolio (nature.com -> static-content.springer.com/esm/)
- Non-Nature OA (Science Advances, Wiley Advanced Science, ACS Central Science, Europe PMC)
- Recursive .zip / .rar archive extraction
- 5 forensic detectors: exact_block_copy, cross_sheet_exact_copy, constant_offset_shift, constant_ratio, affine_1d
- Raw OOXML <f> formula count + XML comments + docProps/core.xml creator
"""
import hashlib, json, math, os, re, subprocess, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from collections import defaultdict
import numpy as np
import requests
import openpyxl
import xlrd

BASE = Path.home() / "audit_C177_chem_wave2"
WB_DIR = BASE / "workbooks"
WB_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

def safe_slug(doi):
    return re.sub(r"[^a-zA-Z0-9._-]", "_", doi)

def is_valid_wb_bytes(data):
    if len(data) < 512:
        return False
    return (
        data[:4] == b"PK\x03\x04"
        or data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
        or data[:4] == b"Rar!"
    )

def find_source_data_links(paper):
    doi = paper["doi"]
    pmcid = paper.get("pmcid", "")
    links = set()
    pdf_links = set()
    http_status = 0

    if doi.startswith("10.1038/"):
        suffix = doi.split("/", 1)[-1]
        url = f"https://www.nature.com/articles/{suffix}"
        for attempt in range(3):
            try:
                r = requests.get(url, headers=HEADERS, timeout=25)
                http_status = r.status_code
                if r.status_code != 200:
                    time.sleep(1.5)
                    continue
                html = r.text
                for m in re.findall(r'https?://static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|zip|rar)', html, re.I):
                    links.add(m)
                for m in re.findall(r'https?://static-content\.springer\.com/esm/[^"\'>\s]+_ESM\.pdf', html, re.I):
                    pdf_links.add(m)
                break
            except Exception:
                time.sleep(1.5)
    elif doi.startswith("10.1126/"):
        url = f"https://www.science.org/doi/{doi}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            http_status = r.status_code
            if r.status_code == 200:
                for m in re.findall(r'/doi/suppl/[^"\'>\s]+\.(?:xlsx|xls|zip)', r.text, re.I):
                    links.add("https://www.science.org" + m)
        except Exception:
            pass
    elif doi.startswith("10.1002/"):
        url = f"https://onlinelibrary.wiley.com/doi/{doi}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            http_status = r.status_code
            if r.status_code == 200:
                for m in re.findall(r'https?://onlinelibrary\.wiley\.com/action/downloadSupplement\?[^"\'>\s]+', r.text, re.I):
                    if re.search(r"\.(xlsx|xls|zip)", m, re.I):
                        links.add(m.replace("&amp;", "&"))
        except Exception:
            pass

    # Europe PMC supplementary files fallback for non-Nature OA (or if Nature returned 0 links and has PMCID)
    if not links and pmcid:
        try:
            epmc_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
            r = requests.head(epmc_url, headers=HEADERS, timeout=15, allow_redirects=True)
            if r.status_code == 200 and int(r.headers.get("Content-Length", "0") or 0) > 1000:
                links.add(epmc_url)
                if not http_status:
                    http_status = 200
        except Exception:
            pass

    # Also check PMC OA direct API if still empty and non-Nature
    if not links and not doi.startswith("10.1038/"):
        try:
            q = f'DOI:"{doi}"'
            r = requests.get(
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                params={"query": q, "format": "json", "pageSize": 1},
                headers=HEADERS, timeout=15,
            )
            if r.status_code == 200:
                res = (r.json().get("resultList") or {}).get("result") or []
                if res and res[0].get("pmcid"):
                    p_id = res[0]["pmcid"]
                    epmc_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{p_id}/supplementaryFiles"
                    rh = requests.head(epmc_url, headers=HEADERS, timeout=15, allow_redirects=True)
                    if rh.status_code == 200:
                        links.add(epmc_url)
                        http_status = 200
        except Exception:
            pass

    return sorted(links), sorted(pdf_links), http_status

def download_file(url, dest, max_mb=150):
    if dest.exists() and dest.stat().st_size > 512:
        return True
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=45, stream=True)
            if r.status_code != 200:
                time.sleep(1.5)
                continue
            chunks = []
            total = 0
            for ch in r.iter_content(chunk_size=65536):
                if not ch:
                    continue
                total += len(ch)
                if total > max_mb * 1024 * 1024:
                    return False
                chunks.append(ch)
            data = b"".join(chunks)
            if not is_valid_wb_bytes(data):
                return False
            dest.write_bytes(data)
            return True
        except Exception:
            time.sleep(1.5)
    return False

def extract_archives_recursive(folder):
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
                        for info in zf.infolist():
                            if info.file_size > 150 * 1024 * 1024:
                                continue
                            # Safety against zip slip
                            target_path = (out_dir / info.filename).resolve()
                            if not str(target_path).startswith(str(out_dir.resolve())):
                                continue
                            if info.filename.lower().endswith((".xlsx", ".xls", ".zip", ".rar")):
                                zf.extract(info, out_dir)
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
                    if r_idx >= 6000:
                        break
                    rows.append(list(row[:120]))
                sheets.append((sname, rows))
            wb.close()
        except Exception as e:
            return [], formula_count, comments, creator, str(e)[:120]
    elif low.endswith(".xls"):
        try:
            wb = xlrd.open_workbook(str(path))
            for sname in wb.sheet_names()[:80]:
                ws = wb.sheet_by_name(sname)
                rows = []
                max_r = min(ws.nrows, 6000)
                max_c = min(ws.ncols, 120)
                for r in range(max_r):
                    rows.append([ws.cell_value(r, c) for c in range(max_c)])
                sheets.append((sname, rows))
        except Exception as e:
            return [], formula_count, comments, creator, str(e)[:120]
    return sheets, formula_count, comments, creator, None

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

X_AXIS_RE = re.compile(
    r"^(wavelength|wavenumber|2\s*theta|two\s*theta|binding\s*energy|chemical\s*shift|raman\s*shift|"
    r"time\s*\(|potential\s*\(|voltage\s*\(|frequency|energy\s*\(|r\s*\(|k\s*\(|q\s*\(|x\b|temperature|cycle\s*number|"
    r"cycles\b|position|distance|angle|scan\s*rate|p/p0|relative\s*pressure|mass/charge|m/z|retention)",
    re.I,
)

def extract_cols(rows):
    if not rows or len(rows) < 8:
        return []
    max_c = min(max(len(r) for r in rows[:120]), 120)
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
        h = " / ".join(header_parts)
        if X_AXIS_RE.search(h.strip()):
            continue
        uniq = len(np.unique(np.round(arr_all, 8)))
        if uniq < 8:
            continue
        dp = count_dp(arr_all)
        dp_ok = (dp >= 2.0 or (float(np.max(np.abs(arr_all))) > 100 and uniq >= 20))
        if not dp_ok:
            continue
        cols.append({
            "col": c + 1,
            "header": h[:80],
            "map": vals_by_row,
            "arr": arr_all,
            "mean_dp": dp,
            "uniq": uniq,
        })
    return cols

def scan_sheet_columns(sheet_name, cols, wb_name, formula_count):
    alerts = []
    n_cols = len(cols)
    if n_cols < 2:
        return alerts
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
            if is_monotonic_linear(x) and is_monotonic_linear(y):
                continue
            uniq_x = len(np.unique(np.round(x, 8)))
            if uniq_x < 8:
                continue
            diff = y - x
            max_abs = float(np.max(np.abs(diff)))

            # Detector 1: Exact block clone
            if max_abs <= 1e-12 and len(common) >= 20:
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

            # Detector 2: Constant-offset shift (MUST PDF-verify against stacked plots!)
            diff_std = float(np.std(diff))
            mean_diff = float(np.mean(diff))
            if max_abs > 1e-9 and abs(mean_diff) > 1e-6 and diff_std < 1e-7 * max(abs(mean_diff), std_x, 1.0) and len(common) >= 30:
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
                trivial = {1.0, -1.0, 10.0, 0.1, 100.0, 0.01, 1000.0, 0.001, 1e6, 1e-6}
                if cv_r < 1e-4 and not any(abs(abs(mean_r) - tr) < 1e-6 for tr in trivial):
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

            # Detector 4: 1D Affine y = a*x + b
            if len(common) >= 40:
                corr = float(np.corrcoef(x, y)[0, 1])
                if abs(corr) > 0.999999:
                    slope, intercept = np.polyfit(x, y, 1)
                    resid = float(np.max(np.abs(y - (slope * x + intercept))))
                    if abs(intercept) > 1e-5 and abs(abs(slope) - 1.0) > 1e-4 and resid < 1e-5 * std_y:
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
                            "max_resid": resid,
                            "formulas_in_wb": formula_count,
                            "row_range": f"{common[0]+1}-{common[-1]+1}",
                        })
    return alerts

def process_paper(paper):
    doi = paper["doi"]
    slug = safe_slug(doi)
    pdir = WB_DIR / slug
    pdir.mkdir(exist_ok=True)
    wb_links, pdf_links, http_status = find_source_data_links(paper)
    downloaded = []
    for idx, url in enumerate(wb_links):
        if "supplementaryFiles" in url:
            fname = f"epmc_supp_{idx}.zip"
        else:
            fname = url.split("/")[-1].split("?")[0]
            if not re.search(r"\.(xlsx|xls|zip|rar)$", fname, re.I):
                fname = f"supp_{idx}.zip"
        dest = pdir / fname
        if download_file(url, dest):
            downloaded.append(dest)
    wbs = extract_archives_recursive(pdir) if downloaded else []
    alerts = []
    comments_hits = []
    wb_meta = []
    fp_map = {}  # cross-sheet fingerprint -> (wb_name, sheet_name, col, header, n, sample)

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
        for sname, rows in sheets:
            cols = extract_cols(rows)
            sh_alerts = scan_sheet_columns(sname, cols, wb_path.name, fcount)
            alerts.extend(sh_alerts[:8])
            # Detector 5: Cross-sheet exact block copy (ignore same sheet & short columns)
            for c in cols:
                if len(c["arr"]) < 25 or c["uniq"] < 15:
                    continue
                sig = ",".join(f"{v:.6g}" for v in c["arr"][:100])
                h = hashlib.md5(sig.encode()).hexdigest()
                if h in fp_map:
                    prev = fp_map[h]
                    if prev[0] != wb_path.name or prev[1] != sname:
                        # Avoid flagging obvious repeated headers/control/reference sheets with identical names
                        if len(c["arr"]) == prev[4]:
                            alerts.append({
                                "type": "cross_sheet_exact_copy",
                                "workbook": wb_path.name,
                                "sheet": f"{prev[1]} <-> {sname}",
                                "c1": prev[2], "h1": f"{prev[1]}:{prev[3]}",
                                "c2": c["col"], "h2": f"{sname}:{c['header']}",
                                "n": len(c["arr"]),
                                "max_abs_diff": 0.0,
                                "mean_dp": round(c["mean_dp"], 2),
                                "formulas_in_wb": fcount,
                                "sample_x": [round(float(v), 6) for v in prev[5][:6]],
                                "sample_y": [round(float(v), 6) for v in c["arr"][:6]],
                            })
                else:
                    fp_map[h] = (wb_path.name, sname, c["col"], c["header"], len(c["arr"]), c["arr"][:6])

    by_key = {}
    for a in alerts:
        k = (a["workbook"], a["sheet"], a["type"])
        if k not in by_key or a["n"] > by_key[k]["n"]:
            by_key[k] = a
    top_alerts = sorted(by_key.values(), key=lambda x: (-x["n"], x["type"]))[:15]

    return {
        "doi": doi,
        "hub": paper["hub"],
        "arm": paper["arm"],
        "year": paper["year"],
        "journal": paper["journal"],
        "pi_name": paper["pi_name"],
        "pi_id": paper.get("pi_id", ""),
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
    manifest = json.load(open(BASE / "manifest_C177.json", encoding="utf-8"))
    papers = []
    for arm in ("arm1_ring1", "arm2_ring3"):
        for hub, plist in manifest[arm].items():
            papers.extend(plist)
    print(f"[INFO] Scanning {len(papers)} papers on R1 with max_workers=6...", flush=True)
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
                print(f"  [{done}/{len(papers)}] {res['hub']} | {res['doi']} | wbs={res['workbooks_scanned']} | {flag}", flush=True)
            except Exception as e:
                p = futs[fut]
                print(f"  [{done}/{len(papers)}] ERROR {p['doi']}: {e}", flush=True)

    out_scan = BASE / "scan_results_C177.json"
    with open(out_scan, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    alert_papers = [r for r in results if r["alert_count"] > 0]
    out_alerts = BASE / "alerts_C177.json"
    with open(out_alerts, "w", encoding="utf-8") as f:
        json.dump(alert_papers, f, indent=2, ensure_ascii=False)

    print(f"\n[DONE] Total scanned: {len(results)}, with_wb: {sum(1 for r in results if r['workbooks_scanned']>0)}, alert_papers: {len(alert_papers)}", flush=True)
    # Per-hub summary
    by_hub = defaultdict(lambda: {"manifest": 0, "with_wb": 0, "wbs": 0, "alert_papers": 0})
    for r in results:
        h = by_hub[r["hub"]]
        h["manifest"] += 1
        if r["workbooks_scanned"] > 0:
            h["with_wb"] += 1
            h["wbs"] += r["workbooks_scanned"]
        if r["alert_count"] > 0:
            h["alert_papers"] += 1
    for hub, st in sorted(by_hub.items()):
        print(f"  {hub}: manifest={st['manifest']} with_wb={st['with_wb']} total_wbs={st['wbs']} alert_papers={st['alert_papers']}", flush=True)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
RT-34: Legal OA Source Data fetcher + FP-13 scanner for the 42 papers
not found in R1/R2 local disk caches (incl. positive control 10.1038/s42255-025-01379-7).
Fetches ONLY public OA static-content.springer.com/esm/*.xlsx links directly from
nature.com article pages. Strictly skips paywalled/blocked/403/404 pages.
"""
import concurrent.futures
import json
import os
import re
import sys
import time
import urllib.request
import urllib.error

sys.path.insert(0, os.path.expanduser("~/rt_work/rt34"))
import rt34_scan

R2_RESULTS = os.path.expanduser("~/rt_work/rt34/scan_results.json")
OUT_PATH = os.path.expanduser("~/rt_work/rt34/oa_scan_results.json")
DL_DIR = os.path.expanduser("~/rt_work/rt34/oa_wbs")
UA = "Mozilla/5.0 (compatible; AcademicIntegrityAudit/1.0)"
MAX_WORKERS = 6


def fetch_url(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def find_nature_xlsx_urls(doi):
    if not doi.lower().startswith("10.1038/"):
        return [], "not_nature"
    art_id = doi.split("/", 1)[1]
    page_url = f"https://www.nature.com/articles/{art_id}"
    try:
        html = fetch_url(page_url, timeout=20).decode("utf-8", errors="ignore")
    except urllib.error.HTTPError as e:
        return [], f"http_{e.code}"
    except Exception as e:
        return [], f"err_{type(e).__name__}"

    # Extract all static-content.springer.com/esm/...xlsx links (prefer Source Data / MOESM)
    urls = re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+\.xlsx', html, re.I)
    # Also relative or escaped
    rel = re.findall(r'media\.springernature\.com/original/springer-static/esm/[^\s"\'<>]+\.xlsx', html, re.I)
    for r in rel:
        urls.append("https://" + r)
    # Deduplicate preserving order
    seen = set()
    uniq = []
    for u in urls:
        u = u.replace("&amp;", "&")
        if u not in seen:
            seen.add(u)
            uniq.append(u)
    if not uniq:
        return [], "no_xlsx_on_page"
    return uniq, "ok"


def download_and_scan(entry):
    doi = entry["doi"]
    t0 = time.time()
    urls, status = find_nature_xlsx_urls(doi)
    if not urls:
        return {
            "doi": doi,
            "pmcid": entry.get("pmcid", ""),
            "journal": entry.get("journal", ""),
            "excel_mechanisms": entry.get("excel_mechanisms", ""),
            "evidence_brief": entry.get("evidence_brief", ""),
            "oa_status": status,
            "n_workbooks": 0,
            "total_formulas": 0,
            "total_triplets": 0,
            "counts": {},
            "samples": {"fp13": [], "continuous": [], "fp4_decimal": [], "fp1_formula": []},
            "elapsed_s": round(time.time() - t0, 2),
        }

    art_dir = os.path.join(DL_DIR, re.sub(r"[^A-Za-z0-9_.-]", "_", doi))
    os.makedirs(art_dir, exist_ok=True)
    wb_paths = []
    # Cap at 20 workbooks per paper for speed
    for u in urls[:20]:
        bn = os.path.basename(u.split("?")[0])
        dest = os.path.join(art_dir, bn)
        if not os.path.exists(dest) or os.path.getsize(dest) < 1000:
            try:
                data = fetch_url(u, timeout=30)
                if len(data) >= 1000 and data[:2] == b"PK":
                    with open(dest, "wb") as f:
                        f.write(data)
            except Exception:
                continue
        if os.path.exists(dest) and os.path.getsize(dest) >= 1000:
            wb_paths.append(dest)

    res = rt34_scan.scan_paper((entry, wb_paths))
    res["oa_status"] = f"downloaded_{len(wb_paths)}_of_{len(urls)}"
    return res


def main():
    os.makedirs(DL_DIR, exist_ok=True)
    with open(R2_RESULTS, "r", encoding="utf-8") as f:
        r2 = json.load(f)

    missing = [
        x for x in r2
        if x["n_workbooks"] == 0 and x["doi"] != "10.1038/s41467-020-15636-8"
    ]
    print(f"Attempting legal OA Source Data fetch for {len(missing)} missing papers...", flush=True)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        for i, res in enumerate(ex.map(download_and_scan, missing), 1):
            results.append(res)
            c = res.get("counts", {})
            fp13 = c.get("FP13_LATTICE_QUANTUM", 0) + c.get("FP13_ZERO_2X", 0) + c.get("FP13_SMALL_INT_RATIO", 0)
            print(
                f"[{i:2d}/{len(missing)}] {res['doi']:30s} st={res.get('oa_status',''):22s} "
                f"f={res['total_formulas']:4d} trips={res['total_triplets']:3d} "
                f"FP13={fp13:3d} CONT={c.get('TRUE_CONTINUOUS_MIDPOINT',0):3d} "
                f"FP4={c.get('FP4_DECIMAL_ROUNDING',0):3d} ({res['elapsed_s']}s)",
                flush=True,
            )

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"Saved OA scan results to {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()

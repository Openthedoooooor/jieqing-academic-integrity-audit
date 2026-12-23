#!/usr/bin/env python3
"""
Team C13 Step 4: Harvest ALL publicly open Source Data (.xlsx/.xlsm/.xls/.csv/.tsv)
for Ring 1 (OTHER papers of Youming Lu + Ling-Qiang Zhu + 82325017 + co-firsts, excluding seed PMC12823430),
Ring 2 (core HUST collaborators' OTHER papers), and Ring 3 (OTHER-lab HUST Tongji Medical College baseline).
Also generates need_institutional_pdf.csv for all Ring 1 & Ring 2 papers lacking open spreadsheets/access.
"""
import csv
import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
STEP3_JSON = OUT_DIR / "step3_rings_enumerated.json"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

SPREADSHEET_EXT_RE = re.compile(r"\.(?:xlsx|xlsm|xls)(?:\?.*)?$", re.I)

def safe_slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:60]

def discover_esm_urls(paper: dict):
    """
    Discover open spreadsheet URLs for a paper using:
      1) Nature Portfolio HTML (10.1038/*) -> static-content.springer.com/esm/...
      2) Springer/BMC HTML (10.1007/*, 10.1186/*) -> static-content.springer.com/esm/...
      3) PMC BioC / NCBI PMC article page (if PMCID present & non-Springer/Nature or if Springer had none)
    Returns (status_note, list_of_urls, http_status).
    """
    doi = (paper.get("doi") or "").strip().lower()
    pmcid = (paper.get("pmcid") or "").strip()
    urls = []
    status_note = "no_open_source_data"
    http_status = 0

    sess = requests.Session()
    sess.headers.update(HEADERS)

    # 1. Nature Portfolio (10.1038/*)
    if doi.startswith("10.1038/"):
        slug = doi.split("10.1038/", 1)[1]
        page_url = f"https://www.nature.com/articles/{slug}"
        try:
            r = sess.get(page_url, timeout=30)
            http_status = r.status_code
            if r.status_code == 200:
                found = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', r.text)))
                xls_found = [u for u in found if SPREADSHEET_EXT_RE.search(u)]
                if xls_found:
                    return "open_nature_esm", xls_found, 200
                status_note = "nature_open_no_xlsx_esm"
            else:
                status_note = f"nature_http_{r.status_code}"
        except Exception as e:
            status_note = f"nature_err_{type(e).__name__}"

    # 2. Springer (10.1007/*) or BMC (10.1186/*)
    elif doi.startswith(("10.1007/", "10.1186/")):
        page_url = f"https://link.springer.com/article/{doi}"
        try:
            r = sess.get(page_url, timeout=30, allow_redirects=True)
            http_status = r.status_code
            if r.status_code == 200:
                found = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', r.text)))
                xls_found = [u for u in found if SPREADSHEET_EXT_RE.search(u)]
                if xls_found:
                    return "open_springer_bmc_esm", xls_found, 200
                status_note = "springer_bmc_no_xlsx_esm"
            else:
                status_note = f"springer_http_{r.status_code}"
        except Exception as e:
            status_note = f"springer_err_{type(e).__name__}"

    # 3. Try PMC HTML if PMCID exists (clean standard HTTP GET; never bypass challenges!)
    if pmcid and not urls:
        pmc_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"
        try:
            r = sess.get(pmc_url, timeout=25)
            http_status = http_status or r.status_code
            if r.status_code == 200 and "captcha" not in r.text.lower() and "awswaf" not in r.text.lower():
                # Look for supplementary spreadsheet hrefs
                hrefs = re.findall(r'href="([^"]+\.(?:xlsx|xlsm|xls)(?:\?[^"]*)?)"', r.text, re.I)
                abs_urls = []
                for h in hrefs:
                    if h.startswith("http"):
                        abs_urls.append(h)
                    else:
                        abs_urls.append(urljoin(pmc_url, h))
                abs_urls = sorted(set(abs_urls))
                if abs_urls:
                    return "open_pmc_suppl", abs_urls, 200
                # Also check static-content.springer.com inside PMC
                spr = [u for u in set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', r.text)) if SPREADSHEET_EXT_RE.search(u)]
                if spr:
                    return "open_pmc_springer_esm", sorted(spr), 200
                if status_note == "no_open_source_data":
                    status_note = "pmc_open_no_xlsx"
            elif r.status_code in (401, 403):
                if status_note == "no_open_source_data":
                    status_note = f"pmc_http_{r.status_code}"
        except Exception as e:
            if status_note == "no_open_source_data":
                status_note = f"pmc_err_{type(e).__name__}"

    if not doi.startswith(("10.1038/", "10.1007/", "10.1186/")) and not pmcid:
        status_note = "paywalled_or_non_oa_no_pmcid"

    return status_note, urls, http_status

def download_paper_xlsx(paper: dict, ring_dir: Path, max_files_per_paper: int = 20):
    pmid = str(paper.get("pmid", ""))
    doi = paper.get("doi", "")
    pub_types = paper.get("pub_types", [])
    is_review = any("review" in pt.lower() for pt in pub_types)

    if is_review:
        return {
            "pmid": pmid, "pmcid": paper.get("pmcid", ""), "doi": doi,
            "year": paper.get("year", 0), "journal": paper.get("journal_iso") or paper.get("journal", ""),
            "title": paper.get("title", ""), "ring": paper.get("ring"),
            "tags": paper.get("ring1_tags") or paper.get("ring2_collaborators") or [paper.get("last_author", "")],
            "status": "review_article_skipped", "urls_found": 0, "files_downloaded": 0, "files": [], "error": None
        }

    # Skip seed PMC12823430 (already in seed_pmc12823430/)
    if pmid == "41419665" or doi == "10.1038/s43587-025-01028-4":
        return {
            "pmid": pmid, "pmcid": paper.get("pmcid", ""), "doi": doi,
            "year": paper.get("year", 0), "journal": paper.get("journal_iso") or paper.get("journal", ""),
            "title": paper.get("title", ""), "ring": paper.get("ring"),
            "tags": paper.get("ring1_tags") or [],
            "status": "seed_already_in_seed_dir", "urls_found": 0, "files_downloaded": 0, "files": [], "error": None
        }

    # Fast-path: if already downloaded in ring_dir, skip network discovery if >=1 xlsx present!
    existing_pdir = ring_dir / f"{pmid}_{safe_slug(doi or paper.get('pmcid') or pmid)}"
    if existing_pdir.exists():
        existing_xls = sorted(str(p) for p in existing_pdir.glob("*.xls*") if p.stat().st_size > 1000)
        if existing_xls:
            return {
                "pmid": pmid,
                "pmcid": paper.get("pmcid", ""),
                "doi": doi,
                "year": paper.get("year", 0),
                "journal": paper.get("journal_iso") or paper.get("journal", ""),
                "title": paper.get("title", ""),
                "ring": paper.get("ring"),
                "tags": paper.get("ring1_tags") or paper.get("ring2_collaborators") or [paper.get("last_author", "")],
                "status": "cached_on_disk",
                "urls_found": len(existing_xls),
                "files_downloaded": len(existing_xls),
                "files": existing_xls,
            }

    status_note, urls, http_status = discover_esm_urls(paper)
    downloaded = []
    if urls:
        pdir = ring_dir / f"{pmid}_{safe_slug(doi or paper.get('pmcid') or pmid)}"
        pdir.mkdir(parents=True, exist_ok=True)
        sess = requests.Session()
        sess.headers.update(HEADERS)
        for u in urls[:max_files_per_paper]:
            fname = safe_slug(u.split("?")[0].split("/")[-1])
            if not fname.lower().endswith((".xlsx", ".xlsm", ".xls")):
                fname += ".xlsx"
            dst = pdir / fname
            if dst.exists() and dst.stat().st_size > 1000:
                downloaded.append(str(dst))
                continue
            try:
                rr = sess.get(u, timeout=45)
                if rr.status_code == 200 and len(rr.content) > 500:
                    # Verify valid zip/OLE magic bytes (not HTML error page!)
                    head = rr.content[:8]
                    if head[:2] == b"PK" or head[:4] == b"\xd0\xcf\x11\xe0":
                        dst.write_bytes(rr.content)
                        downloaded.append(str(dst))
            except Exception:
                pass
        if not downloaded:
            status_note = status_note + "_download_failed_or_html"

    return {
        "pmid": pmid,
        "pmcid": paper.get("pmcid", ""),
        "doi": doi,
        "year": paper.get("year", 0),
        "journal": paper.get("journal_iso") or paper.get("journal", ""),
        "title": paper.get("title", ""),
        "ring": paper.get("ring"),
        "tags": paper.get("ring1_tags") or paper.get("ring2_collaborators") or [paper.get("last_author", "")],
        "status": status_note,
        "urls_found": len(urls),
        "files_downloaded": len(downloaded),
        "files": downloaded,
    }

def main():
    data = json.loads(STEP3_JSON.read_text(encoding="utf-8"))
    r1 = [p for p in data["ring1_papers"] if p.get("ring") == "Ring1"]
    r2 = data["ring2_papers"]
    r3 = data["ring3_papers"]

    d1 = OUT_DIR / "ring1_xlsx"
    d2 = OUT_DIR / "ring2_xlsx"
    d3 = OUT_DIR / "ring3_xlsx"
    for d in (d1, d2, d3):
        d.mkdir(parents=True, exist_ok=True)

    tasks = []
    for p in r1:
        tasks.append((p, d1, 20))
    for p in r2:
        tasks.append((p, d2, 15))
    for p in r3:
        tasks.append((p, d3, 12))

    print(f"Harvesting open Source Data .xlsx across {len(r1)} Ring1 + {len(r2)} Ring2 + {len(r3)} Ring3 = {len(tasks)} papers (12 threads)...")
    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(download_paper_xlsx, p, d, mf) for p, d, mf in tasks]
        for idx, fut in enumerate(as_completed(futs), 1):
            res = fut.result()
            results.append(res)
            if res["files_downloaded"] > 0:
                print(f"  [{idx:3d}/{len(tasks)}] {res['ring']:14s} | {res['year']} | {res['pmid']} | {res['doi']:32s} -> {res['files_downloaded']:2d} xlsx ({res['status']})")

    elapsed = time.time() - t0
    print(f"\nHarvest complete in {elapsed:.1f}s!")

    # Summarize by ring
    summary = {}
    for rk in ("Ring1", "Ring2", "Ring3_OtherLab"):
        sub = [r for r in results if r["ring"] == rk]
        with_xlsx = [r for r in sub if r["files_downloaded"] > 0]
        total_files = sum(r["files_downloaded"] for r in with_xlsx)
        summary[rk] = {
            "papers_checked": len(sub),
            "papers_with_xlsx": len(with_xlsx),
            "xlsx_files_downloaded": total_files,
        }
        print(f"  {rk:15s}: papers_checked={len(sub):3d} | papers_with_xlsx={len(with_xlsx):3d} | total_xlsx={total_files:4d}")

    # Build need_institutional_pdf.csv for Ring 1 & Ring 2 papers lacking open xlsx (excluding reviews & seed)
    r1_map = {str(p["pmid"]): p for p in r1}
    r2_map = {str(p["pmid"]): p for p in r2}
    need_rows = []
    for res in sorted(results, key=lambda x: (x["ring"], -int(x.get("year", 0)), x["pmid"])):
        if res["ring"] not in ("Ring1", "Ring2"):
            continue
        if res["files_downloaded"] > 0:
            continue
        if res["status"] in ("review_article_skipped", "seed_already_in_seed_dir"):
            continue
        src = r1_map.get(res["pmid"]) or r2_map.get(res["pmid"]) or {}
        au_list = [a["full_name"] for a in src.get("authors", [])]
        au_str = "; ".join(au_list[:4] + (["..."] if len(au_list) > 6 else []) + au_list[-2:]) if len(au_list) > 6 else "; ".join(au_list)
        need_rows.append({
            "ring": res["ring"],
            "pmid": res["pmid"],
            "pmcid": res.get("pmcid", ""),
            "doi": res.get("doi", ""),
            "year": res.get("year", ""),
            "journal": res.get("journal", ""),
            "tags": "|".join(str(x) for x in res.get("tags", [])),
            "authors": au_str,
            "title": res.get("title", ""),
            "reason": res["status"],
        })

    need_csv = OUT_DIR / "need_institutional_pdf.csv"
    with need_csv.open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=["ring", "pmid", "pmcid", "doi", "year", "journal", "tags", "authors", "title", "reason"])
        w.writeheader()
        w.writerows(need_rows)

    manifest = {
        "elapsed_sec": round(elapsed, 2),
        "summary": summary,
        "need_institutional_pdf_count": len(need_rows),
        "results": results,
    }
    (OUT_DIR / "step4_harvest_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved step4_harvest_manifest.json and need_institutional_pdf.csv ({len(need_rows)} Ring1/Ring2 rows)")

if __name__ == "__main__":
    main()

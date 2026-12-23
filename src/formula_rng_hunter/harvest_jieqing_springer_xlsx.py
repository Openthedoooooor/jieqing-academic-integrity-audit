#!/usr/bin/env python3
"""
harvest_jieqing_springer_xlsx.py
--------------------------------
Fast harvester for real Open-Access Springer Nature (.xlsx) Source Data / Supplementary
Tables from verified NSFC Jieqing (3YY25*** / 8YY25***) papers (`10.1038/...` DOIs in
cohort_jieqing/jieqing_papers.csv).

Author: Agent 11
"""

from __future__ import annotations

import csv
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List

import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
}
XLSX_URL_RE = re.compile(r"https://static-content\.springer\.com/esm/[^\s\"'<>]+\.xlsx", re.IGNORECASE)


def load_nature_jieqing_dois(csv_path: str, limit: int = 80) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    seen = set()
    with open(csv_path, "r", encoding="utf-8-sig", errors="replace") as fh:
        for r in csv.DictReader(fh):
            doi = (r.get("doi") or "").strip()
            if not doi.startswith("10.1038/") or doi in seen:
                continue
            seen.add(doi)
            yr_s = (r.get("pub_year") or "0").strip()
            yr = int(yr_s) if yr_s.isdigit() else 0
            rows.append({
                "doi": doi,
                "pmid": (r.get("pmid") or "").strip(),
                "pmcid": (r.get("pmcid") or "").strip(),
                "journal": (r.get("journal") or "").strip(),
                "year": yr,
                "grants": (r.get("nsfc_jieqing_grants") or "").strip(),
                "title": (r.get("title") or "").strip(),
            })
    rows.sort(key=lambda x: x["year"], reverse=True)
    return rows[:limit]


def fetch_paper_xlsx(paper: Dict[str, Any], out_root: Path, max_per_paper: int = 4, max_mb: float = 15.0) -> Dict[str, Any]:
    doi = paper["doi"]
    art_id = doi.split("/", 1)[1]
    url = f"https://www.nature.com/articles/{art_id}"
    res = {**paper, "files": [], "status": "skipped"}
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        if r.status_code != 200:
            res["status"] = f"http_{r.status_code}"
            return res
        xlsx_urls = []
        seen_u = set()
        for u in XLSX_URL_RE.findall(r.text):
            if u not in seen_u:
                seen_u.add(u)
                xlsx_urls.append(u)
        if not xlsx_urls:
            res["status"] = "no_xlsx"
            return res

        safe_dir = out_root / doi.replace("/", "_")
        safe_dir.mkdir(parents=True, exist_ok=True)
        for u in xlsx_urls[:max_per_paper]:
            bn = os.path.basename(u.split("?")[0])
            dest = safe_dir / bn
            if dest.exists() and dest.stat().st_size > 200:
                res["files"].append(str(dest))
                continue
            with requests.get(u, headers=HEADERS, stream=True, timeout=20) as fr:
                if fr.status_code != 200:
                    continue
                clen = fr.headers.get("Content-Length")
                if clen and int(clen) > max_mb * 1024 * 1024:
                    continue
                data = fr.content
                if len(data) < 200 or len(data) > max_mb * 1024 * 1024:
                    continue
                dest.write_bytes(data)
                res["files"].append(str(dest))
        res["status"] = "ok" if res["files"] else "dl_empty"
    except Exception as e:
        res["status"] = f"err:{type(e).__name__}"
    return res


def main() -> None:
    out_dir = Path("/home/auditor/10T3/paper_audit/formula_rng_hunter")
    supp_root = out_dir / "harvested_jieqing_supp"
    supp_root.mkdir(parents=True, exist_ok=True)
    papers = load_nature_jieqing_dois("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.csv", limit=60)
    print(f"[Jieqing Springer Harvester] Found {len(papers)} NSFC Jieqing 10.1038/* DOIs", flush=True)

    downloaded: List[Dict[str, Any]] = []
    total_files = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(fetch_paper_xlsx, p, supp_root, 4) for p in papers]
        for fut in as_completed(futs):
            rec = fut.result()
            if rec["files"]:
                downloaded.append(rec)
                total_files += len(rec["files"])
                print(f"  + {rec['doi']} ({rec['grants']}, {rec['year']}): {len(rec['files'])} xlsx (total={total_files})", flush=True)
            if total_files >= 70:
                break

    # Merge into harvest_manifest.json
    mpath = out_dir / "harvest_manifest.json"
    mf = json.load(open(mpath, "r", encoding="utf-8")) if mpath.is_file() else {}
    mf["papers_queried"] = len(papers)
    mf["papers_with_tables"] = len(downloaded)
    mf["total_tabular_files"] = total_files
    mf["papers"] = downloaded
    with open(mpath, "w", encoding="utf-8") as fh:
        json.dump(mf, fh, indent=2, ensure_ascii=False)
    print(f"[Jieqing Springer Harvester] DONE: {total_files} real .xlsx files across {len(downloaded)} NSFC Jieqing papers!", flush=True)


if __name__ == "__main__":
    main()

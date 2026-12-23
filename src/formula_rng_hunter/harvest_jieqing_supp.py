#!/usr/bin/env python3
"""
harvest_jieqing_supp.py
-----------------------
Politely harvests real Open-Access supplementary spreadsheets (.xlsx/.xlsm/.xls/.csv/.tsv)
and linked GEO expression matrices (.txt.gz/.tsv.gz/.csv.gz/.xlsx) from verified NSFC
Life Sciences (3YY25***) and Medicine (8YY25***) Distinguished Young Scholars (杰青) papers.

Sources (in priority order):
  1. Verified NSFC Jieqing PMCIDs from `/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.csv` (READ-ONLY)
  2. Europe PMC official REST API (`/supplementaryFiles` + `/fullTextXML`)
  3. NCBI GEO FTP (`/geo/series/GSEnnn/GSEnnnnnn/suppl/`)

Author: Agent 11
"""

from __future__ import annotations

import csv
import io
import json
import os
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Tuple

import requests

EPMC_SEARCH_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
EPMC_SUPP_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
EPMC_XML_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"

JIEQING_GRANT_RE = re.compile(r"\b([38](?:1[5-9]|2[0-5])25\d{3})\b")
GSE_RE = re.compile(r"\b(GSE\d{5,7})\b")

TABULAR_EXTS = (".xlsx", ".xlsm", ".xls", ".csv", ".tsv")
GEO_MATRIX_EXTS = (".txt.gz", ".tsv.gz", ".csv.gz", ".xlsx", ".xls")

HEADERS = {
    "User-Agent": "PaperAudit-ResearchBot/1.0 (Academic Integrity QA; EuropePMC-OA)"
}


def load_jieqing_papers_from_cohort_csv(csv_path: str, max_papers: int = 160) -> List[Dict[str, Any]]:
    """Reads verified NSFC Jieqing papers with PMCIDs from cohort_jieqing/jieqing_papers.csv (READ-ONLY)."""
    if not os.path.isfile(csv_path):
        return []
    rows_prioritized: List[Tuple[int, Dict[str, Any]]] = []
    seen = set()
    try:
        with open(csv_path, "r", encoding="utf-8-sig", errors="replace") as fh:
            reader = csv.DictReader(fh)
            for row in reader:
                pmcid = (row.get("pmcid") or "").strip()
                if not pmcid or not pmcid.startswith("PMC") or pmcid in seen:
                    continue
                seen.add(pmcid)
                year_s = (row.get("pub_year") or "0").strip()
                year = int(year_s) if year_s.isdigit() else 0
                journal = (row.get("journal") or "").strip()
                wetlab = (row.get("wetlab_hits") or "").strip()
                grants_s = (row.get("nsfc_jieqing_grants") or "").strip()
                # Prioritize recent (2021-2025) wet-lab papers & Nature/Cell/Science/Nat Commun/NAR/Sci Adv/eLife
                score = year * 10
                if wetlab:
                    score += 500
                jl = journal.lower()
                if any(k in jl for k in ("nature", "cell", "science", "nucleic acids", "elife", "pnas", "embo", "molecular", "plos", "genome", "cancer", "immun")):
                    score += 300
                rows_prioritized.append((score, {
                    "pmcid": pmcid,
                    "pmid": (row.get("pmid") or "").strip(),
                    "doi": (row.get("doi") or "").strip(),
                    "title": (row.get("title") or "").strip(),
                    "journal": journal,
                    "year": str(year) if year else "",
                    "grants": [g.strip() for g in re.split(r"[;,|\s]+", grants_s) if g.strip()],
                }))
    except Exception as e:
        print(f"[Harvester] Warning reading {csv_path}: {e}", flush=True)
        return []

    rows_prioritized.sort(key=lambda x: x[0], reverse=True)
    return [r for _, r in rows_prioritized[:max_papers]]


def search_epmc_fallback(max_papers: int = 80) -> List[Dict[str, Any]]:
    """Fallback Europe PMC search if cohort CSV is absent."""
    queries = [
        '("320250" OR "321250" OR "322250" OR "820250" OR "821250" OR "822250") AND OPEN_ACCESS:Y',
        '("319250" OR "819250" OR "318250" OR "818250") AND OPEN_ACCESS:Y',
    ]
    seen: set = set()
    papers: List[Dict[str, Any]] = []
    for q in queries:
        try:
            r = requests.get(
                EPMC_SEARCH_URL,
                params={"query": q, "format": "json", "resultType": "lite", "pageSize": 50},
                headers=HEADERS,
                timeout=20,
            )
            if r.status_code != 200:
                continue
            for item in r.json().get("resultList", {}).get("result", []):
                pmcid = item.get("pmcid", "")
                if not pmcid or pmcid in seen:
                    continue
                seen.add(pmcid)
                papers.append({
                    "pmcid": pmcid,
                    "pmid": item.get("pmid", ""),
                    "doi": item.get("doi", ""),
                    "title": item.get("title", ""),
                    "journal": item.get("journalTitle", ""),
                    "year": item.get("pubYear", ""),
                    "grants": [],
                })
                if len(papers) >= max_papers:
                    return papers
        except Exception:
            continue
    return papers


def download_paper_suppl(
    paper: Dict[str, Any],
    supp_root: Path,
    max_zip_mb: float = 40.0,
    max_file_mb: float = 20.0,
) -> Dict[str, Any]:
    pmcid = paper["pmcid"]
    out_info = {**paper, "extracted_files": [], "gse_ids": [], "status": "skipped"}

    pdir = supp_root / pmcid
    if pdir.exists():
        existing = [str(p) for p in pdir.iterdir() if p.is_file() and p.name.lower().endswith(TABULAR_EXTS)]
        if existing:
            out_info["extracted_files"] = existing
            out_info["status"] = "cached"
            return out_info

    url = EPMC_SUPP_URL.format(pmcid=pmcid)
    try:
        with requests.get(url, headers=HEADERS, stream=True, timeout=25) as resp:
            if resp.status_code != 200:
                out_info["status"] = f"http_{resp.status_code}"
                return out_info
            clen = resp.headers.get("Content-Length")
            if clen and int(clen) > max_zip_mb * 1024 * 1024:
                out_info["status"] = "zip_too_large"
                return out_info
            buf = io.BytesIO()
            total = 0
            limit = int(max_zip_mb * 1024 * 1024)
            for chunk in resp.iter_content(chunk_size=65536):
                if not chunk:
                    continue
                total += len(chunk)
                if total > limit:
                    out_info["status"] = "stream_too_large"
                    return out_info
                buf.write(chunk)
    except Exception as e:
        out_info["status"] = f"err:{type(e).__name__}"
        return out_info

    buf.seek(0)
    if not zipfile.is_zipfile(buf):
        out_info["status"] = "not_zip"
        return out_info

    extracted: List[str] = []
    try:
        with zipfile.ZipFile(buf, "r") as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                bn = os.path.basename(info.filename)
                if not bn or bn.startswith(".") or bn.startswith("~$"):
                    continue
                if not bn.lower().endswith(TABULAR_EXTS):
                    continue
                if info.file_size > max_file_mb * 1024 * 1024 or info.file_size < 100:
                    continue
                pdir.mkdir(parents=True, exist_ok=True)
                safe_bn = re.sub(r"[^A-Za-z0-9._\-]", "_", bn)
                dest = pdir / safe_bn
                with zf.open(info, "r") as src, open(dest, "wb") as dst:
                    dst.write(src.read())
                extracted.append(str(dest))
                if len(extracted) >= 6:
                    break
    except Exception as e:
        out_info["status"] = f"unzip_err:{type(e).__name__}"
        return out_info

    out_info["extracted_files"] = extracted
    out_info["status"] = "ok" if extracted else "no_tabular_files"

    # Fetch XML to find linked GSE accessions
    if extracted:
        try:
            rx = requests.get(EPMC_XML_URL.format(pmcid=pmcid), headers=HEADERS, timeout=15)
            if rx.status_code == 200:
                txt = rx.text
                g_matches = sorted(set(JIEQING_GRANT_RE.findall(txt)))
                if g_matches:
                    out_info["grants"] = sorted(set(out_info["grants"] + g_matches))
                out_info["gse_ids"] = sorted(set(GSE_RE.findall(txt)))[:5]
        except Exception:
            pass

    return out_info


def harvest_geo_matrices(gse_ids: List[str], geo_root: Path, max_files: int = 12, max_file_mb: float = 18.0) -> List[Dict[str, Any]]:
    downloaded: List[Dict[str, Any]] = []
    geo_root.mkdir(parents=True, exist_ok=True)
    for gse in gse_ids:
        if len(downloaded) >= max_files:
            break
        prefix = gse[:-3] + "nnn" if len(gse) > 6 else "GSEnnn"
        suppl_url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{prefix}/{gse}/suppl/"
        try:
            r = requests.get(suppl_url, headers=HEADERS, timeout=15)
            if r.status_code != 200:
                continue
            hrefs = re.findall(r'href="([^"]+)"', r.text)
            candidates = [
                h for h in hrefs
                if h.lower().endswith(GEO_MATRIX_EXTS)
                and not h.lower().endswith("_raw.tar")
                and any(k in h.lower() for k in ("count", "tpm", "fpkm", "expr", "matrix", "norm", "rpkm", "cpm", "rna", "gene", "prot"))
            ]
            if not candidates:
                candidates = [h for h in hrefs if h.lower().endswith((".tsv.gz", ".csv.gz", ".txt.gz")) and "readme" not in h.lower()]
            for fn in candidates[:2]:
                if len(downloaded) >= max_files:
                    break
                furl = suppl_url + fn
                gdir = geo_root / gse
                gdir.mkdir(parents=True, exist_ok=True)
                dest = gdir / os.path.basename(fn)
                if dest.exists() and dest.stat().st_size > 200:
                    downloaded.append({"gse": gse, "file": str(dest), "url": furl, "status": "cached"})
                    continue
                with requests.get(furl, headers=HEADERS, stream=True, timeout=25) as fr:
                    if fr.status_code != 200:
                        continue
                    clen = fr.headers.get("Content-Length")
                    if clen and int(clen) > max_file_mb * 1024 * 1024:
                        continue
                    total = 0
                    limit = int(max_file_mb * 1024 * 1024)
                    chunks = []
                    too_big = False
                    for ch in fr.iter_content(chunk_size=65536):
                        if not ch:
                            continue
                        total += len(ch)
                        if total > limit:
                            too_big = True
                            break
                        chunks.append(ch)
                    if too_big or total < 200:
                        continue
                    with open(dest, "wb") as out_f:
                        for ch in chunks:
                            out_f.write(ch)
                    downloaded.append({"gse": gse, "file": str(dest), "url": furl, "size_bytes": total, "status": "ok"})
                    print(f"[GEO] Downloaded {gse}/{fn} ({total} bytes)", flush=True)
        except Exception:
            continue
    return downloaded


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser(description="Harvest NSFC Jieqing PMC OA supplementary tables & GEO expression matrices")
    ap.add_argument("--out-dir", default="/home/auditor/10T3/paper_audit/formula_rng_hunter")
    ap.add_argument("--cohort-csv", default="/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.csv")
    ap.add_argument("--target-tables", type=int, default=90)
    ap.add_argument("--target-geo", type=int, default=12)
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    supp_root = out_dir / "harvested_jieqing_supp"
    geo_root = out_dir / "harvested_geo_matrices"
    supp_root.mkdir(parents=True, exist_ok=True)

    papers = load_jieqing_papers_from_cohort_csv(args.cohort_csv, max_papers=180)
    if not papers:
        papers = search_epmc_fallback(max_papers=100)
    print(f"[Harvester] Loaded {len(papers)} candidate NSFC Jieqing OA papers with PMCIDs.", flush=True)

    records: List[Dict[str, Any]] = []
    total_tables = 0
    gse_pool: List[str] = []

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        batch_size = 18
        for start in range(0, len(papers), batch_size):
            if total_tables >= args.target_tables:
                break
            batch = papers[start : start + batch_size]
            futs = [ex.submit(download_paper_suppl, p, supp_root) for p in batch]
            for fut in as_completed(futs):
                rec = fut.result()
                records.append(rec)
                n_ex = len(rec.get("extracted_files", []))
                total_tables += n_ex
                for gse in rec.get("gse_ids", []):
                    if gse not in gse_pool:
                        gse_pool.append(gse)
            print(
                f"[Harvester] Processed {min(start+batch_size, len(papers))}/{len(papers)} papers -> "
                f"{total_tables} tabular files, {len(gse_pool)} GSE IDs",
                flush=True,
            )

    geo_files = harvest_geo_matrices(gse_pool, geo_root, max_files=args.target_geo)
    print(
        f"[Harvester] Downloaded {len(geo_files)} real GEO supplementary expression matrices "
        f"from {len(gse_pool)} discovered GSEs.",
        flush=True,
    )

    manifest = {
        "papers_queried": len(records),
        "papers_with_tables": sum(1 for r in records if r.get("extracted_files")),
        "total_tabular_files": total_tables,
        "geo_matrices_downloaded": len(geo_files),
        "gse_discovered": gse_pool,
        "papers": [r for r in records if r.get("extracted_files")],
        "geo_files": geo_files,
    }
    manifest_path = out_dir / "harvest_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)
    print(f"[Harvester] Saved manifest to {manifest_path}", flush=True)


if __name__ == "__main__":
    main()

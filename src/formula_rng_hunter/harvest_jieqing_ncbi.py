#!/usr/bin/env python3
"""
harvest_jieqing_ncbi.py
-----------------------
Fast, reliable NCBI-only harvester for:
  1. Real NSFC Jieqing (3YY25*** / 8YY25***) PMC OA supplementary spreadsheets
     (.xlsx/.xlsm/.xls/.csv/.tsv) via NCBI OA Web Service + ftp.ncbi.nlm.nih.gov/pub/pmc/.
  2. Real GEO RNA-seq / expression supplementary matrices (.txt.gz/.tsv.gz/.csv.gz/.xlsx)
     linked to NSFC Jieqing PMIDs via NCBI E-utilities elink(pubmed->gds) +
     ftp.ncbi.nlm.nih.gov/geo/series/.

Author: Agent 11
"""

from __future__ import annotations

import csv
import io
import json
import os
import re
import tarfile
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Tuple

import requests

OA_FCGI = "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi"
EUTILS_ELINK = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi"
EUTILS_ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"

TABULAR_EXTS = (".xlsx", ".xlsm", ".xls", ".csv", ".tsv")
GEO_MATRIX_EXTS = (".txt.gz", ".tsv.gz", ".csv.gz", ".xlsx", ".xls")

HEADERS = {"User-Agent": "PaperAudit-ResearchBot/1.0 (NCBI-OA-GEO-Audit)"}


def load_jieqing_cohort(csv_path: str, max_papers: int = 250) -> List[Dict[str, Any]]:
    if not os.path.isfile(csv_path):
        return []
    scored: List[Tuple[int, Dict[str, Any]]] = []
    seen: set = set()
    with open(csv_path, "r", encoding="utf-8-sig", errors="replace") as fh:
        for row in csv.DictReader(fh):
            pmcid = (row.get("pmcid") or "").strip()
            pmid = (row.get("pmid") or "").strip()
            if not pmcid or not pmcid.startswith("PMC") or pmcid in seen:
                continue
            seen.add(pmcid)
            year_s = (row.get("pub_year") or "0").strip()
            year = int(year_s) if year_s.isdigit() else 0
            journal = (row.get("journal") or "").strip()
            wetlab = (row.get("wetlab_hits") or "").strip()
            grants = (row.get("nsfc_jieqing_grants") or "").strip()
            score = year * 10 + (400 if wetlab else 0)
            jl = journal.lower()
            if any(k in jl for k in ("nature", "cell", "science", "nucleic acids", "elife", "pnas", "genome", "cancer", "molecular", "plos", "bmc", "frontiers")):
                score += 250
            scored.append((score, {
                "pmcid": pmcid,
                "pmid": pmid,
                "doi": (row.get("doi") or "").strip(),
                "title": (row.get("title") or "").strip(),
                "journal": journal,
                "year": str(year) if year else "",
                "grants": grants,
            }))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [p for _, p in scored[:max_papers]]


def fetch_pmc_oa_tables(paper: Dict[str, Any], supp_root: Path, max_tar_mb: float = 35.0, max_file_mb: float = 15.0) -> Dict[str, Any]:
    pmcid = paper["pmcid"]
    out = {**paper, "extracted_files": [], "status": "skipped"}
    pdir = supp_root / pmcid
    if pdir.exists():
        ex = [str(p) for p in pdir.iterdir() if p.is_file() and p.name.lower().endswith(TABULAR_EXTS)]
        if ex:
            out["extracted_files"] = ex
            out["status"] = "cached"
            return out

    # Step 1: Query NCBI OA service for ftp tar.gz link
    try:
        r = requests.get(OA_FCGI, params={"id": pmcid}, headers=HEADERS, timeout=12)
        if r.status_code != 200:
            out["status"] = f"oa_http_{r.status_code}"
            return out
        root = ET.fromstring(r.text)
        tgz_url = ""
        for link in root.iter("link"):
            if link.attrib.get("format") == "tgz":
                href = link.attrib.get("href", "")
                if href.startswith("ftp://"):
                    href = "https://" + href[len("ftp://"):]
                tgz_url = href
                break
        if not tgz_url:
            out["status"] = "no_oa_tgz"
            return out
    except Exception as e:
        out["status"] = f"oa_err:{type(e).__name__}"
        return out

    # Step 2: Check Content-Length and download tar.gz from ftp.ncbi.nlm.nih.gov (https)
    try:
        with requests.get(tgz_url, headers=HEADERS, stream=True, timeout=25) as resp:
            if resp.status_code != 200:
                out["status"] = f"tgz_http_{resp.status_code}"
                return out
            clen = resp.headers.get("Content-Length")
            if clen and int(clen) > max_tar_mb * 1024 * 1024:
                out["status"] = "tgz_too_large"
                return out
            buf = io.BytesIO()
            total = 0
            limit = int(max_tar_mb * 1024 * 1024)
            for chunk in resp.iter_content(chunk_size=65536):
                if not chunk:
                    continue
                total += len(chunk)
                if total > limit:
                    out["status"] = "stream_too_large"
                    return out
                buf.write(chunk)
    except Exception as e:
        out["status"] = f"dl_err:{type(e).__name__}"
        return out

    # Step 3: Extract ONLY tabular files (.xlsx/.xlsm/.xls/.csv/.tsv) from tar.gz
    buf.seek(0)
    extracted: List[str] = []
    try:
        with tarfile.open(fileobj=buf, mode="r:gz") as tf:
            for member in tf.getmembers():
                if not member.isfile():
                    continue
                bn = os.path.basename(member.name)
                if not bn or bn.startswith(".") or bn.startswith("~$"):
                    continue
                if not bn.lower().endswith(TABULAR_EXTS):
                    continue
                if member.size > max_file_mb * 1024 * 1024 or member.size < 100:
                    continue
                fobj = tf.extractfile(member)
                if fobj is None:
                    continue
                pdir.mkdir(parents=True, exist_ok=True)
                safe_bn = re.sub(r"[^A-Za-z0-9._\-]", "_", bn)
                dest = pdir / safe_bn
                with open(dest, "wb") as dst:
                    dst.write(fobj.read())
                extracted.append(str(dest))
                if len(extracted) >= 6:
                    break
    except Exception as e:
        out["status"] = f"tar_err:{type(e).__name__}"
        return out

    out["extracted_files"] = extracted
    out["status"] = "ok" if extracted else "no_tabular_in_tgz"
    return out


def discover_jieqing_gse_via_elink(pmids: List[str], max_gse: int = 35) -> List[str]:
    """Uses NCBI E-utilities elink(pubmed->gds) + esummary(gds) to find real GEO Series (GSE*) from NSFC Jieqing PMIDs."""
    gds_ids: List[str] = []
    # Query in batches of 80 PMIDs
    for i in range(0, min(len(pmids), 800), 80):
        batch = [p for p in pmids[i : i + 80] if p.isdigit()]
        if not batch:
            continue
        try:
            r = requests.get(
                EUTILS_ELINK,
                params={
                    "dbfrom": "pubmed",
                    "db": "gds",
                    "id": ",".join(batch),
                    "retmode": "json",
                },
                headers=HEADERS,
                timeout=15,
            )
            if r.status_code != 200:
                continue
            data = r.json()
            for ls in data.get("linksets", []):
                for ldb in ls.get("linksetdbs", []):
                    for lid in ldb.get("links", []):
                        s = str(lid)
                        if s not in gds_ids:
                            gds_ids.append(s)
        except Exception:
            continue
        time.sleep(0.35)
        if len(gds_ids) >= max_gse * 3:
            break

    if not gds_ids:
        return []

    gse_list: List[str] = []
    for i in range(0, min(len(gds_ids), 150), 50):
        batch = gds_ids[i : i + 50]
        try:
            r = requests.get(
                EUTILS_ESUMMARY,
                params={"db": "gds", "id": ",".join(batch), "retmode": "json"},
                headers=HEADERS,
                timeout=15,
            )
            if r.status_code != 200:
                continue
            res = r.json().get("result", {})
            for gid in batch:
                item = res.get(gid, {})
                acc = str(item.get("accession", ""))
                if acc.startswith("GSE") and acc not in gse_list:
                    gse_list.append(acc)
        except Exception:
            continue
        time.sleep(0.35)
        if len(gse_list) >= max_gse:
            break
    return gse_list[:max_gse]


def download_geo_matrices(gse_ids: List[str], geo_root: Path, max_files: int = 15, max_file_mb: float = 18.0) -> List[Dict[str, Any]]:
    geo_root.mkdir(parents=True, exist_ok=True)
    downloaded: List[Dict[str, Any]] = []
    for gse in gse_ids:
        if len(downloaded) >= max_files:
            break
        prefix = gse[:-3] + "nnn" if len(gse) > 6 else "GSEnnn"
        suppl_url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{prefix}/{gse}/suppl/"
        try:
            r = requests.get(suppl_url, headers=HEADERS, timeout=12)
            if r.status_code != 200:
                continue
            hrefs = re.findall(r'href="([^"]+)"', r.text)
            cands = [
                h for h in hrefs
                if h.lower().endswith(GEO_MATRIX_EXTS)
                and not h.lower().endswith("_raw.tar")
                and any(k in h.lower() for k in ("count", "tpm", "fpkm", "expr", "matrix", "norm", "rpkm", "cpm", "rna", "gene", "prot"))
            ]
            if not cands:
                cands = [h for h in hrefs if h.lower().endswith((".tsv.gz", ".csv.gz", ".txt.gz", ".xlsx")) and "readme" not in h.lower()]
            for fn in cands[:2]:
                if len(downloaded) >= max_files:
                    break
                furl = suppl_url + fn
                gdir = geo_root / gse
                gdir.mkdir(parents=True, exist_ok=True)
                dest = gdir / re.sub(r"[^A-Za-z0-9._\-]", "_", os.path.basename(fn))
                if dest.exists() and dest.stat().st_size > 200:
                    downloaded.append({"gse": gse, "file": str(dest), "url": furl, "status": "cached"})
                    continue
                with requests.get(furl, headers=HEADERS, stream=True, timeout=20) as fr:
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

    ap = argparse.ArgumentParser(description="NCBI PMC OA + GEO Harvester for NSFC Jieqing Cohort")
    ap.add_argument("--out-dir", default="/home/auditor/10T3/paper_audit/formula_rng_hunter")
    ap.add_argument("--cohort-csv", default="/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.csv")
    ap.add_argument("--target-tables", type=int, default=75)
    ap.add_argument("--target-geo", type=int, default=15)
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    supp_root = out_dir / "harvested_jieqing_supp"
    geo_root = out_dir / "harvested_geo_matrices"
    supp_root.mkdir(parents=True, exist_ok=True)

    papers = load_jieqing_cohort(args.cohort_csv, max_papers=300)
    print(f"[NCBI Harvester] Loaded {len(papers)} NSFC Jieqing OA papers with PMCIDs.", flush=True)

    # 1. Discover & download REAL GEO RNA-seq expression matrices linked to NSFC Jieqing PMIDs!
    pmids = [p["pmid"] for p in papers if p.get("pmid")]
    gse_ids = discover_jieqing_gse_via_elink(pmids, max_gse=40)
    print(f"[NCBI Harvester] Discovered {len(gse_ids)} real GEO Series (GSE*) linked to NSFC Jieqing PMIDs: {gse_ids[:15]}", flush=True)
    geo_files = download_geo_matrices(gse_ids, geo_root, max_files=args.target_geo)
    print(f"[NCBI Harvester] Downloaded {len(geo_files)} real GEO supplementary expression matrices.", flush=True)

    # 2. Download PMC OA supplementary tables (.xlsx/.xls/.csv/.tsv) via NCBI OA tar.gz
    records: List[Dict[str, Any]] = []
    total_tables = 0
    batch_size = 18
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        for start in range(0, min(len(papers), 180), batch_size):
            if total_tables >= args.target_tables:
                break
            batch = papers[start : start + batch_size]
            futs = [ex.submit(fetch_pmc_oa_tables, p, supp_root) for p in batch]
            for fut in as_completed(futs):
                rec = fut.result()
                records.append(rec)
                total_tables += len(rec.get("extracted_files", []))
            print(
                f"[NCBI Harvester] PMC OA processed {min(start+batch_size, len(papers))}/180 papers -> {total_tables} tabular files",
                flush=True,
            )

    manifest = {
        "papers_queried": len(records),
        "papers_with_tables": sum(1 for r in records if r.get("extracted_files")),
        "total_tabular_files": total_tables,
        "gse_discovered": gse_ids,
        "geo_matrices_downloaded": len(geo_files),
        "papers": [r for r in records if r.get("extracted_files")],
        "geo_files": geo_files,
    }
    mpath = out_dir / "harvest_manifest.json"
    with open(mpath, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)
    print(f"[NCBI Harvester] COMPLETE! Manifest saved to {mpath}", flush=True)


if __name__ == "__main__":
    main()

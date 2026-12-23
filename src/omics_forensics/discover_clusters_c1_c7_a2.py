#!/usr/bin/env python3
"""Phase A2 Supplement: Expand GEO/SRA discovery for closed-access seed Nature DOIs & C1/C3/C6_Wang/C7_Hu/C7_Xu/SD_L2_01."""

from __future__ import annotations

import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/sweep_omics_clusters_C1_C7")
sys.path.insert(0, str(OUT_DIR))
import discover_clusters_c1_c7 as disc  # type: ignore

ALL_ACC_RE = re.compile(r"\b(GSE\d{2,}|PRJNA\d{3,}|PRJEB\d{3,}|PRJDB\d{3,}|[SED]RP\d{6,}|PRJCA\d{4,}|CRA\d{4,}|HRA\d{4,}|OMIX\d{4,}|PXD\d{4,})\b", re.I)

SEED_NATURE_DOIS = [
    ("C1", "10.1038/s41467-026-70222-8"),
    ("C1", "10.1038/s43018-025-01031-z"),
    ("C2", "10.1038/s43587-025-00927-w"),
    ("C3", "10.1038/s41556-025-01610-3"),
    ("C4", "10.1038/s42255-022-00616-7"),
    ("SD_L2_01", "10.1038/s41591-024-03405-9"),
]

PI_GDS_SEARCHES = [
    ("C1", '"Xiaoping Miao"[Author] OR "Jianbo Tian"[Author]'),
    ("C3", '"Lei Li"[Author] AND ("Xi\'an Jiaotong"[Affiliation] OR "Xian Jiaotong"[Affiliation])'),
    ("C6_Wang", '"Ertao Wang"[Author]'),
    ("C7_Hu", '"Xinyang Hu"[Author] AND "Zhejiang"[Affiliation]'),
    ("C7_Xu", '"Rui-Hua Xu"[Author] AND "Sun Yat-sen"[Affiliation]'),
    ("SD_L2_01", '"Hongwei Zhou"[Author] AND ("Southern Medical"[Affiliation] OR "Zhujiang"[Affiliation])'),
]


def main() -> int:
    path = OUT_DIR / "phaseA_cluster_discovery.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    http = disc.ResilientHTTP(delay=0.45)

    new_gses: Dict[str, Set[str]] = defaultdict(set)
    new_sras: Dict[str, Set[str]] = defaultdict(set)
    seed_doi_da_notes: Dict[str, Any] = {}

    print("=== 1) Checking public Nature.com Data Availability for all 6 Seed DOIs ===")
    for cid, doi in SEED_NATURE_DOIS:
        slug = doi.split("/", 1)[1]
        url = f"https://www.nature.com/articles/{slug}"
        try:
            r = http.get(url, timeout=20, delay=0.5)
            found = sorted(set(m.group(1).upper() for m in ALL_ACC_RE.finditer(r.text or ""))) if r.ok else []
            # Filter obvious JS/CSS noise if any
            found = [x for x in found if not x.startswith(("HRA0000", "GSE000"))]
            seed_doi_da_notes[doi] = {"cluster": cid, "http_status": r.status_code, "accessions_found": found}
            print(f"  {cid} {doi} -> HTTP {r.status_code} | accs={found}")
            for a in found:
                if a.startswith("GSE"):
                    new_gses[a].add(cid)
                elif a.startswith(("PRJNA", "PRJEB", "PRJDB", "SRP", "ERP", "DRP")):
                    new_sras[a].add(cid)
        except Exception as exc:
            seed_doi_da_notes[doi] = {"cluster": cid, "error": str(exc)[:100]}
            print(f"  {cid} {doi} -> err {exc}")

    print("\n=== 2) PubMed -> GDS elink expansion for C1, C3, C6_Wang, C7_Hu, C7_Xu, SD_L2_01 ===")
    for cid, q in PI_GDS_SEARCHES:
        r = http.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
            params={"db": "pubmed", "term": f"({q}) AND 2019:2026[PDAT]", "retmode": "json", "retmax": 60},
        )
        pmids = r.json().get("esearchresult", {}).get("idlist", []) if r.ok else []
        if not pmids:
            print(f"  {cid}: 0 pmids")
            continue
        el = http.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi",
            params=[("dbfrom", "pubmed"), ("db", "gds"), ("retmode", "json")] + [("id", x) for x in pmids],
        )
        gses_found: Set[str] = set()
        if el.ok:
            for ls in el.json().get("linksets", []):
                for ldb in ls.get("linksetdbs") or []:
                    for u in ldb.get("links") or []:
                        us = str(u)
                        if us.startswith("200") and len(us) >= 8:
                            gses_found.add(f"GSE{int(us) - 200000000}")
        # Cap to most recent 6 GSEs per expanded PI to stay crisp & focused
        top_gses = sorted(gses_found, key=lambda x: int(x[3:]), reverse=True)[:6]
        print(f"  {cid}: {len(pmids)} pmids -> {len(gses_found)} GDS GSEs (taking top {len(top_gses)}): {top_gses}")
        for g in top_gses:
            new_gses[g].add(cid)
            if g not in data["clusters"][cid]["unique_accessions"]:
                data["clusters"][cid]["unique_accessions"].append(g)

    # Fetch GEO SOFT metadata for newly added GSEs
    geo_meta = data["geo_metadata"]
    ena_studies = data["ena_studies"]
    added_gse_cnt = 0
    for gse, cset in sorted(new_gses.items()):
        if gse in geo_meta:
            geo_meta[gse]["clusters"] = sorted(set(geo_meta[gse].get("clusters", [])) | cset)
            continue
        meta = disc.fetch_geo_soft_metadata(http, gse)
        meta["clusters"] = sorted(cset)
        geo_meta[gse] = meta
        added_gse_cnt += 1
        for bp in meta.get("linked_bioprojects", []):
            new_sras[bp].update(cset)
        for srp in meta.get("linked_srps", []):
            new_sras[srp].update(cset)
        print(
            f"  [NEW GSE] {gse} ({','.join(sorted(cset))}) status={meta.get('status')} "
            f"n={meta.get('sample_count')} supp={len(meta.get('supplementary_files', []))} BP={meta.get('linked_bioprojects', [])} org={meta.get('organisms', [])[:2]}"
        )

    # Query ENA for newly added BioProject/SRPs
    added_sra_cnt = 0
    for sacc, cset in sorted(new_sras.items()):
        if sacc in ena_studies:
            ena_studies[sacc]["clusters"] = sorted(set(ena_studies[sacc].get("clusters", [])) | cset)
            continue
        runs = disc.fetch_ena_runs(http, sacc, limit=150)
        if runs:
            ena_studies[sacc] = {
                "accession": sacc,
                "clusters": sorted(cset),
                "run_count": len(runs),
                "organisms": sorted({r.get("scientific_name", "") for r in runs if r.get("scientific_name")}),
                "strategies": sorted({r.get("library_strategy", "") for r in runs if r.get("library_strategy")}),
                "instruments": sorted({r.get("instrument_model", "") for r in runs if r.get("instrument_model")}),
                "runs_with_fastq": sum(1 for r in runs if r.get("fastq_ftp")),
                "runs": runs,
            }
            added_sra_cnt += 1
            print(f"  [NEW ENA] {sacc} ({','.join(sorted(cset))}) runs={len(runs)} {ena_studies[sacc]['strategies'][:2]} {ena_studies[sacc]['organisms'][:2]}")
        else:
            ena_studies[sacc] = {"accession": sacc, "clusters": sorted(cset), "run_count": 0, "runs": []}

    data["seed_nature_doi_da_notes"] = seed_doi_da_notes
    data["totals"] = {
        "total_unique_gses": len(geo_meta),
        "public_gses_with_supp_files": sum(1 for g in geo_meta.values() if g.get("supplementary_files")),
        "total_sra_studies_with_runs": sum(1 for s in ena_studies.values() if s.get("run_count", 0) > 0),
        "total_ena_runs_discovered": sum(s.get("run_count", 0) for s in ena_studies.values()),
    }
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nPHASE A2 DONE: +{added_gse_cnt} GSEs, +{added_sra_cnt} ENA studies | TOTALS={data['totals']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

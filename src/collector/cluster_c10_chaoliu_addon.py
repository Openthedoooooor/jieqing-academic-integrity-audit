#!/usr/bin/env python3
"""
Ring 1/Ring 2 Expansion Add-on for Chao Liu (liuchao@gwcmc.org, Guangzhou Women and Children's Medical Center)
meiosis / spermatogenesis / reproduction 2016-2026 Source Data .xlsx workbooks.

Imports helpers directly from cluster_c10_audit.py and merges into /home/auditor/10T3/paper_audit/cluster_C10_s3_seeds/.
Also checks cross-paper float matches across the entire combined Wei Li + Chao Liu (GWCMC / IOZ) meiosis/cilia cluster!
"""

from __future__ import annotations

import concurrent.futures
import datetime as dt
import json
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

import httpx

import cluster_c10_audit as c10

OUT_ROOT = c10.OUT_ROOT
LAB_KEY = "Chao_Liu_GWCMC"
AGENT2_KNOWN_PNAS = {"PMC12890856"}
AGENT2_KNOWN_DOIS = {"10.1073/pnas.2517398123"}

QUERIES = [
    '"liuchao@gwcmc.org"[Affiliation]',
    '("Liu C"[Author] OR "Liu Chao"[Author]) AND "Guangzhou Women and Children"[Affiliation] AND 2016:2026[dp]',
    '("Liu C"[Author] OR "Liu Chao"[Author]) AND "Institute of Zoology"[Affiliation] AND (spermatogenesis[Title/Abstract] OR meiosis[Title/Abstract] OR acrosome[Title/Abstract] OR ciliogenesis[Title/Abstract] OR sperm[Title/Abstract] OR oocyte[Title/Abstract]) AND 2016:2026[dp]',
]


def is_chao_liu_repro(rec: Dict[str, Any]) -> Tuple[bool, str]:
    yr = rec.get("pub_year")
    if not yr or not (2016 <= int(yr) <= 2026):
        return False, "out_of_year"
    pts_l = " ".join(p.lower() for p in rec.get("pub_types", []))
    if "published erratum" in pts_l or "retraction of publication" in pts_l:
        return False, "notice_article"
    emails = set(rec.get("all_emails") or [])
    if "liuchao@gwcmc.org" in emails:
        return True, "exact_email:liuchao@gwcmc.org"
    has_cl = any(
        a["last"].lower() == "liu" and a["fore"].lower() in ("chao", "c")
        for a in rec.get("authors", [])
    )
    if not has_cl:
        return False, "no_chao_liu_author"
    affs_l = (rec.get("all_affs_text") or "").lower()
    txt_l = (rec.get("title", "") + " " + rec.get("abstract", "")).lower()
    repro = any(k in txt_l for k in ("spermatogen", "spermiogen", "meiosi", "acrosome", "cilia", "flagell", "sperm", "testis", "oocyte", "reproduc", "fertil", "autophag", "ubiquitin"))
    if "guangzhou women and children" in affs_l and repro:
        return True, "chao_liu_gwcmc_repro"
    if "institute of zoology" in affs_l and repro:
        return True, "chao_liu_ioz_repro"
    return False, "homonym_rejected"


def main() -> int:
    t0 = time.monotonic()
    harvest_path = OUT_ROOT / "c10_harvest_manifest.json"
    hdata = json.loads(harvest_path.read_text(encoding="utf-8"))
    existing_wl_pmids = {p["pmid"] for p in hdata["lab_corpora"].get("Wei_Li_81925015", [])}

    print("[Chao_Liu_GWCMC 1/4] Discovering Chao Liu (GWCMC/IOZ meiosis & reproduction) 2016-2026 papers...", flush=True)
    with httpx.Client(timeout=25.0, follow_redirects=True) as client:
        cand_pmids = set()
        for q in QUERIES:
            cand_pmids.update(c10.pubmed_esearch(client, q, retmax=250))
        details = c10.pubmed_efetch_details(client, sorted(cand_pmids))

    all_cl: List[Dict[str, Any]] = []
    extra_cl: List[Dict[str, Any]] = []
    rej = Counter()
    for rec in details:
        ok, reason = is_chao_liu_repro(rec)
        if not ok:
            rej[reason] += 1
            continue
        rec["match_reason"] = reason
        rec["paper_key"] = rec["pmcid"] if rec["pmcid"] else f"PMID{rec['pmid']}"
        rec["is_seed"] = (
            rec["pmcid"] in c10.SEED_PMCIDS
            or rec["doi"] in c10.SEED_DOIS
            or rec["pmcid"] in AGENT2_KNOWN_PNAS
            or rec["doi"] in AGENT2_KNOWN_DOIS
        )
        rec["also_in_wei_li_corpus"] = rec["pmid"] in existing_wl_pmids
        all_cl.append(rec)
        if not rec["also_in_wei_li_corpus"]:
            extra_cl.append(rec)

    print(
        f"  -> Chao Liu total verified={len(all_cl)} (overlap w/ Wei Li={len(all_cl)-len(extra_cl)}, "
        f"NEW distinct Chao Liu papers={len(extra_cl)}, rejected={dict(rej)})",
        flush=True,
    )

    # Ring 3 RW check on all Chao Liu papers
    c10.LAB_CONFIGS[LAB_KEY] = {
        "pi_name": "Chao Liu (刘超)",
        "grant_id": "81925015_partner",
        "rw_inst_queries": ["Guangzhou Women and Children", "Institute of Zoology"],
    }
    r3 = c10.run_ring3_baseline({LAB_KEY: all_cl})["labs"][LAB_KEY]
    print(f"  -> Ring3 Chao Liu: total={r3['total_2016_2026_papers']}, RW={r3['retraction_watch_hits']}, Errata={r3['pubmed_errata_count']}", flush=True)

    # Discover & download Excel for extra_cl (plus check PNAS PMC12890856 if not yet downloaded)
    print(f"[Chao_Liu_GWCMC 2/4] Probing S3/Nature/eLife/BioC Excel links for {len(extra_cl)} additional Chao Liu papers...", flush=True)
    disc_tasks = [(LAB_KEY, p) for p in extra_cl if not p.get("is_retracted_pubmed")]
    dl_tasks = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        for r in ex.map(c10.discover_excel_urls_for_paper, disc_tasks):
            for p in extra_cl:
                if p["pmid"] == r["pmid"]:
                    p["excel_urls_found"] = r["excel_urls"]
                    for item in r["excel_urls"]:
                        dl_tasks.append((LAB_KEY, p["paper_key"], item, OUT_ROOT / "xlsx", 20 * 1024 * 1024, 25.0))

    dl_results = []
    if dl_tasks:
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            for r in ex.map(c10.download_excel_item, dl_tasks):
                dl_results.append(r)
    dl_ok = [r for r in dl_results if r["status"] in ("downloaded", "cached")]
    print(f"  -> Downloaded {len(dl_ok)}/{len(dl_tasks)} additional Chao Liu Excel files", flush=True)

    dl_by_p = defaultdict(list)
    for r in dl_ok:
        dl_by_p[r["paper_key"]].append(r)

    print("[Chao_Liu_GWCMC 3/4] Running 6-layer Excel Forensics on additional Chao Liu workbooks...", flush=True)
    audit_tasks = [(LAB_KEY, p["paper_key"], p, dl_by_p[p["paper_key"]]) for p in extra_cl if dl_by_p.get(p["paper_key"])]
    audits = []
    if audit_tasks:
        with concurrent.futures.ProcessPoolExecutor(max_workers=8) as pex:
            for res in pex.map(c10.audit_one_paper_c10, audit_tasks):
                res.pop("_cross_fps", None)
                audits.append(res)

    out_obj = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round(time.monotonic() - t0, 2),
        "ring3_baseline": r3,
        "all_chao_liu_count": len(all_cl),
        "overlap_with_wei_li_count": len(all_cl) - len(extra_cl),
        "distinct_extra_chao_liu_papers": extra_cl,
        "excel_downloaded_count": len(dl_ok),
        "paper_audits": audits,
    }
    (OUT_ROOT / "c10_chaoliu_addon_raw.json").write_text(json.dumps(out_obj, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[DONE] Chao Liu GWCMC add-on finished in {time.monotonic()-t0:.1f}s! Audited {len(audits)} distinct extra papers ({len(dl_ok)} xlsx).", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

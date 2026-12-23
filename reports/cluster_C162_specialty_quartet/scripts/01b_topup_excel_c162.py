#!/usr/bin/env python3
"""Cluster C162 Step 1b: Fast Targeted Source Data Excel Top-Up.

Specifically targets Nature Communications, Communications Biology, Scientific Reports,
BMC Medicine, Bone Research, Cell Discovery, Nature Aging, Nature Medicine, PLOS Biology,
PLOS Medicine — where Source Data .xlsx / .zip rates are highest!
Merges cleanly into manifest_c162.json preserving strict Ring-3 (1 paper / distinct last PI)
and zero overlap against merged_exclusion_c162.json.
"""

from __future__ import annotations

import json
import random
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Set

import importlib.util

WORK = Path.home() / "audit_C162_specialty_quartet"
spec = importlib.util.spec_from_file_location("step1", str(WORK / "01_discover_harvest_c162.py"))
s1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s1)

TARGET_EXCEL_PER_HUB = 15

# High-Excel-yield OA journals ONLY (2021-2026)
HIGH_EXCEL_JOURNALS = (
    'AND ("Nature communications"[Journal] OR "Communications biology"[Journal] OR '
    '"Nature aging"[Journal] OR "Nature medicine"[Journal] OR '
    '"Cell discovery"[Journal] OR "Communications medicine"[Journal] OR '
    '"Nature cancer"[Journal] OR "Nature metabolism"[Journal] OR '
    '"Signal transduction and targeted therapy"[Journal] OR '
    '"PLoS biology"[Journal] OR "Bone research"[Journal] OR '
    '"Experimental & molecular medicine"[Journal] OR '
    '"BMC medicine"[Journal])'
)


def try_download_excel(meta: Dict[str, Any], pdir: Path) -> List[str]:
    dl_files: List[str] = []
    if meta["doi"].startswith(("10.1038/", "10.1186/")):
        sn_links = s1.fetch_springer_nature_moesm_links(meta["doi"])
        prioritized = sorted(
            sn_links,
            key=lambda u: (0 if "source" in u.lower() else 1, 0 if u.lower().endswith(".xlsx") else 1, u),
        )[:5]
        for u in prioritized:
            fname = urllib.parse.unquote(u.split("/")[-1].split("?")[0])
            got = s1.download_and_unpack([u], pdir, fname)
            if got:
                dl_files.extend(got)
                meta["excel_source"] = "springer_nature_direct"
    if not dl_files and meta.get("supp_links"):
        prioritized_supp = sorted(
            meta["supp_links"],
            key=lambda s: (0 if "source" in (s["label"] + " " + s["caption"] + " " + s["href"]).lower() else 1,
                           0 if s["href"].lower().endswith(".xlsx") else 1),
        )[:5]
        for s in prioritized_supp:
            urls = s1.build_download_urls(meta, s["href"])
            fname = Path(s["href"]).name
            got = s1.download_and_unpack(urls, pdir, fname)
            if got:
                dl_files.extend(got)
                meta["excel_source"] = "pmc_supp"
    return sorted(set(dl_files))


def main():
    excl = json.loads((WORK / "merged_exclusion_c162.json").read_text(encoding="utf-8"))
    excl_dois = set(excl["dois"])
    excl_pmids = set(excl["pmids"])
    excl_pmcids = set(excl["pmcids"])

    manifest = json.loads((WORK / "manifest_c162.json").read_text(encoding="utf-8"))
    hub_by_id = {h["hub_id"]: h for h in manifest["hubs"]}

    for hub_cfg in s1.HUBS:
        hid = hub_cfg["hub_id"]
        h = hub_by_id[hid]
        cur_excel = sum(1 for p in h["papers"] if p.get("downloaded_files"))
        if cur_excel >= TARGET_EXCEL_PER_HUB:
            print(f"[{hid}] Already has {cur_excel} Excel papers; skip.")
            continue
        need = TARGET_EXCEL_PER_HUB - cur_excel
        print(f"\n=== Top-Up {hid}: cur_excel={cur_excel}, target={TARGET_EXCEL_PER_HUB} (need {need}) ===")

        seen_pi = {s1.norm_pi_key(p["last_author"]) for p in h["papers"] if p.get("last_author")}
        seen_doi = {p["doi"] for p in h["papers"] if p.get("doi")}
        seen_pmid = {p["pmid"] for p in h["papers"] if p.get("pmid")}
        seen_pmcid = {p["pmcid"] for p in h["papers"] if p.get("pmcid")}

        q = f"{hub_cfg['esearch_query']} {HIGH_EXCEL_JOURNALS}"
        cand_ids = [cid for cid in s1.esearch_pmc(q, retmax=160) if cid not in excl_pmcids and cid not in seen_pmcid]
        print(f"[{hid}] high-Excel query returned {len(cand_ids)} new candidates")

        # Fetch in chunks of 40 until we hit target or exhaust candidates
        xml_dir = s1.XML_DIR / hid
        dl_dir = s1.DL_DIR / hid
        added_excel = 0
        for start in range(0, min(len(cand_ids), 160), 40):
            if cur_excel + added_excel >= TARGET_EXCEL_PER_HUB:
                break
            chunk = cand_ids[start : start + 40]
            xml_map = s1.efetch_pmc_batch(chunk)
            cands_meta = []
            for pmcid in chunk:
                xml_str = xml_map.get(pmcid)
                if not xml_str:
                    continue
                meta = s1.parse_article_meta(xml_str, hub_cfg["affil_re"])
                if not meta["pmcid"]:
                    meta["pmcid"] = pmcid
                if meta["is_retracted_meta"]:
                    continue
                if meta["doi"] in excl_dois or meta["pmid"] in excl_pmids or meta["pmcid"] in excl_pmcids:
                    continue
                if meta["doi"] in seen_doi or meta["pmid"] in seen_pmid or meta["pmcid"] in seen_pmcid:
                    continue
                # Prioritize Nature family / strict hub last-author match
                if not meta["last_author_matches_hub"]:
                    continue
                pik = s1.norm_pi_key(meta["last_author"])
                if not pik or pik in seen_pi:
                    continue
                # Only bother downloading if Nature/BMC DOI OR supp_links non-empty
                if not meta["doi"].startswith(("10.1038/", "10.1186/")) and not meta["supp_links"]:
                    continue
                seen_pi.add(pik)
                if meta["doi"]:
                    seen_doi.add(meta["doi"])
                if meta["pmid"]:
                    seen_pmid.add(meta["pmid"])
                seen_pmcid.add(meta["pmcid"])
                meta["hub_id"] = hid
                meta["excel_source"] = "none"
                meta["downloaded_files"] = []
                meta["_xml_str"] = xml_str
                cands_meta.append(meta)

            # Download candidates in parallel (max 4 workers for polite Springer-Nature fetch)
            if not cands_meta:
                continue
            print(f"[{hid}] chunk {start}-{start+40}: testing {len(cands_meta)} distinct PI Nature/BMC/supp candidates...")
            with ThreadPoolExecutor(max_workers=4) as ex:
                fut_map = {ex.submit(try_download_excel, m, dl_dir / m["pmcid"]): m for m in cands_meta}
                for fut in as_completed(fut_map):
                    m = fut_map[fut]
                    try:
                        got = fut.result()
                    except Exception:
                        got = []
                    if got:
                        xp = xml_dir / f"{m['pmcid']}.xml"
                        xp.write_text(m.pop("_xml_str"), encoding="utf-8")
                        m["xml_path"] = str(xp)
                        m["downloaded_files"] = got
                        h["papers"].append(m)
                        added_excel += 1
                        print(f"  + [{hid}] {m['pmcid']} ({m['journal'][:25]}, PI={m['last_author']}) -> {len(got)} files")
                    else:
                        m.pop("_xml_str", None)

        h["selected_ring3_papers"] = len(h["papers"])
        h["excel_papers_downloaded"] = sum(1 for p in h["papers"] if p.get("downloaded_files"))
        print(f"[{hid}] After top-up: Ring-3={h['selected_ring3_papers']}, Excel={h['excel_papers_downloaded']}")

    # Re-assert zero overlap
    all_dois, all_pmids, all_pmcids = set(), set(), set()
    for h in manifest["hubs"]:
        for p in h["papers"]:
            if p.get("doi"):
                all_dois.add(p["doi"])
            if p.get("pmid"):
                all_pmids.add(p["pmid"])
            if p.get("pmcid"):
                all_pmcids.add(p["pmcid"])
    assert len(all_dois & excl_dois) == 0
    assert len(all_pmids & excl_pmids) == 0
    assert len(all_pmcids & excl_pmcids) == 0

    manifest["totals"] = {
        "ring3_papers_total": sum(h["selected_ring3_papers"] for h in manifest["hubs"]),
        "excel_papers_downloaded": sum(h["excel_papers_downloaded"] for h in manifest["hubs"]),
        "workbooks_downloaded": sum(
            len([f for f in p["downloaded_files"] if f.lower().endswith((".xlsx", ".xls"))])
            for h in manifest["hubs"]
            for p in h["papers"]
        ),
    }
    (WORK / "manifest_c162.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n[TOPUP DONE]", json.dumps(manifest["totals"], indent=2))


if __name__ == "__main__":
    main()

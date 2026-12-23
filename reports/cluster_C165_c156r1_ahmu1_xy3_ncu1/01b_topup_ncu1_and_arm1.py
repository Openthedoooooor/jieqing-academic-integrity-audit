#!/usr/bin/env python3
"""
Cluster C165 Top-up Harvester:
1. arm2_ncu1: Broaden query to reach 15-20 distinct primary-last PIs with genuine open Excel Source Data (2022-2026).
2. arm1_fudan_xyang & arm1_xzhmu_cxiao: Check PubMed -> PMC link so NO 2020-2026 OA Source Data paper is missed.
"""

import json
import os
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

# Reuse helpers from 01_harvest_c165
import importlib.util
spec = importlib.util.spec_from_file_location("h1", Path.home() / "audit_C165" / "01_harvest_c165.py")
h1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h1)

BASE_DIR = Path.home() / "audit_C165"
XML_DIR = BASE_DIR / "xmls"


def esearch_pubmed(term, retmax=200):
    h1.rate_wait()
    params = urllib.parse.urlencode({
        "db": "pubmed",
        "term": term,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    })
    r = h1.http_get(f"{h1.EUTILS_BASE}/esearch.fcgi?{params}", timeout=30)
    if not r or r.status_code != 200:
        return [], 0
    data = r.json().get("esearchresult", {})
    return data.get("idlist", []), int(data.get("count", 0))


def elink_pubmed_to_pmc(pmids):
    out = set()
    for i in range(0, len(pmids), 50):
        batch = pmids[i : i + 50]
        h1.rate_wait()
        params = urllib.parse.urlencode({
            "dbfrom": "pubmed",
            "db": "pmc",
            "id": ",".join(batch),
            "retmode": "json",
        })
        r = h1.http_get(f"{h1.EUTILS_BASE}/elink.fcgi?{params}", timeout=30)
        if not r or r.status_code != 200:
            continue
        for ls in r.json().get("linksets", []):
            for ldb in ls.get("linksetdbs", []):
                if ldb.get("linkname") == "pubmed_pmc":
                    for x in ldb.get("links", []):
                        out.add(f"PMC{x}")
    return sorted(out)


def main():
    excl = json.loads((BASE_DIR / "global_exclusion_c165.json").read_text(encoding="utf-8"))
    excl_dois = set(excl["dois"])
    excl_pmids = set(excl["pmids"])
    excl_pmcids = set(excl["pmcids"])

    manifest = json.loads((BASE_DIR / "manifest_c165.json").read_text(encoding="utf-8"))
    existing_pmcids = {p["pmcid"] for p in manifest["papers"]}
    existing_pis_ncu1 = {
        re.sub(r"[^a-z]", "", p["last_author"].lower())
        for p in manifest["papers"]
        if p["hub_id"] == "arm2_ncu1" and p.get("in_ring3_excel")
    }
    print(f"[TOPUP] Existing manifest: {len(manifest['papers'])} papers; ncu1 excel PIs={len(existing_pis_ncu1)}", flush=True)

    # 1. Arm 1 PubMed -> PMC sweep (ensure exhaustive Ring-1)
    arm1_specs = [
        (
            "arm1_fudan_xyang",
            "xyang",
            "Arm 1: C156 Ring-1",
            "Fudan / Shanghai Inst Cardio — Xiangdong Yang* (杨向东)",
            '("Yang, Xiangdong"[Full Author Name] OR "Xiangdong Yang"[Author]) AND ("Fudan"[AD] OR "Zhongshan"[AD] OR "Cardiovascular"[AD]) AND 2020:2026[DP]',
        ),
        (
            "arm1_xzhmu_cxiao",
            "cxiao",
            "Arm 1: C156 Ring-1",
            "Xuzhou Medical Univ — Cheng Xiao* (肖诚)",
            '("Xiao, Cheng"[Full Author Name] OR "Cheng Xiao"[Author]) AND "Xuzhou"[AD] AND 2020:2026[DP]',
        ),
    ]
    for hid, pi_key, arm, label, q in arm1_specs:
        pmids, cnt = esearch_pubmed(q, retmax=150)
        pmcids = elink_pubmed_to_pmc(pmids)
        new_pmcids = [x for x in pmcids if x not in excl_pmcids and x not in existing_pmcids]
        print(f"\n[{hid}] PubMed cnt={cnt}, pmids={len(pmids)}, pmc_linked={len(pmcids)}, new_to_fetch={len(new_pmcids)}", flush=True)
        added_xml = 0
        added_excel = 0
        new_metas = []
        for i in range(0, len(new_pmcids), 15):
            xml_map = h1.efetch_pmc_xml_batch(new_pmcids[i : i + 15])
            for pmcid, xbytes in xml_map.items():
                meta = h1.parse_article_meta(xbytes, pmcid)
                if not meta or meta["is_retracted"]:
                    continue
                if meta["doi"] in excl_dois or (meta["pmid"] and meta["pmid"] in excl_pmids):
                    continue
                ok, role = h1.match_arm1_pi(meta, pi_key)
                if not ok:
                    continue
                meta["pi_role"] = role
                meta["hub_id"] = hid
                meta["arm"] = arm
                meta["hub_label"] = label
                (XML_DIR / f"{pmcid}.xml").write_bytes(xbytes)
                new_metas.append(meta)
                existing_pmcids.add(pmcid)
        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = {ex.submit(h1.download_paper_supps, hid, m): m for m in new_metas if m["supp_links"]}
            for fut in as_completed(futs):
                m = futs[fut]
                files = fut.result()
                m["downloaded_files"] = files
                m["in_ring3_excel"] = bool(files)
                if files:
                    added_excel += 1
        for m in new_metas:
            m.setdefault("downloaded_files", [])
            m.setdefault("in_ring3_excel", False)
            manifest["papers"].append(m)
            added_xml += 1
        manifest["hubs"][hid]["xml_audited"] += added_xml
        manifest["hubs"][hid]["open_excel_papers"] += added_excel
        manifest["hubs"][hid]["total_files_downloaded"] += sum(len(m["downloaded_files"]) for m in new_metas)
        print(f"  [DONE {hid} topup] +xml={added_xml}, +excel={added_excel}", flush=True)

    # 2. arm2_ncu1 top-up: broad PMC search for open-access Source Data Excel
    hid = "arm2_ncu1"
    label = "First Affiliated Hospital of Nanchang University (南昌大学一附院)"
    arm = "Arm 2: Regional Hospital Ring-3"
    q_ncu = '"First Affiliated Hospital of Nanchang University"[Affiliation] AND ("Source Data"[Text Word] OR "xlsx"[Text Word] OR "MOESM"[Text Word] OR "Additional file"[Text Word]) AND 2022:2026[DP] AND open access[filter]'
    raw_ids, total_cnt = h1.esearch_pmc(q_ncu, retmax=300)
    cand_ids = [x for x in raw_ids if x not in excl_pmcids and x not in existing_pmcids]
    print(f"\n[arm2_ncu1 topup] PMC total={total_cnt}, returned={len(raw_ids)}, new_cand={len(cand_ids)}", flush=True)

    metas = []
    for i in range(0, len(cand_ids), 15):
        if len(metas) >= 120:
            break
        xml_map = h1.efetch_pmc_xml_batch(cand_ids[i : i + 15])
        for pmcid, xbytes in xml_map.items():
            meta = h1.parse_article_meta(xbytes, pmcid)
            if not meta or meta["is_retracted"]:
                continue
            if meta["doi"] in excl_dois or (meta["pmid"] and meta["pmid"] in excl_pmids):
                continue
            if not h1.match_arm2_hosp(meta, hid):
                continue
            if not meta["supp_links"]:
                continue
            meta["pi_role"] = "corresponding/last"
            meta["hub_id"] = hid
            meta["arm"] = arm
            meta["hub_label"] = label
            (XML_DIR / f"{pmcid}.xml").write_bytes(xbytes)
            metas.append(meta)
            existing_pmcids.add(pmcid)

    # Deduplicate by last author against existing_pis_ncu1
    to_dl = []
    seen = set(existing_pis_ncu1)
    metas.sort(key=lambda m: sum(1 for u in m["supp_links"] if ".xlsx" in u.lower() or ".zip" in u.lower()), reverse=True)
    for m in metas:
        pi_norm = re.sub(r"[^a-z]", "", m["last_author"].lower())
        if not pi_norm or pi_norm in seen:
            continue
        seen.add(pi_norm)
        to_dl.append(m)
        if len(to_dl) >= 35:
            break

    print(f"  Trying {len(to_dl)} distinct-PI NCU1 papers with supp links...", flush=True)
    need = max(0, 18 - len(existing_pis_ncu1))
    added_excel = 0
    added_xml = 0
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(h1.download_paper_supps, hid, m): m for m in to_dl}
        for fut in as_completed(futs):
            m = futs[fut]
            files = fut.result()
            m["downloaded_files"] = files
            if files and added_excel < need:
                m["in_ring3_excel"] = True
                added_excel += 1
            else:
                m["in_ring3_excel"] = False
            manifest["papers"].append(m)
            added_xml += 1

    manifest["hubs"][hid]["xml_audited"] += added_xml
    manifest["hubs"][hid]["open_excel_papers"] += added_excel
    manifest["hubs"][hid]["total_files_downloaded"] += sum(len(m["downloaded_files"]) for m in to_dl if m.get("in_ring3_excel"))
    print(f"  [DONE arm2_ncu1 topup] +xml={added_xml}, +excel={added_excel} (total ncu1 excel={manifest['hubs'][hid]['open_excel_papers']})", flush=True)

    (BASE_DIR / "manifest_c165.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== UPDATED HUB COUNTS ===", flush=True)
    for k, v in manifest["hubs"].items():
        print(f"  {k}: xml={v['xml_audited']}, excel_papers={v['open_excel_papers']}, files={v['total_files_downloaded']}", flush=True)


if __name__ == "__main__":
    main()

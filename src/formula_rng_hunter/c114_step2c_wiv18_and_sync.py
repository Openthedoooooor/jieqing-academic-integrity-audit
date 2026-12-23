#!/usr/bin/env python3
"""
Cluster C114 Step 2c: Grab the 18th distinct pure-internal WIV CAS senior PI (exact 18/18!)
via PubMed "pmc"[sb] query + merge all newly fetched PMC XMLs into S2["pmc_xmls"] cleanly.
"""
import json
import re
import shutil
import subprocess
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1_PATH = OUT_DIR / "step1_c114_enumerated.json"
S2_PATH = OUT_DIR / "step2_c114_harvest_manifest.json"
EXCL_PATH = OUT_DIR / "prior_excluded_c1_c113.json"
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_ROOT = OUT_DIR / "pmc_xml_cache"

S1 = json.loads(S1_PATH.read_text(encoding="utf-8"))
S2 = json.loads(S2_PATH.read_text(encoding="utf-8"))
EXCL = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
PRIOR_PMIDS = set(EXCL["pmids"])
PRIOR_DOIS = set(d.lower().strip() for d in EXCL["dois"] if d)

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
EUTILS_UA = "AntigravityForensicAudit/C114c (mailto:audit@example.org)"

# Import helpers from c114_step2b_topup
import sys
sys.path.insert(0, str(OUT_DIR))
import c114_step2b_topup as s2b

def main():
    final_disk = S2["final_disk_by_pmid"]
    used_pmids = set(PRIOR_PMIDS) | set(final_disk.keys())
    used_dois = set(PRIOR_DOIS) | {v["doi"].lower().strip() for v in final_disk.values() if v.get("doi")}
    existing_wiv_pis = {v["senior_pi_key"] for v in final_disk.values() if v["hub"] == "C114_Arm1_WIV_CAS"}

    print(f"WIV CAS currently has {len(existing_wiv_pis)}/18 distinct pure-internal senior PIs.")
    if len(existing_wiv_pis) < 18:
        q = '"Wuhan Institute of Virology"[ad] AND 2018:2026[dp] AND "pmc"[sb] NOT "Review"[pt]'
        pmids_q, tot_q = s2b.esearch(q, retmax=500)
        unseen = [x for x in pmids_q if x not in used_pmids][:350]
        print(f"  PubMed pmc[sb] WIV CAS query: {len(pmids_q)}/{tot_q} total, fetching {len(unseen)} unseen...")
        fetched = s2b.efetch_batch(unseen)
        cand_by_pi = defaultdict(list)
        for p in fetched:
            if p["is_review"] or p["is_notice"] or p["retraction_in"] or not p["authors"]:
                continue
            dlow = (p.get("doi") or "").lower().strip()
            if p["pmid"] in used_pmids or (dlow and dlow in used_dois):
                continue
            la = p["authors"][-1]
            aff = " ".join(la.get("affiliations", [])).lower()
            if "wuhan institute of virology" not in aff:
                continue
            pk = s2b.norm_pi(la["full_name"])
            if pk in existing_wiv_pis or "luomin" in pk or "minhualuo" in pk:
                continue
            p["hub"] = "C114_Arm1_WIV_CAS"
            p["senior_pi_key"] = pk
            cand_by_pi[pk].append(p)

        pi_order = sorted(cand_by_pi.keys(), key=lambda pk: (-len(cand_by_pi[pk]), -int(max(x.get("year") or "0" for x in cand_by_pi[pk]))))
        print(f"  Found {len(pi_order)} unseen WIV CAS pure-internal PIs for final slot!")
        got = None
        for i in range(0, len(pi_order), 8):
            if got:
                break
            batch = [cand_by_pi[pk][0] for pk in pi_order[i:i+8]]
            with ThreadPoolExecutor(max_workers=8) as ex:
                futs = {ex.submit(s2b.harvest_enhanced, p): p for p in batch}
                for fut in as_completed(futs):
                    p = futs[fut]
                    res = fut.result()
                    if res["files"]:
                        if got is None:
                            got = (p, res)
                            print(f"  +WIV PI [18/18] {p['authors'][-1]['full_name']} | PMID={p['pmid']} ({p['year']} {p['journal_iso']}) files={len(res['files'])}")
                        else:
                            shutil.rmtree(XLSX_ROOT / f"C114_Arm1_WIV_CAS_{p['pmid']}", ignore_errors=True)
        if got:
            p, res = got
            pk = p["senior_pi_key"]
            final_disk[p["pmid"]] = {
                "hub": "C114_Arm1_WIV_CAS", "senior_pi": p["authors"][-1]["full_name"], "senior_pi_key": pk,
                "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
                "pmcid": p.get("pmcid", ""), "title": p["title"],
            }
            if p["pmid"] not in {x["pmid"] for x in S1["hub_papers"]["C114_Arm1_WIV_CAS"]}:
                S1["hub_papers"]["C114_Arm1_WIV_CAS"].append(p)

    # Restore & merge ALL PMC XMLs into S2["pmc_xmls"] cleanly!
    pmc_xmls = S2.get("pmc_xmls", {})
    omics_map = S2.get("omics_discovered_by_pmid", {})
    acc_re = re.compile(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{6})\b")

    # Ensure every selected Excel paper with PMCID has its XML in pmc_xmls
    all_s1_by_pm = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
    for pm, info in final_disk.items():
        pmcid = info.get("pmcid") or all_s1_by_pm.get(pm, {}).get("pmcid", "")
        if pmcid and pm not in pmc_xmls:
            xf = XML_ROOT / f"{pmcid}.xml"
            if not xf.exists():
                txt = s2b.curl_text(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=18)
                if txt and len(txt) > 3000 and "<article" in txt:
                    xf.write_text(txt, encoding="utf-8")
            if xf.exists() and xf.stat().st_size > 2000:
                pmc_xmls[pm] = {"hub": info["hub"], "pmcid": pmcid, "path": str(xf)}
                txt = xf.read_text(encoding="utf-8", errors="ignore")
                accs = sorted(set(acc_re.findall(txt)))
                if accs:
                    omics_map[pm] = {"hub": info["hub"], "year": info["year"], "journal": info["journal"], "pmcid": pmcid, "accessions": accs[:10]}

    # Also merge any entries from pmc_xml_by_pmid (from step2b)
    for pm, d in S2.get("pmc_xml_by_pmid", {}).items():
        if pm not in pmc_xmls and Path(d.get("xml_path", "")).exists():
            pmc_xmls[pm] = {"hub": d["hub"], "pmcid": d["pmcid"], "path": d["xml_path"]}

    # Refresh Arm 1 audits & counts
    for hub, target in (("C114_Arm1_ShanghaiTech", 22), ("C114_Arm1_WIV_CAS", 18)):
        sel_pms = [pm for pm, v in final_disk.items() if v["hub"] == hub]
        S2["arm1_selected_pmids"][hub] = sorted(sel_pms)
        pis = sorted({final_disk[pm]["senior_pi"] for pm in sel_pms})
        pi_keys = {final_disk[pm]["senior_pi_key"] for pm in sel_pms}
        S2["arm1_pi_audit"][hub] = {
            "target_n": target,
            "achieved_distinct_pis": len(pi_keys),
            "papers_count": len(sel_pms),
            "pis": pis,
        }
        assert len(pi_keys) == len(sel_pms), f"Duplicate PI in {hub}!"

    by_hub = defaultdict(lambda: {"papers": 0, "workbooks": 0, "xls_legacy": 0})
    for pm, v in final_disk.items():
        h = v["hub"]
        by_hub[h]["papers"] += 1
        by_hub[h]["workbooks"] += len(v["files"])
        by_hub[h]["xls_legacy"] += sum(1 for f in v["files"] if f.lower().endswith(".xls"))

    S2["pmc_xmls"] = pmc_xmls
    S2["omics_discovered_by_pmid"] = omics_map
    S2["by_hub_excel"] = dict(by_hub)
    S2["total_open_excel_papers"] = len(final_disk)
    S2["total_workbooks"] = sum(v["workbooks"] for v in by_hub.values())
    S2["legacy_xls_count"] = sum(v["xls_legacy"] for v in by_hub.values())
    S2.pop("pmc_xml_by_pmid", None)

    S1_PATH.write_text(json.dumps(S1, indent=2, ensure_ascii=False), encoding="utf-8")
    S2_PATH.write_text(json.dumps(S2, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\n=== STEP 2c FINALIZED ===")
    print(f"  ShanghaiTech Arm 1: {S2['arm1_pi_audit']['C114_Arm1_ShanghaiTech']['achieved_distinct_pis']}/22 distinct senior PIs")
    print(f"  WIV CAS Arm 1     : {S2['arm1_pi_audit']['C114_Arm1_WIV_CAS']['achieved_distinct_pis']}/18 distinct senior PIs")
    print(f"  Total Open-Excel Papers: {S2['total_open_excel_papers']} | Workbooks: {S2['total_workbooks']} (incl. {S2['legacy_xls_count']} .xls) | PMC XMLs: {len(pmc_xmls)} | Omics papers: {len(omics_map)}")

if __name__ == "__main__":
    main()

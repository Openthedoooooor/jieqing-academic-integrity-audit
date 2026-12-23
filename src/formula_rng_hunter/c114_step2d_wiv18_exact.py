#!/usr/bin/env python3
"""
Grab the 18th distinct pure-internal WIV CAS senior PI (exact 18/18!) using PubMed "pubmed pmc"[sb]
and scan ONLY that 1 new paper's workbooks into step3_c114_sweep_results.json cleanly!
"""
import json
import shutil
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
sys.path.insert(0, str(OUT_DIR))
import c114_step2b_topup as s2b
import c114_step3_forensic_sweep as s3

S1_PATH = OUT_DIR / "step1_c114_enumerated.json"
S2_PATH = OUT_DIR / "step2_c114_harvest_manifest.json"
S3_PATH = OUT_DIR / "step3_c114_sweep_results.json"
EXCL_PATH = OUT_DIR / "prior_excluded_c1_c113.json"
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_ROOT = OUT_DIR / "pmc_xml_cache"

S1 = json.loads(S1_PATH.read_text(encoding="utf-8"))
S2 = json.loads(S2_PATH.read_text(encoding="utf-8"))
S3 = json.loads(S3_PATH.read_text(encoding="utf-8"))
EXCL = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
PRIOR_PMIDS = set(EXCL["pmids"])
PRIOR_DOIS = set(d.lower().strip() for d in EXCL["dois"] if d)

def main():
    final_disk = S2["final_disk_by_pmid"]
    existing_wiv_pis = {v["senior_pi_key"] for v in final_disk.values() if v["hub"] == "C114_Arm1_WIV_CAS"}
    if len(existing_wiv_pis) >= 18:
        print(f"Already at {len(existing_wiv_pis)}/18 WIV CAS PIs!")
        return

    used_pmids = set(PRIOR_PMIDS) | set(final_disk.keys())
    used_dois = set(PRIOR_DOIS) | {v["doi"].lower().strip() for v in final_disk.values() if v.get("doi")}

    # Correct PubMed PMC query!
    q = '"Wuhan Institute of Virology"[ad] AND 2018:2026[dp] AND "pubmed pmc"[sb] NOT "Review"[pt]'
    pmids_q, tot_q = s2b.esearch(q, retmax=500)
    unseen = [x for x in pmids_q if x not in used_pmids][:350]
    print(f"PubMed pubmed pmc[sb] WIV CAS: {len(pmids_q)}/{tot_q} total, fetching {len(unseen)} unseen...")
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

    # Prefer Springer/Nature/BMC/PLOS/eLife/PMC-rich journals first!
    def prio(p):
        d = (p.get("doi") or "").lower()
        if d.startswith(("10.1038/", "10.1186/", "10.1007/", "10.1371/", "10.7554/")):
            return (0, -int(p.get("year") or 0))
        return (1, -int(p.get("year") or 0))

    pi_order = sorted(cand_by_pi.keys(), key=lambda pk: min(prio(x) for x in cand_by_pi[pk]))
    print(f"Found {len(pi_order)} unseen pure-internal WIV CAS senior PIs!")

    got = None
    for i in range(0, len(pi_order), 8):
        if got:
            break
        batch = [sorted(cand_by_pi[pk], key=prio)[0] for pk in pi_order[i:i+8]]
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

    if not got:
        print("ERROR: Could not find 18th WIV PI!")
        return

    p, res = got
    pk = p["senior_pi_key"]
    pm = p["pmid"]
    final_disk[pm] = {
        "hub": "C114_Arm1_WIV_CAS", "senior_pi": p["authors"][-1]["full_name"], "senior_pi_key": pk,
        "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
        "pmcid": p.get("pmcid", ""), "title": p["title"],
    }
    if pm not in {x["pmid"] for x in S1["hub_papers"]["C114_Arm1_WIV_CAS"]}:
        S1["hub_papers"]["C114_Arm1_WIV_CAS"].append(p)

    # Fetch XML if PMCID exists
    pmcid = p.get("pmcid", "")
    if pmcid and pm not in S2["pmc_xmls"]:
        xf = XML_ROOT / f"{pmcid}.xml"
        if not xf.exists():
            txt = s2b.curl_text(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=18)
            if txt and len(txt) > 3000 and "<article" in txt:
                xf.write_text(txt, encoding="utf-8")
        if xf.exists() and xf.stat().st_size > 2000:
            S2["pmc_xmls"][pm] = {"hub": "C114_Arm1_WIV_CAS", "pmcid": pmcid, "path": str(xf)}

    # Scan ONLY this new paper's workbooks and append to S3!
    new_recs = []
    for fp in res["files"]:
        rec = s3.scan_one_workbook(("C114_Arm1_WIV_CAS", pm, fp))
        new_recs.append(rec)
        S3["workbooks"].append(rec)
        print(f"  SCANNED NEW WIV18 WB: {rec['file']} | F={rec['formula_count']} CMT={len(rec['raw_xml'].get('comments',[]))} L1={len(rec['frh_l1'])} VE={len(rec['ve_hits'])} D2={len(rec['c114']['d2_rounded_affine'])} D5={len(rec['c114']['d5_exact_dup_rescue'])}")

    S3["total_workbooks"] = len(S3["workbooks"])
    S3["total_comments_extracted"] = sum(len(r["raw_xml"].get("comments", [])) for r in S3["workbooks"])
    S3["total_suspicious_comments"] = sum(len(r["raw_xml"].get("suspicious_comments", [])) for r in S3["workbooks"])

    # Update WIV Arm 1 audit
    sel_pms = sorted(k for k, v in final_disk.items() if v["hub"] == "C114_Arm1_WIV_CAS")
    S2["arm1_selected_pmids"]["C114_Arm1_WIV_CAS"] = sel_pms
    S2["arm1_pi_audit"]["C114_Arm1_WIV_CAS"] = {
        "target_n": 18,
        "achieved_distinct_pis": len({final_disk[k]["senior_pi_key"] for k in sel_pms}),
        "papers_count": len(sel_pms),
        "pis": sorted({final_disk[k]["senior_pi"] for k in sel_pms}),
    }
    S2["total_open_excel_papers"] = len(final_disk)
    S2["total_workbooks"] = sum(len(v["files"]) for v in final_disk.values())
    S2["by_hub_excel"]["C114_Arm1_WIV_CAS"]["papers"] = len(sel_pms)
    S2["by_hub_excel"]["C114_Arm1_WIV_CAS"]["workbooks"] += len(res["files"])

    S1_PATH.write_text(json.dumps(S1, indent=2, ensure_ascii=False), encoding="utf-8")
    S2_PATH.write_text(json.dumps(S2, indent=2, ensure_ascii=False), encoding="utf-8")
    S3_PATH.write_text(json.dumps(S3, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"DONE! WIV CAS = {len(sel_pms)}/18 distinct pure-internal senior PIs | Total Excel papers = {len(final_disk)} | Total WBs = {S3['total_workbooks']}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Cluster C148 Phase-1b Top-Up Harvester (uses exact PubMed [FAU] Full Author indexing).
Merges cleanly into ~/audit_C148/harvest_manifest.json with zero duplicate PMIDs/DOIs.
"""

import importlib.util
import json
import os
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

BASE = os.path.expanduser("~/audit_C148")
MAN_PATH = os.path.join(BASE, "harvest_manifest.json")

# Import helpers from 01_harvest_c148.py
spec = importlib.util.spec_from_file_location("h1", os.path.join(BASE, "01_harvest_c148.py"))
h1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h1)

def main():
    t0 = time.time()
    man = json.load(open(MAN_PATH, encoding="utf-8"))
    hub_map = {h["hub_id"]: h for h in man["hubs"]}

    # Track already-harvested PMIDs inside C148
    c148_pmids = set()
    c148_dois = set()
    for h in man["hubs"]:
        for p in h["papers"]:
            c148_pmids.add(str(p["pmid"]))
            if p.get("doi"):
                c148_dois.add(p["doi"].lower())

    def add_new(hub_id, recs, role_fn, pi_name, inst, max_add=40, check_no_bo=False, distinct_last_set=None):
        h = hub_map[hub_id]
        cands = []
        for r in sorted(recs, key=lambda x: (h1.is_excel_journal_priority(x), -x["year"])):
            if h1.is_excluded(r) or r["pmid"] in c148_pmids or (r["doi"] and r["doi"] in c148_dois):
                continue
            if check_no_bo and h1.has_bo_huang(r):
                continue
            ok, role, matched_name = role_fn(r)
            if not ok:
                continue
            if distinct_last_set is not None:
                pk = h1.norm_name(r["authors"][-1]["fore"], r["authors"][-1]["last"])
                if len(pk) < 4 or pk in distinct_last_set:
                    continue
                distinct_last_set.add(pk)
                r["target_pi"] = r["authors"][-1]["full"]
            else:
                r["target_pi"] = pi_name
            r["author_role"] = role
            r["institution"] = inst
            cands.append(r)
            if len(cands) >= max_add:
                break
        if not cands:
            print(f"[topup:{hub_id}] 0 new candidates")
            return
        print(f"[topup:{hub_id}] downloading {len(cands)} new candidates...")
        added = []
        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = [ex.submit(h1.download_paper_artifacts, hub_id, rec) for rec in cands]
            for fut in as_completed(futs):
                try:
                    rr = fut.result()
                    added.append(rr)
                    c148_pmids.add(rr["pmid"])
                    if rr.get("doi"):
                        c148_dois.add(rr["doi"].lower())
                except Exception as e:
                    print(f"  err: {e}")
        h["papers"].extend(added)
        ex_new = sum(1 for x in added if x["n_workbooks"] > 0)
        wb_new = sum(x["n_workbooks"] for x in added)
        xml_new = sum(1 for x in added if x["has_xml"])
        print(f"[topup:{hub_id}] ADDED papers={len(added)}, excel={ex_new}, wbs={wb_new}, xmls={xml_new}")

    # 1. Zhuo-Wei Hu (CAMS IMM) — full FAU search 2010-2026
    q_zh = '("Hu, Zhuo-Wei"[FAU] OR "Hu, Zhuowei"[FAU] OR "Hu, Z W"[FAU]) AND ("Materia Medica"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation])'
    pm_zh = h1.esearch_pmids(q_zh, retmax=250)
    recs_zh = h1.efetch_pubmed_batch(pm_zh)
    print(f"[zh] esearch={len(pm_zh)} fetched={len(recs_zh)}")
    add_new(
        "arm1_cams_imm_zhuowei_hu", recs_zh,
        lambda r: h1.author_match(r, ["Hu"], ["zhuowei", "zhuo-wei", "zw"], ["materia medica", "chinese academy of medical sciences", "peking union"]),
        "Zhuo-Wei Hu", "CAMS Institute of Materia Medica", max_add=60
    )

    # 2. Bo Huang Ring-2 Core Collaborators via exact [FAU] (NO Bo Huang!)
    r2_fau = [
        ("arm2_r2_ke_tang", '("Tang, Ke"[FAU]) AND ("Huazhong"[Affiliation] OR "Tongji"[Affiliation]) NOT "Huang, Bo"[FAU]',
         ["Tang"], ["ke"], ["huazhong", "tongji"], "Ke Tang", "HUST Tongji Medical College"),
        ("arm2_r2_huafeng_zhang", '("Zhang, Huafeng"[FAU]) AND ("Huazhong"[Affiliation] OR "Tongji"[Affiliation]) NOT "Huang, Bo"[FAU]',
         ["Zhang"], ["huafeng"], ["huazhong", "tongji"], "Huafeng Zhang", "HUST Tongji Medical College"),
        ("arm2_r2_jingwei_ma", '("Ma, Jingwei"[FAU]) AND ("Huazhong"[Affiliation] OR "Tongji"[Affiliation]) NOT "Huang, Bo"[FAU]',
         ["Ma"], ["jingwei"], ["huazhong", "tongji"], "Jingwei Ma", "HUST Tongji Medical College"),
        ("arm2_r2_jiadi_lv", '("Lv, Jiadi"[FAU] OR "Lu, Jiadi"[FAU]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation] OR "Basic Medical Sciences"[Affiliation]) NOT "Huang, Bo"[FAU]',
         ["Lv", "Lu"], ["jiadi"], ["chinese academy of medical sciences", "peking union", "basic medical sciences", "immunology"], "Jiadi Lv", "CAMS IBMS / PUMC"),
        ("arm2_r2_yuying_liu", '("Liu, Yuying"[FAU]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation] OR "Basic Medical Sciences"[Affiliation]) NOT "Huang, Bo"[FAU]',
         ["Liu"], ["yuying"], ["chinese academy of medical sciences", "peking union", "basic medical sciences", "immunology"], "Yuying Liu", "CAMS IBMS / PUMC"),
    ]
    for hid, qry, lns, fns, affs, pn, inst in r2_fau:
        pm = h1.esearch_pmids(qry, retmax=200)
        recs = h1.efetch_pubmed_batch(pm)
        print(f"[{hid}] FAU esearch={len(pm)} fetched={len(recs)}")
        add_new(hid, recs, lambda r, l=lns, f=fns, a=affs: h1.author_match(r, l, f, a), pn, inst, max_add=35, check_no_bo=True)

    # 3. Ring-1 Escalation of Jianxiang Zhang (AMU), Yanhua Gong (TJU), Yang Chen (DMU) via exact [FAU]
    r3_fau = [
        ("arm3_amu_jianxiang_zhang", '("Zhang, Jianxiang"[FAU]) AND ("Army Medical University"[Affiliation] OR "Third Military Medical University"[Affiliation])',
         ["Zhang"], ["jianxiang"], ["army medical", "third military medical", "pharmacy", "pharmaceutics"], "Jianxiang Zhang", "Army Medical University (AMU)"),
        ("arm3_tju_yanhua_gong", '("Gong, Yanhua"[FAU]) AND ("Tianjin University"[Affiliation])',
         ["Gong"], ["yanhua"], ["tianjin university"], "Yanhua Gong", "Tianjin University (TJU)"),
        ("arm3_dmu_yang_chen", '("Chen, Yang"[FAU]) AND ("Dalian Medical University"[Affiliation])',
         ["Chen"], ["yang"], ["dalian medical university"], "Yang Chen", "Dalian Medical University (DMU)"),
    ]
    for hid, qry, lns, fns, affs, pn, inst in r3_fau:
        pm = h1.esearch_pmids(qry, retmax=250)
        recs = h1.efetch_pubmed_batch(pm)
        print(f"[{hid}] FAU esearch={len(pm)} fetched={len(recs)}")
        add_new(hid, recs, lambda r, l=lns, f=fns, a=affs: h1.author_match(r, l, f, a), pn, inst, max_add=45)

    # 4. SYPU Ring-3 Top-Up: specifically target Nature/Springer/BMC/Nature-portfolio OA papers (10.1038/, 10.1186/, 10.1007/)
    # to reach >= 20 distinct last-author PIs with Excel Source Data!
    existing_sypu_pis = set()
    for p in hub_map["arm4_sypu_ring3"]["papers"]:
        if p.get("authors"):
            existing_sypu_pis.add(h1.norm_name(p["authors"][-1]["fore"], p["authors"][-1]["last"]))
    q_sypu2 = (
        '"Shenyang Pharmaceutical University"[Affiliation] AND 2021:2026[dp] AND '
        '("Nat Commun"[Journal] OR "Commun Biol"[Journal] OR "Sci Rep"[Journal] OR "Cell Death Dis"[Journal] '
        'OR "J Nanobiotechnology"[Journal] OR "J Transl Med"[Journal] OR "Cell Commun Signal"[Journal] '
        'OR "Mol Cancer"[Journal] OR "Signal Transduct Target Ther"[Journal] OR "Acta Pharmacol Sin"[Journal] '
        'OR "BMC Cancer"[Journal] OR "BMC Pharmacol Toxicol"[Journal] OR "BMC Med"[Journal] OR "BMC Complement Med Ther"[Journal] '
        'OR "Cell Death Discov"[Journal] OR "Nat Metab"[Journal] OR "Nat Aging"[Journal] OR "Nat Chem Biol"[Journal] '
        'OR "Nat Med"[Journal] OR "Nat Cancer"[Journal] OR "Oncogene"[Journal] OR "npj Precis Oncol"[Journal] '
        'OR "Front Pharmacol"[Journal] OR "Front Immunol"[Journal] OR "Pharmaceutics"[Journal])'
    )
    pm_sypu = h1.esearch_pmids(q_sypu2, retmax=400)
    recs_sypu = h1.efetch_pubmed_batch(pm_sypu)
    print(f"[sypu2] esearch={len(pm_sypu)} fetched={len(recs_sypu)}")
    def sypu_ok(r):
        if not r["authors"]: return False, "", ""
        la = r["authors"][-1]
        if "shenyang pharmaceutical university" not in " ".join(la["affs"]).lower():
            return False, "", ""
        # Require Springer/Nature/BMC DOI or PMC for real Excel Source Data potential
        if not (r["doi"].startswith(("10.1038/", "10.1186/", "10.1007/")) or r["pmcid"]):
            return False, "", ""
        return True, f"corresponding_last ({la['idx']}/{len(r['authors'])})", la["full"]

    add_new("arm4_sypu_ring3", recs_sypu, sypu_ok, "", "Shenyang Pharmaceutical University (SYPU)", max_add=55, distinct_last_set=existing_sypu_pis)

    man["topup_elapsed_sec"] = round(time.time() - t0, 1)
    man["updated_at"] = datetime.now(timezone.utc).isoformat()
    with open(MAN_PATH, "w", encoding="utf-8") as f:
        json.dump(man, f, indent=2, ensure_ascii=False)

    print(f"\n[TOPUP DONE in {man['topup_elapsed_sec']}s] Final C148 Denominators:")
    for h in man["hubs"]:
        ps = h["papers"]
        ex_p = sum(1 for p in ps if p["n_workbooks"] > 0)
        wbs = sum(p["n_workbooks"] for p in ps)
        xmls = sum(1 for p in ps if p["has_xml"])
        print(f"  {h['hub_id']:28s} | papers={len(ps):3d} | excel_papers={ex_p:2d} | wbs={wbs:3d} | xmls={xmls:2d}")


if __name__ == "__main__":
    main()

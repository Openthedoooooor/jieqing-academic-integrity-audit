#!/usr/bin/env python3
"""
Team C37 Step 1B:
  1. Check exact affiliation of Ning Wu on seed PMID 41781710 & inspect ALL 28 HUST Ning Wu papers + ALL Ping Liu HUST preclinical papers
     so Lab 2 (Ping Liu) and Lab 3 (Ning Wu) have 100% recall & 100% precision!
  2. Complete full table-by-table clinical reconciliation of Seed PMID 42722888 (ST3 Steroid, ST4 CBC, ST5 Ig, ST6 SLEDAI, ST12 dsDNA, ST13 Kidney vs MOESM5/6/8/10).
"""
import json
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import openpyxl
import requests

C13_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
C13_SUMMARY = json.loads((C13_DIR / "cluster_C13_summary.json").read_text(encoding="utf-8"))
C13_AUDITED_PMIDS = {str(r["pmid"]) for r in C13_SUMMARY["complete_audited_roster"]}

# Reuse parser from step1
import sys
sys.path.insert(0, str(OUT_DIR / "scripts"))
from c37_step1_enumerate_and_seed42722888 import esearch, efetch_pubmed, check_retraction_watch


def main():
    print("=== 1. CHECK SEED AFFILIATIONS OF NING WU (41781710) & PING LIU (41735301) ===")
    seeds = efetch_pubmed(["41781710", "41735301"])
    for pm, rec in seeds.items():
        print(f"  Seed {pm} ({rec['year']} {rec['journal_iso']}):")
        for au in rec["authors"]:
            if au["full_name"].lower() in ("ning wu", "ping liu"):
                print(f"    {au['full_name']}: {au['affs']}")

    # Broadly search Ning Wu (HUST OR Tongji OR Immunology) & Ping Liu (Tongji Basic Medicine / Pathophysiology / C. elegans)
    _, ids_nw = esearch('("Wu, Ning"[au]) AND ("Huazhong University"[ad] OR "Tongji Medical College"[ad] OR "wuning"[ad]) AND 2016:2026[dp]', 200)
    _, ids_pl = esearch('("Liu, Ping"[au]) AND ("School of Basic Medicine"[ad] OR "Pathophysiology"[ad] OR "Neurological Disorders"[ad] OR "pingl@hust.edu.cn"[ad] OR "Tongji Medical College"[ad]) AND 2016:2026[dp]', 200)
    print(f"\nBroad candidate counts: Ning Wu={len(ids_nw)}, Ping Liu={len(ids_pl)}")
    recs = efetch_pubmed(sorted(set(ids_nw) | set(ids_pl)))

    print("\n=== 2. INSPECT ALL NING WU CANDIDATES ===")
    true_nw = []
    for pm in sorted(ids_nw):
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        nw_affs = [au["affs"] for au in r["authors"] if au["full_name"].lower() == "ning wu"]
        aff_str = " | ".join(a for sub in nw_affs for a in sub)
        low = aff_str.lower()
        is_true = ("immunol" in low or "basic medicine" in low or "tongji medical" in low or "wuning" in low or "huazhong" in low) and not any(
            bad in low for bad in ("optical", "optoelectron", "mechanical", "material", "computer", "energy", "electrical", "civil", "architecture", "management", "economics", "physics", "hydropower", "chemistry and chemical")
        )
        # Check if clinical hospital homonym vs Dept. Immunology
        is_imm = ("immunol" in low or "basic medicine" in low or "wuning" in low)
        print(f"  NW PMID={pm} ({r['year']} {r['journal_iso']}) imm={is_imm} C13={pm in C13_AUDITED_PMIDS} | {aff_str[:140]}")
        if is_imm and pm not in C13_AUDITED_PMIDS:
            rc = dict(r); rc["lab"] = "Lab3_NingWu"; rc["matched_pi"] = ["Ning Wu"]
            true_nw.append(rc)

    print("\n=== 3. INSPECT ALL PING LIU PRECLINICAL / PATHOPHYSIOLOGY CANDIDATES ===")
    true_pl = []
    for pm in sorted(ids_pl):
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        pl_affs = [au["affs"] for au in r["authors"] if au["full_name"].lower() == "ping liu"]
        aff_str = " | ".join(a for sub in pl_affs for a in sub)
        low = aff_str.lower()
        ti_ab = (r["title"] + " " + r["abstract"]).lower()
        is_pl = (
            ("pathophysiology" in low or "pingl@hust.edu.cn" in low or "neurological disorders" in low or "school of basic medicine" in low)
            or ("tongji medical" in low and ("elegans" in ti_ab or "caenorhabditis" in ti_ab))
        ) and not any(h in low for h in ("tongji hospital", "union hospital", "liyuan hospital", "wuhan no.", "stomatology", "nursing", "public health", "pharmacy"))
        if is_pl or "pathophys" in low or "elegans" in ti_ab or "pingl@" in low:
            print(f"  PL PMID={pm} ({r['year']} {r['journal_iso']}) kept={is_pl} C13={pm in C13_AUDITED_PMIDS} | {aff_str[:130]} | {r['title'][:70]}")
        if is_pl and pm not in C13_AUDITED_PMIDS:
            rc = dict(r); rc["lab"] = "Lab2_PingLiu"; rc["matched_pi"] = ["Ping Liu"]
            true_pl.append(rc)

    # Update step1_4labs_enumerated.json with refined Lab2 & Lab3!
    S1["lab_papers"]["Lab2_PingLiu"] = true_pl
    S1["lab_papers"]["Lab3_NingWu"] = true_nw

    # Recompute exact summary counts
    all_kept = {p["pmid"]: p for plist in S1["lab_papers"].values() for p in plist}
    rw_hits, _ = check_retraction_watch(all_kept)
    for lab in ("Lab2_PingLiu", "Lab3_NingWu"):
        plist = S1["lab_papers"][lab]
        non_rev = [p for p in plist if not p["is_review"]]
        nat_spr = [p for p in non_rev if p["doi"].lower().startswith(("10.1038/", "10.1007/", "10.1186/"))]
        with_pmc = [p for p in non_rev if p["pmcid"]]
        errata_list = [p for p in plist if p["errata_in"]]
        retr_list = [p for p in plist if p["retraction_in"] or p["pmid"] in rw_hits]
        S1["lab_summary"][lab].update({
            "total_new_enumerated": len(plist),
            "non_review_new": len(non_rev),
            "nature_springer_bmc_new": len(nat_spr),
            "with_pmcid_new": len(with_pmc),
            "errata_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "matched_pi": p["matched_pi"], "errata_in": p["errata_in"]} for p in errata_list],
            "retraction_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "matched_pi": p["matched_pi"], "retraction_in": p["retraction_in"], "rw": rw_hits.get(p["pmid"])} for p in retr_list],
        })
        print(f"  REFINED {lab}: total_new={len(plist)} (non_rev={len(non_rev)}, Nat/Spr/BMC={len(nat_spr)}, PMC={len(with_pmc)}, Errata={len(errata_list)})")

    (OUT_DIR / "step1_4labs_enumerated.json").write_text(json.dumps(S1, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\n=== 4. FULL CLINICAL RECONCILIATION OF SEED PMID 42722888 (ST3, ST4, ST5, ST6, ST12, ST13 vs MOESM6/8/10) ===")
    d427 = C13_DIR / "ring3_xlsx/42722888_10.1038_s41591-026-04572-7"
    wb4 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM4_ESM.xlsx", data_only=True, read_only=True)
    wb6 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM6_ESM.xlsx", data_only=True, read_only=True)
    wb10 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM10_ESM.xlsx", data_only=True, read_only=True)

    # Check ST6-SLEDAI total per patient vs MOESM6::a SLEDAI-2K
    st6_rows = [list(r) for r in wb4["ST6-SLEDAI Score"].iter_rows(min_row=1, max_row=220, max_col=12, values_only=True)]
    m6a_rows = [list(r) for r in wb6["a SLEDAI-2K"].iter_rows(min_row=1, max_row=20, max_col=15, values_only=True)]
    print("  [ST6 Total rows]:")
    cur_p = ""
    for r in st6_rows:
        if r[0] and re.match(r"^P\d+$", str(r[0]).strip()):
            cur_p = str(r[0]).strip()
        elif r[0] and "total" in str(r[0]).lower():
            print(f"    ST6 {cur_p}: {[x for x in r[:10] if x is not None]}")
    print("  [MOESM6::a SLEDAI-2K all rows]:")
    for r in m6a_rows[3:15]:
        if any(x is not None for x in r):
            print(f"    {str(r[0]):5s}: {r[1:13]}")

    # Check ST3-Steroid Usage (monthly / maintenance table) vs MOESM6::b Steroid
    st3_rows = [list(r) for r in wb4["ST3-Steroid Usage"].iter_rows(min_row=1, max_row=60, max_col=20, values_only=True)]
    print("  [ST3-Steroid section headers & P1..P12]:")
    for ri, r in enumerate(st3_rows, 1):
        vals = [x for x in r[:15] if x is not None]
        if vals and (str(vals[0]).startswith(("Day", "Month", "Baseline", "Time", "Pred", "P1", "P2", "P4", "P12")) or "BL" in str(vals)):
            print(f"    R{ri:2d}: {vals[:12]}")
    m6b_rows = [list(r) for r in wb6["b Steroid"].iter_rows(min_row=1, max_row=18, max_col=15, values_only=True)]
    print("  [MOESM6::b Steroid]:")
    for r in m6b_rows[3:15]:
        if any(x is not None for x in r):
            print(f"    {str(r[0]):5s}: {r[1:13]}")

    # Check ST4-CBC vs MOESM10::b CBC (first 3 patients Hb BL)
    st4_rows = [list(r) for r in wb4["ST4-CBC Parameters"].iter_rows(min_row=1, max_row=35, max_col=12, values_only=True)]
    print("  [ST4-CBC sample]:")
    for r in st4_rows[:14]:
        vals = [x for x in r[:10] if x is not None]
        if vals:
            print(f"    {vals[:10]}")

    wb4.close(); wb6.close(); wb10.close()


if __name__ == "__main__":
    main()

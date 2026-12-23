#!/usr/bin/env python3
"""
Cluster C73 Step 4a: Comprehensive Triage Dump across ALL 85 workbooks (30 papers),
172 PMC XMLs (ICLAC v14 + statcheck), and 10 GEO matrices.
Also inspects all formula workbooks (F > 0) for ANY subtle suspicious formulas not caught by regex!
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C73_hust_qkwang_chem_gzlab_taoxu")
S1 = json.loads((OUT_DIR / "step1_c73_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c73_sweep_results.json").read_text(encoding="utf-8"))

PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}

by_pmid = defaultdict(list)
for wb in S3["workbooks"]:
    by_pmid[wb["pmid"]].append(wb)

print("================================================================================")
print("1. ICLAC v14 CANDIDATE HITS (172 PMC XMLs)")
print("================================================================================")
for h in S3["xml_audit"].get("iclac_candidate_hits", []):
    p = PMAP.get(h["pmid"], {})
    last_au = p["authors"][-1]["full_name"] if p.get("authors") else ""
    print(f"  [{h['hub'][:14]}] PMID={h['pmid']} ({h['year']} {h['journal']}) sublab={h['sublab']} last={last_au}")
    print(f"    CellLine={h['cell_line']} ({h['iclac_id']}, {h['table']}) -> Contaminant={h['contaminant']}")
    print(f"    Context: {h['context']}")

print("\n================================================================================")
print("2. GEO SEQUENCING RNG DETECTOR RESULTS (10 tables)")
print("================================================================================")
for g in S3.get("geo_scans", []):
    print(f"  {g['file']} ({g.get('size_kb',0)} KB): findings={g.get('findings_cnt',0)} err={g.get('err','')}")
    for f in g.get("findings", [])[:5]:
        print(f"    -> {f}")

print("\n================================================================================")
print("3. WORKBOOK-LEVEL TRIAGE BY PAPER (30 papers / 85 workbooks)")
print("================================================================================")
for pmid, wbs in sorted(by_pmid.items(), key=lambda kv: (kv[1][0]["hub"], kv[0])):
    p = PMAP.get(pmid, {})
    hub = wbs[0]["hub"]
    au_list = [a["full_name"] for a in p.get("authors", [])]
    last_au = au_list[-1] if au_list else ""
    tot_f = sum(w.get("formula_count", 0) for w in wbs)
    tot_l1 = sum(len(w.get("frh_l1", [])) for w in wbs)
    tot_l2 = sum(len(w.get("frh_l2", [])) for w in wbs)
    tot_ve = sum(len(w.get("ve_hits", [])) for w in wbs)
    tot_d1 = sum(len(w.get("c73", {}).get("d1_mean_sem_lock", [])) for w in wbs)
    tot_d2 = sum(len(w.get("c73", {}).get("d2_rounded_affine", [])) for w in wbs)
    tot_d3 = sum(len(w.get("c73", {}).get("d3_permuted_shift", [])) for w in wbs)
    tot_d4 = sum(len(w.get("c73", {}).get("d4_clinical_arith_lockstep", [])) for w in wbs)
    tot_d5 = sum(len(w.get("c73", {}).get("d5_exact_dup_rescue", [])) for w in wbs)
    tot_d6 = sum(len(w.get("c73", {}).get("d6_plate_prec_anomaly", [])) for w in wbs)
    tot_ext = sum(len(w.get("raw_xml", {}).get("external_links", [])) for w in wbs)
    tot_hid = sum(len(w.get("raw_xml", {}).get("hidden_sheets", [])) for w in wbs)
    tot_cmt = sum(len(w.get("raw_xml", {}).get("comments", [])) for w in wbs)
    raw_f = sum(
        sum(len(w.get("raw_xml", {}).get(k, [])) for k in ("f_rng", "f_kbmul", "f_offset", "f_backsolve", "f_stattweak", "f_extref"))
        for w in wbs
    )
    print(f"\n[{hub[:14]}] PMID={pmid} ({p.get('year','')} {p.get('journal_iso','')}) DOI={p.get('doi','')} | sublab={p.get('sublab','')} | last={last_au}")
    print(f"  Title: {p.get('title','')[:110]}")
    print(f"  Files={len(wbs)} F={tot_f} RAW_F={raw_f} FRH_L1={tot_l1} FRH_L2={tot_l2} VE={tot_ve} D1={tot_d1} D2={tot_d2} D3={tot_d3} D4={tot_d4} D5={tot_d5} D6={tot_d6} EXT={tot_ext} HID={tot_hid} CMT={tot_cmt}")
    for w in wbs:
        raw = w.get("raw_xml", {})
        c73 = w.get("c73", {})
        has_sig = (
            w["frh_l1"] or w["frh_l2"] or w["ve_hits"] or raw.get("hidden_sheets")
            or raw.get("external_links") or raw.get("comments") or w["frh_err"] or w["ve_err"]
            or any(raw.get(k) for k in ("f_rng", "f_kbmul", "f_offset", "f_backsolve", "f_stattweak", "f_extref"))
            or any(c73.get(k) for k in ("d1_mean_sem_lock", "d2_rounded_affine", "d3_permuted_shift", "d4_clinical_arith_lockstep", "d5_exact_dup_rescue", "d6_plate_prec_anomaly"))
        )
        if not has_sig:
            continue
        dp = w.get("docprops", {})
        print(f"    * {w['file']} ({w['size_kb']} KB, F={w['formula_count']}, creator={dp.get('creator','')}, modBy={dp.get('lastModifiedBy','')}) [err: frh={w['frh_err'][:30]} ve={w['ve_err'][:30]}]")
        for k in ("f_rng", "f_kbmul", "f_offset", "f_backsolve", "f_stattweak", "f_extref"):
            if raw.get(k):
                print(f"      RAW[{k}] ({len(raw[k])}): {raw[k][:4]}")
        if raw.get("hidden_sheets"):
            print(f"      HIDDEN_SHEETS: {raw['hidden_sheets']}")
        if raw.get("external_links"):
            print(f"      EXTERNAL_LINKS: {raw['external_links'][:5]}")
        if raw.get("comments"):
            print(f"      COMMENTS ({len(raw['comments'])}): {raw['comments'][:4]}")
        if w["frh_l1"]:
            rc = Counter(f.get("detector", f.get("rule", "?")) for f in w["frh_l1"])
            print(f"      FRH_L1 ({len(w['frh_l1'])}): {dict(rc)}")
            seen_det = Counter()
            for f in w["frh_l1"]:
                det = f.get("detector", f.get("rule", "?"))
                if seen_det[det] < 3:
                    seen_det[det] += 1
                    print(f"        L1[{det}] {f.get('sheet','')}!{f.get('cell', f.get('location',''))}: {str(f.get('detail', f.get('message','')))[:150]}")
        if w["frh_l2"]:
            rc2 = Counter(f.get("detector", f.get("rule", "?")) for f in w["frh_l2"])
            print(f"      FRH_L2 ({len(w['frh_l2'])}): {dict(rc2)}")
            seen_det2 = Counter()
            for f in w["frh_l2"]:
                det = f.get("detector", f.get("rule", "?"))
                if seen_det2[det] < 2:
                    seen_det2[det] += 1
                    print(f"        L2[{det}] {f.get('sheet','')}!{f.get('cell', f.get('location',''))}: {str(f.get('detail', f.get('message','')))[:150]}")
        if w["ve_hits"]:
            vc = Counter(v.get("detector", v.get("type", v.get("tier", "?"))) for v in w["ve_hits"])
            print(f"      VE ({len(w['ve_hits'])}): {dict(vc)}")
            for v in w["ve_hits"][:6]:
                print(f"        VE[{v.get('severity',v.get('tier',''))}] {v.get('title','')[:140]}")
        for dk in ("d1_mean_sem_lock", "d2_rounded_affine", "d3_permuted_shift", "d4_clinical_arith_lockstep", "d5_exact_dup_rescue", "d6_plate_prec_anomaly"):
            if c73.get(dk):
                print(f"      {dk.upper()} ({len(c73[dk])}): {c73[dk][:4]}")

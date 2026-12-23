#!/usr/bin/env python3
"""
Cluster C90 Step 4a: Comprehensive Multi-Modality Triage across:
  - 2 cross-paper float block matches
  - 3 statcheck gross errors
  - 1 ICLAC v14 candidate hit
  - 1 live omics repository lockout
  - 11 GEO expression tables
  - ALL 94 Excel papers (460 workbooks), prioritizing high-signal Layer-0 raw formulas,
    D7 0-mod-3 qPCR, F4c const-offset, D3 permuted shift, D1/D4, D5 exact/half-dup,
    D2 affine, VE Tier-1/2/3, hidden sheets, external links, and comments!
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c90_sweep_results.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}

print("================================================================================")
print("1. CROSS-PAPER FLOAT BLOCK MATCHES")
print("================================================================================")
for x in S3.get("cross_paper_dups", []):
    print(f"  HASH={x['hash']} PMIDs={x['pmids']}")
    for o in x["occurrences"]:
        print(f"    -> [{o['hub'][:15]}] PMID={o['pmid']} {o['file']} :: {o['sheet']}!{o['col']} sig={o['sig']}")

print("\n================================================================================")
print("2. STATCHECK GROSS ERRORS (254 PMC XMLs, 55 checked)")
print("================================================================================")
for g in S3["xml_audit"].get("statcheck_gross_errors", []):
    p = PMAP.get(g["pmid"], {})
    xp = XML_DIR / f"{g['pmcid']}.xml"
    ctx = ""
    if xp.exists():
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", xp.read_text(encoding="utf-8", errors="ignore")))
        pos = txt.find(g["stat"][:12])
        if pos >= 0:
            ctx = txt[max(0, pos - 120) : pos + 200]
    print(f"  [{g['hub'][:20]}] PMID={g['pmid']} ({g['year']} {g['journal']}) stat='{g['stat']}' calc_p={g['calc_p']} | last={p['authors'][-1]['full_name'] if p.get('authors') else ''}")
    print(f"    CTX: {ctx}")

print("\n================================================================================")
print("3. ICLAC v14 CANDIDATE HITS (254 PMC XMLs)")
print("================================================================================")
for h in S3["xml_audit"].get("iclac_candidate_hits", []):
    p = PMAP.get(h["pmid"], {})
    print(f"  [{h['hub'][:20]}] PMID={h['pmid']} ({h['year']} {h['journal']}) last={p['authors'][-1]['full_name'] if p.get('authors') else ''}")
    print(f"    Line={h['cell_line']} ({h['iclac_id']}, {h['table']}) -> Contam={h['contaminant']}")
    print(f"    CTX: {h['context']}")

print("\n================================================================================")
print("4. LIVE OMICS REPOSITORY LOCKOUTS (55 accessions checked)")
print("================================================================================")
for lk in S3["omics_lockout_audit"].get("candidate_lockouts", []):
    p = PMAP.get(lk["pmid"], {})
    pmcid = p.get("pmcid", "")
    ctx = ""
    if pmcid and (XML_DIR / f"{pmcid}.xml").exists():
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", (XML_DIR / f"{pmcid}.xml").read_text(encoding="utf-8", errors="ignore")))
        m = re.search(re.escape(lk["acc"]), txt)
        if m:
            ctx = txt[max(0, m.start() - 160) : m.end() + 200]
    print(f"  [{lk['hub'][:20]}] PMID={lk['pmid']} ({lk['year']} {lk['journal']}) ACC={lk['acc']} status={lk['status']} detail={lk['detail']}")
    print(f"    Title: {p.get('title','')[:110]}")
    print(f"    CTX: {ctx}")

print("\n================================================================================")
print("5. GEO SEQUENCING RNG DETECTOR (11 tables)")
print("================================================================================")
for g in S3.get("geo_scans", []):
    print(f"  {g['file']} ({g.get('size_kb',0)} KB): findings={g.get('findings_cnt',0)} err={g.get('err','')}")
    for f in g.get("findings", [])[:3]:
        print(f"    -> {f}")

print("\n================================================================================")
print("6. HIGH-SIGNAL LAYER-0 RAW FORMULAS, HIDDEN SHEETS, EXT LINKS, COMMENTS, D7 MOD-3, D1, D3, D4")
print("================================================================================")
for w in S3["workbooks"]:
    raw = w.get("raw_xml", {})
    c90 = w.get("c90", {})
    hits = []
    for k in ("f_rng", "f_kbmul", "f_offset", "f_backsolve", "f_stattweak", "f_extref"):
        if raw.get(k):
            hits.append(f"{k}={len(raw[k])}:{raw[k][:3]}")
    if raw.get("f_sqrt_nm1_cnt", 0) >= 3:
        hits.append(f"f_sqrt_nm1={raw['f_sqrt_nm1_cnt']}")
    if raw.get("hidden_sheets"):
        hits.append(f"HIDDEN={raw['hidden_sheets']}")
    if raw.get("external_links"):
        hits.append(f"EXTLINK={raw['external_links'][:3]}")
    if raw.get("comments"):
        hits.append(f"CMT={raw['comments'][:2]}")
    for dk in ("d1_mean_sem_lock", "d3_permuted_shift", "d4_clinical_arith_lockstep", "d7_qpcr_mod3"):
        if c90.get(dk):
            hits.append(f"{dk.upper()}={len(c90[dk])}:{c90[dk][:2]}")
    for f in w.get("frh_l1", []):
        det = f.get("detector", f.get("rule", ""))
        if det in ("F1_RNG_FORMULA", "F2a_PERTURB_FORMULA", "F2b_STAT_TWEAK", "F4c_CONST_OFFSET_CLONE"):
            hits.append(f"FRH[{det}] {f.get('sheet','')}!{f.get('cell', f.get('location',''))}")
    if hits:
        p = PMAP.get(w["pmid"], {})
        print(f"  [{w['hub'][:20]}] PMID={w['pmid']} ({p.get('year','')} {p.get('journal_iso','')}) {w['file']} (F={w['formula_count']}):")
        for h in hits[:12]:
            print(f"    * {h[:200]}")

print("\n================================================================================")
print("7. PER-PAPER EXCEL SIGNAL MATRIX (ALL 94 PAPERS WITH ANY D5/D2/VE/FRH_L1 SIGNAL)")
print("================================================================================")
by_pm = defaultdict(list)
for w in S3["workbooks"]:
    by_pm[w["pmid"]].append(w)

for pm, wbs in sorted(by_pm.items(), key=lambda kv: (kv[1][0]["hub"], kv[0])):
    p = PMAP.get(pm, {})
    hub = wbs[0]["hub"]
    tot_f = sum(w.get("formula_count", 0) for w in wbs)
    tot_l1 = sum(len(w.get("frh_l1", [])) for w in wbs)
    tot_ve = sum(len(w.get("ve_hits", [])) for w in wbs)
    tot_d2 = sum(len(w.get("c90", {}).get("d2_rounded_affine", [])) for w in wbs)
    tot_d5 = sum(len(w.get("c90", {}).get("d5_exact_dup_rescue", [])) for w in wbs)
    tot_m3 = sum(len(w.get("c90", {}).get("d7_qpcr_mod3", [])) for w in wbs)
    if not (tot_l1 or tot_ve or tot_d2 or tot_d5 or tot_m3):
        continue
    last_au = p["authors"][-1]["full_name"] if p.get("authors") else ""
    print(f"\n[{hub[:22]}] PMID={pm} ({p.get('year','')} {p.get('journal_iso','')}) last={last_au} | files={len(wbs)} F={tot_f} L1={tot_l1} VE={tot_ve} D2={tot_d2} D5={tot_d5} M3={tot_m3}")
    for w in wbs:
        c90 = w.get("c90", {})
        if not (w["frh_l1"] or w["ve_hits"] or c90.get("d2_rounded_affine") or c90.get("d5_exact_dup_rescue")):
            continue
        print(f"    {w['file']} ({w['size_kb']}KB, F={w['formula_count']}):")
        if w["frh_l1"]:
            rc = Counter(f.get("detector", f.get("rule", "?")) for f in w["frh_l1"])
            print(f"      FRH_L1: {dict(rc)}")
            for f in w["frh_l1"][:3]:
                print(f"        {f.get('detector',f.get('rule',''))} {f.get('sheet','')}!{f.get('cell', f.get('location',''))}")
        if w["ve_hits"]:
            for v in w["ve_hits"][:4]:
                print(f"      VE[{v.get('severity',v.get('tier',''))}] {v.get('title','')[:130]}")
        if c90.get("d5_exact_dup_rescue"):
            for d5 in c90["d5_exact_dup_rescue"][:4]:
                print(f"      D5(len={d5['len']}): {d5['locations']} samp={d5['sample4']}")
        if c90.get("d2_rounded_affine"):
            for d2 in c90["d2_rounded_affine"][:3]:
                print(f"      D2: {d2['pair']} n={d2['n']} r={d2['r']} slope={d2['slope']} b={d2['intercept']} err={d2['max_err']}")

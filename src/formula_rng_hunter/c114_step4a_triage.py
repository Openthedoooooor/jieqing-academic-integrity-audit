#!/usr/bin/env python3
"""
Cluster C114 Step 4a: Comprehensive Forensic Triage Report Generator
Summarizes ALL workbook comments (incl. AI/tampering notes), Layer-0 live formulas,
hidden sheets, externalLinks, FRH L1/L2, VE L1, D1-D8 custom hits, cross-paper matches,
statcheck gross errors, ICLAC v14 hits, and live omics lockouts into step4_triage.txt.
"""
import json
from collections import defaultdict
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1 = json.loads((OUT_DIR / "step1_c114_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c114_harvest_manifest.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c114_sweep_results.json").read_text(encoding="utf-8"))

PM_META = {}
for hub, plist in S1["hub_papers"].items():
    for p in plist:
        PM_META[p["pmid"]] = p

lines = []
def log(s=""):
    lines.append(s)

log("=" * 90)
log("CLUSTER C114 STEP 4a COMPREHENSIVE FORENSIC TRIAGE")
log("=" * 90)
log(f"Workbooks scanned: {S3['total_workbooks']} | Comments extracted: {S3['total_comments_extracted']} (suspicious/AI: {S3['total_suspicious_comments']})")
log(f"Cross-paper dups: {len(S3['cross_paper_dups'])}")
xa = S3["xml_audit"]
oa = S3["omics_lockout_audit"]
log(f"PMC XMLs: {xa['xml_scanned']} | statcheck checked: {xa['statcheck_checked']} (gross={len(xa['statcheck_gross_errors'])}) | ICLAC v14: {len(xa['iclac_candidate_hits'])}")
log(f"Live omics checked: {oa['total_checked']} | Candidate lockouts: {len(oa['candidate_lockouts'])}")

# 1. ALL COMMENTS (ZERO MISS POLICY!)
log("\n" + "=" * 90)
log("SECTION 1: ALL EXCEL COMMENTS / THREADED COMMENTS / .XLS NOTES (MANDATORY FULL AUDIT)")
log("=" * 90)
cmt_count = 0
for w in S3["workbooks"]:
    raw = w["raw_xml"]
    cmts = raw.get("comments", [])
    if cmts:
        pm = PM_META.get(w["pmid"], {})
        log(f"\n[CMT] {w['hub']} | PMID={w['pmid']} ({pm.get('year')} {pm.get('journal_iso')}) | {w['file']} | n_cmts={len(cmts)} (susp={len(raw.get('suspicious_comments',[]))})")
        for c in cmts[:25]:
            cmt_count += 1
            log(f"   src={c.get('src')} ref={c.get('ref')} author={c.get('author','')} | {c.get('text','')[:220]}")
if cmt_count == 0:
    log("  (None extracted across all workbooks)")

# 2. LAYER-0 SUSPICIOUS FORMULAS / HIDDEN SHEETS / EXTERNAL LINKS
log("\n" + "=" * 90)
log("SECTION 2: LAYER-0 RAW OOXML FORMULAS, HIDDEN SHEETS & EXTERNAL LINKS")
log("=" * 90)
for w in S3["workbooks"]:
    raw = w["raw_xml"]
    keys = ["f_rng", "f_kbmul", "f_offset", "f_backsolve", "f_stattweak", "f_extref", "hidden_sheets", "external_links"]
    hits = {k: raw.get(k, []) for k in keys if raw.get(k)}
    if hits:
        pm = PM_META.get(w["pmid"], {})
        log(f"\n[RAW] {w['hub']} | PMID={w['pmid']} ({pm.get('year')} {pm.get('journal_iso')} DOI={pm.get('doi')}) | {w['file']} | total_F={w['formula_count']} | core={raw.get('core_meta')}")
        for k, v in hits.items():
            log(f"   {k} ({len(v)}): {v[:6]}")

# 3. HIGH-PRIORITY EXCEL DETECTOR HITS (FRH L1, VE L1, D1, D2, D3, D5, D7, D8)
log("\n" + "=" * 90)
log("SECTION 3: EXCEL DETECTOR HITS (GROUPED BY PAPER)")
log("=" * 90)
by_paper = defaultdict(list)
for w in S3["workbooks"]:
    c = w.get("c114", {})
    has_flag = bool(
        w.get("frh_l1") or w.get("ve_hits") or
        c.get("d1_mean_sem_lock") or c.get("d2_rounded_affine") or
        c.get("d3_permuted_shift") or c.get("d5_exact_dup_rescue") or
        c.get("d7_qpcr_mod3") or c.get("d8_int_or_tail_offset") or
        any(w["raw_xml"].get(k) for k in ("f_rng", "f_kbmul", "f_offset", "f_backsolve", "f_stattweak", "f_extref", "suspicious_comments"))
    )
    if has_flag:
        by_paper[(w["hub"], w["pmid"])].append(w)

log(f"Total flagged papers (Excel detectors): {len(by_paper)}")
for (hub, pmid), wlist in sorted(by_paper.items()):
    pm = PM_META.get(pmid, {})
    last_au = pm["authors"][-1]["full_name"] if pm.get("authors") else "?"
    log(f"\n--- {hub} | PMID={pmid} | {pm.get('year')} {pm.get('journal_iso')} | DOI={pm.get('doi')} | Last={last_au} ---")
    log(f"    Title: {pm.get('title','')[:140]}")
    for w in wlist:
        c = w.get("c114", {})
        log(f"    File: {w['file']} (sheets={w.get('sheets_count')}, F={w.get('formula_count')}, err={w.get('error')})")
        if w.get("frh_l1"):
            log(f"      FRH_L1 ({len(w['frh_l1'])}): {w['frh_l1'][:5]}")
        if w.get("ve_hits"):
            log(f"      VE_L1 ({len(w['ve_hits'])}): {w['ve_hits'][:5]}")
        for dk in ("d1_mean_sem_lock", "d2_rounded_affine", "d3_permuted_shift", "d5_exact_dup_rescue", "d7_qpcr_mod3", "d8_int_or_tail_offset"):
            if c.get(dk):
                log(f"      {dk} ({len(c[dk])}): {c[dk][:5]}")

# 4. CROSS-PAPER DUPLICATES
log("\n" + "=" * 90)
log("SECTION 4: CROSS-PAPER FLOAT BLOCK MATCHES")
log("=" * 90)
for d in S3["cross_paper_dups"][:40]:
    log(f"  hash={d['hash']} pmids={d['pmids']} occs={d['occurrences'][:4]}")

# 5. STATCHECK GROSS ERRORS
log("\n" + "=" * 90)
log("SECTION 5: STATCHECK GROSS ERRORS (OA PMC XML)")
log("=" * 90)
for x in xa["statcheck_gross_errors"]:
    log(f"  {x}")

# 6. ICLAC v14 CANDIDATES
log("\n" + "=" * 90)
log("SECTION 6: ICLAC v14 MISIDENTIFIED CELL LINE CANDIDATES")
log("=" * 90)
for x in xa["iclac_candidate_hits"]:
    log(f"  {x}")

# 7. LIVE OMICS LOCKOUTS
log("\n" + "=" * 90)
log("SECTION 7: LIVE OMICS REPOSITORY LOCKOUT CANDIDATES")
log("=" * 90)
for x in oa["candidate_lockouts"]:
    log(f"  {x}")

out_path = OUT_DIR / "step4_triage.txt"
out_path.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {out_path} ({len(lines)} lines, {out_path.stat().st_size} bytes)")

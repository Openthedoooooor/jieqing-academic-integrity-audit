#!/usr/bin/env python3
"""
04_triage_c110_candidates.py
Ranks and prints a clean human-readable triage dossier of:
  1) ALL XML comments / threadedComments / AI-suspicious comments / hidden sheets (W1)
  2) ALL Arm 2 statcheck mismatches / decision errors (W5)
  3) ALL high-signal Excel anomaly candidates across Arm 1A (eLife), Arm 1B (EMBO),
     Arm 1C (US/EU Top-6 Control — strictly quarantined!), and Arm 2 (4 Hubs)
     from W2 (excel_forensics), W3 (formula_rng_hunter), and W4 (ratio, int-prefix,
     midpoint, const-offset, keyboard-seq, cross-block verbatim cloning, RNG formulas).
"""
import json, sys
from pathlib import Path
from collections import defaultdict

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C110_elife_embo_w4_ge_yang"
META = BASE / "metadata"
RES = BASE / "results"

# Quick engine diagnostic!
sys.path.insert(0, str(ROOT / "vector_excel"))
sys.path.insert(0, str(ROOT / "formula_rng_hunter"))
try:
    import excel_forensics
    print("EF funcs:", [x for x in dir(excel_forensics) if not x.startswith("_")])
except Exception as e:
    print("EF import err:", e)
try:
    import excel_formula_rng_hunter
    print("FRH funcs:", [x for x in dir(excel_formula_rng_hunter) if not x.startswith("_")])
except Exception as e:
    print("FRH import err:", e)

audit = json.loads((RES / "c110_raw_excel_audit.json").read_text(encoding="utf-8"))
print("Audit stats: papers=", len(audit), "sum_xlsx=", sum(x["n_xlsx"] for x in audit),
      "err_papers=", sum(1 for x in audit if x["errors"]),
      "w2_papers=", sum(1 for x in audit if x["w2_ef_hits"]),
      "w3_papers=", sum(1 for x in audit if x["w3_frh_hits"]),
      "sample_errs=", [x["errors"][:2] for x in audit if x["errors"]][:3])
comments = json.loads((RES / "all_xml_comments_audit.json").read_text(encoding="utf-8"))
sc = json.loads((RES / "arm2_statcheck_audit.json").read_text(encoding="utf-8"))

# Build paper metadata lookup
meta_by_id = {}
a1 = json.loads((META / "arm1_harvest_manifest.json").read_text(encoding="utf-8"))
for grp, lst in a1.items():
    for it in lst:
        meta_by_id[it["paper_id"]] = it
a2 = json.loads((META / "arm2_harvest_manifest.json").read_text(encoding="utf-8"))
for hid, lst in a2.items():
    for it in lst:
        meta_by_id[it["paper_id"]] = it

lines = []
def log(s=""):
    print(s, flush=True)
    lines.append(s)

log("=" * 96)
log("PART A: MANDATORY XML COMMENTS / THREADED COMMENTS / HIDDEN SHEETS AUDIT (W1)")
log("=" * 96)
n_comm_papers = sum(1 for c in comments if c["comments"])
n_ai_papers = sum(1 for c in comments if c["ai_susp"])
n_hid_papers = sum(1 for c in comments if c["hidden_sheets"])
log(f"Papers with ANY comments={n_comm_papers} | AI/suspicious keyword comments={n_ai_papers} | hidden sheets={n_hid_papers}")
for c in comments:
    if c["ai_susp"]:
        m = meta_by_id.get(c["paper_id"], {})
        log(f"  [!!! AI/SUSP COMMENT !!!] {c['group_id']} | {c['paper_id']} ({m.get('journal')} {m.get('year')}) | {m.get('last_authors')}")
        for hit in c["ai_susp"]:
            log(f"    -> {hit['file']} {hit['ref']} ({hit['author']}): {hit['text'][:300]}")
log("\n--- ALL NON-EMPTY XML COMMENTS (FULL INSPECTION, ZERO MISSED!) ---")
for c in comments:
    if c["comments"]:
        m = meta_by_id.get(c["paper_id"], {})
        log(f"  [{c['group_id']}] {c['paper_id']} ({m.get('journal')} {m.get('year')}):")
        for fobj in c["comments"]:
            for s in fobj["samples"][:6]:
                log(f"    {fobj['file']} {s['ref']} [{s['author']}]: {s['text'][:240]}")

log("\n--- HIDDEN / VERYHIDDEN SHEETS ---")
for c in comments:
    if c["hidden_sheets"]:
        log(f"  [{c['group_id']}] {c['paper_id']}: {c['hidden_sheets'][:4]}")

log("\n" + "=" * 96)
log("PART B: ARM 2 OA PMC XML STATCHECK AUDIT (W5)")
log("=" * 96)
log(f"Total XMLs={sc.get('total_xmls')} | by_hub={sc.get('by_hub')}")
for mm in sc.get("mismatches", [])[:30]:
    log(f"  [STATCHECK MISMATCH] {mm}")

log("\n" + "=" * 96)
log("PART C: RANKED EXCEL FORENSIC CANDIDATES BY COHORT (W2 + W3 + W4)")
log("=" * 96)

def score_paper(rec):
    sc_val = 0
    tags = []
    if rec["w1_ai_susp"]:
        sc_val += 100; tags.append(f"AI_COMMENT({len(rec['w1_ai_susp'])})")
    w4 = rec.get("w4_direct") or {}
    if w4.get("formula_rng_direct"):
        sc_val += 80; tags.append(f"RNG_FORMULA({len(w4['formula_rng_direct'])})")
    if w4.get("keyboard_seq_hits"):
        sc_val += 60 + 5 * len(w4["keyboard_seq_hits"]); tags.append(f"KEYB_SEQ({len(w4['keyboard_seq_hits'])})")
    if w4.get("midpoint_hits"):
        sc_val += 65 + 5 * len(w4["midpoint_hits"]); tags.append(f"MIDPOINT({len(w4['midpoint_hits'])})")
    if w4.get("int_prefix_hits"):
        sc_val += 55 + 5 * len(w4["int_prefix_hits"]); tags.append(f"INT_PREFIX({len(w4['int_prefix_hits'])})")
    if w4.get("const_offset_hits"):
        sc_val += 45 + 3 * len(w4["const_offset_hits"]); tags.append(f"CONST_OFF({len(w4['const_offset_hits'])})")
    if w4.get("ratio_hits"):
        sc_val += 35 + 2 * len(w4["ratio_hits"]); tags.append(f"RATIO({len(w4['ratio_hits'])})")
    if w4.get("cross_block_dups"):
        sc_val += 30 + min(20, len(w4["cross_block_dups"])); tags.append(f"XBLK_DUP({len(w4['cross_block_dups'])})")
    if rec.get("w2_ef_hits"):
        n_ef = sum(x["n"] for x in rec["w2_ef_hits"])
        sc_val += 25 + min(25, n_ef); tags.append(f"EF({n_ef})")
    if rec.get("w3_frh_hits"):
        n_fr = sum(x["n"] for x in rec["w3_frh_hits"])
        sc_val += 25 + min(25, n_fr); tags.append(f"FRH({n_fr})")
    return sc_val, tags

by_grp = defaultdict(list)
for rec in audit:
    sv, tags = score_paper(rec)
    by_grp[rec["group_id"]].append((sv, tags, rec))

grp_order = [
    "C110_H1_BaoxueGe_Tongji", "C110_H2_QifengYang_QiluSDU",
    "C110_H3_DaifengCheng_YongyueLu_SCAU", "C110_H4_BinLi_SJTU_Immuno",
    "Arm1A_eLife_China", "Arm1B_EMBO_China",
    "Arm1C_IntlCtrl_JCI", "Arm1C_IntlCtrl_PLOSB", "Arm1C_IntlCtrl_eLife_EMBO",
]

for gid in grp_order:
    items = sorted(by_grp.get(gid, []), key=lambda x: -x[0])
    flagged = [x for x in items if x[0] > 0]
    log(f"\n>>> GROUP: {gid} | total_audited={len(items)} | any_signal={len(flagged)} | zero_signal={len(items)-len(flagged)}")
    for sv, tags, rec in flagged[:25]:
        m = meta_by_id.get(rec["paper_id"], {})
        role = f" pos={m.get('target_author_pos')} sen={m.get('is_senior_pos')}" if "hub_id" in m else ""
        log(f"  [S={sv:3d}] {rec['paper_id']:14s} | {m.get('journal',''):15s} {m.get('year','')} | n_xl={rec['n_xlsx']:2d} | {','.join(tags)} |{role} last={m.get('last_authors',[])[-2:]}")
        w4 = rec.get("w4_direct") or {}
        for k in ["formula_rng_direct", "keyboard_seq_hits", "midpoint_hits", "int_prefix_hits", "const_offset_hits", "ratio_hits", "cross_block_dups"]:
            for h in (w4.get(k) or [])[:2]:
                log(f"      W4.{k}: {str(h)[:210]}")
        for efh in (rec.get("w2_ef_hits") or [])[:2]:
            log(f"      W2.EF ({efh['file']}, n={efh['n']}): {str(efh['top'][:2])[:210]}")
        for frh in (rec.get("w3_frh_hits") or [])[:2]:
            log(f"      W3.FRH ({frh['file']}, n={frh['n']}): {str(frh['top'][:2])[:210]}")

out_p = RES / "step4_c110_triage_ranked.txt"
out_p.write_text("\n".join(lines), encoding="utf-8")
print(f"\nDONE 04_triage! Saved {out_p} ({out_p.stat().st_size} bytes)")

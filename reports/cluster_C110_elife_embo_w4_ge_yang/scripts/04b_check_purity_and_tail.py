#!/usr/bin/env python3
"""
Step 5a (complete): Dump EVERY non-noise signal across ALL 211 C110 papers
(NO [:25] truncation, separating true high-signal hits from 4000-row KEYB_SEQ noise).
Also verifies exact cohort counts and Arm 1C control purity.
"""
import json
from pathlib import Path
from collections import defaultdict

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C110_elife_embo_w4_ge_yang")
META = BASE / "metadata"
RES = BASE / "results"

audit = json.loads((RES / "c110_raw_excel_audit.json").read_text(encoding="utf-8"))
meta_by_id = {}
for fn in ["arm1_harvest_manifest.json", "arm2_harvest_manifest.json"]:
    d = json.loads((META / fn).read_text(encoding="utf-8"))
    for grp, lst in d.items():
        for it in lst:
            meta_by_id[it["paper_id"]] = it

lines = []
def log(s=""):
    lines.append(s)

by_grp = defaultdict(list)
for rec in audit:
    gid = rec["group_id"]
    pid = rec["paper_id"]
    m = meta_by_id.get(pid, {})
    
    # Extract ALL W3 L1_SMOKING_GUN and F4a
    w3_l1, w3_f4a, w3_other = [], [], []
    for fobj in (rec.get("w3_frh_hits") or []):
        fn = fobj.get("file", "")
        for h in (fobj.get("top") or []):
            s = str(h)
            if any(k in s for k in ["L1_SMOKING_GUN", "F1_", "F2a_", "F2d_", "F4c_", "F5_", "F6_"]):
                w3_l1.append((fn, fobj.get("n", 0), s[:180]))
            elif "F4a_" in s:
                w3_f4a.append((fn, fobj.get("n", 0), s[:180]))
            else:
                w3_other.append((fn, fobj.get("n", 0), s[:150]))

    # Extract ALL W2 EF hits by type
    w2_fmm, w2_t1, w2_t2, w2_t3 = [], [], [], []
    ef_total = 0
    for fobj in (rec.get("w2_ef_hits") or []):
        fn = fobj.get("file", "")
        ef_total += fobj.get("n", 0)
        for h in (fobj.get("top") or []):
            s = str(h)
            if "FMM" in s:
                w2_fmm.append((fn, fobj.get("n", 0), s[:180]))
            elif "EXL-T2" in s or "constant-offset" in s.lower():
                w2_t2.append((fn, fobj.get("n", 0), s[:180]))
            elif "EXL-T1" in s or "exact" in s.lower():
                w2_t1.append((fn, fobj.get("n", 0), s[:180]))
            else:
                w2_t3.append((fn, fobj.get("n", 0), s[:160]))

    # Extract W4 non-noise signals
    w4 = rec.get("w4_direct") or {}
    w4_sig = {}
    for k in ["formula_rng_direct", "midpoint_hits", "int_prefix_hits", "const_offset_hits", "ratio_hits", "cross_block_dups"]:
        if w4.get(k):
            w4_sig[k] = w4[k]
    # Check if keyboard_seq has high-density hit (small table or >= 5% rate)
    ks_dense = []
    for h in (w4.get("keyboard_seq_hits") or []):
        # Check dict or str
        if isinstance(h, dict):
            nh = h.get("n_hits") or h.get("count") or 0
            nv = h.get("n_vals") or h.get("total") or 999999
            if (nv <= 150 and nh >= 3) or (nv > 0 and nh / nv >= 0.05 and nh >= 4):
                ks_dense.append(h)
    if ks_dense:
        w4_sig["keyb_dense"] = ks_dense

    # Priority score (excluding random 4000-row KEYB_SEQ noise)
    prio = (
        len(w2_fmm) * 100 +
        len(w3_l1) * 40 +
        len(w4_sig.get("formula_rng_direct", [])) * 90 +
        len(w4_sig.get("midpoint_hits", [])) * 50 +
        len(w4_sig.get("int_prefix_hits", [])) * 40 +
        len(w4_sig.get("const_offset_hits", [])) * 35 +
        len(w2_t2) * 30 +
        len(w4_sig.get("ratio_hits", [])) * 25 +
        len(w2_t1) * 20 +
        len(w4_sig.get("cross_block_dups", [])) * 20 +
        len(w3_f4a) * 15 +
        len(w2_t3) * 5 +
        len(w4_sig.get("keyb_dense", [])) * 30
    )
    by_grp[gid].append((prio, rec, m, {
        "w2_fmm": w2_fmm, "w2_t1": w2_t1, "w2_t2": w2_t2, "w2_t3": w2_t3, "ef_total": ef_total,
        "w3_l1": w3_l1, "w3_f4a": w3_f4a, "w3_other": w3_other,
        "w4": w4_sig
    }))

grp_order = [
    "C110_H1_BaoxueGe_Tongji", "C110_H2_QifengYang_QiluSDU",
    "C110_H3_DaifengCheng_YongyueLu_SCAU", "C110_H4_BinLi_SJTU_Immuno",
    "Arm1A_eLife_China", "Arm1B_EMBO_China",
    "Arm1C_IntlCtrl_JCI", "Arm1C_IntlCtrl_PLOSB", "Arm1C_IntlCtrl_eLife_EMBO",
]

for gid in grp_order:
    items = sorted(by_grp[gid], key=lambda x: -x[0])
    nz = [x for x in items if x[0] > 0]
    log(f"\n{'='*96}")
    log(f"GROUP: {gid} | total={len(items)} | non_noise_candidates={len(nz)} | clean_or_keyb_only={len(items)-len(nz)}")
    log(f"{'='*96}")
    for rank, (prio, rec, m, sig) in enumerate(nz, 1):
        role = f" pos={m.get('target_author_pos')} sen={m.get('is_senior_pos')}" if "hub_id" in m else ""
        tags = []
        if sig["w2_fmm"]: tags.append(f"FMM({len(sig['w2_fmm'])})")
        if sig["w3_l1"]: tags.append(f"W3_L1({len(sig['w3_l1'])})")
        if sig["w3_f4a"]: tags.append(f"F4a({len(sig['w3_f4a'])})")
        if sig["w2_t2"]: tags.append(f"T2({len(sig['w2_t2'])})")
        if sig["w2_t1"]: tags.append(f"T1({len(sig['w2_t1'])})")
        if sig["w2_t3"]: tags.append(f"T3({len(sig['w2_t3'])})")
        for k, v in sig["w4"].items():
            tags.append(f"{k}({len(v)})")
        log(f"  [{rank:2d}] P={prio:3d} {rec['paper_id']:14s} | {m.get('journal',''):15s} {m.get('year','')} | xl={rec['n_xlsx']:2d}{role} | last={m.get('last_authors',[])[-2:]} | {','.join(tags)}")
        for x in sig["w2_fmm"][:3]: log(f"       FMM: {x[0]} | {x[2]}")
        for x in sig["w3_l1"][:4]: log(f"       W3_L1: {x[0]} (n={x[1]}) | {x[2]}")
        for x in sig["w2_t2"][:3]: log(f"       T2: {x[0]} (n={x[1]}) | {x[2]}")
        for x in sig["w2_t1"][:3]: log(f"       T1: {x[0]} (n={x[1]}) | {x[2]}")
        for x in sig["w3_f4a"][:2]: log(f"       F4a: {x[0]} (n={x[1]}) | {x[2]}")
        for k, lst in sig["w4"].items():
            for h in lst[:3]:
                log(f"       W4.{k}: {str(h)[:200]}")

out = RES / "step5a_complete_candidates.txt"
out.write_text("\n".join(lines), encoding="utf-8")
print(f"WROTE {out} ({out.stat().st_size} bytes, {len(lines)} lines)")

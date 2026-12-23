#!/usr/bin/env python3
import json
from collections import defaultdict
from pathlib import Path

W = Path(r"d:\coding\论文审查\reports\method_M11_tcm_clinical_netpharm\work")
cands = json.loads((W / "m11_candidates.json").read_text(encoding="utf-8"))
iclac = json.loads((W / "m11_iclac_hits.json").read_text(encoding="utf-8"))
cross = json.loads((W / "m11_cross_collisions.json").read_text(encoding="utf-8"))
live = json.loads((W / "live_status_map.json").read_text(encoding="utf-8"))
pp = json.loads((W / "m11_per_paper.json").read_text(encoding="utf-8"))
meta_by_pmc = {p["pmcid"]: p for p in pp}

out = []
def log(s=""):
    out.append(s)

log("=== LIVE STATUS FLAGS ===")
for pmc, st in live.items():
    if st.get("has_retraction") or st.get("has_erratum"):
        log(f"  {pmc} (PMID {st.get('pmid')}) ret={st.get('has_retraction')} err={st.get('has_erratum')} refs={st.get('erratum_refs')}")

log("\n=== 1. CLOSED-FORM RULE CANDIDATES (NON-CLONE) ===")
cf_by_pmc = defaultdict(list)
clone_by_pmc = defaultdict(list)
for f in cands["findings"]:
    if f["rule"] == "within_paper_row_clone":
        clone_by_pmc[f["pmcid"]].append(f)
    else:
        cf_by_pmc[f["pmcid"]].append(f)

log(f"Unique PMCIDs with closed-form rules: {len(cf_by_pmc)}")
for pmc, items in sorted(cf_by_pmc.items(), key=lambda x: (-len(x[1]), x[0])):
    m = meta_by_pmc.get(pmc, {})
    st = live.get(pmc, {})
    rules = sorted({i["rule"] + (":" + i.get("subtype","") if i.get("subtype") else "") for i in items})
    log(f"\n[{pmc}] PMID={m.get('pmid')} DOI={m.get('doi')} YR={m.get('pub_year')} ARM={m.get('arm')} INST={m.get('institution')} J={m.get('journal')} n={len(items)} err={st.get('has_erratum',False)}")
    log(f"  TITLE: {m.get('title','')[:140]}")
    log(f"  RULES: {rules}")
    for it in items[:6]:
        ev = {k: v for k, v in it.items() if k not in ("pmcid","pmid","doi","arm","institution","pub_year","journal","title","aff_text")}
        log(f"    -> {json.dumps(ev, ensure_ascii=False)[:360]}")
    if len(items) > 6:
        log(f"    ... (+{len(items)-6} more)")

log(f"\n=== 2. CROSS-PAPER MULTI-DECIMAL ROW COLLISIONS ({len(cross)}) ===")
for i, cc in enumerate(cross):
    log(f"\n[CC-{i+1}] hash={cc['sig_hash']} n_papers={cc['n_papers']} n_decs={cc['n_decs']} n_ge2dp={cc['n_ge2dp']} sig={cc['sig_str']}")
    for pr in cc["papers"]:
        m = meta_by_pmc.get(pr["pmcid"], {})
        log(f"    {pr['pmcid']} (PMID={m.get('pmid')}, {m.get('pub_year')}, {m.get('arm')}, {m.get('institution')}, {m.get('journal')[:35]}) | {pr['table']} | {pr['row_label'][:35]} | {pr['row_preview'][:120]}")

log(f"\n=== 3. WITHIN-PAPER ROW CLONE CANDIDATES (PMCIDs={len(clone_by_pmc)}) ===")
for pmc, items in sorted(clone_by_pmc.items(), key=lambda x: (-len(x[1]), x[0])):
    m = meta_by_pmc.get(pmc, {})
    log(f"\n[CLONE {pmc}] PMID={m.get('pmid')} YR={m.get('pub_year')} ARM={m.get('arm')} INST={m.get('institution')} J={m.get('journal')[:40]} n_pairs={len(items)}")
    log(f"  TITLE: {m.get('title','')[:130]}")
    for it in items[:4]:
        log(f"    A: {it['a_table']} | {it['a_row_label'][:30]} | {it['a_preview'][:90]}")
        log(f"    B: {it['b_table']} | {it['b_row_label'][:30]} | {it['b_preview'][:90]}")
        log(f"    sig={it['sig_str'][:90]}")

log(f"\n=== 4. ICLAC v14 HITS ({len(iclac)} raw rows) ===")
by_pmc_ic = defaultdict(list)
for h in iclac:
    by_pmc_ic[h["pmcid"]].append(h)
for pmc, items in sorted(by_pmc_ic.items()):
    m = meta_by_pmc.get(pmc, {})
    st = live.get(pmc, {})
    log(f"\n[ICLAC {pmc}] PMID={m.get('pmid')} DOI={m.get('doi')} YR={m.get('pub_year')} ARM={m.get('arm')} INST={m.get('institution')} J={m.get('journal')[:40]} err={st.get('has_erratum',False)}")
    log(f"  TITLE: {m.get('title','')[:130]}")
    for h in items:
        log(f"    line={h['cell_line']} match={h['matched_text']} contam={h['contaminant']} disclosed={h['disclosed']} ATCC={h['has_atcc_claim']} STR={h['has_str_claim']} FALSE_CLEAN={h['has_false_clean_iclac']}")
        log(f"    ctx: {h['context'][:220]}")

out_p = W / "dossier_m11_full.txt"
out_p.write_text("\n".join(out), encoding="utf-8")
print(f"WROTE {out_p} ({len(out)} lines)")
print(f"Closed-form PMCIDs={len(cf_by_pmc)} | Clone PMCIDs={len(clone_by_pmc)} | Cross-collisions={len(cross)} | ICLAC PMCIDs={len(by_pmc_ic)}")

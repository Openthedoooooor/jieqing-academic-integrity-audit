import json

base = r"d:\coding\论文审查\reports\cluster_C144_global_omics_c109r1"
stats = json.load(open(f"{base}\\c109_ring1_stats.json", encoding="utf-8"))
print("=== STATS ===")
print(json.dumps(stats["hub_stats"], indent=2, ensure_ascii=False))

cands = json.load(open(f"{base}\\c109_ring1_candidates.json", encoding="utf-8"))
print(f"\n=== CANDIDATE PAPERS: {len(cands)} ===")
for c in cands:
    high = [a for a in c["anomalies"] if a.get("severity_hint") == "HIGH"]
    med = [a for a in c["anomalies"] if a.get("severity_hint") != "HIGH"]
    print(f"\n[{c['hub_id']}] PMID={c['pmid']} {c['pmcid']} ({c['pub_year']}) {c['journal']} | role={c['author_role']} | pis={c['matched_pis']} | high={len(high)} med={len(med)} meta={len(c['meta_notes'])}")
    for a in high[:6]:
        extra = {k: v for k, v in a.items() if k not in ("detector", "wb", "sheet", "severity_hint")}
        print(f"   HIGH: {a['detector']} | {a['wb']}::{a['sheet']} | {extra}")
    for m in c["meta_notes"][:3]:
        print(f"   META: {m}")

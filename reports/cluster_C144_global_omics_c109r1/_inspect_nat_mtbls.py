import json
base = r"d:\coding\论文审查\reports\cluster_C144_global_omics_c109r1"
m = json.load(open(f"{base}\\mtbls_useu_100.json", encoding="utf-8"))
print("=== MTBLS US/EU SUMMARY ===")
print(json.dumps({k: m[k] for k in ("total_resolved_available", "summary_useu_100", "summary_top12_subset", "summary_other_useu_subset", "fisher_vs_c109_china")}, indent=2))

n = json.load(open(f"{base}\\c109_ring1_nature_results.json", encoding="utf-8"))
print("\n=== NATURE SD SUMMARY ===")
print(json.dumps(n["summary"], indent=2))
print(f"\n=== NATURE SD ANOMALY PAPERS ({len(n['hits'])}) ===")
for h in n["hits"]:
    print(f"\n[{h['hub_id']}] PMID={h['pmid']} DOI={h['doi']} ({h['pub_year']}) {h['journal']} wbs={h['wbs']} anoms={len(h['anoms'])}")
    for a in h["anoms"][:8]:
        print("  ", a)

import json

p = r"d:\coding\论文审查\reports\method_M19_global_blast_rct\work\blind_candidates_m19.json"
cands = json.load(open(p, encoding="utf-8"))
print("=== WRONG_TARGET_GENE_BOTH_FR (65) ===")
for c in cands:
    if c["defect_type"] == "WRONG_TARGET_GENE_BOTH_FR":
        print(f"{c['blind_id']} | {c['source_channel']} | sp={c['species']}/{c['paper_species']} | gene={c['gene_raw']!r} -> {c['gene_norm']!r} | {c['evidence']} | cap={c['caption'][:65]!r}")
print("\n=== CROSS_SPECIES_SWAP (50) ===")
for c in cands:
    if c["defect_type"] == "CROSS_SPECIES_SWAP":
        print(f"{c['blind_id']} | {c['source_channel']} | sp={c['species']}/{c['paper_species']} | gene={c['gene_raw']!r} -> {c['gene_norm']!r} | {c['evidence']} | cap={c['caption'][:65]!r}")

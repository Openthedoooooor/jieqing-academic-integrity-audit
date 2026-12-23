import json
from collections import Counter

p = r"d:\coding\论文审查\reports\method_M19_global_blast_rct\work\blind_candidates_m19.json"
cands = json.load(open(p, encoding="utf-8"))
print(f"Total blind candidates: {len(cands)}")
print("By defect_type:", Counter(c["defect_type"] for c in cands))
print("By source_channel:", Counter(c["source_channel"] for c in cands))
print("\n--- SAMPLE HIGH-CONFIDENCE (WRONG_TARGET / SAME_STRAND / NC / CROSS_SPECIES) ---")
for c in cands:
    if c["defect_type"] in ("NC_SCRAMBLE_HIJACK", "SAME_STRAND_PAIR", "WRONG_TARGET_GENE_RNAI", "CROSS_SPECIES_SWAP_RNAI"):
        print(f"{c['blind_id']} | {c['defect_type']} | {c['source_channel']} | sp={c['species']}/{c['paper_species']} | gene={c['gene_raw']!r} -> {c['gene_norm']!r} | {c['evidence']} | cap={c['caption'][:80]!r}")

print("\n--- ALL SAME_STRAND_IDENTICAL_FR (39) ---")
for c in cands:
    if c["defect_type"] == "SAME_STRAND_IDENTICAL_FR":
        print(f"{c['blind_id']} | {c['source_channel']} | gene={c['gene_raw']!r} | len={len(c['fwd_seq'])} | seq={c['fwd_seq']} | cap={c['caption'][:70]!r}")

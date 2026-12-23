import json

data = json.load(open(r"d:\coding\论文审查\reports\method_M19_global_blast_rct\work\blind_raw_evidence_m19.json", encoding="utf-8"))

def show_group(title, types):
    print(f"\n================ {title} ================")
    for d in data:
        if d["defect_type"] in types:
            print(f"[{d['blind_id']}] {d['defect_type']} | gene={d['gene_raw']!r} | sp_claim={d['species_claimed']} | sp_cnt={d['species_counts']}")
            print(f"  EV: {d['evidence']}")
            for r in d["raw_rows"][:2]:
                print(f"  RAW: {r[:210]}")

show_group("A. NC_HIJACK / SAME_STRAND_PAIR / RNAI", {"NC_SCRAMBLE_HIJACK", "SAME_STRAND_PAIR", "WRONG_TARGET_GENE_RNAI", "CROSS_SPECIES_SWAP_RNAI"})
show_group("B. SAME_STRAND_IDENTICAL_FR (12)", {"SAME_STRAND_IDENTICAL_FR"})
show_group("C. WRONG_TARGET_GENE_BOTH_FR (20)", {"WRONG_TARGET_GENE_BOTH_FR"})

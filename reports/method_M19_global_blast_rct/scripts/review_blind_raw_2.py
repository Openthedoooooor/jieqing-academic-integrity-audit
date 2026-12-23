import json

data = json.load(open(r"d:\coding\论文审查\reports\method_M19_global_blast_rct\work\blind_raw_evidence_m19.json", encoding="utf-8"))

ids_check = {"M19-B0003", "M19-B0010", "M19-B0017", "M19-B0020", "M19-B0035", "M19-B0045", "M19-B0102", "M19-B0158", "M19-B0179", "M19-B0197", "M19-B0004", "M19-B0139"}
print("=== TRUNCATED & DUPLICATE NON-BINDING CHECK ===")
for d in data:
    if d["blind_id"] in ids_check:
        print(f"[{d['blind_id']}] {d['defect_type']} | gene={d['gene_raw']!r} | sp_claim={d['species_claimed']} | sp_cnt={d['species_counts']}")
        print(f"  EV: {d['evidence']}")
        for r in d["raw_rows"][:3]:
            print(f"  RAW: {r[:220]}")

print("\n=== HIGH-CONFIDENCE CROSS_SPECIES_SWAP (single-species paper: human>=5 & mouse==0, OR mouse>=5 & human==0!) ===")
for d in data:
    if d["defect_type"] == "CROSS_SPECIES_SWAP":
        sc = d["species_counts"]
        if isinstance(sc, dict):
            h, m = sc.get("human", 0), sc.get("mouse", 0)
            # Only show unambiguous pure-species papers!
            if (h >= 5 and m == 0) or (m >= 5 and h == 0):
                print(f"[{d['blind_id']}] claim={d['species_claimed']} | sp_cnt=H:{h}/M:{m}/R:{sc.get('rat',0)} | gene={d['gene_raw']!r} | {d['evidence']}")
                for r in d["raw_rows"][:1]:
                    print(f"  RAW: {r[:190]}")

import json
for pmc in ["PMC12552549", "PMC11614886", "PMC11390108", "PMC5438171", "PMC5158319"]:
    j = json.load(open(f"/tmp/phase3_seq_bench/results/{pmc}_seq_reagent.json"))
    fs = j["findings"]
    print(f"=== {pmc} (n={len(fs)}) ===")
    for f in fs:
        te = f["technical_evidence"]
        print(" ", f["tier"], f["category"], "seq=", te.get("sequence_dna"), "claimed=", te.get("claimed_gene"), "raw=", te.get("claimed_gene_raw"), "topH=", te.get("top_human_genes", [])[:2], "topM=", te.get("top_mouse_genes", [])[:2], "| ctx=", repr(str(te.get("context_snippet", ""))[:130]))

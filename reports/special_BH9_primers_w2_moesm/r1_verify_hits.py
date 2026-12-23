import json, collections

def dump_hits(tsv_path, qids, label):
    print("="*70)
    print(f"EXACT BLAST ALIGNMENTS: {label}")
    print("="*70)
    by_q = collections.defaultdict(list)
    for line in open(tsv_path):
        p = line.rstrip("\n").split("\t")
        if p[0] in qids:
            by_q[p[0]].append(p)
    for q in qids:
        hits = by_q.get(q, [])
        print(f"--- {q} (total hits={len(hits)}) ---")
        for h in hits[:8]:
            print(f"  {h[1]:18s} pid={h[2]:>6s}% len={h[3]}/{h[12]} mm={h[4]} gap={h[5]} q={h[6]}-{h[7]} s={h[8]}-{h[9]} {h[13]:5s} | {h[14][:95]}")

dump_hits("/home/auditor/audit_BH9_primers_w2_moesm/armB_wave2.blast.tsv", ["q20","q21","q22","q23","q24","q25","q26","q27"], "Cancer Cell 2016 Cxcl1/2/5/12")
dump_hits("/home/auditor/audit_BH9_primers_w2_moesm/armA_wave1.blast.tsv", ["q323","q324","q329","q330","q315","q316","q65","q66","q50","q51","q52","q53","q198","q199"], "Wave-1 High-Signal Candidates")

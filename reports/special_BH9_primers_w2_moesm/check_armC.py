import csv
p = r"d:\coding\论文审查\reports\special_BH9_primers_w2_moesm\armC_moesm_mismatches.csv"
rows = list(csv.DictReader(open(p, encoding="utf-8")))
print("Total rows:", len(rows))
by_p = {}
for r in rows:
    by_p.setdefault(str(r["page"]), []).append(r)
print("Pages:", {k: len(v) for k, v in by_p.items()})
for pg, rlist in sorted(by_p.items(), key=lambda x: int(x[0])):
    if pg == "19":
        continue
    print(f"=== PAGE {pg} ({len(rlist)} rows) ===")
    for r in rlist:
        print(f"  {r['qid']} | {r['seq'][:30]} | {r['top_genes']} | {r['ctx'][:90]}")

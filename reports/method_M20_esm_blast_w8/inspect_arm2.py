import json
from collections import Counter

s = json.load(open(r"d:\coding\论文审查\reports\method_M20_esm_blast_w8\arm2_summary.json", encoding="utf-8"))
c = json.load(open(r"d:\coding\论文审查\reports\method_M20_esm_blast_w8\arm2_candidates.json", encoding="utf-8"))

print("=== ARM 2 LAB SUMMARY ===")
tot_dis = tot_url = tot_exc = tot_wb = tot_cp = 0
for lab in s:
    papers = lab["papers"]
    with_urls = sum(1 for p in papers if p["supp_urls"])
    tot_dis += lab["verified_oa_papers_disambiguated"]
    tot_url += with_urls
    tot_exc += lab["papers_with_excel_source_data"]
    tot_wb += lab["total_workbooks_scanned"]
    tot_cp += lab["papers_with_candidate_anomalies"]
    print(f"{lab['lab_id']:24s} disambig={lab['verified_oa_papers_disambiguated']:2d} with_urls={with_urls:2d} excel={lab['papers_with_excel_source_data']:2d} wbs={lab['total_workbooks_scanned']:2d} cand_papers={lab['papers_with_candidate_anomalies']:2d}")
    for p in papers:
        if p["workbooks_scanned"] > 0 or p["supp_urls"]:
            print(f"   {p['pmcid']} ({p['year']}, {p['journal'][:28]}): wbs={p['workbooks_scanned']} urls={len(p['supp_urls'])} doi={p['doi']}")
print(f"TOTAL: disambig={tot_dis} with_urls={tot_url} excel={tot_exc} wbs={tot_wb} cand_papers={tot_cp}")

print("\n=== CANDIDATE COUNTS BY PAPER & DETECTOR ===")
cnt = Counter((x["pmcid"], x["detector"]) for x in c)
for k, v in sorted(cnt.items()):
    print(f"  {k[0]} | {k[1]:28s} : {v}")

print("\n=== SAMPLE CANDIDATES BY DETECTOR ===")
for det in ["HARDCODED_FORMULA_OFFSET", "SUSPICIOUS_COMMENT", "AI_METADATA_CORE", "TAIL_LOCKED_OFFSET_PAIR", "CONST_RATIO_PAIR_ZERO_F", "CONST_DECIMAL_DIFF_ZERO_F", "EXACT_COL_CLONE"]:
    hits = [x for x in c if x["detector"] == det]
    print(f"\n--- {det} ({len(hits)}) ---")
    for h in hits[:8]:
        print(f"  {h['pmcid']} | {h['wb'][:50]} | {h.get('sheet','')} | {h['detail'][:120]}")

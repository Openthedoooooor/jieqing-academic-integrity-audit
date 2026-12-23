import json, re
from collections import defaultdict

m = json.load(open(r"d:\coding\论文审查\reports\special_BH2_mentors_tongji_lineage\harvest_manifest_bh2.json", "r", encoding="utf-8"))
f = json.load(open(r"d:\coding\论文审查\reports\special_BH2_mentors_tongji_lineage\forensic_results_pass1.json", "r", encoding="utf-8"))

by_pmid = {p["pmid"]: p for p in m["papers"]}

print("=== HUB SUMMARY (BEFORE TOPUP) ===")
for hid, h in m["hubs"].items():
    print(f"  {hid:20s} | screened={h['new_unique_screened']:3d} (WBH={h['with_bo_huang']:2d}, NO_BH={h['without_bo_huang']:2d}) | XML={h['xml_count']:2d} | XL_p={h['excel_papers']:2d} | WBs={h['wb_count']:3d} | errata={h['hub_errata_count']:2d}")

print("\n=== FLAGGED PAPERS IN CLEAN MANIFEST ONLY ===")
flagged_by_pmid = defaultdict(list)
for wb in f["flagged_wbs"]:
    mm = re.search(r"/xlsx/([^/]+)/(\d+)/", wb["path"])
    if not mm:
        continue
    flagged_by_pmid[mm.group(2)].append(wb)

for pmid, wbs in sorted(flagged_by_pmid.items()):
    if pmid not in by_pmid:
        print(f"  [PURGED LEFTOVER/NOT-IN-MANIFEST] PMID {pmid} ({len(wbs)} wbs)")
        continue
    rec = by_pmid[pmid]
    dets = defaultdict(int)
    for wb in wbs:
        for h in wb.get("hits", []):
            dets[h["detector"]] += 1
    print(f"  PMID {pmid} | {rec['hub_id']:16s} | WBH={str(rec['with_bo_huang']):5s} | {rec['year']} {rec['journal']:<22s} | {rec['author_role']:<22s} | {rec['doi']} | {dict(dets)}")

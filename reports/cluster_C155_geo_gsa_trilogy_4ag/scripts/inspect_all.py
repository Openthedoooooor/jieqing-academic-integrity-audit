import json
from collections import Counter

d2 = json.load(open(r"d:\coding\论文审查\reports\cluster_C155_geo_gsa_trilogy_4ag\data\arm2_audit_results.json", encoding="utf-8"))
print("=== ARM 2 SUMMARY ===")
for u in ["FAFU", "YZU", "SDAU", "AHAU"]:
    sub = [x for x in d2 if x["uni_id"] == u]
    ex_p = [x for x in sub if x["workbooks_parsed"] > 0]
    wbs = sum(x["workbooks_parsed"] for x in sub)
    al = [x for x in sub if x["wb_alerts"]]
    ic1 = [x for x in sub if x["iclac_t1_hits"]]
    ic2 = [x for x in sub if x["iclac_t2_hits"]]
    ma = [x for x in sub if x["math_alerts"]]
    print(f"{u}: papers={len(sub)} excel_papers={len(ex_p)} wbs={wbs} wb_alert_papers={len(al)} iclac_t1={len(ic1)} iclac_t2={len(ic2)} math_alert_papers={len(ma)}")

print("\n=== ALL ARM 2 WB ALERTS ===")
for x in d2:
    if x["wb_alerts"]:
        print(f"\n[{x['uni_id']}] PMID={x['pmid']} {x['pmcid']} DOI={x['doi']} ({x['year']}) {x['journal']} PI={x['pi_name']}")
        print(f"  title: {x['title'][:120]}")
        for a in x["wb_alerts"]:
            print("  ALERT:", a)

print("\n=== ALL ARM 2 MATH ALERTS ===")
for x in d2:
    if x["math_alerts"]:
        print(f"[{x['uni_id']}] PMID={x['pmid']} ({x['year']}) {x['journal']} PI={x['pi_name']}")
        for m in x["math_alerts"][:3]:
            print("  MATH:", m)

d1 = json.load(open(r"d:\coding\论文审查\reports\cluster_C155_geo_gsa_trilogy_4ag\data\arm1_geo_rct.json", encoding="utf-8"))
print("\n=== ARM 1A GEO NON-PUBLIC PAPERS ===")
for reg in ["china", "useu"]:
    print(f"\n--- {reg.upper()} stats: {d1[reg]['stats']} ---")
    yrs = Counter(p["year"] for p in d1[reg]["papers"])
    print("  By year:", dict(sorted(yrs.items())))
    for p in d1[reg]["papers"]:
        if p["paper_status"] != "PUBLIC":
            print(f"  [{reg.upper()}] PMID={p['pmid']} {p['pmcid']} DOI={p['doi']} ({p['year']}, {p['pub_date']}) {p['journal']} PI={p['pi_name']} status={p['paper_status']} mirrors={p['mirrors']}")
            for a in p["acc_results"]:
                if a["status"] != "PUBLIC":
                    print("    ACC:", a)

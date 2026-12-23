import json
from collections import Counter

path = r"d:\coding\论文审查\reports\cluster_C158_c147r1_cqu_nwpu_csubasic\scan_candidates.json"
data = json.load(open(path, encoding="utf-8"))
print(f"Total papers: {len(data)}")
by_hub = Counter()
by_hub_xml = Counter()
by_hub_xp = Counter()
by_hub_xf = Counter()
for r in data:
    h = r["hub_id"]
    by_hub[h] += 1
    if r.get("has_xml"): by_hub_xml[h] += 1
    if r.get("n_excel", 0) > 0: by_hub_xp[h] += 1
    by_hub_xf[h] += r.get("n_excel", 0)
for h in sorted(by_hub):
    print(f"  {h}: total={by_hub[h]}, xml={by_hub_xml[h]}, excel_papers={by_hub_xp[h]}, excel_files={by_hub_xf[h]}")

print("\n=== ALL FLAGGED PAPERS ===")
for r in data:
    ex = r.get("excel_findings", [])
    cf = r.get("xml_closedform_findings", [])
    ic = r.get("iclac_hits", [])
    if ex or cf or ic:
        print(f"\n[{r['hub_id']}] PMID={r['pmid']} PMCID={r['pmcid']} DOI={r['doi']} | {r['journal']} ({r['pub_year']}) | PI={r['pi_name']} | role={r['author_role']} | xls={r['n_excel']} | ex={len(ex)} cf={len(cf)} ic={len(ic)}")
        for f in ex[:10]:
            print(f"  [EX {f.get('severity_hint')}] {f.get('detector')} :: {f.get('file')} :: {f.get('sheet')} :: {str(f.get('detail'))[:300]}")
        if len(ex) > 10:
            print(f"  ... +{len(ex)-10} more excel findings")
        for f in cf:
            print(f"  [CF] {str(f)[:350]}")
        for f in ic:
            print(f"  [IC] {str(f)[:350]}")

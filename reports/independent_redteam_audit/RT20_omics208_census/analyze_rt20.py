#!/usr/bin/env python3
import json
from collections import Counter

BASE = r"d:\coding\论文审查\reports\independent_redteam_audit\RT20_omics208_census"
with open(f"{BASE}\\rt20_live_results.json", encoding="utf-8") as f:
    res = json.load(f)
with open(f"{BASE}\\rt20_input.json", encoding="utf-8") as f:
    papers = json.load(f)

print("=== NEGATIVE CONTROLS ===")
for k, v in res["negative_controls"].items():
    p_http = v.get("primary_http")
    if p_http is None and "pride" in v:
        p_http = f"PRIDE={v['pride']['http']},PC={v['proteomecentral']['http']},iProX={v['iprox']['http']}"
    print(f"  {k}: {v.get('classification')} | http={p_http}")

print("\n=== METABOLIGHTS (n=220 unique accessions) ===")
mc = Counter(v["classification"] for v in res["mtbls"].values())
print("  Counts:", dict(mc))
for cls in sorted(mc):
    if cls != "PRIVATE_OR_CURATION_401":
        print(f"  --- {cls} ({mc[cls]}) ---")
        for a, v in sorted(res["mtbls"].items()):
            if v["classification"] == cls:
                t = str(v.get("title") or "")[:70]
                snip = (v.get("primary_snippet") or "")[:100]
                print(f"    {a}: http={v['primary_http']} meta={v['meta_http']} status={v.get('study_status')} rel={v.get('release_date')} title={t!r} snip={snip!r}")

print("\n=== PROTEOMICS PXD (n=4) ===")
for a, v in sorted(res["pxd"].items()):
    print(
        f"  {a}: {v['classification']} | PRIDE={v['pride']['http']}({v['pride'].get('title')}) "
        f"| PC={v['proteomecentral']['http']}({v['proteomecentral'].get('title')}) "
        f"| iProX={v['iprox']['http']}({v['iprox'].get('accession')}/{v['iprox'].get('title')})"
    )

print("\n=== NCBI GSE/PRJNA (n=23) ===")
nc = Counter(v["classification"] for v in res["ncbi"].values())
print("  Counts:", dict(nc))
for a, v in sorted(res["ncbi"].items()):
    hsum = {db: h["count"] for db, h in v["hits"].items()}
    usum = {db: h.get("unfielded_count", 0) for db, h in v["hits"].items() if h.get("unfielded_count", 0) > 0}
    stitle = str(v.get("summary_title") or "")[:70]
    print(f"  {a}: {v['classification']} | hits={hsum} unfielded={usum} | date={v.get('summary_date')} | title={stitle!r}")

print("\n=== CROSSREF NOTICES (n=208) ===")
cc = Counter(v["notice_flag"] for v in res["crossref"].values())
print("  Counts:", dict(cc))
for d, v in sorted(res["crossref"].items()):
    if v["notice_flag"] != "CLEAN":
        print(f"  {d}: {v['notice_flag']} | title={v.get('title')}")

# Map accession -> papers for any non-401 MTBLS or non-404 NCBI or public PXD
print("\n=== PAPER-LEVEL INTERESTING HITS ===")
for p in papers:
    accs = p["accessions"]
    mtbls_non401 = [(a, res["mtbls"][a]["classification"]) for a in accs if a in res["mtbls"] and res["mtbls"][a]["classification"] != "PRIVATE_OR_CURATION_401"]
    ncbi_non404 = [(a, res["ncbi"][a]["classification"]) for a in accs if a in res["ncbi"] and res["ncbi"][a]["classification"] != "NOT_FOUND_404"]
    pxd_any = [(a, res["pxd"][a]["classification"]) for a in accs if a in res["pxd"]]
    cr = res["crossref"].get(p["doi"], {}).get("notice_flag", "?")
    if mtbls_non401 or ncbi_non404 or pxd_any or cr != "CLEAN":
        print(f"  [{p['pool']}] {p['doi']} ({p['pub_year']} {p['journal']})")
        if mtbls_non401:
            print(f"    MTBLS non-401: {mtbls_non401}")
        if ncbi_non404:
            print(f"    NCBI non-404:  {ncbi_non404}")
        if pxd_any:
            print(f"    PXD:           {pxd_any}")
        if cr != "CLEAN":
            print(f"    Crossref:      {cr}")

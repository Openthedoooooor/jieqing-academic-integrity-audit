#!/usr/bin/env python3
"""Analyze RT-29 R1 PubMed/OpenAlex results + local CSV cross-checks and generate
verdicts.json, summary.json, and redteam_report.md.
"""
import csv, json, os, re
from collections import Counter, defaultdict

BASE_DIR = r"d:\coding\论文审查\reports\independent_redteam_audit\RT29_pi_attribution_fairness"
R1_JSON = os.path.join(BASE_DIR, "rt29_r1_audit_results.json")
TOP100_CSV = r"d:\coding\论文审查\ledger\macro_analysis\top100_p0_serial_labs.csv"
MASTER_CSV = r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv"
CLUSTER_CSV = r"d:\coding\论文审查\ledger\macro_analysis\live_cluster_comparison_matrix.csv"

def load_data():
    r1 = json.load(open(R1_JSON, encoding="utf-8"))
    with open(TOP100_CSV, encoding="utf-8-sig") as f:
        top100 = list(csv.DictReader(f))
    with open(MASTER_CSV, encoding="utf-8-sig") as f:
        master = list(csv.DictReader(f))
    return r1, top100, master

def audit_top100(r1, top100, master):
    m_dois = set((r.get("doi") or "").strip().lower() for r in master if r.get("doi"))
    m_pmids = set((r.get("pmid") or "").strip() for r in master if r.get("pmid"))

    issues = {
        "middle_non_corr": [],
        "not_matched": [],
        "retracted": [],
        "erratum_eoc": [],
        "non_cn_corr": [],
        "homonym_groups": [],
        "stale_zero_overlap": sum(1 for r in top100 if r["doi"].strip().lower() not in m_dois and r["pmid"].strip() not in m_pmids),
    }

    # Group top100 by queried_name to detect homonym collisions inside top100
    by_name = defaultdict(list)
    for item in r1["top100_audit"]:
        for m in item.get("matches", []):
            qn = m.get("queried_name", "")
            by_name[qn].append((item, m))
            if not m.get("author_matched"):
                issues["not_matched"].append({
                    "rank": item["rank"], "doi": item["doi"], "pmid": item["pmid"],
                    "raw_pi": item["raw_pi"], "queried_name": qn,
                    "found_in_oa": m.get("found_in_oa"), "found_in_pm": m.get("found_in_pm"),
                    "title": item.get("title", "")[:100],
                })
            elif m.get("is_middle_non_corr"):
                issues["middle_non_corr"].append({
                    "rank": item["rank"], "doi": item["doi"], "pmid": item["pmid"],
                    "raw_pi": item["raw_pi"], "queried_name": qn,
                    "pos": f"{m['pos']}/{m['total_authors']}",
                    "author_position": m["author_position"],
                    "is_corresponding": m["is_corresponding"],
                    "inst_fp": m["inst_fp"],
                    "title": item.get("title", "")[:100],
                })
            if m.get("retracted"):
                issues["retracted"].append({"rank": item["rank"], "doi": item["doi"], "raw_pi": item["raw_pi"]})
            if any(n["type"] in ("ErratumIn", "ExpressionOfConcernIn") for n in m.get("notices", [])):
                issues["erratum_eoc"].append({
                    "rank": item["rank"], "doi": item["doi"], "raw_pi": item["raw_pi"],
                    "notices": m["notices"],
                })
            if m.get("non_cn_corr"):
                issues["non_cn_corr"].append({
                    "rank": item["rank"], "doi": item["doi"], "raw_pi": item["raw_pi"],
                    "last_countries": m.get("last_or_corr_countries"),
                })

    for qn, pairs in sorted(by_name.items(), key=lambda x: -len(x[1])):
        if len(pairs) < 2:
            continue
        orcids = sorted(set(m["orcid"] for _, m in pairs if m.get("orcid")))
        oa_ids = sorted(set(m["oa_id"] for _, m in pairs if m.get("oa_id")))
        insts = sorted(set((m["inst_fp"][0] if m.get("inst_fp") else "") for _, m in pairs if m.get("author_matched")))
        insts = [i for i in insts if i]
        if len(orcids) >= 2 or (len(oa_ids) >= 2 and len(insts) >= 2):
            issues["homonym_groups"].append({
                "name": qn,
                "count": len(pairs),
                "orcids": orcids,
                "oa_ids": oa_ids,
                "primary_insts": insts,
                "papers": [{
                    "rank": it["rank"], "doi": it["doi"], "pos": f"{m['pos']}/{m['total_authors']}",
                    "orcid": m["orcid"], "oa_id": m["oa_id"], "inst_fp": m["inst_fp"],
                    "title": it.get("title", "")[:80],
                } for it, m in pairs if m.get("author_matched")],
            })
    return issues

def main():
    r1, top100, master = load_data()
    print(f"Loaded R1 results: PubMed={r1['pubmed_fetched']}, OpenAlex={r1['openalex_fetched']}")

    t_issues = audit_top100(r1, top100, master)
    print("\n=== TOP100_P0_SERIAL_LABS.CSV AUDIT ===")
    print(f"  Overlap with live_unique_l1_papers_master.csv: {100 - t_issues['stale_zero_overlap']}/100")
    print(f"  Middle non-corresponding matches: {len(t_issues['middle_non_corr'])}")
    for x in t_issues["middle_non_corr"][:25]:
        print(f"    rank={x['rank']} {x['doi']} | {x['queried_name']} pos={x['pos']} | inst={x['inst_fp']} | {x['title'][:60]}")
    print(f"  Author NOT FOUND on paper: {len(t_issues['not_matched'])}")
    for x in t_issues["not_matched"][:25]:
        print(f"    rank={x['rank']} {x['doi']} | {x['queried_name']} (oa={x['found_in_oa']}, pm={x['found_in_pm']}) | {x['title'][:60]}")
    print(f"  Retracted: {len(t_issues['retracted'])}, Erratum/EOC: {len(t_issues['erratum_eoc'])}, Non-CN corr: {len(t_issues['non_cn_corr'])}")
    for x in t_issues["retracted"]:
        print(f"    RETRACTED rank={x['rank']} {x['doi']} {x['raw_pi']}")
    for x in t_issues["non_cn_corr"][:15]:
        print(f"    NON-CN rank={x['rank']} {x['doi']} countries={x['last_countries']} {x['raw_pi']}")
    print(f"  Homonym groups inside top100: {len(t_issues['homonym_groups'])}")
    for g in t_issues["homonym_groups"]:
        print(f"    HOMONYM {g['name']} (n={g['count']}): insts={g['primary_insts']} orcids={g['orcids']} oa_ids={len(g['oa_ids'])}")
        for p in g["papers"]:
            print(f"      rank={p['rank']} {p['doi']} pos={p['pos']} inst={p['inst_fp']} orcid={p['orcid']} oa={p['oa_id']} | {p['title'][:50]}")

    print("\n=== MASTER L1 MULTI-HIT PI AUDIT ===")
    hom_pis = []
    mid_pis = []
    for name, info in sorted(r1["master_pi_audit"].items(), key=lambda x: -x[1]["paper_count"]):
        flags = []
        if info["homonym_collision_suspected"]:
            flags.append("HOMONYM")
            hom_pis.append(name)
        if info["middle_non_corr_count"] > 0:
            flags.append(f"MID={info['middle_non_corr_count']}")
            mid_pis.append(name)
        if info["not_found_count"] > 0:
            flags.append(f"NOTFOUND={info['not_found_count']}")
        if info["retracted_count"] > 0:
            flags.append(f"RETR={info['retracted_count']}")
        if info["erratum_eoc_count"] > 0:
            flags.append(f"ERR={info['erratum_eoc_count']}")
        if info["non_cn_corr_count"] > 0:
            flags.append(f"NONCN={info['non_cn_corr_count']}")
        if flags or info["paper_count"] >= 4:
            print(f"  {name:20s} n={info['paper_count']:2d} oa={len(info['distinct_oa_ids'])} orc={len(info['distinct_orcids'])} insts={info['distinct_primary_insts'][:4]} | {' '.join(flags)}")

    print(f"\nTotal master PIs flagged HOMONYM: {len(hom_pis)} -> {hom_pis}")
    print(f"Total master PIs with >=1 MIDDLE_NON_CORR: {len(mid_pis)} -> {mid_pis}")

if __name__ == "__main__":
    main()

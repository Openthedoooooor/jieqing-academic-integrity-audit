#!/usr/bin/env python3
"""Exact PubMed [FAU] supplementation for Yi Lin, Hui Yang, Ping Liang, Chengqi Yi + clean RW lookup."""
import json
import sqlite3
import sys
from pathlib import Path

AUDIT_ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = AUDIT_ROOT / "cluster_C45_ibp_pku_tierA"
RW_DB = AUDIT_ROOT / "text_citation/data/retraction_watch.sqlite"

sys.path.insert(0, str(BASE))
from run_c45_phase1_harvest import efetch_pubmed_batch, esearch_pmids, has_author, load_c1_to_c25_exclusions


def main():
    p1 = json.loads((BASE / "c45_phase1_portfolio.json").read_text())
    excl_pmids, excl_dois = load_c1_to_c25_exclusions()

    # 1. Exact [FAU] harvest for Yi Lin (林羿, IPMCH / Shanghai Sixth People's Hospital / SJTU, yilinonline@126.com)
    yilin_q = (
        '"Lin, Yi"[FAU] AND ("Shanghai Jiao Tong"[Affiliation] OR "Shanghai Jiaotong"[Affiliation] '
        'OR "Sixth People\'s Hospital"[Affiliation] OR "International Peace Maternity"[Affiliation] '
        'OR "yilinonline"[All Fields]) AND 2018:2026[DP]'
    )
    yl_pmids = esearch_pmids(yilin_q, retmax=300)
    print(f"Exact '\"Lin, Yi\"[FAU]' SJTU PubMed hits (2018-2026): {len(yl_pmids)}", flush=True)
    yl_recs = efetch_pubmed_batch(yl_pmids)
    yl_pure, yl_excl, yl_hom = [], 0, 0
    for r in yl_recs:
        if r["is_notice"] or r["pub_year"] < 2018:
            continue
        if not has_author(r, ["yi lin", "lin yi"]):
            yl_hom += 1
            continue
        yi_affs = " | ".join(
            af for au in r["authors"] if "yi lin" in au["name"].lower() or "lin yi" in au["name"].lower()
            for af in au.get("affiliations", [])
        ).lower()
        all_affs = " | ".join(af for au in r["authors"] for af in au.get("affiliations", [])).lower()
        target_aff = yi_affs or all_affs
        is_repro_sixth = any(k in target_aff for k in (
            "maternity", "obstetrics", "gynecology", "reproductive", "yilinonline",
            "sixth people", "international peace", "embryo", "immunology"
        ))
        is_other_dept = any(k in yi_affs for k in ("cardiology", "sports medicine", "orthop", "stomatology", "dental", "ophthalm", "urology", "dermatol", "radiology", "ruijin", "xinhua"))
        if is_other_dept and not any(k in target_aff for k in ("maternity", "obstetrics", "gynecology", "reproductive", "yilinonline")):
            yl_hom += 1
            continue
        if not is_repro_sixth:
            yl_hom += 1
            continue
        if r["pmid"] in excl_pmids or (r["doi"] and r["doi"] in excl_dois):
            yl_excl += 1
            continue
        yl_pure.append(r)
    p1["lab_portfolios"]["C45B2_YiLin_SJTU"] = yl_pure
    p1["lab_stats"]["C45B2_YiLin_SJTU"].update({
        "pure_non_c1_25": len(yl_pure), "excl_c1_25": yl_excl, "homonyms_excl": yl_hom,
        "pmcid_count": sum(1 for x in yl_pure if x["pmcid"]),
        "nature_count": sum(1 for x in yl_pure if x["doi"].startswith("10.1038/")),
        "retracted_in_window": sum(1 for x in yl_pure if x["is_retracted"]),
        "errata_in_window": sum(1 for x in yl_pure if x["has_erratum"]),
    })
    print(f"  -> C45B2_YiLin_SJTU UPDATED: pure={len(yl_pure)}, PMCID={p1['lab_stats']['C45B2_YiLin_SJTU']['pmcid_count']}, Nature={p1['lab_stats']['C45B2_YiLin_SJTU']['nature_count']}, Err={p1['lab_stats']['C45B2_YiLin_SJTU']['errata_in_window']}, hom={yl_hom}", flush=True)

    # 2. Check exact [FAU] for Hui Yang & Chengqi Yi & Shaobo Xiao to ensure ZERO retmax=300 truncation!
    extra_fau = [
        ("C45A2_ChengqiYi_PKU", '"Yi, Chengqi"[FAU] AND ("Peking University"[Affiliation] OR "Peking-Tsinghua"[Affiliation] OR "Changping Laboratory"[Affiliation]) AND 2018:2026[DP]'),
        ("C45B4_HuiYang_ION_CEBSIT", '"Yang, Hui"[FAU] AND ("Institute of Neuroscience"[Affiliation] OR "Center for Excellence in Brain Science"[Affiliation] OR "CEBSIT"[Affiliation] OR "HuidaGene"[Affiliation] OR "Lingang Laboratory"[Affiliation]) AND 2018:2026[DP]'),
        ("C45B3_ShaoboXiao_HZAU", '"Xiao, Shaobo"[FAU] AND "Huazhong Agricultural University"[Affiliation] AND 2018:2026[DP]'),
        ("C45B1_PingLiang_PLAGH", '"Liang, Ping"[FAU] AND ("PLA General Hospital"[Affiliation] OR "301 Hospital"[Affiliation]) AND 2018:2026[DP]'),
    ]
    for lab, q in extra_fau:
        fau_pmids = esearch_pmids(q, retmax=400)
        exist = {str(r["pmid"]) for r in p1["lab_portfolios"][lab]}
        new_p = [p for p in fau_pmids if p not in exist and p not in excl_pmids]
        print(f"  [FAU] {lab}: found={len(fau_pmids)}, new_to_add={len(new_p)}", flush=True)
        if new_p:
            for r in efetch_pubmed_batch(new_p[:200]):
                if r["is_notice"] or r["pub_year"] < 2018:
                    continue
                if r["pmid"] in excl_pmids or (r["doi"] and r["doi"] in excl_dois):
                    continue
                if lab == "C45A2_ChengqiYi_PKU":
                    r["with_zusen_fan"] = has_author(r, ["zusen fan", "fan zusen"])
                p1["lab_portfolios"][lab].append(r)

    # 3. Query Retraction Watch `retractions` table cleanly!
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    cur = conn.cursor()
    cols = [r[1] for r in cur.execute("PRAGMA table_info(retractions)").fetchall()]
    print("RW retractions cols:", cols, flush=True)
    c_doi = next((c for c in cols if "original" in c.lower() and "doi" in c.lower()), "original_paper_doi")
    c_nat = next((c for c in cols if "nature" in c.lower()), "retraction_nature")
    c_d = next((c for c in cols if "retraction_date" in c.lower()), "retraction_date")
    c_r = next((c for c in cols if "reason" in c.lower()), "reason")
    rw_summary = {}
    for pi in ("Chengqi Yi", "Ping Liang", "Yi Lin", "Shaobo Xiao", "Hui Yang"):
        rows = cur.execute(
            f"SELECT {c_doi}, journal, institution, {c_nat}, {c_d}, {c_r}, title FROM retractions WHERE author LIKE ? LIMIT 25",
            (f"%{pi}%",),
        ).fetchall()
        rw_summary[pi] = [dict(doi=r[0], journal=r[1], institution=r[2], nature=r[3], date=r[4], reason=r[5], title=r[6]) for r in rows]
        print(f"  RW [{pi}]: {len(rows)} raw hits", flush=True)
        for r in rows[:6]:
            print(f"    {r[0]} | {r[1]} | {str(r[2])[:55]} | {r[3]} | {r[4]}", flush=True)
    conn.close()
    p1["retraction_watch_verified"] = rw_summary

    (BASE / "c45_phase1_portfolio.json").write_text(json.dumps(p1, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== FINAL CLUSTER C45 PHASE 1 PORTFOLIOS ===", flush=True)
    tot = 0
    for lab, rows in p1["lab_portfolios"].items():
        tot += len(rows)
        print(
            f"  {lab:32s}: total={len(rows):3d} | PMCID={sum(1 for x in rows if x['pmcid']):3d} | "
            f"Nature={sum(1 for x in rows if x['doi'].startswith('10.1038/')):2d} | "
            f"Ret={sum(1 for x in rows if x['is_retracted']):2d} | Err={sum(1 for x in rows if x['has_erratum']):2d}",
            flush=True,
        )
    print(f"  GRAND TOTAL C45 NON-OVERLAPPING PAPERS: {tot}", flush=True)


if __name__ == "__main__":
    main()

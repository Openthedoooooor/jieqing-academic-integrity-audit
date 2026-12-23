#!/usr/bin/env python3
"""Wave-2 R1 Live Hunt Stage 1: Fetch Target A (Cluster C1-C9 Seed Labs + Ring 1) & Target B (Next 300 Unflagged 2019-2026 NSFC Jieqing) PMC OA XMLs + BioC Supp Tables."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from collections import Counter
from typing import Any, Dict, List, Optional, Set, Tuple

import requests
from lxml import etree

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from fetch_jieqing_pmc import (
    BIOC_SUPPL_URL,
    EFETCH_URL,
    ESEARCH_URL,
    HEADERS,
    PRIMER_SUPP_MENTION_RE,
    _elem_text,
    fetch_xml_batches,
    parse_xml_manifest_entry,
    request_with_backoff,
)

# Wave-2 Target B strict 2019-2026 Jieqing grant regex:
# Life Sciences: 31925xxx .. 32525xxx
# Medicine:      81925xxx .. 82525xxx
WAVE2_JIEQING_GRANT_RE = re.compile(r"(?<!\d)((?:319|32[0-5]|819|82[0-5])25\d{3})(?!\d)")

MOL_FILTER = '("primer"[Text Word] OR "primers"[Text Word] OR "siRNA"[Text Word] OR "shRNA"[Text Word] OR "qPCR"[Text Word] OR "RT-qPCR"[Text Word] OR "RT-PCR"[Text Word] OR "cell line"[Text Word])'
HM_FILTER = '("human"[Text Word] OR "mouse"[Text Word] OR "mice"[Text Word] OR "HeLa"[Text Word] OR "HepG2"[Text Word] OR "HEK293"[Text Word] OR "carcinoma"[Text Word] OR "cancer"[Text Word] OR "tumor"[Text Word] OR "bone"[Text Word] OR "macrophage"[Text Word] OR "stem cell"[Text Word])'
EXCLUDE_NON_HM = (
    'NOT ("Arabidopsis"[Title] OR "rice"[Title] OR "Oryza"[Title] OR "wheat"[Title] OR "maize"[Title] '
    'OR "Zea mays"[Title] OR "soybean"[Title] OR "tomato"[Title] OR "cotton"[Title] OR "yeast"[Title] '
    'OR "Escherichia"[Title] OR "Drosophila"[Title] OR "zebrafish"[Title] OR "Caenorhabditis"[Title] '
    'OR "plant"[Title] OR "porcine"[Title] OR "pig"[Title] OR "bovine"[Title] OR "cattle"[Title] '
    'OR "sheep"[Title] OR "duck"[Title] OR "trout"[Title] OR "Colletotrichum"[Title])'
)

# 11 Target A Seed Labs (Cluster C1-C9 + Ring 1 Yufeng Zhang & Bin Li)
SEED_LABS: List[Dict[str, Any]] = [
    {
        "lab_id": "C1_XiaopingMiao_JianboTian_WHU",
        "cluster": "C1",
        "pi_label": "Xiaoping Miao / Jianbo Tian (WHU)",
        "query": '(("Miao, Xiaoping"[Author] OR "Tian, Jianbo"[Author]) AND ("Wuhan"[Affiliation] OR "Huazhong"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("miao", "x"), ("tian", "j")],
        "aff_re": r"wuhan|huazhong|tongji",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C2_YingyingQin_ZiJiangChen_SDU",
        "cluster": "C2",
        "pi_label": "Yingying Qin / Zi-Jiang Chen (SDU)",
        "query": '(("Qin, Yingying"[Author] OR "Chen, Zi-Jiang"[Author] OR "Chen, Zijiang"[Author]) AND "Shandong"[Affiliation]) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("qin", "y"), ("chen", "z")],
        "aff_re": r"shandong",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C3_LeiLi_XJTU1st",
        "cluster": "C3",
        "pi_label": "Lei Li (XJTU 1st Affil Hosp)",
        "query": '("Li, Lei"[Author] AND ("Xi\'an Jiaotong"[Affiliation] OR "Xian Jiaotong"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("li", "lei")],
        "aff_re": r"jiaotong",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C4_AifuLin_TianhuaZhou_ZJU",
        "cluster": "C4",
        "pi_label": "Aifu Lin / Tianhua Zhou (ZJU)",
        "query": '(("Lin, Aifu"[Author] OR "Zhou, Tianhua"[Author]) AND "Zhejiang"[Affiliation]) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("lin", "a"), ("zhou", "t")],
        "aff_re": r"zhejiang",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C5_LiliZhou_LeiZheng_NanfangSMU",
        "cluster": "C5",
        "pi_label": "Lili Zhou / Lei Zheng (Nanfang Hosp SMU)",
        "query": '(("Zhou, Lili"[Author] OR "Zheng, Lei"[Author]) AND ("Nanfang"[Affiliation] OR "Southern Medical"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("zhou", "l"), ("zheng", "l")],
        "aff_re": r"nanfang|southern\s+medical",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C6_PengJiang_Tsinghua",
        "cluster": "C6",
        "pi_label": "Peng Jiang (Tsinghua)",
        "query": '("Jiang, Peng"[Author] AND "Tsinghua"[Affiliation]) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("jiang", "p")],
        "aff_re": r"tsinghua",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C7_HuiXie_XiangyaCSU",
        "cluster": "C7",
        "pi_label": "Hui Xie (Xiangya Hosp CSU)",
        "query": '("Xie, Hui"[Author] AND ("Xiangya"[Affiliation] OR "Central South"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("xie", "h")],
        "aff_re": r"xiangya|central\s+south",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C8_LiliChen_HUSTUnion",
        "cluster": "C8",
        "pi_label": "Lili Chen (HUST Union Hosp)",
        "query": '("Chen, Lili"[Author] AND ("Union Hospital"[Affiliation] OR "Tongji Medical"[Affiliation] OR "Huazhong University of Science"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("chen", "l")],
        "aff_re": r"union\s+hospital|tongji\s+medical|huazhong\s+university\s+of\s+science",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C9_XinyangHu_ZJU2nd",
        "cluster": "C9",
        "pi_label": "Xinyang Hu (ZJU 2nd Affil Hosp)",
        "query": '("Hu, Xinyang"[Author] AND "Zhejiang"[Affiliation]) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("hu", "x")],
        "aff_re": r"zhejiang",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "Ring1_YufengZhang_WHU_82025011",
        "cluster": "Ring1_W1",
        "pi_label": "Yufeng Zhang (WHU Stomatology, 82025011)",
        "query": '(("82025011"[Text Word]) OR ("Zhang, Yufeng"[Author] AND ("Wuhan University"[Affiliation] OR "Stomatology"[Affiliation]))) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("zhang", "yufeng"), ("zhang", "y")],
        "aff_re": r"wuhan|stomatolog|oral",
        "grant_ids": ["82025011"],
        "max_n": 30,
    },
    {
        "lab_id": "Ring1_BinLi_Soochow_81925027",
        "cluster": "Ring1_W1",
        "pi_label": "Bin Li (Soochow Univ 1st Affil, 81925027)",
        "query": '(("81925027"[Text Word]) OR ("Li, Bin"[Author] AND ("Soochow"[Affiliation] OR "Suzhou"[Affiliation]))) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("li", "bin")],
        "aff_re": r"soochow|suzhou",
        "grant_ids": ["81925027"],
        "max_n": 30,
    },
]


def esearch_ids(
    session: requests.Session,
    term: str,
    retmax: int = 40,
    retstart: int = 0,
    label: str = "",
) -> Tuple[int, List[str]]:
    time.sleep(0.55)
    r = request_with_backoff(
        session,
        ESEARCH_URL,
        params={"db": "pmc", "term": term, "retstart": retstart, "retmax": retmax, "retmode": "json"},
    )
    if not r or r.status_code != 200:
        print(f"  [WARN] esearch failed for {label}", flush=True)
        return 0, []
    res = r.json().get("esearchresult", {})
    total = int(res.get("count", 0))
    ids = [p if p.startswith("PMC") else f"PMC{p}" for p in res.get("idlist", [])]
    return total, ids


def verify_seed_lab_xml(xml_path: str, lab: Dict[str, Any]) -> Tuple[bool, str]:
    """Verify downloaded JATS XML truly belongs to the target seed lab (author + affil OR grant ID)."""
    try:
        parser = etree.XMLParser(recover=True, huge_tree=True)
        root = etree.parse(xml_path, parser=parser).getroot()
    except Exception:
        return False, "xml_parse_err"

    full_txt = _elem_text(root)
    # 1. Exact NSFC grant ID match (highest priority for Ring 1 labs)
    for gid in lab.get("grant_ids", []):
        if re.search(rf"(?<!\d){re.escape(gid)}(?!\d)", full_txt):
            return True, f"grant:{gid}"

    # 2. Check front-matter authors & affiliations
    aff_txt = " | ".join(_elem_text(a) for a in root.findall(".//front//aff"))
    if not re.search(lab["aff_re"], aff_txt, re.I):
        return False, "aff_mismatch"

    matched_auth = None
    for c in root.findall(".//front//contrib[@contrib-type='author']"):
        sn = _elem_text(c.find(".//surname")).lower().strip()
        gn = _elem_text(c.find(".//given-names")).lower().strip()
        gn_clean = re.sub(r"[^a-z]", "", gn)
        for tgt_sn, tgt_gn in lab["author_checks"]:
            if sn == tgt_sn:
                if len(tgt_gn) == 1 and gn_clean.startswith(tgt_gn):
                    matched_auth = f"{gn} {sn}"
                    break
                elif len(tgt_gn) > 1 and (gn_clean.startswith(tgt_gn) or gn == tgt_gn):
                    matched_auth = f"{gn} {sn}"
                    break
        if matched_auth:
            break

    if not matched_auth:
        return False, "author_mismatch"

    # Extra guard for common names Lei Li / Bin Li: require full given name match ("lei" / "bin"), not just "l" / "b"
    return True, f"author+aff:{matched_auth}"


def esearch_target_b_disjoint(
    session: requests.Session,
    term: str,
    target_n: int,
    exclude_set: Set[str],
    label: str,
) -> List[str]:
    """Stratified esearch across 2019-2026 skipping all Wave-1 & Target A PMCIDs."""
    total, _ = esearch_ids(session, term, retmax=1, retstart=0, label=label)
    print(f"[TargetB:{label}] total matching PMC OA pool = {total}", flush=True)
    if total == 0:
        return []

    collected: List[str] = []
    seen: Set[str] = set(exclude_set)
    # Sample 4 strata across [0, min(total, 1800)] to get rich 2019-2026 diversity & avoid Wave-1 strata overlap
    strata = [80, 320, 680, 1050, 0, 1400]
    for st in strata:
        if len(collected) >= target_n:
            break
        if st >= total:
            continue
        _, ids = esearch_ids(session, term, retmax=120, retstart=st, label=f"{label}@{st}")
        added = 0
        for p in ids:
            if p not in seen:
                seen.add(p)
                collected.append(p)
                added += 1
                if len(collected) >= target_n:
                    break
        print(f"  [TargetB:{label}] retstart={st}: fetched {len(ids)}, added {added} new (cum={len(collected)})", flush=True)
    return collected[:target_n]


def download_bioc_supp_wave2(
    session: requests.Session,
    records: List[Dict[str, Any]],
    supp_dir: str,
    max_papers_a: int = 35,
    max_papers_b: int = 35,
) -> Dict[str, List[str]]:
    """Download BioC supplementary primer/oligo tables for Target A & Target B papers."""
    os.makedirs(supp_dir, exist_ok=True)
    downloaded_map: Dict[str, List[str]] = {}

    def _pick_candidates(subset: List[Dict[str, Any]], cap: int, tag: str) -> List[Dict[str, Any]]:
        cands = [
            m for m in subset
            if m.get("has_supp_primer_mention")
            or any(re.search(r"primer|oligo|sirna|shrna|sgrna|table\s*s|suppl", s.get("caption", ""), re.I) for s in m.get("supp_hrefs", []))
        ]
        cands.sort(
            key=lambda m: (
                0 if any(re.search(r"\.(xlsx|xls|docx|doc|csv|tsv)$", s["href"], re.I) for s in m.get("supp_hrefs", [])) else 1,
                0 if m.get("has_supp_primer_mention") else 1,
                m["pmcid"],
            )
        )
        print(f"[supp:{tag}] {len(cands)} papers cite supp primer/table files (checking up to {cap})", flush=True)
        return cands[:cap]

    target_a_recs = [r for r in records if r["cohort"] == "TargetA_SeedLabs" and r.get("verified_cohort_member")]
    target_b_recs = [r for r in records if r["cohort"] == "TargetB_Jieqing300" and r.get("verified_cohort_member")]

    queue = _pick_candidates(target_a_recs, max_papers_a, "TargetA") + _pick_candidates(target_b_recs, max_papers_b, "TargetB")

    n_ok_papers = 0
    for idx, m in enumerate(queue, 1):
        pmcid = m["pmcid"]
        p_dir = os.path.join(supp_dir, pmcid)
        if os.path.isdir(p_dir):
            existing = [os.path.join(p_dir, fn) for fn in sorted(os.listdir(p_dir)) if fn.endswith(".bioc.json")]
            if existing:
                downloaded_map[pmcid] = existing
                continue

        time.sleep(1.2)
        r = request_with_backoff(session, BIOC_SUPPL_URL.format(pmcid=pmcid), timeout=12, max_retries=2, base_delay=1.5)
        if not r or r.status_code != 200:
            continue
        try:
            items = r.json()
        except Exception:
            continue
        if not isinstance(items, list) or not items:
            continue

        ranked = sorted(
            items,
            key=lambda it: (
                0 if re.search(r"\.(xlsx|xls|csv|tsv)$", str(it.get("original_file", "")), re.I) else
                (1 if re.search(r"\.(docx|doc)$", str(it.get("original_file", "")), re.I) else 2),
                0 if re.search(r"primer|oligo|seq|table|tab|s\d+|moesm|mmc", str(it.get("original_file", "")), re.I) else 1,
            ),
        )
        saved_files: List[str] = []
        for it in ranked[:3]:
            bioc_url = it.get("bioc_file")
            orig = str(it.get("original_file", ""))
            if not bioc_url or not re.search(r"\.(xlsx|xls|docx|doc|pdf|csv|tsv)$", orig, re.I):
                continue
            time.sleep(1.2)
            rf = request_with_backoff(session, bioc_url, timeout=18, max_retries=2, base_delay=1.5)
            if not rf or rf.status_code != 200 or len(rf.content) < 50:
                continue
            try:
                rf.json()
            except Exception:
                continue
            os.makedirs(p_dir, exist_ok=True)
            base_orig = re.sub(r"[^A-Za-z0-9._\-]", "_", os.path.basename(orig) or f"supp_{it.get('num', '1')}")
            out_fp = os.path.join(p_dir, f"{base_orig}.bioc.json")
            with open(out_fp, "wb") as fout:
                fout.write(rf.content)
            saved_files.append(out_fp)

        if saved_files:
            downloaded_map[pmcid] = saved_files
            n_ok_papers += 1
            print(f"  [supp {idx}/{len(queue)}] {pmcid} ({m['cohort']}): saved {len(saved_files)} BioC file(s): {[os.path.basename(x) for x in saved_files]}", flush=True)

    print(f"[supp] BioC complete: {len(downloaded_map)} papers, {sum(len(v) for v in downloaded_map.values())} files", flush=True)
    return downloaded_map


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-2 Fetcher: Target A (11 Seed Labs) + Target B (300 new 2019-2026 Jieqing).")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave2")
    parser.add_argument("--wave1-manifest", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing/manifest.json")
    parser.add_argument("--target-b-med", type=int, default=165)
    parser.add_argument("--target-b-life", type=int, default=165)
    parser.add_argument("--max-supp-a", type=int, default=35)
    parser.add_argument("--max-supp-b", type=int, default=35)
    args = parser.parse_args()

    os.makedirs(args.work_dir, exist_ok=True)
    xml_dir = os.path.join(args.work_dir, "pmc_xml")
    supp_dir = os.path.join(args.work_dir, "supp_files")

    # Load Wave-1 PMCIDs to ensure strict disjointness for Target B (and tag overlaps for Target A)
    wave1_pmcids: Set[str] = set()
    if os.path.isfile(args.wave1_manifest):
        with open(args.wave1_manifest) as f:
            w1 = json.load(f)
        wave1_pmcids = {r["pmcid"] for r in w1.get("records", [])}
    print(f"[wave2_fetch] Loaded {len(wave1_pmcids)} Wave-1 PMCIDs to exclude from Target B", flush=True)

    session = requests.Session()

    # =========================================================================
    # TARGET A: 11 Seed Labs (Cluster C1-C9 + Ring 1 Yufeng Zhang & Bin Li)
    # =========================================================================
    print("\n=== STAGE 1A: ESEARCH TARGET A (11 SEED LABS, 2016-2026) ===", flush=True)
    pmcid_to_labs: Dict[str, List[Dict[str, Any]]] = {}
    target_a_ids: List[str] = []
    seen_a: Set[str] = set()

    for lab in SEED_LABS:
        # First query with molecular/primer/cell-line preference; if fewer than max_n, top up with broad lab query
        q_mol = f"({lab['query']}) AND {MOL_FILTER}"
        tot_mol, ids_mol = esearch_ids(session, q_mol, retmax=lab["max_n"], label=lab["lab_id"] + "_mol")
        ids_final = list(ids_mol)
        if len(ids_final) < lab["max_n"]:
            tot_all, ids_all = esearch_ids(session, lab["query"], retmax=lab["max_n"] + 10, label=lab["lab_id"] + "_all")
            for p in ids_all:
                if p not in ids_final:
                    ids_final.append(p)
                if len(ids_final) >= lab["max_n"]:
                    break
        else:
            tot_all = tot_mol
        # Skip Wave-1 already-audited papers (like PMC10192316 / PMC10189809) from re-reporting while keeping Ring 1 new papers
        new_ids = [p for p in ids_final if p not in wave1_pmcids]
        print(f"  [{lab['lab_id']}] mol_pool={tot_mol}, all_pool={tot_all}, selected={len(ids_final)}, new_vs_w1={len(new_ids)}", flush=True)
        for p in new_ids:
            pmcid_to_labs.setdefault(p, []).append(lab)
            if p not in seen_a:
                seen_a.add(p)
                target_a_ids.append(p)

    print(f"[TargetA] Total unique new seed-lab PMCIDs queued: {len(target_a_ids)}", flush=True)

    # =========================================================================
    # TARGET B: Next 300+ Strictly UNFLAGGED 2019-2026 NSFC Jieqing OA Papers
    # =========================================================================
    print("\n=== STAGE 1B: ESEARCH TARGET B (300+ NEW 2019-2026 JIEQING OA) ===", flush=True)
    med_grants = " OR ".join([f"{y}25*[Text Word]" for y in range(819, 826)])
    life_grants = " OR ".join([f"{y}25*[Text Word]" for y in range(319, 326)])
    med_query = f"({med_grants}) AND 2019:2026[pdat] AND open access[filter] AND {MOL_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
    life_query = f"({life_grants}) AND 2019:2026[pdat] AND open access[filter] AND {MOL_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"

    exclude_b = set(wave1_pmcids) | seen_a
    b_med_ids = esearch_target_b_disjoint(session, med_query, args.target_b_med, exclude_b, "Medicine_19_26")
    exclude_b |= set(b_med_ids)
    b_life_ids = esearch_target_b_disjoint(session, life_query, args.target_b_life, exclude_b, "LifeSci_19_26")

    target_b_ids = b_med_ids + b_life_ids
    print(f"[TargetB] Total strictly disjoint Jieqing PMCIDs queued: {len(target_b_ids)} (med={len(b_med_ids)}, life={len(b_life_ids)})", flush=True)

    # =========================================================================
    # BATCH-FETCH ALL JATS XMLs
    # =========================================================================
    all_ids = target_a_ids + target_b_ids
    print(f"\n=== STAGE 1C: EFETCH {len(all_ids)} JATS FULL-TEXT XMLs ===", flush=True)
    saved_map = fetch_xml_batches(session, all_ids, xml_dir, batch_size=20)
    print(f"[efetch] Total XMLs saved: {len(saved_map)}", flush=True)

    # =========================================================================
    # PARSE MANIFEST + STRICT COHORT VERIFICATION
    # =========================================================================
    records: List[Dict[str, Any]] = []
    lab_verified_counts = Counter()
    b_verified = 0
    a_verified = 0

    for pmcid in all_ids:
        xfp = saved_map.get(pmcid)
        if not xfp or not os.path.isfile(xfp):
            continue
        entry = parse_xml_manifest_entry(xfp)
        if not entry:
            continue

        # Also check strict 2019-2026 Jieqing grant regex
        w2_grants = [g for g in entry["nsfc_jieqing_grants"] if WAVE2_JIEQING_GRANT_RE.fullmatch(g)]
        entry["wave2_2019_2026_grants"] = w2_grants

        if pmcid in pmcid_to_labs:
            entry["cohort"] = "TargetA_SeedLabs"
            matched_labs = []
            match_reasons = []
            for lab in pmcid_to_labs[pmcid]:
                ok, reason = verify_seed_lab_xml(xfp, lab)
                if ok:
                    matched_labs.append(lab["lab_id"])
                    match_reasons.append(f"{lab['lab_id']}:{reason}")
                    lab_verified_counts[lab["lab_id"]] += 1
            entry["seed_labs_queried"] = [l["lab_id"] for l in pmcid_to_labs[pmcid]]
            entry["seed_labs_verified"] = matched_labs
            entry["seed_lab_verify_reasons"] = match_reasons
            entry["verified_cohort_member"] = bool(matched_labs)
            if matched_labs:
                a_verified += 1
        else:
            entry["cohort"] = "TargetB_Jieqing300"
            entry["seed_labs_queried"] = []
            entry["seed_labs_verified"] = []
            entry["seed_lab_verify_reasons"] = []
            # Strictly require verified 2019-2026 NSFC Jieqing grant (31925..32525 or 81925..82525) & pub year >= 2019
            yr = entry.get("year") or 0
            ok_b = bool(w2_grants) and (yr == 0 or yr >= 2019)
            entry["verified_cohort_member"] = ok_b
            if ok_b:
                b_verified += 1

        records.append(entry)

    print(f"\n[verify] TargetA verified seed-lab papers: {a_verified} / {sum(1 for r in records if r['cohort']=='TargetA_SeedLabs')}", flush=True)
    for lid, cnt in sorted(lab_verified_counts.items()):
        print(f"    {lid:36s}: {cnt}", flush=True)
    print(f"[verify] TargetB verified 2019-2026 Jieqing papers: {b_verified} / {sum(1 for r in records if r['cohort']=='TargetB_Jieqing300')}", flush=True)

    # =========================================================================
    # DOWNLOAD BIOC SUPPLEMENTARY PRIMER TABLES
    # =========================================================================
    print("\n=== STAGE 1D: BIOC SUPPLEMENTARY PRIMER TABLES ===", flush=True)
    supp_map = download_bioc_supp_wave2(session, records, supp_dir, max_papers_a=args.max_supp_a, max_papers_b=args.max_supp_b)
    for r in records:
        r["downloaded_supp_files"] = supp_map.get(r["pmcid"], [])

    manifest_path = os.path.join(args.work_dir, "manifest_wave2.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "wave1_excluded_count": len(wave1_pmcids),
                "total_xmls": len(records),
                "target_a_verified_papers": a_verified,
                "target_a_by_lab": dict(sorted(lab_verified_counts.items())),
                "target_b_verified_papers": b_verified,
                "total_verified_wave2_papers": a_verified + b_verified,
                "papers_with_supp_files": len(supp_map),
                "total_supp_files": sum(len(v) for v in supp_map.values()),
                "records": records,
            },
            f,
            indent=2,
            ensure_ascii=False,
        )
    print(f"\n[fetch_wave2_pmc] COMPLETE -> {manifest_path}", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Wave-4 R1 Live Hunt Stage 1:
- ZERO overlap against ALL prior audited PMCIDs across ALL 6 R1 sweep dirs
  (Wave-1, Wave-2, Wave-3 + Sidecar, Agent-16 2010-2018, 2019-2020, 2021-2024 gapfill).
- Target A: High-Yield Cluster Labs (C26-C50 + serial-L1 Ring 1/2 expansions, 12 strictly
  disambiguated sub-labs, ~180-220 fresh disjoint OA papers prioritizing ESM .docx/.xlsx).
- Target B: Next ~470-500 strictly UNFLAGGED, 100% disjoint 2019-2026 NSFC Jieqing PMC OA
  papers (Dept. 3 Life Sciences + Dept. 8 Medicine), PRIORITIZING Springer/Nature/BMC/EMBO
  ESM .docx/.xlsx and supplementary primer tables!
"""

from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import re
import sys
import time
import urllib.parse
from collections import Counter
from typing import Any, Dict, List, Optional, Set, Tuple

import requests
from lxml import etree

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from fetch_jieqing_pmc import (
    BIOC_SUPPL_URL,
    ESEARCH_URL,
    _elem_text,
    fetch_xml_batches,
    parse_xml_manifest_entry,
    request_with_backoff,
)
from fetch_wave3_pmc import (
    EXCLUDE_NON_HM,
    HM_FILTER,
    MOL_FILTER,
    WAVE3_JIEQING_GRANT_RE,
    esearch_ids,
    extract_esm_links_from_xml,
    load_jieqing_registry,
    verify_seed_lab_membership_strict,
)

SUPP_PRIMER_FILTER = (
    '("Supplementary Table"[Text Word] OR "Additional file"[Text Word] OR "Supplementary Data"[Text Word] '
    'OR "Supplementary Information"[Text Word] OR "Table S1"[Text Word] OR "Table S2"[Text Word] OR "primer"[Text Word] OR "primers"[Text Word]) '
    'AND ("primer"[Text Word] OR "primers"[Text Word] OR "siRNA"[Text Word] OR "shRNA"[Text Word] OR "qPCR"[Text Word] OR "RT-qPCR"[Text Word])'
)

SPRINGER_ESM_JOURNALS = (
    '("Nature Communications"[Journal] OR "Cell Death & Disease"[Journal] '
    'OR "Signal Transduction and Targeted Therapy"[Journal] OR "Journal of Nanobiotechnology"[Journal] '
    'OR "Molecular Cancer"[Journal] OR "Journal of Experimental & Clinical Cancer Research"[Journal] '
    'OR "Cell Discovery"[Journal] OR "Molecular Psychiatry"[Journal] OR "Cell Death Discovery"[Journal] '
    'OR "Cell & Bioscience"[Journal] OR "The EMBO Journal"[Journal] OR "EMBO Reports"[Journal] '
    'OR "EMBO Molecular Medicine"[Journal] OR "Nature Aging"[Journal] OR "Nature Metabolism"[Journal] '
    'OR "Nature Immunology"[Journal] OR "Nature Cell Biology"[Journal] OR "Nature"[Journal] '
    'OR "Cellular & Molecular Immunology"[Journal] OR "Alzheimer\'s Research & Therapy"[Journal] '
    'OR "Journal of Hematology & Oncology"[Journal] OR "Experimental & Molecular Medicine"[Journal] '
    'OR "Communications Biology"[Journal] OR "Scientific Reports"[Journal] OR "BMC Biology"[Journal] '
    'OR "BMC Medicine"[Journal] OR "Journal of Translational Medicine"[Journal] OR "Molecular Biomedicine"[Journal] '
    'OR "Cell Communication and Signaling"[Journal] OR "Cellular and Molecular Life Sciences"[Journal])'
)

# ==============================================================================
# 12 Disambiguated Sub-Labs Covering ALL Wave-4 Target A Priorities (C26-C50)
# ==============================================================================
SEED_LABS_W4: List[Dict[str, Any]] = [
    {
        "lab_id": "C26a_YunZhang_ChengZhang_MingXiangZhang_Qilu",
        "cluster": "C26",
        "pi_label": "Yun Zhang / Cheng Zhang / Ming-Xiang Zhang (Qilu Hosp SDU Cardiology)",
        "query": '(("Zhang, Yun"[Author] OR "Zhang, Cheng"[Author] OR "Zhang, Ming-Xiang"[Author] OR "Zhang, Mingxiang"[Author]) AND ("Qilu Hospital"[Affiliation] AND ("Cardiology"[Affiliation] OR "Cardiovascular"[Affiliation] OR "Shandong University"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhang", "yun"), ("zhang", "cheng"), ("zhang", "mingxiang"), ("zhang", "ming")],
        "aff_re": r"qilu\s+hospital.*(?:cardiology|cardiovascular|shandong)|key\s+laboratory\s+of\s+cardiovascular\s+remodeling|zhangyun@sdu|zhangc@sdu|zhangmingxiang",
        "aff_exclude_re": r"stomatology|orthopedic|ophthalmology",
        "grant_ids": [],
        "max_n": 22,
    },
    {
        "lab_id": "C26b_YuGuoChen_Qilu",
        "cluster": "C26",
        "pi_label": "Yu-Guo Chen (Qilu Hospital of Shandong University)",
        "query": '(("Chen, Yu-Guo"[Author] OR "Chen, Yuguo"[Author]) AND ("Qilu Hospital"[Affiliation] OR "Shandong University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("chen", "yuguo"), ("chen", "yu")],
        "aff_re": r"qilu\s+hospital|shandong\s+university|chen919085@sdu",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C27_ZusenFan_IBPCAS",
        "cluster": "C27",
        "pi_label": "Zusen Fan (IBP CAS — Disjoint Ring 1/2 Expansion)",
        "query": '("Fan, Zusen"[Author] AND ("Institute of Biophysics"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("fan", "zusen")],
        "aff_re": r"institute\s+of\s+biophysics|ibp\.ac\.cn|chinese\s+academy\s+of\s+sciences",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 20,
    },
    {
        "lab_id": "C28_HongBingShu_BoZhong_WHU",
        "cluster": "C28",
        "pi_label": "Hong-Bing Shu / Bo Zhong (WHU Medical Research Institute — Disjoint Expansion)",
        "query": '(("Shu, Hong-Bing"[Author] OR "Shu, Hongbing"[Author] OR "Zhong, Bo"[Author]) AND ("Wuhan University"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("shu", "hongbing"), ("shu", "hong"), ("zhong", "bo")],
        "aff_re": r"wuhan\s+university|hbshu@whu|zhongbo@whu|medical\s+research\s+institute.*wuhan",
        "aff_exclude_re": "",
        "grant_ids": ["82425027"],
        "max_n": 22,
    },
    {
        "lab_id": "C29_YananDu_Tsinghua",
        "cluster": "C29",
        "pi_label": "Yanan Du (Tsinghua University School of Medicine)",
        "query": '("Du, Yanan"[Author] AND "Tsinghua"[Affiliation]) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("du", "yanan")],
        "aff_re": r"tsinghua|duyanan@tsinghua",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C30_FanjiangKong_BaohuiLiu_GZU",
        "cluster": "C30",
        "pi_label": "Fanjiang Kong / Baohui Liu (Guangzhou Univ — Disjoint Expansion)",
        "query": '(("31725021"[Text Word]) OR (("Kong, Fanjiang"[Author] OR "Liu, Baohui"[Author]) AND ("Guangzhou University"[Affiliation] OR "Northeast Institute of Geography"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("kong", "fanjiang"), ("liu", "baohui")],
        "aff_re": r"guangzhou\s+university|northeast\s+institute\s+of\s+geography",
        "aff_exclude_re": "",
        "grant_ids": ["31725021"],
        "max_n": 10,
    },
    {
        "lab_id": "C31_QuanYuan_SCU_82125006",
        "cluster": "C31",
        "pi_label": "Quan Yuan (SCU West China Stomatology, 82125006 — Serial Species-Swap Ring 1)",
        "query": '(("82125006"[Text Word]) OR ("Yuan, Quan"[Author] AND ("Sichuan University"[Affiliation] OR "West China"[Affiliation] OR "Oral Diseases"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("yuan", "quan")],
        "aff_re": r"sichuan\s+university|west\s+china|oral\s+diseases|yuanquan@scu",
        "aff_exclude_re": "",
        "grant_ids": ["82125006"],
        "max_n": 22,
    },
    {
        "lab_id": "C32_JieZhang_XMU_81925010",
        "cluster": "C32",
        "pi_label": "Jie Zhang (Xiamen Univ Neuroscience, 81925010 — Serial Headline-Gene L1 Ring 1)",
        "query": '(("81925010"[Text Word]) OR ("Zhang, Jie"[Author] AND ("Xiamen University"[Affiliation] AND ("Neuroscience"[Affiliation] OR "Medicine"[Affiliation] OR "Eye"[Affiliation] OR "Xiang\'an"[Affiliation] OR "Neurodegenerative"[Affiliation])))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhang", "jie")],
        "aff_re": r"xiamen\s+university|jiezhang@xmu|neurodegenerative.*xiamen|neuroscience.*xiamen",
        "aff_exclude_re": r"chemistry\s+and\s+chemical\s+engineering|oceanography|marine",
        "grant_ids": ["81925010"],
        "max_n": 22,
    },
    {
        "lab_id": "C33a_QiubaiLi_HUST",
        "cluster": "C33",
        "pi_label": "Qiubai Li (HUST Tongji / Union Hospital)",
        "query": '("Li, Qiubai"[Author] AND ("Huazhong University of Science"[Affiliation] OR "Tongji Medical"[Affiliation] OR "Union Hospital"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("li", "qiubai")],
        "aff_re": r"huazhong\s+university\s+of\s+science|tongji\s+medical|union\s+hospital|qiubaili",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 14,
    },
    {
        "lab_id": "C33b_PingLiu_YoumingLu_HUST",
        "cluster": "C33",
        "pi_label": "Ping Liu / Youming Lu (HUST Tongji Medical College — Disjoint Expansion)",
        "query": '((("Lu, Youming"[Author] OR "Zhu, Ling-Qiang"[Author]) AND ("Huazhong University of Science"[Affiliation] OR "Tongji Medical"[Affiliation])) OR ("Liu, Ping"[Author] AND "Tongji Medical College"[Affiliation] AND "Huazhong University of Science and Technology"[Affiliation])) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("lu", "youming"), ("zhu", "lingqiang"), ("zhu", "ling"), ("liu", "ping")],
        "aff_re": r"huazhong\s+university\s+of\s+science|tongji\s+medical",
        "aff_exclude_re": r"shanghai\s+university\s+of\s+traditional|shuguang",
        "grant_ids": ["82325017"],
        "max_n": 20,
    },
    {
        "lab_id": "C34_ShuaiChen_ZhenjiGan_NJU",
        "cluster": "C34",
        "pi_label": "Shuai Chen / Zhenji Gan (Nanjing Univ MARC — Disjoint Expansion)",
        "query": '(("32025019"[Text Word] OR "32425019"[Text Word]) OR (("Chen, Shuai"[Author] OR "Gan, Zhenji"[Author]) AND ("Nanjing University"[Affiliation] OR "Model Animal"[Affiliation] OR "Drum Tower"[Affiliation]))) AND 2016:2026[pdat] AND open access[filter]',
        "author_checks": [("chen", "shuai"), ("gan", "zhenji")],
        "aff_re": r"nanjing\s+university|model\s+animal|drum\s+tower|ganzj@nju|chenshuai@nju",
        "aff_exclude_re": "",
        "grant_ids": ["32025019", "32425019"],
        "max_n": 18,
    },
    {
        "lab_id": "C35_BiaoYan_Fudan_82225013",
        "cluster": "C35",
        "pi_label": "Biao Yan (Fudan Univ Eye & ENT / Nanjing Med, 82225013)",
        "query": '(("82225013"[Text Word]) OR ("Yan, Biao"[Author] AND ("Fudan"[Affiliation] OR "Eye & ENT"[Affiliation] OR "Eye and ENT"[Affiliation] OR "Eye Institute"[Affiliation] OR "Nanjing Medical"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("yan", "biao")],
        "aff_re": r"fudan|eye\s*(?:&|and)\s*ent|eye\s+institute|ophthalm|nanjing\s+medical|yanbiao",
        "aff_exclude_re": "",
        "grant_ids": ["82225013"],
        "max_n": 22,
    },
]


def load_all_prior_pmcids_wave4(audit_root: str) -> Tuple[Set[str], Dict[str, int]]:
    """Exclude 100% of PMCIDs audited across ALL 6 prior sequence sweep directories + sidecar!"""
    excluded: Set[str] = set()
    counts: Dict[str, int] = {}
    prior_dirs = [
        "sweep_seq_jieqing",
        "sweep_seq_jieqing_wave2",
        "sweep_seq_jieqing_wave3",
        "sweep_seq_hist_2010_2018",
        "sweep_seq_2019_2020",
        "sweep_seq_2021_2024_gapfill",
    ]
    for dname in prior_dirs:
        base = os.path.join(audit_root, dname)
        s: Set[str] = set()
        if not os.path.isdir(base):
            counts[dname] = 0
            continue
        for xfp in glob.glob(os.path.join(base, "**", "PMC*.xml"), recursive=True):
            s.add(os.path.splitext(os.path.basename(xfp))[0])
        for jf in glob.glob(os.path.join(base, "*manifest*.json")) + glob.glob(os.path.join(base, "*summary*.json")):
            try:
                txt = open(jf, encoding="utf-8", errors="ignore").read()
                s.update(re.findall(r"PMC\d+", txt))
            except Exception:
                pass
        counts[dname] = len(s)
        excluded |= s
    return excluded, counts


def download_esm_and_bioc_supp_wave4(
    session: requests.Session,
    records: List[Dict[str, Any]],
    supp_dir: str,
    max_esm_a: int = 120,
    max_esm_b: int = 260,
    max_bioc_a: int = 35,
    max_bioc_b: int = 55,
) -> Tuple[Dict[str, List[str]], Dict[str, int]]:
    """Harvest legal OA Springer Nature ESM .docx/.xlsx/.csv/.tsv files AND BioC supplementary JSONs."""
    os.makedirs(supp_dir, exist_ok=True)
    downloaded_map: Dict[str, List[str]] = {}
    stats = Counter()

    def _run_esm_for_cohort(subset: List[Dict[str, Any]], cap: int, tag: str) -> None:
        cands = []
        for m in subset:
            if not m.get("verified_cohort_member"):
                continue
            links = extract_esm_links_from_xml(m["xml_path"], m.get("doi") or "")
            if links:
                m["esm_links_found"] = len(links)
                cands.append((m, links))
        cands.sort(key=lambda pair: (pair[1][0]["priority"], 0 if pair[0].get("has_supp_primer_mention") else 1, pair[0]["pmcid"]))
        print(f"[ESM:{tag}] {len(cands)} papers have direct Springer/Nature OA ESM .docx/.xlsx links (downloading up to {cap})", flush=True)

        for idx, (m, links) in enumerate(cands[:cap], 1):
            pmcid = m["pmcid"]
            p_dir = os.path.join(supp_dir, pmcid)
            saved: List[str] = []
            for lk in links[:3]:
                os.makedirs(p_dir, exist_ok=True)
                fname = re.sub(r"[^A-Za-z0-9._\-]", "_", lk["href"])
                out_fp = os.path.join(p_dir, fname)
                if os.path.isfile(out_fp) and os.path.getsize(out_fp) > 100:
                    saved.append(out_fp)
                    continue
                time.sleep(0.22)
                try:
                    with session.get(lk["url"], headers={"User-Agent": "Mozilla/5.0 (paper-audit-r1/1.1)"}, timeout=20, stream=True) as r:
                        if r.status_code != 200:
                            stats["esm_http_non200"] += 1
                            continue
                        clen = int(r.headers.get("Content-Length") or 0)
                        if clen > 4_500_000:
                            stats["esm_skipped_too_large"] += 1
                            continue
                        buf = bytearray()
                        too_big = False
                        for chunk in r.iter_content(chunk_size=65536):
                            buf.extend(chunk)
                            if len(buf) > 4_500_000:
                                too_big = True
                                break
                        if too_big or len(buf) < 100:
                            stats["esm_skipped_too_large"] += 1
                            continue
                        if bytes(buf[:32]).lstrip().lower().startswith((b"<!doctype", b"<html")):
                            stats["esm_skipped_html"] += 1
                            continue
                        with open(out_fp, "wb") as fout:
                            fout.write(buf)
                        saved.append(out_fp)
                        stats["esm_files_downloaded"] += 1
                except Exception:
                    stats["esm_errors"] += 1
            if saved:
                downloaded_map.setdefault(pmcid, []).extend([x for x in saved if x not in downloaded_map.get(pmcid, [])])
                stats[f"esm_papers_{tag}"] += 1
                if idx <= 15 or idx % 25 == 0:
                    print(f"  [ESM:{tag} {idx}/{min(len(cands), cap)}] {pmcid}: {[os.path.basename(x) for x in saved]}", flush=True)

    def _run_bioc_for_cohort(subset: List[Dict[str, Any]], cap: int, tag: str) -> None:
        cands = [
            m for m in subset
            if m.get("verified_cohort_member")
            and m["pmcid"] not in downloaded_map
            and (
                m.get("has_supp_primer_mention")
                or any(re.search(r"primer|oligo|sirna|shrna|sgrna|table\s*s|suppl", s.get("caption", ""), re.I) for s in m.get("supp_hrefs", []))
            )
        ]
        cands.sort(key=lambda m: (0 if m.get("has_supp_primer_mention") else 1, m["pmcid"]))
        print(f"[BioC:{tag}] {len(cands)} remaining papers cite supp primer/tables (checking up to {cap})", flush=True)
        for idx, m in enumerate(cands[:cap], 1):
            pmcid = m["pmcid"]
            p_dir = os.path.join(supp_dir, pmcid)
            if os.path.isdir(p_dir):
                ex = [os.path.join(p_dir, fn) for fn in sorted(os.listdir(p_dir)) if fn.endswith(".bioc.json")]
                if ex:
                    downloaded_map.setdefault(pmcid, []).extend(ex)
                    continue
            time.sleep(0.8)
            r = request_with_backoff(session, BIOC_SUPPL_URL.format(pmcid=pmcid), timeout=12, max_retries=2, base_delay=1.2)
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
            saved: List[str] = []
            for it in ranked[:2]:
                bioc_url = it.get("bioc_file")
                orig = str(it.get("original_file", ""))
                if not bioc_url or not re.search(r"\.(xlsx|xls|docx|doc|pdf|csv|tsv)$", orig, re.I):
                    continue
                time.sleep(0.8)
                rf = request_with_backoff(session, bioc_url, timeout=16, max_retries=2, base_delay=1.2)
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
                saved.append(out_fp)
                stats["bioc_files_downloaded"] += 1
            if saved:
                downloaded_map.setdefault(pmcid, []).extend(saved)
                stats[f"bioc_papers_{tag}"] += 1
                print(f"  [BioC:{tag} {idx}/{min(len(cands), cap)}] {pmcid}: {[os.path.basename(x) for x in saved]}", flush=True)

    rec_a = [r for r in records if r["cohort"] == "TargetA_C26_C50"]
    rec_b = [r for r in records if r["cohort"] == "TargetB_Jieqing500"]
    _run_esm_for_cohort(rec_a, max_esm_a, "TargetA")
    _run_esm_for_cohort(rec_b, max_esm_b, "TargetB")
    _run_bioc_for_cohort(rec_a, max_bioc_a, "TargetA")
    _run_bioc_for_cohort(rec_b, max_bioc_b, "TargetB")
    print(f"[supp_w4] Complete: {len(downloaded_map)} papers, {sum(len(v) for v in downloaded_map.values())} files | stats={dict(stats)}", flush=True)
    return downloaded_map, dict(stats)


def collect_target_b_wave4(
    session: requests.Session,
    unflagged_grants: Set[str],
    exclude_set: Set[str],
    target_n: int = 515,
    esm_priority_cap: int = 270,
) -> List[str]:
    """Collect ~515 strictly disjoint 2019-2026 unflagged NSFC Jieqing OA PMCIDs (Dept 3 + Dept 8),
    heavily prioritizing papers with Springer/Nature/BMC/EMBO ESM .docx/.xlsx or supplementary primer tables!
    """
    collected: List[str] = []
    seen: Set[str] = set(exclude_set)

    ug_med = sorted(g for g in unflagged_grants if g.startswith("8"))
    ug_life = sorted(g for g in unflagged_grants if g.startswith("3"))
    interleaved: List[str] = []
    for i in range(max(len(ug_med), len(ug_life))):
        if i < len(ug_med):
            interleaved.append(ug_med[i])
        if i < len(ug_life):
            interleaved.append(ug_life[i])

    print(f"[TargetB-W4] Clean unflagged registry grants: total={len(interleaved)} (Med={len(ug_med)}, Life={len(ug_life)}); excluded prior={len(exclude_set)}", flush=True)

    # PASS 1: Springer/Nature/BMC/EMBO ESM-Priority Pass on clean unflagged registry grants (2019-2026)
    batch_sz = 30
    print(f"[TargetB-W4] PASS 1: Springer/Nature/BMC/EMBO ESM-priority pass (cap={esm_priority_cap})...", flush=True)
    for start in range(0, len(interleaved), batch_sz):
        if len(collected) >= esm_priority_cap:
            break
        grp = interleaved[start:start + batch_sz]
        g_expr = " OR ".join(f'"{g}"[Text Word]' for g in grp)
        q = f"({g_expr}) AND 2019:2026[pdat] AND open access[filter] AND {SPRINGER_ESM_JOURNALS} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
        tot, ids = esearch_ids(session, q, retmax=90, retstart=0, label=f"p1_esm_{start}")
        added = 0
        for p in ids:
            if p not in seen:
                seen.add(p)
                collected.append(p)
                added += 1
                if len(collected) >= esm_priority_cap:
                    break
        if added > 0 or start % 120 == 0:
            print(f"  [Pass1:ESM@{start:3d}] pool={tot:3d} fetched={len(ids):2d} added={added:2d} cum={len(collected)}/{esm_priority_cap}", flush=True)

    # PASS 2: All-OA Supplementary Primer Table Pass on clean unflagged registry grants (2019-2026)
    print(f"[TargetB-W4] PASS 2: All-OA Supp-Primer priority pass on clean registry grants (target={target_n})...", flush=True)
    for start in range(0, len(interleaved), batch_sz):
        if len(collected) >= target_n:
            break
        grp = interleaved[start:start + batch_sz]
        g_expr = " OR ".join(f'"{g}"[Text Word]' for g in grp)
        q = f"({g_expr}) AND 2019:2026[pdat] AND open access[filter] AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
        tot, ids = esearch_ids(session, q, retmax=90, retstart=0, label=f"p2_supp_{start}")
        added = 0
        for p in ids:
            if p not in seen:
                seen.add(p)
                collected.append(p)
                added += 1
                if len(collected) >= target_n:
                    break
        if added > 0 or start % 120 == 0:
            print(f"  [Pass2:AllSupp@{start:3d}] pool={tot:3d} fetched={len(ids):2d} added={added:2d} cum={len(collected)}/{target_n}", flush=True)

    # PASS 3: Broad 2019-2026 Dept 3 + Dept 8 Jieqing Supp-Primer Top-up (post-XML excludes flagged grants!)
    if len(collected) < target_n:
        print(f"[TargetB-W4] PASS 3: Broad 2019-2026 Jieqing Supp-Primer top-up ({len(collected)}/{target_n})...", flush=True)
        med_g = " OR ".join(f"{y}25*[Text Word]" for y in range(815, 826))
        life_g = " OR ".join(f"{y}25*[Text Word]" for y in range(315, 326))
        for dom_lbl, g_expr in [("Med19_26_ESM", med_g), ("Life19_26_ESM", life_g)]:
            q = f"({g_expr}) AND 2019:2026[pdat] AND open access[filter] AND {SPRINGER_ESM_JOURNALS} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
            for st in (0, 120, 260, 420, 600, 800, 1050):
                if len(collected) >= target_n:
                    break
                tot, ids = esearch_ids(session, q, retmax=120, retstart=st, label=f"{dom_lbl}@{st}")
                added = 0
                for p in ids:
                    if p not in seen:
                        seen.add(p)
                        collected.append(p)
                        added += 1
                        if len(collected) >= target_n:
                            break
                print(f"  [Pass3:{dom_lbl}@{st}] pool={tot} added={added} cum={len(collected)}/{target_n}", flush=True)
                if st + 120 >= tot:
                    break

    return collected[:target_n]


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-4 Fetcher: Target A (C26-C50, 12 sub-labs) + Target B (~500 disjoint 2019-2026 Jieqing ESM-priority) + ESM/BioC Supp Tables.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave4")
    parser.add_argument("--audit-root", default="/home/auditor/data4/paper_audit")
    parser.add_argument("--registry-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/jieqing_pis_summary.csv")
    parser.add_argument("--target-b-raw", type=int, default=515)
    args = parser.parse_args()

    os.makedirs(args.work_dir, exist_ok=True)
    xml_dir = os.path.join(args.work_dir, "pmc_xml")
    supp_dir = os.path.join(args.work_dir, "supp_files")

    prior_excluded, prior_counts = load_all_prior_pmcids_wave4(args.audit_root)
    print(f"[wave4_fetch] Loaded {len(prior_excluded)} unique prior PMCIDs to exclude: {prior_counts}", flush=True)

    unflagged_grants, flagged_grants, _ = load_jieqing_registry(args.registry_csv)
    target_a_grants: Set[str] = set()
    for lab in SEED_LABS_W4:
        target_a_grants.update(lab.get("grant_ids", []))
    # Also exclude Wave-3 serial-L1 Target B grants that are now promoted to Target A!
    target_a_grants.update({"82125006", "81925010", "82225013", "82325017", "82425027", "32025019", "32425019", "31725021"})
    target_b_clean_grants = unflagged_grants - target_a_grants
    print(f"[wave4_fetch] Registry grants: unflagged={len(unflagged_grants)}, flagged={len(flagged_grants)}, target_b_clean={len(target_b_clean_grants)}", flush=True)

    session = requests.Session()

    # =========================================================================
    # TARGET A: High-Yield Cluster Labs (C26-C50, 12 disambiguated sub-labs)
    # =========================================================================
    print("\n=== STAGE 1A: ESEARCH TARGET A (C26-C50, 12 DISAMBIGUATED SUB-LABS) ===", flush=True)
    pmcid_to_labs: Dict[str, List[Dict[str, Any]]] = {}
    target_a_ids: List[str] = []
    seen_a: Set[str] = set()

    for lab in SEED_LABS_W4:
        ids_cand: List[str] = []
        # 1) Prioritize Springer/Nature/BMC/EMBO ESM + Supp Primer papers (deep retmax=100 for disjoint expansion!)
        q_esm = f"({lab['query']}) AND {SPRINGER_ESM_JOURNALS} AND {MOL_FILTER}"
        tot_esm, ids_esm = esearch_ids(session, q_esm, retmax=80, label=lab["lab_id"] + "_esm")
        for p in ids_esm:
            if p not in prior_excluded and p not in ids_cand:
                ids_cand.append(p)

        # 2) Any OA molecular/primer/cell-line papers (retmax=110 so Ring 1/2 labs get fresh disjoint papers!)
        if len(ids_cand) < lab["max_n"]:
            q_mol = f"({lab['query']}) AND {MOL_FILTER}"
            tot_mol, ids_mol = esearch_ids(session, q_mol, retmax=110, label=lab["lab_id"] + "_mol")
            for p in ids_mol:
                if p not in prior_excluded and p not in ids_cand:
                    ids_cand.append(p)
        else:
            tot_mol = tot_esm

        # 3) Top up if still below max_n
        if len(ids_cand) < lab["max_n"]:
            tot_all, ids_all = esearch_ids(session, lab["query"], retmax=110, label=lab["lab_id"] + "_all")
            for p in ids_all:
                if p not in prior_excluded and p not in ids_cand:
                    ids_cand.append(p)
        else:
            tot_all = tot_mol

        new_ids = ids_cand[:lab["max_n"]]
        print(f"  [{lab['lab_id']}] esm_pool={tot_esm}, mol_pool={tot_mol}, all_pool={tot_all}, fresh_disjoint={len(new_ids)}", flush=True)
        for p in new_ids:
            pmcid_to_labs.setdefault(p, []).append(lab)
            if p not in seen_a:
                seen_a.add(p)
                target_a_ids.append(p)

    print(f"[TargetA] Total unique fresh C26-C50 PMCIDs queued: {len(target_a_ids)}", flush=True)

    # =========================================================================
    # TARGET B: Next ~500 Strictly Disjoint Unflagged 2019-2026 Jieqing OA (ESM-priority)
    # =========================================================================
    print("\n=== STAGE 1B: ESEARCH TARGET B (~500 NEW UNFLAGGED 2019-2026 JIEQING OA, ESM-PRIORITY) ===", flush=True)
    exclude_b = set(prior_excluded) | seen_a
    target_b_ids = collect_target_b_wave4(
        session, target_b_clean_grants, exclude_b, target_n=args.target_b_raw, esm_priority_cap=270
    )
    print(f"[TargetB] Total strictly disjoint 2019-2026 Jieqing PMCIDs queued: {len(target_b_ids)}", flush=True)

    # =========================================================================
    # BATCH-FETCH ALL JATS XMLs
    # =========================================================================
    all_ids = target_a_ids + target_b_ids
    # Hard zero-overlap invariant assertion!
    overlap_check = set(all_ids) & prior_excluded
    assert not overlap_check, f"FATAL: Overlap with prior PMCIDs: {list(overlap_check)[:5]}"
    print(f"\n=== STAGE 1C: EFETCH {len(all_ids)} JATS FULL-TEXT XMLs (0 OVERLAP VERIFIED) ===", flush=True)
    saved_map = fetch_xml_batches(session, all_ids, xml_dir, batch_size=20)
    print(f"[efetch] Total XMLs saved: {len(saved_map)}", flush=True)

    # =========================================================================
    # PARSE MANIFEST + STRICT COHORT VERIFICATION
    # =========================================================================
    records: List[Dict[str, Any]] = []
    lab_verified_counts = Counter()
    a_verified = 0
    b_verified = 0
    b_rejected_flagged = 0
    b_rejected_year = 0
    b_rejected_grant = 0

    for pmcid in all_ids:
        xfp = saved_map.get(pmcid)
        if not xfp or not os.path.isfile(xfp):
            continue
        entry = parse_xml_manifest_entry(xfp)
        if not entry:
            continue

        raw_txt = open(xfp, "r", encoding="utf-8", errors="ignore").read()
        grants_w4 = sorted(set(WAVE3_JIEQING_GRANT_RE.findall(raw_txt)))
        entry["nsfc_jieqing_grants"] = grants_w4
        doms = []
        if any(g.startswith("3") for g in grants_w4):
            doms.append("Life Sciences")
        if any(g.startswith("8") for g in grants_w4):
            doms.append("Medicine")
        entry["domains"] = doms

        if pmcid in seen_a:
            entry["cohort"] = "TargetA_C26_C50"
            matched_labs: List[str] = []
            reasons: Dict[str, str] = {}
            for lab in pmcid_to_labs[pmcid]:
                ok, reason = verify_seed_lab_membership_strict(xfp, lab)
                reasons[lab["lab_id"]] = reason
                if ok:
                    matched_labs.append(lab["lab_id"])
                    lab_verified_counts[lab["lab_id"]] += 1
            entry["seed_labs_verified"] = sorted(set(matched_labs))
            entry["seed_lab_check_reasons"] = reasons
            entry["verified_cohort_member"] = bool(matched_labs)
            if entry["verified_cohort_member"]:
                a_verified += 1
        else:
            entry["cohort"] = "TargetB_Jieqing500"
            entry["seed_labs_verified"] = []
            yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
            is_ret_err = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))
            has_flagged_grant = any(g in flagged_grants for g in grants_w4)
            if not grants_w4:
                entry["verified_cohort_member"] = False
                b_rejected_grant += 1
            elif yr < 2019 or yr > 2026:
                entry["verified_cohort_member"] = False
                b_rejected_year += 1
            elif has_flagged_grant or is_ret_err:
                entry["verified_cohort_member"] = False
                b_rejected_flagged += 1
            else:
                entry["verified_cohort_member"] = True
                b_verified += 1
        records.append(entry)

    print(f"\n[verify] TargetA C26-C50 verified={a_verified}/{len(target_a_ids)} | TargetB unflagged 2019-2026 verified={b_verified}/{len(target_b_ids)} (rej_grant={b_rejected_grant}, rej_yr={b_rejected_year}, rej_flag={b_rejected_flagged})", flush=True)
    for lid, cnt in sorted(lab_verified_counts.items()):
        print(f"  {lid}: {cnt}", flush=True)

    # =========================================================================
    # STAGE 1D: HARVEST SPRINGER NATURE ESM .docx/.xlsx + BIOC SUPP TABLES
    # =========================================================================
    print("\n=== STAGE 1D: HARVESTING LEGAL OA SPRINGER NATURE ESM + BIOC SUPP PRIMER TABLES ===", flush=True)
    supp_map, supp_stats = download_esm_and_bioc_supp_wave4(session, records, supp_dir)
    for r in records:
        r["downloaded_supp_files"] = supp_map.get(r["pmcid"], [])

    manifest_out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prior_excluded_counts": prior_counts,
        "prior_excluded_unique_total": len(prior_excluded),
        "total_xmls": len(records),
        "target_a_verified": a_verified,
        "target_b_verified": b_verified,
        "target_b_rejections": {
            "no_8digit_grant": b_rejected_grant,
            "outside_2019_2026": b_rejected_year,
            "flagged_or_retracted": b_rejected_flagged,
        },
        "target_a_by_lab": dict(sorted(lab_verified_counts.items())),
        "supp_harvest_stats": supp_stats,
        "supp_papers_count": len(supp_map),
        "supp_files_count": sum(len(v) for v in supp_map.values()),
        "records": records,
    }
    mpath = os.path.join(args.work_dir, "manifest_wave4.json")
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(manifest_out, f, indent=2, ensure_ascii=False)
    print(f"\n[wave4_fetch] DONE! Saved {mpath} (TargetA={a_verified}, TargetB={b_verified}, TotalVerified={a_verified+b_verified}, SuppPapers={len(supp_map)}, SuppFiles={sum(len(v) for v in supp_map.values())})", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Wave-5 R1 Live Hunt Stage 1:
- ZERO overlap against ALL prior audited PMCIDs across ALL sweep_seq_* directories on R1
  (Wave-1..Wave-4 + Wave-3 Sidecar + Agent-16 2010-2024 = 3,084+ unique prior PMCIDs!).
- Target A: ~240-260 strictly disambiguated OA papers across 14 fresh C51-C76 Serial Excel L1
  Hubs & Hospital/Academician Hotspots (testing reverse cross-modal convergence Excel L1 -> BLAST L1!).
- Target B: Next ~500 strictly UNFLAGGED, 100% disjoint 2019-2026 NSFC Jieqing PMC OA papers
  (Dept. 3 Life Sciences + Dept. 8 Medicine), using HTTP POST esearch so Springer/Nature/BMC/EMBO
  ESM .docx/.xlsx Pass 1 succeeds cleanly without HTTP 414 URI length errors!
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
import time
from collections import Counter
from typing import Any, Dict, List, Set, Tuple

import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from fetch_jieqing_pmc import (
    BIOC_SUPPL_URL,
    ESEARCH_URL,
    HEADERS,
    fetch_xml_batches,
    parse_xml_manifest_entry,
    request_with_backoff,
)
from fetch_wave3_pmc import (
    EXCLUDE_NON_HM,
    HM_FILTER,
    MOL_FILTER,
    WAVE3_JIEQING_GRANT_RE,
    extract_esm_links_from_xml,
    load_jieqing_registry,
    verify_seed_lab_membership_strict,
)
from fetch_wave4_pmc import SUPP_PRIMER_FILTER

# Compact PubMed/PMC journal title abbreviations for POST esearch
SPRINGER_ESM_TA = (
    '("Nat Commun"[ta] OR "Cell Death Dis"[ta] OR "Signal Transduct Target Ther"[ta] '
    'OR "J Nanobiotechnology"[ta] OR "Mol Cancer"[ta] OR "J Exp Clin Cancer Res"[ta] '
    'OR "Cell Discov"[ta] OR "Mol Psychiatry"[ta] OR "Cell Death Discov"[ta] '
    'OR "Cell Biosci"[ta] OR "EMBO J"[ta] OR "EMBO Rep"[ta] OR "EMBO Mol Med"[ta] '
    'OR "Nat Aging"[ta] OR "Nat Metab"[ta] OR "Nat Immunol"[ta] OR "Nat Cell Biol"[ta] '
    'OR "Cell Mol Immunol"[ta] OR "Alzheimers Res Ther"[ta] OR "J Hematol Oncol"[ta] '
    'OR "Exp Mol Med"[ta] OR "Commun Biol"[ta] OR "Sci Rep"[ta] OR "BMC Biol"[ta] '
    'OR "BMC Med"[ta] OR "J Transl Med"[ta] OR "Cell Commun Signal"[ta] OR "Cell Mol Life Sci"[ta])'
)


def esearch_ids_post(
    session: requests.Session,
    term: str,
    retmax: int = 100,
    retstart: int = 0,
    label: str = "",
) -> Tuple[int, List[str]]:
    """HTTP POST esearch so long journal/grant Boolean queries NEVER hit HTTP 414 URI limits."""
    time.sleep(0.45)
    payload = {
        "db": "pmc",
        "term": term,
        "retmax": str(retmax),
        "retstart": str(retstart),
        "retmode": "json",
        "sort": "pub date",
    }
    for attempt in range(1, 5):
        try:
            r = session.post(ESEARCH_URL, data=payload, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                data = r.json().get("esearchresult", {})
                total = int(data.get("count", 0))
                ids = [f"PMC{x}" if not str(x).startswith("PMC") else str(x) for x in data.get("idlist", [])]
                return total, ids
            if r.status_code in (429, 500, 502, 503, 504):
                wait = 0.8 * (2 ** (attempt - 1))
                print(f"  [retry {attempt}/4] HTTP {r.status_code} on POST esearch ({label}) -> sleep {wait:.1f}s", flush=True)
                time.sleep(wait)
                continue
            print(f"  [WARN] POST esearch HTTP {r.status_code} for {label}", flush=True)
            return 0, []
        except Exception as e:
            wait = 0.8 * (2 ** (attempt - 1))
            print(f"  [retry {attempt}/4] exc on POST esearch ({label}): {e} -> sleep {wait:.1f}s", flush=True)
            time.sleep(wait)
    return 0, []


# ==============================================================================
# 14 Strictly Disambiguated Target A Hubs (C51-C76 Serial Excel L1 & Hotspots)
# ==============================================================================
SEED_LABS_W5: List[Dict[str, Any]] = [
    {
        "lab_id": "C51_WHU_MRI_Serial",
        "cluster": "C51",
        "pi_label": "WHU MRI Serial L1s (Youjun Li / Guoliang Qing / Jinfang Zhang / Xinghuan Wang)",
        "query": '(("Li, Youjun"[Author] OR "Qing, Guoliang"[Author] OR "Zhang, Jinfang"[Author] OR "Wang, Xinghuan"[Author]) AND ("Wuhan University"[Affiliation] OR "Zhongnan Hospital"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("li", "youjun"), ("qing", "guoliang"), ("zhang", "jinfang"), ("wang", "xinghuan")],
        "aff_re": r"wuhan\s+university|zhongnan\s+hospital|medical\s+research\s+institute.*wuhan",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 20,
    },
    {
        "lab_id": "C52_USTC_1stHosp",
        "cluster": "C52",
        "pi_label": "USTC 1st Hosp (Haiming Wei / Wei Xiong / Sheng Wang)",
        "query": '(("Wei, Haiming"[Author] OR "Xiong, Wei"[Author] OR "Wang, Sheng"[Author]) AND ("University of Science and Technology of China"[Affiliation] OR "First Affiliated Hospital of USTC"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("wei", "haiming"), ("xiong", "wei"), ("wang", "sheng")],
        "aff_re": r"university\s+of\s+science\s+and\s+technology\s+of\s+china|ustc",
        "aff_exclude_re": r"central\s+south|xiangya",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C53_Fudan_SHMC_Zhongshan",
        "cluster": "C53",
        "pi_label": "Fudan SHMC/Zhongshan (Chao Zhao / Rong Zhang / Guoxiang Cai / Huixiong Xu / Steven X Hou)",
        "query": '(("Zhao, Chao"[Author] OR "Zhang, Rong"[Author] OR "Cai, Guoxiang"[Author] OR "Xu, Huixiong"[Author] OR "Hou, Steven X"[Author]) AND ("Fudan University"[Affiliation] OR "Zhongshan Hospital"[Affiliation] OR "Shanghai Cancer Center"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhao", "chao"), ("zhang", "rong"), ("cai", "guoxiang"), ("xu", "huixiong"), ("hou", "steven")],
        "aff_re": r"fudan\s+university|zhongshan\s+hospital.*shanghai|shanghai\s+cancer\s+center|shanghai\s+medical\s+college",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 20,
    },
    {
        "lab_id": "C54_SYSMH_R3",
        "cluster": "C54",
        "pi_label": "SYSMH R3 (Sifan Chen / Jun Shen / Jinsong Li / Song Fan / Jinkai Wang)",
        "query": '(("Chen, Sifan"[Author] OR "Shen, Jun"[Author] OR "Li, Jinsong"[Author] OR "Fan, Song"[Author] OR "Wang, Jinkai"[Author]) AND ("Sun Yat-sen Memorial"[Affiliation] OR "Sun Yat-sen University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("chen", "sifan"), ("shen", "jun"), ("li", "jinsong"), ("fan", "song"), ("wang", "jinkai")],
        "aff_re": r"sun\s+yat-sen\s+memorial|sun\s+yat-sen\s+university",
        "aff_exclude_re": r"sibcb|cemcs|chinese\s+academy\s+of\s+sciences.*jinsong",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C55_TMUCIH_TJMU",
        "cluster": "C55",
        "pi_label": "TMUCIH Myeloma (Zhiqiang Liu) & TJMU (Yongsheng Chang)",
        "query": '(("Liu, Zhiqiang"[Author] AND ("Tianjin Medical University"[Affiliation] OR "Shandong First Medical"[Affiliation])) OR ("Chang, Yongsheng"[Author] AND ("Tianjin Medical University"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("liu", "zhiqiang"), ("chang", "yongsheng")],
        "aff_re": r"tianjin\s+medical\s+university|shandong\s+first\s+medical|chinese\s+academy\s+of\s+medical\s+sciences|tmu\.edu\.cn",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C56_PKUHSC_Stomatol_Pharm",
        "cluster": "C56",
        "pi_label": "PKU HSC/Stomatol/Pharm (Changtao Jiang / Xuliang Deng / Peng-Fei Tu / Ke-Wu Zeng)",
        "query": '(("Jiang, Changtao"[Author] OR "Deng, Xuliang"[Author] OR "Tu, Peng-Fei"[Author] OR "Tu, Pengfei"[Author] OR "Zeng, Ke-Wu"[Author] OR "Zeng, Kewu"[Author]) AND "Peking University"[Affiliation]) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("jiang", "changtao"), ("deng", "xuliang"), ("tu", "pengfei"), ("tu", "peng"), ("zeng", "kewu"), ("zeng", "ke")],
        "aff_re": r"peking\s+university|bjmu\.edu\.cn|pku\.edu\.cn",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 20,
    },
    {
        "lab_id": "C57_GZLab_SKLRD",
        "cluster": "C57",
        "pi_label": "GZLab / SKLRD (Yuxia Zhang / Deyin Guo / Du Feng / Huisheng Liu)",
        "query": '(("Zhang, Yuxia"[Author] AND ("Guangzhou Women"[Affiliation] OR "Guangzhou Medical"[Affiliation])) OR ("Guo, Deyin"[Author] AND ("Sun Yat-sen"[Affiliation] OR "Guangzhou"[Affiliation] OR "Wuhan"[Affiliation])) OR ("Feng, Du"[Author] AND "Guangzhou Medical"[Affiliation]) OR ("Liu, Huisheng"[Author] AND ("Guangzhou"[Affiliation] OR "Biomedicine"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhang", "yuxia"), ("guo", "deyin"), ("feng", "du"), ("liu", "huisheng")],
        "aff_re": r"guangzhou\s+women|guangzhou\s+medical|guangzhou\s+national|guangzhou\s+laboratory|sun\s+yat-sen|biomedicine\s+and\s+health|respiratory\s+disease",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C58_XMU_Lin_Liu_Wu",
        "cluster": "C58",
        "pi_label": "XMU (Sheng-Cai Lin / Chen-Song Zhang / Gang Liu 81925019 / Qiao Wu / Hang-Zi Chen)",
        "query": '(("81925019"[Text Word]) OR (("Lin, Sheng-Cai"[Author] OR "Lin, Shengcai"[Author] OR "Zhang, Chen-Song"[Author] OR "Liu, Gang"[Author] OR "Wu, Qiao"[Author] OR "Chen, Hang-Zi"[Author] OR "Chen, Hangzi"[Author]) AND "Xiamen University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("lin", "shengcai"), ("lin", "sheng"), ("zhang", "chensong"), ("zhang", "chen"), ("liu", "gang"), ("wu", "qiao"), ("chen", "hangzi"), ("chen", "hang")],
        "aff_re": r"xiamen\s+university|xmu\.edu\.cn",
        "aff_exclude_re": "",
        "grant_ids": ["81925019"],
        "max_n": 20,
    },
    {
        "lab_id": "C59_SUSTech_SDU_SKLMT",
        "cluster": "C59",
        "pi_label": "SUSTech (Guozhi Xiao) & SDU SKLMT (Chunyu Yang / Jin-Xing Wang)",
        "query": '(("Xiao, Guozhi"[Author] AND ("Southern University of Science and Technology"[Affiliation] OR "SUSTech"[Affiliation])) OR (("Yang, Chunyu"[Author] OR "Wang, Jin-Xing"[Author] OR "Wang, Jinxing"[Author]) AND "Shandong University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("xiao", "guozhi"), ("yang", "chunyu"), ("wang", "jinxing"), ("wang", "jin")],
        "aff_re": r"southern\s+university\s+of\s+science\s+and\s+technology|sustech|shandong\s+university",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C60_CAS_IOZ_IGDB_CEMPS_CEMCS",
        "cluster": "C60",
        "pi_label": "CAS IOZ/IGDB/CEMPS/CEMCS (Le Kang / Sibao Wang / Xiaofeng Fang / Xiangdong Fu / JianFeng Chen)",
        "query": '(("Kang, Le"[Author] AND ("Institute of Zoology"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation])) OR ("Wang, Sibao"[Author] AND ("Plant Sciences"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation])) OR ("Fang, Xiaofeng"[Author] AND "Tsinghua"[Affiliation]) OR ("Fu, Xiangdong"[Author] AND ("Genetics and Developmental Biology"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation])) OR ("Chen, Jianfeng"[Author] AND ("Molecular Cell Science"[Affiliation] OR "Biochemistry and Cell Biology"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("kang", "le"), ("wang", "sibao"), ("fang", "xiaofeng"), ("fu", "xiangdong"), ("chen", "jianfeng")],
        "aff_re": r"institute\s+of\s+zoology|plant\s+sciences|tsinghua|genetics\s+and\s+developmental|molecular\s+cell\s+science|biochemistry\s+and\s+cell\s+biology|chinese\s+academy\s+of\s+sciences",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C61_SYSU_Pharm_1stHosp",
        "cluster": "C61",
        "pi_label": "SYSU Pharm / 1st Hosp (Xianzhang Bu / Zhenwei Peng / Demeng Chen)",
        "query": '(("Bu, Xianzhang"[Author] OR "Peng, Zhenwei"[Author] OR "Chen, Demeng"[Author]) AND ("Sun Yat-sen University"[Affiliation] OR "First Affiliated Hospital"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("bu", "xianzhang"), ("peng", "zhenwei"), ("chen", "demeng")],
        "aff_re": r"sun\s+yat-sen\s+university|first\s+affiliated\s+hospital.*sun\s+yat-sen|sysu",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C62_SDNU_Nankai",
        "cluster": "C62",
        "pi_label": "SDNU (Bo Tang) & Nankai (Hongbin He / Min Liu)",
        "query": '(("Tang, Bo"[Author] AND "Shandong Normal University"[Affiliation]) OR (("He, Hongbin"[Author] OR "Liu, Min"[Author]) AND "Nankai University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("tang", "bo"), ("he", "hongbin"), ("liu", "min")],
        "aff_re": r"shandong\s+normal\s+university|nankai\s+university",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C63_Xiangya2_HMU_CMU",
        "cluster": "C63",
        "pi_label": "Second Xiangya (Feng Liu / Yang Xiao) / HMU (Wanhai Xu) / CMU (Hong Shang / Guoxin Liang)",
        "query": '((("Liu, Feng"[Author] OR "Xiao, Yang"[Author]) AND ("Second Xiangya"[Affiliation] OR "Central South University"[Affiliation])) OR ("Xu, Wanhai"[Author] AND "Harbin Medical University"[Affiliation]) OR (("Shang, Hong"[Author] OR "Liang, Guoxin"[Author]) AND "China Medical University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("liu", "feng"), ("xiao", "yang"), ("xu", "wanhai"), ("shang", "hong"), ("liang", "guoxin")],
        "aff_re": r"second\s+xiangya|central\s+south\s+university|harbin\s+medical\s+university|china\s+medical\s+university",
        "aff_exclude_re": r"taiwan|taichung",
        "grant_ids": [],
        "max_n": 18,
    },
    {
        "lab_id": "C64_Fudan_SMHC_PUMCH",
        "cluster": "C64",
        "pi_label": "SMHC/Fudan (Ti-Fei Yuan) & PUMCH (Wenjie Zheng)",
        "query": '((("Yuan, Ti-Fei"[Author] OR "Yuan, Tifei"[Author]) AND ("Shanghai Mental Health"[Affiliation] OR "Shanghai Jiao Tong"[Affiliation] OR "Fudan"[Affiliation])) OR ("Zheng, Wenjie"[Author] AND ("Peking Union Medical College Hospital"[Affiliation] OR "PUMCH"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("yuan", "tifei"), ("yuan", "ti"), ("zheng", "wenjie")],
        "aff_re": r"shanghai\s+mental\s+health|shanghai\s+jiao\s+tong|fudan|peking\s+union\s+medical\s+college",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 18,
    },
]


def load_all_prior_pmcids_wave5(audit_root: str, self_dir_name: str = "sweep_seq_jieqing_wave5") -> Tuple[Set[str], Dict[str, int]]:
    """Dynamically exclude 100% of PMCIDs from EVERY prior sweep_seq_* directory on R1!"""
    excluded: Set[str] = set()
    counts: Dict[str, int] = {}
    for base in sorted(glob.glob(os.path.join(audit_root, "sweep_seq_*"))):
        dname = os.path.basename(base)
        if dname == self_dir_name or not os.path.isdir(base):
            continue
        s: Set[str] = set()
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


def download_esm_and_bioc_supp_wave5(
    session: requests.Session,
    records: List[Dict[str, Any]],
    supp_dir: str,
    max_esm_a: int = 140,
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
                time.sleep(0.20)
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
                if idx <= 12 or idx % 25 == 0:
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
            time.sleep(0.75)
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
                time.sleep(0.75)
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
                if idx <= 10 or idx % 15 == 0:
                    print(f"  [BioC:{tag} {idx}/{min(len(cands), cap)}] {pmcid}: {[os.path.basename(x) for x in saved]}", flush=True)

    rec_a = [r for r in records if r["cohort"] == "TargetA_C51_C76"]
    rec_b = [r for r in records if r["cohort"] == "TargetB_Jieqing500_W5"]
    _run_esm_for_cohort(rec_a, max_esm_a, "TargetA")
    _run_esm_for_cohort(rec_b, max_esm_b, "TargetB")
    _run_bioc_for_cohort(rec_a, max_bioc_a, "TargetA")
    _run_bioc_for_cohort(rec_b, max_bioc_b, "TargetB")
    print(f"[supp_w5] Complete: {len(downloaded_map)} papers, {sum(len(v) for v in downloaded_map.values())} files | stats={dict(stats)}", flush=True)
    return downloaded_map, dict(stats)


def collect_target_b_wave5(
    session: requests.Session,
    unflagged_grants: Set[str],
    exclude_set: Set[str],
    target_n: int = 515,
    esm_priority_cap: int = 280,
) -> List[str]:
    """Collect ~515 strictly disjoint 2019-2026 unflagged NSFC Jieqing OA PMCIDs using POST esearch!
    Pass 1: Springer/Nature/BMC/EMBO ESM-priority pass (~280 pure ESM papers!)
    Pass 2: All-OA Supplementary Primer Table pass on clean registry grants
    Pass 3: Broad 2019-2026 Dept 3 + Dept 8 Jieqing Supp-Primer top-up (post-XML filters flagged grants!)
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

    print(f"[TargetB-W5] Clean unflagged registry grants: total={len(interleaved)} (Med={len(ug_med)}, Life={len(ug_life)}); excluded prior={len(exclude_set)}", flush=True)

    # PASS 1: POST esearch Springer/Nature/BMC/EMBO ESM-priority pass
    batch_sz = 30
    print(f"[TargetB-W5] PASS 1 (POST): Springer/Nature/BMC/EMBO ESM-priority pass (cap={esm_priority_cap})...", flush=True)
    for start in range(0, len(interleaved), batch_sz):
        if len(collected) >= esm_priority_cap:
            break
        grp = interleaved[start:start + batch_sz]
        g_expr = " OR ".join(f'"{g}"[Text Word]' for g in grp)
        q = f"({g_expr}) AND 2019:2026[pdat] AND open access[filter] AND {SPRINGER_ESM_TA} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
        tot, ids = esearch_ids_post(session, q, retmax=90, retstart=0, label=f"p1_esm_{start}")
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

    # PASS 2: All-OA Supp-Primer pass on remaining clean registry grants
    print(f"[TargetB-W5] PASS 2 (POST): All-OA Supp-Primer priority pass (target={target_n})...", flush=True)
    for start in range(0, len(interleaved), batch_sz):
        if len(collected) >= target_n:
            break
        grp = interleaved[start:start + batch_sz]
        g_expr = " OR ".join(f'"{g}"[Text Word]' for g in grp)
        q = f"({g_expr}) AND 2019:2026[pdat] AND open access[filter] AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
        tot, ids = esearch_ids_post(session, q, retmax=90, retstart=0, label=f"p2_supp_{start}")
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

    # PASS 3: Broad 2019-2026 Dept 3 + Dept 8 Jieqing ESM + Supp-Primer top-up
    if len(collected) < target_n:
        print(f"[TargetB-W5] PASS 3 (POST): Broad 2019-2026 Jieqing ESM+Supp-Primer top-up ({len(collected)}/{target_n})...", flush=True)
        med_g = " OR ".join(f"{y}25*[Text Word]" for y in range(815, 826))
        life_g = " OR ".join(f"{y}25*[Text Word]" for y in range(315, 326))
        for dom_lbl, g_expr in [("Med19_26_ESM", med_g), ("Life19_26_ESM", life_g), ("Med19_26_ALL", med_g), ("Life19_26_ALL", life_g)]:
            if len(collected) >= target_n:
                break
            extra = f"AND {SPRINGER_ESM_TA}" if dom_lbl.endswith("_ESM") else ""
            q = f"({g_expr}) AND 2019:2026[pdat] AND open access[filter] {extra} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
            for st in (0, 120, 260, 420, 600, 800, 1050, 1300):
                if len(collected) >= target_n:
                    break
                tot, ids = esearch_ids_post(session, q, retmax=120, retstart=st, label=f"{dom_lbl}@{st}")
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
    parser = argparse.ArgumentParser(description="Wave-5 Fetcher: Target A (C51-C76, 14 hubs) + Target B (~500 disjoint 2019-2026 Jieqing ESM-priority) + ESM/BioC.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave5")
    parser.add_argument("--audit-root", default="/home/auditor/data4/paper_audit")
    parser.add_argument("--registry-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/jieqing_pis_summary.csv")
    parser.add_argument("--target-b-raw", type=int, default=515)
    args = parser.parse_args()

    os.makedirs(args.work_dir, exist_ok=True)
    xml_dir = os.path.join(args.work_dir, "pmc_xml")
    supp_dir = os.path.join(args.work_dir, "supp_files")

    prior_excluded, prior_counts = load_all_prior_pmcids_wave5(args.audit_root)
    print(f"[wave5_fetch] Loaded {len(prior_excluded)} unique prior PMCIDs to exclude: {prior_counts}", flush=True)

    unflagged_grants, flagged_grants, _ = load_jieqing_registry(args.registry_csv)
    target_a_grants: Set[str] = {"81925019"}
    target_b_clean_grants = unflagged_grants - target_a_grants
    print(f"[wave5_fetch] Registry grants: unflagged={len(unflagged_grants)}, flagged={len(flagged_grants)}, target_b_clean={len(target_b_clean_grants)}", flush=True)

    session = requests.Session()

    # =========================================================================
    # TARGET A: 14 Fresh C51-C76 Serial Excel L1 & Hotspot Hubs
    # =========================================================================
    print("\n=== STAGE 1A: POST ESEARCH TARGET A (C51-C76, 14 DISAMBIGUATED HUBS) ===", flush=True)
    pmcid_to_labs: Dict[str, List[Dict[str, Any]]] = {}
    target_a_ids: List[str] = []
    seen_a: Set[str] = set()

    for lab in SEED_LABS_W5:
        ids_cand: List[str] = []
        # 1) Springer/Nature/BMC/EMBO ESM + molecular filter first!
        q_esm = f"({lab['query']}) AND {SPRINGER_ESM_TA} AND {MOL_FILTER}"
        tot_esm, ids_esm = esearch_ids_post(session, q_esm, retmax=90, label=lab["lab_id"] + "_esm")
        for p in ids_esm:
            if p not in prior_excluded and p not in ids_cand:
                ids_cand.append(p)

        # 2) Any OA molecular/primer/cell-line papers
        if len(ids_cand) < lab["max_n"]:
            q_mol = f"({lab['query']}) AND {MOL_FILTER}"
            tot_mol, ids_mol = esearch_ids_post(session, q_mol, retmax=110, label=lab["lab_id"] + "_mol")
            for p in ids_mol:
                if p not in prior_excluded and p not in ids_cand:
                    ids_cand.append(p)
        else:
            tot_mol = tot_esm

        # 3) Top up if still short
        if len(ids_cand) < lab["max_n"]:
            tot_all, ids_all = esearch_ids_post(session, lab["query"], retmax=110, label=lab["lab_id"] + "_all")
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

    print(f"[TargetA] Total unique fresh C51-C76 PMCIDs queued: {len(target_a_ids)}", flush=True)

    # =========================================================================
    # TARGET B: Next ~500 Strictly Disjoint Unflagged 2019-2026 Jieqing OA
    # =========================================================================
    print("\n=== STAGE 1B: POST ESEARCH TARGET B (~500 NEW UNFLAGGED 2019-2026 JIEQING OA, ESM-PRIORITY) ===", flush=True)
    exclude_b = set(prior_excluded) | seen_a
    target_b_ids = collect_target_b_wave5(
        session, target_b_clean_grants, exclude_b, target_n=args.target_b_raw, esm_priority_cap=280
    )
    print(f"[TargetB] Total strictly disjoint 2019-2026 Jieqing PMCIDs queued: {len(target_b_ids)}", flush=True)

    # =========================================================================
    # BATCH-FETCH ALL JATS XMLs (HARD ZERO-OVERLAP INVARIANT!)
    # =========================================================================
    all_ids = target_a_ids + target_b_ids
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
        grants_w5 = sorted(set(WAVE3_JIEQING_GRANT_RE.findall(raw_txt)))
        entry["nsfc_jieqing_grants"] = grants_w5
        doms = []
        if any(g.startswith("3") for g in grants_w5):
            doms.append("Life Sciences")
        if any(g.startswith("8") for g in grants_w5):
            doms.append("Medicine")
        entry["domains"] = doms

        if pmcid in seen_a:
            entry["cohort"] = "TargetA_C51_C76"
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
            entry["cohort"] = "TargetB_Jieqing500_W5"
            entry["seed_labs_verified"] = []
            yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
            is_ret_err = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))
            has_flagged_grant = any(g in flagged_grants for g in grants_w5)
            if not grants_w5:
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

    print(f"\n[verify] TargetA C51-C76 verified={a_verified}/{len(target_a_ids)} | TargetB unflagged 2019-2026 verified={b_verified}/{len(target_b_ids)} (rej_grant={b_rejected_grant}, rej_yr={b_rejected_year}, rej_flag={b_rejected_flagged})", flush=True)
    for lid, cnt in sorted(lab_verified_counts.items()):
        print(f"  {lid}: {cnt}", flush=True)

    # =========================================================================
    # STAGE 1D: HARVEST SPRINGER NATURE ESM .docx/.xlsx + BIOC SUPP TABLES
    # =========================================================================
    print("\n=== STAGE 1D: HARVESTING LEGAL OA SPRINGER NATURE ESM + BIOC SUPP PRIMER TABLES ===", flush=True)
    supp_map, supp_stats = download_esm_and_bioc_supp_wave5(session, records, supp_dir)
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
    mpath = os.path.join(args.work_dir, "manifest_wave5.json")
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(manifest_out, f, indent=2, ensure_ascii=False)
    print(f"\n[wave5_fetch] DONE! Saved {mpath} (TargetA={a_verified}, TargetB={b_verified}, TotalVerified={a_verified+b_verified}, SuppPapers={len(supp_map)}, SuppFiles={sum(len(v) for v in supp_map.values())})", flush=True)


if __name__ == "__main__":
    main()

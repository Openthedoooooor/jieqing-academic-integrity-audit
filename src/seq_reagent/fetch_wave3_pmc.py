#!/usr/bin/env python3
"""Wave-3 R1 Live Hunt Stage 1:
- Target A: Cross-modal BLAST cohort for Excel-L1 Seed Labs (Clusters C10-C25, 19 sub-labs)
  with strict PI + affiliation disambiguation & explicit flagship seed inclusion.
- Target B: Next 400+ strictly UNFLAGGED, 100% disjoint 2021-2026 NSFC Jieqing PMC OA papers
  (excluding ALL Wave-1, Wave-2, Agent-16 2010-2018, Agent-16 2019-2020, and Target A PMCIDs,
   and excluding flagged grants from jieqing_pis_summary.csv).
- Legal OA Supplementary Primer Table Harvester:
  1) Direct Springer Nature / BMC / Nature Portfolio ESM .docx/.xlsx/.csv/.tsv files via
     static-content.springer.com/esm/ parsed from JATS <supplementary-material>/<media> hrefs.
  2) NCBI BioC Supplementary Materials API for non-Springer papers citing primer tables.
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
    EFETCH_URL,
    ESEARCH_URL,
    HEADERS,
    _elem_text,
    fetch_xml_batches,
    parse_xml_manifest_entry,
    request_with_backoff,
)

# Exact 8-digit NSFC Jieqing grant pattern:
# Life Sciences: 31525xxx .. 32625xxx
# Medicine:      81525xxx .. 82625xxx
WAVE3_JIEQING_GRANT_RE = re.compile(r"(?<!\d)((?:31[5-9]|32[0-6]|81[5-9]|82[0-6])25\d{3})(?!\d)")

MOL_FILTER = '("primer"[Text Word] OR "primers"[Text Word] OR "siRNA"[Text Word] OR "shRNA"[Text Word] OR "qPCR"[Text Word] OR "RT-qPCR"[Text Word] OR "RT-PCR"[Text Word] OR "cell line"[Text Word])'
HM_FILTER = '("human"[Text Word] OR "mouse"[Text Word] OR "mice"[Text Word] OR "HeLa"[Text Word] OR "HepG2"[Text Word] OR "HEK293"[Text Word] OR "carcinoma"[Text Word] OR "cancer"[Text Word] OR "tumor"[Text Word] OR "neuron"[Text Word] OR "macrophage"[Text Word] OR "stem cell"[Text Word] OR "kidney"[Text Word] OR "liver"[Text Word])'
EXCLUDE_NON_HM = (
    'NOT ("Arabidopsis"[Title] OR "rice"[Title] OR "Oryza"[Title] OR "wheat"[Title] OR "maize"[Title] '
    'OR "Zea mays"[Title] OR "soybean"[Title] OR "tomato"[Title] OR "cotton"[Title] OR "yeast"[Title] '
    'OR "Escherichia"[Title] OR "Drosophila"[Title] OR "zebrafish"[Title] OR "Caenorhabditis"[Title] '
    'OR "plant"[Title] OR "bovine"[Title] OR "cattle"[Title] OR "sheep"[Title] OR "duck"[Title] '
    'OR "trout"[Title] OR "Colletotrichum"[Title] OR "Tobacco"[Title])'
)

# ==============================================================================
# 19 Disambiguated Sub-Labs Covering ALL Target A Clusters (C10-C25)
# ==============================================================================
SEED_LABS_W3: List[Dict[str, Any]] = [
    {
        "lab_id": "C10a_WeiLi_ChaoLiu_IOZ_GWCMC_81925015",
        "cluster": "C10",
        "pi_label": "Wei Li / Chao Liu (IOZ CAS / GWCMC, 81925015)",
        "query": '(("81925015"[Text Word]) OR ("Li, Wei"[Author] AND "Liu, Chao"[Author] AND ("Institute of Zoology"[Affiliation] OR "Guangzhou Women"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("li", "wei"), ("liu", "chao")],
        "aff_re": r"institute\s+of\s+zoology|guangzhou\s+women|gwcmc|ioz\.ac\.cn|leways",
        "aff_exclude_re": r"maryland|children's\s+national",
        "grant_ids": ["81925015", "32225030"],
        "seed_queries": ['"PMC8246067"[PMCID]', '"PMC7029635"[PMCID]'],
        "max_n": 18,
    },
    {
        "lab_id": "C10b_WenLiu_XMU_82125028",
        "cluster": "C10",
        "pi_label": "Wen Liu (Xiamen University, 82125028)",
        "query": '(("82125028"[Text Word]) OR ("Liu, Wen"[Author] AND "Xiamen University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("liu", "wen")],
        "aff_re": r"xiamen\s+university|w2liu@xmu",
        "aff_exclude_re": "",
        "grant_ids": ["82125028"],
        "seed_queries": ['"PMC8007824"[PMCID]', '"PMC13624625"[PMCID]', '"10.1038/s43018-025-00958-7"[DOI]'],
        "max_n": 18,
    },
    {
        "lab_id": "C11_XiangBoWan_XinJuanFan_SYSU6th_82225040",
        "cluster": "C11",
        "pi_label": "Xiang-Bo Wan / Xin-Juan Fan (SYSU 6th Affil, 82225040)",
        "query": '(("82225040"[Text Word]) OR (("Wan, Xiang-Bo"[Author] OR "Wan, Xiangbo"[Author] OR "Fan, Xin-Juan"[Author] OR "Fan, Xinjuan"[Author]) AND ("Sun Yat-sen"[Affiliation] OR "Sixth Affiliated"[Affiliation] OR "Zhengzhou"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("wan", "xiang"), ("fan", "xin")],
        "aff_re": r"sixth\s+affiliated|sun\s+yat-sen|zhengzhou|fanxjuan",
        "aff_exclude_re": "",
        "grant_ids": ["82225040"],
        "seed_queries": ['"PMC11252754"[PMCID]', '"PMC13590516"[PMCID]', '"PMC10837126"[PMCID]'],
        "max_n": 18,
    },
    {
        "lab_id": "C12_HongjieYao_GIBH_GZLab_31925009",
        "cluster": "C12",
        "pi_label": "Hongjie Yao (GIBH / Guangzhou National Lab, 31925009)",
        "query": '(("31925009"[Text Word]) OR ("Yao, Hongjie"[Author] AND ("Guangzhou"[Affiliation] OR "Biomedicine"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("yao", "hongjie")],
        "aff_re": r"guangzhou|biomedicine\s+and\s+health|yao_hongjie|respiratory\s+disease",
        "aff_exclude_re": "",
        "grant_ids": ["31925009"],
        "seed_queries": ['"PMC13179957"[PMCID]', '("Yao, Hongjie"[Author] AND "EMBO J"[Journal] AND 2024[pdat])'],
        "max_n": 18,
    },
    {
        "lab_id": "C13_YoumingLu_LingQiangZhu_HUST_82325017",
        "cluster": "C13",
        "pi_label": "Youming Lu / Ling-Qiang Zhu (HUST Tongji, 82325017)",
        "query": '(("82325017"[Text Word]) OR (("Lu, Youming"[Author] OR "Zhu, Ling-Qiang"[Author] OR "Zhu, Lingqiang"[Author]) AND ("Huazhong University of Science"[Affiliation] OR "Tongji Medical"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("lu", "youming"), ("zhu", "lingqiang"), ("zhu", "ling")],
        "aff_re": r"huazhong\s+university\s+of\s+science|tongji\s+medical",
        "aff_exclude_re": "",
        "grant_ids": ["82325017"],
        "seed_queries": ['"PMC12823430"[PMCID]', '"10.1038/s43587-025-01028-4"[DOI]'],
        "max_n": 18,
    },
    {
        "lab_id": "C14a_JinPengSun_XiaoYu_SDU_31725007",
        "cluster": "C14",
        "pi_label": "Jin-Peng Sun / Xiao Yu (SDU / PKUHSC, 31725007)",
        "query": '(("Sun, Jin-Peng"[Author] OR "Sun, Jinpeng"[Author] OR ("Yu, Xiao"[Author] AND "Shandong University"[Affiliation])) AND ("Shandong"[Affiliation] OR "Peking University"[Affiliation] OR "Qilu"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("sun", "jinpeng"), ("sun", "jin"), ("yu", "xiao")],
        "aff_re": r"shandong\s+university|qilu|experimental\s+teratology|peking\s+university\s+health|yuxiao@sdu",
        "aff_exclude_re": r"gao.*peking",
        "grant_ids": ["82225011", "81825022"],
        "seed_queries": ['("Sun, Jin-Peng"[Author] AND "Yu, Xiao"[Author] AND 2021:2026[pdat] AND open access[filter])'],
        "max_n": 18,
    },
    {
        "lab_id": "C14b_XiaopengQi_SDU_82125021",
        "cluster": "C14",
        "pi_label": "Xiaopeng Qi (Shandong University Qilu, 82125021)",
        "query": '(("82125021"[Text Word]) OR ("Qi, Xiaopeng"[Author] AND ("Shandong"[Affiliation] OR "Qilu"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("qi", "xiaopeng")],
        "aff_re": r"shandong|qilu|luobing|xqi@",
        "aff_exclude_re": "",
        "grant_ids": ["82125021"],
        "seed_queries": [],
        "max_n": 16,
    },
    {
        "lab_id": "C15_ShuaiChen_ZhenjiGan_NJU_32025019_32425019",
        "cluster": "C15",
        "pi_label": "Shuai Chen / Zhenji Gan (Nanjing University, 32025019/32425019)",
        "query": '(("32025019"[Text Word] OR "32425019"[Text Word]) OR (("Chen, Shuai"[Author] OR "Gan, Zhenji"[Author]) AND ("Nanjing University"[Affiliation] OR "Model Animal"[Affiliation] OR "Drum Tower"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("chen", "shuai"), ("gan", "zhenji")],
        "aff_re": r"nanjing\s+university|model\s+animal|drum\s+tower|ganzj@nju|chenshuai@nju",
        "aff_exclude_re": "",
        "grant_ids": ["32025019", "32425019"],
        "seed_queries": [],
        "max_n": 18,
    },
    {
        "lab_id": "C16_ChanghuaZhang_DongYin_SYSU7th",
        "cluster": "C16",
        "pi_label": "Changhua Zhang / Dong Yin (SYSU 7th / Memorial Hosp)",
        "query": '(("Zhang, Changhua"[Author] OR "Yin, Dong"[Author]) AND ("Sun Yat-sen"[Affiliation] OR "Seventh Affiliated"[Affiliation] OR "Guangdong Provincial Key Laboratory of Digestive"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhang", "changhua"), ("yin", "dong")],
        "aff_re": r"sun\s+yat-sen|seventh\s+affiliated|memorial\s+hospital",
        "aff_exclude_re": "",
        "grant_ids": [],
        "seed_queries": ['"10.1038/s41586-024-07620-9"[DOI]'],
        "max_n": 18,
    },
    {
        "lab_id": "C17a_HuafengZhang_PingGao_USTC",
        "cluster": "C17",
        "pi_label": "Huafeng Zhang / Ping Gao (USTC / SCUT)",
        "query": '(("Zhang, Huafeng"[Author] OR ("Gao, Ping"[Author] AND ("University of Science and Technology of China"[Affiliation] OR "South China University of Technology"[Affiliation]))) AND ("University of Science and Technology of China"[Affiliation] OR "South China University of Technology"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhang", "huafeng"), ("gao", "ping")],
        "aff_re": r"university\s+of\s+science\s+and\s+technology\s+of\s+china|south\s+china\s+university\s+of\s+technology",
        "aff_exclude_re": "",
        "grant_ids": [],
        "seed_queries": ['"10.1038/s41467-021-26302-y"[DOI]'],
        "max_n": 16,
    },
    {
        "lab_id": "C17b_FanjiangKong_BaohuiLiu_GZU_31725021",
        "cluster": "C17",
        "pi_label": "Fanjiang Kong / Baohui Liu (Guangzhou Univ, 31725021)",
        "query": '(("31725021"[Text Word]) OR (("Kong, Fanjiang"[Author] OR "Liu, Baohui"[Author]) AND ("Guangzhou University"[Affiliation] OR "Northeast Institute of Geography"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("kong", "fanjiang"), ("liu", "baohui")],
        "aff_re": r"guangzhou\s+university|northeast\s+institute\s+of\s+geography",
        "aff_exclude_re": "",
        "grant_ids": ["31725021"],
        "seed_queries": [],
        "max_n": 12,
    },
    {
        "lab_id": "C18a_XiaochunBai_SMU_81625015",
        "cluster": "C18",
        "pi_label": "Xiaochun Bai (Southern Medical University, 81625015)",
        "query": '(("81625015"[Text Word]) OR ("Bai, Xiaochun"[Author] AND ("Southern Medical University"[Affiliation] OR "Third Affiliated Hospital"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("bai", "xiaochun")],
        "aff_re": r"southern\s+medical\s+university|third\s+affiliated\s+hospital",
        "aff_exclude_re": "",
        "grant_ids": ["81625015"],
        "seed_queries": ['"10.1038/s43018-021-00299-1"[DOI]'],
        "max_n": 18,
    },
    {
        "lab_id": "C18b_HailongWang_SDU",
        "cluster": "C18",
        "pi_label": "Hailong Wang (Shandong University Qingdao)",
        "query": '("Wang, Hailong"[Author] AND ("Shandong University"[Affiliation] AND ("Microbial Technology"[Affiliation] OR "Qingdao"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("wang", "hailong")],
        "aff_re": r"microbial\s+technology|shandong\s+university.*qingdao|qingdao.*shandong\s+university",
        "aff_exclude_re": "",
        "grant_ids": [],
        "seed_queries": ['"10.1038/s41467-025-55973-0"[DOI]'],
        "max_n": 14,
    },
    {
        "lab_id": "C19_MingzhouLi_SICAU_32225046",
        "cluster": "C19",
        "pi_label": "Mingzhou Li (Sichuan Agricultural Univ, 32225046)",
        "query": '(("32225046"[Text Word]) OR ("Li, Mingzhou"[Author] AND "Sichuan Agricultural"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("li", "mingzhou")],
        "aff_re": r"sichuan\s+agricultural|mingzhou\.li@",
        "aff_exclude_re": "",
        "grant_ids": ["32225046"],
        "seed_queries": [],
        "max_n": 16,
    },
    {
        "lab_id": "C20_BoZhong_DandanLin_WHU_82425027",
        "cluster": "C20",
        "pi_label": "Bo Zhong / Dandan Lin (Wuhan University, 82425027)",
        "query": '(("82425027"[Text Word]) OR (("Zhong, Bo"[Author] OR "Lin, Dandan"[Author]) AND ("Wuhan University"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhong", "bo"), ("lin", "dandan")],
        "aff_re": r"wuhan\s+university|lindandan@whu|zhongbo@",
        "aff_exclude_re": "",
        "grant_ids": ["82425027"],
        "seed_queries": [],
        "max_n": 18,
    },
    {
        "lab_id": "C21_ZhiZhang_USTC_32025017",
        "cluster": "C21",
        "pi_label": "Zhi Zhang (USTC, 32025017)",
        "query": '(("32025017"[Text Word]) OR ("Zhang, Zhi"[Author] AND ("University of Science and Technology of China"[Affiliation] OR "Hefei National Laboratory"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhang", "zhi")],
        "aff_re": r"university\s+of\s+science\s+and\s+technology\s+of\s+china|hefei\s+national\s+laboratory|zhizhang@ustc",
        "aff_exclude_re": "",
        "grant_ids": ["32025017"],
        "seed_queries": [],
        "max_n": 16,
    },
    {
        "lab_id": "C22_PengHou_XJTU1st",
        "cluster": "C22",
        "pi_label": "Peng Hou (FAH-XJTU)",
        "query": '("Hou, Peng"[Author] AND ("Xi\'an Jiaotong"[Affiliation] OR "Xian Jiaotong"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("hou", "peng")],
        "aff_re": r"first\s+affiliated\s+hospital.*jiaotong|jiaotong.*first\s+affiliated|endocrinology.*jiaotong|jiaotong\s+university",
        "aff_exclude_re": r"second\s+affiliated\s+hospital",
        "grant_ids": [],
        "seed_queries": [],
        "max_n": 18,
    },
    {
        "lab_id": "C25a_ZusenFan_IBPCAS",
        "cluster": "C25",
        "pi_label": "Zusen Fan (IBP CAS)",
        "query": '("Fan, Zusen"[Author] AND ("Institute of Biophysics"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("fan", "zusen")],
        "aff_re": r"institute\s+of\s+biophysics|ibp\.ac\.cn|chinese\s+academy\s+of\s+sciences",
        "aff_exclude_re": "",
        "grant_ids": [],
        "seed_queries": [],
        "max_n": 18,
    },
    {
        "lab_id": "C25b_JianZheng_DongxinLin_SYSUCC_82325037",
        "cluster": "C25",
        "pi_label": "Jian Zheng / Dongxin Lin (SYSUCC / CAMS, 82325037)",
        "query": '(("82325037"[Text Word]) OR (("Zheng, Jian"[Author] OR "Lin, Dongxin"[Author]) AND ("Sun Yat-sen University Cancer Center"[Affiliation] OR "Oncology in South China"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zheng", "jian"), ("lin", "dongxin")],
        "aff_re": r"sun\s+yat-sen\s+university\s+cancer\s+center|oncology\s+in\s+south\s+china|chinese\s+academy\s+of\s+medical\s+sciences|zhengjian@sysucc",
        "aff_exclude_re": "",
        "grant_ids": ["82325037"],
        "seed_queries": [],
        "max_n": 18,
    },
]


def load_all_prior_pmcids(audit_root: str) -> Tuple[Set[str], Dict[str, int]]:
    """Collect 100% of PMCIDs audited in Wave-1, Wave-2, Agent-16 (2010-2018 & 2019-2020)."""
    excluded: Set[str] = set()
    counts: Dict[str, int] = {}
    prior_dirs = [
        "sweep_seq_jieqing",
        "sweep_seq_jieqing_wave2",
        "sweep_seq_hist_2010_2018",
        "sweep_seq_2019_2020",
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


def load_jieqing_registry(csv_path: str) -> Tuple[Set[str], Set[str], Dict[str, Dict[str, str]]]:
    """Load clean vs flagged Jieqing grant IDs from jieqing_pis_summary.csv."""
    unflagged: Set[str] = set()
    flagged: Set[str] = set()
    meta: Dict[str, Dict[str, str]] = {}
    if not os.path.isfile(csv_path):
        return unflagged, flagged, meta
    with open(csv_path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            gid = (row.get("grant_id") or "").strip()
            if not gid:
                continue
            meta[gid] = row
            is_flag = str(row.get("has_integrity_flag") or "").strip().lower() == "true"
            ret_n = int(row.get("retracted_count") or 0)
            eoc_n = int(row.get("eoc_count") or 0)
            if is_flag or ret_n > 0 or eoc_n > 0:
                flagged.add(gid)
            else:
                unflagged.add(gid)
    return unflagged, flagged, meta


def esearch_ids(
    session: requests.Session,
    term: str,
    retmax: int = 100,
    retstart: int = 0,
    label: str = "",
) -> Tuple[int, List[str]]:
    time.sleep(0.45)
    params = {
        "db": "pmc",
        "term": term,
        "retmax": str(retmax),
        "retstart": str(retstart),
        "retmode": "json",
        "sort": "pub date",
    }
    resp = request_with_backoff(session, ESEARCH_URL, params=params, timeout=30)
    if not resp:
        print(f"  [WARN] esearch failed for {label}", flush=True)
        return 0, []
    try:
        data = resp.json().get("esearchresult", {})
    except Exception:
        return 0, []
    total = int(data.get("count", 0))
    ids = [f"PMC{x}" if not str(x).startswith("PMC") else str(x) for x in data.get("idlist", [])]
    return total, ids


def verify_seed_lab_membership_strict(xml_path: str, lab: Dict[str, Any]) -> Tuple[bool, str]:
    """Strict post-XML verification: grant match OR full-given-name author + strict affiliation match (with exclusions)."""
    try:
        parser = etree.XMLParser(recover=True, huge_tree=True)
        root = etree.parse(xml_path, parser).getroot()
    except Exception:
        return False, "xml_parse_error"

    full_txt = " ".join(root.itertext())
    aff_txt = " | ".join(_elem_text(a) for a in root.findall(".//front//aff"))
    email_txt = " ".join(_elem_text(e) for e in root.findall(".//front//email"))
    aff_plus_email = aff_txt + " | " + email_txt

    # Explicit negative affiliation exclusion check (prevents namesake collisions!)
    if lab.get("aff_exclude_re") and re.search(lab["aff_exclude_re"], aff_plus_email, re.I):
        # Allow override ONLY if explicit grant ID is also present in funding/text
        if not any(re.search(rf"(?<!\d){re.escape(g)}(?!\d)", full_txt) for g in lab.get("grant_ids", [])):
            return False, "aff_excluded"

    # 1. Exact grant ID match (still verify not an unrelated PI if grant was shared)
    for gid in lab.get("grant_ids", []):
        if re.search(rf"(?<!\d){re.escape(gid)}(?!\d)", full_txt):
            # Also check author OR affiliation matches to guard against erroneous grant citations
            if re.search(lab["aff_re"], aff_plus_email, re.I):
                return True, f"grant+aff:{gid}"
            for c in root.findall(".//front//contrib[@contrib-type='author']"):
                sn = _elem_text(c.find(".//surname")).lower().strip()
                gn = re.sub(r"[^a-z]", "", _elem_text(c.find(".//given-names")).lower().strip())
                for tgt_sn, tgt_gn in lab["author_checks"]:
                    if sn == tgt_sn and gn.startswith(tgt_gn):
                        return True, f"grant+author:{gid}:{gn}_{sn}"

    # 2. Strict front-matter author (full given-name prefix >= 2 chars) + affiliation regex
    if not re.search(lab["aff_re"], aff_plus_email, re.I):
        return False, "aff_mismatch"

    matched_auth = None
    for c in root.findall(".//front//contrib[@contrib-type='author']"):
        sn = _elem_text(c.find(".//surname")).lower().strip()
        gn = _elem_text(c.find(".//given-names")).lower().strip()
        gn_clean = re.sub(r"[^a-z]", "", gn)
        for tgt_sn, tgt_gn in lab["author_checks"]:
            if sn == tgt_sn and gn_clean.startswith(tgt_gn):
                matched_auth = f"{gn} {sn}"
                break
        if matched_auth:
            break

    if not matched_auth:
        return False, "author_mismatch"

    return True, f"author+aff:{matched_auth}"


def extract_esm_links_from_xml(xml_path: str, doi: str) -> List[Dict[str, str]]:
    """Parse legal OA Springer/Nature/BMC/PMC supplementary file links from JATS XML."""
    links: List[Dict[str, str]] = []
    try:
        parser = etree.XMLParser(recover=True, huge_tree=True)
        root = etree.parse(xml_path, parser).getroot()
    except Exception:
        return links

    seen_href: Set[str] = set()
    is_springer_nature = bool(doi and re.match(r"^10\.(1038|1186|1007)/", doi.strip()))
    doi_enc = urllib.parse.quote(doi.strip(), safe="") if doi else ""

    for el in root.xpath(".//supplementary-material | .//media"):
        href = ""
        for k, v in el.attrib.items():
            if k.endswith("href") and v:
                href = v.strip()
                break
        if not href:
            for ch in el.xpath(".//media | .//ext-link"):
                for k, v in ch.attrib.items():
                    if k.endswith("href") and v:
                        href = v.strip()
                        break
                if href:
                    break
        if not href or href in seen_href:
            continue
        if not re.search(r"\.(docx|xlsx|xls|csv|tsv)$", href, re.I):
            continue
        seen_href.add(href)
        cap = " ".join(_elem_text(el).split())[:260]
        # Skip pure numeric Source Data workbooks unless caption explicitly mentions primer/oligo/sequence/siRNA
        is_source_data = bool(re.search(r"source\s*data|sourcedata", cap + " " + href, re.I))
        has_seq_kw = bool(re.search(r"primer|oligo|seq|sirna|shrna|sgrna|qpcr|pcr|table\s*s|suppl|additional\s*file|reagent|moesm", cap + " " + href, re.I))
        if is_source_data and not re.search(r"primer|oligo|sirna|shrna|sgrna|sequence", cap, re.I):
            continue
        if not has_seq_kw:
            continue

        url = ""
        if href.startswith("http://") or href.startswith("https://"):
            url = href
        elif is_springer_nature and re.search(r"MOESM\d+_ESM\.(docx|xlsx|xls|csv|tsv)$", href, re.I):
            url = f"https://static-content.springer.com/esm/art%3A{doi_enc}/MediaObjects/{os.path.basename(href)}"
        elif is_springer_nature and re.search(r"^\d+_\d+_\d+_MOESM", os.path.basename(href), re.I):
            url = f"https://static-content.springer.com/esm/art%3A{doi_enc}/MediaObjects/{os.path.basename(href)}"

        if url:
            priority = 0 if re.search(r"primer|oligo|sirna|shrna|sequence", cap + " " + href, re.I) else (1 if href.lower().endswith(".docx") else 2)
            links.append({"href": os.path.basename(href), "url": url, "caption": cap, "priority": priority})

    links.sort(key=lambda x: (x["priority"], x["href"]))
    return links


def download_esm_and_bioc_supp_wave3(
    session: requests.Session,
    records: List[Dict[str, Any]],
    supp_dir: str,
    max_esm_a: int = 90,
    max_esm_b: int = 70,
    max_bioc_a: int = 35,
    max_bioc_b: int = 30,
) -> Tuple[Dict[str, List[str]], Dict[str, int]]:
    """Harvest legal OA Springer Nature ESM .docx/.xlsx files AND BioC supplementary JSONs."""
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
        # Prioritize explicit primer mentions & .docx/.xlsx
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
                time.sleep(0.25)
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
                        # Verify not an HTML error/login page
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
                if idx <= 20 or idx % 15 == 0:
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
            time.sleep(0.9)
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
                time.sleep(0.9)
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

    rec_a = [r for r in records if r["cohort"] == "TargetA_C10_C25"]
    rec_b = [r for r in records if r["cohort"] == "TargetB_Jieqing400"]
    _run_esm_for_cohort(rec_a, max_esm_a, "TargetA")
    _run_esm_for_cohort(rec_b, max_esm_b, "TargetB")
    _run_bioc_for_cohort(rec_a, max_bioc_a, "TargetA")
    _run_bioc_for_cohort(rec_b, max_bioc_b, "TargetB")
    print(f"[supp_w3] Complete: {len(downloaded_map)} papers, {sum(len(v) for v in downloaded_map.values())} files | stats={dict(stats)}", flush=True)
    return downloaded_map, dict(stats)


def collect_target_b_from_registry_and_years(
    session: requests.Session,
    unflagged_grants: Set[str],
    flagged_grants: Set[str],
    exclude_set: Set[str],
    target_n: int = 445,
) -> List[str]:
    """Collect 445+ strictly disjoint 2021-2026 unflagged NSFC Jieqing OA PMCIDs.
    Strategy:
      1) Query clean unflagged grants directly from jieqing_pis_summary.csv in batches of 15 grants (2021-2026, OA, wet-lab MOL_FILTER), skipping all excluded PMCIDs!
      2) Top up via broad 2021-2026 NSFC Jieqing year-stratified queries (excluding flagged grants post-XML) to ensure >=400 verified clean papers.
    """
    collected: List[str] = []
    seen: Set[str] = set(exclude_set)

    # Sort unflagged grants deterministically (Life Sciences & Medicine balanced)
    ug_med = sorted(g for g in unflagged_grants if g.startswith("8"))
    ug_life = sorted(g for g in unflagged_grants if g.startswith("3"))
    interleaved: List[str] = []
    for i in range(max(len(ug_med), len(ug_life))):
        if i < len(ug_med):
            interleaved.append(ug_med[i])
        if i < len(ug_life):
            interleaved.append(ug_life[i])

    print(f"[TargetB] Clean unflagged registry grants: total={len(interleaved)} (Med={len(ug_med)}, Life={len(ug_life)}); prior excluded PMCIDs={len(exclude_set)}", flush=True)

    # Stage 1: Batch query clean registry grants (20 grants per esearch)
    batch_sz = 20
    for start in range(0, len(interleaved), batch_sz):
        if len(collected) >= target_n:
            break
        grp = interleaved[start:start + batch_sz]
        g_expr = " OR ".join(f'"{g}"[Text Word]' for g in grp)
        q = f"({g_expr}) AND 2021:2026[pdat] AND open access[filter] AND {MOL_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
        tot, ids = esearch_ids(session, q, retmax=80, retstart=0, label=f"reg_batch_{start}")
        added = 0
        for p in ids:
            if p not in seen:
                seen.add(p)
                collected.append(p)
                added += 1
                if len(collected) >= target_n:
                    break
        if start % 100 == 0 or added > 0:
            print(f"  [TargetB:reg@{start:3d}] pool={tot:3d} fetched={len(ids):2d} added={added:2d} cum={len(collected)}/{target_n}", flush=True)

    # Stage 2: If still below target_n, top up via broad 2021-2026 Jieqing queries across multiple retstart offsets
    if len(collected) < target_n:
        print(f"[TargetB] Registry batches yielded {len(collected)}/{target_n}; topping up via broad 2021-2026 Jieqing strata...", flush=True)
        med_g = " OR ".join(f"{y}25*[Text Word]" for y in range(818, 826))
        life_g = " OR ".join(f"{y}25*[Text Word]" for y in range(318, 326))
        for dom_lbl, g_expr in [("Med21_26", med_g), ("Life21_26", life_g)]:
            q = f"({g_expr}) AND 2021:2026[pdat] AND open access[filter] AND {MOL_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
            for st in (0, 150, 350, 600, 900, 1250, 1600):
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
                print(f"  [TargetB:{dom_lbl}@{st}] pool={tot} added={added} cum={len(collected)}/{target_n}", flush=True)
                if st + 120 >= tot:
                    break

    return collected[:target_n]


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-3 Fetcher: Target A (C10-C25) + Target B (400+ new unflagged 2021-2026 Jieqing) + ESM/BioC Supp Tables.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3")
    parser.add_argument("--audit-root", default="/home/auditor/data4/paper_audit")
    parser.add_argument("--registry-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/jieqing_pis_summary.csv")
    parser.add_argument("--target-b-raw", type=int, default=445)
    args = parser.parse_args()

    os.makedirs(args.work_dir, exist_ok=True)
    xml_dir = os.path.join(args.work_dir, "pmc_xml")
    supp_dir = os.path.join(args.work_dir, "supp_files")

    prior_excluded, prior_counts = load_all_prior_pmcids(args.audit_root)
    print(f"[wave3_fetch] Loaded {len(prior_excluded)} unique prior PMCIDs to exclude: {prior_counts}", flush=True)

    unflagged_grants, flagged_grants, grant_meta = load_jieqing_registry(args.registry_csv)
    # Also exclude Target A explicit grants from Target B clean pool
    target_a_grants: Set[str] = set()
    for lab in SEED_LABS_W3:
        target_a_grants.update(lab.get("grant_ids", []))
    target_b_clean_grants = unflagged_grants - target_a_grants
    print(f"[wave3_fetch] Registry grants: unflagged={len(unflagged_grants)}, flagged={len(flagged_grants)}, target_b_clean={len(target_b_clean_grants)}", flush=True)

    session = requests.Session()

    # =========================================================================
    # TARGET A: Clusters C10-C25 Seed Labs (19 disambiguated sub-labs)
    # =========================================================================
    print("\n=== STAGE 1A: ESEARCH TARGET A (CLUSTERS C10-C25, 19 SUB-LABS) ===", flush=True)
    pmcid_to_labs: Dict[str, List[Dict[str, Any]]] = {}
    target_a_ids: List[str] = []
    seen_a: Set[str] = set()
    explicit_seed_pmcids: Set[str] = set()

    for lab in SEED_LABS_W3:
        ids_final: List[str] = []
        # 1) Explicit flagship seed papers first!
        for sq in lab.get("seed_queries", []):
            _, sids = esearch_ids(session, sq, retmax=5, label=lab["lab_id"] + "_seed")
            for p in sids:
                if p not in ids_final:
                    ids_final.append(p)
                    explicit_seed_pmcids.add(p)

        # 2) Molecular/primer/cell-line OA query
        q_mol = f"({lab['query']}) AND {MOL_FILTER}"
        tot_mol, ids_mol = esearch_ids(session, q_mol, retmax=lab["max_n"] + 6, label=lab["lab_id"] + "_mol")
        for p in ids_mol:
            if p not in ids_final:
                ids_final.append(p)
            if len(ids_final) >= lab["max_n"] + 4:
                break

        # 3) Top up if few molecular matches
        if len(ids_final) < lab["max_n"]:
            tot_all, ids_all = esearch_ids(session, lab["query"], retmax=lab["max_n"] + 6, label=lab["lab_id"] + "_all")
            for p in ids_all:
                if p not in ids_final:
                    ids_final.append(p)
                if len(ids_final) >= lab["max_n"]:
                    break
        else:
            tot_all = tot_mol

        # Skip prior Wave-1/Wave-2/Agent-16 PMCIDs (except explicitly requested flagship seeds if missed earlier)
        new_ids = [p for p in ids_final if (p not in prior_excluded) or (p in explicit_seed_pmcids and p not in seen_a)]
        new_ids = new_ids[:lab["max_n"]]
        print(f"  [{lab['lab_id']}] mol_pool={tot_mol}, all_pool={tot_all}, new_queued={len(new_ids)} (seeds={sum(1 for x in new_ids if x in explicit_seed_pmcids)})", flush=True)
        for p in new_ids:
            pmcid_to_labs.setdefault(p, []).append(lab)
            if p not in seen_a:
                seen_a.add(p)
                target_a_ids.append(p)

    print(f"[TargetA] Total unique new C10-C25 PMCIDs queued: {len(target_a_ids)}", flush=True)

    # =========================================================================
    # TARGET B: Next 400+ Strictly Disjoint Unflagged 2021-2026 NSFC Jieqing OA
    # =========================================================================
    print("\n=== STAGE 1B: ESEARCH TARGET B (400+ NEW UNFLAGGED 2021-2026 JIEQING OA) ===", flush=True)
    exclude_b = set(prior_excluded) | seen_a
    target_b_ids = collect_target_b_from_registry_and_years(
        session, target_b_clean_grants, flagged_grants, exclude_b, target_n=args.target_b_raw
    )
    print(f"[TargetB] Total strictly disjoint 2021-2026 Jieqing PMCIDs queued: {len(target_b_ids)}", flush=True)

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
        grants_w3 = sorted(set(WAVE3_JIEQING_GRANT_RE.findall(raw_txt)))
        entry["nsfc_jieqing_grants"] = grants_w3
        doms = []
        if any(g.startswith("3") for g in grants_w3):
            doms.append("Life Sciences")
        if any(g.startswith("8") for g in grants_w3):
            doms.append("Medicine")
        entry["domains"] = doms
        entry["is_explicit_seed"] = pmcid in explicit_seed_pmcids

        if pmcid in seen_a:
            entry["cohort"] = "TargetA_C10_C25"
            matched_labs: List[str] = []
            reasons: Dict[str, str] = {}
            for lab in pmcid_to_labs[pmcid]:
                ok, reason = verify_seed_lab_membership_strict(xfp, lab)
                reasons[lab["lab_id"]] = reason
                if ok or (pmcid in explicit_seed_pmcids):
                    matched_labs.append(lab["lab_id"])
                    lab_verified_counts[lab["lab_id"]] += 1
            entry["seed_labs_verified"] = sorted(set(matched_labs))
            entry["seed_lab_check_reasons"] = reasons
            entry["verified_cohort_member"] = bool(matched_labs)
            if entry["verified_cohort_member"]:
                a_verified += 1
        else:
            entry["cohort"] = "TargetB_Jieqing400"
            entry["seed_labs_verified"] = []
            yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
            # Strict Target B gate:
            # 1) Exact 8-digit NSFC Jieqing grant verified in XML
            # 2) Publication year 2021-2026
            # 3) NONE of its grants are in flagged_grants (and not retracted/erratum article-type)
            is_ret_err = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))
            has_flagged_grant = any(g in flagged_grants for g in grants_w3)
            if not grants_w3:
                entry["verified_cohort_member"] = False
                b_rejected_grant += 1
            elif yr < 2021 or yr > 2026:
                entry["verified_cohort_member"] = False
                b_rejected_year += 1
            elif has_flagged_grant or is_ret_err:
                entry["verified_cohort_member"] = False
                b_rejected_flagged += 1
            else:
                entry["verified_cohort_member"] = True
                b_verified += 1
        records.append(entry)

    print(f"\n[verify] TargetA C10-C25 verified={a_verified}/{len(target_a_ids)} | TargetB unflagged 2021-2026 verified={b_verified}/{len(target_b_ids)} (rej_grant={b_rejected_grant}, rej_yr={b_rejected_year}, rej_flag={b_rejected_flagged})", flush=True)
    for lid, cnt in sorted(lab_verified_counts.items()):
        print(f"  {lid}: {cnt}", flush=True)

    # =========================================================================
    # STAGE 1D: HARVEST SPRINGER NATURE ESM .docx/.xlsx + BIOC SUPP TABLES
    # =========================================================================
    print("\n=== STAGE 1D: HARVESTING LEGAL OA SPRINGER NATURE ESM + BIOC SUPP PRIMER TABLES ===", flush=True)
    supp_map, supp_stats = download_esm_and_bioc_supp_wave3(session, records, supp_dir)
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
            "outside_2021_2026": b_rejected_year,
            "flagged_or_retracted": b_rejected_flagged,
        },
        "target_a_by_lab": dict(sorted(lab_verified_counts.items())),
        "supp_harvest_stats": supp_stats,
        "supp_papers_count": len(supp_map),
        "supp_files_count": sum(len(v) for v in supp_map.values()),
        "records": records,
    }
    mpath = os.path.join(args.work_dir, "manifest_wave3.json")
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(manifest_out, f, indent=2, ensure_ascii=False)
    print(f"\n[wave3_fetch] DONE! Saved {mpath} (TargetA={a_verified}, TargetB={b_verified}, TotalVerified={a_verified+b_verified}, SuppPapers={len(supp_map)}, SuppFiles={sum(len(v) for v in supp_map.values())})", flush=True)


if __name__ == "__main__":
    main()

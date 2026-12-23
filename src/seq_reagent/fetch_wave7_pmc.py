#!/usr/bin/env python3
"""Wave-7 R1 Live Hunt Stage 1:
- ZERO overlap against ALL prior audited PMCIDs across ALL 9 prior sweep_seq_* directories
  (Wave-1..Wave-6 + Wave-6 topup_bc + Wave-5 topup_b + Wave-3 sidecar + Agent-16 = 4,871+ PMCIDs!).
- Target A (TargetA_C88_C118, target ~300 strictly disambiguated OA papers across 10 newest C88-C118 hubs):
    AMU + CAMS Bo Huang, Fudan BasicMed/Zhongshan, Soochow 1st Hosp (Yue Han/Depei Wu/Xuesong Zhu/Huilin Yang),
    WMU FGF (Xiaokun Li/Zhifeng Huang/Guang Liang), PLA 301 (Weidong Han/Peifu Tang),
    ECUST (Linyong Zhu/Changsheng Liu/Yi Yang), Southwest Univ (SWU),
    Yunnan Univ (Chonglin Yang/Chenggang Zou/Bin Liang), CQMU & JLU 1st Hosp, BNU (Youjun Wang).
- Target B (TargetB_CN_Flagship_2024_2026, target ~350 verified unflagged 2024-2026 CN Jieqing/flagship OA).
- Target C1 (TargetC1_USEU_Next6_Control, EXACT N=100 NEW Western Top-6 external control — doubling US/EU to N=200!):
    UCSF/UC Berkeley, Johns Hopkins, Rockefeller/Columbia, ETH Zurich, EMBL, Francis Crick (0 mainland CN senior authors!).
- Target C2 (TargetC2_EastAsia_NonCN_Control, EXACT N=50 WORLD-FIRST East Asia non-mainland external control!):
    HK Top-3 (HKU/CUHK/HKUST, n=15), Japan (UTokyo/Kyoto, n=15), Korea (SNU/KAIST, n=10), Taiwan (NTU/Academia Sinica, n=10)
    with ZERO mainland China senior authors or NSFC grants!
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter
from typing import Any, Dict, List, Set, Tuple

import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from fetch_jieqing_pmc import (
    BIOC_SUPPL_URL,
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
from fetch_wave5_pmc import SPRINGER_ESM_TA, esearch_ids_post
from fetch_wave6_pmc import FLAGSHIP_ALL_TA, MAINLAND_CHINA_RE

# ==============================================================================
# TARGET A: 10 Clinical & University Serial-L1 Hubs (C88-C118)
# ==============================================================================
SEED_LABS_W7: List[Dict[str, Any]] = [
    {
        "lab_id": "C88_AMU_CAMS_HuangBo",
        "cluster": "C88-C90",
        "pi_label": "AMU 6 Groups + CAMS Bo Huang",
        "query": '((("Huang, Bo"[Author] AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union Medical College"[Affiliation] OR "Institute of Basic Medical Sciences"[Affiliation])) OR (("Bian, Xiu-Wu"[Author] OR "Bian, Xiuwu"[Author] OR "Wu, Yuzhang"[Author] OR "Zhou, Zhou"[Author] OR "Jiang, Jianxin"[Author] OR "Li, Yong"[Author] OR "Chen, Lin"[Author] OR "Yu, Shicang"[Author] OR "Zou, Quanming"[Author]) AND ("Army Medical University"[Affiliation] OR "Third Military Medical University"[Affiliation] OR "Southwest Hospital"[Affiliation] OR "Daping Hospital"[Affiliation] OR "Xinqiao Hospital"[Affiliation])))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("huang", "bo"), ("bian", "xiuwu"), ("bian", "xiu"), ("wu", "yuzhang"), ("zhou", "zhou"), ("jiang", "jianxin"), ("li", "yong"), ("chen", "lin"), ("yu", "shicang"), ("zou", "quanming")],
        "aff_re": r"army\s+medical\s+university|third\s+military\s+medical|southwest\s+hospital|daping\s+hospital|xinqiao\s+hospital|chinese\s+academy\s+of\s+medical\s+sciences|peking\s+union\s+medical",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 38,
    },
    {
        "lab_id": "C91_Fudan_BasicMed_Zhongshan",
        "cluster": "C91-C93",
        "pi_label": "Fudan BasicMed & Zhongshan Hosp (Fan Jia / Zhou Jian / Gao Qiang / Ge Junbo / Lei Qunying / Tang Qiqun)",
        "query": '(("Fan, Jia"[Author] OR "Zhou, Jian"[Author] OR "Gao, Qiang"[Author] OR "Ge, Junbo"[Author] OR "Lei, Qunying"[Author] OR "Tang, Qiqun"[Author] OR "Dang, Yongjun"[Author]) AND ("Zhongshan Hospital"[Affiliation] OR "School of Basic Medical Sciences, Fudan"[Affiliation] OR "Fudan University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("fan", "jia"), ("zhou", "jian"), ("gao", "qiang"), ("ge", "junbo"), ("lei", "qunying"), ("tang", "qiqun"), ("dang", "yongjun")],
        "aff_re": r"zhongshan\s+hospital|fudan\s+university|shanghai\s+medical\s+college",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 34,
    },
    {
        "lab_id": "C94_Soochow_1stHosp",
        "cluster": "C94-C96",
        "pi_label": "Soochow Univ 1st Affil Hosp (Yue Han / Depei Wu / Xuesong Zhu / Huilin Yang)",
        "query": '(("Han, Yue"[Author] OR "Wu, Depei"[Author] OR "Zhu, Xuesong"[Author] OR "Yang, Huilin"[Author]) AND ("First Affiliated Hospital of Soochow University"[Affiliation] OR "Soochow University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("han", "yue"), ("wu", "depei"), ("zhu", "xuesong"), ("yang", "huilin")],
        "aff_re": r"soochow\s+university|suzhou\s+medical\s+college",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 32,
    },
    {
        "lab_id": "C97_WMU_FGF",
        "cluster": "C97-C99",
        "pi_label": "WMU FGF Hub (Xiaokun Li / Zhifeng Huang / Guang Liang)",
        "query": '(("Li, Xiaokun"[Author] OR "Huang, Zhifeng"[Author] OR "Liang, Guang"[Author]) AND ("Wenzhou Medical University"[Affiliation] OR "Hangzhou Medical College"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("li", "xiaokun"), ("huang", "zhifeng"), ("liang", "guang")],
        "aff_re": r"wenzhou\s+medical\s+university|hangzhou\s+medical\s+college",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 32,
    },
    {
        "lab_id": "C100_PLA301",
        "cluster": "C100-C102",
        "pi_label": "Chinese PLA General Hospital 301 (Weidong Han / Peifu Tang)",
        "query": '(("Han, Weidong"[Author] OR "Tang, Peifu"[Author]) AND ("Chinese PLA General Hospital"[Affiliation] OR "PLA General Hospital"[Affiliation] OR "Medical School of Chinese PLA"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("han", "weidong"), ("tang", "peifu")],
        "aff_re": r"pla\s+general\s+hospital|chinese\s+pla|301\s+hospital",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 30,
    },
    {
        "lab_id": "C103_ECUST",
        "cluster": "C103-C105",
        "pi_label": "ECUST (Linyong Zhu / Changsheng Liu / Yi Yang)",
        "query": '(("Zhu, Linyong"[Author] OR "Liu, Changsheng"[Author] OR "Yang, Yi"[Author]) AND ("East China University of Science and Technology"[Affiliation] OR "ECUST"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhu", "linyong"), ("liu", "changsheng"), ("yang", "yi")],
        "aff_re": r"east\s+china\s+university\s+of\s+science\s+and\s+technology|ecust",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 30,
    },
    {
        "lab_id": "C106_SWU",
        "cluster": "C106-C108",
        "pi_label": "Southwest University SWU (Chongqing)",
        "query": '("Southwest University"[Affiliation] AND "Chongqing"[Affiliation]) AND 2021:2026[pdat] AND open access[filter]',
        "author_checks": [],  # Institutional hub — strict affiliation match on Southwest University + Chongqing
        "aff_re": r"southwest\s+university.*chongqing|chongqing.*southwest\s+university|southwest\s+university",
        "aff_exclude_re": r"southwest\s+medical\s+university|southwest\s+jiaotong|southwest\s+forestry",
        "grant_ids": [],
        "max_n": 28,
        "institutional_mode": True,
    },
    {
        "lab_id": "C109_YNU",
        "cluster": "C109-C111",
        "pi_label": "Yunnan University (Chonglin Yang / Chenggang Zou / Bin Liang)",
        "query": '(("Yang, Chonglin"[Author] OR "Zou, Chenggang"[Author] OR "Liang, Bin"[Author]) AND ("Yunnan University"[Affiliation] OR "Kunming Institute of Zoology"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("yang", "chonglin"), ("zou", "chenggang"), ("liang", "bin")],
        "aff_re": r"yunnan\s+university|kunming\s+institute\s+of\s+zoology",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 28,
    },
    {
        "lab_id": "C112_CQMU_JLU1st",
        "cluster": "C112-C114",
        "pi_label": "CQMU & First Hospital of Jilin University",
        "query": '(("Chongqing Medical University"[Affiliation] OR "First Hospital of Jilin University"[Affiliation]) AND 2022:2026[pdat] AND open access[filter])',
        "author_checks": [],  # Institutional clinical hub — strict CQMU / First Hospital of Jilin Univ check
        "aff_re": r"chongqing\s+medical\s+university|first\s+hospital\s+of\s+jilin\s+university",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 32,
        "institutional_mode": True,
    },
    {
        "lab_id": "C115_BNU_WangYoujun",
        "cluster": "C115-C118",
        "pi_label": "BNU Youjun Wang (+ BNU Life Sciences molecular OA)",
        "query": '(("Wang, Youjun"[Author] AND "Beijing Normal University"[Affiliation]) OR ("College of Life Sciences"[Affiliation] AND "Beijing Normal University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [],  # Prefer Wang Youjun first, fill to 24 from BNU College of Life Sciences
        "aff_re": r"beijing\s+normal\s+university",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 24,
        "institutional_mode": True,
    },
]

# ==============================================================================
# TARGET C1: NEXT 6 WESTERN TOP INSTITUTIONS (EXACT N=100 -> DOUBLING US/EU TO N=200!)
# ==============================================================================
USEU_NEXT6_SPECS: List[Dict[str, Any]] = [
    {
        "inst_id": "UCSF_UCB",
        "cohort": "TargetC1_USEU_Next6_Control",
        "query_aff": '("University of California, San Francisco"[Affiliation] OR "UCSF"[Affiliation] OR "University of California, Berkeley"[Affiliation] OR "UC Berkeley"[Affiliation])',
        "aff_re": r"university\s+of\s+california,?\s*san\s+francisco|\bucsf\b|university\s+of\s+california,?\s*berkeley|\buc\s*berkeley\b",
        "quota": 17,
    },
    {
        "inst_id": "JohnsHopkins",
        "cohort": "TargetC1_USEU_Next6_Control",
        "query_aff": '("Johns Hopkins University"[Affiliation] OR "Johns Hopkins School of Medicine"[Affiliation] OR "Johns Hopkins Hospital"[Affiliation])',
        "aff_re": r"johns\s+hopkins",
        "quota": 17,
    },
    {
        "inst_id": "Rockefeller_Columbia",
        "cohort": "TargetC1_USEU_Next6_Control",
        "query_aff": '("Rockefeller University"[Affiliation] OR "Columbia University"[Affiliation] OR "Columbia University Irving Medical Center"[Affiliation])',
        "aff_re": r"rockefeller\s+university|columbia\s+university",
        "quota": 17,
    },
    {
        "inst_id": "ETH_Zurich",
        "cohort": "TargetC1_USEU_Next6_Control",
        "query_aff": '("ETH Zurich"[Affiliation] OR "ETH Zürich"[Affiliation] OR "Swiss Federal Institute of Technology"[Affiliation])',
        "aff_re": r"\beth\s+z[uü]rich\b|swiss\s+federal\s+institute\s+of\s+technology",
        "quota": 17,
    },
    {
        "inst_id": "EMBL",
        "cohort": "TargetC1_USEU_Next6_Control",
        "query_aff": '("European Molecular Biology Laboratory"[Affiliation] OR "EMBL"[Affiliation])',
        "aff_re": r"european\s+molecular\s+biology\s+laboratory|\bembl\b",
        "quota": 16,
    },
    {
        "inst_id": "FrancisCrick",
        "cohort": "TargetC1_USEU_Next6_Control",
        "query_aff": '("Francis Crick Institute"[Affiliation])',
        "aff_re": r"francis\s+crick\s+institute",
        "quota": 16,
    },
]

# ==============================================================================
# TARGET C2: WORLD-FIRST EAST ASIA NON-MAINLAND BENCHMARK (EXACT N=50, 0 MAINLAND CN SENIOR!)
# ==============================================================================
EASTASIA_NONCN_SPECS: List[Dict[str, Any]] = [
    {
        "inst_id": "HK_Top3",
        "cohort": "TargetC2_EastAsia_NonCN_Control",
        "query_aff": '("University of Hong Kong"[Affiliation] OR "Chinese University of Hong Kong"[Affiliation] OR "Hong Kong University of Science and Technology"[Affiliation])',
        "aff_re": r"university\s+of\s+hong\s+kong|chinese\s+university\s+of\s+hong\s+kong|hong\s+kong\s+university\s+of\s+science\s+and\s+technology|\bhku\b|\bcuhk\b|\bhkust\b",
        "quota": 15,
    },
    {
        "inst_id": "JP_UTokyo_Kyoto",
        "cohort": "TargetC2_EastAsia_NonCN_Control",
        "query_aff": '("University of Tokyo"[Affiliation] OR "Kyoto University"[Affiliation])',
        "aff_re": r"university\s+of\s+tokyo|kyoto\s+university",
        "quota": 15,
    },
    {
        "inst_id": "KR_SNU_KAIST",
        "cohort": "TargetC2_EastAsia_NonCN_Control",
        "query_aff": '("Seoul National University"[Affiliation] OR "Korea Advanced Institute of Science and Technology"[Affiliation] OR "KAIST"[Affiliation])',
        "aff_re": r"seoul\s+national\s+university|korea\s+advanced\s+institute\s+of\s+science\s+and\s+technology|\bkaist\b",
        "quota": 10,
    },
    {
        "inst_id": "TW_NTU_AS",
        "cohort": "TargetC2_EastAsia_NonCN_Control",
        "query_aff": '("National Taiwan University"[Affiliation] OR "Academia Sinica"[Affiliation])',
        "aff_re": r"national\s+taiwan\s+university|academia\s+sinica",
        "quota": 10,
    },
]

# Mainland-China detector that SAFELY handles "Hong Kong, China" / "Hong Kong SAR, China" / "Taiwan, China" / "Republic of China"
NON_MAINLAND_STRIP_RE = re.compile(
    r"(hong\s+kong(?:\s+sar)?\s*,?\s*(?:p\.?\s*r\.?\s*)?china|"
    r"macau(?:\s+sar)?\s*,?\s*(?:p\.?\s*r\.?\s*)?china|"
    r"taiwan\s*,?\s*(?:province\s+of\s+)?china|"
    r"republic\s+of\s+china|"
    r"chinese\s+university\s+of\s+hong\s+kong)",
    re.I,
)
STRICT_MAINLAND_RE = re.compile(
    r"(\bchina\b|\bp\.?\s*r\.?\s*china\b|\bprc\b|beijing|shanghai|guangzhou|shenzhen|wuhan|"
    r"nanjing|hangzhou|chengdu|xi['’]?an|tianjin|chongqing|suzhou|xiamen|changsha|harbin|"
    r"qingdao|jinan|hefei|fuzhou|kunming|zhengzhou|shenyang|dalian|changchun|nanchang|"
    r"guangdong|zhejiang|jiangsu|shandong|sichuan|hubei|hunan|fujian|henan|hebei|shaanxi|"
    r"chinese\s+academy\s+of\s+sciences|tsinghua|peking\s+university|fudan\s+university|"
    r"zhejiang\s+university|sun\s+yat-sen|huazhong|sichuan\s+university|shandong\s+university|"
    r"shanghai\s+jiao\s+tong|central\s+south\s+university|westlake\s+university|"
    r"hku[\s\-]*shenzhen|cuhk[\s\-]*shenzhen|hkust[\s\-]*guangzhou|"
    r"national\s+natural\s+science\s+foundation\s+of\s+china|\bnsfc\b)",
    re.I,
)


def has_mainland_china_affiliation(text: str) -> bool:
    """True iff text mentions mainland China AFTER stripping legitimate HK/Taiwan/Macau suffixes."""
    cleaned = NON_MAINLAND_STRIP_RE.sub(" ", text or "")
    return bool(STRICT_MAINLAND_RE.search(cleaned))


def load_all_prior_pmcids_wave7(audit_root: str, self_dir_name: str = "sweep_seq_jieqing_wave7") -> Tuple[Set[str], Dict[str, int]]:
    excluded: Set[str] = set()
    counts: Dict[str, int] = {}
    for base in sorted(glob.glob(os.path.join(audit_root, "sweep_seq_*"))):
        dname = os.path.basename(base)
        if dname == self_dir_name or not os.path.isdir(base):
            continue
        s: Set[str] = set()
        for xfp in glob.glob(os.path.join(base, "**", "PMC*.xml"), recursive=True):
            s.add(os.path.splitext(os.path.basename(xfp))[0])
        for jf in glob.glob(os.path.join(base, "**", "*manifest*.json"), recursive=True) + glob.glob(os.path.join(base, "**", "*summary*.json"), recursive=True):
            try:
                txt = open(jf, encoding="utf-8", errors="ignore").read()
                s.update(re.findall(r"PMC\d+", txt))
            except Exception:
                pass
        counts[dname] = len(s)
        excluded |= s
    return excluded, counts


def verify_institutional_hub_cn(xml_path: str, lab: Dict[str, Any]) -> Tuple[bool, str]:
    """Verify institutional China hub (when author_checks is empty): research-article + senior/corresp aff matches aff_re and NOT aff_exclude_re."""
    try:
        root = ET.fromstring(open(xml_path, encoding="utf-8", errors="ignore").read())
    except Exception as e:
        return False, f"xml_err:{e}"
    at = (root.attrib.get("article-type") or "").lower()
    if at and at != "research-article":
        return False, f"non_research:{at}"
    aff_map = {a.attrib.get("id", ""): re.sub(r"\s+", " ", "".join(a.itertext())).strip() for a in root.findall(".//aff")}
    contribs = root.findall(".//contrib[@contrib-type='author']")
    corresp_ids = {c.attrib.get("id", "") for c in root.findall(".//corresp")}
    senior_idx = set(range(max(0, len(contribs) - 2), len(contribs)))
    senior_affs = []
    for idx, c in enumerate(contribs):
        is_corr = (c.attrib.get("corresp") == "yes") or any(
            (xr.attrib.get("ref-type") == "corresp") or (xr.attrib.get("rid") in corresp_ids)
            for xr in c.findall(".//xref")
        )
        if is_corr or idx in senior_idx:
            for xr in c.findall(".//xref[@ref-type='aff']"):
                rid = xr.attrib.get("rid", "")
                if rid in aff_map:
                    senior_affs.append(aff_map[rid])
            for ia in c.findall(".//aff"):
                senior_affs.append(re.sub(r"\s+", " ", "".join(ia.itertext())).strip())
    if not senior_affs:
        senior_affs = list(aff_map.values())
    blob = " || ".join(senior_affs)
    if lab.get("aff_exclude_re") and re.search(lab["aff_exclude_re"], blob, re.I):
        return False, "excluded_aff"
    if not re.search(lab["aff_re"], blob, re.I):
        return False, "senior_aff_mismatch"
    return True, f"verified_inst_{lab['lab_id']}"


def verify_intl_control_strict(xml_path: str, spec: Dict[str, Any]) -> Tuple[bool, str, List[str]]:
    """Strict verification for BOTH Target C1 (US/EU Next-6) & Target C2 (East Asia Non-Mainland):
    1) article-type == research-article;
    2) >=1 corresponding or last-2 senior author in target institution;
    3) ZERO corresponding or last-2 senior authors with MAINLAND China affiliation (HK/Taiwan suffixes stripped cleanly!);
    4) ZERO NSFC funding (no mainland China lead grant!).
    """
    try:
        raw = open(xml_path, encoding="utf-8", errors="ignore").read()
        root = ET.fromstring(raw)
    except Exception as e:
        return False, f"xml_parse_err:{e}", []

    art_type = (root.attrib.get("article-type") or "").lower()
    if art_type != "research-article":
        return False, f"not_research_article:{art_type}", []

    aff_map: Dict[str, str] = {}
    for a in root.findall(".//aff"):
        aid = a.attrib.get("id", "")
        aff_map[aid] = re.sub(r"\s+", " ", "".join(a.itertext())).strip()

    contribs = root.findall(".//contrib[@contrib-type='author']")
    if not contribs:
        return False, "no_authors", []

    corresp_ids = {c.attrib.get("id", "") for c in root.findall(".//corresp")}
    senior_indices = set(range(max(0, len(contribs) - 2), len(contribs)))
    senior_affs: List[str] = []
    senior_names: List[str] = []

    for idx, c in enumerate(contribs):
        is_corr = (c.attrib.get("corresp") == "yes") or any(
            (xr.attrib.get("ref-type") == "corresp") or (xr.attrib.get("rid") in corresp_ids)
            for xr in c.findall(".//xref")
        )
        if is_corr or idx in senior_indices:
            sn = c.findtext(".//surname") or ""
            gn = c.findtext(".//given-names") or ""
            senior_names.append(f"{gn} {sn}".strip())
            for xr in c.findall(".//xref[@ref-type='aff']"):
                rid = xr.attrib.get("rid", "")
                if rid in aff_map:
                    senior_affs.append(aff_map[rid])
            for ia in c.findall(".//aff"):
                senior_affs.append(re.sub(r"\s+", " ", "".join(ia.itertext())).strip())

    if not senior_affs:
        senior_affs = list(aff_map.values())

    corresp_texts = [re.sub(r"\s+", " ", "".join(c.itertext())).strip() for c in root.findall(".//corresp")]
    senior_blob = " || ".join(senior_affs + corresp_texts)

    # Check ZERO mainland China senior/corresponding affiliation!
    if has_mainland_china_affiliation(senior_blob):
        return False, "has_mainland_china_senior_author", senior_names

    # Also ensure ZERO NSFC funding (mainland China grant)
    fg_txt = " ".join("".join(fg.itertext()) for fg in root.findall(".//funding-group"))
    if re.search(r"National\s+Natural\s+Science\s+Foundation\s+of\s+China|\bNSFC\b", fg_txt, re.I):
        return False, "has_nsfc_funding", senior_names

    # Check target institution match on senior authors!
    if not re.search(spec["aff_re"], senior_blob, re.I):
        return False, f"senior_not_in_{spec['inst_id']}", senior_names

    return True, f"verified_{spec['inst_id']}_zero_mainland_cn_senior", senior_names


def collect_target_b_wave7(
    session: requests.Session,
    unflagged_grants: Set[str],
    exclude_set: Set[str],
    target_n: int = 405,
) -> List[str]:
    """Collect ~405 strictly disjoint 2024-2026 unflagged Chinese NSFC Jieqing / flagship biomedical OA PMCIDs -> ~350+ verified."""
    collected: List[str] = []
    seen = set(exclude_set)

    # Pass 1: Broad 2024-2026 NSFC Jieqing Dept 3 + Dept 8 (ESM + Supp-Primer)
    print(f"[TargetB-W7] PASS 1: 2024-2026 NSFC Jieqing Dept 3+8 ESM+Supp-Primer (target={target_n})...", flush=True)
    med_g = " OR ".join(f"{y}25*[Text Word]" for y in range(818, 826))
    life_g = " OR ".join(f"{y}25*[Text Word]" for y in range(318, 326))
    for lbl, g_expr in [("Med24_26_Flag", med_g), ("Life24_26_Flag", life_g), ("Med24_26_All", med_g), ("Life24_26_All", life_g)]:
        if len(collected) >= 180:
            break
        extra = f"AND {FLAGSHIP_ALL_TA}" if lbl.endswith("_Flag") else ""
        q = f"({g_expr}) AND 2024:2026[pdat] AND open access[filter] {extra} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
        for st in (0, 120, 260, 420, 580):
            if len(collected) >= 180:
                break
            tot, ids = esearch_ids_post(session, q, retmax=120, retstart=st, label=f"tb7_{lbl}@{st}")
            added = 0
            for p in ids:
                if p not in seen:
                    seen.add(p); collected.append(p); added += 1
                    if len(collected) >= 180:
                        break
            print(f"  [TB-P1:{lbl}@{st}] pool={tot} added={added} cum={len(collected)}/{target_n}", flush=True)
            if st + 120 >= tot:
                break

    # Pass 2: 2024-2026 Chinese Flagship Biomedical OA (Nature Portfolio / EMBO / Sci Adv / Adv Sci + Supp-Primer + HM)
    if len(collected) < target_n:
        print(f"[TargetB-W7] PASS 2: 2024-2026 Chinese Flagship Biomedical OA ({len(collected)}/{target_n})...", flush=True)
        for yr in ("2026", "2025", "2024"):
            if len(collected) >= target_n:
                break
            q = f'"China"[Affiliation] AND {yr}:{yr}[pdat] AND open access[filter] AND {FLAGSHIP_ALL_TA} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}'
            for st in (0, 180, 360, 540, 720):
                if len(collected) >= target_n:
                    break
                tot, ids = esearch_ids_post(session, q, retmax=150, retstart=st, label=f"tb7_p2_{yr}@{st}")
                added = 0
                for p in ids:
                    if p not in seen:
                        seen.add(p); collected.append(p); added += 1
                        if len(collected) >= target_n:
                            break
                print(f"  [TB-P2:{yr}@{st}] pool={tot} added={added} cum={len(collected)}/{target_n}", flush=True)
                if st + 150 >= tot:
                    break

    return collected[:target_n]


def collect_target_c_group(
    session: requests.Session,
    specs: List[Dict[str, Any]],
    exclude_set: Set[str],
    group_label: str,
    buf_mult: float = 2.2,
    not_china_clause: bool = True,
) -> Tuple[List[str], Dict[str, Dict[str, Any]]]:
    collected: List[str] = []
    pmcid_to_spec: Dict[str, Dict[str, Any]] = {}
    seen = set(exclude_set)

    print(f"\n=== STAGE 1C-SEARCH: {group_label} (2024-2026 FLAGSHIP OA) ===", flush=True)
    for spec in specs:
        need_raw = int(spec["quota"] * buf_mult) + 6
        not_cn = ' NOT "China"[Affiliation]' if not_china_clause else ""
        # For HK/TW, avoid NOT "China"[Affiliation] because PMC indexes "Hong Kong, China"! Instead filter out major mainland cities!
        if not not_china_clause and spec["inst_id"] in ("HK_Top3", "TW_NTU_AS"):
            not_cn = ' NOT "Beijing"[Affiliation] NOT "Shanghai"[Affiliation] NOT "Guangzhou"[Affiliation] NOT "Shenzhen"[Affiliation] NOT "Wuhan"[Affiliation] NOT "Nanjing"[Affiliation]'
        q = (
            f'({spec["query_aff"]}){not_cn} AND 2024:2026[pdat] '
            f'AND open access[filter] AND {FLAGSHIP_ALL_TA} AND {SUPP_PRIMER_FILTER} '
            f'AND {HM_FILTER} {EXCLUDE_NON_HM}'
        )
        tot, ids = esearch_ids_post(session, q, retmax=max(60, need_raw + 25), label=f"intl_{spec['inst_id']}")
        added = 0
        for p in ids:
            if p not in seen:
                seen.add(p)
                collected.append(p)
                pmcid_to_spec[p] = spec
                added += 1
                if added >= need_raw:
                    break
        # Fallback without SUPP_PRIMER_FILTER if pool is tight (e.g., Taiwan/Korea)
        if added < need_raw:
            q2 = (
                f'({spec["query_aff"]}){not_cn} AND 2023:2026[pdat] '
                f'AND open access[filter] AND {FLAGSHIP_ALL_TA} AND {MOL_FILTER} '
                f'AND {HM_FILTER} {EXCLUDE_NON_HM}'
            )
            tot2, ids2 = esearch_ids_post(session, q2, retmax=max(60, need_raw + 20), label=f"intl_{spec['inst_id']}_fb")
            for p in ids2:
                if p not in seen:
                    seen.add(p)
                    collected.append(p)
                    pmcid_to_spec[p] = spec
                    added += 1
                    if added >= need_raw:
                        break
            print(f"  [{spec['inst_id']:20s}] pool={tot:5d} (fb={tot2:5d}) raw_queued={added:2d} (target_verified={spec['quota']})", flush=True)
        else:
            print(f"  [{spec['inst_id']:20s}] pool={tot:5d} raw_queued={added:2d} (target_verified={spec['quota']})", flush=True)

    return collected, pmcid_to_spec


def download_esm_and_bioc_supp_wave7(
    session: requests.Session,
    records: List[Dict[str, Any]],
    supp_dir: str,
) -> Tuple[Dict[str, List[str]], Dict[str, int]]:
    os.makedirs(supp_dir, exist_ok=True)
    downloaded_map: Dict[str, List[str]] = {}
    stats = Counter()

    def _run_esm(subset: List[Dict[str, Any]], cap: int, tag: str) -> None:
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
                time.sleep(0.18)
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
                if idx <= 8 or idx % 25 == 0:
                    print(f"  [ESM:{tag} {idx}/{min(len(cands), cap)}] {pmcid}: {[os.path.basename(x) for x in saved]}", flush=True)

    def _run_bioc(subset: List[Dict[str, Any]], cap: int, tag: str) -> None:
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
                if idx <= 8 or idx % 15 == 0:
                    print(f"  [BioC:{tag} {idx}/{min(len(cands), cap)}] {pmcid}: {[os.path.basename(x) for x in saved]}", flush=True)

    for coh, esm_cap, bioc_cap, tag in [
        ("TargetA_C88_C118", 200, 45, "TargetA"),
        ("TargetB_CN_Flagship_2024_2026", 240, 45, "TargetB"),
        ("TargetC1_USEU_Next6_Control", 100, 30, "TargetC1_USEU"),
        ("TargetC2_EastAsia_NonCN_Control", 50, 20, "TargetC2_EastAsia"),
    ]:
        sub = [r for r in records if r["cohort"] == coh]
        _run_esm(sub, esm_cap, tag)
        _run_bioc(sub, bioc_cap, tag)

    print(f"[supp_w7] Complete: {len(downloaded_map)} papers, {sum(len(v) for v in downloaded_map.values())} files | stats={dict(stats)}", flush=True)
    return downloaded_map, dict(stats)


def select_exact_quota(
    passing_by_inst: Dict[str, List[Dict[str, Any]]],
    specs: List[Dict[str, Any]],
    exact_total: int,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    selected: List[Dict[str, Any]] = []
    overflow: List[Dict[str, Any]] = []
    for sp in specs:
        iid = sp["inst_id"]
        pool = passing_by_inst[iid]
        pool.sort(key=lambda e: (0 if e.get("has_supp_primer_mention") else 1, -int(e.get("year") or 0), e["pmcid"]))
        selected.extend(pool[:sp["quota"]])
        overflow.extend(pool[sp["quota"]:])
    if len(selected) < exact_total and overflow:
        need = exact_total - len(selected)
        selected.extend(overflow[:need])
        overflow = overflow[need:]
    elif len(selected) > exact_total:
        overflow = selected[exact_total:] + overflow
        selected = selected[:exact_total]
    return selected, overflow


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-7 Fetcher: Target A (C88-C118, ~300) + Target B (CN 2024-2026, ~350) + Target C1 (USEU Next-6, N=100) + Target C2 (East Asia Non-CN, N=50).")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave7")
    parser.add_argument("--audit-root", default="/home/auditor/data4/paper_audit")
    parser.add_argument("--registry-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/jieqing_pis_summary.csv")
    parser.add_argument("--target-b-raw", type=int, default=405)
    parser.add_argument("--target-c1-exact", type=int, default=100)
    parser.add_argument("--target-c2-exact", type=int, default=50)
    args = parser.parse_args()

    os.makedirs(args.work_dir, exist_ok=True)
    xml_dir = os.path.join(args.work_dir, "pmc_xml")
    supp_dir = os.path.join(args.work_dir, "supp_files")

    prior_excluded, prior_counts = load_all_prior_pmcids_wave7(args.audit_root)
    print(f"[wave7_fetch] Loaded {len(prior_excluded)} unique prior PMCIDs to exclude: {prior_counts}", flush=True)

    unflagged_grants, flagged_grants, _ = load_jieqing_registry(args.registry_csv)
    session = requests.Session()

    # 1A. TARGET A (C88-C118)
    print("\n=== STAGE 1A: POST ESEARCH TARGET A (C88-C118, 10 CLINICAL/UNIV HUBS) ===", flush=True)
    pmcid_to_labs: Dict[str, List[Dict[str, Any]]] = {}
    target_a_ids: List[str] = []
    seen_a: Set[str] = set()

    for lab in SEED_LABS_W7:
        ids_cand: List[str] = []
        q_esm = f"({lab['query']}) AND {FLAGSHIP_ALL_TA} AND {MOL_FILTER}"
        tot_esm, ids_esm = esearch_ids_post(session, q_esm, retmax=100, label=lab["lab_id"] + "_esm")
        for p in ids_esm:
            if p not in prior_excluded and p not in ids_cand:
                ids_cand.append(p)
        if len(ids_cand) < lab["max_n"]:
            q_mol = f"({lab['query']}) AND {MOL_FILTER}"
            tot_mol, ids_mol = esearch_ids_post(session, q_mol, retmax=120, label=lab["lab_id"] + "_mol")
            for p in ids_mol:
                if p not in prior_excluded and p not in ids_cand:
                    ids_cand.append(p)
        else:
            tot_mol = tot_esm
        if len(ids_cand) < lab["max_n"]:
            tot_all, ids_all = esearch_ids_post(session, lab["query"], retmax=120, label=lab["lab_id"] + "_all")
            for p in ids_all:
                if p not in prior_excluded and p not in ids_cand:
                    ids_cand.append(p)
        else:
            tot_all = tot_mol
        # Fetch +6 extra for institutional hubs in case a few are reviews
        raw_cap = lab["max_n"] + (6 if lab.get("institutional_mode") else 2)
        new_ids = ids_cand[:raw_cap]
        print(f"  [{lab['lab_id']:28s}] esm={tot_esm:4d}, mol={tot_mol:4d}, all={tot_all:4d}, fresh_disjoint={len(new_ids):2d}", flush=True)
        for p in new_ids:
            pmcid_to_labs.setdefault(p, []).append(lab)
            if p not in seen_a:
                seen_a.add(p)
                target_a_ids.append(p)

    # 1B. TARGET B (2024-2026 CN Baseline)
    print("\n=== STAGE 1B: POST ESEARCH TARGET B (~350+ VERIFIED 2024-2026 CN BASELINE) ===", flush=True)
    exclude_b = prior_excluded | seen_a
    target_b_ids = collect_target_b_wave7(session, unflagged_grants, exclude_b, target_n=args.target_b_raw)
    seen_b = set(target_b_ids)

    # 1C1. TARGET C1 (US/EU Next-6 External Control -> EXACT N=100)
    exclude_c1 = exclude_b | seen_b
    target_c1_ids, pmcid_to_c1 = collect_target_c_group(
        session, USEU_NEXT6_SPECS, exclude_c1, "TARGET C1: US/EU NEXT-6 CONTROL (N=100)", buf_mult=2.0, not_china_clause=True
    )
    seen_c1 = set(target_c1_ids)

    # 1C2. TARGET C2 (East Asia Non-Mainland Control -> EXACT N=50)
    exclude_c2 = exclude_c1 | seen_c1
    target_c2_ids, pmcid_to_c2 = collect_target_c_group(
        session, EASTASIA_NONCN_SPECS, exclude_c2, "TARGET C2: EAST ASIA NON-MAINLAND CONTROL (N=50)", buf_mult=2.5, not_china_clause=False
    )
    seen_c2 = set(target_c2_ids)

    # HARD ZERO-OVERLAP INVARIANT
    all_ids = target_a_ids + target_b_ids + target_c1_ids + target_c2_ids
    assert not (set(all_ids) & prior_excluded), "FATAL: Prior overlap detected!"
    assert len(all_ids) == len(set(all_ids)), "FATAL: Internal cohort overlap detected!"
    print(f"\n=== STAGE 1D: EFETCH {len(all_ids)} JATS XMLs (A={len(target_a_ids)}, B={len(target_b_ids)}, C1_raw={len(target_c1_ids)}, C2_raw={len(target_c2_ids)}; 0 OVERLAP!) ===", flush=True)
    saved_map = fetch_xml_batches(session, all_ids, xml_dir, batch_size=20)
    print(f"[efetch] Total XMLs saved: {len(saved_map)}", flush=True)

    # STRICT POST-XML VERIFICATION
    records: List[Dict[str, Any]] = []
    lab_verified_counts = Counter()
    c1_inst_counts = Counter()
    c2_inst_counts = Counter()
    b_rej = Counter()
    c1_rej = Counter()
    c2_rej = Counter()
    a_ver = b_ver = b_jq = c1_ver = c2_ver = 0

    c1_passing: Dict[str, List[Dict[str, Any]]] = {sp["inst_id"]: [] for sp in USEU_NEXT6_SPECS}
    c2_passing: Dict[str, List[Dict[str, Any]]] = {sp["inst_id"]: [] for sp in EASTASIA_NONCN_SPECS}

    for pmcid in all_ids:
        xfp = saved_map.get(pmcid)
        if not xfp or not os.path.isfile(xfp):
            continue
        entry = parse_xml_manifest_entry(xfp)
        if not entry:
            continue
        raw_txt = open(xfp, "r", encoding="utf-8", errors="ignore").read()
        grants = sorted(set(WAVE3_JIEQING_GRANT_RE.findall(raw_txt)))
        entry["nsfc_jieqing_grants"] = grants
        doms = []
        if any(g.startswith("3") for g in grants): doms.append("Life Sciences")
        if any(g.startswith("8") for g in grants): doms.append("Medicine")
        entry["domains"] = doms

        if pmcid in seen_a:
            entry["cohort"] = "TargetA_C88_C118"
            entry["is_intl_control"] = False
            matched_labs = []
            reasons = {}
            for lab in pmcid_to_labs[pmcid]:
                if lab_verified_counts[lab["lab_id"]] >= lab["max_n"]:
                    reasons[lab["lab_id"]] = "hub_cap_reached"
                    continue
                if lab.get("institutional_mode"):
                    ok, reason = verify_institutional_hub_cn(xfp, lab)
                else:
                    ok, reason = verify_seed_lab_membership_strict(xfp, lab)
                reasons[lab["lab_id"]] = reason
                if ok:
                    matched_labs.append(lab["lab_id"])
                    lab_verified_counts[lab["lab_id"]] += 1
            entry["seed_labs_verified"] = sorted(set(matched_labs))
            entry["seed_lab_check_reasons"] = reasons
            entry["verified_cohort_member"] = bool(matched_labs)
            if entry["verified_cohort_member"]:
                a_ver += 1
            records.append(entry)

        elif pmcid in seen_b:
            entry["cohort"] = "TargetB_CN_Flagship_2024_2026"
            entry["is_intl_control"] = False
            entry["seed_labs_verified"] = []
            yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
            is_ret = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))
            has_flg = any(g in flagged_grants for g in grants)
            try:
                at = (ET.fromstring(raw_txt).attrib.get("article-type") or "").lower()
            except Exception:
                at = ""
            has_cn_aff = has_mainland_china_affiliation(" ".join(entry.get("affiliations") or []))
            if yr < 2024 or yr > 2026:
                entry["verified_cohort_member"] = False; b_rej["outside_2024_2026"] += 1
            elif has_flg or is_ret:
                entry["verified_cohort_member"] = False; b_rej["flagged_or_retracted"] += 1
            elif at and at != "research-article":
                entry["verified_cohort_member"] = False; b_rej[f"non_research:{at}"] += 1
            elif not grants and not has_cn_aff:
                entry["verified_cohort_member"] = False; b_rej["no_mainland_cn_aff_or_grant"] += 1
            else:
                entry["verified_cohort_member"] = True
                entry["target_b_subtier"] = "NSFC_Jieqing_2024_2026" if grants else "CN_Flagship_OA_2024_2026"
                b_ver += 1
                if grants:
                    b_jq += 1
            records.append(entry)

        elif pmcid in seen_c1:
            spec = pmcid_to_c1[pmcid]
            entry["cohort"] = "TargetC1_USEU_Next6_Control"
            entry["is_intl_control"] = True
            entry["intl_region"] = "USEU_Next6"
            entry["seed_labs_verified"] = []
            entry["intl_institution"] = spec["inst_id"]
            yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
            is_ret = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))
            if yr < 2023 or yr > 2026 or is_ret:
                entry["verified_cohort_member"] = False; c1_rej["bad_year_or_retracted"] += 1; records.append(entry)
            else:
                ok, reason, senior_names = verify_intl_control_strict(xfp, spec)
                entry["intl_check_reason"] = reason
                entry["intl_senior_authors"] = senior_names
                if ok:
                    c1_passing[spec["inst_id"]].append(entry)
                else:
                    entry["verified_cohort_member"] = False; c1_rej[reason] += 1; records.append(entry)

        else:
            spec = pmcid_to_c2[pmcid]
            entry["cohort"] = "TargetC2_EastAsia_NonCN_Control"
            entry["is_intl_control"] = True
            entry["intl_region"] = "EastAsia_NonCN"
            entry["seed_labs_verified"] = []
            entry["intl_institution"] = spec["inst_id"]
            yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
            is_ret = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))
            if yr < 2023 or yr > 2026 or is_ret:
                entry["verified_cohort_member"] = False; c2_rej["bad_year_or_retracted"] += 1; records.append(entry)
            else:
                ok, reason, senior_names = verify_intl_control_strict(xfp, spec)
                entry["intl_check_reason"] = reason
                entry["intl_senior_authors"] = senior_names
                if ok:
                    c2_passing[spec["inst_id"]].append(entry)
                else:
                    entry["verified_cohort_member"] = False; c2_rej[reason] += 1; records.append(entry)

    # Select exact balanced quotas for C1 (N=100) and C2 (N=50)
    sel_c1, ov_c1 = select_exact_quota(c1_passing, USEU_NEXT6_SPECS, args.target_c1_exact)
    for e in sel_c1:
        e["verified_cohort_member"] = True; c1_inst_counts[e["intl_institution"]] += 1; c1_ver += 1; records.append(e)
    for e in ov_c1:
        e["verified_cohort_member"] = False; e["intl_check_reason"] = "quota_overflow"; records.append(e)

    sel_c2, ov_c2 = select_exact_quota(c2_passing, EASTASIA_NONCN_SPECS, args.target_c2_exact)
    for e in sel_c2:
        e["verified_cohort_member"] = True; c2_inst_counts[e["intl_institution"]] += 1; c2_ver += 1; records.append(e)
    for e in ov_c2:
        e["verified_cohort_member"] = False; e["intl_check_reason"] = "quota_overflow"; records.append(e)

    print(
        f"\n[verify] TargetA={a_ver}/{len(target_a_ids)} | TargetB={b_ver}/{len(target_b_ids)} (Jieqing={b_jq}, rej={dict(b_rej)}) "
        f"| TargetC1_USEU={c1_ver}/{len(target_c1_ids)} ({dict(c1_inst_counts)}, rej={dict(c1_rej)}) "
        f"| TargetC2_EastAsia={c2_ver}/{len(target_c2_ids)} ({dict(c2_inst_counts)}, rej={dict(c2_rej)})",
        flush=True,
    )
    for lid, cnt in sorted(lab_verified_counts.items()):
        print(f"  [TargetA] {lid}: {cnt}", flush=True)

    print("\n=== STAGE 1E: HARVESTING SPRINGER NATURE ESM .docx/.xlsx + BIOC SUPP TABLES (ALL 4 TRACKS!) ===", flush=True)
    supp_map, supp_stats = download_esm_and_bioc_supp_wave7(session, records, supp_dir)
    for r in records:
        r["downloaded_supp_files"] = supp_map.get(r["pmcid"], [])

    manifest_out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prior_excluded_counts": prior_counts,
        "prior_excluded_unique_total": len(prior_excluded),
        "total_xmls": len(records),
        "target_a_verified": a_ver,
        "target_b_verified": b_ver,
        "target_b_jieqing_verified": b_jq,
        "target_b_rejections": dict(b_rej),
        "target_c1_useu_verified": c1_ver,
        "target_c1_by_institution": dict(c1_inst_counts),
        "target_c1_rejections": dict(c1_rej),
        "target_c2_eastasia_verified": c2_ver,
        "target_c2_by_institution": dict(c2_inst_counts),
        "target_c2_rejections": dict(c2_rej),
        "target_a_by_lab": dict(sorted(lab_verified_counts.items())),
        "supp_harvest_stats": supp_stats,
        "supp_papers_count": len(supp_map),
        "supp_files_count": sum(len(v) for v in supp_map.values()),
        "records": records,
    }
    mpath = os.path.join(args.work_dir, "manifest_wave7.json")
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(manifest_out, f, indent=2, ensure_ascii=False)
    print(f"\n[wave7_fetch] DONE! Saved {mpath} (A={a_ver}, B={b_ver}, C1_USEU={c1_ver}, C2_EastAsia={c2_ver}, Total={a_ver+b_ver+c1_ver+c2_ver}, SuppPapers={len(supp_map)}, SuppFiles={sum(len(v) for v in supp_map.values())})", flush=True)


if __name__ == "__main__":
    main()

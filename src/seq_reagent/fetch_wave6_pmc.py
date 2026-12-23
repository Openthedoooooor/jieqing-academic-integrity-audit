#!/usr/bin/env python3
"""Wave-6 R1 Live Hunt Stage 1:
- ZERO overlap against ALL prior audited PMCIDs across ALL 8 prior sweep_seq_* directories
  (Wave-1..Wave-5 + TopUp-B + Wave-3 Sidecar + Agent-16 = 3,870+ unique verified papers!).
- Target A (TargetA_C65_C87, ~260-290 strictly disambiguated OA papers across 15 newest C65-C87 hubs):
    FMMU, CCMU Hosps, Westlake SLS & NIBS, PKU HSC Basic Med, SZU/SUSTech/SIAT, CAS IGDB,
    Nanjing Drum Tower, CAU Maize SKL.
- Target B (TargetB_CN_Flagship_2024_2026, ~400 strictly unflagged 2024-2026 Chinese NSFC Jieqing /
    flagship biomedical OA papers, ESM/Supp-Primer prioritized).
- Target C (TargetC_USEU_Top6_Control, EXACTLY N=100 US/EU Top-6 external control OA papers:
    Harvard / MIT / Stanford / Oxford / Cambridge / Max Planck, 2024-2026 Nature Portfolio /
    Sci Adv / Adv Sci / EMBO, ZERO mainland China senior/corresponding authors, identical ESM+BioC
    supplementary primer harvesting for apples-to-apples multi-modal benchmarking!).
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

FLAGSHIP_ALL_TA = (
    SPRINGER_ESM_TA[:-1]
    + ' OR "Sci Adv"[ta] OR "Adv Sci (Weinh)"[ta] OR "Nat Med"[ta] OR "Nat Genet"[ta] '
    'OR "Nat Chem Biol"[ta] OR "Nat Struct Mol Biol"[ta] OR "Nat Microbiol"[ta] '
    'OR "Nat Neurosci"[ta] OR "Nat Cancer"[ta] OR "Nat Biomed Eng"[ta])'
)

# ==============================================================================
# TARGET A: 8 Institutional/Multi-PI Hub Groups Covering ALL 15 Newest C65-C87 Hubs
# ==============================================================================
SEED_LABS_W6: List[Dict[str, Any]] = [
    {
        "lab_id": "C65_FMMU_Med_Neuro_Stomatol",
        "cluster": "C65-C67",
        "pi_label": "FMMU / AFMU (Lina Niu / Ya-Yun Wang / Shengxi Wu / Jinliang Xing / Xingan Wu)",
        "query": '(("Niu, Lina"[Author] OR "Wang, Ya-Yun"[Author] OR "Wang, Yayun"[Author] OR "Wu, Shengxi"[Author] OR "Xing, Jinliang"[Author] OR "Wu, Xingan"[Author]) AND ("Fourth Military Medical"[Affiliation] OR "Air Force Medical"[Affiliation] OR "Xijing Hospital"[Affiliation] OR "Tangdu Hospital"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("niu", "lina"), ("wang", "yayun"), ("wang", "ya"), ("wu", "shengxi"), ("xing", "jinliang"), ("wu", "xingan")],
        "aff_re": r"fourth\s+military\s+medical|air\s+force\s+medical|xijing\s+hospital|tangdu\s+hospital|fmmu",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 42,
    },
    {
        "lab_id": "C68_CCMU_Hospitals",
        "cluster": "C68-C70",
        "pi_label": "CCMU Hosps (Yaou Liu / Yulin Li / Zhenzhen Chen / Junwei Hao / Yonggen Jia)",
        "query": '(("Liu, Yaou"[Author] OR "Li, Yulin"[Author] OR "Chen, Zhenzhen"[Author] OR "Hao, Junwei"[Author] OR "Jia, Yonggen"[Author]) AND ("Capital Medical University"[Affiliation] OR "Xuanwu Hospital"[Affiliation] OR "Anzhen Hospital"[Affiliation] OR "Tiantan Hospital"[Affiliation] OR "Beijing Institute of Heart"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("liu", "yaou"), ("li", "yulin"), ("chen", "zhenzhen"), ("hao", "junwei"), ("jia", "yonggen")],
        "aff_re": r"capital\s+medical\s+university|xuanwu\s+hospital|anzhen\s+hospital|tiantan\s+hospital|beijing\s+institute\s+of\s+heart|ccmu",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 40,
    },
    {
        "lab_id": "C71_Westlake_NIBS",
        "cluster": "C71-C73",
        "pi_label": "Westlake SLS & NIBS (Peng Cao / Sanduo Zheng / Xiaofei Gao / Minmin Luo)",
        "query": '((("Cao, Peng"[Author] OR "Luo, Minmin"[Author]) AND ("National Institute of Biological Sciences"[Affiliation] OR "NIBS"[Affiliation] OR "Chinese Institute for Brain Research"[Affiliation] OR "Tsinghua"[Affiliation])) OR (("Zheng, Sanduo"[Author] OR "Gao, Xiaofei"[Author]) AND ("Westlake University"[Affiliation] OR "Westlake Institute"[Affiliation] OR "National Institute of Biological Sciences"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("cao", "peng"), ("zheng", "sanduo"), ("gao", "xiaofei"), ("luo", "minmin")],
        "aff_re": r"westlake|national\s+institute\s+of\s+biological\s+sciences|chinese\s+institute\s+for\s+brain\s+research|nibs|tsinghua",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 38,
    },
    {
        "lab_id": "C74_PKUHSC_BasicMed",
        "cluster": "C74-C76",
        "pi_label": "PKU HSC Basic Med (Ying Wang / Weijuan Yao / Kai Wang / Lemin Zheng)",
        "query": '(("Wang, Ying"[Author] OR "Yao, Weijuan"[Author] OR "Wang, Kai"[Author] OR "Zheng, Lemin"[Author]) AND ("Peking University Health Science"[Affiliation] OR "School of Basic Medical Sciences, Peking University"[Affiliation] OR "Peking University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("wang", "ying"), ("yao", "weijuan"), ("wang", "kai"), ("zheng", "lemin")],
        "aff_re": r"peking\s+university\s+health\s+science|school\s+of\s+basic\s+medical\s+sciences.*peking|bjmu\.edu\.cn|peking\s+university\s+third|peking\s+university\s+first|peking\s+university",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 38,
    },
    {
        "lab_id": "C77_SZU_SUSTech_SIAT",
        "cluster": "C77-C79",
        "pi_label": "SZU Med & SUSTech & SIAT (Wei-Guo Zhu / Peng Huang / Feng Rao / Keqiang Ye)",
        "query": '((("Zhu, Wei-Guo"[Author] OR "Zhu, Weiguo"[Author] OR "Huang, Peng"[Author]) AND "Shenzhen University"[Affiliation]) OR ("Rao, Feng"[Author] AND ("Southern University of Science and Technology"[Affiliation] OR "SUSTech"[Affiliation])) OR ("Ye, Keqiang"[Author] AND ("Shenzhen Institute of Advanced Technology"[Affiliation] OR "SIAT"[Affiliation] OR "Shenzhen University of Advanced Technology"[Affiliation] OR "Emory"[Affiliation]))) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("zhu", "weiguo"), ("zhu", "wei"), ("huang", "peng"), ("rao", "feng"), ("ye", "keqiang")],
        "aff_re": r"shenzhen\s+university|southern\s+university\s+of\s+science\s+and\s+technology|sustech|shenzhen\s+institute\s+of\s+advanced\s+technology|siat|emory",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 42,
    },
    {
        "lab_id": "C80_CAS_IGDB",
        "cluster": "C80-C82",
        "pi_label": "CAS IGDB (Cao Xu / Xiangdong Fu / Wei-Cai Yang)",
        "query": '(("Xu, Cao"[Author] OR "Fu, Xiangdong"[Author] OR "Yang, Wei-Cai"[Author] OR "Yang, Weicai"[Author]) AND ("Institute of Genetics and Developmental Biology"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("xu", "cao"), ("fu", "xiangdong"), ("yang", "weicai"), ("yang", "wei")],
        "aff_re": r"genetics\s+and\s+developmental\s+biology|igdb|chinese\s+academy\s+of\s+sciences",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 30,
    },
    {
        "lab_id": "C83_Nanjing_DrumTower",
        "cluster": "C83-C85",
        "pi_label": "Nanjing Drum Tower (Jun Xie / Chang Liu / Song Liu)",
        "query": '(("Xie, Jun"[Author] OR "Liu, Chang"[Author] OR "Liu, Song"[Author]) AND ("Drum Tower Hospital"[Affiliation] OR "Nanjing University"[Affiliation])) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("xie", "jun"), ("liu", "chang"), ("liu", "song")],
        "aff_re": r"drum\s+tower\s+hospital|nanjing\s+university\s+medical|nanjing\s+university",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 36,
    },
    {
        "lab_id": "C86_CAU_Maize_SKL",
        "cluster": "C86-C87",
        "pi_label": "CAU Maize SKL (Jinsheng Lai / Caifu Jiang / Mingliang Xu)",
        "query": '(("Lai, Jinsheng"[Author] OR "Jiang, Caifu"[Author] OR "Xu, Mingliang"[Author]) AND "China Agricultural University"[Affiliation]) AND 2018:2026[pdat] AND open access[filter]',
        "author_checks": [("lai", "jinsheng"), ("jiang", "caifu"), ("xu", "mingliang")],
        "aff_re": r"china\s+agricultural\s+university|cau\.edu\.cn",
        "aff_exclude_re": "",
        "grant_ids": [],
        "max_n": 28,
    },
]

# ==============================================================================
# TARGET C: US/EU TOP-6 EXTERNAL CONTROL BENCHMARK (N=100, ZERO MAINLAND CHINA SENIOR AUTHORS!)
# ==============================================================================
USEU_TOP6_SPECS: List[Dict[str, Any]] = [
    {
        "inst_id": "Harvard",
        "query_aff": '("Harvard Medical School"[Affiliation] OR "Harvard University"[Affiliation] OR "Broad Institute"[Affiliation] OR "Dana-Farber"[Affiliation] OR "Massachusetts General Hospital"[Affiliation])',
        "aff_re": r"harvard|broad\s+institute|dana-farber|massachusetts\s+general\s+hospital|brigham\s+and\s+women",
        "quota": 20,
    },
    {
        "inst_id": "MIT",
        "query_aff": '("Massachusetts Institute of Technology"[Affiliation] OR "Whitehead Institute"[Affiliation] OR "Koch Institute"[Affiliation])',
        "aff_re": r"massachusetts\s+institute\s+of\s+technology|whitehead\s+institute|koch\s+institute|\bmit\b.*cambridge",
        "quota": 16,
    },
    {
        "inst_id": "Stanford",
        "query_aff": '("Stanford University"[Affiliation])',
        "aff_re": r"stanford\s+university|stanford,\s*ca",
        "quota": 18,
    },
    {
        "inst_id": "Oxford",
        "query_aff": '("University of Oxford"[Affiliation])',
        "aff_re": r"university\s+of\s+oxford|oxford.*united\s+kingdom|oxford.*uk\b",
        "quota": 16,
    },
    {
        "inst_id": "Cambridge",
        "query_aff": '("University of Cambridge"[Affiliation])',
        "aff_re": r"university\s+of\s+cambridge|cambridge.*united\s+kingdom|cambridge.*uk\b|wellcome.*sanger|mrc\s+laboratory\s+of\s+molecular\s+biology",
        "quota": 15,
    },
    {
        "inst_id": "MaxPlanck",
        "query_aff": '("Max Planck Institute"[Affiliation] OR "Max-Planck-Institut"[Affiliation])',
        "aff_re": r"max[\s\-]+planck[\s\-]+institut",
        "quota": 15,
    },
]

MAINLAND_CHINA_RE = re.compile(
    r"(\bchina\b|\bp\.?\s*r\.?\s*china\b|\bprc\b|beijing|shanghai|guangzhou|shenzhen|wuhan|"
    r"nanjing|hangzhou|chengdu|xi['’]?an|tianjin|chongqing|suzhou|xiamen|changsha|harbin|"
    r"qingdao|jinan|hefei|fuzhou|kunming|zhengzhou|shenyang|dalian|changchun|nanchang|"
    r"chinese\s+academy\s+of\s+sciences|tsinghua|peking\s+university|fudan\s+university|"
    r"zhejiang\s+university|sun\s+yat-sen|huazhong|sichuan\s+university|shandong\s+university|"
    r"shanghai\s+jiao\s+tong|central\s+south\s+university|westlake\s+university|"
    r"national\s+natural\s+science\s+foundation\s+of\s+china|\bnsfc\b)",
    re.I,
)
# Exclude Hong Kong / Taiwan / Macau? Wait: prompt says "ZERO mainland China senior authors" — exclude mainland China explicitly (and exclude HK/Taiwan ambiguity just to keep pure US/EU Top-6 senior authorship!)


def load_all_prior_pmcids_wave6(audit_root: str, self_dir_name: str = "sweep_seq_jieqing_wave6") -> Tuple[Set[str], Dict[str, int]]:
    """Dynamically exclude 100% of PMCIDs from EVERY prior sweep_seq_* dir (recursively including topup_b!)."""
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


def verify_useu_top6_strict(xml_path: str, inst_spec: Dict[str, Any]) -> Tuple[bool, str, List[str]]:
    """Verify:
    1) article-type == research-article (no reviews/corrections/editorials);
    2) >= 1 corresponding or last-2 senior author affiliated with target US/EU Top-6 institution;
    3) ZERO corresponding authors AND ZERO last-2 senior authors have mainland China affiliation;
    4) No NSFC funding acknowledgement for mainland China (keeps benchmark 100% pure US/EU!).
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

    # Identify corresponding authors + last 2 senior authors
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
            rids = [xr.attrib.get("rid", "") for xr in c.findall(".//xref[@ref-type='aff']")]
            for rid in rids:
                if rid in aff_map:
                    senior_affs.append(aff_map[rid])
            # Also inline <aff> inside contrib
            for ia in c.findall(".//aff"):
                senior_affs.append(re.sub(r"\s+", " ", "".join(ia.itertext())).strip())

    # Fallback if <aff> lacks rid links
    if not senior_affs:
        senior_affs = list(aff_map.values())

    corresp_texts = [re.sub(r"\s+", " ", "".join(c.itertext())).strip() for c in root.findall(".//corresp")]
    senior_blob = " || ".join(senior_affs + corresp_texts)

    # Check ZERO mainland China senior/corresponding affiliation!
    if MAINLAND_CHINA_RE.search(senior_blob):
        return False, "has_mainland_china_senior_author", senior_names

    # Check funding-group for NSFC (ensures zero mainland China lead-grant ambiguity)
    fg_txt = " ".join("".join(fg.itertext()) for fg in root.findall(".//funding-group"))
    if re.search(r"National\s+Natural\s+Science\s+Foundation\s+of\s+China|\bNSFC\b", fg_txt, re.I):
        return False, "has_nsfc_funding", senior_names

    # Check target US/EU Top-6 institution match on senior authors!
    if not re.search(inst_spec["aff_re"], senior_blob, re.I):
        return False, f"senior_not_in_{inst_spec['inst_id']}", senior_names

    return True, f"verified_{inst_spec['inst_id']}_zero_cn_senior", senior_names


def download_esm_and_bioc_supp_wave6(
    session: requests.Session,
    records: List[Dict[str, Any]],
    supp_dir: str,
    max_esm_a: int = 180,
    max_esm_b: int = 260,
    max_esm_c: int = 100,
    max_bioc_a: int = 40,
    max_bioc_b: int = 55,
    max_bioc_c: int = 35,
) -> Tuple[Dict[str, List[str]], Dict[str, int]]:
    """Harvest legal OA Springer Nature ESM .docx/.xlsx + BioC supplementary tables equally across A, B, and C!"""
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
                if idx <= 10 or idx % 25 == 0:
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

    rec_a = [r for r in records if r["cohort"] == "TargetA_C65_C87"]
    rec_b = [r for r in records if r["cohort"] == "TargetB_CN_Flagship_2024_2026"]
    rec_c = [r for r in records if r["cohort"] == "TargetC_USEU_Top6_Control"]
    _run_esm(rec_a, max_esm_a, "TargetA")
    _run_esm(rec_b, max_esm_b, "TargetB")
    _run_esm(rec_c, max_esm_c, "TargetC")
    _run_bioc(rec_a, max_bioc_a, "TargetA")
    _run_bioc(rec_b, max_bioc_b, "TargetB")
    _run_bioc(rec_c, max_bioc_c, "TargetC")
    print(f"[supp_w6] Complete: {len(downloaded_map)} papers, {sum(len(v) for v in downloaded_map.values())} files | stats={dict(stats)}", flush=True)
    return downloaded_map, dict(stats)


def collect_target_b_wave6(
    session: requests.Session,
    unflagged_grants: Set[str],
    exclude_set: Set[str],
    target_n: int = 440,
) -> List[str]:
    """Collect ~440 strictly disjoint 2024-2026 unflagged Chinese NSFC Jieqing / flagship biomedical OA PMCIDs.
    Pass 1: Clean unflagged NSFC Jieqing registry (2024-2026, ESM + Supp-Primer priority)
    Pass 2: Broad 2024-2026 Dept 3 + Dept 8 NSFC Jieqing (31825*..32525* / 81825*..82525*, ESM + Supp-Primer)
    Pass 3: 2024-2026 Chinese flagship biomedical OA (Nature Portfolio / EMBO / Sci Adv / Adv Sci, Supp-Primer + HM)
    """
    collected: List[str] = []
    seen = set(exclude_set)

    ug_med = sorted(g for g in unflagged_grants if g.startswith("8"))
    ug_life = sorted(g for g in unflagged_grants if g.startswith("3"))
    interleaved = []
    for i in range(max(len(ug_med), len(ug_life))):
        if i < len(ug_med): interleaved.append(ug_med[i])
        if i < len(ug_life): interleaved.append(ug_life[i])

    # PASS 1: Clean unflagged registry 2024-2026 ESM + Supp-Primer
    batch_sz = 35
    print(f"[TargetB-W6] PASS 1: Clean registry 2024-2026 ESM+Supp-Primer (target={target_n})...", flush=True)
    for start in range(0, len(interleaved), batch_sz):
        if len(collected) >= 240:
            break
        grp = interleaved[start:start + batch_sz]
        g_expr = " OR ".join(f'"{g}"[Text Word]' for g in grp)
        q = f"({g_expr}) AND 2024:2026[pdat] AND open access[filter] AND {FLAGSHIP_ALL_TA} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
        tot, ids = esearch_ids_post(session, q, retmax=90, label=f"tb6_p1_{start}")
        added = 0
        for p in ids:
            if p not in seen:
                seen.add(p); collected.append(p); added += 1
                if len(collected) >= 240: break
        if added > 0:
            print(f"  [TB-P1@{start:3d}] pool={tot:3d} added={added:2d} cum={len(collected)}/{target_n}", flush=True)

    # PASS 2: Broad 2024-2026 NSFC Jieqing Dept 8 + Dept 3 (ESM + Supp-Primer)
    if len(collected) < 340:
        print(f"[TargetB-W6] PASS 2: Broad 2024-2026 NSFC Jieqing Dept 3+8 ESM+Supp-Primer ({len(collected)}/340)...", flush=True)
        med_g = " OR ".join(f"{y}25*[Text Word]" for y in range(818, 826))
        life_g = " OR ".join(f"{y}25*[Text Word]" for y in range(318, 326))
        for lbl, g_expr in [("Med24_26_Flag", med_g), ("Life24_26_Flag", life_g), ("Med24_26_All", med_g), ("Life24_26_All", life_g)]:
            if len(collected) >= 340: break
            extra = f"AND {FLAGSHIP_ALL_TA}" if lbl.endswith("_Flag") else ""
            q = f"({g_expr}) AND 2024:2026[pdat] AND open access[filter] {extra} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
            for st in (0, 120, 260, 420):
                if len(collected) >= 340: break
                tot, ids = esearch_ids_post(session, q, retmax=120, retstart=st, label=f"{lbl}@{st}")
                added = 0
                for p in ids:
                    if p not in seen:
                        seen.add(p); collected.append(p); added += 1
                        if len(collected) >= 340: break
                print(f"  [TB-P2:{lbl}@{st}] pool={tot} added={added} cum={len(collected)}/{target_n}", flush=True)
                if st + 120 >= tot: break

    # PASS 3: 2024-2026 Chinese Flagship Biomedical OA (Nature Portfolio / EMBO / Sci Adv / Adv Sci + Supp-Primer + HM)
    if len(collected) < target_n:
        print(f"[TargetB-W6] PASS 3: 2024-2026 Chinese Flagship Biomedical OA top-up ({len(collected)}/{target_n})...", flush=True)
        for yr in ("2026", "2025", "2024"):
            if len(collected) >= target_n: break
            q = f'"China"[Affiliation] AND {yr}:{yr}[pdat] AND open access[filter] AND {FLAGSHIP_ALL_TA} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}'
            for st in (0, 150, 320):
                if len(collected) >= target_n: break
                tot, ids = esearch_ids_post(session, q, retmax=120, retstart=st, label=f"tb6_p3_{yr}@{st}")
                added = 0
                for p in ids:
                    if p not in seen:
                        seen.add(p); collected.append(p); added += 1
                        if len(collected) >= target_n: break
                print(f"  [TB-P3:{yr}@{st}] pool={tot} added={added} cum={len(collected)}/{target_n}", flush=True)
                if st + 120 >= tot: break

    return collected[:target_n]


def collect_target_c_useu_top6(
    session: requests.Session,
    exclude_set: Set[str],
) -> Tuple[List[str], Dict[str, Dict[str, Any]]]:
    """Collect ~155 raw US/EU Top-6 flagship OA candidates (2024-2026, Nature Portfolio/Sci Adv/Adv Sci/EMBO,
    NOT China[Affiliation], identical SUPP_PRIMER_FILTER + HM_FILTER) so post-XML verification yields EXACTLY 100
    pure zero-mainland-China-senior-author papers balanced across Harvard/MIT/Stanford/Oxford/Cambridge/MaxPlanck!"""
    collected: List[str] = []
    pmcid_to_inst: Dict[str, Dict[str, Any]] = {}
    seen = set(exclude_set)

    print("\n=== STAGE 1C-SEARCH: US/EU TOP-6 EXTERNAL CONTROL BENCHMARK (2024-2026 FLAGSHIP OA) ===", flush=True)
    for spec in USEU_TOP6_SPECS:
        need_raw = int(spec["quota"] * 1.65)  # ~55% buffer for strict post-XML zero-China-senior filtering
        q = (
            f'({spec["query_aff"]}) NOT "China"[Affiliation] AND 2024:2026[pdat] '
            f'AND open access[filter] AND {FLAGSHIP_ALL_TA} AND {SUPP_PRIMER_FILTER} '
            f'AND {HM_FILTER} {EXCLUDE_NON_HM}'
        )
        tot, ids = esearch_ids_post(session, q, retmax=max(50, need_raw + 20), label=f"useu_{spec['inst_id']}")
        added = 0
        for p in ids:
            if p not in seen:
                seen.add(p)
                collected.append(p)
                pmcid_to_inst[p] = spec
                added += 1
                if added >= need_raw:
                    break
        print(f"  [USEU:{spec['inst_id']:10s}] pool={tot:5d} raw_queued={added:2d} (target_verified={spec['quota']})", flush=True)

    print(f"[TargetC-USEU] Total raw US/EU Top-6 candidates queued: {len(collected)} (for exact N=100 verified)", flush=True)
    return collected, pmcid_to_inst


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-6 Fetcher: Target A (C65-C87) + Target B (2024-2026 CN Baseline) + Target C (N=100 US/EU Top-6 Control) + ESM/BioC.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave6")
    parser.add_argument("--audit-root", default="/home/auditor/data4/paper_audit")
    parser.add_argument("--registry-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/jieqing_pis_summary.csv")
    parser.add_argument("--target-b-raw", type=int, default=445)
    parser.add_argument("--target-c-exact", type=int, default=100)
    args = parser.parse_args()

    os.makedirs(args.work_dir, exist_ok=True)
    xml_dir = os.path.join(args.work_dir, "pmc_xml")
    supp_dir = os.path.join(args.work_dir, "supp_files")

    prior_excluded, prior_counts = load_all_prior_pmcids_wave6(args.audit_root)
    print(f"[wave6_fetch] Loaded {len(prior_excluded)} unique prior PMCIDs to exclude: {prior_counts}", flush=True)

    unflagged_grants, flagged_grants, _ = load_jieqing_registry(args.registry_csv)
    session = requests.Session()

    # 1A. TARGET A (C65-C87)
    print("\n=== STAGE 1A: POST ESEARCH TARGET A (C65-C87, 8 MULTI-PI HUB GROUPS / 15 HUBS) ===", flush=True)
    pmcid_to_labs: Dict[str, List[Dict[str, Any]]] = {}
    target_a_ids: List[str] = []
    seen_a: Set[str] = set()

    for lab in SEED_LABS_W6:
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
        new_ids = ids_cand[:lab["max_n"]]
        print(f"  [{lab['lab_id']}] esm={tot_esm}, mol={tot_mol}, all={tot_all}, fresh_disjoint={len(new_ids)}", flush=True)
        for p in new_ids:
            pmcid_to_labs.setdefault(p, []).append(lab)
            if p not in seen_a:
                seen_a.add(p)
                target_a_ids.append(p)

    # 1B. TARGET B (2024-2026 CN Baseline)
    print("\n=== STAGE 1B: POST ESEARCH TARGET B (~400 VERIFIED 2024-2026 CN BASELINE) ===", flush=True)
    exclude_b = prior_excluded | seen_a
    target_b_ids = collect_target_b_wave6(session, unflagged_grants, exclude_b, target_n=args.target_b_raw)
    seen_b = set(target_b_ids)

    # 1C. TARGET C (US/EU Top-6 External Control)
    exclude_c = exclude_b | seen_b
    target_c_ids, pmcid_to_inst = collect_target_c_useu_top6(session, exclude_c)
    seen_c = set(target_c_ids)

    # HARD ZERO-OVERLAP INVARIANT
    all_ids = target_a_ids + target_b_ids + target_c_ids
    assert not (set(all_ids) & prior_excluded), "FATAL: Prior overlap detected!"
    assert len(all_ids) == len(set(all_ids)), "FATAL: Internal cohort overlap detected!"
    print(f"\n=== STAGE 1D: EFETCH {len(all_ids)} JATS FULL-TEXT XMLs (A={len(target_a_ids)}, B={len(target_b_ids)}, C_raw={len(target_c_ids)}; 0 OVERLAP!) ===", flush=True)
    saved_map = fetch_xml_batches(session, all_ids, xml_dir, batch_size=20)
    print(f"[efetch] Total XMLs saved: {len(saved_map)}", flush=True)

    # STRICT POST-XML VERIFICATION ACROSS A, B, AND EXACT N=100 TARGET C
    records: List[Dict[str, Any]] = []
    lab_verified_counts = Counter()
    inst_verified_counts = Counter()
    b_rej = Counter()
    c_rej = Counter()
    a_ver = b_ver = c_ver = 0
    b_jieqing_ver = 0

    # Pass 1: Verify A & B, and collect passing C candidates per institution for exact N=100 balanced quota
    c_passing_by_inst: Dict[str, List[Dict[str, Any]]] = {sp["inst_id"]: [] for sp in USEU_TOP6_SPECS}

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
            entry["cohort"] = "TargetA_C65_C87"
            entry["is_intl_control"] = False
            matched_labs = []
            reasons = {}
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
            has_cn_aff = bool(MAINLAND_CHINA_RE.search(" ".join(entry.get("affiliations") or [])))
            if yr < 2024 or yr > 2026:
                entry["verified_cohort_member"] = False; b_rej["outside_2024_2026"] += 1
            elif has_flg or is_ret:
                entry["verified_cohort_member"] = False; b_rej["flagged_or_retracted"] += 1
            elif at and at != "research-article":
                entry["verified_cohort_member"] = False; b_rej[f"non_research:{at}"] += 1
            elif not grants and not has_cn_aff:
                entry["verified_cohort_member"] = False; b_rej["no_cn_aff_or_grant"] += 1
            else:
                entry["verified_cohort_member"] = True
                entry["target_b_subtier"] = "NSFC_Jieqing_2024_2026" if grants else "CN_Flagship_OA_2024_2026"
                b_ver += 1
                if grants: b_jieqing_ver += 1
            records.append(entry)

        else:
            spec = pmcid_to_inst[pmcid]
            entry["cohort"] = "TargetC_USEU_Top6_Control"
            entry["is_intl_control"] = True
            entry["seed_labs_verified"] = []
            entry["useu_institution"] = spec["inst_id"]
            yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
            is_ret = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))
            if yr < 2024 or yr > 2026 or is_ret:
                entry["verified_cohort_member"] = False
                entry["useu_check_reason"] = "bad_year_or_retracted"
                c_rej["bad_year_or_retracted"] += 1
                records.append(entry)
            else:
                ok, reason, senior_names = verify_useu_top6_strict(xfp, spec)
                entry["useu_check_reason"] = reason
                entry["useu_senior_authors"] = senior_names
                if ok:
                    c_passing_by_inst[spec["inst_id"]].append(entry)
                else:
                    entry["verified_cohort_member"] = False
                    c_rej[reason] += 1
                    records.append(entry)

    # Select EXACTLY N=100 Target C papers balanced across the 6 institutions (fill any shortfall from overflow of other Top-6 insts!)
    selected_c: List[Dict[str, Any]] = []
    overflow_c: List[Dict[str, Any]] = []
    for spec in USEU_TOP6_SPECS:
        iid = spec["inst_id"]
        pool = c_passing_by_inst[iid]
        # Prefer papers with ESM links or supp primer mentions (same priority as China!)
        pool.sort(key=lambda e: (0 if e.get("has_supp_primer_mention") else 1, -int(e.get("year") or 0), e["pmcid"]))
        take = pool[:spec["quota"]]
        rest = pool[spec["quota"]:]
        selected_c.extend(take)
        overflow_c.extend(rest)
    if len(selected_c) < args.target_c_exact and overflow_c:
        need = args.target_c_exact - len(selected_c)
        selected_c.extend(overflow_c[:need])
        overflow_c = overflow_c[need:]
    elif len(selected_c) > args.target_c_exact:
        overflow_c = selected_c[args.target_c_exact:] + overflow_c
        selected_c = selected_c[:args.target_c_exact]

    for e in selected_c:
        e["verified_cohort_member"] = True
        inst_verified_counts[e["useu_institution"]] += 1
        c_ver += 1
        records.append(e)
    for e in overflow_c:
        e["verified_cohort_member"] = False
        e["useu_check_reason"] = "quota_overflow_above_100"
        records.append(e)

    print(f"\n[verify] TargetA={a_ver}/{len(target_a_ids)} | TargetB={b_ver}/{len(target_b_ids)} (Jieqing={b_jieqing_ver}, rej={dict(b_rej)}) | TargetC_USEU={c_ver}/{len(target_c_ids)} (by_inst={dict(inst_verified_counts)}, rej={dict(c_rej)})", flush=True)
    for lid, cnt in sorted(lab_verified_counts.items()):
        print(f"  [TargetA] {lid}: {cnt}", flush=True)

    # HARVEST LEGAL OA SPRINGER NATURE ESM + BIOC SUPP TABLES EQUALLY ACROSS A, B, AND C!
    print("\n=== STAGE 1E: HARVESTING SPRINGER NATURE ESM .docx/.xlsx + BIOC SUPP TABLES (A, B, & C!) ===", flush=True)
    supp_map, supp_stats = download_esm_and_bioc_supp_wave6(session, records, supp_dir)
    for r in records:
        r["downloaded_supp_files"] = supp_map.get(r["pmcid"], [])

    manifest_out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prior_excluded_counts": prior_counts,
        "prior_excluded_unique_total": len(prior_excluded),
        "total_xmls": len(records),
        "target_a_verified": a_ver,
        "target_b_verified": b_ver,
        "target_b_jieqing_verified": b_jieqing_ver,
        "target_b_rejections": dict(b_rej),
        "target_c_verified": c_ver,
        "target_c_by_institution": dict(inst_verified_counts),
        "target_c_rejections": dict(c_rej),
        "target_a_by_lab": dict(sorted(lab_verified_counts.items())),
        "supp_harvest_stats": supp_stats,
        "supp_papers_count": len(supp_map),
        "supp_files_count": sum(len(v) for v in supp_map.values()),
        "records": records,
    }
    mpath = os.path.join(args.work_dir, "manifest_wave6.json")
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(manifest_out, f, indent=2, ensure_ascii=False)
    print(f"\n[wave6_fetch] DONE! Saved {mpath} (A={a_ver}, B={b_ver}, C={c_ver}, Total={a_ver+b_ver+c_ver}, SuppPapers={len(supp_map)}, SuppFiles={sum(len(v) for v in supp_map.values())})", flush=True)


if __name__ == "__main__":
    main()

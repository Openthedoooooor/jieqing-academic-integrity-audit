#!/usr/bin/env python3
"""
Cluster C72 — Full Harvest & 10-Layer Zero-Timeout Forensic Audit on R2:
  - Hub C72-A1: Hang-Zi Chen (陈航姿, XMU LifeSci) & Zhanxiang Wang (王占祥, First Affil Hosp XMU) (2018-2026)
  - Hub C72-A2: Jing Zhang (张静, Wuhan University Medical Research Inst / Zhongnan Hosp) (2018-2026)
  - Hub C72-A3: Ran-Yi Liu (刘然义, SYSUCC) & Xianzhang Bu (卜宪章, SYSU PharmSci) & Zhenwei Peng (彭振维, SYSU 1st Hosp) (2018-2026)
  - Hub C72-B : Peking Union Medical College Hospital (PUMCH, 北京协和医院) Independent Ring-3 Baseline
                (25-35 distinct PUMCH clinical PIs, 2022-2026 open Excel Source Data)

Strict 0% overlap enforced against c72_global_exclusions.json (12,299 DOIs / 5,690 PMCIDs / 11,649 PMIDs across C1-C71).
10-Layer Excel Forensics + docProps/core.xml + Intra-Row Self-Dup + Per-Panel {4,5,6} Keyboard-Mashing
+ OA PMC XML statcheck + ICLAC v14 + Live GEO/BioProject/ProteomeXchange + PUMCH 2018-2026 Macro Telemetry + RW SQLite.
"""
from __future__ import annotations

import concurrent.futures
import csv
import datetime as dt
import io
import json
import math
import re
import sqlite3
import sys
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import httpx
import openpyxl

C26_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C26_xmu_you_baseline")
C56_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C56_xmu_lin_wu_wan_zhou")
sys.path.insert(0, str(C26_DIR))
sys.path.insert(0, str(C56_DIR))
import cluster_c26_xmu_audit as c26
import cluster_c56_audit as c56

OUT_ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C72_xmu_lin_r2_sysu_pharm_pumch_baseline")
EXCL_JSON = OUT_ROOT / "c72_global_exclusions.json"
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
ICLAC_JSON = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds/iclac_scanner_ready_v14.json")

UA = c26.UA
BROWSER_UA = c26.BROWSER_UA

HUB_A_SPECS = [
    {
        "hub_id": "C72_A1_XMU_Chen_Wang",
        "label": "Hang-Zi Chen (XMU LifeSci) & Zhanxiang Wang (First Affil Hosp XMU)",
        "queries": [
            '("Chen, Hang-Zi"[Author] OR "Chen, Hangzi"[Author] OR "Chen HZ"[Author]) AND ("Xiamen University"[Affiliation] OR "Cellular Stress Biology"[Affiliation]) AND 2018:2026[dp]',
            '("Wang, Zhanxiang"[Author] OR "Wang, Zhan-Xiang"[Author]) AND ("Xiamen"[Affiliation] OR "First Affiliated Hospital of Xiamen"[Affiliation]) AND 2018:2026[dp]',
        ],
        "year_min": 2018,
        "rw_author_likes": ["%hang-zi chen%", "%hangzi chen%", "%zhanxiang wang%", "%zhan-xiang wang%"],
        "rw_inst_like": "%xiamen%",
    },
    {
        "hub_id": "C72_A2_WHU_JingZhang",
        "label": "Jing Zhang (Wuhan Univ Medical Research Inst / Zhongnan Hosp)",
        "queries": [
            '("Zhang, Jing"[Author]) AND ("Medical Research Institute"[Affiliation] OR "Immunology and Metabolism"[Affiliation] OR "Thyroid and Breast"[Affiliation] OR "Zhongnan Hospital"[Affiliation] OR "Taikang"[Affiliation]) AND ("Wuhan University"[Affiliation] OR "Wuhan"[Affiliation]) AND 2018:2026[dp]',
        ],
        "year_min": 2018,
        "rw_author_likes": ["%jing zhang%"],
        "rw_inst_like": "%wuhan university%",
    },
    {
        "hub_id": "C72_A3_SYSU_Liu_Bu_Peng",
        "label": "Ran-Yi Liu (SYSUCC) & Xianzhang Bu / Zhenwei Peng (SYSU)",
        "queries": [
            '("Liu, Ran-Yi"[Author] OR "Liu, Ranyi"[Author]) AND ("Sun Yat-sen"[Affiliation] OR "Cancer Center"[Affiliation] OR "Guangzhou"[Affiliation]) AND 2018:2026[dp]',
            '("Bu, Xianzhang"[Author] OR "Bu, Xian-Zhang"[Author]) AND ("Sun Yat-sen"[Affiliation] OR "Pharmaceutical"[Affiliation] OR "Guangzhou"[Affiliation]) AND 2018:2026[dp]',
            '("Peng, Zhenwei"[Author] OR "Peng, Zhen-Wei"[Author]) AND ("Sun Yat-sen"[Affiliation] OR "Guangzhou"[Affiliation]) AND 2018:2026[dp]',
        ],
        "year_min": 2018,
        "rw_author_likes": ["%ran-yi liu%", "%ranyi liu%", "%xianzhang bu%", "%zhenwei peng%", "%zhen-wei peng%"],
        "rw_inst_like": "%sun yat%",
    },
]

PUMCH_JOURNALS = (
    '("Nature"[Journal] OR "Nature communications"[Journal] OR "Nature medicine"[Journal] '
    'OR "Nature genetics"[Journal] OR "Nature metabolism"[Journal] OR "Nature cell biology"[Journal] '
    'OR "Nature immunology"[Journal] OR "Nature cancer"[Journal] OR "Nature microbiology"[Journal] '
    'OR "Nature aging"[Journal] OR "Nature structural & molecular biology"[Journal] '
    'OR "Cell research"[Journal] OR "Signal transduction and targeted therapy"[Journal] '
    'OR "The Journal of clinical investigation"[Journal] OR "eLife"[Journal] '
    'OR "PLoS biology"[Journal] OR "PLoS medicine"[Journal] OR "PLoS genetics"[Journal] '
    'OR "Acta pharmaceutica Sinica. B"[Journal] OR "Communications biology"[Journal] '
    'OR "Cell discovery"[Journal])'
)
PUMCH_QUERY = f'"Peking Union Medical College Hospital"[Affiliation] AND {PUMCH_JOURNALS} AND 2022:2026[dp]'


def pubmed_count(cli: httpx.Client, term: str) -> int:
    for att in range(4):
        try:
            r = cli.get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                params={"db": "pubmed", "term": term, "retmax": 0, "retmode": "json"},
                headers={"User-Agent": UA},
            )
            if r.status_code == 200:
                return int(r.json().get("esearchresult", {}).get("count", "0"))
        except Exception:
            pass
        time.sleep(0.8 * (att + 1))
    return -1


def disambiguate_hub_a(hub_id: str, alist: List[ET.Element]) -> Tuple[bool, str, str, str]:
    """Verify exact target PI in PubMed XML AuthorList + Affiliation. Returns (matched, pi_role, pi_name, pi_aff_snip)."""
    n = len(alist)
    if n == 0:
        return False, "", "", ""
    all_art_affs = " ; ".join(
        (af.text or "") for a in alist for af in a.findall(".//AffiliationInfo/Affiliation")
    ).lower()
    role_rank = {"LAST": 4, "CO-LAST": 3, "FIRST": 2, "MID": 1}
    matches: List[Tuple[int, str, str, str]] = []
    for idx, a in enumerate(alist, 1):
        ln = (a.findtext("LastName") or "").strip()
        fn = (a.findtext("ForeName") or "").strip()
        ln_l, fn_l = ln.lower(), fn.lower()
        affs = " ; ".join((af.text or "") for af in a.findall(".//AffiliationInfo/Affiliation")).lower()
        eff = affs if affs else all_art_affs
        role = "LAST" if idx == n else ("CO-LAST" if idx >= max(2, n - 2) else ("FIRST" if idx == 1 else "MID"))

        if hub_id == "C72_A1_XMU_Chen_Wang":
            is_chz = (ln_l == "chen" and fn_l in ("hang-zi", "hangzi", "hang zi"))
            is_wzx = (ln_l == "wang" and fn_l in ("zhanxiang", "zhan-xiang", "zhan xiang"))
            if is_chz and ("xiamen" in eff or "cellular stress" in eff):
                matches.append((role_rank[role], role, f"{fn} {ln}", eff[:120]))
            elif is_wzx and ("xiamen" in eff):
                matches.append((role_rank[role], role, f"{fn} {ln}", eff[:120]))

        elif hub_id == "C72_A2_WHU_JingZhang":
            if ln_l == "zhang" and fn_l == "jing":
                # Strict Medical Research Inst / Immunology & Metabolism / Thyroid & Breast / Zhongnan Hosp WHU
                good_whu = any(k in eff for k in (
                    "medical research institute",
                    "immunology and metabolism",
                    "thyroid and breast",
                    "taikang",
                ))
                # Also allow Zhongnan Hospital ONLY when combined with oncology/breast/thyroid/molecular/basic (exclude unrelated stomatology/nursing/radiology/anesthesia/neurology/cardiology/ophthalmology)
                if not good_whu and "zhongnan hospital" in eff:
                    if any(k in all_art_affs for k in ("medical research institute", "immunology and metabolism", "thyroid and breast", "taikang")):
                        good_whu = True
                bad_whu = any(b in eff for b in ("stomatology", "dentistry", "geomatics", "remote sensing", "chemistry", "physics", "computer", "ophthalmology", "nursing", "anesthesiology", "pharmacy"))
                if good_whu and not bad_whu and ("wuhan" in eff or "wuhan" in all_art_affs):
                    matches.append((role_rank[role], role, f"{fn} {ln}", eff[:120]))

        elif hub_id == "C72_A3_SYSU_Liu_Bu_Peng":
            is_liu = (ln_l == "liu" and fn_l in ("ran-yi", "ranyi", "ran yi"))
            is_bu = (ln_l == "bu" and fn_l in ("xianzhang", "xian-zhang", "xian zhang"))
            is_peng = (ln_l == "peng" and fn_l in ("zhenwei", "zhen-wei", "zhen wei"))
            if (is_liu or is_bu or is_peng) and ("sun yat" in eff or "zhongshan" in eff or "cancer center" in eff or "guangzhou" in eff):
                matches.append((role_rank[role], role, f"{fn} {ln}", eff[:120]))

    if not matches:
        return False, "", "", ""
    matches.sort(key=lambda x: x[0], reverse=True)
    best_role = matches[0][1]
    names = " & ".join(dict.fromkeys(m[2] for m in matches))
    return True, best_role, names, matches[0][3]


def disambiguate_pumch_last(alist: List[ET.Element]) -> Tuple[bool, str, str]:
    """Strictly verify LAST author is affiliated with Peking Union Medical College Hospital (clinical depts), excluding CAMS Hematol Tianjin / Fuwai / Cancer Hosp."""
    if not alist:
        return False, "", ""
    last_a = alist[-1]
    ln = (last_a.findtext("LastName") or "").strip()
    fn = (last_a.findtext("ForeName") or "").strip()
    if not ln:
        return False, "", ""
    last_aff = " ; ".join((af.text or "") for af in last_a.findall(".//AffiliationInfo/Affiliation")).lower()
    if not last_aff:
        # Fallback: only if ALL authors share PUMCH and no excluded CAMS sister institute appears
        all_aff = " ; ".join((af.text or "") for a in alist for af in a.findall(".//AffiliationInfo/Affiliation")).lower()
        last_aff = all_aff
    if "peking union medical college hospital" not in last_aff:
        return False, "", ""
    # Strictly exclude CAMS Tianjin Institute of Hematology (C48), Fuwai, Cancer Hospital unless PUMCH is primary dept
    if any(bad in last_aff for bad in ("institute of hematology", "blood diseases hospital", "tianjin", "fuwai hospital", "cancer hospital")):
        return False, "", ""
    return True, f"{fn} {ln}".strip(), last_aff[:140]


def fetch_pubmed_xml_batches(cli: httpx.Client, pmids: List[str]) -> List[ET.Element]:
    arts: List[ET.Element] = []
    for i in range(0, len(pmids), 60):
        batch = pmids[i : i + 60]
        xml_txt = ""
        for att in range(4):
            try:
                r = cli.get(
                    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                    params={"db": "pubmed", "id": ",".join(batch), "retmode": "xml"},
                    headers={"User-Agent": UA},
                )
                if r.status_code == 200 and "<PubmedArticleSet" in r.text:
                    xml_txt = r.text
                    break
            except Exception:
                pass
            time.sleep(0.8 * (att + 1))
        if xml_txt:
            root = ET.fromstring(xml_txt)
            arts.extend(root.findall(".//PubmedArticle"))
        time.sleep(0.25)
    return arts


def parse_article_common(art: ET.Element) -> Dict[str, Any]:
    pub_year = 0
    for yp in [".//JournalIssue/PubDate/Year", ".//JournalIssue/PubDate/MedlineDate", ".//ArticleDate/Year"]:
        yt = art.findtext(yp)
        if yt:
            m = re.search(r"(20\d{2})", yt)
            if m:
                pub_year = int(m.group(1))
                break
    pmid = art.findtext(".//MedlineCitation/PMID") or ""
    pmcid, doi = "", ""
    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
        tp = aid.attrib.get("IdType")
        if tp == "pmc" and aid.text:
            pmcid = aid.text.strip().upper()
        elif tp == "doi" and aid.text:
            doi = aid.text.strip().lower()
    ptypes = [pt.text.lower() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
    is_rev = any(t in ptypes for t in ("review", "editorial", "comment", "letter", "published erratum", "retraction of publication", "retracted publication", "news", "case reports"))
    is_ret = any("retract" in t for t in ptypes)
    has_err = any(c.attrib.get("RefType") == "ErratumIn" for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections"))
    j = art.findtext(".//Journal/Title") or ""
    ti_el = art.find(".//ArticleTitle")
    ti = "".join(ti_el.itertext()).strip() if ti_el is not None else ""
    ab = " ".join("".join(el.itertext()) for el in art.findall(".//AbstractText"))
    alist = art.findall(".//AuthorList/Author")
    last_a = f"{alist[-1].findtext('ForeName') or ''} {alist[-1].findtext('LastName') or ''}".strip() if alist else ""
    return {
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "paper_key": pmcid or f"PMID{pmid}",
        "pub_year": pub_year,
        "journal": j,
        "title": ti,
        "abstract": ab,
        "last_author": last_a,
        "is_review": is_rev,
        "is_retracted_pubmed": is_ret,
        "has_erratum": has_err,
        "alist": alist,
    }


def probe_paper_urls(p: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Discover open Excel & ZIP URLs across AWS S3, Nature/Springer/BMC/EMBO HTML, eLife, PLOS, JCI, NCBI BioC."""
    excel_urls: List[Dict[str, Any]] = []
    zip_urls: List[Dict[str, Any]] = []
    seen = set()

    def add_u(u: str, src: str, sz: int = 0) -> None:
        if not u or u in seen:
            return
        seen.add(u)
        ul = u.lower().split("?")[0]
        item = {"hub_id": p["hub_id"], "paper_key": p["paper_key"], "url": u, "source": src, "size": sz}
        if ul.endswith((".xlsx", ".xls", ".xlsm")):
            excel_urls.append(item)
        elif ul.endswith(".zip"):
            zip_urls.append(item)

    with httpx.Client(timeout=20.0, follow_redirects=True) as cli:
        # 1. AWS S3 pmc-oa-opendata
        if p.get("pmcid"):
            try:
                r = cli.get("https://pmc-oa-opendata.s3.amazonaws.com/", params={"list-type": "2", "prefix": f"{p['pmcid']}."})
                if r.status_code == 200:
                    for blk in re.findall(r"<Contents>.*?</Contents>", r.text, flags=re.S):
                        km = re.search(r"<Key>([^<]+)</Key>", blk)
                        sm = re.search(r"<Size>(\d+)</Size>", blk)
                        if km:
                            key = km.group(1)
                            sz = int(sm.group(1)) if sm else 0
                            add_u(f"https://pmc-oa-opendata.s3.amazonaws.com/{key}", "s3", sz)
            except Exception:
                pass
        # 2. Publisher HTML for Nature/Springer/BMC/EMBO/eLife/PLOS/JCI
        doi = p.get("doi") or ""
        art_url = ""
        if doi.startswith("10.1038/"):
            art_url = f"https://www.nature.com/articles/{doi.split('/', 1)[1]}"
        elif doi.startswith("10.15252/"):
            art_url = f"https://www.embopress.org/doi/full/{doi}"
        elif doi.startswith(("10.1007/", "10.1186/")):
            art_url = f"https://doi.org/{doi}"
        elif doi.startswith("10.7554/elife."):
            art_url = f"https://elifesciences.org/articles/{doi.split('.')[-1]}"
        elif doi.startswith("10.1172/"):
            art_url = f"https://doi.org/{doi}"
        if art_url:
            try:
                r = cli.get(art_url, headers={"User-Agent": BROWSER_UA}, timeout=16.0)
                if r.status_code == 200:
                    for u in re.findall(r'https?://[^"\'\s<>]+\.(?:xlsx?|xlsm|zip)(?:\?[^"\'\s<>]*)?', r.text, flags=re.I):
                        add_u(u, "publisher_html")
            except Exception:
                pass
        # 3. NCBI BioC supplementary list if PMCID & still empty
        if p.get("pmcid") and not excel_urls:
            try:
                rb = cli.get(f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{p['pmcid']}/list", headers={"User-Agent": UA}, timeout=12.0)
                if rb.status_code == 200 and rb.text.strip().startswith("["):
                    for fn in rb.json():
                        if isinstance(fn, str) and fn.lower().endswith((".xlsx", ".xls", ".xlsm")):
                            add_u(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{p['pmcid'].replace('PMC','')}/bin/{fn}", "bioc")
            except Exception:
                pass
    return excel_urls, zip_urls


def audit_workbook_10layer(fp_str: str) -> Dict[str, Any]:
    """Run C56 9-layer audit + Layer 10A Intra-Row Self-Duplication + Layer 10B Per-Panel {4,5,6} Keyboard-Mashing + Layer 10C docProps/core.xml."""
    out = c56.audit_workbook_9layer(fp_str)
    out["intrarow_dup_hits"] = []
    out["panel_456_deficit_hits"] = []
    out["core_metadata"] = {}
    fp = Path(fp_str)
    if not zipfile.is_zipfile(fp) or fp.stat().st_size > 16 * 1024 * 1024:
        return out

    # Layer 10C: docProps/core.xml metadata
    try:
        with zipfile.ZipFile(fp) as zf:
            if "docProps/core.xml" in zf.namelist():
                cxml = zf.read("docProps/core.xml").decode("utf-8", errors="ignore")
                meta = {}
                for tag in ("creator", "lastModifiedBy", "created", "modified"):
                    m = re.search(rf"<[^:>]*:?{tag}[^>]*>([^<]+)</", cxml)
                    if m:
                        meta[tag] = m.group(1).strip()[:80]
                out["core_metadata"] = meta
    except Exception:
        pass

    # Layer 10A & 10B via single read_only pass
    try:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        for sn in wb.sheetnames[:60]:
            ws = wb[sn]
            cur_panel = sn
            p_digs: Dict[str, Counter] = defaultdict(Counter)
            p_cells: Dict[str, int] = defaultdict(int)
            for ri, rv in enumerate(ws.iter_rows(max_row=220, max_col=120, values_only=True), 1):
                if rv and isinstance(rv[0], str) and re.search(r"\b(?:fig|panel|table|suppl|ext)\b", rv[0], flags=re.I):
                    cur_panel = f"{sn}::{rv[0].strip()[:26]}"
                # Layer 10A: Intra-row verbatim repeated contiguous run (len >= 6)
                nums = [(ci + 1, round(float(v), 8)) for ci, v in enumerate(rv) if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))]
                if len(nums) >= 12:
                    vals = [x[1] for x in nums]
                    seen_k: Dict[Tuple[float, ...], int] = {}
                    for i in range(len(vals) - 5):
                        sub = tuple(vals[i : i + 6])
                        if len(set(sub)) < 4:
                            continue
                        diffs = [round(sub[j + 1] - sub[j], 6) for j in range(5)]
                        if len(set(diffs)) == 1:
                            continue
                        if sub in seen_k:
                            prev_i = seen_k[sub]
                            if i >= prev_i + 6:
                                L = 6
                                while prev_i + L < i and i + L < len(vals) and vals[prev_i + L] == vals[i + L]:
                                    L += 1
                                c1a = openpyxl.utils.get_column_letter(nums[prev_i][0])
                                c1b = openpyxl.utils.get_column_letter(nums[prev_i + L - 1][0])
                                c2a = openpyxl.utils.get_column_letter(nums[i][0])
                                c2b = openpyxl.utils.get_column_letter(nums[i + L - 1][0])
                                lbl = f"{rv[0] or ''} | {rv[1] or ''}"[:40]
                                out["intrarow_dup_hits"].append({"sheet": sn, "row": ri, "label": lbl, "len": L, "r1": f"{c1a}:{c1b}", "r2": f"{c2a}:{c2b}", "vals": vals[prev_i : prev_i + min(L, 10)]})
                                break
                        else:
                            seen_k[sub] = i
                # Layer 10B: Fractional digit accumulation for 5+-decimal floats
                for v in rv:
                    if isinstance(v, float) and math.isfinite(v):
                        sv = repr(v)
                        if "." in sv and "e" not in sv.lower():
                            frac = sv.split(".")[1]
                            if len(frac) >= 5 and frac[:4] not in ("3333", "6666", "6667", "9999", "0000"):
                                p_cells[cur_panel] += 1
                                for ch in frac:
                                    if ch.isdigit():
                                        p_digs[cur_panel][ch] += 1
            for pn, digs in p_digs.items():
                tot = sum(digs.values())
                d456 = sum(digs[d] for d in "456")
                if tot >= 60 and d456 / tot < 0.16:
                    p_b = sum(
                        math.exp(math.lgamma(tot + 1) - math.lgamma(k + 1) - math.lgamma(tot - k + 1) + k * math.log(0.3) + (tot - k) * math.log(0.7))
                        for k in range(0, d456 + 1)
                    )
                    if p_b < 1e-4:
                        out["panel_456_deficit_hits"].append({"panel": pn, "cells": p_cells[pn], "d456": d456, "tot_digits": tot, "rate_pct": round(100 * d456 / tot, 2), "p_binom": float(f"{p_b:.3e}")})
        wb.close()
    except Exception:
        pass
    return out


def load_iclac_patterns() -> List[Tuple[str, str, re.Pattern]]:
    """Load clean, non-ambiguous ICLAC v14 misidentified cell line patterns (len >= 5 or hyphen/digit)."""
    pats: List[Tuple[str, str, re.Pattern]] = []
    if not ICLAC_JSON.is_file():
        return pats
    data = json.loads(ICLAC_JSON.read_text(encoding="utf-8"))
    recs = data.get("records") if isinstance(data, dict) else data
    # Exclude common short English/gene abbreviations that FP wildly in biomedical papers
    STOP_NAMES = {
        "WISH", "CHANG", "INT-407", "FLOW", "RAMOS", "Hela", "HELA", "EBL", "B10", "C-13", "C13",
        "U-2", "H-4", "K-2", "M-1", "P-3", "S-1", "T-1", "T1", "A-1", "B-1", "L-1", "G-1", "R-1",
        "KB", "FL", "AV3", "D6", "H7", "H9", "L02", "LO2",  # Keep L02/LO2 ONLY with explicit context; handle separately!
    }
    # High-confidence classic ICLAC misidentified cell lines that rarely collide with gene names
    seen_v = set()
    for r in recs or []:
        cname = str(r.get("canonical_name") or "").strip()
        if not cname or cname.startswith("http") or len(cname) > 30 or " " in cname:
            continue
        if len(cname) < 4 or cname.upper() in STOP_NAMES:
            continue
        # Must contain a digit or hyphen to avoid plain English words (except classic Bel-7402, SMMC-7721, Hep2, etc.)
        if not re.search(r"\d|-", cname):
            continue
        # Skip short 4-char gene-like tokens like "A549" (not in ICLAC) or "H129"
        if len(cname) <= 4 and not "-" in cname:
            continue
        key = cname.lower()
        if key in seen_v:
            continue
        seen_v.add(key)
        contam = str(r.get("contaminating_cell_line") or "")[:50]
        pats.append((cname, contam, re.compile(rf"(?<![A-Za-z0-9-]){re.escape(cname)}(?![A-Za-z0-9-])")))
    # Explicitly add ultra-high-relevance China hepatoma/gastric/nasopharyngeal ICLAC lines (L02/HL-7702/SMMC-7721/BEL-7402/BGC-823/MGC-803/SGC-7901/CNE-1/CNE-2/HONE-1/HEp-2/KB)
    for cname, contam, rx in [
        ("SMMC-7721", "HeLa", r"(?<![A-Za-z0-9])SMMC[- ]?7721(?![A-Za-z0-9])"),
        ("BEL-7402", "HeLa", r"(?<![A-Za-z0-9])BEL[- ]?7402(?![A-Za-z0-9])"),
        ("BEL-7404", "HeLa", r"(?<![A-Za-z0-9])BEL[- ]?7404(?![A-Za-z0-9])"),
        ("QGY-7701", "HeLa", r"(?<![A-Za-z0-9])QGY[- ]?7701(?![A-Za-z0-9])"),
        ("QGY-7703", "HeLa", r"(?<![A-Za-z0-9])QGY[- ]?7703(?![A-Za-z0-9])"),
        ("HL-7702 / L02", "HeLa", r"(?<![A-Za-z0-9])(?:HL[- ]?7702|L[- ]?02\s+cells?|LO2\s+cells?)(?![A-Za-z0-9])"),
        ("BGC-823", "HeLa", r"(?<![A-Za-z0-9])BGC[- ]?823(?![A-Za-z0-9])"),
        ("MGC-803", "HeLa + unknown", r"(?<![A-Za-z0-9])MGC[- ]?803(?![A-Za-z0-9])"),
        ("SGC-7901", "HeLa", r"(?<![A-Za-z0-9])SGC[- ]?7901(?![A-Za-z0-9])"),
        ("CNE-1 / CNE-2", "HeLa", r"(?<![A-Za-z0-9])CNE[- ]?[12](?![A-Za-z0-9])"),
        ("HEp-2", "HeLa", r"(?<![A-Za-z0-9])HEp[- ]?2(?![A-Za-z0-9])"),
        ("MDA-MB-435", "M14 melanoma", r"(?<![A-Za-z0-9])MDA[- ]?MB[- ]?435(?![A-Za-z0-9])"),
    ]:
        if cname.lower() not in seen_v:
            pats.append((cname, contam, re.compile(rx, re.I)))
    return pats


def run_xml_suite(papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Run statcheck regex, ICLAC v14 misidentified cell-line scan, and live GEO/BioProject/ProteomeXchange Central API verification."""
    stat_re = re.compile(r"\b([tFr])\s*\(\s*(\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*(?:\.\d+)?(?:[eE][+-]?\d+)?)")
    acc_re = re.compile(r"\b(GSE\d{4,8}|PRJNA\d{5,9}|PXD\d{6}|CRA\d{6})\b")
    iclac_pats = load_iclac_patterns()
    stat_hits = []
    iclac_hits = []
    acc_map: Dict[str, List[str]] = defaultdict(list)
    xml_scanned = 0

    with httpx.Client(timeout=25.0, follow_redirects=True) as cli:
        for p in papers:
            if not p.get("pmcid"):
                continue
            blob = p.get("abstract") or ""
            methods_blob = ""
            try:
                r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": p["pmcid"], "retmode": "xml"}, headers={"User-Agent": UA})
                if r.status_code == 200 and "<article" in r.text:
                    xml_scanned += 1
                    # Strip references <ref-list> so we don't FP on cell lines or GSEs mentioned only in References!
                    body_xml = re.sub(r"<ref-list\b.*?</ref-list>", " ", r.text, flags=re.S | re.I)
                    txt = re.sub(r"<[^>]+>", " ", body_xml)
                    txt = re.sub(r"\s+", " ", txt)
                    blob += "\n" + txt
                    methods_blob = txt
            except Exception:
                pass
            for acc in set(acc_re.findall(blob)):
                acc_map[acc].append(f"{p['hub_id']}::{p['paper_key']}")
            for m in stat_re.finditer(blob):
                if len(stat_hits) < 80:
                    stat_hits.append({"hub": p["hub_id"], "paper": p["paper_key"], "match": m.group(0)[:90]})
            if methods_blob:
                found_lines = []
                for cname, contam, rx in iclac_pats:
                    m = rx.search(methods_blob)
                    if m:
                        s_i = max(0, m.start() - 50)
                        e_i = min(len(methods_blob), m.end() + 50)
                        ctx = methods_blob[s_i:e_i]
                        # Require cell-culture context word near match to prevent gene/buffer/reagent FP
                        if re.search(r"\b(?:cell|line|culture|atcc|cctcc|medium|dmem|rpmi|xenograft|transfect|shanghai|beijing)\b", ctx, flags=re.I):
                            found_lines.append({"line": cname, "contaminant": contam, "context": ctx[:120]})
                if found_lines:
                    iclac_hits.append({"hub": p["hub_id"], "paper": p["paper_key"], "doi": p["doi"], "journal": p["journal"], "year": p["pub_year"], "hits": found_lines[:5]})
            time.sleep(0.16)

    # Verify unique accessions live via official APIs (follow_redirects=True!)
    acc_results = []
    with httpx.Client(timeout=22.0, follow_redirects=True) as cli:
        for acc, owners in sorted(acc_map.items())[:100]:
            status, detail = "UNKNOWN", ""
            try:
                if acc.startswith("GSE"):
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": "gds", "term": acc, "retmode": "json"}, headers={"User-Agent": UA})
                    cnt = int(r.json().get("esearchresult", {}).get("count", "0"))
                    status = "LIVE_GEO" if cnt > 0 else "NOT_FOUND_GEO"
                    detail = f"gds_count={cnt}"
                elif acc.startswith("PRJNA"):
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": "bioproject", "term": f"{acc}[PRJA]", "retmode": "json"}, headers={"User-Agent": UA})
                    cnt = int(r.json().get("esearchresult", {}).get("count", "0"))
                    status = "LIVE_BIOPROJECT" if cnt > 0 else "NOT_FOUND_BIOPROJECT"
                    detail = f"bp_count={cnt}"
                elif acc.startswith("PXD"):
                    r = cli.get(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=JSON", headers={"User-Agent": UA})
                    status = "LIVE_PX" if r.status_code == 200 else f"PX_HTTP_{r.status_code}"
                    detail = f"HTTP {r.status_code}"
                elif acc.startswith("CRA"):
                    status = "GSA_CRA_UNCHECKED_API"
            except Exception as e:
                status = f"ERR:{type(e).__name__}"
            acc_results.append({"accession": acc, "status": status, "detail": detail, "papers": sorted(set(owners))[:5]})
            time.sleep(0.18)

    return {"xml_scanned": xml_scanned, "statcheck_matches": stat_hits, "iclac_candidates": iclac_hits, "accessions_checked": acc_results}


def check_rw_and_pumch_macro(all_new_papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    out: Dict[str, Any] = {"paper_rw_hits": [], "hub_author_rw": {}, "pumch_macro_2018_2026": {}}
    # 1. PubMed 2018-2026 PUMCH macro retraction/errata telemetry
    with httpx.Client(timeout=25.0) as cli:
        base_q = '"Peking Union Medical College Hospital"[Affiliation] AND 2018:2026[dp]'
        tot = pubmed_count(cli, base_q)
        ret = pubmed_count(cli, f'({base_q}) AND ("Retracted Publication"[Publication Type] OR "Retraction of Publication"[Publication Type])')
        err = pubmed_count(cli, f'({base_q}) AND ("Published Erratum"[Publication Type] OR haserratum[filter])')
        out["pumch_macro_2018_2026"] = {
            "pubmed_total_2018_2026": tot,
            "pubmed_retracted_2018_2026": ret,
            "pubmed_errata_2018_2026": err,
            "retraction_rate_pct": round(100.0 * ret / tot, 4) if tot > 0 else 0.0,
            "errata_rate_pct": round(100.0 * err / tot, 4) if tot > 0 else 0.0,
        }
    # 2. Retraction Watch SQLite
    if RW_DB.is_file():
        con = sqlite3.connect(str(RW_DB))
        cur = con.cursor()
        for p in all_new_papers:
            if p.get("doi"):
                rows = cur.execute("SELECT record_id, original_doi, retraction_date, reason FROM retractions WHERE lower(original_doi)=?", (p["doi"],)).fetchall()
                if rows:
                    out["paper_rw_hits"].append({"hub": p["hub_id"], "paper_key": p["paper_key"], "doi": p["doi"], "rw": rows})
        for spec in HUB_A_SPECS:
            conds = " OR ".join(["lower(author) LIKE ?" for _ in spec["rw_author_likes"]])
            params = list(spec["rw_author_likes"]) + [spec["rw_inst_like"]]
            rows = cur.execute(f"SELECT record_id, original_doi, journal, retraction_date, reason FROM retractions WHERE ({conds}) AND lower(institution) LIKE ?", params).fetchall()
            out["hub_author_rw"][spec["hub_id"]] = {"count": len(rows), "records": rows[:10]}
        # PUMCH institutional RW count (strictly Peking Union Medical College Hospital!)
        pumch_rw = cur.execute("SELECT record_id, original_doi, journal, retraction_date, reason FROM retractions WHERE lower(institution) LIKE '%peking union medical college hospital%'").fetchall()
        out["pumch_macro_2018_2026"]["rw_all_time_pumch_hospital_count"] = len(pumch_rw)
        out["pumch_macro_2018_2026"]["rw_sample"] = pumch_rw[:8]
        con.close()
    return out


def summarize_signals_10layer(wb_list: List[Dict[str, Any]]) -> List[str]:
    PRISM_HDRS = ("mean diff", "mean 1", "mean 2", "predicted (ls)", "df", "q", "t", "se of diff", "ci of diff", "below threshold", "95.00% ci", "mean rank")
    hits = []
    for x in wb_list:
        fn = x.get("file", "?")
        for k in [
            "ooxml_rng", "ooxml_offset_scale", "round10_tail_hits", "intrarow_dup_hits",
            "panel_456_deficit_hits", "seq6_hits", "kbd2_decimal_sheets", "eq3_float_sheets",
            "sym_midpoint_sheets", "tail_splice_sheets", "proteomics_dup_rows",
        ]:
            for h in x.get(k) or []:
                hits.append(f"[{k}] {fn}: {str(h)[:230]}")
        for vf in x.get("v11_interesting") or []:
            loc = vf.get("location") or {}
            ha = str(loc.get("header_a", "")).lower()
            hb = str(loc.get("header_b", "")).lower()
            if any(ph in ha or ph in hb for ph in PRISM_HDRS):
                continue
            ev = vf.get("evidence") or {}
            hits.append(f"[v11-{vf.get('category')}] {fn}: {loc} | va={(ev.get('raw_values_a') or [])[:5]} vb={(ev.get('raw_values_b') or [])[:5]}")
    return hits


def main() -> None:
    t0 = time.monotonic()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    xlsx_root = OUT_ROOT / "xlsx"
    xlsx_root.mkdir(parents=True, exist_ok=True)

    excl = json.loads(EXCL_JSON.read_text(encoding="utf-8"))
    excl_dois = set(excl["dois"])
    excl_pmcs = set(excl["pmcids"])
    excl_pmids = set(excl["pmids"])
    excl_pmids.add("37655321")  # PMC10466008 exact PMID
    print(f"[C72] Loaded C1-C71 exclusions: {len(excl_dois)} DOIs, {len(excl_pmcs)} PMCIDs, {len(excl_pmids)} PMIDs", flush=True)

    hub_papers_all: Dict[str, List[Dict[str, Any]]] = {}
    hub_papers_new: Dict[str, List[Dict[str, Any]]] = {}
    hub_excluded: Dict[str, List[Dict[str, Any]]] = {}
    global_seen_keys = set()

    with httpx.Client(timeout=35.0) as cli:
        # 1. Harvest Hub A1, A2, A3
        for spec in HUB_A_SPECS:
            hid = spec["hub_id"]
            pmids_set = []
            seen_pm = set()
            for q in spec["queries"]:
                for pm in c26.pubmed_esearch(cli, q, retmax=300):
                    if pm not in seen_pm:
                        seen_pm.add(pm)
                        pmids_set.append(pm)
                time.sleep(0.35)
            arts = fetch_pubmed_xml_batches(cli, pmids_set)
            all_r, new_r, ex_r = [], [], []
            for art in arts:
                rec = parse_article_common(art)
                matched, pi_role, pi_name, aff_snip = disambiguate_hub_a(hid, rec.pop("alist"))
                if not matched or (rec["pub_year"] and rec["pub_year"] < spec["year_min"]):
                    continue
                rec.update({"hub_id": hid, "pi_matched": pi_name, "pi_role": pi_role, "pi_aff_snip": aff_snip})
                all_r.append(rec)
                in_ex = (rec["doi"] in excl_dois) or (rec["pmcid"] in excl_pmcs) or (rec["pmid"] in excl_pmids)
                if in_ex:
                    rec["exclude_reason"] = "prior_cluster_C1_C71"
                    ex_r.append(rec)
                elif rec["is_review"] or rec["is_retracted_pubmed"]:
                    rec["exclude_reason"] = "review_or_retracted"
                    ex_r.append(rec)
                elif rec["paper_key"] in global_seen_keys:
                    rec["exclude_reason"] = "duplicate_across_C72_subhubs"
                    ex_r.append(rec)
                else:
                    global_seen_keys.add(rec["paper_key"])
                    new_r.append(rec)
            hub_papers_all[hid] = all_r
            hub_papers_new[hid] = new_r
            hub_excluded[hid] = ex_r
            print(f"[C72] {hid}: raw_disambig={len(all_r)} | NEW_unret={len(new_r)} | excluded={len(ex_r)}", flush=True)

        # 2. Harvest Hub B: PUMCH Independent Ring-3 Baseline (2022-2026, strictly distinct clinical PIs, target 25-35 audited!)
        pumch_hid = "C72_B_PUMCH_Baseline"
        pumch_pmids = c26.pubmed_esearch(cli, PUMCH_QUERY, retmax=220)
        pumch_arts = fetch_pubmed_xml_batches(cli, pumch_pmids)
        p_all, p_new, p_ex = [], [], []
        seen_pumch_pis = set()
        for art in pumch_arts:
            rec = parse_article_common(art)
            ok, last_pi, last_aff = disambiguate_pumch_last(rec.pop("alist"))
            if not ok or (rec["pub_year"] and rec["pub_year"] < 2022):
                continue
            rec.update({"hub_id": pumch_hid, "pi_matched": last_pi, "pi_role": "LAST", "pi_aff_snip": last_aff})
            p_all.append(rec)
            in_ex = (rec["doi"] in excl_dois) or (rec["pmcid"] in excl_pmcs) or (rec["pmid"] in excl_pmids)
            if in_ex:
                rec["exclude_reason"] = "prior_cluster_C1_C71"
                p_ex.append(rec)
            elif rec["is_review"] or rec["is_retracted_pubmed"]:
                rec["exclude_reason"] = "review_or_retracted"
                p_ex.append(rec)
            elif rec["paper_key"] in global_seen_keys:
                rec["exclude_reason"] = "duplicate_in_C72"
                p_ex.append(rec)
            else:
                pi_norm = re.sub(r"\s+", " ", last_pi.lower()).strip()
                if pi_norm in seen_pumch_pis:
                    rec["exclude_reason"] = "same_pumch_pi_dedup"
                    p_ex.append(rec)
                else:
                    seen_pumch_pis.add(pi_norm)
                    global_seen_keys.add(rec["paper_key"])
                    p_new.append(rec)
                    if len(p_new) >= 65:  # Probe up to 65 distinct PUMCH clinical PIs to yield ~30-45 audited Excel papers!
                        break
        hub_papers_all[pumch_hid] = p_all
        hub_papers_new[pumch_hid] = p_new
        hub_excluded[pumch_hid] = p_ex
        print(f"[C72] {pumch_hid}: raw_pumch_lead={len(p_all)} | NEW_distinct_PIs_to_probe={len(p_new)} | excluded_or_same_pi={len(p_ex)}", flush=True)

    # 3. Probe all NEW papers concurrently for open Excel & ZIP Source Data
    all_new = [p for plist in hub_papers_new.values() for p in plist]
    print(f"[C72] Probing {len(all_new)} NEW unretracted papers across 4 hubs for open Excel + ZIP URLs (12 threads)...", flush=True)
    all_excel_items: List[Dict[str, Any]] = []
    all_zip_items: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(probe_paper_urls, p): p for p in all_new}
        for fut in concurrent.futures.as_completed(futs):
            e_list, z_list = fut.result()
            all_excel_items.extend(e_list[:16])
            if not e_list and z_list:
                all_zip_items.extend(z_list[:4])
            elif z_list:
                # Also grab small source-data zips even if 1-2 excel exist
                all_zip_items.extend(z_list[:2])
    print(f"[C72] Discovered {len(all_excel_items)} direct Excel URLs + {len(all_zip_items)} ZIP archives; downloading...", flush=True)

    # Download direct Excel & extract Excel from ZIPs
    dl_paths_by_key: Dict[str, List[Path]] = defaultdict(list)
    seen_dest = set()

    def dl_excel(item: Dict[str, Any]) -> Optional[Tuple[str, Path]]:
        hid, pk, u = item["hub_id"], item["paper_key"], item["url"]
        fn = re.sub(r"[^A-Za-z0-9._-]+", "_", u.split("/")[-1].split("?")[0]).strip("._")
        if not fn.lower().endswith((".xlsx", ".xls", ".xlsm")):
            fn += ".xlsx"
        dest = xlsx_root / hid / pk / fn
        try:
            with httpx.Client(timeout=25.0, follow_redirects=True) as cli:
                r = cli.get(u, headers={"User-Agent": BROWSER_UA})
                if r.status_code == 200 and 400 <= len(r.content) <= 18 * 1024 * 1024:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(r.content)
                    return (f"{hid}::{pk}", dest)
        except Exception:
            pass
        return None

    def dl_zip(item: Dict[str, Any]) -> List[Tuple[str, Path]]:
        out_z = []
        if item.get("size", 0) > 25 * 1024 * 1024:
            return out_z
        hid, pk, u = item["hub_id"], item["paper_key"], item["url"]
        try:
            with httpx.Client(timeout=25.0, follow_redirects=True) as cli:
                r = cli.get(u, headers={"User-Agent": BROWSER_UA})
                if r.status_code == 200 and len(r.content) <= 25 * 1024 * 1024 and zipfile.is_zipfile(io.BytesIO(r.content)):
                    with zipfile.ZipFile(io.BytesIO(r.content)) as zf:
                        for zn in zf.namelist():
                            if zn.startswith("__MACOSX") or Path(zn).name.startswith("._"):
                                continue
                            if zn.lower().endswith((".xlsx", ".xls", ".xlsm")):
                                data = zf.read(zn)
                                if 400 <= len(data) <= 18 * 1024 * 1024:
                                    fn = re.sub(r"[^A-Za-z0-9._-]+", "_", f"zip_{Path(zn).name}").strip("._")
                                    dest = xlsx_root / hid / pk / fn
                                    dest.parent.mkdir(parents=True, exist_ok=True)
                                    dest.write_bytes(data)
                                    out_z.append((f"{hid}::{pk}", dest))
        except Exception:
            pass
        return out_z

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        for res in ex.map(dl_excel, all_excel_items):
            if res and str(res[1]) not in seen_dest:
                seen_dest.add(str(res[1]))
                dl_paths_by_key[res[0]].append(res[1])
        for zres in ex.map(dl_zip, all_zip_items):
            for res in zres:
                if str(res[1]) not in seen_dest:
                    seen_dest.add(str(res[1]))
                    dl_paths_by_key[res[0]].append(res[1])

    all_wb_tasks = [(k, str(fp)) for k, fps in dl_paths_by_key.items() for fp in sorted(fps)]
    print(f"[C72] Running 10-layer zero-timeout audit on {len(all_wb_tasks)} workbooks across {len(dl_paths_by_key)} papers (6 workers)...", flush=True)

    wb_by_key: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(max_workers=6) as pex:
        fut_map = {pex.submit(audit_workbook_10layer, fp_str): k for k, fp_str in all_wb_tasks}
        for fut in concurrent.futures.as_completed(fut_map):
            k = fut_map[fut]
            try:
                wb_by_key[k].append(fut.result())
            except Exception as e:
                wb_by_key[k].append({"file": "ERR", "error": str(e)})

    # 4. Cross-paper 4-gram check per hub (using cross_4grams emitted by audit_single_workbook)
    cross_hits: Dict[str, List[Dict[str, Any]]] = {}
    for hid in hub_papers_new:
        gmap: Dict[Tuple[float, ...], List[str]] = defaultdict(list)
        for k, xlist in wb_by_key.items():
            if not k.startswith(hid + "::"):
                continue
            pk = k.split("::", 1)[1]
            for x in xlist:
                for g, sn, loc in x.get("cross_4grams") or []:
                    gmap[tuple(g)].append(f"{pk}/{x.get('file', '?')}::{sn}!{loc}")
        ch = []
        for g, locs in gmap.items():
            pks = {l.split("/")[0] for l in locs}
            if len(pks) >= 2:
                ch.append({"vals": list(g), "papers": sorted(pks), "locs": locs[:6]})
                if len(ch) >= 20:
                    break
        cross_hits[hid] = ch

    # 5. OA PMC XML Suite (statcheck + ICLAC v14 + live GEO/PRJNA/PXD) on all audited + OA papers
    print("[C72] Running OA PMC XML suite (statcheck + ICLAC v14 + live GEO/BioProject/PXD) + PUMCH macro telemetry...", flush=True)
    xml_suite = run_xml_suite(all_new)
    rw_macro = check_rw_and_pumch_macro(all_new)

    # Attach counts & build need_institutional_pdf.csv
    need_pdf_rows = []
    for p in all_new:
        k = f"{p['hub_id']}::{p['paper_key']}"
        cnt = len(wb_by_key.get(k) or [])
        p["xlsx_audited_count"] = cnt
        if cnt == 0:
            need_pdf_rows.append({
                "hub_id": p["hub_id"],
                "paper_key": p["paper_key"],
                "pmid": p["pmid"],
                "pmcid": p["pmcid"],
                "doi": p["doi"],
                "year": p["pub_year"],
                "journal": p["journal"],
                "pi_matched": p["pi_matched"],
                "pi_role": p["pi_role"],
                "last_author": p["last_author"],
                "reason": "oa_pmc_no_public_excel" if p["pmcid"] else "paywalled_or_no_pmc_excel",
                "title": p["title"][:140],
            })
        p.pop("abstract", None)

    if need_pdf_rows:
        with (OUT_ROOT / "need_institutional_pdf.csv").open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(need_pdf_rows[0].keys()))
            w.writeheader()
            w.writerows(need_pdf_rows)

    raw_out = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round(time.monotonic() - t0, 1),
        "hub_papers_new": hub_papers_new,
        "hub_excluded": hub_excluded,
        "hub_raw_counts": {k: len(v) for k, v in hub_papers_all.items()},
        "hub_errata_papers": {k: [{"paper_key": r["paper_key"], "year": r["pub_year"], "journal": r["journal"], "doi": r["doi"]} for r in v if r.get("has_erratum")] for k, v in hub_papers_all.items()},
        "hub_retracted_pubmed_counts": {k: sum(1 for r in v if r.get("is_retracted_pubmed")) for k, v in hub_papers_all.items()},
        "workbook_audits": dict(wb_by_key),
        "cross_paper_4gram_hits": cross_hits,
        "xml_suite": xml_suite,
        "rw_and_pumch_macro": rw_macro,
        "need_institutional_pdf_count": len(need_pdf_rows),
    }
    (OUT_ROOT / "c72_full_audit_raw.json").write_text(json.dumps(raw_out, indent=2, ensure_ascii=False), encoding="utf-8")

    # Emit comprehensive triage printout
    tlines = []
    def tlog(m: str = "") -> None:
        tlines.append(str(m))
        print(m, flush=True)

    tlog("=" * 95)
    tlog(f"CLUSTER C72 COMPLETE HARVEST & 10-LAYER TRIAGE SUMMARY (elapsed={raw_out['elapsed_seconds']}s)")
    tlog("=" * 95)
    tlog(f"PUMCH 2018-2026 Macro Telemetry: {rw_macro['pumch_macro_2018_2026']}")
    tlog(f"RW paper hits: {rw_macro['paper_rw_hits']}")
    tlog(f"RW hub author totals: { {k: v['count'] for k, v in rw_macro['hub_author_rw'].items()} }")
    tlog(f"Cross-paper 4-gram hits: { {k: len(v) for k, v in cross_hits.items()} }")
    for hid, ch in cross_hits.items():
        for item in ch[:5]:
            tlog(f"  [CROSS4 {hid}] {item}")
    tlog(f"XML scanned: {xml_suite['xml_scanned']} | Statcheck matches: {len(xml_suite['statcheck_matches'])} | ICLAC candidates: {len(xml_suite['iclac_candidates'])}")
    for ic in xml_suite["iclac_candidates"]:
        tlog(f"  [ICLAC] {ic['hub']} | {ic['paper']} ({ic['year']} {ic['journal']}) {ic['doi']} -> {ic['hits']}")
    for st in xml_suite["statcheck_matches"][:15]:
        tlog(f"  [STATCHECK] {st}")
    bad_accs = [a for a in xml_suite["accessions_checked"] if not a["status"].startswith("LIVE") and a["status"] != "GSA_CRA_UNCHECKED_API"]
    tlog(f"XML Accessions checked: {len(xml_suite['accessions_checked'])} | Non-LIVE: {len(bad_accs)} -> {bad_accs[:15]}")

    for hid in list(hub_papers_new.keys()):
        plist = hub_papers_new[hid]
        aud = [p for p in plist if p["xlsx_audited_count"] > 0]
        tot_x = sum(p["xlsx_audited_count"] for p in aud)
        tlog(f"\n{'#'*25} {hid} {'#'*25}")
        tlog(f"  Raw={raw_out['hub_raw_counts'][hid]} | NEW_unret={len(plist)} | Excel_Audited={len(aud)} ({tot_x} xlsx) | NeedPDF={len(plist)-len(aud)} | Errata={len(raw_out['hub_errata_papers'][hid])}")
        for p in sorted(aud, key=lambda x: (-x["pub_year"], x["paper_key"])):
            k = f"{hid}::{p['paper_key']}"
            hits = summarize_signals_10layer(wb_by_key.get(k) or [])
            tag = f"SIGNALS={len(hits)}" if hits else "ZERO_SIGNALS (CLEAN)"
            tlog(f"\n  PAPER {p['paper_key']:12s} ({p['pub_year']} {p['journal'][:28]:28s}) | {p['doi']} | PI={p['pi_matched']} [{p['pi_role']}] | LAST={p['last_author']} | xlsx={p['xlsx_audited_count']:2d} | {tag}")
            for h in hits[:14]:
                tlog(f"      {h}")
            if len(hits) > 14:
                tlog(f"      ... (+{len(hits)-14} more signals)")

    (OUT_ROOT / "c72_triage_out.txt").write_text("\n".join(tlines), encoding="utf-8")
    print(f"\n[C72] DONE! Saved triage ({len(tlines)} lines) to {OUT_ROOT / 'c72_triage_out.txt'}", flush=True)


if __name__ == "__main__":
    main()

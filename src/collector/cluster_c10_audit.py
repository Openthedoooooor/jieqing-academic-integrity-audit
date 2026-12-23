#!/usr/bin/env python3
"""
Cluster-Expansion Specialist Team C10 — Ring 1-2 Deep Source Data & OOXML Audit
+ Ring 3 Retraction/Errata Baseline for 3 Unretracted Double-Hit / L1 Seed Labs:
  1. Wei Li (81925015, CAS IOZ / Guangzhou Women & Children's Med Center; leways@*)
  2. Wen Liu (82125028, Xiamen University; w2liu@xmu.edu.cn)
  3. Hongjie Yao (31925009, CAS GIBH / Guangzhou National Lab; yao_hongjie@*)

Runs exclusively on R2 under `/home/auditor/10T3/paper_audit/cluster_C10_s3_seeds/`.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import datetime as dt
import hashlib
import json
import math
import re
import signal
import sqlite3
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import httpx
import numpy as np
import openpyxl

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
from vector_excel import excel_forensics  # type: ignore  # noqa: E402

OUT_ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C10_s3_seeds")
JIEQING_JSONL = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl")
RW_SQLITE = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
S3_FEEDER_XLSX = Path("/home/auditor/10T3/paper_audit/s3_fast_feeder/xlsx")

UA = "PaperAuditC10/1.0 (Academic Research Integrity Audit; mailto:audit@research-integrity.org)"
BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)

# Already-reported seed papers (kept for cross-paper matching, excluded from NEW hit counts)
SEED_PMCIDS = {"PMC9184850", "PMC8349662", "PMC10477896", "PMC10233356", "PMC11099042"}
SEED_DOIS = {
    "10.1083/jcb.202108015",
    "10.1111/cpr.13080",
    "10.1002/advs.202206663",
    "10.1158/1078-0432.ccr-22-2706",
    "10.1038/s44318-024-00086-5",
}

LAB_CONFIGS: Dict[str, Dict[str, Any]] = {
    "Wei_Li_81925015": {
        "pi_name": "Wei Li (李卫)",
        "grant_id": "81925015",
        "institutes": [
            "Guangzhou Women and Children's Medical Center",
            "Institute of Zoology, Chinese Academy of Sciences",
        ],
        "rw_inst_queries": ["Institute of Zoology", "Guangzhou Women and Children"],
        "pubmed_queries": [
            "81925015[Grant Number] AND 2016:2026[dp]",
            '"leways@ioz.ac.cn"[Affiliation] OR "leways@gwcmc.org"[Affiliation] OR "leways@lzu.edu.cn"[Affiliation]',
            '("Li W"[Author] OR "Li Wei"[Author]) AND "Guangzhou Women and Children"[Affiliation] AND 2016:2026[dp]',
            '("Li W"[Author]) AND "Institute of Zoology"[Affiliation] AND (spermatogenesis[Title/Abstract] OR meiosis[Title/Abstract] OR acrosome[Title/Abstract] OR ciliogenesis[Title/Abstract] OR cilia[Title/Abstract] OR RNF20[Title/Abstract] OR IFT46[Title/Abstract] OR sperm[Title/Abstract] OR "Chao Liu"[Author]) AND 2016:2026[dp]',
        ],
        "exact_emails": ("leways@gwcmc.org", "leways@ioz.ac.cn", "leways@lzu.edu.cn"),
        "exclude_emails": ("liwei@ioz.ac.cn",),  # Different CAS IOZ PI (李伟, CRISPR/haploid ESCs)
    },
    "Wen_Liu_82125028": {
        "pi_name": "Wen Liu (刘文)",
        "grant_id": "82125028",
        "institutes": [
            "School of Pharmaceutical Sciences, Xiamen University",
            "Fujian Provincial Key Laboratory of Innovative Drug Target Research",
        ],
        "rw_inst_queries": ["Xiamen University"],
        "pubmed_queries": [
            "82125028[Grant Number] AND 2016:2026[dp]",
            '"w2liu@xmu.edu.cn"[Affiliation]',
            '("Liu W"[Author] OR "Liu Wen"[Author]) AND "Xiamen University"[Affiliation] AND ("Pharmaceutical Sciences"[Affiliation] OR "Innovative Drug Target"[Affiliation] OR "Cellular Stress Biology"[Affiliation]) AND 2016:2026[dp]',
        ],
        "exact_emails": ("w2liu@xmu.edu.cn",),
        "exclude_emails": (),
    },
    "Hongjie_Yao_31925009": {
        "pi_name": "Hongjie Yao (姚红杰)",
        "grant_id": "31925009",
        "institutes": [
            "Guangzhou Institutes of Biomedicine and Health, Chinese Academy of Sciences",
            "Guangzhou National Laboratory",
        ],
        "rw_inst_queries": ["Guangzhou Institutes of Biomedicine", "Guangzhou Laboratory", "Guangzhou National Laboratory"],
        "pubmed_queries": [
            "31925009[Grant Number] AND 2016:2026[dp]",
            '"yao_hongjie@gibh.ac.cn"[Affiliation] OR "yao_hongjie@gzlab.ac.cn"[Affiliation]',
            '("Yao H"[Author] OR "Yao HJ"[Author]) AND ("Guangzhou Institutes of Biomedicine"[Affiliation] OR "Guangzhou National Laboratory"[Affiliation] OR "Guangzhou Laboratory"[Affiliation] OR "Bioland Laboratory"[Affiliation]) AND 2016:2026[dp]',
        ],
        "exact_emails": ("yao_hongjie@gibh.ac.cn", "yao_hongjie@gzlab.ac.cn"),
        "exclude_emails": (),
    },
}

# Raw OOXML formula regexes
RNG_FORMULA_RE = re.compile(
    r"\b(?:RAND|RANDBETWEEN|RANDARRAY|NORM\.INV|NORMINV|NORM\.S\.INV|NORMSINV|LOGNORM\.INV|T\.INV)\s*\(",
    re.I,
)
OFFSET_FORMULA_RE = re.compile(
    r"^\s*=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([+-])\s*(\d+(?:\.\d+)?)\s*$"
)
SCALE_FORMULA_RE = re.compile(
    r"^\s*=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([*/])\s*(\d+(?:\.\d+)?)\s*$"
)
AFFINE_FORMULA_RE = re.compile(
    r"^\s*=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([*/])\s*(\d+(?:\.\d+)?)\s*([+-])\s*(\d+(?:\.\d+)?)\s*$"
)
BENIGN_FACTORS = {
    1e-6, 1e-4, 1e-3, 0.01, 0.1, 0.25, 0.5, 1.0, 2.0, 3.0, 4.0, 10.0, 12.0,
    24.0, 60.0, 100.0, 1000.0, 3600.0, 1e4, 1e5, 1e6,
}


def norm_doi(raw: Optional[str]) -> str:
    if not raw:
        return ""
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", raw.strip(), flags=re.I).lower()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for ch in iter(lambda: fh.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


# =============================================================================
# 1. PubMed E-utilities Discovery & Strict Author Disambiguation
# =============================================================================

def pubmed_esearch(client: httpx.Client, term: str, retmax: int = 300) -> List[str]:
    time.sleep(0.36)
    r = client.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
        params={"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"},
        headers={"User-Agent": UA},
    )
    if r.status_code != 200:
        return []
    try:
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []


def pubmed_efetch_details(client: httpx.Client, pmids: List[str]) -> List[Dict[str, Any]]:
    """Fetch full PubMed XML metadata in batches of 80."""
    records: List[Dict[str, Any]] = []
    for i in range(0, len(pmids), 80):
        batch = pmids[i : i + 80]
        time.sleep(0.38)
        r = client.post(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
            data={"db": "pubmed", "id": ",".join(batch), "retmode": "xml"},
            headers={"User-Agent": UA},
            timeout=35.0,
        )
        if r.status_code != 200:
            continue
        try:
            root = ET.fromstring(r.text)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/Title") or "").strip()
            yr_txt = (
                art.findtext(".//Journal/JournalIssue/PubDate/Year")
                or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate")
                or ""
            )
            m_yr = re.search(r"(20\d{2}|19\d{2})", yr_txt)
            pub_year = int(m_yr.group(1)) if m_yr else None

            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                id_type = (aid.attrib.get("IdType") or "").lower()
                if id_type == "doi" and aid.text:
                    doi = norm_doi(aid.text)
                elif id_type == "pmc" and aid.text:
                    pmcid = aid.text.strip().upper()
                    if pmcid and not pmcid.startswith("PMC"):
                        pmcid = "PMC" + pmcid

            grants = [
                (g.findtext("GrantID") or "").strip()
                for g in art.findall(".//GrantList/Grant")
                if (g.findtext("GrantID") or "").strip()
            ]
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            cc_list = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                cc_list.append({
                    "ref_type": cc.attrib.get("RefType", ""),
                    "pmid": (cc.findtext("PMID") or "").strip(),
                    "ref_source": (cc.findtext("RefSource") or "").strip(),
                })

            authors = []
            all_affs = []
            all_emails = []
            for au in art.findall(".//AuthorList/Author"):
                last = (au.findtext("LastName") or "").strip()
                fore = (au.findtext("ForeName") or "").strip()
                affs = [a.text.strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
                all_affs.extend(affs)
                ems = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", " ".join(affs))
                all_emails.extend(e.lower() for e in ems)
                authors.append({"last": last, "fore": fore, "name": f"{fore} {last}".strip(), "affs": affs, "emails": [e.lower() for e in ems]})

            abstract = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))

            records.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "pub_year": pub_year,
                "journal": journal,
                "title": title,
                "grants": grants,
                "pub_types": pub_types,
                "comments_corrections": cc_list,
                "authors": authors,
                "last_author": authors[-1]["name"] if authors else "",
                "all_affs_text": " | ".join(all_affs),
                "all_emails": sorted(set(all_emails)),
                "abstract": abstract[:1200],
            })
    return records


def strict_verify_lab_membership(lab_key: str, rec: Dict[str, Any]) -> Tuple[bool, str]:
    """Strict disambiguation preventing Wei Li (李卫 vs 李伟) and Wen Liu homonym conflation."""
    cfg = LAB_CONFIGS[lab_key]
    yr = rec.get("pub_year")
    if not yr or not (2016 <= int(yr) <= 2026):
        return False, "out_of_year_range"
    # Skip standalone erratum / retraction notice records (tracked separately via CommentsCorrections)
    pts_l = " ".join(p.lower() for p in rec.get("pub_types", []))
    if "published erratum" in pts_l or "retraction of publication" in pts_l or "expression of concern" in pts_l:
        return False, "notice_article_not_primary"

    emails = set(rec.get("all_emails") or [])
    for ex_em in cfg["exclude_emails"]:
        if ex_em in emails:
            return False, f"excluded_homonym_email:{ex_em}"

    grants_txt = " ".join(rec.get("grants") or [])
    affs_l = (rec.get("all_affs_text") or "").lower()
    text_l = (rec.get("title", "") + " " + rec.get("abstract", "")).lower()

    # Tier 1: Exact NSFC Jieqing grant number OR exact verified PI email
    if cfg["grant_id"] in grants_txt:
        return True, f"exact_grant:{cfg['grant_id']}"
    for em in cfg["exact_emails"]:
        if em in emails:
            return True, f"exact_email:{em}"

    if lab_key == "Wei_Li_81925015":
        # Check Wei Li appears as author
        has_wl = any(
            a["last"].lower() == "li" and a["fore"].lower() in ("wei", "w")
            for a in rec.get("authors", [])
        )
        if not has_wl:
            return False, "no_wei_li_author"
        # Guangzhou Women and Children's Medical Center (his primary post-2021 affiliation!)
        if "guangzhou women and children" in affs_l:
            return True, "wei_li_gwcmc_aff"
        # CAS IOZ ONLY when co-authored with core lab members or strict spermatogenesis/meiosis/cilia/autophagy/RNF20 domain
        # AND NOT CRISPR/haploid/gene-editing (李伟's domain!)
        if "institute of zoology" in affs_l:
            crispr_homonym = any(k in text_l for k in ("crispr", "cas9", "cas12", "cas13", "prime edit", "base edit", "haploid", "synthetic chromosome", "chromosome fusion"))
            liwei_bio_domain = any(
                k in text_l
                for k in ("spermatogen", "spermiogen", "acrosome", "meiosi", "cilia", "ciliogen", "flagell", "sperm ", "rnf20", "ift46", "zyg11b", "atg7", "autophag", "testis", "seminiferous")
            )
            has_core_coauthor = any(
                a["name"].lower() in ("chao liu", "yinghong chen", "huafang wei", "haichao li")
                for a in rec.get("authors", [])
            )
            if (liwei_bio_domain or has_core_coauthor) and not crispr_homonym:
                return True, "wei_li_ioz_domain_verified"
        return False, "wei_li_homonym_rejected"

    if lab_key == "Wen_Liu_82125028":
        has_wliu = any(
            a["last"].lower() == "liu" and a["fore"].lower() in ("wen", "w")
            for a in rec.get("authors", [])
        )
        if not has_wliu:
            return False, "no_wen_liu_author"
        if "xiamen university" in affs_l and any(
            k in affs_l for k in ("pharmaceutical sciences", "innovative drug target", "cellular stress biology")
        ):
            return True, "wen_liu_xmu_pharm_verified"
        return False, "wen_liu_homonym_rejected"

    if lab_key == "Hongjie_Yao_31925009":
        has_hyao = any(
            a["last"].lower() == "yao" and a["fore"].lower().replace("-", "").replace(" ", "") in ("hongjie", "hj", "h")
            for a in rec.get("authors", [])
        )
        if not has_hyao:
            return False, "no_hongjie_yao_author"
        if any(k in affs_l for k in ("guangzhou institutes of biomedicine", "guangzhou national laboratory", "guangzhou laboratory", "bioland laboratory")):
            return True, "hongjie_yao_gibh_gzlab_verified"
        return False, "hongjie_yao_homonym_rejected"

    return False, "unknown_lab"


# =============================================================================
# 2. Ring 3 Retraction Watch & PubMed Errata Baseline
# =============================================================================

def run_ring3_baseline(lab_corpora: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    db = sqlite3.connect(f"file:{RW_SQLITE}?mode=ro", uri=True)
    rw_by_doi: Dict[str, Dict[str, Any]] = {}
    rw_by_pmid: Dict[str, Dict[str, Any]] = {}
    for row in db.execute(
        "SELECT record_id, original_doi_norm, original_pmid, title, journal, retraction_date_iso, retraction_nature, reason, author, institution FROM retractions"
    ):
        rec = {
            "record_id": row[0],
            "doi": row[1],
            "pmid": row[2],
            "title": row[3],
            "journal": row[4],
            "retraction_date": row[5],
            "nature": row[6],
            "reason": row[7],
            "author": row[8],
            "institution": row[9],
        }
        if row[1]:
            rw_by_doi[str(row[1]).strip().lower()] = rec
        if row[2] and str(row[2]).strip() not in ("", "0"):
            rw_by_pmid[str(row[2]).strip()] = rec

    ring3: Dict[str, Any] = {"labs": {}, "host_institutes": {}}
    for lab_key, papers in lab_corpora.items():
        cfg = LAB_CONFIGS[lab_key]
        rw_hits = []
        pubmed_errata = []
        pubmed_retractions = []
        for p in papers:
            d = p["doi"]
            pm = p["pmid"]
            rw = rw_by_doi.get(d) or rw_by_pmid.get(pm)
            p["rw_match"] = rw
            if rw:
                rw_hits.append({"pmid": pm, "doi": d, "title": p["title"], **rw})
            cc_types = [c["ref_type"] for c in p.get("comments_corrections", [])]
            p["has_erratum"] = any("erratum" in t.lower() for t in cc_types)
            p["is_retracted_pubmed"] = any("retraction" in t.lower() or "expressionofconcern" in t.lower() for t in cc_types) or bool(rw)
            if p["has_erratum"]:
                pubmed_errata.append({"pmid": pm, "pmcid": p["pmcid"], "doi": d, "year": p["pub_year"], "journal": p["journal"], "title": p["title"], "cc": p["comments_corrections"]})
            if p["is_retracted_pubmed"]:
                pubmed_retractions.append({"pmid": pm, "pmcid": p["pmcid"], "doi": d, "year": p["pub_year"], "journal": p["journal"], "title": p["title"], "rw": rw})

        # Host institute Retraction Watch counts
        inst_stats = {}
        for iq in cfg["rw_inst_queries"]:
            cnt = db.execute("SELECT COUNT(*) FROM retractions WHERE institution LIKE ?", (f"%{iq}%",)).fetchone()[0]
            img_cnt = db.execute(
                "SELECT COUNT(*) FROM retractions WHERE institution LIKE ? AND (reason LIKE '%Image%' OR reason LIKE '%Duplication%' OR reason LIKE '%Manipulation%')",
                (f"%{iq}%",),
            ).fetchone()[0]
            inst_stats[iq] = {"total_rw_records": cnt, "image_or_dup_records": img_cnt}

        ring3["labs"][lab_key] = {
            "pi_name": cfg["pi_name"],
            "grant_id": cfg["grant_id"],
            "total_2016_2026_papers": len(papers),
            "retraction_watch_hits": len(rw_hits),
            "pubmed_retracted_or_eoc": len(pubmed_retractions),
            "pubmed_errata_count": len(pubmed_errata),
            "rw_hit_details": rw_hits,
            "pubmed_errata_details": pubmed_errata,
            "host_institute_rw_baseline": inst_stats,
        }
    db.close()
    return ring3


# =============================================================================
# 3. Multi-Channel Source Data `.xlsx`/`.xlsm`/`.xls` Harvest
# =============================================================================

def discover_excel_urls_for_paper(task: Tuple[str, Dict[str, Any]]) -> Dict[str, Any]:
    """Query AWS S3 + Nature/Springer ESM + BioC + OA landing HTML for ALL .xlsx/.xls Source Data URLs."""
    lab_key, p = task
    pmcid = p.get("pmcid", "")
    doi = p.get("doi", "")
    found_urls: List[Dict[str, Any]] = []
    seen_urls = set()
    channels_checked: List[str] = []

    def _add(url: str, source: str, size: int = 0) -> None:
        if url not in seen_urls:
            seen_urls.add(url)
            fname = urllib.parse.unquote(url.split("?")[0].rstrip("/").split("/")[-1])
            found_urls.append({"url": url, "filename": fname, "source": source, "size": size})

    with httpx.Client(timeout=20.0, follow_redirects=True) as client:
        # Channel 1: AWS S3 pmc-oa-opendata (fast, zero rate limit!)
        if pmcid:
            channels_checked.append("pmc_s3")
            try:
                r = client.get(
                    "https://pmc-oa-opendata.s3.amazonaws.com/",
                    params={"list-type": "2", "prefix": f"{pmcid}."},
                    headers={"User-Agent": UA},
                )
                if r.status_code == 200:
                    root = ET.fromstring(r.text)
                    for cont in root.iter():
                        if not cont.tag.endswith("Contents"):
                            continue
                        key, sz = None, 0
                        for ch in cont:
                            if ch.tag.endswith("Key"):
                                key = ch.text
                            elif ch.tag.endswith("Size") and ch.text and ch.text.isdigit():
                                sz = int(ch.text)
                        if key and key.lower().endswith((".xlsx", ".xlsm", ".xls")):
                            u = f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(key, safe='/')}"
                            _add(u, "pmc_s3", sz)
            except Exception:
                pass

        # Channel 2: Nature / Springer Nature / BMC public ESM Source Data links (works even for PAYWALLED Nature/Nature Cancer/EMBO!)
        if doi.startswith(("10.1038/", "10.1186/", "10.1007/", "10.15252/")):
            channels_checked.append("springer_nature_esm")
            landing = (
                f"https://www.nature.com/articles/{doi.split('/', 1)[1]}"
                if doi.startswith("10.1038/")
                else f"https://doi.org/{doi}"
            )
            try:
                r = client.get(landing, headers={"User-Agent": BROWSER_UA}, timeout=20.0)
                if r.status_code == 200:
                    for m in re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xlsm|xls)', r.text, re.I):
                        _add(m, "springer_nature_esm", 0)
                    for m in re.findall(r'https://[^"\'\s<>]*embopress\.org[^"\'\s<>]+\.(?:xlsx|xlsm|xls)', r.text, re.I):
                        _add(m, "embo_esm", 0)
            except Exception:
                pass

        # Channel 3: eLife direct Source Data links
        if doi.startswith("10.7554/elife."):
            channels_checked.append("elife_html")
            art_id = doi.split(".")[-1]
            try:
                r = client.get(f"https://elifesciences.org/articles/{art_id}", headers={"User-Agent": BROWSER_UA}, timeout=20.0)
                if r.status_code == 200:
                    for m in re.findall(r'https://cdn\.elifesciences\.org/articles/[^"\'\s<>]+\.(?:xlsx|xlsm|xls)', r.text, re.I):
                        _add(m, "elife_cdn", 0)
            except Exception:
                pass

        # Channel 4: NCBI BioC Supplementary Materials API fallback if PMCID exists and S3 had 0 excels
        if pmcid and not found_urls:
            channels_checked.append("ncbi_bioc")
            try:
                r = client.get(
                    f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list",
                    headers={"User-Agent": UA},
                    timeout=15.0,
                )
                if r.status_code == 200 and r.text.lstrip().startswith("["):
                    for item in r.json():
                        orig = item.get("original_file") or ""
                        if orig.lower().endswith((".xlsx", ".xlsm", ".xls")):
                            _add(orig, "ncbi_bioc", 0)
            except Exception:
                pass

    return {
        "lab_key": lab_key,
        "pmid": p["pmid"],
        "pmcid": pmcid,
        "doi": doi,
        "channels_checked": channels_checked,
        "excel_urls": found_urls,
    }


def download_excel_item(task: Tuple[str, str, Dict[str, Any], Path, int, float]) -> Dict[str, Any]:
    lab_key, paper_key, item, xlsx_root, max_bytes, max_sec = task
    fname = re.sub(r"[^A-Za-z0-9._-]+", "_", item["filename"]).strip("._") or "supp.xlsx"
    dest = xlsx_root / lab_key / paper_key / fname
    dest.parent.mkdir(parents=True, exist_ok=True)

    # Reuse already-downloaded S3 feeder cache if identical filename exists for same PMCID!
    if paper_key.startswith("PMC"):
        cached_s3 = S3_FEEDER_XLSX / paper_key / fname
        if cached_s3.is_file() and cached_s3.stat().st_size > 100 and not dest.is_file():
            dest.write_bytes(cached_s3.read_bytes())

    if dest.is_file() and dest.stat().st_size > 100:
        return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "path": str(dest), "size": dest.stat().st_size, "status": "cached", "url": item["url"], "source": item["source"]}

    if item.get("size", 0) > max_bytes:
        return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": "skipped_too_large", "size": item["size"], "url": item["url"], "source": item["source"]}

    tmp = dest.with_suffix(dest.suffix + ".part")
    for attempt in range(2):
        t0 = time.monotonic()
        try:
            with httpx.Client(timeout=25.0, follow_redirects=True) as client:
                with client.stream("GET", item["url"], headers={"User-Agent": BROWSER_UA}) as r:
                    if r.status_code != 200:
                        return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": f"http_{r.status_code}", "url": item["url"], "source": item["source"]}
                    ct = (r.headers.get("content-type") or "").lower()
                    if "text/html" in ct:
                        return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": "html_blocked", "url": item["url"], "source": item["source"]}
                    total = 0
                    first = b""
                    with tmp.open("wb") as fh:
                        for ch in r.iter_bytes(65536):
                            if not first:
                                first = ch[:128]
                                if first.lstrip().lower().startswith((b"<!doctype html", b"<html")):
                                    fh.close()
                                    tmp.unlink(missing_ok=True)
                                    return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": "html_body", "url": item["url"], "source": item["source"]}
                            if (time.monotonic() - t0) > max_sec:
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": f"skipped_slow_{int(max_sec)}s", "url": item["url"], "source": item["source"]}
                            total += len(ch)
                            if total > max_bytes:
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": "exceeded_limit", "url": item["url"], "source": item["source"]}
                            fh.write(ch)
            if total < 100:
                tmp.unlink(missing_ok=True)
                return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": "too_small", "url": item["url"], "source": item["source"]}
            tmp.replace(dest)
            return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "path": str(dest), "size": dest.stat().st_size, "status": "downloaded", "url": item["url"], "source": item["source"]}
        except Exception as exc:
            tmp.unlink(missing_ok=True)
            if attempt == 1:
                return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": f"error:{exc}", "url": item["url"], "source": item["source"]}
            time.sleep(1.0)
    return {"lab_key": lab_key, "paper_key": paper_key, "filename": fname, "status": "failed", "url": item["url"], "source": item["source"]}


# =============================================================================
# 4. 6-Layer Deep Excel & OOXML Forensics (v1.1 + Ratio + 0.1-tail + Jitter + Cross-Paper)
# =============================================================================

def inspect_ooxml_xml(xlsx_path: Path) -> Dict[str, Any]:
    res: Dict[str, Any] = {
        "file": xlsx_path.name,
        "size_bytes": xlsx_path.stat().st_size,
        "formula_total": 0,
        "rng_formulas": [],
        "offset_scale_formulas": [],
        "hidden_sheets": [],
        "comments": [],
        "metadata": {},
        "error": None,
    }
    if not zipfile.is_zipfile(xlsx_path):
        res["error"] = "not_ooxml_zip"
        return res
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            names = zf.namelist()
            if "docProps/core.xml" in names:
                try:
                    cr = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in cr:
                        tag = el.tag.split("}")[-1]
                        if el.text and el.text.strip():
                            res["metadata"][tag] = el.text.strip()
                except Exception:
                    pass
            sheet_map: Dict[str, Dict[str, str]] = {}
            if "xl/workbook.xml" in names:
                wb_r = ET.fromstring(zf.read("xl/workbook.xml"))
                rel_map: Dict[str, str] = {}
                if "xl/_rels/workbook.xml.rels" in names:
                    rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    for rel in rr:
                        rid, tgt = rel.attrib.get("Id"), rel.attrib.get("Target", "")
                        if rid and tgt:
                            nt = tgt.lstrip("/")
                            rel_map[rid] = nt if nt.startswith("xl/") else "xl/" + nt
                for i_s, sh in enumerate(wb_r.iter()):
                    if not (sh.tag.endswith("}sheet") or sh.tag == "sheet"):
                        continue
                    sn = sh.attrib.get("name", f"Sheet{i_s+1}")
                    st = sh.attrib.get("state", "visible")
                    rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                    sp = rel_map.get(rid, f"xl/worksheets/sheet{i_s+1}.xml") if rid else f"xl/worksheets/sheet{i_s+1}.xml"
                    sheet_map[sp] = {"name": sn, "state": st}

            for sp in sorted(n for n in names if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")):
                sinfo = sheet_map.get(sp, {"name": Path(sp).stem, "state": "visible"})
                sn, st = sinfo["name"], sinfo["state"]
                non_empty, num_cells = 0, 0
                try:
                    sr = ET.fromstring(zf.read(sp))
                except Exception:
                    continue
                for c_el in sr.iter():
                    if not (c_el.tag.endswith("}c") or c_el.tag == "c"):
                        continue
                    ref = c_el.attrib.get("r", "")
                    ctype = c_el.attrib.get("t", "")
                    f_el = v_el = None
                    for ch in c_el:
                        if ch.tag.endswith("}f") or ch.tag == "f":
                            f_el = ch
                        elif ch.tag.endswith("}v") or ch.tag == "v":
                            v_el = ch
                    vtxt = (v_el.text or "").strip() if v_el is not None else ""
                    if vtxt:
                        non_empty += 1
                        if ctype in ("", "n"):
                            num_cells += 1
                    if f_el is not None and f_el.text:
                        ft = f_el.text.strip()
                        res["formula_total"] += 1
                        if RNG_FORMULA_RE.search(ft) and len(res["rng_formulas"]) < 40:
                            res["rng_formulas"].append({"sheet": sn, "cell": ref, "formula": ft, "cached": vtxt})
                        m_off = OFFSET_FORMULA_RE.match(ft)
                        if m_off:
                            val = float(m_off.group(2))
                            if val not in (0.0, 1.0) and len(res["offset_scale_formulas"]) < 40:
                                res["offset_scale_formulas"].append({"kind": "offset", "sheet": sn, "cell": ref, "formula": ft, "cached": vtxt})
                        m_sc = SCALE_FORMULA_RE.match(ft)
                        if m_sc:
                            val = float(m_sc.group(2))
                            if val not in BENIGN_FACTORS and val != 0.0 and len(res["offset_scale_formulas"]) < 40:
                                res["offset_scale_formulas"].append({"kind": "scale", "sheet": sn, "cell": ref, "formula": ft, "cached": vtxt})
                        m_af = AFFINE_FORMULA_RE.match(ft)
                        if m_af and len(res["offset_scale_formulas"]) < 40:
                            res["offset_scale_formulas"].append({"kind": "affine", "sheet": sn, "cell": ref, "formula": ft, "cached": vtxt})
                if st in ("hidden", "veryHidden") and non_empty > 0:
                    res["hidden_sheets"].append({"sheet": sn, "state": st, "non_empty": non_empty, "numeric": num_cells})

            for cp in sorted(n for n in names if (n.startswith("xl/comments") or n.startswith("xl/threadedComments/")) and n.endswith(".xml")):
                try:
                    cr = ET.fromstring(zf.read(cp))
                    for cm in cr.iter():
                        if cm.tag.endswith("}comment") or cm.tag == "comment":
                            ref = cm.attrib.get("ref", "")
                            txt = "".join(t.text or "" for t in cm.iter() if t.tag.endswith("}t") or t.tag == "t").strip()
                            if txt and len(res["comments"]) < 40:
                                res["comments"].append({"source": cp, "ref": ref, "text": txt[:300]})
                        elif cm.tag.endswith("}threadedComment") or cm.tag == "threadedComment":
                            ref = cm.attrib.get("ref", "")
                            txt = "".join(t.text or "" for t in cm.iter() if t.tag.endswith("}text") or t.tag == "text").strip()
                            if txt and len(res["comments"]) < 40:
                                res["comments"].append({"source": cp, "ref": ref, "text": txt[:300]})
                except Exception:
                    pass
    except Exception as exc:
        res["error"] = f"{type(exc).__name__}:{exc}"
    return res


def _is_nontrivial_float_vec(vals: List[float]) -> bool:
    """Reject monotonic axes, tiny integers, and low-cardinality arrays."""
    if len(vals) < 5:
        return False
    arr = np.asarray(vals, dtype=np.float64)
    if not np.all(np.isfinite(arr)):
        return False
    if len(set(np.round(arr, 7))) < 4:
        return False
    diffs = np.diff(arr)
    # Reject strictly monotonic (axes, sorted p-values, sorted counts)
    if np.all(diffs >= -1e-12) or np.all(diffs <= 1e-12):
        return False
    # Reject pure small integers (< 20)
    if np.all(np.abs(arr - np.round(arr)) < 1e-9) and np.max(np.abs(arr)) <= 20:
        return False
    return True


def extract_clean_segments_and_run_extra_checks(xlsx_path: Path) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    On experimental workbooks <= 2.5 MB:
      - Extract vertical & horizontal numeric segments
      - Detect Constant-Ratio Scaling (B = k*A, non-benign k, non-monotonic)
      - Detect Copy + Uniform-Jitter (B = A + u, small bounded non-zero u, high r, non-monotonic)
      - Return high-precision float fingerprints for intra-lab cross-paper block matching!
    """
    extra_hits: List[Dict[str, Any]] = []
    cross_paper_fingerprints: List[Dict[str, Any]] = []

    if xlsx_path.stat().st_size > int(2.5 * 1024 * 1024) or not zipfile.is_zipfile(xlsx_path):
        return extra_hits, cross_paper_fingerprints

    try:
        wb = openpyxl.load_workbook(str(xlsx_path), read_only=True, data_only=True)
    except Exception:
        return extra_hits, cross_paper_fingerprints

    segments: List[Dict[str, Any]] = []
    try:
        for sname in wb.sheetnames[:30]:
            ws = wb[sname]
            rows = []
            for idx_r, r in enumerate(ws.iter_rows(values_only=True)):
                if idx_r >= 400:  # Cap huge omics dumps to first 400 rows for jitter/ratio
                    break
                rows.append(r[:80])
            if not rows:
                continue
            max_c = max(len(r) for r in rows)

            # Column segments
            for c in range(max_c):
                cur_vals: List[float] = []
                cur_r0 = 0
                hdr = ""
                for r_i, row in enumerate(rows):
                    v = row[c] if c < len(row) else None
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)):
                        if not cur_vals:
                            cur_r0 = r_i + 1
                            if r_i > 0 and c < len(rows[r_i - 1]) and isinstance(rows[r_i - 1][c], str):
                                hdr = rows[r_i - 1][c][:60]
                        cur_vals.append(float(v))
                    else:
                        if _is_nontrivial_float_vec(cur_vals) and len(cur_vals) <= 120:
                            segments.append({"sheet": sname, "ori": "col", "idx": c + 1, "start": cur_r0, "hdr": hdr, "vals": cur_vals})
                        cur_vals = []
                if _is_nontrivial_float_vec(cur_vals) and len(cur_vals) <= 120:
                    segments.append({"sheet": sname, "ori": "col", "idx": c + 1, "start": cur_r0, "hdr": hdr, "vals": cur_vals})

            # Row segments (catches horizontal GraphPad Prism replicates!)
            for r_i, row in enumerate(rows):
                cur_vals = []
                cur_c0 = 0
                hdr = str(row[0])[:60] if row and isinstance(row[0], str) else ""
                for c, v in enumerate(row):
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)):
                        if not cur_vals:
                            cur_c0 = c + 1
                        cur_vals.append(float(v))
                    else:
                        if _is_nontrivial_float_vec(cur_vals) and len(cur_vals) <= 80:
                            segments.append({"sheet": sname, "ori": "row", "idx": r_i + 1, "start": cur_c0, "hdr": hdr, "vals": cur_vals})
                        cur_vals = []
                if _is_nontrivial_float_vec(cur_vals) and len(cur_vals) <= 80:
                    segments.append({"sheet": sname, "ori": "row", "idx": r_i + 1, "start": cur_c0, "hdr": hdr, "vals": cur_vals})
    finally:
        wb.close()

    # Record cross-paper float fingerprints (high-precision non-integer float 5-grams!)
    seen_fp = set()
    for seg in segments[:250]:
        vals = seg["vals"]
        # Require at least 3 non-integer floats with >=3 significant decimals (eliminates integer/p-val collisions)
        for k in range(0, min(len(vals) - 4, 40)):
            win = vals[k : k + 5]
            if not _is_nontrivial_float_vec(win):
                continue
            non_int_hi = sum(1 for x in win if abs(x - round(x, 2)) > 1e-6 and abs(x) > 1e-4)
            if non_int_hi < 3:
                continue
            key = tuple(round(x, 5) for x in win)
            if key not in seen_fp:
                seen_fp.add(key)
                cross_paper_fingerprints.append({
                    "key": key,
                    "file": xlsx_path.name,
                    "sheet": seg["sheet"],
                    "ori": seg["ori"],
                    "idx": seg["idx"],
                    "pos": seg["start"] + k,
                    "hdr": seg["hdr"],
                    "vals": win,
                })

    # Intra-workbook Constant-Ratio Scaling & Copy+Uniform-Jitter checks (only same-length aligned segments up to 150)
    capped = segments[:150]
    for i in range(len(capped)):
        sa = capped[i]
        va = np.asarray(sa["vals"], dtype=np.float64)
        for j in range(i + 1, len(capped)):
            sb = capped[j]
            if sa["ori"] != sb["ori"]:
                continue
            vb = np.asarray(sb["vals"], dtype=np.float64)
            n = min(len(va), len(vb))
            if n < 6 or abs(len(va) - len(vb)) > 2:
                continue
            a, b = va[:n], vb[:n]
            rng_a = float(np.max(a) - np.min(a))
            if rng_a < 1e-6:
                continue
            # Require at least 4 distinct non-integer values to prevent discrete ratio coincidences
            if sum(1 for x in a if abs(x - round(x, 1)) > 1e-5) < 3:
                continue

            # 1. Constant-Ratio Scaling (b / a == const k, non-benign k, non-unity)
            if np.all(np.abs(a) > 1e-5) and np.all(np.abs(b) > 1e-5):
                ratios = b / a
                med_r = float(np.median(ratios))
                if (
                    abs(med_r - 1.0) > 0.01
                    and not any(abs(med_r - bf) < 1e-3 or (bf != 0 and abs(med_r - 1.0 / bf) < 1e-3) for bf in BENIGN_FACTORS)
                    and float(np.max(np.abs(ratios - med_r) / abs(med_r))) < 2e-4
                ):
                    extra_hits.append({
                        "kind": "constant_ratio_scaling",
                        "file": xlsx_path.name,
                        "loc_a": f"{sa['sheet']}!{sa['ori']}{sa['idx']}@{sa['start']} ({sa['hdr']})",
                        "loc_b": f"{sb['sheet']}!{sb['ori']}{sb['idx']}@{sb['start']} ({sb['hdr']})",
                        "ratio": round(med_r, 6),
                        "len": n,
                        "vals_a": [round(float(x), 6) for x in a[:8]],
                        "vals_b": [round(float(x), 6) for x in b[:8]],
                    })
                    if len(extra_hits) >= 25:
                        return extra_hits, cross_paper_fingerprints

            # 2. Copy + Small Uniform Jitter (non-zero small noise added to copied experimental sequence)
            diffs = b - a
            abs_d = np.abs(diffs)
            if float(np.min(abs_d)) > 1e-6 and float(np.max(abs_d)) <= 0.05 * rng_a and float(np.std(diffs)) > 1e-6:
                # Reject constant shift (handled by Tier-2 offset!) and reject leverage-point correlation (check rank correlation!)
                if np.std(a) > 1e-9 and np.std(b) > 1e-9:
                    r_p = float(np.corrcoef(a, b)[0, 1])
                    # Exclude single-outlier dominance (top value < 70% of range)
                    sa_sorted = np.sort(a)
                    if r_p > 0.997 and (sa_sorted[-1] - sa_sorted[-2]) < 0.65 * rng_a:
                        extra_hits.append({
                            "kind": "copy_plus_jitter_candidate",
                            "file": xlsx_path.name,
                            "loc_a": f"{sa['sheet']}!{sa['ori']}{sa['idx']}@{sa['start']} ({sa['hdr']})",
                            "loc_b": f"{sb['sheet']}!{sb['ori']}{sb['idx']}@{sb['start']} ({sb['hdr']})",
                            "pearson_r": round(r_p, 6),
                            "max_abs_diff": round(float(np.max(abs_d)), 6),
                            "range_a": round(rng_a, 6),
                            "len": n,
                            "vals_a": [round(float(x), 5) for x in a[:8]],
                            "vals_b": [round(float(x), 5) for x in b[:8]],
                            "diffs": [round(float(x), 5) for x in diffs[:8]],
                        })
                        if len(extra_hits) >= 25:
                            return extra_hits, cross_paper_fingerprints

    return extra_hits, cross_paper_fingerprints


def audit_one_paper_c10(args_tuple: Tuple[str, str, Dict[str, Any], List[Dict[str, Any]]]) -> Dict[str, Any]:
    lab_key, paper_key, pmeta, files = args_tuple
    ooxml_files = sorted({Path(f["path"]).resolve() for f in files if Path(f["path"]).suffix.lower() in (".xlsx", ".xlsm") and Path(f["path"]).is_file()})
    legacy_xls = sorted({Path(f["path"]).resolve() for f in files if Path(f["path"]).suffix.lower() == ".xls" and Path(f["path"]).is_file()})

    ooxml_reports = [inspect_ooxml_xml(fp) for fp in ooxml_files]

    extra_hits: List[Dict[str, Any]] = []
    cross_fps: List[Dict[str, Any]] = []
    for fp in ooxml_files:
        eh, fps = extract_clean_segments_and_run_extra_checks(fp)
        extra_hits.extend(eh)
        for x in fps:
            x["paper_key"] = paper_key
            x["doi"] = pmeta.get("doi", "")
        cross_fps.extend(fps)

    # Run Agent 2's v1.1 excel_forensics (vertical + horizontal!) on all <= 3 MB workbooks
    a2_files = [str(p) for p in ooxml_files if p.stat().st_size <= int(3.0 * 1024 * 1024)]
    a2_skipped = [{"file": p.name, "size_mb": round(p.stat().st_size / 1e6, 2)} for p in ooxml_files if p.stat().st_size > int(3.0 * 1024 * 1024)]
    a2_res: Dict[str, Any] = {"findings": [], "summary": {}}

    def _on_alarm(signum: int, frame: Any) -> None:
        raise TimeoutError("v1.1_excel_forensics_timeout_45s")

    if a2_files:
        old_h = signal.signal(signal.SIGALRM, _on_alarm)
        signal.alarm(45)
        try:
            a2_res = excel_forensics.audit_excel_files(a2_files)
            a2_res.pop("_finding_objects", None)
            a2_res.pop("non_benign_raw_numbers_sample", None)
        except Exception as exc:
            a2_res = {"error": f"{type(exc).__name__}:{exc}", "findings": [], "summary": {}}
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, old_h)

    a2_findings = a2_res.get("findings") or []
    # Prioritize non-trivial high-value findings in kept slice (formula mismatch, offset, hardcoded, hidden, exact, then linear)
    a2_sorted = sorted(
        a2_findings,
        key=lambda f: (
            0 if "formula" in str(f.get("category", "")) else
            1 if "offset" in str(f.get("category", "")) else
            2 if "hardcoded" in str(f.get("category", "")) else
            3 if "hidden" in str(f.get("category", "")) else
            4 if "tier1" in str(f.get("category", "")) else 5,
            0 if f.get("tier") == "L1" else 1,
            -float(f.get("confidence", 0)),
        ),
    )

    is_seed = (pmeta.get("pmcid") in SEED_PMCIDS) or (pmeta.get("doi") in SEED_DOIS)

    return {
        "lab_key": lab_key,
        "paper_key": paper_key,
        "is_seed_paper": is_seed,
        "pmid": pmeta.get("pmid"),
        "pmcid": pmeta.get("pmcid"),
        "doi": pmeta.get("doi"),
        "pub_year": pmeta.get("pub_year"),
        "journal": pmeta.get("journal"),
        "title": pmeta.get("title"),
        "match_reason": pmeta.get("match_reason"),
        "ooxml_file_count": len(ooxml_files),
        "legacy_xls_count": len(legacy_xls),
        "a2_audited_count": len(a2_files),
        "a2_skipped_large": a2_skipped,
        "a2_error": a2_res.get("error"),
        "a2_summary": a2_res.get("summary", {}),
        "a2_l1_count": sum(1 for f in a2_findings if f.get("tier") == "L1"),
        "a2_l2_count": sum(1 for f in a2_findings if f.get("tier") == "L2"),
        "a2_top_findings": a2_sorted[:50],
        "ooxml_reports": ooxml_reports,
        "extra_ratio_jitter_hits": extra_hits[:30],
        "_cross_fps": cross_fps,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Cluster C10 3-Lab Expansion Harvest & 6-Layer Excel Forensic Audit on R2")
    parser.add_argument("--audit-workers", type=int, default=16)
    parser.add_argument("--reuse-harvest", action="store_true")
    args = parser.parse_args()

    t0 = time.monotonic()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    xlsx_root = OUT_ROOT / "xlsx"
    xlsx_root.mkdir(parents=True, exist_ok=True)

    harvest_json = OUT_ROOT / "c10_harvest_manifest.json"
    if args.reuse_harvest and harvest_json.is_file():
        print("[1-3/5] Reusing existing c10_harvest_manifest.json...", flush=True)
        hdata = json.loads(harvest_json.read_text(encoding="utf-8"))
        lab_corpora = hdata["lab_corpora"]
        ring3 = hdata["ring3_baseline"]
        dl_by_paper = hdata["downloaded_by_paper"]
    else:
        print("[1/5] Discovering strictly disambiguated 2016-2026 papers for 3 seed labs via PubMed + jieqing_papers.jsonl...", flush=True)
        lab_corpora: Dict[str, List[Dict[str, Any]]] = {}
        with httpx.Client(timeout=25.0, follow_redirects=True) as client:
            for lab_key, cfg in LAB_CONFIGS.items():
                cand_pmids = set()
                for q in cfg["pubmed_queries"]:
                    ids = pubmed_esearch(client, q, retmax=300)
                    cand_pmids.update(ids)
                # Also include all PMIDs from jieqing_papers.jsonl with exact grant_id
                with JIEQING_JSONL.open("r", encoding="utf-8") as fh:
                    for line in fh:
                        if not line.strip():
                            continue
                        d = json.loads(line)
                        if cfg["grant_id"] in set(str(g) for g in (d.get("nsfc_jieqing_grants") or [])):
                            if d.get("pmid"):
                                cand_pmids.add(str(d["pmid"]))

                details = pubmed_efetch_details(client, sorted(cand_pmids))
                verified = []
                rejected = Counter()
                for rec in details:
                    ok, reason = strict_verify_lab_membership(lab_key, rec)
                    if ok:
                        rec["match_reason"] = reason
                        rec["paper_key"] = rec["pmcid"] if rec["pmcid"] else f"PMID{rec['pmid']}"
                        rec["is_seed"] = (rec["pmcid"] in SEED_PMCIDS) or (rec["doi"] in SEED_DOIS)
                        verified.append(rec)
                    else:
                        rejected[reason] += 1
                verified.sort(key=lambda x: (-(x.get("pub_year") or 0), x["pmid"]))
                lab_corpora[lab_key] = verified
                print(
                    f"  -> {lab_key}: {len(cand_pmids)} raw PubMed hits -> {len(verified)} STRICTLY VERIFIED 2016-2026 papers "
                    f"(rejected={dict(rejected)})",
                    flush=True,
                )

        print("[2/5] Running Ring 3 Retraction Watch + PubMed Errata Baseline...", flush=True)
        ring3 = run_ring3_baseline(lab_corpora)
        for lk, info in ring3["labs"].items():
            print(
                f"  -> Ring3 {lk}: total={info['total_2016_2026_papers']}, RW={info['retraction_watch_hits']}, "
                f"PubMed_Ret={info['pubmed_retracted_or_eoc']}, Errata={info['pubmed_errata_count']}, "
                f"Inst_RW={info['host_institute_rw_baseline']}",
                flush=True,
            )

        print("[3/5] Discovering & harvesting ALL public Source Data .xlsx/.xls across S3 + Nature/Springer ESM + eLife + BioC...", flush=True)
        disc_tasks = []
        for lk, papers in lab_corpora.items():
            for p in papers:
                if not p.get("is_retracted_pubmed"):
                    disc_tasks.append((lk, p))

        disc_results: Dict[Tuple[str, str], Dict[str, Any]] = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
            for idx, r in enumerate(ex.map(discover_excel_urls_for_paper, disc_tasks), 1):
                disc_results[(r["lab_key"], r["pmid"])] = r
                if idx % 40 == 0 or idx == len(disc_tasks):
                    print(f"  -> Probed Excel links for {idx}/{len(disc_tasks)} unretracted papers ({time.monotonic()-t0:.1f}s)", flush=True)

        dl_tasks = []
        for lk, papers in lab_corpora.items():
            for p in papers:
                dr = disc_results.get((lk, p["pmid"]))
                p["excel_urls_found"] = dr["excel_urls"] if dr else []
                p["channels_checked"] = dr["channels_checked"] if dr else []
                for item in p["excel_urls_found"]:
                    dl_tasks.append((lk, p["paper_key"], item, xlsx_root, 20 * 1024 * 1024, 25.0))

        print(f"  -> Discovered {len(dl_tasks)} public Excel URLs across {sum(1 for lk in lab_corpora for p in lab_corpora[lk] if p.get('excel_urls_found'))} papers; downloading...", flush=True)
        dl_results: List[Dict[str, Any]] = []
        if dl_tasks:
            with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
                for r in ex.map(download_excel_item, dl_tasks):
                    dl_results.append(r)

        dl_ok = [r for r in dl_results if r["status"] in ("downloaded", "cached")]
        print(f"  -> Excel download summary: {len(dl_ok)}/{len(dl_tasks)} ready ({dict(Counter(r['status'] for r in dl_results))})", flush=True)

        dl_by_paper: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for r in dl_ok:
            dl_by_paper[f"{r['lab_key']}::{r['paper_key']}"].append(r)

        # Write need_institutional_pdf.csv for paywalled / no-public-Excel unretracted papers
        need_csv = OUT_ROOT / "need_institutional_pdf.csv"
        with need_csv.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["lab_key", "pi_name", "grant_id", "pub_year", "pmid", "pmcid", "doi", "journal", "is_seed", "has_erratum", "access_gap_reason", "title"])
            for lk, papers in lab_corpora.items():
                cfg = LAB_CONFIGS[lk]
                for p in papers:
                    if p.get("is_retracted_pubmed"):
                        continue
                    pk = f"{lk}::{p['paper_key']}"
                    if not dl_by_paper.get(pk):
                        gap = "no_pmcid_paywalled_no_public_esm_xlsx" if not p.get("pmcid") else "oa_pmc_no_public_xlsx_on_s3_or_esm"
                        w.writerow([lk, cfg["pi_name"], cfg["grant_id"], p["pub_year"], p["pmid"], p["pmcid"], p["doi"], p["journal"], p["is_seed"], p.get("has_erratum"), gap, p["title"]])

        harvest_json.write_text(
            json.dumps({"lab_corpora": lab_corpora, "ring3_baseline": ring3, "downloaded_by_paper": dict(dl_by_paper)}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    print(f"[4/5] Running 6-Layer Excel Forensics (v1.1 vertical+horizontal + Ratio + Jitter + OOXML + Cross-Paper) ({args.audit_workers} workers)...", flush=True)
    audit_tasks = []
    for lk, papers in lab_corpora.items():
        for p in papers:
            pk = f"{lk}::{p['paper_key']}"
            files = dl_by_paper.get(pk)
            if files:
                audit_tasks.append((lk, p["paper_key"], p, files))

    paper_audits: List[Dict[str, Any]] = []
    cross_fps_by_lab: Dict[str, List[Dict[str, Any]]] = defaultdict(list)

    with concurrent.futures.ProcessPoolExecutor(max_workers=args.audit_workers) as pex:
        futs = {pex.submit(audit_one_paper_c10, t): t[1] for t in audit_tasks}
        for idx, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            res = fut.result()
            fps = res.pop("_cross_fps", [])
            cross_fps_by_lab[res["lab_key"]].extend(fps)
            paper_audits.append(res)
            if idx % 10 == 0 or idx == len(audit_tasks):
                print(f"  -> Audited {idx}/{len(audit_tasks)} papers ({time.monotonic()-t0:.1f}s)", flush=True)

    print("[5/5] Running Intra-Lab Cross-Paper High-Precision Float Block Matching...", flush=True)
    cross_paper_matches: Dict[str, List[Dict[str, Any]]] = {}
    for lk, fps in cross_fps_by_lab.items():
        by_key: Dict[Tuple[float, ...], List[Dict[str, Any]]] = defaultdict(list)
        for fp in fps:
            by_key[tuple(fp["key"])].append(fp)
        hits = []
        for k, occs in by_key.items():
            distinct_papers = {o["paper_key"] for o in occs}
            if len(distinct_papers) >= 2:
                hits.append({
                    "vals_5": list(k),
                    "paper_count": len(distinct_papers),
                    "occurrences": occs[:10],
                })
        cross_paper_matches[lk] = hits[:50]
        print(f"  -> Cross-paper float 5-gram matches for {lk}: {len(hits)}", flush=True)

    paper_audits.sort(key=lambda x: (x["lab_key"], x["is_seed_paper"], -x["a2_l1_count"], -x["a2_l2_count"], x["paper_key"]))
    out_audit = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round(time.monotonic() - t0, 2),
        "ring3_baseline": ring3,
        "papers_with_excel_audited": len(paper_audits),
        "cross_paper_matches": cross_paper_matches,
        "paper_audits": paper_audits,
    }
    (OUT_ROOT / "c10_full_audit_raw.json").write_text(json.dumps(out_audit, ensure_ascii=False, indent=2), encoding="utf-8")

    # Compact per-lab summary printout
    for lk in LAB_CONFIGS:
        pa = [x for x in paper_audits if x["lab_key"] == lk]
        new_pa = [x for x in pa if not x["is_seed_paper"]]
        tot_xl = sum(x["ooxml_file_count"] + x["legacy_xls_count"] for x in new_pa)
        rng_h = sum(len(r["rng_formulas"]) for x in new_pa for r in x["ooxml_reports"])
        off_h = sum(len(r["offset_scale_formulas"]) for x in new_pa for r in x["ooxml_reports"])
        hid_h = sum(len(r["hidden_sheets"]) for x in new_pa for r in x["ooxml_reports"])
        cmt_h = sum(len(r["comments"]) for x in new_pa for r in x["ooxml_reports"])
        ext_h = sum(len(x["extra_ratio_jitter_hits"]) for x in new_pa)
        a2_l1 = sum(x["a2_l1_count"] for x in new_pa)
        a2_l2 = sum(x["a2_l2_count"] for x in new_pa)
        print(
            f"[LAB {lk}] Total2016-26={len(lab_corpora[lk])} | NEW_audited_papers={len(new_pa)} ({tot_xl} xlsx/xls) | "
            f"v1.1_raw L1={a2_l1} L2={a2_l2} | OOXML rng={rng_h} off_sc={off_h} hid={hid_h} cmt={cmt_h} | "
            f"ratio_jitter={ext_h} | cross_paper={len(cross_paper_matches.get(lk, []))}",
            flush=True,
        )

    print(f"\n[DONE] Cluster C10 harvest + 6-layer audit finished in {time.monotonic()-t0:.1f}s!", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

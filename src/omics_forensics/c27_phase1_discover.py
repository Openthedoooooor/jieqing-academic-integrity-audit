#!/usr/bin/env python3
"""
Cluster C27 Phase 1: Withheld-Omics-Lead Cross-Modal Portfolio Discovery,
Live Withheld-Accession Re-Verification, and Retraction Watch / PubMed Errata Audit (R2).

Covers 15 strictly non-overlapping (disjoint from C1-C26) Jieqing PIs who have
L1/L2 perpetually locked, unreleased, overdue-embargo, or empty-shell omics accessions.
Runs exclusively on R2 under `/home/auditor/10T3/paper_audit/cluster_C27_withheld_omics_crossmodal/`.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import socket
import sqlite3
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

# Force IPv4 on CentOS 8 R2 (avoids IPv6 TLS stalls)
_ORIG_GAI = socket.getaddrinfo


def _ipv4_gai(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GAI(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_gai

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C27_withheld_omics_crossmodal")
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
JIEQING_JSONL = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl")

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
UA = "PaperIntegrityAudit/C27 (academic research integrity; mailto:audit@research-integrity.org)"

# Previously flagged Wave-1 SD-L2-01 paper (tracked explicitly so never double-counted as brand-new)
PREVIOUSLY_FLAGGED_DOIS = {
    "10.1038/s41591-024-03405-9": "Wave1_SD-L2-01_HongweiZhou_NatMed2024",
}

PI_CONFIGS: List[Dict[str, Any]] = [
    {
        "pi_id": "C27_01_HongweiZhou",
        "pi_name": "Hongwei Zhou (周宏伟)",
        "grant_id": "81925026",
        "institution": "Zhujiang Hospital, Southern Medical University",
        "seed_pmid": "36432617",
        "seed_doi": "10.3390/nu14224930",
        "seed_accessions": [{"acc": "MTBLS5380", "repo": "METABOLIGHTS", "orig_tier": "L1", "orig_months": 48.8}],
        "target_last": "zhou",
        "target_fore_prefixes": ("hongwei", "hw"),
        "exact_emails": ("hzhou@smu.edu.cn", "biodegradation@gmail.com"),
        "inst_keywords": ("zhujiang hospital", "southern medical university", "microbiome medicine"),
        "rw_name_tokens": ("zhou, hongwei", "hongwei zhou", "hong-wei zhou"),
        "rw_inst_tokens": ("southern medical", "zhujiang"),
        "pubmed_queries": [
            "81925026[Grant Number] AND 2020:2026[dp]",
            '"hzhou@smu.edu.cn"[Affiliation] OR "biodegradation@gmail.com"[Affiliation]',
            '("Zhou H"[Author] OR "Zhou HW"[Author]) AND ("Zhujiang Hospital"[Affiliation] OR "Microbiome Medicine"[Affiliation]) AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_02_YuRao",
        "pi_name": "Yu Rao (饶燏)",
        "grant_id": "82125034",
        "institution": "School of Pharmaceutical Sciences, Tsinghua University",
        "seed_pmid": "38664976",
        "seed_doi": "10.1002/advs.202308186",
        "seed_accessions": [{"acc": "PXD044955", "repo": "PRIDE_IPROX", "orig_tier": "L1", "orig_months": 31.7}],
        "target_last": "rao",
        "target_fore_prefixes": ("yu",),
        "exact_emails": ("yrao@tsinghua.edu.cn", "yrao@mail.tsinghua.edu.cn"),
        "inst_keywords": ("tsinghua", "changping laboratory", "pharmaceutical sciences"),
        "rw_name_tokens": ("rao, yu", "yu rao"),
        "rw_inst_tokens": ("tsinghua", "changping"),
        "pubmed_queries": [
            "82125034[Grant Number] AND 2020:2026[dp]",
            '"yrao@tsinghua.edu.cn"[Affiliation] OR "yrao@mail.tsinghua.edu.cn"[Affiliation]',
            '"Rao Y"[Author] AND ("Tsinghua"[Affiliation] OR "Changping Laboratory"[Affiliation]) AND ("Pharmaceutical"[Affiliation] OR "Protein Sciences"[Affiliation] OR PROTAC[Title/Abstract] OR degrader[Title/Abstract]) AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_03_JianguoWu",
        "pi_name": "Jianguo Wu (吴建国)",
        "grant_id": "32025031",
        "institution": "College of Plant Protection, Fujian Agriculture and Forestry University",
        "seed_pmid": "39331521",
        "seed_doi": "10.1093/plphys/kiae517",
        "seed_accessions": [{"acc": "GSE256427", "repo": "GEO", "orig_tier": "L1", "orig_months": 23.8}],
        "target_last": "wu",
        "target_fore_prefixes": ("jianguo", "jg"),
        "exact_emails": ("wujianguo81@126.com",),
        "inst_keywords": ("fujian agriculture and forestry", "ecological pest control", "vector-borne virus"),
        "rw_name_tokens": ("wu, jianguo", "jianguo wu"),
        "rw_inst_tokens": ("fujian agriculture",),
        "pubmed_queries": [
            "32025031[Grant Number] AND 2020:2026[dp]",
            '"wujianguo81@126.com"[Affiliation]',
            '("Wu J"[Author] OR "Wu JG"[Author]) AND "Fujian Agriculture and Forestry"[Affiliation] AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_04_QinghuiAi",
        "pi_name": "Qinghui Ai (艾庆辉)",
        "grant_id": "31525024",
        "institution": "Ocean University of China",
        "seed_pmid": "39570029",
        "seed_doi": "10.1096/fj.202401279RR",
        "seed_accessions": [{"acc": "GSE236190", "repo": "GEO", "orig_tier": "L1", "orig_months": 24.6}],
        "target_last": "ai",
        "target_fore_prefixes": ("qinghui", "qh"),
        "exact_emails": ("qhai@ouc.edu.cn",),
        "inst_keywords": ("ocean university of china", "aquaculture nutrition", "mariculture", "laoshan laboratory"),
        "rw_name_tokens": ("ai, qinghui", "qinghui ai"),
        "rw_inst_tokens": ("ocean university",),
        "pubmed_queries": [
            "31525024[Grant Number] AND 2020:2026[dp]",
            '"qhai@ouc.edu.cn"[Affiliation]',
            '("Ai Q"[Author] OR "Ai QH"[Author]) AND ("Ocean University of China"[Affiliation] OR "Aquaculture Nutrition"[Affiliation]) AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_05_AideWang",
        "pi_name": "Aide Wang (王爱德)",
        "grant_id": "32125034",
        "institution": "College of Horticulture, Shenyang Agricultural University",
        "seed_pmid": "39607735",
        "seed_doi": "10.1093/plphys/kiae635",
        "seed_accessions": [{"acc": "PRJNA1193680", "repo": "BIOPROJECT", "orig_tier": "L1", "orig_months": 23.8}],
        "target_last": "wang",
        "target_fore_prefixes": ("aide", "ad"),
        "exact_emails": ("awang@syau.edu.cn",),
        "inst_keywords": ("shenyang agricultural", "fruit postharvest", "pomology"),
        "rw_name_tokens": ("wang, aide", "aide wang"),
        "rw_inst_tokens": ("shenyang agricultural",),
        "pubmed_queries": [
            "32125034[Grant Number] AND 2020:2026[dp]",
            '"awang@syau.edu.cn"[Affiliation]',
            '("Wang A"[Author] OR "Wang AD"[Author]) AND "Shenyang Agricultural"[Affiliation] AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_06_QiZhang",
        "pi_name": "Qi Zhang (张琪)",
        "grant_id": "82425010",
        "institution": "Biotherapy Centre, The Third Affiliated Hospital of Sun Yat-sen University",
        "seed_pmid": "39773662",
        "seed_doi": "10.1186/s13287-024-04013-7",
        "seed_accessions": [{"acc": "MTBLS11105", "repo": "METABOLIGHTS", "orig_tier": "L1", "orig_months": 23.3}],
        "target_last": "zhang",
        "target_fore_prefixes": ("qi",),
        "exact_emails": ("zhangq27@mail.sysu.edu.cn",),
        "inst_keywords": ("biotherapy", "cell-gene therapy", "third affiliated hospital"),
        "require_both_inst": ("third affiliated hospital", "sun yat-sen"),
        "rw_name_tokens": ("zhang, qi", "qi zhang"),
        "rw_inst_tokens": ("third affiliated hospital", "sun yat-sen"),
        "pubmed_queries": [
            "82425010[Grant Number] AND 2020:2026[dp]",
            '"zhangq27@mail.sysu.edu.cn"[Affiliation]',
            '"Zhang Q"[Author] AND "Third Affiliated Hospital"[Affiliation] AND "Sun Yat-Sen"[Affiliation] AND ("Biotherapy"[Affiliation] OR "Cell-Gene"[Affiliation] OR "mesenchymal"[Title/Abstract] OR "liver"[Title/Abstract]) AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_07_HaitaoWu",
        "pi_name": "Haitao Wu (吴海涛)",
        "grant_id": "32325025",
        "institution": "Beijing Institute of Basic Medical Sciences / Chinese Institute for Brain Research",
        "seed_pmid": "40448601",
        "seed_doi": "10.1002/advs.202504200",
        "seed_accessions": [{"acc": "PRJNA1232059", "repo": "BIOPROJECT", "orig_tier": "L1", "orig_months": 18.6}],
        "target_last": "wu",
        "target_fore_prefixes": ("haitao", "ht"),
        "exact_emails": ("wuht@bmi.ac.cn",),
        "inst_keywords": ("beijing institute of basic medical sciences", "chinese institute for brain research", "military medical sciences"),
        "rw_name_tokens": ("wu, haitao", "haitao wu"),
        "rw_inst_tokens": ("basic medical sciences", "brain research", "military medical"),
        "pubmed_queries": [
            "32325025[Grant Number] AND 2020:2026[dp]",
            '"wuht@bmi.ac.cn"[Affiliation]',
            '("Wu H"[Author] OR "Wu HT"[Author]) AND ("Beijing Institute of Basic Medical Sciences"[Affiliation] OR "Chinese Institute for Brain Research"[Affiliation]) AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_08_WeiweiYang",
        "pi_name": "Weiwei Yang (杨巍维)",
        "grant_id": "32025013",
        "institution": "CAS CEMCS / Shanghai Institute of Biochemistry and Cell Biology (SIBCB)",
        "seed_pmid": "40695785",
        "seed_doi": "10.1038/s41467-025-62111-3",
        "seed_accessions": [{"acc": "PXD065595", "repo": "PRIDE_IPROX", "orig_tier": "L1", "orig_months": 16.8}],
        "target_last": "yang",
        "target_fore_prefixes": ("weiwei", "ww"),
        "exact_emails": ("wyang@sibcb.ac.cn",),
        "inst_keywords": ("biochemistry and cell biology", "molecular cell science", "sibcb", "shanghai academy of natural sciences", "hangzhou institute for advanced study"),
        "rw_name_tokens": ("yang, weiwei", "weiwei yang"),
        "rw_inst_tokens": ("biochemistry and cell biology", "molecular cell science", "sibcb"),
        "pubmed_queries": [
            "32025013[Grant Number] AND 2020:2026[dp]",
            '"wyang@sibcb.ac.cn"[Affiliation]',
            '("Yang W"[Author] OR "Yang WW"[Author]) AND ("Biochemistry and Cell Biology"[Affiliation] OR "Molecular Cell Science"[Affiliation] OR "Shanghai Academy of Natural Sciences"[Affiliation]) AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_09_FengCui",
        "pi_name": "Feng Cui (崔峰)",
        "grant_id": "32425047",
        "institution": "Institute of Zoology, Chinese Academy of Sciences",
        "seed_pmid": "41173802",
        "seed_doi": "10.1002/advs.202515869",
        "seed_accessions": [{"acc": "PRJNA1133975", "repo": "BIOPROJECT", "orig_tier": "L1", "orig_months": 13.6}],
        "target_last": "cui",
        "target_fore_prefixes": ("feng",),
        "exact_emails": ("cuif@ioz.ac.cn",),
        "inst_keywords": ("institute of zoology", "pest insects and rodents", "animal biodiversity conservation"),
        "rw_name_tokens": ("cui, feng", "feng cui"),
        "rw_inst_tokens": ("institute of zoology",),
        "pubmed_queries": [
            "32425047[Grant Number] AND 2020:2026[dp]",
            '"cuif@ioz.ac.cn"[Affiliation]',
            '"Cui F"[Author] AND "Institute of Zoology"[Affiliation] AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_10_JianhuaHuang",
        "pi_name": "Jianhua Huang (黄健华)",
        "grant_id": "32325044",
        "institution": "Institute of Insect Sciences, Zhejiang University",
        "seed_pmid": "41606198",
        "seed_doi": "10.1038/s44318-026-00702-6",
        "seed_accessions": [{"acc": "PXD048783", "repo": "PRIDE_IPROX", "orig_tier": "L2", "orig_months": 10.6}],
        "target_last": "huang",
        "target_fore_prefixes": ("jianhua", "jh"),
        "exact_emails": ("jhhuang@zju.edu.cn",),
        "inst_keywords": ("institute of insect sciences", "crop pathogens and insects"),
        "rw_name_tokens": ("huang, jianhua", "jianhua huang"),
        "rw_inst_tokens": ("insect sciences", "zhejiang university"),
        "pubmed_queries": [
            "32325044[Grant Number] AND 2020:2026[dp]",
            '"jhhuang@zju.edu.cn"[Affiliation]',
            '("Huang J"[Author] OR "Huang JH"[Author]) AND "Institute of Insect Sciences"[Affiliation] AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_11_KeWuZeng",
        "pi_name": "Ke-Wu Zeng (曾克武)",
        "grant_id": "82325050",
        "institution": "School of Pharmaceutical Sciences, Peking University",
        "seed_pmid": "42098112",
        "seed_doi": "10.1038/s41467-026-72779-w",
        "seed_accessions": [{"acc": "MTBLS14276", "repo": "METABOLIGHTS", "orig_tier": "L2", "orig_months": 7.3}],
        "target_last": "zeng",
        "target_fore_prefixes": ("kewu", "kw"),
        "exact_emails": ("zkw@bjmu.edu.cn",),
        "inst_keywords": ("natural and biomimetic drugs", "peking university"),
        "rw_name_tokens": ("zeng, ke-wu", "zeng, kewu", "ke-wu zeng", "kewu zeng"),
        "rw_inst_tokens": ("peking university", "biomimetic drugs"),
        "pubmed_queries": [
            "82325050[Grant Number] AND 2020:2026[dp]",
            '"zkw@bjmu.edu.cn"[Affiliation]',
            '("Zeng KW"[Author] OR "Zeng K"[Author]) AND "Natural and Biomimetic Drugs"[Affiliation] AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_12_JiamuDu",
        "pi_name": "Jiamu Du (杜嘉木)",
        "grant_id": "32325008",
        "institution": "School of Life Sciences, Southern University of Science and Technology (SUSTech)",
        "seed_pmid": "42386734",
        "seed_doi": "10.1038/s41467-026-75181-8",
        "seed_accessions": [{"acc": "GSE173212", "repo": "GEO", "orig_tier": "L2", "orig_months": 5.5}],
        "target_last": "du",
        "target_fore_prefixes": ("jiamu", "jm"),
        "exact_emails": ("dujm@sustech.edu.cn",),
        "inst_keywords": ("southern university of science and technology", "sustech", "plant stress biology", "plant genetic engineering"),
        "rw_name_tokens": ("du, jiamu", "jiamu du"),
        "rw_inst_tokens": ("southern university of science", "sustech", "plant stress"),
        "pubmed_queries": [
            "32325008[Grant Number] AND 2020:2026[dp]",
            '"dujm@sustech.edu.cn"[Affiliation]',
            '("Du J"[Author] OR "Du JM"[Author]) AND ("Southern University of Science and Technology"[Affiliation] OR "Plant Stress Biology"[Affiliation]) AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_13_QingmeiGuan",
        "pi_name": "Qingmei Guan (管清美)",
        "grant_id": "32325045",
        "institution": "College of Horticulture, Northwest A&F University",
        "seed_pmid": "40278790",
        "seed_doi": "10.1002/advs.202504405",
        "seed_accessions": [
            {"acc": "PRJNA1019695", "repo": "BIOPROJECT", "orig_tier": "L2", "orig_months": 16.7},
            {"acc": "PRJNA1019696", "repo": "BIOPROJECT", "orig_tier": "L2", "orig_months": 16.7},
        ],
        "target_last": "guan",
        "target_fore_prefixes": ("qingmei", "qm"),
        "exact_emails": ("qguan@nwafu.edu.cn", "qguan@nwsuaf.edu.cn"),
        "inst_keywords": ("northwest a&f", "northwest a & f", "crop stress", "college of horticulture"),
        "rw_name_tokens": ("guan, qingmei", "qingmei guan"),
        "rw_inst_tokens": ("northwest a&f", "northwest a & f"),
        "pubmed_queries": [
            "32325045[Grant Number] AND 2020:2026[dp]",
            '"qguan@nwafu.edu.cn"[Affiliation] OR "qguan@nwsuaf.edu.cn"[Affiliation]',
            '("Guan Q"[Author] OR "Guan QM"[Author]) AND ("Northwest A&F"[Affiliation] OR "Crop Stress"[Affiliation]) AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_14_JunBoLuan",
        "pi_name": "Jun-Bo Luan (栾军波)",
        "grant_id": "32225042",
        "institution": "College of Plant Protection, Shenyang Agricultural University",
        "seed_pmid": "40504144",
        "seed_doi": "10.1073/pnas.2427053122",
        "seed_accessions": [{"acc": "PRJNA827447", "repo": "BIOPROJECT", "orig_tier": "L2", "orig_months": 17.9}],
        "target_last": "luan",
        "target_fore_prefixes": ("junbo", "jb"),
        "exact_emails": ("jbluan@syau.edu.cn",),
        "inst_keywords": ("shenyang agricultural", "entomology", "plant protection"),
        "rw_name_tokens": ("luan, jun-bo", "luan, junbo", "jun-bo luan", "junbo luan"),
        "rw_inst_tokens": ("shenyang agricultural",),
        "pubmed_queries": [
            "32225042[Grant Number] AND 2020:2026[dp]",
            '"jbluan@syau.edu.cn"[Affiliation]',
            '("Luan JB"[Author] OR "Luan J"[Author]) AND "Shenyang Agricultural"[Affiliation] AND 2020:2026[dp]',
        ],
    },
    {
        "pi_id": "C27_15_PengXu",
        "pi_name": "Peng Xu (徐鹏)",
        "grant_id": "32225049",
        "institution": "College of Ocean and Earth Sciences, Xiamen University",
        "seed_pmid": "39358679",
        "seed_doi": "10.1186/s12864-024-10838-6",
        "seed_accessions": [{"acc": "PRJNA824204", "repo": "BIOPROJECT", "orig_tier": "L2", "orig_months": 26.4}],
        "target_last": "xu",
        "target_fore_prefixes": ("peng",),
        "exact_emails": ("xupeng77@xmu.edu.cn",),
        "inst_keywords": ("mariculture", "ocean and earth", "marine organisms"),
        "require_both_inst": ("xiamen university", "mariculture"),
        "rw_name_tokens": ("xu, peng", "peng xu"),
        "rw_inst_tokens": ("xiamen university", "mariculture", "ocean and earth"),
        "pubmed_queries": [
            "32225049[Grant Number] AND 2020:2026[dp]",
            '"xupeng77@xmu.edu.cn"[Affiliation]',
            '"Xu P"[Author] AND "Xiamen University"[Affiliation] AND ("Mariculture"[Affiliation] OR "Ocean and Earth"[Affiliation] OR "Marine Organisms"[Affiliation]) AND 2020:2026[dp]',
        ],
    },
]


def _http_get(url: str, timeout: int = 25) -> Tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for att in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.getcode(), resp.read()
        except urllib.error.HTTPError as he:
            body = b""
            try:
                body = he.read()
            except Exception:
                pass
            if he.code in (400, 401, 403, 404, 410):
                return he.code, body
            if att == 2:
                return he.code, body
            time.sleep(1.0 * (att + 1))
        except Exception:
            if att == 2:
                return 0, b""
            time.sleep(1.2 * (att + 1))
    return 0, b""


def _norm_tok(s: str) -> str:
    return re.sub(r"[^a-z]", "", (s or "").lower())


def _norm_doi(raw: str) -> str:
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", (raw or "").strip(), flags=re.I).lower()


def esearch_pubmed(term: str, retmax: int = 300) -> List[str]:
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": str(retmax), "retmode": "json"})
    code, raw = _http_get(f"{EUTILS}/esearch.fcgi?{q}", timeout=25)
    time.sleep(0.38)
    if code != 200 or not raw:
        return []
    try:
        return [str(x) for x in json.loads(raw.decode("utf-8", errors="replace")).get("esearchresult", {}).get("idlist", [])]
    except Exception:
        return []


def efetch_pubmed_batch(pmids: List[str]) -> Dict[str, Dict[str, Any]]:
    out: Dict[str, Dict[str, Any]] = {}
    unique = sorted(set(str(p) for p in pmids if p))
    for i in range(0, len(unique), 80):
        chunk = unique[i : i + 80]
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"})
        code, raw = _http_get(f"{EUTILS}/efetch.fcgi?{q}", timeout=40)
        time.sleep(0.42)
        if code != 200 or not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            if not pmid:
                continue
            title_el = art.find(".//ArticleTitle")
            title = "".join(title_el.itertext()).strip() if title_el is not None else ""
            journal = (art.findtext(".//Journal/Title") or "").strip()
            iso_journal = (art.findtext(".//Journal/ISOAbbreviation") or journal).strip()
            yr_txt = (
                art.findtext(".//Journal/JournalIssue/PubDate/Year")
                or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate")
                or art.findtext(".//ArticleDate/Year")
                or ""
            ).strip()
            m_y = re.search(r"(20\d{2}|19\d{2})", yr_txt)
            pub_year = int(m_y.group(1)) if m_y else 0

            pmcid = ""
            doi = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                idt = (aid.attrib.get("IdType") or "").lower()
                if idt == "pmc" and aid.text:
                    pmcid = aid.text.strip().upper()
                    if pmcid and not pmcid.startswith("PMC"):
                        pmcid = "PMC" + pmcid
                elif idt == "doi" and aid.text:
                    doi = _norm_doi(aid.text)

            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            cc_list = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                cc_list.append(
                    {
                        "ref_type": cc.attrib.get("RefType", ""),
                        "pmid": (cc.findtext("PMID") or "").strip(),
                        "source": (cc.findtext("RefSource") or "").strip(),
                    }
                )
            pt_low = " ".join(pub_types).lower()
            cc_types = {c["ref_type"] for c in cc_list}
            is_ret_notice = "retraction of publication" in pt_low
            is_err_notice = "published erratum" in pt_low
            is_retracted = ("retracted publication" in pt_low) or ("RetractionIn" in cc_types)
            is_erratum = "ErratumIn" in cc_types
            is_eoc = ("expression of concern" in pt_low) or ("ExpressionOfConcernIn" in cc_types)

            authors = []
            all_emails: Set[str] = set()
            all_affs: List[str] = []
            for idx_au, au in enumerate(art.findall(".//AuthorList/Author")):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                ini = (au.findtext("Initials") or "").strip()
                affs = ["".join(af.itertext()).strip() for af in au.findall(".//AffiliationInfo/Affiliation") if "".join(af.itertext()).strip()]
                ems = sorted(set(e.lower() for e in re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", " ".join(affs))))
                all_emails.update(ems)
                all_affs.extend(affs)
                if ln:
                    authors.append({"pos": idx_au, "name": f"{fn} {ln}".strip(), "last": ln, "fore": fn, "initials": ini, "affs": affs, "emails": ems})

            grants = [(g.text or "").strip() for g in art.findall(".//GrantList/Grant/GrantID") if g.text and g.text.strip()]
            abstract = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
            out[pmid] = {
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": title,
                "journal": journal,
                "iso_journal": iso_journal,
                "pub_year": pub_year,
                "pub_types": pub_types,
                "comments_corrections": cc_list,
                "is_ret_notice": is_ret_notice,
                "is_err_notice": is_err_notice,
                "is_retracted_pubmed": is_retracted,
                "is_erratum_pubmed": is_erratum,
                "is_eoc_pubmed": is_eoc,
                "authors": authors,
                "n_authors": len(authors),
                "last_author": authors[-1]["name"] if authors else "",
                "all_emails": sorted(all_emails),
                "all_affs_text": " | ".join(all_affs),
                "grants": grants,
                "abstract": abstract[:1200],
            }
    return out


def strict_match_ring1(cfg: Dict[str, Any], rec: Dict[str, Any]) -> Tuple[bool, str]:
    """Strict Ring-1 membership verification with zero homonym leakage."""
    pmid = str(rec["pmid"])
    if pmid == cfg["seed_pmid"]:
        return True, "seed_paper"
    if rec.get("is_ret_notice") or rec.get("is_err_notice"):
        return False, "standalone_notice"
    yr = int(rec.get("pub_year") or 0)
    if not (2020 <= yr <= 2026):
        return False, "year_out_of_range"
    pt_low = " ".join(rec.get("pub_types") or []).lower()
    if any(k in pt_low for k in ("review", "editorial", "comment", "letter", "news", "biography")):
        # Keep only primary research articles (skip reviews/editorials unless seed)
        if "journal article" not in pt_low or "review" in pt_low:
            return False, "non_research_review_or_editorial"

    # 1. Exact NSFC Jieqing grant match
    grants_norm = {re.sub(r"[^0-9A-Za-z]", "", g) for g in (rec.get("grants") or [])}
    if cfg["grant_id"] in grants_norm:
        return True, f"grant:{cfg['grant_id']}"

    # 2. Exact institutional email match (word-exact email in all_emails)
    paper_emails = set(rec.get("all_emails") or [])
    for em in cfg["exact_emails"]:
        if em.lower() in paper_emails:
            # Exclude 40+ author consortium papers unless PI is in last 4 authors or has exact email on senior author
            n_au = max(1, rec.get("n_authors", 1))
            if n_au <= 35:
                return True, f"email:{em}"
            for a in rec["authors"][-5:]:
                if em.lower() in (a.get("emails") or []):
                    return True, f"email_senior:{em}"
            return False, "consortium_middle_author"

    # 3. Strict author forename + lastname + institute match in senior position (last 3 authors)
    auths = rec.get("authors") or []
    if not auths or len(auths) > 35:
        return False, "no_authors_or_consortium"
    all_aff_low = (rec.get("all_affs_text") or "").lower()
    senior_slice = auths[-3:] if len(auths) >= 3 else auths
    for a in senior_slice:
        ln = _norm_tok(a.get("last", ""))
        fn = _norm_tok(a.get("fore", ""))
        if ln != cfg["target_last"]:
            continue
        if not any(fn == p or fn.startswith(p) for p in cfg["target_fore_prefixes"]):
            continue
        # Reject single-letter initials if common surname (e.g. Zhang Q vs Qi Zhang) unless exact inst matches
        if len(fn) < 2:
            continue
        af_ctx = (" ".join(a.get("affs") or []).lower()) or all_aff_low
        if "require_both_inst" in cfg:
            t1, t2 = cfg["require_both_inst"]
            if t1 in af_ctx and (t2 in af_ctx or any(k in af_ctx for k in cfg["inst_keywords"])):
                return True, f"senior_author_inst:{a['name']}"
        else:
            if any(k in af_ctx for k in cfg["inst_keywords"]):
                return True, f"senior_author_inst:{a['name']}"

    return False, "no_strict_match"


def check_live_accession(acc: str, repo: str) -> Dict[str, Any]:
    """Live API re-verification of each withheld accession as of today."""
    res: Dict[str, Any] = {"accession": acc, "repo": repo, "checked_at_utc": dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")}
    if repo == "METABOLIGHTS":
        code, body = _http_get(f"https://www.ebi.ac.uk/metabolights/ws/studies/public/study/{acc}", timeout=20)
        res["http_status"] = code
        if code == 200 and len(body) > 200:
            res["live_status"] = "NOW_PUBLIC"
            res["detail"] = f"HTTP 200 ({len(body)} bytes)"
        elif code in (401, 403):
            res["live_status"] = "STILL_LOCKED_PRIVATE"
            res["detail"] = f"HTTP {code} locked private"
        else:
            res["live_status"] = f"UNAVAILABLE_HTTP_{code}"
            res["detail"] = body[:160].decode("utf-8", errors="replace")
    elif repo == "PRIDE_IPROX":
        code, body = _http_get(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}", timeout=20)
        txt = body.decode("utf-8", errors="replace")
        res["http_status"] = code
        if code == 200 and '"accession"' in txt:
            res["live_status"] = "NOW_PUBLIC"
            res["detail"] = "PRIDE API HTTP 200 public"
        else:
            # Also check ProteomeCentral XML
            c2, b2 = _http_get(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=XML", timeout=20)
            t2 = b2.decode("utf-8", errors="replace")
            res["pc_http_status"] = c2
            if c2 == 200 and "<ProteomeXchangeDataset" in t2:
                res["live_status"] = "NOW_PUBLIC"
                res["detail"] = "ProteomeCentral XML public"
            else:
                res["live_status"] = "STILL_UNRELEASED_PRIVATE"
                res["detail"] = f"PRIDE={code}; ProteomeCentral={c2} ({t2[:150].strip()})"
    elif repo == "GEO":
        code, body = _http_get(f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&form=text&view=quick", timeout=20)
        txt = body.decode("utf-8", errors="replace")
        res["http_status"] = code
        m_priv = re.search(r"is currently private and is scheduled to be released on ([^.\n]+)", txt, re.I)
        if m_priv:
            res["live_status"] = "STILL_PRIVATE_EMBARGO"
            res["detail"] = f"Private until {m_priv.group(1).strip()}"
        elif "!Series_title =" in txt:
            res["live_status"] = "NOW_PUBLIC"
            res["detail"] = "GEO SOFT Series_title public"
        else:
            res["live_status"] = f"UNAVAILABLE_HTTP_{code}"
            res["detail"] = txt[:160].replace("\n", " ")
    elif repo == "BIOPROJECT":
        # Check NCBI esearch bioproject + sra + ENA filereport
        c1, b1 = _http_get(f"{EUTILS}/esearch.fcgi?db=bioproject&term={acc}[PRJA]&retmode=json", timeout=20)
        time.sleep(0.35)
        bp_cnt = 0
        try:
            bp_cnt = int(json.loads(b1.decode("utf-8", errors="replace")).get("esearchresult", {}).get("count", 0))
        except Exception:
            pass
        c2, b2 = _http_get(f"{EUTILS}/esearch.fcgi?db=sra&term={acc}[BioProject]&retmode=json", timeout=20)
        time.sleep(0.35)
        sra_cnt = 0
        try:
            sra_cnt = int(json.loads(b2.decode("utf-8", errors="replace")).get("esearchresult", {}).get("count", 0))
        except Exception:
            pass
        c3, b3 = _http_get(f"https://www.ebi.ac.uk/ena/portal/api/filereport?accession={acc}&result=read_run&fields=run_accession&format=tsv", timeout=20)
        ena_runs = max(0, len([ln for ln in b3.decode("utf-8", errors="replace").splitlines() if ln.strip()]) - 1) if c3 == 200 else 0
        res["bp_cnt"] = bp_cnt
        res["sra_cnt"] = sra_cnt
        res["ena_runs"] = ena_runs
        if sra_cnt > 0 or ena_runs > 0:
            res["live_status"] = "NOW_PUBLIC"
            res["detail"] = f"SRA={sra_cnt}, ENA_runs={ena_runs}"
        elif bp_cnt > 0:
            res["live_status"] = "STILL_EMPTY_SHELL_ZERO_RUNS"
            res["detail"] = f"BioProject metadata exists (bp_cnt={bp_cnt}) but SRA=0, ENA=0"
        else:
            res["live_status"] = "STILL_404_UNRELEASED"
            res["detail"] = f"BioProject=0, SRA=0, ENA=0"
    time.sleep(0.35)
    return res


def query_retraction_watch(pi_portfolios: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    """Query local Retraction Watch SQLite (READ-ONLY) by DOI, PMID, and PI name+institution."""
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    # Check column names for pmid
    cols = [r[1] for r in cur.execute("PRAGMA table_info(retractions)").fetchall()]
    pmid_col = "original_paper_pmid" if "original_paper_pmid" in cols else ("original_pmid" if "original_pmid" in cols else None)

    doi_hits: List[Dict[str, Any]] = []
    pi_history_hits: Dict[str, List[Dict[str, Any]]] = {}

    # 1. Exact DOI / PMID lookup across ALL discovered Ring-1 papers
    doi_to_pi: Dict[str, Tuple[str, str]] = {}
    pmid_to_pi: Dict[str, Tuple[str, str]] = {}
    for pi_id, papers in pi_portfolios.items():
        for p in papers:
            if p.get("doi"):
                doi_to_pi[p["doi"].lower()] = (pi_id, p["pmid"])
            pmid_to_pi[str(p["pmid"])] = (pi_id, p.get("doi", ""))

    if doi_to_pi:
        all_dois = list(doi_to_pi.keys())
        for i in range(0, len(all_dois), 200):
            chunk = all_dois[i : i + 200]
            qmarks = ",".join("?" for _ in chunk)
            rows = cur.execute(
                f"SELECT record_id, title, journal, author, institution, retraction_date_iso, original_date_iso, original_doi, original_doi_norm, article_type "
                f"FROM retractions WHERE original_doi_norm IN ({qmarks})",
                chunk,
            ).fetchall()
            for r in rows:
                dnorm = (r["original_doi_norm"] or "").lower()
                pi_id, pmid = doi_to_pi.get(dnorm, ("", ""))
                reasons = [x[0] for x in cur.execute("SELECT reason FROM retraction_reasons WHERE record_id=?", (r["record_id"],)).fetchall()]
                doi_hits.append(
                    {
                        "match_type": "EXACT_PORTFOLIO_DOI",
                        "pi_id": pi_id,
                        "pmid": pmid,
                        "record_id": r["record_id"],
                        "title": r["title"],
                        "journal": r["journal"],
                        "author": r["author"],
                        "institution": r["institution"],
                        "original_doi": r["original_doi"],
                        "original_date": r["original_date_iso"],
                        "retraction_date": r["retraction_date_iso"],
                        "reasons": reasons,
                    }
                )

    # 2. Historical PI author + institution check in RW (catches pre-2020 retractions!)
    for cfg in PI_CONFIGS:
        pi_id = cfg["pi_id"]
        hits_pi: List[Dict[str, Any]] = []
        seen_rec: Set[int] = set()
        for nm in cfg["rw_name_tokens"]:
            rows = cur.execute(
                """
                SELECT DISTINCT r.record_id, r.title, r.journal, r.author, r.institution,
                       r.retraction_date_iso, r.original_date_iso, r.original_doi, r.article_type
                FROM retractions r
                JOIN retraction_authors ra ON r.record_id = ra.record_id
                WHERE ra.author_norm LIKE ?
                """,
                (f"%{nm.lower()}%",),
            ).fetchall()
            for r in rows:
                if r["record_id"] in seen_rec:
                    continue
                inst_low = (r["institution"] or "").lower()
                if any(tok in inst_low for tok in cfg["rw_inst_tokens"]):
                    seen_rec.add(r["record_id"])
                    reasons = [x[0] for x in cur.execute("SELECT reason FROM retraction_reasons WHERE record_id=?", (r["record_id"],)).fetchall()]
                    hits_pi.append(
                        {
                            "record_id": r["record_id"],
                            "title": r["title"],
                            "journal": r["journal"],
                            "author": r["author"],
                            "institution": r["institution"],
                            "original_doi": r["original_doi"],
                            "original_date": r["original_date_iso"],
                            "retraction_date": r["retraction_date_iso"],
                            "reasons": reasons,
                        }
                    )
        if hits_pi:
            pi_history_hits[pi_id] = hits_pi

    conn.close()
    return {"exact_portfolio_doi_hits": doi_hits, "pi_historical_rw_hits": pi_history_hits, "pmid_col": pmid_col}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    # Load jieqing_papers.jsonl index by grant so we never miss a grant-tagged paper
    jsonl_by_grant: Dict[str, Set[str]] = {}
    if JIEQING_JSONL.exists():
        with JIEQING_JSONL.open(encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line)
                for g in (r.get("nsfc_jieqing_grants") or []):
                    jsonl_by_grant.setdefault(str(g), set()).add(str(r.get("pmid", "")))

    # 1. Live re-verification of all 16 withheld omics accessions
    print("=== STEP 1: Live Re-Verification of 16 Withheld Omics Accessions ===")
    live_acc_results: List[Dict[str, Any]] = []
    for cfg in PI_CONFIGS:
        for sa in cfg["seed_accessions"]:
            res = check_live_accession(sa["acc"], sa["repo"])
            res["pi_id"] = cfg["pi_id"]
            res["pi_name"] = cfg["pi_name"]
            res["seed_pmid"] = cfg["seed_pmid"]
            res["orig_tier"] = sa["orig_tier"]
            res["orig_months"] = sa["orig_months"]
            live_acc_results.append(res)
            print(f"  {cfg['pi_id']} | {sa['acc']} ({sa['repo']}, {sa['orig_tier']}): {res['live_status']} — {res['detail']}")

    # 2. PubMed Ring-1 Portfolio Discovery for all 15 PIs
    print("\n=== STEP 2: PubMed Ring-1 (2020-2026) Portfolio Discovery (15 PIs) ===")
    pi_portfolios: Dict[str, List[Dict[str, Any]]] = {}
    pi_stats_disc: List[Dict[str, Any]] = []
    all_candidate_pmids_by_pi: Dict[str, Set[str]] = {}

    for cfg in PI_CONFIGS:
        cands: Set[str] = {cfg["seed_pmid"]}
        cands.update(jsonl_by_grant.get(cfg["grant_id"], set()))
        for q in cfg["pubmed_queries"]:
            cands.update(esearch_pubmed(q, retmax=250))
        all_candidate_pmids_by_pi[cfg["pi_id"]] = cands

    all_unique_pmids = sorted(set().union(*all_candidate_pmids_by_pi.values()))
    print(f"  Fetching PubMed XML for {len(all_unique_pmids)} total unique candidate PMIDs across 15 PIs...")
    meta_map = efetch_pubmed_batch(all_unique_pmids)
    print(f"  Fetched {len(meta_map)} PubMed XML records.")

    for cfg in PI_CONFIGS:
        pi_id = cfg["pi_id"]
        verified: List[Dict[str, Any]] = []
        rejected_cnt = 0
        for pmid in sorted(all_candidate_pmids_by_pi[pi_id]):
            rec = meta_map.get(pmid)
            if not rec:
                continue
            ok, reason = strict_match_ring1(cfg, rec)
            if ok:
                rec_copy = dict(rec)
                rec_copy["pi_id"] = pi_id
                rec_copy["pi_name"] = cfg["pi_name"]
                rec_copy["grant_id"] = cfg["grant_id"]
                rec_copy["match_reason"] = reason
                rec_copy["is_seed"] = (pmid == cfg["seed_pmid"])
                rec_copy["previously_flagged_tag"] = PREVIOUSLY_FLAGGED_DOIS.get(rec.get("doi", "").lower(), "")
                # Remove verbose author aff lists for compact json while keeping essentials
                rec_copy["authors_compact"] = [
                    {"name": a["name"], "emails": a["emails"]} for a in rec_copy.pop("authors", [])
                ]
                verified.append(rec_copy)
            else:
                rejected_cnt += 1

        verified.sort(key=lambda x: (-int(x.get("is_seed", False)), -int(x.get("pub_year") or 0), x["pmid"]))
        pi_portfolios[pi_id] = verified
        n_pmc = sum(1 for x in verified if x.get("pmcid"))
        n_nat = sum(1 for x in verified if (x.get("doi") or "").startswith("10.1038/"))
        n_ret = sum(1 for x in verified if x.get("is_retracted_pubmed"))
        n_err = sum(1 for x in verified if x.get("is_erratum_pubmed"))
        pi_stats_disc.append(
            {
                "pi_id": pi_id,
                "pi_name": cfg["pi_name"],
                "grant_id": cfg["grant_id"],
                "institution": cfg["institution"],
                "seed_pmid": cfg["seed_pmid"],
                "seed_accessions": [x["acc"] for x in cfg["seed_accessions"]],
                "candidate_pmids": len(all_candidate_pmids_by_pi[pi_id]),
                "verified_ring1_papers": len(verified),
                "rejected_non_ring1": rejected_cnt,
                "with_pmcid": n_pmc,
                "nature_portfolio_1038": n_nat,
                "pubmed_retractions": n_ret,
                "pubmed_errata": n_err,
            }
        )
        print(
            f"  {pi_id:22s} | cand={len(all_candidate_pmids_by_pi[pi_id]):3d} -> Ring1={len(verified):3d} "
            f"(PMCID={n_pmc:2d}, Nature10.1038={n_nat:2d}, PubMedRet={n_ret}, Errata={n_err})"
        )

    # 3. Retraction Watch SQLite Check
    print("\n=== STEP 3: Retraction Watch SQLite Cross-Check ===")
    rw_res = query_retraction_watch(pi_portfolios)
    print(f"  Exact portfolio DOI hits in RW: {len(rw_res['exact_portfolio_doi_hits'])}")
    for h in rw_res["exact_portfolio_doi_hits"]:
        print(f"    RW-EXACT: {h['pi_id']} | DOI={h['original_doi']} | {h['journal']} | {h['reasons']}")
    print(f"  Historical PI name+inst hits in RW: {sum(len(v) for v in rw_res['pi_historical_rw_hits'].values())}")
    for pid, hs in rw_res["pi_historical_rw_hits"].items():
        for h in hs:
            print(f"    RW-HIST: {pid} | {h['original_date']}->{h['retraction_date']} | {h['journal']} | {h['title'][:80]} | {h['reasons']}")

    out_obj = {
        "generated_at_utc": dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_sec": round(time.time() - t0, 2),
        "n_pis": len(PI_CONFIGS),
        "total_verified_ring1_papers": sum(len(v) for v in pi_portfolios.values()),
        "live_accession_reverification": live_acc_results,
        "pi_discovery_stats": pi_stats_disc,
        "retraction_watch_results": rw_res,
        "pi_portfolios": pi_portfolios,
    }
    out_path = OUT_DIR / "c27_phase1_portfolio.json"
    out_path.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nPhase 1 DONE in {out_obj['elapsed_sec']}s -> {out_path} ({out_obj['total_verified_ring1_papers']} Ring-1 papers across 15 PIs)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Cluster C11 — Phase 1: Ring 1 (PMC11252754 Co-Corresponding & Co-First Authors, 2016-2026),
Ring 2 (Core Collaborators), and Ring 3 (First Affiliated Hospital of Zhengzhou University
Baseline, 2019-2026) PubMed + Retraction Watch + Open Source Data Discovery on R2.

Strictly READ-ONLY on shared files; writes exclusively to:
  /home/auditor/10T3/paper_audit/cluster_C11_zzu_pnas/
"""

from __future__ import annotations

import json
import re
import socket
import sqlite3
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

# Force IPv4 globally on R2
_ORIG_GETADDRINFO = socket.getaddrinfo


def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GETADDRINFO(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_getaddrinfo

OUT_ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C11_zzu_pnas")
RW_SQLITE = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
UA = "PaperAuditClusterC11/1.0 (academic research integrity; mailto:audit@research-integrity.org)"


def _http_get_bytes(url: str, timeout: int = 30) -> Optional[bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as exc:
            print(f"  [http retry {attempt+1}/3] {url[:90]} -> {exc}", flush=True)
            time.sleep(1.2 * (attempt + 1))
    return None


def pubmed_esearch(term: str, retmax: int = 300) -> List[str]:
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        + urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"})
    )
    raw = _http_get_bytes(url, timeout=25)
    time.sleep(0.45)
    if not raw:
        return []
    try:
        data = json.loads(raw.decode("utf-8", errors="replace"))
        return list(data.get("esearchresult", {}).get("idlist") or [])
    except Exception:
        return []


def pubmed_efetch_details(pmids: List[str]) -> List[Dict[str, Any]]:
    """Fetch full PubMed XML metadata (authors, affiliations, DOI, PMCID, pub types, errata/retractions, grants)."""
    papers: List[Dict[str, Any]] = []
    batch_size = 80
    for i in range(0, len(pmids), batch_size):
        batch = pmids[i : i + batch_size]
        url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
            + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(batch), "retmode": "xml"})
        )
        raw = _http_get_bytes(url, timeout=45)
        time.sleep(0.55)
        if not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except Exception:
            continue

        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//Article/ArticleTitle").itertext()).strip() if art.find(".//Article/ArticleTitle") is not None else ""
            journal = (art.findtext(".//Article/Journal/Title") or "").strip()
            iso_jrn = (art.findtext(".//Article/Journal/ISOAbbreviation") or "").strip()
            year = (
                art.findtext(".//Article/Journal/JournalIssue/PubDate/Year")
                or (art.findtext(".//Article/Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
                or ""
            ).strip()

            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                idtype = (aid.attrib.get("IdType") or "").lower()
                txt = (aid.text or "").strip()
                if idtype == "doi" and not doi:
                    doi = txt.lower()
                elif idtype == "pmc" and not pmcid:
                    pmcid = txt if txt.startswith("PMC") else f"PMC{txt}"

            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            comments = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                comments.append(
                    {
                        "ref_type": cc.attrib.get("RefType", ""),
                        "pmid": (cc.findtext("PMID") or "").strip(),
                        "source": (cc.findtext("RefSource") or "").strip(),
                    }
                )
            is_retracted = any("Retracted Publication" in pt for pt in pub_types) or any(
                c["ref_type"] == "RetractionIn" for c in comments
            )
            is_erratum = any("Erratum" in pt for pt in pub_types) or any(
                c["ref_type"] == "ErratumIn" for c in comments
            )
            is_eoc = any("Expression of Concern" in pt for pt in pub_types) or any(
                c["ref_type"] == "ExpressionOfConcernIn" for c in comments
            )

            authors: List[Dict[str, Any]] = []
            all_affs: List[str] = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                init = (au.findtext("Initials") or "").strip()
                affs = [" ".join("".join(a.itertext()).split()) for a in au.findall(".//AffiliationInfo/Affiliation")]
                all_affs.extend(affs)
                if ln:
                    authors.append({"name": f"{fn} {ln}".strip(), "last": ln, "fore": fn, "initials": init, "affs": affs})

            grants = [
                (g.findtext("GrantID") or "").strip()
                for g in art.findall(".//GrantList/Grant")
                if g.findtext("GrantID")
            ]
            abstract = " ".join(
                "".join(ab.itertext()).strip()
                for ab in art.findall(".//Abstract/AbstractText")
            )

            papers.append(
                {
                    "pmid": pmid,
                    "pmcid": pmcid,
                    "doi": doi,
                    "title": title,
                    "journal": journal,
                    "iso_journal": iso_jrn,
                    "pub_year": year,
                    "pub_types": pub_types,
                    "comments_corrections": comments,
                    "is_retracted_pubmed": is_retracted,
                    "is_erratum_pubmed": is_erratum,
                    "is_eoc_pubmed": is_eoc,
                    "authors": authors,
                    "first_author": authors[0]["name"] if authors else "",
                    "last_author": authors[-1]["name"] if authors else "",
                    "affiliations_blob": " || ".join(dict.fromkeys(all_affs))[:1200],
                    "grants": grants,
                    "abstract": abstract[:3000],
                }
            )
    return papers


def norm_title(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (t or "").lower())


def check_retraction_watch(papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Read-only lookup in retraction_watch.sqlite for papers, seed authors, and Zhengzhou 1st Affil Hospital."""
    con = sqlite3.connect(f"file:{RW_SQLITE}?mode=ro", uri=True)
    cur = con.cursor()

    # 1. Exact DOI / PMID / normalized title lookup for every paper
    doi_set = {p["doi"].lower() for p in papers if p.get("doi")}
    pmid_set = {str(p["pmid"]) for p in papers if p.get("pmid")}

    rw_by_doi: Dict[str, Dict[str, Any]] = {}
    rw_by_pmid: Dict[str, Dict[str, Any]] = {}

    for doi in doi_set:
        rows = cur.execute(
            "SELECT record_id, title, journal, original_doi, original_pmid, retraction_date_iso, retraction_nature, reason, institution, author "
            "FROM retractions WHERE original_doi_norm = ?",
            (doi,),
        ).fetchall()
        if rows:
            rw_by_doi[doi] = [dict(zip(["record_id", "title", "journal", "doi", "pmid", "retraction_date", "nature", "reason", "institution", "author"], r)) for r in rows]

    for pmid in pmid_set:
        rows = cur.execute(
            "SELECT record_id, title, journal, original_doi, original_pmid, retraction_date_iso, retraction_nature, reason, institution, author "
            "FROM retractions WHERE original_pmid = ?",
            (pmid,),
        ).fetchall()
        if rows:
            rw_by_pmid[pmid] = [dict(zip(["record_id", "title", "journal", "doi", "pmid", "retraction_date", "nature", "reason", "institution", "author"], r)) for r in rows]

    # 2. Direct author lookup in Retraction Watch for PMC11252754 co-corresponding & co-first authors
    seed_author_rw: Dict[str, List[Dict[str, Any]]] = {}
    author_queries = [
        ("Xiang-Bo Wan", ["%xiang-bo wan%", "%xiangbo wan%", "%wan xiangbo%", "%wan xiang-bo%"]),
        ("Xin-Juan Fan", ["%xin-juan fan%", "%xinjuan fan%", "%fan xinjuan%", "%fan xin-juan%"]),
        ("Yun-Long Wang (ZZU)", ["%yun-long wang%", "%yunlong wang%"]),
        ("Li-Li Feng (ZZU/SYSU)", ["%li-li feng%", "%lili feng%"]),
        ("Shao-Mei Bai", ["%shao-mei bai%", "%shaomei bai%"]),
        ("Shu-Ying Bie", ["%shu-ying bie%", "%shuying bie%"]),
        ("Mien-Chie Hung", ["%mien-chie hung%", "%mien chie hung%"]),
    ]
    for label, pats in author_queries:
        hits = []
        seen_ids = set()
        for pat in pats:
            rows = cur.execute(
                "SELECT record_id, title, journal, original_date_iso, retraction_date_iso, original_doi, original_pmid, retraction_nature, reason, institution, author "
                "FROM retractions WHERE LOWER(author) LIKE ?",
                (pat,),
            ).fetchall()
            for r in rows:
                if r[0] in seen_ids:
                    continue
                inst_low = (r[9] or "").lower()
                # Disambiguate common Chinese names Yun-Long Wang / Li-Li Feng by ZZU/SYSU affiliation
                if "ZZU" in label and not any(k in inst_low for k in ("zhengzhou", "sun yat-sen", "zhongshan", "henan", "guangzhou")):
                    continue
                seen_ids.add(r[0])
                hits.append(
                    dict(
                        zip(
                            ["record_id", "title", "journal", "orig_date", "retraction_date", "doi", "pmid", "nature", "reason", "institution", "author"],
                            r,
                        )
                    )
                )
        seed_author_rw[label] = hits

    # 3. Ring 3 Hospital Retraction Watch baseline: First Affiliated Hospital of Zhengzhou University vs Zhengzhou University total
    zzu_all = cur.execute(
        "SELECT COUNT(DISTINCT record_id) FROM retractions WHERE LOWER(institution) LIKE '%zhengzhou university%'"
    ).fetchone()[0]
    zzu_1st_rows = cur.execute(
        "SELECT record_id, title, journal, original_date_iso, retraction_date_iso, original_doi, original_pmid, retraction_nature, reason, institution, author "
        "FROM retractions WHERE LOWER(institution) LIKE '%first affiliated hospital of zhengzhou university%' "
        "OR LOWER(institution) LIKE '%1st affiliated hospital of zhengzhou university%' "
        "OR (LOWER(institution) LIKE '%first affiliated hospital%' AND LOWER(institution) LIKE '%zhengzhou university%')"
    ).fetchall()
    zzu_1st_by_year = Counter()
    zzu_1st_reasons = Counter()
    for r in zzu_1st_rows:
        yr = (r[4] or "")[:4] or "Unknown"
        zzu_1st_by_year[yr] += 1
        for reason in (r[8] or "").split(";"):
            rs = reason.strip()
            if rs:
                zzu_1st_reasons[rs] += 1

    con.close()
    return {
        "paper_matches_by_doi": rw_by_doi,
        "paper_matches_by_pmid": rw_by_pmid,
        "seed_author_rw_records": seed_author_rw,
        "zzu_total_retractions_rw": zzu_all,
        "zzu_1st_hosp_retractions_rw_count": len(zzu_1st_rows),
        "zzu_1st_hosp_retractions_by_year": dict(sorted(zzu_1st_by_year.items())),
        "zzu_1st_hosp_top_reasons": zzu_1st_reasons.most_common(15),
    }


def _author_matches_seed(p: Dict[str, Any], target_last: str, target_fore_variants: Tuple[str, ...], aff_keywords: Tuple[str, ...]) -> bool:
    """Strict disambiguation: author surname+given name matches AND affiliation matches ZZU/SYSU."""
    aff_blob = (p.get("affiliations_blob") or "").lower()
    if not any(k in aff_blob for k in aff_keywords):
        return False
    for a in p.get("authors") or []:
        ln = a["last"].lower()
        fn = a["fore"].lower().replace("-", "").replace(" ", "")
        if ln == target_last.lower() and any(fn.startswith(v) or fn == v for v in target_fore_variants):
            # Check this specific author's affiliation if present
            if a["affs"]:
                a_aff = " ".join(a["affs"]).lower()
                if any(k in a_aff for k in aff_keywords):
                    return True
            else:
                return True
    return False


def main() -> None:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()

    # ------------------------------------------------------------------
    # 1. RING 1: Full 2016-2026 Portfolio of PMC11252754 Co-Corresponding & Co-First Authors
    #    (Strictly disambiguated across Zhengzhou Univ & Sun Yat-sen Univ!)
    # ------------------------------------------------------------------
    zzu_sysu = ("zhengzhou", "sun yat-sen", "sixth affiliated", "cancer center", "tianjian", "guangzhou", "henan")
    ring1_queries = [
        ("Xiang-Bo Wan", '("Wan XB"[au] OR "Wan Xiang-Bo"[au] OR "Wan Xiangbo"[au]) AND ("Zhengzhou"[ad] OR "Sun Yat-sen"[ad] OR "Sixth Affiliated"[ad]) AND 2016:2026[dp]', "wan", ("xiangbo", "xb"), zzu_sysu),
        ("Xin-Juan Fan", '("Fan XJ"[au] OR "Fan Xin-Juan"[au] OR "Fan Xinjuan"[au]) AND ("Zhengzhou"[ad] OR "Sun Yat-sen"[ad] OR "Sixth Affiliated"[ad]) AND 2016:2026[dp]', "fan", ("xinjuan", "xj"), zzu_sysu),
        ("Yun-Long Wang", '("Wang YL"[au] OR "Wang Yun-Long"[au] OR "Wang Yunlong"[au]) AND ("Zhengzhou University"[ad] AND ("Radiation"[ad] OR "Pathology"[ad] OR "Tianjian"[ad] OR "First Affiliated"[ad])) AND 2016:2026[dp]', "wang", ("yunlong", "yl"), ("zhengzhou", "tianjian", "henan")),
        ("Li-Li Feng", '("Feng LL"[au] OR "Feng Li-Li"[au] OR "Feng Lili"[au]) AND ("Zhengzhou"[ad] OR "Sun Yat-sen"[ad]) AND 2016:2026[dp]', "feng", ("lili", "ll"), zzu_sysu),
        ("Shao-Mei Bai", '("Bai SM"[au] OR "Bai Shao-Mei"[au] OR "Bai Shaomei"[au]) AND ("Sun Yat-sen"[ad] OR "Zhengzhou"[ad] OR "Sixth Affiliated"[ad]) AND 2016:2026[dp]', "bai", ("shaomei", "sm"), zzu_sysu),
        ("Shu-Ying Bie", '("Bie SY"[au] OR "Bie Shu-Ying"[au] OR "Bie Shuying"[au]) AND ("Sun Yat-sen"[ad] OR "Zhengzhou"[ad] OR "Sixth Affiliated"[ad]) AND 2016:2026[dp]', "bie", ("shuying", "sy"), zzu_sysu),
    ]

    ring1_pmids_by_author: Dict[str, List[str]] = {}
    all_ring1_pmids: Set[str] = set()
    for label, q, _, _, _ in ring1_queries:
        ids = pubmed_esearch(q, retmax=250)
        ring1_pmids_by_author[label] = ids
        all_ring1_pmids.update(ids)
        print(f"[Ring1 esearch] {label}: {len(ids)} raw PMIDs", flush=True)

    print(f"[Ring1] Fetching details for {len(all_ring1_pmids)} unique raw PMIDs...", flush=True)
    ring1_raw_papers = pubmed_efetch_details(sorted(all_ring1_pmids))

    # Strict post-fetch disambiguation!
    ring1_papers: Dict[str, Dict[str, Any]] = {}
    for p in ring1_raw_papers:
        matched_seeds = []
        for label, _, tlast, tfores, aff_kws in ring1_queries:
            if _author_matches_seed(p, tlast, tfores, aff_kws):
                matched_seeds.append(label)
        if matched_seeds:
            p["ring"] = "Ring1_SeedLab"
            p["matched_seed_authors"] = matched_seeds
            ring1_papers[p["pmid"]] = p

    print(f"[Ring1] Strictly disambiguated Ring 1 papers (2016-2026): {len(ring1_papers)}", flush=True)

    # ------------------------------------------------------------------
    # 2. RING 2: Core Collaborators (Top recurring co-authors of Ring 1 PIs!)
    # ------------------------------------------------------------------
    coauthor_counts = Counter()
    seed_lasts = {("wan", "xb"), ("fan", "xj"), ("wang", "yl"), ("feng", "ll"), ("bai", "sm"), ("bie", "sy")}
    for p in ring1_papers.values():
        # Focus on Wan/Fan/Wang papers to find core collaborators
        if not ({"Xiang-Bo Wan", "Xin-Juan Fan", "Yun-Long Wang"} & set(p["matched_seed_authors"])):
            continue
        for a in p.get("authors") or []:
            key = (a["last"].lower(), a["initials"].lower())
            if key in seed_lasts:
                continue
            coauthor_counts[(a["name"], a["last"], a["initials"])] += 1

    top_collabs = coauthor_counts.most_common(12)
    print("[Ring2] Top recurring co-authors of Wan/Fan/Wang:", [(x[0][0], x[1]) for x in top_collabs], flush=True)

    # Query non-Ring-1 papers (2019-2026) for top 5 recurring collaborators at SYSU/ZZU (plus Jian Zheng & Hua-Song Ai from seed paper)
    ring2_targets = [
        ("Jian Zheng", '("Zheng Jian"[au] OR "Zheng J"[au]) AND ("Sixth Affiliated Hospital of Sun Yat-sen"[ad] OR "Sun Yat-sen University Cancer Center"[ad]) AND ("DNA"[tiab] OR "repair"[tiab] OR "cancer"[tiab] OR "tumor"[tiab]) AND 2019:2026[dp]'),
        ("Mien-Chie Hung (ZZU/SYSU collab)", '"Hung MC"[au] AND ("Zhengzhou"[ad] OR "Sun Yat-sen"[ad]) AND 2018:2026[dp]'),
    ]
    for (cname, clast, cinit), cnt in top_collabs[:6]:
        if cnt >= 5 and clast.lower() not in ("wang", "li", "zhang", "liu", "chen", "yang", "wu", "zhao", "zhou"):
            ring2_targets.append(
                (cname, f'"{clast} {cinit}"[au] AND ("Zhengzhou University"[ad] OR "Sixth Affiliated Hospital of Sun Yat-sen"[ad]) AND 2019:2026[dp]')
            )

    ring2_pmids: Set[str] = set()
    for label, q in ring2_targets:
        ids = pubmed_esearch(q, retmax=60)
        new_ids = [x for x in ids if x not in ring1_papers]
        ring2_pmids.update(new_ids)
        print(f"[Ring2 esearch] {label}: {len(new_ids)} additional PMIDs", flush=True)

    ring2_papers: Dict[str, Dict[str, Any]] = {}
    if ring2_pmids:
        for p in pubmed_efetch_details(sorted(ring2_pmids)[:160]):
            if p["pmid"] not in ring1_papers:
                p["ring"] = "Ring2_Collaborators"
                ring2_papers[p["pmid"]] = p
    print(f"[Ring2] Fetched {len(ring2_papers)} Ring 2 collaborator papers.", flush=True)

    # ------------------------------------------------------------------
    # 3. RING 3: First Affiliated Hospital of Zhengzhou University (2019-2026)
    #    PubMed Errata/Retractions + 60 OTHER-lab OA Source-Data-rich papers for Hospital Baseline!
    # ------------------------------------------------------------------
    zzu_hosp_errata = pubmed_esearch(
        '"First Affiliated Hospital of Zhengzhou University"[ad] AND ("Published Erratum"[pt] OR "Retracted Publication"[pt] OR "Retraction of Publication"[pt] OR "Expression of Concern"[pt]) AND 2019:2026[dp]',
        retmax=500,
    )
    zzu_hosp_retracted = pubmed_esearch(
        '"First Affiliated Hospital of Zhengzhou University"[ad] AND "Retracted Publication"[pt] AND 2019:2026[dp]',
        retmax=500,
    )
    print(
        f"[Ring3 PubMed] First Affil Hosp ZZU (2019-2026): errata/retractions/eoc={len(zzu_hosp_errata)}, retracted_pt={len(zzu_hosp_retracted)}",
        flush=True,
    )

    # Harvest 65 OTHER-lab papers from First Affiliated Hospital of Zhengzhou University in Source-Data-rich OA journals!
    ring3_journal_q = (
        '"First Affiliated Hospital of Zhengzhou University"[ad] AND 2019:2026[dp] AND '
        '("Nat Commun"[ta] OR "Cell Death Dis"[ta] OR "Signal Transduct Target Ther"[ta] OR '
        '"Proc Natl Acad Sci U S A"[ta] OR "Elife"[ta] OR "Adv Sci"[ta] OR "Mol Cancer"[ta] OR '
        '"Cell Discov"[ta] OR "Commun Biol"[ta] OR "Oncogene"[ta] OR "Nat Metab"[ta])'
    )
    ring3_ids_raw = pubmed_esearch(ring3_journal_q, retmax=120)
    ring3_ids = [x for x in ring3_ids_raw if x not in ring1_papers and x not in ring2_papers][:80]
    ring3_papers: Dict[str, Dict[str, Any]] = {}
    for p in pubmed_efetch_details(ring3_ids):
        # Double-check none of Ring 1 core authors are on this Ring 3 baseline paper!
        if any(_author_matches_seed(p, tl, tf, ak) for _, _, tl, tf, ak in ring1_queries[:4]):
            continue
        p["ring"] = "Ring3_ZZU1stHosp_Baseline"
        ring3_papers[p["pmid"]] = p
    print(f"[Ring3] Fetched {len(ring3_papers)} OTHER-lab ZZU 1st Affil Hospital OA papers for baseline.", flush=True)

    # ------------------------------------------------------------------
    # 4. Cross-check ALL papers + seed authors + hospital against Retraction Watch SQLite
    # ------------------------------------------------------------------
    all_papers = list(ring1_papers.values()) + list(ring2_papers.values()) + list(ring3_papers.values())
    rw_res = check_retraction_watch(all_papers)

    for p in all_papers:
        rw_hits = []
        if p.get("doi") and p["doi"] in rw_res["paper_matches_by_doi"]:
            rw_hits.extend(rw_res["paper_matches_by_doi"][p["doi"]])
        if p.get("pmid") and p["pmid"] in rw_res["paper_matches_by_pmid"]:
            for h in rw_res["paper_matches_by_pmid"][p["pmid"]]:
                if h["record_id"] not in {x["record_id"] for x in rw_hits}:
                    rw_hits.append(h)
        p["retraction_watch_hits"] = rw_hits

    ring1_retr = [p for p in ring1_papers.values() if p["is_retracted_pubmed"] or p["retraction_watch_hits"]]
    ring1_err = [p for p in ring1_papers.values() if p["is_erratum_pubmed"]]
    ring1_eoc = [p for p in ring1_papers.values() if p["is_eoc_pubmed"]]

    out = {
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "seed_paper": {
            "pmcid": "PMC11252754",
            "pmid": "38968116",
            "doi": "10.1073/pnas.2322972121",
            "co_corresponding_authors": [
                {"name": "Xin-Juan Fan", "email": "fanxjuan@zzu.edu.cn", "aff": "First Affiliated Hospital of Zhengzhou University"},
                {"name": "Xiang-Bo Wan", "email": "wanxbo@zzu.edu.cn", "aff": "First Affiliated Hospital of Zhengzhou University"},
                {"name": "Yun-Long Wang", "email": "wangylong@zzu.edu.cn", "orcid": "0000-0002-5925-6938", "aff": "First Affiliated Hospital of Zhengzhou University"},
                {"name": "Mien-Chie Hung", "email": "mhung@cmu.edu.tw", "orcid": "0000-0003-4317-4740", "aff": "China Medical University, Taichung"},
            ],
            "co_first_authors": [
                {"name": "Li-Li Feng", "orcid": "0000-0002-2692-2754", "note": "lastModifiedBy in pnas.2322972121.sd01.xlsx (2024-05-29, 7d post-acceptance)"},
                {"name": "Shu-Ying Bie", "orcid": "0009-0007-6920-107X"},
                {"name": "Zhi-Heng Deng"},
                {"name": "Shao-Mei Bai", "orcid": "0000-0003-3213-5519"},
            ],
            "nsfc_grants": ["82225040 (Jieqing)", "82122057 (Youqing)", "82103770", "82171163", "82302307", "82373513"],
        },
        "counts": {
            "ring1_total": len(ring1_papers),
            "ring1_with_pmcid": sum(1 for p in ring1_papers.values() if p["pmcid"]),
            "ring1_nature_springer_doi": sum(1 for p in ring1_papers.values() if p["doi"].startswith("10.1038/")),
            "ring1_retracted": len(ring1_retr),
            "ring1_errata": len(ring1_err),
            "ring1_eoc": len(ring1_eoc),
            "ring2_total": len(ring2_papers),
            "ring2_with_pmcid": sum(1 for p in ring2_papers.values() if p["pmcid"]),
            "ring3_baseline_total": len(ring3_papers),
            "ring3_baseline_with_pmcid": sum(1 for p in ring3_papers.values() if p["pmcid"]),
            "zzu_1st_hosp_pubmed_errata_retr_2019_2026": len(zzu_hosp_errata),
            "zzu_1st_hosp_pubmed_retracted_2019_2026": len(zzu_hosp_retracted),
        },
        "retraction_watch_summary": rw_res,
        "ring1_retracted_or_errata": [
            {
                "pmid": p["pmid"], "pmcid": p["pmcid"], "doi": p["doi"], "year": p["pub_year"],
                "journal": p["journal"], "title": p["title"], "matched_seeds": p["matched_seed_authors"],
                "is_retracted": p["is_retracted_pubmed"], "is_erratum": p["is_erratum_pubmed"],
                "is_eoc": p["is_eoc_pubmed"], "rw_hits": p["retraction_watch_hits"],
                "comments": p["comments_corrections"],
            }
            for p in ring1_papers.values()
            if p["is_retracted_pubmed"] or p["is_erratum_pubmed"] or p["is_eoc_pubmed"] or p["retraction_watch_hits"]
        ],
        "ring1_papers": list(ring1_papers.values()),
        "ring2_papers": list(ring2_papers.values()),
        "ring3_papers": list(ring3_papers.values()),
    }

    out_path = OUT_ROOT / "c11_phase1_portfolio.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[C11 Phase 1 DONE in {out['elapsed_sec']}s] COUNTS: {json.dumps(out['counts'])}", flush=True)
    print(f"RW ZZU_TOTAL={rw_res['zzu_total_retractions_rw']}, ZZU_1ST_HOSP={rw_res['zzu_1st_hosp_retractions_rw_count']}", flush=True)
    for k, v in rw_res["seed_author_rw_records"].items():
        if v:
            print(f"  RW SEED AUTHOR HIT [{k}]: {len(v)} records", flush=True)
    print(f"Ring 1 Retracted/Errata/EOC: {len(out['ring1_retracted_or_errata'])}", flush=True)
    for x in out["ring1_retracted_or_errata"]:
        print("  ", x["pmid"], x["year"], x["journal"], "retr=", x["is_retracted"], "err=", x["is_erratum"], "rw=", len(x["rw_hits"]), "|", x["title"][:90], flush=True)


if __name__ == "__main__":
    main()

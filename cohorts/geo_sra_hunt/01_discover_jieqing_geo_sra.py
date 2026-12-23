#!/usr/bin/env python3
"""Stage 1: Discover Real GEO (GSE*) & SRA/BioProject (PRJNA*/SRP*/CRA*) Datasets
Linked to NSFC Life Sciences (31525*-32525*) & Medicine (81925*-82525*) Jieqing Papers.

Channels:
  A. NCBI PubMed esearch -> efetch XML (exact Grant ID, PMID, PMCID, DOI, PI, DataBankList, Abstract)
  B. NCBI elink pubmed -> gds (GEO) and pubmed -> bioproject (PRJNA/PRJEB/PRJDB)
  C. NCBI PMC full-text XML extraction on sequencing-related Jieqing papers (catches dead/404/embargoed/CRA IDs)
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
from xml.etree import ElementTree as ET

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/metadata")
OUT_DIR.mkdir(parents=True, exist_ok=True)

EUTILS_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "JieqingGeoSraAudit/1.0 (scientific-integrity-research)"}
SLEEP_SEC = 0.6

LIFESCI_PREFIXES = [f"3{yy}25" for yy in range(15, 26)]  # 31525 - 32525
MED_PREFIXES = [f"8{yy}25" for yy in range(19, 26)]      # 81925 - 82525
JIEQING_GRANT_RE = re.compile(r"^(3(?:1[5-9]|2[0-5])25\d{3}|8(?:19|2[0-5])25\d{3})$")

ACC_PATTERNS = {
    "GSE": re.compile(r"\b(GSE\d{4,7})\b", re.I),
    "PRJNA": re.compile(r"\b(PRJNA\d{5,8})\b", re.I),
    "PRJEB": re.compile(r"\b(PRJEB\d{4,8})\b", re.I),
    "SRP": re.compile(r"\b(SRP\d{5,8})\b", re.I),
    "CRA": re.compile(r"\b(CRA\d{5,7})\b", re.I),
    "PRJCA": re.compile(r"\b(PRJCA\d{5,7})\b", re.I),
}

DEPOSIT_POS_RE = re.compile(
    r"(deposit|submi|upload|archiv|availab|generated\s+in\s+this\s+study|"
    r"raw\s+(?:sequencing\s+)?data|accession\s+(?:number|code|id)|"
    r"have\s+been\s+deposited|were\s+deposited|are\s+available\s+(?:at|in|under|from\s+the\s+gene))",
    re.I,
)
REANALYSIS_NEG_RE = re.compile(
    r"(downloaded\s+from|obtained\s+from|retrieved\s+from|previously\s+published|"
    r"publicly\s+available\s+(?:dataset|cohort|data\s+from)|validation\s+cohort|"
    r"re-?analy[sz]ed|from\s+a\s+previous\s+study)",
    re.I,
)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")


def http_req(
    method: str,
    url: str,
    params: Optional[Dict[str, Any]] = None,
    data: Optional[Dict[str, Any]] = None,
    timeout: int = 45,
    max_retries: int = 5,
) -> requests.Response:
    for attempt in range(max_retries):
        time.sleep(SLEEP_SEC)
        try:
            if method == "POST":
                r = requests.post(url, params=params, data=data, headers=HEADERS, timeout=timeout)
            else:
                r = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
            if r.status_code in (429, 500, 502, 503, 504):
                wait = min(30.0, 2.0 ** (attempt + 1))
                print(f"  [WARN] HTTP {r.status_code} on {url}, backoff {wait:.1f}s...", flush=True)
                time.sleep(wait)
                continue
            r.raise_for_status()
            return r
        except requests.RequestException as exc:
            wait = min(30.0, 2.0 ** (attempt + 1))
            print(f"  [WARN] Request error ({exc}), retry {attempt+1}/{max_retries} in {wait:.1f}s...", flush=True)
            time.sleep(wait)
    raise RuntimeError(f"Failed request after {max_retries} attempts: {url}")


def esearch_ids(db: str, term: str, retmax: int = 10000) -> List[str]:
    r = http_req(
        "POST",
        f"{EUTILS_BASE}/esearch.fcgi",
        data={"db": db, "term": term, "retmode": "json", "retmax": str(retmax)},
    )
    js = r.json()
    return js.get("esearchresult", {}).get("idlist", [])


def discover_jieqing_pmids() -> Tuple[Set[str], Dict[str, Set[str]]]:
    all_pmids: Set[str] = set()
    pmid_divisions: Dict[str, Set[str]] = defaultdict(set)

    # Query in 2 grouped searches to be fast and polite (plus per-division tagging)
    ls_term = " OR ".join(f"{p}*[gr]" for p in LIFESCI_PREFIXES)
    med_term = " OR ".join(f"{p}*[gr]" for p in MED_PREFIXES)

    print("[1/5] Querying PubMed for NSFC Life Sciences Jieqing (31525*-32525*)...", flush=True)
    ls_ids = esearch_ids("pubmed", f"({ls_term})", retmax=10000)
    print(f"  -> LifeSci raw PMIDs: {len(ls_ids)}", flush=True)
    for pid in ls_ids:
        all_pmids.add(pid)
        pmid_divisions[pid].add("LifeSci")

    print("[1/5] Querying PubMed for NSFC Medicine Jieqing (81925*-82525*)...", flush=True)
    med_ids = esearch_ids("pubmed", f"({med_term})", retmax=10000)
    print(f"  -> Medicine raw PMIDs: {len(med_ids)}", flush=True)
    for pid in med_ids:
        all_pmids.add(pid)
        pmid_divisions[pid].add("Medicine")

    print(f"  -> Total unique raw PMIDs: {len(all_pmids)}", flush=True)
    return all_pmids, pmid_divisions


def _text(el: Optional[ET.Element]) -> str:
    if el is None:
        return ""
    return " ".join("".join(el.itertext()).split())


def extract_accessions_with_context(text: str, source_tag: str) -> List[Dict[str, Any]]:
    hits: Dict[str, Dict[str, Any]] = {}
    for acc_type, pat in ACC_PATTERNS.items():
        for m in pat.finditer(text):
            acc = m.group(1).upper()
            start = max(0, m.start() - 140)
            end = min(len(text), m.end() + 140)
            ctx = " ".join(text[start:end].split())
            is_pos = bool(DEPOSIT_POS_RE.search(ctx))
            is_neg = bool(REANALYSIS_NEG_RE.search(ctx))
            if is_pos and not is_neg:
                role = "DEPOSITED_LIKELY"
            elif is_neg and not is_pos:
                role = "REANALYZED_LIKELY"
            else:
                role = "AMBIGUOUS"
            if acc not in hits:
                hits[acc] = {
                    "accession": acc,
                    "type": acc_type,
                    "source": source_tag,
                    "role": role,
                    "context": ctx,
                }
            else:
                # Upgrade role if Data Availability context found
                if hits[acc]["role"] != "DEPOSITED_LIKELY" and role == "DEPOSITED_LIKELY":
                    hits[acc]["role"] = role
                    hits[acc]["context"] = ctx
                    hits[acc]["source"] = source_tag
    return list(hits.values())


def fetch_pubmed_metadata(pmids: List[str], pmid_divisions: Dict[str, Set[str]]) -> Dict[str, Dict[str, Any]]:
    print(f"[2/5] Fetching PubMed XML metadata for {len(pmids)} PMIDs (batch=200)...", flush=True)
    papers: Dict[str, Dict[str, Any]] = {}
    batch_size = 200
    for i in range(0, len(pmids), batch_size):
        batch = pmids[i : i + batch_size]
        r = http_req(
            "POST",
            f"{EUTILS_BASE}/efetch.fcgi",
            data={"db": "pubmed", "id": ",".join(batch), "retmode": "xml"},
            timeout=60,
        )
        try:
            root = ET.fromstring(r.content)
        except ET.ParseError as e:
            print(f"  [WARN] XML parse error batch {i}: {e}", flush=True)
            continue

        for art in root.findall(".//PubmedArticle"):
            pmid = _text(art.find(".//MedlineCitation/PMID"))
            if not pmid:
                continue

            # Extract exact Jieqing grants
            grants: List[str] = []
            for g in art.findall(".//GrantList/Grant"):
                gid_raw = _text(g.find("GrantID")).strip()
                # Normalize spaces/hyphens inside numeric grant id
                gid_clean = re.sub(r"[\s\-]", "", gid_raw)
                # Sometimes GrantID contains multiple or prefix like NSFC32025012
                for token in re.findall(r"\d{8}", gid_clean):
                    if JIEQING_GRANT_RE.match(token) and token not in grants:
                        grants.append(token)
            if not grants:
                continue  # Strict filter: must carry exact 8-digit NSFC Jieqing Grant ID

            title = _text(art.find(".//Article/ArticleTitle"))
            journal = _text(art.find(".//Article/Journal/ISOAbbreviation")) or _text(
                art.find(".//Article/Journal/Title")
            )
            # PubDate
            pub_year = (
                _text(art.find(".//Article/Journal/JournalIssue/PubDate/Year"))
                or _text(art.find(".//Article/Journal/JournalIssue/PubDate/MedlineDate"))[:4]
                or _text(art.find(".//Article/ArticleDate/Year"))
            )
            pub_month = _text(art.find(".//Article/Journal/JournalIssue/PubDate/Month")) or _text(
                art.find(".//Article/ArticleDate/Month")
            )
            pub_day = _text(art.find(".//Article/Journal/JournalIssue/PubDate/Day")) or _text(
                art.find(".//Article/ArticleDate/Day")
            )

            pmcid = ""
            doi = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                id_type = aid.attrib.get("IdType", "")
                if id_type == "pmc":
                    pmcid = _text(aid)
                elif id_type == "doi":
                    doi = _text(aid)

            authors: List[str] = []
            emails: List[str] = []
            affiliations: List[str] = []
            for au in art.findall(".//Article/AuthorList/Author"):
                last = _text(au.find("LastName"))
                fore = _text(au.find("ForeName")) or _text(au.find("Initials"))
                if last:
                    authors.append(f"{fore} {last}".strip())
                for aff in au.findall("AffiliationInfo/Affiliation"):
                    at = _text(aff)
                    if at:
                        if len(affiliations) < 3 and at not in affiliations:
                            affiliations.append(at)
                        for em in EMAIL_RE.findall(at):
                            if em not in emails:
                                emails.append(em)

            pi_name = authors[-1] if authors else ""

            abstract_parts = [_text(ab) for ab in art.findall(".//Article/Abstract/AbstractText")]
            abstract = " ".join(p for p in abstract_parts if p)

            # DataBankList accessions
            accs: List[Dict[str, Any]] = []
            for db_el in art.findall(".//Article/DataBankList/DataBank"):
                db_name = _text(db_el.find("DataBankName"))
                for acc_el in db_el.findall("AccessionNumberList/AccessionNumber"):
                    acc_val = _text(acc_el).strip().upper()
                    for acc_type, pat in ACC_PATTERNS.items():
                        if pat.fullmatch(acc_val):
                            accs.append(
                                {
                                    "accession": acc_val,
                                    "type": acc_type,
                                    "source": f"pubmed_databank:{db_name}",
                                    "role": "DEPOSITED_LIKELY",
                                    "context": f"PubMed DataBankList ({db_name}): {acc_val}",
                                }
                            )
            # Abstract accessions
            if abstract:
                accs.extend(extract_accessions_with_context(abstract, "pubmed_abstract"))

            divs = sorted(
                {
                    ("LifeSci" if g.startswith("3") else "Medicine")
                    for g in grants
                }
            )
            papers[pmid] = {
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": title,
                "journal": journal,
                "pub_year": pub_year,
                "pub_date": "-".join(x for x in [pub_year, pub_month, pub_day] if x),
                "jieqing_grants": grants,
                "divisions": divs,
                "pi_last_author": pi_name,
                "authors_count": len(authors),
                "corresponding_emails": emails,
                "affiliations": affiliations,
                "accessions": accs,
            }
        if (i // batch_size) % 5 == 0:
            print(f"  -> Processed {min(i + batch_size, len(pmids))}/{len(pmids)} PMIDs (strict Jieqing kept: {len(papers)})", flush=True)

    print(f"  -> Strict 8-digit Jieqing papers kept: {len(papers)}", flush=True)
    return papers


def elink_pubmed_to_db(pmids: List[str], target_db: str, linkname: str) -> Dict[str, List[str]]:
    print(f"[3/5] Running elink pubmed -> {target_db} ({linkname}) for {len(pmids)} filtered PMIDs...", flush=True)
    pmid_to_uids: Dict[str, List[str]] = defaultdict(list)
    batch_size = 30
    for i in range(0, len(pmids), batch_size):
        batch = pmids[i : i + batch_size]
        # Pass individual id= params with retmode=xml (much more stable than json on NCBI elink)
        params: List[Tuple[str, str]] = [
            ("dbfrom", "pubmed"),
            ("db", target_db),
            ("linkname", linkname),
            ("retmode", "xml"),
        ]
        for pid in batch:
            params.append(("id", pid))
        try:
            r = http_req("GET", f"{EUTILS_BASE}/elink.fcgi", params=params, timeout=45)
            root = ET.fromstring(r.content)
        except Exception as exc:
            print(f"  [WARN] elink batch {i} failed ({exc}), retrying one-by-one fallback skipped", flush=True)
            continue
        for ls in root.findall(".//LinkSet"):
            id_el = ls.find("./IdList/Id")
            if id_el is None or not (id_el.text or "").strip():
                continue
            pmid = id_el.text.strip()
            for lsdb in ls.findall("./LinkSetDb"):
                dbto = _text(lsdb.find("DbTo"))
                if dbto == target_db:
                    for lk in lsdb.findall("./Link/Id"):
                        uid_s = _text(lk)
                        if uid_s and uid_s not in pmid_to_uids[pmid]:
                            pmid_to_uids[pmid].append(uid_s)
    total_links = sum(len(v) for v in pmid_to_uids.values())
    print(f"  -> Found {len(pmid_to_uids)} PMIDs linked to {total_links} {target_db} UIDs", flush=True)
    return dict(pmid_to_uids)


def resolve_gds_uids(uids: List[str]) -> Dict[str, Dict[str, Any]]:
    print(f"[3b/5] Resolving {len(uids)} GEO GDS UIDs via esummary...", flush=True)
    resolved: Dict[str, Dict[str, Any]] = {}
    batch_size = 200
    for i in range(0, len(uids), batch_size):
        batch = uids[i : i + batch_size]
        r = http_req(
            "POST",
            f"{EUTILS_BASE}/esummary.fcgi",
            data={"db": "gds", "id": ",".join(batch), "retmode": "json"},
            timeout=60,
        )
        js = r.json().get("result", {})
        for uid in batch:
            rec = js.get(str(uid))
            if not isinstance(rec, dict):
                continue
            acc = rec.get("accession", "")
            gse = rec.get("gse", "")
            if gse and not gse.startswith("GSE"):
                gse = f"GSE{gse}"
            final_acc = gse if gse.startswith("GSE") else acc
            resolved[str(uid)] = {
                "uid": str(uid),
                "accession": final_acc,
                "entrytype": rec.get("entrytype", ""),
                "title": rec.get("title", ""),
                "taxon": rec.get("taxon", ""),
                "gdsType": rec.get("gdstype", ""),
                "n_samples": rec.get("n_samples", 0),
                "pdat": rec.get("pdat", ""),
                "ftplink": rec.get("ftplink", ""),
                "bioproject": rec.get("bioproject", ""),
                "pubmedids": rec.get("pubmedids", []),
            }
    return resolved


def resolve_bioproject_uids(uids: List[str]) -> Dict[str, Dict[str, Any]]:
    print(f"[3c/5] Resolving {len(uids)} BioProject UIDs via esummary...", flush=True)
    resolved: Dict[str, Dict[str, Any]] = {}
    batch_size = 200
    for i in range(0, len(uids), batch_size):
        batch = uids[i : i + batch_size]
        r = http_req(
            "POST",
            f"{EUTILS_BASE}/esummary.fcgi",
            data={"db": "bioproject", "id": ",".join(batch), "retmode": "json"},
            timeout=60,
        )
        js = r.json().get("result", {})
        for uid in batch:
            rec = js.get(str(uid))
            if not isinstance(rec, dict):
                continue
            acc = rec.get("project_acc", "")
            resolved[str(uid)] = {
                "uid": str(uid),
                "accession": acc,
                "title": rec.get("project_title", ""),
                "organism": rec.get("organism_name", ""),
                "data_type": rec.get("project_data_type", ""),
                "registration_date": rec.get("registration_date", ""),
            }
    return resolved


def discover_pmc_sequencing_accessions(papers: Dict[str, Dict[str, Any]], max_pmc_fetch: int = 320) -> int:
    """Identify Jieqing PMC articles mentioning GEO/SRA/BioProject/GSA and parse their full-text XML."""
    pmcid_to_pmid = {
        p["pmcid"]: pmid
        for pmid, p in papers.items()
        if p.get("pmcid", "").startswith("PMC")
    }
    all_pmcids = sorted(pmcid_to_pmid.keys())
    print(f"[4/5] Screening {len(all_pmcids)} Jieqing PMC OA articles for GEO/SRA/BioProject/GSA mentions...", flush=True)

    matched_pmcids: List[str] = []
    batch_size = 100
    kw_filter = (
        '("Gene Expression Omnibus" OR "Sequence Read Archive" OR "GEO accession" '
        'OR "BioProject" OR "Genome Sequence Archive" OR "PRJNA" OR "RNA-seq" OR "scRNA-seq")'
    )
    for i in range(0, len(all_pmcids), batch_size):
        batch = all_pmcids[i : i + batch_size]
        id_clause = " OR ".join(f"{pc}[pmcid]" for pc in batch)
        term = f"({id_clause}) AND {kw_filter}"
        ids = esearch_ids("pmc", term, retmax=200)
        for num_id in ids:
            pc = f"PMC{num_id}" if not str(num_id).startswith("PMC") else str(num_id)
            if pc in pmcid_to_pmid:
                matched_pmcids.append(pc)

    # Deduplicate and prioritize:
    # 1) Papers NOT already linked via elink (highest chance of finding dead/embargoed/private or CRA/PRJNA!)
    # 2) Papers published <= 2026-06 (more than 6 months ago) mixed with recent papers
    matched_pmcids = list(dict.fromkeys(matched_pmcids))
    print(f"  -> Matched {len(matched_pmcids)} sequencing/GEO/SRA Jieqing PMC articles", flush=True)

    def _prio(pc: str) -> Tuple[int, str]:
        p = papers[pmcid_to_pmid[pc]]
        has_elink = 1 if any(a["source"].startswith("elink_") for a in p["accessions"]) else 0
        # Sort: unlinked first (0), then newer-to-older from 2024..2019 (active embargo window + matrix era)
        yr = p.get("pub_year", "2000")
        return (has_elink, -int(yr) if yr.isdigit() else 0)

    matched_pmcids.sort(key=_prio)
    to_fetch = matched_pmcids[:max_pmc_fetch]
    print(f"  -> Fetching full-text XML for top {len(to_fetch)} PMC articles (batch=20)...", flush=True)

    total_new_hits = 0
    fetch_batch = 20
    for i in range(0, len(to_fetch), fetch_batch):
        batch = to_fetch[i : i + fetch_batch]
        num_ids = [pc.replace("PMC", "") for pc in batch]
        try:
            r = http_req(
                "POST",
                f"{EUTILS_BASE}/efetch.fcgi",
                data={"db": "pmc", "id": ",".join(num_ids), "retmode": "xml"},
                timeout=90,
            )
            root = ET.fromstring(r.content)
        except Exception as exc:
            print(f"  [WARN] PMC efetch batch {i} failed: {exc}", flush=True)
            continue

        for article in root.findall(".//article"):
            # Locate PMCID
            pc_found = ""
            for aid in article.findall(".//article-meta/article-id"):
                if aid.attrib.get("pub-id-type") in ("pmc", "pmcid"):
                    val = _text(aid).strip()
                    pc_found = val if val.startswith("PMC") else f"PMC{val}"
                    break
            if not pc_found or pc_found not in pmcid_to_pmid:
                continue
            pmid = pmcid_to_pmid[pc_found]

            # Extract Data Availability / Notes / Methods / Body text separately
            da_chunks: List[str] = []
            for sec in article.findall(".//sec"):
                stitle = _text(sec.find("title")).lower()
                if any(k in stitle for k in ("data", "availab", "accession", "deposit", "resource", "code")):
                    da_chunks.append(_text(sec))
            for notes in article.findall(".//notes"):
                da_chunks.append(_text(notes))
            for fn in article.findall(".//fn-group"):
                da_chunks.append(_text(fn))

            da_text = " ".join(da_chunks)
            full_text = " ".join("".join(article.itertext()).split())

            # Collect hits from Data Availability first (higher priority) then full text
            existing_accs = {a["accession"] for a in papers[pmid]["accessions"]}
            da_hits = extract_accessions_with_context(da_text, "pmc_data_availability")
            for h in da_hits:
                if h["role"] == "AMBIGUOUS":
                    h["role"] = "DEPOSITED_LIKELY"  # In explicit Data Availability section
                if h["accession"] not in existing_accs:
                    papers[pmid]["accessions"].append(h)
                    existing_accs.add(h["accession"])
                    total_new_hits += 1

            body_hits = extract_accessions_with_context(full_text, "pmc_fulltext")
            for h in body_hits:
                if h["accession"] not in existing_accs:
                    papers[pmid]["accessions"].append(h)
                    existing_accs.add(h["accession"])
                    total_new_hits += 1

        if (i // fetch_batch) % 4 == 0:
            print(f"  -> Parsed {min(i + fetch_batch, len(to_fetch))}/{len(to_fetch)} PMC XMLs (new acc hits: {total_new_hits})", flush=True)

    return total_new_hits


def main() -> None:
    t0 = time.time()
    cache_papers = OUT_DIR / "pubmed_jieqing_papers_cache.json"
    if cache_papers.exists():
        print("[1-2/5] Loading cached strict Jieqing PubMed papers...", flush=True)
        papers = json.loads(cache_papers.read_text(encoding="utf-8"))
    else:
        raw_pmids, pmid_divisions = discover_jieqing_pmids()
        papers = fetch_pubmed_metadata(sorted(raw_pmids), pmid_divisions)
        cache_papers.write_text(json.dumps(papers, ensure_ascii=False), encoding="utf-8")
    strict_pmids_set = set(papers.keys())

    # Pre-filter PMIDs with PubMed link filters so elink ONLY hits positive PMIDs!
    all_grant_term = "(" + " OR ".join(f"{p}*[gr]" for p in (LIFESCI_PREFIXES + MED_PREFIXES)) + ")"
    gds_linked_raw = set(esearch_ids("pubmed", f"{all_grant_term} AND pubmed_gds[filter]", retmax=5000))
    bp_linked_raw = set(esearch_ids("pubmed", f"{all_grant_term} AND pubmed_bioproject[filter]", retmax=5000))
    gds_target_pmids = sorted(strict_pmids_set & gds_linked_raw)
    bp_target_pmids = sorted(strict_pmids_set & bp_linked_raw)
    print(f"[3/5] Pre-filtered positive link PMIDs -> pubmed_gds: {len(gds_target_pmids)} | pubmed_bioproject: {len(bp_target_pmids)}", flush=True)

    # Channel A: elink pubmed -> gds and pubmed -> bioproject
    pmid_to_gds = elink_pubmed_to_db(gds_target_pmids, "gds", "pubmed_gds") if gds_target_pmids else {}
    all_gds_uids = sorted({u for uids in pmid_to_gds.values() for u in uids})
    gds_info = resolve_gds_uids(all_gds_uids) if all_gds_uids else {}

    for pmid, uids in pmid_to_gds.items():
        existing = {a["accession"] for a in papers[pmid]["accessions"]}
        for uid in uids:
            info = gds_info.get(uid)
            if not info:
                continue
            acc = info.get("accession", "")
            if acc.startswith("GSE") and acc not in existing:
                papers[pmid]["accessions"].append(
                    {
                        "accession": acc,
                        "type": "GSE",
                        "source": "elink_pubmed_gds",
                        "role": "DEPOSITED_CONFIRMED_ELINK",
                        "context": f"NCBI elink pubmed_gds: {info.get('title', '')[:140]}",
                        "gds_summary": info,
                    }
                )
                existing.add(acc)
            bp = info.get("bioproject", "")
            if bp and bp.startswith("PRJ") and bp not in existing:
                papers[pmid]["accessions"].append(
                    {
                        "accession": bp,
                        "type": bp[:5],
                        "source": "elink_gds_bioproject",
                        "role": "DEPOSITED_CONFIRMED_ELINK",
                        "context": f"Linked BioProject of {acc}",
                    }
                )
                existing.add(bp)

    pmid_to_bp = elink_pubmed_to_db(bp_target_pmids, "bioproject", "pubmed_bioproject") if bp_target_pmids else {}
    all_bp_uids = sorted({u for uids in pmid_to_bp.values() for u in uids})
    bp_info = resolve_bioproject_uids(all_bp_uids) if all_bp_uids else {}

    for pmid, uids in pmid_to_bp.items():
        existing = {a["accession"] for a in papers[pmid]["accessions"]}
        for uid in uids:
            info = bp_info.get(uid)
            if not info:
                continue
            acc = info.get("accession", "")
            if acc and acc not in existing:
                atype = "PRJNA" if acc.startswith("PRJNA") else ("PRJEB" if acc.startswith("PRJEB") else "BIOPROJECT")
                papers[pmid]["accessions"].append(
                    {
                        "accession": acc,
                        "type": atype,
                        "source": "elink_pubmed_bioproject",
                        "role": "DEPOSITED_CONFIRMED_ELINK",
                        "context": f"NCBI elink pubmed_bioproject: {info.get('title', '')[:140]}",
                        "bioproject_summary": info,
                    }
                )
                existing.add(acc)

    # Channel C: PMC full-text XML regex extraction
    discover_pmc_sequencing_accessions(papers, max_pmc_fetch=320)

    # Aggregate unique accessions catalog
    print("[5/5] Aggregating unique GEO/SRA/BioProject/GSA accession catalog...", flush=True)
    accession_catalog: Dict[str, Dict[str, Any]] = {}
    papers_with_accs = 0
    for pmid, p in papers.items():
        if not p["accessions"]:
            continue
        papers_with_accs += 1
        for a in p["accessions"]:
            acc = a["accession"]
            if acc not in accession_catalog:
                accession_catalog[acc] = {
                    "accession": acc,
                    "type": a["type"],
                    "linked_papers": [],
                    "best_role": a["role"],
                    "sources": [],
                    "gds_summary": a.get("gds_summary"),
                    "bioproject_summary": a.get("bioproject_summary"),
                }
            entry = accession_catalog[acc]
            if a["source"] not in entry["sources"]:
                entry["sources"].append(a["source"])
            # Upgrade best_role precedence
            rank = {
                "DEPOSITED_CONFIRMED_ELINK": 4,
                "DEPOSITED_LIKELY": 3,
                "AMBIGUOUS": 2,
                "REANALYZED_LIKELY": 1,
            }
            if rank.get(a["role"], 0) > rank.get(entry["best_role"], 0):
                entry["best_role"] = a["role"]
            if a.get("gds_summary") and not entry.get("gds_summary"):
                entry["gds_summary"] = a["gds_summary"]
            if a.get("bioproject_summary") and not entry.get("bioproject_summary"):
                entry["bioproject_summary"] = a["bioproject_summary"]
            entry["linked_papers"].append(
                {
                    "pmid": pmid,
                    "pmcid": p["pmcid"],
                    "doi": p["doi"],
                    "title": p["title"],
                    "journal": p["journal"],
                    "pub_year": p["pub_year"],
                    "pub_date": p["pub_date"],
                    "jieqing_grants": p["jieqing_grants"],
                    "divisions": p["divisions"],
                    "pi_last_author": p["pi_last_author"],
                    "corresponding_emails": p["corresponding_emails"],
                    "source": a["source"],
                    "role": a["role"],
                    "context": a["context"],
                }
            )

    by_type = defaultdict(int)
    by_type_deposited = defaultdict(int)
    for acc, rec in accession_catalog.items():
        by_type[rec["type"]] += 1
        if rec["best_role"] in ("DEPOSITED_CONFIRMED_ELINK", "DEPOSITED_LIKELY"):
            by_type_deposited[rec["type"]] += 1

    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_strict_jieqing_papers": len(papers),
        "papers_with_omics_accessions": papers_with_accs,
        "unique_accessions_total": len(accession_catalog),
        "unique_accessions_by_type": dict(by_type),
        "unique_deposited_likely_by_type": dict(by_type_deposited),
    }

    out_catalog = OUT_DIR / "jieqing_geo_sra_catalog.json"
    out_catalog.write_text(
        json.dumps(
            {
                "summary": summary,
                "accessions": accession_catalog,
                "papers_with_accessions": {k: v for k, v in papers.items() if v["accessions"]},
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    print("\n=== STAGE 1 SUMMARY ===", flush=True)
    print(json.dumps(summary, indent=2, ensure_ascii=False), flush=True)
    print(f"Saved catalog to {out_catalog}", flush=True)


if __name__ == "__main__":
    main()

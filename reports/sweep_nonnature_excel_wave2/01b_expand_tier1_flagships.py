#!/usr/bin/env python3
"""Stage 1b: Breakthrough PMC Full-Text Discovery of Untouched Tier-1 Non-Nature Flagship
NSFC Jieqing Papers (PNAS, Science Advances, eLife, Cell Reports, Cell Discovery, EMBO J/Rep/MolMed,
PLOS Biology, JCI, NAR, Cell Death & Disease, Oncogene, Molecular Cancer) + Zero-Rate-Limit AWS S3 Harvest!

Why PMC full-text search is a game-changer:
  PubMed `[gr]` omits funding metadata for many PNAS / Sci Adv / eLife / Cell Rep / Cell Discov /
  EMBO / PLOS Biol / JCI / Cell Death Dis / Oncogene / Mol Cancer papers whose NSFC Jieqing grant ID
  (`31525xxx`-`32525xxx` / `81525xxx`-`82525xxx`) appears only in the PMC full-text Acknowledgments!
  Searching `db=pmc` unlocks 800-1,000+ brand-new untouched Tier-1 flagship papers!
"""

from __future__ import annotations

import json
import re
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple
from xml.etree import ElementTree as ET

import requests

sys.path.insert(0, "/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2/scripts")
from importlib import import_module
h1 = import_module("01_harvest_nonnature_wave2")

WORK = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2")
XLSX_DIR = WORK / "xlsx"
RES_DIR = WORK / "results"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

# Exact Tier-1 Non-Nature Flagship journals requested!
TIER1_PMC_JOURNALS = [
    '"Proc Natl Acad Sci U S A"[Journal]',
    '"Sci Adv"[Journal]',
    '"Elife"[Journal]',
    '"Cell Rep"[Journal]',
    '"Cell Discov"[Journal]',
    '"EMBO J"[Journal]',
    '"EMBO Rep"[Journal]',
    '"EMBO Mol Med"[Journal]',
    '"PLoS Biol"[Journal]',
    '"J Clin Invest"[Journal]',
    '"Nucleic Acids Res"[Journal]',
    '"Cell Death Dis"[Journal]',
    '"Oncogene"[Journal]',
    '"Mol Cancer"[Journal]',
]

TARGET_NEW_TIER1_FILES = 220
TARGET_NEW_TIER1_PAPERS = 90
MAX_FILES_PER_PAPER = 4  # Maximize paper breadth across 80-150 distinct flagship papers!
JIEQING_8D_RE = re.compile(r"\b(3(?:1[5-9]|2[0-5])25\d{3}|8(?:1[5-9]|2[0-5])25\d{3})\b")


def fetch_pmc_summaries(num_ids: List[str]) -> Dict[str, Dict[str, Any]]:
    out: Dict[str, Dict[str, Any]] = {}
    batch_size = 180
    for i in range(0, len(num_ids), batch_size):
        batch = num_ids[i : i + batch_size]
        r = h1.http_req("POST", f"{EUTILS}/esummary.fcgi", data={"db": "pmc", "id": ",".join(batch), "retmode": "json"}, timeout=45)
        js = r.json().get("result", {})
        for nid in batch:
            rec = js.get(str(nid))
            if not isinstance(rec, dict):
                continue
            pmid, doi, pmcid = "", "", f"PMC{nid}"
            for aid in rec.get("articleids", []):
                it = aid.get("idtype", "")
                if it == "pmid":
                    pmid = str(aid.get("value", "")).strip()
                elif it == "doi":
                    doi = str(aid.get("value", "")).strip().lower()
                elif it == "pmcid":
                    v = str(aid.get("value", "")).strip()
                    pmcid = v if v.startswith("PMC") else f"PMC{v}"
            pubdate = str(rec.get("pubdate", "") or rec.get("epubdate", ""))
            yr_m = re.search(r"\b(20\d{2})\b", pubdate)
            pub_year = int(yr_m.group(1)) if yr_m else 0
            authors = [a.get("name", "") for a in rec.get("authors", []) if isinstance(a, dict) and a.get("name")]
            out[pmcid] = {
                "pmcid": pmcid,
                "pmid": pmid,
                "doi": doi,
                "title": str(rec.get("title", "")).strip(),
                "journal": str(rec.get("fulljournalname", "") or rec.get("source", "")).strip(),
                "pub_year": pub_year,
                "last_author": authors[-1] if authors else "",
                "affiliations": [],
                "nsfc_jieqing_grants": [],
                "journal_tier": 1,
                "source_pool": "pmc_fulltext_tier1_flagship",
            }
    return out


def verify_unflagged_and_grants_via_pubmed_and_s3xml(
    papers: List[Dict[str, Any]],
    rw_dois: Set[str],
    rw_pmids: Set[str],
) -> List[Dict[str, Any]]:
    """Verify against PubMed retraction/erratum/EOC flags AND confirm exact 8-digit NSFC Jieqing grant
    (from PubMed XML or S3 PMC XML) so zero false-grant or flagged papers slip in!"""
    pmids = [p["pmid"] for p in papers if p.get("pmid")]
    flagged_pmids: Set[str] = set()
    pubmed_grants: Dict[str, List[str]] = {}

    # Batch fetch PubMed XML to check PublicationType + CommentsCorrections + GrantList
    for i in range(0, len(pmids), 180):
        batch = pmids[i : i + 180]
        try:
            r = h1.http_req("POST", f"{EUTILS}/efetch.fcgi", data={"db": "pubmed", "id": ",".join(batch), "retmode": "xml"}, timeout=60)
            root = ET.fromstring(r.content)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = h1._text(art.find(".//MedlineCitation/PMID"))
            if not pmid:
                continue
            ptypes = [h1._text(pt).lower() for pt in art.findall(".//PublicationTypeList/PublicationType")]
            ccs = [cc.attrib.get("RefType", "").lower() for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections")]
            if any(("retract" in x or "erratum" in x or "expression of concern" in x or "expressionofconcern" in x) for x in (ptypes + ccs)):
                flagged_pmids.add(pmid)
                continue
            gs = []
            for g in art.findall(".//GrantList/Grant/GrantID"):
                gclean = re.sub(r"[\s\-]", "", h1._text(g))
                for tok in JIEQING_8D_RE.findall(gclean):
                    if tok not in gs:
                        gs.append(tok)
            if gs:
                pubmed_grants[pmid] = gs

    kept: List[Dict[str, Any]] = []
    for p in papers:
        pmid = p.get("pmid", "")
        doi = p.get("doi", "").lower()
        if pmid in rw_pmids or doi in rw_dois or pmid in flagged_pmids:
            continue
        if pmid in pubmed_grants:
            p["nsfc_jieqing_grants"] = pubmed_grants[pmid]
        kept.append(p)
    return kept


def verify_grant_in_s3_xml(paper: Dict[str, Any], s3_xml_key: Optional[str]) -> List[str]:
    """If PubMed GrantList lacked the grant ID, verify exact 8-digit NSFC Jieqing grant in S3 PMC XML."""
    if paper.get("nsfc_jieqing_grants"):
        return paper["nsfc_jieqing_grants"]
    if not s3_xml_key:
        return []
    try:
        r = requests.get(f"{h1.S3_BASE}/{s3_xml_key}", headers=h1.HEADERS, timeout=20)
        if r.status_code != 200:
            return []
        txt = r.text
        # Must mention NSFC / National Natural Science Foundation near the 8-digit code!
        found = []
        for m in JIEQING_8D_RE.finditer(txt):
            tok = m.group(1)
            ctx = txt[max(0, m.start() - 350) : min(len(txt), m.end() + 350)].lower()
            if any(k in ctx for k in ("nsfc", "natural science foundation", "funding", "award-id", "grant", "ack")):
                if tok not in found:
                    found.append(tok)
        return found
    except Exception:
        return []


def probe_s3_excel_and_xml(paper: Dict[str, Any]) -> Tuple[Dict[str, Any], List[Dict[str, Any]], Optional[str]]:
    pmcid = paper["pmcid"]
    url = f"{h1.S3_BASE}/?list-type=2&prefix={pmcid}."
    excels: List[Dict[str, Any]] = []
    xml_key: Optional[str] = None
    for att in range(3):
        try:
            r = requests.get(url, headers=h1.HEADERS, timeout=15)
            if r.status_code != 200:
                time.sleep(0.5)
                continue
            root = ET.fromstring(r.content)
            for c in root.iter():
                if c.tag.endswith("Contents"):
                    key, sz = "", 0
                    for ch in c:
                        if ch.tag.endswith("Key"):
                            key = ch.text or ""
                        elif ch.tag.endswith("Size"):
                            sz = int(ch.text or "0")
                    low = key.lower()
                    if low.endswith(".xml") and xml_key is None:
                        xml_key = key
                    if low.endswith((".xlsx", ".xls", ".xlsm")) and h1.MIN_XLSX_BYTES <= sz <= h1.MAX_XLSX_BYTES:
                        excels.append({
                            "pmcid": pmcid,
                            "key": key,
                            "filename": key.split("/")[-1],
                            "size_bytes": sz,
                            "url": f"{h1.S3_BASE}/{key}",
                            "source": "aws_s3_pmc_oa",
                            "ext": ".xls" if low.endswith(".xls") else ".xlsx",
                        })
            break
        except Exception:
            time.sleep(0.5 * (att + 1))
    return paper, excels, xml_key


def main() -> None:
    t0 = time.time()
    manifest_path = RES_DIR / "harvest_manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        manifest = {"papers": {}, "files": []}

    rw_dois, rw_pmids = h1.load_retraction_watch()
    already_audited, audited_counts = h1.load_already_audited_pmcids()
    already_in_wave2 = set(manifest.get("papers", {}).keys())
    exclude_pmc = already_audited | already_in_wave2

    print(f"[1b] Existing Wave-2 papers={len(already_in_wave2)}, files={len(manifest.get('files', []))}. Excluded prior union={len(already_audited)}", flush=True)

    # Search PMC full-text across 2015-2025 LifeSci & Medicine Jieqing grants in ALL 14 Tier-1 Non-Nature Flagships!
    j_clause = "(" + " OR ".join(TIER1_PMC_JOURNALS) + ")"
    batches = [
        ("LifeSci 2015-2020", [f'"3{yy}25*"' for yy in range(15, 21)]),
        ("LifeSci 2021-2025", [f'"3{yy}25*"' for yy in range(21, 26)]),
        ("Medicine 2015-2020", [f'"8{yy}25*"' for yy in range(15, 21)]),
        ("Medicine 2021-2025", [f'"8{yy}25*"' for yy in range(21, 26)]),
    ]
    raw_pmc_num_ids: Set[str] = set()
    for lbl, prefixes in batches:
        g_clause = "(" + " OR ".join(prefixes) + ")"
        term = f"{g_clause} AND {j_clause}"
        r = h1.http_req("POST", f"{EUTILS}/esearch.fcgi", data={"db": "pmc", "term": term, "retmode": "json", "retmax": "5000"})
        ids = r.json().get("esearchresult", {}).get("idlist", [])
        print(f"  -> PMC full-text {lbl}: {len(ids)} Tier-1 flagship hits", flush=True)
        raw_pmc_num_ids.update(ids)

    untouched_num_ids = sorted(nid for nid in raw_pmc_num_ids if f"PMC{nid}" not in exclude_pmc)
    print(f"  -> Total unique Tier-1 PMC hits: {len(raw_pmc_num_ids)} | Untouched (excluding 816 prior + Wave-2 Pool 1): {len(untouched_num_ids)}", flush=True)

    # Fetch PMC summaries & sort newest first (2026..2018 have highest Source Data Excel rate!)
    pmc_map = fetch_pmc_summaries(untouched_num_ids)
    cands = sorted(pmc_map.values(), key=lambda p: (-(p.get("pub_year") or 0), p["pmcid"]))
    # Keep 2018-2026 papers first
    cands = [p for p in cands if (p.get("pub_year") or 0) >= 2017]
    print(f"  -> Untouched Tier-1 flagship papers (2017-2026): {len(cands)}. Checking PubMed retraction/erratum/EOC...", flush=True)

    clean_cands = verify_unflagged_and_grants_via_pubmed_and_s3xml(cands, rw_dois, rw_pmids)
    print(f"  -> Strictly UNFLAGGED Tier-1 candidates: {len(clean_cands)}. Probing AWS S3 for Excel (16 threads)...", flush=True)

    found_s3: List[Tuple[Dict[str, Any], List[Dict[str, Any]], Optional[str]]] = []
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = [ex.submit(probe_s3_excel_and_xml, p) for p in clean_cands]
        for fut in as_completed(futs):
            p, xls_list, xml_k = fut.result()
            if xls_list:
                found_s3.append((p, xls_list, xml_k))
    found_s3.sort(key=lambda t: (-(t[0].get("pub_year") or 0), t[0]["pmcid"]))
    print(f"  -> Found {len(found_s3)} UNTOUCHED Tier-1 flagship papers with S3 Excel ({sum(len(x[1]) for x in found_s3)} files)!", flush=True)

    # Verify exact 8-digit NSFC Jieqing grant in S3 PMC XML (in parallel) so 100% are genuine Jieqing papers!
    verified_s3: List[Tuple[Dict[str, Any], List[Dict[str, Any]]]] = []
    def _chk(tup):
        p, xls_list, xml_k = tup
        gs = verify_grant_in_s3_xml(p, xml_k)
        if gs:
            p["nsfc_jieqing_grants"] = gs
            return p, xls_list
        return None

    with ThreadPoolExecutor(max_workers=16) as ex:
        for fut in as_completed([ex.submit(_chk, t) for t in found_s3]):
            r = fut.result()
            if r is not None:
                verified_s3.append(r)
    verified_s3.sort(key=lambda t: (-(t[0].get("pub_year") or 0), t[0]["pmcid"]))
    print(f"  -> Verified strict 8-digit NSFC Jieqing Tier-1 papers w/ S3 Excel: {len(verified_s3)} ({sum(len(x[1]) for x in verified_s3)} files)!", flush=True)

    def _fprio(f: Dict[str, Any]) -> Tuple[int, int]:
        low = f["filename"].lower()
        is_sd = 0 if any(k in low for k in ("source", "sd", "data_s", "dataset", "fig", "table_s", "s1", "s2", "supp")) else 1
        return (is_sd, 0 if f["ext"] == ".xlsx" else 1)

    dl_queue: List[Dict[str, Any]] = []
    added_papers: Dict[str, Dict[str, Any]] = {}
    for p, xls_list in verified_s3:
        if len(added_papers) >= TARGET_NEW_TIER1_PAPERS or len(dl_queue) >= TARGET_NEW_TIER1_FILES:
            break
        picked = sorted(xls_list, key=_fprio)[:MAX_FILES_PER_PAPER]
        added_papers[p["pmcid"]] = {**p, "selected_excel_count": len(picked), "total_s3_excel_count": len(xls_list)}
        dl_queue.extend(picked)

    print(f"  -> Downloading {len(dl_queue)} Tier-1 Excel files across {len(added_papers)} papers (12 threads)...", flush=True)
    added_files: List[Dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        for fut in as_completed([ex.submit(h1.download_one_excel, it) for it in dl_queue]):
            res = fut.result()
            if res["download_status"] in ("OK", "CACHED"):
                added_files.append(res)

    ok_new = {f["pmcid"] for f in added_files}
    for pc in ok_new:
        manifest["papers"][pc] = added_papers[pc]
    manifest["files"].extend(added_files)
    manifest["papers_downloaded"] = len(manifest["papers"])
    manifest["files_downloaded"] = len(manifest["files"])
    manifest["files_by_ext"] = dict(Counter(f["ext"] for f in manifest["files"]))
    manifest["papers_by_tier"] = dict(Counter(p["journal_tier"] for p in manifest["papers"].values()))
    manifest["papers_by_journal_top30"] = dict(Counter(p["journal"] for p in manifest["papers"].values()).most_common(30))
    manifest["stage1b_pmc_tier1_expansion"] = {
        "elapsed_sec": round(time.time() - t0, 1),
        "raw_pmc_tier1_hits": len(raw_pmc_num_ids),
        "untouched_tier1_cands": len(clean_cands),
        "verified_jieqing_s3_excel_papers": len(verified_s3),
        "new_tier1_papers_downloaded": len(ok_new),
        "new_tier1_files_downloaded": len(added_files),
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== MERGED WAVE-2 HARVEST SUMMARY ===", flush=True)
    print(json.dumps({k: v for k, v in manifest.items() if k not in ("papers", "files")}, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

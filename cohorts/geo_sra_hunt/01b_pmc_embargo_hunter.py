#!/usr/bin/env python3
"""Stage 1b: Targeted PMC Full-Text XML Extraction on Unlinked Sequencing Jieqing Papers.

Why this matters: NCBI `elink pubmed_gds` ONLY indexes PUBLIC GEO series.
To catch still-private/embargoed (>6 mo overdue) or non-existent/404 GEO/SRA accessions,
we pull PMC full-text XML for Jieqing papers published >= 6 months ago that mention
transcriptomics/sequencing in title/journal/grant set AND have NO elink GSE yet, then
merge extracted Data Availability accessions into `jieqing_geo_sra_catalog.json`.
"""

from __future__ import annotations

import json
import re
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set
from xml.etree import ElementTree as ET

import requests

META_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/metadata")
EUTILS_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "JieqingGeoSraAudit/1.0 (scientific-integrity-research)"}

SESSION = requests.Session()
SESSION.headers.update(HEADERS)

SEQ_TITLE_RE = re.compile(
    r"(?:rna-?seq|transcriptom|scrna|single[- ]cell|spatial|chip-?seq|atac-?seq|"
    r"epigenom|methylom|chromatin|sequenc|multi-?omic|atlas|landscape|profiling|"
    r"expression|metagenom|microbiom|genome|genomic|regul|enhancer|splicing|m6a)",
    re.I,
)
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
    r"have\s+been\s+deposited|were\s+deposited|are\s+available|data\s+availability)",
    re.I,
)
REANALYSIS_NEG_RE = re.compile(
    r"(downloaded\s+from|obtained\s+from|retrieved\s+from|previously\s+published|"
    r"publicly\s+available\s+(?:dataset|cohort|data\s+from)|validation\s+cohort|"
    r"re-?analy[sz]ed|from\s+a\s+previous\s+study|tcga)",
    re.I,
)


def _text(el: Any) -> str:
    if el is None:
        return ""
    return " ".join("".join(el.itertext()).split())


def post_efetch_pmc(num_ids: List[str], max_retries: int = 8) -> bytes:
    global SESSION
    for attempt in range(max_retries):
        time.sleep(0.55 if attempt == 0 else min(5.0, 1.0 + attempt * 0.8))
        try:
            r = SESSION.post(
                f"{EUTILS_BASE}/efetch.fcgi",
                data={"db": "pmc", "id": ",".join(num_ids), "retmode": "xml"},
                timeout=60,
            )
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(2.0 * (attempt + 1))
                continue
            r.raise_for_status()
            return r.content
        except Exception as exc:
            SESSION = requests.Session()
            SESSION.headers.update(HEADERS)
            if attempt == max_retries - 1:
                raise
    raise RuntimeError("PMC efetch failed")


def extract_hits(text: str, source_tag: str, default_deposit: bool = False) -> List[Dict[str, Any]]:
    hits: Dict[str, Dict[str, Any]] = {}
    for acc_type, pat in ACC_PATTERNS.items():
        for m in pat.finditer(text):
            acc = m.group(1).upper()
            start = max(0, m.start() - 160)
            end = min(len(text), m.end() + 160)
            ctx = " ".join(text[start:end].split())
            is_pos = bool(DEPOSIT_POS_RE.search(ctx))
            is_neg = bool(REANALYSIS_NEG_RE.search(ctx))
            if is_pos and not is_neg:
                role = "DEPOSITED_LIKELY"
            elif is_neg and not is_pos:
                role = "REANALYZED_LIKELY"
            elif default_deposit and not is_neg:
                role = "DEPOSITED_LIKELY"
            else:
                role = "AMBIGUOUS"
            if acc not in hits or (hits[acc]["role"] != "DEPOSITED_LIKELY" and role == "DEPOSITED_LIKELY"):
                hits[acc] = {
                    "accession": acc,
                    "type": acc_type,
                    "source": source_tag,
                    "role": role,
                    "context": ctx,
                }
    return list(hits.values())


def main() -> None:
    t0 = time.time()
    papers_cache = json.loads((META_DIR / "pubmed_jieqing_papers_cache.json").read_text(encoding="utf-8"))
    catalog = json.loads((META_DIR / "jieqing_geo_sra_catalog.json").read_text(encoding="utf-8"))
    existing_papers_with_acc = set(catalog["papers_with_accessions"].keys())

    # Select unlinked PMC articles (published 2019-2025, >= 6 months ago) with sequencing/omics keywords in title!
    cands = []
    for pmid, p in papers_cache.items():
        pc = p.get("pmcid", "")
        if not pc.startswith("PMC"):
            continue
        if pmid in existing_papers_with_acc:
            continue  # Already has elink/abstract accessions
        yr = int(p["pub_year"]) if str(p.get("pub_year", "")).isdigit() else 0
        if yr < 2019 or yr > 2025:
            continue
        if SEQ_TITLE_RE.search(p.get("title", "")):
            cands.append((yr, pmid, pc))

    # Sort recent-to-older (2025..2019) so we catch overdue embargoes from 2023-2025 AND older broken IDs!
    cands.sort(key=lambda x: (-x[0], x[1]))
    target = cands[:210]
    print(f"[Stage 1b] Found {len(cands)} unlinked sequencing-titled Jieqing PMC papers (2019-2025). Fetching top {len(target)} XMLs...", flush=True)

    pmcid_to_pmid = {pc: pmid for _, pmid, pc in target}
    new_accessions_added = 0
    new_papers_with_acc = 0
    batch_size = 15

    for i in range(0, len(target), batch_size):
        batch = target[i : i + batch_size]
        num_ids = [pc.replace("PMC", "") for _, _, pc in batch]
        try:
            raw_xml = post_efetch_pmc(num_ids)
            root = ET.fromstring(raw_xml)
        except Exception as exc:
            print(f"  [WARN] batch {i} error: {exc}", flush=True)
            continue

        for article in root.findall(".//article"):
            pc_found = ""
            for aid in article.findall(".//article-meta/article-id"):
                if aid.attrib.get("pub-id-type") in ("pmc", "pmcid"):
                    v = _text(aid).strip()
                    pc_found = v if v.startswith("PMC") else f"PMC{v}"
                    break
            if not pc_found or pc_found not in pmcid_to_pmid:
                continue
            pmid = pmcid_to_pmid[pc_found]
            p = papers_cache[pmid]

            # Extract Data Availability / Notes / Footnotes
            da_chunks = []
            for sec in article.findall(".//sec"):
                st = _text(sec.find("title")).lower()
                if any(k in st for k in ("data", "availab", "accession", "deposit", "resource", "code")):
                    da_chunks.append(_text(sec))
            for notes in article.findall(".//notes"):
                da_chunks.append(_text(notes))
            for fn in article.findall(".//fn-group"):
                da_chunks.append(_text(fn))
            da_text = " ".join(da_chunks)
            full_text = " ".join("".join(article.itertext()).split())

            hits_by_acc: Dict[str, Dict[str, Any]] = {}
            for h in extract_hits(da_text, "pmc_data_availability", default_deposit=True):
                hits_by_acc[h["accession"]] = h
            for h in extract_hits(full_text, "pmc_fulltext", default_deposit=False):
                if h["accession"] not in hits_by_acc:
                    hits_by_acc[h["accession"]] = h

            if not hits_by_acc:
                continue

            new_papers_with_acc += 1
            p_copy = dict(p)
            p_copy["accessions"] = list(hits_by_acc.values())
            catalog["papers_with_accessions"][pmid] = p_copy

            rank = {
                "DEPOSITED_CONFIRMED_ELINK": 4,
                "DEPOSITED_LIKELY": 3,
                "AMBIGUOUS": 2,
                "REANALYZED_LIKELY": 1,
            }
            for acc, a in hits_by_acc.items():
                if acc not in catalog["accessions"]:
                    catalog["accessions"][acc] = {
                        "accession": acc,
                        "type": a["type"],
                        "linked_papers": [],
                        "best_role": a["role"],
                        "sources": [a["source"]],
                        "gds_summary": None,
                        "bioproject_summary": None,
                    }
                    new_accessions_added += 1
                entry = catalog["accessions"][acc]
                if a["source"] not in entry["sources"]:
                    entry["sources"].append(a["source"])
                if rank.get(a["role"], 0) > rank.get(entry["best_role"], 0):
                    entry["best_role"] = a["role"]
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
        if (i // batch_size) % 3 == 0:
            print(
                f"  -> Parsed {min(i + batch_size, len(target))}/{len(target)} PMC XMLs | "
                f"new papers w/ acc: {new_papers_with_acc} | new unique accs: {new_accessions_added}",
                flush=True,
            )

    # Recompute summary
    by_type = defaultdict(int)
    by_type_dep = defaultdict(int)
    by_pmc_only = defaultdict(int)
    for acc, rec in catalog["accessions"].items():
        by_type[rec["type"]] += 1
        if rec["best_role"] in ("DEPOSITED_CONFIRMED_ELINK", "DEPOSITED_LIKELY"):
            by_type_dep[rec["type"]] += 1
        if not any(s.startswith("elink_") for s in rec["sources"]):
            by_pmc_only[rec["type"]] += 1

    catalog["summary"]["stage1b_pmc_elapsed_sec"] = round(time.time() - t0, 1)
    catalog["summary"]["stage1b_pmc_xmls_fetched"] = len(target)
    catalog["summary"]["stage1b_new_papers_with_accessions"] = new_papers_with_acc
    catalog["summary"]["stage1b_new_unique_accessions"] = new_accessions_added
    catalog["summary"]["papers_with_omics_accessions"] = len(catalog["papers_with_accessions"])
    catalog["summary"]["unique_accessions_total"] = len(catalog["accessions"])
    catalog["summary"]["unique_accessions_by_type"] = dict(by_type)
    catalog["summary"]["unique_deposited_likely_by_type"] = dict(by_type_dep)
    catalog["summary"]["unlinked_pmc_only_accessions_by_type"] = dict(by_pmc_only)

    out_path = META_DIR / "jieqing_geo_sra_catalog.json"
    out_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== STAGE 1b MERGED SUMMARY ===", flush=True)
    print(json.dumps(catalog["summary"], indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

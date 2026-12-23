#!/usr/bin/env python3
"""
Arm 2 Discovery: 4 Unaudited Agricultural/Life-Science Universities Ring-3 Baselines
FAFU (Fujian Agriculture and Forestry University)
YZU  (Yangzhou University)
SDAU (Shandong Agricultural University)
AHAU (Anhui Agricultural University)

Strict Ring-3 rules:
- 2022-2026 OA papers (PMC open access)
- Primary LAST/CORRESPONDING author affiliated with target university
- 1 paper per DISTINCT primary-last PI (target 20 distinct PIs per uni, prioritizing
  Source Data Excel-rich journals so we get high Excel workbook denominators)
- Zero overlap with exclusion.json (PMID/PMCID/DOI)
"""
import json
import re
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import requests

WORKDIR = Path.home() / "audit_C155"
EXCL_PATH = WORKDIR / "exclusion.json"
OUT_PATH = WORKDIR / "arm2_candidates.json"

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}

UNIS = [
    {
        "id": "FAFU",
        "name_zh": "福建农林大学",
        "name_en": "Fujian Agriculture and Forestry University",
        "query_aff": '"Fujian Agriculture and Forestry University"',
        "aff_match": ["fujian agriculture and forestry university", "fujian agriculture & forestry university"],
    },
    {
        "id": "YZU",
        "name_zh": "扬州大学",
        "name_en": "Yangzhou University",
        "query_aff": '"Yangzhou University"',
        "aff_match": ["yangzhou university"],
    },
    {
        "id": "SDAU",
        "name_zh": "山东农业大学",
        "name_en": "Shandong Agricultural University",
        "query_aff": '"Shandong Agricultural University"',
        "aff_match": ["shandong agricultural university"],
    },
    {
        "id": "AHAU",
        "name_zh": "安徽农业大学",
        "name_en": "Anhui Agricultural University",
        "query_aff": '"Anhui Agricultural University"',
        "aff_match": ["anhui agricultural university"],
    },
]

# Source-data-Excel-rich OA journals first, then general OA
EXCEL_RICH_JOURNALS = (
    '("Nature communications"[Journal] OR "Communications biology"[Journal] OR '
    '"Nature plants"[Journal] OR "Nature food"[Journal] OR "Nature microbiology"[Journal] OR '
    '"Nature genetics"[Journal] OR "Horticulture research"[Journal] OR '
    '"Scientific reports"[Journal] OR "PLoS biology"[Journal] OR "PLoS genetics"[Journal] OR '
    '"eLife"[Journal] OR "Science advances"[Journal] OR "Cell discovery"[Journal] OR '
    '"Molecular horticulture"[Journal] OR "Cell reports"[Journal] OR '
    '"Plant communications"[Journal] OR "Plant biotechnology journal"[Journal] OR '
    '"Journal of integrative plant biology"[Journal] OR "New phytologist"[Journal] OR '
    '"Plant physiology"[Journal] OR "BMC biology"[Journal] OR "BMC genomics"[Journal] OR '
    '"BMC plant biology"[Journal])'
)

EXCL = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
EXCL_PMIDS = set(EXCL["pmids"])
EXCL_PMCIDS = set(EXCL["pmcids"])
EXCL_DOIS = set(EXCL["dois"])

def norm_doi(s):
    s = (s or "").strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s

def norm_name(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^a-z\s-]", " ", s.lower())
    s = re.sub(r"\s+", " ", s).strip()
    return s

def epmc_search(query, page_size=100, cursor="*"):
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    params = {
        "query": query,
        "format": "json",
        "pageSize": page_size,
        "resultType": "core",
        "cursorMark": cursor,
    }
    for attempt in range(3):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=25)
            if r.status_code == 200:
                return r.json()
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return {}

def check_last_author_aff(rec, aff_patterns):
    """Verify the LAST author has affiliation matching target university."""
    author_list = rec.get("authorList", {}).get("author", [])
    if not author_list:
        return False, "", ""
    last = author_list[-1]
    full_name = last.get("fullName") or f"{last.get('firstName', '')} {last.get('lastName', '')}".strip()
    # Check authorAffiliationDetailsList first, else affiliation string
    aff_texts = []
    aff_details = last.get("authorAffiliationDetailsList", {}).get("authorAffiliation", [])
    if isinstance(aff_details, list):
        for a in aff_details:
            if isinstance(a, dict) and a.get("affiliation"):
                aff_texts.append(a["affiliation"])
    if last.get("affiliation"):
        aff_texts.append(last["affiliation"])
    aff_joined = " | ".join(aff_texts).lower()
    if not aff_joined:
        return False, full_name, ""
    matched = any(p in aff_joined for p in aff_patterns)
    # Exclude obvious false match where affiliation is unrelated
    if not matched:
        return False, full_name, aff_joined[:200]
    return True, full_name, aff_texts[0][:220] if aff_texts else ""

def discover_uni(uni, target_n=22):
    uid = uni["id"]
    aff_q = uni["query_aff"]
    aff_pats = uni["aff_match"]

    # Query 1: Excel-rich journals (2022-2026, OPEN_ACCESS)
    q1 = f'AFF:{aff_q} AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:y AND IN_PMC:y AND (JOURNAL:"Nature communications" OR JOURNAL:"Communications biology" OR JOURNAL:"Horticulture research" OR JOURNAL:"Scientific reports" OR JOURNAL:"Nature plants" OR JOURNAL:"Nature food" OR JOURNAL:"PLoS biology" OR JOURNAL:"PLoS genetics" OR JOURNAL:"eLife" OR JOURNAL:"Science advances" OR JOURNAL:"Cell discovery" OR JOURNAL:"Molecular horticulture" OR JOURNAL:"BMC biology" OR JOURNAL:"BMC plant biology" OR JOURNAL:"BMC genomics" OR JOURNAL:"Plant communications" OR JOURNAL:"Nature genetics" OR JOURNAL:"Nature microbiology")'
    # Query 2: broader Nature/Springer/BMC/PLOS/eLife OA if needed
    q2 = f'AFF:{aff_q} AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:y AND IN_PMC:y'

    seen_pi = set()
    seen_pmid = set()
    selected = []
    stats = {"q1_raw": 0, "q2_raw": 0, "excluded_overlap": 0, "failed_last_aff": 0, "dup_pi": 0, "no_retraction_pass": 0}

    for qname, q, max_pages in [("q1", q1, 3), ("q2", q2, 2)]:
        if len(selected) >= target_n:
            break
        cursor = "*"
        for page in range(max_pages):
            if len(selected) >= target_n:
                break
            data = epmc_search(q, page_size=100, cursor=cursor)
            results = data.get("resultList", {}).get("result", [])
            if not results:
                break
            stats[f"{qname}_raw"] += len(results)
            for rec in results:
                if len(selected) >= target_n:
                    break
                pmid = str(rec.get("pmid") or "").strip()
                pmcid = str(rec.get("pmcid") or "").strip().upper()
                doi = norm_doi(rec.get("doi") or "")
                pub_type = str(rec.get("pubTypeList", {}).get("pubType", "")).lower()
                title = rec.get("title") or ""
                if "retraction" in pub_type or "retracted" in title.lower() or "erratum" in pub_type or "corrigendum" in pub_type or "correction" in title.lower():
                    continue
                if not pmid or not pmcid or not doi:
                    continue
                if pmid in seen_pmid:
                    continue
                if pmid in EXCL_PMIDS or pmcid in EXCL_PMCIDS or doi in EXCL_DOIS:
                    stats["excluded_overlap"] += 1
                    continue
                ok_aff, last_name, last_aff = check_last_author_aff(rec, aff_pats)
                if not ok_aff:
                    stats["failed_last_aff"] += 1
                    continue
                pi_key = norm_name(last_name)
                if not pi_key or len(pi_key) < 4:
                    continue
                # Strict Ring-3: 1 paper per distinct primary-last PI
                if pi_key in seen_pi:
                    stats["dup_pi"] += 1
                    continue
                seen_pi.add(pi_key)
                seen_pmid.add(pmid)
                selected.append({
                    "uni_id": uid,
                    "uni_name_zh": uni["name_zh"],
                    "uni_name_en": uni["name_en"],
                    "pmid": pmid,
                    "pmcid": pmcid,
                    "doi": doi,
                    "year": str(rec.get("pubYear") or ""),
                    "journal": rec.get("journalTitle") or rec.get("journalInfo", {}).get("journal", {}).get("title", ""),
                    "title": title,
                    "pi_name": last_name,
                    "pi_key": pi_key,
                    "last_aff": last_aff,
                    "source_query": qname,
                    "has_supp": rec.get("hasSuppl") == "Y",
                    "has_text_mined": rec.get("hasTextMinedTerms") == "Y",
                    "is_oa": rec.get("isOpenAccess") == "Y",
                    "pub_date": rec.get("firstPublicationDate") or "",
                })
            next_c = data.get("nextCursorMark")
            if not next_c or next_c == cursor:
                break
            cursor = next_c
            time.sleep(0.3)

    print(f"[{uid}] selected={len(selected)} distinct_PIs={len(seen_pi)} stats={stats}")
    return uid, {"uni": uni, "selected": selected, "stats": stats}

def main():
    out = {}
    with ThreadPoolExecutor(max_workers=2) as ex:
        futs = [ex.submit(discover_uni, u, 22) for u in UNIS]
        for fut in as_completed(futs):
            uid, data = fut.result()
            out[uid] = data
    OUT_PATH.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    total = sum(len(v["selected"]) for v in out.values())
    print(f"Saved {OUT_PATH} total_selected={total}")

if __name__ == "__main__":
    main()

import json
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path
import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/benchmarks_real/discovery")
OUT_DIR.mkdir(parents=True, exist_ok=True)

S = requests.Session()
S.headers.update({"User-Agent": "PaperAuditBenchmarkCurator/1.0 (academic research)"})


def epmc_search(query, page_size=25):
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    params = {"query": query, "format": "json", "resultType": "core", "pageSize": page_size}
    r = S.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json().get("resultList", {}).get("result", [])


def epmc_fulltext_xml(pmcid):
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    r = S.get(url, timeout=30)
    if r.status_code == 200 and "<article" in r.text:
        return r.text
    return None


def check_pmc_oa(pmcid):
    """Query official NCBI PMC OA Web Service to confirm legal OA download URLs (.tar.gz / .pdf)."""
    url = f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}"
    r = S.get(url, timeout=20)
    if r.status_code != 200:
        return None
    try:
        root = ET.fromstring(r.text)
    except Exception:
        return None
    err = root.find("error")
    if err is not None:
        return None
    rec = root.find(".//record")
    if rec is None:
        return None
    links = {}
    for lk in rec.findall("link"):
        fmt = lk.attrib.get("format")
        href = lk.attrib.get("href", "")
        if href.startswith("ftp://"):
            href = "https://" + href[len("ftp://"):]
        links[fmt] = href
    return {
        "pmcid": rec.attrib.get("id"),
        "license": rec.attrib.get("license"),
        "retracted": rec.attrib.get("retracted", "no"),
        "links": links,
    }


def openalex_check(doi):
    if not doi:
        return {}
    try:
        r = S.get(f"https://api.openalex.org/works/https://doi.org/{doi}", timeout=15)
        if r.status_code == 200:
            j = r.json()
            return {
                "is_retracted": j.get("is_retracted"),
                "is_oa": j.get("open_access", {}).get("is_oa"),
                "oa_url": j.get("open_access", {}).get("oa_url"),
                "pdf_url": (j.get("primary_location") or {}).get("pdf_url"),
            }
    except Exception:
        pass
    return {}


def extract_related_pmid_or_doi_from_retraction_xml(xml_text):
    """Extract target retracted article PMID/DOI/PMCID from a JATS retraction notice XML."""
    pmids = set()
    dois = set()
    pmcids = set()
    # related-article tags
    for m in re.finditer(r'<related-article[^>]+>', xml_text):
        tag = m.group(0)
        for attr in re.findall(r'(?:xlink:href|ext-link-type|related-article-type|id)="([^"]+)"', tag):
            if attr.startswith("10."):
                dois.add(attr)
            elif attr.upper().startswith("PMC"):
                pmcids.add(attr.upper())
            elif attr.isdigit() and len(attr) >= 7:
                pmids.add(attr)
    # pub-id inside related-article or ref
    for m in re.findall(r'<pub-id[^>]+pub-id-type="pmid"[^>]*>(\d+)</pub-id>', xml_text):
        pmids.add(m)
    for m in re.findall(r'<pub-id[^>]+pub-id-type="doi"[^>]*>(10\.[^<]+)</pub-id>', xml_text):
        dois.add(m.strip())
    for m in re.findall(r'<pub-id[^>]+pub-id-type="pmcid"[^>]*>(PMC\d+)</pub-id>', xml_text, re.I):
        pmcids.add(m.upper())
    # DOI regex in body text
    body_m = re.search(r'<body.*?</body>', xml_text, re.S)
    body_text = re.sub(r'<[^>]+>', ' ', body_m.group(0)) if body_m else re.sub(r'<[^>]+>', ' ', xml_text)
    body_text = " ".join(body_text.split())
    for d in re.findall(r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+', body_text):
        d = d.rstrip('.,;)]')
        dois.add(d)
    return list(pmcids), list(dois), list(pmids), body_text


def lookup_epmc_by_doi_or_pmid(doi=None, pmid=None, pmcid=None):
    if pmcid:
        res = epmc_search(f'PMCID:"{pmcid}"', page_size=3)
    elif doi:
        res = epmc_search(f'DOI:"{doi}"', page_size=3)
    elif pmid:
        res = epmc_search(f'EXT_ID:{pmid} AND SRC:MED', page_size=3)
    else:
        return None
    for r in res:
        if r.get("pmcid"):
            return r
    return None


# =========================================================================
# 1. CASE 2 RETRACTED: Image / Western blot duplication OA PMC papers
# =========================================================================
print("=== DISCOVERING CASE 2: RETRACTED IMAGE-DUPLICATION PMC OA PAPERS ===")
case2_retracted = []
seen_pmc = set()
queries_c2 = [
    '(TITLE:"Retraction" OR PUB_TYPE:"Retraction of Publication") AND ("western blot" OR "Western blot") AND ("duplication" OR "duplicated") AND OPEN_ACCESS:y AND PUB_YEAR:[2021 TO 2026]',
    '(TITLE:"Retraction Note") AND ("image duplication" OR "duplicated" OR "Western blot") AND ("PLOS" OR "Scientific Reports" OR "Cell Death" OR "BMC" OR "Frontiers") AND OPEN_ACCESS:y AND PUB_YEAR:[2020 TO 2026]',
]
for q in queries_c2:
    if len(case2_retracted) >= 8:
        break
    notices = epmc_search(q, page_size=30)
    print(f"Query returned {len(notices)} retraction notices.")
    for n in notices:
        if len(case2_retracted) >= 8:
            break
        n_pmcid = n.get("pmcid")
        n_doi = n.get("doi", "")
        if not n_pmcid:
            continue
        xml = epmc_fulltext_xml(n_pmcid)
        if not xml:
            continue
        pmcids, dois, pmids, body_text = extract_related_pmid_or_doi_from_retraction_xml(xml)
        # Verify notice text explicitly cites western blot / image / figure duplication
        low = body_text.lower()
        if not (("duplicat" in low or "manipulat" in low or "overlap" in low) and ("blot" in low or "figure" in low or "image" in low or "panel" in low)):
            continue
        # Remove the notice's own DOI/PMCID
        dois = [d for d in dois if d.lower() != n_doi.lower()]
        pmcids = [p for p in pmcids if p != n_pmcid]
        target = None
        for p in pmcids:
            target = lookup_epmc_by_doi_or_pmid(pmcid=p)
            if target:
                break
        if not target:
            for d in dois[:4]:
                target = lookup_epmc_by_doi_or_pmid(doi=d)
                if target and target.get("pmcid") != n_pmcid:
                    break
                target = None
        if not target:
            for pm in pmids[:4]:
                target = lookup_epmc_by_doi_or_pmid(pmid=pm)
                if target and target.get("pmcid") != n_pmcid:
                    break
                target = None
        if not target or not target.get("pmcid"):
            continue
        t_pmc = target["pmcid"]
        if t_pmc in seen_pmc or "retraction" in (target.get("title") or "").lower():
            continue
        oa = check_pmc_oa(t_pmc)
        if not oa or not oa["links"]:
            continue
        seen_pmc.add(t_pmc)
        case2_retracted.append({
            "target_pmcid": t_pmc,
            "target_pmid": target.get("pmid"),
            "target_doi": target.get("doi"),
            "target_title": target.get("title"),
            "target_journal": target.get("journalInfo", {}).get("journal", {}).get("title"),
            "target_year": target.get("pubYear"),
            "oa_info": oa,
            "retraction_notice_pmcid": n_pmcid,
            "retraction_notice_doi": n_doi,
            "retraction_notice_title": n.get("title"),
            "retraction_excerpt": body_text[:700],
        })
        print(f"  [FOUND C2 RETRACTED] {t_pmc} | {target.get('doi')} | {target.get('journalInfo',{}).get('journal',{}).get('title')} | oa={list(oa['links'].keys())}")

# =========================================================================
# 2. CASE 2 CLEAN CONTROLS: Non-retracted PLOS Biology / eLife / Nature Comm
# =========================================================================
print("\n=== DISCOVERING CASE 2: CLEAN NON-RETRACTED PMC OA CONTROLS ===")
case2_clean = []
clean_queries = [
    '(JOURNAL:"PLOS Biology" OR JOURNAL:"PLoS Biol") AND "Western blot" AND OPEN_ACCESS:y AND PUB_YEAR:[2023 TO 2025]',
    '(JOURNAL:"eLife") AND "Western blot" AND OPEN_ACCESS:y AND PUB_YEAR:[2023 TO 2025]',
    '(JOURNAL:"Nature Communications") AND "Western blot" AND OPEN_ACCESS:y AND PUB_YEAR:[2023 TO 2025]',
]
for q in clean_queries:
    res = epmc_search(q, page_size=10)
    added = 0
    for r in res:
        if added >= 2 or len(case2_clean) >= 6:
            break
        pmcid = r.get("pmcid")
        doi = r.get("doi")
        if not pmcid or not doi:
            continue
        if "retract" in (r.get("title") or "").lower() or "correction" in (r.get("title") or "").lower():
            continue
        oa = check_pmc_oa(pmcid)
        if not oa or "tgz" not in oa["links"] or oa.get("retracted") == "yes":
            continue
        oax = openalex_check(doi)
        if oax.get("is_retracted"):
            continue
        case2_clean.append({
            "pmcid": pmcid,
            "pmid": r.get("pmid"),
            "doi": doi,
            "title": r.get("title"),
            "journal": r.get("journalInfo", {}).get("journal", {}).get("title"),
            "year": r.get("pubYear"),
            "oa_info": oa,
            "openalex": oax,
        })
        added += 1
        print(f"  [FOUND C2 CLEAN] {pmcid} | {doi} | {r.get('journalInfo',{}).get('journal',{}).get('title')} | oa={list(oa['links'].keys())}")

# =========================================================================
# 3. CASE 3 RETRACTED: Primer / Nucleotide Sequence / Reagent Errors
# =========================================================================
print("\n=== DISCOVERING CASE 3: RETRACTED PRIMER / SEQUENCE ERROR PMC OA PAPERS ===")
case3_retracted = []
seen_c3 = set()
queries_c3 = [
    '(TITLE:"Retraction" OR PUB_TYPE:"Retraction of Publication") AND ("nucleotide sequence" OR "primer" OR "primers" OR "shRNA" OR "siRNA" OR "non-targeting" OR "Seek & Blastn") AND ("incorrect" OR "wrongly" OR "mismatch" OR "do not target" OR "does not target" OR "invalid" OR "error" OR "reagent") AND OPEN_ACCESS:y',
    '(TITLE:"Retraction") AND ("nucleotide sequence reagents" OR "sequence reagents" OR "primer sequences" OR "PCR primers") AND OPEN_ACCESS:y',
]
for q in queries_c3:
    if len(case3_retracted) >= 6:
        break
    notices = epmc_search(q, page_size=30)
    print(f"C3 Query returned {len(notices)} retraction notices.")
    for n in notices:
        if len(case3_retracted) >= 6:
            break
        n_pmcid = n.get("pmcid")
        n_doi = n.get("doi", "")
        if not n_pmcid:
            continue
        xml = epmc_fulltext_xml(n_pmcid)
        if not xml:
            continue
        pmcids, dois, pmids, body_text = extract_related_pmid_or_doi_from_retraction_xml(xml)
        low = body_text.lower()
        if not any(k in low for k in ["primer", "nucleotide sequence", "sirna", "shrna", "non-targeting", "sequence reagent", "oligonucleotide"]):
            continue
        dois = [d for d in dois if d.lower() != n_doi.lower()]
        pmcids = [p for p in pmcids if p != n_pmcid]
        target = None
        for p in pmcids:
            target = lookup_epmc_by_doi_or_pmid(pmcid=p)
            if target:
                break
        if not target:
            for d in dois[:4]:
                target = lookup_epmc_by_doi_or_pmid(doi=d)
                if target and target.get("pmcid") != n_pmcid:
                    break
                target = None
        if not target:
            for pm in pmids[:4]:
                target = lookup_epmc_by_doi_or_pmid(pmid=pm)
                if target and target.get("pmcid") != n_pmcid:
                    break
                target = None
        if not target or not target.get("pmcid"):
            continue
        t_pmc = target["pmcid"]
        if t_pmc in seen_c3 or "retraction" in (target.get("title") or "").lower():
            continue
        oa = check_pmc_oa(t_pmc)
        if not oa or not oa["links"]:
            continue
        # Verify the target paper fulltext XML actually contains nucleotide sequences (>=18bp ATGC/U)!
        t_xml = epmc_fulltext_xml(t_pmc)
        if not t_xml:
            continue
        seqs = re.findall(r'\b[ACGTUacgtu]{18,35}\b', re.sub(r'<[^>]+>', ' ', t_xml))
        seqs = [s for s in seqs if len(set(s.upper())) >= 3]
        if len(seqs) < 2:
            continue
        seen_c3.add(t_pmc)
        case3_retracted.append({
            "target_pmcid": t_pmc,
            "target_pmid": target.get("pmid"),
            "target_doi": target.get("doi"),
            "target_title": target.get("title"),
            "target_journal": target.get("journalInfo", {}).get("journal", {}).get("title"),
            "target_year": target.get("pubYear"),
            "primer_seq_count_in_xml": len(seqs),
            "sample_seqs": seqs[:6],
            "oa_info": oa,
            "retraction_notice_pmcid": n_pmcid,
            "retraction_notice_doi": n_doi,
            "retraction_excerpt": body_text[:700],
        })
        print(f"  [FOUND C3 RETRACTED] {t_pmc} | {target.get('doi')} | seqs={len(seqs)} | oa={list(oa['links'].keys())}")

# =========================================================================
# 4. CASE 3 CLEAN CONTROLS: qPCR Primer Table + GEO/SRA Accessions
# =========================================================================
print("\n=== DISCOVERING CASE 3: CLEAN qPCR PRIMER + GEO/SRA PMC OA CONTROLS ===")
case3_clean = []
q_c3_clean = '(JOURNAL:"PLOS Biology" OR JOURNAL:"eLife" OR JOURNAL:"Nature Communications") AND "RT-qPCR" AND "primers" AND "GSE" AND ("PRJNA" OR "SRP" OR "GEO") AND OPEN_ACCESS:y AND PUB_YEAR:[2023 TO 2025]'
for r in epmc_search(q_c3_clean, page_size=25):
    if len(case3_clean) >= 3:
        break
    pmcid = r.get("pmcid")
    doi = r.get("doi")
    if not pmcid or not doi:
        continue
    oa = check_pmc_oa(pmcid)
    if not oa or "tgz" not in oa["links"] or oa.get("retracted") == "yes":
        continue
    oax = openalex_check(doi)
    if oax.get("is_retracted"):
        continue
    t_xml = epmc_fulltext_xml(pmcid)
    if not t_xml:
        continue
    plain = re.sub(r'<[^>]+>', ' ', t_xml)
    seqs = [s for s in re.findall(r'\b[ACGT]{18,30}\b', plain) if len(set(s)) >= 3]
    gses = sorted(set(re.findall(r'\bGSE\d{5,7}\b', plain)))
    sras = sorted(set(re.findall(r'\b(?:PRJNA\d+|SRP\d+|SRR\d+)\b', plain)))
    if len(seqs) >= 6 and len(gses) >= 1:
        case3_clean.append({
            "pmcid": pmcid,
            "pmid": r.get("pmid"),
            "doi": doi,
            "title": r.get("title"),
            "journal": r.get("journalInfo", {}).get("journal", {}).get("title"),
            "year": r.get("pubYear"),
            "primer_seq_count_in_xml": len(seqs),
            "sample_seqs": seqs[:6],
            "geo_accessions": gses[:5],
            "sra_accessions": sras[:5],
            "oa_info": oa,
            "openalex": oax,
        })
        print(f"  [FOUND C3 CLEAN] {pmcid} | {doi} | seqs={len(seqs)} | GEO={gses[:3]} | SRA={sras[:3]}")

# =========================================================================
# 5. CASE 4: Real OA Vector PDF Charts/Spectra (Retracted + Clean)
# =========================================================================
print("\n=== DISCOVERING CASE 4: OA SPECTRA / VECTOR PDF PAPERS ===")
case4_retracted = []
q_c4_ret = '(TITLE:"Retraction" OR PUB_TYPE:"Retraction of Publication") AND ("XRD" OR "FTIR" OR "Raman" OR "spectra" OR "spectrum") AND ("duplicat" OR "manipulat" OR "overlap" OR "identical") AND OPEN_ACCESS:y AND PUB_YEAR:[2020 TO 2026]'
for n in epmc_search(q_c4_ret, page_size=25):
    if len(case4_retracted) >= 5:
        break
    n_pmcid = n.get("pmcid")
    n_doi = n.get("doi", "")
    if not n_pmcid:
        continue
    xml = epmc_fulltext_xml(n_pmcid)
    if not xml:
        continue
    pmcids, dois, pmids, body_text = extract_related_pmid_or_doi_from_retraction_xml(xml)
    low = body_text.lower()
    if not any(k in low for k in ["xrd", "ftir", "raman", "spectr", "diffraction", "xps", "nmr"]):
        continue
    dois = [d for d in dois if d.lower() != n_doi.lower()]
    pmcids = [p for p in pmcids if p != n_pmcid]
    target = None
    for p in pmcids:
        target = lookup_epmc_by_doi_or_pmid(pmcid=p)
        if target:
            break
    if not target:
        for d in dois[:4]:
            target = lookup_epmc_by_doi_or_pmid(doi=d)
            if target and target.get("pmcid") != n_pmcid:
                break
            target = None
    if not target or not target.get("pmcid"):
        continue
    t_pmc = target["pmcid"]
    if "retraction" in (target.get("title") or "").lower():
        continue
    oa = check_pmc_oa(t_pmc)
    if not oa or not oa["links"]:
        continue
    oax = openalex_check(target.get("doi"))
    case4_retracted.append({
        "target_pmcid": t_pmc,
        "target_doi": target.get("doi"),
        "target_title": target.get("title"),
        "target_journal": target.get("journalInfo", {}).get("journal", {}).get("title"),
        "target_year": target.get("pubYear"),
        "oa_info": oa,
        "openalex": oax,
        "retraction_notice_pmcid": n_pmcid,
        "retraction_notice_doi": n_doi,
        "retraction_excerpt": body_text[:700],
    })
    print(f"  [FOUND C4 RETRACTED SPECTRA] {t_pmc} | {target.get('doi')} | {target.get('journalInfo',{}).get('journal',{}).get('title')} | oa={list(oa['links'].keys())}")

case4_clean = []
q_c4_clean = '(JOURNAL:"Nature Communications" OR JOURNAL:"Scientific Reports") AND "XRD" AND "FTIR" AND "Raman" AND OPEN_ACCESS:y AND PUB_YEAR:[2023 TO 2025]'
for r in epmc_search(q_c4_clean, page_size=10):
    if len(case4_clean) >= 3:
        break
    pmcid = r.get("pmcid")
    doi = r.get("doi")
    if not pmcid or not doi:
        continue
    oa = check_pmc_oa(pmcid)
    if not oa or not oa["links"] or oa.get("retracted") == "yes":
        continue
    oax = openalex_check(doi)
    if oax.get("is_retracted"):
        continue
    case4_clean.append({
        "pmcid": pmcid,
        "doi": doi,
        "title": r.get("title"),
        "journal": r.get("journalInfo", {}).get("journal", {}).get("title"),
        "year": r.get("pubYear"),
        "oa_info": oa,
        "openalex": oax,
    })
    print(f"  [FOUND C4 CLEAN SPECTRA] {pmcid} | {doi} | {r.get('journalInfo',{}).get('journal',{}).get('title')} | oa={list(oa['links'].keys())}")

summary = {
    "case2_retracted_candidates": case2_retracted,
    "case2_clean_candidates": case2_clean,
    "case3_retracted_candidates": case3_retracted,
    "case3_clean_candidates": case3_clean,
    "case4_retracted_candidates": case4_retracted,
    "case4_clean_candidates": case4_clean,
}
with open(OUT_DIR / "candidates_cases_2_3_4.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)
print("\nSaved discovery summary to", OUT_DIR / "candidates_cases_2_3_4.json")
print("Counts:", {k: len(v) for k, v in summary.items()})

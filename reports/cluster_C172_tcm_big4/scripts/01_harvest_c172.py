#!/usr/bin/env python3
"""
Cluster C172 Cohort Harvester — China Big-4 Double-First-Class TCM Universities Quartet
(Ring-3 Unbiased Baselines, 2021-2026, 1 paper / distinct primary-last PI, target 20 each):
  1. C172_BUCM   : Beijing University of Chinese Medicine (北京中医药大学)
  2. C172_SHUTCM : Shanghai University of Traditional Chinese Medicine (上海中医药大学)
  3. C172_GZUCM  : Guangzhou University of Chinese Medicine (广州中医药大学)
                   [EXCLUSION: GDPHCM / Guangdong Provincial Hospital of Chinese Medicine (C166 duplicate)]
  4. C172_NJUCM  : Nanjing University of Chinese Medicine (南京中医药大学)
                   [EXCLUSION: JSPHCM / Jiangsu Province Hospital of Chinese Medicine (C166 duplicate)]

Uses batched NCBI E-utilities (esearch + efetch db=pubmed) with polite 0.4s backoff.
Programmatically enforces zero overlap against exclusion_set_C172_local.json (all prior clusters,
live_unique_l1_papers_master.csv, audit.science findings_all_dedup.csv, M11, C166).
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(os.path.expanduser("~/audit_C172_tcm_big4"))
BASE.mkdir(parents=True, exist_ok=True)
EXCLUSION_PATH = BASE / "exclusion_set_C172_local.json"
OUT_COHORTS = BASE / "cohorts_C172.json"

UA = "ScientificIntegrityAudit/C172 (contact: research-audit@example.org)"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

HIGH_EXCEL_FILTER = (
    '("Nature Communications"[Journal] OR "Communications Biology"[Journal] '
    'OR "Communications Medicine"[Journal] OR "Scientific Reports"[Journal] '
    'OR "Oncogene"[Journal] OR "Cell Death & Disease"[Journal] '
    'OR "Cell Death and Differentiation"[Journal] '
    'OR "Signal Transduction and Targeted Therapy"[Journal] '
    'OR "Molecular Cancer"[Journal] OR "Cell Discovery"[Journal] '
    'OR "Bone Research"[Journal] OR "Leukemia"[Journal] '
    'OR "Blood Cancer Journal"[Journal] OR "Nature Medicine"[Journal] '
    'OR "Nature Cancer"[Journal] OR "Nature Cell Biology"[Journal] '
    'OR "Nature Immunology"[Journal] OR "Nature Neuroscience"[Journal] '
    'OR "Nature Metabolism"[Journal] OR "Nature Aging"[Journal] '
    'OR "Nature Biomedical Engineering"[Journal] OR "Nature Chemical Biology"[Journal] '
    'OR "PLoS Biology"[Journal] OR "eLife"[Journal] '
    'OR "Journal of Experimental & Clinical Cancer Research"[Journal] '
    'OR "Journal of Hematology & Oncology"[Journal] '
    'OR "Journal of Translational Medicine"[Journal] '
    'OR "Chinese Medicine"[Journal] OR "BMC Medicine"[Journal] '
    'OR "BMC Biology"[Journal] OR "BMC Cancer"[Journal] '
    'OR "BMC Complementary Medicine and Therapies"[Journal] '
    'OR "Experimental & Molecular Medicine"[Journal] '
    'OR "Molecular Neurodegeneration"[Journal] OR "Cell & Bioscience"[Journal] '
    'OR "Journal of Nanobiotechnology"[Journal] OR "npj"[Journal] '
    'OR "Cell Research"[Journal] OR "Nature"[Journal] '
    'OR "Molecular Psychiatry"[Journal] OR "Translational Psychiatry"[Journal] '
    'OR "Communications Chemistry"[Journal] OR "Communications Materials"[Journal] '
    'OR "BMC Genomics"[Journal] OR "BMC Public Health"[Journal] '
    'OR "Trials"[Journal] OR "Frontiers in Pharmacology"[Journal] '
    'OR "Journal of Ethnopharmacology"[Journal] OR "Phytomedicine"[Journal])'
)

# Priority tiers: Springer-Nature/PLOS/eLife/BMC first (highest OA Source Data xlsx yield)
TIER1_JOURNALS = {
    "nature communications", "communications biology", "communications medicine",
    "nature medicine", "nature cancer", "nature cell biology", "nature immunology",
    "nature neuroscience", "nature metabolism", "nature aging", "nature chemical biology",
    "nature biomedical engineering", "nature", "cell discovery", "signal transduction and targeted therapy",
    "molecular cancer", "oncogene", "cell death & disease", "cell death and differentiation",
    "bone research", "leukemia", "blood cancer journal", "experimental & molecular medicine",
    "plos biology", "elife", "scientific reports", "chinese medicine",
    "journal of experimental & clinical cancer research", "journal of hematology & oncology",
    "journal of translational medicine", "bmc medicine", "bmc biology", "bmc cancer",
    "bmc complementary medicine and therapies", "molecular neurodegeneration",
    "cell & bioscience", "journal of nanobiotechnology", "molecular psychiatry",
    "translational psychiatry", "communications chemistry", "communications materials",
    "bmc genomics", "bmc public health", "trials",
}

HUBS = [
    {
        "hub_id": "C172_BUCM",
        "name": "Beijing University of Chinese Medicine (北京中医药大学)",
        "query_aff": '("Beijing University of Chinese Medicine"[Affiliation] OR "Beijing Univ Chinese Medicine"[Affiliation])',
        "must_match_re": re.compile(r"beijing\s+univ(?:ersity)?\s+(?:of\s+)?(?:traditional\s+)?chinese\s+med", re.I),
        "exclude_aff_re": None,
        "target_n": 20,
    },
    {
        "hub_id": "C172_SHUTCM",
        "name": "Shanghai University of Traditional Chinese Medicine (上海中医药大学)",
        "query_aff": '("Shanghai University of Traditional Chinese Medicine"[Affiliation] OR "Shanghai Univ Tradit Chin Med"[Affiliation])',
        "must_match_re": re.compile(r"shanghai\s+univ(?:ersity)?\s+(?:of\s+)?(?:traditional\s+|tradit\.?\s+)?chin(?:ese)?\s+med", re.I),
        "exclude_aff_re": None,
        "target_n": 20,
    },
    {
        "hub_id": "C172_GZUCM",
        "name": "Guangzhou University of Chinese Medicine (广州中医药大学)",
        "query_aff": '("Guangzhou University of Chinese Medicine"[Affiliation] OR "Guangzhou Univ Chinese Medicine"[Affiliation])',
        "must_match_re": re.compile(r"guangzhou\s+univ(?:ersity)?\s+(?:of\s+)?(?:traditional\s+)?chinese\s+med", re.I),
        "exclude_aff_re": re.compile(
            r"guangdong\s+provincial\s+hospital\s+of\s+(?:traditional\s+)?chinese\s+med"
            r"|second\s+affiliated\s+hospital\s+of\s+guangzhou\s+univ"
            r"|gdphcm",
            re.I,
        ),
        "target_n": 20,
    },
    {
        "hub_id": "C172_NJUCM",
        "name": "Nanjing University of Chinese Medicine (南京中医药大学)",
        "query_aff": '("Nanjing University of Chinese Medicine"[Affiliation] OR "Nanjing Univ Chinese Medicine"[Affiliation])',
        "must_match_re": re.compile(r"nanjing\s+univ(?:ersity)?\s+(?:of\s+)?(?:traditional\s+)?chinese\s+med", re.I),
        "exclude_aff_re": re.compile(
            r"jiangsu\s+provinc(?:e|ial)\s+hospital\s+of\s+(?:traditional\s+)?chinese\s+med"
            r"|first\s+affiliated\s+hospital\s+of\s+nanjing\s+univ(?:ersity)?\s+of\s+chinese\s+med"
            r"|jsphcm",
            re.I,
        ),
        "target_n": 20,
    },
]


def load_exclusions():
    dois, pmids, pmcs = set(), set(), set()
    if EXCLUSION_PATH.exists():
        d = json.loads(EXCLUSION_PATH.read_text(encoding="utf-8"))
        dois.update(x.lower().strip() for x in d.get("dois", []))
        pmids.update(str(x).strip() for x in d.get("pmids", []))
        pmcs.update(str(x).upper().strip() for x in d.get("pmcids", []))
    return dois, pmids, pmcs


def http_get(url, retries=4):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=35) as resp:
                return resp.read()
        except Exception as e:
            if i == retries - 1:
                raise
            time.sleep(1.5 * (i + 1))


def esearch_pubmed(term, retmax=400):
    params = urllib.parse.urlencode({
        "db": "pubmed",
        "term": term,
        "retmax": str(retmax),
        "sort": "pub+date",
        "retmode": "json",
    })
    url = f"{EUTILS}/esearch.fcgi?{params}"
    raw = http_get(url)
    time.sleep(0.42)
    j = json.loads(raw.decode("utf-8"))
    res = j.get("esearchresult", {})
    return int(res.get("count", 0)), res.get("idlist", [])


def efetch_pubmed_batch(pmids):
    if not pmids:
        return []
    out = []
    for i in range(0, len(pmids), 80):
        chunk = pmids[i:i + 80]
        params = urllib.parse.urlencode({
            "db": "pubmed",
            "id": ",".join(chunk),
            "retmode": "xml",
        })
        url = f"{EUTILS}/efetch.fcgi?{params}"
        raw = http_get(url)
        time.sleep(0.42)
        root = ET.fromstring(raw)
        for art in root.findall(".//PubmedArticle"):
            rec = parse_pubmed_article(art)
            if rec:
                out.append(rec)
    return out


def get_text(elem):
    return "".join(elem.itertext()).strip() if elem is not None else ""


def parse_pubmed_article(art):
    pmid = get_text(art.find(".//MedlineCitation/PMID"))
    if not pmid:
        return None
    title = get_text(art.find(".//Article/ArticleTitle"))
    journal = get_text(art.find(".//Article/Journal/Title"))
    j_iso = get_text(art.find(".//Article/Journal/ISOAbbreviation"))
    year = (
        get_text(art.find(".//Article/Journal/JournalIssue/PubDate/Year"))
        or get_text(art.find(".//Article/ArticleDate/Year"))
        or ""
    )
    if not year:
        m = re.search(r"(20\d{2})", get_text(art.find(".//Article/Journal/JournalIssue/PubDate/MedlineDate")))
        year = m.group(1) if m else ""

    doi, pmcid = "", ""
    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
        t = aid.attrib.get("IdType", "")
        if t == "doi":
            doi = get_text(aid).lower().strip()
        elif t == "pmc":
            pmcid = get_text(aid).upper().strip()
            if pmcid and not pmcid.startswith("PMC"):
                pmcid = "PMC" + pmcid

    # Publication types: skip Retracted Publication, Published Erratum, Editorial, Review, Letter
    pub_types = [get_text(pt).lower() for pt in art.findall(".//PublicationTypeList/PublicationType")]
    if any(x in pub_types for x in ("retracted publication", "retraction of publication", "published erratum", "erratum", "corrigendum", "expression of concern", "review", "systematic review", "editorial", "letter", "comment")):
        return None

    authors = []
    for a in art.findall(".//Article/AuthorList/Author"):
        last = get_text(a.find("LastName"))
        fore = get_text(a.find("ForeName"))
        affs = [get_text(af) for af in a.findall(".//AffiliationInfo/Affiliation")]
        if last or fore:
            authors.append({"last": last, "fore": fore, "aff": " | ".join(affs)})

    if not authors:
        return None

    return {
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "year": year,
        "journal": journal,
        "j_iso": j_iso,
        "title": title,
        "pub_types": pub_types,
        "authors": authors,
        "last_author": authors[-1],
    }


def pi_key(author):
    # Strict multi-char ForeName key (never single-initial collision on common Chinese names)
    last = re.sub(r"[^a-z]", "", author.get("last", "").lower())
    fore = re.sub(r"[^a-z]", "", author.get("fore", "").lower())
    return f"{last}__{fore}" if (last and len(fore) >= 2) else ""


def main():
    excl_dois, excl_pmids, excl_pmcs = load_exclusions()
    print(f"Loaded exclusions: {len(excl_dois)} DOIs, {len(excl_pmids)} PMIDs, {len(excl_pmcs)} PMCIDs", flush=True)

    result = {"cluster": "C172", "exclusions_loaded": {"dois": len(excl_dois), "pmids": len(excl_pmids), "pmcids": len(excl_pmcs)}, "hubs": {}}
    global_seen_pmid = set()
    global_seen_doi = set()
    global_seen_pmc = set()

    for hub in HUBS:
        hid = hub["hub_id"]
        print(f"\n=== Harvesting {hid}: {hub['name']} ===", flush=True)
        term = f'{hub["query_aff"]} AND 2021:2026[DP] AND "pubmed pmc"[sb] AND {HIGH_EXCEL_FILTER}'
        total_cnt, idlist = esearch_pubmed(term, retmax=450)
        print(f"  esearch total={total_cnt}, fetched_ids={len(idlist)}", flush=True)

        recs = efetch_pubmed_batch(idlist)
        print(f"  efetch parsed original articles={len(recs)}", flush=True)

        excluded_prior = 0
        excluded_c166_hosp = 0
        non_primary_last = 0
        candidates = []

        for r in recs:
            if not r.get("pmcid"):
                continue
            pmid = r["pmid"]
            doi = r["doi"]
            pmc = r["pmcid"]
            if pmid in excl_pmids or (doi and doi in excl_dois) or pmc in excl_pmcs:
                excluded_prior += 1
                continue
            if pmid in global_seen_pmid or (doi and doi in global_seen_doi) or pmc in global_seen_pmc:
                continue

            last_aff = r["last_author"].get("aff", "")
            # Must match target university in LAST author affiliation (strict Ring-3 primary-last PI)
            if not hub["must_match_re"].search(last_aff):
                non_primary_last += 1
                continue
            # Cleanly exclude GDPHCM / JSPHCM hospital duplicates from C166
            if hub["exclude_aff_re"] and hub["exclude_aff_re"].search(last_aff):
                excluded_c166_hosp += 1
                continue

            j_low = r["journal"].lower()
            tier = 0 if j_low in TIER1_JOURNALS else 1
            # Prefer Springer-Nature / BMC / PLOS / eLife / Sci Rep (higher xlsx availability)
            sn_bonus = 0 if any(k in j_low for k in ("nature communications", "communications biology", "communications medicine", "scientific reports", "cell death", "oncogene", "signal transduction", "chinese medicine", "bmc ", "plos biology", "elife", "journal of translational medicine", "molecular cancer", "cell discovery")) else 1
            r["_sort_key"] = (sn_bonus, tier, -(int(r["year"]) if r["year"].isdigit() else 0), r["pmid"])
            candidates.append(r)

        candidates.sort(key=lambda x: x["_sort_key"])
        seen_pi = set()
        selected = []
        for r in candidates:
            pk = pi_key(r["last_author"])
            if not pk or pk in seen_pi:
                continue
            seen_pi.add(pk)
            r.pop("_sort_key", None)
            r["hub_id"] = hid
            r["pi_name"] = f"{r['last_author']['fore']} {r['last_author']['last']}*"
            selected.append(r)
            global_seen_pmid.add(r["pmid"])
            if r["doi"]:
                global_seen_doi.add(r["doi"])
            global_seen_pmc.add(r["pmcid"])
            if len(selected) >= hub["target_n"]:
                break

        print(
            f"  SELECTED={len(selected)}/{hub['target_n']} distinct primary-last PIs "
            f"(excl_prior={excluded_prior}, excl_c166_hosp={excluded_c166_hosp}, non_primary_last={non_primary_last})",
            flush=True,
        )
        result["hubs"][hid] = {
            "hub_id": hid,
            "name": hub["name"],
            "esearch_total": total_cnt,
            "fetched_ids": len(idlist),
            "parsed_original": len(recs),
            "excluded_prior": excluded_prior,
            "excluded_c166_hosp": excluded_c166_hosp,
            "non_primary_last": non_primary_last,
            "eligible_pool": len(candidates),
            "selected_count": len(selected),
            "papers": selected,
        }

    OUT_COHORTS.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {OUT_COHORTS}", flush=True)


if __name__ == "__main__":
    main()

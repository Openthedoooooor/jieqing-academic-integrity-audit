#!/usr/bin/env python3
"""
BH-3 Step 1: Mine Top 18-20 Bo Huang Disciples (徒子徒孙) directly from PubMed
and harvest their INDEPENDENT (no Bo Huang) + REMAINING (with Bo Huang) publication manifests.
Runs on R2 with polite NCBI E-utilities throttling (max 6 threads for downloads later; sequential/gentle for E-utils).
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
os.makedirs(BASE, exist_ok=True)

HEADERS = {"User-Agent": "ScientificIntegrityAudit-BH3/1.0 (mailto:research@example.org)"}
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

def load_exclusion():
    pmids, dois, pmcids = set(), set(), set()
    # 1. Local BH-3 shield (master ledger + C107 + C131 + C145 + C148 + all verified*.csv)
    p1 = os.path.join(BASE, "bh3_local_exclusion.json")
    if os.path.exists(p1):
        d = json.load(open(p1, encoding="utf-8"))
        pmids.update(str(x).strip() for x in d.get("pmids", []))
        dois.update(str(x).strip().lower() for x in d.get("dois", []))
        pmcids.update(str(x).strip().upper() for x in d.get("pmcids", []))
    # 2. C163 global exclusion shield on R2 (covers broader audited cohorts)
    p2 = os.path.expanduser("~/audit_C163_cams_escalation/global_exclusion_c163.json")
    if os.path.exists(p2):
        d = json.load(open(p2, encoding="utf-8"))
        for k in ("pmids", "excluded_pmids", "audited_pmids"):
            if k in d and isinstance(d[k], list):
                pmids.update(str(x).strip() for x in d[k])
        for k in ("dois", "excluded_dois", "audited_dois"):
            if k in d and isinstance(d[k], list):
                dois.update(str(x).strip().lower() for x in d[k])
        for k in ("pmcids", "excluded_pmcids", "audited_pmcids"):
            if k in d and isinstance(d[k], list):
                pmcids.update(str(x).strip().upper() for x in d[k])
    print(f"[EXCL] Loaded shield: {len(pmids)} PMIDs, {len(dois)} DOIs, {len(pmcids)} PMCIDs")
    return pmids, dois, pmcids

def http_get(url, retries=4, timeout=30):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            if attempt == retries - 1:
                raise
            time.sleep(1.5 * (attempt + 1))

def esearch(term, retmax=500):
    q = urllib.parse.urlencode({
        "db": "pubmed",
        "term": term,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    })
    raw = http_get(f"{EUTILS}/esearch.fcgi?{q}")
    time.sleep(0.38)
    data = json.loads(raw.decode("utf-8", "ignore"))
    return data.get("esearchresult", {}).get("idlist", [])

def efetch_xml(pmids, batch=100):
    articles = []
    for i in range(0, len(pmids), batch):
        chunk = pmids[i:i+batch]
        q = urllib.parse.urlencode({
            "db": "pubmed",
            "id": ",".join(chunk),
            "retmode": "xml",
        })
        raw = http_get(f"{EUTILS}/efetch.fcgi?{q}", timeout=60)
        time.sleep(0.45)
        try:
            root = ET.fromstring(raw)
        except Exception:
            continue
        for pa in root.findall(".//PubmedArticle"):
            rec = parse_pubmed_article(pa)
            if rec:
                articles.append(rec)
    return articles

def get_text(elem, path):
    x = elem.find(path)
    if x is None:
        return ""
    return "".join(x.itertext()).strip()

def parse_pubmed_article(pa):
    pmid = get_text(pa, ".//MedlineCitation/PMID")
    if not pmid:
        return None
    title = get_text(pa, ".//Article/ArticleTitle")
    journal = get_text(pa, ".//Article/Journal/ISOAbbreviation") or get_text(pa, ".//Article/Journal/Title")
    year_s = get_text(pa, ".//Article/Journal/JournalIssue/PubDate/Year")
    if not year_s:
        m = re.search(r"\b(19|20)\d{2}\b", get_text(pa, ".//Article/Journal/JournalIssue/PubDate/MedlineDate"))
        year_s = m.group(0) if m else ""
    year = int(year_s) if year_s.isdigit() else 0

    doi = ""
    pmcid = ""
    for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
        idt = aid.attrib.get("IdType", "").lower()
        val = (aid.text or "").strip()
        if idt == "doi" and not doi:
            doi = val.lower()
        elif idt == "pmc" and not pmcid:
            pmcid = val.upper()

    pub_types = [pt.text.strip().lower() for pt in pa.findall(".//PublicationTypeList/PublicationType") if pt.text]
    authors = []
    for a in pa.findall(".//Article/AuthorList/Author"):
        ln = get_text(a, "LastName")
        fn = get_text(a, "ForeName")
        init = get_text(a, "Initials")
        eq = a.attrib.get("EqualContrib", "N") == "Y"
        affs = ["".join(af.itertext()).strip() for af in a.findall("AffiliationInfo/Affiliation") if "".join(af.itertext()).strip()]
        if ln:
            authors.append({
                "last": ln,
                "fore": fn,
                "initials": init,
                "full": f"{fn} {ln}".strip(),
                "eq": eq,
                "affs": affs,
            })
    return {
        "pmid": pmid,
        "doi": doi,
        "pmcid": pmcid,
        "year": year,
        "journal": journal,
        "title": title,
        "pub_types": pub_types,
        "authors": authors,
    }

BO_HUANG_AFF_RE = re.compile(
    r"(Basic Medical Sciences.*(?:Chinese Academy|Peking Union|CAMS|PUMC)|"
    r"Institute of Basic Medical Sciences.*Beijing|"
    r"Tongji Medical College.*Huazhong|"
    r"Huazhong University of Science and Technology.*(?:Biochemistry|Molecular Biology|Immunology|Pathophysiology|Tongji)|"
    r"State Key Laboratory of Medical Molecular Biology|"
    r"National Key Laboratory of Immunity|"
    r"Chinese Academy of Medical Sciences.*Immunology|"
    r"huangbo@ibms|tjhuangbo@hotmail)",
    re.I,
)

def is_disambiguated_bo_huang(rec):
    if not rec["authors"]:
        return False
    # Exclude errata/retractions from mining counts
    if any(pt in rec["pub_types"] for pt in ("retracted publication", "retraction of publication", "published erratum")):
        return False
    for a in rec["authors"]:
        ln = a["last"].strip().lower()
        fn = a["fore"].strip().lower()
        if ln == "huang" and fn in ("bo", "b", "b."):
            aff_join = " | ".join(a["affs"])
            if BO_HUANG_AFF_RE.search(aff_join):
                return True
            # Also check overall paper affiliations if author-level aff absent (pre-2014 PubMed)
            if not aff_join:
                all_aff = " | ".join(af for au in rec["authors"] for af in au["affs"])
                if BO_HUANG_AFF_RE.search(all_aff):
                    return True
    return False

def norm_author_key(a):
    # Strictly preserve multi-character ForeName to avoid homonyms
    ln = re.sub(r"[^a-z]", "", a["last"].lower())
    fn = re.sub(r"[^a-z]", "", a["fore"].lower())
    return (fn, ln)

def has_bo_huang_author(rec):
    for a in rec["authors"]:
        if a["last"].strip().lower() == "huang" and a["fore"].strip().lower() in ("bo", "b", "b."):
            return True
    return False

def is_bo_huang_senior(rec):
    # Bo Huang is last or second-to-last author
    n = len(rec["authors"])
    if n == 0:
        return False
    for idx in range(max(0, n - 2), n):
        a = rec["authors"][idx]
        if a["last"].strip().lower() == "huang" and a["fore"].strip().lower() in ("bo", "b", "b."):
            return True
    return False

NON_DISCIPLE_SKIP = {
    ("zhuowei", "hu"),
    ("bo", "huang"),
    ("xuetao", "cao"),
    ("zhigang", "tian"),
    ("ping", "zhang"),
    ("wei", "huang"),
    ("weimin", "tong"),
    ("depei", "liu"),
    ("chen", "wang"),
}

def main():
    excl_pmids, excl_dois, excl_pmcids = load_exclusion()

    print("[STEP 1A] Querying PubMed for Bo Huang (CAMS IBMS / HUST Tongji) 2008-2026...")
    query = (
        '("Huang B"[Author] OR "Huang Bo"[Full Author Name]) AND '
        '("Chinese Academy of Medical Sciences"[Affiliation] OR "Basic Medical Sciences"[Affiliation] '
        'OR "Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] '
        'OR "Peking Union Medical College"[Affiliation]) AND 2008:2026[DP]'
    )
    bh_ids = esearch(query, retmax=500)
    print(f"  Raw Bo Huang PubMed hits: {len(bh_ids)}")
    bh_articles = efetch_xml(bh_ids, batch=100)
    bh_verified = [r for r in bh_articles if is_disambiguated_bo_huang(r)]
    print(f"  Disambiguated Bo Huang (CAMS IBMS / HUST Tongji) papers: {len(bh_verified)}")

    # Mine recurring first / co-first / second authors (disciples) on Bo Huang senior papers
    disciple_stats = defaultdict(lambda: {
        "display_name": "",
        "first_count": 0,
        "second_count": 0,
        "total_bh_senior": 0,
        "total_bh_any": 0,
        "years": [],
        "affs": Counter(),
        "pmids": [],
        "journals": Counter(),
    })

    for r in bh_verified:
        senior_bh = is_bo_huang_senior(r)
        auths = r["authors"]
        if len(auths) < 2:
            continue
        for idx, a in enumerate(auths):
            fn, ln = norm_author_key(a)
            if len(fn) < 3 or len(ln) < 2:
                continue
            if (fn, ln) in NON_DISCIPLE_SKIP:
                continue
            st = disciple_stats[(fn, ln)]
            if not st["display_name"]:
                st["display_name"] = a["full"]
            st["total_bh_any"] += 1
            if r["year"]:
                st["years"].append(r["year"])
            st["journals"][r["journal"]] += 1
            for af in a["affs"]:
                st["affs"][af[:160]] += 1
            if senior_bh:
                st["total_bh_senior"] += 1
                if idx == 0 or a["eq"]:
                    st["first_count"] += 1
                    st["pmids"].append(r["pmid"])
                elif idx == 1:
                    st["second_count"] += 1
                    st["pmids"].append(r["pmid"])
                elif idx == 2 and len(auths) >= 6:
                    # capture frequent early co-authors too
                    pass

    # Rank by (first_count * 2 + second_count, total_bh_senior)
    ranked = sorted(
        disciple_stats.items(),
        key=lambda kv: (kv[1]["first_count"] * 2 + kv[1]["second_count"], kv[1]["total_bh_senior"]),
        reverse=True,
    )
    print("\n[STEP 1B] Top 25 recurring first/co-first/second authors on Bo Huang senior papers:")
    top_candidates = []
    for i, ((fn, ln), st) in enumerate(ranked[:25], 1):
        yr_range = f"{min(st['years'])}-{max(st['years'])}" if st["years"] else "?"
        top_aff = st["affs"].most_common(1)[0][0] if st["affs"] else ""
        print(f"  {i:2d}. {st['display_name']:20s} | 1st/co1={st['first_count']:2d} 2nd={st['second_count']:2d} tot_bh_sr={st['total_bh_senior']:2d} | {yr_range} | {top_aff[:75]}")
        top_candidates.append({
            "key": f"{fn}_{ln}",
            "fore": fn,
            "last": ln,
            "display_name": st["display_name"],
            "first_count": st["first_count"],
            "second_count": st["second_count"],
            "total_bh_senior": st["total_bh_senior"],
            "total_bh_any": st["total_bh_any"],
            "years": [min(st["years"]), max(st["years"])] if st["years"] else [],
            "top_aff": top_aff,
            "bh_first_pmids": st["pmids"],
        })

    # Save raw Bo Huang corpus and mined disciples
    with open(os.path.join(BASE, "bh_disambiguated_corpus.json"), "w", encoding="utf-8") as f:
        json.dump(bh_verified, f, ensure_ascii=False, indent=2)
    with open(os.path.join(BASE, "bh_top_disciples.json"), "w", encoding="utf-8") as f:
        json.dump(top_candidates, f, ensure_ascii=False, indent=2)

    print(f"\nSaved bh_disambiguated_corpus.json ({len(bh_verified)} papers) and bh_top_disciples.json ({len(top_candidates)} candidates).")

if __name__ == "__main__":
    main()

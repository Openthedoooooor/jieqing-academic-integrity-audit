import json
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path
import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE = Path("/home/auditor/10T3/paper_audit")
OUT = BASE / "cluster_C8_4errata_labs"
OUT.mkdir(parents=True, exist_ok=True)

S = requests.Session()
retry = Retry(total=4, connect=4, read=4, backoff_factor=1.0, status_forcelist=[429, 500, 502, 503, 504], raise_on_status=False)
S.mount("https://", HTTPAdapter(max_retries=retry))
S.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"})


def safe_get(url, params=None, timeout=30, retries=4):
    for i in range(retries):
        try:
            r = S.get(url, params=params, timeout=timeout, allow_redirects=True)
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.2 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(1.2 * (i + 1))
    return None


def efetch_pubmed_xml(pmids):
    if not pmids:
        return {}
    out = {}
    for st in range(0, len(pmids), 50):
        chunk = pmids[st:st + 50]
        r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                     params={"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}, timeout=40)
        if not r or r.status_code != 200:
            continue
        try:
            root = ET.fromstring(r.text)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = art.findtext(".//MedlineCitation/PMID") or ""
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = art.findtext(".//Journal/Title") or art.findtext(".//Journal/ISOAbbreviation") or ""
            year = art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate") or ""
            ym = re.search(r"(19|20)\d{2}", year)
            year_int = int(ym.group(0)) if ym else None
            abs_parts = ["".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText")]
            abstract = " ".join(abs_parts).strip()
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType")
                if t == "doi":
                    doi = (aid.text or "").strip()
                elif t == "pmc":
                    pmcid = (aid.text or "").strip()
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            cc_list = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                cc_list.append({
                    "ref_type": cc.attrib.get("RefType", ""),
                    "ref_pmid": cc.findtext("PMID") or "",
                    "ref_source": cc.findtext("RefSource") or "",
                })
            authors = []
            affs = []
            for au in art.findall(".//AuthorList/Author"):
                ln = au.findtext("LastName") or ""
                fn = au.findtext("ForeName") or ""
                au_affs = [a.text.strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
                authors.append({"name": f"{fn} {ln}".strip(), "affiliations": au_affs})
                affs.extend(au_affs)
            out[pmid] = {
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": title,
                "journal": journal,
                "pub_year": year_int,
                "pub_types": pub_types,
                "abstract": abstract,
                "comments_corrections": cc_list,
                "authors": authors,
                "affiliations": list(dict.fromkeys(affs)),
            }
        time.sleep(0.35)
    return out


def fetch_erratum_fulltext(pmid, pmcid, doi):
    """Fetch full text of an erratum / correction notice from PMC XML, Nature, Springer, Oxford, Wiley, or PubMed."""
    texts = []
    src = ""
    if pmcid:
        num = pmcid.upper().replace("PMC", "")
        r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": num}, timeout=30)
        if r and r.status_code == 200 and "<article" in r.text:
            body = re.search(r"<body.*?</body>", r.text, re.S)
            if body:
                txt = " ".join(re.sub(r"<[^>]+>", " ", body.group(0)).split())
                if len(txt) > 40:
                    return txt[:2500], f"PMC:{pmcid}"
    if doi:
        dl = doi.lower()
        url = None
        if dl.startswith("10.1038/"):
            url = f"https://www.nature.com/articles/{doi.split('10.1038/')[1]}"
        elif dl.startswith("10.1186/") or dl.startswith("10.1007/"):
            url = f"https://doi.org/{doi}"
        else:
            url = f"https://doi.org/{doi}"
        r = safe_get(url, timeout=25)
        if r and r.status_code == 200:
            soup = BeautifulSoup(r.text, "lxml")
            # Try article body / main content
            for sel in ["div.c-article-body", "article", "main", "div.article-section__content", "div.article-body"]:
                el = soup.select_one(sel)
                if el:
                    txt = " ".join(el.get_text(" ", strip=True).split())
                    if len(txt) > 60:
                        return txt[:2500], f"WEB:{r.url}"
    return "", "NONE"


def classify_erratum_text(text, title=""):
    """Classify an erratum strictly and fairly into substantive vs clerical categories."""
    blob = (title + " " + text).lower()
    if not text.strip():
        return "UNFETCHED_NEEDS_CHECK", "Notice text unavailable via public API/web"
    img_fig_kw = [
        "duplicat", "misplac", "wrong image", "incorrect image", "inadvertently", "mistakenly",
        "western blot", "micrograph", "panel", "flow cytometry", "histolog", "fluorescence",
        "figure", "fig.", "extended data fig", "supplementary fig", "image", "blot", "gel",
        "overlap", "copied", "reused", "spliced", "representative image", "mislabel", "swapped",
    ]
    data_kw = [
        "source data", "raw data", "table", "statistical", "p value", "p-value", "calculation",
        "quantification", "sequence", "primer", "plasmid", "reagent", "cell line", "data in", "values in",
    ]
    clerical_kw = [
        "affiliation", "funding", "grant number", "acknowledgement", "acknowledgment", "competing interest",
        "author name", "spelling", "corresponding author", "order of authors", "equal contribution",
        "co-first", "email", "address", "typo", "typographical", "omitted from the author", "grant",
        "national natural science foundation",
    ]
    has_img = any(k in blob for k in img_fig_kw)
    has_data = any(k in blob for k in data_kw)
    has_clerical = any(k in blob for k in clerical_kw)
    if has_img and ("duplicat" in blob or "overlap" in blob or "wrong image" in blob or "incorrect image" in blob or "misplac" in blob or "mistakenly" in blob or "inadvertently" in blob or "swapped" in blob or "replaced" in blob):
        return "IMAGE_OR_FIGURE_CORRECTION", "Explicitly corrects figure/image/panel placement, duplication, or replacement"
    if has_img:
        return "FIGURE_OR_VISUAL_CORRECTION", "Corrects figure/panel/legend content"
    if has_data:
        return "DATA_OR_TEXT_CORRECTION", "Corrects numerical data, table, sequence, or methods text"
    if has_clerical:
        return "CLERICAL_AUTHOR_FUNDING_AFFILIATION", "Pure clerical correction (affiliation, funding/grant number, author list, or typo)"
    return "OTHER_CORRECTION", "Requires human review of excerpt"


# 1. Read exact seed_cohort_snapshot.json & inspect ALL flagged errata for the 3 labs
seed = json.load(open(OUT / "seed_cohort_snapshot.json", encoding="utf-8"))
print("=== INSPECTING ALL FLAGGED ERRATA IN JIEQING_PIS.JSON ===")
for pi in seed["pis"]:
    print(f"\nPI {pi['canonical_pi']} ({pi['grant_id']}) | erratum_count={pi['erratum_count']}:")
    for fp in pi.get("flagged_papers", []):
        print(" ", fp)

# Collect ALL erratum PMIDs (both from seed AND by expanding PubMed search for each PI's 2016-2026 papers!)
# Let's run strict disambiguated PubMed ESearch for each PI's 2016-2026 portfolio (Ring 1-2 expansion!)
PI_SPECS = [
    {
        "lab_id": "C8_1_Yanan_Du_Tsinghua",
        "grant_id": "82125018",
        "pi_name": "Yanan Du",
        "email": "duyanan@tsinghua.edu.cn",
        "pubmed_queries": [
            '("Du Y"[Author] OR "Du Yanan"[Author] OR "Yanan Du"[Author]) AND ("Tsinghua"[Affiliation] OR "duyanan@tsinghua.edu.cn"[Affiliation]) AND 2016:2026[dp]',
            '82125018[Grant Number]',
        ],
        "aff_must_match": ["tsinghua", "duyanan@tsinghua"],
        "aff_exclude": [],
        "extra_dois": ["10.1073/pnas.1411295111"],
    },
    {
        "lab_id": "C8_2_Yang_Yu_PKU3H",
        "grant_id": "82225019",
        "pi_name": "Yang Yu",
        "email": "yuyang5012@hotmail.com",
        "pubmed_queries": [
            '("Yu Y"[Author] OR "Yu Yang"[Author] OR "Yang Yu"[Author]) AND ("Peking University Third Hospital"[Affiliation] OR "yuyang5012@hotmail.com"[Affiliation]) AND ("Reproductive"[Affiliation] OR "Stem Cell"[Affiliation] OR "Obstetrics"[Affiliation] OR "Gynecology"[Affiliation] OR "Embryo"[Title/Abstract] OR "Oocyte"[Title/Abstract] OR "Ovarian"[Title/Abstract] OR "Endometrial"[Title/Abstract] OR "Stem Cell"[Title/Abstract] OR "yuyang5012@hotmail.com"[Affiliation]) AND 2016:2026[dp]',
            '82225019[Grant Number]',
        ],
        "aff_must_match": ["peking university third hospital", "yuyang5012@hotmail.com", "third hospital, peking university"],
        "aff_exclude": ["peking university first hospital", "tumor chemotherapy", "radiation sickness", "urology", "orthoped", "cardiol", "radiol"],
        "extra_dois": [],
    },
    {
        "lab_id": "C8_3_Dali_Li_ECNU",
        "grant_id": "32025023",
        "pi_name": "Dali Li",
        "email": "dlli@bio.ecnu.edu.cn",
        "pubmed_queries": [
            '("Li D"[Author] OR "Li Dali"[Author] OR "Dali Li"[Author]) AND ("East China Normal University"[Affiliation] OR "dlli@bio.ecnu.edu.cn"[Affiliation]) AND ("Biomedical"[Affiliation] OR "Life Sciences"[Affiliation] OR "Genome Editing"[Affiliation] OR "Regulatory Biology"[Affiliation] OR "CRISPR"[Title/Abstract] OR "base edit"[Title/Abstract] OR "Cas9"[Title/Abstract] OR "Cas12"[Title/Abstract] OR "dlli@bio.ecnu.edu.cn"[Affiliation]) AND 2016:2026[dp]',
            '32025023[Grant Number]',
        ],
        "aff_must_match": ["east china normal university", "dlli@bio.ecnu.edu.cn", "ecnu"],
        "aff_exclude": ["geography", "chemistry", "physics", "computer", "psychology", "education", "ecology"],
        "extra_dois": [],
    },
]


def esearch_pubmed(term, retmax=250):
    r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                 params={"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"}, timeout=30)
    if r and r.status_code == 200:
        return r.json().get("esearchresult", {}).get("idlist", [])
    return []


def is_valid_pi_paper(rec, spec):
    """Strict disambiguation: verify target PI appears as author AND affiliation matches lab (not homonym!)."""
    pi_last, pi_first = spec["pi_name"].split()[-1].lower(), spec["pi_name"].split()[0].lower()
    email = spec["email"].lower()
    all_aff_str = " | ".join(rec.get("affiliations", [])).lower()

    # Check if exact email appears anywhere -> 100% confirmed!
    if email in all_aff_str:
        return True, "exact_email_match"

    # Check grant number (from seed cohort)
    if rec.get("_from_grant_seed"):
        return True, "nsfc_jieqing_grant_seed"

    # Check author list for exact PI name ("Yanan Du", "Yang Yu", "Dali Li")
    matched_author = None
    for au in rec.get("authors", []):
        nm = au["name"].lower()
        parts = nm.split()
        if len(parts) >= 2 and parts[-1] == pi_last and (parts[0] == pi_first or (parts[0].replace("-", "") == pi_first)):
            matched_author = au
            break
    if not matched_author:
        return False, "author_not_exact_fullname"

    au_aff = " | ".join(matched_author.get("affiliations", [])).lower()
    check_aff = au_aff if au_aff else all_aff_str
    if not any(m in check_aff for m in spec["aff_must_match"]):
        return False, "affiliation_mismatch"
    if any(ex in check_aff for ex in spec["aff_exclude"]):
        return False, "excluded_department_homonym"
    # For Yang Yu (super common name!), additionally require reproductive/stem-cell/embryo/aging/clinical stem cell lab marker
    if spec["grant_id"] == "82225019":
        lab_kw = ["stem cell", "reproductive", "obstetrics", "gynecology", "qiao", "embryo", "oocyte", "ovarian", "endometri", "pluripoten", "yuyang5012", "huntington", "gamete", "fertility"]
        blob = (check_aff + " " + rec.get("title", "") + " " + rec.get("abstract", "") + " " + " ".join(a["name"] for a in rec.get("authors", []))).lower()
        if not any(k in blob for k in lab_kw):
            return False, "yang_yu_non_repro_stemcell"
    return True, "name_and_lab_affiliation_verified"


all_portfolios = {}
all_errata_records = []

for spec in PI_SPECS:
    gid = spec["grant_id"]
    print(f"\n================ {spec['lab_id']} (Grant {gid}) ================")
    seed_pmids = {str(p["pmid"]) for p in seed["papers_by_grant"].get(gid, []) if p.get("pmid")}
    # Also include linked ErratumIn / ErratumFor PMIDs from seed
    linked_seed_pmids = set()
    for p in seed["papers_by_grant"].get(gid, []):
        for cc in p.get("comments_corrections", []) or []:
            if cc.get("ref_pmid"):
                linked_seed_pmids.add(str(cc["ref_pmid"]))

    pmids = set(seed_pmids) | linked_seed_pmids
    for q in spec["pubmed_queries"]:
        found = esearch_pubmed(q, retmax=250)
        print(f"  ESearch ({len(found)} hits): {q[:90]}...")
        pmids.update(found)
        time.sleep(0.35)
    # Extra DOIs (e.g. PNAS 2014/2026 retraction)
    for edoi in spec["extra_dois"]:
        found = esearch_pubmed(f'"{edoi}"[DOI]', retmax=10)
        pmids.update(found)

    print(f"  Fetching PubMed metadata for {len(pmids)} candidate PMIDs...")
    recs = efetch_pubmed_xml(sorted(pmids))
    # Mark seed PMIDs
    for sp in seed_pmids:
        if sp in recs:
            recs[sp]["_from_grant_seed"] = True

    # Collect any NEW ErratumIn / RetractionIn PMIDs discovered from expanded portfolio
    extra_notice_pmids = set()
    for r in recs.values():
        for cc in r.get("comments_corrections", []):
            if cc["ref_type"] in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "ErratumFor", "RetractionOf"):
                if cc["ref_pmid"] and cc["ref_pmid"] not in recs:
                    extra_notice_pmids.add(cc["ref_pmid"])
    if extra_notice_pmids:
        print(f"  Fetching {len(extra_notice_pmids)} linked erratum/retraction notice PMIDs...")
        recs.update(efetch_pubmed_xml(sorted(extra_notice_pmids)))

    verified_papers = []
    errata_notices = []
    retraction_notices = []
    rejected_count = 0

    for pmid, r in sorted(recs.items(), key=lambda kv: (kv[1].get("pub_year") or 0, kv[0]), reverse=True):
        pt_low = [t.lower() for t in r.get("pub_types", [])]
        is_erratum_notice = "published erratum" in pt_low or r["title"].lower().startswith(("author correction:", "correction:", "correction to:", "erratum", "corrigendum"))
        is_retraction_notice = "retraction of publication" in pt_low or r["title"].lower().startswith(("retraction for", "retraction:", "retraction note"))

        # Validate authorship (for notice records, check either notice authors OR target paper authors!)
        ok, reason = is_valid_pi_paper(r, spec)
        if not ok and (is_erratum_notice or is_retraction_notice):
            # Check linked original article
            for cc in r.get("comments_corrections", []):
                if cc["ref_type"] in ("ErratumFor", "RetractionOf") and cc["ref_pmid"] in recs:
                    ok2, reason2 = is_valid_pi_paper(recs[cc["ref_pmid"]], spec)
                    if ok2:
                        ok, reason = True, f"linked_to_verified_paper:{cc['ref_pmid']}"
                        break
        if not ok:
            # Allow explicitly requested extra_dois (e.g. PNAS 10.1073/pnas.1411295111)
            if r.get("doi", "").lower() in [d.lower() for d in spec["extra_dois"]]:
                ok, reason = True, "explicit_target_doi"
            else:
                rejected_count += 1
                continue

        r["disambiguation_reason"] = reason
        r["is_retracted_paper"] = ("retracted publication" in pt_low) or any(cc["ref_type"] == "RetractionIn" for cc in r.get("comments_corrections", []))
        r["has_erratum"] = any(cc["ref_type"] == "ErratumIn" for cc in r.get("comments_corrections", []))
        r["in_jieqing_seed"] = pmid in seed_pmids

        if is_erratum_notice:
            errata_notices.append(r)
        elif is_retraction_notice:
            retraction_notices.append(r)
        else:
            verified_papers.append(r)

    print(f"  VERIFIED: papers={len(verified_papers)}, errata_notices={len(errata_notices)}, retraction_notices={len(retraction_notices)}, rejected_homonyms={rejected_count}")

    # Fetch and classify EVERY erratum notice AND retraction notice!
    classified_notices = []
    for nr in errata_notices + retraction_notices:
        txt, src = fetch_erratum_fulltext(nr["pmid"], nr.get("pmcid", ""), nr.get("doi", ""))
        if not txt and nr.get("abstract"):
            txt, src = nr["abstract"], "PUBMED_ABSTRACT"
        is_ret = "retraction" in nr["title"].lower() or any("retraction of publication" == t.lower() for t in nr.get("pub_types", []))
        if is_ret:
            cat, rationale = "RETRACTION_NOTICE", "Formal article retraction notice"
        else:
            cat, rationale = classify_erratum_text(txt, nr["title"])
        target_pmid = ""
        target_doi = ""
        target_title = ""
        for cc in nr.get("comments_corrections", []):
            if cc["ref_type"] in ("ErratumFor", "RetractionOf"):
                target_pmid = cc["ref_pmid"]
                if target_pmid in recs:
                    target_doi = recs[target_pmid].get("doi", "")
                    target_title = recs[target_pmid].get("title", "")
        entry = {
            "lab_id": spec["lab_id"],
            "grant_id": gid,
            "pi_name": spec["pi_name"],
            "notice_type": "RETRACTION" if is_ret else "ERRATUM",
            "in_jieqing_seed_4errata": (nr["pmid"] in seed_pmids) or (target_pmid in seed_pmids),
            "notice_pmid": nr["pmid"],
            "notice_pmcid": nr.get("pmcid", ""),
            "notice_doi": nr.get("doi", ""),
            "notice_year": nr.get("pub_year"),
            "journal": nr.get("journal", ""),
            "notice_title": nr.get("title", ""),
            "target_pmid": target_pmid,
            "target_doi": target_doi,
            "target_title": target_title,
            "classification": cat,
            "rationale": rationale,
            "text_source": src,
            "notice_excerpt": txt[:900],
        }
        classified_notices.append(entry)
        all_errata_records.append(entry)
        print(f"    [{entry['notice_type']}] PMID={nr['pmid']} ({nr.get('pub_year')}) seed={entry['in_jieqing_seed_4errata']} | {cat} | {nr.get('doi')} -> target={target_doi}")
        if txt:
            print(f"      excerpt: {txt[:220]}...")
        time.sleep(0.3)

    all_portfolios[spec["lab_id"]] = {
        "spec": spec,
        "verified_papers_count": len(verified_papers),
        "verified_unretracted_2016_2026_count": sum(1 for p in verified_papers if not p["is_retracted_paper"] and (p.get("pub_year") or 2020) >= 2016),
        "rejected_homonyms": rejected_count,
        "papers": verified_papers,
        "notices": classified_notices,
    }

with open(OUT / "c8_portfolios_and_errata.json", "w", encoding="utf-8") as f:
    json.dump({"portfolios": all_portfolios, "all_notices": all_errata_records}, f, indent=2, ensure_ascii=False)
print("\nSaved c8_portfolios_and_errata.json!")

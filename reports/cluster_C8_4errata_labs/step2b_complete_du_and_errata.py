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


def esearch_pubmed(term, retmax=500):
    r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                 params={"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"}, timeout=30)
    if r and r.status_code == 200:
        d = r.json().get("esearchresult", {})
        return int(d.get("count", 0)), d.get("idlist", [])
    return 0, []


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
            doi, pmcid = "", ""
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
            authors, affs = [], []
            for au in art.findall(".//AuthorList/Author"):
                ln = au.findtext("LastName") or ""
                fn = au.findtext("ForeName") or ""
                au_affs = [a.text.strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
                authors.append({"name": f"{fn} {ln}".strip(), "affiliations": au_affs})
                affs.extend(au_affs)
            out[pmid] = {
                "pmid": pmid, "pmcid": pmcid, "doi": doi, "title": title, "journal": journal,
                "pub_year": year_int, "pub_types": pub_types, "abstract": abstract,
                "comments_corrections": cc_list, "authors": authors,
                "affiliations": list(dict.fromkeys(affs)),
            }
        time.sleep(0.35)
    return out


data = json.load(open(OUT / "c8_portfolios_and_errata.json", encoding="utf-8"))

# 1. Fix Yanan Du truncation! Query EXACT "Yanan Du" without "Du Y" noise!
du_lab = data["portfolios"]["C8_1_Yanan_Du_Tsinghua"]
existing_du_pmids = {p["pmid"] for p in du_lab["papers"]} | {n["notice_pmid"] for n in du_lab["notices"]}
cnt, exact_du = esearch_pubmed('("Du, Yanan"[Author] OR "Yanan Du"[Author] OR "duyanan@tsinghua.edu.cn"[Affiliation]) AND ("Tsinghua"[Affiliation] OR "duyanan@tsinghua.edu.cn"[Affiliation]) AND 2016:2026[dp]', retmax=500)
print(f"Exact Yanan Du Tsinghua 2016-2026 ESearch: count={cnt}, returned={len(exact_du)}")
missing_du = [p for p in exact_du if p not in existing_du_pmids]
print(f"Missing Yanan Du PMIDs not in earlier 250-capped run: {len(missing_du)}")
if missing_du:
    recs = efetch_pubmed_xml(missing_du)
    # Also fetch any linked notices for these missing papers
    extra_n = set()
    for r in recs.values():
        for cc in r.get("comments_corrections", []):
            if cc["ref_type"] in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn") and cc["ref_pmid"] and cc["ref_pmid"] not in existing_du_pmids and cc["ref_pmid"] not in recs:
                extra_n.add(cc["ref_pmid"])
    if extra_n:
        print(f"  + {len(extra_n)} new linked notices for Yanan Du: {extra_n}")
        recs.update(efetch_pubmed_xml(sorted(extra_n)))
    added_p = 0
    new_notices = []
    for pmid, r in recs.items():
        pt_low = [t.lower() for t in r.get("pub_types", [])]
        is_err = "published erratum" in pt_low or r["title"].lower().startswith(("author correction:", "correction:", "correction to:", "erratum", "corrigendum"))
        is_ret = "retraction of publication" in pt_low or r["title"].lower().startswith(("retraction for", "retraction:", "retraction note"))
        r["disambiguation_reason"] = "exact_yanan_du_tsinghua_uncapped"
        r["is_retracted_paper"] = ("retracted publication" in pt_low) or any(cc["ref_type"] == "RetractionIn" for cc in r.get("comments_corrections", []))
        r["has_erratum"] = any(cc["ref_type"] == "ErratumIn" for cc in r.get("comments_corrections", []))
        r["in_jieqing_seed"] = False
        if is_err or is_ret:
            new_notices.append(r)
        else:
            # verify Yanan Du is actually in author list
            if any(a["name"].lower() in ("yanan du", "ya-nan du") for a in r.get("authors", [])) or "duyanan@tsinghua" in " ".join(r.get("affiliations", [])).lower():
                du_lab["papers"].append(r)
                added_p += 1
    du_lab["verified_papers_count"] = len(du_lab["papers"])
    du_lab["verified_unretracted_2016_2026_count"] = sum(1 for p in du_lab["papers"] if not p["is_retracted_paper"] and (p.get("pub_year") or 2020) >= 2016)
    print(f"Added {added_p} verified Yanan Du papers! New total={du_lab['verified_papers_count']}, unretracted 2016-2026={du_lab['verified_unretracted_2016_2026_count']}")
    if new_notices:
        print("NEW YANAN DU NOTICES FOUND:")
        for nr in new_notices:
            print(" ", nr["pmid"], nr["pub_year"], nr["doi"], nr["title"])
            du_lab["notices"].append({
                "lab_id": "C8_1_Yanan_Du_Tsinghua", "grant_id": "82125018", "pi_name": "Yanan Du",
                "notice_type": "RETRACTION" if "retraction" in nr["title"].lower() else "ERRATUM",
                "in_jieqing_seed_4errata": False, "notice_pmid": nr["pmid"], "notice_pmcid": nr.get("pmcid", ""),
                "notice_doi": nr.get("doi", ""), "notice_year": nr.get("pub_year"), "journal": nr.get("journal", ""),
                "notice_title": nr.get("title", ""),
                "target_pmid": next((c["ref_pmid"] for c in nr.get("comments_corrections", []) if c["ref_type"] in ("ErratumFor", "RetractionOf")), ""),
                "target_doi": "", "target_title": "", "classification": "UNFETCHED_NEEDS_CHECK",
                "rationale": "Newly discovered in uncapped search", "text_source": "NEW", "notice_excerpt": nr.get("abstract", "")[:900],
            })

# 2. Also check exact counts for Yang Yu and Dali Li to ensure neither was truncated
for label, q in [
    ("Yang Yu", '("Yu, Yang"[Author] OR "Yang Yu"[Author] OR "yuyang5012@hotmail.com"[Affiliation]) AND "Peking University Third Hospital"[Affiliation] AND 2016:2026[dp]'),
    ("Dali Li", '("Li, Dali"[Author] OR "Dali Li"[Author] OR "dlli@bio.ecnu.edu.cn"[Affiliation]) AND "East China Normal University"[Affiliation] AND 2016:2026[dp]'),
]:
    c, ids = esearch_pubmed(q, retmax=500)
    print(f"Sanity check uncapped ESearch {label}: total_count={c}")

# 3. Print FULL details of EVERY notice across all 3 labs + PI author position on target paper!
print("\n================ COMPLETE NOTICE & AUTHOR-ROLE AUDIT ================")
all_papers_by_pmid = {}
for lab_id, pdata in data["portfolios"].items():
    for p in pdata["papers"]:
        all_papers_by_pmid[p["pmid"]] = p

for lab_id, pdata in data["portfolios"].items():
    pi_name = pdata["spec"]["pi_name"].lower()
    email = pdata["spec"]["email"].lower()
    print(f"\n--- {lab_id} (papers={pdata['verified_papers_count']}, unretracted_16_26={pdata['verified_unretracted_2016_2026_count']}, notices={len(pdata['notices'])}) ---")
    for n in pdata["notices"]:
        tp = all_papers_by_pmid.get(n["target_pmid"])
        role = "UNKNOWN_TARGET_NOT_IN_16_26"
        if tp:
            aus = tp.get("authors", [])
            idx = next((i for i, a in enumerate(aus) if a["name"].lower() == pi_name), -1)
            has_em = any(email in " ".join(a.get("affiliations", [])).lower() for a in aus)
            if idx == len(aus) - 1 or (idx >= max(0, len(aus) - 3) and has_em):
                role = f"SENIOR/CORR (pos {idx+1}/{len(aus)}, email={has_em})"
            elif idx >= 0:
                role = f"CO-AUTHOR (pos {idx+1}/{len(aus)}, email={has_em})"
            else:
                role = f"NOT_EXACT_MATCH (n_au={len(aus)})"
        n["pi_role_on_target"] = role
        print(f"  [{n['notice_type']}] PMID={n['notice_pmid']} ({n['notice_year']}) seed={n['in_jieqing_seed_4errata']} | role={role}")
        print(f"    DOI={n['notice_doi']} -> target_pmid={n['target_pmid']} target_doi={n['target_doi']}")
        print(f"    CAT={n['classification']} | SRC={n['text_source']}")
        print(f"    FULL_EXCERPT: {n['notice_excerpt']}")

# Save updated JSON
data["all_notices"] = [n for p in data["portfolios"].values() for n in p["notices"]]
with open(OUT / "c8_portfolios_and_errata.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print("\nUpdated c8_portfolios_and_errata.json!")

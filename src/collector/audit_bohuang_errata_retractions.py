#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bo Huang (黄波, CAMS IBMS / PUMC / Tongji HUST / Mount Sinai) Complete 25-Year
Retraction, Expression of Concern (EOC), Erratum, Author Correction & Corrigendum Audit.
Runs on R1 (fast network + zero local load).
"""

import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

HEADERS = {
    "User-Agent": "ScientificIntegrityAudit/3.0 (mailto:integrity-audit@example.org)",
    "Accept": "application/json, application/xml, text/html",
}

OUT_DIR = os.path.expanduser("~/bh_errata_retractions")
os.makedirs(OUT_DIR, exist_ok=True)


def http_get(url, timeout=25, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="replace"), r.status
        except Exception as e:
            if i == retries - 1:
                return "", 0
            time.sleep(0.8 * (i + 1))
    return "", 0


def pubmed_esearch(term, retmax=500):
    u = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json"
        f"&retmax={retmax}&term=" + urllib.parse.quote(term)
    )
    txt, st = http_get(u)
    if not txt:
        return []
    try:
        return json.loads(txt).get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []


def pubmed_efetch_batch(pmids):
    """Fetch full PubMed XML articles in batches of 100."""
    articles = {}
    pmids = [str(x).strip() for x in pmids if re.fullmatch(r"\d{7,9}", str(x).strip())]
    for i in range(0, len(pmids), 100):
        chunk = pmids[i : i + 100]
        u = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id="
            + ",".join(chunk)
        )
        txt, st = http_get(u, timeout=40)
        if not txt:
            continue
        try:
            root = ET.fromstring(txt)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            if not pmid:
                continue
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/Title") or art.findtext(".//MedlineJournalInfo/MedlineTA") or "").strip()
            year = (
                art.findtext(".//Journal/JournalIssue/PubDate/Year")
                or (art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
                or ""
            ).strip()
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi" and not doi:
                    doi = (aid.text or "").strip().lower()
                elif t == "pmc" and not pmcid:
                    pmcid = (aid.text or "").strip().upper()
            authors = []
            affils = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                ini = (au.findtext("Initials") or "").strip()
                name = f"{fn} {ln}".strip() if fn else f"{ln} {ini}".strip()
                au_affs = [(a.text or "").strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
                authors.append({"name": name, "last": ln, "fore": fn, "affils": au_affs})
                affils.extend(au_affs)
            pub_types = [(pt.text or "").strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            cc_list = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rtype = cc.attrib.get("RefType", "")
                ref_pmid = (cc.findtext("PMID") or "").strip()
                ref_src = (cc.findtext("RefSource") or "").strip()
                note = (cc.findtext("Note") or "").strip()
                cc_list.append({"reftype": rtype, "pmid": ref_pmid, "refsource": ref_src, "note": note})
            abstract = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
            articles[pmid] = {
                "pmid": pmid,
                "doi": doi,
                "pmcid": pmcid,
                "title": title,
                "journal": journal,
                "year": year,
                "authors": authors,
                "affils_blob": " | ".join(affils),
                "pub_types": pub_types,
                "comments_corrections": cc_list,
                "abstract": abstract,
            }
        time.sleep(0.35)
    return articles


def is_true_bo_huang(art):
    """Strict disambiguation for Bo Huang (CAMS IBMS / PUMC / Tongji HUST / Mount Sinai tumor immunology)."""
    # Must actually have an author named Bo Huang (or Huang B)
    bh_pos = []
    n_au = len(art["authors"])
    all_names = " | ".join(a["name"].lower() for a in art["authors"])
    for idx, a in enumerate(art["authors"], 1):
        ln = a["last"].lower()
        fn = a["fore"].lower()
        if ln == "huang" and (fn == "bo" or fn == "b" or fn == "b."):
            bh_pos.append((idx, a))
    if not bh_pos:
        return False, "", ""

    aff_low = art["affils_blob"].lower()
    bh_aff_low = " | ".join(" ".join(a["affils"]).lower() for _, a in bh_pos)
    title_low = art["title"].lower()
    abs_low = art["abstract"].lower()
    blob = f"{aff_low} {title_low} {abs_low}"

    # Hard namesake rejections (UCSF Bo Huang microscopy, CUHK Bo Huang geography, etc.)
    bad_affs = [
        "san francisco", "ucsf", "california, san francisco", "chinese university of hong kong",
        "cuhk", "remote sensing", "land surface", "satellite", "super-resolution", "storm",
        "cryo-em", "university of calgary", "singapore", "fudan", "shanghai jiao tong",
        "zhejiang university", "sichuan university", "sun yat-sen", "nanjing", "shandong",
        "central south", "harbin", "jilin", "xi'an jiaotong", "beijing institute of technology",
        "tsinghua", "peking university", "wuhan university"
    ]
    # Note: Bo Huang can collaborate with PKU/ZJU/SYSU/etc. ONLY if CAMS/PUMC/Tongji/HUST or core co-authors are present!
    positive_insts = [
        "chinese academy of medical sciences", "peking union medical college",
        "institute of basic medical sciences", "tongji medical college",
        "huazhong university of science and technology", "state key laboratory of medical molecular biology",
        "clinical immunology center", "mount sinai"
    ]
    core_coauthors = [
        "ke tang", "huafeng zhang", "yuying liu", "jiadi lv", "jingwei ma", "xiaoyu liang",
        "zuo-hua feng", "zuohua feng", "guimei zhang", "gui-mei zhang", "shu-hsia chen",
        "xuetao cao", "zhuo-wei hu", "zhuowei hu", "zhenfeng zhang", "wei-min tong",
        "nannan zhou", "shuya lu", "pin-yi chen", "pinyi chen", "jing xie", "yabo zhou",
        "liang tang", "haizeng zhang", "dengpan wu", "weiwei yu", "jing liu"
    ]

    has_pos_inst = any(k in bh_aff_low for k in positive_insts) or any(k in aff_low for k in positive_insts)
    has_core_co = any(c in all_names for c in core_coauthors)
    # Reject UCSF/CUHK/geoscience unconditionally unless core coauthor present
    if any(k in bh_aff_low for k in ("san francisco", "ucsf", "chinese university of hong kong", "geography", "geomatics")):
        return False, "", ""
    if ("mount sinai" in aff_low) and not ("shu-hsia chen" in all_names or "chen" in all_names and any(k in blob for k in ("tumor", "immune", "t cell", "macrophage", "il-", "myeloid", "cancer", "dendritic"))):
        return False, "", ""
    if not (has_pos_inst or has_core_co):
        return False, "", ""
    # Extra check: if HUST/Tongji only (no CAMS/PUMC/core coauthor), ensure biomedical immunology/tumor/biochemistry (not civil eng/optics)
    if ("huazhong university" in aff_low) and not any(k in aff_low for k in ("tongji", "biochemistry", "molecular biology", "immunology", "chinese academy of medical sciences", "peking union")) and not has_core_co:
        return False, "", ""

    pos_idx = bh_pos[-1][0]
    if pos_idx == n_au:
        role = f"Last ({pos_idx}/{n_au})"
    elif pos_idx == 1:
        role = f"First ({pos_idx}/{n_au})"
    elif pos_idx == n_au - 1:
        role = f"2nd-Last ({pos_idx}/{n_au})"
    else:
        role = f"Middle ({pos_idx}/{n_au})"
    match_why = ("POS_INST" if has_pos_inst else "") + ("+CORE_CO" if has_core_co else "")
    return True, role, match_why


def fetch_crossref(doi):
    if not doi:
        return {}
    u = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    txt, st = http_get(u, timeout=20)
    if st != 200 or not txt:
        return {}
    try:
        return json.loads(txt).get("message", {})
    except Exception:
        return {}


def fetch_notice_text(doi, pmid, pmcid):
    """Fetch exact notice wording from PMC XML / EuropePMC / Nature / Crossref / Publisher HTML."""
    snippets = []
    # 1. PubMed abstract already checked separately; try PMC XML if pmcid
    if pmcid:
        u = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}"
        txt, st = http_get(u, timeout=20)
        if st == 200 and txt:
            try:
                root = ET.fromstring(txt)
                body = " ".join("".join(el.itertext()).strip() for el in root.findall(".//body//p"))
                if body:
                    snippets.append(("PMC_BODY", re.sub(r"\s+", " ", body)[:1800]))
            except Exception:
                pass
    # 2. If Nature / Springer DOI, fetch article HTML directly!
    if doi and not snippets and (doi.startswith("10.1038/") or doi.startswith("10.1186/") or doi.startswith("10.1007/")):
        u = f"https://doi.org/{doi}"
        txt, st = http_get(u, timeout=20)
        if st == 200 and txt:
            # extract main article body paragraphs
            ps = re.findall(r"<p[^>]*>(.*?)</p>", txt, flags=re.S | re.I)
            clean_ps = []
            for p in ps:
                c = re.sub(r"<[^>]+>", " ", p)
                c = re.sub(r"\s+", " ", c).strip()
                if len(c) > 40 and not any(skip in c.lower() for skip in ("cookie", "javascript", "springer nature", "sign up for", "advertisement", "subscribe")):
                    clean_ps.append(c)
            if clean_ps:
                snippets.append(("PUBLISHER_HTML", " || ".join(clean_ps[:6])[:1800]))
    # 3. EuropePMC fullTextXML fallback
    if not snippets and pmid:
        u = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:{pmid}&format=json&resultType=core"
        txt, st = http_get(u, timeout=20)
        if st == 200 and txt:
            try:
                res = json.loads(txt).get("resultList", {}).get("result", [])
                if res:
                    ab = res[0].get("abstractText") or ""
                    if ab:
                        snippets.append(("EPMC_ABSTRACT", re.sub(r"<[^>]+>", " ", ab)[:1800]))
                    pmcid2 = res[0].get("pmcid") or ""
                    if pmcid2 and pmcid2 != pmcid:
                        u2 = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid2}/fullTextXML"
                        t2, s2 = http_get(u2, timeout=20)
                        if s2 == 200 and t2:
                            r2 = ET.fromstring(t2)
                            b2 = " ".join("".join(el.itertext()).strip() for el in r2.findall(".//body//p"))
                            if b2:
                                snippets.append(("EPMC_FULLTEXT", re.sub(r"\s+", " ", b2)[:1800]))
            except Exception:
                pass
    # 4. Crossref abstract / update text
    if not snippets and doi:
        cr = fetch_crossref(doi)
        ab = cr.get("abstract") or ""
        if ab:
            snippets.append(("CROSSREF_ABS", re.sub(r"<[^>]+>", " ", ab)[:1800]))
    return snippets


def main():
    # Step 1: Broad high-recall PubMed search across ALL Bo Huang affiliations + direct notice search
    queries = [
        '("Huang Bo"[Author] OR "Huang B"[Author]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union Medical College"[Affiliation] OR "Institute of Basic Medical Sciences"[Affiliation])',
        '("Huang Bo"[Author] OR "Huang B"[Author]) AND ("Tongji Medical College"[Affiliation] OR ("Huazhong University of Science and Technology"[Affiliation] AND ("Biochemistry"[Affiliation] OR "Immunology"[Affiliation] OR "Molecular Biology"[Affiliation])))',
        '("Huang Bo"[Author] OR "Huang B"[Author]) AND "Mount Sinai"[Affiliation] AND ("Chen"[Author] OR "tumor"[Title/Abstract] OR "immune"[Title/Abstract])',
        '("Huang Bo"[Author] OR "Huang B"[Author]) AND ("Tang Ke"[Author] OR "Zhang Huafeng"[Author] OR "Liu Yuying"[Author] OR "Feng Zuo-Hua"[Author] OR "Feng ZH"[Author] OR "Cao Xuetao"[Author] OR "Hu Zhuo-Wei"[Author])',
        '("Huang Bo"[Author]) AND (Published Erratum[Publication Type] OR Retracted Publication[Publication Type] OR Retraction of Publication[Publication Type] OR Expression of Concern[Publication Type] OR Correction[Title] OR Corrigendum[Title] OR Erratum[Title] OR Retraction[Title] OR "Expression of Concern"[Title])',
    ]
    all_pmids = set()
    for q in queries:
        ids = pubmed_esearch(q, retmax=500)
        print(f"[SEARCH] {len(ids):3d} hits | {q[:80]}...")
        all_pmids.update(ids)
        time.sleep(0.35)

    # Also load any seed PMIDs uploaded from local manifests
    seed_file = os.path.join(OUT_DIR, "local_seed_ids.json")
    seed_dois = set()
    if os.path.exists(seed_file):
        sd = json.load(open(seed_file, encoding="utf-8"))
        all_pmids.update(sd.get("pmids", []))
        seed_dois.update(sd.get("dois", []))
        print(f"[SEEDS] Loaded {len(sd.get('pmids', []))} local PMIDs and {len(seed_dois)} local DOIs")

    print(f"[FETCH] Fetching full PubMed XML for {len(all_pmids)} candidate PMIDs...")
    arts = pubmed_efetch_batch(sorted(all_pmids))
    print(f"[FETCH] Retrieved {len(arts)} PubMed articles")

    # Step 2: Filter to TRUE Bo Huang papers (strictly excluding namesakes!)
    true_bh = {}
    notice_articles = {}
    for pmid, art in arts.items():
        ok, role, why = is_true_bo_huang(art)
        if not ok:
            continue
        art["bh_role"] = role
        art["match_why"] = why
        pts = " | ".join(art["pub_types"]).lower()
        tl = art["title"].lower()
        is_notice = (
            any(k in pts for k in ("published erratum", "retraction of publication", "expression of concern"))
            or any(tl.startswith(k) for k in ("author correction:", "publisher correction:", "correction:", "corrigendum", "erratum", "retraction note:", "retraction:", "editorial expression of concern", "expression of concern"))
        )
        if is_notice:
            notice_articles[pmid] = art
        else:
            true_bh[pmid] = art

    print(f"[FILTER] True Bo Huang research articles: {len(true_bh)} | Standalone notice articles: {len(notice_articles)}")

    # Step 3: Collect ALL notice links from PubMed CommentsCorrectionsList AND Crossref updated-by!
    flagged_orig_pmids = {}  # orig_pmid -> list of notice records

    def add_flag(orig_pmid, rec):
        flagged_orig_pmids.setdefault(orig_pmid, []).append(rec)

    # 3a. From research articles' CommentsCorrectionsList
    for pmid, art in true_bh.items():
        pts = " | ".join(art["pub_types"]).lower()
        if "retracted publication" in pts:
            add_flag(pmid, {"source": "PubMed_PubType", "notice_type": "RETRACTED_PUBLICATION", "notice_pmid": "", "notice_doi": "", "refsource": ""})
        for cc in art["comments_corrections"]:
            rt = cc["reftype"]
            if rt in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "UpdateIn", "RepublishedIn", "PartialRetractionIn"):
                add_flag(pmid, {
                    "source": "PubMed_CC",
                    "notice_type": rt,
                    "notice_pmid": cc["pmid"],
                    "notice_doi": "",
                    "refsource": cc["refsource"],
                    "note": cc.get("note", ""),
                })

    # 3b. From standalone notice articles pointing back via ErratumFor / RetractionOf / ExpressionOfConcernFor
    extra_orig_pmids = set()
    for npmid, nart in notice_articles.items():
        found_target = False
        for cc in nart["comments_corrections"]:
            if cc["reftype"] in ("ErratumFor", "RetractionOf", "ExpressionOfConcernFor", "UpdateOf", "PartialRetractionOf") and cc["pmid"]:
                found_target = True
                if cc["pmid"] not in true_bh:
                    extra_orig_pmids.add(cc["pmid"])
                add_flag(cc["pmid"], {
                    "source": "PubMed_NoticeReverse",
                    "notice_type": cc["reftype"].replace("For", "In").replace("Of", "In"),
                    "notice_pmid": npmid,
                    "notice_doi": nart["doi"],
                    "refsource": f"{nart['journal']} ({nart['year']})",
                    "note": nart["title"],
                })
        if not found_target:
            add_flag("NOTICE_ONLY_" + npmid, {
                "source": "PubMed_StandaloneNotice",
                "notice_type": "STANDALONE_NOTICE",
                "notice_pmid": npmid,
                "notice_doi": nart["doi"],
                "refsource": f"{nart['journal']} ({nart['year']})",
                "note": nart["title"],
            })

    if extra_orig_pmids:
        ex_arts = pubmed_efetch_batch(sorted(extra_orig_pmids))
        for ep, eart in ex_arts.items():
            ok, role, why = is_true_bo_huang(eart)
            eart["bh_role"] = role if ok else "Check"
            eart["match_why"] = why
            true_bh[ep] = eart

    # 3c. Crossref updated-by check across ALL true Bo Huang DOIs (10 threads -> ~15s!)
    print(f"[CROSSREF] Checking Crossref updated-by across {len(true_bh)} Bo Huang papers (10 threads)...", flush=True)
    def _check_cr(item):
        pmid, art = item
        doi = art["doi"]
        if not doi:
            return pmid, []
        cr = fetch_crossref(doi)
        out = []
        for ub in cr.get("updated-by", []) or []:
            ub_doi = (ub.get("DOI") or "").strip().lower()
            ub_type = (ub.get("type") or ub.get("label") or "update").strip()
            ub_dt = ""
            if isinstance(ub.get("updated"), dict):
                dp = ub["updated"].get("date-parts", [[]])[0]
                ub_dt = "-".join(f"{x:02d}" for x in dp) if dp else ""
            out.append({
                "source": "Crossref_UpdatedBy",
                "notice_type": ub_type,
                "notice_pmid": "",
                "notice_doi": ub_doi,
                "refsource": f"Crossref {ub_dt}",
                "note": ub.get("label") or "",
            })
        return pmid, out

    with ThreadPoolExecutor(max_workers=10) as ex:
        for pmid, recs_cr in ex.map(_check_cr, sorted(true_bh.items())):
            for rcr in recs_cr:
                add_flag(pmid, rcr)
    print(f"[CROSSREF] Done! Flagged papers so far: {len(flagged_orig_pmids)}", flush=True)

    # Step 4: Fetch full PubMed XML for ALL linked notice PMIDs AND fetch exact full-text notice content!
    all_notice_pmids = set()
    for orig_pmid, recs in flagged_orig_pmids.items():
        for r in recs:
            if r.get("notice_pmid"):
                all_notice_pmids.add(r["notice_pmid"])
    notice_xml = pubmed_efetch_batch(sorted(all_notice_pmids)) if all_notice_pmids else {}

    # Deduplicate notices per original paper
    final_records = []
    for orig_pmid, recs in sorted(flagged_orig_pmids.items()):
        orig = true_bh.get(orig_pmid) or notice_articles.get(orig_pmid.replace("NOTICE_ONLY_", "")) or {}
        # Deduplicate notices by (notice_doi or notice_pmid)
        uniq_notices = {}
        for r in recs:
            np = r.get("notice_pmid", "")
            nd = r.get("notice_doi", "").lower()
            if np and np in notice_xml and not nd:
                nd = notice_xml[np].get("doi", "").lower()
            key = nd or np or (r["notice_type"] + ":" + r.get("refsource", ""))
            if key not in uniq_notices:
                nart = notice_xml.get(np, {})
                uniq_notices[key] = {
                    "notice_type_raw": r["notice_type"],
                    "notice_pmid": np,
                    "notice_doi": nd,
                    "notice_pmcid": nart.get("pmcid", ""),
                    "notice_year": nart.get("year", ""),
                    "notice_title": nart.get("title", "") or r.get("note", ""),
                    "notice_refsource": r.get("refsource", ""),
                    "notice_abstract": nart.get("abstract", ""),
                    "sources": {r["source"]},
                }
            else:
                uniq_notices[key]["sources"].add(r["source"])
                if not uniq_notices[key]["notice_pmid"] and np:
                    uniq_notices[key]["notice_pmid"] = np
                if not uniq_notices[key]["notice_doi"] and nd:
                    uniq_notices[key]["notice_doi"] = nd

        for key, ninfo in uniq_notices.items():
            # Fetch exact notice text!
            snippets = []
            if ninfo["notice_abstract"]:
                snippets.append(("PUBMED_ABSTRACT", ninfo["notice_abstract"]))
            fetched = fetch_notice_text(ninfo["notice_doi"], ninfo["notice_pmid"], ninfo["notice_pmcid"])
            snippets.extend(fetched)
            # Also query Crossref for notice DOI metadata if missing title/date
            if ninfo["notice_doi"] and (not ninfo["notice_title"] or not ninfo["notice_year"]):
                crn = fetch_crossref(ninfo["notice_doi"])
                if crn:
                    if not ninfo["notice_title"] and crn.get("title"):
                        ninfo["notice_title"] = crn["title"][0]
                    if not ninfo["notice_year"]:
                        for dk in ("published-print", "published-online", "issued", "created"):
                            dp = (crn.get(dk) or {}).get("date-parts", [[]])[0]
                            if dp:
                                ninfo["notice_year"] = str(dp[0])
                                break

            # Classify canonical notice category
            nt_blob = f"{ninfo['notice_type_raw']} {ninfo['notice_title']}".lower()
            if "retract" in nt_blob:
                cat = "RETRACTION"
            elif "concern" in nt_blob or "eoc" in nt_blob:
                cat = "EXPRESSION_OF_CONCERN"
            else:
                cat = "CORRECTION_OR_ERRATUM"

            final_records.append({
                "orig_pmid": orig_pmid,
                "orig_doi": orig.get("doi", ""),
                "orig_year": orig.get("year", ""),
                "orig_journal": orig.get("journal", ""),
                "orig_title": orig.get("title", ""),
                "bh_role": orig.get("bh_role", ""),
                "notice_category": cat,
                "notice_type_raw": ninfo["notice_type_raw"],
                "notice_pmid": ninfo["notice_pmid"],
                "notice_doi": ninfo["notice_doi"],
                "notice_pmcid": ninfo["notice_pmcid"],
                "notice_year": ninfo["notice_year"],
                "notice_title": ninfo["notice_title"],
                "notice_refsource": ninfo["notice_refsource"],
                "sources": sorted(ninfo["sources"]),
                "notice_text_snippets": snippets,
            })

    final_records.sort(key=lambda x: (
        0 if x["notice_category"] == "RETRACTION" else (1 if x["notice_category"] == "EXPRESSION_OF_CONCERN" else 2),
        -(int(x["orig_year"]) if str(x["orig_year"]).isdigit() else 0),
        x["orig_pmid"],
    ))

    out_json = os.path.join(OUT_DIR, "bohuang_errata_retractions_raw.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({
            "total_true_bohuang_career_papers_checked": len(true_bh),
            "category_counts": dict(Counter(r["notice_category"] for r in final_records)),
            "unique_flagged_papers": len({r["orig_pmid"] for r in final_records}),
            "records": final_records,
        }, f, ensure_ascii=False, indent=2)

    print("\n=== SUMMARY ===")
    print("Total true Bo Huang career papers checked:", len(true_bh))
    print("Category counts:", dict(Counter(r["notice_category"] for r in final_records)))
    print("Unique flagged papers:", len({r["orig_pmid"] for r in final_records}))
    for r in final_records:
        snip = r["notice_text_snippets"][0][1][:200] if r["notice_text_snippets"] else "(NO TEXT YET)"
        print(f" [{r['notice_category']}] {r['orig_year']} {r['orig_journal']} | PMID:{r['orig_pmid']} DOI:{r['orig_doi']} | BH:{r['bh_role']} | Notice:{r['notice_year']} DOI:{r['notice_doi']} PMID:{r['notice_pmid']} | {snip}")


if __name__ == "__main__":
    main()

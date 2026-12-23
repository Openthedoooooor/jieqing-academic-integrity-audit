import json, os, re, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

UA = "ScientificIntegrityAudit/1.0 (mailto:audit@research.org)"

def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return -1, str(e)

def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()

def check_one_paper(rec):
    doi = rec["doi"].strip()
    pmid = rec.get("pmid", "").strip()
    pmcid = rec.get("pmcid", "").strip()
    res = {
        "doi": doi,
        "pmid": pmid,
        "pmcid": pmcid,
        "pub_year": rec.get("pub_year", ""),
        "journal": rec.get("journal", ""),
        "current_status": rec.get("journal_notice_status", ""),
        "current_verdict": rec.get("redteam_verdict", ""),
        "l1_modalities": rec.get("l1_modalities", ""),
        "evidence_brief": rec.get("evidence_brief", ""),
        "notices_found": [],
    }
    notice_dois = set()

    # 1. Crossref updated-by & relation
    st, txt = fetch(f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}")
    if st == 200 and txt:
        try:
            msg = json.loads(txt).get("message", {})
            res["title_cr"] = (msg.get("title") or [""])[0]
            for ub in msg.get("updated-by", []) or []:
                nd = ub.get("DOI", "").strip().lower()
                if nd:
                    notice_dois.add((nd, ub.get("type", "updated-by"), ub.get("label", "")))
            rel = msg.get("relation", {}) or {}
            for k in ("is-corrected-by", "is-retracted-by", "has-expression-of-concern", "is-updated-by"):
                for item in rel.get(k, []) or []:
                    if item.get("id-type") == "doi" and item.get("id"):
                        notice_dois.add((item["id"].strip().lower(), k, ""))
        except Exception:
            pass

    # 2. PubMed esummary / efetch for CommentsCorrections
    if pmid:
        st, xmltxt = fetch(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml")
        if st == 200 and xmltxt:
            try:
                root = ET.fromstring(xmltxt)
                for cc in root.findall(".//CommentsCorrections"):
                    rtype = cc.attrib.get("RefType", "")
                    if rtype in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "PartialRetractionIn", "RepublishedIn", "UpdateIn"):
                        ref_pmid = ""
                        pmid_el = cc.find("PMID")
                        if pmid_el is not None and pmid_el.text:
                            ref_pmid = pmid_el.text.strip()
                        ref_src = ""
                        src_el = cc.find("RefSource")
                        if src_el is not None and src_el.text:
                            ref_src = src_el.text.strip()
                        res["notices_found"].append({
                            "source": "pubmed_comments",
                            "ref_type": rtype,
                            "notice_pmid": ref_pmid,
                            "ref_source": ref_src,
                        })
            except Exception:
                pass

    # Resolve notice DOIs from Crossref + EuropePMC + Springer Nature OA
    seen_dois = set()
    for nd, ntype, nlabel in sorted(notice_dois):
        if nd in seen_dois:
            continue
        seen_dois.add(nd)
        ninfo = {"source": "crossref", "notice_doi": nd, "type": ntype, "label": nlabel, "text": "", "notice_title": "", "notice_pmcid": "", "notice_pmid": "", "pub_date": ""}
        st2, t2 = fetch(f"https://api.crossref.org/works/{urllib.parse.quote(nd, safe='')}")
        if st2 == 200 and t2:
            try:
                m2 = json.loads(t2).get("message", {})
                ninfo["notice_title"] = (m2.get("title") or [""])[0]
                dp = (m2.get("published") or m2.get("issued") or m2.get("created") or {}).get("date-parts", [[]])[0]
                ninfo["pub_date"] = "-".join(str(x) for x in dp) if dp else ""
                if m2.get("abstract"):
                    ninfo["text"] = strip_tags(m2["abstract"])[:3000]
            except Exception:
                pass
        # EuropePMC search by notice DOI
        st3, t3 = fetch(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:{urllib.parse.quote(nd, safe='')}&format=json&resultType=core")
        if st3 == 200 and t3:
            try:
                hits = json.loads(t3).get("resultList", {}).get("result", [])
                if hits:
                    h = hits[0]
                    ninfo["notice_pmcid"] = h.get("pmcid", "")
                    ninfo["notice_pmid"] = h.get("pmid", "")
                    if not ninfo["text"] and h.get("abstractText"):
                        ninfo["text"] = strip_tags(h["abstractText"])[:3000]
                    if ninfo["notice_pmcid"]:
                        st4, xml4 = fetch(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{ninfo['notice_pmcid']}/fullTextXML")
                        if st4 == 200 and xml4 and "<body" in xml4:
                            body_m = re.search(r"<body[^>]*>(.*?)</body>", xml4, re.S)
                            if body_m:
                                ninfo["text"] = strip_tags(body_m.group(1))[:4000]
            except Exception:
                pass
        # If Springer/Nature DOI and still no text, try nature.com article HTML (100% legal OA)
        if not ninfo["text"] and nd.startswith("10.1038/"):
            slug = nd.split("10.1038/", 1)[1]
            st5, html5 = fetch(f"https://www.nature.com/articles/{slug}")
            if st5 == 200 and html5:
                # Extract main article body
                m_body = re.search(r'<div[^>]+class="[^"]*c-article-body[^"]*"[^>]*>(.*?)</div>\s*</section>', html5, re.S)
                if not m_body:
                    m_body = re.search(r'<section[^>]+data-title="[^"]*"[^>]*>(.*?)</section>', html5, re.S)
                if not m_body:
                    m_body = re.search(r'<main[^>]*>(.*?)</main>', html5, re.S)
                if m_body:
                    cleaned = strip_tags(re.sub(r"<script.*?</script>|<style.*?</style>", " ", m_body.group(1), flags=re.S))
                    # Trim header noise
                    idx = cleaned.find("Correction to:")
                    if idx >= 0:
                        cleaned = cleaned[idx:]
                    ninfo["text"] = cleaned[:4000]
                    ninfo["text_source"] = "nature.com_oa"
        res["notices_found"].append(ninfo)

    # Also resolve PubMed notice PMIDs that weren't in Crossref
    pmids_to_fetch = [n["notice_pmid"] for n in res["notices_found"] if n.get("source") == "pubmed_comments" and n.get("notice_pmid")]
    for np_id in pmids_to_fetch:
        already = any(n.get("notice_pmid") == np_id and n.get("text") for n in res["notices_found"])
        if already:
            continue
        st_p, tx_p = fetch(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:{np_id}%20AND%20SRC:MED&format=json&resultType=core")
        if st_p == 200 and tx_p:
            try:
                hits = json.loads(tx_p).get("resultList", {}).get("result", [])
                if hits:
                    h = hits[0]
                    ndoi = (h.get("doi") or "").lower()
                    if ndoi and ndoi in seen_dois:
                        continue
                    txt_out = strip_tags(h.get("abstractText") or "")[:3000]
                    np_pmc = h.get("pmcid", "")
                    if np_pmc:
                        st4, xml4 = fetch(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{np_pmc}/fullTextXML")
                        if st4 == 200 and xml4 and "<body" in xml4:
                            body_m = re.search(r"<body[^>]*>(.*?)</body>", xml4, re.S)
                            if body_m:
                                txt_out = strip_tags(body_m.group(1))[:4000]
                    if not txt_out and ndoi.startswith("10.1038/"):
                        slug = ndoi.split("10.1038/", 1)[1]
                        st5, html5 = fetch(f"https://www.nature.com/articles/{slug}")
                        if st5 == 200 and html5:
                            m_body = re.search(r'<div[^>]+class="[^"]*c-article-body[^"]*"[^>]*>(.*?)</div>\s*</section>', html5, re.S)
                            if not m_body:
                                m_body = re.search(r'<main[^>]*>(.*?)</main>', html5, re.S)
                            if m_body:
                                cleaned = strip_tags(re.sub(r"<script.*?</script>|<style.*?</style>", " ", m_body.group(1), flags=re.S))
                                idx = cleaned.find("Correction to:")
                                if idx >= 0:
                                    cleaned = cleaned[idx:]
                                txt_out = cleaned[:4000]
                    res["notices_found"].append({
                        "source": "europepmc_via_pmid",
                        "notice_doi": ndoi,
                        "notice_pmid": np_id,
                        "notice_pmcid": np_pmc,
                        "notice_title": h.get("title", ""),
                        "pub_date": h.get("firstPublicationDate", ""),
                        "text": txt_out,
                    })
            except Exception:
                pass

    return res

def main():
    with open("/home/auditor/rt_work/rt14/noticed_60.json") as f:
        papers = json.load(f)
    print(f"Fetching notices for {len(papers)} papers (max 6 threads)...")
    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(check_one_paper, p): i for i, p in enumerate(papers)}
        done = 0
        for fut in as_completed(futs):
            done += 1
            r = fut.result()
            results.append(r)
            if done % 10 == 0 or done == len(papers):
                with_text = sum(1 for x in results if any(n.get("text") for n in x["notices_found"]))
                print(f"  progress {done}/{len(papers)} | with_notice_text={with_text}")
    results.sort(key=lambda x: (x["pub_year"], x["journal"], x["doi"]), reverse=True)
    with open("/home/auditor/rt_work/rt14/notices_60_fetched.json", "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print("DONE notices_60_fetched.json")

if __name__ == "__main__":
    main()

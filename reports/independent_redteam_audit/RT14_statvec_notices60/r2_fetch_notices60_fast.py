import json, re, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

UA = "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0; mailto:audit@research.org)"

def fetch(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return -1, ""

def strip_tags(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def extract_nature_notice(html):
    # Nature Correction/EOC article pages are clean OA HTML
    for pat in [
        r'<div[^>]+class="[^"]*c-article-body[^"]*"[^>]*>(.*?)</div>\s*(?:</section>|<div[^>]+id="Sec)',
        r'<div[^>]+class="[^"]*main-content[^"]*"[^>]*>(.*?)</main>',
        r'<article[^>]*>(.*?)</article>',
    ]:
        m = re.search(pat, html, re.S)
        if m:
            txt = strip_tags(m.group(1))
            for anchor in ["Correction to:", "Author Correction:", "Publisher Correction:", "Editorial Expression of Concern", "Expression of Concern", "Retraction Note:", "In this Article", "In the version of this article", "The original article", "The authors regret", "In the original"]:
                idx = txt.find(anchor)
                if idx >= 0:
                    return txt[idx:idx+3500]
            if len(txt) > 100:
                return txt[:3500]
    return ""

def check_one(rec):
    doi = rec["doi"].strip()
    pmid = rec.get("pmid", "").strip()
    res = {
        "doi": doi,
        "pmid": pmid,
        "pmcid": rec.get("pmcid", ""),
        "pub_year": rec.get("pub_year", ""),
        "journal": rec.get("journal", ""),
        "current_status": rec.get("journal_notice_status", ""),
        "current_verdict": rec.get("redteam_verdict", ""),
        "l1_modalities": rec.get("l1_modalities", ""),
        "evidence_brief": rec.get("evidence_brief", ""),
        "notices": [],
    }
    notice_dois = []
    seen = set()

    # 1. Crossref updated-by & relation
    st, txt = fetch(f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}", timeout=10)
    if st == 200 and txt:
        try:
            msg = json.loads(txt).get("message", {})
            for ub in msg.get("updated-by", []) or []:
                nd = (ub.get("DOI") or "").strip().lower()
                if nd and nd not in seen:
                    seen.add(nd)
                    notice_dois.append((nd, ub.get("type", "updated-by"), ub.get("label", "")))
            for k in ("is-corrected-by", "is-retracted-by", "has-expression-of-concern", "is-updated-by"):
                for item in (msg.get("relation") or {}).get(k, []) or []:
                    if item.get("id-type") == "doi":
                        nd = (item.get("id") or "").strip().lower()
                        if nd and nd not in seen:
                            seen.add(nd)
                            notice_dois.append((nd, k, ""))
        except Exception:
            pass

    # 2. PubMed efetch CommentsCorrections
    pub_notice_pmids = []
    if pmid:
        st, xmltxt = fetch(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml", timeout=10)
        if st == 200 and xmltxt:
            try:
                root = ET.fromstring(xmltxt)
                for cc in root.findall(".//CommentsCorrections"):
                    rtype = cc.attrib.get("RefType", "")
                    if rtype in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "PartialRetractionIn", "RepublishedIn"):
                        pe = cc.find("PMID")
                        se = cc.find("RefSource")
                        np_id = pe.text.strip() if pe is not None and pe.text else ""
                        res["notices"].append({"src": "pubmed_ref", "ref_type": rtype, "notice_pmid": np_id, "ref_source": se.text.strip() if se is not None and se.text else ""})
                        if np_id:
                            pub_notice_pmids.append(np_id)
            except Exception:
                pass

    # 3. For each notice DOI: Crossref metadata + nature.com OA HTML
    for nd, ntype, nlabel in notice_dois:
        ni = {"src": "crossref_notice", "notice_doi": nd, "type": ntype, "label": nlabel, "title": "", "date": "", "text": ""}
        st2, t2 = fetch(f"https://api.crossref.org/works/{urllib.parse.quote(nd, safe='')}", timeout=10)
        if st2 == 200 and t2:
            try:
                m2 = json.loads(t2).get("message", {})
                ni["title"] = (m2.get("title") or [""])[0]
                dp = (m2.get("published") or m2.get("issued") or {}).get("date-parts", [[]])[0]
                ni["date"] = "-".join(str(x) for x in dp) if dp else ""
                if m2.get("abstract"):
                    ni["text"] = strip_tags(m2["abstract"])[:3000]
            except Exception:
                pass
        if (not ni["text"] or len(ni["text"]) < 120) and nd.startswith("10.1038/"):
            slug = nd.split("10.1038/", 1)[1]
            st3, html = fetch(f"https://www.nature.com/articles/{slug}", timeout=12)
            if st3 == 200 and html:
                ext = extract_nature_notice(html)
                if ext:
                    ni["text"] = ext
                    ni["text_src"] = "nature.com_oa"
        res["notices"].append(ni)

    # 4. Also fetch PubMed abstract/PMC fulltext via NCBI efetch for any notice PMID missing text
    for np_id in pub_notice_pmids:
        st_p, tx_p = fetch(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={np_id}&retmode=xml", timeout=10)
        if st_p == 200 and tx_p:
            try:
                root = ET.fromstring(tx_p)
                title = "".join(root.find(".//ArticleTitle").itertext()) if root.find(".//ArticleTitle") is not None else ""
                abst = " ".join("".join(a.itertext()) for a in root.findall(".//AbstractText"))
                pmcid_el = root.find(".//ArticleId[@IdType='pmc']")
                doi_el = root.find(".//ArticleId[@IdType='doi']")
                np_pmc = pmcid_el.text.strip() if pmcid_el is not None and pmcid_el.text else ""
                np_doi = doi_el.text.strip().lower() if doi_el is not None and doi_el.text else ""
                if np_doi in seen and abst == "":
                    continue
                body_txt = abst
                if np_pmc and len(body_txt) < 200:
                    st_x, xml_x = fetch(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={np_pmc.replace('PMC','')}&retmode=xml", timeout=12)
                    if st_x == 200 and xml_x and "<body" in xml_x:
                        bm = re.search(r"<body[^>]*>(.*?)</body>", xml_x, re.S)
                        if bm:
                            body_txt = strip_tags(bm.group(1))[:3500]
                if not body_txt and np_doi.startswith("10.1038/"):
                    st3, html = fetch(f"https://www.nature.com/articles/{np_doi.split('10.1038/',1)[1]}", timeout=12)
                    if st3 == 200 and html:
                        body_txt = extract_nature_notice(html)
                res["notices"].append({
                    "src": "ncbi_notice_pmid",
                    "notice_pmid": np_id,
                    "notice_pmcid": np_pmc,
                    "notice_doi": np_doi,
                    "title": title,
                    "text": body_txt[:3500],
                })
            except Exception:
                pass
    return res

def main():
    with open("/home/auditor/rt_work/rt14/noticed_60.json") as f:
        papers = json.load(f)
    print(f"Fetching notices for {len(papers)} papers (max 6 threads, no EuropePMC)...")
    t0 = time.time()
    out = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(check_one, p) for p in papers]
        done = 0
        for fut in as_completed(futs):
            done += 1
            out.append(fut.result())
            if done % 10 == 0 or done == len(papers):
                wt = sum(1 for x in out if any(len(n.get("text", "")) > 40 for n in x["notices"]))
                print(f"  [{time.time()-t0:.1f}s] {done}/{len(papers)} | with_notice_text={wt}", flush=True)
    out.sort(key=lambda x: (x["pub_year"], x["journal"], x["doi"]), reverse=True)
    with open("/home/auditor/rt_work/rt14/notices_60_fetched.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("DONE notices_60_fetched.json")

if __name__ == "__main__":
    main()

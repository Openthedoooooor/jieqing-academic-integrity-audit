#!/usr/bin/env python3
import concurrent.futures
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path.home() / "adv4_nature28"
DL_DIR = BASE / "downloads"
DL_DIR.mkdir(parents=True, exist_ok=True)

UA = "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0; mailto:audit@example.org)"

def fetch(url, timeout=25, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        return data if binary else data.decode("utf-8", errors="replace")

def check_crossref(doi):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    try:
        j = json.loads(fetch(url, timeout=20))
        msg = j.get("message", {})
        updates = msg.get("updated-by") or []
        update_to = msg.get("update-to") or []
        authors = []
        for a in (msg.get("author") or []):
            given = a.get("given", "")
            family = a.get("family", "")
            authors.append(f"{given} {family}".strip())
        titles = msg.get("title") or []
        title = titles[0] if titles else ""
        published = msg.get("published-print") or msg.get("published-online") or msg.get("issued") or {}
        yr = ""
        if published.get("date-parts"):
            yr = str(published["date-parts"][0][0])
        return {
            "ok": True,
            "doi": msg.get("DOI", doi),
            "title": re.sub(r"<[^>]+>", "", title),
            "year": yr,
            "journal": (msg.get("container-title") or [""])[0],
            "author_count": len(authors),
            "first_author": authors[0] if authors else "",
            "last_author": authors[-1] if authors else "",
            "authors_tail": authors[-5:],
            "updated_by": updates,
            "update_to": update_to,
            "relation": msg.get("relation") or {},
            "is_retracted_cr": any("retract" in str(u.get("type","")).lower() or "retract" in str(u.get("label","")).lower() for u in updates),
            "has_correction_cr": any("correct" in str(u.get("type","")).lower() or "errat" in str(u.get("type","")).lower() or "correct" in str(u.get("label","")).lower() for u in updates),
            "has_eoc_cr": any("concern" in str(u.get("type","")).lower() or "concern" in str(u.get("label","")).lower() for u in updates),
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}

def check_pubmed(pmid, doi):
    if not pmid:
        # Try searching by DOI
        try:
            u = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={urllib.parse.quote(doi+'[DOI]')}&retmode=json"
            j = json.loads(fetch(u, timeout=20))
            ids = j.get("esearchresult", {}).get("idlist", [])
            if ids:
                pmid = ids[0]
        except Exception:
            pass
    if not pmid:
        return {"ok": False, "error": "no_pmid"}
    try:
        u = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
        xml_txt = fetch(u, timeout=25)
        root = ET.fromstring(xml_txt)
        art = root.find(".//PubmedArticle")
        if art is None:
            return {"ok": False, "pmid": pmid, "error": "no_article_xml"}
        title_el = art.find(".//ArticleTitle")
        title = "".join(title_el.itertext()).strip() if title_el is not None else ""
        pmcid_el = art.find(".//ArticleIdList/ArticleId[@IdType='pmc']")
        pmcid = pmcid_el.text.strip() if pmcid_el is not None and pmcid_el.text else ""
        doi_el = art.find(".//ArticleIdList/ArticleId[@IdType='doi']")
        pm_doi = doi_el.text.strip() if doi_el is not None and doi_el.text else ""
        pubtypes = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
        comments = []
        for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            rtype = cc.attrib.get("RefType", "")
            src = cc.findtext("RefSource") or ""
            cp = cc.findtext("PMID") or ""
            comments.append({"ref_type": rtype, "ref_source": src, "pmid": cp})
        authors = []
        for au in art.findall(".//AuthorList/Author"):
            fn = au.findtext("ForeName") or ""
            ln = au.findtext("LastName") or ""
            if ln or fn:
                authors.append(f"{fn} {ln}".strip())
        yr = art.findtext(".//Journal/JournalIssue/PubDate/Year") or ""
        return {
            "ok": True,
            "pmid": str(pmid),
            "pmcid": pmcid,
            "doi": pm_doi,
            "title": title,
            "year": yr,
            "author_count": len(authors),
            "first_author": authors[0] if authors else "",
            "last_author": authors[-1] if authors else "",
            "authors_tail": authors[-5:],
            "pub_types": pubtypes,
            "comments_corrections": comments,
            "is_retracted_pm": any("retracted" in pt.lower() or "retraction of" in pt.lower() for pt in pubtypes) or any(c["ref_type"] in ("RetractionIn", "RetractedIn") for c in comments),
            "has_erratum_pm": any(c["ref_type"] in ("ErratumIn", "CorrigendumIn") for c in comments),
            "has_eoc_pm": any(c["ref_type"] == "ExpressionOfConcernIn" for c in comments),
        }
    except Exception as e:
        return {"ok": False, "pmid": pmid, "error": str(e)}

def find_esm_links_nature(doi):
    links = []
    # Nature article page URL
    art_id = doi.split("/")[-1]
    url = f"https://www.nature.com/articles/{art_id}"
    try:
        html = fetch(url, timeout=25)
        # Extract static-content.springer.com/esm/...xlsx / .xls / .zip / .docx
        raw_links = re.findall(r'https?://static-content\.springer\.com/esm/[^\s"\'<>]+', html)
        for rl in raw_links:
            rl = rl.split("?")[0].rstrip(").,;")
            if rl not in links:
                links.append(rl)
    except Exception as e:
        return {"ok": False, "error": str(e), "links": []}
    return {"ok": True, "links": links}

def download_file(url, dest_dir):
    fname = url.split("/")[-1]
    dest = dest_dir / fname
    if dest.exists() and dest.stat().st_size > 1000:
        head = dest.read_bytes()[:4]
        if head in (b"PK\x03\x04", b"\xd0\xcf\x11\xe0"):
            return {"file": fname, "url": url, "size": dest.stat().st_size, "status": "cached"}
    try:
        data = fetch(url, timeout=45, binary=True)
        head = data[:4]
        if head not in (b"PK\x03\x04", b"\xd0\xcf\x11\xe0"):
            # Could be pdf/txt/html
            if head == b"%PDF":
                dest.write_bytes(data)
                return {"file": fname, "url": url, "size": len(data), "status": "pdf_ok"}
            return {"file": fname, "url": url, "size": len(data), "status": f"non_zip_magic:{head.hex()}"}
        dest.write_bytes(data)
        return {"file": fname, "url": url, "size": len(data), "status": "ok"}
    except Exception as e:
        return {"file": fname, "url": url, "size": 0, "status": f"err:{e}"}

def process_paper(rec):
    idx = rec["idx"]
    doi = rec["doi"]
    pmid = rec["pmid"]
    cr = check_crossref(doi)
    pm = check_pubmed(pmid, doi)
    nat_esm = find_esm_links_nature(doi)
    # Only download spreadsheet/zip ESM files (plus docx if primer paper)
    dl_dir = DL_DIR / f"{idx:02d}_{pmid}"
    dl_dir.mkdir(parents=True, exist_ok=True)
    is_seq = "BLAST" in (rec.get("l1_modalities") or "") or "Primer" in (rec.get("l1_modalities") or "")
    target_urls = []
    for u in nat_esm.get("links", []):
        ul = u.lower()
        if any(ul.endswith(ext) for ext in (".xlsx", ".xls", ".zip", ".csv")):
            target_urls.append(u)
        elif is_seq and any(ul.endswith(ext) for ext in (".docx", ".doc", ".pdf")):
            target_urls.append(u)
    dl_results = []
    for u in target_urls:
        dl_results.append(download_file(u, dl_dir))
    return {
        "idx": idx,
        "doi": doi,
        "pmid": pmid,
        "crossref": cr,
        "pubmed": pm,
        "esm_link_count": len(nat_esm.get("links", [])),
        "esm_all_links": nat_esm.get("links", []),
        "esm_error": nat_esm.get("error", ""),
        "downloads": dl_results,
    }

def main():
    inp = json.loads((BASE / "_input_28.json").read_text(encoding="utf-8"))
    results = []
    # Respect API rate limits: 4 workers
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(process_paper, rec) for rec in inp]
        for fut in concurrent.futures.as_completed(futs):
            r = fut.result()
            results.append(r)
            pm_ok = r["pubmed"].get("ok")
            cr_ok = r["crossref"].get("ok")
            n_ok = sum(1 for d in r["downloads"] if d["status"] in ("ok", "cached", "pdf_ok"))
            print(f"[{r['idx']:02d}] {r['doi']} | PM={pm_ok} CR={cr_ok} | ret={r['pubmed'].get('is_retracted_pm')}/{r['crossref'].get('is_retracted_cr')} | corr={r['pubmed'].get('has_erratum_pm')}/{r['crossref'].get('has_correction_cr')} | esm_dl={n_ok}/{len(r['downloads'])} (total_links={r['esm_link_count']})", flush=True)
    results.sort(key=lambda x: x["idx"])
    (BASE / "step1_bib_and_downloads.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE step1_bib_and_downloads.json", flush=True)

if __name__ == "__main__":
    main()

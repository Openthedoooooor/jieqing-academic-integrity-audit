#!/usr/bin/env python3
import concurrent.futures
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html import unescape

UA = "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0; mailto:audit@example.org)"

def fetch_url(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except Exception as e:
            if attempt == 2:
                return 0, f"ERROR: {e}"
            time.sleep(1.5 * (attempt + 1))

def parse_pubmed_xml(xml_text):
    out = {}
    try:
        root = ET.fromstring(xml_text)
    except Exception as e:
        return {"_error": str(e)}
    for art in root.findall(".//PubmedArticle"):
        pmid_el = art.find(".//MedlineCitation/PMID")
        if pmid_el is None or not pmid_el.text:
            continue
        pmid = pmid_el.text.strip()
        title_el = art.find(".//Article/ArticleTitle")
        title = "".join(title_el.itertext()).strip() if title_el is not None else ""
        doi = ""
        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "doi" and aid.text:
                doi = aid.text.strip().lower()
                break
        journal_el = art.find(".//Journal/ISOAbbreviation")
        journal = journal_el.text.strip() if journal_el is not None and journal_el.text else ""
        authors = []
        author_list = art.findall(".//Article/AuthorList/Author")
        n_auth = len(author_list)
        for idx, au in enumerate(author_list, 1):
            last = (au.findtext("LastName") or "").strip()
            fore = (au.findtext("ForeName") or "").strip()
            coll = (au.findtext("CollectiveName") or "").strip()
            name = f"{fore} {last}".strip() if (fore or last) else coll
            affs = ["".join(a.itertext()).strip() for a in au.findall("AffiliationInfo/Affiliation")]
            emails = []
            for a in affs:
                emails.extend(re.findall(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}", a))
            orcids = []
            for ident in au.findall("Identifier"):
                if ident.attrib.get("Source", "").upper() == "ORCID" and ident.text:
                    orcids.append(ident.text.strip())
            authors.append({
                "pos": idx,
                "total": n_auth,
                "name": name,
                "fore": fore,
                "last": last,
                "affs": affs,
                "emails": list(dict.fromkeys(emails)),
                "orcids": orcids,
                "equal_contrib": au.attrib.get("EqualContrib", ""),
            })
        pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
        out[pmid] = {
            "pmid": pmid,
            "doi": doi,
            "title": title,
            "journal": journal,
            "pub_types": pub_types,
            "n_authors": n_auth,
            "authors": authors,
        }
    return out

def fetch_pubmed_batch(pmids):
    pmids = [str(p).strip() for p in pmids if str(p).strip().isdigit()]
    pmids = list(dict.fromkeys(pmids))
    results = {}
    for i in range(0, len(pmids), 40):
        chunk = pmids[i:i+40]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(chunk)}&retmode=xml"
        status, text = fetch_url(url, timeout=40)
        if status == 200 and "<PubmedArticle" in text:
            results.update(parse_pubmed_xml(text))
        else:
            print(f"WARN PubMed chunk {i}: status={status} len={len(text)}", flush=True)
        time.sleep(0.4)
    return results

def parse_nature_html(html):
    info = {
        "corr_authors_text": "",
        "corr_names": [],
        "corr_emails": [],
        "ld_authors": [],
        "affiliations_map": {},
    }
    # Try "Corresponding authors" section
    m = re.search(r'<p[^>]*id="corresponding-author-list"[^>]*>(.*?)</p>', html, re.S | re.I)
    if m:
        raw = m.group(1)
        clean = re.sub(r"<[^>]+>", " ", raw)
        clean = re.sub(r"\s+", " ", unescape(clean)).strip()
        info["corr_authors_text"] = clean
        # Extract names inside <a> tags
        for am in re.finditer(r'<a[^>]*href="#corresp-[^"]*"[^>]*>(.*?)</a>', raw, re.S | re.I):
            nm = re.sub(r"<[^>]+>", "", unescape(am.group(1))).strip()
            if nm:
                info["corr_names"].append(nm)
        if not info["corr_names"]:
            for am in re.finditer(r'<a[^>]*>(.*?)</a>', raw, re.S | re.I):
                nm = re.sub(r"<[^>]+>", "", unescape(am.group(1))).strip()
                if nm and "@" not in nm:
                    info["corr_names"].append(nm)
    # Also check mailto correspondence block
    m2 = re.search(r'id="author-information".*?(?=<section|id="ethics-information"|id="additional-information"|$)', html, re.S | re.I)
    if m2:
        block = m2.group(0)
        for em in re.finditer(r'mailto:([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})', block):
            e = em.group(1)
            if e not in info["corr_emails"]:
                info["corr_emails"].append(e)
        # Fallback if corr_authors_text empty
        if not info["corr_authors_text"]:
            mc = re.search(r'Correspondence to\s*(.*?)</p>', block, re.S | re.I)
            if mc:
                info["corr_authors_text"] = re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", mc.group(1)))).strip()
    # Try JSON-LD author list
    for lm in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            obj = json.loads(lm.group(1).strip())
            if isinstance(obj, dict) and "mainEntity" in obj and isinstance(obj["mainEntity"], dict):
                obj = obj["mainEntity"]
            if isinstance(obj, dict) and isinstance(obj.get("author"), list) and not info["ld_authors"]:
                for au in obj["author"]:
                    if isinstance(au, dict):
                        nm = au.get("name", "")
                        affs = au.get("affiliation", [])
                        if isinstance(affs, dict):
                            affs = [affs]
                        aff_names = [a.get("name", "") if isinstance(a, dict) else str(a) for a in affs]
                        info["ld_authors"].append({"name": nm, "affs": aff_names})
        except Exception:
            pass
    return info

def fetch_openalex(doi):
    if not doi:
        return {}
    url = f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi, safe='')}"
    status, text = fetch_url(url, timeout=25)
    if status != 200:
        return {"_error": f"HTTP {status}"}
    try:
        data = json.loads(text)
    except Exception as e:
        return {"_error": str(e)}
    auths = []
    for au in data.get("authorships", []):
        a = au.get("author") or {}
        insts = []
        for inst in au.get("institutions", []) or []:
            insts.append({
                "name": inst.get("display_name", ""),
                "country": inst.get("country_code", ""),
                "id": inst.get("id", ""),
            })
        auths.append({
            "pos": au.get("author_position", ""),
            "is_corr": bool(au.get("is_corresponding", False)),
            "name": a.get("display_name", ""),
            "id": a.get("id", ""),
            "orcid": a.get("orcid", ""),
            "countries": au.get("countries", []),
            "institutions": insts,
            "raw_affs": au.get("raw_affiliation_strings", []),
        })
    return {
        "id": data.get("id", ""),
        "doi": data.get("doi", ""),
        "is_retracted": bool(data.get("is_retracted", False)),
        "corr_author_ids": data.get("corresponding_author_ids", []),
        "corr_inst_ids": data.get("corresponding_institution_ids", []),
        "authorships": auths,
    }

def fetch_nature_page(doi):
    if not doi or not doi.lower().startswith("10.1038/"):
        return {}
    slug = doi.split("/", 1)[1]
    url = f"https://www.nature.com/articles/{slug}"
    status, html = fetch_url(url, timeout=25)
    if status != 200:
        return {"_error": f"HTTP {status}", "url": url}
    parsed = parse_nature_html(html)
    parsed["url"] = url
    return parsed

def main():
    with open("rt32_inputs.json", encoding="utf-8") as f:
        inp = json.load(f)

    # Collect all unique PMIDs and DOIs
    all_pmids = set()
    all_dois = set()

    for p in inp["nature_27"]:
        if p.get("pmid"):
            all_pmids.add(str(p["pmid"]).strip())
        if p.get("doi"):
            all_dois.add(p["doi"].strip().lower())

    for cid, cd in inp["clusters"].items():
        for r in cd["rows"]:
            pm = (r.get("pmid") or r.get("PMID") or "").strip()
            d = (r.get("doi") or r.get("DOI") or "").strip().lower()
            if pm:
                all_pmids.add(pm)
            if d:
                all_dois.add(d)

    print(f"Total unique PMIDs={len(all_pmids)}, DOIs={len(all_dois)}", flush=True)

    pubmed = fetch_pubmed_batch(sorted(all_pmids))
    print(f"Fetched PubMed XML for {len(pubmed)} PMIDs", flush=True)

    openalex = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fetch_openalex, d): d for d in sorted(all_dois)}
        for fut in concurrent.futures.as_completed(futs):
            d = futs[fut]
            openalex[d] = fut.result()
    print(f"Fetched OpenAlex for {len(openalex)} DOIs (ok={sum(1 for v in openalex.values() if '_error' not in v)})", flush=True)

    nature_dois = sorted(d for d in all_dois if d.startswith("10.1038/"))
    nature_pages = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fetch_nature_page, d): d for d in nature_dois}
        for fut in concurrent.futures.as_completed(futs):
            d = futs[fut]
            nature_pages[d] = fut.result()
    print(f"Fetched nature.com for {len(nature_pages)} DOIs (with corr_text={sum(1 for v in nature_pages.values() if v.get('corr_authors_text'))})", flush=True)

    out = {
        "pubmed": pubmed,
        "openalex": openalex,
        "nature_pages": nature_pages,
    }
    with open("rt32_raw_results.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    print("Saved rt32_raw_results.json, bytes:", os.path.getsize("rt32_raw_results.json"), flush=True)

if __name__ == "__main__":
    main()

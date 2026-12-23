import concurrent.futures
import json
import os
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
import requests

WORKDIR = os.path.expanduser("~/rt_work/rt06")
os.makedirs(WORKDIR, exist_ok=True)
MANIFEST = os.path.join(WORKDIR, "manifest.json")
OUT_JSON = os.path.join(WORKDIR, "api_metadata.json")
WORKBOOKS_DIR = os.path.join(WORKDIR, "workbooks")
os.makedirs(WORKBOOKS_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "RedTeamScientificIntegrityAudit/1.0 (mailto:audit@example.org)"
}

MAINLAND_HINTS = [
    "china", "beijing", "shanghai", "guangzhou", "shenzhen", "wuhan", "hangzhou",
    "nanjing", "chengdu", "xi'an", "xian", "tianjin", "chongqing", "suzhou",
    "hefei", "changsha", "jinan", "fuzhou", "xiamen", "harbin", "shenyang",
    "changchun", "dalian", "qingdao", "kunming", "zhengzhou", "wenzhou", "zhejiang",
    "jiangsu", "guangdong", "shandong", "sichuan", "hubei", "hunan", "fujian",
    "anhui", "henan", "hebei", "liaoning", "jilin", "heilongjiang", "shaanxi",
    "yunnan", "guizhou", "guangxi", "jiangxi", "shanxi", "gansu", "xinjiang",
    "ningxia", "hainan", "inner mongolia", "tibet", "p.r. china", "pr china",
    "people's republic of china"
]
NON_MAINLAND_EXCLUDE = [
    "hong kong", "taiwan", "macau", "macao", "taipei", "kaohsiung", "hsinchu",
    "tainan", "republic of china", "r.o.c."
]

def fetch_json(url, timeout=20, retries=2):
    for attempt in range(retries + 1):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout)
            if r.status_code == 200:
                return r.json()
            if r.status_code == 404:
                return None
            time.sleep(0.8 * (attempt + 1))
        except Exception:
            time.sleep(0.8 * (attempt + 1))
    return None

def fetch_text(url, timeout=25, retries=2):
    for attempt in range(retries + 1):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout)
            if r.status_code == 200:
                return r.text
            if r.status_code == 404:
                return None
            time.sleep(0.8 * (attempt + 1))
        except Exception:
            time.sleep(0.8 * (attempt + 1))
    return None

def classify_country(aff_text):
    t = (aff_text or "").lower()
    if not t.strip():
        return "UNKNOWN"
    for ex in NON_MAINLAND_EXCLUDE:
        if ex in t:
            # Check if also explicitly Mainland China
            if any(m in t for m in ["beijing", "shanghai", "guangzhou", "shenzhen", "wuhan", "hangzhou", "nanjing", "chengdu", "tianjin", "chongqing", "hefei", "changsha", "jinan", "xiamen", "fuzhou", "harbin", "shenyang", "suzhou", "dalian", "qingdao", "wenzhou"]):
                return "MAINLAND_PLUS_HKTW"
            return "HK_TW_MO"
    if any(m in t for m in MAINLAND_HINTS):
        return "MAINLAND_CHINA"
    return "NON_MAINLAND"

def check_crossref(doi):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
    data = fetch_json(url)
    if not data or "message" not in data:
        return {"ok": False}
    msg = data["message"]
    updates = msg.get("update-to", []) or []
    updated_by = msg.get("updated-by", []) or []
    relations = msg.get("relation", {}) or {}
    # Extract updated-by notices
    notice_list = []
    for u in updated_by:
        notice_list.append({
            "type": u.get("type", ""),
            "label": u.get("label", ""),
            "doi": u.get("DOI", ""),
            "updated": u.get("updated", {}).get("date-parts", []),
        })
    for u in updates:
        notice_list.append({
            "source": "update-to",
            "type": u.get("type", ""),
            "label": u.get("label", ""),
            "doi": u.get("DOI", ""),
        })
    # Check title
    title = (msg.get("title") or [""])[0]
    authors = msg.get("author") or []
    author_affs = []
    for a in authors:
        affs = [af.get("name", "") for af in (a.get("affiliation") or [])]
        author_affs.append({
            "name": f"{a.get('given', '')} {a.get('family', '')}".strip(),
            "sequence": a.get("sequence", ""),
            "affs": affs,
        })
    return {
        "ok": True,
        "title": title,
        "updated_by": notice_list,
        "relations": relations,
        "type": msg.get("type", ""),
        "published": msg.get("published", {}).get("date-parts", []),
        "author_count": len(authors),
        "last_authors": author_affs[-3:] if author_affs else [],
        "first_author": author_affs[0] if author_affs else {},
    }

def check_pubmed_batch(pmids):
    res = {}
    pmids = [p for p in pmids if p]
    for i in range(0, len(pmids), 45):
        batch = pmids[i:i+45]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(batch)}&retmode=xml"
        txt = fetch_text(url, timeout=30)
        if not txt:
            continue
        try:
            root = ET.fromstring(txt)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid_el = art.find(".//MedlineCitation/PMID")
            if pmid_el is None or not pmid_el.text:
                continue
            pmid = pmid_el.text.strip()
            pubtypes = [pt.text for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            comments = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                reftype = cc.attrib.get("RefType", "")
                refsrc = cc.findtext("RefSource", "")
                refpmid = cc.findtext("PMID", "")
                if any(k in reftype for k in ["Retract", "Erratum", "Correction", "ExpressionOfConcern", "Update", "Republish", "Reprint"]):
                    comments.append({"reftype": reftype, "refsrc": refsrc, "pmid": refpmid})
            # Extract PMCID
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                if aid.attrib.get("IdType") == "pmc" and aid.text:
                    pmcid = aid.text.strip()
            # Extract last authors' affiliations & emails
            auths = art.findall(".//AuthorList/Author")
            aff_entries = []
            for a in auths:
                ln = a.findtext("LastName", "")
                fn = a.findtext("ForeName", "")
                affs = [af.text for af in a.findall(".//AffiliationInfo/Affiliation") if af.text]
                aff_entries.append({"name": f"{fn} {ln}".strip(), "affs": affs})
            # Check all emails in affiliations
            all_emails = []
            for ae in aff_entries:
                for af in ae["affs"]:
                    for em in re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", af):
                        all_emails.append((ae["name"], em, af))
            res[pmid] = {
                "pmcid": pmcid,
                "pubtypes": pubtypes,
                "comments": comments,
                "title": "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else "",
                "last_authors": aff_entries[-3:] if aff_entries else [],
                "first_author": aff_entries[0] if aff_entries else {},
                "all_affs_count": sum(len(x["affs"]) for x in aff_entries),
                "emails_count": len(all_emails),
                "cn_email_count": sum(1 for _, em, _ in all_emails if em.lower().endswith(".cn") or ".edu.cn" in em.lower() or ".ac.cn" in em.lower()),
            }
        time.sleep(0.5)
    return res

def check_nature_page(doi):
    art = doi.split("s41467-")[1] if "s41467-" in doi else doi
    url = f"https://www.nature.com/articles/s41467-{art}"
    html = fetch_text(url, timeout=25)
    if not html:
        return {"ok": False, "url": url}
    # Check for correction / retraction / EOC banner in HTML
    notices = []
    for m in re.finditer(r'(Author Correction|Publisher Correction|Retraction Note|Editor(?:\'|&#39;)s Note|Expression of Concern|Retracted article)[^<]{0,200}', html, re.I):
        s = re.sub(r"\s+", " ", m.group(0)).strip()
        if s not in notices:
            notices.append(s)
    # Extract Source Data links
    sd_links = []
    for m in re.finditer(r'href="(https://static-content\.springer\.com/esm/[^"]+)"[^>]*>([^<]*(?:Source Data|Supplementary|Reporting)[^<]*)', html, re.I):
        u, label = m.group(1), re.sub(r"\s+", " ", m.group(2)).strip()
        if (u, label) not in sd_links:
            sd_links.append((u, label))
    # Also catch any MOESM xlsx/zip links without label match
    all_esm_xlsx = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"]+_ESM\.(?:xlsx|xls|zip)', html, re.I)))
    # Corresponding authors
    corr_meta = re.findall(r'<meta name="citation_author" content="([^"]+)"', html)
    # Check nature correction link explicitly
    corr_links = sorted(set(re.findall(r'/articles/s41467-\d+-\d+-[\dx]+(?:#|\")', html)))
    # Filter for citation_author / correction article references in "Changes" or "Associated content"
    notice_hrefs = sorted(set(re.findall(r'data-track-action="view (?:correction|retraction|editor[^"]*)"[^>]*href="([^"]+)"', html, re.I)))
    if not notice_hrefs:
        notice_hrefs = sorted(set(re.findall(r'href="(/articles/s41467-[^"]+)"[^>]*>[^<]*(?:Correction|Retraction|Concern)[^<]*<', html, re.I)))
    return {
        "ok": True,
        "url": url,
        "notices": notices[:10],
        "notice_hrefs": notice_hrefs[:10],
        "sd_links": [{"url": u, "label": l} for u, l in sd_links],
        "all_esm_xlsx": all_esm_xlsx,
        "n_authors_meta": len(corr_meta),
    }

def process_one(entry, pm_map):
    doi = entry["doi"]
    pmid = entry.get("pmid", "")
    cr = check_crossref(doi)
    nat = check_nature_page(doi)
    pm = pm_map.get(pmid, {})
    # Determine country from PubMed last_authors (preferred), else Crossref
    last_aff_str = " | ".join(
        af for a in (pm.get("last_authors") or []) for af in (a.get("affs") or [])
    )
    if not last_aff_str:
        last_aff_str = " | ".join(
            af for a in (cr.get("last_authors") or []) for af in (a.get("affs") or [])
        )
    country = classify_country(last_aff_str)
    # Check if retracted or corrected
    cr_types = [u.get("type", "").lower() for u in (cr.get("updated_by") or [])]
    cr_labels = [u.get("label", "").lower() for u in (cr.get("updated_by") or [])]
    pm_pubtypes = [p.lower() for p in (pm.get("pubtypes") or [])]
    pm_reftypes = [c.get("reftype", "").lower() for c in (pm.get("comments") or [])]
    nat_notices = [n.lower() for n in (nat.get("notices") or [])]

    is_retracted = (
        any("retract" in t for t in cr_types + cr_labels + pm_pubtypes + pm_reftypes)
        or any("retraction note" in n or "retracted article" in n for n in nat_notices)
    )
    is_corrected = (
        any(k in t for t in cr_types + cr_labels + pm_reftypes for k in ["errat", "corrig", "correct", "expression of concern", "concern"])
        or any(k in n for n in nat_notices for k in ["author correction", "publisher correction", "expression of concern"])
        or len(nat.get("notice_hrefs") or []) > 0
    )
    return {
        "doi": doi,
        "pmid": pmid,
        "pmcid": pm.get("pmcid") or entry.get("pmcid", ""),
        "title": cr.get("title") or pm.get("title") or entry.get("title", ""),
        "is_retracted": is_retracted,
        "is_corrected": is_corrected,
        "country_class": country,
        "last_aff_sample": last_aff_str[:500],
        "crossref_notices": cr.get("updated_by", []),
        "pubmed_comments": pm.get("comments", []),
        "pubmed_pubtypes": pm.get("pubtypes", []),
        "nature_ok": nat.get("ok", False),
        "nature_notices": nat.get("notices", []),
        "nature_notice_hrefs": nat.get("notice_hrefs", []),
        "all_esm_xlsx": nat.get("all_esm_xlsx", []),
        "sd_links": nat.get("sd_links", []),
        "cn_email_count": pm.get("cn_email_count", 0),
        "emails_count": pm.get("emails_count", 0),
    }

def main():
    with open(MANIFEST, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    pmids = [m.get("pmid", "") for m in manifest if m.get("pmid")]
    print(f"Fetching PubMed batch for {len(pmids)} PMIDs...")
    pm_map = check_pubmed_batch(pmids)
    print(f"Got PubMed records for {len(pm_map)} PMIDs.")

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(process_one, m, pm_map): m["doi"] for m in manifest}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            doi = futs[fut]
            try:
                results[doi] = fut.result()
            except Exception as e:
                results[doi] = {"doi": doi, "error": str(e)}
            done += 1
            if done % 15 == 0 or done == len(manifest):
                print(f"Progress: {done}/{len(manifest)}")

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)

    n_ret = sum(1 for v in results.values() if v.get("is_retracted"))
    n_cor = sum(1 for v in results.values() if v.get("is_corrected"))
    n_esm = sum(1 for v in results.values() if v.get("all_esm_xlsx"))
    countries = {}
    for v in results.values():
        c = v.get("country_class", "ERROR")
        countries[c] = countries.get(c, 0) + 1
    print(f"DONE. Retracted={n_ret}, Corrected/EOC={n_cor}, HasESM={n_esm}, Countries={countries}")

if __name__ == "__main__":
    main()

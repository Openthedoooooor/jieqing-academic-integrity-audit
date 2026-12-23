import json
import os
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
import requests

WORKDIR = os.path.expanduser("~/rt_work/rt06")
MANIFEST = os.path.join(WORKDIR, "manifest.json")
API_JSON = os.path.join(WORKDIR, "api_metadata.json")
OUT_JSON = os.path.join(WORKDIR, "api_metadata_complete.json")
CORR_JSON = os.path.join(WORKDIR, "correction_texts.json")

HEADERS = {"User-Agent": "RedTeamScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}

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

def classify_country(aff_text):
    t = (aff_text or "").lower()
    if not t.strip():
        return "UNKNOWN"
    for ex in NON_MAINLAND_EXCLUDE:
        if ex in t:
            if any(m in t for m in ["beijing", "shanghai", "guangzhou", "shenzhen", "wuhan", "hangzhou", "nanjing", "chengdu", "tianjin", "chongqing", "hefei", "changsha", "jinan", "xiamen", "fuzhou", "harbin", "shenyang", "suzhou", "dalian", "qingdao", "wenzhou", "zhejiang", "jiangsu", "guangdong"]):
                return "MAINLAND_PLUS_HKTW"
            return "HK_TW_MO"
    if any(m in t for m in MAINLAND_HINTS):
        return "MAINLAND_CHINA"
    return "NON_MAINLAND"

def fetch_text(url, timeout=25, retries=3):
    for i in range(retries):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout)
            if r.status_code == 200:
                return r.text
            time.sleep(1.5 * (i + 1))
        except Exception:
            time.sleep(1.5 * (i + 1))
    return None

def efetch_pmids(pmids):
    res = {}
    for i in range(0, len(pmids), 15):
        batch = pmids[i:i+15]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(batch)}&retmode=xml"
        txt = fetch_text(url, timeout=30)
        if not txt:
            print(f"Batch {i} failed!")
            continue
        try:
            root = ET.fromstring(txt)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pe = art.find(".//MedlineCitation/PMID")
            if pe is None or not pe.text:
                continue
            pmid = pe.text.strip()
            pubtypes = [pt.text for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            comments = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                reftype = cc.attrib.get("RefType", "")
                refsrc = cc.findtext("RefSource", "")
                refpmid = cc.findtext("PMID", "")
                if any(k in reftype for k in ["Retract", "Erratum", "Correction", "ExpressionOfConcern", "Update", "Republish"]):
                    comments.append({"reftype": reftype, "refsrc": refsrc, "pmid": refpmid})
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                if aid.attrib.get("IdType") == "pmc" and aid.text:
                    pmcid = aid.text.strip()
            auths = art.findall(".//AuthorList/Author")
            aff_entries = []
            for a in auths:
                ln = a.findtext("LastName", "")
                fn = a.findtext("ForeName", "")
                affs = [af.text for af in a.findall(".//AffiliationInfo/Affiliation") if af.text]
                aff_entries.append({"name": f"{fn} {ln}".strip(), "affs": affs})
            all_emails = []
            for ae in aff_entries:
                for af in ae["affs"]:
                    for em in re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", af):
                        all_emails.append({"name": ae["name"], "email": em})
            last_affs = [af for a in aff_entries[-3:] for af in a["affs"]]
            first_affs = [af for af in aff_entries[0]["affs"]] if aff_entries else []
            res[pmid] = {
                "pmcid": pmcid,
                "pubtypes": pubtypes,
                "comments": comments,
                "last_authors": aff_entries[-3:],
                "first_author": aff_entries[0] if aff_entries else {},
                "last_aff_str": " | ".join(last_affs),
                "first_aff_str": " | ".join(first_affs),
                "all_aff_str": " | ".join(af for ae in aff_entries for af in ae["affs"]),
                "cn_email_count": sum(1 for e in all_emails if e["email"].lower().endswith(".cn") or ".edu.cn" in e["email"].lower() or ".ac.cn" in e["email"].lower()),
                "emails": all_emails[:10],
            }
        print(f"Fetched PubMed batch {i}..{i+len(batch)} -> got {len(res)} total")
        time.sleep(1.1)
    return res

def fetch_correction_text(doi, cr_notices, pm_comments):
    art = doi.split("s41467-")[1]
    url = f"https://www.nature.com/articles/s41467-{art}"
    html = fetch_text(url)
    info = {"doi": doi, "article_url": url, "corr_urls": [], "corr_texts": []}
    if not html:
        return info
    # Find "An Author Correction to this article was published" banner link
    m_list = re.findall(r'(?:Author Correction|Publisher Correction|Retraction Note|Expression of Concern)[^<]{0,120}?<a[^>]+href="([^"]+)"', html, re.I)
    for u in m_list:
        if u.startswith("/articles/"):
            u = "https://www.nature.com" + u
        if u not in info["corr_urls"] and "s41467-" in u and art not in u:
            info["corr_urls"].append(u)
    # Also from crossref notices
    for cn in cr_notices:
        cd = cn.get("doi", "")
        if "s41467-" in cd:
            u = "https://www.nature.com/articles/" + cd.split("10.1038/")[1]
            if u not in info["corr_urls"]:
                info["corr_urls"].append(u)
    # Also from pubmed ErratumIn DOI
    for pc in pm_comments:
        md = re.search(r"10\.1038/(s41467-[\d\-a-z]+)", pc.get("refsrc", ""), re.I)
        if md:
            u = "https://www.nature.com/articles/" + md.group(1)
            if u not in info["corr_urls"]:
                info["corr_urls"].append(u)
    # Fetch each correction page and extract main body text
    for cu in info["corr_urls"][:3]:
        chtml = fetch_text(cu)
        if not chtml:
            continue
        # Extract section c-article-body or main-content
        bm = re.search(r'class="c-article-body[^"]*"[^>]*>(.*?)</section>', chtml, re.S)
        if not bm:
            bm = re.search(r'<div[^>]+class="[^"]*main-content[^"]*"[^>]*>(.*?)</div>', chtml, re.S)
        if bm:
            txt = re.sub(r"<[^>]+>", " ", bm.group(1))
            txt = re.sub(r"\s+", " ", txt).strip()
        else:
            # fallback meta description
            dm = re.search(r'<meta\s+name="description"\s+content="([^"]+)"', chtml, re.I)
            txt = dm.group(1) if dm else ""
        info["corr_texts"].append({"url": cu, "text": txt[:2000]})
    # Also capture snippet around "A Correction to this paper" on original page
    bm_orig = re.findall(r'[^<>]{0,80}(?:Correction to this (?:paper|article)|updated to rectify|been published)[^<>]{0,200}', html, re.I)
    info["orig_banner_snippets"] = [re.sub(r"\s+", " ", s).strip() for s in bm_orig[:4]]
    return info

def main():
    with open(MANIFEST, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    with open(API_JSON, "r", encoding="utf-8") as f:
        api = json.load(f)

    # Fetch ALL PMIDs cleanly in small batches
    pmids = [m["pmid"] for m in manifest if m.get("pmid")]
    pm_map = efetch_pmids(pmids)

    # Also check DOI 68270-7 which had empty PMID
    for m in manifest:
        if not m.get("pmid"):
            url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={urllib.parse.quote(m['doi'])}[aid]&retmode=json"
            try:
                j = requests.get(url, headers=HEADERS, timeout=15).json()
                ids = j.get("esearchresult", {}).get("idlist", [])
                if ids:
                    extra = efetch_pmids(ids)
                    pm_map.update(extra)
                    api[m["doi"]]["pmid"] = ids[0]
                    print(f"Resolved missing PMID for {m['doi']} -> {ids[0]}")
            except Exception:
                pass

    # Merge into api_metadata_complete
    for m in manifest:
        doi = m["doi"]
        rec = api.get(doi, {})
        pmid = rec.get("pmid") or m.get("pmid", "")
        pm = pm_map.get(pmid, {})
        if pm:
            rec["pubmed_ok"] = True
            rec["pmcid"] = pm.get("pmcid") or rec.get("pmcid", "")
            rec["pubmed_pubtypes"] = pm.get("pubtypes", [])
            rec["pubmed_comments"] = pm.get("comments", [])
            rec["cn_email_count"] = pm.get("cn_email_count", 0)
            rec["emails_count"] = len(pm.get("emails", []))
            rec["emails_sample"] = pm.get("emails", [])[:5]
            rec["last_aff_sample"] = pm.get("last_aff_str", "")[:600]
            rec["first_aff_sample"] = pm.get("first_aff_str", "")[:400]
            c_last = classify_country(pm.get("last_aff_str", ""))
            if c_last == "UNKNOWN":
                c_last = classify_country(pm.get("all_aff_str", ""))
            rec["country_class"] = c_last
            # Recompute true retracted / corrected flags cleanly
            cr_t = [u.get("type", "").lower() for u in (rec.get("crossref_notices") or [])]
            pm_pt = [p.lower() for p in (pm.get("pubtypes") or [])]
            pm_rt = [c.get("reftype", "").lower() for c in (pm.get("comments") or [])]
            rec["is_retracted"] = any("retract" in x for x in cr_t + pm_pt + pm_rt)
            # Only treat nature_notices if it is an exact standalone banner ('Author Correction', 'Publisher Correction'), NOT ref list!
            nat_banner = any(n.strip().lower() in ("author correction", "publisher correction", "retraction note", "editor's note", "expression of concern") for n in (rec.get("nature_notices") or []))
            rec["is_corrected_clean"] = (
                any(k in x for x in cr_t + pm_rt for k in ["errat", "corrig", "correct", "concern"])
                or nat_banner
            )
        else:
            rec["pubmed_ok"] = False
        api[doi] = rec

    # Check exact correction texts for all flagged corrected papers
    corr_dois = [d for d, v in api.items() if v.get("is_corrected_clean") or v.get("is_retracted")]
    print(f"Fetching exact correction texts for {len(corr_dois)} DOIs: {corr_dois}")
    corr_info = {}
    for d in corr_dois:
        corr_info[d] = fetch_correction_text(d, api[d].get("crossref_notices", []), api[d].get("pubmed_comments", []))
        time.sleep(0.5)

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(api, f, ensure_ascii=False, indent=1)
    with open(CORR_JSON, "w", encoding="utf-8") as f:
        json.dump(corr_info, f, ensure_ascii=False, indent=1)

    n_pm = sum(1 for v in api.values() if v.get("pubmed_ok"))
    n_ret = sum(1 for v in api.values() if v.get("is_retracted"))
    n_cor = sum(1 for v in api.values() if v.get("is_corrected_clean"))
    countries = {}
    for v in api.values():
        c = v.get("country_class", "UNKNOWN")
        countries[c] = countries.get(c, 0) + 1
    print(f"COMPLETE. PubMedOK={n_pm}/90, Retracted={n_ret}, CorrectedClean={n_cor}, Countries={countries}")

if __name__ == "__main__":
    main()

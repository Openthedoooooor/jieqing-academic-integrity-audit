import csv
import json
import re
import time
from pathlib import Path
import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs")
S = requests.Session()
retry = Retry(total=3, connect=3, read=3, backoff_factor=0.8, status_forcelist=[429, 500, 502, 503, 504], raise_on_status=False)
S.mount("https://", HTTPAdapter(max_retries=retry))
S.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"})


def safe_get(url, params=None, timeout=25):
    for i in range(3):
        try:
            r = S.get(url, params=params, timeout=timeout, allow_redirects=True)
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.0 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(1.0 * (i + 1))
    return None


def fetch_notice_text(pmid, pmcid, doi):
    # 1. Check PMC ID converter if pmcid missing
    if not pmcid and pmid:
        r = safe_get("https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/",
                     params={"ids": pmid, "format": "json"})
        if r and r.status_code == 200:
            for rec in r.json().get("records", []):
                if rec.get("pmcid"):
                    pmcid = rec["pmcid"]
    # 2. Fetch PMC XML
    if pmcid:
        num = pmcid.upper().replace("PMC", "")
        r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": num})
        if r and r.status_code == 200 and "<article" in r.text:
            body = re.search(r"<body.*?</body>", r.text, re.S)
            if body:
                txt = " ".join(re.sub(r"<[^>]+>", " ", body.group(0)).split())
                if len(txt) > 30:
                    return txt[:2500], f"PMC:{pmcid}", pmcid
    # 3. Try EuropePMC / OpenAlex / DOI web page
    if doi:
        r = safe_get(f"https://doi.org/{doi}", timeout=25)
        if r and r.status_code == 200:
            soup = BeautifulSoup(r.text, "lxml")
            for sel in ["div.c-article-body", "div.article-section__content", "section.article-body", "div.article-body", "div#body", "article", "main"]:
                el = soup.select_one(sel)
                if el:
                    txt = " ".join(el.get_text(" ", strip=True).split())
                    if len(txt) > 80 and "just a moment" not in txt.lower() and "enable javascript" not in txt.lower():
                        return txt[:2500], f"WEB:{r.url}", pmcid
    return "", "NONE", pmcid


data = json.load(open(OUT / "c8_portfolios_and_errata.json", encoding="utf-8"))

# Re-fetch any notice with empty/short excerpt or UNFETCHED_NEEDS_CHECK
for lab_id, pdata in data["portfolios"].items():
    for n in pdata["notices"]:
        if n["classification"] == "UNFETCHED_NEEDS_CHECK" or len(n.get("notice_excerpt", "")) < 80:
            txt, src, pmcid = fetch_notice_text(n["notice_pmid"], n.get("notice_pmcid", ""), n.get("notice_doi", ""))
            if pmcid and not n.get("notice_pmcid"):
                n["notice_pmcid"] = pmcid
            if txt:
                n["notice_excerpt"] = txt[:1200]
                n["text_source"] = src
            print(f"[{lab_id}] PMID={n['notice_pmid']} DOI={n['notice_doi']} PMCID={n.get('notice_pmcid','')} SRC={n['text_source']}")
            print(f"   TEXT: {n.get('notice_excerpt','')[:350]}")

with open(OUT / "c8_portfolios_and_errata.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

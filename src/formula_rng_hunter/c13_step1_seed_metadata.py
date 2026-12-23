#!/usr/bin/env python3
"""
Team C13 Step 1: Extract Complete Seed Metadata for:
  1. PMC12823430 / 10.1038/s43587-025-01028-4 (Nature Aging 2026, NSFC Jieqing 82325017)
  2. 10.1038/s41586-022-04782-2 (Nature 2022)
Also inspects read-only sibling registries for grant 82325017 (including its 2 prior errata),
checks ALL MOESM links on Nature HTML for s43587-025-01028-4, downloads any missing .xlsx/.xls,
and inspects retraction_watch.sqlite schema + vector_excel/excel_forensics.py interface.
"""
import csv
import json
import os
import re
import shutil
import sqlite3
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
SEED_DIR = OUT_DIR / "seed_pmc12823430"
SEED_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

def pubmed_esearch(term: str, retmax: int = 20):
    r = requests.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
        params={"db": "pubmed", "term": term, "retmode": "json", "retmax": retmax},
        timeout=30,
    )
    r.raise_for_status()
    return r.json().get("esearchresult", {}).get("idlist", [])

def pubmed_efetch_xml(pmids):
    if not pmids:
        return []
    r = requests.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        params={"db": "pubmed", "id": ",".join(pmids), "retmode": "xml"},
        timeout=45,
    )
    r.raise_for_status()
    root = ET.fromstring(r.text)
    articles = []
    for art in root.findall(".//PubmedArticle"):
        pmid = art.findtext(".//MedlineCitation/PMID", "")
        title = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
        journal = art.findtext(".//Journal/Title", "")
        pub_year = art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate", "")
        doi = ""
        pmcid = ""
        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "doi":
                doi = aid.text or ""
            elif aid.attrib.get("IdType") == "pmc":
                pmcid = aid.text or ""
        authors = []
        for au in art.findall(".//AuthorList/Author"):
            last = au.findtext("LastName", "")
            fore = au.findtext("ForeName", "")
            init = au.findtext("Initials", "")
            affs = [a.text for a in au.findall("AffiliationInfo/Affiliation") if a.text]
            eq = au.attrib.get("EqualContrib", "")
            orcid = ""
            for ident in au.findall("Identifier"):
                if ident.attrib.get("Source") == "ORCID":
                    orcid = ident.text or ""
            authors.append({
                "full_name": f"{fore} {last}".strip(),
                "last_name": last,
                "fore_name": fore,
                "initials": init,
                "equal_contrib": eq,
                "orcid": orcid,
                "affiliations": affs,
            })
        grants = []
        for g in art.findall(".//GrantList/Grant"):
            grants.append({
                "grant_id": g.findtext("GrantID", ""),
                "agency": g.findtext("Agency", ""),
                "country": g.findtext("Country", ""),
            })
        comments = []
        for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            comments.append({
                "ref_type": cc.attrib.get("RefType", ""),
                "ref_source": cc.findtext("RefSource", ""),
                "pmid": cc.findtext("PMID", ""),
            })
        pub_types = [pt.text for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
        articles.append({
            "pmid": pmid,
            "pmcid": pmcid,
            "doi": doi,
            "title": title,
            "journal": journal,
            "pub_year": pub_year,
            "pub_types": pub_types,
            "authors": authors,
            "grants": grants,
            "comments_corrections": comments,
        })
    return articles

def fetch_nature_html_info(article_slug: str):
    url = f"https://www.nature.com/articles/{article_slug}"
    r = requests.get(url, headers=HEADERS, timeout=45)
    r.raise_for_status()
    html = r.text

    # Find ESM links
    esm_links = sorted(set(re.findall(r"https://static-content\.springer\.com/esm/[^\"'<>\\s]+", html)))
    # Also capture link labels near MOESM
    esm_labeled = []
    for link in esm_links:
        fname = link.split("/")[-1]
        # try to find title/description in HTML around link
        idx = html.find(link)
        snippet = ""
        if idx != -1:
            sub = html[max(0, idx - 300): min(len(html), idx + 500)]
            text = re.sub(r"<[^>]+>", " ", sub)
            text = re.sub(r"\s+", " ", text).strip()
            snippet = text[:260]
        esm_labeled.append({"url": link, "filename": fname, "context": snippet})

    # Extract corresponding authors & emails from HTML
    # Nature puts corresponding author links like id="corresp-c1" or "Correspondence to ..."
    corresp_block = ""
    m = re.search(r"Correspondence to.*?</p>", html, re.S | re.I)
    if m:
        corresp_block = re.sub(r"<[^>]+>", " ", m.group(0))
        corresp_block = re.sub(r"\s+", " ", corresp_block).strip()

    # Extract emails (Nature sometimes obfuscates or puts in JSON-LD / mailto / data-corresp)
    emails = sorted(set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", html)))
    # Filter out generic nature/springer emails
    emails = [e for e in emails if not any(d in e.lower() for d in ["nature.com", "springer.com", "springernature.com", "w3.org", "example.com"])]

    # Parse JSON-LD for structured author/email/funding info
    jsonld_list = []
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S):
        try:
            obj = json.loads(m.group(1))
            jsonld_list.append(obj)
        except Exception:
            pass

    # Extract co-first authors ("These authors contributed equally")
    contrib_eq = ""
    m_eq = re.search(r"These authors contributed equally[^<]*", html, re.I)
    if m_eq:
        # get surrounding paragraph
        pos = m_eq.start()
        sub = html[max(0, pos - 200): min(len(html), pos + 600)]
        contrib_eq = re.sub(r"<[^>]+>", " ", sub)
        contrib_eq = re.sub(r"\s+", " ", contrib_eq).strip()

    # Extract author contribution / funding text
    funding_txt = ""
    m_f = re.search(r'id="funding-content"[^>]*>(.*?)</div>', html, re.S | re.I)
    if m_f:
        funding_txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m_f.group(1))).strip()

    # Extract author list with corresponding markers from HTML
    corresp_authors = []
    for m_c in re.finditer(r'data-test="author-name"[^>]*>(.*?)</a>(.*?)</li>', html, re.S):
        name = re.sub(r"<[^>]+>", "", m_c.group(1)).strip()
        tail = m_c.group(2)
        if "corresp" in tail.lower() or "envelope" in tail.lower() or "#corresp" in tail.lower():
            corresp_authors.append(name)

    return {
        "url": url,
        "status_code": r.status_code,
        "corresp_block": corresp_block,
        "corresp_authors_html": corresp_authors,
        "equal_contrib_block": contrib_eq,
        "emails": emails,
        "funding_text": funding_txt,
        "esm_count": len(esm_labeled),
        "esm_links": esm_labeled,
        "jsonld": jsonld_list,
    }

def check_sibling_registries():
    res = {}
    # 1. jieqing_errata_retractions.csv
    p_err = Path("/home/auditor/10T3/paper_audit/cohort_triage/jieqing_errata_retractions.csv")
    if p_err.exists():
        rows = []
        with p_err.open("r", encoding="utf-8", errors="replace") as f:
            reader = csv.DictReader(f)
            res["jieqing_errata_cols"] = reader.fieldnames
            for row in reader:
                line = " ".join(str(v) for v in row.values())
                if "82325017" in line or "Youming Lu" in line or "Lu, Youming" in line or "PMC12823430" in line or "41419665" in line:
                    rows.append(row)
        res["jieqing_errata_82325017"] = rows

    # 2. jieqing_papers.csv
    p_jp = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.csv")
    if p_jp.exists():
        rows = []
        with p_jp.open("r", encoding="utf-8", errors="replace") as f:
            reader = csv.DictReader(f)
            res["jieqing_papers_cols"] = reader.fieldnames
            for row in reader:
                line = " ".join(str(v) for v in row.values())
                if "82325017" in line or "lym@hust.edu.cn" in line or "Youming Lu" in line:
                    rows.append(row)
        res["jieqing_papers_82325017"] = rows

    # 3. jieqing_retraction_hits.csv
    p_rh = Path("/home/auditor/10T3/paper_audit/sweep_text_jieqing/jieqing_retraction_hits.csv")
    if p_rh.exists():
        rows = []
        with p_rh.open("r", encoding="utf-8", errors="replace") as f:
            reader = csv.DictReader(f)
            res["jieqing_retraction_hits_cols"] = reader.fieldnames
            for row in reader:
                line = " ".join(str(v) for v in row.values())
                if "82325017" in line or "Youming Lu" in line or "Lu, Y" in line or "HUST" in line or "Huazhong" in line:
                    rows.append(row)
        res["jieqing_retraction_hits_matches"] = rows[:50]

    # 4. part1b_pi_openalex_retractions.json
    p_oa = Path("/home/auditor/10T3/paper_audit/sweep_text_jieqing/part1b_pi_openalex_retractions.json")
    if p_oa.exists():
        try:
            data = json.loads(p_oa.read_text(encoding="utf-8", errors="replace"))
            matches = []
            if isinstance(data, list):
                for item in data:
                    s = json.dumps(item, ensure_ascii=False)
                    if "82325017" in s or "Youming Lu" in s or "Lu, Youming" in s:
                        matches.append(item)
            elif isinstance(data, dict):
                for k, v in data.items():
                    s = json.dumps(v, ensure_ascii=False)
                    if "82325017" in k or "82325017" in s or "Youming Lu" in s:
                        matches.append({k: v})
            res["part1b_pi_openalex_matches"] = matches
        except Exception as e:
            res["part1b_pi_openalex_err"] = str(e)

    # 5. retraction_watch.sqlite schema & sample
    p_rw = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
    if p_rw.exists():
        con = sqlite3.connect(f"file:{p_rw}?mode=ro", uri=True)
        cur = con.cursor()
        tables = cur.execute("SELECT name, sql FROM sqlite_master WHERE type='table'").fetchall()
        res["rw_tables"] = tables
        if tables:
            tname = tables[0][0]
            res["rw_total_rows"] = cur.execute(f"SELECT COUNT(*) FROM {tname}").fetchone()[0]
            res["rw_sample"] = cur.execute(f"SELECT * FROM {tname} LIMIT 1").fetchall()
        con.close()

    return res

def main():
    out = {}

    # Seed 1: PMC12823430 / 10.1038/s43587-025-01028-4 / PMID 41419665
    print("[1/4] Fetching PubMed XML for Seed 1 (PMID 41419665) & Seed 2 (10.1038/s41586-022-04782-2)...")
    seed2_pmids = pubmed_esearch("10.1038/s41586-022-04782-2[doi]")
    print("  Seed 2 PMIDs:", seed2_pmids)
    pmids_to_fetch = ["41419665"] + seed2_pmids
    articles = pubmed_efetch_xml(pmids_to_fetch)
    out["pubmed_articles"] = articles

    # Fetch Nature HTML for both
    print("[2/4] Fetching Nature HTML for s43587-025-01028-4 and s41586-022-04782-2...")
    nat1 = fetch_nature_html_info("s43587-025-01028-4")
    nat2 = fetch_nature_html_info("s41586-022-04782-2")
    out["nature_s43587_025_01028_4"] = nat1
    out["nature_s41586_022_04782_2"] = nat2

    print(f"  Seed 1 ESM links found on Nature HTML: {nat1['esm_count']}")
    for e in nat1["esm_links"]:
        print(f"    - {e['filename']}  | {e['context'][:100]}")

    # Sync/download ALL .xlsx/.xls/.csv/.tsv of Seed 1 into seed_pmc12823430/
    print("[3/4] Assembling COMPLETE Source Data .xlsx set for PMC12823430 in seed_pmc12823430/...")
    existing_dir = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12823430/suppl")
    assembled = []
    for e in nat1["esm_links"]:
        fname = e["filename"]
        if not any(fname.lower().endswith(ext) for ext in [".xlsx", ".xls", ".xlsm", ".csv", ".tsv"]):
            continue
        dst = SEED_DIR / fname
        src = existing_dir / fname
        if dst.exists() and dst.stat().st_size > 1000:
            assembled.append({"file": fname, "source": "already_in_seed_dir", "size": dst.stat().st_size})
        elif src.exists() and src.stat().st_size > 1000:
            shutil.copy2(src, dst)
            assembled.append({"file": fname, "source": "copied_readonly_from_wave1", "size": dst.stat().st_size})
        else:
            print(f"  Downloading NEW ESM file: {fname} ...")
            rr = requests.get(e["url"], headers=HEADERS, timeout=60)
            rr.raise_for_status()
            dst.write_bytes(rr.content)
            assembled.append({"file": fname, "source": "downloaded_from_nature", "size": dst.stat().st_size})
    # Also check if wave1 had any xlsx not in nat1 esm_links
    if existing_dir.exists():
        for p in sorted(existing_dir.glob("*.xls*")):
            dst = SEED_DIR / p.name
            if not dst.exists():
                shutil.copy2(p, dst)
                assembled.append({"file": p.name, "source": "wave1_extra", "size": dst.stat().st_size})
    out["seed_pmc12823430_xlsx_assembled"] = assembled

    # Check sibling registries
    print("[4/4] Inspecting read-only sibling registries (errata, jieqing_papers, retraction_watch)...")
    out["sibling_registries"] = check_sibling_registries()

    # Save JSON
    out_path = OUT_DIR / "step1_seed_metadata.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {out_path}")

    # Concise summary print
    print("\n================ SEED 1: PMC12823430 (s43587-025-01028-4) ================")
    for a in articles:
        if a["pmid"] == "41419665":
            print(f"PMID={a['pmid']} PMCID={a['pmcid']} DOI={a['doi']} Year={a['pub_year']} Journal={a['journal']}")
            print(f"Title: {a['title']}")
            print(f"Total authors: {len(a['authors'])}")
            for i, au in enumerate(a["authors"], 1):
                print(f"  [{i:2d}] {au['full_name']} (eq={au['equal_contrib']}, orcid={au['orcid']}) | {'; '.join(au['affiliations'][:2])}")
            print("Grants:", a["grants"])
            print("Comments/Corrections:", a["comments_corrections"])
    print("Nature HTML corresp_block:", nat1["corresp_block"])
    print("Nature HTML corresp_authors:", nat1["corresp_authors_html"])
    print("Nature HTML equal_contrib:", nat1["equal_contrib_block"])
    print("Nature HTML emails:", nat1["emails"])
    print("Nature HTML funding:", nat1["funding_text"][:500])
    print(f"Assembled XLSX count: {len(assembled)}")

    print("\n================ SEED 2: 10.1038/s41586-022-04782-2 ================")
    for a in articles:
        if a["pmid"] != "41419665":
            print(f"PMID={a['pmid']} PMCID={a['pmcid']} DOI={a['doi']} Year={a['pub_year']} Journal={a['journal']}")
            print(f"Title: {a['title']}")
            print(f"Total authors: {len(a['authors'])}")
            for i, au in enumerate(a["authors"], 1):
                print(f"  [{i:2d}] {au['full_name']} (eq={au['equal_contrib']}) | {'; '.join(au['affiliations'][:2])}")
            print("Grants:", a["grants"])
    print("Nature HTML corresp_block:", nat2["corresp_block"])
    print("Nature HTML corresp_authors:", nat2["corresp_authors_html"])
    print("Nature HTML emails:", nat2["emails"])

    print("\n================ GRANT 82325017 IN SIBLING REGISTRIES ================")
    sr = out["sibling_registries"]
    print(f"jieqing_errata_82325017 count: {len(sr.get('jieqing_errata_82325017', []))}")
    for row in sr.get("jieqing_errata_82325017", []):
        print("  ERRATUM:", row)
    print(f"jieqing_papers_82325017 count: {len(sr.get('jieqing_papers_82325017', []))}")
    for row in sr.get("jieqing_papers_82325017", []):
        print("  PAPER:", {k: row.get(k) for k in list(row.keys())[:8]})
    print(f"jieqing_retraction_hits matches: {len(sr.get('jieqing_retraction_hits_matches', []))}")
    print(f"part1b_pi_openalex matches: {len(sr.get('part1b_pi_openalex_matches', []))}")
    for m in sr.get("part1b_pi_openalex_matches", []):
        print("  OPENALEX_RET:", str(m)[:400])
    print("RW tables:", sr.get("rw_tables"))
    print("RW total rows:", sr.get("rw_total_rows"))

if __name__ == "__main__":
    main()

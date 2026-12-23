#!/usr/bin/env python3
"""Cluster C174 Harvester:
Arm 1: Shu Zhu / Shu Jeffrey Zhu (C150 Ring-1 escalation, 2018-2026)
Arm 2: SRRSH (excl. Shu Zhu & Hongchuan Jin), WMU1, SUDA1 (Ring-3, 1 paper/distinct last PI, 2021-2026)
Polite NCBI E-utilities (0.4s backoff) + direct Springer-Nature / BMC / PLOS / eLife OA Source Data links.
"""
import json, os, re, time, zipfile, hashlib, shutil, urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

BASE = Path(os.path.expanduser("~/audit_C174_shuzhu_srrsh_wmu1_suda1"))
DL_DIR = BASE / "downloads"
UNPACK_DIR = BASE / "unpacked"
XML_DIR = BASE / "xmls"
EXCL_PATH = BASE / "exclusion_c174.json"
MANIFEST_PATH = BASE / "manifest.json"

for d in (DL_DIR, UNPACK_DIR, XML_DIR, BASE / "results"):
    d.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "ScientificIntegrityAudit/1.0 (academic research; mailto:audit@example.org)",
    "Accept": "*/*",
}
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)

def norm_doi(x):
    if not x: return ""
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", str(x).strip().lower()).strip()

def norm_pmid(x):
    if not x: return ""
    v = re.sub(r"\.0$", "", str(x).strip())
    return v if v.isdigit() else ""

def load_excl():
    d = json.load(open(EXCL_PATH, encoding="utf-8"))
    return (
        set(norm_doi(x) for x in d.get("dois", []) if x),
        set(norm_pmid(x) for x in d.get("pmids", []) if x),
        set(str(x).strip().upper() for x in d.get("pmcids", []) if x),
    )

def http_get(url, timeout=30, retries=3, backoff=0.8, stream=False):
    for i in range(retries):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout, stream=stream, allow_redirects=True)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(backoff * (2 ** i))
                continue
            return r
        except Exception:
            time.sleep(backoff * (2 ** i))
    return None

def esearch_pubmed(term, retmax=300):
    params = {
        "db": "pubmed",
        "term": term,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    }
    url = f"{EUTILS}/esearch.fcgi?" + urllib.parse.urlencode(params)
    time.sleep(0.4)
    r = http_get(url, timeout=30)
    if not r or r.status_code != 200:
        return []
    try:
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []

def efetch_pubmed_batch(pmids, chunk=100):
    articles = []
    for i in range(0, len(pmids), chunk):
        sub = pmids[i:i+chunk]
        params = {"db": "pubmed", "id": ",".join(sub), "retmode": "xml"}
        url = f"{EUTILS}/efetch.fcgi?" + urllib.parse.urlencode(params)
        time.sleep(0.45)
        r = http_get(url, timeout=45)
        if not r or r.status_code != 200:
            log(f"  efetch pubmed batch {i} failed")
            continue
        try:
            root = ET.fromstring(r.content)
        except Exception as e:
            log(f"  XML parse err: {e}")
            continue
        for pa in root.findall(".//PubmedArticle"):
            rec = parse_pubmed_article(pa)
            if rec:
                articles.append(rec)
    return articles

def parse_pubmed_article(pa):
    pmid_el = pa.find(".//MedlineCitation/PMID")
    pmid = norm_pmid(pmid_el.text if pmid_el is not None else "")
    if not pmid:
        return None
    title_el = pa.find(".//Article/ArticleTitle")
    title = "".join(title_el.itertext()).strip() if title_el is not None else ""
    journal_el = pa.find(".//Article/Journal/Title")
    journal = (journal_el.text or "").strip() if journal_el is not None else ""
    j_iso = pa.find(".//Article/Journal/ISOAbbreviation")
    journal_iso = (j_iso.text or "").strip() if j_iso is not None else journal

    # Year
    yr = ""
    for path in (".//Article/Journal/JournalIssue/PubDate/Year", ".//Article/ArticleDate/Year", ".//PubMedPubDate[@PubStatus='pubmed']/Year"):
        el = pa.find(path)
        if el is not None and el.text and el.text.strip().isdigit():
            yr = el.text.strip()
            break

    # Pub types
    ptypes = [((pt.text or "").strip().lower()) for pt in pa.findall(".//PublicationTypeList/PublicationType")]
    if any(p in ptypes for p in ("retracted publication", "published erratum", "comment", "editorial", "letter", "review", "systematic review", "meta-analysis")):
        # Allow meta-analysis? No, skip reviews/editorials/errata/retractions in discovery
        if any(p in ptypes for p in ("retracted publication", "published erratum", "comment", "editorial", "letter", "review")):
            return None

    doi = ""
    pmcid = ""
    for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
        idtype = aid.attrib.get("IdType", "").lower()
        val = (aid.text or "").strip()
        if idtype == "doi" and not doi:
            doi = norm_doi(val)
        elif idtype == "pmc" and not pmcid:
            pmcid = val.upper() if val.upper().startswith("PMC") else f"PMC{val}"

    authors = []
    for idx, au in enumerate(pa.findall(".//Article/AuthorList/Author")):
        ln = (au.findtext("LastName") or "").strip()
        fn = (au.findtext("ForeName") or "").strip()
        ini = (au.findtext("Initials") or "").strip()
        affs = ["".join(a.itertext()).strip() for a in au.findall(".//AffiliationInfo/Affiliation")]
        authors.append({
            "idx": idx,
            "last": ln,
            "fore": fn,
            "initials": ini,
            "aff": " | ".join(affs),
        })

    return {
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "year": int(yr) if yr.isdigit() else 0,
        "journal": journal,
        "journal_iso": journal_iso,
        "title": title,
        "authors": authors,
        "pub_types": ptypes,
    }

def is_shu_zhu_author(au):
    ln = au["last"].lower().strip()
    fn = au["fore"].lower().strip()
    aff = au["aff"].lower()
    if ln != "zhu":
        return False
    # Strict forename matching for Shu / Shu Jeffrey Zhu
    fn_ok = bool(re.match(r"^shu(\s+|-|$)", fn)) or bool(re.match(r"^s\.?\s*j\.?$", fn))
    if not fn_ok:
        return False
    aff_ok = (
        "university of science and technology of china" in aff
        or "ustc" in aff
        or "sir run run shaw" in aff
        or "zhejiang university" in aff
        or "shuzhu@zju.edu.cn" in aff
        or "zhushu@ustc.edu.cn" in aff
    )
    return aff_ok

def is_hongchuan_jin_paper(authors):
    for au in authors:
        ln = au["last"].lower().strip()
        fn = au["fore"].lower().strip()
        if ln == "jin" and re.match(r"^hong[\s\-]*chuan$", fn):
            return True
    return False

def is_shu_zhu_paper(authors):
    return any(is_shu_zhu_author(au) for au in authors)

def classify_shu_zhu_role(authors):
    n = len(authors)
    for i, au in enumerate(authors):
        if is_shu_zhu_author(au):
            if i == n - 1:
                return "last/senior"
            if "@" in au["aff"] and ("shuzhu" in au["aff"].lower() or "zhushu" in au["aff"].lower()):
                return "co-corresponding"
            if i >= n - 2:
                return "co-last/senior"
            if i == 0:
                return "first"
            return "middle"
    return "unknown"

def extract_xlsx_links_from_xml(xml_bytes):
    links = []
    try:
        text = xml_bytes.decode("utf-8", errors="ignore")
    except Exception:
        return links
    # Look for supplementary material hrefs ending in xlsx, xls, zip
    for m in re.finditer(r'href="([^"]+\.(?:xlsx|xls|zip))"', text, re.I):
        href = m.group(1)
        if href.startswith("http"):
            links.append(href)
        else:
            links.append(href)
    return sorted(set(links))

def extract_springer_source_data_urls(doi):
    """Fetch publisher landing page HTML for Springer-Nature/BMC/PLOS/eLife OA links."""
    urls = []
    if not doi:
        return urls
    # Springer-Nature family (10.1038/, 10.1186/, 10.1007/)
    if doi.startswith(("10.1038/", "10.1186/")):
        base_url = f"https://doi.org/{doi}"
        r = http_get(base_url, timeout=20, retries=2)
        if r and r.status_code == 200:
            html = r.text
            # Direct static-content.springer.com MOESM links
            for m in re.finditer(r'https?://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|zip)', html, re.I):
                urls.append(m.group(0))
            for m in re.finditer(r'//static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|zip)', html, re.I):
                urls.append("https:" + m.group(0))
    return sorted(set(urls))

def is_valid_excel_or_zip(path):
    if not os.path.exists(path) or os.path.getsize(path) < 256:
        return False
    with open(path, "rb") as f:
        head = f.read(8)
    return head.startswith(b"PK\x03\x04") or head.startswith(b"\xD0\xCF\x11\xE0")

def unpack_zip_recursive(zip_path, dest_dir):
    found = []
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            for member in zf.namelist():
                if member.endswith("/") or "__MACOSX" in member:
                    continue
                ext = os.path.splitext(member)[1].lower()
                if ext in (".xlsx", ".xls", ".zip"):
                    safe = os.path.basename(member)
                    if not safe:
                        continue
                    out_p = Path(dest_dir) / (hashlib.md5(member.encode("utf-8", errors="ignore")).hexdigest()[:6] + "_" + safe)
                    with zf.open(member) as src, open(out_p, "wb") as dst:
                        shutil.copyfileobj(src, dst)
                    if is_valid_excel_or_zip(out_p):
                        if ext == ".zip":
                            found.extend(unpack_zip_recursive(out_p, dest_dir))
                        else:
                            found.append(str(out_p))
                    else:
                        out_p.unlink(missing_ok=True)
    except Exception:
        pass
    return found

def download_file_safe(url, out_dir, pmcid=""):
    # Try direct URL, or PMC OA media fallback
    candidates = [url]
    if not url.startswith("http") and pmcid:
        candidates = [
            f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{url}",
            f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{url}",
        ]
    fname = re.sub(r"[^A-Za-z0-9._\-]", "_", os.path.basename(url.split("?")[0]))
    if not fname:
        fname = hashlib.md5(url.encode()).hexdigest()[:10] + ".xlsx"
    out_p = Path(out_dir) / fname
    if out_p.exists() and is_valid_excel_or_zip(out_p):
        return str(out_p)
    for c_url in candidates:
        r = http_get(c_url, timeout=35, retries=2, stream=True)
        if not r or r.status_code != 200:
            continue
        ct = (r.headers.get("Content-Type") or "").lower()
        if "text/html" in ct:
            continue
        try:
            with open(out_p, "wb") as f:
                for chunk in r.iter_content(65536):
                    if chunk:
                        f.write(chunk)
            if is_valid_excel_or_zip(out_p):
                return str(out_p)
            out_p.unlink(missing_ok=True)
        except Exception:
            out_p.unlink(missing_ok=True)
    return None

def harvest_paper_artifacts(rec):
    hub = rec["hub"]
    pmid = rec["pmid"]
    pmcid = rec.get("pmcid", "")
    doi = rec.get("doi", "")
    paper_dir = DL_DIR / hub / pmid
    paper_unpack = UNPACK_DIR / hub / pmid
    paper_dir.mkdir(parents=True, exist_ok=True)
    paper_unpack.mkdir(parents=True, exist_ok=True)

    xml_path = ""
    raw_links = []
    if pmcid:
        xp = XML_DIR / f"{hub}_{pmcid}.xml"
        if xp.exists() and xp.stat().st_size > 1000:
            xml_bytes = xp.read_bytes()
            xml_path = str(xp)
        else:
            time.sleep(0.42)
            url = f"{EUTILS}/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml"
            r = http_get(url, timeout=40, retries=2)
            if r and r.status_code == 200 and b"<article" in r.content[:2000]:
                xp.write_bytes(r.content)
                xml_bytes = r.content
                xml_path = str(xp)
            else:
                xml_bytes = b""
        if xml_bytes:
            raw_links.extend(extract_xlsx_links_from_xml(xml_bytes))

    # Also grab Springer-Nature direct links (reliable & fast, avoids EuropePMC 503)
    if doi.startswith(("10.1038/", "10.1186/")):
        sp_links = extract_springer_source_data_urls(doi)
        # Prefer Source Data / MOESM xlsx/xls/zip
        raw_links.extend(sp_links)

    # Deduplicate links preserving order
    seen_l = set()
    uniq_links = []
    for u in raw_links:
        if u not in seen_l:
            seen_l.add(u)
            uniq_links.append(u)

    downloaded = []
    excel_files = []
    for u in uniq_links[:18]:  # safety cap per paper
        p = download_file_safe(u, paper_dir, pmcid=pmcid)
        if p:
            downloaded.append(p)
            if p.lower().endswith(".zip"):
                excel_files.extend(unpack_zip_recursive(p, paper_unpack))
            elif p.lower().endswith((".xlsx", ".xls")):
                excel_files.append(p)

    rec["xml_path"] = xml_path
    rec["source_links_found"] = len(uniq_links)
    rec["downloaded_files"] = downloaded
    rec["excel_files"] = sorted(set(excel_files))
    rec["has_excel"] = len(rec["excel_files"]) > 0
    rec["has_xml"] = bool(xml_path)
    return rec

def select_ring3_candidates(hub_name, queries, aff_regex, excl_dois, excl_pmids, excl_pmcids, target_pis=20, extra_exclude_fn=None):
    log(f"=== Discovering {hub_name} Ring-3 ===")
    seen_pmids = set()
    all_pmids = []
    for q in queries:
        ids = esearch_pubmed(q, retmax=250)
        log(f"  query -> {len(ids)} PMIDs")
        for x in ids:
            if x not in seen_pmids and x not in excl_pmids:
                seen_pmids.add(x)
                all_pmids.append(x)

    log(f"  Fetching PubMed metadata for {len(all_pmids)} unique PMIDs...")
    arts = efetch_pubmed_batch(all_pmids[:350], chunk=100)
    log(f"  Parsed {len(arts)} research articles (reviews/errata/retractions filtered)")

    selected = []
    used_pis = set()
    for art in arts:
        if art["doi"] and art["doi"] in excl_dois:
            continue
        if art["pmid"] in excl_pmids:
            continue
        if art["pmcid"] and art["pmcid"] in excl_pmcids:
            continue
        if not art["authors"]:
            continue
        if extra_exclude_fn and extra_exclude_fn(art["authors"]):
            continue
        # Strict PRIMARY LAST-AUTHOR affiliation match
        last_au = art["authors"][-1]
        if not re.search(aff_regex, last_au["aff"], re.I):
            continue
        ln = last_au["last"].lower().strip()
        fn = last_au["fore"].lower().strip()
        if not ln or not fn:
            continue
        pi_key = (ln, fn.split()[0])
        if pi_key in used_pis:
            continue
        # Prefer papers with PMCID OR Springer-Nature DOI (OA Source Data)
        has_oa_route = bool(art["pmcid"]) or art["doi"].startswith(("10.1038/", "10.1186/"))
        if not has_oa_route:
            continue
        used_pis.add(pi_key)
        art["hub"] = hub_name
        art["pi_name"] = f"{last_au['fore']} {last_au['last']}".strip()
        art["institution"] = last_au["aff"][:240]
        art["author_role"] = "last/senior"
        selected.append(art)
        if len(selected) >= target_pis + 8:  # buffer in case a few fail download
            break
    log(f"  Selected {len(selected)} distinct primary-last PIs for {hub_name}")
    return selected

def main():
    excl_dois, excl_pmids, excl_pmcids = load_excl()
    log(f"Loaded exclusions: DOIs={len(excl_dois)}, PMIDs={len(excl_pmids)}, PMCIDs={len(excl_pmcids)}")

    # === ARM 1: Shu Zhu / Shu Jeffrey Zhu Ring-1 (2018-2026) ===
    log("=== Discovering Arm 1: Shu Zhu / Shu Jeffrey Zhu (USTC / SRRSH) ===")
    sz_queries = [
        '("Shu Zhu"[Author] OR "Shu Jeffrey Zhu"[Author]) AND ("University of Science and Technology of China"[Affiliation] OR "Sir Run Run Shaw Hospital"[Affiliation] OR "Zhejiang University"[Affiliation]) AND 2018:2026[dp]',
        '("Zhu S"[Author]) AND ("University of Science and Technology of China"[Affiliation] OR "Sir Run Run Shaw Hospital"[Affiliation]) AND ("immun*"[Title/Abstract] OR "inflammasome"[Title/Abstract] OR "microbiota"[Title/Abstract] OR "gut"[Title/Abstract] OR "SFTSV"[Title/Abstract] OR "gasdermin"[Title/Abstract] OR "interferon"[Title/Abstract] OR "innate"[Title/Abstract] OR "pyroptosis"[Title/Abstract]) AND 2018:2026[dp]',
    ]
    sz_pmids = []
    seen = set()
    for q in sz_queries:
        ids = esearch_pubmed(q, retmax=200)
        log(f"  Shu Zhu query -> {len(ids)} PMIDs")
        for x in ids:
            if x not in seen and x not in excl_pmids:
                seen.add(x)
                sz_pmids.append(x)
    sz_arts = efetch_pubmed_batch(sz_pmids, chunk=100)
    sz_selected = []
    for art in sz_arts:
        if art["doi"] and art["doi"] in excl_dois:
            continue
        if art["pmid"] in excl_pmids:
            continue
        if art["pmcid"] and art["pmcid"] in excl_pmcids:
            continue
        if not is_shu_zhu_paper(art["authors"]):
            continue
        # Double-check seed exclusion
        if art["doi"] == "10.1038/s41564-026-02411-6" or art["pmid"] == "42477069":
            continue
        role = classify_shu_zhu_role(art["authors"])
        art["hub"] = "SHU_ZHU_R1"
        art["pi_name"] = "Shu Zhu (Shu Jeffrey Zhu)"
        art["institution"] = "ZJU Sir Run Run Shaw Hospital / USTC Immunology"
        art["author_role"] = role
        # Keep papers with PMCID or Springer-Nature DOI (OA Source Data)
        if art["pmcid"] or art["doi"].startswith(("10.1038/", "10.1186/")):
            sz_selected.append(art)
    log(f"  Arm 1 Shu Zhu verified non-seed OA-routable papers: {len(sz_selected)} (of {len(sz_arts)} raw hits)")

    # === ARM 2: 3 Major Yangtze River Delta Flagship Hospitals Ring-3 (2021-2026) ===
    oa_j_filter = '("Nat Commun"[Journal] OR "Cell Discov"[Journal] OR "Signal Transduct Target Ther"[Journal] OR "Mol Cancer"[Journal] OR "Commun Biol"[Journal] OR "Sci Rep"[Journal] OR "Nat Microbiol"[Journal] OR "Nat Immunol"[Journal] OR "Nat Med"[Journal] OR "Nat Metab"[Journal] OR "Nat Cell Biol"[Journal] OR "PLoS Biol"[Journal] OR "eLife"[Journal] OR "J Clin Invest"[Journal] OR "Cell Death Dis"[Journal] OR "J Exp Clin Cancer Res"[Journal] OR "Exp Mol Med"[Journal] OR "BMC Med"[Journal] OR "BMC Biol"[Journal] OR "npj"[Journal])'

    srrsh_sel = select_ring3_candidates(
        "SRRSH",
        [
            f'"Sir Run Run Shaw Hospital"[Affiliation] AND 2021:2026[dp] AND {oa_j_filter}',
            '"Sir Run Run Shaw Hospital"[Affiliation] AND 2022:2026[dp] AND free full text[Filter]',
        ],
        r"sir run run shaw",
        excl_dois, excl_pmids, excl_pmcids,
        target_pis=20,
        extra_exclude_fn=lambda aus: is_shu_zhu_paper(aus) or is_hongchuan_jin_paper(aus),
    )

    wmu1_sel = select_ring3_candidates(
        "WMU1",
        [
            f'"First Affiliated Hospital of Wenzhou Medical University"[Affiliation] AND 2021:2026[dp] AND {oa_j_filter}',
            '"First Affiliated Hospital of Wenzhou Medical University"[Affiliation] AND 2022:2026[dp] AND free full text[Filter]',
        ],
        r"first affiliated hospital of wenzhou medical university",
        excl_dois, excl_pmids, excl_pmcids,
        target_pis=20,
    )

    suda1_sel = select_ring3_candidates(
        "SUDA1",
        [
            f'"First Affiliated Hospital of Soochow University"[Affiliation] AND 2021:2026[dp] AND {oa_j_filter}',
            '"First Affiliated Hospital of Soochow University"[Affiliation] AND 2022:2026[dp] AND free full text[Filter]',
        ],
        r"first affiliated hospital of soochow university",
        excl_dois, excl_pmids, excl_pmcids,
        target_pis=20,
    )

    all_papers = sz_selected + srrsh_sel + wmu1_sel + suda1_sel

    # Programmatic ZERO-OVERLAP assertion before downloading
    hit_dois = set(p["doi"] for p in all_papers if p["doi"]) & excl_dois
    hit_pmids = set(p["pmid"] for p in all_papers if p["pmid"]) & excl_pmids
    assert len(hit_dois) == 0, f"DOI overlap detected: {hit_dois}"
    assert len(hit_pmids) == 0, f"PMID overlap detected: {hit_pmids}"
    log(f"ZERO-OVERLAP ASSERTION PASSED! Total papers to harvest artifacts: {len(all_papers)}")

    # Harvest artifacts (polite 4 threads so NCBI stays happy)
    results = []
    # Deduplicate same paper across hubs if any (shouldn't happen)
    seen_p = set()
    uniq_papers = []
    for p in all_papers:
        if p["pmid"] not in seen_p:
            seen_p.add(p["pmid"])
            uniq_papers.append(p)

    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(harvest_paper_artifacts, p): p for p in uniq_papers}
        done = 0
        for fut in as_completed(futs):
            done += 1
            try:
                res = fut.result()
                results.append(res)
                if done % 10 == 0 or res.get("has_excel"):
                    log(f"  [{done}/{len(uniq_papers)}] {res['hub']} PMID={res['pmid']} doi={res['doi']} xml={res['has_xml']} excel={len(res['excel_files'])}")
            except Exception as e:
                log(f"  harvest err: {e}")

    # Trim Ring-3 hubs to clean max 20 papers each (prioritizing those with Excel or XML)
    final = []
    by_hub = {}
    for r in results:
        by_hub.setdefault(r["hub"], []).append(r)

    for h in ("SHU_ZHU_R1", "SRRSH", "WMU1", "SUDA1"):
        recs = by_hub.get(h, [])
        if h == "SHU_ZHU_R1":
            final.extend(recs)
        else:
            # Keep all with Excel first, then XML, cap at 20 distinct PIs
            recs.sort(key=lambda x: (1 if x["has_excel"] else 0, 1 if x["has_xml"] else 0, x.get("year", 0)), reverse=True)
            final.extend(recs[:20])

    # Summary stats
    stats = {}
    for h in ("SHU_ZHU_R1", "SRRSH", "WMU1", "SUDA1"):
        recs = [r for r in final if r["hub"] == h]
        stats[h] = {
            "papers_total": len(recs),
            "papers_with_excel": sum(1 for r in recs if r["has_excel"]),
            "excel_files_total": sum(len(r["excel_files"]) for r in recs),
            "papers_with_xml": sum(1 for r in recs if r["has_xml"]),
            "distinct_pis": len(set(r["pi_name"] for r in recs)),
        }
    log("HARVEST COMPLETE: " + json.dumps(stats, ensure_ascii=False))

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump({"stats": stats, "papers": final}, f, ensure_ascii=False, indent=2)
    log(f"Saved manifest -> {MANIFEST_PATH}")

if __name__ == "__main__":
    main()

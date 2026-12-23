import json
import re
import sqlite3
import time
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
OUT_DIR = Path("/home/auditor/10T3/paper_audit/benchmarks_real/discovery")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_session():
    s = requests.Session()
    retry = Retry(total=4, connect=4, read=4, backoff_factor=1.0, status_forcelist=[429, 500, 502, 503, 504], raise_on_status=False)
    adapter = HTTPAdapter(max_retries=retry, pool_connections=10, pool_maxsize=10)
    s.mount("https://", adapter)
    s.mount("http://", adapter)
    s.headers.update({"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"})
    return s


S = make_session()


def safe_get(url, params=None, timeout=25, stream=False, retries=4):
    for attempt in range(retries):
        try:
            r = S.get(url, params=params, timeout=timeout, allow_redirects=True, stream=stream)
            if r.status_code in (429, 500, 502, 503, 504):
                r.close()
                time.sleep(1.2 * (attempt + 1))
                continue
            return r
        except Exception as e:
            time.sleep(1.0 * (attempt + 1))
            if attempt == retries - 1:
                return None
    return None


def idconv_batch(ids):
    if not ids:
        return {}
    out = {}
    for start in range(0, len(ids), 60):
        chunk = ids[start:start + 60]
        r = safe_get("https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/",
                     params={"ids": ",".join(chunk), "format": "json", "tool": "paper_audit_bench", "email": "audit@example.org"})
        if not r or r.status_code != 200:
            continue
        try:
            for rec in r.json().get("records", []):
                req = str(rec.get("requested-id", "")).lower()
                if rec.get("pmcid"):
                    out[req] = rec
        except Exception:
            pass
        time.sleep(0.3)
    return out


def ncbi_esearch(db, term, retmax=30):
    r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                 params={"db": db, "term": term, "retmax": retmax, "retmode": "json", "sort": "pub+date"})
    if not r or r.status_code != 200:
        return []
    try:
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []


def ncbi_efetch_pmc_xml(pmcid):
    num = str(pmcid).upper().replace("PMC", "")
    r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": num}, timeout=30)
    if r and r.status_code == 200 and "<article" in r.text:
        return r.text
    return None


def openalex_work(doi):
    if not doi:
        return {}
    r = safe_get(f"https://api.openalex.org/works/https://doi.org/{doi}", timeout=20)
    if not r or r.status_code != 200:
        return {}
    try:
        j = r.json()
        pl = j.get("primary_location") or {}
        boa = j.get("best_oa_location") or {}
        return {
            "is_retracted": j.get("is_retracted"),
            "is_oa": (j.get("open_access") or {}).get("is_oa"),
            "oa_status": (j.get("open_access") or {}).get("oa_status"),
            "pdf_url": pl.get("pdf_url") or boa.get("pdf_url"),
            "landing_url": pl.get("landing_page_url") or boa.get("landing_page_url"),
        }
    except Exception:
        return {}


def probe_pdf_url(doi, pmcid, oax_pdf=None):
    candidates = []
    if oax_pdf:
        candidates.append(oax_pdf)
    if doi:
        dl = doi.lower()
        if dl.startswith("10.1371/journal."):
            slug = dl.split("journal.")[1].split(".")[0]
            jmap = {"pone": "plosone", "pbio": "plosbiology", "pgen": "plosgenetics", "pmed": "plosmedicine", "ppat": "plospathogens"}
            if slug in jmap:
                candidates.append(f"https://journals.plos.org/{jmap[slug]}/article/file?id={doi}&type=printable")
        elif dl.startswith("10.1038/"):
            suffix = doi.split("10.1038/")[1]
            candidates.append(f"https://www.nature.com/articles/{suffix}.pdf")
        elif dl.startswith("10.1186/"):
            # BioMed Central / Springer Open PDF
            candidates.append(f"https://link.springer.com/content/pdf/{doi}.pdf")
        elif dl.startswith("10.7554/elife."):
            num = doi.split("eLife.")[1].split(".")[0] if "eLife." in doi else doi.split("elife.")[1].split(".")[0]
            candidates.append(f"https://elifesciences.org/articles/{num}")
    if pmcid:
        candidates.append(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/")

    for url in candidates:
        if "elifesciences.org/articles/" in url and not url.endswith(".pdf"):
            r = safe_get(url, timeout=20)
            if r and r.status_code == 200:
                m = re.search(r'https://cdn\.elifesciences\.org/articles/\d+/elife-\d+-v\d+\.pdf', r.text)
                if m:
                    return m.group(0)
            continue
        r = safe_get(url, timeout=20, stream=True)
        if not r:
            continue
        try:
            ct = r.headers.get("Content-Type", "").lower()
            first = next(r.iter_content(16), b"")
            final_url = r.url
            r.close()
            if r.status_code == 200 and (first.startswith(b"%PDF") or "pdf" in ct):
                return final_url
        except Exception:
            try:
                r.close()
            except Exception:
                pass
    return None


def xml_plain_text(xml_str):
    body = re.search(r'<body.*?</body>', xml_str, re.S)
    txt = body.group(0) if body else xml_str
    return " ".join(re.sub(r'<[^>]+>', ' ', txt).split())


conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
conn.row_factory = sqlite3.Row

# -------------------------------------------------------------------------
# 1. CASE 2 RETRACTED: 5 Real Retracted PMC OA Image / Western Blot Duplication Papers
# -------------------------------------------------------------------------
print("=== [1] CASE 2 RETRACTED: Querying Retraction Watch SQLite (case-insensitive OA journals) ===")
rows_c2 = conn.execute("""
    SELECT title, journal, publisher, author, original_doi, original_pmid, retraction_doi, retraction_pmid,
           retraction_date_iso, original_date_iso, reason, paywalled
    FROM retractions
    WHERE LOWER(retraction_nature) = 'retraction'
      AND (reason LIKE '%Duplication of Image%' OR reason LIKE '%Manipulation of Images%')
      AND LOWER(journal) IN ('plos one', 'scientific reports', 'nature communications', 'cell death & disease', 'bmc cancer', 'frontiers in oncology')
      AND original_doi != '' AND retraction_doi != ''
      AND retraction_date_iso >= '2022-01-01'
    ORDER BY retraction_date_iso DESC
    LIMIT 80
""").fetchall()
print(f"Found {len(rows_c2)} RW candidates for Case 2.")

orig_map = idconv_batch([r["original_doi"].strip() for r in rows_c2])
ret_map = idconv_batch([r["retraction_doi"].strip() for r in rows_c2])

case2_retracted = []
for r in rows_c2:
    if len(case2_retracted) >= 6:
        break
    odoi = r["original_doi"].strip()
    rdoi = r["retraction_doi"].strip()
    orec = orig_map.get(odoi.lower())
    rrec = ret_map.get(rdoi.lower())
    if not orec or not rrec:
        continue
    opmc = orec["pmcid"]
    rpmc = rrec["pmcid"]
    rxml = ncbi_efetch_pmc_xml(rpmc)
    if not rxml:
        continue
    rtxt = xml_plain_text(rxml)
    low = rtxt.lower()
    has_wb = ("blot" in low or "western" in low)
    if not (has_wb and ("duplicat" in low or "manipulat" in low or "overlap" in low or "similar" in low or "reuse" in low)):
        continue
    oxml = ncbi_efetch_pmc_xml(opmc)
    if not oxml:
        continue
    figs = re.findall(r'<graphic[^>]+xlink:href="([^"]+)"', oxml)
    if len(figs) < 3:
        continue
    oax = openalex_work(odoi)
    pdf_url = probe_pdf_url(odoi, opmc, oax.get("pdf_url"))
    if not pdf_url:
        continue
    case2_retracted.append({
        "pmcid": opmc,
        "pmid": str(orec.get("pmid", r["original_pmid"])),
        "doi": odoi,
        "title": r["title"],
        "journal": r["journal"],
        "original_date": r["original_date_iso"],
        "retraction_date": r["retraction_date_iso"],
        "retraction_doi": rdoi,
        "retraction_pmcid": rpmc,
        "rw_reason": r["reason"],
        "mentions_western_blot": has_wb,
        "figure_count_in_xml": len(figs),
        "sample_fig_hrefs": figs[:6],
        "pdf_url": pdf_url,
        "retraction_excerpt": rtxt[:700],
    })
    print(f"  [C2 RET OK] {opmc} | {odoi} | {r['journal']} | wb={has_wb} | figs={len(figs)} | pdf={pdf_url[:70]}")
    time.sleep(0.35)

# -------------------------------------------------------------------------
# 2. CASE 3 RETRACTED: 3 Real Retracted PMC OA Primer / Nucleotide Sequence Error Papers
# -------------------------------------------------------------------------
print("\n=== [2] CASE 3 RETRACTED: Querying NCBI PMC Retraction Notices for Primer/Sequence Errors ===")
c3_notice_ids = ncbi_esearch(
    "pmc",
    '(("Retraction"[Title] OR "Retraction Note"[Title]) AND ("nucleotide sequence"[Text Word] OR "primer sequences"[Text Word] OR "wrongly identified"[Text Word] OR "non-targeting"[Text Word] OR "Seek & Blastn"[Text Word] OR "PCR primers"[Text Word] OR "shRNA"[Text Word] OR "siRNA"[Text Word] OR "primers"[Text Word]) AND open access[filter])',
    retmax=50
)
print(f"NCBI PMC returned {len(c3_notice_ids)} candidate primer-error retraction notices.")

case3_retracted = []
seen_c3 = set()
for nid in c3_notice_ids:
    if len(case3_retracted) >= 4:
        break
    rpmc = f"PMC{nid}"
    rxml = ncbi_efetch_pmc_xml(rpmc)
    if not rxml:
        continue
    rtxt = xml_plain_text(rxml)
    low = rtxt.lower()
    if not any(k in low for k in ["nucleotide sequence", "primer", "non-targeting", "wrongly identified", "shrna", "sirna", "oligonucleotide", "sequence reagent"]):
        continue
    if not any(k in low for k in ["incorrect", "wrong", "mismatch", "not target", "invalid", "error", "inconsisten", "concern", "unreliable", "retract"]):
        continue
    self_doi_m = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', rxml)
    self_doi = self_doi_m.group(1).strip() if self_doi_m else ""
    rel_pmids = re.findall(r'<related-article[^>]+xlink:href="(\d{6,9})"', rxml)
    rel_dois = re.findall(r'<related-article[^>]+xlink:href="(10\.[^"]+)"', rxml)
    rel_pmcs = re.findall(r'<related-article[^>]+xlink:href="(PMC\d+)"', rxml, re.I)
    r_dois = [d.rstrip('.,;)]') for d in re.findall(r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+', rxml)]
    cand_ids = list(dict.fromkeys(rel_pmcs + rel_dois + rel_pmids + [d for d in r_dois if d.lower() != self_doi.lower()]))[:6]
    if not cand_ids:
        continue
    conv = idconv_batch(cand_ids)
    target_rec = None
    for cid in cand_ids:
        rec = conv.get(cid.lower())
        if rec and rec.get("pmcid") and rec["pmcid"] != rpmc:
            target_rec = rec
            break
    if not target_rec:
        continue
    opmc = target_rec["pmcid"]
    if opmc in seen_c3:
        continue
    oxml = ncbi_efetch_pmc_xml(opmc)
    if not oxml:
        continue
    otxt = xml_plain_text(oxml)
    seqs = [s for s in re.findall(r'\b[ACGTUacgtu]{18,35}\b', otxt) if len(set(s.upper())) >= 3]
    if len(seqs) < 2:
        continue
    odoi = target_rec.get("doi", "")
    oax = openalex_work(odoi)
    pdf_url = probe_pdf_url(odoi, opmc, oax.get("pdf_url"))
    tm = re.search(r'<article-title>(.*?)</article-title>', oxml, re.S)
    jm = re.search(r'<journal-title>(.*?)</journal-title>', oxml, re.S)
    title = " ".join(re.sub(r'<[^>]+>', '', tm.group(1)).split()) if tm else ""
    journal = " ".join(re.sub(r'<[^>]+>', '', jm.group(1)).split()) if jm else ""
    seen_c3.add(opmc)
    case3_retracted.append({
        "pmcid": opmc,
        "pmid": str(target_rec.get("pmid", "")),
        "doi": odoi,
        "title": title,
        "journal": journal,
        "retraction_pmcid": rpmc,
        "retraction_doi": self_doi,
        "primer_seq_count_in_xml": len(seqs),
        "sample_seqs": seqs[:8],
        "pdf_url": pdf_url,
        "retraction_excerpt": rtxt[:700],
    })
    print(f"  [C3 RET OK] {opmc} | {odoi} | {journal} | seqs={len(seqs)} | pdf={str(pdf_url)[:60]}")
    time.sleep(0.35)

# -------------------------------------------------------------------------
# 3. CASE 4 RETRACTED: Spectra / XRD / FTIR / Raman OA Vector PDFs
# -------------------------------------------------------------------------
print("\n=== [3] CASE 4 RETRACTED SPECTRA: Querying Retraction Watch SQLite ===")
rows_c4 = conn.execute("""
    SELECT title, journal, publisher, original_doi, original_pmid, retraction_doi, retraction_pmid,
           retraction_date_iso, original_date_iso, reason
    FROM retractions
    WHERE LOWER(retraction_nature) = 'retraction'
      AND LOWER(journal) IN ('scientific reports', 'nature communications', 'plos one')
      AND (LOWER(title) LIKE '%nanoparticle%' OR LOWER(title) LIKE '%nanocomposite%' OR LOWER(title) LIKE '%xrd%'
           OR LOWER(title) LIKE '%ftir%' OR LOWER(title) LIKE '%raman%' OR LOWER(title) LIKE '%graphene%'
           OR LOWER(title) LIKE '%photocatal%' OR LOWER(title) LIKE '%spectroscop%' OR LOWER(title) LIKE '%catalyst%'
           OR LOWER(title) LIKE '%oxide%' OR LOWER(title) LIKE '%composite%' OR LOWER(title) LIKE '%electrode%')
      AND (reason LIKE '%Duplication%' OR reason LIKE '%Manipulation%' OR reason LIKE '%Fabrication%' OR reason LIKE '%Unreliable Data%' OR reason LIKE '%Concerns/Issues About Data%')
      AND original_doi != '' AND retraction_doi != ''
      AND retraction_date_iso >= '2020-01-01'
    ORDER BY retraction_date_iso DESC
    LIMIT 60
""").fetchall()
print(f"Found {len(rows_c4)} RW candidates for Case 4 spectra.")
orig_map4 = idconv_batch([r["original_doi"].strip() for r in rows_c4])
ret_map4 = idconv_batch([r["retraction_doi"].strip() for r in rows_c4])

case4_retracted = []
for r in rows_c4:
    if len(case4_retracted) >= 5:
        break
    odoi = r["original_doi"].strip()
    rdoi = r["retraction_doi"].strip()
    orec = orig_map4.get(odoi.lower())
    rrec = ret_map4.get(rdoi.lower())
    if not orec:
        continue
    opmc = orec["pmcid"]
    oxml = ncbi_efetch_pmc_xml(opmc)
    if not oxml:
        continue
    otxt = xml_plain_text(oxml)
    has_spec = sum(1 for k in ["xrd", "ftir", "raman", "x-ray diffraction", "infrared", "uv-vis", "xps"] if k in otxt.lower())
    if has_spec < 2:
        continue
    rtxt = ""
    rpmc = rrec["pmcid"] if rrec else ""
    if rpmc:
        rxml = ncbi_efetch_pmc_xml(rpmc)
        if rxml:
            rtxt = xml_plain_text(rxml)
    oax = openalex_work(odoi)
    pdf_url = probe_pdf_url(odoi, opmc, oax.get("pdf_url"))
    if not pdf_url:
        continue
    case4_retracted.append({
        "pmcid": opmc,
        "pmid": str(orec.get("pmid", r["original_pmid"])),
        "doi": odoi,
        "title": r["title"],
        "journal": r["journal"],
        "retraction_doi": rdoi,
        "retraction_pmcid": rpmc,
        "rw_reason": r["reason"],
        "spectra_keywords_matched": has_spec,
        "pdf_url": pdf_url,
        "retraction_excerpt": rtxt[:700],
    })
    print(f"  [C4 RET OK] {opmc} | {odoi} | {r['journal']} | spec_kw={has_spec} | pdf={pdf_url[:70]}")
    time.sleep(0.35)

# -------------------------------------------------------------------------
# 4. CLEAN CONTROLS for Case 2 (5 papers: PLOS Biology, eLife, Nature Comm)
# -------------------------------------------------------------------------
print("\n=== [4] CASE 2 CLEAN CONTROLS (PLOS Biology, eLife, Nature Comm) ===")
case2_clean = []
for term, target_n in [
    ('"PLoS Biol"[Journal] AND "Western blot"[Text Word] AND open access[filter] AND 2023:2025[dp] NOT retraction[Title]', 2),
    ('"eLife"[Journal] AND "Western blot"[Text Word] AND open access[filter] AND 2023:2025[dp] NOT retraction[Title]', 2),
    ('"Nat Commun"[Journal] AND "Western blot"[Text Word] AND open access[filter] AND 2023:2025[dp] NOT retraction[Title]', 2),
]:
    ids = ncbi_esearch("pmc", term, retmax=12)
    added = 0
    for nid in ids:
        if added >= target_n:
            break
        pmcid = f"PMC{nid}"
        oxml = ncbi_efetch_pmc_xml(pmcid)
        if not oxml:
            continue
        dm = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', oxml)
        if not dm:
            continue
        doi = dm.group(1).strip()
        if conn.execute("SELECT 1 FROM retractions WHERE original_doi_norm = ?", (doi.lower(),)).fetchone():
            continue
        oax = openalex_work(doi)
        if oax.get("is_retracted"):
            continue
        figs = re.findall(r'<graphic[^>]+xlink:href="([^"]+)"', oxml)
        if len(figs) < 3:
            continue
        pdf_url = probe_pdf_url(doi, pmcid, oax.get("pdf_url"))
        if not pdf_url:
            continue
        tm = re.search(r'<article-title>(.*?)</article-title>', oxml, re.S)
        jm = re.search(r'<journal-title>(.*?)</journal-title>', oxml, re.S)
        case2_clean.append({
            "pmcid": pmcid,
            "doi": doi,
            "title": " ".join(re.sub(r'<[^>]+>', '', tm.group(1)).split()) if tm else "",
            "journal": " ".join(re.sub(r'<[^>]+>', '', jm.group(1)).split()) if jm else "",
            "figure_count_in_xml": len(figs),
            "pdf_url": pdf_url,
            "is_retracted_verified": False,
        })
        added += 1
        print(f"  [C2 CLEAN OK] {pmcid} | {doi} | figs={len(figs)} | pdf={pdf_url[:70]}")
        time.sleep(0.3)

# -------------------------------------------------------------------------
# 5. CASE 3 CLEAN CONTROLS (qPCR Primers + GEO/SRA)
# -------------------------------------------------------------------------
print("\n=== [5] CASE 3 CLEAN CONTROLS (qPCR Primers + GEO/SRA) ===")
case3_clean = []
c3_clean_ids = ncbi_esearch(
    "pmc",
    '("PLoS Biol"[Journal] OR "Nat Commun"[Journal] OR "eLife"[Journal]) AND ("RT-qPCR"[Text Word] OR "qRT-PCR"[Text Word]) AND "primers"[Text Word] AND "GSE"[Text Word] AND open access[filter] AND 2023:2025[dp] NOT retraction[Title]',
    retmax=25
)
for nid in c3_clean_ids:
    if len(case3_clean) >= 3:
        break
    pmcid = f"PMC{nid}"
    oxml = ncbi_efetch_pmc_xml(pmcid)
    if not oxml:
        continue
    dm = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', oxml)
    if not dm:
        continue
    doi = dm.group(1).strip()
    if conn.execute("SELECT 1 FROM retractions WHERE original_doi_norm = ?", (doi.lower(),)).fetchone():
        continue
    oax = openalex_work(doi)
    if oax.get("is_retracted"):
        continue
    otxt = xml_plain_text(oxml)
    seqs = [s for s in re.findall(r'\b[ACGT]{18,30}\b', otxt) if len(set(s)) >= 3]
    gses = sorted(set(re.findall(r'\bGSE\d{5,7}\b', otxt)))
    sras = sorted(set(re.findall(r'\b(?:PRJNA\d+|SRP\d+|SRR\d+)\b', otxt)))
    if len(seqs) < 6 or len(gses) < 1:
        continue
    pdf_url = probe_pdf_url(doi, pmcid, oax.get("pdf_url"))
    tm = re.search(r'<article-title>(.*?)</article-title>', oxml, re.S)
    jm = re.search(r'<journal-title>(.*?)</journal-title>', oxml, re.S)
    case3_clean.append({
        "pmcid": pmcid,
        "doi": doi,
        "title": " ".join(re.sub(r'<[^>]+>', '', tm.group(1)).split()) if tm else "",
        "journal": " ".join(re.sub(r'<[^>]+>', '', jm.group(1)).split()) if jm else "",
        "primer_seq_count_in_xml": len(seqs),
        "sample_seqs": seqs[:6],
        "geo_accessions": gses[:5],
        "sra_accessions": sras[:5],
        "pdf_url": pdf_url,
        "is_retracted_verified": False,
    })
    print(f"  [C3 CLEAN OK] {pmcid} | {doi} | seqs={len(seqs)} | GEO={gses[:3]} | SRA={sras[:3]}")
    time.sleep(0.3)

# -------------------------------------------------------------------------
# 6. CASE 4 CLEAN VECTOR SPECTRA CONTROLS (Nature Comm / Sci Rep)
# -------------------------------------------------------------------------
print("\n=== [6] CASE 4 CLEAN VECTOR SPECTRA CONTROLS ===")
case4_clean = []
c4_clean_ids = ncbi_esearch(
    "pmc",
    '("Nat Commun"[Journal] OR "Sci Rep"[Journal]) AND "XRD"[Text Word] AND "FTIR"[Text Word] AND "Raman"[Text Word] AND open access[filter] AND 2024:2025[dp] NOT retraction[Title]',
    retmax=12
)
for nid in c4_clean_ids:
    if len(case4_clean) >= 3:
        break
    pmcid = f"PMC{nid}"
    oxml = ncbi_efetch_pmc_xml(pmcid)
    if not oxml:
        continue
    dm = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', oxml)
    if not dm:
        continue
    doi = dm.group(1).strip()
    if conn.execute("SELECT 1 FROM retractions WHERE original_doi_norm = ?", (doi.lower(),)).fetchone():
        continue
    oax = openalex_work(doi)
    if oax.get("is_retracted"):
        continue
    pdf_url = probe_pdf_url(doi, pmcid, oax.get("pdf_url"))
    if not pdf_url:
        continue
    tm = re.search(r'<article-title>(.*?)</article-title>', oxml, re.S)
    jm = re.search(r'<journal-title>(.*?)</journal-title>', oxml, re.S)
    case4_clean.append({
        "pmcid": pmcid,
        "doi": doi,
        "title": " ".join(re.sub(r'<[^>]+>', '', tm.group(1)).split()) if tm else "",
        "journal": " ".join(re.sub(r'<[^>]+>', '', jm.group(1)).split()) if jm else "",
        "pdf_url": pdf_url,
        "is_retracted_verified": False,
    })
    print(f"  [C4 CLEAN OK] {pmcid} | {doi} | pdf={pdf_url[:70]}")
    time.sleep(0.3)

conn.close()

out = {
    "case2_retracted": case2_retracted,
    "case2_clean": case2_clean,
    "case3_retracted": case3_retracted,
    "case3_clean": case3_clean,
    "case4_retracted": case4_retracted,
    "case4_clean": case4_clean,
}
with open(OUT_DIR / "verified_candidates.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print("\n=== DISCOVERY SUMMARY ===")
for k, v in out.items():
    print(f"  {k}: {len(v)}")

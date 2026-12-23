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

S = requests.Session()
retry = Retry(total=4, connect=4, read=4, backoff_factor=1.0, status_forcelist=[429, 500, 502, 503, 504], raise_on_status=False)
S.mount("https://", HTTPAdapter(max_retries=retry))
S.headers.update({"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"})


def safe_get(url, params=None, timeout=25, stream=False, retries=4):
    for i in range(retries):
        try:
            r = S.get(url, params=params, timeout=timeout, allow_redirects=True, stream=stream)
            if r.status_code in (429, 500, 502, 503, 504):
                r.close()
                time.sleep(1.2 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(1.0 * (i + 1))
    return None


def idconv_batch(ids):
    if not ids:
        return {}
    out = {}
    for start in range(0, len(ids), 60):
        chunk = ids[start:start + 60]
        r = safe_get("https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/",
                     params={"ids": ",".join(chunk), "format": "json", "tool": "paper_audit_bench", "email": "audit@example.org"})
        if r and r.status_code == 200:
            for rec in r.json().get("records", []):
                if rec.get("pmcid"):
                    out[str(rec.get("requested-id", "")).lower()] = rec
        time.sleep(0.25)
    return out


def ncbi_efetch_pmc_xml(pmcid):
    num = str(pmcid).upper().replace("PMC", "")
    r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": num}, timeout=30)
    if r and r.status_code == 200 and "<article" in r.text:
        return r.text
    return None


def openalex_pdf(doi):
    r = safe_get(f"https://api.openalex.org/works/https://doi.org/{doi}", timeout=15)
    if r and r.status_code == 200:
        j = r.json()
        return (j.get("primary_location") or {}).get("pdf_url") or (j.get("best_oa_location") or {}).get("pdf_url")
    return None


def probe_pdf(doi, pmcid, oax_pdf=None):
    cands = []
    if oax_pdf:
        cands.append(oax_pdf)
    dl = (doi or "").lower()
    if dl.startswith("10.1371/journal.pone"):
        cands.append(f"https://journals.plos.org/plosone/article/file?id={doi}&type=printable")
    elif dl.startswith("10.1038/"):
        cands.append(f"https://www.nature.com/articles/{doi.split('10.1038/')[1]}.pdf")
    elif dl.startswith("10.1186/"):
        cands.append(f"https://link.springer.com/content/pdf/{doi}.pdf")
    if pmcid:
        cands.append(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/")
    for u in cands:
        r = safe_get(u, timeout=20, stream=True)
        if not r:
            continue
        try:
            ct = r.headers.get("Content-Type", "").lower()
            first = next(r.iter_content(16), b"")
            fu = r.url
            r.close()
            if r.status_code == 200 and (first.startswith(b"%PDF") or "pdf" in ct):
                return fu
        except Exception:
            try:
                r.close()
            except Exception:
                pass
    return None


def plain(xml_str):
    body = re.search(r'<body.*?</body>', xml_str, re.S)
    return " ".join(re.sub(r'<[^>]+>', ' ', body.group(0) if body else xml_str).split())


conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
conn.row_factory = sqlite3.Row

# Query Retraction Watch for classic Seek & Blastn / Byrne knockdown / primer / cell-line OA retractions
# First inspect distinct reason tags mentioning reagent/primer/sequence/cell line/paper mill
rows = conn.execute("""
    SELECT title, journal, publisher, original_doi, original_pmid, retraction_doi, retraction_pmid,
           retraction_date_iso, original_date_iso, reason, urls
    FROM retractions
    WHERE LOWER(retraction_nature) = 'retraction'
      AND LOWER(journal) IN ('plos one', 'scientific reports', 'bmc cancer', 'cancer cell international',
                             'cell death & disease', 'oncotarget', 'frontiers in oncology', 'molecular cancer',
                             'journal of experimental & clinical cancer research', 'aging')
      AND (
           LOWER(title) LIKE '%tpd52l2%' OR LOWER(title) LIKE '%kif14%' OR LOWER(title) LIKE '%nob1%'
           OR LOWER(title) LIKE '%bzw2%' OR LOWER(title) LIKE '%knockdown%' OR LOWER(title) LIKE '%shrna%'
           OR LOWER(title) LIKE '%sirna%' OR LOWER(title) LIKE '%lncrna%' OR LOWER(title) LIKE '%mir-%'
           OR LOWER(reason) LIKE '%error in materials%' OR LOWER(reason) LIKE '%contamination of cell%'
           OR LOWER(reason) LIKE '%paper mill%'
      )
      AND original_doi != '' AND retraction_doi != ''
      AND retraction_date_iso >= '2018-01-01'
    ORDER BY
      CASE WHEN LOWER(title) LIKE '%tpd52l2%' OR LOWER(title) LIKE '%nob1%' OR LOWER(title) LIKE '%kif14%' OR LOWER(title) LIKE '%bzw2%' THEN 0
           WHEN LOWER(reason) LIKE '%error in materials%' OR LOWER(reason) LIKE '%contamination of cell%' THEN 1
           ELSE 2 END,
      retraction_date_iso DESC
    LIMIT 120
""").fetchall()
print(f"Found {len(rows)} RW candidates for Case 3 primer/reagent/cell-line errors.")

orig_map = idconv_batch([r["original_doi"].strip() for r in rows])
ret_map = idconv_batch([r["retraction_doi"].strip() for r in rows])

strong_hits = []
fallback_hits = []

for r in rows:
    if len(strong_hits) >= 4:
        break
    odoi = r["original_doi"].strip()
    rdoi = r["retraction_doi"].strip()
    orec = orig_map.get(odoi.lower())
    rrec = ret_map.get(rdoi.lower())
    if not orec:
        continue
    opmc = orec["pmcid"]
    rpmc = rrec["pmcid"] if rrec else ""
    rtxt = ""
    if rpmc:
        rxml = ncbi_efetch_pmc_xml(rpmc)
        if rxml:
            rtxt = plain(rxml)
    low = (rtxt + " " + (r["reason"] or "")).lower()
    explicit_seq_reagent = any(k in low for k in [
        "nucleotide sequence", "primer", "non-targeting", "wrongly identified", "seek & blastn",
        "reagent", "shrna", "sirna", "cell line", "contamination of cell", "misidentified", "error in materials"
    ])
    if not explicit_seq_reagent:
        continue
    oxml = ncbi_efetch_pmc_xml(opmc)
    if not oxml:
        continue
    otxt = plain(oxml)
    # Extract DNA/RNA sequences (allow spaces or hyphens removed? standard contiguous >=18bp ATGCU)
    seqs = [s for s in re.findall(r'\b[ACGTUacgtu]{18,35}\b', otxt) if len(set(s.upper())) >= 3]
    if len(seqs) < 2:
        continue
    pdf_url = probe_pdf(odoi, opmc, openalex_pdf(odoi))
    rec = {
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
        "primer_seq_count_in_xml": len(seqs),
        "sample_seqs": seqs[:8],
        "pdf_url": pdf_url,
        "retraction_excerpt": rtxt[:800],
    }
    if any(k in rtxt.lower() for k in ["primer", "nucleotide", "sequence", "shrna", "sirna", "non-targeting", "cell line", "reagent"]):
        strong_hits.append(rec)
        print(f"  [C3 STRONG] {opmc} | {odoi} | {r['journal']} | seqs={len(seqs)} | pdf={str(pdf_url)[:65]}")
    else:
        fallback_hits.append(rec)
        print(f"  [C3 FALLBACK] {opmc} | {odoi} | {r['journal']} | seqs={len(seqs)} | reason={r['reason'][:80]}")
    time.sleep(0.3)

conn.close()
out = {"strong_hits": strong_hits, "fallback_hits": fallback_hits}
with open(OUT_DIR / "case3_retracted_candidates.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print(f"Done: strong={len(strong_hits)}, fallback={len(fallback_hits)}")

import hashlib
import json
import re
import sqlite3
import time
from pathlib import Path
import fitz  # PyMuPDF
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real")
CAND_FILE = BASE / "discovery/verified_candidates.json"
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"

S = requests.Session()
retry = Retry(total=4, connect=4, read=4, backoff_factor=1.0, status_forcelist=[429, 500, 502, 503, 504], raise_on_status=False)
S.mount("https://", HTTPAdapter(max_retries=retry))
S.headers.update({"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"})


def safe_get(url, params=None, timeout=45, stream=False, retries=4):
    for i in range(retries):
        try:
            r = S.get(url, params=params, timeout=timeout, allow_redirects=True, stream=stream)
            if r.status_code in (429, 500, 502, 503, 504):
                r.close()
                time.sleep(1.5 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(1.2 * (i + 1))
    return None


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def download_file(url: str, dest: Path, expect_pdf=False):
    r = safe_get(url, timeout=90, stream=True)
    if not r or r.status_code != 200:
        return None
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "wb") as f:
        for ch in r.iter_content(65536):
            if ch:
                f.write(ch)
    r.close()
    sz = dest.stat().st_size
    if expect_pdf:
        with open(dest, "rb") as f:
            hdr = f.read(8)
        if not hdr.startswith(b"%PDF") or sz < 10000:
            dest.unlink(missing_ok=True)
            return None
    return {"path": str(dest), "size_bytes": sz, "sha256": sha256_file(dest), "url": r.url}


def download_pmc_xml(pmcid: str, dest: Path):
    num = str(pmcid).upper().replace("PMC", "")
    r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": num}, timeout=40)
    if not r or r.status_code != 200 or "<article" not in r.text:
        return None
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(r.text, encoding="utf-8")
    return {"path": str(dest), "size_bytes": dest.stat().st_size, "sha256": sha256_file(dest), "url": r.url}


def inspect_pdf_and_extract_images(pdf_path: Path, img_dir: Path = None):
    """Inspect PDF pages, embedded raster images, and vector drawing paths using PyMuPDF."""
    doc = fitz.open(pdf_path)
    pages = len(doc)
    total_drawings = 0
    total_curve_items = 0
    total_images = 0
    extracted_images = []
    if img_dir:
        img_dir.mkdir(parents=True, exist_ok=True)
    seen_xrefs = set()
    for pno in range(pages):
        page = doc[pno]
        drawings = page.get_drawings()
        total_drawings += len(drawings)
        for d in drawings:
            total_curve_items += len(d.get("items", []))
        imgs = page.get_images(full=True)
        for idx, im in enumerate(imgs):
            xref = im[0]
            if xref in seen_xrefs:
                continue
            seen_xrefs.add(xref)
            total_images += 1
            if img_dir:
                try:
                    base_img = doc.extract_image(xref)
                    w, h = base_img["width"], base_img["height"]
                    if w >= 150 and h >= 150:
                        ext = base_img["ext"]
                        out_img = img_dir / f"p{pno+1:02d}_xref{xref}_{w}x{h}.{ext}"
                        out_img.write_bytes(base_img["image"])
                        extracted_images.append(out_img.name)
                except Exception:
                    pass
    doc.close()
    return {
        "pages": pages,
        "vector_drawings": total_drawings,
        "vector_path_items": total_curve_items,
        "embedded_images_total": total_images,
        "extracted_figures_ge150px": len(extracted_images),
    }


cands = json.load(open(CAND_FILE, encoding="utf-8"))
manifest_records = {
    "case2_retracted": [],
    "case2_clean": [],
    "case3_clean": [],
    "case4_retracted": [],
    "case4_clean": [],
}

# 1. CASE 2 RETRACTED (5 papers)
print("=== DOWNLOADING CASE 2 RETRACTED (5 papers) ===")
for item in cands["case2_retracted"][:5]:
    pmcid = item["pmcid"]
    d = BASE / "case2_image_duplication/retracted" / pmcid
    pdf_info = download_file(item["pdf_url"], d / f"{pmcid}.pdf", expect_pdf=True)
    xml_info = download_pmc_xml(pmcid, d / f"{pmcid}.xml")
    rxml_info = download_pmc_xml(item["retraction_pmcid"], d / f"{item['retraction_pmcid']}_retraction.xml") if item.get("retraction_pmcid") else None
    if not pdf_info:
        print(f"  [WARN] PDF failed for {pmcid}")
        continue
    pdf_stats = inspect_pdf_and_extract_images(Path(pdf_info["path"]), d / "extracted_figures")
    rec = dict(item)
    rec["files"] = {"pdf": pdf_info, "xml": xml_info, "retraction_xml": rxml_info}
    rec["pdf_stats"] = pdf_stats
    manifest_records["case2_retracted"].append(rec)
    print(f"  [OK C2 RET] {pmcid} ({item['doi']}): {pdf_info['size_bytes']} B, pages={pdf_stats['pages']}, figs_extracted={pdf_stats['extracted_figures_ge150px']}")

# 2. CASE 2 CLEAN CONTROLS (Need 5: we have 4 from discovery + find 1 more PLOS Biology / Nature Comm Western blot paper)
print("\n=== DOWNLOADING CASE 2 CLEAN CONTROLS (5 papers) ===")
clean2_list = list(cands["case2_clean"])
if len(clean2_list) < 5:
    # Fetch 1 more clean PLOS Biology paper via NCBI esearch
    r = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                 params={"db": "pmc", "term": '"PLoS Biol"[Journal] AND "Western blot"[Text Word] AND open access[filter] AND 2023:2025[dp] NOT retraction[Title]', "retmax": 10, "retmode": "json"})
    existing = {x["pmcid"] for x in clean2_list}
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    for nid in r.json().get("esearchresult", {}).get("idlist", []):
        if len(clean2_list) >= 5:
            break
        pmc = f"PMC{nid}"
        if pmc in existing:
            continue
        x = safe_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": nid})
        if not x or "<article" not in x.text:
            continue
        dm = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', x.text)
        if not dm:
            continue
        doi = dm.group(1).strip()
        if conn.execute("SELECT 1 FROM retractions WHERE original_doi_norm = ?", (doi.lower(),)).fetchone():
            continue
        tm = re.search(r'<article-title>(.*?)</article-title>', x.text, re.S)
        jm = re.search(r'<journal-title>(.*?)</journal-title>', x.text, re.S)
        clean2_list.append({
            "pmcid": pmc,
            "doi": doi,
            "title": " ".join(re.sub(r'<[^>]+>', '', tm.group(1)).split()) if tm else "",
            "journal": " ".join(re.sub(r'<[^>]+>', '', jm.group(1)).split()) if jm else "PLOS Biology",
            "pdf_url": f"https://journals.plos.org/plosbiology/article/file?id={doi}&type=printable",
            "is_retracted_verified": False,
        })
    conn.close()

for item in clean2_list[:5]:
    pmcid = item["pmcid"]
    d = BASE / "case2_image_duplication/clean_controls" / pmcid
    pdf_info = download_file(item["pdf_url"], d / f"{pmcid}.pdf", expect_pdf=True)
    xml_info = download_pmc_xml(pmcid, d / f"{pmcid}.xml")
    if not pdf_info:
        print(f"  [WARN] PDF failed for {pmcid}")
        continue
    pdf_stats = inspect_pdf_and_extract_images(Path(pdf_info["path"]), d / "extracted_figures")
    rec = dict(item)
    rec["files"] = {"pdf": pdf_info, "xml": xml_info}
    rec["pdf_stats"] = pdf_stats
    manifest_records["case2_clean"].append(rec)
    print(f"  [OK C2 CLEAN] {pmcid} ({item['doi']}): {pdf_info['size_bytes']} B, pages={pdf_stats['pages']}, figs_extracted={pdf_stats['extracted_figures_ge150px']}")

# 3. CASE 3 CLEAN CONTROLS (2-3 papers with qPCR primers + GEO accessions)
print("\n=== DOWNLOADING CASE 3 CLEAN CONTROLS ===")
for item in cands["case3_clean"][:3]:
    pmcid = item["pmcid"]
    d = BASE / "case3_primer_omics/clean_controls" / pmcid
    xml_info = download_pmc_xml(pmcid, d / f"{pmcid}.xml")
    pdf_info = download_file(item["pdf_url"], d / f"{pmcid}.pdf", expect_pdf=True) if item.get("pdf_url") else None
    rec = dict(item)
    rec["files"] = {"pdf": pdf_info, "xml": xml_info}
    manifest_records["case3_clean"].append(rec)
    print(f"  [OK C3 CLEAN] {pmcid} ({item['doi']}): xml={xml_info['size_bytes'] if xml_info else 0} B, pdf={pdf_info['size_bytes'] if pdf_info else 0} B, seqs={item['primer_seq_count_in_xml']}, GEO={item['geo_accessions']}")

# 4. CASE 4 VECTOR PDF SPECTRA (Retracted + Clean) -> check PyMuPDF vector drawing counts!
print("\n=== DOWNLOADING CASE 4 VECTOR PDF SPECTRA (Retracted & Clean) ===")
for item in cands["case4_retracted"][:4]:
    pmcid = item["pmcid"]
    d = BASE / "case4_vector_spectra/retracted" / pmcid
    pdf_info = download_file(item["pdf_url"], d / f"{pmcid}.pdf", expect_pdf=True)
    xml_info = download_pmc_xml(pmcid, d / f"{pmcid}.xml")
    if not pdf_info:
        continue
    pdf_stats = inspect_pdf_and_extract_images(Path(pdf_info["path"]))
    rec = dict(item)
    rec["files"] = {"pdf": pdf_info, "xml": xml_info}
    rec["pdf_stats"] = pdf_stats
    manifest_records["case4_retracted"].append(rec)
    print(f"  [OK C4 RET] {pmcid} ({item['doi']}): {pdf_info['size_bytes']} B | vector_drawings={pdf_stats['vector_drawings']} | path_items={pdf_stats['vector_path_items']} | imgs={pdf_stats['embedded_images_total']}")

for item in cands["case4_clean"][:2]:
    pmcid = item["pmcid"]
    d = BASE / "case4_vector_spectra/clean_controls" / pmcid
    pdf_info = download_file(item["pdf_url"], d / f"{pmcid}.pdf", expect_pdf=True)
    xml_info = download_pmc_xml(pmcid, d / f"{pmcid}.xml")
    if not pdf_info:
        continue
    pdf_stats = inspect_pdf_and_extract_images(Path(pdf_info["path"]))
    rec = dict(item)
    rec["files"] = {"pdf": pdf_info, "xml": xml_info}
    rec["pdf_stats"] = pdf_stats
    manifest_records["case4_clean"].append(rec)
    print(f"  [OK C4 CLEAN] {pmcid} ({item['doi']}): {pdf_info['size_bytes']} B | vector_drawings={pdf_stats['vector_drawings']} | path_items={pdf_stats['vector_path_items']} | imgs={pdf_stats['embedded_images_total']}")

with open(BASE / "discovery/downloaded_cases_2_3c_4.json", "w", encoding="utf-8") as f:
    json.dump(manifest_records, f, indent=2, ensure_ascii=False)
print("\nDownload summary:", {k: len(v) for k, v in manifest_records.items()})

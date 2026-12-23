import hashlib
import json
import time
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real")
CAND = BASE / "discovery/case3_retracted_candidates.json"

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


data = json.load(open(CAND, encoding="utf-8"))
downloaded = []
for item in data["strong_hits"]:
    pmcid = item["pmcid"]
    print(f"\n--- {pmcid} | {item['doi']} | {item['journal']} ---")
    print("Title:", item["title"])
    print("RW Reason:", item["rw_reason"])
    print("Retraction Excerpt:", item["retraction_excerpt"][:400])
    d = BASE / "case3_primer_omics/retracted" / pmcid
    pdf_info = download_file(item["pdf_url"], d / f"{pmcid}.pdf", expect_pdf=True) if item.get("pdf_url") else None
    xml_info = download_pmc_xml(pmcid, d / f"{pmcid}.xml")
    rxml_info = download_pmc_xml(item["retraction_pmcid"], d / f"{item['retraction_pmcid']}_retraction.xml") if item.get("retraction_pmcid") else None
    rec = dict(item)
    rec["files"] = {"pdf": pdf_info, "xml": xml_info, "retraction_xml": rxml_info}
    downloaded.append(rec)
    print(f"  DOWNLOADED: pdf={pdf_info['size_bytes'] if pdf_info else 0} B | xml={xml_info['size_bytes'] if xml_info else 0} B")

with open(BASE / "discovery/downloaded_case3_retracted.json", "w", encoding="utf-8") as f:
    json.dump(downloaded, f, indent=2, ensure_ascii=False)
print(f"\nTotal Case 3 retracted downloaded: {len(downloaded)}")

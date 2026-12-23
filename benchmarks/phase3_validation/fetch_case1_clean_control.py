import hashlib
import json
import time
from pathlib import Path
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

OUT_DIR = Path("/home/auditor/10T3/paper_audit/benchmarks_real/case1_clean_nature_control")
OUT_DIR.mkdir(parents=True, exist_ok=True)

S = requests.Session()
S.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"})


def safe_get(url, params=None, timeout=30, stream=False, retries=5):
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


r = safe_get(
    "https://api.openalex.org/works",
    params={
        "filter": "primary_location.source.issn:0028-0836,publication_year:2024,is_oa:true,is_retracted:false,type:article",
        "search": "chromatin DNA repair",
        "per-page": 10,
    },
)
assert r and r.status_code == 200
works = r.json().get("results", [])

selected = None
for w in works:
    doi = (w.get("doi") or "").replace("https://doi.org/", "")
    if not doi.startswith("10.1038/s41586-"):
        continue
    suffix = doi.split("10.1038/")[1]
    url = f"https://www.nature.com/articles/{suffix}"
    resp = safe_get(url)
    if not resp or resp.status_code != 200:
        continue
    soup = BeautifulSoup(resp.text, "lxml")
    xlsx_links = []
    seen = set()
    for a in soup.find_all("a", href=True):
        full = urljoin(resp.url, a["href"].strip())
        if "static-content.springer.com/esm/" in full and full.lower().endswith(".xlsx") and full not in seen:
            seen.add(full)
            xlsx_links.append({"url": full, "label": " ".join(a.get_text(" ", strip=True).split())})
    if len(xlsx_links) >= 4:
        selected = {
            "doi": doi,
            "title": w.get("title"),
            "publication_date": w.get("publication_date"),
            "article_url": url,
            "is_retracted": w.get("is_retracted"),
            "xlsx_links": xlsx_links[:6],
        }
        print(f"Selected Clean Nature Control: {doi} | {w.get('title')} | {len(xlsx_links)} xlsx available")
        break

assert selected is not None, "Could not find clean Nature paper with >=4 Source Data xlsx!"

downloaded = []
for item in selected["xlsx_links"]:
    u = item["url"]
    fname = u.split("/")[-1].split("?")[0]
    dest = OUT_DIR / fname
    rr = safe_get(u, timeout=60, stream=True)
    if not rr or rr.status_code != 200:
        continue
    h = hashlib.sha256()
    sz = 0
    with open(dest, "wb") as f:
        for ch in rr.iter_content(65536):
            if ch:
                f.write(ch)
                h.update(ch)
                sz += len(ch)
    downloaded.append({"filename": fname, "label": item["label"], "url": u, "size_bytes": sz, "sha256": h.hexdigest()})
    print(f"  Downloaded {fname}: {sz} bytes")

selected["downloaded"] = downloaded
with open(OUT_DIR / "clean_control_meta.json", "w", encoding="utf-8") as f:
    json.dump(selected, f, indent=2, ensure_ascii=False)

import hashlib
import json
import os
import re
from pathlib import Path
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

OUT_DIR = Path("/home/auditor/10T3/paper_audit/benchmarks_real/case1_nature_2025_sourcedata")
OUT_DIR.mkdir(parents=True, exist_ok=True)

DOI = "10.1038/s41586-025-08835-0"
ARTICLE_URL = "https://www.nature.com/articles/s41586-025-08835-0"

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
})

# 1. Verify OpenAlex metadata
oa_resp = session.get(f"https://api.openalex.org/works/https://doi.org/{DOI}", timeout=30)
oa_resp.raise_for_status()
oa_data = oa_resp.json()
with open(OUT_DIR / "openalex_metadata.json", "w", encoding="utf-8") as f:
    json.dump(oa_data, f, indent=2, ensure_ascii=False)
print("OpenAlex verified:", oa_data.get("title"), "| date:", oa_data.get("publication_date"), "| pmid:", oa_data.get("ids", {}).get("pmid"))

# 2. Fetch Nature article page to discover public Source Data links
resp = session.get(ARTICLE_URL, timeout=30, allow_redirects=True)
print("Nature page status:", resp.status_code, "final_url:", resp.url, "len:", len(resp.text))
html = resp.text

soup = BeautifulSoup(html, "lxml")
links = []
seen = set()
for a in soup.find_all("a", href=True):
    href = a["href"].strip()
    full_url = urljoin(resp.url, href)
    if "static-content.springer.com/esm/" in full_url or full_url.lower().endswith((".xlsx", ".xls", ".csv")):
        if full_url not in seen:
            seen.add(full_url)
            links.append({
                "url": full_url,
                "text": " ".join(a.get_text(" ", strip=True).split()),
                "data_track_label": a.get("data-track-label", ""),
            })

# Also regex scan in case any ESM links are in JSON/script tags
for m in re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>\\]+', html):
    if m not in seen:
        seen.add(m)
        links.append({"url": m, "text": "regex_found", "data_track_label": ""})

print(f"Found {len(links)} ESM/data links:")
for item in links:
    print("  -", item["text"], "=>", item["url"])

# 3. Download all Source Data .xlsx / .xls files (and check content-type)
downloaded = []
for item in links:
    url = item["url"]
    fname = url.split("/")[-1].split("?")[0]
    if not (fname.lower().endswith(".xlsx") or fname.lower().endswith(".xls") or "Source" in item["text"] or "MOESM" in fname):
        continue
    # Download xlsx/xls and also check if there are MOESM source data files
    if not fname.lower().endswith((".xlsx", ".xls")):
        print("  Skipping non-excel ESM for now:", fname, item["text"])
        continue
    dest = OUT_DIR / fname
    r = session.get(url, timeout=60, stream=True)
    if r.status_code == 200:
        h = hashlib.sha256()
        size = 0
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=65536):
                if chunk:
                    f.write(chunk)
                    h.update(chunk)
                    size += len(chunk)
        rec = {
            "filename": fname,
            "label": item["text"],
            "url": url,
            "size_bytes": size,
            "sha256": h.hexdigest(),
            "content_type": r.headers.get("Content-Type", ""),
        }
        downloaded.append(rec)
        print(f"  DOWNLOADED {fname}: {size} bytes | sha256={rec['sha256'][:16]}... | label={item['text']}")
    else:
        print(f"  FAILED {fname}: HTTP {r.status_code}")

with open(OUT_DIR / "downloads_index.json", "w", encoding="utf-8") as f:
    json.dump({"doi": DOI, "article_url": ARTICLE_URL, "all_esm_links": links, "downloaded_excel": downloaded}, f, indent=2, ensure_ascii=False)
print(f"Total Excel files downloaded: {len(downloaded)}")

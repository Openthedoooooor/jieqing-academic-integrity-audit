#!/usr/bin/env python3
"""BH-6 Targeted direct-URL harvest for verified HTTP-200 non-Nature publishers (EMBO, Frontiers, MDPI, JCI SD PDF)."""
import json, os, re, time
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup

OUT_ROOT = r"d:\coding\论文审查\data\bohuang_campus_downloads"
REPORT_DIR = r"d:\coding\论文审查\reports\special_BH6_campus_nonoa"
s = requests.Session()
s.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
})

TARGETS = [
    ("33274785", "10.15252/embj.2020106123", "2021", "The EMBO journal", "https://www.embopress.org/doi/full/10.15252/embj.2020106123"),
    ("42220510", "10.3389/fimmu.2026.1823308", "2026", "Frontiers in immunology", "https://www.frontiersin.org/articles/10.3389/fimmu.2026.1823308/full"),
    ("39830505", "10.3389/fimmu.2024.1497468", "2024", "Frontiers in immunology", "https://www.frontiersin.org/articles/10.3389/fimmu.2024.1497468/full"),
    ("41595136", "10.3390/cancers18020217", "2026", "Cancers", "https://www.mdpi.com/2072-6694/18/2/217"),
    ("36231064", "10.3390/cells11193103", "2022", "Cells", "https://www.mdpi.com/2073-4409/11/19/3103"),
]

results = []
for pmid, doi, year, journal, url in TARGETS:
    pdir = os.path.join(OUT_ROOT, f"{pmid}_{doi.replace('/', '_')}")
    os.makedirs(pdir, exist_ok=True)
    time.sleep(0.85)
    try:
        r = s.get(url, timeout=25)
    except Exception as e:
        print(f"ERR {pmid}: {e}", flush=True)
        continue
    print(f"PMID={pmid} ({year}) {journal}: HTTP {r.status_code}, len={len(r.text)}", flush=True)
    rec = {"pmid": pmid, "doi": doi, "year": year, "journal": journal, "url": url, "status": r.status_code, "data_files": []}
    if r.status_code != 200:
        results.append(rec)
        continue
    # Find ALL xlsx/xls/zip/csv links (including EMBO source data!)
    links = set()
    soup = BeautifulSoup(r.text, "html.parser")
    for a in soup.find_all("a", href=True):
        full = urljoin(r.url, a["href"].strip())
        low = full.lower()
        if any(ext in low for ext in (".xlsx", ".xls", ".zip", ".csv")) or "sourcedata" in low or "embj2020106123-sup-" in low:
            if any(ext in low for ext in (".xlsx", ".xls", ".zip", ".csv")):
                links.add(full)
    for m in re.findall(r'https?://[^\s"\'<>\\]+\.(?:xlsx|xls|zip)', r.text, re.I):
        links.add(m.replace("\\/", "/"))
    print(f"  Found {len(links)} data links", flush=True)
    for i, du in enumerate(sorted(links)[:30], 1):
        fn = re.sub(r'[<>:"/\\|?*]', "_", os.path.basename(urlparse(du).path) or f"data_{i}.xlsx")
        outp = os.path.join(pdir, fn)
        time.sleep(0.85)
        try:
            rd = s.get(du, timeout=35, stream=True)
            if rd.status_code == 200:
                head = b""
                total = 0
                with open(outp + ".part", "wb") as f:
                    for ch in rd.iter_content(65536):
                        if not head: head = ch[:8]
                        f.write(ch)
                        total += len(ch)
                        if total > 40 * 1024 * 1024: break
                if total <= 40 * 1024 * 1024 and (head.startswith(b"PK") or head.startswith(b"\xd0\xcf")):
                    os.replace(outp + ".part", outp)
                    rec["data_files"].append({"url": du, "path": outp, "bytes": total})
                    print(f"    OK: {fn} ({total:,} bytes)", flush=True)
                else:
                    os.remove(outp + ".part")
            else:
                print(f"    HTTP {rd.status_code}: {fn}", flush=True)
        except Exception as e:
            print(f"    ERR {fn}: {e}", flush=True)
    results.append(rec)

# Also download JCI170753 supplemental PDF (just for caption check of S7L/S7M!)
jci_dir = os.path.join(OUT_ROOT, "38099490_10.1172_jci170753")
os.makedirs(jci_dir, exist_ok=True)
time.sleep(0.9)
try:
    rj = s.get("https://www.jci.org/articles/view/170753/sd/pdf/render/1", timeout=40, stream=True)
    if rj.status_code == 200:
        outp = os.path.join(jci_dir, "JCI170753_supp.pdf")
        head = b""
        tot = 0
        with open(outp + ".part", "wb") as f:
            for ch in rj.iter_content(65536):
                if not head: head = ch[:8]
                f.write(ch); tot += len(ch)
                if tot > 40 * 1024 * 1024: break
        if head.startswith(b"%PDF") and tot <= 40 * 1024 * 1024:
            os.replace(outp + ".part", outp)
            print(f"JCI170753_supp.pdf OK: {tot:,} bytes", flush=True)
        else:
            os.remove(outp + ".part")
except Exception as e:
    print(f"JCI supp ERR: {e}", flush=True)

with open(os.path.join(REPORT_DIR, "direct_oa_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
print("DONE direct OA harvest!", flush=True)

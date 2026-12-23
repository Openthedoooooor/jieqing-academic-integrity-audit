#!/usr/bin/env python3
"""BH-6 Follow-up: Resolve Nature/Springer/BMC Source Data (.xlsx/.xls/.zip) & old DOI redirects."""
import csv
import json
import os
import re
import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

MANIFEST_CSV = r"d:\coding\论文审查\reports\special_BH6_campus_nonoa\true_bohuang_non_oa_manifest.csv"
OUT_ROOT = r"d:\coding\论文审查\data\bohuang_campus_downloads"
REPORT_DIR = r"d:\coding\论文审查\reports\special_BH6_campus_nonoa"
SLEEP_SEC = 0.85

s = requests.Session()
s.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
})

def safe_fname(name, max_len=120):
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", name)
    name = re.sub(r"_+", "_", name).strip(" ._")
    if len(name) > max_len:
        base, ext = os.path.splitext(name)
        name = base[: max_len - len(ext)] + ext
    return name or "file.bin"

def extract_all_esm_links(html, base_url):
    found = []
    seen = set()
    # Regex over entire HTML including script tags
    for m in re.findall(r'https?://[^\s"\'<>\\]+?\.(?:xlsx|xls|zip|csv)(?:\?[^\s"\'<>\\]*)?', html, re.I):
        u = m.replace("\\u002F", "/").replace("\\/", "/")
        if u not in seen:
            seen.add(u)
            found.append((u, "regex_ext"))
    # Also Nature MOESM links (even if no extension or relative)
    for m in re.findall(r'(?:https?://(?:static-content\.springer\.com|media\.springernature\.com))?/esm/[^\s"\'<>\\]+', html, re.I):
        u = urljoin(base_url, m.replace("\\/", "/"))
        if any(u.lower().split("?")[0].endswith(e) for e in (".xlsx", ".xls", ".zip", ".csv")) and u not in seen:
            seen.add(u)
            found.append((u, "regex_esm"))
    soup = BeautifulSoup(html, "html.parser")
    for a in soup.find_all("a", href=True):
        full = urljoin(base_url, a["href"].strip())
        low = full.lower().split("?")[0]
        if any(low.endswith(e) for e in (".xlsx", ".xls", ".zip", ".csv")) and full not in seen:
            seen.add(full)
            found.append((full, (a.get_text(" ", strip=True) or "")[:80]))
    # Also check meta citation_pdf_url
    pdf_url = None
    for meta in soup.find_all("meta", attrs={"name": "citation_pdf_url"}):
        u = meta.get("content", "").strip()
        if u:
            pdf_url = u
            break
    return pdf_url, found

def download_bin(url, outp, expect_pdf=False):
    if os.path.exists(outp) and os.path.getsize(outp) > 500:
        return {"status": "cached", "bytes": os.path.getsize(outp), "path": outp}
    time.sleep(SLEEP_SEC)
    try:
        r = s.get(url, timeout=45, stream=True)
    except Exception as e:
        return {"status": "err", "error": str(e)}
    if r.status_code != 200:
        return {"status": f"http_{r.status_code}"}
    head = b""
    total = 0
    tmp = outp + ".part"
    with open(tmp, "wb") as f:
        for ch in r.iter_content(65536):
            if not ch:
                continue
            if not head:
                head = ch[:16]
            f.write(ch)
            total += len(ch)
            if total > 60 * 1024 * 1024:
                f.close()
                os.remove(tmp)
                return {"status": "too_large"}
    if expect_pdf and not head.startswith(b"%PDF"):
        os.remove(tmp)
        return {"status": "not_pdf", "bytes": total}
    if outp.lower().endswith((".xlsx", ".zip")) and not head.startswith(b"PK"):
        os.remove(tmp)
        return {"status": "not_ooxml", "bytes": total}
    if outp.lower().endswith(".xls") and not head.startswith(b"\xd0\xcf\x11\xe0"):
        os.remove(tmp)
        return {"status": "not_xls", "bytes": total}
    os.replace(tmp, outp)
    return {"status": "downloaded", "bytes": total, "path": outp}

def main():
    rows = list(csv.DictReader(open(MANIFEST_CSV, encoding="utf-8-sig")))
    targets = [r for r in rows if (r.get("doi") or "").lower().startswith(("10.1038/", "10.1007/", "10.1186/"))]
    print(f"Checking {len(targets)} Springer/Nature/BMC papers for MOESM Excel/ZIP & old DOI redirects...", flush=True)
    out = []
    for i, r in enumerate(targets, 1):
        pmid = r["pmid"].strip()
        doi = r["doi"].strip()
        pdir = os.path.join(OUT_ROOT, f"{pmid}_{safe_fname(doi.replace('/', '_'), 50)}")
        os.makedirs(pdir, exist_ok=True)
        url = f"https://doi.org/{doi}"
        time.sleep(SLEEP_SEC)
        try:
            resp = s.get(url, timeout=25, allow_redirects=True)
        except Exception as e:
            print(f"[{i}/{len(targets)}] PMID={pmid} {doi} ERR: {e}", flush=True)
            continue
        if resp.status_code != 200:
            print(f"[{i}/{len(targets)}] PMID={pmid} {doi} HTTP {resp.status_code} ({resp.url})", flush=True)
            continue
        pdf_url, data_links = extract_all_esm_links(resp.text, resp.url)
        rec = {
            "pmid": pmid, "doi": doi, "year": r["year"], "journal": r["journal"],
            "final_url": resp.url, "pdf_url": pdf_url, "data_links_found": len(data_links),
            "downloaded_data": [], "downloaded_pdf": None
        }
        # Only try downloading PDF if not already present
        main_pdf = os.path.join(pdir, f"{pmid}_main.pdf")
        if not os.path.exists(main_pdf) and pdf_url:
            dl = download_bin(pdf_url, main_pdf, expect_pdf=True)
            if dl["status"] in ("downloaded", "cached"):
                rec["downloaded_pdf"] = dl
                print(f"[{i}/{len(targets)}] PMID={pmid} PDF NEW: {dl['bytes']:,} bytes ({resp.url})", flush=True)

        # Download ALL found Excel/ZIP/CSV links
        if data_links:
            print(f"[{i}/{len(targets)}] PMID={pmid} ({r['year']}) {doi} -> {len(data_links)} ESM data links!", flush=True)
            for j, (du, lbl) in enumerate(data_links, 1):
                fn = safe_fname(os.path.basename(urlparse(du).path) or f"esm_{j}.xlsx")
                if not any(fn.lower().endswith(e) for e in (".xlsx", ".xls", ".zip", ".csv")):
                    fn += ".xlsx"
                outp = os.path.join(pdir, fn)
                dl = download_bin(du, outp, expect_pdf=False)
                if dl["status"] in ("downloaded", "cached"):
                    rec["downloaded_data"].append({"url": du, "label": lbl, "path": outp, "bytes": dl["bytes"], "status": dl["status"]})
                    print(f"    OK: {fn} ({dl['bytes']:,} bytes)", flush=True)
                else:
                    print(f"    SKIP: {fn} ({dl['status']})", flush=True)
        out.append(rec)

    with open(os.path.join(REPORT_DIR, "nature_moesm_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    tot_data = sum(len(x["downloaded_data"]) for x in out)
    tot_new_pdf = sum(1 for x in out if x["downloaded_pdf"])
    print(f"\nDONE! {len(out)} Nature/Springer/BMC resolved, {tot_new_pdf} new PDFs, {tot_data} ESM data files!", flush=True)

if __name__ == "__main__":
    main()

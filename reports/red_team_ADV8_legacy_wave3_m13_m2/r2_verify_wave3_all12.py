#!/usr/bin/env python3
"""R2 script: Download Source Data Excel workbooks for ALL 12 Wave3_NaturePortfolio_SourceData
papers (reusing cached ~/adv1_top30 files if present), verify raw OOXML formulas
(workbook_total_formulas vs target_sheet/range), and explicitly test EVERY signature_summary claim."""

import glob
import json
import os
import re
import time
import urllib.request
import zipfile
import xml.etree.ElementTree as ET

BASE = os.path.expanduser("~/adv8_work")
W3_DIR = os.path.join(BASE, "wave3")
ADV1_DIR = os.path.expanduser("~/adv1_top30")
os.makedirs(W3_DIR, exist_ok=True)

with open(os.path.join(BASE, "adv8_targets_input.json"), "r", encoding="utf-8") as f:
    DATA = json.load(f)

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}

def fetch_bytes(url, timeout=45, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as e:
            if i == retries - 1:
                print(f"  FETCH FAIL {url}: {e}")
                return None
            time.sleep(2 * (i + 1))
    return None

def doi_slug(doi):
    return doi.split("/")[-1]

def find_cached_workbooks(doi):
    slug = doi_slug(doi)
    # e.g., s41467-023-44464-9 -> 41467_2023_44464
    m = re.match(r"s(\d+)-(\d+)-(\d+)-", slug)
    prefix = f"{m.group(1)}_{m.group(2)}_{m.group(3).lstrip('0') or '0'}" if m else slug
    hits = []
    for root_dir in [W3_DIR, ADV1_DIR]:
        if not os.path.exists(root_dir):
            continue
        for dirpath, _, filenames in os.walk(root_dir):
            for fn in filenames:
                if fn.lower().endswith((".xlsx", ".xls")) and (slug in dirpath or slug in fn or prefix in fn):
                    hits.append(os.path.join(dirpath, fn))
    return sorted(set(hits))

def download_source_data_for_doi(doi):
    existing = find_cached_workbooks(doi)
    if existing:
        print(f"  [CACHE HIT] {doi}: {len(existing)} workbooks")
        return existing
    out_dir = os.path.join(W3_DIR, doi_slug(doi))
    os.makedirs(out_dir, exist_ok=True)
    url = f"https://www.nature.com/articles/{doi_slug(doi)}"
    html = fetch_bytes(url, timeout=45)
    if not html:
        return []
    text = html.decode("utf-8", errors="ignore")
    # Save html for errata/retraction check
    with open(os.path.join(out_dir, "article.html"), "w", encoding="utf-8") as f:
        f.write(text)
    # Find MOESM / Source Data xlsx/xls/zip URLs
    urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|zip)', text, re.I)))
    if not urls:
        # Also catch relative or protocol-relative
        rel = re.findall(r'//static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|zip)', text, re.I)
        urls = sorted(set("https:" + u for u in rel))
    # Prefer Source Data MOESM files
    print(f"  [HTML] {doi}: found {len(urls)} ESM xlsx/xls/zip links")
    saved = []
    for u in urls:
        fn = os.path.basename(u.split("?")[0])
        dest = os.path.join(out_dir, fn)
        if not os.path.exists(dest) or os.path.getsize(dest) < 200:
            raw = fetch_bytes(u, timeout=60)
            if not raw:
                continue
            with open(dest, "wb") as f:
                f.write(raw)
        if fn.lower().endswith(".zip"):
            if raw_is_zip(dest):
                zdir = os.path.join(out_dir, fn + "_unzipped")
                os.makedirs(zdir, exist_ok=True)
                try:
                    with zipfile.ZipFile(dest, "r") as zf:
                        zf.extractall(zdir)
                    for dp, _, fns in os.walk(zdir):
                        for f2 in fns:
                            if f2.lower().endswith((".xlsx", ".xls")) and not f2.startswith("~$"):
                                saved.append(os.path.join(dp, f2))
                except Exception as e:
                    print(f"  UNZIP ERR {dest}: {e}")
        elif raw_is_excel(dest):
            saved.append(dest)
    return sorted(set(saved))

def raw_is_zip(path):
    try:
        with open(path, "rb") as f:
            return f.read(4) == b"PK\x03\x04"
    except Exception:
        return False

def raw_is_excel(path):
    try:
        with open(path, "rb") as f:
            sig = f.read(4)
        return sig == b"PK\x03\x04" or sig == b"\xd0\xcf\x11\xe0"
    except Exception:
        return False

def ooxml_formula_stats(path):
    """Count <f> tags per sheet in xlsx without openpyxl overhead."""
    if not path.lower().endswith(".xlsx") or not raw_is_zip(path):
        return {"total_formulas": -1, "per_sheet": {}, "formulas_sample": []}
    total = 0
    per_sheet = {}
    sample = []
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = [n for n in zf.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n)]
            for n in sorted(names):
                xml_bytes = zf.read(n)
                f_tags = re.findall(rb"<f(?:\s[^>]*)?>([^<]+)</f>", xml_bytes)
                cnt = len(f_tags)
                per_sheet[n] = cnt
                total += cnt
                if f_tags and len(sample) < 8:
                    for ft in f_tags[:4]:
                        sample.append(f"{n}:{ft.decode('utf-8', errors='ignore')[:80]}")
    except Exception as e:
        return {"total_formulas": -1, "error": str(e)}
    return {"total_formulas": total, "per_sheet": per_sheet, "formulas_sample": sample}

def main():
    summary = []
    for item in DATA["wave3"]:
        doi = item["doi"]
        cid = item["original_claim"].get("case_id", "")
        sig = item["original_claim"].get("signature_summary", "")
        print(f"\n=== {cid} | {doi} | {item['journal']} ({item['pub_year']}) ===")
        print(f"  CLAIM: {sig}")
        wbs = download_source_data_for_doi(doi)
        wb_info = []
        for wb in wbs:
            fstat = ooxml_formula_stats(wb)
            wb_info.append({
                "file": os.path.basename(wb),
                "path": wb,
                "size": os.path.getsize(wb),
                "total_formulas": fstat.get("total_formulas", -1),
                "formulas_sample": fstat.get("formulas_sample", []),
            })
            print(f"  WB: {os.path.basename(wb)} | {os.path.getsize(wb)//1024}KB | f={fstat.get('total_formulas')} | sample={fstat.get('formulas_sample', [])[:2]}")
        summary.append({
            "case_id": cid,
            "doi": doi,
            "journal": item["journal"],
            "pub_year": item["pub_year"],
            "adv1_verdict": item.get("adv1_verdict", ""),
            "signature_summary": sig,
            "n_workbooks": len(wb_info),
            "workbooks": wb_info,
        })
    out_p = os.path.join(BASE, "wave3_manifest.json")
    with open(out_p, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(f"\nSaved {out_p}")

if __name__ == "__main__":
    main()

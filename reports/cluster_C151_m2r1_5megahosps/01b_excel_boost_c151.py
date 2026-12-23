#!/usr/bin/env python3
"""
Cluster C151 Phase-1b: Real Source Data Excel Harvester (max 6 threads)
Fetches authentic binary .xlsx/.xls/.zip/.rar/.7z via:
  1. nature.com/articles/<suffix> & link.springer.com/article/<doi> (static-content.springer.com/esm/...)
  2. NCBI PMC OA Web Service oa.fcgi .tar.gz packages (extracts xlsx/xls/zip/7z members directly!)
Updates ~/audit_C151/harvest_manifest.json with real verified workbook paths.
"""
import concurrent.futures as cf
import io
import json
import re
import subprocess
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path.home() / "audit_C151"
XLSX_DIR = BASE_DIR / "xlsx"
UNPACK_DIR = BASE_DIR / "unpacked"
MANIFEST_PATH = BASE_DIR / "harvest_manifest.json"
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"}

def http_get(url, timeout=20, max_bytes=35 * 1024 * 1024):
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read(max_bytes)
    except Exception:
        return None

def is_excel_magic(b):
    return b[:4] == b"PK\x03\x04" or b[:4] == b"\xD0\xCF\x11\xE0"

def is_archive_magic(b):
    return b[:4] == b"PK\x03\x04" or b[:4] == b"Rar!" or b[:6] == b"7z\xBC\xAF\x27\x1C"

def save_and_unpack(raw, fname, cohort, pmcid):
    out_dir = XLSX_DIR / cohort / pmcid
    out_dir.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9._\-]", "_", fname)
    dest = out_dir / safe
    ext = dest.suffix.lower()
    if ext in (".xlsx", ".xls", ".xlsm") and is_excel_magic(raw):
        dest.write_bytes(raw)
        return [str(dest)]
    if ext in (".zip", ".rar", ".7z") and is_archive_magic(raw):
        dest.write_bytes(raw)
        u_dir = UNPACK_DIR / cohort / pmcid / dest.stem
        u_dir.mkdir(parents=True, exist_ok=True)
        found = []
        if ext == ".zip":
            try:
                with zipfile.ZipFile(dest) as zf:
                    for m in zf.namelist():
                        if re.search(r"\.(xlsx?|xlsm)$", m, re.I) and "__MACOSX" not in m:
                            data = zf.read(m)
                            if is_excel_magic(data):
                                out_f = u_dir / re.sub(r"[^A-Za-z0-9._\-]", "_", Path(m).name)
                                out_f.write_bytes(data)
                                found.append(str(out_f))
            except Exception:
                pass
        else:
            try:
                subprocess.run(["7z", "x", "-y", f"-o{u_dir}", str(dest)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
                for p in u_dir.rglob("*"):
                    if p.suffix.lower() in (".xlsx", ".xls", ".xlsm") and is_excel_magic(p.read_bytes()[:8]):
                        found.append(str(p))
            except Exception:
                pass
        return found
    return []

def fetch_via_springer_nature(rec):
    doi = (rec.get("doi") or "").strip().lower()
    if not doi:
        return []
    html_urls = []
    if doi.startswith("10.1038/"):
        html_urls.append(f"https://www.nature.com/articles/{doi.split('/', 1)[1]}")
    elif doi.startswith(("10.1186/", "10.1007/")):
        html_urls.append(f"https://link.springer.com/article/{doi}")
    else:
        return []
    esm_urls = []
    for hu in html_urls:
        raw_h = http_get(hu, timeout=16, max_bytes=3 * 1024 * 1024)
        if not raw_h:
            continue
        h = raw_h.decode("utf-8", "ignore")
        for u in re.findall(r'(?:https?:)?//static-content\.springer\.com/esm/[^"\'\s<>]+', h, re.I):
            u = u.replace("&amp;", "&")
            if u.startswith("//"):
                u = "https:" + u
            if re.search(r"\.(xlsx?|xlsm|zip|rar|7z)(\?|$)", u, re.I) and u not in esm_urls:
                esm_urls.append(u)
        if esm_urls:
            break
    found = []
    for u in esm_urls[:8]:
        raw = http_get(u, timeout=25)
        if not raw or len(raw) < 200:
            continue
        fname = Path(urllib.parse.urlparse(u).path).name
        found.extend(save_and_unpack(raw, fname, rec["cohort"], rec["pmcid"]))
    return found

def fetch_via_oa_fcgi(rec):
    pmcid = rec["pmcid"]
    xml_b = http_get(f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}", timeout=15, max_bytes=512 * 1024)
    if not xml_b:
        return []
    try:
        root = ET.fromstring(xml_b)
    except Exception:
        return []
    tgz_url = ""
    for lk in root.findall(".//link"):
        if lk.attrib.get("format") == "tgz":
            href = lk.attrib.get("href", "")
            if href.startswith("ftp://"):
                tgz_url = href.replace("ftp://ftp.ncbi.nlm.nih.gov", "https://ftp.ncbi.nlm.nih.gov")
            else:
                tgz_url = href
            break
    if not tgz_url:
        return []
    raw_tgz = http_get(tgz_url, timeout=40, max_bytes=45 * 1024 * 1024)
    if not raw_tgz:
        return []
    found = []
    try:
        with tarfile.open(fileobj=io.BytesIO(raw_tgz), mode="r:gz") as tf:
            for mem in tf.getmembers():
                if not mem.isfile() or mem.size > 25 * 1024 * 1024:
                    continue
                if re.search(r"\.(xlsx?|xlsm|zip|rar|7z)$", mem.name, re.I):
                    f = tf.extractfile(mem)
                    if f:
                        found.extend(save_and_unpack(f.read(), Path(mem.name).name, rec["cohort"], pmcid))
    except Exception:
        pass
    return found

def worker(rec):
    if not rec.get("supps"):
        return rec["pmcid"], []
    # Try fast Springer/Nature ESM first
    files = fetch_via_springer_nature(rec)
    if not files:
        files = fetch_via_oa_fcgi(rec)
    return rec["pmcid"], sorted(set(files))

def main():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    recs = manifest["records"]
    targets = [r for r in recs if r.get("supps")]
    print(f"[EXCEL BOOST] Fetching authentic workbooks for {len(targets)} papers with Excel/archive links (6 threads)...", flush=True)
    found_map = {}
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for pmcid, files in ex.map(worker, targets):
            if files:
                found_map[pmcid] = files
                print(f"  [OK] {pmcid}: {len(files)} workbook(s) -> {[Path(x).name for x in files[:3]]}", flush=True)

    tot_p, tot_f = 0, 0
    by_cohort = defaultdict(lambda: [0, 0])
    for r in recs:
        fl = found_map.get(r["pmcid"], [])
        r["excel_files"] = fl
        if fl:
            tot_p += 1
            tot_f += len(fl)
            by_cohort[r["cohort"]][0] += 1
            by_cohort[r["cohort"]][1] += len(fl)

    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Papers w/ authentic Excel={tot_p} | Total Excel workbooks={tot_f}", flush=True)
    for c in sorted(by_cohort):
        print(f"  {c:22s}: {by_cohort[c][0]} papers / {by_cohort[c][1]} workbooks", flush=True)

if __name__ == "__main__":
    main()

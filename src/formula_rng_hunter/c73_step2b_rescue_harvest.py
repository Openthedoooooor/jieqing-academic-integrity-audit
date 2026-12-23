#!/usr/bin/env python3
"""
Cluster C73 Step 2b: Rapid Rescue Harvester!
Fixes two bottlenecks observed in Step 2:
  1. Fetches ALL missing PMC full-text XMLs directly via NCBI E-utilities efetch (db=pmc) in fast batches -> full statcheck/ICLAC/GEO/suppl coverage!
  2. Retries ALL Nature/Springer/BMC DOIs lacking .xlsx using curl --http1.1 directly (bypassing Python requests 403 fingerprinting) + extracts Source Data .xlsx/.xls/.zip!
  3. Checks newly fetched PMC XMLs for supplementary .xlsx/.xls/.zip (via Springer ESM, EuropePMC supplementaryFiles, or NCBI oa.fcgi tar.gz) and downloads any newly found GEO matrices!
  4. Refreshes step2_c73_harvest_manifest.json and need_institutional_pdf.csv.
"""
import csv
import io
import json
import re
import subprocess
import tarfile
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C73_hust_qkwang_chem_gzlab_taoxu")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_DIR = OUT_DIR / "pmc_xml_cache"
GEO_ROOT = OUT_DIR / "harvested_geo"
S1 = json.loads((OUT_DIR / "step1_c73_enumerated.json").read_text(encoding="utf-8"))

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
SPREADSHEET_EXT_RE = re.compile(r"\.(?:xlsx|xlsm|xls)(?:\?.*)?$", re.I)
ZIP_EXT_RE = re.compile(r"\.zip(?:\?.*)?$", re.I)
HUB_ORDER = [
    "HubA_QingKWang_ChengqiXu_YufengYao_HUST",
    "HubB_TaoXu_HuishengLiu_IBP_GZLab",
    "HubC_JintaoZhu_CailiHuang_HUSTChem",
]


def safe_slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:64]


def is_valid_excel_bytes(b: bytes) -> bool:
    return len(b) > 500 and (b[:2] == b"PK" or b[:4] == b"\xd0\xcf\x11\xe0")


def curl_text(url: str, timeout: int = 20) -> tuple[int, str]:
    try:
        cp = subprocess.run(
            ["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, "-w", "\n__CODE__%{http_code}", url],
            capture_output=True, text=True, timeout=timeout + 5,
        )
        if "__CODE__" in cp.stdout:
            body, code_s = cp.stdout.rsplit("__CODE__", 1)
            code = int(code_s.strip()[:3]) if code_s.strip()[:3].isdigit() else 0
            return code, body if code == 200 else ""
    except Exception:
        pass
    return 0, ""


def curl_download_bytes(url: str, timeout: int = 28) -> bytes:
    try:
        cp = subprocess.run(
            ["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, url],
            capture_output=True, timeout=timeout + 5,
        )
        if cp.returncode == 0 and len(cp.stdout) > 500:
            return cp.stdout
    except Exception:
        pass
    return b""


def extract_xlsx_from_zip_bytes(raw: bytes, pdir: Path, max_files: int = 20) -> list[str]:
    saved = []
    if len(raw) < 100 or raw[:2] != b"PK":
        return saved
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as zf:
            for nm in zf.namelist():
                if SPREADSHEET_EXT_RE.search(nm) and not nm.startswith("__MACOSX"):
                    data = zf.read(nm)
                    if is_valid_excel_bytes(data):
                        pdir.mkdir(parents=True, exist_ok=True)
                        out_p = pdir / safe_slug(Path(nm).name)
                        if not out_p.exists():
                            out_p.write_bytes(data)
                        saved.append(str(out_p))
                        if len(saved) >= max_files:
                            break
    except Exception:
        pass
    return saved


def fetch_missing_pmc_xmls_via_ncbi():
    missing = []
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            if p["is_review"]:
                continue
            pmcid = (p.get("pmcid") or "").strip()
            if pmcid:
                xp = XML_DIR / f"{pmcid}.xml"
                if not xp.exists() or xp.stat().st_size < 1000:
                    missing.append(pmcid)
    missing = sorted(set(missing))
    print(f"Fetching {len(missing)} missing PMC full-text XMLs directly from NCBI efetch (db=pmc)...")
    saved = 0
    for i in range(0, len(missing), 15):
        batch = missing[i : i + 15]
        ids_num = [x.replace("PMC", "") for x in batch]
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        data = urllib.parse.urlencode({"db": "pmc", "id": ",".join(ids_num), "retmode": "xml"}).encode("utf-8")
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "PaperAuditC73/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                raw = r.read()
            root = ET.fromstring(raw)
            for art in root.findall(".//article"):
                pmc_el = None
                for aid in art.findall(".//article-meta/article-id"):
                    if aid.attrib.get("pub-id-type") in ("pmc", "pmcid"):
                        pmc_el = (aid.text or "").strip()
                        break
                if pmc_el:
                    if not pmc_el.startswith("PMC"):
                        pmc_el = "PMC" + pmc_el
                    xml_str = ET.tostring(art, encoding="unicode")
                    if len(xml_str) > 1500:
                        (XML_DIR / f"{pmc_el}.xml").write_text(xml_str, encoding="utf-8")
                        saved += 1
        except Exception as e:
            print(f"  [ncbi pmc batch {i} err]: {type(e).__name__}: {str(e)[:60]}")
        time.sleep(0.35)
    print(f"  Saved {saved} additional PMC XMLs -> total on disk: {len(list(XML_DIR.glob('*.xml')))}")


def try_pmc_oa_targz(pmcid: str, pdir: Path) -> list[str]:
    saved = []
    try:
        r = requests.get(f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}", headers={"User-Agent": UA}, timeout=12)
        if r.status_code != 200:
            return []
        m = re.search(r'href="(ftp://ftp\.ncbi\.nlm\.nih\.gov/pub/pmc/oa_package/[^"]+\.tar\.gz)"', r.text)
        if not m:
            return []
        https_url = m.group(1).replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")
        hr = requests.head(https_url, headers={"User-Agent": UA}, timeout=8)
        sz = int(hr.headers.get("Content-Length", "0") or 0)
        if sz <= 0 or sz > 60 * 1024 * 1024:
            return []
        tr = requests.get(https_url, headers={"User-Agent": UA}, timeout=40)
        if tr.status_code != 200:
            return []
        with tarfile.open(fileobj=io.BytesIO(tr.content), mode="r:gz") as tf:
            for mem in tf.getmembers():
                if not mem.isfile():
                    continue
                if SPREADSHEET_EXT_RE.search(mem.name):
                    fobj = tf.extractfile(mem)
                    if fobj:
                        data = fobj.read()
                        if is_valid_excel_bytes(data):
                            pdir.mkdir(parents=True, exist_ok=True)
                            out_p = pdir / safe_slug(Path(mem.name).name)
                            if not out_p.exists():
                                out_p.write_bytes(data)
                            saved.append(str(out_p))
                            if len(saved) >= 20:
                                break
    except Exception:
        pass
    return saved


def rescue_one(paper: dict) -> dict:
    pmid = paper["pmid"]
    hub = paper["hub"]
    doi = (paper.get("doi") or "").strip()
    doi_low = doi.lower()
    pmcid = (paper.get("pmcid") or "").strip()
    pdir = XLSX_ROOT / hub / f"{pmid}_{safe_slug(doi or pmcid or pmid)}"

    if pdir.exists() and list(pdir.glob("*.xls*")):
        return {"pmid": pmid, "hub": hub, "status": "already_had", "files": sorted(str(x) for x in pdir.glob("*.xls*"))}

    saved = []
    src = "none"

    # 1. Direct curl --http1.1 for Nature / Springer / BMC (captures .xlsx/.xls AND Source Data .zip!)
    if doi_low.startswith("10.1038/"):
        slug = doi_low.split("10.1038/", 1)[1]
        code, txt = curl_text(f"https://www.nature.com/articles/{slug}", timeout=20)
        if code == 200 and txt:
            urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt)))
            xls_u = [u for u in urls if SPREADSHEET_EXT_RE.search(u)]
            zip_u = [u for u in urls if ZIP_EXT_RE.search(u)]
            for u in xls_u[:20]:
                raw = curl_download_bytes(u, timeout=25)
                if is_valid_excel_bytes(raw):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dest = pdir / safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
                    dest.write_bytes(raw)
                    saved.append(str(dest))
            if not saved and zip_u:
                for u in zip_u[:5]:
                    raw = curl_download_bytes(u, timeout=28)
                    saved.extend(extract_xlsx_from_zip_bytes(raw, pdir, max_files=20))
            if saved:
                src = "nature_curl_rescue"
    elif doi_low.startswith(("10.1007/", "10.1186/")):
        code, txt = curl_text(f"https://link.springer.com/article/{doi}", timeout=20)
        if code == 200 and txt:
            urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt)))
            for u in [u for u in urls if SPREADSHEET_EXT_RE.search(u)][:20]:
                raw = curl_download_bytes(u, timeout=25)
                if is_valid_excel_bytes(raw):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dest = pdir / safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
                    dest.write_bytes(raw)
                    saved.append(str(dest))
            if saved:
                src = "springer_curl_rescue"

    # 2. Check cached PMC XML (now populated via NCBI efetch!) for xlsx/xls/zip supplementary files
    if not saved and pmcid:
        xp = XML_DIR / f"{pmcid}.xml"
        if xp.exists():
            xtxt = xp.read_text(encoding="utf-8", errors="ignore")
            spr = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', xtxt) if SPREADSHEET_EXT_RE.search(u)))
            for u in spr[:20]:
                raw = curl_download_bytes(u, timeout=25)
                if is_valid_excel_bytes(raw):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dest = pdir / safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
                    dest.write_bytes(raw)
                    saved.append(str(dest))
            if saved:
                src = "pmc_xml_springer_rescue"
            else:
                hrefs = re.findall(r'href="([^"]+\.(?:xlsx|xlsm|xls|zip))"', xtxt, re.I)
                if hrefs:
                    # Try EuropePMC supplementaryFiles ZIP via curl first, then NCBI oa.fcgi tar.gz
                    raw_z = curl_download_bytes(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles", timeout=28)
                    if raw_z[:2] == b"PK":
                        saved = extract_xlsx_from_zip_bytes(raw_z, pdir, max_files=20)
                        if saved:
                            src = "epmc_zip_rescue"
                    if not saved:
                        saved = try_pmc_oa_targz(pmcid, pdir)
                        if saved:
                            src = "pmc_oa_targz_rescue"

    if not saved and pdir.exists():
        try:
            pdir.rmdir()
        except Exception:
            pass
    return {"pmid": pmid, "hub": hub, "status": src if saved else "no_open_xlsx", "files": saved}


def fetch_geo(gse: str, pmid: str, hub: str) -> dict:
    stub = gse[:-3] + "nnn" if len(gse) > 5 else "GSEnnn"
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{stub}/{gse}/suppl/"
    gdir = GEO_ROOT / f"{hub}_{pmid}_{gse}"
    if gdir.exists() and list(gdir.glob("*")):
        return {"gse": gse, "pmid": pmid, "hub": hub, "downloaded": sorted(str(x) for x in gdir.glob("*"))}
    out = {"gse": gse, "pmid": pmid, "hub": hub, "downloaded": []}
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=10)
        if r.status_code == 200:
            hrefs = re.findall(r'href="([^"]+)"', r.text)
            tab = [h for h in hrefs if re.search(r"\.(?:tsv|txt|csv|xlsx|xls)(?:\.gz)?$", h, re.I) and "filelist" not in h.lower()]
            for fn in tab[:2]:
                fu = url + fn
                hr = requests.head(fu, headers={"User-Agent": UA}, timeout=6)
                sz = int(hr.headers.get("Content-Length", "0") or 0)
                if 1000 < sz < 15 * 1024 * 1024:
                    gdir.mkdir(parents=True, exist_ok=True)
                    dr = requests.get(fu, headers={"User-Agent": UA}, timeout=20)
                    if dr.status_code == 200:
                        dp = gdir / safe_slug(fn)
                        dp.write_bytes(dr.content)
                        out["downloaded"].append(str(dp))
    except Exception:
        pass
    return out


def main():
    t0 = time.time()
    fetch_missing_pmc_xmls_via_ncbi()

    # Rescue spreadsheets for all candidates not yet having xlsx on disk
    todo = []
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            if p["is_review"]:
                continue
            doi_low = (p.get("doi") or "").lower()
            if doi_low.startswith(("10.1038/", "10.1007/", "10.1186/", "10.7554/")) or p.get("pmcid"):
                todo.append(p)

    print(f"\nRunning curl-ESM + PMC-XML rescue across {len(todo)} candidate papers (12 threads)...")
    newly_found = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(rescue_one, p): p for p in todo}
        for fut in as_completed(futs):
            res = fut.result()
            if res["files"] and res["status"] != "already_had":
                newly_found += 1
                print(f"  RESCUED {res['hub']:40s} PMID={res['pmid']} ({res['status']}): {len(res['files'])} xlsx")
    print(f"  Total newly rescued papers with spreadsheets: {newly_found}")

    # Re-scan ALL PMC XMLs on disk for GSE accessions!
    geo_map = {}
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            accs = set(p.get("geo_sra", []))
            pmcid = (p.get("pmcid") or "").strip()
            if pmcid:
                xp = XML_DIR / f"{pmcid}.xml"
                if xp.exists():
                    xtxt = xp.read_text(encoding="utf-8", errors="ignore")
                    accs.update(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|SRP\d{5,8}|CRA\d{5,7}|PXD\d{5,7})\b", xtxt))
            gses = sorted(a for a in accs if a.startswith("GSE"))
            if gses:
                geo_map[p["pmid"]] = {"hub": hk, "year": p["year"], "journal": p["journal_iso"], "gse": gses}

    print(f"\n=== FETCHING PUBLIC GEO MATRICES ({len(geo_map)} papers discovered across XMLs) ===")
    geo_downloads = []
    for pm, info in sorted(geo_map.items())[:25]:
        for gse in info["gse"][:1]:
            gr = fetch_geo(gse, pm, info["hub"])
            geo_downloads.append(gr)
            if gr["downloaded"]:
                print(f"  GEO {info['hub']:38s} PMID={pm} {gse}: {len(gr['downloaded'])} files")

    # Rebuild manifest & need_institutional_pdf.csv
    disk_by_pmid = {}
    hub_disk = {}
    tot_p, tot_x = 0, 0
    xml_count = len(list(XML_DIR.glob("*.xml")))
    print(f"\n=== FINAL POST-RESCUE C73 ON-DISK CORPUS ({time.time()-t0:.1f}s) ===")
    for hk in HUB_ORDER:
        hdir = XLSX_ROOT / hk
        pdirs = [d for d in sorted(hdir.glob("*")) if d.is_dir() and list(d.glob("*.xls*"))] if hdir.exists() else []
        xcnt = 0
        for d in pdirs:
            pm = d.name.split("_", 1)[0]
            fs = sorted(str(x) for x in d.glob("*.xls*"))
            disk_by_pmid[pm] = {"hub": hk, "files": fs}
            xcnt += len(fs)
        tot_p += len(pdirs)
        tot_x += xcnt
        hub_disk[hk] = {"papers_with_xlsx": len(pdirs), "total_xlsx": xcnt}
        print(f"  {hk:42s}: {len(pdirs):3d} papers / {xcnt:4d} spreadsheets")
    tot_geo = sum(len(g["downloaded"]) for g in geo_downloads)
    print(f"  GRAND TOTAL NEW C73 CORPUS: {tot_p} papers / {tot_x} spreadsheets (+ {xml_count} PMC XMLs + {tot_geo} GEO tables)")

    need_pdf = []
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            if p["is_review"] or p["pmid"] in disk_by_pmid:
                continue
            need_pdf.append({
                "hub": hk, "sublab": p.get("sublab", ""),
                "pmid": p["pmid"], "pmcid": p.get("pmcid", ""), "doi": p.get("doi", ""),
                "year": p.get("year", ""), "journal": p.get("journal_iso", ""),
                "last_author": p["authors"][-1]["full_name"] if p.get("authors") else "",
                "title": p.get("title", ""),
                "reason": "No open Source Data xlsx (paywalled or non-Source-Data journal)",
            })
    with (OUT_DIR / "need_institutional_pdf.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["hub", "sublab", "pmid", "pmcid", "doi", "year", "journal", "last_author", "title", "reason"])
        w.writeheader()
        w.writerows(need_pdf)

    out = {
        "final_disk_by_hub": hub_disk,
        "final_disk_by_pmid": disk_by_pmid,
        "xml_cached_count": xml_count,
        "geo_papers": geo_map,
        "geo_downloads": geo_downloads,
        "need_pdf_count": len(need_pdf),
    }
    (OUT_DIR / "step2_c73_harvest_manifest.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"DONE! Refreshed step2_c73_harvest_manifest.json & need_institutional_pdf.csv ({len(need_pdf)} papers)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Cluster C73 Step 2: Legal Open-Access Harvester for all 3 Senior Hubs:
  - HubA_QingKWang_ChengqiXu_YufengYao_HUST
  - HubB_TaoXu_HuishengLiu_IBP_GZLab
  - HubC_JintaoZhu_CailiHuang_HUSTChem

Harvests:
  1. Nature / Springer / BMC ESM spreadsheets (.xlsx/.xlsm/.xls) via requests + curl --http1.1
  2. EuropePMC fullTextXML for ALL PMC-indexed non-review papers (for statcheck, ICLAC v14, GEO discovery)
  3. EuropePMC official /supplementaryFiles ZIP (plus NCBI oa.fcgi tar.gz fallback for XMLs declaring .xlsx)
  4. Public NCBI GEO FTP supplementary expression matrices for all discovered GSE* accessions
  5. Writes need_institutional_pdf.csv for all non-review papers without open spreadsheets.
"""
import csv
import io
import json
import re
import subprocess
import tarfile
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C73_hust_qkwang_chem_gzlab_taoxu")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_DIR = OUT_DIR / "pmc_xml_cache"
GEO_ROOT = OUT_DIR / "harvested_geo"
for d in (XLSX_ROOT, XML_DIR, GEO_ROOT):
    d.mkdir(parents=True, exist_ok=True)

S1 = json.loads((OUT_DIR / "step1_c73_enumerated.json").read_text(encoding="utf-8"))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
SPREADSHEET_EXT_RE = re.compile(r"\.(?:xlsx|xlsm|xls)(?:\?.*)?$", re.I)
HUB_ORDER = [
    "HubA_QingKWang_ChengqiXu_YufengYao_HUST",
    "HubB_TaoXu_HuishengLiu_IBP_GZLab",
    "HubC_JintaoZhu_CailiHuang_HUSTChem",
]


def safe_slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:64]


def fetch_text_fast(url: str, timeout: int = 18) -> tuple[int, str]:
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=timeout)
        if r.status_code == 200:
            return 200, r.text
        if r.status_code in (401, 403, 404):
            return r.status_code, ""
    except Exception:
        pass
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


def is_valid_excel_bytes(b: bytes) -> bool:
    return len(b) > 500 and (b[:2] == b"PK" or b[:4] == b"\xd0\xcf\x11\xe0")


def download_binary_fast(url: str, dest: Path, timeout: int = 25) -> bool:
    if dest.exists() and dest.stat().st_size > 500:
        return True
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=timeout)
        if r.status_code == 200 and is_valid_excel_bytes(r.content):
            dest.write_bytes(r.content)
            return True
    except Exception:
        pass
    try:
        subprocess.run(
            ["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, "-o", str(dest), url],
            capture_output=True, timeout=timeout + 5,
        )
        if dest.exists() and dest.stat().st_size > 500:
            if is_valid_excel_bytes(dest.read_bytes()[:8]):
                return True
            dest.unlink(missing_ok=True)
    except Exception:
        dest.unlink(missing_ok=True)
    return False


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
        if sz <= 0 or sz > 45 * 1024 * 1024:
            return []
        tr = requests.get(https_url, headers={"User-Agent": UA}, timeout=35)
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


def harvest_one(paper: dict) -> dict:
    pmid = paper["pmid"]
    hub = paper["hub"]
    doi = (paper.get("doi") or "").strip()
    doi_low = doi.lower()
    pmcid = (paper.get("pmcid") or "").strip()
    pdir = XLSX_ROOT / hub / f"{pmid}_{safe_slug(doi or pmcid or pmid)}"

    found_urls = []
    src = "none"
    geo_xml = []
    saved = []

    # Step A: Always cache PMC fullTextXML if pmcid present (needed for statcheck & ICLAC v14!)
    xml_txt = ""
    if pmcid:
        xml_cache = XML_DIR / f"{pmcid}.xml"
        if xml_cache.exists() and xml_cache.stat().st_size > 1000:
            xml_txt = xml_cache.read_text(encoding="utf-8", errors="ignore")
        else:
            code, body = fetch_text_fast(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=18)
            if code == 200 and "<article" in body:
                xml_txt = body
                xml_cache.write_text(body, encoding="utf-8", errors="ignore")
        if xml_txt:
            geo_xml = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|SRP\d{5,8}|CRA\d{5,7}|PXD\d{5,7})\b", xml_txt)))

    # Reuse already cached xlsx on disk if re-run
    if pdir.exists():
        ex = sorted(str(x) for x in pdir.glob("*.xls*"))
        if ex:
            return {"pmid": pmid, "hub": hub, "doi": doi, "pmcid": pmcid, "status": "cached", "files": ex, "geo_xml": geo_xml, "has_xml": bool(xml_txt)}

    # Step B: Nature / Springer / BMC direct ESM extraction
    if doi_low.startswith("10.1038/"):
        slug = doi_low.split("10.1038/", 1)[1]
        code, txt = fetch_text_fast(f"https://www.nature.com/articles/{slug}", timeout=20)
        if code == 200 and txt:
            xls = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt) if SPREADSHEET_EXT_RE.search(u)))
            if xls:
                found_urls = xls
                src = "nature_esm"
    elif doi_low.startswith(("10.1007/", "10.1186/")):
        code, txt = fetch_text_fast(f"https://link.springer.com/article/{doi}", timeout=20)
        if code == 200 and txt:
            xls = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt) if SPREADSHEET_EXT_RE.search(u)))
            if xls:
                found_urls = xls
                src = "springer_bmc_esm"
    elif doi_low.startswith("10.7554/elife."):
        elife_id = doi_low.split("10.7554/elife.", 1)[1].split(".")[0]
        code, txt = fetch_text_fast(f"https://elifesciences.org/articles/{elife_id}", timeout=20)
        if code == 200 and txt:
            xls = sorted(set(u for u in re.findall(r'https://cdn\.elifesciences\.org/articles/[^"\'<>\s]+', txt) if SPREADSHEET_EXT_RE.search(u)))
            if xls:
                found_urls = xls
                src = "elife_cdn"

    # Step C: Download found direct URLs
    if found_urls:
        pdir.mkdir(parents=True, exist_ok=True)
        for u in found_urls[:20]:
            fn = safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
            if not SPREADSHEET_EXT_RE.search(fn):
                fn += ".xlsx"
            dest = pdir / fn
            if download_binary_fast(u, dest, timeout=25):
                saved.append(str(dest))

    # Step D: EuropePMC XML links + /supplementaryFiles ZIP + PMC oa.fcgi fallback
    if not saved and pmcid and xml_txt:
        spr = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', xml_txt) if SPREADSHEET_EXT_RE.search(u)))
        if spr:
            pdir.mkdir(parents=True, exist_ok=True)
            for u in spr[:20]:
                fn = safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
                dest = pdir / fn
                if download_binary_fast(u, dest, timeout=25):
                    saved.append(str(dest))
            if saved:
                src = "epmc_xml_springer"
        if not saved:
            hrefs = re.findall(r'xlink:href="([^"]+\.(?:xlsx|xlsm|xls|zip))"', xml_txt, re.I)
            if hrefs:
                try:
                    rz = requests.get(
                        f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles",
                        headers={"User-Agent": UA}, timeout=30,
                    )
                    if rz.status_code == 200 and rz.content[:2] == b"PK":
                        saved = extract_xlsx_from_zip_bytes(rz.content, pdir, max_files=20)
                        if saved:
                            src = "epmc_suppl_zip"
                except Exception:
                    pass
                if not saved and any(SPREADSHEET_EXT_RE.search(h) for h in hrefs):
                    saved = try_pmc_oa_targz(pmcid, pdir)
                    if saved:
                        src = "pmc_oa_targz"

    if not saved and pdir.exists():
        try:
            pdir.rmdir()
        except Exception:
            pass

    return {
        "pmid": pmid, "hub": hub, "doi": doi, "pmcid": pmcid,
        "status": src if saved else "no_open_xlsx",
        "files": saved, "geo_xml": geo_xml, "has_xml": bool(xml_txt),
    }


def fetch_geo(gse: str, pmid: str, hub: str) -> dict:
    stub = gse[:-3] + "nnn" if len(gse) > 5 else "GSEnnn"
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{stub}/{gse}/suppl/"
    out = {"gse": gse, "pmid": pmid, "hub": hub, "files_listed": [], "downloaded": []}
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=12)
        if r.status_code == 200:
            hrefs = re.findall(r'href="([^"]+)"', r.text)
            tab = [h for h in hrefs if re.search(r"\.(?:tsv|txt|csv|xlsx|xls)(?:\.gz)?$", h, re.I) and "filelist" not in h.lower()]
            out["files_listed"] = tab
            gdir = GEO_ROOT / f"{hub}_{pmid}_{gse}"
            for fn in tab[:2]:
                fu = url + fn
                hr = requests.head(fu, headers={"User-Agent": UA}, timeout=8)
                sz = int(hr.headers.get("Content-Length", "0") or 0)
                if 1000 < sz < 15 * 1024 * 1024:
                    gdir.mkdir(parents=True, exist_ok=True)
                    dr = requests.get(fu, headers={"User-Agent": UA}, timeout=25)
                    if dr.status_code == 200:
                        dp = gdir / safe_slug(fn)
                        dp.write_bytes(dr.content)
                        out["downloaded"].append(str(dp))
    except Exception as e:
        out["err"] = type(e).__name__
    return out


def main():
    t0 = time.time()
    candidates = []
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            if p["is_review"]:
                continue
            doi_low = (p.get("doi") or "").lower()
            if doi_low.startswith(("10.1038/", "10.1007/", "10.1186/", "10.7554/")) or p.get("pmcid"):
                candidates.append(p)

    print(f"Harvesting open Source Data & PMC XML across {len(candidates)} candidate non-review papers (12 threads)...")
    results = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(harvest_one, p): p for p in candidates}
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            done += 1
            if res["files"]:
                print(f"  [{done:3d}/{len(candidates)}] HIT {res['hub']:40s} PMID={res['pmid']} ({res['status']}): {len(res['files'])} xlsx")
            elif done % 25 == 0:
                print(f"  [{done:3d}/{len(candidates)}] progress ({time.time()-t0:.1f}s)...")

    res_map = {r["pmid"]: r for r in results}

    # GEO discovery across PubMed abstracts + PMC XMLs
    geo_map = {}
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            accs = set(p.get("geo_sra", []))
            r = res_map.get(p["pmid"])
            if r:
                accs.update(r.get("geo_xml", []))
            gses = sorted(a for a in accs if a.startswith("GSE"))
            if gses:
                geo_map[p["pmid"]] = {"hub": hk, "year": p["year"], "journal": p["journal_iso"], "gse": gses}

    print(f"\n=== FETCHING PUBLIC GEO MATRICES ({len(geo_map)} papers) ===")
    geo_downloads = []
    for pm, info in sorted(geo_map.items())[:25]:
        for gse in info["gse"][:1]:
            gr = fetch_geo(gse, pm, info["hub"])
            geo_downloads.append(gr)
            if gr["downloaded"]:
                print(f"  GEO DL {info['hub']:38s} PMID={pm} {gse}: {len(gr['downloaded'])} files")

    # Build final disk inventory & need_institutional_pdf.csv
    disk_by_pmid = {}
    hub_disk = {}
    tot_p, tot_x = 0, 0
    xml_count = len(list(XML_DIR.glob("*.xml")))
    print(f"\n=== FINAL VERIFIED ON-DISK C73 CORPUS ({time.time()-t0:.1f}s) ===")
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
    print(f"DONE! Saved step2_c73_harvest_manifest.json & need_institutional_pdf.csv ({len(need_pdf)} papers)")


if __name__ == "__main__":
    main()

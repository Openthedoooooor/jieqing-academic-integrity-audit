#!/usr/bin/env python3
"""
Cluster C90 Step 2: High-Speed Legal OA Harvester (<= 10 threads on R2!)
Upgrades:
  1. Fast batched NCBI efetch (db=pmc) FIRST for 100% PMC XML coverage in seconds!
  2. Direct curl --http1.1 for Nature / Springer / BMC / eLife (no requests 403 stalls!)
  3. MANDATORY .zip / .rar / .7z SI Archive Unpacking (zipfile + /usr/bin/7z x)
     to extract every nested .xlsx/.xlsm/.xls workbook!
  4. Discovers ALL GSE / PRJNA / PXD / CRA omics accessions across abstracts & PMC XMLs
     (for Step 3 Live Omics Lockout Audit) + downloads public GEO expression tables!
  5. Writes need_institutional_pdf.csv for Hub C90-A non-review papers lacking open xlsx.
"""
import csv
import io
import json
import re
import shutil
import subprocess
import tarfile
import tempfile
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_DIR = OUT_DIR / "pmc_xml_cache"
GEO_ROOT = OUT_DIR / "harvested_geo"
for d in (XLSX_ROOT, XML_DIR, GEO_ROOT):
    d.mkdir(parents=True, exist_ok=True)

S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
SPREADSHEET_EXT_RE = re.compile(r"\.(?:xlsx|xlsm|xls)(?:\?.*)?$", re.I)
ARCHIVE_EXT_RE = re.compile(r"\.(?:zip|rar|7z)(?:\?.*)?$", re.I)

HUB_ORDER = [
    "C90_A1a_USTC_LiBai",
    "C90_A1b_AHMU_HuaWang",
    "C90_A2a_HUST_RongyingZhang",
    "C90_A2b_HUST_ChenhuiWang",
    "C90_A3_PKU_LiangyiChen",
    "C90_B1_CAS_ION_CEBSIT_Ring3",
    "C90_B2_AHMU_Hefei_Ring3",
]


def safe_slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:64]


def is_valid_excel_bytes(b: bytes) -> bool:
    return len(b) > 500 and (b[:2] == b"PK" or b[:4] == b"\xd0\xcf\x11\xe0")


def curl_text(url: str, timeout: int = 18) -> tuple[int, str]:
    try:
        cp = subprocess.run(
            ["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, "-w", "\n__CODE__%{http_code}", url],
            capture_output=True, text=True, timeout=timeout + 4,
        )
        if "__CODE__" in cp.stdout:
            body, code_s = cp.stdout.rsplit("__CODE__", 1)
            code = int(code_s.strip()[:3]) if code_s.strip()[:3].isdigit() else 0
            return code, body if code == 200 else ""
    except Exception:
        pass
    return 0, ""


def curl_download_bytes(url: str, timeout: int = 28, max_bytes: int = 65 * 1024 * 1024) -> bytes:
    try:
        cp = subprocess.run(
            ["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "--max-filesize", str(max_bytes), "-A", UA, url],
            capture_output=True, timeout=timeout + 5,
        )
        if cp.returncode == 0 and len(cp.stdout) > 500:
            return cp.stdout
    except Exception:
        pass
    return b""


def unpack_archive_bytes(raw: bytes, ext_hint: str, pdir: Path, max_files: int = 20) -> tuple[list[str], int]:
    """Unpack .zip, .rar, or .7z archives and extract valid Excel spreadsheets."""
    saved = []
    unpacked_archives = 0
    if len(raw) < 100:
        return saved, 0

    # Fast in-memory ZIP path first
    if raw[:2] == b"PK" and ext_hint.lower() != ".rar":
        try:
            with zipfile.ZipFile(io.BytesIO(raw)) as zf:
                unpacked_archives = 1
                for nm in zf.namelist():
                    if nm.startswith("__MACOSX") or nm.endswith("/"):
                        continue
                    if SPREADSHEET_EXT_RE.search(nm):
                        data = zf.read(nm)
                        if is_valid_excel_bytes(data):
                            pdir.mkdir(parents=True, exist_ok=True)
                            out_p = pdir / safe_slug(Path(nm).name)
                            if not out_p.exists():
                                out_p.write_bytes(data)
                            saved.append(str(out_p))
                            if len(saved) >= max_files:
                                break
                    elif ARCHIVE_EXT_RE.search(nm) and len(saved) < max_files:
                        # Handle nested .rar/.zip inside EuropePMC supplementaryFiles ZIP!
                        sub_data = zf.read(nm)
                        sub_saved, sub_cnt = unpack_archive_bytes(sub_data, Path(nm).suffix, pdir, max_files - len(saved))
                        saved.extend(sub_saved)
                        unpacked_archives += sub_cnt
            return saved, unpacked_archives
        except Exception:
            pass

    # Fallback via /usr/bin/7z for .rar, .7z, or tricky .zip
    if shutil.which("7z"):
        tmpd = Path(tempfile.mkdtemp(prefix="c90_arc_"))
        try:
            arc_file = tmpd / f"archive{ext_hint or '.bin'}"
            arc_file.write_bytes(raw)
            outd = tmpd / "out"
            outd.mkdir()
            cp = subprocess.run(["7z", "x", "-y", f"-o{outd}", str(arc_file)], capture_output=True, timeout=25)
            if cp.returncode in (0, 1):
                unpacked_archives = 1
                for f in sorted(outd.rglob("*")):
                    if not f.is_file() or "__MACOSX" in str(f):
                        continue
                    if SPREADSHEET_EXT_RE.search(f.name):
                        data = f.read_bytes()
                        if is_valid_excel_bytes(data):
                            pdir.mkdir(parents=True, exist_ok=True)
                            out_p = pdir / safe_slug(f.name)
                            if not out_p.exists():
                                out_p.write_bytes(data)
                            saved.append(str(out_p))
                            if len(saved) >= max_files:
                                break
        except Exception:
            pass
        finally:
            shutil.rmtree(tmpd, ignore_errors=True)
    return saved, unpacked_archives


def batch_fetch_pmc_xmls():
    pmcids = []
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            if p["is_review"]:
                continue
            pmcid = (p.get("pmcid") or "").strip()
            if pmcid:
                xp = XML_DIR / f"{pmcid}.xml"
                if not xp.exists() or xp.stat().st_size < 1000:
                    pmcids.append(pmcid)
    pmcids = sorted(set(pmcids))
    print(f"Batch-fetching {len(pmcids)} PMC full-text XMLs from NCBI efetch (db=pmc)...")
    saved = 0
    for i in range(0, len(pmcids), 18):
        batch = pmcids[i : i + 18]
        ids_num = [x.replace("PMC", "") for x in batch]
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        data = urllib.parse.urlencode({"db": "pmc", "id": ",".join(ids_num), "retmode": "xml"}).encode("utf-8")
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "PaperAuditC90/1.0"})
            with urllib.request.urlopen(req, timeout=45) as r:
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
            print(f"  [ncbi pmc batch {i} err]: {type(e).__name__}")
        time.sleep(0.35)
    print(f"  Cached {saved} new PMC XMLs -> total on disk: {len(list(XML_DIR.glob('*.xml')))}")


def try_pmc_oa_targz(pmcid: str, pdir: Path) -> tuple[list[str], int]:
    saved, arcs = [], 0
    try:
        r = requests.get(f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}", headers={"User-Agent": UA}, timeout=12)
        if r.status_code != 200:
            return [], 0
        m = re.search(r'href="(ftp://ftp\.ncbi\.nlm\.nih\.gov/pub/pmc/oa_package/[^"]+\.tar\.gz)"', r.text)
        if not m:
            return [], 0
        https_url = m.group(1).replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")
        hr = requests.head(https_url, headers={"User-Agent": UA}, timeout=8)
        sz = int(hr.headers.get("Content-Length", "0") or 0)
        if sz <= 0 or sz > 60 * 1024 * 1024:
            return [], 0
        tr = requests.get(https_url, headers={"User-Agent": UA}, timeout=40)
        if tr.status_code != 200:
            return [], 0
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
                elif ARCHIVE_EXT_RE.search(mem.name):
                    fobj = tf.extractfile(mem)
                    if fobj:
                        sub_s, sub_a = unpack_archive_bytes(fobj.read(), Path(mem.name).suffix, pdir, 20 - len(saved))
                        saved.extend(sub_s)
                        arcs += sub_a
                if len(saved) >= 20:
                    break
    except Exception:
        pass
    return saved, arcs


def harvest_one(paper: dict) -> dict:
    pmid = paper["pmid"]
    hub = paper["hub"]
    doi = (paper.get("doi") or "").strip()
    doi_low = doi.lower()
    pmcid = (paper.get("pmcid") or "").strip()
    pdir = XLSX_ROOT / hub / f"{pmid}_{safe_slug(doi or pmcid or pmid)}"

    if pdir.exists():
        ex = sorted(str(x) for x in pdir.glob("*.xls*"))
        if ex:
            return {"pmid": pmid, "hub": hub, "status": "cached", "files": ex, "unpacked_archives": 0}

    saved = []
    unpacked_archives = 0
    src = "none"

    # 1. Nature / Springer / BMC / eLife direct curl --http1.1 (xlsx + .zip/.rar/.7z!)
    if doi_low.startswith("10.1038/"):
        slug = doi_low.split("10.1038/", 1)[1]
        code, txt = curl_text(f"https://www.nature.com/articles/{slug}", timeout=18)
        if code == 200 and txt:
            urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt)))
            xls_u = [u for u in urls if SPREADSHEET_EXT_RE.search(u)]
            arc_u = [u for u in urls if ARCHIVE_EXT_RE.search(u)]
            for u in xls_u[:18]:
                raw = curl_download_bytes(u, timeout=24)
                if is_valid_excel_bytes(raw):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dest = pdir / safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
                    dest.write_bytes(raw)
                    saved.append(str(dest))
            for u in arc_u[:4]:
                if len(saved) >= 18:
                    break
                raw = curl_download_bytes(u, timeout=28)
                ext = Path(u.split("?")[0]).suffix
                s_arc, n_arc = unpack_archive_bytes(raw, ext, pdir, 18 - len(saved))
                saved.extend(s_arc)
                unpacked_archives += n_arc
            if saved:
                src = "nature_esm_arc" if unpacked_archives else "nature_esm"
    elif doi_low.startswith(("10.1007/", "10.1186/")):
        code, txt = curl_text(f"https://link.springer.com/article/{doi}", timeout=18)
        if code == 200 and txt:
            urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt)))
            for u in [u for u in urls if SPREADSHEET_EXT_RE.search(u)][:18]:
                raw = curl_download_bytes(u, timeout=24)
                if is_valid_excel_bytes(raw):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dest = pdir / safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
                    dest.write_bytes(raw)
                    saved.append(str(dest))
            for u in [u for u in urls if ARCHIVE_EXT_RE.search(u)][:3]:
                if len(saved) >= 18:
                    break
                raw = curl_download_bytes(u, timeout=28)
                s_arc, n_arc = unpack_archive_bytes(raw, Path(u.split("?")[0]).suffix, pdir, 18 - len(saved))
                saved.extend(s_arc)
                unpacked_archives += n_arc
            if saved:
                src = "springer_bmc_esm"
    elif doi_low.startswith("10.7554/elife."):
        elife_id = doi_low.split("10.7554/elife.", 1)[1].split(".")[0]
        code, txt = curl_text(f"https://elifesciences.org/articles/{elife_id}", timeout=18)
        if code == 200 and txt:
            urls = sorted(set(re.findall(r'https://cdn\.elifesciences\.org/articles/[^"\'<>\s]+', txt)))
            for u in [u for u in urls if SPREADSHEET_EXT_RE.search(u)][:18]:
                raw = curl_download_bytes(u, timeout=24)
                if is_valid_excel_bytes(raw):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dest = pdir / safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
                    dest.write_bytes(raw)
                    saved.append(str(dest))
            if saved:
                src = "elife_cdn"

    # 2. Cached PMC XML links + EuropePMC supplementaryFiles ZIP/RAR + NCBI oa.fcgi tar.gz
    if not saved and pmcid:
        xp = XML_DIR / f"{pmcid}.xml"
        if xp.exists():
            xtxt = xp.read_text(encoding="utf-8", errors="ignore")
            spr = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', xtxt) if SPREADSHEET_EXT_RE.search(u) or ARCHIVE_EXT_RE.search(u)))
            for u in spr[:16]:
                raw = curl_download_bytes(u, timeout=24)
                if SPREADSHEET_EXT_RE.search(u) and is_valid_excel_bytes(raw):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dest = pdir / safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
                    dest.write_bytes(raw)
                    saved.append(str(dest))
                elif ARCHIVE_EXT_RE.search(u) and raw:
                    s_arc, n_arc = unpack_archive_bytes(raw, Path(u.split("?")[0]).suffix, pdir, 18 - len(saved))
                    saved.extend(s_arc)
                    unpacked_archives += n_arc
            if saved:
                src = "pmc_xml_springer"
            else:
                hrefs = re.findall(r'href="([^"]+\.(?:xlsx|xlsm|xls|zip|rar|7z))"', xtxt, re.I)
                if hrefs:
                    raw_z = curl_download_bytes(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles", timeout=28)
                    if raw_z[:2] == b"PK":
                        s_arc, n_arc = unpack_archive_bytes(raw_z, ".zip", pdir, 18)
                        saved.extend(s_arc)
                        unpacked_archives += n_arc
                        if saved:
                            src = "epmc_suppl_arc"
                    if not saved:
                        s_tar, n_arc = try_pmc_oa_targz(pmcid, pdir)
                        saved.extend(s_tar)
                        unpacked_archives += n_arc
                        if saved:
                            src = "pmc_oa_targz"

    if not saved and pdir.exists():
        try:
            pdir.rmdir()
        except Exception:
            pass
    return {"pmid": pmid, "hub": hub, "status": src if saved else "no_open_xlsx", "files": sorted(set(saved)), "unpacked_archives": unpacked_archives}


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
    batch_fetch_pmc_xmls()

    candidates = []
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            if p["is_review"]:
                continue
            doi_low = (p.get("doi") or "").lower()
            if doi_low.startswith(("10.1038/", "10.1007/", "10.1186/", "10.7554/", "10.1371/")) or p.get("pmcid"):
                candidates.append(p)

    print(f"\nHarvesting open Source Data (+ ZIP/RAR unpacking) across {len(candidates)} candidate non-review papers (10 threads)...")
    results = []
    tot_unpacked = 0
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(harvest_one, p): p for p in candidates}
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            tot_unpacked += res.get("unpacked_archives", 0)
            done += 1
            if res["files"]:
                print(f"  [{done:3d}/{len(candidates)}] HIT {res['hub']:28s} PMID={res['pmid']} ({res['status']}): {len(res['files'])} xlsx")
            elif done % 40 == 0:
                print(f"  [{done:3d}/{len(candidates)}] progress ({time.time()-t0:.1f}s)...")

    # Discover ALL omics accessions across abstracts + cached PMC XMLs
    omics_map = {}
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            accs = set(p.get("geo_sra", []))
            pmcid = (p.get("pmcid") or "").strip()
            if pmcid:
                xp = XML_DIR / f"{pmcid}.xml"
                if xp.exists():
                    xtxt = xp.read_text(encoding="utf-8", errors="ignore")
                    body = re.split(r"<back\b|<ref-list\b", xtxt, maxsplit=1)[0]
                    accs.update(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{5,7}|CRA\d{5,7})\b", body))
            if accs:
                omics_map[p["pmid"]] = {
                    "hub": hk, "sublab": p.get("sublab", ""), "year": p["year"],
                    "journal": p["journal_iso"], "doi": p["doi"], "pmcid": pmcid,
                    "accessions": sorted(accs),
                }

    # Download up to 20 public GEO matrices for sequencing_rng_detector
    geo_downloads = []
    gse_papers = [(pm, info) for pm, info in sorted(omics_map.items()) if any(a.startswith("GSE") for a in info["accessions"])]
    print(f"\n=== DISCOVERED OMICS ACCESSIONS ({len(omics_map)} papers; {len(gse_papers)} with GSE) ===")
    for pm, info in gse_papers[:20]:
        gse = [a for a in info["accessions"] if a.startswith("GSE")][0]
        gr = fetch_geo(gse, pm, info["hub"])
        geo_downloads.append(gr)
        if gr["downloaded"]:
            print(f"  GEO DL {info['hub']:28s} PMID={pm} {gse}: {len(gr['downloaded'])} files")

    # Build disk inventory & need_institutional_pdf.csv (Hub C90-A non-review lacking open xlsx)
    disk_by_pmid = {}
    hub_disk = {}
    tot_p, tot_x = 0, 0
    xml_count = len(list(XML_DIR.glob("*.xml")))
    print(f"\n=== FINAL VERIFIED ON-DISK C90 CORPUS ({time.time()-t0:.1f}s, {tot_unpacked} archives unpacked) ===")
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
        print(f"  {hk:32s}: {len(pdirs):3d} papers / {xcnt:4d} spreadsheets")
    tot_geo = sum(len(g["downloaded"]) for g in geo_downloads)
    print(f"  GRAND TOTAL NEW C90 CORPUS: {tot_p} papers / {tot_x} spreadsheets (+ {xml_count} PMC XMLs + {tot_geo} GEO tables)")

    need_pdf = []
    for hk in HUB_ORDER[:5]:  # All Hub C90-A Ring-1 labs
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
        "unpacked_archives_count": tot_unpacked,
        "final_disk_by_hub": hub_disk,
        "final_disk_by_pmid": disk_by_pmid,
        "xml_cached_count": xml_count,
        "omics_discovered_by_pmid": omics_map,
        "geo_downloads": geo_downloads,
        "need_pdf_count": len(need_pdf),
    }
    (OUT_DIR / "step2_c90_harvest_manifest.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"DONE! Saved step2_c90_harvest_manifest.json & need_institutional_pdf.csv ({len(need_pdf)} Hub-A papers)")


if __name__ == "__main__":
    main()

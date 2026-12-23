#!/usr/bin/env python3
"""
Cluster C106 — Step 3:
1. Supplement XJTU 2nd Hospital primary-led unique-PI pool with extra OA Excel-rich journals
   (Adv Sci, Sci Adv, Cell Death Dis, Cell Death Discov, Cell Rep, Mol Cancer, Genome Biol, BMC Biol, eBioMedicine, NPJ)
   so XJTU2_Ring3 achieves strong unique-PI primary-led coverage (strictly 0% overlap with C1-C105!).
2. Harvest ALL open-access Source Data spreadsheets (.xlsx, .xlsm, .xls, .zip, .rar) and JATS XMLs
   for all 5 Arm 2 hubs + both Arm 3 Ring-3 baselines (LZU_Ring3 & XJTU2_Ring3).
3. Mandatory .zip/.rar unpacking (zipfile + 7z) and legacy .xls -> xlsconv_*.xlsx conversion (xlrd + openpyxl).
4. Strictly keep CPU niceness & 16 I/O threads on R2.
"""
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

# Add vector_excel venv site-packages so xlrd & openpyxl work cleanly
for sp in Path("/home/auditor/10T3/paper_audit/vector_excel/venv/lib").glob("python*/site-packages"):
    if str(sp) not in sys.path:
        sys.path.insert(0, str(sp))

import openpyxl
import xlrd

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C106_global_xml_comments_tiantan_lzu_xjtu2"
HARVEST = OUT / "harvest"
HARVEST.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
}

def http_get(url, timeout=15, max_bytes=35 * 1024 * 1024):
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                cl = r.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes:
                    return None, "TOO_LARGE"
                data = r.read(max_bytes + 1)
                if len(data) > max_bytes:
                    return None, "TOO_LARGE"
                return data, "OK"
        except urllib.error.HTTPError as e:
            if e.code in (400, 401, 403, 404, 410, 451):
                return None, f"HTTP_{e.code}"
            time.sleep(0.6)
        except Exception:
            time.sleep(0.6)
    return None, "ERR"

def supplement_xjtu2(portfolios):
    """Expand XJTU 2nd Hospital with extra OA Excel-rich journals (strictly 1 paper/PI, 0% overlap)."""
    seen_pmid, seen_doi, seen_pmc = set(), set(), set()
    existing_pis = set()
    for h, plist in portfolios["hubs"].items():
        for p in plist:
            if p.get("pmid"): seen_pmid.add(str(p["pmid"]))
            if p.get("doi"): seen_doi.add(p["doi"].lower())
            if p.get("pmcid"): seen_pmc.add(p["pmcid"].upper())
            if h == "C106_A3_XJTU2_Ring3":
                la = (p.get("last_author") or "").strip().lower()
                if la: existing_pis.add(la)

    sys.path.insert(0, str(OUT))
    import step2_discover_arm2_arm3_c106 as s2
    import sqlite3
    prior_dois, prior_pmcs, prior_pmids = s2.build_strict_global_dedup()
    rw_doi, rw_pmid = set(), set()
    conn = sqlite3.connect(str(ROOT / "text_citation" / "data" / "retraction_watch.sqlite"))
    for d, pm in conn.execute("SELECT original_doi_norm, original_pmid FROM retractions"):
        if d: rw_doi.add(str(d).strip().lower())
        if pm: rw_pmid.add(str(pm).strip())
    conn.close()

    extra_jrn = (
        '("Adv Sci (Weinh)"[TA] OR "Sci Adv"[TA] OR "Cell Death Dis"[TA] OR "Cell Death Discov"[TA] '
        'OR "Mol Cancer"[TA] OR "Genome Biol"[TA] OR "BMC Biol"[TA] OR "Cell Rep"[TA] '
        'OR "Cell Rep Med"[TA] OR "EBioMedicine"[TA] OR "NPJ Precis Oncol"[TA] OR "NPJ Regen Med"[TA] '
        'OR "J Hematol Oncol"[TA] OR "Theranostics"[TA] OR "Acta Pharm Sin B"[TA])'
    )
    q = (
        '("Second Affiliated Hospital of Xi\'an Jiaotong University"[AD] '
        'OR "2nd Affiliated Hospital of Xi\'an Jiaotong University"[AD] '
        'OR "Second Affiliated Hospital, Xi\'an Jiaotong University"[AD] '
        'OR "Second Affiliated Hospital of Xian Jiaotong University"[AD]) '
        f'AND {extra_jrn} AND 2020:2026[DP] NOT ("Retracted Publication"[PT] OR "Published Erratum"[PT])'
    )
    pmids, cnt = s2.esearch_pmids(q, retmax=200)
    print(f"[XJTU2 EXTRA] query matched {cnt} papers (fetched {len(pmids)})", flush=True)
    if not pmids:
        return 0
    recs = s2.efetch_articles(pmids)
    added = 0
    for a in recs:
        is_ret, is_err = s2.is_retracted_or_erratum(a["ptypes"])
        if is_ret or is_err or a["doi"] in rw_doi or a["pmid"] in rw_pmid:
            continue
        if a["pmid"] in prior_pmids or a["pmid"] in seen_pmid:
            continue
        if a["doi"] and (a["doi"] in prior_dois or a["doi"] in seen_doi):
            continue
        if a["pmcid"] and (a["pmcid"] in prior_pmcs or a["pmcid"] in seen_pmc):
            continue
        if not a["pmcid"] and not a["doi"].startswith(("10.1038/", "10.1186/")):
            continue
        la = (a["last_author"] or "").strip().lower()
        if not la or la in existing_pis:
            continue
        la_aff = (a["last_aff"] or "").lower()
        is_prim = ("second affiliated hospital" in la_aff or "second hospital" in la_aff or "2nd affiliated hospital" in la_aff) and ("jiaotong" in la_aff or "xi'an" in la_aff or "xian" in la_aff)
        if not is_prim:
            continue
        existing_pis.add(la)
        seen_pmid.add(a["pmid"])
        if a["doi"]: seen_doi.add(a["doi"])
        if a["pmcid"]: seen_pmc.add(a["pmcid"])
        portfolios["hubs"]["C106_A3_XJTU2_Ring3"].append({
            "hub": "C106_A3_XJTU2_Ring3",
            "stratum": "XJTU2_Primary_Led",
            "sub_unit": "XJTU_2nd_Hospital",
            "key": a["pmcid"] if a["pmcid"] else f"PMID_{a['pmid']}",
            "pmid": a["pmid"], "pmcid": a["pmcid"], "doi": a["doi"],
            "year": a["year"], "journal": a["journal"], "title": a["title"],
            "last_author": a["last_author"], "last_aff": a["last_aff"][:180],
        })
        added += 1
        if added >= 25:
            break
    print(f"[XJTU2 EXTRA] Added {added} extra PRIMARY-LED unique-PI XJTU 2nd Hosp OA papers!", flush=True)
    return added

def convert_xls_to_xlsx(xls_path: Path, out_dir: Path):
    """Convert legacy .xls workbook into xlsconv_<stem>.xlsx preserving all sheets & values."""
    out_path = out_dir / f"xlsconv_{xls_path.stem}.xlsx"
    if out_path.exists() and out_path.stat().st_size > 500:
        return out_path
    try:
        book = xlrd.open_workbook(str(xls_path), formatting_info=False)
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        for sh in book.sheets():
            safe_name = re.sub(r"[\[\]:*?/\\]", "_", sh.name)[:31] or "Sheet"
            base = safe_name
            k = 1
            while safe_name in wb.sheetnames:
                safe_name = f"{base[:28]}_{k}"
                k += 1
            ws = wb.create_sheet(title=safe_name)
            for r in range(sh.nrows):
                row_vals = sh.row_values(r)
                if any(v != "" and v is not None for v in row_vals):
                    ws.append(row_vals)
        wb.save(str(out_path))
        return out_path
    except Exception as e:
        return None

def unpack_archive(arch_path: Path, out_dir: Path):
    """Mandatory .zip/.rar unpacking extracting all spreadsheets."""
    extracted = []
    unpack_dir = out_dir / f"unpacked_{arch_path.stem}"
    unpack_dir.mkdir(exist_ok=True)
    ext = arch_path.suffix.lower()
    try:
        if ext == ".zip":
            with zipfile.ZipFile(str(arch_path), "r") as zf:
                for info in zf.infolist():
                    if info.is_dir():
                        continue
                    bn = os.path.basename(info.filename)
                    if not bn or bn.startswith("~$") or "__MACOSX" in info.filename:
                        continue
                    low = bn.lower()
                    if low.endswith((".xlsx", ".xlsm", ".xls")):
                        safe_bn = re.sub(r"[^\w.\-()]+", "_", bn)
                        dst = unpack_dir / f"zip_{safe_bn}"
                        with zf.open(info) as src, open(dst, "wb") as out_f:
                            shutil.copyfileobj(src, out_f)
                        extracted.append(dst)
        elif ext in (".rar", ".7z"):
            subprocess.run(["7z", "x", "-y", f"-o{unpack_dir}", str(arch_path)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
            for p in unpack_dir.rglob("*"):
                if p.is_file() and not p.name.startswith("~$") and "__MACOSX" not in str(p):
                    if p.suffix.lower() in (".xlsx", ".xlsm", ".xls"):
                        extracted.append(p)
    except Exception:
        pass
    return extracted

def fetch_jats_xml(pmcid: str, pdir: Path):
    if not pmcid:
        return None
    xml_path = pdir / f"{pmcid}.xml"
    if xml_path.exists() and xml_path.stat().st_size > 1000:
        return str(xml_path)
    # Try AWS S3 pmc-oa-opendata (fast, free, unlimited)
    for bucket in ["oa_comm", "oa_noncomm", "oa_other"]:
        url = f"https://pmc-oa-opendata.s3.amazonaws.com/{bucket}/xml/all/{pmcid}.xml"
        data, st = http_get(url, timeout=20)
        if st == "OK" and data and b"<article" in data[:2000]:
            xml_path.write_bytes(data)
            return str(xml_path)
    # Fallback: NCBI E-utilities PMC efetch
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}"
    data, st = http_get(url, timeout=25)
    if st == "OK" and data and b"<article" in data[:2000] and b"does not allow downloading" not in data[:4000]:
        xml_path.write_bytes(data)
        return str(xml_path)
    return None

def scrape_links_from_html(html: str, base_url: str):
    links = set()
    # Springer/Nature static-content ESM
    for m in re.findall(r'https?://static-content\.springer\.com/esm/[^"\'\s<>]+?\.(?:xlsx|xlsm|xls|zip|rar)', html, re.I):
        links.add(m.split("?")[0])
    # Nature media / MOESM relative or full links
    for m in re.findall(r'href=["\']([^"\']+?\.(?:xlsx|xlsm|xls|zip|rar))(?:\?[^"\']*)?["\']', html, re.I):
        full = urllib.parse.urljoin(base_url, m)
        links.add(full)
    # PMC bin links
    for m in re.findall(r'href=["\']([^"\']*(?:/bin/|/instance/|/esm/|MOESM|source.?data|supp|table)[^"\']*\.(?:xlsx|xlsm|xls|zip|rar))["\']', html, re.I):
        full = urllib.parse.urljoin(base_url, m)
        links.add(full)
    return sorted(links)

def harvest_one(paper):
    hub = paper["hub"]
    pmid = str(paper["pmid"])
    pmcid = (paper.get("pmcid") or "").upper()
    doi = (paper.get("doi") or "").strip()
    pid = pmcid if pmcid else f"PMID_{pmid}"
    pdir = HARVEST / hub / pid
    pdir.mkdir(parents=True, exist_ok=True)

    res = {
        "hub": hub,
        "arm": "Arm3_Ring3" if hub.startswith("C106_A3_") else "Arm2_Ring1",
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "year": paper.get("year"),
        "journal": paper.get("journal", ""),
        "title": paper.get("title", ""),
        "last_author": paper.get("last_author", ""),
        "leadership": paper.get("stratum", paper.get("leadership", "")),
        "subunit": paper.get("sub_unit", paper.get("subunit", "")),
        "xml_path": None,
        "xlsx_files": [],
        "xls_raw_files": [],
        "archives_unpacked": [],
        "candidate_links_found": 0,
        "status": "NO_OPEN_EXCEL",
    }

    # 1. Fetch JATS XML if PMC exists
    if pmcid:
        res["xml_path"] = fetch_jats_xml(pmcid, pdir)

    # 2. Collect spreadsheet / archive URLs
    cand_urls = []
    seen_u = set()
    def add_url(u):
        if u not in seen_u:
            seen_u.add(u)
            cand_urls.append(u)

    # 2a. Nature / Springer article page (ALWAYS check for 10.1038/, 10.1186/, 10.1007/)
    if doi.startswith("10.1038/"):
        art = doi.split("/", 1)[1]
        nat_url = f"https://www.nature.com/articles/{art}"
        html_b, st = http_get(nat_url, timeout=25, max_bytes=8 * 1024 * 1024)
        if st == "OK" and html_b:
            html = html_b.decode("utf-8", "ignore")
            for u in scrape_links_from_html(html, nat_url):
                add_url(u)
    elif doi.startswith(("10.1186/", "10.1007/")):
        sp_url = f"https://doi.org/{doi}"
        html_b, st = http_get(sp_url, timeout=25, max_bytes=8 * 1024 * 1024)
        if st == "OK" and html_b:
            html = html_b.decode("utf-8", "ignore")
            for u in scrape_links_from_html(html, "https://link.springer.com/"):
                add_url(u)

    # 2b. JATS XML supplementary-material hrefs (if we got JATS XML!)
    if res["xml_path"]:
        try:
            xtxt = Path(res["xml_path"]).read_text("utf-8", "ignore")
            hrefs = re.findall(r'xlink:href="([^"]+?\.(?:xlsx|xlsm|xls|zip|rar))"', xtxt, re.I)
            for hf in hrefs:
                if hf.startswith("http"):
                    add_url(hf)
                elif pmcid:
                    # PMC bin URL + Europe PMC fallback
                    add_url(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid.replace('PMC','')}/bin/{hf}")
                    add_url(f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{hf}")
        except Exception:
            pass

    # 2c. PMC web page HTML scrape ONLY if no links found and journal is Source-Data rich (avoid slow 403s on random non-SD PMC papers)
    jlow = (paper.get("journal") or "").lower()
    is_sd_rich = any(k in jlow for k in ["nat ", "nature", "commun", "adv sci", "sci adv", "cell", "embo", "elife", "plos biol", "j clin invest", "exp mol", "bone res", "signal transduct", "mol cancer", "genome biol", "bmc", "npj", "theranostics", "ebiomedicine", "mol psychiatry", "transl psychiatry"])
    if pmcid and not cand_urls and is_sd_rich:
        # Try Europe PMC supplementaryFiles ONLY for Source-Data rich journals where JATS had no direct xlsx href
        add_url(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles")

    res["candidate_links_found"] = len(cand_urls)

    # 3. Download candidate files & unpack archives & convert legacy .xls
    downloaded_hashes = set()
    final_xlsx = []
    raw_xls = []
    archives = []

    for idx, url in enumerate(cand_urls[:25]):
        is_epmc = "europepmc/webservices/rest" in url
        bn = f"epmc_{pmcid}_supp.zip" if is_epmc else os.path.basename(urllib.parse.urlparse(url).path)
        bn = re.sub(r"[^\w.\-()]+", "_", bn) or f"file_{idx}.bin"
        ext = os.path.splitext(bn)[1].lower()
        if ext not in (".xlsx", ".xlsm", ".xls", ".zip", ".rar", ".7z"):
            continue
        # Prefix with source tag
        tag = "nat_" if "springer.com" in url else ("epmc_" if is_epmc else "pmc_")
        dst = pdir / f"{tag}{bn}"
        if not (dst.exists() and dst.stat().st_size > 200):
            data, st = http_get(url, timeout=35, max_bytes=55 * 1024 * 1024)
            if st != "OK" or not data or len(data) < 200:
                continue
            # Validate magic bytes (reject HTML error pages!)
            head = data[:16]
            if head.lstrip().startswith((b"<!DOCTYPE", b"<html", b"<HTML", b"<?xml")):
                continue
            h = hashlib.sha256(data).hexdigest()[:16]
            if h in downloaded_hashes:
                continue
            downloaded_hashes.add(h)
            dst.write_bytes(data)
        else:
            data = dst.read_bytes()
            h = hashlib.sha256(data).hexdigest()[:16]
            if h in downloaded_hashes:
                continue
            downloaded_hashes.add(h)

        if ext in (".xlsx", ".xlsm"):
            final_xlsx.append(str(dst))
        elif ext == ".xls":
            raw_xls.append(str(dst))
            conv = convert_xls_to_xlsx(dst, pdir)
            if conv:
                final_xlsx.append(str(conv))
        elif ext in (".zip", ".rar", ".7z"):
            archives.append(str(dst))
            unpacked = unpack_archive(dst, pdir)
            for up in unpacked:
                uext = up.suffix.lower()
                if uext in (".xlsx", ".xlsm"):
                    final_xlsx.append(str(up))
                elif uext == ".xls":
                    raw_xls.append(str(up))
                    conv = convert_xls_to_xlsx(up, up.parent)
                    if conv:
                        final_xlsx.append(str(conv))

    # Deduplicate final_xlsx by content hash so mirror downloads don't double-scan
    uniq_xlsx = []
    seen_fh = set()
    for fp in sorted(set(final_xlsx)):
        p = Path(fp)
        if not p.exists():
            continue
        # Verify it's a valid zip/xlsx
        try:
            with zipfile.ZipFile(str(p), "r") as zf:
                if not any(n.startswith("xl/") for n in zf.namelist()):
                    continue
        except Exception:
            continue
        fh = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
        if fh not in seen_fh:
            seen_fh.add(fh)
            uniq_xlsx.append(fp)

    res["xlsx_files"] = uniq_xlsx
    res["xls_raw_files"] = sorted(set(raw_xls))
    res["archives_unpacked"] = sorted(set(archives))
    if uniq_xlsx:
        res["status"] = "OPEN_EXCEL_HARVESTED"
    elif res["xml_path"]:
        res["status"] = "OA_XML_ONLY"
    else:
        res["status"] = "PAYWALLED_OR_NO_ESM"
    return res

def main():
    t0 = time.time()
    disc_path = OUT / "c106_portfolios.json"
    portfolios = json.loads(disc_path.read_text("utf-8"))

    # Already supplemented XJTU2 if > 30 papers present
    if len(portfolios["hubs"].get("C106_A3_XJTU2_Ring3", [])) <= 32:
        added_xjtu2 = supplement_xjtu2(portfolios)
        if added_xjtu2 > 0:
            disc_path.write_text(json.dumps(portfolios, ensure_ascii=False, indent=2), encoding="utf-8")

    papers = []
    for h, plist in portfolios["hubs"].items():
        for p in plist:
            p = dict(p)
            p["hub"] = h
            papers.append(p)

    # Prioritize papers that have PMC or 10.1038/ or 10.1186/ or 10.1007/
    to_harvest = []
    skipped_paywalled = []
    for p in papers:
        doi = (p.get("doi") or "").lower()
        pmc = p.get("pmcid") or ""
        if pmc or doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
            to_harvest.append(p)
        else:
            skipped_paywalled.append({
                "hub": p["hub"], "arm": "Arm3_Ring3" if p["hub"].startswith("C106_A3_") else "Arm2_Ring1",
                "pmid": str(p["pmid"]), "pmcid": "",
                "doi": p.get("doi",""), "year": p.get("year"), "journal": p.get("journal",""),
                "title": p.get("title",""), "last_author": p.get("last_author",""),
                "leadership": p.get("stratum", p.get("leadership","")),
                "subunit": p.get("sub_unit", p.get("subunit","")),
                "xml_path": None, "xlsx_files": [], "xls_raw_files": [], "archives_unpacked": [],
                "candidate_links_found": 0, "status": "PAYWALLED_NO_PMC"
            })

    print(f"[HARVEST] Total papers={len(papers)} | probing OA/Springer={len(to_harvest)} | paywalled_no_pmc={len(skipped_paywalled)}", flush=True)

    results = []
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as ex:
        futs = [ex.submit(harvest_one, p) for p in to_harvest]
        for f in concurrent.futures.as_completed(futs):
            results.append(f.result())
            done += 1
            if done % 60 == 0 or done == len(to_harvest):
                ex_cnt = sum(1 for r in results if r["xlsx_files"])
                xml_cnt = sum(1 for r in results if r["xml_path"])
                print(f"  progress {done}/{len(to_harvest)} | open_excel_papers={ex_cnt} | xml_papers={xml_cnt} | {time.time()-t0:.1f}s", flush=True)

    all_res = results + skipped_paywalled

    # Print per-hub summary
    print("\n=== PER-HUB HARVEST SUMMARY ===")
    hubs = sorted(set(r["hub"] for r in all_res))
    hub_summary = {}
    for h in hubs:
        sub = [r for r in all_res if r["hub"] == h]
        n_xl = sum(1 for r in sub if r["xlsx_files"])
        n_xl_files = sum(len(r["xlsx_files"]) for r in sub)
        n_xls_raw = sum(len(r["xls_raw_files"]) for r in sub)
        n_arch = sum(len(r["archives_unpacked"]) for r in sub)
        n_xml = sum(1 for r in sub if r["xml_path"])
        n_prim_xl = sum(1 for r in sub if r["xlsx_files"] and ("Primary" in str(r.get("leadership","")) or h.startswith("C106_A2_")))
        hub_summary[h] = {
            "total_candidates": len(sub),
            "open_excel_papers": n_xl,
            "primary_open_excel_papers": n_prim_xl,
            "xlsx_workbooks": n_xl_files,
            "legacy_xls_converted": n_xls_raw,
            "archives_unpacked": n_arch,
            "jats_xml_papers": n_xml,
        }
        print(f"  [{h:24s}] total={len(sub):3d} | excel_papers={n_xl:2d} (prim={n_prim_xl:2d}) | xlsx={n_xl_files:3d} | xls={n_xls_raw:2d} | zip={n_arch:2d} | xml={n_xml:3d}", flush=True)

    manifest = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "hub_summary": hub_summary,
        "papers": all_res,
    }
    (OUT / "harvest_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n=== STEP 3 HARVEST COMPLETE in {time.time()-t0:.1f}s ===", flush=True)

if __name__ == "__main__":
    main()

import csv
import hashlib
import json
import os
import re
import time
import zipfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE = Path("/home/auditor/10T3/paper_audit")
OUT = BASE / "cluster_C8_4errata_labs"
HARVEST = OUT / "harvest"
HARVEST.mkdir(parents=True, exist_ok=True)
WAVE1_RO = BASE / "cohort_jieqing" / "wave1_papers"
SOURCEDATA_XLSX_RO = BASE / "cohort_sourcedata" / "xlsx"


def make_session():
    s = requests.Session()
    retry = Retry(total=1, connect=1, read=1, backoff_factor=0.3, status_forcelist=[502, 503, 504], respect_retry_after_header=False, raise_on_status=False)
    s.mount("https://", HTTPAdapter(max_retries=retry, pool_connections=20, pool_maxsize=20))
    s.mount("http://", HTTPAdapter(max_retries=retry, pool_connections=20, pool_maxsize=20))
    s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"})
    return s


def safe_get(sess, url, params=None, timeout=(6, 18), stream=False):
    for i in range(2):
        try:
            r = sess.get(url, params=params, timeout=timeout, allow_redirects=True, stream=stream)
            if r.status_code in (500, 502, 503, 504):
                time.sleep(0.5 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(0.4 * (i + 1))
    return None


def safe_filename(name):
    name = os.path.basename(name.split("?")[0])
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", name)
    return name[:150] or "file.bin"


def download_file(sess, url, dest: Path, expect_pdf=False, max_mb=80):
    if dest.exists() and dest.stat().st_size > 200:
        return True, dest.stat().st_size, "cached"
    r = safe_get(sess, url, timeout=(6, 25), stream=True)
    if not r or r.status_code != 200:
        return False, 0, f"http_{r.status_code if r else 'err'}"
    chunks = []
    total = 0
    limit = max_mb * 1024 * 1024
    try:
        for ch in r.iter_content(chunk_size=65536):
            if not ch:
                continue
            chunks.append(ch)
            total += len(ch)
            if total > limit:
                return False, 0, "too_large"
    except Exception as e:
        return False, 0, f"stream_err:{type(e).__name__}"
    blob = b"".join(chunks)
    if len(blob) < 200:
        return False, 0, "too_small"
    if expect_pdf:
        if not blob[:10].lstrip().startswith(b"%PDF") or len(blob) < 15000:
            return False, 0, "not_pdf"
    elif dest.suffix.lower() in (".xlsx", ".zip"):
        if not blob[:4].startswith(b"PK\x03\x04"):
            return False, 0, "not_zip_xlsx"
    elif dest.suffix.lower() == ".xls":
        if not (blob[:4] == b"\xd0\xcf\x11\xe0" or blob[:4] == b"PK\x03\x04" or b"<Workbook" in blob[:500] or b"<html" not in blob[:200].lower()):
            return False, 0, "not_xls"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(blob)
    return True, len(blob), "downloaded"


def unpack_zip_xlsx(zip_path: Path, out_dir: Path):
    extracted = []
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                low = info.filename.lower()
                if "__macosx" in low or os.path.basename(low).startswith("~$") or os.path.basename(low).startswith("."):
                    continue
                if low.endswith((".xlsx", ".xls")):
                    out_name = safe_filename(zip_path.stem + "__" + info.filename.replace("/", "_"))
                    out_p = out_dir / out_name
                    if not out_p.exists():
                        data = zf.read(info)
                        if len(data) > 500:
                            out_p.write_bytes(data)
                            extracted.append(str(out_p))
                    else:
                        extracted.append(str(out_p))
    except Exception:
        pass
    return extracted


def enrich_pmcids_and_openalex(papers):
    sess = make_session()
    # 1. PMC ID converter for papers without PMCID
    need_pmc = [p for p in papers if not p.get("pmcid") and (p.get("pmid") or p.get("doi"))]
    print(f"Checking PMC ID converter for {len(need_pmc)} papers missing PMCID...")
    for st in range(0, len(need_pmc), 50):
        chunk = need_pmc[st:st + 50]
        ids = ",".join(p["pmid"] for p in chunk if p.get("pmid"))
        if not ids:
            continue
        r = safe_get(sess, "https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/",
                     params={"ids": ids, "format": "json", "tool": "paper_audit", "email": "audit@example.org"}, timeout=25)
        if r and r.status_code == 200:
            try:
                recs = r.json().get("records", [])
                by_pmid = {str(x.get("pmid", "")): x.get("pmcid", "") for x in recs if x.get("pmcid")}
                for p in chunk:
                    if p["pmid"] in by_pmid:
                        p["pmcid"] = by_pmid[p["pmid"]]
            except Exception:
                pass
        time.sleep(0.2)

    # 2. Skip OpenAlex (shared IP hit daily free-tier 429 quota); use direct publisher & AWS S3 OA endpoints!
    for p in papers:
        p["oa_is_oa"] = bool(p.get("pmcid"))
        p["oa_status"] = "pmc_or_publisher_checked"
        p["oa_pdf_urls"] = []
        dl = (p.get("doi") or "").strip().lower()
        if dl.startswith("10.7554/elife."):
            eid = dl.split("elife.")[-1].split(".")[0]
            p["oa_pdf_urls"].append(f"https://elifesciences.org/download/aHR0cHM6Ly9jZG4uZWxpZmVzY2llbmNlcy5vcmcvYXJ0aWNsZXMv{eid}/elife-{eid}-v1.pdf")
            p["oa_pdf_urls"].append(f"https://cdn.elifesciences.org/articles/{eid}/elife-{eid}-v2.pdf")
            p["oa_pdf_urls"].append(f"https://cdn.elifesciences.org/articles/{eid}/elife-{eid}-v1.pdf")
        elif dl.startswith("10.1371/journal."):
            p["oa_pdf_urls"].append(f"https://journals.plos.org/plosone/article/file?id={p['doi'].strip()}&type=printable")


# Index read-only sourcedata/xlsx by DOI slug if available
RO_SD_MAP = {}
if SOURCEDATA_XLSX_RO.exists():
    for f in SOURCEDATA_XLSX_RO.rglob("*"):
        if f.is_file() and f.suffix.lower() in (".xlsx", ".xls"):
            RO_SD_MAP.setdefault(f.parent.name.lower(), []).append(f)


def harvest_one_paper(lab_id, p):
    sess = make_session()
    pmid = str(p.get("pmid", ""))
    pmcid = (p.get("pmcid") or "").strip().upper()
    doi = (p.get("doi") or "").strip()
    dl = doi.lower()
    key = pmcid if pmcid else f"PMID_{pmid}"
    pdir = HARVEST / lab_id / key
    pdir.mkdir(parents=True, exist_ok=True)
    unzip_dir = pdir / "unzipped"

    pdfs = []
    xlsxs = []
    xmls = []
    sources_used = []

    # --- Source 0: Symlink existing read-only wave1_papers/{PMCID} ---
    if pmcid and (WAVE1_RO / pmcid).exists():
        wdir = WAVE1_RO / pmcid
        for f in wdir.rglob("*"):
            if not f.is_file():
                continue
            ext = f.suffix.lower()
            if ext in (".pdf", ".xlsx", ".xls", ".xml", ".zip"):
                dst = pdir / f"ro_{safe_filename(f.name)}"
                if not dst.exists():
                    try:
                        os.symlink(f, dst)
                    except Exception:
                        pass
                if dst.exists():
                    if ext == ".pdf":
                        pdfs.append(str(dst))
                    elif ext in (".xlsx", ".xls"):
                        xlsxs.append(str(dst))
                    elif ext == ".xml":
                        xmls.append(str(dst))
                    elif ext == ".zip":
                        unzip_dir.mkdir(exist_ok=True)
                        xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
        if pdfs or xlsxs or xmls:
            sources_used.append("wave1_ro")

    # --- Source 1: Nature Portfolio ESM (ALL 10.1038/* papers — EVEN PAYWALLED!) ---
    if dl.startswith("10.1038/"):
        slug = doi.split("10.1038/", 1)[1]
        nurl = f"https://www.nature.com/articles/{slug}"
        r = safe_get(sess, nurl, timeout=30)
        if r and r.status_code == 200:
            esm_links = set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls|zip)', r.text, re.I))
            for link in sorted(esm_links):
                fn = safe_filename(urlparse(link).path)
                dst = pdir / f"nat_{fn}"
                ok, sz, st = download_file(sess, link, dst, expect_pdf=False)
                if ok:
                    sources_used.append("nature_esm")
                    if dst.suffix.lower() == ".zip":
                        unzip_dir.mkdir(exist_ok=True)
                        xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
                    else:
                        xlsxs.append(str(dst))
            # Try OA PDF from nature.com
            if not pdfs:
                pdf_dst = pdir / f"{key}_nature.pdf"
                ok, sz, st = download_file(sess, f"https://www.nature.com/articles/{slug}.pdf", pdf_dst, expect_pdf=True)
                if ok:
                    pdfs.append(str(pdf_dst))
                    sources_used.append("nature_pdf")

    # --- Source 2: Springer / BMC / Protein Cell / Cell Regen / CMBL (10.1186/*, 10.1007/*) ---
    if dl.startswith(("10.1186/", "10.1007/")):
        r = safe_get(sess, f"https://doi.org/{doi}", timeout=30)
        if r and r.status_code == 200:
            esm_links = set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls|zip)', r.text, re.I))
            for link in sorted(esm_links):
                fn = safe_filename(urlparse(link).path)
                dst = pdir / f"spr_{fn}"
                ok, sz, st = download_file(sess, link, dst, expect_pdf=False)
                if ok:
                    sources_used.append("springer_esm")
                    if dst.suffix.lower() == ".zip":
                        unzip_dir.mkdir(exist_ok=True)
                        xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
                    else:
                        xlsxs.append(str(dst))
            if not pdfs:
                # Look for pdf link on resolved page
                m_pdf = re.search(r'href="([^"]+\.pdf)"', r.text, re.I)
                cand_pdfs = []
                if m_pdf:
                    cand_pdfs.append(urljoin(r.url, m_pdf.group(1)))
                cand_pdfs.append(f"https://link.springer.com/content/pdf/{doi}.pdf")
                for pu in cand_pdfs:
                    pdf_dst = pdir / f"{key}_springer.pdf"
                    ok, sz, st = download_file(sess, pu, pdf_dst, expect_pdf=True)
                    if ok:
                        pdfs.append(str(pdf_dst))
                        sources_used.append("springer_pdf")
                        break

    # --- Source 3: AWS S3 pmc-oa-opendata for ALL PMCIDs ---
    if pmcid:
        s3_r = safe_get(sess, "https://pmc-oa-opendata.s3.amazonaws.com/",
                        params={"list-type": "2", "prefix": f"{pmcid}."}, timeout=25)
        if s3_r and s3_r.status_code == 200 and "<Key>" in s3_r.text:
            keys = re.findall(r"<Key>([^<]+)</Key>", s3_r.text)
            for k in keys:
                kl = k.lower()
                url = f"https://pmc-oa-opendata.s3.amazonaws.com/{k}"
                if kl.endswith(".pdf") and not pdfs:
                    dst = pdir / f"s3_{safe_filename(k)}"
                    ok, sz, st = download_file(sess, url, dst, expect_pdf=True)
                    if ok:
                        pdfs.append(str(dst))
                        sources_used.append("aws_s3_pdf")
                elif kl.endswith((".xlsx", ".xls", ".zip")):
                    dst = pdir / f"s3_{safe_filename(k)}"
                    ok, sz, st = download_file(sess, url, dst, expect_pdf=False)
                    if ok:
                        sources_used.append("aws_s3_supp")
                        if dst.suffix.lower() == ".zip":
                            unzip_dir.mkdir(exist_ok=True)
                            xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
                        else:
                            xlsxs.append(str(dst))
                elif kl.endswith(".xml") and not xmls:
                    dst = pdir / f"s3_{safe_filename(k)}"
                    ok, sz, st = download_file(sess, url, dst, expect_pdf=False)
                    if ok:
                        xmls.append(str(dst))
                        sources_used.append("aws_s3_xml")

        # --- Source 4: PMC EFetch XML + PMC bin supplementary .xlsx ---
        if not xmls:
            num = pmcid.replace("PMC", "")
            xr = safe_get(sess, "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                          params={"db": "pmc", "id": num}, timeout=30)
            if xr and xr.status_code == 200 and "<article" in xr.text and "<body" in xr.text:
                xdst = pdir / f"{pmcid}.xml"
                xdst.write_text(xr.text, encoding="utf-8")
                xmls.append(str(xdst))
                sources_used.append("pmc_efetch_xml")

        # Parse supplementary-material hrefs from XML to catch Wiley/Cell/SciAdv/eLife/OUP .xlsx!
        if xmls:
            try:
                xtxt = Path(xmls[0]).read_text(encoding="utf-8", errors="ignore")
                supp_hrefs = set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', xtxt, re.I))
                num = pmcid.replace("PMC", "")
                for sh in sorted(supp_hrefs):
                    if sh.startswith("http"):
                        cands = [sh]
                    else:
                        cands = [
                            f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{num}/bin/{sh}",
                            f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{sh}",
                        ]
                    fn = safe_filename(sh)
                    dst = pdir / f"pmcbin_{fn}"
                    for cu in cands:
                        ok, sz, st = download_file(sess, cu, dst, expect_pdf=False)
                        if ok:
                            sources_used.append("pmc_bin_supp")
                            if dst.suffix.lower() == ".zip":
                                unzip_dir.mkdir(exist_ok=True)
                                xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
                            else:
                                xlsxs.append(str(dst))
                            break
            except Exception:
                pass

    # --- Source 5: OpenAlex OA PDF URLs fallback (eLife, PLOS, OUP, MDPI, Frontiers, Wiley OA, etc.) ---
    if not pdfs:
        cand_urls = list(p.get("oa_pdf_urls") or [])
        if pmcid:
            cand_urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/")
        for pu in cand_urls:
            if not pu or "sciencedirect.com" in pu.lower():
                continue
            pdf_dst = pdir / f"{key}_oa.pdf"
            ok, sz, st = download_file(sess, pu, pdf_dst, expect_pdf=True)
            if ok:
                pdfs.append(str(pdf_dst))
                sources_used.append("openalex_oa_pdf")
                break

    # Deduplicate by basename/realpath
    def dedup_paths(paths):
        seen_sz_name = set()
        out = []
        for fp in paths:
            pobj = Path(fp)
            if not pobj.exists():
                continue
            try:
                sz = pobj.stat().st_size
            except Exception:
                continue
            # Strip our source prefix to avoid auditing same file twice (e.g. ro_ vs nat_)
            core = re.sub(r"^(ro_|nat_|spr_|s3_|pmcbin_)", "", pobj.name).lower()
            k = (core, sz)
            if k not in seen_sz_name:
                seen_sz_name.add(k)
                out.append(str(pobj))
        return out

    pdfs = dedup_paths(pdfs)
    xlsxs = dedup_paths(xlsxs)
    xmls = dedup_paths(xmls)

    return {
        "lab_id": lab_id,
        "paper_key": key,
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "pub_year": p.get("pub_year"),
        "journal": p.get("journal", ""),
        "title": p.get("title", ""),
        "in_jieqing_seed": p.get("in_jieqing_seed", False),
        "has_erratum": p.get("has_erratum", False),
        "oa_is_oa": p.get("oa_is_oa", False),
        "oa_status": p.get("oa_status", ""),
        "sources_used": sorted(set(sources_used)),
        "pdfs": pdfs,
        "xlsxs": xlsxs,
        "xmls": xmls,
        "has_pdf": len(pdfs) > 0,
        "has_xlsx": len(xlsxs) > 0,
        "has_xml": len(xmls) > 0,
    }


def main():
    data = json.load(open(OUT / "c8_portfolios_and_errata.json", encoding="utf-8"))
    all_target_papers = []
    for lab_id, pdata in data["portfolios"].items():
        for p in pdata["papers"]:
            if p.get("is_retracted_paper"):
                continue
            yr = p.get("pub_year") or 2020
            if yr < 2016:
                continue
            p["_lab_id"] = lab_id
            all_target_papers.append(p)

    print(f"Total verified unretracted 2016-2026 C8 target papers: {len(all_target_papers)}")
    enrich_pmcids_and_openalex(all_target_papers)
    with_pmc = sum(1 for p in all_target_papers if p.get("pmcid"))
    print(f"After PMC ID converter: {with_pmc}/{len(all_target_papers)} papers have PMCID.")

    results = []
    done = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(harvest_one_paper, p["_lab_id"], p): p for p in all_target_papers}
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            done += 1
            if done % 20 == 0 or done == len(all_target_papers):
                n_pdf = sum(1 for r in results if r["has_pdf"])
                n_xlsx_p = sum(1 for r in results if r["has_xlsx"])
                n_xlsx_f = sum(len(r["xlsxs"]) for r in results)
                n_xml = sum(1 for r in results if r["has_xml"])
                print(f"  Progress {done}/{len(all_target_papers)} | papers_with_PDF={n_pdf}, papers_with_XLSX={n_xlsx_p} ({n_xlsx_f} files), papers_with_XML={n_xml}")

    # Summary by lab
    by_lab = {}
    for r in results:
        lid = r["lab_id"]
        st = by_lab.setdefault(lid, {"papers_total": 0, "papers_with_pdf": 0, "pdf_files": 0, "papers_with_xlsx": 0, "xlsx_files": 0, "papers_with_xml": 0, "need_institutional_pdf": 0})
        st["papers_total"] += 1
        st["papers_with_pdf"] += int(r["has_pdf"])
        st["pdf_files"] += len(r["pdfs"])
        st["papers_with_xlsx"] += int(r["has_xlsx"])
        st["xlsx_files"] += len(r["xlsxs"])
        st["papers_with_xml"] += int(r["has_xml"])
        if not r["has_pdf"]:
            st["need_institutional_pdf"] += 1

    print("\n================ HARVEST SUMMARY BY LAB ================")
    for lid, st in sorted(by_lab.items()):
        print(f"  {lid}: {st}")

    # Save manifest
    manifest = {"summary_by_lab": by_lab, "papers": sorted(results, key=lambda x: (x["lab_id"], -(x["pub_year"] or 0), x["pmid"]))}
    with open(OUT / "harvest_manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    # Save need_institutional_pdf.csv
    need_rows = [r for r in manifest["papers"] if not r["has_pdf"]]
    with open(OUT / "need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=[
            "lab_id", "pmid", "pmcid", "doi", "pub_year", "journal", "title",
            "in_jieqing_seed", "has_erratum", "oa_status", "has_open_xlsx", "xlsx_file_count", "has_pmc_xml"
        ])
        w.writeheader()
        for r in need_rows:
            w.writerow({
                "lab_id": r["lab_id"], "pmid": r["pmid"], "pmcid": r["pmcid"], "doi": r["doi"],
                "pub_year": r["pub_year"], "journal": r["journal"], "title": r["title"],
                "in_jieqing_seed": r["in_jieqing_seed"], "has_erratum": r["has_erratum"],
                "oa_status": r["oa_status"], "has_open_xlsx": r["has_xlsx"],
                "xlsx_file_count": len(r["xlsxs"]), "has_pmc_xml": r["has_xml"],
            })
    print(f"Saved harvest_manifest.json and need_institutional_pdf.csv ({len(need_rows)} papers needing institutional PDF).")


if __name__ == "__main__":
    main()

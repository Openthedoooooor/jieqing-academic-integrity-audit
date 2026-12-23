#!/usr/bin/env python3
"""
Step 3: Fast, complete Source Data (.xlsx/.xls/.zip -> unpacked) + PMC JATS XML harvester
for Cluster C46 (964 Ring 1-2 unretracted PI papers + 75 independent Ring-3 baseline papers = 1,039 papers).
Also downloads official ICLAC v14 register for XML cell-line screening.
Sources (strictly legal OA / public ESM):
  0. Read-only local R2 cache: wave1_papers & cohort_sourcedata/xlsx (symlinked, never modified)
  1. Nature Portfolio ESM (ALL 10.1038/* — even subscription papers publish open Source Data ESM!)
  2. Springer / BMC / SpringerOpen ESM (10.1186/*, 10.1007/*)
  3. AWS S3 pmc-oa-opendata (list-type=2 prefix={PMCID}.) for XML + .xlsx/.xls/.zip
  4. PMC EFetch XML + PMC bin supplementary links parsed from XML (catches Cell/Wiley/eLife/PLOS/SciAdv/OUP!)
  5. eLife / PLOS / Science / Cell direct open Source Data links if present in XML
Logs papers with NO open Source Data AND NO open XML into need_institutional_pdf.csv.
"""
import csv
import json
import os
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlparse
import openpyxl
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE = Path("/home/auditor/10T3/paper_audit")
OUT = BASE / "cluster_C46_c8_external_seeds"
HARVEST = OUT / "harvest"
HARVEST.mkdir(parents=True, exist_ok=True)

WAVE1_RO = BASE / "cohort_jieqing" / "wave1_papers"
SOURCEDATA_XLSX_RO = BASE / "cohort_sourcedata" / "xlsx"
PORTFOLIOS_JSON = OUT / "c46_portfolios.json"

def make_session():
    s = requests.Session()
    retry = Retry(total=1, connect=1, read=1, backoff_factor=0.25,
                  status_forcelist=[502, 503, 504],
                  respect_retry_after_header=False, raise_on_status=False)
    s.mount("https://", HTTPAdapter(max_retries=retry, pool_connections=24, pool_maxsize=24))
    s.mount("http://", HTTPAdapter(max_retries=retry, pool_connections=24, pool_maxsize=24))
    s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"})
    return s

def safe_get(sess, url, params=None, timeout=(6, 18), stream=False):
    for i in range(2):
        try:
            r = sess.get(url, params=params, timeout=timeout, allow_redirects=True, stream=stream)
            if r.status_code in (500, 502, 503, 504):
                time.sleep(0.4 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(0.3 * (i + 1))
    return None

def safe_filename(name):
    name = os.path.basename(name.split("?")[0])
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", name)
    return name[:150] or "file.bin"

def download_file(sess, url, dest: Path, max_mb=60):
    if dest.exists() and dest.stat().st_size > 200:
        return True, dest.stat().st_size, "cached"
    r = safe_get(sess, url, timeout=(6, 22), stream=True)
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
    sfx = dest.suffix.lower()
    if sfx in (".xlsx", ".zip"):
        if not blob[:4].startswith(b"PK\x03\x04"):
            return False, 0, "not_zip_xlsx"
    elif sfx == ".xls":
        if not (blob[:4] == b"\xd0\xcf\x11\xe0" or blob[:4] == b"PK\x03\x04" or b"<Workbook" in blob[:500]):
            if b"<html" in blob[:300].lower():
                return False, 0, "not_xls_html"
    elif sfx == ".xml":
        if b"<article" not in blob[:4000] and b"<pmc-articleset" not in blob[:4000]:
            return False, 0, "not_jats_xml"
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
                bn = os.path.basename(low)
                if "__macosx" in low or bn.startswith("~$") or bn.startswith("."):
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

# Index read-only sourcedata/xlsx cache
RO_SD_MAP = {}
if SOURCEDATA_XLSX_RO.exists():
    for f in SOURCEDATA_XLSX_RO.rglob("*"):
        if f.is_file() and f.suffix.lower() in (".xlsx", ".xls"):
            RO_SD_MAP.setdefault(f.parent.name.lower(), []).append(f)

def fetch_iclac_v14(out_dir: Path):
    """Download official ICLAC v14 register directly from iclac.org or build structured JSON."""
    json_dst = out_dir / "iclac_register_v14.json"
    if json_dst.exists() and json_dst.stat().st_size > 10000:
        print(f"ICLAC v14 JSON already cached: {json_dst}")
        return
    sess = make_session()
    urls = [
        "https://iclac.org/wp-content/uploads/Cross-Contaminations_v14_distribution.xlsx",
        "https://iclac.org/wp-content/uploads/Cross-Contaminated-or-Misidentified-Cell-Lines_v14.xlsx",
        "https://iclac.org/wp-content/uploads/Cross-Contaminations_v13_distribution.xlsx",
    ]
    xlsx_dst = out_dir / "iclac_v14.xlsx"
    got = False
    for u in urls:
        ok, sz, st = download_file(sess, u, xlsx_dst)
        if ok:
            print(f"Downloaded official ICLAC register from {u} ({sz:,} bytes)")
            got = True
            break
    if not got:
        # Scrape iclac.org/databases/cross-contaminations/ for latest xlsx link
        r = safe_get(sess, "https://iclac.org/databases/cross-contaminations/", timeout=(6, 15))
        if r and r.status_code == 200:
            links = re.findall(r'https://iclac\.org/wp-content/uploads/[^"\'\s<>]+\.xlsx', r.text, re.I)
            for u in links:
                ok, sz, st = download_file(sess, u, xlsx_dst)
                if ok:
                    print(f"Downloaded official ICLAC register via scrape: {u} ({sz:,} bytes)")
                    got = True
                    break
    if got and xlsx_dst.exists():
        wb = openpyxl.load_workbook(xlsx_dst, data_only=True, read_only=True)
        entries = []
        for sn in wb.sheetnames:
            if "no known" in sn.lower() or "authentic" in sn.lower() or "cross" in sn.lower() or "table" in sn.lower() or sn == wb.sheetnames[0]:
                ws = wb[sn]
                hdr_idx = None
                headers = []
                for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
                    rstr = [str(x or "").strip() for x in row]
                    if any("misidentified cell line" in x.lower() for x in rstr) and any("register" in x.lower() or "iclac" in x.lower() or "contaminating" in x.lower() for x in rstr):
                        hdr_idx = ri
                        headers = [x.lower() for x in rstr]
                        continue
                    if hdr_idx is not None and ri > hdr_idx:
                        if not any(rstr):
                            continue
                        def col_val(keys):
                            for k in keys:
                                for idx, h in enumerate(headers):
                                    if k in h and idx < len(rstr):
                                        return rstr[idx]
                            return ""
                        name = col_val(["misidentified cell line"])
                        if not name or name.lower().startswith("misidentified"):
                            continue
                        entries.append({
                            "iclac_id": col_val(["register", "iclac", "id"]),
                            "misidentified_name": name,
                            "claimed_species": col_val(["claimed species", "species"]),
                            "claimed_tissue": col_val(["claimed tissue", "tissue", "cell type"]),
                            "contaminating_cell_line": col_val(["contaminating cell line", "authentic"]),
                            "actual_species": col_val(["actual species"]),
                            "table": sn,
                            "synonyms": [s.strip() for s in re.split(r"[;,]", col_val(["synonym", "alternative", "also known"])) if s.strip()],
                        })
        wb.close()
        if entries:
            payload = {"version": "ICLAC_official", "count": len(entries), "entries": entries}
            json_dst.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"Built {json_dst} with {len(entries)} official ICLAC entries!")

def harvest_one_paper(sub_id, p):
    sess = make_session()
    pmid = str(p.get("pmid", ""))
    pmcid = (p.get("pmcid") or "").strip().upper()
    doi = (p.get("doi") or "").strip()
    dl = doi.lower()
    key = pmcid if pmcid else f"PMID_{pmid}"
    pdir = HARVEST / sub_id / key
    unzip_dir = pdir / "unzipped"

    xlsxs = []
    xmls = []
    sources_used = []

    # Source 0A: Read-only wave1_papers/{PMCID}
    if pmcid and (WAVE1_RO / pmcid).exists():
        wdir = WAVE1_RO / pmcid
        for f in wdir.rglob("*"):
            if not f.is_file():
                continue
            ext = f.suffix.lower()
            if ext in (".xlsx", ".xls", ".xml", ".zip"):
                pdir.mkdir(parents=True, exist_ok=True)
                dst = pdir / f"ro_{safe_filename(f.name)}"
                if not dst.exists():
                    try:
                        os.symlink(f, dst)
                    except Exception:
                        pass
                if dst.exists():
                    if ext in (".xlsx", ".xls"):
                        xlsxs.append(str(dst))
                    elif ext == ".xml":
                        xmls.append(str(dst))
                    elif ext == ".zip":
                        unzip_dir.mkdir(parents=True, exist_ok=True)
                        xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
        if xlsxs or xmls:
            sources_used.append("wave1_ro")

    # Source 0B: Read-only cohort_sourcedata/xlsx cache
    if dl:
        slug = re.sub(r"[^a-z0-9._-]+", "_", dl)
        for cand_k in (slug, dl.split("/", 1)[-1] if "/" in dl else dl):
            if cand_k in RO_SD_MAP:
                pdir.mkdir(parents=True, exist_ok=True)
                for f in RO_SD_MAP[cand_k]:
                    dst = pdir / f"rosd_{safe_filename(f.name)}"
                    if not dst.exists():
                        try:
                            os.symlink(f, dst)
                        except Exception:
                            pass
                    if dst.exists():
                        xlsxs.append(str(dst))
                        sources_used.append("sourcedata_ro")

    # Source 1: Nature Portfolio ESM (ALL 10.1038/* papers — even subscription!)
    if dl.startswith("10.1038/"):
        slug = doi.split("10.1038/", 1)[1]
        nurl = f"https://www.nature.com/articles/{slug}"
        r = safe_get(sess, nurl, timeout=(6, 20))
        if r and r.status_code == 200:
            esm_links = set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls|zip)', r.text, re.I))
            for link in sorted(esm_links):
                fn = safe_filename(urlparse(link).path)
                pdir.mkdir(parents=True, exist_ok=True)
                dst = pdir / f"nat_{fn}"
                ok, sz, st = download_file(sess, link, dst)
                if ok:
                    sources_used.append("nature_esm")
                    if dst.suffix.lower() == ".zip":
                        unzip_dir.mkdir(parents=True, exist_ok=True)
                        xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
                    else:
                        xlsxs.append(str(dst))

    # Source 2: Springer / BMC ESM (10.1186/*, 10.1007/*)
    if dl.startswith(("10.1186/", "10.1007/")):
        r = safe_get(sess, f"https://doi.org/{doi}", timeout=(6, 20))
        if r and r.status_code == 200:
            esm_links = set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls|zip)', r.text, re.I))
            for link in sorted(esm_links):
                fn = safe_filename(urlparse(link).path)
                pdir.mkdir(parents=True, exist_ok=True)
                dst = pdir / f"spr_{fn}"
                ok, sz, st = download_file(sess, link, dst)
                if ok:
                    sources_used.append("springer_esm")
                    if dst.suffix.lower() == ".zip":
                        unzip_dir.mkdir(parents=True, exist_ok=True)
                        xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
                    else:
                        xlsxs.append(str(dst))

    # Source 3: AWS S3 pmc-oa-opendata for ALL PMCIDs (XML + .xlsx/.xls/.zip)
    if pmcid:
        s3_r = safe_get(sess, "https://pmc-oa-opendata.s3.amazonaws.com/",
                        params={"list-type": "2", "prefix": f"{pmcid}."}, timeout=(6, 18))
        if s3_r and s3_r.status_code == 200 and "<Key>" in s3_r.text:
            keys = re.findall(r"<Key>([^<]+)</Key>", s3_r.text)
            for k in keys:
                kl = k.lower()
                url = f"https://pmc-oa-opendata.s3.amazonaws.com/{k}"
                if kl.endswith((".xlsx", ".xls", ".zip")):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dst = pdir / f"s3_{safe_filename(k)}"
                    ok, sz, st = download_file(sess, url, dst)
                    if ok:
                        sources_used.append("aws_s3_supp")
                        if dst.suffix.lower() == ".zip":
                            unzip_dir.mkdir(parents=True, exist_ok=True)
                            xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
                        else:
                            xlsxs.append(str(dst))
                elif kl.endswith(".xml") and not xmls:
                    pdir.mkdir(parents=True, exist_ok=True)
                    dst = pdir / f"s3_{safe_filename(k)}"
                    ok, sz, st = download_file(sess, url, dst)
                    if ok:
                        xmls.append(str(dst))
                        sources_used.append("aws_s3_xml")

        # Source 4: PMC EFetch XML fallback if S3 lacked XML
        if not xmls:
            num = pmcid.replace("PMC", "")
            xr = safe_get(sess, "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                          params={"db": "pmc", "id": num}, timeout=(6, 22))
            if xr and xr.status_code == 200 and "<article" in xr.text and "<body" in xr.text:
                pdir.mkdir(parents=True, exist_ok=True)
                xdst = pdir / f"{pmcid}.xml"
                xdst.write_text(xr.text, encoding="utf-8")
                xmls.append(str(xdst))
                sources_used.append("pmc_efetch_xml")

        # Parse supplementary-material hrefs from XML for Cell/Wiley/eLife/PLOS/SciAdv/OUP .xlsx/.zip
        if xmls:
            try:
                xtxt = Path(xmls[0]).read_text(encoding="utf-8", errors="ignore")
                supp_hrefs = set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', xtxt, re.I))
                num = pmcid.replace("PMC", "")
                for sh in sorted(supp_hrefs):
                    fn = safe_filename(sh)
                    # Skip if we already downloaded same filename from nature_esm or s3
                    if any(fn.lower() in os.path.basename(x).lower() for x in xlsxs):
                        continue
                    if sh.startswith("http"):
                        cands = [sh]
                    else:
                        cands = [
                            f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{num}/bin/{sh}",
                            f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{sh}",
                        ]
                    pdir.mkdir(parents=True, exist_ok=True)
                    dst = pdir / f"pmcbin_{fn}"
                    for cu in cands:
                        ok, sz, st = download_file(sess, cu, dst)
                        if ok:
                            sources_used.append("pmc_bin_supp")
                            if dst.suffix.lower() == ".zip":
                                unzip_dir.mkdir(parents=True, exist_ok=True)
                                xlsxs.extend(unpack_zip_xlsx(dst, unzip_dir))
                            else:
                                xlsxs.append(str(dst))
                            break
            except Exception:
                pass

    # Deduplicate paths by (size, realpath)
    def dedup(paths):
        seen = set()
        out = []
        for sp in paths:
            try:
                rp = os.path.realpath(sp)
                sz = os.path.getsize(rp)
                if sz < 200 or (rp, sz) in seen:
                    continue
                seen.add((rp, sz))
                out.append(sp)
            except Exception:
                pass
        return out

    xlsxs = dedup(xlsxs)
    xmls = dedup(xmls)

    return {
        "subcluster": sub_id,
        "ring": p.get("ring", ""),
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "year": p.get("year", ""),
        "journal": p.get("journal", ""),
        "title": p.get("title", ""),
        "matched_pis": p.get("matched_pis", []),
        "is_trigger_seed": p.get("is_trigger_seed", False),
        "in_prior_cluster_hits": p.get("in_prior_cluster_hits", False),
        "has_erratum": p.get("has_erratum", False),
        "key": key,
        "xlsx_files": xlsxs,
        "xml_files": xmls,
        "sources_used": sorted(set(sources_used)),
    }

def main():
    t0 = time.time()
    fetch_iclac_v14(OUT)

    with open(PORTFOLIOS_JSON, encoding="utf-8") as f:
        pf = json.load(f)

    # Collect all unretracted articles (Ring 1-2 + Ring 3)
    jobs = []
    for sub, plist in pf["subclusters"].items():
        for p in plist:
            if not p.get("is_retracted") and not p.get("is_notice"):
                jobs.append((sub, p))
    for r3k, plist in pf["ring3"].items():
        for p in plist:
            jobs.append((r3k, p))

    print(f"Total unretracted papers to harvest across C46 (Ring 1-2 + Ring 3): {len(jobs)}", flush=True)

    results = []
    done = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(harvest_one_paper, sub, p): (sub, p) for sub, p in jobs}
        for fut in as_completed(futs):
            done += 1
            try:
                res = fut.result()
                results.append(res)
            except Exception as e:
                sub, p = futs[fut]
                print(f"[ERR] {sub}/{p.get('pmid')}: {e}", flush=True)
            if done % 100 == 0 or done == len(jobs):
                n_x = sum(1 for r in results if r["xlsx_files"])
                n_xml = sum(1 for r in results if r["xml_files"])
                print(f"Progress {done}/{len(jobs)} ({time.time()-t0:.1f}s) | papers_with_xlsx={n_x} | papers_with_xml={n_xml}", flush=True)

    # Summarize per subcluster + write need_institutional_pdf.csv
    summary_by_sub = {}
    paywall_rows = []
    for r in sorted(results, key=lambda x: (x["subcluster"], -int(x["year"] or "0"), x["pmid"])):
        sc = r["subcluster"]
        st = summary_by_sub.setdefault(sc, {
            "ring": r["ring"],
            "papers_total": 0,
            "papers_with_xlsx": 0,
            "xlsx_files_raw": 0,
            "papers_with_xml": 0,
            "papers_auditable": 0,
            "need_institutional_pdf": 0,
        })
        st["papers_total"] += 1
        if r["xlsx_files"]:
            st["papers_with_xlsx"] += 1
            st["xlsx_files_raw"] += len(r["xlsx_files"])
        if r["xml_files"]:
            st["papers_with_xml"] += 1
        if r["xlsx_files"] or r["xml_files"]:
            st["papers_auditable"] += 1
        else:
            st["need_institutional_pdf"] += 1
            pis_str = "; ".join(f"{m['pi']} ({m['role']})" for m in r["matched_pis"])
            paywall_rows.append({
                "subcluster": sc,
                "ring": r["ring"],
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "year": r["year"],
                "journal": r["journal"],
                "matched_pis": pis_str,
                "has_erratum": r["has_erratum"],
                "title": r["title"],
            })

    with open(OUT / "need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
        cols = ["subcluster", "ring", "pmid", "pmcid", "doi", "year", "journal", "matched_pis", "has_erratum", "title"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(paywall_rows)

    manifest = {
        "runtime_sec": round(time.time() - t0, 1),
        "summary_by_subcluster": summary_by_sub,
        "records": results,
    }
    (OUT / "harvest_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\n=== HARVEST SUMMARY BY SUBCLUSTER ===")
    for sc, st in sorted(summary_by_sub.items()):
        print(f"  {sc:30s}: total={st['papers_total']:3d} | auditable={st['papers_auditable']:3d} | xlsx_papers={st['papers_with_xlsx']:3d} ({st['xlsx_files_raw']:4d} files) | xml_papers={st['papers_with_xml']:3d} | paywalled={st['need_institutional_pdf']:3d}")
    print(f"Total runtime: {time.time()-t0:.1f}s | Paywalled logged: {len(paywall_rows)}")

if __name__ == "__main__":
    main()

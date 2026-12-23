#!/usr/bin/env python3
"""
Step 2 (Cluster C87 — FAST AWS S3 + Nature/Springer ESM + .zip/.rar Unpacker):
  1. Runs exact Retraction Watch SQLite check (74,615 rows) across all 540 C87 papers.
  2. Harvests ALL open Source Data (.xlsx/.xls) + MANDATORY .zip/.rar archive unpacking (zipfile + 7z)
     + JATS XMLs via:
       - AWS S3 pmc-oa-opendata (?list-type=2&prefix={PMCID}.) [XML + .xlsx/.xls/.zip/.rar]
       - Nature Portfolio ESM (static-content.springer.com/esm/... for ALL 10.1038/*)
       - Springer / BMC ESM (10.1186/*, 10.1007/*)
       - EMBO / eLife / PLOS / JCI / Cell / Wiley direct ESM & PMC bin fallback
       - PMC EFetch XML fallback if S3 lacked XML
  3. Generates harvest_manifest.json & need_institutional_pdf.csv cleanly.
"""
import csv
import json
import os
import re
import sqlite3
import subprocess
import tempfile
import time
import urllib.parse
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C87_yuan_guo_fmmu"
HARVEST = OUT / "harvest"
HARVEST.mkdir(parents=True, exist_ok=True)
RW_DB = ROOT / "text_citation" / "data" / "retraction_watch.sqlite"

PORTFOLIOS = json.loads((OUT / "c87_portfolios.json").read_text(encoding="utf-8"))
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"

def make_session():
    s = requests.Session()
    retry = Retry(total=1, connect=1, read=1, backoff_factor=0.25,
                  status_forcelist=[502, 503, 504], respect_retry_after_header=False, raise_on_status=False)
    s.mount("https://", HTTPAdapter(max_retries=retry, pool_connections=20, pool_maxsize=20))
    s.mount("http://", HTTPAdapter(max_retries=retry, pool_connections=20, pool_maxsize=20))
    s.headers.update({"User-Agent": UA})
    return s

def safe_get(sess, url, params=None, timeout=(5, 14), stream=False):
    try:
        r = sess.get(url, params=params, timeout=timeout, allow_redirects=True, stream=stream)
        return r
    except Exception:
        return None

def safe_fname(name, prefix=""):
    base = os.path.basename(urllib.parse.unquote(name.split("?")[0]))
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", base).strip("_")
    if prefix and not base.startswith(prefix):
        base = f"{prefix}_{base}"
    return base[:140] or "file.bin"

def run_rw_check():
    conn = sqlite3.connect(str(RW_DB))
    cur = conn.cursor()
    cur.execute("SELECT original_doi_norm, original_pmid, retraction_nature, retraction_date_iso, reason, title FROM retractions")
    rw_doi, rw_pmid = {}, {}
    n_rows = 0
    for d, p, nat, dt, rsn, ttl in cur.fetchall():
        n_rows += 1
        rec = {"nature": nat or "", "date": dt or "", "reason": rsn or "", "title": ttl or ""}
        if d: rw_doi[d.strip().lower()] = rec
        if p and str(p).strip().isdigit(): rw_pmid[str(p).strip()] = rec
    conn.close()
    rw_hits = []
    for hub, plist in PORTFOLIOS["hubs"].items():
        for p in plist:
            d = (p.get("doi") or "").strip().lower()
            pm = str(p.get("pmid") or "").strip()
            rec = rw_doi.get(d) or rw_pmid.get(pm)
            if rec:
                p["in_retraction_watch"] = True
                p["rw_record"] = rec
                if "retraction" in (rec.get("nature") or "").lower():
                    p["is_retracted"] = True
                rw_hits.append({"hub": hub, "key": p["key"], "doi": d, "pmid": pm, "rw": rec})
            else:
                p["in_retraction_watch"] = False
    for grp, rlist in PORTFOLIOS.get("retractions_detected", {}).items():
        for r in rlist:
            d = (r.get("doi") or "").strip().lower()
            pm = str(r.get("pmid") or "").strip()
            rec = rw_doi.get(d) or rw_pmid.get(pm)
            if rec:
                r["rw"] = rec
    (OUT / "c87_retraction_watch_check.json").write_text(
        json.dumps({"total_rw_records": n_rows, "matches_in_c87_hubs": rw_hits, "pubmed_retractions_enriched": PORTFOLIOS.get("retractions_detected", {})}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"[RW] Indexed {n_rows} Retraction Watch records | Matches in C87 unretracted hubs: {len(rw_hits)}", flush=True)

def unpack_archive(arch_path: Path, out_dir: Path):
    """Unpack .zip or .rar archive and extract ALL .xlsx/.xls spreadsheets (even 1-level nested!)."""
    extracted = []
    low_name = arch_path.name.lower()
    if low_name.endswith(".zip"):
        try:
            with zipfile.ZipFile(arch_path, "r") as zf:
                for info in zf.infolist():
                    if info.is_dir():
                        continue
                    il = info.filename.lower()
                    bn = os.path.basename(il)
                    if "__macosx" in il or bn.startswith("~$") or bn.startswith("."):
                        continue
                    if il.endswith((".xlsx", ".xls")):
                        oname = safe_fname(arch_path.stem + "__" + info.filename.replace("/", "_"))
                        op = out_dir / oname
                        if not op.exists():
                            blob = zf.read(info)
                            if len(blob) > 500:
                                op.write_bytes(blob)
                        if op.exists():
                            extracted.append(str(op))
                    elif il.endswith((".zip", ".rar")):
                        try:
                            with tempfile.TemporaryDirectory() as td:
                                nz = Path(td) / os.path.basename(il)
                                nz.write_bytes(zf.read(info))
                                extracted.extend(unpack_archive(nz, out_dir))
                        except Exception:
                            pass
        except Exception:
            pass
    elif low_name.endswith((".rar", ".7z")):
        try:
            with tempfile.TemporaryDirectory() as td:
                subprocess.run(["7z", "x", "-y", f"-o{td}", str(arch_path)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=25)
                for p in Path(td).rglob("*"):
                    if not p.is_file():
                        continue
                    pl = p.name.lower()
                    if pl.startswith("~$") or pl.startswith(".") or "__macosx" in str(p).lower():
                        continue
                    if pl.endswith((".xlsx", ".xls")):
                        oname = safe_fname(arch_path.stem + "__" + p.name)
                        op = out_dir / oname
                        if not op.exists() and p.stat().st_size > 500:
                            op.write_bytes(p.read_bytes())
                        if op.exists():
                            extracted.append(str(op))
        except Exception:
            pass
    return extracted

def download_file(sess, url, dest: Path, max_mb=45):
    if dest.exists() and dest.stat().st_size > 300:
        return True
    r = safe_get(sess, url, timeout=(5, 18), stream=True)
    if not r or r.status_code != 200:
        return False
    chunks = []
    tot = 0
    lim = max_mb * 1024 * 1024
    try:
        for ch in r.iter_content(chunk_size=65536):
            if not ch:
                continue
            tot += len(ch)
            if tot > lim:
                return False
            chunks.append(ch)
    except Exception:
        return False
    blob = b"".join(chunks)
    if len(blob) < 300:
        return False
    sfx = dest.suffix.lower()
    if sfx in (".xlsx", ".zip") and not blob[:4].startswith(b"PK\x03\x04"):
        return False
    if sfx == ".rar" and not blob[:4].startswith(b"Rar!"):
        return False
    if sfx == ".xml" and (b"<article" not in blob[:4000] and b"<pmc-articleset" not in blob[:4000]):
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(blob)
    return True

def harvest_one(job):
    hub, art = job
    key = art["key"]
    pmcid = (art.get("pmcid") or "").strip().upper()
    doi = (art.get("doi") or "").strip()
    dl = doi.lower()
    pdir = HARVEST / hub / key
    sess = make_session()

    xml_files = []
    xlsx_files = []
    archives_unpacked = []

    # Check any already cached XML on disk
    if pdir.exists():
        for xp in sorted(pdir.glob("*.xml")):
            if xp.stat().st_size > 2000:
                xml_files.append(str(xp))

    # 1. Nature Portfolio ESM (ALL 10.1038/* — direct static-content.springer.com .xlsx/.xls/.zip/.rar!)
    if dl.startswith("10.1038/"):
        slug = doi.split("10.1038/", 1)[1]
        r = safe_get(sess, f"https://www.nature.com/articles/{slug}", timeout=(5, 15))
        if r and r.status_code == 200:
            links = set(re.findall(r'https://(?:static-content\.springer\.com|media\.springernature\.com)/[^"\'\s<>]+\.(?:xlsx|xls|zip|rar)', r.text, re.I))
            for link in sorted(links)[:30]:
                dst = pdir / safe_fname(urllib.parse.urlparse(link).path, prefix="nat")
                if download_file(sess, link, dst):
                    if dst.suffix.lower() in (".zip", ".rar"):
                        ex = unpack_archive(dst, pdir)
                        archives_unpacked.append({"archive": dst.name, "extracted_count": len(ex)})
                        xlsx_files.extend(ex)
                    else:
                        xlsx_files.append(str(dst))

    # 2. Springer / BMC ESM (10.1186/*, 10.1007/*)
    elif dl.startswith(("10.1186/", "10.1007/")):
        r = safe_get(sess, f"https://link.springer.com/article/{doi}", timeout=(5, 15))
        if r and r.status_code == 200:
            links = set(re.findall(r'https://(?:static-content\.springer\.com|media\.springernature\.com)/[^"\'\s<>]+\.(?:xlsx|xls|zip|rar)', r.text, re.I))
            for link in sorted(links)[:25]:
                dst = pdir / safe_fname(urllib.parse.urlparse(link).path, prefix="spr")
                if download_file(sess, link, dst):
                    if dst.suffix.lower() in (".zip", ".rar"):
                        ex = unpack_archive(dst, pdir)
                        archives_unpacked.append({"archive": dst.name, "extracted_count": len(ex)})
                        xlsx_files.extend(ex)
                    else:
                        xlsx_files.append(str(dst))

    # 3. AWS S3 pmc-oa-opendata for ALL PMCIDs (BLAZING FAST! XML + .xlsx/.xls/.zip/.rar!)
    if pmcid:
        s3_r = safe_get(sess, "https://pmc-oa-opendata.s3.amazonaws.com/",
                        params={"list-type": "2", "prefix": f"{pmcid}."}, timeout=(5, 12))
        if s3_r and s3_r.status_code == 200 and "<Key>" in s3_r.text:
            keys = re.findall(r"<Key>([^<]+)</Key>", s3_r.text)
            for k in keys:
                kl = k.lower()
                u = f"https://pmc-oa-opendata.s3.amazonaws.com/{k}"
                if kl.endswith((".xlsx", ".xls", ".zip", ".rar")):
                    dst = pdir / safe_fname(k, prefix="s3")
                    if download_file(sess, u, dst):
                        if dst.suffix.lower() in (".zip", ".rar"):
                            ex = unpack_archive(dst, pdir)
                            archives_unpacked.append({"archive": dst.name, "extracted_count": len(ex)})
                            xlsx_files.extend(ex)
                        else:
                            xlsx_files.append(str(dst))
                elif kl.endswith(".xml") and not xml_files:
                    dst = pdir / safe_fname(k, prefix="s3")
                    if download_file(sess, u, dst):
                        xml_files.append(str(dst))

        # 4. Fallback PMC EFetch XML if S3 lacked XML
        if not xml_files:
            num = pmcid.replace("PMC", "")
            xr = safe_get(sess, "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                          params={"db": "pmc", "id": num}, timeout=(5, 16))
            if xr and xr.status_code == 200 and "<article" in xr.text and "<body" in xr.text:
                pdir.mkdir(parents=True, exist_ok=True)
                xdst = pdir / f"{pmcid}.xml"
                xdst.write_text(xr.text, encoding="utf-8")
                xml_files.append(str(xdst))

        # 5. Parse XML for Cell/Wiley/eLife/PLOS/EMBO/JCI/SciAdv supplementary .xlsx/.xls/.zip/.rar
        if xml_files and not dl.startswith("10.1038/"):
            try:
                xtxt = Path(xml_files[0]).read_text(encoding="utf-8", errors="ignore")
                supp_hrefs = set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip|rar))"', xtxt, re.I))
                num = pmcid.replace("PMC", "")
                for sh in sorted(supp_hrefs)[:20]:
                    fn = safe_fname(sh)
                    if any(fn.lower() in os.path.basename(x).lower() for x in xlsx_files):
                        continue
                    cands = [sh] if sh.startswith("http") else [
                        f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{num}/bin/{sh}",
                        f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{sh}",
                    ]
                    dst = pdir / safe_fname(sh, prefix="pmcbin")
                    for cu in cands:
                        if download_file(sess, cu, dst):
                            if dst.suffix.lower() in (".zip", ".rar"):
                                ex = unpack_archive(dst, pdir)
                                archives_unpacked.append({"archive": dst.name, "extracted_count": len(ex)})
                                xlsx_files.extend(ex)
                            else:
                                xlsx_files.append(str(dst))
                            break
            except Exception:
                pass

    # Collect ALL .xlsx/.xls on disk inside pdir
    if pdir.exists():
        xlsx_files = sorted({str(p) for p in pdir.rglob("*") if p.is_file() and p.suffix.lower() in (".xlsx", ".xls") and not p.name.startswith("~$")})
        xml_files = sorted({str(p) for p in pdir.glob("*.xml") if p.stat().st_size > 2000})

    return {
        "hub": hub,
        "key": key,
        "pmid": art.get("pmid", ""),
        "pmcid": pmcid,
        "doi": doi,
        "year": art.get("year", 0),
        "journal": art.get("journal", ""),
        "title": art.get("title", ""),
        "has_erratum": bool(art.get("has_erratum")),
        "errata": art.get("errata", []),
        "is_retracted": bool(art.get("is_retracted")),
        "in_retraction_watch": bool(art.get("in_retraction_watch")),
        "rw_record": art.get("rw_record"),
        "matched_pis": art.get("matched_pis", []),
        "fmmu_led_stratum": art.get("fmmu_led_stratum", ""),
        "fmmu_hospital_tag": art.get("fmmu_hospital_tag", ""),
        "last_author_name": art.get("last_author_name", ""),
        "is_primary_led": art.get("is_primary_led", False),
        "xml_files": xml_files,
        "xlsx_files": xlsx_files,
        "archives_unpacked": archives_unpacked,
        "auditable": bool(xml_files or xlsx_files),
    }

def main():
    t0 = time.time()
    run_rw_check()

    jobs = []
    for hub, plist in PORTFOLIOS["hubs"].items():
        for a in plist:
            if not a.get("is_retracted"):
                jobs.append((hub, a))

    print(f"\n[HARVEST] Starting FAST AWS S3 + Nature/Springer ESM harvest of {len(jobs)} C87 papers (12 threads, .zip/.rar ON)...", flush=True)
    records = []
    done = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(harvest_one, j): j for j in jobs}
        for fut in as_completed(futs):
            done += 1
            try:
                records.append(fut.result())
            except Exception as e:
                hub, art = futs[fut]
                print(f"  [ERR] {hub}/{art['key']}: {e}", flush=True)
            if done % 60 == 0 or done == len(jobs):
                n_x = sum(1 for r in records if r["xlsx_files"])
                n_xml = sum(1 for r in records if r["xml_files"])
                n_ar = sum(len(r["archives_unpacked"]) for r in records)
                print(f"  Progress {done}/{len(jobs)} ({time.time()-t0:.1f}s) | xlsx_papers={n_x} | xml_papers={n_xml} | archives={n_ar}", flush=True)

    manifest = {"generated_at": time.strftime("%Y-%m-%d %H:%M:%S"), "total_jobs": len(jobs), "records": records}
    (OUT / "harvest_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    paywalled = [r for r in records if not r["auditable"]]
    with (OUT / "need_institutional_pdf.csv").open("w", newline="", encoding="utf-8-sig") as f:
        cols = ["hub", "key", "pmid", "pmcid", "doi", "year", "journal", "title", "matched_pis", "fmmu_led_stratum"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in paywalled:
            w.writerow({
                "hub": r["hub"], "key": r["key"], "pmid": r["pmid"], "pmcid": r["pmcid"],
                "doi": r["doi"], "year": r["year"], "journal": r["journal"], "title": r["title"],
                "matched_pis": "; ".join(f"{m['pi']}({m['role']})" for m in r.get("matched_pis", [])),
                "fmmu_led_stratum": r.get("fmmu_led_stratum", ""),
            })

    print("\n=== STEP 2 HARVEST SUMMARY BY HUB ===", flush=True)
    for hub in PORTFOLIOS["hubs"].keys():
        sub = [r for r in records if r["hub"] == hub]
        n_aud = sum(1 for r in sub if r["auditable"])
        n_xl = sum(1 for r in sub if r["xlsx_files"])
        n_xlf = sum(len(r["xlsx_files"]) for r in sub)
        n_xml = sum(1 for r in sub if r["xml_files"])
        n_ar = sum(len(r["archives_unpacked"]) for r in sub)
        n_pw = sum(1 for r in sub if not r["auditable"])
        extra = ""
        if hub == "C87_B_FMMU_Ring3":
            p_xl = sum(1 for r in sub if r["xlsx_files"] and r["fmmu_led_stratum"] == "FMMU_Primary_Led")
            e_xl = sum(1 for r in sub if r["xlsx_files"] and r["fmmu_led_stratum"] == "External_Led_CoAuthor")
            extra = f" | Primary_xlsx={p_xl}, External_xlsx={e_xl}"
        print(f"  {hub:25s}: tot={len(sub):3d} | aud={n_aud:3d} | xlsx_papers={n_xl:3d} ({n_xlf:4d} files) | xml={n_xml:3d} | zip/rar={n_ar:2d} | paywall={n_pw:3d}{extra}", flush=True)
    print(f"Total elapsed: {time.time()-t0:.1f}s | Paywalled logged: {len(paywalled)}", flush=True)

if __name__ == "__main__":
    main()

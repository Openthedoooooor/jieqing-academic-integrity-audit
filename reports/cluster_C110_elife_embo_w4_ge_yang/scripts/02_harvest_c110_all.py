#!/usr/bin/env python3
"""
02_harvest_c110_all.py
Blazing-fast parallel harvester on R2 for Cluster C110:
- Arm 1A: Wave-4 eLife China-senior -> target n=60 open-Excel papers (AWS S3 + zip/7z/rar unpack + .xls convert)
- Arm 1B: Wave-4 EMBO Press China-senior -> target n=60 open-Excel papers (AWS S3 + Springer Nature 10.1038/s443* open ESM + zip/7z/rar unpack + .xls convert)
- Arm 1C: US/EU Top-6 External Non-Nature Control -> target n=30 (10 JCI + 10 PLOS Biology + 10 eLife/EMBO)
- Arm 2:  4 Ring-1 Hubs (Baoxue Ge, Qifeng Yang, Daifeng Cheng/Yongyue Lu, Bin Li) -> ALL available open-Excel (AWS S3 + Nature open ESM + zip/7z/rar unpack + .xls convert) + OA PMC XMLs for statcheck + need_institutional_pdf.csv!
"""
import os, re, csv, json, time, shutil, zipfile, subprocess, tempfile
import urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import xlrd, openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C110_elife_embo_w4_ge_yang")
META = BASE / "metadata"
RES = BASE / "results"

S3_BASE = "https://pmc-oa-opendata.s3.amazonaws.com"
MAX_XLSX_BYTES = 20 * 1024 * 1024   # 20 MB cap per xlsx/xls
MAX_ARC_BYTES = 18 * 1024 * 1024    # 18 MB cap per zip/rar/7z (skips giant blot/TIFF zips!)
MAX_XLSX_PER_PAPER = 35             # cap per paper cleanly while capturing all main/supp Source Data

def s3_list_keys(pmcid):
    """List all S3 keys for a given PMCID via fast curl with strict hard timeout."""
    url = f"{S3_BASE}/?list-type=2&prefix={pmcid}."
    try:
        r = subprocess.run(
            ["/usr/bin/curl", "-sSL", "--connect-timeout", "8", "--max-time", "15",
             "-A", "AcademicAuditC110/1.0", url],
            capture_output=True, text=True, timeout=20
        )
        if r.returncode != 0 or "<ListBucketResult" not in r.stdout:
            return []
        root = ET.fromstring(r.stdout)
        ns = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
        items = []
        for c in root.findall(".//s3:Contents", ns):
            k = c.findtext("s3:Key", "", ns)
            sz = int(c.findtext("s3:Size", "0", ns) or 0)
            if k:
                items.append((k, sz))
        return items
    except Exception:
        return []

def download_file(url, dest_path, timeout=25):
    """Use curl with strict hard --max-time so slow S3/Nature streams never hang a worker thread!"""
    try:
        r = subprocess.run(
            ["/usr/bin/curl", "-sSL", "--fail", "--connect-timeout", "10", "--max-time", str(timeout),
             "-A", "Mozilla/5.0 (AcademicResearchAudit/1.0)", "-o", str(dest_path), url],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout + 5
        )
        if r.returncode == 0 and dest_path.exists() and dest_path.stat().st_size > 100:
            return True
    except Exception:
        pass
    try:
        dest_path.unlink(missing_ok=True)
    except Exception:
        pass
    return False

def convert_xls_to_xlsx(xls_path):
    """Convert legacy .xls to .xlsx via xlrd -> openpyxl so all modern OOXML/EF engines scan it."""
    out_xlsx = xls_path.with_suffix(".converted.xlsx")
    if out_xlsx.exists() and out_xlsx.stat().st_size > 200:
        return out_xlsx
    try:
        book = xlrd.open_workbook(str(xls_path), formatting_info=False)
        wb = openpyxl.Workbook()
        # remove default sheet
        wb.remove(wb.active)
        for sh in book.sheets():
            safe_name = re.sub(r'[\\/*?:\[\]]', '_', sh.name)[:31] or "Sheet"
            # ensure unique name
            base_sn = safe_name
            idx = 1
            while safe_name in wb.sheetnames:
                safe_name = f"{base_sn[:28]}_{idx}"
                idx += 1
            ws = wb.create_sheet(title=safe_name)
            for r in range(min(sh.nrows, 50000)):
                row_vals = []
                for c in range(min(sh.ncols, 200)):
                    cell = sh.cell(r, c)
                    v = cell.value
                    if cell.ctype == xlrd.XL_CELL_ERROR:
                        v = None
                    row_vals.append(v)
                ws.append(row_vals)
        if wb.sheetnames:
            wb.save(str(out_xlsx))
            return out_xlsx
    except Exception:
        pass
    return None

def unpack_archive_excels(archive_path, out_dir):
    """Mandatory .zip/.rar/.7z unpacking -> extract ALL .xlsx/.xls, discard non-Excel clutter."""
    extracted = []
    stem = re.sub(r'[^A-Za-z0-9_.-]+', '_', archive_path.stem)[:40]
    tmp_dir = Path(tempfile.mkdtemp(prefix="c110_unp_", dir="/tmp"))
    try:
        suf = archive_path.suffix.lower()
        ok = False
        if suf == ".zip":
            try:
                with zipfile.ZipFile(archive_path, "r") as z:
                    for info in z.infolist():
                        if info.is_dir(): continue
                        fn = Path(info.filename).name
                        if fn.startswith("._") or "__MACOSX" in info.filename: continue
                        if Path(fn).suffix.lower() in (".xlsx", ".xls") and info.file_size < MAX_XLSX_BYTES:
                            safe_fn = f"{stem}__{re.sub(r'[^A-Za-z0-9_.-]+', '_', fn)}"
                            target = out_dir / safe_fn
                            with z.open(info) as src, open(target, "wb") as dst:
                                shutil.copyfileobj(src, dst)
                            extracted.append(target)
                            if len(extracted) >= MAX_XLSX_PER_PAPER:
                                break
                ok = True
            except Exception:
                ok = False
        if not ok:
            # Fallback to /usr/bin/7z (handles .rar, .7z, deflate64 .zip!)
            subprocess.run(["/usr/bin/7z", "x", "-y", f"-o{tmp_dir}", str(archive_path)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
            for p in sorted(tmp_dir.rglob("*")):
                if p.is_file() and p.suffix.lower() in (".xlsx", ".xls") and not p.name.startswith("._") and "__MACOSX" not in str(p):
                    if p.stat().st_size < MAX_XLSX_BYTES:
                        safe_fn = f"{stem}__{re.sub(r'[^A-Za-z0-9_.-]+', '_', p.name)}"
                        target = out_dir / safe_fn
                        shutil.copy2(p, target)
                        extracted.append(target)
                        if len(extracted) >= MAX_XLSX_PER_PAPER:
                            break
    except Exception:
        pass
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        # Remove raw archive after extracting Excels to save disk
        try:
            archive_path.unlink(missing_ok=True)
        except Exception:
            pass
    return extracted

def fetch_springer_nature_esm_urls(doi):
    """Fetch open ESM .xlsx/.xls/.zip links from Nature Portfolio / Springer-Nature EMBO (10.1038/*) HTML."""
    if not doi or not doi.startswith("10.1038/"):
        return []
    suffix = doi.split("10.1038/", 1)[1]
    url = f"https://www.nature.com/articles/{suffix}"
    try:
        r = subprocess.run(
            ["/usr/bin/curl", "-sSL", "--connect-timeout", "8", "--max-time", "18",
             "-A", "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", url],
            capture_output=True, text=True, timeout=22
        )
        if r.returncode != 0 or not r.stdout:
            return []
        html_txt = r.stdout
        links = re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|zip)', html_txt, flags=re.I)
        seen = set(); uniq = []
        for l in links:
            if l not in seen:
                seen.add(l); uniq.append(l)
        return uniq
    except Exception:
        return []

def harvest_one_paper(rec, dest_parent, xml_dir=None, allow_nature_esm=False):
    """
    Attempts to harvest open Excel Source Data (.xlsx/.xls + unpacked .zip/.rar/.7z) for one paper.
    Returns dict with harvest status, files list, archive_unpacked count, xls_converted count.
    """
    pmcid = rec.get("pmcid", "")
    pmid = rec.get("pmid", "")
    doi = rec.get("doi", "")
    pid = pmcid if pmcid else f"PMID_{pmid}"
    out_dir = dest_parent / pid

    # Check if already harvested on disk (checkpoint resume!)
    if out_dir.exists():
        existing = [f for f in out_dir.iterdir() if f.is_file() and f.suffix.lower() in (".xlsx", ".xls")]
        if existing:
            return {"paper_id": pid, "pmid": pmid, "pmcid": pmcid, "doi": doi, "status": "HARVESTED_CACHED",
                    "n_files": len(existing), "files": [f.name for f in existing], "has_xml": False, "source": "cache"}

    out_dir.mkdir(parents=True, exist_ok=True)
    harvested = []
    n_archives_unpacked = 0
    n_xls_converted = 0
    has_xml = False
    source = "none"

    # Channel 1: AWS S3 pmc-oa-opendata
    if pmcid:
        keys = s3_list_keys(pmcid)
        # Optional OA XML download for Arm 2 statcheck
        if xml_dir is not None:
            xml_keys = [k for k, sz in keys if k.lower().endswith(".xml") and sz > 1000]
            if xml_keys:
                xml_dest = xml_dir / f"{pmcid}.xml"
                if xml_dest.exists() and xml_dest.stat().st_size > 1000:
                    has_xml = True
                elif download_file(f"{S3_BASE}/{urllib.parse.quote(xml_keys[0])}", xml_dest, timeout=30):
                    has_xml = True

        # Excel files directly on S3
        xl_keys = [(k, sz) for k, sz in keys if Path(k).suffix.lower() in (".xlsx", ".xls") and 100 < sz <= MAX_XLSX_BYTES]
        # Zip / Rar / 7z archives (strictly <= 18 MB, skip obvious raw-image/blot/movie/code zips)
        SKIP_ARC_WORDS = ("raw-image", "blot", "gel", "movie", "video", "code", "script", "fig1-figsupp", "source-code")
        arc_keys = [(k, sz) for k, sz in keys
                    if Path(k).suffix.lower() in (".zip", ".rar", ".7z") and 500 < sz <= MAX_ARC_BYTES
                    and not any(w in k.lower() for w in SKIP_ARC_WORDS)]

        for k, sz in xl_keys[:MAX_XLSX_PER_PAPER]:
            fn = re.sub(r'[^A-Za-z0-9_.-]+', '_', Path(k).name)
            dst = out_dir / fn
            if download_file(f"{S3_BASE}/{urllib.parse.quote(k)}", dst, timeout=22):
                harvested.append(dst)
                source = "s3_direct"

        # Unpack archives: mandatory when no direct xlsx found OR for source-data zips (cap 6 archives per paper!)
        if len(harvested) < MAX_XLSX_PER_PAPER and arc_keys:
            # If we already got direct xlsx, only unpack small (< 5 MB) source-data zips; if 0 direct xlsx, unpack up to 6 zips
            if harvested:
                arc_keys = [(k, sz) for k, sz in arc_keys if sz <= 5 * 1024 * 1024 and any(w in k.lower() for w in ("source", "data", "table", "supp", "sd"))]
            arc_keys.sort(key=lambda x: (0 if any(w in x[0].lower() for w in ["source", "data", "table", "supp", "sd"]) else 1, x[1]))
            for k, sz in arc_keys[:6]:
                if len(harvested) >= MAX_XLSX_PER_PAPER:
                    break
                arc_fn = re.sub(r'[^A-Za-z0-9_.-]+', '_', Path(k).name)
                arc_dst = out_dir / arc_fn
                if download_file(f"{S3_BASE}/{urllib.parse.quote(k)}", arc_dst, timeout=28):
                    ex = unpack_archive_excels(arc_dst, out_dir)
                    if ex:
                        harvested.extend(ex)
                        n_archives_unpacked += 1
                        source = "s3_archive" if source == "none" else source + "+archive"

    # Channel 2: Springer Nature / EMBO (2024+ 10.1038/*) open ESM links
    if not harvested and allow_nature_esm and doi and doi.startswith("10.1038/"):
        esm_urls = fetch_springer_nature_esm_urls(doi)
        for u in esm_urls[:MAX_XLSX_PER_PAPER]:
            fn = re.sub(r'[^A-Za-z0-9_.-]+', '_', Path(urllib.parse.urlparse(u).path).name)
            dst = out_dir / fn
            if fn.lower().endswith((".xlsx", ".xls")):
                if download_file(u, dst, timeout=45):
                    harvested.append(dst)
                    source = "nature_esm"
            elif fn.lower().endswith(".zip"):
                if download_file(u, dst, timeout=60):
                    ex = unpack_archive_excels(dst, out_dir)
                    if ex:
                        harvested.extend(ex)
                        n_archives_unpacked += 1
                        source = "nature_esm_zip"

    # Mandatory legacy .xls -> .xlsx conversion
    final_files = []
    for p in harvested:
        if not p.exists(): continue
        if p.suffix.lower() == ".xls":
            conv = convert_xls_to_xlsx(p)
            if conv:
                n_xls_converted += 1
                final_files.append(conv)
            else:
                final_files.append(p)
        else:
            final_files.append(p)

    # Deduplicate by filename
    uniq_files = sorted({f.name for f in out_dir.iterdir() if f.is_file() and f.suffix.lower() in (".xlsx", ".xls")})
    if not uniq_files:
        shutil.rmtree(out_dir, ignore_errors=True)
        status = "OA_XML_NO_EXCEL" if has_xml else ("PMCID_NO_S3_EXCEL" if pmcid else "PAYWALLED_OR_NO_OPEN_EXCEL")
        return {"paper_id": pid, "pmid": pmid, "pmcid": pmcid, "doi": doi, "status": status,
                "n_files": 0, "files": [], "has_xml": has_xml, "source": source,
                "n_archives_unpacked": 0, "n_xls_converted": 0}

    return {"paper_id": pid, "pmid": pmid, "pmcid": pmcid, "doi": doi, "status": "OPEN_EXCEL_HARVESTED",
            "n_files": len(uniq_files), "files": uniq_files, "has_xml": has_xml, "source": source,
            "n_archives_unpacked": n_archives_unpacked, "n_xls_converted": n_xls_converted}

def harvest_quota(candidates, dest_parent, target_n, label, allow_nature_esm=False, workers=10):
    """Harvest candidates in waves until target_n open-Excel papers are collected."""
    print(f"\n>>> Harvesting {label}: target={target_n} from {len(candidates)} candidates...", flush=True)
    collected = []
    attempted = 0
    batch_sz = max(20, target_n)
    idx = 0
    while len(collected) < target_n and idx < len(candidates):
        need = target_n - len(collected)
        take = min(len(candidates) - idx, min(max(need + 6, 12), 28))
        batch = candidates[idx:idx+take]
        idx += take
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(harvest_one_paper, r, dest_parent, None, allow_nature_esm): r for r in batch}
            for fu in as_completed(futs):
                attempted += 1
                r = futs[fu]
                res = fu.result()
                if res["n_files"] > 0:
                    if len(collected) < target_n:
                        entry = {**res, "journal": r["journal"], "year": r["year"], "title": r["title"],
                                 "last_authors": [a["name"] for a in r["authors"][-3:]],
                                 "last_aff": r["authors"][-1]["affs"][:1] if r["authors"] else [],
                                 "grants": r.get("grants", [])}
                        collected.append(entry)
                    else:
                        # Clean extra directory beyond exact quota target_n so denominators stay razor-sharp!
                        shutil.rmtree(dest_parent / res["paper_id"], ignore_errors=True)
                if attempted % 15 == 0:
                    print(f"  [{label}] live: {len(collected)}/{target_n} harvested (attempted {attempted}/{len(candidates)})", flush=True)
        print(f"  [{label}] batch done: {len(collected)}/{target_n} harvested (attempted {attempted}/{len(candidates)})", flush=True)
    n_wbs = sum(x["n_files"] for x in collected)
    n_arc = sum(x.get("n_archives_unpacked", 0) for x in collected)
    n_xls = sum(x.get("n_xls_converted", 0) for x in collected)
    print(f"  -> {label} DONE: {len(collected)} papers, {n_wbs} workbooks (archives_unpacked={n_arc}, xls_converted={n_xls})", flush=True)
    return collected

# ---------------------------------------------------------
# Execute ARM 1 Harvesting
# ---------------------------------------------------------
arm1_elife_cands = json.loads((META / "arm1_elife_candidates.json").read_text(encoding="utf-8"))
arm1_embo_cands = json.loads((META / "arm1_embo_candidates.json").read_text(encoding="utf-8"))
arm1_ctrl_cands = json.loads((META / "arm1_intl_ctrl_candidates.json").read_text(encoding="utf-8"))

arm1_manifest = {
    "Arm1A_eLife_China": harvest_quota(arm1_elife_cands, BASE / "xlsx_arm1_elife", 60, "Arm1A_eLife_China", allow_nature_esm=False, workers=10),
    "Arm1B_EMBO_China": harvest_quota(arm1_embo_cands, BASE / "xlsx_arm1_embo", 60, "Arm1B_EMBO_China", allow_nature_esm=True, workers=8),
    "Arm1C_IntlCtrl_JCI": harvest_quota(arm1_ctrl_cands["JCI"], BASE / "xlsx_arm1_intl_ctrl" / "JCI", 10, "Arm1C_IntlCtrl_JCI", allow_nature_esm=False, workers=8),
    "Arm1C_IntlCtrl_PLOSB": harvest_quota(arm1_ctrl_cands["PLOS_Biology"], BASE / "xlsx_arm1_intl_ctrl" / "PLOS_Biology", 10, "Arm1C_IntlCtrl_PLOSB", allow_nature_esm=False, workers=8),
    "Arm1C_IntlCtrl_eLife_EMBO": harvest_quota(arm1_ctrl_cands["eLife_EMBO"], BASE / "xlsx_arm1_intl_ctrl" / "eLife_EMBO", 10, "Arm1C_IntlCtrl_eLife_EMBO", allow_nature_esm=True, workers=8),
}
(META / "arm1_harvest_manifest.json").write_text(json.dumps(arm1_manifest, indent=2, ensure_ascii=False), encoding="utf-8")

# ---------------------------------------------------------
# Execute ARM 2 Four-Hub Harvesting + OA XMLs + need_institutional_pdf.csv
# ---------------------------------------------------------
arm2_hubs = json.loads((META / "arm2_hubs_papers.json").read_text(encoding="utf-8"))
arm2_manifest = {}
need_pdf_rows = []

for hub_id, hobj in arm2_hubs.items():
    papers = hobj["papers"]
    print(f"\n>>> Harvesting Arm 2 Hub {hub_id}: {len(papers)} papers...", flush=True)
    h_dest = BASE / "xlsx_arm2_hubs" / hub_id
    h_dest.mkdir(parents=True, exist_ok=True)
    x_dest = BASE / "pmc_xml_arm2" / hub_id
    x_dest.mkdir(parents=True, exist_ok=True)

    results = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(harvest_one_paper, p, h_dest, x_dest, True): p for p in papers}
        for fu in as_completed(futs):
            p = futs[fu]
            res = fu.result()
            rec_out = {
                **res, "hub_id": hub_id, "journal": p["journal"], "year": p["year"], "title": p["title"],
                "is_senior_pos": p["is_senior_pos"], "target_author_pos": p["target_author_pos"],
                "last_authors": [a["name"] for a in p["authors"][-3:]],
                "in_rw": p["in_rw"], "has_errata": len(p["errata"]) > 0, "errata": p["errata"]
            }
            results.append(rec_out)
            if res["n_files"] == 0 and not res["has_xml"]:
                need_pdf_rows.append({
                    "hub_id": hub_id, "pmid": p["pmid"], "pmcid": p["pmcid"], "doi": p["doi"],
                    "year": p["year"], "journal": p["journal"], "is_senior_pos": p["is_senior_pos"],
                    "target_author_pos": p["target_author_pos"], "access_status": res["status"],
                    "has_errata": len(p["errata"]) > 0, "title": p["title"]
                })
    n_xl_p = sum(1 for r in results if r["n_files"] > 0)
    n_wbs = sum(r["n_files"] for r in results)
    n_xml = sum(1 for r in results if r["has_xml"])
    n_arc = sum(r.get("n_archives_unpacked", 0) for r in results)
    n_xls = sum(r.get("n_xls_converted", 0) for r in results)
    print(f"  -> {hub_id} DONE: open_excel_papers={n_xl_p}/{len(papers)}, workbooks={n_wbs}, OA_XMLs={n_xml}, archives_unpacked={n_arc}, xls_converted={n_xls}", flush=True)
    arm2_manifest[hub_id] = results

(META / "arm2_harvest_manifest.json").write_text(json.dumps(arm2_manifest, indent=2, ensure_ascii=False), encoding="utf-8")

# Save need_institutional_pdf.csv
need_pdf_rows.sort(key=lambda x: (x["hub_id"], -int(x["year"] or 0), x["pmid"]))
with open(RES / "need_institutional_pdf.csv", "w", encoding="utf-8-sig", newline="") as f:
    cols = ["hub_id", "pmid", "pmcid", "doi", "year", "journal", "is_senior_pos", "target_author_pos", "access_status", "has_errata", "title"]
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(need_pdf_rows)

print(f"\nALL HARVESTING COMPLETE! need_institutional_pdf.csv rows={len(need_pdf_rows)}", flush=True)

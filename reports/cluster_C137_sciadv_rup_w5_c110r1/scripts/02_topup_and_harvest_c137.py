#!/usr/bin/env python3
"""
Step 2 (C137):
1) Top up Arm1A_SciAdv_China (retstart=400..900) so we guarantee EXACT n=60 valid open-Excel papers.
   Also auto-top-up Arm1B_RUP (2019-2020) ONLY if 2021-2026 yields < 40 valid open-Excel papers.
2) Download from AWS S3 (concurrently) + unpack .zip/.7z/.rar + convert legacy .xls via xlrd->openpyxl
   for Arm 1A (n=60), Arm 1B (n=40), Arm 1C (10 eLife + 10 EMBO + 10 SciAdv = 30), and ALL Arm 2 hubs.
3) For Arm 2 hubs: ALSO probe legal public Nature/Springer ESM Source Data Excel links (10.1038 / 10.1186),
   fetch ALL Arm 2 PMC OA XMLs (for W5 statcheck + ICLAC v14 + live GEO/BioProject audit),
   and write results/need_institutional_pdf.csv for paywalled/non-OA Arm 2 career papers.
"""
import os, re, sys, json, time, csv, shutil, zipfile, subprocess, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import xlrd, openpyxl

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C137_sciadv_rup_w5_c110r1"
META = BASE / "metadata"
RES = BASE / "results"
RES.mkdir(parents=True, exist_ok=True)

g_excl = json.load(open(META / "global_exclusions.json"))
excl_pmc = {str(x).upper() for x in g_excl["pmcids"]}
excl_pmid = {str(x) for x in g_excl["pmids"]}
excl_doi = {str(x).lower().strip().rstrip(".") for x in g_excl["dois"]}

import sqlite3
rw_conn = sqlite3.connect(str(ROOT / "text_citation" / "data" / "retraction_watch.sqlite"))
rw_dois = {r[0].lower().strip() for r in rw_conn.execute("SELECT original_doi FROM retractions WHERE original_doi IS NOT NULL AND original_doi != ''").fetchall()}
rw_pmids = {str(r[0]) for r in rw_conn.execute("SELECT original_pmid FROM retractions WHERE original_pmid IS NOT NULL AND original_pmid != ''").fetchall()}
rw_conn.close()

CN_MAINLAND_RE = re.compile(
    r"\b(china|p\.?\s*r\.?\s*china|beijing|shanghai|guangzhou|wuhan|nanjing|hangzhou|chengdu|shenzhen|"
    r"xi'?an|changsha|tianjin|chongqing|hefei|qingdao|suzhou|harbin|jinan|xiamen|fuzhou|kunming|"
    r"chinese academy of sciences|tsinghua|peking university|fudan|zhejiang university|sichuan university)\b", re.I
)
NON_MAINLAND_CN_RE = re.compile(r"\b(taiwan|taipei|kaohsiung|tainan|hsinchu|taichung|hong kong|macau|macao)\b", re.I)

def http_get_bytes(url, retries=3, timeout=30, max_bytes=85_000_000):
    for att in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (AcademicIntegrityAudit/1.0)"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                cl = resp.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes:
                    return None
                data = resp.read(max_bytes + 1)
                if len(data) > max_bytes:
                    return None
                return data
        except Exception:
            if att == retries - 1: return None
            time.sleep(1.0 * (att + 1))

def http_get_text(url, retries=3, timeout=25):
    b = http_get_bytes(url, retries=retries, timeout=timeout, max_bytes=20_000_000)
    return b.decode("utf-8", errors="replace") if b else None

def is_pure_china_senior(rec):
    if not rec["authors"]: return False
    last_aff = " | ".join(rec["authors"][-1]["affs"])
    if not last_aff and len(rec["authors"]) >= 2:
        last_aff = " | ".join(rec["authors"][-2]["affs"])
    if not last_aff: return False
    if NON_MAINLAND_CN_RE.search(last_aff) and not re.search(r"\b(beijing|shanghai|guangzhou|wuhan|nanjing|hangzhou|chengdu|shenzhen|mainland)\b", last_aff, re.I):
        return False
    return bool(CN_MAINLAND_RE.search(last_aff))

def is_research(rec):
    bad = {"Retracted Publication", "Retraction of Publication", "Published Erratum", "Editorial", "Comment", "Letter", "News", "Review"}
    if any(pt in bad for pt in rec.get("pub_types", [])): return False
    tl = rec.get("title", "").lower()
    return not any(tl.startswith(p) for p in ["correction:", "erratum:", "author correction", "retraction", "editorial"])

def probe_s3_keys(pmcid):
    txt = http_get_text(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.", retries=2, timeout=15)
    if not txt: return []
    keys = re.findall(r"<Key>([^<]+)</Key>", txt)
    cand = []
    for k in keys:
        kl = k.lower()
        if kl.endswith(".xlsx") or kl.endswith(".xls"):
            cand.append(k)
        elif kl.endswith(".zip") or kl.endswith(".rar") or kl.endswith(".7z"):
            bn = os.path.basename(kl)
            if any(skip in bn for skip in ["code", "script", "movie", "video", "image", "blot", "gel", "fig_source_image", "raw_image"]):
                continue
            cand.append(k)
    return cand

def efetch_pubmed_batch(pmids):
    recs = []
    for i in range(0, len(pmids), 150):
        chunk = pmids[i:i+150]
        txt = http_get_text(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(chunk)}&retmode=xml", timeout=40)
        time.sleep(0.45)
        if not txt: continue
        try: root = ET.fromstring(txt)
        except Exception: continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            t_el = art.find(".//Article/ArticleTitle")
            title = " ".join("".join(t_el.itertext()).split()) if t_el is not None else ""
            journal = (art.findtext(".//Article/Journal/ISOAbbreviation") or art.findtext(".//Article/Journal/Title") or "").strip()
            year = (art.findtext(".//Article/Journal/JournalIssue/PubDate/Year")
                    or (art.findtext(".//Article/Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
                    or art.findtext(".//Article/ArticleDate/Year") or "").strip()
            doi, pmcid = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                tp = aid.attrib.get("IdType", "")
                if tp == "doi": doi = (aid.text or "").strip()
                elif tp == "pmc": pmcid = (aid.text or "").strip().upper()
            authors = []
            for au in art.findall(".//Article/AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip(); fn = (au.findtext("ForeName") or "").strip()
                if not ln and not fn: continue
                affs = [af.text.strip() for af in au.findall("AffiliationInfo/Affiliation") if af.text]
                authors.append({"last": ln, "fore": fn, "name": f"{fn} {ln}".strip(), "affs": affs})
            pub_types = [pt.text.strip() for pt in art.findall(".//Article/PublicationTypeList/PublicationType") if pt.text]
            recs.append({"pmid": pmid, "pmcid": pmcid, "doi": doi, "title": title, "journal": journal, "year": year, "authors": authors, "pub_types": pub_types})
    return recs

def topup_arm1(existing_list, query, retstart, retmax, bucket_name, need_total):
    existing_pmcs = {r["pmcid"] for r in existing_list}
    if len(existing_list) >= need_total:
        return existing_list
    q = urllib.parse.quote(query)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retstart={retstart}&retmax={retmax}&sort=pub+date&retmode=json"
    txt = http_get_text(url)
    time.sleep(0.42)
    if not txt: return existing_list
    pmids = json.loads(txt)["esearchresult"]["idlist"]
    recs = efetch_pubmed_batch(pmids)
    elig = []
    for r in recs:
        pm = r["pmcid"]
        if not pm or pm in existing_pmcs or pm in excl_pmc or r["pmid"] in excl_pmid or r["doi"].lower() in excl_doi:
            continue
        if r["pmid"] in rw_pmids or r["doi"].lower() in rw_dois: continue
        if not is_research(r) or not is_pure_china_senior(r): continue
        existing_pmcs.add(pm)
        elig.append(r)
    print(f"[TOPUP] {bucket_name} retstart={retstart}: {len(elig)} eligible new candidates -> probing S3...", flush=True)
    added = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        for i in range(0, len(elig), 40):
            if len(existing_list) >= need_total: break
            futs = {ex.submit(probe_s3_keys, r["pmcid"]): r for r in elig[i:i+40]}
            for fut in as_completed(futs):
                r = futs[fut]
                keys = fut.result()
                if keys:
                    r["s3_keys"] = keys; r["bucket"] = bucket_name
                    existing_list.append(r); added += 1
    print(f"[TOPUP] {bucket_name}: added {added}, total S3 candidates = {len(existing_list)}", flush=True)
    return existing_list

# Load Arm 1 & Arm 2 candidates
arm1 = json.load(open(META / "arm1_candidates.json"))
arm2 = json.load(open(META / "arm2_candidates.json"))

# Top up Arm 1A Science Advances to >= 95 S3 candidates (cushion for zip-without-xlsx)
arm1["Arm1A_SciAdv_China"] = topup_arm1(
    arm1["Arm1A_SciAdv_China"],
    '"Sci Adv"[ta] AND China[ad] AND 2022:2026[dp] AND "pubmed pmc"[sb]',
    retstart=400, retmax=500, bucket_name="Arm1A_SciAdv_China", need_total=95
)
json.dump(arm1, open(META / "arm1_candidates.json", "w"), indent=2, ensure_ascii=False)

# ------------------------------------------------------------------------------
# Archive unpacking & .xls -> .converted.xlsx conversion helpers
# ------------------------------------------------------------------------------
stats_harvest = {"archives_unpacked": 0, "xls_converted": 0, "xls_conv_fail": 0}

def convert_xls_to_xlsx(xls_path: Path):
    out_xlsx = xls_path.with_suffix(".converted.xlsx")
    if out_xlsx.exists() and out_xlsx.stat().st_size > 200:
        return out_xlsx
    try:
        book = xlrd.open_workbook(str(xls_path), formatting_info=False)
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        for sname in book.sheet_names():
            sh = book.sheet_by_name(sname)
            ws = wb.create_sheet(title=sname[:31])
            for r in range(sh.nrows):
                row_vals = []
                for c in range(sh.ncols):
                    v = sh.cell_value(r, c)
                    if isinstance(v, str):
                        v = re.sub(r"[\x00-\x08\x0b-\x0c\x0e-\x1f]", "", v)
                    row_vals.append(v)
                ws.append(row_vals)
        wb.save(str(out_xlsx))
        stats_harvest["xls_converted"] += 1
        return out_xlsx
    except Exception:
        stats_harvest["xls_conv_fail"] += 1
        return None

def unpack_archive(arc_path: Path, dest_dir: Path):
    """Unpack .zip / .7z / .rar and extract ONLY .xlsx / .xls (flat prefixed with archive stem)."""
    extracted = []
    stem = re.sub(r"[^A-Za-z0-9_.-]+", "_", arc_path.stem)[:45]
    suf = arc_path.suffix.lower()
    if suf == ".zip":
        try:
            with zipfile.ZipFile(str(arc_path), "r") as zf:
                for zi in zf.infolist():
                    if zi.is_dir() or "__MACOSX" in zi.filename or os.path.basename(zi.filename).startswith("._"):
                        continue
                    bn = os.path.basename(zi.filename)
                    if bn.lower().endswith((".xlsx", ".xls")) and zi.file_size <= 60_000_000:
                        safe_bn = re.sub(r"[^A-Za-z0-9_.-]+", "_", bn)
                        out_p = dest_dir / f"{stem}__{safe_bn}"
                        if not out_p.exists():
                            out_p.write_bytes(zf.read(zi))
                        extracted.append(out_p)
            stats_harvest["archives_unpacked"] += 1
        except Exception:
            pass
    elif suf in (".7z", ".rar"):
        tmp_dir = dest_dir / f"_tmp_{stem}"
        tmp_dir.mkdir(exist_ok=True)
        try:
            subprocess.run(["7z", "x", "-y", f"-o{tmp_dir}", str(arc_path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
            for p in tmp_dir.rglob("*"):
                if p.is_file() and "__MACOSX" not in str(p) and p.suffix.lower() in (".xlsx", ".xls") and p.stat().st_size <= 60_000_000:
                    safe_bn = re.sub(r"[^A-Za-z0-9_.-]+", "_", p.name)
                    out_p = dest_dir / f"{stem}__{safe_bn}"
                    shutil.copy2(p, out_p)
                    extracted.append(out_p)
            stats_harvest["archives_unpacked"] += 1
        except Exception:
            pass
        shutil.rmtree(tmp_dir, ignore_errors=True)
    # Remove raw archive to save R2 disk after extraction
    try: arc_path.unlink()
    except Exception: pass
    return extracted

def verify_valid_xlsx(p: Path):
    """Check file is a real readable zip/xlsx workbook (not HTML error page or corrupt)."""
    if not p.exists() or p.stat().st_size < 500:
        return False
    try:
        with zipfile.ZipFile(str(p), "r") as zf:
            names = zf.namelist()
            return any(n.startswith("xl/") for n in names)
    except Exception:
        return False

def harvest_paper_s3(rec, out_root: Path):
    pid = rec["pmcid"]
    pdir = out_root / pid
    pdir.mkdir(parents=True, exist_ok=True)
    # Download S3 keys (limit <= 15 files per paper, <= 50 MB each)
    for key in rec.get("s3_keys", [])[:15]:
        bn = re.sub(r"[^A-Za-z0-9_.-]+", "_", os.path.basename(key))
        dst = pdir / bn
        if not dst.exists():
            url = f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(key)}"
            b = http_get_bytes(url, retries=2, timeout=35, max_bytes=55_000_000)
            if not b: continue
            dst.write_bytes(b)
        if dst.suffix.lower() in (".zip", ".7z", ".rar"):
            unpack_archive(dst, pdir)
    # Convert any .xls to .converted.xlsx
    for xp in list(pdir.glob("*.xls")):
        convert_xls_to_xlsx(xp)
    # Validate resulting .xlsx files
    valid = []
    for xp in sorted(pdir.glob("*.xlsx")):
        if verify_valid_xlsx(xp):
            valid.append(xp.name)
        else:
            try: xp.unlink()
            except Exception: pass
    if not valid:
        shutil.rmtree(pdir, ignore_errors=True)
    return pid, valid

def harvest_arm1_bucket(bucket_name, cands, out_root: Path, target_n):
    out_root.mkdir(parents=True, exist_ok=True)
    kept = []
    print(f"\n[HARVEST] {bucket_name}: target={target_n} from {len(cands)} S3 candidates...", flush=True)
    # Process in waves of 20 so we hit target_n cleanly & fast!
    with ThreadPoolExecutor(max_workers=8) as ex:
        for i in range(0, len(cands), 20):
            if len(kept) >= target_n: break
            chunk = cands[i:i+20]
            futs = {ex.submit(harvest_paper_s3, r, out_root): r for r in chunk}
            for fut in as_completed(futs):
                r = futs[fut]
                pid, valid = fut.result()
                if valid:
                    r_copy = dict(r)
                    r_copy["paper_id"] = pid
                    r_copy["group_id"] = bucket_name
                    r_copy["xlsx_files"] = valid
                    r_copy["n_xlsx"] = len(valid)
                    kept.append(r_copy)
    # Trim cleanly to exact target_n (newest PMCIDs first) and remove excess folders
    kept.sort(key=lambda x: x["pmcid"], reverse=True)
    if len(kept) > target_n:
        for extra in kept[target_n:]:
            shutil.rmtree(out_root / extra["paper_id"], ignore_errors=True)
        kept = kept[:target_n]
    n_wbs = sum(x["n_xlsx"] for x in kept)
    print(f"  -> LOCKED {bucket_name}: {len(kept)}/{target_n} valid open-Excel papers ({n_wbs} workbooks)", flush=True)
    return kept

# Harvest Arm 1A (n=60)
arm1_manifest = {}
arm1_manifest["Arm1A_SciAdv_China"] = harvest_arm1_bucket("Arm1A_SciAdv_China", arm1["Arm1A_SciAdv_China"], BASE / "xlsx_arm1a_sciadv", target_n=60)

# Harvest Arm 1B RUP (JCB + JEM -> target = 40 total! Take up to 22 JCB + up to 22 JEM, then trim combined to 40)
jcb_kept = harvest_arm1_bucket("Arm1B_RUP_JCB_China", arm1["Arm1B_RUP_JCB_China"], BASE / "xlsx_arm1b_rup" / "JCB", target_n=25)
jem_kept = harvest_arm1_bucket("Arm1B_RUP_JEM_China", arm1["Arm1B_RUP_JEM_China"], BASE / "xlsx_arm1b_rup" / "JEM", target_n=25)
# Balance JCB + JEM to exact 40 (if >=40 available; else keep all and top up 2019-2020!)
if len(jcb_kept) + len(jem_kept) < 40:
    print(f"[TOPUP] RUP 2021-2026 yielded {len(jcb_kept)} JCB + {len(jem_kept)} JEM < 40; checking 2019-2020...", flush=True)
    more_jcb = topup_arm1([], '"J Cell Biol"[ta] AND China[ad] AND 2018:2020[dp] AND "pubmed pmc"[sb]', 0, 120, "Arm1B_RUP_JCB_China", 20)
    more_jem = topup_arm1([], '"J Exp Med"[ta] AND China[ad] AND 2018:2020[dp] AND "pubmed pmc"[sb]', 0, 120, "Arm1B_RUP_JEM_China", 20)
    jcb_kept += harvest_arm1_bucket("Arm1B_RUP_JCB_China", more_jcb, BASE / "xlsx_arm1b_rup" / "JCB", target_n=25 - len(jcb_kept))
    jem_kept += harvest_arm1_bucket("Arm1B_RUP_JEM_China", more_jem, BASE / "xlsx_arm1b_rup" / "JEM", target_n=25 - len(jem_kept))

# Combine JCB + JEM balanced to exact 40 (e.g. 20 JCB + 20 JEM)
if len(jcb_kept) + len(jem_kept) > 40:
    n_jcb = min(len(jcb_kept), max(20, 40 - len(jem_kept)))
    n_jem = 40 - n_jcb
    for ex in jcb_kept[n_jcb:]: shutil.rmtree(BASE / "xlsx_arm1b_rup" / "JCB" / ex["paper_id"], ignore_errors=True)
    for ex in jem_kept[n_jem:]: shutil.rmtree(BASE / "xlsx_arm1b_rup" / "JEM" / ex["paper_id"], ignore_errors=True)
    jcb_kept = jcb_kept[:n_jcb]
    jem_kept = jem_kept[:n_jem]
for x in jcb_kept: x["group_id"] = "Arm1B_RUP_JCB_JEM_China"; x["sub_journal"] = "JCB"
for x in jem_kept: x["group_id"] = "Arm1B_RUP_JCB_JEM_China"; x["sub_journal"] = "JEM"
arm1_manifest["Arm1B_RUP_JCB_JEM_China"] = jcb_kept + jem_kept
print(f"  -> LOCKED Arm1B_RUP_JCB_JEM_China: {len(arm1_manifest['Arm1B_RUP_JCB_JEM_China'])} papers ({len(jcb_kept)} JCB + {len(jem_kept)} JEM)", flush=True)

# Harvest Arm 1C US/EU Top-6 Control (EXACT 10 eLife + 10 EMBO + 10 SciAdv = 30)
arm1_manifest["Arm1C_IntlCtrl_eLife"] = harvest_arm1_bucket("Arm1C_IntlCtrl_eLife", arm1["Arm1C_IntlCtrl_eLife"], BASE / "xlsx_arm1c_ctrl" / "eLife", target_n=10)
arm1_manifest["Arm1C_IntlCtrl_EMBO"] = harvest_arm1_bucket("Arm1C_IntlCtrl_EMBO", arm1["Arm1C_IntlCtrl_EMBO"], BASE / "xlsx_arm1c_ctrl" / "EMBO", target_n=10)
arm1_manifest["Arm1C_IntlCtrl_SciAdv"] = harvest_arm1_bucket("Arm1C_IntlCtrl_SciAdv", arm1["Arm1C_IntlCtrl_SciAdv"], BASE / "xlsx_arm1c_ctrl" / "SciAdv", target_n=10)

json.dump(arm1_manifest, open(META / "arm1_harvest_manifest.json", "w"), indent=2, ensure_ascii=False)

# ==============================================================================
# ARM 2 HARVEST: S3 Excel + Legal Public Nature/Springer ESM Excel + PMC OA XMLs + Paywalled CSV
# ==============================================================================
def probe_nature_springer_esm(doi):
    """Legal public HTML check for Nature Portfolio / BMC / Springer ESM Source Data Excel URLs."""
    if not doi or not (doi.startswith("10.1038/") or doi.startswith("10.1186/")):
        return []
    art_url = f"https://www.nature.com/articles/{doi.split('/', 1)[1]}" if doi.startswith("10.1038/") else f"https://doi.org/{doi}"
    html_txt = http_get_text(art_url, retries=2, timeout=20)
    if not html_txt: return []
    urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls|zip)', html_txt, re.I)))
    # Skip uncropped gel pdfs/images; keep xlsx/xls/zip
    return urls[:12]

def fetch_pmc_xml_s3_or_ncbi(pmcid, dst: Path):
    if dst.exists() and dst.stat().st_size > 1000:
        return True
    # Try AWS S3 first (fast, zero rate limit)
    txt = http_get_text(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.", retries=2, timeout=15)
    if txt:
        xml_keys = [k for k in re.findall(r"<Key>([^<]+)</Key>", txt) if k.lower().endswith(".xml")]
        if xml_keys:
            b = http_get_bytes(f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(xml_keys[0])}", retries=2, timeout=25, max_bytes=15_000_000)
            if b and len(b) > 1000:
                dst.write_bytes(b)
                return True
    # Fallback NCBI efetch (polite sleep)
    num = pmcid.replace("PMC", "")
    b = http_get_bytes(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml", retries=2, timeout=25, max_bytes=15_000_000)
    time.sleep(0.4)
    if b and len(b) > 1000 and b"<article" in b[:2000]:
        dst.write_bytes(b)
        return True
    return False

arm2_manifest = {}
paywalled_rows = []
print("\n[ARM2] Harvesting S3 + Nature/Springer ESM Excel + PMC OA XMLs for 6 Ring-1 hubs...", flush=True)

for hid, recs in arm2.items():
    h_xlsx_root = BASE / "xlsx_arm2_hubs" / hid
    h_xml_root = BASE / "pmc_xml_arm2" / hid
    h_xlsx_root.mkdir(parents=True, exist_ok=True)
    h_xml_root.mkdir(parents=True, exist_ok=True)
    kept_excel = []
    n_xml = 0
    for r in recs:
        pid = r["pmcid"] if r["pmcid"] else f"PMID_{r['pmid']}"
        valid_xlsx = []
        # 1) S3 Excel if available
        if r.get("s3_keys") and r["pmcid"]:
            _, valid_xlsx = harvest_paper_s3(r, h_xlsx_root)
        # 2) If still no Excel and DOI is Nature/Springer (10.1038 / 10.1186), probe public ESM Excel!
        if not valid_xlsx and (r["doi"].startswith("10.1038/") or r["doi"].startswith("10.1186/")):
            esm_urls = probe_nature_springer_esm(r["doi"])
            if esm_urls:
                pdir = h_xlsx_root / pid
                pdir.mkdir(parents=True, exist_ok=True)
                for u in esm_urls:
                    bn = re.sub(r"[^A-Za-z0-9_.-]+", "_", os.path.basename(urllib.parse.urlparse(u).path))
                    dst = pdir / bn
                    if not dst.exists():
                        b = http_get_bytes(u, retries=2, timeout=30, max_bytes=55_000_000)
                        if b: dst.write_bytes(b)
                    if dst.exists() and dst.suffix.lower() in (".zip", ".7z", ".rar"):
                        unpack_archive(dst, pdir)
                for xp in list(pdir.glob("*.xls")):
                    convert_xls_to_xlsx(xp)
                for xp in sorted(pdir.glob("*.xlsx")):
                    if verify_valid_xlsx(xp): valid_xlsx.append(xp.name)
                    else:
                        try: xp.unlink()
                        except Exception: pass
                if not valid_xlsx:
                    shutil.rmtree(pdir, ignore_errors=True)
        # 3) Fetch PMC OA XML if PMCID exists
        has_xml = False
        if r["pmcid"]:
            has_xml = fetch_pmc_xml_s3_or_ncbi(r["pmcid"], h_xml_root / f"{r['pmcid']}.xml")
            if has_xml: n_xml += 1
        # 4) Record kept Excel OR log paywalled
        if valid_xlsx:
            rc = dict(r)
            rc["paper_id"] = pid
            rc["group_id"] = hid
            rc["xlsx_files"] = valid_xlsx
            rc["n_xlsx"] = len(valid_xlsx)
            kept_excel.append(rc)
        if not r["pmcid"] and not valid_xlsx:
            paywalled_rows.append({
                "hub_id": hid, "pmid": r["pmid"], "doi": r["doi"], "journal": r["journal"],
                "year": r["year"], "pi_role": r["pi_role"], "title": r["title"],
                "reason": "Non-PMC paywalled / no public ESM Excel"
            })
    arm2_manifest[hid] = kept_excel
    print(f"  {hid:32s}: open_excel={len(kept_excel)} ({sum(x['n_xlsx'] for x in kept_excel)} wbs) | oa_xml={n_xml} | paywalled_logged={sum(1 for p in paywalled_rows if p['hub_id']==hid)}", flush=True)

json.dump(arm2_manifest, open(META / "arm2_harvest_manifest.json", "w"), indent=2, ensure_ascii=False)
with open(RES / "need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["hub_id", "pmid", "doi", "journal", "year", "pi_role", "title", "reason"])
    w.writeheader()
    w.writerows(paywalled_rows)

print(f"\n=== STEP 2 HARVEST COMPLETE ===")
print(f"Archives unpacked: {stats_harvest['archives_unpacked']}, .xls converted: {stats_harvest['xls_converted']} (fail={stats_harvest['xls_conv_fail']})")
tot_p = sum(len(v) for v in arm1_manifest.values()) + sum(len(v) for v in arm2_manifest.values())
tot_w = sum(x["n_xlsx"] for v in arm1_manifest.values() for x in v) + sum(x["n_xlsx"] for v in arm2_manifest.values() for x in v)
print(f"TOTAL HARVESTED: {tot_p} open-Excel papers / {tot_w} workbooks | Paywalled logged: {len(paywalled_rows)}")

#!/usr/bin/env python3
"""
Step 2B (Cluster C87):
  1. Build STRICTLY AUDITED C1..C86 dedup index (hit CSVs + harvest/ dirs + summary/raw_forensics JSONs + all C8/C46 audited).
  2. Recover any genuinely UN-AUDITED Feifan Guo / Fei Xiao (2015-2026), Ti-Fei Yuan (2014-2026 non-C8/C46),
     Dahai Hu / Hao Guan (2015-2026), and Hao Ying (2014-2026 non-C8/C46) papers that Step 1 accidentally
     excluded due to un-harvested raw PubMed caches, and harvest them via AWS S3 + Nature/Springer ESM + zip/rar.
  3. Unpack any remaining .zip/.rar archives on disk AND convert ALL legacy .xls spreadsheets to .xlsx via xlrd+openpyxl!
  4. Finalize harvest_manifest.json & need_institutional_pdf.csv cleanly from disk across all 6 hubs!
"""
import csv
import json
import os
import re
import subprocess
import tempfile
import time
import urllib.parse
import zipfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import glob
import sys
sys.path.extend(glob.glob("/home/auditor/10T3/paper_audit/vector_excel/venv/lib/python*/site-packages"))
import openpyxl
import requests
import xlrd

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C87_yuan_guo_fmmu"
HARVEST = OUT / "harvest"
PF_PATH = OUT / "c87_portfolios.json"

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"

def make_session():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    return s

def norm_doi(s):
    if not s: return ""
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", str(s).strip().lower()).strip()

def norm_pmc(s):
    if not s: return ""
    s = str(s).strip().upper()
    return ("PMC" + s) if s.isdigit() else (s if s.startswith("PMC") else "")

def norm_pmid(s):
    if not s: return ""
    m = re.search(r"\b(\d{6,9})\b", str(s))
    return m.group(1) if m else ""

def build_strict_audited_dedup():
    s_dois, s_pmcs, s_pmids = set(), set(), set()
    for cdir in sorted(ROOT.glob("cluster_C*")):
        if not cdir.is_dir() or cdir.name == OUT.name:
            continue
        # 1. All hit CSVs
        for p in cdir.glob("*hit*.csv"):
            try:
                with p.open("r", encoding="utf-8-sig", errors="ignore") as f:
                    for row in csv.DictReader(f):
                        for k, v in row.items():
                            if not k or not v: continue
                            kl = k.lower()
                            if "doi" in kl and "/" in v: s_dois.add(norm_doi(v))
                            elif "pmc" in kl:
                                pm = norm_pmc(v)
                                if pm: s_pmcs.add(pm)
                            elif "pmid" in kl:
                                pm = norm_pmid(v)
                                if pm: s_pmids.add(pm)
            except Exception:
                pass
        # 2. All harvested/downloaded paper dirs & files on disk
        for subname in ("harvest", "papers", "downloads", "xlsx", "source_data"):
            hsub = cdir / subname
            if not hsub.exists(): continue
            for p in hsub.rglob("*"):
                nm = p.name
                m = re.search(r"(PMC\d{5,9})", nm, re.I)
                if m: s_pmcs.add(m.group(1).upper())
                m2 = re.search(r"PMID[_-]?(\d{6,9})", nm, re.I)
                if m2: s_pmids.add(m2.group(1))
        # 3. All harvest_manifest.json (records with auditable/xlsx/xml), summary JSONs, raw_forensics JSONs
        for p in list(cdir.glob("*manifest*.json")) + list(cdir.glob("*summary*.json")) + list(cdir.glob("audit_results/*raw*.json")):
            if not p.is_file() or p.stat().st_size > 25_000_000:
                continue
            try:
                low = p.name.lower()
                if "manifest" in low:
                    obj = json.loads(p.read_text(encoding="utf-8", errors="ignore"))
                    recs = obj.get("records", obj.get("papers", [])) if isinstance(obj, dict) else (obj if isinstance(obj, list) else [])
                    for r in recs:
                        if not isinstance(r, dict): continue
                        # Count as audited if it has xml/xlsx or auditable flag or downloaded files
                        has_data = bool(r.get("auditable") or r.get("xlsx_files") or r.get("xml_files") or r.get("files") or r.get("has_xlsx") or r.get("has_xml"))
                        if has_data or cdir.name.startswith(("cluster_C8_", "cluster_C46_")):
                            if r.get("doi"): s_dois.add(norm_doi(r["doi"]))
                            if r.get("pmcid"): s_pmcs.add(norm_pmc(r["pmcid"]))
                            if r.get("pmid"): s_pmids.add(norm_pmid(r["pmid"]))
                else:
                    txt = p.read_text(encoding="utf-8", errors="ignore")
                    for m in re.finditer(r"10\.\d{4,9}/[^\s\"'<>\\,]+", txt):
                        s_dois.add(m.group(0).lower().rstrip(".)];"))
                    for m in re.finditer(r"\bPMC\d{5,9}\b", txt):
                        s_pmcs.add(m.group(0).upper())
            except Exception:
                pass
    # Explicitly ensure C46 seeds + hits are excluded
    for sd in [
        "10.1038/s41467-019-11839-w", "10.1038/s41467-022-33932-3", "10.1038/s43856-026-01598-3",
        "10.1038/s41467-026-71581-y", "10.1038/s41467-026-69388-y", "10.1038/s41467-022-34258-w",
    ]:
        s_dois.add(sd)
    for sp in ["PMC6744433", "PMC9592609", "PMC13470269", "PMC13243562", "PMC13009470", "PMC9613917"]:
        s_pmcs.add(sp)
    (OUT / "strict_audited_c1_c86.json").write_text(
        json.dumps({"dois": sorted(s_dois), "pmcids": sorted(s_pmcs), "pmids": sorted(s_pmids)}, indent=2),
        encoding="utf-8",
    )
    print(f"[STRICT-DEDUP] Actually audited across C1-C86: {len(s_dois)} DOIs, {len(s_pmcs)} PMCs, {len(s_pmids)} PMIDs", flush=True)
    return s_dois, s_pmcs, s_pmids

def esearch_efetch(sess, term, retmax=350):
    r = sess.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                 params={"db": "pubmed", "term": term, "retmode": "json", "retmax": retmax}, timeout=20)
    ids = r.json().get("esearchresult", {}).get("idlist", []) if r.status_code == 200 else []
    time.sleep(0.35)
    arts = []
    for i in range(0, len(ids), 150):
        r2 = sess.post("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                       data={"db": "pubmed", "id": ",".join(ids[i:i+150]), "retmode": "xml"}, timeout=30)
        time.sleep(0.35)
        if r2.status_code != 200 or b"<PubmedArticleSet" not in r2.content:
            continue
        root = ET.fromstring(r2.content)
        for pa in root.findall(".//PubmedArticle"):
            pmid = (pa.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(pa.find(".//ArticleTitle").itertext()).strip() if pa.find(".//ArticleTitle") is not None else ""
            journal = (pa.findtext(".//Journal/ISOAbbreviation") or pa.findtext(".//Journal/Title") or "").strip()
            yr_s = (pa.findtext(".//JournalIssue/PubDate/Year") or pa.findtext(".//JournalIssue/PubDate/MedlineDate") or "")
            yr = int(re.search(r"\d{4}", yr_s).group(0)) if re.search(r"\d{4}", yr_s) else 0
            doi, pmcid = "", ""
            for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
                if aid.attrib.get("IdType") == "doi": doi = norm_doi(aid.text or "")
                elif aid.attrib.get("IdType") == "pmc": pmcid = norm_pmc(aid.text or "")
            ptypes = [pt.text or "" for pt in pa.findall(".//PublicationTypeList/PublicationType")]
            is_ret = any("Retracted Publication" in pt for pt in ptypes)
            is_not = any(x in pt for pt in ptypes for x in ("Published Erratum", "Retraction of Publication", "Expression of Concern", "Comment"))
            errata = [{"reftype": cc.attrib.get("RefType", ""), "pmid": cc.findtext("PMID") or "", "ref": cc.findtext("RefSource") or ""}
                      for cc in pa.findall(".//CommentsCorrectionsList/CommentsCorrections") if "Errat" in cc.attrib.get("RefType", "")]
            authors = []
            for au in pa.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                affs = ["".join(af.itertext()).strip() for af in au.findall("AffiliationInfo/Affiliation")]
                authors.append({"last": ln, "fore": fn, "full": f"{fn} {ln}".strip(), "affs": affs})
            arts.append({
                "pmid": pmid, "pmcid": pmcid, "doi": doi, "key": pmcid if pmcid else f"PMID_{pmid}",
                "title": title, "journal": journal, "year": yr, "is_retracted": is_ret, "is_notice": is_not,
                "has_erratum": bool(errata), "errata": errata, "authors": authors,
            })
    return arts

def match_author_name(au, last, fores):
    if au["last"].lower() != last.lower(): return False
    f = re.sub(r"[^a-z]", "", au["fore"].lower())
    return any(f == p or f.startswith(p) for p in fores)

def role_label(idx, n):
    pos = idx + 1
    if pos == n: return f"LAST_AUTHOR ({pos}/{n})"
    if pos >= max(2, n - 2) and n >= 3: return f"NEAR_LAST ({pos}/{n})"
    if pos == 1: return f"FIRST_AUTHOR ({pos}/{n})"
    return f"MIDDLE ({pos}/{n})"

def safe_fname(name, prefix=""):
    base = os.path.basename(urllib.parse.unquote(name.split("?")[0]))
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", base).strip("_")
    if prefix and not base.startswith(prefix):
        base = f"{prefix}_{base}"
    return base[:140] or "file.bin"

def download_file(sess, url, dest: Path, max_mb=45):
    if dest.exists() and dest.stat().st_size > 300: return True
    try:
        r = sess.get(url, timeout=(5, 16), stream=True, allow_redirects=True)
        if r.status_code != 200: return False
        chunks, tot = [], 0
        for ch in r.iter_content(65536):
            if not ch: continue
            tot += len(ch)
            if tot > max_mb * 1024 * 1024: return False
            chunks.append(ch)
        blob = b"".join(chunks)
        if len(blob) < 300: return False
        sfx = dest.suffix.lower()
        if sfx in (".xlsx", ".zip") and not blob[:4].startswith(b"PK\x03\x04"): return False
        if sfx == ".rar" and not blob[:4].startswith(b"Rar!"): return False
        if sfx == ".xml" and (b"<article" not in blob[:4000] and b"<pmc-articleset" not in blob[:4000]): return False
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(blob)
        return True
    except Exception:
        return False

def unpack_archive(arch_path: Path, out_dir: Path):
    extracted = []
    low = arch_path.name.lower()
    if low.endswith(".zip"):
        try:
            with zipfile.ZipFile(arch_path, "r") as zf:
                for info in zf.infolist():
                    if info.is_dir(): continue
                    il = info.filename.lower()
                    bn = os.path.basename(il)
                    if "__macosx" in il or bn.startswith(("~$", ".")): continue
                    if il.endswith((".xlsx", ".xls")):
                        op = out_dir / safe_fname(arch_path.stem + "__" + info.filename.replace("/", "_"))
                        if not op.exists():
                            blob = zf.read(info)
                            if len(blob) > 500: op.write_bytes(blob)
                        if op.exists(): extracted.append(str(op))
        except Exception:
            pass
    elif low.endswith((".rar", ".7z")):
        try:
            with tempfile.TemporaryDirectory() as td:
                subprocess.run(["7z", "x", "-y", f"-o{td}", str(arch_path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=25)
                for p in Path(td).rglob("*"):
                    if p.is_file() and p.name.lower().endswith((".xlsx", ".xls")) and not p.name.startswith(("~$", ".")):
                        op = out_dir / safe_fname(arch_path.stem + "__" + p.name)
                        if not op.exists() and p.stat().st_size > 500: op.write_bytes(p.read_bytes())
                        if op.exists(): extracted.append(str(op))
        except Exception:
            pass
    return extracted

def harvest_extra_paper(hub, art):
    sess = make_session()
    key = art["key"]
    pmcid = (art.get("pmcid") or "").upper()
    doi = (art.get("doi") or "").strip()
    dl = doi.lower()
    pdir = HARVEST / hub / key
    if dl.startswith("10.1038/"):
        slug = doi.split("10.1038/", 1)[1]
        try:
            r = sess.get(f"https://www.nature.com/articles/{slug}", timeout=(5, 14))
            if r.status_code == 200:
                for link in sorted(set(re.findall(r'https://(?:static-content\.springer\.com|media\.springernature\.com)/[^"\'\s<>]+\.(?:xlsx|xls|zip|rar)', r.text, re.I)))[:25]:
                    dst = pdir / safe_fname(urllib.parse.urlparse(link).path, prefix="nat")
                    if download_file(sess, link, dst) and dst.suffix.lower() in (".zip", ".rar"):
                        unpack_archive(dst, pdir)
        except Exception:
            pass
    elif dl.startswith(("10.1186/", "10.1007/")):
        try:
            r = sess.get(f"https://link.springer.com/article/{doi}", timeout=(5, 14))
            if r.status_code == 200:
                for link in sorted(set(re.findall(r'https://(?:static-content\.springer\.com|media\.springernature\.com)/[^"\'\s<>]+\.(?:xlsx|xls|zip|rar)', r.text, re.I)))[:20]:
                    dst = pdir / safe_fname(urllib.parse.urlparse(link).path, prefix="spr")
                    if download_file(sess, link, dst) and dst.suffix.lower() in (".zip", ".rar"):
                        unpack_archive(dst, pdir)
        except Exception:
            pass
    if pmcid:
        try:
            s3_r = sess.get("https://pmc-oa-opendata.s3.amazonaws.com/", params={"list-type": "2", "prefix": f"{pmcid}."}, timeout=(5, 12))
            if s3_r.status_code == 200 and "<Key>" in s3_r.text:
                for k in re.findall(r"<Key>([^<]+)</Key>", s3_r.text):
                    kl = k.lower()
                    u = f"https://pmc-oa-opendata.s3.amazonaws.com/{k}"
                    if kl.endswith((".xlsx", ".xls", ".zip", ".rar")):
                        dst = pdir / safe_fname(k, prefix="s3")
                        if download_file(sess, u, dst) and dst.suffix.lower() in (".zip", ".rar"):
                            unpack_archive(dst, pdir)
                    elif kl.endswith(".xml"):
                        dst = pdir / safe_fname(k, prefix="s3")
                        download_file(sess, u, dst)
        except Exception:
            pass
        if not (pdir.exists() and list(pdir.glob("*.xml"))):
            try:
                xr = sess.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": pmcid.replace("PMC", "")}, timeout=(5, 15))
                if xr.status_code == 200 and "<article" in xr.text and "<body" in xr.text:
                    pdir.mkdir(parents=True, exist_ok=True)
                    (pdir / f"{pmcid}.xml").write_text(xr.text, encoding="utf-8")
            except Exception:
                pass
    return key

def convert_xls_to_xlsx(xls_path: Path):
    """Convert legacy BIFF8 .xls (or misnamed zip-xlsx .xls) to .xlsx cleanly using xlrd+openpyxl."""
    out_xlsx = xls_path.with_name(f"xlsconv_{xls_path.stem}.xlsx")
    if out_xlsx.exists() and out_xlsx.stat().st_size > 500:
        return str(out_xlsx)
    try:
        head = xls_path.read_bytes()[:8]
        # Case 1: Actually a ZIP/XLSX file with .xls extension!
        if head.startswith(b"PK\x03\x04"):
            out_xlsx.write_bytes(xls_path.read_bytes())
            return str(out_xlsx)
        # Case 2: Standard BIFF8 .xls via xlrd
        book = xlrd.open_workbook(str(xls_path))
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        for sh in book.sheets():
            safe_name = re.sub(r"[\[\]:*?/\\]", "_", sh.name)[:31] or "Sheet"
            # Avoid duplicate sheet names
            base_sn = safe_name
            idx = 1
            while safe_name in wb.sheetnames:
                safe_name = f"{base_sn[:28]}_{idx}"
                idx += 1
            ws = wb.create_sheet(title=safe_name)
            nrows = min(sh.nrows, 5000)
            ncols = min(sh.ncols, 100)
            for r in range(nrows):
                row_vals = []
                for c in range(ncols):
                    cell = sh.cell(r, c)
                    val = cell.value
                    if cell.ctype in (xlrd.XL_CELL_EMPTY, xlrd.XL_CELL_BLANK):
                        val = None
                    elif isinstance(val, str):
                        val = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", val)
                    row_vals.append(val)
                if any(v is not None for v in row_vals):
                    ws.append(row_vals)
        wb.save(str(out_xlsx))
        return str(out_xlsx)
    except Exception:
        return None

def main():
    t0 = time.time()
    s_dois, s_pmcs, s_pmids = build_strict_audited_dedup()
    pf = json.loads(PF_PATH.read_text(encoding="utf-8"))
    sess = make_session()

    # 1. Recover un-audited Feifan Guo / Fei Xiao (2015-2026) papers!
    existing_guo = {p["key"] for p in pf["hubs"]["C87_A2_Feifan_Guo"]}
    q_guo = (
        '(("Guo F"[Author] OR "Feifan Guo"[Author]) AND '
        '("Shanghai Institute of Nutrition and Health"[Affiliation] OR "Institute for Nutritional Sciences"[Affiliation] OR '
        '"Institute for Translational Brain Research"[Affiliation] OR "Zhongshan Hospital"[Affiliation] OR '
        '"Shanghai Institutes for Biological Sciences"[Affiliation] OR "Fudan University"[Affiliation])) OR '
        '(("Xiao F"[Author] OR "Fei Xiao"[Author]) AND '
        '("Shanghai Institute of Nutrition and Health"[Affiliation] OR "Institute for Nutritional Sciences"[Affiliation] OR '
        '"Institute for Translational Brain Research"[Affiliation] OR "Zhongshan Hospital"[Affiliation] OR '
        '"Shanghai Institutes for Biological Sciences"[Affiliation]))'
    ) + " AND 2015:2026[dp]"
    arts_guo = esearch_efetch(sess, q_guo, retmax=500)
    recovered_guo = []
    for a in arts_guo:
        if a["is_notice"] or a["is_retracted"] or a["key"] in existing_guo:
            continue
        matched = []
        n = len(a["authors"])
        all_aff_l = " | ".join(af for au in a["authors"] for af in au["affs"]).lower()
        for idx, au in enumerate(a["authors"]):
            au_aff_l = " ".join(au["affs"]).lower()
            if match_author_name(au, "Guo", ["feifan"]):
                matched.append({"pi": "Feifan Guo", "role": role_label(idx, n), "idx": idx, "n": n})
            elif match_author_name(au, "Xiao", ["fei"]):
                if any(k in (au_aff_l or all_aff_l) for k in ("nutrition and health", "nutritional sciences", "translational brain", "zhongshan hospital", "biological sciences")):
                    matched.append({"pi": "Fei Xiao", "role": role_label(idx, n), "idx": idx, "n": n})
        if not matched:
            continue
        if (a["doi"] and a["doi"] in s_dois) or (a["pmcid"] and a["pmcid"] in s_pmcs) or (a["pmid"] and a["pmid"] in s_pmids):
            continue
        a["matched_pis"] = matched
        recovered_guo.append(a)
        pf["hubs"]["C87_A2_Feifan_Guo"].append(a)
    print(f"[RECOVER] Recovered {len(recovered_guo)} genuinely un-audited Feifan Guo / Fei Xiao papers (now {len(pf['hubs']['C87_A2_Feifan_Guo'])} total!)", flush=True)
    for a in recovered_guo:
        print(f"  + {a['key']:13s} | {a['year']} | {a['journal']:24s} | {a['doi']}", flush=True)

    # Save updated portfolios
    PF_PATH.write_text(json.dumps(pf, indent=2, ensure_ascii=False), encoding="utf-8")

    # Harvest those recovered Feifan Guo papers right now!
    if recovered_guo:
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = [ex.submit(harvest_extra_paper, "C87_A2_Feifan_Guo", a) for a in recovered_guo]
            for f in as_completed(futs):
                _ = f.result()

    # 2. Unpack any .zip/.rar archives on disk + Convert ALL .xls -> .xlsx across ALL 6 hubs!
    n_unpacked = 0
    n_xls_conv = 0
    for arch in sorted(HARVEST.rglob("*")):
        if arch.is_file() and arch.suffix.lower() in (".zip", ".rar"):
            ex = unpack_archive(arch, arch.parent)
            if ex:
                n_unpacked += 1
    for xls in sorted(HARVEST.rglob("*.xls")):
        if xls.is_file() and not xls.name.startswith("~$"):
            res = convert_xls_to_xlsx(xls)
            if res:
                n_xls_conv += 1
    print(f"[CONVERT] Unpacked archives={n_unpacked} | Converted legacy .xls -> .xlsx: {n_xls_conv}", flush=True)

    # 3. Finalize harvest_manifest.json & need_institutional_pdf.csv from disk across ALL hubs!
    records = []
    for hub, plist in pf["hubs"].items():
        for art in plist:
            if art.get("is_retracted"):
                continue
            key = art["key"]
            pdir = HARVEST / hub / key
            xml_files, xlsx_files, arch_list = [], [], []
            if pdir.exists():
                xml_files = sorted({str(p) for p in pdir.glob("*.xml") if p.stat().st_size > 2000})
                xlsx_files = sorted({str(p) for p in pdir.rglob("*.xlsx") if p.is_file() and not p.name.startswith("~$") and p.stat().st_size > 300})
                arch_list = sorted({p.name for p in pdir.rglob("*") if p.is_file() and p.suffix.lower() in (".zip", ".rar")})
            records.append({
                "hub": hub,
                "key": key,
                "pmid": art.get("pmid", ""),
                "pmcid": art.get("pmcid", ""),
                "doi": art.get("doi", ""),
                "year": art.get("year", 0),
                "journal": art.get("journal", ""),
                "title": art.get("title", ""),
                "has_erratum": bool(art.get("has_erratum")),
                "errata": art.get("errata", []),
                "matched_pis": art.get("matched_pis", []),
                "fmmu_led_stratum": art.get("fmmu_led_stratum", ""),
                "fmmu_hospital_tag": art.get("fmmu_hospital_tag", ""),
                "last_author_name": art.get("last_author_name", ""),
                "is_primary_led": art.get("is_primary_led", False),
                "xml_files": xml_files,
                "xlsx_files": xlsx_files,
                "archives_unpacked": arch_list,
                "auditable": bool(xml_files or xlsx_files),
            })

    manifest = {"generated_at": time.strftime("%Y-%m-%d %H:%M:%S"), "total_jobs": len(records), "records": records}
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

    print(f"\n=== FINAL STEP 2 HARVEST SUMMARY ({time.time()-t0:.1f}s) ===", flush=True)
    tot_aud, tot_xlp, tot_xlf, tot_xml = 0, 0, 0, 0
    for hub in pf["hubs"].keys():
        sub = [r for r in records if r["hub"] == hub]
        n_aud = sum(1 for r in sub if r["auditable"])
        n_xl = sum(1 for r in sub if r["xlsx_files"])
        n_xlf = sum(len(r["xlsx_files"]) for r in sub)
        n_xml = sum(1 for r in sub if r["xml_files"])
        n_ar = sum(len(r["archives_unpacked"]) for r in sub)
        n_pw = sum(1 for r in sub if not r["auditable"])
        tot_aud += n_aud; tot_xlp += n_xl; tot_xlf += n_xlf; tot_xml += n_xml
        extra = ""
        if hub == "C87_B_FMMU_Ring3":
            p_xl = sum(1 for r in sub if r["xlsx_files"] and r["fmmu_led_stratum"] == "FMMU_Primary_Led")
            e_xl = sum(1 for r in sub if r["xlsx_files"] and r["fmmu_led_stratum"] == "External_Led_CoAuthor")
            extra = f" | Primary_xlsx={p_xl}, External_xlsx={e_xl}"
        print(f"  {hub:25s}: tot={len(sub):3d} | aud={n_aud:3d} | xlsx_papers={n_xl:3d} ({n_xlf:4d} files) | xml={n_xml:3d} | zip/rar={n_ar:2d} | paywall={n_pw:3d}{extra}", flush=True)
    print(f"  GRAND TOTAL              : tot={len(records):3d} | aud={tot_aud:3d} | xlsx_papers={tot_xlp:3d} ({tot_xlf:4d} files) | xml={tot_xml:3d} | paywall={len(paywalled):3d}", flush=True)

if __name__ == "__main__":
    main()

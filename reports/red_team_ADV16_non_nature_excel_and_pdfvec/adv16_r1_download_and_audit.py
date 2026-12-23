#!/usr/bin/env python3
"""ADV-16 Step 2: Re-download raw Source Data Excel/ZIP/PDF files on R1 and extract OOXML/header/formula forensics."""
import json, os, re, shutil, subprocess, tarfile, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
import xml.etree.ElementTree as ET

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
os.makedirs(RAW, exist_ok=True)
BIB = json.load(open(os.path.join(BASE, "adv16_bib_lock.json"), encoding="utf-8"))
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}

MAGIC_ZIP = b"PK\x03\x04"
MAGIC_OLE = b"\xd0\xcf\x11\xe0"
MAGIC_PDF = b"%PDF-"

def download_file(url, dest, timeout=40):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
    with open(dest, "wb") as f:
        f.write(data)
    return len(data), data[:8]

def inspect_xlsx_ooxml(path):
    """Exact raw OOXML formula counts (workbook total vs per-sheet) + core.xml + comments."""
    res = {
        "file": os.path.basename(path),
        "size": os.path.getsize(path),
        "is_valid_zip": False,
        "workbook_total_formulas": 0,
        "sheets": [],
        "comments_count": 0,
        "comments_sample": [],
        "creator": "",
        "lastModifiedBy": "",
        "created": "",
        "modified": "",
    }
    try:
        with zipfile.ZipFile(path, "r") as z:
            res["is_valid_zip"] = True
            names = z.namelist()
            # core.xml
            if "docProps/core.xml" in names:
                try:
                    cxml = z.read("docProps/core.xml").decode("utf-8", errors="ignore")
                    for tag in ("creator", "lastModifiedBy", "created", "modified"):
                        m = re.search(rf"<[^:>]*:?{tag}[^>]*>(.*?)</", cxml, re.S)
                        if m:
                            res[tag] = m.group(1).strip()[:100]
                except Exception:
                    pass
            # comments
            for n in names:
                if "comments" in n.lower() and n.endswith(".xml"):
                    try:
                        txt = z.read(n).decode("utf-8", errors="ignore")
                        ts = re.findall(r"<t[^>]*>(.*?)</t>", txt, re.S)
                        clean = [re.sub(r"<[^>]+>", "", x).strip() for x in ts if x.strip()]
                        res["comments_count"] += len(clean)
                        res["comments_sample"].extend(clean[:5])
                    except Exception:
                        pass
            # workbook sheet names
            sheet_names = {}
            if "xl/workbook.xml" in names:
                wb_xml = z.read("xl/workbook.xml").decode("utf-8", errors="ignore")
                rels = {}
                if "xl/_rels/workbook.xml.rels" in names:
                    rel_xml = z.read("xl/_rels/workbook.xml.rels").decode("utf-8", errors="ignore")
                    for m in re.finditer(r'Id="([^"]+)"[^>]*Target="([^"]+)"', rel_xml):
                        rels[m.group(1)] = m.group(2).lstrip("/")
                    for m in re.finditer(r'Target="([^"]+)"[^>]*Id="([^"]+)"', rel_xml):
                        rels[m.group(2)] = m.group(1).lstrip("/")
                for m in re.finditer(r'<sheet\s+[^>]*name="([^"]+)"[^>]*r:id="([^"]+)"', wb_xml):
                    tgt = rels.get(m.group(2), "")
                    if tgt and not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    sheet_names[tgt] = m.group(1)
            # per-sheet <f> count + sample formulas
            tot_f = 0
            for n in sorted(names):
                if re.match(r"^xl/worksheets/sheet\d+\.xml$", n):
                    sxml = z.read(n).decode("utf-8", errors="ignore")
                    f_matches = re.findall(r"<f(?:\s[^>]*)?>([^<]*)</f>", sxml)
                    f_self = len(re.findall(r"<f(?:\s[^>]*)?/>", sxml))
                    fcnt = len(f_matches) + f_self
                    tot_f += fcnt
                    res["sheets"].append({
                        "xml": n,
                        "name": sheet_names.get(n, os.path.basename(n)),
                        "formulas": fcnt,
                        "sample_formulas": [x for x in f_matches if x.strip()][:5],
                    })
            res["workbook_total_formulas"] = tot_f
    except Exception as e:
        res["error"] = str(e)[:120]
    return res

def fetch_supp_for_paper(rec):
    idx = rec["idx"]
    doi = rec["doi"]
    pmcid = rec.get("api_pmcid") or rec.get("ledger_pmcid") or ""
    pdir = os.path.join(RAW, f"{idx:02d}_{re.sub(r'[^a-zA-Z0-9._-]+', '_', doi)[:50]}")
    os.makedirs(pdir, exist_ok=True)
    info = {"idx": idx, "doi": doi, "pmcid": pmcid, "downloaded_files": [], "xlsx_audits": [], "pdf_files": [], "errors": []}

    # Check if already downloaded on R1 in prior audit directories to avoid redundant bandwidth
    # 1. Try EuropePMC supplementaryFiles zip if PMCID exists
    supp_zip = os.path.join(pdir, f"{pmcid}_supp.zip") if pmcid else ""
    if pmcid and not (os.path.exists(supp_zip) and os.path.getsize(supp_zip) > 1000):
        # First try PMC OA tar/zip links if available
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
        try:
            sz, head = download_file(url, supp_zip, timeout=45)
            if head[:4] == MAGIC_ZIP and sz > 500:
                info["downloaded_files"].append({"src": "epmc_supp", "file": os.path.basename(supp_zip), "size": sz})
                # Unpack zip
                try:
                    with zipfile.ZipFile(supp_zip, "r") as z:
                        z.extractall(pdir)
                except Exception as e:
                    info["errors"].append(f"unzip_epmc: {str(e)[:80]}")
            else:
                os.remove(supp_zip)
                info["errors"].append(f"epmc_supp_not_zip: sz={sz} head={head[:8]!r}")
        except Exception as e:
            info["errors"].append(f"epmc_supp_err: {str(e)[:80]}")
            if os.path.exists(supp_zip):
                os.remove(supp_zip)

    # 2. If PDF-Vector stratum, also grab PDF from PMC OA or Springer Nature
    if rec.get("stratum") == "PDF-Vector":
        pdf_dest = os.path.join(pdir, f"{pmcid or idx}.pdf")
        if not os.path.exists(pdf_dest):
            oa_links = (rec.get("epmc") or {}).get("pmc_oa_links") or []
            got_pdf = False
            for lnk in oa_links:
                if lnk.lower().endswith(".pdf"):
                    http_lnk = lnk.replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")
                    try:
                        sz, head = download_file(http_lnk, pdf_dest, timeout=45)
                        if head[:5] == MAGIC_PDF:
                            info["downloaded_files"].append({"src": "pmc_oa_pdf", "file": os.path.basename(pdf_dest), "size": sz})
                            got_pdf = True
                            break
                    except Exception:
                        pass
            if not got_pdf and doi.startswith("10.1038/"):
                nat_pdf = f"https://www.nature.com/articles/{doi.split('/',1)[1]}.pdf"
                try:
                    sz, head = download_file(nat_pdf, pdf_dest, timeout=45)
                    if head[:5] == MAGIC_PDF:
                        info["downloaded_files"].append({"src": "nature_pdf", "file": os.path.basename(pdf_dest), "size": sz})
                except Exception as e:
                    info["errors"].append(f"nat_pdf: {str(e)[:80]}")

    # 3. Also unpack any nested .zip inside pdir
    for root, _, files in os.walk(pdir):
        for fn in list(files):
            fp = os.path.join(root, fn)
            if fn.lower().endswith(".zip") and fn != os.path.basename(supp_zip):
                sub = os.path.join(root, "unpacked_" + fn[:-4])
                if not os.path.exists(sub):
                    try:
                        with zipfile.ZipFile(fp, "r") as z:
                            z.extractall(sub)
                    except Exception:
                        pass

    # 4. Audit all .xlsx and list .xls / .pdf
    for root, _, files in os.walk(pdir):
        for fn in sorted(files):
            fp = os.path.join(root, fn)
            low = fn.lower()
            if low.endswith(".xlsx") and not fn.startswith("~$"):
                info["xlsx_audits"].append(inspect_xlsx_ooxml(fp))
            elif low.endswith(".xls"):
                info["xlsx_audits"].append({"file": fn, "size": os.path.getsize(fp), "legacy_xls": True})
            elif low.endswith(".pdf"):
                info["pdf_files"].append({"file": fn, "size": os.path.getsize(fp), "path": fp})
    info["pdir"] = pdir
    return info

results = []
with ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(fetch_supp_for_paper, r) for r in BIB]
    for fut in as_completed(futs):
        r = fut.result()
        results.append(r)
        nx = len(r["xlsx_audits"])
        npdf = len(r["pdf_files"])
        print(f"[{r['idx']:2d}] {r['doi']:30s} | pmc={r['pmcid']:11s} | xlsx={nx:2d} | pdf={npdf:2d} | errs={len(r['errors'])}", flush=True)

results.sort(key=lambda x: x["idx"])
out_p = os.path.join(BASE, "adv16_raw_inventory.json")
with open(out_p, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print(f"\nSaved raw inventory for {len(results)} papers to {out_p}")

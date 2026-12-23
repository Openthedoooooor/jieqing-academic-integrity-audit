#!/usr/bin/env python3
"""ADV-16 Step 2b: Download raw Source Data Excel/ZIP files directly via PMC OAI/HTML/CDN + publisher OA + resolve [33] correction & [38] real PMID."""
import json, os, re, time, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
BIB = json.load(open(os.path.join(BASE, "adv16_bib_lock.json"), encoding="utf-8"))
FULL_ROWS = json.load(open(os.path.join(BASE, "adv16_full_verified_rows.json"), encoding="utf-8"))
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

MAGIC_ZIP = b"PK\x03\x04"
MAGIC_OLE = b"\xd0\xcf\x11\xe0"

def http_get(url, timeout=35, binary=False):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        return data if binary else data.decode("utf-8", errors="ignore")

def valid_office(head):
    return head[:4] == MAGIC_ZIP or head[:4] == MAGIC_OLE

def save_if_valid(url, dest):
    try:
        data = http_get(url, timeout=40, binary=True)
        if len(data) > 500 and (valid_office(data[:8]) or dest.lower().endswith(".zip") and data[:4] == MAGIC_ZIP or dest.lower().endswith(".pdf") and data[:5] == b"%PDF-"):
            with open(dest, "wb") as f:
                f.write(data)
            return len(data)
    except Exception:
        pass
    return 0

def get_pmc_supp_filenames(pmcid):
    """Extract supplementary filenames from PMC JATS XML (efetch db=pmc) — ultra reliable, no scraping."""
    if not pmcid:
        return []
    num = re.sub(r"\D", "", pmcid)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml"
    try:
        xml_txt = http_get(url, timeout=30)
        # save xml for statcheck/caption inspection too
        xdir = os.path.join(BASE, "pmc_xml")
        os.makedirs(xdir, exist_ok=True)
        with open(os.path.join(xdir, f"{pmcid}.xml"), "w", encoding="utf-8") as f:
            f.write(xml_txt)
        hrefs = re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip|csv))"', xml_txt, re.I)
        # dedup preserving order
        seen, out = set(), []
        for h in hrefs:
            h = h.strip()
            if h and h not in seen:
                seen.add(h)
                out.append(h)
        return out
    except Exception:
        return []

def inspect_xlsx_ooxml(path):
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
    }
    try:
        with zipfile.ZipFile(path, "r") as z:
            res["is_valid_zip"] = True
            names = z.namelist()
            if "docProps/core.xml" in names:
                cxml = z.read("docProps/core.xml").decode("utf-8", errors="ignore")
                for tag in ("creator", "lastModifiedBy"):
                    m = re.search(rf"<[^:>]*:?{tag}[^>]*>(.*?)</", cxml, re.S)
                    if m:
                        res[tag] = m.group(1).strip()[:100]
            for n in names:
                if "comments" in n.lower() and n.endswith(".xml"):
                    txt = z.read(n).decode("utf-8", errors="ignore")
                    ts = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<t[^>]*>(.*?)</t>", txt, re.S) if x.strip()]
                    res["comments_count"] += len(ts)
                    res["comments_sample"].extend(ts[:3])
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
            tot_f = 0
            for n in sorted(names):
                if re.match(r"^xl/worksheets/sheet\d+\.xml$", n):
                    sxml = z.read(n).decode("utf-8", errors="ignore")
                    f_matches = re.findall(r"<f(?:\s[^>]*)?>([^<]*)</f>", sxml)
                    f_self = len(re.findall(r"<f(?:\s[^>]*)?/>", sxml))
                    fcnt = len(f_matches) + f_self
                    tot_f += fcnt
                    res["sheets"].append({"name": sheet_names.get(n, os.path.basename(n)), "formulas": fcnt})
            res["workbook_total_formulas"] = tot_f
    except Exception as e:
        res["error"] = str(e)[:100]
    return res

def fetch_one(rec):
    idx = rec["idx"]
    doi = rec["doi"]
    pmcid = rec.get("api_pmcid") or rec.get("ledger_pmcid") or ""
    # Skip XML download for wrong PMCID [38]
    if idx == 38:
        pmcid = ""
    pdir = os.path.join(RAW, f"{idx:02d}_{re.sub(r'[^a-zA-Z0-9._-]+', '_', doi)[:50]}")
    os.makedirs(pdir, exist_ok=True)
    supp_names = get_pmc_supp_filenames(pmcid)
    downloaded = []
    # Try PMC CDN & PMC bin endpoints for each spreadsheet/zip
    for fn in supp_names:
        # prioritize xlsx/xls/zip
        dest = os.path.join(pdir, os.path.basename(fn))
        if os.path.exists(dest) and os.path.getsize(dest) > 500:
            continue
        pmc_num = re.sub(r"\D", "", pmcid)
        urls = [
            f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{fn}",
            f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{fn}",
        ]
        # Publisher direct URLs for Springer/EMBO/PLOS/eLife
        if "10.1038/" in doi or "10.1186/" in doi:
            m = re.match(r"(\d+)_(\d+)_(\d+)_MOESM\d+_ESM", fn)
            if m:
                urls.insert(0, f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{fn}")
        if doi.startswith("10.1371/"):
            urls.insert(0, f"https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/{fn}")
            urls.insert(1, f"https://journals.plos.org/plospathogens/article/file?type=supplementary&id=10.1371/{fn}")
            urls.insert(2, f"https://journals.plos.org/plosgenetics/article/file?type=supplementary&id=10.1371/{fn}")
            urls.insert(3, f"https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/{fn}")
        if doi.startswith("10.7554/elife."):
            art_id = doi.split("elife.")[1]
            urls.insert(0, f"https://cdn.elifesciences.org/articles/{art_id}/{fn}")
        for u in urls:
            sz = save_if_valid(u, dest)
            if sz > 0:
                downloaded.append({"file": os.path.basename(fn), "size": sz, "url": u[:80]})
                break

    # Unpack any nested zip inside pdir
    for root, _, files in os.walk(pdir):
        for fn in list(files):
            fp = os.path.join(root, fn)
            if fn.lower().endswith(".zip"):
                sub = os.path.join(root, "unpacked_" + fn[:-4])
                if not os.path.exists(sub):
                    try:
                        with zipfile.ZipFile(fp, "r") as z:
                            z.extractall(sub)
                    except Exception:
                        pass

    xlsx_audits = []
    for root, _, files in os.walk(pdir):
        for fn in sorted(files):
            fp = os.path.join(root, fn)
            if fn.lower().endswith(".xlsx") and not fn.startswith("~$"):
                xlsx_audits.append(inspect_xlsx_ooxml(fp))
            elif fn.lower().endswith(".xls"):
                xlsx_audits.append({"file": fn, "size": os.path.getsize(fp), "legacy_xls": True})
    return {
        "idx": idx,
        "doi": doi,
        "pmcid": pmcid,
        "supp_names_in_xml": supp_names,
        "downloaded_count": len(downloaded),
        "xlsx_count": len(xlsx_audits),
        "xlsx_audits": xlsx_audits,
        "pdir": pdir,
    }

# Run with gentle concurrency for NCBI eutils
results = []
with ThreadPoolExecutor(max_workers=4) as ex:
    futs = [ex.submit(fetch_one, r) for r in BIB]
    for fut in as_completed(futs):
        r = fut.result()
        results.append(r)
        print(f"[{r['idx']:2d}] {r['doi']:28s} | xml_supp={len(r['supp_names_in_xml']):2d} | dl={r['downloaded_count']:2d} | xlsx={r['xlsx_count']:2d}", flush=True)

results.sort(key=lambda x: x["idx"])
out_p = os.path.join(BASE, "adv16_pmc_supp_inventory.json")
with open(out_p, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

# Also fetch [33] correction notice text (PMID 42962043) & check [38] real PMID by DOI
extra = {}
try:
    x = http_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42962043&retmode=xml")
    extra["33_correction_pubmed_xml"] = x[:4000]
except Exception as e:
    extra["33_err"] = str(e)
try:
    j = json.loads(http_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=10.1016%2Fj.apsb.2023.05.017%5BDOI%5D&retmode=json"))
    extra["38_real_pmid_search"] = j.get("esearchresult", {})
except Exception as e:
    extra["38_err"] = str(e)
with open(os.path.join(BASE, "adv16_extra_checks.json"), "w", encoding="utf-8") as f:
    json.dump(extra, f, ensure_ascii=False, indent=2)
print("DONE adv16_r1_fetch_pmc.py")

#!/usr/bin/env python3
"""ADV-16 Step 2c: Download missing raw Source Data Excel/ZIP files directly via:
1. PMC OA FTP tar.gz (oa.fcgi) -> extracts ONLY xlsx/xls/zip/csv files!
2. Publisher direct URLs (PLOS, eLife, Springer/EMBO/BMC, JCI/JCI Insight, Science.org)
3. Check ~/audit_* caches on R1 (saves bandwidth!).
"""
import io, json, os, re, tarfile, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
BIB = json.load(open(os.path.join(BASE, "adv16_bib_lock.json"), encoding="utf-8"))
INV_PATH = os.path.join(BASE, "adv16_pmc_supp_inventory.json")
INV = json.load(open(INV_PATH, encoding="utf-8")) if os.path.exists(INV_PATH) else []
INV_MAP = {r["idx"]: r for r in INV}
XML_DIR = os.path.join(BASE, "pmc_xml")
os.makedirs(XML_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

MAGIC_ZIP = b"PK\x03\x04"
MAGIC_OLE = b"\xd0\xcf\x11\xe0"

def http_get(url, timeout=40):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def valid_office(head):
    return head[:4] == MAGIC_ZIP or head[:4] == MAGIC_OLE

def save_if_valid(url, dest, timeout=40):
    try:
        data = http_get(url, timeout=timeout)
        if len(data) > 500 and (valid_office(data[:8]) or (dest.lower().endswith(".zip") and data[:4] == MAGIC_ZIP)):
            with open(dest, "wb") as f:
                f.write(data)
            return len(data)
    except Exception:
        pass
    return 0

def extract_from_oa_tar(pmcid, pdir):
    if not pmcid:
        return []
    saved = []
    try:
        oa_xml = http_get(f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}", timeout=20).decode("utf-8", errors="ignore")
        m = re.search(r'format="tgz"[^>]*href="([^"]+)"', oa_xml)
        if not m:
            m = re.search(r'href="([^"]+\.tar\.gz)"', oa_xml)
        if not m:
            return []
        url = m.group(1).replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")
        data = http_get(url, timeout=90)
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
            for member in tf.getmembers():
                low = member.name.lower()
                if member.isfile() and low.endswith((".xlsx", ".xls", ".zip", ".csv")):
                    fn = os.path.basename(member.name)
                    dest = os.path.join(pdir, fn)
                    fobj = tf.extractfile(member)
                    if fobj:
                        blob = fobj.read()
                        if len(blob) > 300:
                            with open(dest, "wb") as out:
                                out.write(blob)
                            saved.append(fn)
    except Exception as e:
        pass
    return saved

def fetch_missing(rec):
    idx = rec["idx"]
    doi = rec["doi"]
    pmcid = rec.get("api_pmcid") or rec.get("ledger_pmcid") or ""
    inv = INV_MAP.get(idx, {})
    pdir = inv.get("pdir") or os.path.join(RAW, f"{idx:02d}_{re.sub(r'[^a-zA-Z0-9._-]+', '_', doi)[:50]}")
    os.makedirs(pdir, exist_ok=True)
    existing = [f for f in os.listdir(pdir) if f.lower().endswith((".xlsx", ".xls", ".zip")) and not f.startswith("~$")]
    if existing:
        return {"idx": idx, "doi": doi, "status": "already_have", "files": existing}

    supp_names = inv.get("supp_names_in_xml", [])
    if not supp_names and pmcid:
        xp = os.path.join(XML_DIR, f"{pmcid}.xml")
        if os.path.exists(xp):
            xtxt = open(xp, encoding="utf-8", errors="ignore").read()
            supp_names = sorted(set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip|csv))"', xtxt, re.I)))
    saved = []

    # 1. Try PMC OA FTP tar.gz (SUPER reliable for PLOS, eLife, EMBO, JCI, Cell Press, BMC, ACS!)
    if pmcid and idx != 38:
        saved.extend(extract_from_oa_tar(pmcid, pdir))
        if saved:
            return {"idx": idx, "doi": doi, "status": "pmc_oa_tgz", "files": saved}

    # 2. Try publisher-direct URLs if tar.gz didn't have it
    for fn in supp_names:
        dest = os.path.join(pdir, os.path.basename(fn))
        if os.path.exists(dest) and os.path.getsize(dest) > 500:
            saved.append(os.path.basename(fn))
            continue
        urls = []
        if doi.startswith("10.1371/"):
            for jj in ("plosbiology", "plospathogens", "plosgenetics", "plosone"):
                urls.append(f"https://journals.plos.org/{jj}/article/file?id=10.1371/{fn}&type=supplementary")
                urls.append(f"https://journals.plos.org/{jj}/article/file?id=info:doi/10.1371/{fn}&type=supplementary")
        elif doi.startswith("10.7554/elife."):
            aid = doi.split("elife.")[1]
            urls.append(f"https://cdn.elifesciences.org/articles/{aid}/{fn}")
        elif doi.startswith("10.1172/"):
            # JCI / JCI Insight: scrape article page for cloudfront link if needed
            m_id = re.search(r"(\d+)$", doi)
            if m_id:
                jid = m_id.group(1)
                base_j = "https://insight.jci.org" if "insight" in doi else "https://www.jci.org"
                urls.append(f"{base_j}/articles/view/{jid}/files/{fn}")
        elif "10.1038/" in doi or "10.1186/" in doi:
            urls.append(f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{fn}")
        elif doi.startswith("10.1126/sciadv."):
            urls.append(f"https://www.science.org/doi/suppl/{doi}/suppl_file/{fn}")
        for u in urls:
            if save_if_valid(u, dest, timeout=35) > 0:
                saved.append(os.path.basename(fn))
                break

    # 3. For JCI, scrape article HTML for dm5migu4zj3pb.cloudfront.net links if still empty
    if not saved and doi.startswith("10.1172/"):
        m_id = re.search(r"(\d+)$", doi)
        if m_id:
            jid = m_id.group(1)
            base_j = "https://insight.jci.org" if "insight" in doi else "https://www.jci.org"
            try:
                html = http_get(f"{base_j}/articles/view/{jid}", timeout=25).decode("utf-8", errors="ignore")
                cf_links = sorted(set(re.findall(r'https://dm5migu4zj3pb\.cloudfront\.net/manuscripts/[^"\'\s>]+\.(?:xlsx|xls|zip)', html, re.I)))
                for u in cf_links:
                    fn = os.path.basename(u)
                    dest = os.path.join(pdir, fn)
                    if save_if_valid(u, dest, timeout=45) > 0:
                        saved.append(fn)
            except Exception:
                pass

    # Unpack any nested zip
    for fn in list(os.listdir(pdir)):
        if fn.lower().endswith(".zip"):
            fp = os.path.join(pdir, fn)
            sub = os.path.join(pdir, "unpacked_" + fn[:-4])
            if not os.path.exists(sub):
                try:
                    with zipfile.ZipFile(fp, "r") as z:
                        z.extractall(sub)
                except Exception:
                    pass

    return {"idx": idx, "doi": doi, "status": "pub_direct" if saved else "MISSING", "files": saved}

# Skip [1] PDF-only and [39] Neuron (statcheck-only, no open Excel Source Data)
targets = [r for r in BIB if r["idx"] not in (1, 39)]
out = []
with ThreadPoolExecutor(max_workers=5) as ex:
    futs = [ex.submit(fetch_missing, r) for r in targets]
    for fut in as_completed(futs):
        r = fut.result()
        out.append(r)
        print(f"[{r['idx']:2d}] {r['doi']:30s} | {r['status']:13s} | files={len(r['files'])} {r['files'][:2]}", flush=True)

out.sort(key=lambda x: x["idx"])
with open(os.path.join(BASE, "adv16_fetch_pass2.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
got = sum(1 for x in out if x["files"])
print(f"\nDONE pass2: {got}/{len(out)} papers have raw Excel/ZIP files")

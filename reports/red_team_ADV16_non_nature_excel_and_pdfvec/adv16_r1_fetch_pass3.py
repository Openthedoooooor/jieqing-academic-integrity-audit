#!/usr/bin/env python3
"""ADV-16 Step 2d: Verbose download of remaining papers via:
1. PMC OA FTP tar.gz (debugged)
2. Direct JCI / PLOS / eLife / EMBO(10.15252) / SciAdv / Elsevier / ACS URLs
3. Exact check of existing R1 ~/audit_* directories for already-fetched raw artifacts (only symlinking/copying exact filename matches).
"""
import io, json, os, re, shutil, tarfile, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
BIB = json.load(open(os.path.join(BASE, "adv16_bib_lock.json"), encoding="utf-8"))
XML_DIR = os.path.join(BASE, "pmc_xml")
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}

# First build an index of any xlsx/xls/zip already residing in ~/audit_* or ~/adv* (excluding adv16)
cache_by_name = {}
home = os.path.expanduser("~")
for top in os.listdir(home):
    if top.startswith("adv16"):
        continue
    if not (top.startswith("audit_") or top.startswith("adv") or top.startswith("sweep_") or top.startswith("cluster_")):
        continue
    tpath = os.path.join(home, top)
    if not os.path.isdir(tpath):
        continue
    for root, _, files in os.walk(tpath):
        for fn in files:
            low = fn.lower()
            if low.endswith((".xlsx", ".xls", ".zip")) and not fn.startswith("._") and not fn.startswith("~$"):
                cache_by_name.setdefault(low, []).append(os.path.join(root, fn))

print(f"Indexed {len(cache_by_name)} unique cached filenames on R1", flush=True)

# Also download missing PMC XMLs
def ensure_xml(pmcid):
    if not pmcid:
        return ""
    xp = os.path.join(XML_DIR, f"{pmcid}.xml")
    if os.path.exists(xp) and os.path.getsize(xp) > 500:
        return open(xp, encoding="utf-8", errors="ignore").read()
    try:
        pmc_num = re.sub(r"\D", "", pmcid)
        req = urllib.request.Request(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_num}&retmode=xml", headers=HEADERS)
        txt = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="ignore")
        if len(txt) > 500:
            open(xp, "w", encoding="utf-8").write(txt)
        return txt
    except Exception:
        return ""

def try_url(url, dest, timeout=35):
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = r.read()
            if len(data) > 500 and (data[:4] == b"PK\x03\x04" or data[:4] == b"\xd0\xcf\x11\xe0"):
                with open(dest, "wb") as f:
                    f.write(data)
                return len(data), "OK"
            return 0, f"bad_magic:{data[:10]!r}:sz={len(data)}"
    except Exception as e:
        return 0, str(e)[:60]

def get_one(rec):
    idx = rec["idx"]
    doi = rec["doi"]
    pmcid = rec.get("api_pmcid") or rec.get("ledger_pmcid") or ""
    if idx == 38:
        pmcid = "PMC10466008"
    if idx in (1, 39):
        return {"idx": idx, "doi": doi, "status": "SKIP_NON_EXCEL", "files": []}
    pdir = os.path.join(RAW, f"{idx:02d}_{re.sub(r'[^a-zA-Z0-9._-]+', '_', doi)[:50]}")
    os.makedirs(pdir, exist_ok=True)
    have = [f for f in os.listdir(pdir) if f.lower().endswith((".xlsx", ".xls", ".zip")) and not f.startswith("._")]
    if have:
        return {"idx": idx, "doi": doi, "status": "ALREADY_HAVE", "files": have}

    xtxt = ensure_xml(pmcid)
    supp_names = sorted(set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', xtxt, re.I)))
    saved = []
    notes = []

    # 1. Exact cache hit on R1 first
    for fn in supp_names:
        low = os.path.basename(fn).lower()
        if low in cache_by_name:
            src = cache_by_name[low][0]
            dest = os.path.join(pdir, os.path.basename(fn))
            if not os.path.exists(dest):
                shutil.copy2(src, dest)
            saved.append(os.path.basename(fn))
    if saved:
        return {"idx": idx, "doi": doi, "status": "R1_CACHE_EXACT", "files": saved}

    # 2. Publisher direct URLs (PLOS, eLife, EMBO, JCI, SciAdv, Elsevier)
    for fn in supp_names:
        bn = os.path.basename(fn)
        dest = os.path.join(pdir, bn)
        urls = []
        if doi.startswith("10.1371/"):
            p = "plosbiology" if "pbio" in doi else "plospathogens" if "ppat" in doi else "plosgenetics" if "pgen" in doi else "plosone"
            urls = [
                f"https://journals.plos.org/{p}/article/file?id=10.1371/{bn}&type=supplementary",
                f"https://journals.plos.org/{p}/article/file?id=info:doi/10.1371/{bn}&type=supplementary",
            ]
        elif doi.startswith("10.7554/elife."):
            aid = doi.split("elife.")[1]
            urls = [f"https://cdn.elifesciences.org/articles/{aid}/{bn}"]
        elif doi.startswith("10.15252/"):
            # EMBO Press moved to Springer Nature static-content!
            urls = [
                f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{bn}",
                f"https://www.embopress.org/action/downloadSupplement?doi={urllib.parse.quote(doi, safe='')}&file={bn}",
            ]
        elif "10.1038/" in doi or "10.1186/" in doi:
            urls = [f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{bn}"]
        elif doi.startswith("10.1016/"):
            # Check ars.els-cdn.com from XML? Usually via PMC OA FTP tar.gz
            pass
        elif doi.startswith("10.1126/sciadv."):
            urls = [f"https://www.science.org/doi/suppl/{doi}/suppl_file/{bn}"]
        for u in urls:
            sz, msg = try_url(u, dest)
            if sz > 0:
                saved.append(bn)
                break
            else:
                notes.append(f"{bn}:{msg}")

    # 3. For JCI/JCI Insight, fetch article page and extract cloudfront direct URLs
    if not saved and doi.startswith("10.1172/"):
        m_id = re.search(r"(\d+)$", doi)
        if m_id:
            jid = m_id.group(1)
            base_j = "https://insight.jci.org" if "insight" in doi else "https://www.jci.org"
            try:
                req = urllib.request.Request(f"{base_j}/articles/view/{jid}", headers=HEADERS)
                html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="ignore")
                cf = sorted(set(re.findall(r'https://dm5migu4zj3pb\.cloudfront\.net/manuscripts/[^"\'\s>]+\.(?:xlsx|xls|zip)', html, re.I)))
                notes.append(f"jci_cf_found={len(cf)}")
                for u in cf:
                    bn = os.path.basename(u)
                    sz, msg = try_url(u, os.path.join(pdir, bn))
                    if sz > 0:
                        saved.append(bn)
                    else:
                        notes.append(f"{bn}:{msg}")
            except Exception as e:
                notes.append(f"jci_html:{str(e)[:50]}")

    # 4. Unpack any zips
    for fn in list(os.listdir(pdir)):
        if fn.lower().endswith(".zip"):
            sub = os.path.join(pdir, "unpacked_" + fn[:-4])
            if not os.path.exists(sub):
                try:
                    with zipfile.ZipFile(os.path.join(pdir, fn), "r") as z:
                        z.extractall(sub)
                except Exception:
                    pass

    return {
        "idx": idx, "doi": doi, "pmcid": pmcid,
        "status": "DOWNLOADED" if saved else "MISSING",
        "files": saved, "xml_supp": supp_names, "notes": notes[:4],
    }

out = []
with ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(get_one, r) for r in BIB]
    for fut in as_completed(futs):
        r = fut.result()
        out.append(r)
        print(f"[{r['idx']:2d}] {r['doi']:30s} | {r['status']:14s} | files={len(r['files'])} {r.get('notes','')[:2]}", flush=True)

out.sort(key=lambda x: x["idx"])
with open(os.path.join(BASE, "adv16_fetch_pass3.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
got = sum(1 for x in out if x["files"] or x["status"] == "SKIP_NON_EXCEL")
print(f"\nDONE pass3: {got}/42 ready (40 Excel target papers -> {sum(1 for x in out if x['files'])}/40 have raw Excel/ZIP)")

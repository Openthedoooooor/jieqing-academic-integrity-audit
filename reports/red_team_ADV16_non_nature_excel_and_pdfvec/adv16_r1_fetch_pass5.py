#!/usr/bin/env python3
"""ADV-16 Step 2f: Download PLOS (strip .xlsx from id=info:doi/...), legacy EMBO (scrape link.springer.com static-content), and JCI (relative links)."""
import json, os, re, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
XML_DIR = os.path.join(BASE, "pmc_xml")
BIB = json.load(open(os.path.join(BASE, "adv16_bib_lock.json"), encoding="utf-8"))
H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}

def get_bytes(url, timeout=35):
    req = urllib.request.Request(url, headers=H)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def save_valid(url, dest, timeout=40):
    try:
        d = get_bytes(url, timeout=timeout)
        if len(d) > 500 and (d[:4] == b"PK\x03\x04" or d[:4] == b"\xd0\xcf\x11\xe0"):
            open(dest, "wb").write(d)
            return len(d)
    except Exception:
        pass
    return 0

def xml_supp(pmcid):
    xp = os.path.join(XML_DIR, f"{pmcid}.xml")
    if os.path.exists(xp):
        return sorted(set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', open(xp, encoding="utf-8", errors="ignore").read(), re.I)))
    return []

def fetch_one(rec):
    idx = rec["idx"]
    doi = rec["doi"]
    pmcid = rec.get("api_pmcid") or rec.get("ledger_pmcid") or ""
    pdir = os.path.join(RAW, f"{idx:02d}_{re.sub(r'[^a-zA-Z0-9._-]+', '_', doi)[:50]}")
    os.makedirs(pdir, exist_ok=True)
    have = [f for f in os.listdir(pdir) if f.lower().endswith((".xlsx", ".xls", ".zip")) and not f.startswith("._")]
    if have:
        return {"idx": idx, "doi": doi, "status": "ALREADY_HAVE", "files": have}

    supp = xml_supp(pmcid)
    saved = []

    # 1. PLOS: MUST strip .xlsx/.xls/.zip from id=info:doi/10.1371/journal.{base}
    if doi.startswith("10.1371/"):
        p = "plosbiology" if "pbio" in doi else "plospathogens" if "ppat" in doi else "plosgenetics" if "pgen" in doi else "plosone"
        for fn in supp:
            bn = os.path.basename(fn)
            stem = re.sub(r"\.(xlsx|xls|zip)$", "", bn, flags=re.I)
            jstem = stem if stem.startswith("journal.") else "journal." + stem
            dest = os.path.join(pdir, bn)
            u = f"https://journals.plos.org/{p}/article/file?type=supplementary&id=info:doi/10.1371/{jstem}"
            if save_valid(u, dest, timeout=45) > 0:
                saved.append(bn)

    # 2. Legacy EMBO (10.15252) -> embopress.org redirects to link.springer.com with exact static-content ESM links!
    elif doi.startswith("10.15252/"):
        try:
            html = get_bytes(f"https://www.embopress.org/doi/{doi}", timeout=30).decode("utf-8", errors="ignore")
            links = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s>]+\.(?:xlsx|xls|zip)', html, re.I)))
            for u in links[:12]:
                bn = os.path.basename(urllib.parse.urlparse(u).path)
                dest = os.path.join(pdir, bn)
                if save_valid(u, dest, timeout=45) > 0:
                    saved.append(bn)
        except Exception:
            pass

    # 3. JCI / JCI Insight -> scrape relative file links from /articles/view/{id}
    elif doi.startswith("10.1172/"):
        m_id = re.search(r"(\d+)$", doi)
        if m_id:
            jid = m_id.group(1)
            base_j = "https://insight.jci.org" if "insight" in doi else "https://www.jci.org"
            try:
                html = get_bytes(f"{base_j}/articles/view/{jid}", timeout=30).decode("utf-8", errors="ignore")
                # Check for /sd/ or /files/ or jci-xxx.xlsx or supporting data
                rels = sorted(set(re.findall(r'href="([^"]*(?:files|sd\d*|source|s\d+\.xlsx|s\d+\.xls|s\d+\.zip)[^"]*)"', html, re.I)))
                for rl in rels:
                    if any(ext in rl.lower() for ext in (".xlsx", ".xls", ".zip", "/sd/", "sd_data", "supplement")):
                        u = urllib.parse.urljoin(base_j, rl)
                        if u.endswith((".xlsx", ".xls", ".zip")) or "files" in u or "/sd/" in u:
                            bn = os.path.basename(urllib.parse.urlparse(u).path) or f"jci_{jid}.xlsx"
                            if not re.search(r"\.(xlsx|xls|zip)$", bn, re.I):
                                bn += ".xlsx"
                            if save_valid(u, os.path.join(pdir, bn), timeout=40) > 0:
                                saved.append(bn)
            except Exception:
                pass
            # Also try direct /articles/view/{jid}/sd/1 and parse exact download link inside it
            if not saved:
                for fn in supp:
                    bn = os.path.basename(fn)
                    for u in (
                        f"{base_j}/articles/view/{jid}/files/{bn}",
                        f"https://www.jci.org/articles/view/{jid}/files/{bn}",
                        f"https://insight.jci.org/articles/view/{jid}/files/{bn}",
                    ):
                        if save_valid(u, os.path.join(pdir, bn), timeout=35) > 0:
                            saved.append(bn)
                            break

    # Unpack zips
    for fn in list(os.listdir(pdir)):
        if fn.lower().endswith(".zip"):
            sub = os.path.join(pdir, "unpacked_" + fn[:-4])
            if not os.path.exists(sub):
                try:
                    with zipfile.ZipFile(os.path.join(pdir, fn), "r") as z:
                        z.extractall(sub)
                except Exception:
                    pass

    return {"idx": idx, "doi": doi, "status": "OK" if saved else "STILL_MISSING", "files": saved[:5]}

targets = [r for r in BIB if r["doi"].startswith(("10.1371/", "10.15252/", "10.1172/"))]
out = []
with ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(fetch_one, r) for r in targets]
    for fut in as_completed(futs):
        r = fut.result()
        out.append(r)
        print(f"[{r['idx']:2d}] {r['doi']:30s} | {r['status']:13s} | files={len(r['files'])} {r['files'][:2]}", flush=True)

print(f"\nDONE pass5: {sum(1 for x in out if x['files'])}/{len(out)} PLOS/EMBO/JCI have raw Excel/ZIP!")

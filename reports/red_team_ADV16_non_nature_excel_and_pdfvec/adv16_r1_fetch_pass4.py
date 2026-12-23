#!/usr/bin/env python3
"""ADV-16 Step 2e: Exact publisher-pattern download for PLOS, eLife, JCI, SciAdv, EMBO(10.15252), ACS, plus PMC XML-derived EuropePMC/PMC S3 links."""
import json, os, re, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
XML_DIR = os.path.join(BASE, "pmc_xml")
BIB = json.load(open(os.path.join(BASE, "adv16_bib_lock.json"), encoding="utf-8"))
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}

def http_bytes(url, timeout=35):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def save_valid(url, dest, timeout=35):
    try:
        data = http_bytes(url, timeout=timeout)
        if len(data) > 500 and (data[:4] == b"PK\x03\x04" or data[:4] == b"\xd0\xcf\x11\xe0"):
            with open(dest, "wb") as f:
                f.write(data)
            return len(data)
    except Exception:
        pass
    return 0

def get_xml_supp(pmcid):
    xp = os.path.join(XML_DIR, f"{pmcid}.xml")
    if os.path.exists(xp):
        txt = open(xp, encoding="utf-8", errors="ignore").read()
        return sorted(set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', txt, re.I)))
    return []

def fetch_paper(rec):
    idx = rec["idx"]
    doi = rec["doi"]
    pmcid = rec.get("api_pmcid") or rec.get("ledger_pmcid") or ""
    if idx in (1, 39):
        return {"idx": idx, "doi": doi, "status": "SKIP", "files": []}
    pdir = os.path.join(RAW, f"{idx:02d}_{re.sub(r'[^a-zA-Z0-9._-]+', '_', doi)[:50]}")
    os.makedirs(pdir, exist_ok=True)
    have = [f for f in os.listdir(pdir) if f.lower().endswith((".xlsx", ".xls", ".zip")) and not f.startswith("._")]
    if have and idx not in (37, 38, 40):  # re-verify generic mmc2.xlsx cache later
        return {"idx": idx, "doi": doi, "status": "ALREADY_HAVE", "files": have}

    supp = get_xml_supp(pmcid)
    saved = list(have)

    # --- PLOS: journals.plos.org/{j}/article/file?id=info:doi/10.1371/journal.{bn}&type=supplementary ---
    if doi.startswith("10.1371/"):
        p = "plosbiology" if "pbio" in doi else "plospathogens" if "ppat" in doi else "plosgenetics" if "pgen" in doi else "plosone"
        for fn in supp:
            bn = os.path.basename(fn)
            jbn = bn if bn.startswith("journal.") else "journal." + bn
            dest = os.path.join(pdir, bn)
            if os.path.exists(dest):
                continue
            for u in (
                f"https://journals.plos.org/{p}/article/file?id=info:doi/10.1371/{jbn}&type=supplementary",
                f"https://journals.plos.org/{p}/article/file?id=10.1371/{jbn}&type=supplementary",
                f"https://journals.plos.org/{p}/article/file?type=supplementary&id=10.1371/{jbn}",
            ):
                if save_valid(u, dest) > 0:
                    saved.append(bn)
                    break

    # --- eLife: scrape elifesciences.org/articles/{id} for exact cdn.elifesciences.org/articles/{id}/... links ---
    elif doi.startswith("10.7554/elife."):
        aid = doi.split("elife.")[1]
        try:
            html = http_bytes(f"https://elifesciences.org/articles/{aid}", timeout=25).decode("utf-8", errors="ignore")
            links = sorted(set(re.findall(r'https://cdn\.elifesciences\.org/articles/' + re.escape(aid) + r'/[^"\'\s>]+\.(?:xlsx|xls|zip)', html, re.I)))
            # Fallback: try -v1 / -v2 / -v3 on XML supp names
            if not links:
                for fn in supp:
                    bn = os.path.basename(fn)
                    base, ext = os.path.splitext(bn)
                    for ver in ("-v1", "-v2", "-v3", ""):
                        links.append(f"https://cdn.elifesciences.org/articles/{aid}/{base}{ver}{ext}")
            for u in links[:20]:
                bn = os.path.basename(u)
                dest = os.path.join(pdir, bn)
                if not os.path.exists(dest) and save_valid(u, dest, timeout=30) > 0:
                    saved.append(bn)
        except Exception:
            pass

    # --- JCI / JCI Insight: scrape article page via DOI or direct view/{id}, plus check exact cloudfront URL pattern ---
    elif doi.startswith("10.1172/"):
        m_id = re.search(r"(\d+)$", doi)
        if m_id:
            jid = m_id.group(1)
            base_j = "https://insight.jci.org" if "insight" in doi else "https://www.jci.org"
            # Try direct CDN link from article page (or sd-table)
            try:
                html = http_bytes(f"{base_j}/articles/view/{jid}/sd/1", timeout=25).decode("utf-8", errors="ignore")
                links = sorted(set(re.findall(r'https?://[^"\'\s>]+\.(?:xlsx|xls|zip)', html, re.I)))
                for u in links[:10]:
                    bn = os.path.basename(urllib.parse.urlparse(u).path)
                    dest = os.path.join(pdir, bn)
                    if not os.path.exists(dest) and save_valid(u, dest, timeout=35) > 0:
                        saved.append(bn)
            except Exception:
                pass
            if not saved:
                # Try direct /files/{fn} & /articles/view/{jid}/files/
                try:
                    html = http_bytes(f"{base_j}/articles/view/{jid}", timeout=25).decode("utf-8", errors="ignore")
                    links = sorted(set(re.findall(r'href="([^"]*(?:files|sd|source)[^"]*)"', html, re.I)))
                    for l in links:
                        if any(k in l.lower() for k in (".xlsx", ".xls", ".zip", "/sd/")):
                            u = urllib.parse.urljoin(base_j, l)
                            bn = os.path.basename(urllib.parse.urlparse(u).path) or "jci_sd.xlsx"
                            if not bn.endswith((".xlsx", ".xls", ".zip")):
                                bn += ".xlsx"
                            dest = os.path.join(pdir, bn)
                            if not os.path.exists(dest) and save_valid(u, dest, timeout=35) > 0:
                                saved.append(bn)
                except Exception:
                    pass

    # --- EMBO legacy (10.15252) & Springer Nature: check EuropePMC / FTP / static-content ---
    elif doi.startswith("10.15252/"):
        # EMBO Press 2021-2023 migrated to Springer Nature (44318=EMBO J, 44321=EMBO MM, 44319=EMBO Rep)
        for fn in supp:
            bn = os.path.basename(fn)
            dest = os.path.join(pdir, bn)
            if os.path.exists(dest):
                continue
            for u in (
                f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{bn}",
                f"https://www.springernature.com/gp/open-science/journals-books",  # dummy skipped
            ):
                if "MediaObjects" in u and save_valid(u, dest) > 0:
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

    return {"idx": idx, "doi": doi, "status": "OK" if saved else "STILL_MISSING", "files": saved[:5], "xml_supp": supp[:3]}

out = []
with ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(fetch_paper, r) for r in BIB]
    for fut in as_completed(futs):
        r = fut.result()
        out.append(r)
        print(f"[{r['idx']:2d}] {r['doi']:30s} | {r['status']:13s} | files={len(r['files'])} {r['files'][:2]}", flush=True)

out.sort(key=lambda x: x["idx"])
with open(os.path.join(BASE, "adv16_fetch_pass4.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
got = sum(1 for x in out if x["files"])
print(f"\nDONE pass4: {got}/40 Excel target papers have raw Excel/ZIP on R1!")

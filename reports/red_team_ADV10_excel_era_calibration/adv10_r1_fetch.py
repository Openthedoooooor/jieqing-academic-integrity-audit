#!/usr/bin/env python3
"""
Red-Team ADV-10 Raw Re-Fetch Pipeline (runs on R1).
Multi-publisher downloader for the 50 sampled Non-Top-100 Excel L1 papers:
- Crossref API + PubMed esearch/esummary bibliographic lock & live status
- Nature.com / Springer / PLOS / JCI / Wiley / EuropePMC supplementaryFiles download
- Unpacks .zip archives, validates PK\x03\x04 / OLE2 magic bytes
"""
import csv
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE_DIR = Path.home() / "adv10_excel_era"
MANIFEST_CSV = BASE_DIR / "adv10_sample50_manifest.csv"
DATA_DIR = BASE_DIR / "data"
WORK_DIR = BASE_DIR / "work"
DATA_DIR.mkdir(parents=True, exist_ok=True)
WORK_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}
API_HEADERS = {
    "User-Agent": "ScientificIntegrityForensicsAudit/1.0 (mailto:audit@research.local)",
    "Accept": "application/json",
}

def http_get(url, headers=None, timeout=35, retries=3):
    req = urllib.request.Request(url, headers=headers or HEADERS)
    last_err = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read(), resp.getcode(), resp.geturl()
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code in (403, 404, 410):
                return None, e.code, url
            time.sleep(1.5 * (attempt + 1))
        except Exception as e:
            last_err = e
            time.sleep(1.5 * (attempt + 1))
    return None, str(last_err), url

def crossref_check(doi):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    raw, code, _ = http_get(url, headers=API_HEADERS, timeout=25)
    out = {"cr_http": code, "cr_title": "", "cr_journal": "", "cr_year": None, "cr_status": "UNKNOWN", "cr_updates": [], "cr_authors": []}
    if not raw or code != 200:
        return out
    try:
        msg = json.loads(raw.decode("utf-8", errors="replace"))["message"]
        out["cr_title"] = (msg.get("title") or [""])[0]
        out["cr_journal"] = (msg.get("container-title") or [""])[0]
        for k in ("published-print", "published-online", "issued", "created"):
            if k in msg and msg[k].get("date-parts"):
                out["cr_year"] = msg[k]["date-parts"][0][0]
                break
        authors = msg.get("author") or []
        out["cr_authors"] = [f"{a.get('given','')} {a.get('family','')}".strip() for a in authors[:3]]
        if len(authors) > 3:
            out["cr_authors"].append(f"...last:{authors[-1].get('given','')} {authors[-1].get('family','')}".strip())
        updates = msg.get("updated-by") or []
        out["cr_updates"] = updates
        rels = msg.get("relation") or {}
        if updates:
            joined = " ".join(str(u.get("type", "")).lower() + " " + str(u.get("label", "")).lower() for u in updates)
            if "retract" in joined:
                out["cr_status"] = "RETRACTED"
            elif "concern" in joined or "eoc" in joined:
                out["cr_status"] = "EOC"
            elif "correct" in joined or "errat" in joined or "corrig" in joined:
                out["cr_status"] = "CORRECTION"
            else:
                out["cr_status"] = "UPDATED"
        else:
            out["cr_status"] = "CLEAN"
        if "is-retracted-by" in rels:
            out["cr_status"] = "RETRACTED"
    except Exception as e:
        out["cr_error"] = str(e)
    return out

def pubmed_check(doi):
    out = {"pm_http": None, "pmid": "", "pm_title": "", "pm_journal": "", "pm_pubtypes": [], "pm_status": "UNKNOWN", "pm_errata": []}
    surl = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={urllib.parse.quote(doi + '[DOI]')}&retmode=json"
    raw, code, _ = http_get(surl, headers=API_HEADERS, timeout=25)
    out["pm_http"] = code
    if not raw or code != 200:
        return out
    try:
        ids = json.loads(raw.decode("utf-8", errors="replace")).get("esearchresult", {}).get("idlist", [])
        if not ids:
            out["pm_status"] = "NOT_FOUND"
            return out
        pmid = ids[0]
        out["pmid"] = pmid
        sum_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json"
        sraw, scode, _ = http_get(sum_url, headers=API_HEADERS, timeout=25)
        if sraw and scode == 200:
            rec = json.loads(sraw.decode("utf-8", errors="replace")).get("result", {}).get(pmid, {})
            out["pm_title"] = rec.get("title", "")
            out["pm_journal"] = rec.get("fulljournalname", "") or rec.get("source", "")
            out["pm_pubtypes"] = rec.get("pubtype", [])
            pt_joined = " ".join(out["pm_pubtypes"]).lower()
            if "retracted publication" in pt_joined:
                out["pm_status"] = "RETRACTED"
            elif "expression of concern" in pt_joined:
                out["pm_status"] = "EOC"
            else:
                out["pm_status"] = "CLEAN"
            # Check comments/corrections via efetch xml
            ef_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
            eraw, ecode, _ = http_get(ef_url, headers=API_HEADERS, timeout=25)
            if eraw and ecode == 200:
                try:
                    root = ET.fromstring(eraw)
                    for cc in root.findall(".//CommentsCorrections"):
                        rt = cc.attrib.get("RefType", "")
                        rs = "".join(cc.itertext()).strip()
                        if any(k in rt for k in ("Retraction", "Erratum", "ExpressionOfConcern", "Corrigend")):
                            out["pm_errata"].append(f"{rt}: {rs[:140]}")
                            if "RetractionIn" in rt:
                                out["pm_status"] = "RETRACTED"
                            elif "ExpressionOfConcernIn" in rt and out["pm_status"] != "RETRACTED":
                                out["pm_status"] = "EOC"
                            elif "ErratumIn" in rt and out["pm_status"] == "CLEAN":
                                out["pm_status"] = "CORRECTION"
                except Exception:
                    pass
    except Exception as e:
        out["pm_error"] = str(e)
    return out

def is_valid_excel_or_zip(data):
    if not data or len(data) < 8:
        return None
    if data[:4] == b"PK\x03\x04":
        return "zip_or_xlsx"
    if data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        return "ole2_xls"
    return None

def extract_excel_urls_from_html(html, base_url):
    urls = set()
    # Nature/Springer static-content
    for m in re.findall(r'https?://[^\s"\'<>]+\.(?:xlsx|xls|zip)(?:\?[^\s"\'<>]*)?', html, flags=re.I):
        if any(bad in m.lower() for bad in ("cookie", "font", "css", "js")):
            continue
        urls.add(m.replace("&amp;", "&"))
    # relative hrefs
    for m in re.findall(r'href=["\']([^"\']+\.(?:xlsx|xls|zip)(?:\?[^"\']*)?)["\']', html, flags=re.I):
        full = urllib.parse.urljoin(base_url, m.replace("&amp;", "&"))
        urls.add(full)
    # PLOS S1/S2 file download links
    for m in re.findall(r'href=["\']([^"\']*article/file\?id=[^"\']+)["\']', html, flags=re.I):
        urls.add(urllib.parse.urljoin(base_url, m.replace("&amp;", "&")))
    # Prioritise SourceData / MOESM / S1_Data
    def score(u):
        ul = u.lower()
        s = 0
        if "source" in ul: s += 10
        if "moesm" in ul: s += 8
        if ul.endswith(".xlsx"): s += 5
        if ul.endswith(".xls"): s += 4
        if ul.endswith(".zip"): s += 3
        if "reporting_summary" in ul or "peer_review" in ul or "transparent" in ul: s -= 20
        return -s
    return sorted(urls, key=score)

def detect_html_notice(html):
    hl = html.lower()
    if "retracted article" in hl or "retraction note" in hl or "has been retracted" in hl:
        if re.search(r'<h[12][^>]*>\s*retracted', hl) or "this article has been retracted" in hl:
            return "RETRACTED"
    if "expression of concern" in hl:
        if re.search(r'editorial expression of concern|expression of concern has been published', hl):
            return "EOC"
    if re.search(r'author correction|publisher correction|corrigendum|erratum', hl):
        if re.search(r'(?:an?\s+)?(?:author|publisher)\s+correction\s+to\s+this\s+article\s+was\s+published', hl):
            return "CORRECTION"
    return "NONE"

def download_for_paper(row):
    idx = row["sample_idx"]
    doi = row["doi"].strip()
    pmcid = (row.get("pmcid") or "").strip()
    pdir = DATA_DIR / idx
    pdir.mkdir(parents=True, exist_ok=True)
    meta_path = WORK_DIR / f"{idx}_meta.json"

    cr = crossref_check(doi)
    pm = pubmed_check(doi)

    info = {
        "sample_idx": idx,
        "era": row["era"],
        "doi": doi,
        "manifest_pmcid": pmcid,
        "manifest_pmid": row.get("pmid", ""),
        "manifest_journal": row.get("journal", ""),
        "manifest_year": row.get("pub_year", ""),
        "excel_mechanisms": row.get("excel_mechanisms", ""),
        "source_streams": row.get("source_streams", ""),
        "evidence_brief": row.get("evidence_brief", ""),
        "crossref": cr,
        "pubmed": pm,
        "html_notice": "NONE",
        "downloaded_files": [],
        "source_urls_found": 0,
        "errors": [],
    }

    # Combine biblio status
    statuses = {cr["cr_status"], pm["pm_status"]}
    if "RETRACTED" in statuses:
        info["biblio_status"] = "RETRACTED"
    elif "EOC" in statuses:
        info["biblio_status"] = "EOC"
    elif "CORRECTION" in statuses:
        info["biblio_status"] = "CORRECTION"
    else:
        info["biblio_status"] = "CLEAN"

    # Try publisher landing page via DOI
    candidate_urls = []
    if doi.startswith("10.1038/"):
        slug = doi.split("/", 1)[1]
        url = f"https://www.nature.com/articles/{slug}"
        raw, code, final_url = http_get(url, timeout=30)
        if raw and code == 200:
            html = raw.decode("utf-8", errors="replace")
            info["html_notice"] = detect_html_notice(html)
            if info["html_notice"] != "NONE" and info["biblio_status"] == "CLEAN":
                info["biblio_status"] = info["html_notice"]
            candidate_urls.extend(extract_excel_urls_from_html(html, final_url))
        else:
            info["errors"].append(f"nature_html:{code}")
    else:
        url = f"https://doi.org/{urllib.parse.quote(doi, safe='/')}"
        raw, code, final_url = http_get(url, timeout=30)
        if raw and code == 200:
            html = raw.decode("utf-8", errors="replace")
            info["html_notice"] = detect_html_notice(html)
            if info["html_notice"] != "NONE" and info["biblio_status"] == "CLEAN":
                info["biblio_status"] = info["html_notice"]
            candidate_urls.extend(extract_excel_urls_from_html(html, final_url))
        else:
            info["errors"].append(f"doi_html:{code}")

    # Also try EuropePMC supplementaryFiles ZIP if pmcid present
    if pmcid and not candidate_urls:
        epmc_zip_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
        zraw, zcode, _ = http_get(epmc_zip_url, timeout=60, retries=2)
        if zraw and zcode == 200 and is_valid_excel_or_zip(zraw) == "zip_or_xlsx":
            zpath = pdir / f"{pmcid}_epmc_supp.zip"
            zpath.write_bytes(zraw)
            info["downloaded_files"].append({"file": str(zpath), "size": len(zraw), "kind": "epmc_supp_zip", "url": epmc_zip_url})
            try:
                with zipfile.ZipFile(zpath, "r") as zf:
                    for name in zf.namelist():
                        if name.lower().endswith((".xlsx", ".xls", ".zip")) and not name.startswith("__MACOSX"):
                            out_p = pdir / f"epmc_{Path(name).name}"
                            out_p.write_bytes(zf.read(name))
                            info["downloaded_files"].append({"file": str(out_p), "size": out_p.stat().st_size, "kind": "extracted_from_epmc", "orig": name})
            except Exception as e:
                info["errors"].append(f"epmc_unzip:{e}")

    # Also query EuropePMC fullTextXML for supplementary hrefs if still no excel
    if pmcid and not candidate_urls and not any(f["file"].lower().endswith((".xlsx", ".xls")) for f in info["downloaded_files"]):
        xml_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
        xraw, xcode, _ = http_get(xml_url, timeout=30, retries=2)
        if xraw and xcode == 200:
            xtxt = xraw.decode("utf-8", errors="replace")
            for m in re.findall(r'xlink:href=["\']([^"\']+\.(?:xlsx|xls|zip))["\']', xtxt, flags=re.I):
                if m.startswith("http"):
                    candidate_urls.append(m)
                else:
                    candidate_urls.append(f"https://europepmc.org/articles/{pmcid}/bin/{m}")
                    candidate_urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid.replace('PMC','')}/bin/{m}")

    # Deduplicate candidate URLs keeping order
    seen = set()
    uniq_urls = []
    for u in candidate_urls:
        if u not in seen:
            seen.add(u)
            uniq_urls.append(u)
    info["source_urls_found"] = len(uniq_urls)

    # Filter to likely Excel / Source Data files (cap at 12 per paper)
    dl_count = 0
    for u in uniq_urls[:12]:
        ul = u.lower()
        if any(bad in ul for bad in ("peer_review", "reporting_summary", "transparent_reporting", "author_checklist")):
            continue
        raw_f, code_f, _ = http_get(u, timeout=45, retries=2)
        if not raw_f or code_f != 200:
            info["errors"].append(f"dl_fail:{code_f}:{u[:80]}")
            continue
        kind = is_valid_excel_or_zip(raw_f)
        if not kind:
            info["errors"].append(f"bad_magic:{u[:80]}")
            continue
        # Filename
        bn = Path(urllib.parse.urlparse(u).path).name
        if not bn or "." not in bn:
            bn = f"supp_{dl_count}.xlsx" if kind == "zip_or_xlsx" else f"supp_{dl_count}.xls"
        out_p = pdir / bn
        out_p.write_bytes(raw_f)
        info["downloaded_files"].append({"file": str(out_p), "size": len(raw_f), "kind": kind, "url": u})
        dl_count += 1
        # Unpack zip if it's actually a zip archive (not an xlsx)
        if bn.lower().endswith(".zip"):
            try:
                with zipfile.ZipFile(out_p, "r") as zf:
                    for name in zf.namelist():
                        if name.lower().endswith((".xlsx", ".xls")) and not name.startswith("__MACOSX"):
                            ep = pdir / f"z_{Path(name).name}"
                            ep.write_bytes(zf.read(name))
                            info["downloaded_files"].append({"file": str(ep), "size": ep.stat().st_size, "kind": "extracted_zip", "orig": name})
            except Exception as e:
                info["errors"].append(f"unzip:{bn}:{e}")

    meta_path.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    n_xls = sum(1 for f in info["downloaded_files"] if f["file"].lower().endswith((".xlsx", ".xls")))
    return f"{idx} [{info['biblio_status']}] {doi} -> {n_xls} excel files (urls={len(uniq_urls)}, errs={len(info['errors'])})"

def main():
    with open(MANIFEST_CSV, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    print(f"Starting R1 fetch for {len(rows)} papers...")
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(download_for_paper, r) for r in rows]
        for fut in as_completed(futs):
            print(fut.result(), flush=True)
    print("ALL DONE.")

if __name__ == "__main__":
    main()

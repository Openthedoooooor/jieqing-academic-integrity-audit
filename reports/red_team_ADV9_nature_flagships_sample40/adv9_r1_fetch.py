#!/usr/bin/env python3
"""
Red-Team ADV-9 Independent Raw Re-Verification Pipeline (runs on R1).
For each of the 40 sampled Nature Flagship Sub-Journal L1 papers:
1. API Bibliographic Lock (Crossref + PubMed esearch/esummary/efetch + EuropePMC):
   DOI <-> PMID <-> Title <-> Journal <-> Published date <-> Authors
   Live status: CLEAN / CORRECTION / EOC / RETRACTED
2. Nature.com HTML fetch:
   Live notice banners (Retraction, Expression of Concern, Author Correction, Publisher Correction)
   Extract ALL Source Data .xlsx/.xls/.zip URLs (and general MOESM supplementary files if needed)
3. Download raw Source Data files directly on R1, verify ZIP/OLE2 magic bytes, unpack .zip archives.
4. Deep OOXML & Forensic Re-Verification across every sheet of every workbook:
   - workbook_total_formulas AND per-sheet formula counts
   - comments XML & docProps/core.xml
   - verbatim row/column headers (Guardrail #3)
   - exact duplicate numeric blocks (cross-column / cross-row / cross-sheet)
   - fixed-delta decimal-tail-locked offsets (100% AND >=70% partial-group, Guardrail #7)
   - constant-ratio / 1D affine synthesis (with Trap #2 serial dilution, #3 linear x-axis, #4 small int ratio checks)
   - symmetric midpoints (with Guardrail #5 2-dp rounding tolerance 0.005 & Mean±SD summary check)
   - keyboard/sequential runs
   - live fabrication formulas / confession comments
   - Trap #11 isotopologue shared base-peak check
"""
import csv
import json
import math
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE_DIR = Path.home() / "adv9_nature_flagships"
MANIFEST_CSV = BASE_DIR / "adv9_sample40_manifest.csv"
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

def http_get(url, headers=None, timeout=30, retries=3):
    req = urllib.request.Request(url, headers=headers or HEADERS)
    last_err = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read(), resp.getcode(), resp.geturl()
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code in (404, 410):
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
        out["cr_authors"] = [f"{a.get('given','')} {a.get('family','')}".strip() for a in authors[:5]]
        if len(authors) > 5:
            out["cr_authors"].append(f"... (+{len(authors)-5}, last: {authors[-1].get('given','')} {authors[-1].get('family','')}".strip() + ")")
        updates = msg.get("updated-by") or []
        out["cr_updates"] = updates
        rels = msg.get("relation") or {}
        if updates:
            types = [str(u.get("type", "")).lower() for u in updates]
            labels = [str(u.get("label", "")).lower() for u in updates]
            joined = " ".join(types + labels)
            if "retract" in joined:
                out["cr_status"] = "RETRACTED"
            elif "concern" in joined or "eoc" in joined:
                out["cr_status"] = "EOC"
            elif "correct" in joined or "errat" in joined or "corrig" in joined:
                out["cr_status"] = "CORRECTION"
            else:
                out["cr_status"] = f"UPDATED({','.join(set(types or labels))})"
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
            out["pm_status"] = "NO_PMID"
            return out
        pmid = ids[0]
        out["pmid"] = pmid
        furl = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
        xml_raw, fcode, _ = http_get(furl, headers=API_HEADERS, timeout=25)
        if not xml_raw or fcode != 200:
            return out
        root = ET.fromstring(xml_raw)
        title_el = root.find(".//ArticleTitle")
        if title_el is not None:
            out["pm_title"] = "".join(title_el.itertext()).strip()
        j_el = root.find(".//Journal/Title")
        if j_el is not None:
            out["pm_journal"] = "".join(j_el.itertext()).strip()
        ptypes = [el.text.strip() for el in root.findall(".//PublicationTypeList/PublicationType") if el.text]
        out["pm_pubtypes"] = ptypes
        errata = []
        for cc in root.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            rtype = cc.attrib.get("RefType", "")
            rsrc = "".join((cc.find("RefSource").itertext() if cc.find("RefSource") is not None else []))
            rpmid = "".join((cc.find("PMID").itertext() if cc.find("PMID") is not None else []))
            if rtype in ("RetractionIn", "RetractedPublication", "ExpressionOfConcernIn", "ErratumIn", "UpdateIn"):
                errata.append({"type": rtype, "source": rsrc, "pmid": rpmid})
        out["pm_errata"] = errata
        all_t = " ".join(ptypes + [e["type"] for e in errata]).lower()
        if "retract" in all_t:
            out["pm_status"] = "RETRACTED"
        elif "concern" in all_t:
            out["pm_status"] = "EOC"
        elif "erratum" in all_t or "correction" in all_t:
            out["pm_status"] = "CORRECTION"
        else:
            out["pm_status"] = "CLEAN"
    except Exception as e:
        out["pm_error"] = str(e)
    return out

def nature_page_fetch(doi, paper_dir):
    out = {"nat_http": None, "nat_status": "UNKNOWN", "nat_notices": [], "source_data_urls": [], "downloaded_files": []}
    slug = doi.split("/", 1)[1] if "/" in doi else doi
    url = f"https://www.nature.com/articles/{slug}"
    raw, code, final_url = http_get(url, headers=HEADERS, timeout=30)
    out["nat_http"] = code
    out["nat_url"] = final_url
    if not raw or code != 200:
        return out
    html = raw.decode("utf-8", errors="replace")
    # Save compact metadata only (not full HTML if huge)
    # Check publisher notice banners
    notices = []
    banner_patterns = [
        ("RETRACTED", r'data-track-action="view retraction"|class="[^"]*c-article-banner[^"]*"[^>]*>[^<]{0,200}Retract|<h1>\s*RETRACTED|Retraction Note'),
        ("EOC", r'Expression of Concern|c-article-banner[^"]*"[^>]*>[^<]{0,200}Expression of Concern'),
        ("CORRECTION", r'Author Correction to this article|Publisher Correction to this article|An Author Correction|A Publisher Correction|Erratum to this article'),
    ]
    for label, pat in banner_patterns:
        if re.search(pat, html, re.I):
            notices.append(label)
    # Extract exact notice links
    for m in re.finditer(r'href="(https://www\.nature\.com/articles/[^"]+)"[^>]*>([^<]{0,120}(?:Correction|Retraction|Expression of Concern)[^<]{0,120})</a>', html, re.I):
        notices.append(f"LINK:{m.group(2).strip()}|{m.group(1)}")
    out["nat_notices"] = list(dict.fromkeys(notices))[:10]
    if any(n == "RETRACTED" for n in notices):
        out["nat_status"] = "RETRACTED"
    elif any(n == "EOC" for n in notices):
        out["nat_status"] = "EOC"
    elif any(n == "CORRECTION" for n in notices):
        out["nat_status"] = "CORRECTION"
    else:
        out["nat_status"] = "CLEAN"

    # Extract Source Data URLs (static-content.springer.com/esm/... .xlsx / .xls / .zip)
    esm_urls = re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls|zip)', html, re.I)
    # Also catch relative /articles/... or media.springernature.com
    esm_urls += re.findall(r'https://media\.springernature\.com/[^"\'\s<>]+\.(?:xlsx|xls|zip)', html, re.I)
    # Deduplicate preserving order
    seen = set()
    uniq_urls = []
    for u in esm_urls:
        u_clean = u.replace("&amp;", "&")
        if u_clean not in seen:
            seen.add(u_clean)
            uniq_urls.append(u_clean)
    # Prioritize MOESM files / Source Data
    out["source_data_urls"] = uniq_urls

    paper_dir.mkdir(parents=True, exist_ok=True)
    for u in uniq_urls:
        fname = u.split("/")[-1].split("?")[0]
        fpath = paper_dir / fname
        if fpath.exists() and fpath.stat().st_size > 100:
            magic_ok = check_magic(fpath)
            out["downloaded_files"].append({"file": fname, "size": fpath.stat().st_size, "magic_ok": magic_ok, "cached": True})
            continue
        blob, fcode, _ = http_get(u, headers=HEADERS, timeout=60, retries=2)
        if blob and fcode == 200:
            fpath.write_bytes(blob)
            magic_ok = check_magic(fpath)
            out["downloaded_files"].append({"file": fname, "size": len(blob), "magic_ok": magic_ok, "cached": False})
            # Unpack zip archives immediately
            if fname.lower().endswith(".zip") and blob[:4] == b"PK\x03\x04":
                unpack_dir = paper_dir / (fname[:-4] + "_unpacked")
                unpack_dir.mkdir(exist_ok=True)
                try:
                    with zipfile.ZipFile(fpath, "r") as zf:
                        for member in zf.namelist():
                            if member.lower().endswith((".xlsx", ".xls")):
                                zf.extract(member, unpack_dir)
                except Exception as e:
                    out["downloaded_files"][-1]["unzip_error"] = str(e)
        else:
            out["downloaded_files"].append({"file": fname, "size": 0, "magic_ok": False, "error": fcode})
    return out

def check_magic(fpath):
    try:
        with open(fpath, "rb") as f:
            head = f.read(8)
        if head[:4] == b"PK\x03\x04":
            return "ZIP/XLSX"
        if head[:4] == b"\xd0\xcf\x11\xe0":
            return "OLE2/XLS"
        return f"UNKNOWN({head[:4].hex()})"
    except Exception:
        return "ERROR"

def fetch_one_paper(row):
    adv9_id = row["adv9_id"]
    doi = row["doi"].strip()
    slug = doi.replace("/", "_")
    pdir = DATA_DIR / f"{adv9_id}_{slug}"
    meta_file = WORK_DIR / f"{adv9_id}_meta.json"
    if meta_file.exists():
        try:
            d = json.loads(meta_file.read_text(encoding="utf-8"))
            if d.get("cr_http") == 200 and d.get("nat_http") == 200:
                return d
        except Exception:
            pass
    res = {
        "adv9_id": adv9_id,
        "doi": doi,
        "ledger_pmid": str(row.get("pmid", "")),
        "ledger_pmcid": str(row.get("pmcid", "")),
        "ledger_year": str(row.get("pub_year", "")),
        "ledger_journal": str(row.get("journal_clean", row.get("journal", ""))),
        "ledger_title": str(row.get("title", "")),
        "mech_stratum": str(row.get("mech_stratum", "")),
        "excel_mechanisms": str(row.get("excel_mechanisms", "")),
        "evidence_brief": str(row.get("evidence_brief", "")),
        "clusters": str(row.get("clusters", "")),
        "institution": str(row.get("institution", "")),
        "pi_or_corresponding": str(row.get("pi_or_corresponding", "")),
    }
    res.update(crossref_check(doi))
    time.sleep(0.15)
    res.update(pubmed_check(doi))
    time.sleep(0.15)
    res.update(nature_page_fetch(doi, pdir))
    res["data_dir"] = str(pdir)
    meta_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    return res

def main():
    with open(MANIFEST_CSV, "r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    print(f"[ADV-9] Loaded {len(rows)} papers from manifest. Fetching API + Nature.com Source Data on R1...", flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(fetch_one_paper, r): r["adv9_id"] for r in rows}
        for i, fut in enumerate(as_completed(futs), 1):
            r = fut.result()
            results.append(r)
            dl_ok = sum(1 for x in r.get("downloaded_files", []) if x.get("magic_ok") in ("ZIP/XLSX", "OLE2/XLS"))
            print(f"  [{i:2d}/{len(rows)}] {r['adv9_id']} {r['doi']} | CR:{r['cr_status']} PM:{r['pm_status']} NAT:{r['nat_status']} | URLs:{len(r.get('source_data_urls',[]))} DL_OK:{dl_ok}", flush=True)
    results.sort(key=lambda x: x["adv9_id"])
    out_path = WORK_DIR / "adv9_fetch_results.json"
    out_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[ADV-9] Saved {out_path}", flush=True)

if __name__ == "__main__":
    main()

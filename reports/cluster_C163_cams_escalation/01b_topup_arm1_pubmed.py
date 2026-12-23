#!/usr/bin/env python3
"""
Cluster C163 Arm 1 PubMed Top-Up for the 5 C145 CAMS IBMS/IMM L1 PIs.
Finds Nature-family / BMC / Springer OA Source Data Excel workbooks via db=pubmed + static-content.springer.com
that were missed by db=pmc affiliation indexing.
Strictly excludes all prior DOIs/PMIDs and merges cleanly into harvest_manifest.json.
"""

import html as html_lib
import json
import os
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

BASE = os.path.expanduser("~/audit_C163_cams_escalation")
DL_DIR = os.path.join(BASE, "downloads")
EXCL_JSON = os.path.join(BASE, "global_exclusion_c163.json")
MANIFEST = os.path.join(BASE, "harvest_manifest.json")
NCBI_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "AcademicIntegrityAudit/1.0 (mailto:research-integrity-audit@example.org)"}

ARM1_TOPUP = [
    ("arm1_yanni_ma", "Yanni Ma", "yanni", "ma", ["basic medical", "peking union", "cams", "chinese academy of medical sciences", "ibms"],
     '("Ma Yanni"[Author] OR "Yanni Ma"[Author]) AND ("Beijing"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) AND 2019:2026[DP]'),
    ("arm1_sen_zhang", "Sen Zhang", "sen", "zhang", ["materia medica", "imm.ac.cn", "chinese academy of medical sciences"],
     '("Zhang Sen"[Author] OR "Sen Zhang"[Author]) AND ("Materia Medica"[Affiliation] OR "imm.ac.cn"[Affiliation]) AND 2019:2026[DP]'),
    ("arm1_yiqun_geng", "Yiqun Geng", "yiqun", "geng", ["basic medical", "materia medica", "peking union", "chinese academy of medical sciences", "ibms", "imm"],
     '("Geng Yiqun"[Author] OR "Yiqun Geng"[Author]) AND 2019:2026[DP]'),
    ("arm1_yao_ma", "Yao Ma", "yao", "ma", ["materia medica", "imm.ac.cn"],
     '("Ma Yao"[Author] OR "Yao Ma"[Author]) AND ("Materia Medica"[Affiliation] OR "imm.ac.cn"[Affiliation]) AND 2019:2026[DP]'),
    ("arm1_bing_cui", "Bing Cui", "bing", "cui", ["materia medica", "imm.ac.cn"],
     '("Cui Bing"[Author] OR "Bing Cui"[Author]) AND ("Materia Medica"[Affiliation] OR "imm.ac.cn"[Affiliation]) AND 2019:2026[DP]'),
]


def http_get(url, timeout=22, retries=2):
    for i in range(retries):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(1.0 * (i + 1))
    return None


def is_valid_magic(data):
    return len(data) >= 8 and (data[:4] == b"PK\x03\x04" or data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1")


def scrape_springer_esm(doi):
    if not doi or not doi.startswith(("10.1038/", "10.1186/")):
        return []
    url = f"https://www.nature.com/articles/{doi.split('/', 1)[1]}" if doi.startswith("10.1038/") else f"https://doi.org/{doi}"
    r = http_get(url, timeout=18, retries=2)
    if not r or r.status_code != 200:
        return []
    txt = r.text
    u1 = re.findall(r'https?://static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|xlsm|zip)', txt, re.I)
    u2 = ["https:" + u for u in re.findall(r'//static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|xlsm|zip)', txt, re.I)]
    seen, out = set(), []
    for u in u1 + u2:
        u = html_lib.unescape(u)
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def main():
    man = json.load(open(MANIFEST, encoding="utf-8"))
    excl = json.load(open(EXCL_JSON, encoding="utf-8"))
    seen_dois = set(x.lower() for x in excl.get("dois", []))
    seen_pmids = set(str(x) for x in excl.get("pmids", []))
    # Add already harvested in C163 manifest
    for h in man["hubs"]:
        for p in h["papers"]:
            if p.get("doi"):
                seen_dois.add(p["doi"].lower())
            if p.get("pmid"):
                seen_pmids.add(str(p["pmid"]))

    hub_map = {h["hub_id"]: h for h in man["hubs"]}

    for hid, pname, fore_t, sur_t, aff_kws, q in ARM1_TOPUP:
        url = f"{NCBI_BASE}/esearch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "term": q, "retmax": "60", "retmode": "json", "sort": "pub_date"})
        r = http_get(url, timeout=20)
        if not r:
            continue
        pmids = r.json().get("esearchresult", {}).get("idlist", [])
        if not pmids:
            continue
        r2 = http_get(f"{NCBI_BASE}/efetch.fcgi?db=pubmed&id={','.join(pmids)}&retmode=xml", timeout=40)
        time.sleep(0.4)
        if not r2:
            continue
        root = ET.fromstring(r2.content)
        added = 0
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            doi = ""
            for aid in art.findall(".//ArticleIdList/ArticleId"):
                if aid.attrib.get("IdType") == "doi":
                    doi = (aid.text or "").strip().lower()
            if not doi or not doi.startswith(("10.1038/", "10.1186/")):
                continue
            if pmid in seen_pmids or doi in seen_dois:
                continue
            # Disambiguate author
            authors = art.findall(".//AuthorList/Author")
            n = len(authors)
            role = ""
            for idx, au in enumerate(authors):
                ln = re.sub(r"[^a-z]", "", (au.findtext("LastName") or "").lower())
                fn = re.sub(r"[^a-z]", "", (au.findtext("ForeName") or "").lower())
                if ln == sur_t and fn.startswith(fore_t):
                    aff = " ".join(x.text or "" for x in au.findall(".//Affiliation")).lower()
                    all_aff = " ".join(x.text or "" for x in art.findall(".//Affiliation")).lower()
                    if any(k in (aff or all_aff) for k in aff_kws):
                        if idx == n - 1:
                            role = f"corresponding_last ({idx+1}/{n})"
                        elif idx == 0:
                            role = f"first_author ({idx+1}/{n})"
                        else:
                            role = f"middle_coauthor ({idx+1}/{n})"
                        break
            if not role:
                continue
            esms = scrape_springer_esm(doi)
            if not esms:
                continue
            tag = re.sub(r"[^\w]", "_", doi)
            pdir = os.path.join(DL_DIR, hid, tag)
            os.makedirs(pdir, exist_ok=True)
            saved = []
            for eu in esms[:14]:
                fn = re.sub(r"[^\w\.\-]", "_", os.path.basename(urllib.parse.urlparse(eu).path))
                dest = os.path.join(pdir, fn)
                rr = http_get(eu, timeout=30)
                if not rr or rr.status_code != 200:
                    continue
                if fn.lower().endswith(".zip") and rr.content[:4] == b"PK\x03\x04":
                    with open(dest, "wb") as f:
                        f.write(rr.content)
                    try:
                        with zipfile.ZipFile(dest, "r") as zf:
                            for nm in zf.namelist():
                                if nm.lower().endswith((".xlsx", ".xls", ".xlsm")) and "__MACOSX" not in nm:
                                    b = os.path.basename(nm)
                                    if not b:
                                        continue
                                    d2 = os.path.join(pdir, "unz_" + re.sub(r"[^\w\.\-]", "_", b))
                                    data = zf.read(nm)
                                    if is_valid_magic(data):
                                        with open(d2, "wb") as f:
                                            f.write(data)
                                        saved.append(d2)
                    except Exception:
                        pass
                elif is_valid_magic(rr.content):
                    with open(dest, "wb") as f:
                        f.write(rr.content)
                    saved.append(dest)
            if not saved:
                continue
            title = re.sub(r"\s+", " ", (art.findtext(".//ArticleTitle") or "").strip())
            journal = (art.findtext(".//Journal/Title") or "").strip()
            year = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or "").strip()
            pmcid = ""
            for aid in art.findall(".//ArticleIdList/ArticleId"):
                if aid.attrib.get("IdType") == "pmc":
                    pmcid = (aid.text or "").strip()
            paper = {
                "pmcid": pmcid,
                "pmid": pmid,
                "doi": doi,
                "year": year,
                "journal": journal,
                "title": title[:260],
                "pi_name": pname,
                "author_role": role,
                "xml_path": "",
                "workbooks": sorted(set(saved)),
                "n_workbooks": len(set(saved)),
                "hub_id": hid,
                "source": "pubmed_topup",
            }
            hub_map[hid]["papers"].append(paper)
            seen_dois.add(doi)
            seen_pmids.add(pmid)
            added += 1
            print(f"  [TOPUP+] {hid} | {journal} ({year}) | {doi} | {role} | wbs={len(saved)}", flush=True)
        print(f"[{hid}] PubMed Nature/BMC Excel top-up added: {added}", flush=True)

    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=2)
    print(f"[DONE] Updated {MANIFEST}", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cluster C52 — PKU Health Science Center / PKU 3rd Hospital Core Metabolism & Vascular Network
Phase 1: Strict Disambiguated Portfolio Harvest (Ring-1A Changtao Jiang, Ring-1B Wei Kong & Yi Fu,
         Ring-1C Jie Qiao / Yanli Pang / Rong Li [excl. Yang Yu C8], Ring-3 Independent PKU HSC Baseline)
         + Legal Open-Source-Data (.xlsx/.xls/.zip-xlsx) & OA XML Downloader on R2.
Zero overlap with C8, C45, C46, C33, Agent 20, and prior Master L1s.
"""

import concurrent.futures
import csv
import hashlib
import io
import json
import os
import re
import sqlite3
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict

import requests

BASE = "/home/auditor/10T3/paper_audit/cluster_C52_pku_hsc_metab_vasc"
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
os.makedirs(f"{BASE}/xlsx", exist_ok=True)
os.makedirs(f"{BASE}/xml", exist_ok=True)

HEADERS = {"User-Agent": "AcademicIntegrityAudit/2.0 (mailto:audit@research-integrity.org)"}
DOI_RE = re.compile(r"(10\.\d{4,9}/[^\s,;\"'<>\]\)]+)", re.I)

PRIOR_R2_EXCL_DIRS = [
    "/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs",
    "/home/auditor/10T3/paper_audit/cluster_C45_ibp_pku_tierA",
    "/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds",
    "/home/auditor/10T3/paper_audit/hunt_c9_hospital_jieqing",
    "/home/auditor/10T3/paper_audit/cluster_C33_tierA_batch2",
]


def norm_doi(val):
    if not val:
        return ""
    m = DOI_RE.search(str(val))
    return m.group(1).strip().rstrip(".,;)]}").lower() if m else ""


def load_retraction_watch():
    rw_dois, rw_pmids = set(), set()
    if not os.path.exists(RW_DB):
        return rw_dois, rw_pmids
    con = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    cur = con.cursor()
    cols = [r[1] for r in cur.execute("PRAGMA table_info(retractions)").fetchall()]
    doi_col = next((c for c in cols if "originalpaperdoi" in c.lower()), None)
    pm_col = next((c for c in cols if "originalpaperpubmedid" in c.lower()), None)
    if doi_col and pm_col:
        for d, pm in cur.execute(f"SELECT {doi_col}, {pm_col} FROM retractions"):
            nd = norm_doi(d)
            if nd:
                rw_dois.add(nd)
            if pm and str(pm).strip().isdigit() and int(str(pm).strip()) > 0:
                rw_pmids.add(str(pm).strip())
    con.close()
    return rw_dois, rw_pmids


def load_all_exclusions():
    excl_pmids = {}
    excl_dois = {}

    def add(pm, doi, tag):
        if pm:
            s = re.sub(r"\D", "", str(pm))
            if 7 <= len(s) <= 9:
                excl_pmids.setdefault(s, set()).add(tag)
        nd = norm_doi(doi)
        if nd:
            excl_dois.setdefault(nd, set()).add(tag)

    # 1. Local uploaded exclusions JSON
    jpath = f"{BASE}/c52_exclusions.json"
    if os.path.exists(jpath):
        d = json.load(open(jpath))
        for k, vs in d.get("excluded_pmids", {}).items():
            for v in vs:
                add(k, "", v)
        for k, vs in d.get("excluded_dois", {}).items():
            for v in vs:
                add("", k, v)

    # 2. Remote R2 prior cluster dirs (C8, C45, C46, Agent20, C33)
    for rdir in PRIOR_R2_EXCL_DIRS:
        if not os.path.isdir(rdir):
            continue
        tag = os.path.basename(rdir)
        for fn in os.listdir(rdir):
            if not fn.endswith((".csv", ".json")):
                continue
            if "forensic_battery" in fn or "pubmed_forename" in fn:
                continue
            fp = os.path.join(rdir, fn)
            if os.path.getsize(fp) > 15_000_000:
                continue
            try:
                if fn.endswith(".csv"):
                    with open(fp, encoding="utf-8-sig", errors="ignore") as f:
                        for row in csv.DictReader(f):
                            add(row.get("pmid") or row.get("PMID"), row.get("doi") or row.get("DOI"), tag)
                else:
                    txt = open(fp, encoding="utf-8", errors="ignore").read()
                    for m in DOI_RE.finditer(txt):
                        add("", m.group(1), tag)
                    for m in re.finditer(r'"pmid"\s*:\s*"?(\d{7,9})"?', txt, re.I):
                        add(m.group(1), "", tag)
            except Exception:
                pass

    # Explicit Seeds (always excluded from NEW counts!)
    add("", "10.1038/s42255-024-01041-8", "SEED1_Agent20_NatMetab2024")
    add("39196139", "10.1038/s44161-023-00364-1", "SEED2_C33_NatCardiovascRes2023")
    return excl_pmids, excl_dois


def pubmed_esearch(query, retmax=1000):
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    for attempt in range(4):
        try:
            r = requests.get(
                url,
                params={"db": "pubmed", "term": query, "retmax": retmax, "retmode": "json", "sort": "pub+date"},
                headers=HEADERS,
                timeout=30,
            )
            if r.status_code == 200:
                return r.json().get("esearchresult", {}).get("idlist", [])
        except Exception as e:
            print(f"  esearch retry {attempt+1}: {e}")
        time.sleep(1.5 * (attempt + 1))
    return []


def pubmed_efetch_batch(pmids):
    meta = {}
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    pmids = sorted(set(pmids))
    for i in range(0, len(pmids), 200):
        chunk = pmids[i : i + 200]
        for attempt in range(4):
            try:
                r = requests.post(
                    url,
                    data={"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"},
                    headers=HEADERS,
                    timeout=40,
                )
                if r.status_code == 200:
                    root = ET.fromstring(r.content)
                    for art in root.findall(".//PubmedArticle"):
                        pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
                        title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
                        journal = (art.findtext(".//Journal/Title") or art.findtext(".//MedlineJournalInfo/MedlineTA") or "").strip()
                        iso_j = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//MedlineJournalInfo/MedlineTA") or "").strip()
                        # Year
                        yr = 0
                        for ytxt in [
                            art.findtext(".//Journal/JournalIssue/PubDate/Year"),
                            art.findtext(".//Article/ArticleDate/Year"),
                            art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate"),
                        ]:
                            if ytxt:
                                ym = re.search(r"(20\d{2}|19\d{2})", ytxt)
                                if ym:
                                    yr = int(ym.group(1))
                                    break
                        # IDs
                        doi, pmcid = "", ""
                        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                            t = (aid.attrib.get("IdType") or "").lower()
                            if t == "doi" and not doi:
                                doi = norm_doi(aid.text)
                            elif t == "pmc" and not pmcid:
                                pmcid = (aid.text or "").strip().upper()
                        # Types & comments
                        pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
                        comments = []
                        is_retracted = any("retract" in pt.lower() for pt in pub_types)
                        has_erratum = False
                        for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                            rt = (cc.attrib.get("RefType") or "").strip()
                            rs = (cc.findtext("RefSource") or "").strip()
                            comments.append(f"{rt}:{rs}")
                            if "retractionin" in rt.lower():
                                is_retracted = True
                            if "erratumin" in rt.lower() or "expressionofconcernin" in rt.lower():
                                has_erratum = True
                        # Authors
                        authors = []
                        for idx, au in enumerate(art.findall(".//AuthorList/Author"), 1):
                            ln = (au.findtext("LastName") or "").strip()
                            fn = (au.findtext("ForeName") or "").strip()
                            orc = ""
                            for ident in au.findall("Identifier"):
                                if (ident.attrib.get("Source") or "").upper() == "ORCID":
                                    orc = (ident.text or "").replace("https://orcid.org/", "").replace("http://orcid.org/", "").strip()
                            affs = [a.text.strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
                            aff_joined = " ; ".join(affs)
                            has_email = "@" in aff_joined
                            authors.append({
                                "pos": idx, "last": ln, "fore": fn, "orcid": orc,
                                "affs": affs, "aff_l": aff_joined.lower(), "has_email": has_email
                            })
                        meta[pmid] = {
                            "pmid": pmid, "pmcid": pmcid, "doi": doi, "pub_year": yr,
                            "journal": journal, "iso_journal": iso_j, "title": title,
                            "pub_types": pub_types, "comments": comments,
                            "is_retracted": is_retracted, "has_erratum": has_erratum,
                            "n_authors": len(authors), "authors": authors,
                        }
                    break
            except Exception as e:
                print(f"  efetch chunk {i} err: {e}")
            time.sleep(1.5 * (attempt + 1))
        time.sleep(0.35)
    return meta


def is_notice_or_review(m):
    pts = [p.lower() for p in m["pub_types"]]
    bad_pt = ["published erratum", "retraction of publication", "retracted publication",
              "editorial", "comment", "letter", "review", "systematic review",
              "meta-analysis", "news", "biography", "autobiography", "corrigendum", "guideline"]
    if any(b in pt for pt in pts for b in bad_pt):
        # Allow original Research Letters in Nature (often tagged Journal Article, not Review; if Letter AND no Research Support / Journal Article, skip)
        if any(b in pt for pt in pts for b in ["published erratum", "retraction", "editorial", "comment", "review", "news", "corrigendum"]):
            return True
    tl = m["title"].lower()
    if tl.startswith(("author correction:", "publisher correction:", "correction:", "erratum", "retraction", "corrigendum", "response to ", "comment on ", "reply to ")):
        return True
    return False


# Strict exact-PI disambiguators
def match_changtao_jiang(m):
    for a in m["authors"]:
        if a["last"].lower() == "jiang":
            fn = a["fore"].lower().replace(".", "").strip()
            if a["orcid"].upper() == "0000-0002-5206-2372" or fn in ("changtao", "chang-tao", "chang tao"):
                return a
            if fn in ("c", "c t", "ct") and any(k in a["aff_l"] for k in ["peking university", "bjmu", "physiology"]):
                return a
    return None


def match_wei_kong_or_yi_fu(m):
    best = None
    pku_kw = ["peking university", "bjmu", "beijing medical", "vascular homeostasis", "physiology and pathophysiology"]
    for a in m["authors"]:
        ln = a["last"].lower()
        fn = a["fore"].lower().replace(".", "").strip()
        if ln == "kong":
            if a["orcid"].upper() == "0000-0001-6720-6810" or (fn == "wei" and any(k in a["aff_l"] for k in pku_kw)):
                best = a
                break
        if ln == "fu":
            if a["orcid"].upper() == "0000-0002-8832-9331" or (fn == "yi" and any(k in a["aff_l"] for k in pku_kw)):
                if best is None:
                    best = a
    return best


def match_jie_qiao_pku3h(m):
    pku3_kw = ["peking university third hospital", "third hospital, peking university", "third hospital of peking university",
               "reproductive medicine", "peking university health science", "bjmu", "qiao@bjmu", "jie.qiao", "yanlipang", "roseli"]
    for a in m["authors"]:
        ln = a["last"].lower()
        fn = a["fore"].lower().replace(".", "").strip()
        if ln == "qiao" and fn == "jie" and any(k in a["aff_l"] for k in pku3_kw):
            return a
        if ln == "pang" and fn in ("yanli", "yan-li", "yan li") and any(k in a["aff_l"] for k in pku3_kw):
            return a
        if ln == "li" and fn == "rong" and ("third hospital" in a["aff_l"] or "reproductive" in a["aff_l"]) and ("peking university" in a["aff_l"] or "bjmu" in a["aff_l"]):
            return a
    return None


def has_yang_yu_pku3h(m):
    for a in m["authors"]:
        if a["last"].lower() == "yu" and a["fore"].lower().replace(".", "").strip() == "yang":
            if any(k in a["aff_l"] for k in ["peking university", "third hospital", "reproductive", "bjmu"]):
                return True
    return False


def has_excluded_ring3_pi(m):
    if match_changtao_jiang(m) or match_wei_kong_or_yi_fu(m) or match_jie_qiao_pku3h(m) or has_yang_yu_pku3h(m):
        return True
    # Also exclude Jun Zhu (C46 PKU Cancer Hospital) or any PKU Cancer Hospital led paper
    for a in m["authors"]:
        ln = a["last"].lower()
        fn = a["fore"].lower().replace(".", "").strip()
        if ln == "zhu" and fn == "jun" and ("peking university" in a["aff_l"] or "cancer" in a["aff_l"]):
            return True
    return False


def is_led_by_pku_hsc_or_affil_hosp(m):
    """Ring-3 strict requirement: last or email-bearing corresponding author is at PKU HSC / PKU 1st / 3rd / People's Hospital (NOT PKU Cancer Hosp, NOT PKU Main Campus SLS)."""
    aus = m["authors"]
    if not aus:
        return False
    senior = [a for a in aus if a["pos"] >= len(aus) - 2 or a["has_email"]]
    good_kw = [
        "peking university health science center",
        "health science center, peking university",
        "peking university first hospital",
        "peking university third hospital",
        "peking university people's hospital",
        "peking university peoples hospital",
        "bjmu.edu.cn",
        "pkufh",
        "pku3h",
        "pkuph",
    ]
    bad_kw = ["cancer hospital", "school of oncology", "beijing cancer"]
    for a in senior:
        al = a["aff_l"]
        if any(bk in al for bk in bad_kw):
            continue
        if any(gk in al for gk in good_kw):
            return True
    return False


def compute_pi_role(a, n_authors):
    pos = a["pos"]
    is_corr = (pos == n_authors) or a["has_email"] or (pos >= max(1, n_authors - 1) and n_authors >= 4 and a["has_email"])
    if pos == n_authors:
        role = f"last_corr({pos}/{n_authors})" if a["has_email"] else f"last({pos}/{n_authors})"
    elif pos == 1:
        role = f"first({pos}/{n_authors})"
    elif a["has_email"]:
        role = f"co_corr({pos}/{n_authors})"
    else:
        role = f"coauthor({pos}/{n_authors})"
    return role, is_corr


def download_oa_xml(lab_id, pmcid):
    if not pmcid:
        return ""
    out_dir = f"{BASE}/xml/{lab_id}"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/{pmcid}.xml"
    if os.path.exists(out_path) and os.path.getsize(out_path) > 500:
        return out_path
    urls = [
        f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML",
        f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml",
    ]
    for u in urls:
        try:
            r = requests.get(u, headers=HEADERS, timeout=25)
            if r.status_code == 200 and len(r.content) > 800 and (b"<article" in r.content[:2000] or b"<pmc-articleset" in r.content[:2000]):
                with open(out_path, "wb") as f:
                    f.write(r.content)
                return out_path
        except Exception:
            pass
    return ""


def save_xlsx_or_extract_zip(content, orig_name, out_dir, url_src):
    saved = []
    safe_base = re.sub(r"[^A-Za-z0-9._-]+", "_", orig_name)
    if safe_base.lower().endswith((".xlsx", ".xls")):
        if len(content) < 500:
            return saved
        out_p = os.path.join(out_dir, safe_base)
        if not os.path.exists(out_p):
            with open(out_p, "wb") as f:
                f.write(content)
        saved.append({"filename": safe_base, "path": out_p, "size": len(content), "source": url_src})
    elif safe_base.lower().endswith(".zip") or content[:2] == b"PK":
        try:
            with zipfile.ZipFile(io.BytesIO(content)) as z:
                for zi in z.infolist():
                    if zi.is_dir():
                        continue
                    bn = os.path.basename(zi.filename)
                    if bn.startswith("._") or "__MACOSX" in zi.filename:
                        continue
                    if bn.lower().endswith((".xlsx", ".xls")) and 500 <= zi.file_size <= 80_000_000:
                        data = z.read(zi)
                        clean_bn = re.sub(r"[^A-Za-z0-9._-]+", "_", bn)
                        out_p = os.path.join(out_dir, clean_bn)
                        if os.path.exists(out_p) and os.path.getsize(out_p) != len(data):
                            h = hashlib.md5(zi.filename.encode()).hexdigest()[:6]
                            root, ext = os.path.splitext(clean_bn)
                            clean_bn = f"{root}_{h}{ext}"
                            out_p = os.path.join(out_dir, clean_bn)
                        if not os.path.exists(out_p):
                            with open(out_p, "wb") as f:
                                f.write(data)
                        saved.append({"filename": clean_bn, "path": out_p, "size": len(data), "source": f"{url_src}::{bn}"})
        except Exception:
            pass
    return saved


def harvest_paper_files(paper):
    """Download OA XML + ALL open .xlsx/.xls (incl. inside .zip bundles) for one paper."""
    lab_id = paper["lab_id"]
    pmid = paper["pmid"]
    pmcid = paper["pmcid"]
    doi = paper["doi"]
    out_dir = f"{BASE}/xlsx/{lab_id}/PMID_{pmid}"

    # 1. OA XML
    xml_path = download_oa_xml(lab_id, pmcid) if pmcid else ""
    paper["xml_path"] = xml_path

    # Reuse existing downloaded xlsx files if already present
    existing = []
    if os.path.isdir(out_dir):
        for fn in sorted(os.listdir(out_dir)):
            if fn.lower().endswith((".xlsx", ".xls")):
                fp = os.path.join(out_dir, fn)
                if os.path.getsize(fp) >= 500:
                    existing.append({"filename": fn, "path": fp, "size": os.path.getsize(fp), "source": "disk_cache"})
    if existing:
        paper["xlsx_files"] = existing
        paper["channels"] = ["disk_cache"]
        return paper

    saved = []
    channels = []

    # 2. Channel A: Springer / Nature Portfolio (10.1038/, 10.1186/, 10.1007/)
    if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        try:
            art_url = f"https://doi.org/{doi}"
            r = requests.get(art_url, headers=HEADERS, timeout=20, allow_redirects=True)
            if r.status_code == 200 and len(r.text) > 2000:
                # Find all media.springernature.com / static-content.springer.com .xlsx/.xls/.zip links
                links = set(re.findall(
                    r'https?://(?:static-content\.springer\.com|media\.springernature\.com)/esm/[^\s"\'<>]+?\.(?:xlsx|xls|zip)',
                    r.text, re.I
                ))
                if links:
                    os.makedirs(out_dir, exist_ok=True)
                    channels.append("springer_nature_esm")
                    for lk in sorted(links):
                        try:
                            rr = requests.get(lk, headers=HEADERS, timeout=30, stream=True)
                            if rr.status_code == 200:
                                clen = int(rr.headers.get("Content-Length", "0") or 0)
                                if clen > 80_000_000:
                                    continue
                                raw = rr.content
                                bn = os.path.basename(lk.split("?")[0])
                                saved.extend(save_xlsx_or_extract_zip(raw, bn, out_dir, lk))
                        except Exception:
                            pass
        except Exception:
            pass

    # 3. Channel B: OA XML -> inspect supp links + Europe PMC supplementaryFiles ZIP (gated ONLY if XML mentions xls/xlsx/source data!)
    if not saved and pmcid and xml_path and os.path.exists(xml_path):
        xtxt = open(xml_path, errors="ignore").read()
        has_xls_hint = bool(re.search(r"\.xlsx?\b|source\s*data|supplementary\s+data|mmc\d+\.xlsx?", xtxt, re.I))
        # Also check direct hrefs in XML
        xls_hrefs = set(re.findall(r'xlink:href="([^"]+\.xlsx?)"', xtxt, re.I))
        if xls_hrefs or has_xls_hint:
            # Try Europe PMC supplementaryFiles ZIP (capped at 75 MB)
            try:
                epmc_u = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
                r = requests.get(epmc_u, headers=HEADERS, timeout=35, stream=True)
                if r.status_code == 200:
                    clen = int(r.headers.get("Content-Length", "0") or 0)
                    if clen <= 75_000_000:
                        buf = bytearray()
                        too_big = False
                        for chunk in r.iter_content(chunk_size=131072):
                            buf.extend(chunk)
                            if len(buf) > 75_000_000:
                                too_big = True
                                break
                        if not too_big and len(buf) > 100:
                            os.makedirs(out_dir, exist_ok=True)
                            got = save_xlsx_or_extract_zip(bytes(buf), f"{pmcid}_supp.zip", out_dir, epmc_u)
                            if got:
                                saved.extend(got)
                                channels.append("epmc_supp_zip")
            except Exception:
                pass
            # Also try direct PMC S3 / NCBI bin if specific filename found and still empty
            if not saved and xls_hrefs:
                for href in sorted(xls_hrefs)[:12]:
                    fn = os.path.basename(href)
                    for u in [
                        f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid.replace('PMC','')}/bin/{fn}",
                        f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{fn}",
                    ]:
                        try:
                            rr = requests.get(u, headers=HEADERS, timeout=20)
                            if rr.status_code == 200 and len(rr.content) >= 500 and (rr.content[:2] == b"PK" or rr.content[:4] == b"\xd0\xcf\x11\xe0"):
                                os.makedirs(out_dir, exist_ok=True)
                                saved.extend(save_xlsx_or_extract_zip(rr.content, fn, out_dir, u))
                                channels.append("pmc_bin")
                                break
                        except Exception:
                            pass

    # Clean empty dir if nothing saved
    if not saved and os.path.isdir(out_dir) and not os.listdir(out_dir):
        try:
            os.rmdir(out_dir)
        except Exception:
            pass

    # Dedup saved list by path
    uniq = {}
    for s in saved:
        uniq[s["path"]] = s
    paper["xlsx_files"] = list(uniq.values())
    paper["channels"] = sorted(set(channels))
    return paper


def main():
    t0 = time.time()
    print("=== C52 PHASE 1: LOADING RETRACTION WATCH & PRIOR EXCLUSIONS ===")
    rw_dois, rw_pmids = load_retraction_watch()
    excl_pmids, excl_dois = load_all_exclusions()
    print(f"Loaded RW: {len(rw_dois)} DOIs, {len(rw_pmids)} PMIDs | Exclusions: {len(excl_pmids)} PMIDs, {len(excl_dois)} DOIs")

    # 1. PubMed ESearch for Ring-1A, Ring-1B, Ring-1C, Ring-3
    q_r1a = '("0000-0002-5206-2372"[auid] OR "Jiang, Changtao"[Author] OR "Jiang, Chang-Tao"[Author]) AND 2018:2026[dp]'
    q_r1b = '("0000-0001-6720-6810"[auid] OR ("Kong, Wei"[Author] AND ("Peking University"[Affiliation] OR "bjmu"[Affiliation] OR "Beijing"[Affiliation])) OR "0000-0002-8832-9331"[auid] OR ("Fu, Yi"[Author] AND ("Peking University"[Affiliation] OR "bjmu"[Affiliation]))) AND 2018:2026[dp]'
    q_r1c = '(("Qiao, Jie"[Author] OR "Pang, Yanli"[Author] OR "Pang, Yan-Li"[Author] OR "Li, Rong"[Author]) AND ("Peking University Third Hospital"[Affiliation] OR ("Third Hospital"[Affiliation] AND "Peking University"[Affiliation]))) AND 2018:2026[dp]'
    q_r3  = '(("Peking University Health Science Center"[Affiliation] OR "Peking University First Hospital"[Affiliation] OR "Peking University Third Hospital"[Affiliation] OR "Peking University People\'s Hospital"[Affiliation]) AND ("Nature"[Journal] OR "Nat Commun"[Journal] OR "Nat Med"[Journal] OR "Nat Cell Biol"[Journal] OR "Nat Metab"[Journal] OR "Nat Immunol"[Journal] OR "Nat Cancer"[Journal] OR "Nat Struct Mol Biol"[Journal] OR "Nat Cardiovasc Res"[Journal] OR "Nat Aging"[Journal] OR "Nat Chem Biol"[Journal] OR "Nat Microbiol"[Journal] OR "Cell Discov"[Journal] OR "Signal Transduct Target Ther"[Journal] OR "Nat Genet"[Journal] OR "Nat Neurosci"[Journal])) AND 2021:2026[dp]'

    pm_r1a = pubmed_esearch(q_r1a, 500)
    pm_r1b = pubmed_esearch(q_r1b, 500)
    pm_r1c = pubmed_esearch(q_r1c, 1000)
    pm_r3  = pubmed_esearch(q_r3, 500)
    print(f"Raw PubMed ESearch hits: R1A(Changtao Jiang)={len(pm_r1a)}, R1B(Wei Kong/Yi Fu)={len(pm_r1b)}, R1C(Jie Qiao/Pang/Li)={len(pm_r1c)}, R3(PKU HSC Baseline)={len(pm_r3)}")

    all_pmids = sorted(set(pm_r1a + pm_r1b + pm_r1c + pm_r3))
    print(f"Fetching PubMed EFetch metadata for {len(all_pmids)} unique PMIDs...")
    pmeta = pubmed_efetch_batch(all_pmids)
    with open(f"{BASE}/pubmed_raw_meta.json", "w") as f:
        json.dump(pmeta, f)
    print(f"Fetched {len(pmeta)} PubMed XML records in {time.time()-t0:.1f}s")

    # 2. Strict Filtering & Cohort Assignment (zero overlap, zero homonyms, exact exclusion logging!)
    stats = {}
    ring1_assigned_pmids = set()
    ring1_assigned_dois = set()
    papers_to_harvest = []
    seed_audit_log = []

    def process_ring1(lab_id, label, raw_list, matcher_fn, excl_yang_yu=False):
        st = {
            "lab_id": lab_id, "label": label, "ring": "Ring1",
            "raw_pubmed_hits": len(raw_list), "excl_homonym": 0, "excl_year": 0,
            "excl_notice_review": 0, "excl_retracted": 0, "excl_yang_yu_c8": 0,
            "excl_prior_c8_c33_c45_c46_agent20": 0, "excl_within_c52_r1_overlap": 0,
            "kept_unretracted": 0, "kept_nature_1038": 0, "kept_with_pmcid": 0,
        }
        kept = []
        for pm in raw_list:
            m = pmeta.get(pm)
            if not m:
                continue
            if not (2018 <= m["pub_year"] <= 2026):
                st["excl_year"] += 1
                continue
            pi_au = matcher_fn(m)
            if not pi_au:
                st["excl_homonym"] += 1
                continue
            if is_notice_or_review(m):
                st["excl_notice_review"] += 1
                continue
            if m["is_retracted"] or (m["doi"] and m["doi"] in rw_dois) or (pm in rw_pmids):
                st["excl_retracted"] += 1
                continue
            if excl_yang_yu and has_yang_yu_pku3h(m):
                st["excl_yang_yu_c8"] += 1
                continue
            # Check prior cluster / seed exclusions
            if pm in excl_pmids or (m["doi"] and m["doi"] in excl_dois):
                srcs = sorted(set(excl_pmids.get(pm, set())) | set(excl_dois.get(m["doi"], set())))
                if any("SEED" in s for s in srcs):
                    seed_audit_log.append({"lab_id": lab_id, "pmid": pm, "doi": m["doi"], "journal": m["journal"], "year": m["pub_year"], "sources": srcs})
                st["excl_prior_c8_c33_c45_c46_agent20"] += 1
                continue
            # Check within-C52 Ring-1 overlap
            if pm in ring1_assigned_pmids or (m["doi"] and m["doi"] in ring1_assigned_dois):
                st["excl_within_c52_r1_overlap"] += 1
                # Tag existing entry as shared across Ring-1 labs!
                for ex in papers_to_harvest:
                    if ex["pmid"] == pm or (m["doi"] and ex["doi"] == m["doi"]):
                        ex.setdefault("shared_ring1_labs", []).append(lab_id)
                continue

            ring1_assigned_pmids.add(pm)
            if m["doi"]:
                ring1_assigned_dois.add(m["doi"])
            role, is_corr = compute_pi_role(pi_au, m["n_authors"])
            st["kept_unretracted"] += 1
            if m["doi"].startswith("10.1038/"):
                st["kept_nature_1038"] += 1
            if m["pmcid"]:
                st["kept_with_pmcid"] += 1
            rec = {
                "ring": "Ring1", "lab_id": lab_id, "pi_matched": f"{pi_au['fore']} {pi_au['last']}",
                "pi_role": role, "pi_is_corr": is_corr, "shared_ring1_labs": [],
                "pmid": pm, "pmcid": m["pmcid"], "doi": m["doi"], "pub_year": m["pub_year"],
                "journal": m["journal"], "title": m["title"], "has_erratum": m["has_erratum"],
                "n_authors": m["n_authors"],
            }
            kept.append(rec)
            papers_to_harvest.append(rec)
        stats[lab_id] = st
        print(f"  {lab_id:18s}: raw={st['raw_pubmed_hits']:3d} | hom={st['excl_homonym']:3d} | rev/not={st['excl_notice_review']:3d} | ret={st['excl_retracted']} | yang_yu={st['excl_yang_yu_c8']:2d} | prior={st['excl_prior_c8_c33_c45_c46_agent20']:2d} | r1_ovl={st['excl_within_c52_r1_overlap']:2d} -> KEPT={st['kept_unretracted']:3d} (10.1038={st['kept_nature_1038']:2d}, pmcid={st['kept_with_pmcid']:3d})")
        return kept

    process_ring1("changtao_jiang", "Changtao Jiang (姜长涛, PKU HSC)", pm_r1a, match_changtao_jiang, excl_yang_yu=False)
    process_ring1("wei_kong_yi_fu", "Wei Kong & Yi Fu (孔炜/付毅, PKU HSC)", pm_r1b, match_wei_kong_or_yi_fu, excl_yang_yu=False)
    process_ring1("jie_qiao_pku3h", "Jie Qiao / Yanli Pang / Rong Li (PKU 3rd Hosp)", pm_r1c, match_jie_qiao_pku3h, excl_yang_yu=True)

    # 3. Ring-3 Independent PKU HSC / PKU 1st/3rd/People's Hospital Baseline (2021-2026)
    st_r3 = {
        "lab_id": "pku_hsc_ring3_baseline", "label": "PKU HSC & Affiliated Hospitals Independent Ring-3 Baseline", "ring": "Ring3",
        "raw_pubmed_hits": len(pm_r3), "excl_not_pku_hsc_led": 0, "excl_ring1_or_c8_c46_pi": 0,
        "excl_notice_review": 0, "excl_retracted": 0, "excl_prior_clusters": 0,
        "eligible_pool": 0, "attempted_for_target_30_excel": 0,
    }
    r3_candidates = []
    for pm in pm_r3:
        m = pmeta.get(pm)
        if not m:
            continue
        if not (2021 <= m["pub_year"] <= 2026):
            continue
        if is_notice_or_review(m):
            st_r3["excl_notice_review"] += 1
            continue
        if m["is_retracted"] or (m["doi"] and m["doi"] in rw_dois) or (pm in rw_pmids):
            st_r3["excl_retracted"] += 1
            continue
        if has_excluded_ring3_pi(m):
            st_r3["excl_ring1_or_c8_c46_pi"] += 1
            continue
        if pm in excl_pmids or (m["doi"] and m["doi"] in excl_dois) or pm in ring1_assigned_pmids or (m["doi"] and m["doi"] in ring1_assigned_dois):
            st_r3["excl_prior_clusters"] += 1
            continue
        if not is_led_by_pku_hsc_or_affil_hosp(m):
            st_r3["excl_not_pku_hsc_led"] += 1
            continue
        last_au = m["authors"][-1]
        r3_candidates.append({
            "ring": "Ring3", "lab_id": "pku_hsc_ring3_baseline",
            "pi_matched": f"{last_au['fore']} {last_au['last']}",
            "pi_role": f"independent_last({last_au['pos']}/{m['n_authors']})", "pi_is_corr": True,
            "shared_ring1_labs": [], "pmid": pm, "pmcid": m["pmcid"], "doi": m["doi"],
            "pub_year": m["pub_year"], "journal": m["journal"], "title": m["title"],
            "has_erratum": m["has_erratum"], "n_authors": m["n_authors"],
            "last_aff": last_au["affs"][0] if last_au["affs"] else "",
        })
    # Sort Ring-3 candidates deterministically by (pub_year desc, pmid desc) — unbiased recent Nature-family PKU HSC sample!
    r3_candidates.sort(key=lambda x: (x["pub_year"], int(x["pmid"])), reverse=True)
    st_r3["eligible_pool"] = len(r3_candidates)
    print(f"  pku_hsc_ring3     : raw={st_r3['raw_pubmed_hits']:3d} | not_led={st_r3['excl_not_pku_hsc_led']:3d} | r1/c8/c46={st_r3['excl_ring1_or_c8_c46_pi']:3d} | prior={st_r3['excl_prior_clusters']:2d} -> ELIGIBLE={len(r3_candidates)}")

    # 4. Harvest ALL Ring-1 candidate papers (all 10.1038/ + all PMCID papers!) in parallel
    # Non-OA/non-10.1038 papers without PMCID go straight to need_institutional_pdf.csv!
    r1_harvest_queue = []
    need_pdf_rows = []
    for rec in papers_to_harvest:
        if rec["doi"].startswith(("10.1038/", "10.1186/", "10.1007/")) or rec["pmcid"]:
            r1_harvest_queue.append(rec)
        else:
            need_pdf_rows.append({
                "ring": rec["ring"], "lab_id": rec["lab_id"], "pi_matched": rec["pi_matched"],
                "pi_role": rec["pi_role"], "pi_is_corr": rec["pi_is_corr"],
                "pmid": rec["pmid"], "pmcid": rec["pmcid"], "doi": rec["doi"],
                "pub_year": rec["pub_year"], "journal": rec["journal"], "title": rec["title"],
                "reason": "no_pmcid_and_non_springer_esm",
            })

    print(f"\nHarvesting Ring-1 open XML/Excel for {len(r1_harvest_queue)} OA/Springer papers ({len(need_pdf_rows)} paywalled non-OA logged)...")
    harvested_r1 = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        futs = [ex.submit(harvest_paper_files, rec) for rec in r1_harvest_queue]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            harvested_r1.append(res)
            if not res.get("xlsx_files") and not res.get("xml_path"):
                need_pdf_rows.append({
                    "ring": res["ring"], "lab_id": res["lab_id"], "pi_matched": res["pi_matched"],
                    "pi_role": res["pi_role"], "pi_is_corr": res["pi_is_corr"],
                    "pmid": res["pmid"], "pmcid": res["pmcid"], "doi": res["doi"],
                    "pub_year": res["pub_year"], "journal": res["journal"], "title": res["title"],
                    "reason": "paywalled_no_open_xlsx_or_xml",
                })

    # 5. Harvest Ring-3 Baseline in deterministic batches until we get 30 open-Excel papers!
    print(f"\nHarvesting Ring-3 Independent PKU HSC Baseline (target=30 open-Excel papers from {len(r3_candidates)} eligible)...")
    harvested_r3_xlsx = []
    r3_idx = 0
    while len(harvested_r3_xlsx) < 30 and r3_idx < len(r3_candidates):
        batch = r3_candidates[r3_idx : r3_idx + 18]
        r3_idx += len(batch)
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            results = list(ex.map(harvest_paper_files, batch))
        for res in results:
            if res.get("xlsx_files"):
                harvested_r3_xlsx.append(res)
                if len(harvested_r3_xlsx) >= 30:
                    break
    st_r3["attempted_for_target_30_excel"] = r3_idx
    st_r3["kept_unretracted"] = len(harvested_r3_xlsx)
    stats["pku_hsc_ring3_baseline"] = st_r3

    # Combine manifest
    full_manifest = harvested_r1 + harvested_r3_xlsx

    # Save need_institutional_pdf.csv
    need_fields = ["ring", "lab_id", "pi_matched", "pi_role", "pi_is_corr", "pmid", "pmcid", "doi", "pub_year", "journal", "title", "reason"]
    with open(f"{BASE}/need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=need_fields)
        w.writeheader()
        w.writerows(need_pdf_rows)

    # Summary print
    by_lab = defaultdict(list)
    for p in full_manifest:
        by_lab[p["lab_id"]].append(p)
    print(f"\n=== C52 PHASE 1 COMPLETE ({time.time()-t0:.1f}s) ===")
    for lid in ["changtao_jiang", "wei_kong_yi_fu", "jie_qiao_pku3h", "pku_hsc_ring3_baseline"]:
        ps = by_lab[lid]
        n_xl = sum(1 for p in ps if p.get("xlsx_files"))
        n_wb = sum(len(p.get("xlsx_files", [])) for p in ps)
        n_xm = sum(1 for p in ps if p.get("xml_path"))
        n_need = sum(1 for r in need_pdf_rows if r["lab_id"] == lid)
        print(f"  {lid:24s} | manifest={len(ps):3d} | open_xlsx_papers={n_xl:3d} (wbs={n_wb:3d}) | xmls={n_xm:3d} | need_pdf={n_need:3d}")
    print(f"  SEEDS LOGGED (excluded from NEW): {len(seed_audit_log)} -> {seed_audit_log}")

    out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "lab_stats": stats,
        "seeds_excluded_from_new": seed_audit_log,
        "manifest": full_manifest,
        "need_institutional_pdf_count": len(need_pdf_rows),
    }
    with open(f"{BASE}/harvest_manifest.json", "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main()

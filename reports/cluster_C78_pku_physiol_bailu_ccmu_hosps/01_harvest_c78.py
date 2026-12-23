#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cluster C78 Phase 1: Strict Disambiguated Harvest + Recursive .zip/.rar Unpacking on R2
Hubs:
  - C78-A: pku_hsc_physiol_ring2 (PKU HSC Dept. of Physiology & Pathophysiology Extended Ring-2:
           Ying Wang, Lemin Zheng, Jichun Yang, Youfei Guan + other PKU HSC Physiology PIs,
           strictly EXCLUDING Changtao Jiang, Wei Kong, Yi Fu, Jie Qiao & C1-C77!)
  - C78-B1: tsinghua_bailu_weiguo (Tsinghua Bai Lu & Wei Guo, excl. C52 PMID 35177657)
  - C78-B2: pkufh_yinmoyang_xtian (PKU First Hosp Yinmo Yang & Xiaodong Tian, excl. C52 PMID 42471321)
  - C78-B3: pkuhsc_weipinggao_wllu (PKU HSC Weiping Gao & Wanliang Lu, excl. C52 PMID 42773108)
  - C78-C: ccmu_hosps_ring3_baseline (CCMU 4 Flagship Hospitals: Xuanwu, Tiantan, Friendship, Anzhen;
           25-30 distinct PIs, 2022-2026 Nature/EMBO/JCI/eLife/PLOS open Excel, excl. C44 Rui Chen & C1-C77!)
Also completes & saves CCMU 4-hospital RW SQLite + PubMed 2018-2026 macro telemetry cleanly.
"""

import concurrent.futures
import csv
import hashlib
import io
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict

import requests

BASE = "/home/auditor/10T3/paper_audit/cluster_C78_pku_physiol_bailu_ccmu_hosps"
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
EXCL_JSON = f"{BASE}/c78_exclusions.json"
os.makedirs(f"{BASE}/xlsx", exist_ok=True)
os.makedirs(f"{BASE}/xml", exist_ok=True)

HEADERS = {"User-Agent": "AcademicIntegrityAuditC78/2.1 (mailto:audit@research-integrity.org)"}
DOI_RE = re.compile(r"(10\.\d{4,9}/[^\s,;\"'<>\]\)]+)", re.I)


def norm_doi(val):
    if not val:
        return ""
    m = DOI_RE.search(str(val))
    return m.group(1).strip().rstrip(".,;)]}").lower() if m else ""


def load_retraction_watch():
    """Load exact verified schema columns: original_doi_norm, original_pmid from retractions."""
    rw_dois, rw_pmids = set(), set()
    if not os.path.exists(RW_DB):
        return rw_dois, rw_pmids
    con = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    cur = con.cursor()
    for d, pm, nat in cur.execute("SELECT original_doi_norm, original_pmid, retraction_nature_norm FROM retractions"):
        if (nat or "").lower() not in ("retraction", ""):
            continue
        nd = norm_doi(d)
        if nd:
            rw_dois.add(nd)
        if pm and str(pm).strip().isdigit() and int(str(pm).strip()) > 0:
            rw_pmids.add(str(pm).strip())
    con.close()
    return rw_dois, rw_pmids


def load_c1_c77_exclusions():
    d = json.load(open(EXCL_JSON, encoding="utf-8"))
    excl_pmids = set(d.get("pmids", []))
    excl_dois = {norm_doi(x) for x in d.get("dois", []) if norm_doi(x)}
    # Guarantee C52 seeds & hits are excluded
    for p in ("38769396", "39196139", "36261549", "40049228", "34211180", "38233647", "33219235", "35177657", "42471321", "42773108", "42988808"):
        excl_pmids.add(p)
    for dd in (
        "10.1038/s42255-024-01041-8", "10.1038/s44161-023-00364-1", "10.1038/s41586-022-05299-4",
        "10.1038/s41586-025-08792-8", "10.1038/s42255-021-00421-8", "10.1038/s41564-023-01570-0",
        "10.1038/s41467-020-19691-z", "10.1038/s41467-022-28611-2", "10.1038/s41467-026-75772-5",
        "10.1038/s41467-026-76664-4", "10.1038/s41467-026-78387-y",
    ):
        excl_dois.add(dd)
    return excl_pmids, excl_dois


def pubmed_esearch(query, retmax=500):
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    for attempt in range(5):
        try:
            r = requests.get(
                url,
                params={"db": "pubmed", "term": query, "retmax": retmax, "retmode": "json", "sort": "pub+date"},
                headers=HEADERS,
                timeout=30,
            )
            if r.status_code == 200:
                return r.json().get("esearchresult", {}).get("idlist", [])
            if r.status_code == 429:
                time.sleep(2.0 * (attempt + 1))
                continue
        except Exception as e:
            print(f"  esearch retry {attempt+1}: {e}", flush=True)
        time.sleep(1.2 * (attempt + 1))
    return []


def pubmed_count(query):
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    for attempt in range(5):
        try:
            r = requests.get(
                url,
                params={"db": "pubmed", "term": query, "rettype": "count", "retmode": "json"},
                headers=HEADERS,
                timeout=25,
            )
            if r.status_code == 200:
                return int(r.json().get("esearchresult", {}).get("count", "0"))
            if r.status_code == 429:
                time.sleep(2.5 * (attempt + 1))
                continue
        except Exception:
            pass
        time.sleep(1.5 * (attempt + 1))
    return 0


def pubmed_efetch_batch(pmids):
    meta = {}
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    pmids = sorted(set(pmids))
    for i in range(0, len(pmids), 200):
        chunk = pmids[i : i + 200]
        for attempt in range(5):
            try:
                r = requests.post(
                    url,
                    data={"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"},
                    headers=HEADERS,
                    timeout=45,
                )
                if r.status_code == 429:
                    time.sleep(2.5 * (attempt + 1))
                    continue
                if r.status_code == 200:
                    root = ET.fromstring(r.content)
                    for art in root.findall(".//PubmedArticle"):
                        pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
                        title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
                        journal = (art.findtext(".//Journal/Title") or art.findtext(".//MedlineJournalInfo/MedlineTA") or "").strip()
                        iso_j = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//MedlineJournalInfo/MedlineTA") or "").strip()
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
                        doi, pmcid = "", ""
                        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                            t = (aid.attrib.get("IdType") or "").lower()
                            if t == "doi" and not doi:
                                doi = norm_doi(aid.text)
                            elif t == "pmc" and not pmcid:
                                pmcid = (aid.text or "").strip().upper()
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
                            authors.append({
                                "pos": idx, "last": ln, "fore": fn, "orcid": orc,
                                "affs": affs, "aff_l": aff_joined.lower(), "has_email": "@" in aff_joined,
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
                print(f"  efetch chunk {i} err: {e}", flush=True)
            time.sleep(1.5 * (attempt + 1))
        time.sleep(0.5)
    return meta


def is_notice_or_review(m):
    pts = [p.lower() for p in m["pub_types"]]
    if any(b in pt for pt in pts for b in ["published erratum", "retraction", "editorial", "comment", "review", "news", "corrigendum", "meta-analysis", "guideline"]):
        return True
    tl = m["title"].lower()
    if tl.startswith(("author correction:", "publisher correction:", "correction:", "erratum", "retraction", "corrigendum", "response to ", "comment on ", "reply to ")):
        return True
    return False


# ---------------------------------------------------------------------------
# Strict Exact-PI & Exclusion Predicates for C78 Hubs
# ---------------------------------------------------------------------------
def has_c52_core_pi(m):
    """True if paper includes Changtao Jiang, Wei Kong, Yi Fu, or Jie Qiao (PKU HSC / PKU3H)."""
    pku_kw = ["peking university", "bjmu", "beijing medical", "physiology", "third hospital", "vascular homeostasis", "reproductive"]
    for a in m["authors"]:
        ln = a["last"].lower().strip()
        fn = a["fore"].lower().replace(".", "").replace("-", " ").strip()
        fn_c = fn.replace(" ", "")
        al = a["aff_l"]
        if ln == "jiang" and (fn_c == "changtao" or a["orcid"].upper() == "0000-0002-5206-2372"):
            return True
        if ln == "kong" and (a["orcid"].upper() == "0000-0001-6720-6810" or (fn == "wei" and any(k in al for k in pku_kw))):
            return True
        if ln == "fu" and (a["orcid"].upper() == "0000-0002-8832-9331" or (fn == "yi" and any(k in al for k in pku_kw))):
            return True
        if ln == "qiao" and fn == "jie" and any(k in al for k in pku_kw):
            return True
    return False


def match_pku_physiol_ring2(m):
    """Hub C78-A: Ying Wang (PKU HSC), Lemin Zheng, Jichun Yang, Youfei Guan, or other PKU HSC Dept. of Physiology PIs — strictly WITHOUT Changtao Jiang/Wei Kong/Yi Fu/Jie Qiao!"""
    if has_c52_core_pi(m):
        return None, ""
    pku_kw = ["peking university", "bjmu", "beijing medical", "health science center"]
    # Priority named PIs
    for a in m["authors"]:
        ln = a["last"].lower().strip()
        fn = a["fore"].lower().replace(".", "").replace("-", " ").strip()
        fn_c = fn.replace(" ", "")
        al = a["aff_l"]
        is_pku = any(k in al for k in pku_kw)
        if ln == "wang" and fn == "ying" and (
            "yw@bjmu.edu.cn" in al or
            (is_pku and any(k in al for k in ["immunology", "basic medical", "health science", "human disease genomics", "physiology"]))
        ):
            return a, "Ying Wang (PKU HSC)"
        if ln == "zheng" and fn_c == "lemin" and (is_pku or "cardiovascular" in al or "beijing tiantan" in al):
            return a, "Lemin Zheng (PKU HSC)"
        if ln == "yang" and fn_c == "jichun" and (is_pku or "physiology" in al or "diabetes" in al):
            return a, "Jichun Yang (PKU HSC)"
        if ln == "guan" and fn_c == "youfei" and (is_pku or "dalian medical" in al or "physiology" in al or "kidney" in al):
            return a, "Youfei Guan (PKU HSC/DMU)"
    # Department-wide senior/corresponding author at PKU HSC Dept. of Physiology & Pathophysiology
    aus = m["authors"]
    for a in aus:
        al = a["aff_l"]
        if "physiology and pathophysiology" in al and any(k in al for k in pku_kw):
            if a["pos"] >= max(1, len(aus) - 2) or a["has_email"]:
                return a, f"Other PKU HSC Physiology ({a['fore']} {a['last']})"
    return None, ""


def match_bailu_weiguo(m):
    """Hub C78-B1: Tsinghua Univ Bai Lu & Wei Guo (strict disambiguation!)."""
    thu_kw = ["tsinghua", "bai_lu@tsinghua", "wguo@tsinghua", "mcgovern institute for brain research, tsinghua", "pharmaceutical sciences, tsinghua"]
    has_bailu = None
    has_weiguo = None
    for a in m["authors"]:
        ln = a["last"].lower().strip()
        fn = a["fore"].lower().replace(".", "").replace("-", " ").strip()
        al = a["aff_l"]
        if ln == "lu" and fn == "bai" and ("tsinghua" in al or "bai_lu@" in al or "mcgovern" in al):
            has_bailu = a
        if ln == "guo" and fn == "wei" and ("wguo@tsinghua" in al or ("tsinghua" in al and any(k in al for k in ["pharmaceutical", "medicine", "life sciences", "mcgovern", "brain"]))):
            has_weiguo = a
    if has_bailu:
        return has_bailu, "Bai Lu (Tsinghua)"
    if has_weiguo:
        return has_weiguo, "Wei Guo (Tsinghua)"
    return None, ""


def match_yinmoyang_xtian(m):
    """Hub C78-B2: PKU First Hospital Yinmo Yang & Xiaodong Tian."""
    pkufh_kw = ["peking university first hospital", "first hospital, peking university", "pkufh", "yangyinmo", "tianxiaodong", "bjmu.edu.cn", "peking university"]
    for a in m["authors"]:
        ln = a["last"].lower().strip()
        fn = a["fore"].lower().replace(".", "").replace("-", " ").strip()
        fn_c = fn.replace(" ", "")
        al = a["aff_l"]
        if ln == "yang" and fn_c == "yinmo" and any(k in al for k in pkufh_kw):
            return a, "Yinmo Yang (PKU 1st Hosp)"
        if ln == "tian" and fn_c == "xiaodong" and any(k in al for k in ["peking university first hospital", "first hospital", "pkufh", "general surgery", "bjmu"]):
            return a, "Xiaodong Tian (PKU 1st Hosp)"
    return None, ""


def match_weipinggao_wllu(m):
    """Hub C78-B3: PKU HSC Weiping Gao & Wanliang Lu."""
    for a in m["authors"]:
        ln = a["last"].lower().strip()
        fn = a["fore"].lower().replace(".", "").replace("-", " ").strip()
        fn_c = fn.replace(" ", "")
        al = a["aff_l"]
        if ln == "gao" and fn_c == "weiping" and any(k in al for k in ["peking university", "bjmu", "hsc.pku", "tsinghua", "biomedical engineering", "cellular homeostasis"]):
            return a, "Weiping Gao (PKU HSC)"
        if ln == "lu" and fn_c == "wanliang" and any(k in al for k in ["peking university", "bjmu", "luwl@", "pharmaceutical sciences", "state key laboratory of natural"]):
            return a, "Wanliang Lu (PKU HSC)"
    return None, ""


def match_ccmu_flagship_hosp(m):
    """Hub C78-C: Senior/corresponding author led by Xuanwu, Tiantan, Friendship, or Anzhen Hospital (CCMU), strictly excl. C44 Rui Chen!"""
    aus = m["authors"]
    if not aus:
        return None, ""
    # Exclude C44 Rui Chen
    for a in aus:
        if a["last"].lower() == "chen" and a["fore"].lower().replace(".", "").strip() == "rui":
            if "capital medical" in a["aff_l"] or "beijing" in a["aff_l"] or "xuanwu" in a["aff_l"] or "tiantan" in a["aff_l"]:
                return None, ""
    # Exclude if also C52/C78-A/B PI
    if has_c52_core_pi(m):
        return None, ""
    senior = [a for a in aus if a["pos"] == len(aus) or (a["has_email"] and a["pos"] >= max(1, len(aus) - 2))]
    hosp_map = [
        ("Xuanwu Hospital", ["xuanwu hospital"]),
        ("Beijing Tiantan Hospital", ["tiantan hospital"]),
        ("Beijing Friendship Hospital", ["beijing friendship hospital"]),
        ("Beijing Anzhen Hospital", ["anzhen hospital"]),
    ]
    for a in reversed(senior):
        al = a["aff_l"]
        for hname, kws in hosp_map:
            if any(k in al for k in kws):
                return a, hname
    return None, ""


# ---------------------------------------------------------------------------
# Mandatory Recursive .zip / .rar Unpacking + Multi-Publisher Open Excel Downloader
# ---------------------------------------------------------------------------
def save_xlsx_or_extract_archive(content, orig_name, out_dir, url_src, depth=0):
    saved = []
    if depth > 2 or len(content) < 200:
        return saved
    safe_base = re.sub(r"[^A-Za-z0-9._-]+", "_", orig_name)
    low = safe_base.lower()

    # Check direct Excel (.xlsx/.xls) — note .xlsx begins with PK, so check extension FIRST!
    if low.endswith((".xlsx", ".xls", ".xlsm")):
        if len(content) < 500:
            return saved
        out_p = os.path.join(out_dir, safe_base)
        if os.path.exists(out_p) and os.path.getsize(out_p) != len(content):
            h = hashlib.md5(content[:1024]).hexdigest()[:6]
            rt, ext = os.path.splitext(safe_base)
            safe_base = f"{rt}_{h}{ext}"
            out_p = os.path.join(out_dir, safe_base)
        if not os.path.exists(out_p):
            with open(out_p, "wb") as f:
                f.write(content)
        saved.append({"filename": safe_base, "path": out_p, "size": len(content), "source": url_src})
        return saved

    # ZIP archive (recursive!)
    if low.endswith(".zip") or (content[:4] == b"PK\x03\x04" and not low.endswith((".xlsx", ".docx", ".pptx"))):
        try:
            with zipfile.ZipFile(io.BytesIO(content)) as z:
                for zi in z.infolist():
                    if zi.is_dir():
                        continue
                    bn = os.path.basename(zi.filename)
                    if not bn or bn.startswith("._") or "__MACOSX" in zi.filename:
                        continue
                    if zi.file_size > 80_000_000 or zi.file_size < 300:
                        continue
                    bl = bn.lower()
                    if bl.endswith((".xlsx", ".xls", ".xlsm", ".zip", ".rar")):
                        data = z.read(zi)
                        saved.extend(save_xlsx_or_extract_archive(data, bn, out_dir, f"{url_src}::{bn}", depth + 1))
        except Exception:
            pass
        return saved

    # RAR archive via 7z (recursive!)
    if low.endswith(".rar") or content[:6] == b"Rar!\x1a\x07":
        if shutil.which("7z"):
            tmpdir = tempfile.mkdtemp(prefix="c78rar_")
            try:
                rfile = os.path.join(tmpdir, "arch.rar")
                with open(rfile, "wb") as f:
                    f.write(content)
                exdir = os.path.join(tmpdir, "out")
                os.makedirs(exdir, exist_ok=True)
                subprocess.run(["7z", "x", "-y", f"-o{exdir}", rfile], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
                for root_d, _, fns in os.walk(exdir):
                    for bn in fns:
                        if bn.startswith("._"):
                            continue
                        bl = bn.lower()
                        fp = os.path.join(root_d, bn)
                        if bl.endswith((".xlsx", ".xls", ".xlsm", ".zip", ".rar")) and 300 <= os.path.getsize(fp) <= 80_000_000:
                            saved.extend(save_xlsx_or_extract_archive(open(fp, "rb").read(), bn, out_dir, f"{url_src}::RAR::{bn}", depth + 1))
            except Exception:
                pass
            finally:
                shutil.rmtree(tmpdir, ignore_errors=True)
        return saved

    return saved


def download_oa_xml(lab_id, pmcid):
    if not pmcid:
        return ""
    out_dir = f"{BASE}/xml/{lab_id}"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/{pmcid}.xml"
    if os.path.exists(out_path) and os.path.getsize(out_path) > 500:
        return out_path
    for u in [
        f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML",
        f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml",
    ]:
        try:
            r = requests.get(u, headers=HEADERS, timeout=25)
            if r.status_code == 200 and len(r.content) > 800 and (b"<article" in r.content[:2000] or b"<pmc-articleset" in r.content[:2000]):
                with open(out_path, "wb") as f:
                    f.write(r.content)
                return out_path
        except Exception:
            pass
    return ""


def fetch_url_bytes(url, max_bytes=80_000_000, timeout=30):
    try:
        r = requests.get(url, headers=HEADERS, timeout=timeout, stream=True, allow_redirects=True)
        if r.status_code != 200:
            return None
        clen = int(r.headers.get("Content-Length", "0") or 0)
        if clen > max_bytes:
            return None
        buf = bytearray()
        for chunk in r.iter_content(chunk_size=131072):
            buf.extend(chunk)
            if len(buf) > max_bytes:
                return None
        return bytes(buf)
    except Exception:
        return None


def harvest_paper_files(paper):
    lab_id = paper["lab_id"]
    pmid = paper["pmid"]
    pmcid = paper["pmcid"]
    doi = paper["doi"]
    out_dir = f"{BASE}/xlsx/{lab_id}/PMID_{pmid}"

    xml_path = download_oa_xml(lab_id, pmcid) if pmcid else ""
    paper["xml_path"] = xml_path

    # Disk cache check
    if os.path.isdir(out_dir):
        existing = [
            {"filename": fn, "path": os.path.join(out_dir, fn), "size": os.path.getsize(os.path.join(out_dir, fn)), "source": "disk_cache"}
            for fn in sorted(os.listdir(out_dir))
            if fn.lower().endswith((".xlsx", ".xls", ".xlsm")) and os.path.getsize(os.path.join(out_dir, fn)) >= 500
        ]
        if existing:
            paper["xlsx_files"] = existing
            paper["channels"] = ["disk_cache"]
            return paper

    saved = []
    channels = []

    # Channel A: Springer / Nature / EMBO-at-Springer (10.1038/, 10.1186/, 10.1007/) — scrape .xlsx/.xls/.zip/.rar!
    if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        try:
            r = requests.get(f"https://doi.org/{doi}", headers=HEADERS, timeout=20, allow_redirects=True)
            if r.status_code == 200 and len(r.text) > 2000:
                links = set(re.findall(
                    r'https?://(?:static-content\.springer\.com|media\.springernature\.com)/esm/[^\s"\'<>]+?\.(?:xlsx|xls|xlsm|zip|rar)',
                    r.text, re.I
                ))
                if links:
                    os.makedirs(out_dir, exist_ok=True)
                    channels.append("springer_nature_esm")
                    for lk in sorted(links)[:35]:
                        raw = fetch_url_bytes(lk)
                        if raw:
                            bn = os.path.basename(lk.split("?")[0])
                            saved.extend(save_xlsx_or_extract_archive(raw, bn, out_dir, lk))
        except Exception:
            pass

    # Channel B: eLife (10.7554/), JCI (10.1172/), PLOS (10.1371/), EMBO (10.15252/) direct open supp links
    if not saved and doi.startswith(("10.7554/", "10.1172/", "10.1371/", "10.15252/")):
        try:
            r = requests.get(f"https://doi.org/{doi}", headers=HEADERS, timeout=20, allow_redirects=True)
            if r.status_code == 200 and len(r.text) > 2000:
                links = set(re.findall(
                    r'https?://[^\s"\'<>]+?\.(?:xlsx|xls|zip|rar)(?:\?[^\s"\'<>]*)?',
                    r.text, re.I
                ))
                # Also PLOS asset download links if present
                if "10.1371/" in doi:
                    for pm_id in re.findall(r'info:doi/10\.1371/journal\.[a-z]+\.\d+\.s\d+', r.text):
                        links.add(f"https://journals.plos.org/plosbiology/article/file?id={pm_id.replace('info:doi/','')}&type=supplementary")
                good_links = [lk for lk in sorted(links) if not any(b in lk.lower() for b in ("github.com", "figshare", "zenodo", "fonts", "favicon"))][:20]
                if good_links:
                    os.makedirs(out_dir, exist_ok=True)
                    for lk in good_links:
                        raw = fetch_url_bytes(lk)
                        if raw:
                            bn = os.path.basename(lk.split("?")[0]) or "supp.xlsx"
                            got = save_xlsx_or_extract_archive(raw, bn, out_dir, lk)
                            if got:
                                saved.extend(got)
                                channels.append("publisher_oa_direct")
        except Exception:
            pass

    # Channel C: Europe PMC supplementaryFiles ZIP (recursively unpacks nested .zip/.rar!) + PMC direct bin
    if not saved and pmcid and xml_path and os.path.exists(xml_path):
        xtxt = open(xml_path, errors="ignore").read()
        has_xls_hint = bool(re.search(r"\.xlsx?\b|\.zip\b|\.rar\b|source\s*data|supplementary\s+data|mmc\d+\.xlsx?", xtxt, re.I))
        xls_hrefs = set(re.findall(r'xlink:href="([^"]+\.(?:xlsx?|zip|rar))"', xtxt, re.I))
        if xls_hrefs or has_xls_hint:
            raw_z = fetch_url_bytes(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles", max_bytes=75_000_000, timeout=35)
            if raw_z:
                os.makedirs(out_dir, exist_ok=True)
                got = save_xlsx_or_extract_archive(raw_z, f"{pmcid}_supp.zip", out_dir, f"epmc:{pmcid}")
                if got:
                    saved.extend(got)
                    channels.append("epmc_supp_zip")
            if not saved and xls_hrefs:
                for href in sorted(xls_hrefs)[:12]:
                    fn = os.path.basename(href)
                    for u in [
                        f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid.replace('PMC','')}/bin/{fn}",
                        f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{fn}",
                    ]:
                        raw = fetch_url_bytes(u, timeout=20)
                        if raw and (raw[:2] == b"PK" or raw[:4] == b"\xd0\xcf\x11\xe0" or raw[:6] == b"Rar!\x1a\x07"):
                            os.makedirs(out_dir, exist_ok=True)
                            got = save_xlsx_or_extract_archive(raw, fn, out_dir, u)
                            if got:
                                saved.extend(got)
                                channels.append("pmc_bin")
                                break

    if not saved and os.path.isdir(out_dir) and not os.listdir(out_dir):
        try:
            os.rmdir(out_dir)
        except Exception:
            pass

    uniq = {s["path"]: s for s in saved}
    paper["xlsx_files"] = list(uniq.values())
    paper["channels"] = sorted(set(channels))
    return paper


def collect_ccmu_telemetry():
    """Save full RW SQLite + PubMed 2018-2026 CCMU 4-hospital + PKU + PUMCH telemetry cleanly."""
    con = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    cur = con.cursor()
    hosp_q = {
        "xuanwu_hospital": ("Xuanwu Hospital", "%xuanwu hospital%"),
        "beijing_tiantan_hospital": ("Beijing Tiantan Hospital", "%tiantan hospital%"),
        "beijing_friendship_hospital": ("Beijing Friendship Hospital", "%beijing friendship hospital%"),
        "beijing_anzhen_hospital": ("Beijing Anzhen Hospital", "%anzhen hospital%"),
        "ccmu_all": ("Capital Medical University (All)", "%capital medical university%"),
        "pku_hsc_all": ("Peking University Affiliated Hospitals", "%peking university%hospital%"),
        "pumch_all": ("Peking Union Medical College Hospital (PUMCH)", "%peking union medical college hospital%"),
    }
    rw_stats = {}
    for key, (label, pat) in hosp_q.items():
        rows = cur.execute("""
            SELECT DISTINCT r.record_id, r.retraction_nature_norm, substr(r.original_date_iso,1,4), r.reason, r.journal
            FROM retractions r
            JOIN retraction_institutions ri ON r.record_id = ri.record_id
            WHERE lower(ri.institution_norm) LIKE ? OR lower(r.institution) LIKE ?
        """, (pat, pat)).fetchall()
        retr_all = [r for r in rows if (r[1] or "").lower() == "retraction"]
        retr_1826 = [r for r in retr_all if r[2] and "2018" <= r[2] <= "2026"]
        rc = Counter()
        for r in retr_all:
            rs = (r[3] or "").lower()
            if any(k in rs for k in ("image", "duplication of image", "manipulation of images")): rc["image"] += 1
            if any(k in rs for k in ("paper mill", "fake peer review", "rogue editor", "forged authorship")): rc["papermill_review"] += 1
            if any(k in rs for k in ("falsification/fabrication of data", "unreliable data", "original data", "duplication of data")): rc["data_results"] += 1
            if any(k in rs for k in ("plagiarism", "computer-generated", "random generating")): rc["plagiarism_ai"] += 1
        rw_stats[key] = {
            "label": label,
            "rw_retractions_all_years": len(retr_all),
            "rw_retractions_orig_2018_2026": len(retr_1826),
            "reason_families": dict(rc),
            "top_journals": Counter(r[4] for r in retr_all).most_common(5),
        }
    con.close()

    pm_q = {
        "xuanwu_hospital": '("Xuanwu Hospital"[AD])',
        "beijing_tiantan_hospital": '("Beijing Tiantan Hospital"[AD] OR "Tiantan Hospital"[AD])',
        "beijing_friendship_hospital": '("Beijing Friendship Hospital"[AD])',
        "beijing_anzhen_hospital": '("Beijing Anzhen Hospital"[AD] OR "Anzhen Hospital"[AD])',
        "ccmu_4_flagships_union": '("Xuanwu Hospital"[AD] OR "Beijing Tiantan Hospital"[AD] OR "Beijing Friendship Hospital"[AD] OR "Beijing Anzhen Hospital"[AD])',
        "pku_3_affil_hosps_union": '("Peking University First Hospital"[AD] OR "Peking University Third Hospital"[AD] OR "Peking University People\'s Hospital"[AD])',
        "pumch_hospital": '("Peking Union Medical College Hospital"[AD])',
    }
    pm_stats = {}
    for key, adq in pm_q.items():
        tot = pubmed_count(f'{adq} AND 2018:2026[DP]')
        time.sleep(0.5)
        ret = pubmed_count(f'{adq} AND 2018:2026[DP] AND "Retracted Publication"[PT]')
        time.sleep(0.5)
        err = pubmed_count(f'{adq} AND 2018:2026[DP] AND "Published Erratum"[PT]')
        time.sleep(0.5)
        pm_stats[key] = {
            "pubmed_total_2018_2026": tot,
            "pubmed_retracted_2018_2026": ret,
            "pubmed_errata_2018_2026": err,
            "retraction_rate_per_1000": round(ret / tot * 1000, 2) if tot else 0.0,
            "erratum_rate_per_1000": round(err / tot * 1000, 2) if tot else 0.0,
        }
    out = {"retraction_watch": rw_stats, "pubmed_2018_2026": pm_stats}
    json.dump(out, open(f"{BASE}/ccmu_macro_telemetry.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("=== CCMU / BEIJING 3-SYSTEM TELEMETRY SAVED ===", flush=True)
    for k, v in pm_stats.items():
        print(f"  {k:28s}: tot={v['pubmed_total_2018_2026']:6d}, ret={v['pubmed_retracted_2018_2026']:3d} ({v['retraction_rate_per_1000']}/1k), err={v['pubmed_errata_2018_2026']:3d} ({v['erratum_rate_per_1000']}/1k)", flush=True)


def main():
    t0 = time.time()
    print("=== C78 PHASE 1: LOADING RW, C1-C77 SHIELD & TELEMETRY ===", flush=True)
    rw_dois, rw_pmids = load_retraction_watch()
    excl_pmids, excl_dois = load_c1_c77_exclusions()
    print(f"RW loaded: {len(rw_dois)} DOIs, {len(rw_pmids)} PMIDs | C1-C77 Shield: {len(excl_pmids)} PMIDs, {len(excl_dois)} DOIs", flush=True)

    collect_ccmu_telemetry()

    # 1. PubMed ESearch across all 5 hubs
    high_oa_j = '("Nature"[TA] OR "Nat Commun"[TA] OR "Nat Med"[TA] OR "Nat Cell Biol"[TA] OR "Nat Metab"[TA] OR "Nat Immunol"[TA] OR "Nat Cancer"[TA] OR "Nat Struct Mol Biol"[TA] OR "Nat Cardiovasc Res"[TA] OR "Nat Aging"[TA] OR "Nat Chem Biol"[TA] OR "Nat Microbiol"[TA] OR "Nat Genet"[TA] OR "Nat Neurosci"[TA] OR "Cell Discov"[TA] OR "Signal Transduct Target Ther"[TA] OR "EMBO J"[TA] OR "EMBO Mol Med"[TA] OR "EMBO Rep"[TA] OR "J Clin Invest"[TA] OR "Elife"[TA] OR "PLoS Biol"[TA] OR "Sci Adv"[TA] OR "Cell Death Differ"[TA] OR "Cell Res"[TA])'

    # Hub C78-A: Named PKU HSC Physiology/Immunology PIs + Dept-wide PKU HSC Physiology (high-yield OA/Nature/Springer)
    q_c78a_named = '(("Wang, Ying"[AU] AND ("Peking University Health Science Center"[AD] OR "Department of Immunology, School of Basic Medical Sciences, Peking University"[AD] OR "bjmu"[AD])) OR ("Zheng, Lemin"[AU] AND ("Peking University"[AD] OR "bjmu"[AD] OR "Capital Medical"[AD])) OR ("Yang, Jichun"[AU] AND ("Peking University"[AD] OR "bjmu"[AD])) OR ("Guan, Youfei"[AU] AND ("Peking University"[AD] OR "Dalian Medical"[AD] OR "bjmu"[AD]))) AND 2018:2026[DP]'
    q_c78a_dept = f'("Department of Physiology and Pathophysiology"[AD] AND ("Peking University"[AD] OR "bjmu"[AD] OR "Health Science Center"[AD])) AND {high_oa_j} AND 2018:2026[DP]'

    # Hub C78-B1: Tsinghua Bai Lu & Wei Guo
    q_c78b1 = '(("Lu, Bai"[AU] AND ("Tsinghua"[AD] OR "McGovern"[AD])) OR ("Guo, Wei"[AU] AND "Tsinghua"[AD] AND ("Pharmaceutical"[AD] OR "Medicine"[AD] OR "Life Sciences"[AD] OR "McGovern"[AD]))) AND 2018:2026[DP]'

    # Hub C78-B2: PKU First Hospital Yinmo Yang & Xiaodong Tian
    q_c78b2 = '(("Yang, Yinmo"[AU] OR "Yang, Yin-Mo"[AU] OR "Tian, Xiaodong"[AU] OR "Tian, Xiao-Dong"[AU]) AND ("Peking University First Hospital"[AD] OR "First Hospital"[AD] OR "pkufh"[AD] OR "bjmu"[AD])) AND 2018:2026[DP]'

    # Hub C78-B3: PKU HSC Weiping Gao & Wanliang Lu
    q_c78b3 = '(("Gao, Weiping"[AU] OR "Gao, Wei-Ping"[AU] OR "Lu, Wanliang"[AU] OR "Lu, Wan-Liang"[AU]) AND ("Peking University"[AD] OR "bjmu"[AD] OR "Tsinghua"[AD])) AND 2018:2026[DP]'

    # Hub C78-C: CCMU 4 Flagship Hospitals (per hospital to ensure balanced distinct-PI sampling!)
    q_ccmu_xuanwu = f'("Xuanwu Hospital"[AD]) AND {high_oa_j} AND 2022:2026[DP]'
    q_ccmu_tiantan = f'("Beijing Tiantan Hospital"[AD] OR "Tiantan Hospital"[AD]) AND {high_oa_j} AND 2022:2026[DP]'
    q_ccmu_friend = f'("Beijing Friendship Hospital"[AD]) AND {high_oa_j} AND 2022:2026[DP]'
    q_ccmu_anzhen = f'("Beijing Anzhen Hospital"[AD] OR "Anzhen Hospital"[AD]) AND {high_oa_j} AND 2022:2026[DP]'

    pm_a1 = pubmed_esearch(q_c78a_named, 600); time.sleep(0.5)
    pm_a2 = pubmed_esearch(q_c78a_dept, 300); time.sleep(0.5)
    pm_a = list(dict.fromkeys(pm_a1 + pm_a2))
    pm_b1 = pubmed_esearch(q_c78b1, 300); time.sleep(0.5)
    pm_b2 = pubmed_esearch(q_c78b2, 400); time.sleep(0.5)
    pm_b3 = pubmed_esearch(q_c78b3, 400); time.sleep(0.5)
    pm_c_xw = pubmed_esearch(q_ccmu_xuanwu, 160); time.sleep(0.5)
    pm_c_tt = pubmed_esearch(q_ccmu_tiantan, 160); time.sleep(0.5)
    pm_c_fr = pubmed_esearch(q_ccmu_friend, 160); time.sleep(0.5)
    pm_c_az = pubmed_esearch(q_ccmu_anzhen, 160); time.sleep(0.5)
    pm_c = list(dict.fromkeys(pm_c_xw + pm_c_tt + pm_c_fr + pm_c_az))

    print(f"Raw ESearch: C78-A={len(pm_a)} (named={len(pm_a1)}, dept={len(pm_a2)}), B1={len(pm_b1)}, B2={len(pm_b2)}, B3={len(pm_b3)}, C={len(pm_c)} (XW={len(pm_c_xw)}, TT={len(pm_c_tt)}, FR={len(pm_c_fr)}, AZ={len(pm_c_az)})", flush=True)

    all_pmids = sorted(set(pm_a) | set(pm_b1) | set(pm_b2) | set(pm_b3) | set(pm_c))
    print(f"Fetching PubMed XML metadata for {len(all_pmids)} unique PMIDs...", flush=True)
    raw_meta = pubmed_efetch_batch(all_pmids)
    json.dump(raw_meta, open(f"{BASE}/pubmed_raw_meta.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(f"Fetched {len(raw_meta)} records.", flush=True)

    # 2. Strict filtering + cross-hub dedup (priority order: B1, B2, B3, A, C)
    stats = {}
    kept_by_group = defaultdict(list)
    seen_in_c78 = set()

    def filter_hub(lab_id, pmid_list, matcher):
        st = {"raw": len(pmid_list), "hom": 0, "c52_pi": 0, "rev": 0, "ret": 0, "prior": 0, "c78_ovl": 0, "kept": 0}
        for pmid in pmid_list:
            m = raw_meta.get(pmid)
            if not m:
                continue
            if pmid in seen_in_c78:
                st["c78_ovl"] += 1
                continue
            if pmid in excl_pmids or (m["doi"] and m["doi"] in excl_dois):
                st["prior"] += 1
                continue
            if m["is_retracted"] or pmid in rw_pmids or (m["doi"] and m["doi"] in rw_dois):
                st["ret"] += 1
                continue
            if is_notice_or_review(m):
                st["rev"] += 1
                continue
            if lab_id == "pku_hsc_physiol_ring2" and has_c52_core_pi(m):
                st["c52_pi"] += 1
                continue
            auth, sub_label = matcher(m)
            if auth is None:
                st["hom"] += 1
                continue
            seen_in_c78.add(pmid)
            st["kept"] += 1
            pos = auth["pos"]
            n_au = m["n_authors"]
            is_corr = (pos == n_au) or auth["has_email"] or (pos >= max(1, n_au - 2))
            kept_by_group[lab_id].append({
                "lab_id": lab_id,
                "sub_label": sub_label,
                "pi_matched": f"{auth['fore']} {auth['last']}".strip(),
                "pi_pos": f"{pos}/{n_au}",
                "pi_is_corr": is_corr,
                "pmid": pmid,
                "pmcid": m["pmcid"],
                "doi": m["doi"],
                "pub_year": m["pub_year"],
                "journal": m["journal"],
                "title": m["title"],
                "has_erratum": m["has_erratum"],
                "last_author_key": (f"{m['authors'][-1]['last'].lower()}_{m['authors'][-1]['fore'].lower().split()[0]}" if m["authors"] and m["authors"][-1]["fore"] else pmid),
            })
        stats[lab_id] = st
        print(f"  FILTER [{lab_id:26s}]: {st}", flush=True)

    filter_hub("tsinghua_bailu_weiguo", pm_b1, match_bailu_weiguo)
    filter_hub("pkufh_yinmoyang_xtian", pm_b2, match_yinmoyang_xtian)
    filter_hub("pkuhsc_weipinggao_wllu", pm_b3, match_weipinggao_wllu)
    filter_hub("pku_hsc_physiol_ring2", pm_a, match_pku_physiol_ring2)
    filter_hub("ccmu_hosps_ring3_baseline", pm_c, match_ccmu_flagship_hosp)

    # 3. For Hubs A & B1-B3: prioritize OA/Springer/Nature/PMC/EMBO/JCI/eLife/PLOS papers for download, log non-OA in need_pdf
    #    For Hub C (CCMU Ring-3): balanced across 4 hospitals, strictly 1 paper per distinct last-author PI, stop once we reach 28-30 open-Excel papers!
    to_download = []
    need_pdf_rows = []
    open_doi_prefixes = ("10.1038/", "10.1186/", "10.1007/", "10.7554/", "10.1172/", "10.1371/", "10.15252/")

    for lid in ("tsinghua_bailu_weiguo", "pkufh_yinmoyang_xtian", "pkuhsc_weipinggao_wllu", "pku_hsc_physiol_ring2"):
        for p in kept_by_group[lid]:
            if p["doi"].startswith(open_doi_prefixes) or p["pmcid"]:
                to_download.append(p)
            else:
                need_pdf_rows.append(p)

    # Balanced CCMU Ring-3 candidate ordering: interleave 4 hospitals, 1 paper per distinct last-author PI (pick Nature-family first!)
    by_hosp = defaultdict(list)
    seen_pi_c = set()
    # Sort so Nature/Nat Commun/STTT/Cell Discov/EMBO/JCI/eLife come first (highest open-Excel probability!)
    def c_prio(p):
        jl = p["journal"].lower()
        if "nature" in jl or "cell discovery" in jl or "signal transduction" in jl:
            return (0, -p["pub_year"])
        if any(k in jl for k in ("embo", "elife", "clinical investigation", "plos")):
            return (1, -p["pub_year"])
        return (2, -p["pub_year"])

    for p in sorted(kept_by_group["ccmu_hosps_ring3_baseline"], key=c_prio):
        if p["last_author_key"] in seen_pi_c:
            continue
        seen_pi_c.add(p["last_author_key"])
        by_hosp[p["sub_label"]].append(p)

    print("  CCMU Ring-3 distinct-PI eligible candidates by hospital:", {h: len(v) for h, v in by_hosp.items()}, flush=True)
    # Round-robin interleave across the 4 hospitals up to 90 distinct-PI candidates to guarantee 28-30 open-Excel papers
    ccmu_queue = []
    h_keys = ["Xuanwu Hospital", "Beijing Tiantan Hospital", "Beijing Friendship Hospital", "Beijing Anzhen Hospital"]
    for idx in range(35):
        for hk in h_keys:
            if idx < len(by_hosp[hk]):
                ccmu_queue.append(by_hosp[hk][idx])

    print(f"\n=== DOWNLOADING HUBS A & B ({len(to_download)} OA/ESM papers) ===", flush=True)
    manifest = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        futs = [ex.submit(harvest_paper_files, p) for p in to_download]
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            done += 1
            res = fut.result()
            manifest.append(res)
            if not res.get("xlsx_files") and not res.get("xml_path"):
                need_pdf_rows.append(res)
            if done % 50 == 0 or done == len(to_download):
                x_cnt = sum(1 for x in manifest if x.get("xlsx_files"))
                print(f"  Hubs A/B progress: {done}/{len(to_download)} (open_excel={x_cnt}, {round(time.time()-t0,1)}s)", flush=True)

    print(f"\n=== DOWNLOADING HUB C CCMU RING-3 (Target 28-30 Distinct-PI Open-Excel, balanced across 4 hospitals) ===", flush=True)
    ccmu_excel_by_hosp = Counter()
    ccmu_kept = []
    # Process in small batches of 8 (2 per hospital) until we hit 28-30 open-Excel papers (cap 8 per hospital!)
    batch_i = 0
    while batch_i < len(ccmu_queue) and sum(ccmu_excel_by_hosp.values()) < 30:
        batch = []
        while batch_i < len(ccmu_queue) and len(batch) < 8:
            cand = ccmu_queue[batch_i]
            batch_i += 1
            if ccmu_excel_by_hosp[cand["sub_label"]] >= 8:
                continue
            batch.append(cand)
        if not batch:
            break
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            for res in ex.map(harvest_paper_files, batch):
                if res.get("xlsx_files"):
                    if ccmu_excel_by_hosp[res["sub_label"]] < 8 and sum(ccmu_excel_by_hosp.values()) < 30:
                        ccmu_excel_by_hosp[res["sub_label"]] += 1
                        ccmu_kept.append(res)
        print(f"  CCMU Ring-3 open-Excel so far: {sum(ccmu_excel_by_hosp.values())}/30 -> {dict(ccmu_excel_by_hosp)}", flush=True)

    manifest.extend(ccmu_kept)
    stats["ccmu_hosps_ring3_baseline"]["distinct_pi_eligible"] = len(ccmu_queue)
    stats["ccmu_hosps_ring3_baseline"]["excel_by_hospital"] = dict(ccmu_excel_by_hosp)

    # Verify ZERO overlap against C1-C77 shield!
    ovl_pmid = [m["pmid"] for m in manifest if m["pmid"] in excl_pmids]
    ovl_doi = [m["doi"] for m in manifest if m["doi"] and m["doi"] in excl_dois]
    assert len(ovl_pmid) == 0 and len(ovl_doi) == 0, f"OVERLAP DETECTED: {ovl_pmid} {ovl_doi}"

    # Write need_institutional_pdf.csv (strictly deduped)
    seen_pdf = set()
    pdf_clean = []
    for p in need_pdf_rows:
        if p["pmid"] in seen_pdf:
            continue
        seen_pdf.add(p["pmid"])
        pdf_clean.append(p)
    pdf_cols = ["lab_id", "sub_label", "pi_matched", "pi_pos", "pmid", "pmcid", "doi", "pub_year", "journal", "title"]
    with open(f"{BASE}/need_institutional_pdf.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=pdf_cols)
        w.writeheader()
        for p in sorted(pdf_clean, key=lambda x: (x["lab_id"], -x["pub_year"], x["pmid"])):
            w.writerow({k: p.get(k, "") for k in pdf_cols})

    # Save harvest manifest
    out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "overlap_assertion": {"pmid_overlap": 0, "doi_overlap": 0},
        "stats": stats,
        "manifest": manifest,
    }
    json.dump(out, open(f"{BASE}/harvest_manifest.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print(f"\n[SUCCESS] C78 Phase 1 complete in {round(time.time()-t0,1)}s!", flush=True)
    for lid in ("pku_hsc_physiol_ring2", "tsinghua_bailu_weiguo", "pkufh_yinmoyang_xtian", "pkuhsc_weipinggao_wllu", "ccmu_hosps_ring3_baseline"):
        gm = [m for m in manifest if m["lab_id"] == lid]
        xm = [m for m in gm if m.get("xlsx_files")]
        wbs = sum(len(m.get("xlsx_files", [])) for m in xm)
        xmls = sum(1 for m in gm if m.get("xml_path"))
        print(f"  {lid:26s}: manifest={len(gm):3d}, open_excel={len(xm):2d} ({wbs:3d} wbs), xml={xmls:3d}", flush=True)
    print(f"  need_institutional_pdf.csv: {len(pdf_clean)} rows", flush=True)


if __name__ == "__main__":
    main()

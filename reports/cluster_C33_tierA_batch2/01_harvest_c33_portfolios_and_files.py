#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cluster C33 Phase 1: ORCID+OpenAlex+PubMed Portfolio Disambiguation & Multi-Channel OA/ESM/S3 Harvest
5 Untouched Tier-A Labs:
  1. Tao Cheng (程涛, 30825017, ORCID 0000-0002-5925-2769, CAMS & PUMC Institute of Hematology)
  2. Ning Gao (高宁, 31725007, ORCID 0000-0003-3067-9993, Peking University)
  3. Junling Liu (刘俊岭, 81525001, ORCID 0000-0002-2510-790X, SJTU School of Medicine)
  4. Hai-Qiang Mai (麦海强, 81425018, ORCID 0000-0002-9035-6814, Sun Yat-sen Univ Cancer Center)
  5. Dan Xie (谢丹, 81225018, ORCID 0000-0003-2242-3138, Sun Yat-sen Univ Cancer Center)

Strictly excludes:
  - Retracted papers (PubMed PublicationType + Retraction Watch SQLite + live HTML check)
  - Notices / Errata / Comments / Editorials / Retraction notices
  - Any paper already audited in C7, C11, C25 (especially SYSUCC overlap!) or earlier verified L1 master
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
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C33_tierA_batch2")
XLSX_ROOT = ROOT / "xlsx"
XML_ROOT = ROOT / "xml"
ROOT.mkdir(parents=True, exist_ok=True)
XLSX_ROOT.mkdir(parents=True, exist_ok=True)
XML_ROOT.mkdir(parents=True, exist_ok=True)

RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"

UA_BROWSER = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)
UA_API = "ClusterC33Audit/1.0 (Academic Research Integrity Audit; mailto:audit@research-integrity.org)"

MAX_XLSX_BYTES = 55 * 1024 * 1024  # 55 MB (we stream >20MB cleanly in Phase 2)
MAX_ZIP_BYTES = 80 * 1024 * 1024

LABS = [
    {
        "lab_id": "tao_cheng",
        "pi_name": "Tao Cheng",
        "pi_cn": "程涛",
        "grant_id": "30825017",
        "orcid": "0000-0002-5925-2769",
        "openalex_id": "A5060867127",
        "institution": "Chinese Academy of Medical Sciences & Peking Union Medical College (Institute of Hematology)",
        "affil_kw": ["hematology", "blood diseases", "peking union", "chinese academy of medical sciences", "ihcams", "haihe", "tianjin"],
        "pubmed_query": '(("0000-0002-5925-2769"[AUIS]) OR ("Cheng T"[Author] AND ("Hematology"[Affiliation] OR "Blood Diseases"[Affiliation] OR "Peking Union"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation]) AND ("Tianjin"[Affiliation] OR "Beijing"[Affiliation]))) AND 2016:2026[DP]',
        "surname": "cheng",
        "given_init": "t",
    },
    {
        "lab_id": "ning_gao",
        "pi_name": "Ning Gao",
        "pi_cn": "高宁",
        "grant_id": "31725007",
        "orcid": "0000-0003-3067-9993",
        "openalex_id": "A5013434529",
        "institution": "Peking University (School of Life Sciences / Peking-Tsinghua Center for Life Sciences)",
        "affil_kw": ["peking university", "peking-tsinghua", "membrane biology", "tsinghua university", "gaon@pku", "ninggao@tsinghua"],
        "pubmed_query": '(("0000-0003-3067-9993"[AUIS]) OR ("Gao N"[Author] AND ("Peking University"[Affiliation] OR "Peking-Tsinghua"[Affiliation] OR "Tsinghua University"[Affiliation]) AND ("Life Sciences"[Affiliation] OR "Membrane Biology"[Affiliation] OR "Structural Biology"[Affiliation] OR "Cryo"[Title/Abstract] OR "Ribosome"[Title/Abstract] OR "ATPase"[Title/Abstract]))) AND 2016:2026[DP]',
        "surname": "gao",
        "given_init": "n",
    },
    {
        "lab_id": "junling_liu",
        "pi_name": "Junling Liu",
        "pi_cn": "刘俊岭",
        "grant_id": "81525001",
        "orcid": "0000-0002-2510-790X",
        "openalex_id": "A5100701947",
        "institution": "Shanghai Jiao Tong University School of Medicine",
        "affil_kw": ["shanghai jiao tong", "shanghai jiaotong", "shsmu", "ruijin", "renji", "school of medicine"],
        "pubmed_query": '(("0000-0002-2510-790X"[AUIS]) OR ("Liu J"[Author] AND ("Shanghai Jiao Tong University School of Medicine"[Affiliation] OR "Shanghai Jiaotong University School of Medicine"[Affiliation] OR "liujl@shsmu"[Affiliation]) AND ("Biochemistry"[Affiliation] OR "Cell Biology"[Affiliation] OR "Platelet"[Title/Abstract] OR "Thrombosis"[Title/Abstract] OR "Megakaryocyte"[Title/Abstract] OR "PEAR1"[Title/Abstract] OR "Macrophage"[Title/Abstract]))) AND 2016:2026[DP]',
        "surname": "liu",
        "given_init": "j",
    },
    {
        "lab_id": "haiqiang_mai",
        "pi_name": "Hai-Qiang Mai",
        "pi_cn": "麦海强",
        "grant_id": "81425018",
        "orcid": "0000-0002-9035-6814",
        "openalex_id": "A5037467201",
        "institution": "Sun Yat-sen University Cancer Center",
        "affil_kw": ["sun yat-sen", "sun yat sen", "sysucc", "cancer center", "oncology in south china", "guangzhou"],
        "pubmed_query": '(("0000-0002-9035-6814"[AUIS]) OR ("Mai HQ"[Author] AND ("Sun Yat-sen"[Affiliation] OR "Sun Yat-Sen"[Affiliation] OR "Cancer Center"[Affiliation] OR "Guangzhou"[Affiliation]))) AND 2016:2026[DP]',
        "surname": "mai",
        "given_init": "h",
    },
    {
        "lab_id": "dan_xie",
        "pi_name": "Dan Xie",
        "pi_cn": "谢丹",
        "grant_id": "81225018",
        "orcid": "0000-0003-2242-3138",
        "openalex_id": "A5075846774",
        "institution": "Sun Yat-sen University Cancer Center",
        "affil_kw": ["sun yat-sen", "sun yat sen", "sysucc", "cancer center", "oncology in south china", "guangzhou"],
        "pubmed_query": '(("0000-0003-2242-3138"[AUIS]) OR ("Xie D"[Author] AND ("Sun Yat-sen University Cancer Center"[Affiliation] OR "State Key Laboratory of Oncology in South China"[Affiliation] OR "xiedan@sysucc"[Affiliation]))) AND 2016:2026[DP]',
        "surname": "xie",
        "given_init": "d",
    },
]

ESM_XLSX_RE = re.compile(
    r"""https?://(?:static-content\.springer\.com|media\.springernature\.com)/[^\s"'<>]+?\.(?:xlsx|xls|xlsm)(?:\?[^\s"'<>]*)?""",
    re.I,
)
RETRACT_HTML_RE = re.compile(
    r"(?:this article has been retracted|retraction note to:|data-track-label=[\"']retraction|article-status--retracted|<h1[^>]*>\s*RETRACTED ARTICLE)",
    re.I,
)


def norm_doi(d):
    if not d:
        return ""
    s = str(d).strip().lower()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s)
    return s.rstrip(".,;)]}")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def is_excel_magic(b: bytes) -> bool:
    return len(b) >= 64 and (b[:2] == b"PK" or b[:4] == b"\xd0\xcf\x11\xe0")


def safe_fname(name: str) -> str:
    name = urllib.parse.unquote(name.split("?")[0].split("/")[-1])
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("._")
    return name[:160] or "supp.xlsx"


def http_fetch(url: str, ua: str = UA_BROWSER, timeout: float = 25.0, max_bytes: int = MAX_XLSX_BYTES, retries: int = 2):
    last_err = ""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                code = resp.getcode()
                cl = resp.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes:
                    return code, None, f"too_large_{int(cl)}"
                chunks = []
                total = 0
                while True:
                    chunk = resp.read(65536)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > max_bytes:
                        return code, None, f"stream_too_large_{total}"
                    chunks.append(chunk)
                return code, b"".join(chunks), ""
        except urllib.error.HTTPError as e:
            last_err = f"http_{e.code}"
            if e.code in (404, 403, 410):
                return e.code, None, last_err
            time.sleep(1.2 * (attempt + 1))
        except Exception as e:
            last_err = f"{type(e).__name__}:{str(e)[:70]}"
            time.sleep(1.0 * (attempt + 1))
    return 0, None, last_err


def load_prior_audited_exclusions():
    """Collect all PMIDs & DOIs already audited in C7, C11, C25 (SYSUCC/Hosp) so we never double-count."""
    excl_pmids = set()
    excl_dois = set()
    sources = [
        "/home/auditor/10T3/paper_audit/cluster_C7_multiretract_hosp/download_manifest.json",
        "/home/auditor/10T3/paper_audit/cluster_C11_zzu_pnas/c11_phase2_audit_complete.json",
        "/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu/c25_phase2_audit_complete.json",
        "/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu/c25_phase1_portfolio.json",
    ]
    for sp in sources:
        if not os.path.exists(sp):
            continue
        try:
            txt = open(sp, encoding="utf-8", errors="ignore").read()
            for pm in re.findall(r'"pmid"\s*:\s*"?(\d{7,9})"?', txt):
                excl_pmids.add(pm)
            for dd in re.findall(r'"doi"\s*:\s*"(10\.[^"]+)"', txt, re.I):
                excl_dois.add(norm_doi(dd))
        except Exception:
            pass
    # Also load live_unique_l1_papers_master.csv to tag any prior L1 hit
    prior_l1_dois = set()
    l1_csv = "/home/auditor/10T3/paper_audit/macro_analysis/live_unique_l1_papers_master.csv"
    if os.path.exists(l1_csv):
        with open(l1_csv, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                if r.get("doi"):
                    prior_l1_dois.add(norm_doi(r["doi"]))
    print(f"[INFO] Loaded prior C7/C11/C25 exclusions: {len(excl_pmids)} PMIDs, {len(excl_dois)} DOIs; prior L1 DOIs: {len(prior_l1_dois)}")
    return excl_pmids, excl_dois, prior_l1_dois


def load_rw_retracted_sets():
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    rw_dois = set(r[0] for r in conn.execute("SELECT original_doi_norm FROM retractions WHERE retraction_nature_norm='retraction' AND original_doi_norm != ''").fetchall())
    rw_pmids = set(str(r[0]) for r in conn.execute("SELECT original_pmid FROM retractions WHERE retraction_nature_norm='retraction' AND original_pmid != '' AND original_pmid != '0'").fetchall())
    conn.close()
    return rw_dois, rw_pmids


def fetch_openalex_pmids_for_lab(lab):
    """Fetch ALL 2016-2026 works for verified OpenAlex Author ID."""
    pmids = set()
    oa_id = lab["openalex_id"]
    cursor = "*"
    total_works = 0
    for _ in range(15):
        url = (
            f"https://api.openalex.org/works?filter=author.id:{oa_id},publication_year:2016-2026"
            f"&select=id,ids,doi,publication_year,type,is_retracted&per-page=200&cursor={urllib.parse.quote(cursor)}"
        )
        code, data, err = http_fetch(url, ua=UA_API, timeout=8.0, max_bytes=15 * 1024 * 1024, retries=1)
        if code != 200 or not data:
            print(f"  [WARN] OpenAlex {lab['lab_id']} err={err}")
            break
        obj = json.loads(data.decode("utf-8", errors="ignore"))
        results = obj.get("results", [])
        if not results:
            break
        total_works += len(results)
        for w in results:
            if w.get("is_retracted"):
                continue
            pmid_url = (w.get("ids") or {}).get("pmid") or ""
            m = re.search(r"(\d{7,9})", pmid_url)
            if m:
                pmids.add(m.group(1))
        cursor = (obj.get("meta") or {}).get("next_cursor")
        if not cursor:
            break
        time.sleep(0.15)
    print(f"  [OpenAlex] {lab['lab_id']}: {total_works} works -> {len(pmids)} PMIDs")
    return pmids


def fetch_pubmed_esearch_pmids(query):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        + urllib.parse.urlencode({"db": "pubmed", "term": query, "retmax": 2000, "retmode": "json"})
    )
    code, data, err = http_fetch(url, ua=UA_API, timeout=25.0, max_bytes=10 * 1024 * 1024, retries=3)
    if code != 200 or not data:
        return set()
    obj = json.loads(data.decode("utf-8", errors="ignore"))
    return set(obj.get("esearchresult", {}).get("idlist", []))


def fetch_pubmed_metadata_batch(pmids_list):
    """Fetch full PubMed XML metadata in batches of 150."""
    records = []
    for i in range(0, len(pmids_list), 150):
        batch = pmids_list[i:i + 150]
        url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
            + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(batch), "retmode": "xml"})
        )
        code, data, err = http_fetch(url, ua=UA_API, timeout=35.0, max_bytes=30 * 1024 * 1024, retries=3)
        if code != 200 or not data:
            print(f"  [WARN] PubMed efetch batch {i} failed: {err}")
            continue
        try:
            root = ET.fromstring(data)
        except Exception as e:
            print(f"  [WARN] PubMed XML parse err: {e}")
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/Title") or art.findtext(".//MedlineJournalInfo/MedlineTA") or "").strip()
            yr = None
            for yp in [".//JournalIssue/PubDate/Year", ".//JournalIssue/PubDate/MedlineDate", ".//ArticleDate/Year"]:
                v = art.findtext(yp)
                if v:
                    m = re.search(r"(20\d{2})", v)
                    if m:
                        yr = int(m.group(1))
                        break
            doi, pmcid = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.get("IdType", "")
                if t == "doi" and not doi:
                    doi = norm_doi(aid.text)
                elif t == "pmc" and not pmcid:
                    pmcid = (aid.text or "").strip().upper()
            ptypes = [(pt.text or "").strip() for pt in art.findall(".//PublicationTypeList/PublicationType")]
            comments_ref = [c.get("RefType", "") for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections")]
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                ini = (au.findtext("Initials") or "").strip()
                affs = [" ".join((a.text or "").split()) for a in au.findall(".//AffiliationInfo/Affiliation")]
                orcids = [(i.text or "").strip() for i in au.findall("Identifier") if (i.get("Source") or "").upper() == "ORCID"]
                authors.append({"last": ln, "fore": fn, "init": ini, "affs": affs, "orcids": orcids})
            records.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "doi_prefix": doi.split("/", 1)[0] if "/" in doi else "",
                "pub_year": yr,
                "journal": journal,
                "title": title,
                "pub_types": ptypes,
                "comments_ref": comments_ref,
                "authors": authors,
            })
        time.sleep(0.35)
    return records


def verify_author_and_role(rec, lab, oa_pmids):
    """Strict ORCID / OpenAlex + Institution affiliation verification to achieve 0% homonym error."""
    authors = rec["authors"]
    n_au = len(authors)
    matched_idx = None
    orcid_match = False
    affil_match = False
    for idx, au in enumerate(authors):
        ln_l = au["last"].lower()
        fn_l = au["fore"].lower()
        ini_l = au["init"].lower()
        if any(lab["orcid"] in o for o in au["orcids"]):
            matched_idx = idx
            orcid_match = True
            affil_match = True
            break
        # Check name match
        if ln_l == lab["surname"] and (ini_l.startswith(lab["given_init"]) or fn_l.startswith(lab["given_init"])):
            # Special check for Hai-Qiang Mai / Junling Liu / Ning Gao / Tao Cheng / Dan Xie
            if lab["lab_id"] == "haiqiang_mai" and not ("hai" in fn_l or ini_l.startswith("hq")):
                continue
            if lab["lab_id"] == "junling_liu" and not ("junling" in fn_l or "jun-ling" in fn_l or ini_l in ("j", "jl")):
                continue
            if lab["lab_id"] == "ning_gao" and not (fn_l == "ning" or fn_l.startswith("ning ") or ini_l == "n"):
                continue
            if lab["lab_id"] == "tao_cheng" and not (fn_l == "tao" or fn_l.startswith("tao ") or ini_l == "t"):
                continue
            if lab["lab_id"] == "dan_xie" and not (fn_l == "dan" or fn_l.startswith("dan ") or ini_l == "d"):
                continue
            aff_blob = " ".join(au["affs"]).lower()
            if any(kw in aff_blob for kw in lab["affil_kw"]):
                matched_idx = idx
                affil_match = True
                break
            elif rec["pmid"] in oa_pmids:
                # OpenAlex already verified author ID, still confirm paper-wide affiliation mentions institution
                all_aff = " ".join(" ".join(x["affs"]) for x in authors).lower()
                if any(kw in all_aff for kw in lab["affil_kw"]):
                    matched_idx = idx
                    affil_match = True
                    break
    if matched_idx is None:
        return False, "homonym_excluded", False
    # Determine PI role
    if matched_idx == n_au - 1:
        role = "last_senior"
    elif matched_idx >= max(0, n_au - 3):
        role = "co_senior"
    elif matched_idx == 0:
        role = "first"
    else:
        role = f"middle({matched_idx+1}/{n_au})"
    # Also check if PI affiliation has email matching corresponding
    pi_aff = " ".join(authors[matched_idx]["affs"]).lower()
    is_corr = (matched_idx == n_au - 1) or ("@" in pi_aff) or (matched_idx >= max(0, n_au - 3) and "@" in pi_aff)
    return True, role, is_corr


def save_excel_bytes(dest_dir: Path, fname: str, data: bytes, seen_hashes: set, url: str, source: str):
    if not is_excel_magic(data):
        return None
    h = sha256_bytes(data)
    if h in seen_hashes:
        return None
    seen_hashes.add(h)
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / fname
    if dest.exists() and sha256_bytes(dest.read_bytes()) != h:
        dest = dest_dir / f"{dest.stem}_{h[:8]}{dest.suffix}"
    dest.write_bytes(data)
    return {
        "filename": dest.name,
        "path": str(dest),
        "size": len(data),
        "sha256": h,
        "source": source,
        "url": url,
    }


def list_s3_pmcid(pmcid: str):
    objects = []
    token = None
    for _ in range(4):
        params = {"list-type": "2", "prefix": f"{pmcid}."}
        if token:
            params["continuation-token"] = token
        url = "https://pmc-oa-opendata.s3.amazonaws.com/?" + urllib.parse.urlencode(params)
        code, data, _ = http_fetch(url, ua=UA_API, timeout=20.0, max_bytes=10 * 1024 * 1024, retries=2)
        if code != 200 or not data:
            break
        try:
            root = ET.fromstring(data)
        except Exception:
            break
        for c in root.iter():
            if not c.tag.endswith("Contents"):
                continue
            key, size = None, 0
            for ch in c:
                if ch.tag.endswith("Key"):
                    key = ch.text
                elif ch.tag.endswith("Size") and ch.text and ch.text.isdigit():
                    size = int(ch.text)
            if key:
                objects.append({
                    "key": key,
                    "filename": key.split("/")[-1],
                    "size": size,
                    "url": "https://pmc-oa-opendata.s3.amazonaws.com/" + urllib.parse.quote(key, safe="/"),
                })
        is_trunc = any(el.tag.endswith("IsTruncated") and (el.text or "").lower() == "true" for el in root)
        if not is_trunc:
            break
        token = next((el.text for el in root if el.tag.endswith("NextContinuationToken")), None)
        if not token:
            break
    return objects


def harvest_one_paper(paper: dict) -> dict:
    lab_id = paper["lab_id"]
    pmid = paper["pmid"]
    pmcid = paper.get("pmcid", "")
    doi = paper.get("doi", "")
    prefix = paper.get("doi_prefix", "")

    dest_xlsx_dir = XLSX_ROOT / lab_id / f"PMID_{pmid}"
    dest_xml_dir = XML_ROOT / lab_id
    dest_xml_dir.mkdir(parents=True, exist_ok=True)
    seen_hashes = set()

    rec = {
        "lab_id": lab_id,
        "pi_name": paper["pi_name"],
        "pi_cn": paper["pi_cn"],
        "grant_id": paper["grant_id"],
        "institution": paper["institution"],
        "pi_role": paper["pi_role"],
        "pi_is_corr": paper["pi_is_corr"],
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "pub_year": paper["pub_year"],
        "journal": paper["journal"],
        "title": paper["title"],
        "has_erratum": paper["has_erratum"],
        "live_retracted": False,
        "is_paywalled": False,
        "channels": [],
        "xlsx_files": [],
        "xml_path": "",
    }

    # Fast disk-cache reuse for already-harvested XML & Excel files
    if pmcid:
        cached_xml = dest_xml_dir / f"{pmcid}.xml"
        if cached_xml.exists() and cached_xml.stat().st_size > 500:
            rec["xml_path"] = str(cached_xml)
            rec["channels"].append("cache_xml")
    if dest_xlsx_dir.exists():
        for existing in sorted(dest_xlsx_dir.glob("*")):
            if existing.is_file() and existing.suffix.lower() in (".xlsx", ".xls", ".xlsm") and existing.stat().st_size >= 64:
                b_ex = existing.read_bytes()
                h = sha256_bytes(b_ex)
                if h not in seen_hashes:
                    seen_hashes.add(h)
                    rec["xlsx_files"].append({
                        "filename": existing.name,
                        "path": str(existing),
                        "size": len(b_ex),
                        "sha256": h,
                        "source": "disk_cache",
                        "url": "",
                    })
    if rec["xlsx_files"] and (not pmcid or rec["xml_path"]):
        return rec

    # Channel A: Nature Portfolio ESM (10.1038)
    if prefix == "10.1038" and "/" in doi and not rec["xlsx_files"]:
        suffix = doi.split("/", 1)[1]
        url = f"https://www.nature.com/articles/{suffix}"
        rec["channels"].append("nature_esm")
        code, data, _ = http_fetch(url, ua=UA_BROWSER, timeout=18.0, max_bytes=8 * 1024 * 1024, retries=2)
        if code == 200 and data:
            h_txt = data.decode("utf-8", errors="ignore")
            if RETRACT_HTML_RE.search(h_txt):
                rec["live_retracted"] = True
                return rec
            if "Buy this article" in h_txt or "Access through your institution" in h_txt:
                rec["is_paywalled"] = True
            for lk in sorted(set(ESM_XLSX_RE.findall(h_txt))):
                c2, d2, _ = http_fetch(lk, ua=UA_BROWSER, timeout=22.0, max_bytes=MAX_XLSX_BYTES, retries=2)
                if c2 == 200 and d2:
                    sv = save_excel_bytes(dest_xlsx_dir, safe_fname(lk), d2, seen_hashes, lk, "nature_esm")
                    if sv:
                        rec["xlsx_files"].append(sv)

    # Channel B: Springer / BMC ESM (10.1186, 10.1007)
    if prefix in ("10.1186", "10.1007") and "/" in doi and not rec["xlsx_files"]:
        url = f"https://link.springer.com/article/{urllib.parse.quote(doi, safe='/')}"
        rec["channels"].append("springer_esm")
        code, data, _ = http_fetch(url, ua=UA_BROWSER, timeout=18.0, max_bytes=8 * 1024 * 1024, retries=2)
        if code == 200 and data:
            h_txt = data.decode("utf-8", errors="ignore")
            if RETRACT_HTML_RE.search(h_txt):
                rec["live_retracted"] = True
                return rec
            for lk in sorted(set(ESM_XLSX_RE.findall(h_txt))):
                c2, d2, _ = http_fetch(lk, ua=UA_BROWSER, timeout=22.0, max_bytes=MAX_XLSX_BYTES, retries=2)
                if c2 == 200 and d2:
                    sv = save_excel_bytes(dest_xlsx_dir, safe_fname(lk), d2, seen_hashes, lk, "springer_esm")
                    if sv:
                        rec["xlsx_files"].append(sv)

    # Channel C: AWS S3 pmc-oa-opendata (fast direct XML + xlsx/xls/xlsm)
    if pmcid and (not rec["xml_path"] or not rec["xlsx_files"]):
        rec["channels"].append("s3_pmc_oa")
        objs = list_s3_pmcid(pmcid)
        for obj in objs:
            fn = obj["filename"]
            fl = fn.lower()
            if fl.endswith((".xml", ".nxml")) and not rec["xml_path"] and obj["size"] < 25 * 1024 * 1024:
                c2, d2, _ = http_fetch(obj["url"], ua=UA_API, timeout=18.0, max_bytes=25 * 1024 * 1024, retries=2)
                if c2 == 200 and d2 and b"<article" in d2[:2000]:
                    xp = dest_xml_dir / f"{pmcid}.xml"
                    xp.write_bytes(d2)
                    rec["xml_path"] = str(xp)
            elif fl.endswith((".xlsx", ".xls", ".xlsm")) and obj["size"] <= MAX_XLSX_BYTES:
                c2, d2, _ = http_fetch(obj["url"], ua=UA_API, timeout=22.0, max_bytes=MAX_XLSX_BYTES, retries=2)
                if c2 == 200 and d2:
                    sv = save_excel_bytes(dest_xlsx_dir, safe_fname(fn), d2, seen_hashes, obj["url"], "s3_pmc_oa")
                    if sv:
                        rec["xlsx_files"].append(sv)

        # Channel D: Europe PMC fullTextXML fallback (if not found on S3)
        if not rec["xml_path"]:
            epmc_xml_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
            code, data, _ = http_fetch(epmc_xml_url, ua=UA_API, timeout=15.0, max_bytes=25 * 1024 * 1024, retries=1)
            if code == 200 and data and b"<article" in data[:2000]:
                xp = dest_xml_dir / f"{pmcid}.xml"
                xp.write_bytes(data)
                rec["xml_path"] = str(xp)
                rec["channels"].append("epmc_xml")

        # Channel E: Smart Europe PMC supplementaryFiles ZIP — ONLY if XML mentions .xls/.xlsx/.xlsm!
        if not rec["xlsx_files"] and rec["xml_path"]:
            try:
                xtxt = Path(rec["xml_path"]).read_text(encoding="utf-8", errors="ignore")
                mentions_excel = bool(re.search(r"\.xlsx?\b|\.xlsm\b", xtxt, re.I))
            except Exception:
                mentions_excel = False
            if mentions_excel:
                epmc_supp_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
                code, data, _ = http_fetch(epmc_supp_url, ua=UA_API, timeout=22.0, max_bytes=40 * 1024 * 1024, retries=1)
                if code == 200 and data and data[:2] == b"PK":
                    rec["channels"].append("epmc_supp_zip")
                    try:
                        with zipfile.ZipFile(io.BytesIO(data)) as zf:
                            for zi in zf.infolist():
                                if zi.file_size > MAX_XLSX_BYTES or zi.is_dir():
                                    continue
                                if zi.filename.lower().endswith((".xlsx", ".xls", ".xlsm")) and "__MACOSX" not in zi.filename:
                                    b_xlsx = zf.read(zi.filename)
                                    sv = save_excel_bytes(dest_xlsx_dir, safe_fname(zi.filename), b_xlsx, seen_hashes, epmc_supp_url, "epmc_supp_zip")
                                    if sv:
                                        rec["xlsx_files"].append(sv)
                    except Exception:
                        pass

    return rec


def main():
    t0 = time.time()
    excl_pmids, excl_dois, prior_l1_dois = load_prior_audited_exclusions()
    rw_dois, rw_pmids = load_rw_retracted_sets()

    all_kept_papers = []
    seen_global_pmids = set()
    lab_meta_stats = []

    print("=== PHASE 1A: DISAMBIGUATING 5 TIER-A LAB PORTFOLIOS (2016-2026) ===")
    for lab in LABS:
        print(f"\n--- Lab: {lab['pi_name']} ({lab['pi_cn']}, {lab['grant_id']}, ORCID {lab['orcid']}) ---")
        oa_pmids = fetch_openalex_pmids_for_lab(lab)
        pm_pmids = fetch_pubmed_esearch_pmids(lab["pubmed_query"])
        union_pmids = sorted(oa_pmids | pm_pmids)
        print(f"  Union raw PMIDs: {len(union_pmids)} (OpenAlex={len(oa_pmids)}, PubMed={len(pm_pmids)})")
        recs = fetch_pubmed_metadata_batch(union_pmids)

        st = {
            "lab_id": lab["lab_id"],
            "pi_name": lab["pi_name"],
            "pi_cn": lab["pi_cn"],
            "grant_id": lab["grant_id"],
            "orcid": lab["orcid"],
            "institution": lab["institution"],
            "raw_union_pmids": len(union_pmids),
            "pubmed_fetched": len(recs),
            "excluded_year_out_of_range": 0,
            "excluded_homonym": 0,
            "excluded_notices_errata_reviews": 0,
            "excluded_retracted": 0,
            "excluded_prior_c7_c11_c25": 0,
            "excluded_within_c33_overlap": 0,
            "unretracted_research_kept": 0,
            "kept_with_pmcid": 0,
            "kept_nature_1038": 0,
            "kept_has_erratum": 0,
        }

        for r in recs:
            yr = r["pub_year"]
            if not yr or yr < 2016 or yr > 2026:
                st["excluded_year_out_of_range"] += 1
                continue
            ok, role, is_corr = verify_author_and_role(r, lab, oa_pmids)
            if not ok:
                st["excluded_homonym"] += 1
                continue
            pt_low = " ".join(r["pub_types"]).lower()
            # Exclude notices / errata / retraction notices / comments / editorials
            if any(x in pt_low for x in ["published erratum", "retraction of publication", "expression of concern", "editorial", "comment", "letter", "news", "biography", "interview"]):
                st["excluded_notices_errata_reviews"] += 1
                continue
            # Exclude retracted papers via PubMed PublicationType, CommentsCorrections, or RW SQLite
            is_ret = (
                "retracted publication" in pt_low
                or "RetractionIn" in r["comments_ref"]
                or (r["doi"] and r["doi"] in rw_dois)
                or (r["pmid"] in rw_pmids)
            )
            if is_ret:
                st["excluded_retracted"] += 1
                continue
            # Exclude any paper already audited in C7 / C11 / C25 SYSUCC
            if r["pmid"] in excl_pmids or (r["doi"] and r["doi"] in excl_dois):
                st["excluded_prior_c7_c11_c25"] += 1
                continue
            # Avoid double-auditing papers co-authored by Hai-Qiang Mai & Dan Xie inside C33
            if r["pmid"] in seen_global_pmids:
                st["excluded_within_c33_overlap"] += 1
                continue
            seen_global_pmids.add(r["pmid"])

            has_err = "ErratumIn" in r["comments_ref"]
            st["unretracted_research_kept"] += 1
            if r["pmcid"]:
                st["kept_with_pmcid"] += 1
            if r["doi_prefix"] == "10.1038":
                st["kept_nature_1038"] += 1
            if has_err:
                st["kept_has_erratum"] += 1

            all_kept_papers.append({
                "lab_id": lab["lab_id"],
                "pi_name": lab["pi_name"],
                "pi_cn": lab["pi_cn"],
                "grant_id": lab["grant_id"],
                "institution": lab["institution"],
                "pi_role": role,
                "pi_is_corr": is_corr,
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "doi_prefix": r["doi_prefix"],
                "pub_year": yr,
                "journal": r["journal"],
                "title": r["title"],
                "has_erratum": has_err,
                "is_review": ("review" in pt_low),
                "prior_l1_hit": bool(r["doi"] and r["doi"] in prior_l1_dois),
            })

        lab_meta_stats.append(st)
        print(f"  => Kept {st['unretracted_research_kept']} unretracted papers (PMC={st['kept_with_pmcid']}, Nature1038={st['kept_nature_1038']}, excl_C7/C11/C25={st['excluded_prior_c7_c11_c25']}, excl_homonym={st['excluded_homonym']})")

    # Filter papers worth probing via OA/ESM/S3 (all with PMCID or 10.1038/10.1186/10.1007 DOI; non-OA go straight to need_institutional_pdf)
    probe_papers = [p for p in all_kept_papers if p["pmcid"] or p["doi_prefix"] in ("10.1038", "10.1186", "10.1007")]
    no_oa_papers = [p for p in all_kept_papers if not (p["pmcid"] or p["doi_prefix"] in ("10.1038", "10.1186", "10.1007"))]
    print(f"\n=== PHASE 1B: HARVESTING OA XMLs & OPEN EXCEL FILES ({len(probe_papers)} probeable / {len(no_oa_papers)} paywalled-no-PMC) ===")

    manifest_rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(harvest_one_paper, p): p for p in probe_papers}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            done += 1
            res = fut.result()
            manifest_rows.append(res)
            if done % 60 == 0 or done == len(probe_papers):
                n_x = sum(1 for m in manifest_rows if m["xlsx_files"])
                n_f = sum(len(m["xlsx_files"]) for m in manifest_rows)
                n_xml = sum(1 for m in manifest_rows if m["xml_path"])
                print(f"  Progress {done}/{len(probe_papers)}: papers_with_xlsx={n_x}, xlsx_files={n_f}, xmls={n_xml}")

    # Build need_institutional_pdf.csv (paywalled non-OA papers without XML and without Excel)
    need_pdf = []
    for p in no_oa_papers:
        if p["is_review"]:
            continue
        need_pdf.append({
            "lab_id": p["lab_id"],
            "pi_name": p["pi_name"],
            "grant_id": p["grant_id"],
            "pi_role": p["pi_role"],
            "pub_year": p["pub_year"],
            "pmid": p["pmid"],
            "pmcid": p["pmcid"],
            "doi": p["doi"],
            "journal": p["journal"],
            "has_erratum": p["has_erratum"],
            "reason": "no_pmc_oa_and_non_springer_paywalled",
            "title": p["title"],
        })
    for m in manifest_rows:
        if m["live_retracted"]:
            continue
        if not m["xml_path"] and not m["xlsx_files"]:
            need_pdf.append({
                "lab_id": m["lab_id"],
                "pi_name": m["pi_name"],
                "grant_id": m["grant_id"],
                "pi_role": m["pi_role"],
                "pub_year": m["pub_year"],
                "pmid": m["pmid"],
                "pmcid": m["pmcid"],
                "doi": m["doi"],
                "journal": m["journal"],
                "has_erratum": m["has_erratum"],
                "reason": "paywalled_html_no_open_esm_xlsx" if m["is_paywalled"] else "no_open_xml_or_xlsx_found",
                "title": m["title"],
            })

    with open(ROOT / "need_institutional_pdf.csv", "w", encoding="utf-8-sig", newline="") as f:
        fn = ["lab_id", "pi_name", "grant_id", "pi_role", "pub_year", "pmid", "pmcid", "doi", "journal", "has_erratum", "reason", "title"]
        w = csv.DictWriter(f, fieldnames=fn)
        w.writeheader()
        w.writerows(need_pdf)

    out_bundle = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "lab_portfolio_stats": lab_meta_stats,
        "manifest": manifest_rows,
        "need_institutional_pdf_count": len(need_pdf),
    }
    with open(ROOT / "harvest_manifest.json", "w", encoding="utf-8") as f:
        json.dump(out_bundle, f, ensure_ascii=False, indent=2)

    print("\n=== PHASE 1 HARVEST SUMMARY BY LAB ===")
    for st in lab_meta_stats:
        lid = st["lab_id"]
        lm = [m for m in manifest_rows if m["lab_id"] == lid and not m["live_retracted"]]
        nx_p = sum(1 for m in lm if m["xlsx_files"])
        nx_f = sum(len(m["xlsx_files"]) for m in lm)
        nxml = sum(1 for m in lm if m["xml_path"])
        nret = sum(1 for m in manifest_rows if m["lab_id"] == lid and m["live_retracted"])
        npdf = sum(1 for x in need_pdf if x["lab_id"] == lid)
        print(f"  {lid:14s} ({st['pi_cn']}): kept={st['unretracted_research_kept']:3d} | live_ret={nret} | xlsx_papers={nx_p:3d} ({nx_f:3d} files) | xmls={nxml:3d} | need_pdf={npdf:3d}")
    print(f"Total elapsed: {round(time.time()-t0, 1)}s")


if __name__ == "__main__":
    main()

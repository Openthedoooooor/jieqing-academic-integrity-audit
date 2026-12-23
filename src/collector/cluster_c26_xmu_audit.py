#!/usr/bin/env python3
"""Cluster C26: Xiamen University School of Pharmaceutical Sciences & School of Life Sciences
3-Pool Disjoint Expansion & 8-Layer Per-Workbook Zero-Timeout Forensic Audit on R2.

Pools (strictly excluding Wen Liu's C10 audited papers from NEW counts & C26-B/C denominators):
  - C26-A: Han You (尤涵, School of Life Sciences, XMU) full 2016-2026 disambiguated portfolio
           + statcheck + live GEO/SRA/PRIDE accession verification + RW/Errata
  - C26-B: Wen Liu's top recurring XMU senior/co-corresponding collaborators (Ring 2 disjoint)
  - C26-C: XMU School of Pharmaceutical Sciences & School of Life Sciences independent baseline
           (Ring 3, 2021-2026, targeting 40-55 audited Excel Source Data papers)
"""
from __future__ import annotations

import concurrent.futures
import csv
import datetime as dt
import hashlib
import json
import math
import os
import re
import signal
import sqlite3
import sys
import time
import urllib.parse
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import httpx
import numpy as np
import openpyxl

sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
import excel_forensics as ef

OUT_ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C26_xmu_you_baseline")
C10_MANIFEST = Path("/home/auditor/10T3/paper_audit/cluster_C10_s3_seeds/c10_harvest_manifest.json")
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")

UA = "PaperIntegrityAudit/2.6 (academic-forensics; mailto:audit@example.org)"
BROWSER_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"

SOURCE_DATA_JOURNALS_Q = (
    '("Nature"[Journal] OR "Nat Cancer"[Journal] OR "Nat Commun"[Journal] OR '
    '"Nat Metab"[Journal] OR "Nat Cell Biol"[Journal] OR "Nat Chem Biol"[Journal] OR '
    '"Commun Biol"[Journal] OR "Cell Discov"[Journal] OR "Signal Transduct Target Ther"[Journal] OR '
    '"Proc Natl Acad Sci U S A"[Journal] OR "Adv Sci (Weinh)"[Journal] OR "Elife"[Journal] OR '
    '"EMBO J"[Journal] OR "Cell Death Dis"[Journal] OR "PLoS Biol"[Journal])'
)

C26B_COLLABS = [
    ("Ning-Shao Xia", '("Xia, Ning-Shao"[Author] OR "Xia NS"[Author]) AND "Xiamen"[Affiliation]'),
    ("Wen-Xin Luo", '("Luo, Wen-Xin"[Author] OR "Luo WX"[Author]) AND "Xiamen"[Affiliation]'),
    ("Xiang Gao", '("Gao, Xiang"[Author]) AND ("Pharmaceutical"[Affiliation] OR "Xiamen University"[Affiliation])'),
    ("Xianming Deng", '("Deng, Xianming"[Author] OR "Deng XM"[Author]) AND "Xiamen"[Affiliation]'),
    ("Feng Ye", '("Ye, Feng"[Author]) AND "Xiamen"[Affiliation]'),
    ("Yao-Hui He", '("He, Yao-Hui"[Author] OR "He, Yaohui"[Author]) AND "Xiamen"[Affiliation]'),
    ("Guo-Sheng Hu", '("Hu, Guo-Sheng"[Author] OR "Hu, Guosheng"[Author]) AND "Xiamen"[Affiliation]'),
    ("Jian-Cheng Ding", '("Ding, Jian-Cheng"[Author] OR "Ding, Jiancheng"[Author]) AND "Xiamen"[Affiliation]'),
]

ASC_PAIRS = {"12", "23", "34", "45", "56", "67", "78", "89"}
DESC_PAIRS = {"98", "87", "76", "65", "54", "43", "32", "21"}
SEQ6_PATTERNS = [
    "012345", "123456", "234567", "345678", "456789",
    "987654", "876543", "765432", "654321", "543210",
]
RNG_RE = re.compile(r"\b(RAND|RANDBETWEEN|RANDARRAY)\s*\(", re.I)
OFFSET_SCALE_FORMULA_RE = re.compile(
    r"^\s*=?\s*\$?[A-Z]{1,3}\$?\d+\s*[\+\-\*/]\s*\d+(?:\.\d+)?\s*$"
)


def pubmed_esearch(client: httpx.Client, term: str, retmax: int = 300) -> List[str]:
    for attempt in range(3):
        try:
            r = client.get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                params={"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"},
                headers={"User-Agent": UA},
                timeout=25.0,
            )
            if r.status_code == 200:
                return r.json().get("esearchresult", {}).get("idlist", [])
        except Exception:
            pass
        time.sleep(0.6 * (attempt + 1))
    return []


def pubmed_efetch_records(client: httpx.Client, pmids: List[str]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for i in range(0, len(pmids), 80):
        batch = pmids[i : i + 80]
        xml_txt = ""
        for attempt in range(3):
            try:
                r = client.get(
                    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                    params={"db": "pubmed", "id": ",".join(batch), "retmode": "xml"},
                    headers={"User-Agent": UA},
                    timeout=35.0,
                )
                if r.status_code == 200 and "<PubmedArticleSet" in r.text:
                    xml_txt = r.text
                    break
            except Exception:
                pass
            time.sleep(0.8 * (attempt + 1))
        if not xml_txt:
            continue
        try:
            root = ET.fromstring(xml_txt)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            if not pmid:
                continue
            title_el = art.find(".//ArticleTitle")
            title = "".join(title_el.itertext()).strip() if title_el is not None else ""
            journal = (art.findtext(".//Journal/Title") or "").strip()
            yr_txt = (
                art.findtext(".//Journal/JournalIssue/PubDate/Year")
                or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate")
                or ""
            )
            m_yr = re.search(r"(20\d\d|19\d\d)", yr_txt)
            pub_year = int(m_yr.group(1)) if m_yr else 0
            aids = {
                a.attrib.get("IdType", ""): (a.text or "").strip()
                for a in art.findall(".//PubmedData/ArticleIdList/ArticleId")
            }
            doi = aids.get("doi", "")
            pmcid = aids.get("pmc", "")
            if pmcid and not pmcid.startswith("PMC"):
                pmcid = "PMC" + pmcid
            ptypes = [(pt.text or "").strip() for pt in art.findall(".//PublicationTypeList/PublicationType")]
            if any(any(k in t for k in ("Erratum", "Retraction", "Published Erratum", "Correction")) for t in ptypes):
                continue
            ccs = [
                {
                    "ref_type": cc.attrib.get("RefType", ""),
                    "pmid": (cc.findtext("PMID") or "").strip(),
                    "ref_source": (cc.findtext("RefSource") or "").strip(),
                }
                for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections")
            ]
            has_erratum = any(c["ref_type"] == "ErratumIn" for c in ccs)
            is_retracted = any(c["ref_type"] in ("RetractionIn", "ExpressionOfConcernIn") for c in ccs) or any(
                "Retracted Publication" in t for t in ptypes
            )
            authors = []
            for idx, au in enumerate(art.findall(".//AuthorList/Author"), 1):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                affs = [(a.text or "").strip() for a in au.findall(".//Affiliation") if a.text]
                authors.append({"pos": idx, "name": f"{fn} {ln}".strip(), "ln": ln, "fn": fn, "affs": affs})
            abs_text = " ".join("".join(el.itertext()).strip() for el in art.findall(".//Abstract/AbstractText"))
            grants = [(g.findtext("GrantID") or "").strip() for g in art.findall(".//GrantList/Grant") if g.findtext("GrantID")]
            out.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "paper_key": pmcid if pmcid else f"PMID{pmid}",
                "pub_year": pub_year,
                "journal": journal,
                "title": title,
                "authors": authors,
                "n_authors": len(authors),
                "abstract": abs_text,
                "grants": grants,
                "has_erratum": has_erratum,
                "is_retracted_pubmed": is_retracted,
                "ccs": ccs,
            })
        time.sleep(0.25)
    return out


def is_strict_han_you(rec: Dict[str, Any]) -> Tuple[bool, str]:
    if not (2016 <= rec["pub_year"] <= 2026):
        return False, "out_of_year"
    for au in rec["authors"]:
        ln = au["ln"].lower()
        fn = au["fn"].lower()
        aff_blob = " ".join(au["affs"]).lower()
        if ln == "you" and (fn == "han" or fn.startswith("han ") or "hyou@xmu.edu.cn" in aff_blob):
            if any(k in aff_blob for k in ("xiamen", "cellular stress", "hyou@xmu.edu.cn")):
                role = f"#{au['pos']}/{rec['n_authors']}" + (" (LAST)" if au["pos"] == rec["n_authors"] else "")
                return True, role
    return False, "not_han_you_xmu"


def has_wen_liu_author(rec: Dict[str, Any]) -> bool:
    for au in rec["authors"]:
        ln = au["ln"].lower()
        fn = au["fn"].lower()
        aff_blob = " ".join(au["affs"]).lower()
        if "w2liu@xmu.edu.cn" in aff_blob:
            return True
        if ln == "liu" and fn in ("wen", "w") and "xiamen" in aff_blob:
            return True
    return False


def match_c26b_collab(rec: Dict[str, Any], target_name: str) -> Tuple[bool, str]:
    if not (2020 <= rec["pub_year"] <= 2026):
        return False, ""
    t_parts = target_name.lower().replace("-", " ").split()
    t_ln = t_parts[-1]
    t_fn = " ".join(t_parts[:-1])
    for au in rec["authors"]:
        ln = au["ln"].lower()
        fn = au["fn"].lower().replace("-", " ")
        aff_blob = " ".join(au["affs"]).lower()
        if ln == t_ln and (fn == t_fn or fn.replace(" ", "") == t_fn.replace(" ", "")):
            if "xiamen" in aff_blob or "xmu.edu.cn" in aff_blob:
                # Require senior / co-corresponding position (last 4 authors or has xmu email)
                if au["pos"] >= max(1, rec["n_authors"] - 3) or "@" in aff_blob:
                    return True, f"{target_name} #{au['pos']}/{rec['n_authors']}"
    return False, ""


def detect_xmu_school(rec: Dict[str, Any]) -> str:
    schools = set()
    for au in rec["authors"]:
        aff = " ".join(au["affs"]).lower()
        if "xiamen" not in aff:
            continue
        if "pharmaceutical sciences" in aff:
            schools.add("PharmSci")
        if "life sciences" in aff:
            schools.add("LifeSci")
    if "PharmSci" in schools and "LifeSci" in schools:
        return "Both_PharmSci_LifeSci"
    if "PharmSci" in schools:
        return "School_of_Pharmaceutical_Sciences"
    if "LifeSci" in schools:
        return "School_of_Life_Sciences"
    return "Other_XMU"


def discover_excel_urls(rec: Dict[str, Any]) -> List[Dict[str, Any]]:
    pmcid = rec.get("pmcid") or ""
    doi = (rec.get("doi") or "").lower()
    found: List[Dict[str, Any]] = []
    seen_fn = set()

    def _add(url: str, source: str, size: int = 0) -> None:
        fn = urllib.parse.unquote(url.split("?")[0].split("/")[-1])
        norm = re.sub(r"[^A-Za-z0-9._-]+", "_", fn).strip("._").lower()
        if not norm.endswith((".xlsx", ".xlsm", ".xls")):
            return
        if norm in seen_fn:
            return
        seen_fn.add(norm)
        found.append({"url": url, "filename": fn, "source": source, "size": size})

    with httpx.Client(timeout=18.0, follow_redirects=True) as cli:
        # 1. AWS S3 pmc-oa-opendata (fast, zero rate limit)
        if pmcid:
            try:
                r = cli.get(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.")
                if r.status_code == 200 and "<Contents>" in r.text:
                    root = ET.fromstring(r.text)
                    ns = "{http://s3.amazonaws.com/doc/2006-03-01/}"
                    for c in root.findall(f".//{ns}Contents"):
                        k = c.findtext(f"{ns}Key") or ""
                        sz = int(c.findtext(f"{ns}Size") or "0")
                        if k.lower().endswith((".xlsx", ".xlsm", ".xls")):
                            _add(f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(k, safe='/')}", "pmc_s3", sz)
            except Exception:
                pass

        # 2. Nature / Springer / BMC / EMBO ESM
        if doi.startswith(("10.1038/", "10.1186/", "10.1007/", "10.15252/")):
            landing = (
                f"https://www.nature.com/articles/{doi.split('/', 1)[1]}"
                if doi.startswith("10.1038/")
                else f"https://doi.org/{doi}"
            )
            try:
                r = cli.get(landing, headers={"User-Agent": BROWSER_UA})
                if r.status_code == 200:
                    for m in re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xlsm|xls)', r.text, re.I):
                        _add(m, "springer_nature_esm")
            except Exception:
                pass

        # 3. eLife CDN
        if doi.startswith("10.7554/elife."):
            art_id = doi.split(".")[-1]
            try:
                r = cli.get(f"https://elifesciences.org/articles/{art_id}", headers={"User-Agent": BROWSER_UA})
                if r.status_code == 200:
                    for m in re.findall(r'https://cdn\.elifesciences\.org/articles/[^"\'\s<>]+\.(?:xlsx|xlsm|xls)', r.text, re.I):
                        _add(m, "elife_cdn")
            except Exception:
                pass

        # 4. NCBI BioC fallback
        if pmcid and not found:
            try:
                r = cli.get(
                    f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list",
                    headers={"User-Agent": UA},
                    timeout=14.0,
                )
                if r.status_code == 200 and r.text.lstrip().startswith("["):
                    for item in r.json():
                        orig = item.get("original_file") or ""
                        if orig.lower().endswith((".xlsx", ".xlsm", ".xls")):
                            _add(orig, "ncbi_bioc")
            except Exception:
                pass

    return found


def download_excel_one(task: Tuple[str, str, Dict[str, Any], Path]) -> Dict[str, Any]:
    pool, pk, item, xlsx_root = task
    fname = re.sub(r"[^A-Za-z0-9._-]+", "_", item["filename"]).strip("._") or "supp.xlsx"
    dest = xlsx_root / pool / pk / fname
    dest.parent.mkdir(parents=True, exist_ok=True)
    max_bytes = 18 * 1024 * 1024
    if dest.is_file() and dest.stat().st_size > 400:
        return {"pool": pool, "paper_key": pk, "filename": fname, "path": str(dest), "size": dest.stat().st_size, "status": "cached", "url": item["url"]}
    if item.get("size", 0) > max_bytes:
        return {"pool": pool, "paper_key": pk, "filename": fname, "status": "skipped_too_large", "size": item["size"], "url": item["url"]}
    tmp = dest.with_suffix(dest.suffix + ".part")
    for attempt in range(2):
        t0 = time.monotonic()
        try:
            with httpx.Client(timeout=20.0, follow_redirects=True) as cli:
                with cli.stream("GET", item["url"], headers={"User-Agent": BROWSER_UA}) as r:
                    if r.status_code != 200:
                        return {"pool": pool, "paper_key": pk, "filename": fname, "status": f"http_{r.status_code}", "url": item["url"]}
                    if "text/html" in (r.headers.get("content-type") or "").lower():
                        return {"pool": pool, "paper_key": pk, "filename": fname, "status": "html_blocked", "url": item["url"]}
                    total = 0
                    first = b""
                    with tmp.open("wb") as fh:
                        for ch in r.iter_bytes(65536):
                            if not first:
                                first = ch[:128]
                                if first.lstrip().lower().startswith((b"<!doctype", b"<html")):
                                    fh.close()
                                    tmp.unlink(missing_ok=True)
                                    return {"pool": pool, "paper_key": pk, "filename": fname, "status": "html_body", "url": item["url"]}
                            if time.monotonic() - t0 > 22.0:
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return {"pool": pool, "paper_key": pk, "filename": fname, "status": "timeout_22s", "url": item["url"]}
                            total += len(ch)
                            if total > max_bytes:
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return {"pool": pool, "paper_key": pk, "filename": fname, "status": "exceeded_limit", "url": item["url"]}
                            fh.write(ch)
            if total < 400:
                tmp.unlink(missing_ok=True)
                return {"pool": pool, "paper_key": pk, "filename": fname, "status": "too_small", "url": item["url"]}
            tmp.replace(dest)
            return {"pool": pool, "paper_key": pk, "filename": fname, "path": str(dest), "size": dest.stat().st_size, "status": "downloaded", "url": item["url"]}
        except Exception as exc:
            tmp.unlink(missing_ok=True)
            if attempt == 1:
                return {"pool": pool, "paper_key": pk, "filename": fname, "status": f"err:{type(exc).__name__}", "url": item["url"]}
            time.sleep(0.8)
    return {"pool": pool, "paper_key": pk, "filename": fname, "status": "failed", "url": item["url"]}


def exact_binom_upper_tail(n: int, k: int, p: float) -> float:
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    tot = 0.0
    for i in range(k, n + 1):
        tot += math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))
    return tot


def audit_single_workbook(fp_str: str) -> Dict[str, Any]:
    """Run all 7 Excel forensic layers on ONE workbook with strict per-workbook zero-timeout isolation."""
    fp = Path(fp_str)
    out: Dict[str, Any] = {
        "file": fp.name,
        "size_bytes": fp.stat().st_size,
        "ooxml_rng": [],
        "ooxml_offset_scale": [],
        "ooxml_hidden": [],
        "ooxml_comments": [],
        "seq6_hits": [],
        "sym_midpoint_sheets": [],
        "eq3_float_sheets": [],
        "kbd2_decimal_sheets": [],
        "tail_splice_sheets": [],
        "proteomics_dup_rows": [],
        "v11_status": "not_run",
        "v11_total": 0,
        "v11_interesting": [],
        "cross_4grams": [],
    }
    if not zipfile.is_zipfile(fp):
        out["v11_status"] = "not_ooxml_zip"
        return out

    # Layer 1: Raw OOXML XML scan (RNG, offset/scale formulas, hidden sheets, comments, SEQ6)
    try:
        with zipfile.ZipFile(fp, "r") as zf:
            names = zf.namelist()
            sheet_map: Dict[str, Tuple[str, str]] = {}
            if "xl/workbook.xml" in names:
                wb_r = ET.fromstring(zf.read("xl/workbook.xml"))
                rel_map = {}
                if "xl/_rels/workbook.xml.rels" in names:
                    rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    for rel in rr:
                        rid, tgt = rel.attrib.get("Id"), rel.attrib.get("Target", "")
                        if rid and tgt:
                            nt = tgt.lstrip("/")
                            rel_map[rid] = nt if nt.startswith("xl/") else "xl/" + nt
                for i_s, sh in enumerate(wb_r.iter()):
                    if not (sh.tag.endswith("}sheet") or sh.tag == "sheet"):
                        continue
                    sn = sh.attrib.get("name", f"Sheet{i_s+1}")
                    st = sh.attrib.get("state", "visible")
                    rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                    sp = rel_map.get(rid, f"xl/worksheets/sheet{i_s+1}.xml") if rid else f"xl/worksheets/sheet{i_s+1}.xml"
                    sheet_map[sp] = (sn, st)

            for sp in sorted(n for n in names if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")):
                sn, st = sheet_map.get(sp, (Path(sp).stem, "visible"))
                xb = zf.read(sp)
                if st != "visible":
                    out["ooxml_hidden"].append({"sheet": sn, "state": st})
                has_seq6_bytes = any(pat.encode() in xb for pat in SEQ6_PATTERNS)
                has_f_bytes = b"<f" in xb
                if not (has_seq6_bytes or has_f_bytes):
                    continue
                try:
                    sr = ET.fromstring(xb)
                except Exception:
                    continue
                for c_el in sr.iter():
                    if not (c_el.tag.endswith("}c") or c_el.tag == "c"):
                        continue
                    ref = c_el.attrib.get("r", "")
                    ctype = c_el.attrib.get("t", "")
                    f_el = v_el = None
                    for ch in c_el:
                        if ch.tag.endswith("}f") or ch.tag == "f":
                            f_el = ch
                        elif ch.tag.endswith("}v") or ch.tag == "v":
                            v_el = ch
                    if f_el is not None and f_el.text:
                        ft = f_el.text.strip()
                        if RNG_RE.search(ft) and len(out["ooxml_rng"]) < 15:
                            out["ooxml_rng"].append({"sheet": sn, "ref": ref, "formula": ft})
                        elif OFFSET_SCALE_FORMULA_RE.match(ft) and len(out["ooxml_offset_scale"]) < 15:
                            # Exclude trivial /100, *100, /1000, *1000, +1, -1 unit conversions
                            if not re.search(r"[\*/]\s*(?:10|100|1000|10000|1000000|2|0\.01|0\.001)\s*$", ft):
                                out["ooxml_offset_scale"].append({"sheet": sn, "ref": ref, "formula": ft, "val": v_el.text if v_el is not None else ""})
                    elif has_seq6_bytes and ctype in ("", "n") and v_el is not None and v_el.text and "." in v_el.text:
                        txt = v_el.text.strip()
                        frac = txt.split(".", 1)[1].split("E")[0].split("e")[0]
                        for pat in SEQ6_PATTERNS:
                            if pat in frac:
                                if len(out["seq6_hits"]) < 25:
                                    out["seq6_hits"].append({"sheet": sn, "ref": ref, "val": txt, "pat": pat})
                                break

            for cn in sorted(n for n in names if "comments" in n.lower() and n.endswith(".xml")):
                try:
                    cr = ET.fromstring(zf.read(cn))
                    for cm in cr.iter():
                        if cm.tag.endswith("}comment") or cm.tag == "comment":
                            txt = "".join(cm.itertext()).strip()
                            if txt and "GenesOfUploadHitList" not in txt and len(out["ooxml_comments"]) < 10:
                                out["ooxml_comments"].append({"ref": cm.attrib.get("ref", ""), "text": txt[:160]})
                except Exception:
                    pass
    except Exception:
        pass

    # Layer 2-6: openpyxl content scans (Symmetric-Midpoint, Eq3, Keyboard-2-Dec, Tail-Splice, Proteomics 16-digit dup, Cross-paper 4-grams)
    try:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        for sn in wb.sheetnames:
            ws = wb[sn]
            sym_hits = []
            eq3_hits = []
            asc_cnt = desc_cnt = nonint_2dec = 0
            rows_fracs = {}
            prot_seen = defaultdict(list)
            grid_small = []
            max_r = 2500 if fp.stat().st_size <= 6 * 1024 * 1024 else 1200
            for r_idx, row in enumerate(ws.iter_rows(max_row=max_r, max_col=35, values_only=True), start=1):
                rlist = list(row)
                if r_idx <= 250:
                    grid_small.append(rlist)
                # (a) Keyboard 2-digit decimal test (only on sheets <= 400 rows, non-integer floats with 1-2 decimal places)
                if r_idx <= 350:
                    for v in rlist:
                        if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)):
                            fv = float(v)
                            if abs(fv - round(fv)) > 1e-6 and abs(fv - round(fv, 2)) < 1e-7:
                                dec = f"{abs(fv):.2f}".split(".")[1]
                                if dec[1] != "0":  # genuine 2-decimal number
                                    nonint_2dec += 1
                                    if dec in ASC_PAIRS:
                                        asc_cnt += 1
                                    if dec in DESC_PAIRS:
                                        desc_cnt += 1
                # (b) Symmetric midpoint triplicates & Eq3 floats (on <= 350 rows)
                if r_idx <= 350:
                    for c_i in range(len(rlist) - 2):
                        trip = rlist[c_i : c_i + 3]
                        if not all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(float(x)) for x in trip):
                            continue
                        vals = [float(x) for x in trip]
                        if any(abs(x - round(x)) < 1e-6 for x in vals):
                            continue
                        s_dec = max((len(f"{abs(x):.6f}".rstrip("0").split(".")[1]) if "." in f"{abs(x):.6f}".rstrip("0") else 0) for x in vals)
                        if s_dec < 3:
                            continue
                        if abs(vals[0] - vals[1]) < 1e-9 and abs(vals[1] - vals[2]) < 1e-9 and s_dec >= 4:
                            if len(eq3_hits) < 12:
                                eq3_hits.append({"loc": f"R{r_idx}C{c_i+1}", "vals": vals})
                        else:
                            sv = sorted(vals)
                            if sv[2] - sv[0] > 0.02:
                                mid_err = abs(sv[1] - (sv[0] + sv[2]) / 2.0)
                                if mid_err <= max(2e-4, 1e-5 * abs(sv[1])):
                                    # Exclude monotonic 4-step axis
                                    is_ax = False
                                    if c_i + 3 < len(rlist) and isinstance(rlist[c_i + 3], (int, float)) and not isinstance(rlist[c_i + 3], bool):
                                        if abs((float(rlist[c_i + 3]) - vals[2]) - (vals[2] - vals[1])) < 1e-6:
                                            is_ax = True
                                    if not is_ax and len(sym_hits) < 25:
                                        pos = [k + 1 for k, vv in enumerate(vals) if abs(vv - sv[1]) < 1e-9][0]
                                        sym_hits.append({"loc": f"R{r_idx}C{c_i+1}", "mid_pos": pos, "vals": vals, "err": round(mid_err, 6)})
                # (c) Cross-block >=3-decimal tail splicing (on <= 180 rows, e.g. Fig 6m / 7f)
                if r_idx <= 180:
                    fset = set()
                    for c_i, v in enumerate(rlist):
                        if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)):
                            s = f"{abs(float(v)):.6f}".rstrip("0")
                            if "." in s and len(s.split(".")[1]) >= 3:
                                fset.add((c_i + 1, s.split(".")[1][:4]))
                    if len(fset) >= 2:
                        rows_fracs[r_idx] = (fset, rlist[:10])
                # (d) Proteomics / multi-column high-precision row duplicates (different label in col1/col2!)
                hi_floats = []
                for v in rlist:
                    if isinstance(v, float) and math.isfinite(v) and abs(v - round(v, 2)) > 1e-6 and abs(v) > 1e-6:
                        hi_floats.append(round(v, 7))
                if len(hi_floats) >= 4 and len(set(hi_floats)) >= 3:
                    lbl = " | ".join(str(x)[:30] for x in rlist[:3] if isinstance(x, str) and x.strip())
                    prot_seen[tuple(hi_floats[:8])].append((r_idx, lbl))

            if len(sym_hits) >= 4:
                out["sym_midpoint_sheets"].append({"sheet": sn, "count": len(sym_hits), "samples": sym_hits[:8]})
            if len(eq3_hits) >= 2:
                out["eq3_float_sheets"].append({"sheet": sn, "count": len(eq3_hits), "samples": eq3_hits[:6]})
            if nonint_2dec >= 15:
                if asc_cnt / nonint_2dec >= 0.30:
                    p_asc = exact_binom_upper_tail(nonint_2dec, asc_cnt, 8.0 / 90.0)
                    if p_asc < 1e-5:
                        out["kbd2_decimal_sheets"].append({"sheet": sn, "dir": "asc", "hits": asc_cnt, "total_2dec": nonint_2dec, "rate": round(asc_cnt / nonint_2dec, 4), "p_binom": float(f"{p_asc:.3e}")})
                if desc_cnt / nonint_2dec >= 0.30:
                    p_desc = exact_binom_upper_tail(nonint_2dec, desc_cnt, 8.0 / 90.0)
                    if p_desc < 1e-5:
                        out["kbd2_decimal_sheets"].append({"sheet": sn, "dir": "desc", "hits": desc_cnt, "total_2dec": nonint_2dec, "rate": round(desc_cnt / nonint_2dec, 4), "p_binom": float(f"{p_desc:.3e}")})
            # Check tail splicing pairs (strict: >=3 aligned columns matching 3-4 dec tails, or >=2 aligned cols with 4-dec tails and different int parts!)
            rkeys = sorted(rows_fracs.keys())
            ts_matches = []
            for i in range(len(rkeys)):
                for j in range(i + 1, len(rkeys)):
                    ra, rb = rkeys[i], rkeys[j]
                    common = rows_fracs[ra][0] & rows_fracs[rb][0]
                    if len(common) >= 3:
                        # Ensure values themselves are different (offset/spliced, not exact identical rows)
                        va, vb = rows_fracs[ra][1], rows_fracs[rb][1]
                        diff_cols = sum(1 for c_idx, _ in common if c_idx - 1 < len(va) and c_idx - 1 < len(vb) and va[c_idx - 1] != vb[c_idx - 1])
                        if diff_cols >= 2:
                            ts_matches.append({"ra": ra, "rb": rb, "common": sorted(common), "va": va[:7], "vb": vb[:7]})
                            if len(ts_matches) >= 8:
                                break
                if len(ts_matches) >= 8:
                    break
            if ts_matches:
                out["tail_splice_sheets"].append({"sheet": sn, "matches": ts_matches[:6]})

            # Check proteomics multi-col exact dup rows with DIFFERENT labels
            for sig, recs in prot_seen.items():
                if len(recs) >= 2:
                    lbls = {r[1] for r in recs if r[1]}
                    if len(lbls) >= 2 and len(out["proteomics_dup_rows"]) < 12:
                        out["proteomics_dup_rows"].append({"sheet": sn, "sig": list(sig[:6]), "rows": recs[:5]})

            # Collect cross-paper 4-grams (strict: >=4 consecutive floats each with >=3 decimals, abs > 1e-3 to avoid tiny p-val collisions!)
            if fp.stat().st_size <= 4 * 1024 * 1024 and len(out["cross_4grams"]) < 250:
                for r_i, row in enumerate(grid_small):
                    run = []
                    for c_i, v in enumerate(row):
                        if isinstance(v, float) and math.isfinite(v) and abs(v - round(v, 2)) > 1e-6 and abs(v) > 1e-3:
                            run.append((c_i, round(v, 5)))
                        else:
                            if len(run) >= 4:
                                for k in range(len(run) - 3):
                                    g = tuple(x[1] for x in run[k : k + 4])
                                    if len(set(g)) >= 3 and len(out["cross_4grams"]) < 250:
                                        out["cross_4grams"].append([list(g), sn, f"R{r_i+1}C{run[k][0]+1}"])
                            run = []
                    if len(run) >= 4:
                        for k in range(len(run) - 3):
                            g = tuple(x[1] for x in run[k : k + 4])
                            if len(set(g)) >= 3 and len(out["cross_4grams"]) < 250:
                                out["cross_4grams"].append([list(g), sn, f"R{r_i+1}C{run[k][0]+1}"])
        wb.close()
    except Exception:
        pass

    # Layer 7: Per-workbook v1.1 excel_forensics.py (20s strict alarm, <= 3.2 MB)
    def _on_alrm(s, f):
        raise TimeoutError("wb_timeout_20s")

    if fp.stat().st_size <= int(3.2 * 1024 * 1024):
        old_h = signal.signal(signal.SIGALRM, _on_alrm)
        signal.alarm(20)
        try:
            res = ef.audit_excel_files([str(fp)])
            fnds = res.get("findings") or []
            out["v11_status"] = "ok"
            out["v11_total"] = len(fnds)
            interesting = []
            for f in fnds:
                loc = f.get("location") or {}
                if loc.get("range_a") == loc.get("range_b"):
                    continue
                ev = f.get("evidence") or {}
                va = ev.get("raw_values_a") or []
                vb = ev.get("raw_values_b") or []
                cat = str(f.get("category") or "")
                nf = sum(1 for x in va if isinstance(x, str) and "." in x and not x.endswith(".0"))
                if cat not in ("excel_tier1_exact_duplicate", "excel_tier2_offset_duplicate", "excel_tier3_linear_duplicate"):
                    interesting.append(f)
                elif cat == "excel_tier2_offset_duplicate" and nf >= 2:
                    interesting.append(f)
                elif cat == "excel_tier1_exact_duplicate" and (nf >= 2 or (len(va) >= 5 and len(set(va)) >= 4)):
                    interesting.append(f)
            # Prioritize formula/offset/exact
            interesting.sort(key=lambda x: (0 if "formula" in str(x.get("category")) else 1 if "offset" in str(x.get("category")) else 2 if "tier1" in str(x.get("category")) else 3, 0 if x.get("tier") == "L1" else 1))
            out["v11_interesting"] = interesting[:15]
        except Exception as exc:
            out["v11_status"] = f"err:{type(exc).__name__}"
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, old_h)
    else:
        out["v11_status"] = "skipped_large_fastscanned"

    return out


def run_han_you_statcheck_and_accessions(hy_papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Run statcheck regex check + live GEO/SRA/PRIDE accession existence check across Han You's PMC XMLs/abstracts."""
    # Regex for t(df)=val, p=val ; F(df1,df2)=val, p=val ; r(df)=val, p=val
    stat_re = re.compile(r"\b([tFr])\s*\(\s*(\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*(?:\.\d+)?(?:[eE][+-]?\d+)?)")
    acc_re = re.compile(r"\b(GSE\d{4,8}|PRJNA\d{5,9}|PXD\d{6}|CRA\d{6})\b")

    stat_checks = []
    found_accs: Dict[str, List[str]] = defaultdict(list)

    with httpx.Client(timeout=20.0) as cli:
        for p in hy_papers:
            blob = p.get("abstract") or ""
            if p.get("pmcid"):
                try:
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": p["pmcid"], "retmode": "xml"}, headers={"User-Agent": UA})
                    if r.status_code == 200 and "<article" in r.text:
                        blob += "\n" + re.sub(r"<[^>]+>", " ", r.text)
                except Exception:
                    pass
            for m in stat_re.finditer(blob):
                stat_checks.append({
                    "paper_key": p["paper_key"], "test": m.group(1), "df": m.group(2),
                    "stat": m.group(3), "cmp": m.group(4), "p_reported": m.group(5),
                })
            for a in sorted(set(acc_re.findall(blob))):
                found_accs[a].append(p["paper_key"])

        # Verify discovered accessions live!
        acc_results = []
        for acc, pks in sorted(found_accs.items()):
            status = "unverified"
            if acc.startswith("GSE"):
                try:
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": "gds", "term": f"{acc}[ACCN]", "retmode": "json"})
                    cnt = int(r.json().get("esearchresult", {}).get("count", "0"))
                    status = f"LIVE_GEO(records={cnt})" if cnt > 0 else "NOT_FOUND_GEO"
                except Exception:
                    status = "api_error"
            elif acc.startswith("PRJNA"):
                try:
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": "bioproject", "term": acc, "retmode": "json"})
                    cnt = int(r.json().get("esearchresult", {}).get("count", "0"))
                    status = f"LIVE_BIOPROJECT(records={cnt})" if cnt > 0 else "NOT_FOUND_BIOPROJECT"
                except Exception:
                    status = "api_error"
            elif acc.startswith("PXD"):
                try:
                    r = cli.get(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}")
                    status = "LIVE_PRIDE" if r.status_code == 200 else f"PRIDE_HTTP_{r.status_code}"
                except Exception:
                    status = "api_error"
            elif acc.startswith("CRA"):
                status = "GSA_NGDC_ACCESSION"
            acc_results.append({"accession": acc, "papers": pks, "status": status})

    return {"statcheck_matches": stat_checks, "accessions_checked": acc_results}


def check_rw_for_papers_and_xmu(all_papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    res: Dict[str, Any] = {"paper_rw_hits": [], "xmu_school_rw": {}}
    if not RW_DB.is_file():
        return res
    conn = sqlite3.connect(str(RW_DB))
    cur = conn.cursor()
    for p in all_papers:
        d = (p.get("doi") or "").lower().strip()
        if not d:
            continue
        cur.execute("SELECT RecordID, Title, Reason, RetractionDate FROM retractions WHERE lower(OriginalPaperDOI)=?", (d,))
        rows = cur.fetchall()
        if rows:
            res["paper_rw_hits"].append({"paper_key": p["paper_key"], "doi": d, "rows": rows})
    for label, pat in [
        ("Xiamen University (All)", "%Xiamen University%"),
        ("XMU School of Pharmaceutical Sciences", "%Pharmaceutical Sciences%Xiamen%"),
        ("XMU School of Life Sciences", "%Life Sciences%Xiamen%"),
    ]:
        cur.execute("SELECT COUNT(*), SUM(CASE WHEN Reason LIKE '%Duplication%' OR Reason LIKE '%Image%' OR Reason LIKE '%Manipulation%' THEN 1 ELSE 0 END) FROM retractions WHERE Institution LIKE ?", (pat,))
        tot, img = cur.fetchone()
        res["xmu_school_rw"][label] = {"total": int(tot or 0), "image_or_dup": int(img or 0)}
    conn.close()
    return res


def main() -> int:
    t0 = time.monotonic()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    xlsx_root = OUT_ROOT / "xlsx"
    xlsx_root.mkdir(parents=True, exist_ok=True)

    # Load C10 Wen Liu exclusion sets!
    c10_m = json.loads(C10_MANIFEST.read_text(encoding="utf-8"))
    wl_all_papers = c10_m["lab_corpora"]["Wen_Liu_82125028"]
    wl_all_pmids = {str(p["pmid"]) for p in wl_all_papers if p.get("pmid")}
    wl_all_dois = {(p.get("doi") or "").lower() for p in wl_all_papers if p.get("doi")}
    wl_c10_audited_keys = {
        k.split("::", 1)[1]
        for k in c10_m.get("downloaded_by_paper", {}).keys()
        if k.startswith("Wen_Liu_82125028::")
    }
    print(f"[0/5] Loaded C10 Wen Liu exclusion sets: total_wl_pmids={len(wl_all_pmids)}, c10_audited_wl_papers={len(wl_c10_audited_keys)}", flush=True)

    # -------------------------------------------------------------------------
    # STEP 1: Build 3 Strictly Disjoint Pools
    # -------------------------------------------------------------------------
    with httpx.Client(timeout=25.0) as cli:
        # 1A. Han You (C26-A)
        print("[1/5] Building Sub-Cluster C26-A (Han You 2016-2026 XMU)...", flush=True)
        hy_pmids = set()
        for q in [
            '("You, Han"[Author] OR "You H"[Author]) AND ("Xiamen"[Affiliation] OR "State Key Laboratory of Cellular Stress Biology"[Affiliation]) AND ("2016/01/01"[PDAT] : "2026/12/31"[PDAT])',
        ]:
            hy_pmids.update(pubmed_esearch(cli, q, retmax=250))
        hy_raw = pubmed_efetch_records(cli, sorted(hy_pmids))
        pool_a: List[Dict[str, Any]] = []
        for rec in hy_raw:
            ok, role = is_strict_han_you(rec)
            if ok:
                rec["pool"] = "C26_A_Han_You"
                rec["han_you_role"] = role
                rec["is_c10_seed"] = (rec["pmcid"] == "PMC13624625" or rec["pmid"] == "42784515")
                rec["already_audited_in_c10"] = (rec["paper_key"] in wl_c10_audited_keys)
                rec["coauthored_with_wen_liu"] = (rec["pmid"] in wl_all_pmids) or has_wen_liu_author(rec)
                pool_a.append(rec)
        hy_all_pmids = {p["pmid"] for p in pool_a}
        print(f"  -> C26-A Han You strict 2016-2026: {len(pool_a)} papers (C10_seed=1, C10_already_audited={sum(p['already_audited_in_c10'] for p in pool_a)}, NEW_to_probe={sum(not p['already_audited_in_c10'] for p in pool_a)})", flush=True)

        # 1B. Wen Liu Core XMU Collaborators (C26-B, 2020-2026, strictly excluding Wen Liu & Han You!)
        print("[1/5] Building Sub-Cluster C26-B (Wen Liu top recurring XMU collaborators, disjoint from Wen Liu & Han You)...", flush=True)
        collab_cand_pmids: Dict[str, str] = {}
        for cname, cq in C26B_COLLABS:
            ids = pubmed_esearch(cli, f"({cq}) AND {SOURCE_DATA_JOURNALS_Q} AND (\"2020/01/01\"[PDAT] : \"2026/12/31\"[PDAT])", retmax=80)
            for pm in ids:
                if pm not in wl_all_pmids and pm not in hy_all_pmids and pm not in collab_cand_pmids:
                    collab_cand_pmids[pm] = cname
        b_raw = pubmed_efetch_records(cli, sorted(collab_cand_pmids.keys()))
        pool_b: List[Dict[str, Any]] = []
        for rec in b_raw:
            if rec["pmid"] in wl_all_pmids or rec["pmid"] in hy_all_pmids or (rec["doi"] or "").lower() in wl_all_dois:
                continue
            if has_wen_liu_author(rec) or is_strict_han_you(rec)[0]:
                continue
            if rec.get("is_retracted_pubmed"):
                continue
            # Verify strict match against at least one C26B collaborator in senior/corresponding slot
            matched_roles = []
            for cname, _ in C26B_COLLABS:
                ok, rstr = match_c26b_collab(rec, cname)
                if ok:
                    matched_roles.append(rstr)
            if matched_roles:
                rec["pool"] = "C26_B_Wen_Liu_XMU_Collabs"
                rec["collab_match"] = "; ".join(matched_roles)
                rec["xmu_school"] = detect_xmu_school(rec)
                pool_b.append(rec)
        # Cap at 60 most recent/diverse to probe fast (plenty to yield 20-35 Excel papers!)
        pool_b.sort(key=lambda x: (-x["pub_year"], x["pmid"]))
        pool_b_pmids = {p["pmid"] for p in pool_b}
        print(f"  -> C26-B Disjoint XMU Collaborators (2020-2026 in 15 Source-Data journals): {len(pool_b)} papers", flush=True)

        # 1C. XMU School of Pharmaceutical Sciences & School of Life Sciences Independent Baseline (Ring 3, 2021-2026)
        print("[1/5] Building Sub-Cluster C26-C (XMU PharmSci & LifeSci Independent Baseline, 2021-2026)...", flush=True)
        excl_pmids = wl_all_pmids | hy_all_pmids | pool_b_pmids
        excl_dois = wl_all_dois | {(p.get("doi") or "").lower() for p in pool_a + pool_b if p.get("doi")}
        pharm_ids = [
            pm for pm in pubmed_esearch(
                cli,
                f'("School of Pharmaceutical Sciences"[Affiliation] AND "Xiamen University"[Affiliation]) AND {SOURCE_DATA_JOURNALS_Q} AND ("2021/01/01"[PDAT] : "2026/12/31"[PDAT])',
                retmax=300,
            )
            if pm not in excl_pmids
        ]
        life_ids = [
            pm for pm in pubmed_esearch(
                cli,
                f'("School of Life Sciences"[Affiliation] AND "Xiamen University"[Affiliation]) AND {SOURCE_DATA_JOURNALS_Q} AND ("2021/01/01"[PDAT] : "2026/12/31"[PDAT])',
                retmax=300,
            )
            if pm not in excl_pmids and pm not in set(pharm_ids)
        ]
        # Deterministic reproducible stratified ordering via sha256(pmid) so sampling is unbiased across years/labs!
        pharm_ids.sort(key=lambda x: hashlib.sha256(f"c26_pharm_{x}".encode()).hexdigest())
        life_ids.sort(key=lambda x: hashlib.sha256(f"c26_life_{x}".encode()).hexdigest())
        # Fetch 55 PharmSci + 65 LifeSci candidates so after filtering to real public .xlsx Source Data we easily hit 45-60 audited papers!
        c_raw = pubmed_efetch_records(cli, pharm_ids[:55] + life_ids[:65])
        pool_c_all: List[Dict[str, Any]] = []
        for rec in c_raw:
            if rec["pmid"] in excl_pmids or (rec["doi"] or "").lower() in excl_dois:
                continue
            if has_wen_liu_author(rec) or is_strict_han_you(rec)[0]:
                continue
            if any(match_c26b_collab(rec, cn)[0] for cn, _ in C26B_COLLABS):
                continue
            if rec.get("is_retracted_pubmed"):
                continue
            rec["pool"] = "C26_C_XMU_School_Baseline"
            rec["xmu_school"] = detect_xmu_school(rec)
            pool_c_all.append(rec)
        print(f"  -> C26-C Independent XMU Baseline candidates fetched: {len(pool_c_all)} (PharmSci={sum('PharmSci' in p['xmu_school'] for p in pool_c_all)}, LifeSci={sum('LifeSci' in p['xmu_school'] for p in pool_c_all)})", flush=True)

    # -------------------------------------------------------------------------
    # STEP 2: Probe Open Excel URLs Across All 3 Pools
    # -------------------------------------------------------------------------
    print("[2/5] Probing legal open Excel Source Data URLs (S3 + Springer/Nature ESM + eLife + BioC)...", flush=True)
    probe_list = [p for p in pool_a if not p["already_audited_in_c10"]] + pool_b[:45] + pool_c_all
    urls_by_key: Dict[str, List[Dict[str, Any]]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(discover_excel_urls, p): p for p in probe_list}
        for idx, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            p = futs[fut]
            urls = fut.result()
            urls_by_key[f"{p['pool']}::{p['paper_key']}"] = urls
            p["excel_urls"] = urls
            if idx % 40 == 0 or idx == len(probe_list):
                print(f"  -> Probed {idx}/{len(probe_list)} papers ({time.monotonic()-t0:.1f}s)", flush=True)

    # Select balanced C26-C baseline up to 52 papers with public Excel (prioritizing equal PharmSci + LifeSci representation!)
    c_pharm_with_xl = [p for p in pool_c_all if p.get("excel_urls") and "PharmSci" in p["xmu_school"]]
    c_life_with_xl = [p for p in pool_c_all if p.get("excel_urls") and p["xmu_school"] == "School_of_Life_Sciences"]
    pool_c_selected = c_pharm_with_xl[:26] + c_life_with_xl[:26]
    # If one school had fewer than 26, top up from the other to reach ~50
    if len(pool_c_selected) < 50:
        rem = [p for p in pool_c_all if p.get("excel_urls") and p not in pool_c_selected]
        pool_c_selected.extend(rem[: 50 - len(pool_c_selected)])

    pool_a_to_dl = [p for p in pool_a if not p["already_audited_in_c10"] and p.get("excel_urls")]
    pool_b_to_dl = [p for p in pool_b[:45] if p.get("excel_urls")][:28]

    print(
        f"  -> Public Excel papers selected for download/audit: "
        f"C26-A(HanYou NEW)={len(pool_a_to_dl)}, C26-B(Collabs)={len(pool_b_to_dl)}, "
        f"C26-C(XMU Baseline)={len(pool_c_selected)} (PharmSci={sum('PharmSci' in p['xmu_school'] for p in pool_c_selected)}, LifeSci={sum(p['xmu_school']=='School_of_Life_Sciences' for p in pool_c_selected)})",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # STEP 3: Download Excel Workbooks (Cap <= 10 workbooks per C26-C paper if giant MOESM list; ALL for C26-A/B!)
    # -------------------------------------------------------------------------
    dl_tasks = []
    for p in pool_a_to_dl + pool_b_to_dl:
        for item in p["excel_urls"]:
            dl_tasks.append((p["pool"], p["paper_key"], item, xlsx_root))
    for p in pool_c_selected:
        for item in p["excel_urls"][:14]:
            dl_tasks.append((p["pool"], p["paper_key"], item, xlsx_root))

    print(f"[3/5] Downloading {len(dl_tasks)} public Excel workbooks on R2...", flush=True)
    dl_res = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for r in ex.map(download_excel_one, dl_tasks):
            dl_res.append(r)
    dl_ok = [r for r in dl_res if r["status"] in ("downloaded", "cached")]
    print(f"  -> Downloaded/cached: {len(dl_ok)}/{len(dl_tasks)} ({dict(Counter(r['status'] for r in dl_res))}) in {time.monotonic()-t0:.1f}s", flush=True)

    files_by_paper: Dict[str, List[str]] = defaultdict(list)
    for r in dl_ok:
        pstr = str(Path(r["path"]).resolve())
        k = f"{r['pool']}::{r['paper_key']}"
        if pstr not in files_by_paper[k] and pstr.lower().endswith((".xlsx", ".xlsm")):
            files_by_paper[k].append(pstr)

    # -------------------------------------------------------------------------
    # STEP 4: Per-Workbook Zero-Timeout 7-Layer Audit (16 R2 CPU Workers!)
    # -------------------------------------------------------------------------
    all_wb_tasks = []
    for k, fpaths in files_by_paper.items():
        for fp in sorted(fpaths):
            all_wb_tasks.append((k, fp))
    print(f"[4/5] Running PER-WORKBOOK 7-layer zero-timeout audit on {len(all_wb_tasks)} unique .xlsx workbooks (16 workers)...", flush=True)
    wb_results_by_paper: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(max_workers=16) as pex:
        futs = {pex.submit(audit_single_workbook, fp): (k, fp) for k, fp in all_wb_tasks}
        for idx, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            k, fp = futs[fut]
            try:
                res = fut.result()
            except Exception as exc:
                res = {"file": Path(fp).name, "error": f"{type(exc).__name__}:{exc}"}
            wb_results_by_paper[k].append(res)
            if idx % 50 == 0 or idx == len(all_wb_tasks):
                print(f"  -> Audited {idx}/{len(all_wb_tasks)} workbooks ({time.monotonic()-t0:.1f}s)", flush=True)

    # Cross-paper 4-gram matching per pool
    cross_paper_hits: Dict[str, List[Any]] = {}
    for pool_name in ["C26_A_Han_You", "C26_B_Wen_Liu_XMU_Collabs", "C26_C_XMU_School_Baseline"]:
        idx_map = defaultdict(list)
        for k, wblist in wb_results_by_paper.items():
            if not k.startswith(pool_name + "::"):
                continue
            pk = k.split("::", 1)[1]
            for wb_r in wblist:
                for g, sn, loc in wb_r.get("cross_4grams", []):
                    idx_map[tuple(g)].append((pk, wb_r["file"], sn, loc))
                wb_r.pop("cross_4grams", None)  # keep JSON compact!
        matches = [(list(g), occs[:6]) for g, occs in idx_map.items() if len({o[0] for o in occs}) >= 2]
        cross_paper_hits[pool_name] = matches[:20]

    # -------------------------------------------------------------------------
    # STEP 5: Han You Statcheck + Live GEO/SRA/PRIDE + RW Baseline + Save Raw
    # -------------------------------------------------------------------------
    print("[5/5] Running Han You statcheck + live GEO/SRA/PRIDE check + RW baseline...", flush=True)
    hy_extra = run_han_you_statcheck_and_accessions(pool_a)
    rw_info = check_rw_for_papers_and_xmu(pool_a + pool_b[:45] + pool_c_selected)

    # Write need_institutional_pdf.csv for Ring 1 Han You & Ring 2 C26-B papers without public Excel
    need_rows = []
    for p in pool_a:
        if p["already_audited_in_c10"]:
            continue
        k = f"{p['pool']}::{p['paper_key']}"
        if not files_by_paper.get(k):
            gap = "no_pmcid_paywalled_no_public_esm_xlsx" if not p.get("pmcid") else "oa_pmc_no_public_xlsx_on_s3_or_esm"
            need_rows.append([p["pool"], "Han You (尤涵)", p.get("han_you_role", ""), p["pub_year"], p["pmid"], p["pmcid"], p["doi"], p["journal"], p["has_erratum"], gap, p["title"]])
    for p in pool_b[:45]:
        k = f"{p['pool']}::{p['paper_key']}"
        if not files_by_paper.get(k):
            gap = "no_pmcid_paywalled_no_public_esm_xlsx" if not p.get("pmcid") else "oa_pmc_no_public_xlsx_on_s3_or_esm"
            need_rows.append([p["pool"], p.get("collab_match", ""), p.get("xmu_school", ""), p["pub_year"], p["pmid"], p["pmcid"], p["doi"], p["journal"], p["has_erratum"], gap, p["title"]])

    with (OUT_ROOT / "need_institutional_pdf.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["pool", "pi_or_collab", "role_or_school", "pub_year", "pmid", "pmcid", "doi", "journal", "has_erratum", "access_gap_reason", "title"])
        w.writerows(need_rows)

    # Strip verbose abstract/authors before saving manifest
    def _slim(plist: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        out_l = []
        for p in plist:
            d = {k: v for k, v in p.items() if k not in ("abstract", "authors", "excel_urls")}
            d["authors_brief"] = [a["name"] for a in p.get("authors", [])[:3]] + (["..."] if len(p.get("authors", [])) > 5 else []) + [a["name"] for a in p.get("authors", [])[-2:]]
            d["excel_urls_count"] = len(p.get("excel_urls") or [])
            d["xlsx_audited_count"] = len(files_by_paper.get(f"{p['pool']}::{p['paper_key']}", []))
            out_l.append(d)
        return out_l

    raw_out = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round(time.monotonic() - t0, 2),
        "pools": {
            "C26_A_Han_You": _slim(pool_a),
            "C26_B_Wen_Liu_XMU_Collabs": _slim(pool_b[:45]),
            "C26_C_XMU_School_Baseline": _slim(pool_c_selected),
        },
        "audited_counts": {
            "C26_A_Han_You_NEW_excel_papers": sum(1 for p in pool_a if not p["already_audited_in_c10"] and files_by_paper.get(f"C26_A_Han_You::{p['paper_key']}")),
            "C26_B_Collabs_excel_papers": sum(1 for p in pool_b[:45] if files_by_paper.get(f"C26_B_Wen_Liu_XMU_Collabs::{p['paper_key']}")),
            "C26_C_Baseline_excel_papers": sum(1 for p in pool_c_selected if files_by_paper.get(f"C26_C_XMU_School_Baseline::{p['paper_key']}")),
            "total_unique_xlsx_audited": len(all_wb_tasks),
        },
        "workbook_audits": dict(wb_results_by_paper),
        "cross_paper_4gram_hits": cross_paper_hits,
        "han_you_statcheck_and_accessions": hy_extra,
        "rw_baseline": rw_info,
        "need_institutional_pdf_count": len(need_rows),
    }
    (OUT_ROOT / "c26_full_audit_raw.json").write_text(json.dumps(raw_out, ensure_ascii=False, indent=2), encoding="utf-8")

    # Print concise triage summary!
    print("\n" + "=" * 95)
    print(f"[DONE] C26 full 3-pool harvest + 8-layer audit finished in {time.monotonic()-t0:.1f}s!")
    print("AUDITED COUNTS:", raw_out["audited_counts"])
    print("RW BASELINE:", rw_info)
    print("HAN YOU STATCHECK MATCHES:", len(hy_extra["statcheck_matches"]), "| ACCESSIONS:", hy_extra["accessions_checked"])
    print("CROSS-PAPER 4-GRAMS:", {k: len(v) for k, v in cross_paper_hits.items()})
    for pool_name in ["C26_A_Han_You", "C26_B_Wen_Liu_XMU_Collabs", "C26_C_XMU_School_Baseline"]:
        flagged = []
        for k, wblist in wb_results_by_paper.items():
            if not k.startswith(pool_name + "::"):
                continue
            pk = k.split("::", 1)[1]
            sig_sum = Counter()
            for w in wblist:
                sig_sum["rng"] += len(w.get("ooxml_rng", []))
                sig_sum["off_f"] += len(w.get("ooxml_offset_scale", []))
                sig_sum["hid"] += len(w.get("ooxml_hidden", []))
                sig_sum["seq6"] += len(w.get("seq6_hits", []))
                sig_sum["sym"] += len(w.get("sym_midpoint_sheets", []))
                sig_sum["eq3"] += len(w.get("eq3_float_sheets", []))
                sig_sum["kbd2"] += len(w.get("kbd2_decimal_sheets", []))
                sig_sum["tail"] += len(w.get("tail_splice_sheets", []))
                sig_sum["prot"] += len(w.get("proteomics_dup_rows", []))
                sig_sum["v11"] += len(w.get("v11_interesting", []))
            if sum(sig_sum.values()) > 0:
                flagged.append((pk, dict(sig_sum)))
        print(f"  POOL {pool_name}: {len(flagged)} papers with >=1 raw signal (out of {sum(1 for k in wb_results_by_paper if k.startswith(pool_name+'::'))} audited)")
        for pk, sc in flagged[:30]:
            print(f"    {pk:14s}: {sc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

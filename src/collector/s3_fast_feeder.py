#!/usr/bin/env python3
"""
AWS S3 `pmc-oa-opendata` Ultra-Fast Supplementary `.xlsx` + Figure URL Feeder
for Strictly UNFLAGGED 2019-2024 Flagship NSFC Jieqing Papers.

Runs exclusively on R2 under `/home/auditor/10T3/paper_audit/s3_fast_feeder/`.
Read-only inputs:
  - /home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl
  - /home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite
  - /home/auditor/10T3/paper_audit/vector_excel/excel_forensics.py (imported read-only)

Outputs on R2 (`/home/auditor/10T3/paper_audit/s3_fast_feeder/`):
  - s3_catalog.json                   : Complete S3 object catalog for 250 flagship papers
  - s3_figure_urls_for_gpu.json       : Compact (<500 KB) PI/Grant-grouped S3 figure URL manifest
  - xlsx/{PMCID}/*.xlsx|xls           : Downloaded supplementary spreadsheets (<=20 MB each)
  - s3_xlsx_audit_report.json         : Full Agent-2 excel_forensics + raw OOXML <f>/RNG/hidden/comment audit
  - manual_inspection_candidates.json : Detailed evidence dump for strict zero-FP manual verification
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import json
import re
import sqlite3
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import httpx

# Add Agent 2's parent dir read-only to import excel_forensics cleanly
sys.path.insert(0, "/home/auditor/10T3/paper_audit")
from vector_excel import excel_forensics  # type: ignore  # noqa: E402

JIEQING_JSONL = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl")
RW_SQLITE = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
OUT_ROOT = Path("/home/auditor/10T3/paper_audit/s3_fast_feeder")

UA = "PaperAuditS3Feeder/1.0 (Academic Research Integrity Audit; mailto:audit@research-integrity.org)"

# Elite / High-Impact Flagship journal patterns aligned with Agent 13 macro analysis
FLAGSHIP_JOURNAL_PATTERNS = (
    "nature", "science", "cell", "proceedings of the national academy", "pnas",
    "elife", "embo", "nucleic acids research", "advanced science", "advanced materials",
    "signal transduction and targeted therapy", "molecular cancer", "molecular therapy",
    "oncogene", "cancer research", "cancer cell", "cancer discovery", "clinical cancer research",
    "journal of clinical investigation", "journal of experimental medicine",
    "journal of experimental & clinical cancer research", "journal of hematology & oncology",
    "genome biology", "genome research", "genome medicine", "the plant cell",
    "plant biotechnology journal", "journal of nanobiotechnology", "clinical and translational medicine",
    "cellular and molecular life sciences", "cell proliferation", "cell death",
    "theranostics", "autophagy", "hepatology", "gut", "blood", "immunity", "circulation",
    "plos biology", "plos genetics", "plos pathogens", "mbio", "redox biology",
    "protein & cell", "national science review", "science bulletin", "research (washington",
    "journal of biological chemistry", "journal of cell biology", "developmental cell",
    "molecular cell", "current biology", "neuron", "aging cell", "biomaterials",
    "acs nano", "small", "angewandte", "journal of the american chemical society",
    "lancet", "bmj", "jama", "new england journal", "annals of oncology",
)

# Raw OOXML formula forensic regexes
RNG_FORMULA_RE = re.compile(
    r"\b(?:RAND|RANDBETWEEN|RANDARRAY|NORM\.INV|NORMINV|NORM\.S\.INV|NORMSINV|LOGNORM\.INV|T\.INV)\s*\(",
    re.I,
)
# Pure cell reference + constant offset (e.g. =B2+0.2, =Sheet1!C4-3.5)
OFFSET_FORMULA_RE = re.compile(
    r"^\s*=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([+-])\s*(\d+(?:\.\d+)?)\s*$"
)
# Pure cell reference * constant factor (e.g. =B2*1.05, =B2*0.92)
SCALE_FORMULA_RE = re.compile(
    r"^\s*=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([*/])\s*(\d+(?:\.\d+)?)\s*$"
)
# Cell reference * factor + offset (e.g. =B2*1.05+0.2)
AFFINE_FORMULA_RE = re.compile(
    r"^\s*=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([*/])\s*(\d+(?:\.\d+)?)\s*([+-])\s*(\d+(?:\.\d+)?)\s*$"
)

# Standard unit conversion multipliers (benign)
BENIGN_FACTORS = {
    0.000001, 0.0001, 0.001, 0.01, 0.1, 0.5, 1.0, 2.0, 3.0, 4.0, 10.0, 12.0, 24.0,
    60.0, 100.0, 1000.0, 3600.0, 10000.0, 100000.0, 1000000.0,
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def load_rw_blocklists(sqlite_path: Path) -> Tuple[set, set]:
    """Load all OriginalPaperDOIs (normalized) and OriginalPaperPMIDs from Retraction Watch SQLite."""
    db = sqlite3.connect(f"file:{sqlite_path}?mode=ro", uri=True)
    rw_dois = set()
    rw_pmids = set()
    for (d,) in db.execute("SELECT original_doi_norm FROM retractions WHERE original_doi_norm IS NOT NULL AND original_doi_norm != ''"):
        rw_dois.add(str(d).strip().lower())
    for (d,) in db.execute("SELECT original_doi FROM retractions WHERE original_doi IS NOT NULL AND original_doi != ''"):
        s = re.sub(r"^https?://(dx\.)?doi\.org/", "", str(d).strip(), flags=re.I).lower()
        if s:
            rw_dois.add(s)
    for (p,) in db.execute("SELECT original_pmid FROM retractions WHERE original_pmid IS NOT NULL AND original_pmid != '' AND original_pmid != '0'"):
        rw_pmids.add(str(p).strip())
    db.close()
    return rw_dois, rw_pmids


def is_flagship_journal(journal: str) -> bool:
    jl = (journal or "").strip().lower()
    if not jl:
        return False
    return any(pat in jl for pat in FLAGSHIP_JOURNAL_PATTERNS)


def select_unflagged_flagship_papers(
    jsonl_path: Path,
    rw_dois: set,
    rw_pmids: set,
    target_count: int = 250,
    year_min: int = 2019,
    year_max: int = 2024,
) -> Tuple[List[Dict[str, Any]], Dict[str, int]]:
    """Filter strictly unflagged 2019-2024 Jieqing PMC papers and rank top flagship candidates."""
    stats = Counter()
    eligible: List[Dict[str, Any]] = []
    grant_counts = Counter()

    raw_rows: List[Dict[str, Any]] = []
    with jsonl_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            stats["total_jsonl"] += 1
            d = json.loads(line)
            yr = d.get("pub_year")
            pmcid = (d.get("pmcid") or "").strip().upper()
            if pmcid and not pmcid.startswith("PMC"):
                pmcid = "PMC" + pmcid
            if not pmcid or not yr or not (year_min <= int(yr) <= year_max):
                continue
            stats["in_2019_2024_with_pmcid"] += 1

            # Strict unflagged filter
            doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", (d.get("doi") or "").strip(), flags=re.I).lower()
            pmid = str(d.get("pmid") or "").strip()
            pub_types_l = " ".join(str(x).lower() for x in (d.get("pub_types") or []))
            cc_l = " ".join(json.dumps(x).lower() for x in (d.get("comments_corrections") or []))

            if (
                d.get("is_retracted")
                or d.get("is_erratum")
                or d.get("is_eoc")
                or "retract" in pub_types_l
                or "erratum" in pub_types_l
                or "expression of concern" in pub_types_l
                or "retractionin" in cc_l
                or "expressionofconcernin" in cc_l
            ):
                stats["excluded_pubmed_flagged"] += 1
                continue
            if (doi and doi in rw_dois) or (pmid and pmid in rw_pmids):
                stats["excluded_retraction_watch"] += 1
                continue

            stats["strictly_unflagged_pool"] += 1
            d["_pmcid"] = pmcid
            d["_doi_norm"] = doi
            d["_is_flagship"] = is_flagship_journal(d.get("journal", ""))
            for g in d.get("nsfc_jieqing_grants") or []:
                grant_counts[str(g)] += 1
            raw_rows.append(d)

    # Deduplicate by PMCID
    by_pmcid: Dict[str, Dict[str, Any]] = {}
    for d in raw_rows:
        by_pmcid[d["_pmcid"]] = d
    eligible = list(by_pmcid.values())
    stats["unique_unflagged_pmcids"] = len(eligible)

    # Rank: Flagship journals first, then wetlab_hits, then multi-paper PI/Grant density, then recent years
    def sort_key(d: Dict[str, Any]) -> Tuple[int, int, int, int, str]:
        flagship = 1 if d["_is_flagship"] else 0
        wetlab = 1 if (d.get("wetlab_hits") or []) else 0
        max_g = max((grant_counts[str(g)] for g in (d.get("nsfc_jieqing_grants") or [])), default=1)
        yr = int(d.get("pub_year") or 0)
        return (-flagship, -wetlab, -max_g, -yr, d["_pmcid"])

    eligible.sort(key=sort_key)
    selected = eligible[:target_count]
    stats["selected_target_count"] = len(selected)
    stats["selected_flagship_count"] = sum(1 for d in selected if d["_is_flagship"])
    stats["selected_wetlab_count"] = sum(1 for d in selected if d.get("wetlab_hits"))
    return selected, dict(stats)


def list_s3_for_paper(paper: Dict[str, Any]) -> Dict[str, Any]:
    """Query AWS S3 pmc-oa-opendata for all objects under {PMCID}. prefix."""
    pmcid = paper["_pmcid"]
    objects: List[Dict[str, Any]] = []
    token: Optional[str] = None
    error: Optional[str] = None

    try:
        with httpx.Client(timeout=20.0, follow_redirects=True) as client:
            for _ in range(5):  # up to 5000 objects safety cap
                params: Dict[str, str] = {"list-type": "2", "prefix": f"{pmcid}."}
                if token:
                    params["continuation-token"] = token
                r = client.get("https://pmc-oa-opendata.s3.amazonaws.com/", params=params, headers={"User-Agent": UA})
                if r.status_code != 200:
                    error = f"HTTP_{r.status_code}"
                    break
                root = ET.fromstring(r.text)
                for contents in root.iter():
                    if not contents.tag.endswith("Contents"):
                        continue
                    key, size = None, 0
                    for ch in contents:
                        if ch.tag.endswith("Key"):
                            key = ch.text
                        elif ch.tag.endswith("Size") and ch.text and ch.text.isdigit():
                            size = int(ch.text)
                    if key:
                        objects.append({
                            "key": key,
                            "filename": key.split("/")[-1],
                            "size": size,
                            "url": f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(key, safe='/')}",
                        })
                # Pagination check
                is_trunc = any(el.tag.endswith("IsTruncated") and (el.text or "").lower() == "true" for el in root)
                if not is_trunc:
                    break
                next_tok = next((el.text for el in root if el.tag.endswith("NextContinuationToken")), None)
                if not next_tok:
                    break
                token = next_tok
    except Exception as exc:
        error = f"{type(exc).__name__}:{exc}"

    # Categorize S3 objects
    pdfs, xmls, figs, excels, csvs, other_supp = [], [], [], [], [], []
    for o in objects:
        fn = o["filename"]
        fl = fn.lower()
        ext = Path(fl).suffix
        if ext in (".xml", ".nxml"):
            xmls.append(o)
        elif ext in (".xlsx", ".xlsm", ".xls"):
            excels.append(o)
        elif ext in (".csv", ".tsv"):
            csvs.append(o)
        elif ext in (".jpg", ".jpeg", ".png", ".tif", ".tiff"):
            figs.append(o)
        elif ext == ".pdf":
            pdfs.append(o)
        else:
            other_supp.append(o)

    grants = [str(g) for g in (paper.get("nsfc_jieqing_grants") or [])]
    corr_names = [c.get("name") for c in (paper.get("corresponding_authors") or []) if c.get("name")]
    pi_name = corr_names[-1] if corr_names else (paper.get("last_author") or "Unknown")

    return {
        "pmcid": pmcid,
        "pmid": str(paper.get("pmid") or ""),
        "doi": paper["_doi_norm"],
        "pub_year": paper.get("pub_year"),
        "journal": paper.get("journal", ""),
        "is_flagship": paper["_is_flagship"],
        "title": paper.get("title", ""),
        "grants": grants,
        "pi_name": pi_name,
        "last_author": paper.get("last_author", ""),
        "wetlab_hits": paper.get("wetlab_hits") or [],
        "s3_error": error,
        "s3_total_objects": len(objects),
        "counts": {
            "pdf": len(pdfs),
            "xml": len(xmls),
            "figures": len(figs),
            "excel": len(excels),
            "csv_tsv": len(csvs),
            "other_supp": len(other_supp),
        },
        "excel_objects": excels,
        "csv_objects": csvs,
        "figure_objects": figs,
        "pdf_objects": pdfs,
        "xml_objects": xmls,
    }


def download_one_excel(task: Tuple[str, Dict[str, Any], Path, int, float]) -> Dict[str, Any]:
    """Download one S3 Excel file (<= max_bytes) to xlsx/{PMCID}/{filename} with walltime cap."""
    pmcid, obj, xlsx_root, max_bytes, max_seconds = task
    fname = re.sub(r"[^A-Za-z0-9._-]+", "_", obj["filename"]).strip("._") or "supp.xlsx"
    dest = xlsx_root / pmcid / fname
    dest.parent.mkdir(parents=True, exist_ok=True)

    if obj["size"] > max_bytes:
        return {"pmcid": pmcid, "filename": fname, "status": "skipped_too_large", "size": obj["size"], "url": obj["url"]}

    if dest.is_file() and dest.stat().st_size == obj["size"] and obj["size"] > 0:
        return {
            "pmcid": pmcid,
            "filename": fname,
            "path": str(dest),
            "status": "cached",
            "size": dest.stat().st_size,
            "sha256": sha256_file(dest),
            "url": obj["url"],
        }

    tmp = dest.with_suffix(dest.suffix + ".part")
    for attempt in range(2):
        t0 = time.monotonic()
        try:
            with httpx.Client(timeout=30.0, follow_redirects=True) as client:
                with client.stream("GET", obj["url"], headers={"User-Agent": UA}) as r:
                    if r.status_code != 200:
                        return {"pmcid": pmcid, "filename": fname, "status": f"http_{r.status_code}", "url": obj["url"]}
                    total = 0
                    with tmp.open("wb") as fh:
                        for chunk in r.iter_bytes(65536):
                            if (time.monotonic() - t0) > max_seconds:
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return {"pmcid": pmcid, "filename": fname, "status": f"skipped_slow_{int(max_seconds)}s", "size": obj["size"], "url": obj["url"]}
                            total += len(chunk)
                            if total > max_bytes:
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return {"pmcid": pmcid, "filename": fname, "status": "exceeded_limit", "url": obj["url"]}
                            fh.write(chunk)
            tmp.replace(dest)
            return {
                "pmcid": pmcid,
                "filename": fname,
                "path": str(dest),
                "status": "downloaded",
                "size": dest.stat().st_size,
                "sha256": sha256_file(dest),
                "url": obj["url"],
            }
        except Exception as exc:
            tmp.unlink(missing_ok=True)
            if attempt == 1:
                return {"pmcid": pmcid, "filename": fname, "status": f"error:{exc}", "url": obj["url"]}
            time.sleep(1.0)
    return {"pmcid": pmcid, "filename": fname, "status": "failed", "url": obj["url"]}


def inspect_ooxml_formulas_hidden_comments(xlsx_path: Path) -> Dict[str, Any]:
    """
    Deep raw OOXML XML forensic audit on an .xlsx/.xlsm workbook:
      1. Volatile RNG fabrication formulas (RAND, RANDBETWEEN, NORM.INV(RAND), ...)
      2. Suspicious cell-reference constant-offset / scaling / affine formulas (=B2+0.2, =B2*1.05)
      3. Hidden / veryHidden sheets with non-empty data
      4. All cell comments / threaded comments verbatim
      5. OOXML core metadata (creator, lastModifiedBy, created, modified)
    """
    res: Dict[str, Any] = {
        "file": xlsx_path.name,
        "path": str(xlsx_path),
        "is_ooxml_zip": False,
        "formula_total_count": 0,
        "rng_formulas": [],
        "offset_or_scale_formulas": [],
        "hidden_sheets": [],
        "comments": [],
        "metadata": {},
        "parse_error": None,
    }
    if not zipfile.is_zipfile(xlsx_path):
        res["parse_error"] = "not_ooxml_zip_probably_legacy_xls_or_corrupt"
        return res

    res["is_ooxml_zip"] = True
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            names = zf.namelist()

            # 1. Core metadata
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in croot:
                        tag = el.tag.split("}")[-1]
                        if el.text and el.text.strip():
                            res["metadata"][tag] = el.text.strip()
                except Exception:
                    pass

            # 2. Workbook sheet names & hidden state
            sheet_map: Dict[str, Dict[str, str]] = {}  # sheet_path -> {name, state}
            if "xl/workbook.xml" in names:
                wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
                rel_map: Dict[str, str] = {}
                if "xl/_rels/workbook.xml.rels" in names:
                    rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    for rel in rr:
                        rid = rel.attrib.get("Id")
                        tgt = rel.attrib.get("Target", "")
                        if rid and tgt:
                            norm_tgt = tgt.lstrip("/")
                            if not norm_tgt.startswith("xl/"):
                                norm_tgt = "xl/" + norm_tgt
                            rel_map[rid] = norm_tgt
                for idx_s, sh in enumerate(wb_root.iter()):
                    if not sh.tag.endswith("}sheet") and sh.tag != "sheet":
                        continue
                    sname = sh.attrib.get("name", f"Sheet{idx_s+1}")
                    state = sh.attrib.get("state", "visible")
                    rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                    spath = rel_map.get(rid, f"xl/worksheets/sheet{idx_s+1}.xml") if rid else f"xl/worksheets/sheet{idx_s+1}.xml"
                    sheet_map[spath] = {"name": sname, "state": state}

            # 3. Shared strings (for reading cell headers/context if needed)
            shared_strings: List[str] = []
            if "xl/sharedStrings.xml" in names:
                try:
                    ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                    for si in ss_root:
                        if si.tag.endswith("}si") or si.tag == "si":
                            txt = "".join(t.text or "" for t in si.iter() if t.tag.endswith("}t") or t.tag == "t")
                            shared_strings.append(txt)
                except Exception:
                    pass

            # 4. Scan every worksheet XML for <f> formulas and hidden-sheet cell counts
            sheet_xmls = sorted(n for n in names if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"))
            for spath in sheet_xmls:
                sinfo = sheet_map.get(spath, {"name": Path(spath).stem, "state": "visible"})
                sname = sinfo["name"]
                sstate = sinfo["state"]
                non_empty_cells = 0
                numeric_cells = 0
                sample_vals: List[str] = []

                try:
                    sroot = ET.fromstring(zf.read(spath))
                except Exception:
                    continue

                for c_el in sroot.iter():
                    if not (c_el.tag.endswith("}c") or c_el.tag == "c"):
                        continue
                    ref = c_el.attrib.get("r", "")
                    ctype = c_el.attrib.get("t", "")
                    f_el = None
                    v_el = None
                    for ch in c_el:
                        if ch.tag.endswith("}f") or ch.tag == "f":
                            f_el = ch
                        elif ch.tag.endswith("}v") or ch.tag == "v":
                            v_el = ch

                    val_str = ""
                    if v_el is not None and v_el.text is not None:
                        non_empty_cells += 1
                        if ctype == "s" and v_el.text.isdigit() and int(v_el.text) < len(shared_strings):
                            val_str = shared_strings[int(v_el.text)][:80]
                        else:
                            val_str = v_el.text.strip()
                            if ctype in ("", "n"):
                                numeric_cells += 1
                        if len(sample_vals) < 12:
                            sample_vals.append(f"{ref}={val_str}")

                    if f_el is not None:
                        ftxt = (f_el.text or "").strip()
                        if not ftxt:
                            continue
                        res["formula_total_count"] += 1

                        # Check A: RNG / Volatile fabrication functions
                        if RNG_FORMULA_RE.search(ftxt):
                            if len(res["rng_formulas"]) < 50:
                                res["rng_formulas"].append({
                                    "sheet": sname,
                                    "cell": ref,
                                    "formula": ftxt,
                                    "cached_value": val_str,
                                })

                        # Check B: Pure cell-ref constant offset (=B2+0.2)
                        m_off = OFFSET_FORMULA_RE.match(ftxt)
                        if m_off:
                            op, num_s = m_off.group(1), m_off.group(2)
                            num_v = float(num_s)
                            # Ignore trivial index step +1 / -1 or +0
                            if num_v != 0.0 and num_v != 1.0:
                                if len(res["offset_or_scale_formulas"]) < 50:
                                    res["offset_or_scale_formulas"].append({
                                        "kind": "constant_offset_formula",
                                        "sheet": sname,
                                        "cell": ref,
                                        "formula": ftxt,
                                        "op": op,
                                        "constant": num_v,
                                        "cached_value": val_str,
                                    })

                        # Check C: Pure cell-ref arbitrary scaling (=B2*1.05)
                        m_sc = SCALE_FORMULA_RE.match(ftxt)
                        if m_sc:
                            op, num_s = m_sc.group(1), m_sc.group(2)
                            num_v = float(num_s)
                            if num_v not in BENIGN_FACTORS and num_v != 0.0:
                                if len(res["offset_or_scale_formulas"]) < 50:
                                    res["offset_or_scale_formulas"].append({
                                        "kind": "arbitrary_scale_formula",
                                        "sheet": sname,
                                        "cell": ref,
                                        "formula": ftxt,
                                        "op": op,
                                        "factor": num_v,
                                        "cached_value": val_str,
                                    })

                        # Check D: Pure cell-ref affine transform (=B2*1.05+0.2)
                        m_af = AFFINE_FORMULA_RE.match(ftxt)
                        if m_af:
                            if len(res["offset_or_scale_formulas"]) < 50:
                                res["offset_or_scale_formulas"].append({
                                    "kind": "affine_transform_formula",
                                    "sheet": sname,
                                    "cell": ref,
                                    "formula": ftxt,
                                    "cached_value": val_str,
                                })

                if sstate in ("hidden", "veryHidden") and non_empty_cells > 0:
                    res["hidden_sheets"].append({
                        "sheet": sname,
                        "state": sstate,
                        "non_empty_cells": non_empty_cells,
                        "numeric_cells": numeric_cells,
                        "sample_cells": sample_vals,
                    })

            # 5. Cell comments (legacy comments*.xml + modern threadedComments/*.xml)
            comment_xmls = sorted(
                n for n in names
                if (n.startswith("xl/comments") or n.startswith("xl/threadedComments/")) and n.endswith(".xml")
            )
            for cpath in comment_xmls:
                try:
                    croot = ET.fromstring(zf.read(cpath))
                    # Legacy comments
                    for cm in croot.iter():
                        if cm.tag.endswith("}comment") or cm.tag == "comment":
                            ref = cm.attrib.get("ref", "")
                            txt = "".join(t.text or "" for t in cm.iter() if t.tag.endswith("}t") or t.tag == "t").strip()
                            if txt and len(res["comments"]) < 50:
                                res["comments"].append({"source": cpath, "ref": ref, "text": txt[:400]})
                        elif cm.tag.endswith("}threadedComment") or cm.tag == "threadedComment":
                            ref = cm.attrib.get("ref", "")
                            txt = "".join(t.text or "" for t in cm.iter() if t.tag.endswith("}text") or t.tag == "text").strip()
                            if txt and len(res["comments"]) < 50:
                                res["comments"].append({"source": cpath, "ref": ref, "text": txt[:400]})
                except Exception:
                    pass
    except Exception as exc:
        res["parse_error"] = f"{type(exc).__name__}:{exc}"

    return res


def build_gpu_figure_manifest(
    catalog: List[Dict[str, Any]],
    out_path: Path,
    max_bytes: int = 480_000,
) -> Dict[str, Any]:
    """
    Build compact (< 500 KB) S3 Direct Figure URL Manifest grouped by PI / NSFC Jieqing Grant
    so local RTX 5060 GPU streams figures straight from AWS S3 with 0 KB over frp.
    """
    groups: Dict[str, Dict[str, Any]] = {}
    for entry in catalog:
        # Prefer .jpg/.jpeg/.png figures for direct GPU streaming
        jpg_urls = [
            o["url"] for o in entry["figure_objects"]
            if o["filename"].lower().endswith((".jpg", ".jpeg", ".png"))
        ]
        if not jpg_urls:
            continue
        grant_id = entry["grants"][0] if entry["grants"] else "NO_GRANT"
        pi_key = f"{grant_id}__{entry['pi_name']}"
        if pi_key not in groups:
            groups[pi_key] = {
                "group_id": pi_key,
                "grant_id": grant_id,
                "pi_name": entry["pi_name"],
                "paper_count": 0,
                "figure_count": 0,
                "papers": [],
            }
        groups[pi_key]["papers"].append({
            "pmcid": entry["pmcid"],
            "doi": entry["doi"],
            "pmid": entry["pmid"],
            "year": entry["pub_year"],
            "journal": entry["journal"],
            "is_flagship": entry["is_flagship"],
            "wetlab_hits": entry["wetlab_hits"],
            "figure_urls": jpg_urls,
        })
        groups[pi_key]["paper_count"] += 1
        groups[pi_key]["figure_count"] += len(jpg_urls)

    sorted_groups = sorted(
        groups.values(),
        key=lambda g: (-g["paper_count"], -g["figure_count"], g["group_id"]),
    )

    payload = {
        "schema_version": "s3_figure_urls_for_gpu.v1",
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "AWS S3 pmc-oa-opendata (strictly unflagged 2019-2024 Flagship NSFC Jieqing)",
        "total_groups": len(sorted_groups),
        "multi_paper_groups": sum(1 for g in sorted_groups if g["paper_count"] >= 2),
        "total_papers_with_figures": sum(g["paper_count"] for g in sorted_groups),
        "total_figure_urls": sum(g["figure_count"] for g in sorted_groups),
        "pi_grant_groups": sorted_groups,
    }
    raw_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    # Enforce strict < 500 KB budget if needed by trimming single-paper groups from tail
    while len(raw_json.encode("utf-8")) > max_bytes and len(payload["pi_grant_groups"]) > 1:
        payload["pi_grant_groups"].pop()
        payload["total_groups"] = len(payload["pi_grant_groups"])
        payload["multi_paper_groups"] = sum(1 for g in payload["pi_grant_groups"] if g["paper_count"] >= 2)
        payload["total_papers_with_figures"] = sum(g["paper_count"] for g in payload["pi_grant_groups"])
        payload["total_figure_urls"] = sum(g["figure_count"] for g in payload["pi_grant_groups"])
        raw_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))

    out_path.write_text(raw_json, encoding="utf-8")
    return {
        "path": str(out_path),
        "size_bytes": out_path.stat().st_size,
        "total_groups": payload["total_groups"],
        "multi_paper_groups": payload["multi_paper_groups"],
        "total_papers_with_figures": payload["total_papers_with_figures"],
        "total_figure_urls": payload["total_figure_urls"],
    }


def audit_one_paper_excel(args_tuple: Tuple[str, Dict[str, Any], List[Dict[str, Any]]]) -> Dict[str, Any]:
    """Run raw OOXML <f>/RNG/hidden/comment check (ALL workbooks) + Agent 2 excel_forensics (<=2.5 MB Source Data)."""
    import signal

    pmcid, pmeta, files = args_tuple
    ooxml_files = [Path(f["path"]) for f in files if Path(f["path"]).suffix.lower() in (".xlsx", ".xlsm")]
    legacy_xls = [Path(f["path"]) for f in files if Path(f["path"]).suffix.lower() == ".xls"]

    # 1. Raw OOXML <f> RNG / offset / scale / hidden-sheet / comment audit on ALL workbooks (fast XML pass!)
    ooxml_reports: List[Dict[str, Any]] = []
    for fp in ooxml_files:
        ooxml_reports.append(inspect_ooxml_formulas_hidden_comments(fp))

    # 2. Agent 2 excel_forensics on experimental / Source Data workbooks (<= 2.5 MB) with 45s safety guard
    a2_res: Dict[str, Any] = {"findings": [], "summary": {}}
    a2_files = [str(p) for p in ooxml_files if p.stat().st_size <= int(2.5 * 1024 * 1024)]
    a2_skipped_large = [
        {"file": p.name, "size_mb": round(p.stat().st_size / 1e6, 2)}
        for p in ooxml_files
        if p.stat().st_size > int(2.5 * 1024 * 1024)
    ]

    def _timeout_handler(signum: int, frame: Any) -> None:
        raise TimeoutError("agent2_excel_forensics_timeout_45s")

    if a2_files:
        old_handler = signal.signal(signal.SIGALRM, _timeout_handler)
        signal.alarm(45)
        try:
            a2_res = excel_forensics.audit_excel_files(a2_files)
            a2_res.pop("_finding_objects", None)
            a2_res.pop("non_benign_raw_numbers_sample", None)
        except Exception as exc:
            a2_res = {"error": f"{type(exc).__name__}:{exc}", "findings": [], "summary": {}}
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, old_handler)

    a2_findings = a2_res.get("findings") or []
    l1_a2 = [f for f in a2_findings if f.get("tier") == "L1"]
    l2_a2 = [f for f in a2_findings if f.get("tier") == "L2"]
    l3_a2 = [f for f in a2_findings if f.get("tier") == "L3"]

    has_signal = bool(
        l1_a2
        or l2_a2
        or any(
            r["rng_formulas"] or r["offset_or_scale_formulas"] or r["hidden_sheets"] or r["comments"]
            for r in ooxml_reports
        )
    )
    return {
        "pmcid": pmcid,
        "doi": pmeta["doi"],
        "pmid": pmeta["pmid"],
        "pub_year": pmeta["pub_year"],
        "journal": pmeta["journal"],
        "title": pmeta["title"],
        "grants": pmeta["grants"],
        "pi_name": pmeta["pi_name"],
        "ooxml_file_count": len(ooxml_files),
        "agent2_audited_count": len(a2_files),
        "legacy_xls_count": len(legacy_xls),
        "a2_skipped_large_gt2p5mb": a2_skipped_large,
        "a2_error": a2_res.get("error"),
        "agent2_summary": a2_res.get("summary", {}),
        "agent2_l1_count": len(l1_a2),
        "agent2_l2_count": len(l2_a2),
        "agent2_l3_count": len(l3_a2),
        "agent2_findings": a2_findings[:40],
        "ooxml_reports": ooxml_reports,
        "has_manual_review_signal": has_signal,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="AWS S3 pmc-oa-opendata Fast Feeder & Excel Forensic Auditor")
    parser.add_argument("--target-papers", type=int, default=250, help="Number of strictly unflagged 2019-2024 Jieqing papers to query on S3")
    parser.add_argument("--workers", type=int, default=20, help="Concurrent S3 query workers")
    parser.add_argument("--audit-workers", type=int, default=16, help="Parallel CPU workers on R2 for Excel forensic auditing")
    parser.add_argument("--max-xlsx-mb", type=int, default=20, help="Max MB per downloaded .xlsx/.xls file")
    parser.add_argument("--max-dl-seconds", type=float, default=25.0, help="Walltime cap per single S3 file download")
    parser.add_argument("--reuse-catalog", action="store_true", help="Reuse existing s3_catalog.json if present")
    parser.add_argument("--skip-slow-retry", action="store_true", help="Only audit already-downloaded Excel files on disk")
    args = parser.parse_args()

    t0 = time.monotonic()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    xlsx_root = OUT_ROOT / "xlsx"
    xlsx_root.mkdir(parents=True, exist_ok=True)

    cat_path = OUT_ROOT / "s3_catalog.json"
    if args.reuse_catalog and cat_path.is_file():
        print("[1-2/5] Reusing existing s3_catalog.json on R2...", flush=True)
        loaded_cat = json.loads(cat_path.read_text(encoding="utf-8"))
        sel_stats = loaded_cat["selection_stats"]
        catalog = loaded_cat["papers"]
    else:
        print("[1/5] Loading Retraction Watch SQLite blocklist & selecting strictly unflagged 2019-2024 Flagship Jieqing PMC papers...", flush=True)
        rw_dois, rw_pmids = load_rw_blocklists(RW_SQLITE)
        print(f"  -> RW blocklist loaded: {len(rw_dois)} normalized DOIs, {len(rw_pmids)} PMIDs", flush=True)
        selected, sel_stats = select_unflagged_flagship_papers(
            JIEQING_JSONL, rw_dois, rw_pmids, target_count=args.target_papers
        )
        print(f"  -> Selection stats: {json.dumps(sel_stats)}", flush=True)

        print(f"[2/5] Querying AWS S3 pmc-oa-opendata concurrently for {len(selected)} papers ({args.workers} threads)...", flush=True)
        catalog = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            for idx, res in enumerate(ex.map(list_s3_for_paper, selected), 1):
                catalog.append(res)
                if idx % 50 == 0 or idx == len(selected):
                    print(f"  -> Cataloged {idx}/{len(selected)} papers ({time.monotonic()-t0:.1f}s)", flush=True)

        cat_path.write_text(
            json.dumps({"selection_stats": sel_stats, "papers": catalog}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    s3_hit_papers = sum(1 for c in catalog if c["s3_total_objects"] > 0)
    total_figs = sum(c["counts"]["figures"] for c in catalog)
    total_excels = sum(c["counts"]["excel"] for c in catalog)
    total_csvs = sum(c["counts"]["csv_tsv"] for c in catalog)
    total_pdfs = sum(c["counts"]["pdf"] for c in catalog)
    total_xmls = sum(c["counts"]["xml"] for c in catalog)
    papers_with_excel = sum(1 for c in catalog if c["counts"]["excel"] > 0)
    print(
        f"  -> S3 Catalog Summary: {s3_hit_papers}/{len(catalog)} papers present on S3 | "
        f"PDFs={total_pdfs}, XMLs={total_xmls}, Figures={total_figs}, "
        f"Excel={total_excels} (across {papers_with_excel} papers), CSV/TSV={total_csvs}",
        flush=True,
    )

    print("[3/5] Building compact S3 Direct Figure URL Manifest for local RTX 5060 GPU...", flush=True)
    gpu_manifest_stats = build_gpu_figure_manifest(catalog, OUT_ROOT / "s3_figure_urls_for_gpu.json")
    print(f"  -> GPU Manifest: {json.dumps(gpu_manifest_stats)}", flush=True)

    print(f"[4/5] Downloading discovered S3 .xlsx/.xlsm/.xls files (<= {args.max_xlsx_mb} MB, cap {args.max_dl_seconds}s/file)...", flush=True)
    max_bytes = args.max_xlsx_mb * 1024 * 1024
    dl_tasks: List[Tuple[str, Dict[str, Any], Path, int, float]] = []
    for c in catalog:
        for eo in c["excel_objects"]:
            dl_tasks.append((c["pmcid"], eo, xlsx_root, max_bytes, args.max_dl_seconds))

    dl_results: List[Dict[str, Any]] = []
    if args.skip_slow_retry:
        for pmcid, eo, root_x, max_b, _ in dl_tasks:
            fname = re.sub(r"[^A-Za-z0-9._-]+", "_", eo["filename"]).strip("._") or "supp.xlsx"
            dest = root_x / pmcid / fname
            if dest.is_file() and dest.stat().st_size > 0:
                dl_results.append({
                    "pmcid": pmcid,
                    "filename": fname,
                    "path": str(dest),
                    "status": "cached",
                    "size": dest.stat().st_size,
                    "sha256": sha256_file(dest),
                    "url": eo["url"],
                })
            elif eo["size"] > max_b:
                dl_results.append({"pmcid": pmcid, "filename": fname, "status": "skipped_too_large", "size": eo["size"], "url": eo["url"]})
            else:
                dl_results.append({"pmcid": pmcid, "filename": fname, "status": "skipped_slow", "size": eo["size"], "url": eo["url"]})
    elif dl_tasks:
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            for r in ex.map(download_one_excel, dl_tasks):
                dl_results.append(r)

    dl_ok = [r for r in dl_results if r["status"] in ("downloaded", "cached")]
    dl_status_counts = Counter(r["status"] for r in dl_results)
    print(f"  -> Excel download complete: {len(dl_ok)}/{len(dl_tasks)} ready on R2 disk ({dict(dl_status_counts)})", flush=True)

    print(f"[5/5] Running Agent 2 excel_forensics.py + Raw OOXML <f>/RNG/Hidden/Comment Forensics ({args.audit_workers} workers)...", flush=True)
    by_pmcid_files: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for r in dl_ok:
        by_pmcid_files[r["pmcid"]].append(r)
    paper_meta_map = {c["pmcid"]: c for c in catalog}

    audit_tasks = [(pmcid, paper_meta_map[pmcid], files) for pmcid, files in sorted(by_pmcid_files.items())]
    paper_audits: List[Dict[str, Any]] = []
    manual_candidates: List[Dict[str, Any]] = []
    tier_totals = Counter()
    raw_ooxml_totals = Counter()

    with concurrent.futures.ProcessPoolExecutor(max_workers=args.audit_workers) as pex:
        futs = {pex.submit(audit_one_paper_excel, t): t[0] for t in audit_tasks}
        for idx, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            audit_entry = fut.result()
            paper_audits.append(audit_entry)
            tier_totals["L1"] += audit_entry["agent2_l1_count"]
            tier_totals["L2"] += audit_entry["agent2_l2_count"]
            tier_totals["L3"] += audit_entry["agent2_l3_count"]
            for rep in audit_entry["ooxml_reports"]:
                raw_ooxml_totals["workbooks_ooxml"] += 1
                raw_ooxml_totals["total_formulas"] += rep["formula_total_count"]
                raw_ooxml_totals["rng_formula_hits"] += len(rep["rng_formulas"])
                raw_ooxml_totals["offset_scale_formula_hits"] += len(rep["offset_or_scale_formulas"])
                raw_ooxml_totals["hidden_sheets_with_data"] += len(rep["hidden_sheets"])
                raw_ooxml_totals["comments_found"] += len(rep["comments"])
            if audit_entry["has_manual_review_signal"]:
                manual_candidates.append(audit_entry)
            if idx % 10 == 0 or idx == len(audit_tasks):
                print(f"  -> Audited {idx}/{len(audit_tasks)} papers ({time.monotonic()-t0:.1f}s)", flush=True)
    paper_audits.sort(key=lambda x: (-x["agent2_l1_count"], -x["agent2_l2_count"], x["pmcid"]))
    manual_candidates.sort(key=lambda x: (-x["agent2_l1_count"], -x["agent2_l2_count"], x["pmcid"]))

    full_summary = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round(time.monotonic() - t0, 2),
        "selection_stats": sel_stats,
        "s3_harvest_stats": {
            "papers_queried": len(catalog),
            "papers_found_on_s3": s3_hit_papers,
            "papers_with_excel": papers_with_excel,
            "s3_pdfs": total_pdfs,
            "s3_xmls": total_xmls,
            "s3_figures": total_figs,
            "s3_excel_objects": total_excels,
            "s3_csv_tsv_objects": total_csvs,
            "excel_files_downloaded": len(dl_ok),
            "excel_download_skipped_or_failed": len(dl_tasks) - len(dl_ok),
        },
        "gpu_manifest_stats": gpu_manifest_stats,
        "audit_totals": {
            "papers_audited_excel": len(paper_audits),
            "agent2_tiers": dict(tier_totals),
            "raw_ooxml": dict(raw_ooxml_totals),
            "papers_with_manual_review_signal": len(manual_candidates),
        },
        "paper_audits": paper_audits,
    }

    (OUT_ROOT / "s3_xlsx_audit_report.json").write_text(
        json.dumps(full_summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT_ROOT / "manual_inspection_candidates.json").write_text(
        json.dumps(manual_candidates, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"\n[DONE] S3 Fast Feeder & Excel Audit complete in {time.monotonic()-t0:.1f}s!", flush=True)
    print(json.dumps({
        "s3_harvest_stats": full_summary["s3_harvest_stats"],
        "gpu_manifest_stats": gpu_manifest_stats,
        "audit_totals": full_summary["audit_totals"],
    }, ensure_ascii=False, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

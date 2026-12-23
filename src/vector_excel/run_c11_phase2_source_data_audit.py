#!/usr/bin/env python3
"""
Cluster C11 — Phase 2: Multi-Source Open Source Data (.xlsx) Harvest + Full v1.1 Excel
Forensics (Vertical + Horizontal + Constant-Ratio + 0.1-Tail Offset + Raw <f> RNG/Offset
Formulas + Hidden Sheets/Rows/Cols + OOXML Comments + Copy+Uniform-Jitter + Cross-Paper
Block Matching) + Full-Text statcheck across Ring 1, Ring 2, and Ring 3 (ZZU 1st Affil
Hospital Baseline) on R2.

Writes exclusively to `/home/auditor/10T3/paper_audit/cluster_C11_zzu_pnas/`.
"""

from __future__ import annotations

import csv
import json
import math
import re
import signal
import socket
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
from openpyxl.utils import get_column_letter

# Force IPv4 globally on R2
_ORIG_GETADDRINFO = socket.getaddrinfo


def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GETADDRINFO(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_getaddrinfo

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
from vector_excel.excel_forensics import (
    _parse_xlsx_xml,
    audit_excel_files,
    is_benign_sequence,
    is_non_monotonic,
)
from vector_excel.run_stage1b_deep_stat_sweep import (
    _jats_elem_text_sub_aware,
    _run_extended_statcheck,
)

OUT_ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C11_zzu_pnas")
PORTFOLIO_JSON = OUT_ROOT / "c11_phase1_portfolio.json"
DL_XLSX = OUT_ROOT / "downloads" / "xlsx"
DL_XML = OUT_ROOT / "downloads" / "xml"

UA_ACAD = "PaperAuditClusterC11/1.0 (academic research integrity; mailto:audit@research-integrity.org)"
UA_BROWSER = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)

_RNG_FORMULA_RE = re.compile(r"\b(?:RAND|RANDBETWEEN|RANDARRAY|NORMINV\s*\(\s*RAND|NORM\.INV\s*\(\s*RAND)\s*\(", re.I)
_OFFSET_FORMULA_RE = re.compile(r"^=\s*\$?[A-Z]{1,3}\$?\d+\s*([+-])\s*(\d+(?:\.\d+)?)\s*$")
_OMICS_HDR_RE = re.compile(
    r"(?:pval|p[\s_-]*val|padj|fdr|qval|log2|fpkm|tpm|rpkm|cpm|basemean|chrom|chr\b|"
    r"start|end|pos|coord|mass|m/z|mz|retention|rt\b|length|width|area|frame|time|bin|wavelength|distance)",
    re.I,
)


def _http_get(url: str, timeout: int = 20, browser_ua: bool = False) -> Optional[bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA_BROWSER if browser_ua else UA_ACAD})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            time.sleep(0.7 * (attempt + 1))
    return None


def _download_binary(url: str, dest: Path, magic: Optional[bytes] = None, max_bytes: int = 16 * 1024 * 1024) -> Tuple[bool, str]:
    if dest.exists() and dest.stat().st_size > 200:
        if magic is None or dest.read_bytes()[: len(magic)] == magic:
            return True, "cached"
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": UA_BROWSER})
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            first = b""
            total = 0
            with tmp.open("wb") as fh:
                while True:
                    if time.monotonic() - t0 > 35.0:
                        fh.close()
                        tmp.unlink(missing_ok=True)
                        return False, "wall_timeout"
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    if not first:
                        first = chunk[:16]
                        if magic and not first.startswith(magic):
                            fh.close()
                            tmp.unlink(missing_ok=True)
                            return False, f"bad_magic:{first[:8]!r}"
                    total += len(chunk)
                    if total > max_bytes:
                        fh.close()
                        tmp.unlink(missing_ok=True)
                        return False, "too_large"
                    fh.write(chunk)
        if total < 100:
            tmp.unlink(missing_ok=True)
            return False, "empty"
        tmp.replace(dest)
        return True, f"ok:{total}"
    except Exception as exc:
        tmp.unlink(missing_ok=True)
        return False, f"err:{exc}"


def discover_sources_for_paper(paper: Dict[str, Any]) -> Dict[str, Any]:
    """
    Discover open Source Data .xlsx and full-text XML across:
      (A) Nature/Springer Portfolio ESM (for 10.1038/ DOIs — open even for paywalled Nature papers!)
      (B) AWS S3 `pmc-oa-opendata` (for PMCIDs)
      (C) NCBI BioC Supplementary API (fallback for PMCIDs with 0 S3 xlsx)
    """
    pmid = paper["pmid"]
    pmcid = (paper.get("pmcid") or "").strip()
    doi = (paper.get("doi") or "").strip().lower()
    xlsx_urls: List[Dict[str, Any]] = []
    xml_url: Optional[str] = None
    seen_urls = set()

    # Channel A: Nature/Springer Portfolio ESM (.xlsx Source Data)
    if doi.startswith("10.1038/"):
        art_id = doi.split("/", 1)[1]
        page_url = f"https://www.nature.com/articles/{art_id}"
        raw_html = _http_get(page_url, timeout=18, browser_ua=True)
        if raw_html:
            html_str = raw_html.decode("utf-8", errors="replace")
            for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.xlsx(?:\?[^"\'\s<>]*)?', html_str, re.I):
                u_clean = u.split("?")[0]
                if u_clean not in seen_urls:
                    seen_urls.add(u_clean)
                    xlsx_urls.append({"source": "nature_esm", "name": u_clean.split("/")[-1], "url": u_clean})
        time.sleep(0.35)

    # Channel B: AWS S3 `pmc-oa-opendata`
    if pmcid:
        s3_raw = _http_get(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.", timeout=15)
        if s3_raw:
            try:
                root = ET.fromstring(s3_raw)
                for cont in root.iter():
                    if not cont.tag.endswith("Contents"):
                        continue
                    key, sz = None, 0
                    for ch in cont:
                        if ch.tag.endswith("Key"):
                            key = ch.text
                        elif ch.tag.endswith("Size") and ch.text and ch.text.isdigit():
                            sz = int(ch.text)
                    if not key:
                        continue
                    fname = key.split("/")[-1]
                    u = f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(key, safe='/')}"
                    if fname.lower().endswith(".xlsx") and 200 <= sz <= 14 * 1024 * 1024:
                        if u not in seen_urls:
                            seen_urls.add(u)
                            xlsx_urls.append({"source": "pmc_s3", "name": fname, "size": sz, "url": u})
                    elif fname.lower().endswith((".xml", ".nxml")) and xml_url is None:
                        xml_url = u
            except Exception:
                pass

    # Channel C: NCBI BioC Supplementary Materials API (record supplementary xlsx links if none found yet)
    bioc_listed: List[str] = []
    if pmcid and not xlsx_urls:
        braw = _http_get(f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list", timeout=12)
        if braw:
            try:
                bdata = json.loads(braw.decode("utf-8", errors="replace"))
                if isinstance(bdata, list):
                    for it in bdata:
                        orig = str(it.get("original_file") or "")
                        if orig.lower().endswith((".xlsx", ".xls")):
                            bioc_listed.append(orig)
            except Exception:
                pass

    return {
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "ring": paper.get("ring"),
        "xlsx_urls": xlsx_urls,
        "bioc_listed_xlsx": bioc_listed,
        "xml_url": xml_url,
    }


# ---------------------------------------------------------------------------
# v1.1 Extra Forensic Checks:
#  - Raw OOXML <f> RNG / Suspicious Offset Formulas
#  - Raw OOXML Cell Comments (xl/comments*.xml, xl/threadedComments/*.xml)
#  - Horizontal Row-Wise 3-Tier (Exact + Constant Offset + Linear)
#  - Constant-Ratio (B = k*A, len >= 4)
#  - Copy + Uniform-Jitter (B = A + c + eps, r > 0.998, LOO r > 0.995, len >= 6)
# ---------------------------------------------------------------------------


def _scan_ooxml_rng_comments_and_horizontal(xlsx_paths: List[str]) -> Dict[str, Any]:
    """Run all v1.1 extensions beyond core vertical excel_forensics.py."""
    rng_formula_hits: List[Dict[str, Any]] = []
    offset_formula_hits: List[Dict[str, Any]] = []
    comment_hits: List[Dict[str, Any]] = []
    horiz_hits: List[Dict[str, Any]] = []
    ratio_hits: List[Dict[str, Any]] = []
    jitter_hits: List[Dict[str, Any]] = []

    # Parsed sheets for horizontal / ratio / jitter scans
    all_vert_segs: List[Dict[str, Any]] = []
    all_horiz_segs: List[Dict[str, Any]] = []

    for fp in xlsx_paths:
        p = Path(fp)
        if not p.exists():
            continue
        wb_name = p.name
        # 1. Inspect raw ZIP for comments XML
        try:
            with zipfile.ZipFile(p, "r") as zf:
                for zn in zf.namelist():
                    zl = zn.lower()
                    if "comments" in zl and zl.endswith(".xml"):
                        try:
                            croot = ET.fromstring(zf.read(zn))
                            for elem in croot.iter():
                                tag = elem.tag.split("}")[-1].lower()
                                if tag == "comment":
                                    ref = elem.attrib.get("ref", "")
                                    txt = " ".join("".join(elem.itertext()).split())
                                    if txt:
                                        comment_hits.append({"file": wb_name, "xml_part": zn, "ref": ref, "text": txt[:300]})
                                elif tag == "threadedcomment":
                                    ref = elem.attrib.get("ref", "")
                                    txt = " ".join("".join(elem.itertext()).split())
                                    if txt:
                                        comment_hits.append({"file": wb_name, "xml_part": zn, "ref": ref, "text": txt[:300]})
                        except Exception:
                            pass
        except Exception:
            continue

        # 2. Parse workbook XML once
        try:
            parsed = _parse_xlsx_xml(p)
        except Exception:
            continue

        for sheet in parsed["sheets"]:
            sname = sheet["name"]
            cells = sheet["cells"]

            # 2a. Raw <f> RNG & suspicious constant-offset formula scan
            off_form_by_col: Dict[int, List[Tuple[str, str, str, str]]] = defaultdict(list)
            for rec in cells.values():
                if not rec.formula:
                    continue
                if _RNG_FORMULA_RE.search(rec.formula):
                    rng_formula_hits.append(
                        {
                            "tier": "L1",
                            "category": "excel_rng_fabrication_formula",
                            "file": wb_name,
                            "sheet": sname,
                            "coord": rec.coord,
                            "formula": rec.formula,
                            "cached_value": rec.raw_value_str,
                        }
                    )
                mo = _OFFSET_FORMULA_RE.match(rec.formula)
                if mo:
                    off_form_by_col[rec.col].append((rec.coord, rec.formula, mo.group(1), mo.group(2)))

            for col_i, items in off_form_by_col.items():
                if len(items) >= 4:
                    # Check if constant literal offset repeats >= 4 times in same column
                    off_strs = Counter((sgn, val) for _, _, sgn, val in items)
                    (sgn, val), cnt = off_strs.most_common(1)[0]
                    if cnt >= 4 and float(val) != 0.0:
                        offset_formula_hits.append(
                            {
                                "tier": "L2",
                                "category": "excel_suspicious_offset_formula",
                                "file": wb_name,
                                "sheet": sname,
                                "column": get_column_letter(col_i),
                                "count": cnt,
                                "offset_literal": f"{sgn}{val}",
                                "sample_formulas": [f"{c}:{fm}" for c, fm, _, _ in items[:5]],
                            }
                        )

            # 2b. Collect clean contiguous vertical segments (<= 600 rows) for ratio & jitter checks
            by_col: Dict[int, List[Any]] = defaultdict(list)
            by_row: Dict[int, List[Any]] = defaultdict(list)
            for rec in cells.values():
                by_col[rec.col].append(rec)
                by_row[rec.row].append(rec)

            for c_idx, crecs in sorted(by_col.items()):
                crecs.sort(key=lambda r: r.row)
                rmap = {r.row: r for r in crecs}
                cur_r, cur_v, cur_s, cur_f = [], [], [], []
                prev_r = -10
                for rec in crecs:
                    if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e100:
                        if cur_r and rec.row > prev_r + 1:
                            if 4 <= len(cur_v) <= 600:
                                hdr = " | ".join(rmap[hr].text_value.strip() for hr in range(max(1, cur_r[0] - 4), cur_r[0]) if hr in rmap and rmap[hr].text_value)
                                all_vert_segs.append({"file": wb_name, "sheet": sname, "col": get_column_letter(c_idx), "header": hdr, "rows": cur_r, "vals": np.asarray(cur_v, dtype=np.float64), "raws": cur_s, "any_formula": any(cur_f)})
                            cur_r, cur_v, cur_s, cur_f = [], [], [], []
                        cur_r.append(rec.row); cur_v.append(rec.float_value); cur_s.append(rec.raw_value_str or repr(rec.float_value)); cur_f.append(rec.formula is not None)
                        prev_r = rec.row
                    else:
                        if 4 <= len(cur_v) <= 600:
                            hdr = " | ".join(rmap[hr].text_value.strip() for hr in range(max(1, cur_r[0] - 4), cur_r[0]) if hr in rmap and rmap[hr].text_value)
                            all_vert_segs.append({"file": wb_name, "sheet": sname, "col": get_column_letter(c_idx), "header": hdr, "rows": cur_r, "vals": np.asarray(cur_v, dtype=np.float64), "raws": cur_s, "any_formula": any(cur_f)})
                        cur_r, cur_v, cur_s, cur_f = [], [], [], []
                        prev_r = rec.row
                if 4 <= len(cur_v) <= 600:
                    hdr = " | ".join(rmap[hr].text_value.strip() for hr in range(max(1, cur_r[0] - 4), cur_r[0]) if hr in rmap and rmap[hr].text_value)
                    all_vert_segs.append({"file": wb_name, "sheet": sname, "col": get_column_letter(c_idx), "header": hdr, "rows": cur_r, "vals": np.asarray(cur_v, dtype=np.float64), "raws": cur_s, "any_formula": any(cur_f)})

            # 2c. Collect horizontal row-wise numeric segments (<= 200 cols, <= 800 rows)
            if len(by_row) <= 1000:
                for r_idx, rrecs in sorted(by_row.items()):
                    rrecs.sort(key=lambda r: r.col)
                    cmap = {r.col: r for r in rrecs}
                    cur_c, cur_v, cur_s, cur_f = [], [], [], []
                    prev_c = -10
                    for rec in rrecs:
                        if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e100:
                            if cur_c and rec.col > prev_c + 1:
                                if 4 <= len(cur_v) <= 200:
                                    lbl = " | ".join(cmap[hc].text_value.strip() for hc in range(max(1, cur_c[0] - 3), cur_c[0]) if hc in cmap and cmap[hc].text_value)
                                    all_horiz_segs.append({"file": wb_name, "sheet": sname, "row": r_idx, "label": lbl, "cols": cur_c, "vals": np.asarray(cur_v, dtype=np.float64), "raws": cur_s, "any_formula": any(cur_f)})
                                cur_c, cur_v, cur_s, cur_f = [], [], [], []
                            cur_c.append(rec.col); cur_v.append(rec.float_value); cur_s.append(rec.raw_value_str or repr(rec.float_value)); cur_f.append(rec.formula is not None)
                            prev_c = rec.col
                        else:
                            if 4 <= len(cur_v) <= 200:
                                lbl = " | ".join(cmap[hc].text_value.strip() for hc in range(max(1, cur_c[0] - 3), cur_c[0]) if hc in cmap and cmap[hc].text_value)
                                all_horiz_segs.append({"file": wb_name, "sheet": sname, "row": r_idx, "label": lbl, "cols": cur_c, "vals": np.asarray(cur_v, dtype=np.float64), "raws": cur_s, "any_formula": any(cur_f)})
                            cur_c, cur_v, cur_s, cur_f = [], [], [], []
                            prev_c = rec.col
                    if 4 <= len(cur_v) <= 200:
                        lbl = " | ".join(cmap[hc].text_value.strip() for hc in range(max(1, cur_c[0] - 3), cur_c[0]) if hc in cmap and cmap[hc].text_value)
                        all_horiz_segs.append({"file": wb_name, "sheet": sname, "row": r_idx, "label": lbl, "cols": cur_c, "vals": np.asarray(cur_v, dtype=np.float64), "raws": cur_s, "any_formula": any(cur_f)})

    # 3. Horizontal exact & constant-offset row-wise duplicate detector (fast hash!)
    h_exact_b: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    h_diff_b: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    for si, seg in enumerate(all_horiz_segs[:1500]):
        vals = seg["vals"]
        if len(vals) < 4:
            continue
        ben, _ = is_benign_sequence(vals, seg["raws"], seg["label"])
        if ben:
            continue
        diffs = np.diff(vals)
        for i in range(len(vals) - 3):
            w = vals[i : i + 4]
            if float(np.ptp(w)) <= 1e-6:
                continue
            h_exact_b[tuple(int(round(x * 1e5)) for x in w)].append((si, i))
            dw = diffs[i : i + 3]
            if float(np.std(dw)) > 1e-5:
                h_diff_b[tuple(int(round(d * 1e3)) for d in dw)].append((si, i))

    seen_h = set()
    for mode, buckets in (("horizontal_exact", h_exact_b), ("horizontal_offset", h_diff_b)):
        for hits in buckets.values():
            if len(hits) < 2 or len(hits) > 60 or len(horiz_hits) >= 80:
                continue
            for a_i in range(len(hits)):
                s1, i1 = hits[a_i]
                for b_i in range(a_i + 1, len(hits)):
                    s2, i2 = hits[b_i]
                    if s1 == s2:
                        continue
                    key_pair = (min(s1, s2), max(s1, s2), mode)
                    if key_pair in seen_h:
                        continue
                    seg1, seg2 = all_horiz_segs[s1], all_horiz_segs[s2]
                    v1, v2 = seg1["vals"], seg2["vals"]
                    # Check aligned maximal run
                    a_s, b_s = i1, i2
                    a_e, b_e = i1 + 4, i2 + 4
                    if mode == "horizontal_exact":
                        if float(np.max(np.abs(v1[a_s:a_e] - v2[b_s:b_e]))) > 1e-6:
                            continue
                        while a_s > 0 and b_s > 0 and abs(v1[a_s - 1] - v2[b_s - 1]) <= 1e-6:
                            a_s -= 1; b_s -= 1
                        while a_e < len(v1) and b_e < len(v2) and abs(v1[a_e] - v2[b_e]) <= 1e-6:
                            a_e += 1; b_e += 1
                        off_val = 0.0
                    else:
                        if float(np.max(np.abs(np.diff(v1[a_s:a_e]) - np.diff(v2[b_s:b_e])))) > 1e-6:
                            continue
                        off_val = float(np.median(v2[b_s:b_e] - v1[a_s:a_e]))
                        if abs(off_val) <= 1e-5:
                            continue
                        while a_s > 0 and b_s > 0 and abs((v2[b_s - 1] - v1[a_s - 1]) - off_val) <= 1e-6:
                            a_s -= 1; b_s -= 1
                        while a_e < len(v1) and b_e < len(v2) and abs((v2[b_e] - v1[a_e]) - off_val) <= 1e-6:
                            a_e += 1; b_e += 1
                    run1, run2 = v1[a_s:a_e], v2[b_s:b_e]
                    if len(run1) < 5:
                        continue
                    b1, _ = is_benign_sequence(run1, seg1["raws"][a_s:a_e], seg1["label"])
                    b2, _ = is_benign_sequence(run2, seg2["raws"][b_s:b_e], seg2["label"])
                    if b1 or b2:
                        continue
                    if mode == "horizontal_offset":
                        sd_d = float(np.std(np.diff(run1)))
                        if sd_d <= 1e-5 or float(np.max(np.abs(np.diff(run1) - np.diff(run2)))) > min(1e-6, 1e-4 * sd_d):
                            continue
                    seen_h.add(key_pair)
                    r1_str = f"{seg1['file']}::{seg1['sheet']}!{get_column_letter(seg1['cols'][a_s])}{seg1['row']}:{get_column_letter(seg1['cols'][a_e-1])}{seg1['row']}"
                    r2_str = f"{seg2['file']}::{seg2['sheet']}!{get_column_letter(seg2['cols'][b_s])}{seg2['row']}:{get_column_letter(seg2['cols'][b_e-1])}{seg2['row']}"
                    horiz_hits.append(
                        {
                            "tier": "L1",
                            "category": f"excel_{mode}_duplicate",
                            "length": len(run1),
                            "offset": round(off_val, 6),
                            "range_a": r1_str,
                            "label_a": seg1["label"],
                            "range_b": r2_str,
                            "label_b": seg2["label"],
                            "vals_a": seg1["raws"][a_s:a_e][:8],
                            "vals_b": seg2["raws"][b_s:b_e][:8],
                        }
                    )

    # 4. Constant-Ratio (B = k*A, len >= 4) & Copy+Uniform-Jitter (len >= 6, non-monotonic) across vertical segments
    clean_v = []
    for seg in all_vert_segs[:300]:
        if seg["any_formula"]:
            continue
        if _OMICS_HDR_RE.search(seg["header"]):
            continue
        b_flag, _ = is_benign_sequence(seg["vals"], seg["raws"], seg["header"])
        if not b_flag:
            clean_v.append(seg)

    for i in range(len(clean_v)):
        s1 = clean_v[i]
        v1 = s1["vals"]
        for j in range(i + 1, len(clean_v)):
            s2 = clean_v[j]
            if s1["header"] and s2["header"] and s1["header"].lower() == s2["header"].lower():
                continue
            v2 = s2["vals"]
            L = min(len(v1), len(v2))
            if L < 4:
                continue
            a, b = v1[:L], v2[:L]
            if float(np.max(np.abs(a - b))) <= 1e-6:
                continue  # exact duplicate handled elsewhere

            # 4a. Constant-Ratio B = k*A (strictly positive/nonzero, k != 1, not pure 10x/100x/1000x unit conversion)
            if L >= 4 and bool(np.all(np.abs(a) > 1e-6)) and len(ratio_hits) < 40:
                rats = b / a
                med_k = float(np.median(rats))
                if abs(med_k - 1.0) > 1e-3 and 0.01 < abs(med_k) < 100.0:
                    is_unit = any(abs(abs(med_k) - u) < 1e-3 for u in (0.01, 0.1, 2.0, 10.0, 60.0, 100.0))
                    if not is_unit and float(np.max(np.abs(rats - med_k))) <= 1e-5 * abs(med_k) and is_non_monotonic(a):
                        ratio_hits.append(
                            {
                                "tier": "L1",
                                "category": "excel_constant_ratio_duplicate",
                                "length": L,
                                "ratio_k": round(med_k, 6),
                                "range_a": f"{s1['file']}::{s1['sheet']}!{s1['col']}{s1['rows'][0]}:{s1['col']}{s1['rows'][L-1]}",
                                "header_a": s1["header"],
                                "range_b": f"{s2['file']}::{s2['sheet']}!{s2['col']}{s2['rows'][0]}:{s2['col']}{s2['rows'][L-1]}",
                                "header_b": s2["header"],
                                "vals_a": s1["raws"][:8],
                                "vals_b": s2["raws"][:8],
                            }
                        )

            # 4b. Copy + Uniform-Jitter (len >= 6, non-monotonic, slope ~ 1.0, small bounded noise eps)
            if L >= 6 and is_non_monotonic(a) and is_non_monotonic(b) and len(jitter_hits) < 40:
                std_a = float(np.std(a))
                std_b = float(np.std(b))
                if std_a <= 1e-6 or std_b <= 1e-6:
                    continue
                r_ab = float(np.corrcoef(a, b)[0, 1])
                if r_ab <= 0.998:
                    continue
                deltas = b - a
                med_off = float(np.median(deltas))
                res = deltas - med_off
                max_res = float(np.max(np.abs(res)))
                # Exclude exact/constant-offset (already Tier 1/2)
                if max_res <= 1e-5 or max_res > 0.08 * std_a:
                    continue
                slope = float(np.polyfit(a, b, 1)[0])
                if not (0.95 <= slope <= 1.05):
                    continue
                # Anti-leverage leave-one-out check
                loo_min = 1.0
                for dk in range(min(L, 10)):
                    sa, sb = np.delete(a, dk), np.delete(b, dk)
                    if float(np.std(sa)) > 1e-9 and float(np.std(sb)) > 1e-9:
                        loo_min = min(loo_min, float(np.corrcoef(sa, sb)[0, 1]))
                if loo_min < 0.995:
                    continue
                jitter_hits.append(
                    {
                        "tier": "L2",
                        "category": "excel_copy_uniform_jitter",
                        "length": L,
                        "pearson_r": round(r_ab, 6),
                        "loo_min_r": round(loo_min, 6),
                        "slope": round(slope, 5),
                        "median_offset": round(med_off, 6),
                        "max_jitter": round(max_res, 6),
                        "jitter_to_std_ratio": round(max_res / std_a, 5),
                        "range_a": f"{s1['file']}::{s1['sheet']}!{s1['col']}{s1['rows'][0]}:{s1['col']}{s1['rows'][L-1]}",
                        "header_a": s1["header"],
                        "range_b": f"{s2['file']}::{s2['sheet']}!{s2['col']}{s2['rows'][0]}:{s2['col']}{s2['rows'][L-1]}",
                        "header_b": s2["header"],
                        "vals_a": s1["raws"][:8],
                        "vals_b": s2["raws"][:8],
                        "deltas": [round(float(x), 6) for x in deltas[:8]],
                    }
                )

    return {
        "rng_formula_hits": rng_formula_hits,
        "offset_formula_hits": offset_formula_hits,
        "comment_hits": comment_hits,
        "horizontal_hits": horiz_hits,
        "constant_ratio_hits": ratio_hits,
        "copy_jitter_hits": jitter_hits,
    }


def _audit_one_paper_worker(task: Tuple[Dict[str, Any], List[str], Optional[str]]) -> Dict[str, Any]:
    paper, xlsx_files, xml_path = task
    pmid = paper["pmid"]
    usable_xlsx: List[str] = []
    skipped_xlsx: List[Dict[str, Any]] = []

    for fp in xlsx_files:
        p = Path(fp)
        if not p.exists():
            continue
        try:
            with zipfile.ZipFile(p, "r") as zf:
                sizes = [i.file_size for i in zf.infolist() if "worksheets/sheet" in i.filename]
                if max(sizes, default=0) > 6 * 1024 * 1024 or sum(sizes) > 12 * 1024 * 1024:
                    skipped_xlsx.append({"file": p.name, "reason": "massive_omics_xml"})
                    continue
            usable_xlsx.append(str(p))
        except Exception as exc:
            skipped_xlsx.append({"file": p.name, "reason": f"bad_zip:{exc}"})

    def _alarm(signum, frame):
        raise TimeoutError("worker_alarm_40s")

    signal.signal(signal.SIGALRM, _alarm)
    excel_core: Dict[str, Any] = {"files_audited": [], "findings": [], "summary": {}}
    excel_v11: Dict[str, Any] = {}

    if usable_xlsx:
        signal.alarm(40)
        try:
            excel_core = audit_excel_files(usable_xlsx)
            excel_core.pop("_finding_objects", None)
            excel_core.pop("non_benign_raw_numbers_sample", None)
        except Exception as exc:
            excel_core = {"files_audited": [Path(x).name for x in usable_xlsx], "error": str(exc), "findings": []}
        finally:
            signal.alarm(0)

        signal.alarm(25)
        try:
            excel_v11 = _scan_ooxml_rng_comments_and_horizontal(usable_xlsx)
        except Exception as exc:
            excel_v11 = {"error": str(exc)}
        finally:
            signal.alarm(0)

    statcheck_inconsistent: List[Dict[str, Any]] = []
    statcheck_total = 0
    if xml_path and Path(xml_path).exists():
        try:
            raw_b = Path(xml_path).read_bytes()
            if b"<body" in raw_b:
                root = ET.fromstring(raw_b)
                art = root if root.tag.split("}")[-1].lower() == "article" else root.find(".//article")
                if art is not None:
                    txt = "\n".join(_jats_elem_text_sub_aware(el) for el in art.iter() if el.tag.split("}")[-1].lower() in ("abstract", "body"))
                    sc = _run_extended_statcheck(txt)
                    statcheck_total = len(sc)
                    statcheck_inconsistent = [x for x in sc if not x["consistent"]]
        except Exception:
            pass

    return {
        "pmid": pmid,
        "pmcid": paper.get("pmcid"),
        "doi": paper.get("doi"),
        "ring": paper.get("ring"),
        "pub_year": paper.get("pub_year"),
        "journal": paper.get("journal"),
        "title": paper.get("title"),
        "last_author": paper.get("last_author"),
        "matched_seed_authors": paper.get("matched_seed_authors", []),
        "xlsx_audited": excel_core.get("files_audited", []),
        "xlsx_skipped": skipped_xlsx,
        "workbook_summaries": excel_core.get("workbook_summaries", []),
        "core_findings": excel_core.get("findings", []),
        "v11_extensions": excel_v11,
        "statcheck_total": statcheck_total,
        "statcheck_inconsistent": statcheck_inconsistent,
    }


def _cross_paper_excel_match(paper_xlsx_map: Dict[str, Tuple[Dict[str, Any], List[str]]]) -> List[Dict[str, Any]]:
    """
    Detect identical (Tier 1) or constant-offset (Tier 2) numerical blocks (>= 5 non-benign floats)
    shared across TWO DIFFERENT PAPERS in Ring 1 + Ring 2!
    """
    segs: List[Dict[str, Any]] = []
    for pmid, (paper, fps) in sorted(paper_xlsx_map.items()):
        for fp in fps:
            p = Path(fp)
            if not p.exists():
                continue
            try:
                with zipfile.ZipFile(p) as zf:
                    if sum(i.file_size for i in zf.infolist() if "worksheets/sheet" in i.filename) > 8 * 1024 * 1024:
                        continue
                parsed = _parse_xlsx_xml(p)
            except Exception:
                continue
            for sh in parsed["sheets"]:
                by_col = defaultdict(list)
                for rec in sh["cells"].values():
                    by_col[rec.col].append(rec)
                for c_i, crecs in by_col.items():
                    crecs.sort(key=lambda r: r.row)
                    rmap = {r.row: r for r in crecs}
                    cur_r, cur_v, cur_s = [], [], []
                    prev_r = -10
                    for rec in crecs:
                        if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e100:
                            if cur_r and rec.row > prev_r + 1:
                                if 5 <= len(cur_v) <= 500:
                                    hdr = " | ".join(rmap[hr].text_value.strip() for hr in range(max(1, cur_r[0] - 3), cur_r[0]) if hr in rmap and rmap[hr].text_value)
                                    arr = np.asarray(cur_v, dtype=np.float64)
                                    if not is_benign_sequence(arr, cur_s, hdr)[0] and not _OMICS_HDR_RE.search(hdr):
                                        segs.append({"pmid": pmid, "doi": paper.get("doi"), "year": paper.get("pub_year"), "journal": paper.get("journal"), "file": p.name, "sheet": sh["name"], "col": get_column_letter(c_i), "header": hdr, "rows": cur_r, "vals": arr, "raws": cur_s})
                                cur_r, cur_v, cur_s = [], [], []
                            cur_r.append(rec.row); cur_v.append(rec.float_value); cur_s.append(rec.raw_value_str or repr(rec.float_value))
                            prev_r = rec.row
                        else:
                            if 5 <= len(cur_v) <= 500:
                                hdr = " | ".join(rmap[hr].text_value.strip() for hr in range(max(1, cur_r[0] - 3), cur_r[0]) if hr in rmap and rmap[hr].text_value)
                                arr = np.asarray(cur_v, dtype=np.float64)
                                if not is_benign_sequence(arr, cur_s, hdr)[0] and not _OMICS_HDR_RE.search(hdr):
                                    segs.append({"pmid": pmid, "doi": paper.get("doi"), "year": paper.get("pub_year"), "journal": paper.get("journal"), "file": p.name, "sheet": sh["name"], "col": get_column_letter(c_i), "header": hdr, "rows": cur_r, "vals": arr, "raws": cur_s})
                            cur_r, cur_v, cur_s = [], [], []
                            prev_r = rec.row
                    if 5 <= len(cur_v) <= 500:
                        hdr = " | ".join(rmap[hr].text_value.strip() for hr in range(max(1, cur_r[0] - 3), cur_r[0]) if hr in rmap and rmap[hr].text_value)
                        arr = np.asarray(cur_v, dtype=np.float64)
                        if not is_benign_sequence(arr, cur_s, hdr)[0] and not _OMICS_HDR_RE.search(hdr):
                            segs.append({"pmid": pmid, "doi": paper.get("doi"), "year": paper.get("pub_year"), "journal": paper.get("journal"), "file": p.name, "sheet": sh["name"], "col": get_column_letter(c_i), "header": hdr, "rows": cur_r, "vals": arr, "raws": cur_s})

    # Hash 5-tuples exact + 4-diffs offset across DIFFERENT PMIDs!
    b_ex = defaultdict(list)
    b_df = defaultdict(list)
    for si, seg in enumerate(segs):
        v = seg["vals"]
        dv = np.diff(v)
        for i in range(len(v) - 4):
            w = v[i : i + 5]
            if float(np.ptp(w)) <= 1e-6:
                continue
            b_ex[tuple(int(round(x * 1e5)) for x in w)].append((si, i))
            dw = dv[i : i + 4]
            if float(np.std(dw)) > 1e-5:
                b_df[tuple(int(round(d * 1e3)) for d in dw)].append((si, i))

    cross_hits: List[Dict[str, Any]] = []
    seen_pairs = set()
    for mode, buckets in (("cross_paper_exact", b_ex), ("cross_paper_offset", b_df)):
        for hits in buckets.values():
            if len(hits) < 2 or len(hits) > 50:
                continue
            for a_i in range(len(hits)):
                s1, i1 = hits[a_i]
                for b_i in range(a_i + 1, len(hits)):
                    s2, i2 = hits[b_i]
                    if segs[s1]["pmid"] == segs[s2]["pmid"]:
                        continue
                    pk = (min(s1, s2), max(s1, s2), mode)
                    if pk in seen_pairs:
                        continue
                    seg1, seg2 = segs[s1], segs[s2]
                    v1, v2 = seg1["vals"], seg2["vals"]
                    a_s, b_s, a_e, b_e = i1, i2, i1 + 5, i2 + 5
                    if mode == "cross_paper_exact":
                        if float(np.max(np.abs(v1[a_s:a_e] - v2[b_s:b_e]))) > 1e-6:
                            continue
                        while a_s > 0 and b_s > 0 and abs(v1[a_s - 1] - v2[b_s - 1]) <= 1e-6:
                            a_s -= 1; b_s -= 1
                        while a_e < len(v1) and b_e < len(v2) and abs(v1[a_e] - v2[b_e]) <= 1e-6:
                            a_e += 1; b_e += 1
                        off = 0.0
                    else:
                        if float(np.max(np.abs(np.diff(v1[a_s:a_e]) - np.diff(v2[b_s:b_e])))) > 1e-6:
                            continue
                        off = float(np.median(v2[b_s:b_e] - v1[a_s:a_e]))
                        if abs(off) <= 1e-5:
                            continue
                        while a_s > 0 and b_s > 0 and abs((v2[b_s - 1] - v1[a_s - 1]) - off) <= 1e-6:
                            a_s -= 1; b_s -= 1
                        while a_e < len(v1) and b_e < len(v2) and abs((v2[b_e] - v1[a_e]) - off) <= 1e-6:
                            a_e += 1; b_e += 1
                    r1, r2 = v1[a_s:a_e], v2[b_s:b_e]
                    if is_benign_sequence(r1, seg1["raws"][a_s:a_e], seg1["header"])[0]:
                        continue
                    if mode == "cross_paper_offset" and float(np.std(np.diff(r1))) <= 1e-5:
                        continue
                    seen_pairs.add(pk)
                    cross_hits.append(
                        {
                            "tier": "L1",
                            "category": mode,
                            "length": len(r1),
                            "offset": round(off, 6),
                            "paper_a": {"pmid": seg1["pmid"], "doi": seg1["doi"], "year": seg1["year"], "journal": seg1["journal"], "range": f"{seg1['file']}::{seg1['sheet']}!{seg1['col']}{seg1['rows'][a_s]}:{seg1['col']}{seg1['rows'][a_e-1]}", "header": seg1["header"]},
                            "paper_b": {"pmid": seg2["pmid"], "doi": seg2["doi"], "year": seg2["year"], "journal": seg2["journal"], "range": f"{seg2['file']}::{seg2['sheet']}!{seg2['col']}{seg2['rows'][b_s]}:{seg2['col']}{seg2['rows'][b_e-1]}", "header": seg2["header"]},
                            "vals_a": seg1["raws"][a_s:a_e][:8],
                            "vals_b": seg2["raws"][b_s:b_e][:8],
                        }
                    )
    return cross_hits


def main() -> None:
    t0 = time.monotonic()
    DL_XLSX.mkdir(parents=True, exist_ok=True)
    DL_XML.mkdir(parents=True, exist_ok=True)
    port = json.loads(PORTFOLIO_JSON.read_text(encoding="utf-8"))

    ring1 = port["ring1_papers"]
    ring2 = port["ring2_papers"]
    ring3 = port["ring3_papers"]
    all_papers = ring1 + ring2 + ring3
    paper_by_pmid = {p["pmid"]: p for p in all_papers}

    print(f"[C11 Phase2] Discovering open Source Data .xlsx + XML across Ring1={len(ring1)}, Ring2={len(ring2)}, Ring3={len(ring3)}...", flush=True)

    # 1. Discover open .xlsx & .xml across all Ring 1 + Ring 2 + Ring 3 papers (8 threads!)
    disc_map: Dict[str, Dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(discover_sources_for_paper, p) for p in all_papers]
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            disc_map[res["pmid"]] = res
            done += 1
            if done % 60 == 0 or done == len(all_papers):
                r1_x = sum(1 for p in ring1 if disc_map.get(p["pmid"], {}).get("xlsx_urls"))
                r2_x = sum(1 for p in ring2 if disc_map.get(p["pmid"], {}).get("xlsx_urls"))
                r3_x = sum(1 for p in ring3 if disc_map.get(p["pmid"], {}).get("xlsx_urls"))
                print(f"  [Discovery {done}/{len(all_papers)}] papers_with_open_xlsx: Ring1={r1_x}, Ring2={r2_x}, Ring3={r3_x}", flush=True)

    # 2. Download ALL Ring 1 & Ring 2 open .xlsx + XMLs, AND up to 35 Ring 3 Hospital Baseline papers with open .xlsx!
    dl_xlsx_jobs: List[Tuple[str, str, Dict[str, Any], Path]] = []
    dl_xml_jobs: List[Tuple[str, str, Path]] = []

    # Prioritize Ring 1 (ALL), Ring 2 (ALL), Ring 3 (first 35 papers with xlsx!)
    r3_with_xlsx = [p for p in ring3 if disc_map[p["pmid"]]["xlsx_urls"]]
    r3_selected_pmids = {p["pmid"] for p in r3_with_xlsx[:35]}

    selected_papers = ring1 + ring2 + [p for p in ring3 if p["pmid"] in r3_selected_pmids]
    for p in selected_papers:
        pmid = p["pmid"]
        ring = p["ring"]
        dinfo = disc_map[pmid]
        # Cap at 15 xlsx per paper for Ring 1/2, 8 per paper for Ring 3 baseline
        cap = 15 if ring != "Ring3_ZZU1stHosp_Baseline" else 8
        for obj in dinfo["xlsx_urls"][:cap]:
            dest = DL_XLSX / ring / pmid / obj["name"]
            dl_xlsx_jobs.append((pmid, ring, obj, dest))
        if dinfo.get("xml_url"):
            dl_xml_jobs.append((pmid, dinfo["xml_url"], DL_XML / f"{pmid}.xml"))

    print(f"[C11 Phase2] Downloading {len(dl_xlsx_jobs)} open .xlsx files and {len(dl_xml_jobs)} S3 full-text XMLs...", flush=True)

    downloaded_xlsx_by_pmid: Dict[str, List[str]] = defaultdict(list)
    xlsx_dl_ok = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(_download_binary, obj["url"], dest, b"PK\x03\x04"): (pmid, dest) for pmid, _, obj, dest in dl_xlsx_jobs}
        for fut in as_completed(futs):
            pmid, dest = futs[fut]
            ok, _ = fut.result()
            if ok:
                xlsx_dl_ok += 1
                downloaded_xlsx_by_pmid[pmid].append(str(dest))

    downloaded_xml_by_pmid: Dict[str, str] = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(_download_binary, url, dest, None, 20 * 1024 * 1024): (pmid, dest) for pmid, url, dest in dl_xml_jobs}
        for fut in as_completed(futs):
            pmid, dest = futs[fut]
            ok, _ = fut.result()
            if ok:
                downloaded_xml_by_pmid[pmid] = str(dest)

    print(
        f"[C11 Phase2] Downloads complete: xlsx_ok={xlsx_dl_ok} across {len(downloaded_xlsx_by_pmid)} papers | xml_ok={len(downloaded_xml_by_pmid)}",
        flush=True,
    )

    # 3. Log Ring 1 & Ring 2 papers lacking open Source Data into need_institutional_pdf.csv
    need_csv = OUT_ROOT / "need_institutional_pdf.csv"
    with need_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(
            fh,
            fieldnames=["ring", "pmid", "pmcid", "doi", "pub_year", "journal", "last_author", "matched_seed_authors", "is_retracted", "is_erratum", "bioc_listed_xlsx", "reason", "title"],
        )
        w.writeheader()
        for p in ring1 + ring2:
            pmid = p["pmid"]
            if pmid not in downloaded_xlsx_by_pmid:
                dinfo = disc_map[pmid]
                reason = (
                    "bioc_listed_but_pmc_paywalled_or_not_on_s3"
                    if dinfo.get("bioc_listed_xlsx")
                    else ("no_open_xlsx_on_s3_or_nature_esm" if p.get("pmcid") or (p.get("doi") or "").startswith("10.1038/") else "paywalled_non_oa_journal")
                )
                w.writerow(
                    {
                        "ring": p["ring"],
                        "pmid": pmid,
                        "pmcid": p.get("pmcid", ""),
                        "doi": p.get("doi", ""),
                        "pub_year": p.get("pub_year", ""),
                        "journal": p.get("journal", ""),
                        "last_author": p.get("last_author", ""),
                        "matched_seed_authors": ";".join(p.get("matched_seed_authors") or []),
                        "is_retracted": bool(p.get("is_retracted_pubmed") or p.get("retraction_watch_hits")),
                        "is_erratum": bool(p.get("is_erratum_pubmed")),
                        "bioc_listed_xlsx": ";".join(dinfo.get("bioc_listed_xlsx") or []),
                        "reason": reason,
                        "title": p.get("title", ""),
                    }
                )

    # 4. Run full v1.1 parallel Excel + statcheck forensics across ALL papers with xlsx or xml!
    audit_pmids = sorted(set(downloaded_xlsx_by_pmid.keys()) | set(downloaded_xml_by_pmid.keys()))
    tasks = [
        (paper_by_pmid[pmid], sorted(downloaded_xlsx_by_pmid.get(pmid, [])), downloaded_xml_by_pmid.get(pmid))
        for pmid in audit_pmids
    ]
    print(f"[C11 Phase2] Auditing {len(tasks)} papers (12 workers)...", flush=True)
    paper_results: List[Dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=12) as pool:
        futs = {pool.submit(_audit_one_paper_worker, t): t[0]["pmid"] for t in tasks}
        for fut in as_completed(futs):
            pmid = futs[fut]
            try:
                paper_results.append(fut.result(timeout=120))
            except Exception as exc:
                paper_results.append({"pmid": pmid, "error": str(exc)})

    # 5. Cross-Paper Excel Block Matching across ALL Ring 1 + Ring 2 downloaded workbooks!
    r12_xlsx_map = {
        pmid: (paper_by_pmid[pmid], fps)
        for pmid, fps in downloaded_xlsx_by_pmid.items()
        if paper_by_pmid[pmid]["ring"] in ("Ring1_SeedLab", "Ring2_Collaborators")
    }
    print(f"[C11 Phase2] Running cross-paper Excel block matcher across {len(r12_xlsx_map)} Ring 1+2 papers...", flush=True)
    cross_paper_hits = _cross_paper_excel_match(r12_xlsx_map)

    # Summarize per-ring counts
    ring_stats = defaultdict(lambda: {"papers_with_xlsx_audited": 0, "xlsx_files_audited": 0, "xmls_audited": 0, "raw_core_l1": 0, "raw_core_l2": 0, "rng_hits": 0, "off_formula_hits": 0, "comment_hits": 0, "horiz_hits": 0, "ratio_hits": 0, "jitter_hits": 0, "statcheck_inconsistent": 0})
    for r in paper_results:
        rg = r.get("ring") or "Unknown"
        if r.get("xlsx_audited"):
            ring_stats[rg]["papers_with_xlsx_audited"] += 1
            ring_stats[rg]["xlsx_files_audited"] += len(r["xlsx_audited"])
        if r.get("pmid") in downloaded_xml_by_pmid:
            ring_stats[rg]["xmls_audited"] += 1
        for f in r.get("core_findings", []):
            if f.get("tier") == "L1":
                ring_stats[rg]["raw_core_l1"] += 1
            elif f.get("tier") == "L2":
                ring_stats[rg]["raw_core_l2"] += 1
        v11 = r.get("v11_extensions") or {}
        ring_stats[rg]["rng_hits"] += len(v11.get("rng_formula_hits") or [])
        ring_stats[rg]["off_formula_hits"] += len(v11.get("offset_formula_hits") or [])
        ring_stats[rg]["comment_hits"] += len(v11.get("comment_hits") or [])
        ring_stats[rg]["horiz_hits"] += len(v11.get("horizontal_hits") or [])
        ring_stats[rg]["ratio_hits"] += len(v11.get("constant_ratio_hits") or [])
        ring_stats[rg]["jitter_hits"] += len(v11.get("copy_jitter_hits") or [])
        ring_stats[rg]["statcheck_inconsistent"] += len(r.get("statcheck_inconsistent") or [])

    out = {
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "ring_stats": dict(ring_stats),
        "cross_paper_ring12_hits_count": len(cross_paper_hits),
        "cross_paper_ring12_hits": cross_paper_hits,
        "paper_results": paper_results,
    }
    out_path = OUT_ROOT / "c11_phase2_audit_raw.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[C11 Phase2 DONE in {out['elapsed_sec']}s] RING_STATS: {json.dumps(dict(ring_stats))}", flush=True)
    print(f"CROSS_PAPER_RING12_HITS={len(cross_paper_hits)} -> {out_path}", flush=True)


if __name__ == "__main__":
    main()

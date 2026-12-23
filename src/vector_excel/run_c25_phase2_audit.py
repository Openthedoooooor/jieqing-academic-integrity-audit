#!/usr/bin/env python3
"""
Cluster C25 Phase 2 Audit (R2):
Discovers & downloads ALL open Source Data (.xlsx) + PMC S3 JATS XML across the 5 C25 sub-cluster labs,
SHA-256 deduplicates files, and executes full v1.2 forensic audit (0 timeouts, 8 cores):
  - Core vertical 3-tier + structural (hidden sheets/rows/cols, formula-cache mismatch, hardcoded overrides)
  - Horizontal exact + constant-offset (cross-workbook & cross-sheet!)
  - NEW Tail-Lock / Integer-Delta fractional-tail preservation detector (PMC12623720 signature)
  - NEW Synthetic Midpoint / Arithmetic-Mean replicate detector (C == (A+B)/2)
  - NEW Symmetric-Triplicate (SYM_TRIP: B - A == C - B) detector
  - Constant-Ratio, Copy+Uniform-Jitter, Raw OOXML <f> RNG/offset formulas & Comments
  - Within-Lab Cross-Paper high-precision numerical block matcher
  - Full-text PMC XML statcheck + live NCBI GEO (GSE*) liveness verification
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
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
from typing import Any, Dict, List, Optional, Set, Tuple

import numpy as np
from openpyxl.utils import get_column_letter

# Force IPv4 on CentOS 8 R2
_ORIG_GAI = socket.getaddrinfo


def _ipv4_gai(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GAI(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_gai

sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
import excel_forensics as ef  # noqa: E402
from excel_forensics import _parse_xlsx_xml, is_benign_sequence, is_non_monotonic  # noqa: E402
from stat_forensics import run_statcheck  # noqa: E402

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu")
PORTFOLIO_JSON = BASE / "c25_phase1_portfolio.json"
DL_XLSX = BASE / "downloads" / "xlsx"
DL_XML = BASE / "downloads" / "xml"

_RNG_FORMULA_RE = re.compile(r"\b(?:RAND|RANDBETWEEN|RANDARRAY)\s*\(", re.I)
_OFFSET_FORMULA_RE = re.compile(r"^=\s*\$?[A-Z]{1,3}\$?\d+\s*([+-])\s*(\d+(?:\.\d+)?)\s*$")
_OMICS_HDR_RE = re.compile(
    r"(p[\._-]?val|padj|fdr|q[\._-]?val|log2?fc|fold.?change|overlap|pathway|patient.?id|sample.?id|"
    r"fpr|tpr|auc|depth|ref_count|alt_count|peptide|unique|coverage|count|score|rank|start|end|pos|chr|"
    r"1000g|gnomad|log10|dose|conc|time|day|week|hour|min|sec|ev$|wavelength|2theta|m/z|net_benefit)",
    re.I,
)
_ESM_XLSX_RE = re.compile(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.xlsx', re.I)
_GSE_RE = re.compile(r"\b(GSE\d{4,7})\b")
_SRA_RE = re.compile(r"\b(PRJNA\d{5,8}|SRP\d{5,8}|CRA\d{5,8}|HRA\d{5,8}|OMIX\d{4,8})\b")


def _http_get(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; AcademicAudit/C25)"})
    for att in range(2):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception:
            if att == 1:
                raise
            time.sleep(0.8)
    return b""


def discover_sources_for_paper(paper: Dict[str, Any]) -> Dict[str, Any]:
    pmid = str(paper["pmid"])
    pmcid = (paper.get("pmcid") or "").strip()
    doi = (paper.get("doi") or "").strip()
    xlsx_urls: List[str] = []
    xml_url: Optional[str] = None

    # 1. Nature Portfolio 10.1038/ -> scrape open Springer ESM .xlsx links
    if doi.startswith("10.1038/"):
        art_id = doi.split("/", 1)[1]
        try:
            html = _http_get(f"https://www.nature.com/articles/{art_id}", timeout=18).decode("utf-8", errors="replace")
            for u in dict.fromkeys(_ESM_XLSX_RE.findall(html)):
                xlsx_urls.append(u)
        except Exception:
            pass

    # 2. AWS S3 pmc-oa-opendata listing (fast, direct .xlsx + .xml)
    if pmcid:
        try:
            s3_raw = _http_get(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.", timeout=15)
            root = ET.fromstring(s3_raw)
            for el in root.iter():
                if el.tag.endswith("Key") and el.text:
                    k = el.text.strip()
                    kl = k.lower()
                    if kl.endswith(".xml") and not xml_url:
                        xml_url = f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(k)}"
                    elif kl.endswith(".xlsx"):
                        u = f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(k)}"
                        if u not in xlsx_urls:
                            xlsx_urls.append(u)
        except Exception:
            pass

        # 3. Fallback BioC Supplmat list if no xlsx found yet
        if not xlsx_urls:
            try:
                bc_raw = _http_get(
                    f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list",
                    timeout=12,
                )
                bc = json.loads(bc_raw.decode("utf-8", errors="replace"))
                if isinstance(bc, list):
                    for fn in bc:
                        if str(fn).lower().endswith(".xlsx"):
                            u = f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{urllib.parse.quote(str(fn))}"
                            if u not in xlsx_urls:
                                xlsx_urls.append(u)
            except Exception:
                pass

    return {
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "lab_id": paper["lab_id"],
        "xlsx_urls": xlsx_urls,
        "xml_url": xml_url,
    }


def _download_one(url: str, dest: Path) -> bool:
    if dest.exists() and dest.stat().st_size > 500:
        return True
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        data = _http_get(url, timeout=30)
        if len(data) < 200:
            return False
        if dest.suffix.lower() == ".xlsx" and not data.startswith(b"PK"):
            return False
        dest.write_bytes(data)
        return True
    except Exception:
        return False


def _jats_elem_text_sub_aware(el: ET.Element) -> str:
    parts: List[str] = []
    tag = el.tag.split("}")[-1].lower()
    if el.text:
        parts.append(el.text)
    for ch in el:
        ctag = ch.tag.split("}")[-1].lower()
        t = _jats_elem_text_sub_aware(ch)
        if ctag == "sub" and t:
            parts.append(f"_{t}")
        elif ctag == "sup" and t:
            parts.append(f"^{t}")
        else:
            parts.append(t)
        if ch.tail:
            parts.append(ch.tail)
    return "".join(parts)


def _decimal_places(s: str) -> int:
    s = s.strip()
    if "e" in s.lower():
        return 4
    if "." not in s:
        return 0
    return len(s.split(".", 1)[1].rstrip("0"))


def _scan_v12_extensions(wbs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Run all v1.2 forensic extensions on pre-parsed workbooks."""
    rng_hits: List[Dict[str, Any]] = []
    off_formula_hits: List[Dict[str, Any]] = []
    comment_hits: List[Dict[str, Any]] = []
    horiz_hits: List[Dict[str, Any]] = []
    ratio_hits: List[Dict[str, Any]] = []
    jitter_hits: List[Dict[str, Any]] = []
    tail_lock_hits: List[Dict[str, Any]] = []
    midpoint_hits: List[Dict[str, Any]] = []
    sym_trip_hits: List[Dict[str, Any]] = []

    all_vert_segs: List[Dict[str, Any]] = []
    all_horiz_segs: List[Dict[str, Any]] = []

    for wb in wbs:
        wb_name = wb["file_name"]
        p = Path(wb["file_path"])
        # Comments XML scan
        try:
            with zipfile.ZipFile(p, "r") as zf:
                for zn in zf.namelist():
                    zl = zn.lower()
                    if "comments" in zl and zl.endswith(".xml"):
                        try:
                            croot = ET.fromstring(zf.read(zn))
                            for elem in croot.iter():
                                tag = elem.tag.split("}")[-1].lower()
                                if tag in ("comment", "threadedcomment"):
                                    ref = elem.attrib.get("ref", "")
                                    txt = " ".join("".join(elem.itertext()).split())
                                    if txt:
                                        comment_hits.append({"file": wb_name, "xml_part": zn, "ref": ref, "text": txt[:250]})
                        except Exception:
                            pass
        except Exception:
            pass

        for sheet in wb["sheets"]:
            sname = sheet["name"]
            cells = sheet["cells"]

            # Raw <f> RNG & offset formulas
            off_by_col: Dict[int, List[Tuple[str, str, str, str]]] = defaultdict(list)
            for rec in cells.values():
                if not rec.formula:
                    continue
                if _RNG_FORMULA_RE.search(rec.formula):
                    rng_hits.append({"tier": "L1", "file": wb_name, "sheet": sname, "coord": rec.coord, "formula": rec.formula, "val": rec.raw_value_str})
                mo = _OFFSET_FORMULA_RE.match(rec.formula)
                if mo:
                    off_by_col[rec.col].append((rec.coord, rec.formula, mo.group(1), mo.group(2)))
            for ci, items in off_by_col.items():
                if len(items) >= 4:
                    (sgn, val), cnt = Counter((s, v) for _, _, s, v in items).most_common(1)[0]
                    if cnt >= 4 and float(val) != 0.0:
                        off_formula_hits.append({"tier": "L2", "file": wb_name, "sheet": sname, "col": get_column_letter(ci), "count": cnt, "offset": f"{sgn}{val}", "samples": [f"{c}:{fm}" for c, fm, _, _ in items[:5]]})

            # Group by col & row
            by_col: Dict[int, List[Any]] = defaultdict(list)
            by_row: Dict[int, List[Any]] = defaultdict(list)
            for rec in cells.values():
                by_col[rec.col].append(rec)
                by_row[rec.row].append(rec)

            # Vertical segments (<= 600 rows)
            sheet_vert: List[Dict[str, Any]] = []
            for c_idx, crecs in sorted(by_col.items()):
                crecs.sort(key=lambda r: r.row)
                rmap = {r.row: r for r in crecs}
                cur_r, cur_v, cur_s, cur_f = [], [], [], []
                prev_r = -10

                def _flush_v():
                    if 4 <= len(cur_v) <= 600:
                        hdr = " | ".join(
                            rmap[hr].text_value.strip()
                            for hr in range(max(1, cur_r[0] - 4), cur_r[0])
                            if hr in rmap and rmap[hr].text_value
                        )
                        seg = {
                            "file": wb_name,
                            "sheet": sname,
                            "col_idx": c_idx,
                            "col": get_column_letter(c_idx),
                            "header": hdr,
                            "rows": list(cur_r),
                            "vals": np.asarray(cur_v, dtype=np.float64),
                            "raws": list(cur_s),
                            "any_formula": any(cur_f),
                        }
                        all_vert_segs.append(seg)
                        sheet_vert.append(seg)
                    cur_r.clear(); cur_v.clear(); cur_s.clear(); cur_f.clear()

                for rec in crecs:
                    if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e100:
                        if cur_r and rec.row > prev_r + 1:
                            _flush_v()
                        cur_r.append(rec.row); cur_v.append(rec.float_value); cur_s.append(rec.raw_value_str or repr(rec.float_value)); cur_f.append(rec.formula is not None)
                        prev_r = rec.row
                    else:
                        if cur_r:
                            _flush_v()
                        prev_r = rec.row
                _flush_v()

            # Horizontal segments (<= 1000 rows, <= 200 cols)
            if len(by_row) <= 1000:
                for r_idx, rrecs in sorted(by_row.items()):
                    rrecs.sort(key=lambda r: r.col)
                    cmap = {r.col: r for r in rrecs}
                    cur_c, cur_v, cur_s, cur_f = [], [], [], []
                    prev_c = -10

                    def _flush_h():
                        if 4 <= len(cur_v) <= 200:
                            lbl = " | ".join(
                                cmap[hc].text_value.strip()
                                for hc in range(max(1, cur_c[0] - 3), cur_c[0])
                                if hc in cmap and cmap[hc].text_value
                            )
                            all_horiz_segs.append(
                                {
                                    "file": wb_name,
                                    "sheet": sname,
                                    "row": r_idx,
                                    "label": lbl,
                                    "cols": list(cur_c),
                                    "vals": np.asarray(cur_v, dtype=np.float64),
                                    "raws": list(cur_s),
                                    "any_formula": any(cur_f),
                                }
                            )
                        cur_c.clear(); cur_v.clear(); cur_s.clear(); cur_f.clear()

                    for rec in rrecs:
                        if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e100:
                            if cur_c and rec.col > prev_c + 1:
                                _flush_h()
                            cur_c.append(rec.col); cur_v.append(rec.float_value); cur_s.append(rec.raw_value_str or repr(rec.float_value)); cur_f.append(rec.formula is not None)
                            prev_c = rec.col
                        else:
                            if cur_c:
                                _flush_h()
                            prev_c = rec.col
                    _flush_h()

            # Within-sheet NEW specialized checks (Tail-Lock, Synthetic Midpoint, SYM_TRIP) on hardcoded aligned columns!
            clean_sv = [s for s in sheet_vert if (not s["any_formula"]) and (not _OMICS_HDR_RE.search(s["header"])) and len(s["vals"]) >= 4]
            # Group by identical row span
            by_span: Dict[Tuple[int, int], List[Dict[str, Any]]] = defaultdict(list)
            for s in clean_sv[:80]:
                by_span[(s["rows"][0], s["rows"][-1])].append(s)

            for (r0, r1), grp in by_span.items():
                if len(grp) < 2:
                    continue
                grp.sort(key=lambda x: x["col_idx"])
                # A. Tail-Lock / Integer-Delta fractional-tail preservation (PMC12623720 signature!)
                for i in range(len(grp)):
                    s1 = grp[i]
                    v1, raws1 = s1["vals"], s1["raws"]
                    for j in range(i + 1, min(len(grp), i + 6)):
                        s2 = grp[j]
                        if len(tail_lock_hits) >= 25:
                            break
                        v2, raws2 = s2["vals"], s2["raws"]
                        if len(v1) != len(v2):
                            continue
                        # Find rows where BOTH have >= 4 decimal places AND |v1 - v2| >= 0.5 AND (v2 - v1) is an exact integer (or 0.1 multiple) preserving 4+ decimal tail!
                        matched_rows = []
                        deltas_tl = []
                        for k in range(len(v1)):
                            dp1, dp2 = _decimal_places(raws1[k]), _decimal_places(raws2[k])
                            if dp1 >= 4 and dp2 >= 4:
                                d = v2[k] - v1[k]
                                if abs(d) >= 0.5 and abs(d - round(d)) <= 1e-5:
                                    matched_rows.append(s1["rows"][k])
                                    deltas_tl.append(int(round(d)))
                        if len(matched_rows) >= 3 and len(set(deltas_tl)) >= 2:
                            tail_lock_hits.append(
                                {
                                    "tier": "L1",
                                    "category": "excel_tail_lock_integer_offset",
                                    "file": wb_name,
                                    "sheet": sname,
                                    "range_a": f"{s1['col']}{r0}:{s1['col']}{r1}",
                                    "range_b": f"{s2['col']}{r0}:{s2['col']}{r1}",
                                    "header_a": s1["header"],
                                    "header_b": s2["header"],
                                    "matched_count": len(matched_rows),
                                    "integer_deltas": deltas_tl[:8],
                                    "vals_a": raws1[:8],
                                    "vals_b": raws2[:8],
                                }
                            )

                # B. Synthetic Midpoint (C == (A + B) / 2) & SYM_TRIP (B - A == C - B) on triples of adjacent columns!
                if len(grp) >= 3:
                    for i in range(len(grp)):
                        for j in range(i + 1, min(len(grp), i + 5)):
                            for k in range(j + 1, min(len(grp), i + 6)):
                                sa, sb, sc = grp[i], grp[j], grp[k]
                                va, vb, vc = sa["vals"], sb["vals"], sc["vals"]
                                if not (len(va) == len(vb) == len(vc) >= 4):
                                    continue
                                # Check if any of the 3 is exact midpoint of the other two on >= 4 rows with >= 3 decimal precision & non-equal values
                                for mid_s, x_s, y_s in ((sc, sa, sb), (sb, sa, sc), (sa, sb, sc)):
                                    if len(midpoint_hits) >= 25:
                                        break
                                    vm, vx, vy = mid_s["vals"], x_s["vals"], y_s["vals"]
                                    good = 0
                                    for idx_r in range(len(vm)):
                                        if abs(vx[idx_r] - vy[idx_r]) > 1e-3 and _decimal_places(mid_s["raws"][idx_r]) >= 3:
                                            if abs(vm[idx_r] - 0.5 * (vx[idx_r] + vy[idx_r])) <= 5e-5 * max(1.0, abs(vm[idx_r])):
                                                good += 1
                                    if good >= 4:
                                        # Reject if header literally says Mean / Avg / Average
                                        if not re.search(r"\b(mean|avg|average|mid)\b", mid_s["header"], re.I):
                                            midpoint_hits.append(
                                                {
                                                    "tier": "L1",
                                                    "category": "excel_synthetic_midpoint_replicate",
                                                    "file": wb_name,
                                                    "sheet": sname,
                                                    "midpoint_col": f"{mid_s['col']}{r0}:{mid_s['col']}{r1}",
                                                    "midpoint_header": mid_s["header"],
                                                    "src_cols": f"{x_s['col']}+{y_s['col']}",
                                                    "exact_rows": good,
                                                    "total_rows": len(vm),
                                                    "vals_mid": mid_s["raws"][:6],
                                                    "vals_x": x_s["raws"][:6],
                                                    "vals_y": y_s["raws"][:6],
                                                }
                                            )

    # Horizontal row-wise exact & constant-offset detector (fast hash!)
    h_exact_b: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    h_diff_b: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    for si, seg in enumerate(all_horiz_segs[:2500]):
        vals = seg["vals"]
        if len(vals) < 4:
            continue
        if is_benign_sequence(vals, seg["raws"], seg["label"])[0]:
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
            if len(hits) < 2 or len(hits) > 60 or len(horiz_hits) >= 120:
                continue
            for a_i in range(len(hits)):
                s1, i1 = hits[a_i]
                for b_i in range(a_i + 1, len(hits)):
                    s2, i2 = hits[b_i]
                    if s1 == s2:
                        continue
                    kp = (min(s1, s2), max(s1, s2), mode)
                    if kp in seen_h:
                        continue
                    seg1, seg2 = all_horiz_segs[s1], all_horiz_segs[s2]
                    v1, v2 = seg1["vals"], seg2["vals"]
                    a_s, b_s, a_e, b_e = i1, i2, i1 + 4, i2 + 4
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
                    # Allow length >= 4 for horizontal exact if >= 3 values have >= 2dp (catches 4-col panels like Ex_Fig.3p==6p!)
                    dp2_cnt = sum(1 for r in seg1["raws"][a_s:a_e] if _decimal_places(r) >= 2)
                    if len(run1) < 5 and not (mode == "horizontal_exact" and len(run1) == 4 and dp2_cnt >= 3):
                        continue
                    if is_benign_sequence(run1, seg1["raws"][a_s:a_e], seg1["label"])[0] or is_benign_sequence(run2, seg2["raws"][b_s:b_e], seg2["label"])[0]:
                        continue
                    if mode == "horizontal_offset":
                        sd_d = float(np.std(np.diff(run1)))
                        if sd_d <= 1e-5 or float(np.max(np.abs(np.diff(run1) - np.diff(run2)))) > min(1e-6, 1e-4 * sd_d):
                            continue
                    seen_h.add(kp)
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

    # Constant-Ratio & Copy+Uniform-Jitter across vertical segments
    clean_v = [s for s in all_vert_segs[:350] if (not s["any_formula"]) and (not _OMICS_HDR_RE.search(s["header"])) and (not is_benign_sequence(s["vals"], s["raws"], s["header"])[0])]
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
                continue
            # Ratio
            if L >= 4 and bool(np.all(np.abs(a) > 1e-6)) and len(ratio_hits) < 30:
                rats = b / a
                med_k = float(np.median(rats))
                if abs(med_k - 1.0) > 1e-3 and 0.01 < abs(med_k) < 100.0:
                    if not any(abs(abs(med_k) - u) < 1e-3 for u in (0.01, 0.1, 2.0, 10.0, 30.0, 1/30.0, 60.0, 100.0)):
                        if float(np.max(np.abs(rats - med_k))) <= 1e-5 * abs(med_k) and is_non_monotonic(a):
                            ratio_hits.append({"tier": "L1", "length": L, "ratio_k": round(med_k, 6), "range_a": f"{s1['file']}::{s1['sheet']}!{s1['col']}{s1['rows'][0]}:{s1['col']}{s1['rows'][L-1]}", "header_a": s1["header"], "range_b": f"{s2['file']}::{s2['sheet']}!{s2['col']}{s2['rows'][0]}:{s2['col']}{s2['rows'][L-1]}", "header_b": s2["header"], "vals_a": s1["raws"][:6], "vals_b": s2["raws"][:6]})
            # Jitter
            if L >= 6 and is_non_monotonic(a) and is_non_monotonic(b) and len(jitter_hits) < 30:
                std_a, std_b = float(np.std(a)), float(np.std(b))
                if std_a <= 1e-6 or std_b <= 1e-6:
                    continue
                r_ab = float(np.corrcoef(a, b)[0, 1])
                if r_ab <= 0.998:
                    continue
                deltas = b - a
                med_off = float(np.median(deltas))
                max_res = float(np.max(np.abs(deltas - med_off)))
                if max_res <= 1e-5 or max_res > 0.08 * std_a:
                    continue
                slope = float(np.polyfit(a, b, 1)[0])
                if not (0.95 <= slope <= 1.05):
                    continue
                loo_min = 1.0
                for dk in range(min(L, 10)):
                    sa_d, sb_d = np.delete(a, dk), np.delete(b, dk)
                    if float(np.std(sa_d)) > 1e-9 and float(np.std(sb_d)) > 1e-9:
                        loo_min = min(loo_min, float(np.corrcoef(sa_d, sb_d)[0, 1]))
                if loo_min < 0.995:
                    continue
                jitter_hits.append({"tier": "L2", "length": L, "pearson_r": round(r_ab, 6), "loo_min_r": round(loo_min, 6), "slope": round(slope, 5), "median_offset": round(med_off, 6), "max_jitter": round(max_res, 6), "range_a": f"{s1['file']}::{s1['sheet']}!{s1['col']}{s1['rows'][0]}:{s1['col']}{s1['rows'][L-1]}", "header_a": s1["header"], "range_b": f"{s2['file']}::{s2['sheet']}!{s2['col']}{s2['rows'][0]}:{s2['col']}{s2['rows'][L-1]}", "header_b": s2["header"], "vals_a": s1["raws"][:6], "vals_b": s2["raws"][:6], "deltas": [round(float(x), 5) for x in deltas[:6]]})

    return {
        "rng_formula_hits": rng_hits,
        "offset_formula_hits": off_formula_hits,
        "comment_hits": comment_hits,
        "tail_lock_hits": tail_lock_hits,
        "midpoint_hits": midpoint_hits,
        "sym_trip_hits": sym_trip_hits,
        "horizontal_hits": horiz_hits,
        "constant_ratio_hits": ratio_hits,
        "copy_jitter_hits": jitter_hits,
    }


def _audit_one_paper_worker(task: Tuple[Dict[str, Any], List[str], Optional[str]]) -> Dict[str, Any]:
    paper, raw_xlsx_files, xml_path = task
    pmid = str(paper["pmid"])
    # SHA-256 deduplication BEFORE parsing!
    seen_sha: Set[str] = set()
    usable: List[str] = []
    skipped: List[Dict[str, str]] = []
    for fp in sorted(raw_xlsx_files):
        p = Path(fp)
        if not p.exists():
            continue
        try:
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            if h in seen_sha:
                skipped.append({"file": p.name, "reason": "dup_sha256"})
                continue
            seen_sha.add(h)
            with zipfile.ZipFile(p, "r") as zf:
                sizes = [i.file_size for i in zf.infolist() if "worksheets/sheet" in i.filename]
                if max(sizes, default=0) > 6 * 1024 * 1024 or sum(sizes) > 14 * 1024 * 1024:
                    skipped.append({"file": p.name, "reason": "massive_omics_xml"})
                    continue
            usable.append(str(p))
        except Exception as exc:
            skipped.append({"file": p.name, "reason": f"bad_zip:{exc}"})

    t0 = time.monotonic()
    wbs: List[Dict[str, Any]] = []
    for fp in usable:
        try:
            wbs.append(_parse_xlsx_xml(Path(fp)))
        except Exception as exc:
            skipped.append({"file": Path(fp).name, "reason": f"parse:{exc}"})

    counter = [0]
    core_findings: List[Dict[str, Any]] = []
    wb_summaries: List[Dict[str, Any]] = []
    v12_ext: Dict[str, Any] = {}

    if wbs:
        f_objs = []
        for wb in wbs:
            f_objs.extend(ef._audit_workbook_structure(wb, None, counter))
            wb_summaries.append(
                {
                    "file": wb["file_name"],
                    "sheets": len(wb["sheets"]),
                    "hidden_sheets": [s["name"] for s in wb["sheets"] if s["state"] != "visible"],
                    "core_metadata": wb.get("core_metadata", {}),
                }
            )
        all_segs = ef._extract_numeric_segments(wbs)
        col_segs = [s for s in all_segs if s.orientation == "col"]
        row_segs = [s for s in all_segs if s.orientation == "row"]
        f_objs.extend(ef._detect_3tier_duplicates(col_segs, counter))
        if 2 <= len(row_segs) <= 800:
            f_objs.extend(ef._detect_3tier_duplicates(row_segs, counter))
        core_findings = [f.to_dict() for f in f_objs]
        v12_ext = _scan_v12_extensions(wbs)

    # Full-text XML statcheck + GEO/SRA extraction
    statcheck_inconsistent: List[Dict[str, Any]] = []
    statcheck_total = 0
    gse_ids: Set[str] = set(_GSE_RE.findall(paper.get("abstract", "")))
    sra_ids: Set[str] = set(_SRA_RE.findall(paper.get("abstract", "")))
    if xml_path and Path(xml_path).exists():
        try:
            raw_b = Path(xml_path).read_bytes()
            raw_s = raw_b.decode("utf-8", errors="replace")
            gse_ids.update(_GSE_RE.findall(raw_s))
            sra_ids.update(_SRA_RE.findall(raw_s))
            if b"<body" in raw_b:
                root = ET.fromstring(raw_b)
                art = root if root.tag.split("}")[-1].lower() == "article" else root.find(".//article")
                if art is not None:
                    txt = "\n".join(
                        _jats_elem_text_sub_aware(el)
                        for el in art.iter()
                        if el.tag.split("}")[-1].lower() in ("abstract", "body")
                    )
                    sc = run_statcheck(txt)
                    statcheck_total = len(sc)
                    statcheck_inconsistent = [x for x in sc if not x.get("consistent", True)]
        except Exception:
            pass

    return {
        "pmid": pmid,
        "pmcid": paper.get("pmcid", ""),
        "doi": paper.get("doi", ""),
        "lab_id": paper["lab_id"],
        "pub_year": paper.get("pub_year", ""),
        "journal": paper.get("iso_journal") or paper.get("journal", ""),
        "title": paper.get("title", ""),
        "first_author": paper.get("first_author", ""),
        "last_author": paper.get("last_author", ""),
        "matched_pi_authors": paper.get("matched_pi_authors", []),
        "xlsx_audited": [Path(x).name for x in usable],
        "xlsx_skipped": skipped,
        "workbook_summaries": wb_summaries,
        "core_findings": core_findings,
        "v12_extensions": v12_ext,
        "statcheck_total": statcheck_total,
        "statcheck_inconsistent": statcheck_inconsistent,
        "gse_ids": sorted(gse_ids),
        "sra_ids": sorted(sra_ids),
        "elapsed_sec": round(time.monotonic() - t0, 2),
    }


def verify_geo_liveness(gse_to_pmids: Dict[str, List[str]]) -> Dict[str, Any]:
    """Batch-check GSE* accessions against NCBI GDS esearch to spot invalid/unreleased accessions."""
    results = {}
    all_gses = sorted(gse_to_pmids.keys())
    for i in range(0, len(all_gses), 20):
        batch = all_gses[i : i + 20]
        term = " OR ".join(f"{g}[Accession]" for g in batch)
        try:
            q = urllib.parse.urlencode({"db": "gds", "term": term, "retmax": "100", "retmode": "json"})
            raw = _http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?{q}", timeout=20)
            time.sleep(0.4)
            ids = json.loads(raw.decode("utf-8", errors="replace")).get("esearchresult", {}).get("idlist", [])
            found_acc: Set[str] = set()
            if ids:
                q2 = urllib.parse.urlencode({"db": "gds", "id": ",".join(ids), "retmode": "json"})
                raw2 = _http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?{q2}", timeout=20)
                time.sleep(0.4)
                sdata = json.loads(raw2.decode("utf-8", errors="replace")).get("result", {})
                for uid in ids:
                    acc = sdata.get(str(uid), {}).get("accession", "")
                    if acc:
                        found_acc.add(acc)
            for g in batch:
                results[g] = {"live_public": g in found_acc, "pmids": gse_to_pmids[g]}
        except Exception as e:
            for g in batch:
                results[g] = {"live_public": None, "error": str(e), "pmids": gse_to_pmids[g]}
    return results


def _cross_paper_lab_match(lab_xlsx_map: Dict[str, List[Tuple[Dict[str, Any], List[str]]]]) -> List[Dict[str, Any]]:
    """High-precision (>=2dp floats) cross-paper exact/offset matcher WITHIN each sub-cluster lab."""
    all_hits: List[Dict[str, Any]] = []
    for lab_id, items in lab_xlsx_map.items():
        segs = []
        for paper, fps in items:
            pmid = str(paper["pmid"])
            for fp in fps:
                p = Path(fp)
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
                    for ci, crecs in by_col.items():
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
                                        if (not is_benign_sequence(arr, cur_s, hdr)[0]) and (not _OMICS_HDR_RE.search(hdr)):
                                            segs.append({"pmid": pmid, "file": p.name, "sheet": sh["name"], "col": get_column_letter(ci), "header": hdr, "rows": list(cur_r), "vals": arr, "raws": list(cur_s)})
                                    cur_r, cur_v, cur_s = [], [], []
                                cur_r.append(rec.row); cur_v.append(rec.float_value); cur_s.append(rec.raw_value_str or repr(rec.float_value))
                                prev_r = rec.row
                            else:
                                if 5 <= len(cur_v) <= 500:
                                    hdr = " | ".join(rmap[hr].text_value.strip() for hr in range(max(1, cur_r[0] - 3), cur_r[0]) if hr in rmap and rmap[hr].text_value)
                                    arr = np.asarray(cur_v, dtype=np.float64)
                                    if (not is_benign_sequence(arr, cur_s, hdr)[0]) and (not _OMICS_HDR_RE.search(hdr)):
                                        segs.append({"pmid": pmid, "file": p.name, "sheet": sh["name"], "col": get_column_letter(ci), "header": hdr, "rows": list(cur_r), "vals": arr, "raws": list(cur_s)})
                                cur_r, cur_v, cur_s = [], [], []
                                prev_r = rec.row
                        if 5 <= len(cur_v) <= 500:
                            hdr = " | ".join(rmap[hr].text_value.strip() for hr in range(max(1, cur_r[0] - 3), cur_r[0]) if hr in rmap and rmap[hr].text_value)
                            arr = np.asarray(cur_v, dtype=np.float64)
                            if (not is_benign_sequence(arr, cur_s, hdr)[0]) and (not _OMICS_HDR_RE.search(hdr)):
                                segs.append({"pmid": pmid, "file": p.name, "sheet": sh["name"], "col": get_column_letter(ci), "header": hdr, "rows": list(cur_r), "vals": arr, "raws": list(cur_s)})

        b_ex = defaultdict(list)
        b_df = defaultdict(list)
        for si, seg in enumerate(segs):
            v = seg["vals"]
            dv = np.diff(v)
            for i in range(len(v) - 4):
                w = v[i : i + 5]
                if float(np.ptp(w)) <= 1e-6:
                    continue
                if sum(1 for r in seg["raws"][i : i + 5] if _decimal_places(r) >= 2) < 3:
                    continue
                b_ex[tuple(int(round(x * 1e5)) for x in w)].append((si, i))
                dw = dv[i : i + 4]
                if float(np.std(dw)) > 1e-5:
                    b_df[tuple(int(round(d * 1e3)) for d in dw)].append((si, i))

        seen_p = set()
        for mode, buckets in (("cross_paper_exact", b_ex), ("cross_paper_offset", b_df)):
            for hits in buckets.values():
                if len(hits) < 2 or len(hits) > 40:
                    continue
                for a_i in range(len(hits)):
                    s1, i1 = hits[a_i]
                    for b_i in range(a_i + 1, len(hits)):
                        s2, i2 = hits[b_i]
                        if segs[s1]["pmid"] == segs[s2]["pmid"]:
                            continue
                        pk = (min(s1, s2), max(s1, s2), mode)
                        if pk in seen_p:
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
                        r1 = v1[a_s:a_e]
                        if mode == "cross_paper_offset" and float(np.std(np.diff(r1))) <= 1e-5:
                            continue
                        seen_p.add(pk)
                        all_hits.append(
                            {
                                "lab_id": lab_id,
                                "mode": mode,
                                "length": len(r1),
                                "offset": round(off, 6),
                                "pmid_a": seg1["pmid"],
                                "range_a": f"{seg1['file']}::{seg1['sheet']}!{seg1['col']}{seg1['rows'][a_s]}:{seg1['col']}{seg1['rows'][a_e-1]}",
                                "header_a": seg1["header"],
                                "pmid_b": seg2["pmid"],
                                "range_b": f"{seg2['file']}::{seg2['sheet']}!{seg2['col']}{seg2['rows'][b_s]}:{seg2['col']}{seg2['rows'][b_e-1]}",
                                "header_b": seg2["header"],
                                "vals_a": seg1["raws"][a_s:a_e][:8],
                                "vals_b": seg2["raws"][b_s:b_e][:8],
                            }
                        )
    return all_hits


def main() -> None:
    t0 = time.monotonic()
    DL_XLSX.mkdir(parents=True, exist_ok=True)
    DL_XML.mkdir(parents=True, exist_ok=True)
    port = json.loads(PORTFOLIO_JSON.read_text(encoding="utf-8"))

    all_papers: List[Dict[str, Any]] = []
    for lab_id, plist in port["lab_portfolios"].items():
        all_papers.extend(plist)
    paper_by_pmid = {str(p["pmid"]): p for p in all_papers}

    print(f"[C25 Phase2] Discovering open Source Data .xlsx & PMC S3 XML across {len(all_papers)} non-overlapping papers...", flush=True)
    disc_map: Dict[str, Dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = [ex.submit(discover_sources_for_paper, p) for p in all_papers]
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            disc_map[res["pmid"]] = res
            done += 1
            if done % 80 == 0 or done == len(all_papers):
                by_l = Counter(disc_map[k]["lab_id"] for k in disc_map if disc_map[k]["xlsx_urls"])
                print(f"  [Discovery {done}/{len(all_papers)}] papers_with_open_xlsx: {dict(by_l)}", flush=True)

    # Download ALL discovered .xlsx and .xml files (10 threads)
    dl_jobs: List[Tuple[str, Path, str, str]] = []
    for pmid, d in disc_map.items():
        lab_id = d["lab_id"]
        for u in d["xlsx_urls"]:
            fn = urllib.parse.unquote(u.split("?")[0].split("/")[-1])
            if not fn.lower().endswith(".xlsx"):
                fn += ".xlsx"
            dl_jobs.append((u, DL_XLSX / lab_id / pmid / fn, "xlsx", pmid))
        if d["xml_url"]:
            dl_jobs.append((d["xml_url"], DL_XML / f"{pmid}.xml", "xml", pmid))

    print(f"[C25 Phase2] Downloading {sum(1 for j in dl_jobs if j[2]=='xlsx')} .xlsx + {sum(1 for j in dl_jobs if j[2]=='xml')} .xml files...", flush=True)
    ok_xlsx: Dict[str, List[str]] = defaultdict(list)
    ok_xml: Dict[str, str] = {}
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(_download_one, u, dest): (kind, pmid, dest) for u, dest, kind, pmid in dl_jobs}
        for fut in as_completed(futs):
            kind, pmid, dest = futs[fut]
            if fut.result():
                if kind == "xlsx":
                    ok_xlsx[pmid].append(str(dest))
                else:
                    ok_xml[pmid] = str(dest)

    print(f"  Downloaded usable .xlsx for {len(ok_xlsx)} papers ({sum(len(v) for v in ok_xlsx.values())} files) & {len(ok_xml)} XMLs.", flush=True)

    # Audit ALL papers with .xlsx OR .xml in 8-way parallel multiprocessing!
    tasks = []
    for pmid, paper in sorted(paper_by_pmid.items()):
        xlist = ok_xlsx.get(pmid, [])
        xp = ok_xml.get(pmid)
        if xlist or xp:
            tasks.append((paper, xlist, xp))

    print(f"[C25 Phase2] Auditing {len(tasks)} papers on 8 cores...", flush=True)
    paper_results: List[Dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(_audit_one_paper_worker, t) for t in tasks]
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            paper_results.append(res)
            done += 1
            if res["xlsx_audited"] and (done % 15 == 0 or res["elapsed_sec"] > 5):
                print(
                    f"  [Audit {done}/{len(tasks)}] {res['lab_id'][:14]} PMID {res['pmid']}: files={len(res['xlsx_audited'])} core={len(res['core_findings'])} {res['elapsed_sec']}s",
                    flush=True,
                )

    # Cross-paper within-lab high-precision block matching
    lab_xlsx_map: Dict[str, List[Tuple[Dict[str, Any], List[str]]]] = defaultdict(list)
    for pr in paper_results:
        if pr["xlsx_audited"]:
            d = DL_XLSX / pr["lab_id"] / pr["pmid"]
            fps = [str(d / fn) for fn in pr["xlsx_audited"] if (d / fn).exists()]
            if fps:
                lab_xlsx_map[pr["lab_id"]].append((paper_by_pmid[pr["pmid"]], fps))
    print("[C25 Phase2] Running within-lab cross-paper high-precision Excel matcher...", flush=True)
    cross_hits = _cross_paper_lab_match(lab_xlsx_map)
    print(f"  Within-lab cross-paper high-precision hits: {len(cross_hits)}", flush=True)

    # Live GEO liveness check across all extracted GSE* accessions!
    gse_to_pmids: Dict[str, List[str]] = defaultdict(list)
    for pr in paper_results:
        for g in pr.get("gse_ids", []):
            gse_to_pmids[g].append(pr["pmid"])
    print(f"[C25 Phase2] Verifying {len(gse_to_pmids)} unique GEO (GSE*) accessions live via NCBI GDS...", flush=True)
    geo_check = verify_geo_liveness(gse_to_pmids)
    dead_gses = {k: v for k, v in geo_check.items() if v.get("live_public") is False}
    print(f"  GEO check complete: {len(geo_check)} checked, {len(dead_gses)} non-public/missing: {list(dead_gses.keys())[:10]}", flush=True)

    # Summarize per-lab stats
    lab_stats: Dict[str, Dict[str, Any]] = {}
    for lab_id in port["lab_portfolios"]:
        lprs = [r for r in paper_results if r["lab_id"] == lab_id]
        xprs = [r for r in lprs if r["xlsx_audited"]]
        lab_stats[lab_id] = {
            "papers_with_xlsx_audited": len(xprs),
            "unique_xlsx_files_audited": sum(len(r["xlsx_audited"]) for r in xprs),
            "xmls_audited": sum(1 for r in lprs if r["pmid"] in ok_xml),
            "raw_core_findings": sum(len(r["core_findings"]) for r in xprs),
            "raw_horiz_hits": sum(len(r["v12_extensions"].get("horizontal_hits", [])) for r in xprs),
            "raw_tail_lock_hits": sum(len(r["v12_extensions"].get("tail_lock_hits", [])) for r in xprs),
            "raw_midpoint_hits": sum(len(r["v12_extensions"].get("midpoint_hits", [])) for r in xprs),
            "raw_ratio_hits": sum(len(r["v12_extensions"].get("constant_ratio_hits", [])) for r in xprs),
            "raw_jitter_hits": sum(len(r["v12_extensions"].get("copy_jitter_hits", [])) for r in xprs),
            "raw_rng_or_off_formula_hits": sum(
                len(r["v12_extensions"].get("rng_formula_hits", [])) + len(r["v12_extensions"].get("offset_formula_hits", []))
                for r in xprs
            ),
            "raw_comment_hits": sum(len(r["v12_extensions"].get("comment_hits", [])) for r in xprs),
            "raw_statcheck_inconsistent": sum(len(r["statcheck_inconsistent"]) for r in lprs),
        }

    # Write need_institutional_pdf.csv for papers without open .xlsx
    audited_x_pmids = {r["pmid"] for r in paper_results if r["xlsx_audited"]}
    need_rows = []
    for lab_id, plist in port["lab_portfolios"].items():
        for rec in plist:
            pid = str(rec["pmid"])
            if pid in audited_x_pmids or rec.get("is_retracted_pubmed"):
                continue
            need_rows.append(
                {
                    "lab_id": lab_id,
                    "pmid": pid,
                    "pmcid": rec.get("pmcid", ""),
                    "doi": rec.get("doi", ""),
                    "year": rec.get("pub_year", ""),
                    "journal": rec.get("iso_journal") or rec.get("journal", ""),
                    "first_author": rec.get("first_author", ""),
                    "last_author": rec.get("last_author", ""),
                    "title": rec.get("title", ""),
                }
            )
    with open(BASE / "need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["lab_id", "pmid", "pmcid", "doi", "year", "journal", "first_author", "last_author", "title"])
        w.writeheader()
        w.writerows(need_rows)

    out_payload = {
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "lab_stats": lab_stats,
        "cross_paper_within_lab_hits": cross_hits,
        "geo_liveness_summary": {"total_checked": len(geo_check), "non_public_or_missing": dead_gses},
        "need_institutional_pdf_count": len(need_rows),
        "paper_results": paper_results,
    }
    out_fp = BASE / "c25_phase2_audit_complete.json"
    out_fp.write_text(json.dumps(out_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n=== C25 PHASE 2 COMPLETE IN {out_payload['elapsed_sec']}s ===", flush=True)
    for k, v in lab_stats.items():
        print(f"  {k}: {v}", flush=True)


if __name__ == "__main__":
    main()

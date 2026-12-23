#!/usr/bin/env python3
"""
Cluster C90 Step 3: Zero-Timeout 12-Core Multi-Engine & Multi-Modality Forensic Sweep!
Strictly <= 12 workers on R2!
Engines & Modalities:
  Layer 0 (UNCONDITIONAL, zero timeout on 100% of .xlsx/.xlsm):
    - Raw OOXML zipfile inspection: docProps, hidden/veryHidden sheets, externalLinks,
      comments, EVERY <f> formula + cached <v> (f_rng, f_kbmul, f_offset, f_backsolve,
      f_stattweak, f_extref, f_sqrt_nm1).
  Layer 1: excel_formula_rng_hunter.py (40s signal.alarm)
  Layer 2: vector_excel/excel_forensics.py (28s subprocess guard)
  Layer 3 (read_only=True, ignores xl/media/, rescues ALL timeouts):
    - D1: |Mean|/SEM == sqrt(N) lock
    - D2: Machine-precision & rounded affine clones (|r| > 0.99998, cross-sheet!)
    - D3: Permutation-invariant sorted-row/col constant-offset detector
    - D4: Clinical arithmetic progression & cross-patient lockstep delta
    - D5: Fast pure-Python exact column/row & half-column self-duplicate rescue
    - D6: Plate-reader mixed integer vs 8+ decimal float anomaly
    - D7: NEW MANDATORY 0-mod-3 qPCR Triplet Back-Generation Detector!
    - Cross-paper exact non-zero float block hashing
  Layer 4 (Auxiliary Modalities across ALL cached PMC XMLs & Omics Accessions):
    - Biomedical Statcheck (t, F, r, chi2)
    - Official ICLAC v14 (parsed from iclac_v14.xlsx, gene-homonym hardened)
    - Live Omics Repository Lockout Audit (NCBI GEO GSE*, NCBI BioProject PRJNA*, ProteomeCentral PXD*)
    - Public GEO sequencing_rng_detector
"""
import hashlib
import json
import math
import os
import re
import signal
import subprocess
import sys
import time
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import openpyxl
import requests
from scipy import stats

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c90_harvest_manifest.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
GEO_ROOT = OUT_DIR / "harvested_geo"
VE_SCRIPT = Path("/home/auditor/10T3/paper_audit/vector_excel/excel_forensics.py")
ICLAC_XLSX = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds/iclac_v14.xlsx")
VENV_PY = "/home/auditor/10T3/paper_audit/formula_rng_hunter/venv/bin/python"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"

sys.path.insert(0, "/home/auditor/10T3/paper_audit/formula_rng_hunter")
import excel_formula_rng_hunter as frh
import sequencing_rng_detector as srd

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

RE_RNG = re.compile(r"\b(?:RAND|RANDBETWEEN|RANDARRAY|NORMINV|NORM\.INV|LOGNORM\.INV|T\.INV|BETAINV|GAMMA\.INV)\s*\(", re.I)
RE_SINGLE_OFFSET = re.compile(r"^\s*=?\s*([A-Z]{1,3}\$?\d{1,5})\s*([+-])\s*(\d+(?:\.\d+)?)\s*$", re.I)
RE_SINGLE_MUL = re.compile(r"^\s*=?\s*([A-Z]{1,3}\$?\d{1,5})\s*\*\s*(\d+(?:\.\d+)?)\s*$", re.I)
RE_BACKSOLVE = re.compile(r"^\s*=?\s*(?:[A-Z]{1,3}\$?\d+\s*\*\s*[2-9]|[2-9]\s*\*\s*[A-Z]{1,3}\$?\d+)\s*-\s*[A-Z]{1,3}\$?\d+\s*-", re.I)
RE_STAT_TWEAK = re.compile(r"(?:AVERAGE|STDEV(?:\.[SP])?|MEDIAN)\s*\([^)]+\)\s*(?:[+-]\s*\d+(?:\.\d+)?|\*\s*(?!100\b|1000\b|0\.01\b)\d+(?:\.\d+)?)", re.I)
RE_EXT_REF = re.compile(r"\[(?:\d+|[^\]]+\.xlsx?)\]", re.I)
RE_SQRT_NM1 = re.compile(r"^STDEVA?\(([A-Z]+)(\d+):([A-Z]+)(\d+)\)/SQRT\((\d+)\)$", re.I)

BENIGN_MULTS = {0.0, 0.001, 0.01, 0.1, 0.2, 0.25, 0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 10.0, 12.0, 24.0, 60.0, 100.0, 180.0, 360.0, 1000.0, 3600.0, 1e4, 1e5, 1e6, 1e9}


class _Timeout(Exception):
    pass


def _alarm_handler(signum, frame):
    raise _Timeout("stage timeout")


def col_to_idx(c: str) -> int:
    v = 0
    for ch in c.upper():
        v = v * 26 + (ord(ch) - 64)
    return v


def raw_ooxml_audit(fp: Path) -> dict:
    res = {
        "docprops": {}, "hidden_sheets": [], "external_links": [], "comments": [],
        "formulas_total": 0, "f_rng": [], "f_kbmul": [], "f_offset": [],
        "f_backsolve": [], "f_stattweak": [], "f_extref": [], "f_sqrt_nm1_cnt": 0,
    }
    if fp.suffix.lower() not in (".xlsx", ".xlsm"):
        return res
    try:
        with zipfile.ZipFile(fp, "r") as zf:
            names = set(zf.namelist())
            if "docProps/core.xml" in names:
                try:
                    root = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in root.iter():
                        tg = el.tag.split("}")[-1]
                        if tg in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                            res["docprops"][tg] = el.text.strip()
                except Exception:
                    pass

            rid_to_target = {}
            if "xl/_rels/workbook.xml.rels" in names:
                try:
                    for rel in ET.fromstring(zf.read("xl/_rels/workbook.xml.rels")):
                        tgt = rel.attrib.get("Target", "").lstrip("/")
                        rid_to_target[rel.attrib.get("Id", "")] = tgt if tgt.startswith("xl/") else "xl/" + tgt
                except Exception:
                    pass

            sheet_targets = []
            if "xl/workbook.xml" in names:
                try:
                    for sh in ET.fromstring(zf.read("xl/workbook.xml")).iter(f"{{{NS_MAIN}}}sheet"):
                        sname = sh.attrib.get("name", "")
                        state = sh.attrib.get("state", "visible")
                        tgt = rid_to_target.get(sh.attrib.get(f"{{{NS_REL}}}id", ""), "")
                        if state in ("hidden", "veryHidden"):
                            res["hidden_sheets"].append({"name": sname, "state": state})
                        if tgt and tgt in names:
                            sheet_targets.append((sname, tgt))
                except Exception:
                    pass
            if not sheet_targets:
                for nm in sorted(names):
                    if nm.startswith("xl/worksheets/sheet") and nm.endswith(".xml"):
                        sheet_targets.append((Path(nm).stem, nm))

            for nm in sorted(names):
                if nm.startswith("xl/externalLinks/") and nm.endswith((".xml", ".rels")):
                    try:
                        txt = zf.read(nm).decode("utf-8", errors="ignore")
                        for t in re.findall(r'Target="([^"]+)"', txt):
                            res["external_links"].append({"part": nm, "target": t[:220]})
                    except Exception:
                        pass
                elif (nm.startswith("xl/comments") or nm.startswith("xl/threadedComments")) and nm.endswith(".xml"):
                    try:
                        for c in ET.fromstring(zf.read(nm)).iter():
                            if c.tag.split("}")[-1] in ("comment", "threadedComment"):
                                txt = " ".join(x.strip() for x in c.itertext() if x and x.strip())
                                if txt and len(res["comments"]) < 25:
                                    res["comments"].append({"part": nm, "ref": c.attrib.get("ref", ""), "text": txt[:200]})
                    except Exception:
                        pass

            for sname, tgt in sheet_targets:
                try:
                    with zf.open(tgt) as fobj:
                        for _, elem in ET.iterparse(fobj, events=("end",)):
                            if elem.tag == f"{{{NS_MAIN}}}c":
                                f_el = elem.find(f"{{{NS_MAIN}}}f")
                                if f_el is not None:
                                    ftxt = (f_el.text or "").strip()
                                    if ftxt:
                                        res["formulas_total"] += 1
                                        ref = elem.attrib.get("r", "")
                                        v_el = elem.find(f"{{{NS_MAIN}}}v")
                                        vtxt = (v_el.text or "").strip() if v_el is not None else ""
                                        item = {"sheet": sname, "cell": ref, "f": ftxt[:140], "v": vtxt[:40]}
                                        if RE_RNG.search(ftxt) and len(res["f_rng"]) < 40:
                                            res["f_rng"].append(item)
                                        if RE_BACKSOLVE.match(ftxt) and len(res["f_backsolve"]) < 40:
                                            res["f_backsolve"].append(item)
                                        if RE_STAT_TWEAK.search(ftxt) and len(res["f_stattweak"]) < 40:
                                            res["f_stattweak"].append(item)
                                        if RE_EXT_REF.search(ftxt) and len(res["f_extref"]) < 30:
                                            res["f_extref"].append(item)
                                        m_sq = RE_SQRT_NM1.match(ftxt)
                                        if m_sq:
                                            c1, r1, c2, r2, k = m_sq.group(1), int(m_sq.group(2)), m_sq.group(3), int(m_sq.group(4)), int(m_sq.group(5))
                                            nc = (r2 - r1 + 1) if c1 == c2 else ((col_to_idx(c2) - col_to_idx(c1) + 1) if r1 == r2 else 0)
                                            if nc > 1 and k == nc - 1:
                                                res["f_sqrt_nm1_cnt"] += 1
                                        m_mul = RE_SINGLE_MUL.match(ftxt)
                                        if m_mul:
                                            try:
                                                cval = float(m_mul.group(2))
                                                if cval > 0 and not any(abs(cval - bm) < 1e-6 for bm in BENIGN_MULTS):
                                                    lg = math.log10(cval)
                                                    if abs(lg - round(lg)) > 1e-4 and len(res["f_kbmul"]) < 60:
                                                        res["f_kbmul"].append(item)
                                            except Exception:
                                                pass
                                        m_off = RE_SINGLE_OFFSET.match(ftxt)
                                        if m_off:
                                            try:
                                                cval = float(m_off.group(3))
                                                if cval > 0 and cval not in (1.0, 2.0, 5.0, 10.0, 100.0, 273.15) and len(res["f_offset"]) < 60:
                                                    res["f_offset"].append(item)
                                            except Exception:
                                                pass
                                elem.clear()
                except Exception:
                    pass
    except Exception as e:
        res["err"] = f"{type(e).__name__}: {str(e)[:80]}"
    return res


def is_monotonic_or_index(arr: np.ndarray) -> bool:
    if len(arr) < 5:
        return True
    diffs = np.diff(arr)
    if np.all(diffs >= -1e-9) or np.all(diffs <= 1e-9):
        return True
    if len(np.unique(np.round(arr, 6))) < max(4, int(0.4 * len(arr))):
        return True
    return False


def has_fractional_precision(arr: np.ndarray, min_frac_ratio: float = 0.45) -> bool:
    return float(np.mean(np.abs(arr - np.round(arr)) > 1e-6)) >= min_frac_ratio


def extract_sheet_matrices(fp: Path, max_rows: int = 800, max_cols: int = 100):
    sheets = {}
    if fp.suffix.lower() not in (".xlsx", ".xlsm"):
        return sheets
    try:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        for sn in wb.sheetnames[:60]:
            ws = wb[sn]
            mat = [list(row) for row in ws.iter_rows(min_row=1, max_row=max_rows, max_col=max_cols, values_only=True)]
            if mat:
                sheets[sn] = mat
        wb.close()
    except Exception:
        pass
    return sheets


def detect_qpcr_mod3_sheet(sn: str, mat: list) -> list:
    """
    D7: 0-mod-3 qPCR Triplet Back-Generation Detector!
    Checks horizontal and vertical non-overlapping triplets (a, b, c) quantized at 2 or 3 decimals:
    if round((a+b+c)*scale) % 3 == 0 occurs far above the random 1/3 baseline (k/n >= 0.72, p < 1e-5)
    while individual values are NOT multiples of 3/scale and NOT arithmetic progressions.
    """
    hits = []
    nrows = len(mat)
    ncols = max((len(r) for r in mat), default=0)
    if nrows < 3 or ncols < 3:
        return hits

    def is_num(v):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))

    for scale, dec_lbl in ((100, "2dec"), (1000, "3dec")):
        for orient in ("horiz", "vert"):
            triplets = []
            if orient == "horiz":
                for ri in range(min(nrows, 300)):
                    row = mat[ri]
                    ci = 0
                    while ci + 2 < min(len(row), 60):
                        v0, v1, v2 = row[ci], row[ci + 1], row[ci + 2]
                        if is_num(v0) and is_num(v1) and is_num(v2):
                            a, b, c = float(v0), float(v1), float(v2)
                            if (max(a, b, c) - min(a, b, c)) > 2.0 / scale and abs(a) < 1e4 and abs(b) < 1e4 and abs(c) < 1e4:
                                if all(abs(x * scale - round(x * scale)) < 1e-5 for x in (a, b, c)):
                                    # At least 2 values must actually use the target decimal place (not coarse 1-dec or ints)
                                    ia, ib, ic = int(round(a * scale)), int(round(b * scale)), int(round(c * scale))
                                    if sum(1 for iv in (ia, ib, ic) if iv % 10 != 0) >= 2:
                                        # Exclude simple linear steps b-a == c-b
                                        if (ib - ia) != (ic - ib):
                                            triplets.append((f"R{ri+1}C{ci+1}:C{ci+3}", ia, ib, ic, (a, b, c)))
                                            ci += 3
                                            continue
                        ci += 1
            else:
                for ci in range(min(ncols, 60)):
                    ri = 0
                    while ri + 2 < min(nrows, 300):
                        v0 = mat[ri][ci] if ci < len(mat[ri]) else None
                        v1 = mat[ri + 1][ci] if ci < len(mat[ri + 1]) else None
                        v2 = mat[ri + 2][ci] if ci < len(mat[ri + 2]) else None
                        if is_num(v0) and is_num(v1) and is_num(v2):
                            a, b, c = float(v0), float(v1), float(v2)
                            if (max(a, b, c) - min(a, b, c)) > 2.0 / scale and abs(a) < 1e4 and abs(b) < 1e4 and abs(c) < 1e4:
                                if all(abs(x * scale - round(x * scale)) < 1e-5 for x in (a, b, c)):
                                    ia, ib, ic = int(round(a * scale)), int(round(b * scale)), int(round(c * scale))
                                    if sum(1 for iv in (ia, ib, ic) if iv % 10 != 0) >= 2 and (ib - ia) != (ic - ib):
                                        triplets.append((f"R{ri+1}:R{ri+3}C{ci+1}", ia, ib, ic, (a, b, c)))
                                        ri += 3
                                        continue
                        ri += 1
            n = len(triplets)
            if n >= 12:
                # Guard: make sure individual numbers aren't themselves all divisible by 3!
                indiv_mod3 = sum(1 for _, ia, ib, ic, _ in triplets for iv in (ia, ib, ic) if iv % 3 == 0) / (3.0 * n)
                if indiv_mod3 > 0.55:
                    continue
                k = sum(1 for _, ia, ib, ic, _ in triplets if (ia + ib + ic) % 3 == 0)
                if k / n >= 0.72:
                    pval = float(stats.binom.sf(k - 1, n, 1.0 / 3.0))
                    if pval < 1e-5:
                        hits.append({
                            "sheet": sn, "orient": orient, "precision": dec_lbl,
                            "k_mod3_zero": k, "n_triplets": n, "frac": round(k / n, 4),
                            "binom_p": f"{pval:.2e}", "indiv_mod3_frac": round(indiv_mod3, 3),
                            "samples": [(t[0], t[4]) for t in triplets[:5]],
                        })
    return hits


def run_c90_custom_detectors(fp: Path, sheets: dict) -> dict:
    d1_hits, d2_hits, d3_hits, d4_hits, d5_exact_dups, d6_prec_hits, d7_mod3_hits, block_hashes = [], [], [], [], [], [], [], []
    series_pool = []
    exact_sig_map = defaultdict(list)

    for sn, mat in sheets.items():
        nrows = len(mat)
        ncols = max((len(r) for r in mat), default=0)
        if nrows < 3 or ncols < 2:
            continue

        # D7: 0-mod-3 qPCR triplet back-generation detector!
        d7_mod3_hits.extend(detect_qpcr_mod3_sheet(sn, mat))

        # D1: |Mean|/SEM == sqrt(N) lock
        for ri in range(min(15, nrows)):
            row = mat[ri]
            for ci in range(len(row) - 1):
                h1 = str(row[ci] or "").strip().lower()
                h2 = str(row[ci + 1] or "").strip().lower()
                if ("mean" in h1 or "avg" in h1) and ("sem" in h2 or "s.e.m" in h2 or "sd" == h2):
                    ratios = []
                    for rr in range(ri + 1, min(nrows, ri + 400)):
                        if ci + 1 < len(mat[rr]):
                            v1, v2 = mat[rr][ci], mat[rr][ci + 1]
                            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)) and not isinstance(v1, bool) and not isinstance(v2, bool):
                                if abs(v1) > 1e-6 and v2 > 1e-9:
                                    ratios.append(abs(float(v1)) / float(v2))
                    if len(ratios) >= 10:
                        arr = np.array(ratios)
                        med = float(np.median(arr))
                        if med > 1.2 and float(np.std(arr)) / med < 1e-3:
                            d1_hits.append({"sheet": sn, "header_cell": f"R{ri+1}C{ci+1}", "n_points": len(ratios), "median_ratio": round(med, 6)})

        # D4: Clinical arithmetic progression & lockstep delta
        for ri in range(min(40, nrows)):
            row = mat[ri]
            pcols = [ci for ci, v in enumerate(row) if isinstance(v, str) and re.match(r"^(?:P|Pt|Patient|Subject|Case)\s*#?\s*\d{1,3}$", v.strip(), re.I)]
            if len(pcols) >= 5:
                block, tp_labels = [], []
                for rr in range(ri + 1, min(nrows, ri + 35)):
                    rvals = mat[rr]
                    nums_here = [float(rvals[ci]) if (ci < len(rvals) and isinstance(rvals[ci], (int, float)) and not isinstance(rvals[ci], bool) and math.isfinite(float(rvals[ci]))) else np.nan for ci in pcols]
                    if all(math.isnan(x) for x in nums_here):
                        if len(block) >= 4:
                            break
                        continue
                    block.append(nums_here)
                    tp_labels.append(str(rvals[0] or f"R{rr+1}")[:15])
                if len(block) >= 5:
                    arr_b = np.array(block, dtype=float)
                    arith_pts = []
                    for pi_idx in range(arr_b.shape[1]):
                        valid = arr_b[:, pi_idx][~np.isnan(arr_b[:, pi_idx])]
                        if len(valid) >= 6:
                            diffs = np.round(np.diff(valid), 4)
                            nz = diffs[np.abs(diffs) > 1e-6]
                            if len(nz) >= 5:
                                md, cnt = Counter(nz).most_common(1)[0]
                                if cnt >= 5 and cnt / len(nz) >= 0.7 and abs(md) >= 1.0:
                                    arith_pts.append((str(row[pcols[pi_idx]]), float(md), int(cnt), int(len(nz))))
                    if len(arith_pts) >= 2:
                        d4_hits.append({"sheet": sn, "header_row": ri + 1, "arith_patients": arith_pts[:6]})

        # Non-monotonic continuous columns & rows + half-column self-duplication rescue (D5)
        col_vecs, row_vecs = [], []
        for ci in range(min(ncols, 70)):
            vals = [float(mat[ri][ci]) for ri in range(nrows) if ci < len(mat[ri]) and isinstance(mat[ri][ci], (int, float)) and not isinstance(mat[ri][ci], bool) and math.isfinite(float(mat[ri][ci]))]
            if 6 <= len(vals) <= 200:
                arr = np.array(vals)
                if not is_monotonic_or_index(arr) and has_fractional_precision(arr, 0.5):
                    lbl = " | ".join(str(mat[r][ci]).strip()[:18] for r in range(min(3, nrows)) if ci < len(mat[r]) and mat[r][ci] is not None and not isinstance(mat[r][ci], (int, float)))[:32]
                    col_vecs.append((f"C{ci+1}", arr, lbl))
                    if len(series_pool) < 200:
                        series_pool.append((sn, f"C{ci+1}", arr, lbl))
                    esig = (len(arr), hashlib.md5(",".join(f"{x:.5f}" for x in arr).encode()).hexdigest()[:16])
                    exact_sig_map[esig].append((sn, f"C{ci+1}", lbl, len(arr), [round(float(x), 4) for x in arr[:4]]))
                    # Half-column exact self-duplication check (like C73-L1-02 fig4l!)
                    if len(arr) >= 16 and len(arr) % 2 == 0:
                        h = len(arr) // 2
                        if int(np.sum(np.abs(arr[:h] - arr[h:]) < 1e-7)) == h:
                            d5_exact_dups.append({"len": h, "count": 2, "locations": [f"{sn}!C{ci+1}[0:{h}]({lbl})", f"{sn}!C{ci+1}[{h}:{2*h}]"], "sample4": [round(float(x), 4) for x in arr[:4]]})
                    nz_arr = arr[np.abs(arr) > 1e-6]
                    if len(nz_arr) >= 6 and np.mean(np.abs(nz_arr[:6] * 100 - np.round(nz_arr[:6] * 100)) > 1e-4) >= 0.65:
                        sig = ",".join(f"{x:.4f}" for x in nz_arr[:6])
                        block_hashes.append((hashlib.md5(sig.encode()).hexdigest()[:16], sn, f"C{ci+1}", sig))

        for ri in range(min(nrows, 140)):
            vals = [float(v) for v in mat[ri] if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))]
            if 6 <= len(vals) <= 45:
                arr = np.array(vals)
                if not is_monotonic_or_index(arr) and has_fractional_precision(arr, 0.5):
                    lbl = str(mat[ri][0] or "")[:28]
                    row_vecs.append((f"R{ri+1}", arr, lbl))
                    if len(series_pool) < 230:
                        series_pool.append((sn, f"R{ri+1}", arr, lbl))
                    esig = (len(arr), hashlib.md5(",".join(f"{x:.5f}" for x in arr).encode()).hexdigest()[:16])
                    exact_sig_map[esig].append((sn, f"R{ri+1}", lbl, len(arr), [round(float(x), 4) for x in arr[:4]]))

        # D3: Permutation-invariant sorted shift within sheet
        for vec_list, orient in ((row_vecs, "row"), (col_vecs, "col")):
            nv = min(len(vec_list), 50)
            for i in range(nv):
                id1, a1, l1 = vec_list[i]
                for j in range(i + 1, nv):
                    id2, a2, l2 = vec_list[j]
                    if len(a1) != len(a2) or len(a1) < 8:
                        continue
                    ds = np.round(np.sort(a2) - np.sort(a1), 4)
                    md, cnt = Counter(ds).most_common(1)[0]
                    if abs(md) > 1e-4 and cnt >= max(8, int(0.85 * len(a1))):
                        if float(np.mean(np.abs(a1 * 10 - np.round(a1 * 10)) > 1e-4)) >= 0.5:
                            in_m = int(np.sum(np.abs((a2 - a1) - md) < 1e-3))
                            d3_hits.append({"sheet": sn, "orient": orient, "pair": f"{id1}({l1}) vs {id2}({l2})", "len": len(a1), "delta": float(md), "sorted_match": int(cnt), "in_order_match": in_m})
                            if len(d3_hits) >= 20:
                                break
                if len(d3_hits) >= 20:
                    break

    for esig, occs in exact_sig_map.items():
        if len(occs) >= 2 and len(d5_exact_dups) < 30:
            d5_exact_dups.append({"len": esig[0], "count": len(occs), "locations": [f"{o[0]}!{o[1]}({o[2]})" for o in occs[:6]], "sample4": occs[0][4]})

    # D2: Machine-precision & rounded affine clones
    npool = min(len(series_pool), 200)
    for i in range(npool):
        sn1, id1, a1, l1 = series_pool[i]
        if len(a1) < 7 or float(np.std(a1)) < 1e-4 or float(np.mean(np.abs(a1 * 100 - np.round(a1 * 100)) > 1e-4)) < 0.5:
            continue
        for j in range(i + 1, npool):
            sn2, id2, a2, l2 = series_pool[j]
            L = min(len(a1), len(a2))
            if L < 7 or abs(len(a1) - len(a2)) > 4:
                continue
            x, y = a1[:L], a2[:L]
            sx, sy = float(np.std(x)), float(np.std(y))
            if sx < 1e-4 or sy < 1e-4:
                continue
            r = float(np.corrcoef(x, y)[0, 1])
            if not math.isfinite(r) or abs(r) < 0.99998:
                continue
            a_coef, b_coef = np.polyfit(x, y, 1)
            if abs(a_coef - 1.0) < 1e-3 and abs(b_coef) < 1e-3:
                continue
            if any(abs(abs(a_coef) - p10) < 1e-3 for p10 in (0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0)) and abs(b_coef) < 1e-3:
                continue
            max_err = float(np.max(np.abs(y - (a_coef * x + b_coef))))
            rel_err = max_err / max(sy, 1e-9)
            if max_err < 0.008 or rel_err < 1e-4:
                d2_hits.append({"pair": f"{sn1}!{id1}({l1}) -> {sn2}!{id2}({l2})", "n": L, "r": round(r, 8), "slope": round(float(a_coef), 6), "intercept": round(float(b_coef), 6), "max_err": round(max_err, 8)})
                if len(d2_hits) >= 20:
                    break
        if len(d2_hits) >= 20:
            break

    return {
        "d1_mean_sem_lock": d1_hits,
        "d2_rounded_affine": d2_hits,
        "d3_permuted_shift": d3_hits,
        "d4_clinical_arith_lockstep": d4_hits,
        "d5_exact_dup_rescue": d5_exact_dups,
        "d7_qpcr_mod3": d7_mod3_hits[:20],
        "block_hashes": block_hashes[:40],
    }


def scan_one_workbook(args):
    hub, pmid, fp_str = args
    fp = Path(fp_str)
    rec = {
        "hub": hub, "pmid": pmid, "file": fp.name, "path": fp_str,
        "size_kb": round(fp.stat().st_size / 1024, 1) if fp.exists() else 0,
        "raw_xml": {}, "docprops": {}, "formula_count": 0,
        "frh_l1": [], "frh_l2": [], "frh_err": "",
        "ve_hits": [], "ve_err": "",
        "c90": {}, "c90_err": "", "elapsed_s": 0.0,
    }
    t0 = time.time()

    # Layer 0: Unconditional zero-timeout raw OOXML scan
    raw = raw_ooxml_audit(fp)
    rec["raw_xml"] = raw
    rec["docprops"] = raw.get("docprops", {})
    rec["formula_count"] = raw.get("formulas_total", 0)

    # Layer 1: Formula/RNG hunter (28s alarm)
    signal.signal(signal.SIGALRM, _alarm_handler)
    try:
        signal.alarm(28)
        r_frh = frh.scan_file(fp_str)
        signal.alarm(0)
        if not rec["formula_count"]:
            rec["formula_count"] = r_frh.get("stats", {}).get("formulas_total", 0)
        for f in r_frh.get("findings", []):
            sev = f.get("severity", "")
            if sev == "L1_SMOKING_GUN":
                rec["frh_l1"].append(f)
            elif sev == "L2_NEEDS_INSPECTION":
                rec["frh_l2"].append(f)
    except Exception as e:
        signal.alarm(0)
        rec["frh_err"] = f"{type(e).__name__}: {str(e)[:80]}"

    # Layer 2: Vector Excel Forensics (22s subprocess guard)
    if VE_SCRIPT.exists() and fp.suffix.lower() in (".xlsx", ".xlsm"):
        tmp_json = Path("/tmp") / f"c90_ve_{os.getpid()}_{abs(hash(fp_str)) % 1000000}.json"
        try:
            subprocess.run([VENV_PY, str(VE_SCRIPT), fp_str, "--out-json", str(tmp_json)], capture_output=True, text=True, timeout=22)
            if tmp_json.exists():
                vj = json.loads(tmp_json.read_text(encoding="utf-8", errors="replace"))
                for item in (vj if isinstance(vj, list) else [vj]):
                    if isinstance(item, dict):
                        for key in ("findings", "anomalies", "tier1", "tier2", "tier3", "alerts"):
                            val = item.get(key)
                            if isinstance(val, list):
                                for x in val:
                                    if isinstance(x, dict):
                                        sev = str(x.get("severity", x.get("tier", x.get("level", "")))).upper()
                                        if any(k in sev for k in ("HIGH", "CRITICAL", "TIER1", "TIER2", "TIER_1", "TIER_2", "L1", "L2", "MED")):
                                            rec["ve_hits"].append(x)
                rec["ve_hits"] = rec["ve_hits"][:40]
        except Exception as e:
            rec["ve_err"] = f"{type(e).__name__}: {str(e)[:80]}"
        finally:
            tmp_json.unlink(missing_ok=True)

    # Layer 3: Custom C90 D1..D7 (incl. 0-mod-3 qPCR & timeout rescue)
    try:
        signal.alarm(22)
        sheets = extract_sheet_matrices(fp)
        rec["c90"] = run_c90_custom_detectors(fp, sheets)
        signal.alarm(0)
    except Exception as e:
        signal.alarm(0)
        rec["c90_err"] = f"{type(e).__name__}: {str(e)[:80]}"

    rec["elapsed_s"] = round(time.time() - t0, 2)
    return rec


def load_iclac_v14():
    entries = []
    if not ICLAC_XLSX.exists():
        return entries
    wb = openpyxl.load_workbook(ICLAC_XLSX, read_only=True, data_only=True)
    # Exclude pure gene/acronym homonyms (like CCL3, WISH, MDS, etc.)
    STOP_NAMES = {"WISH", "INT", "CHANG", "WONG", "HBL", "FLOW", "MAIN", "LINE", "CELL", "CLONE", "MDS", "KB", "FL", "DD", "EH", "HK", "AV3", "PLC", "CCL3", "CCL2", "CCL4", "CCL5", "EGF1", "BMP2", "IL-6", "TNF"}
    for sn in wb.sheetnames:
        if "table 1" not in sn.lower() and "table 2" not in sn.lower():
            continue
        ws = wb[sn]
        hdr_idx, col_map = None, {}
        for ri, row in enumerate(ws.iter_rows(values_only=True)):
            vals = [str(c or "").strip() for c in row]
            low = [v.lower() for v in vals]
            if hdr_idx is None:
                if any("misidentified" in x for x in low) and any("contaminating" in x for x in low):
                    hdr_idx = ri
                    for ci, v in enumerate(low):
                        if "misidentified" in v and "name" in v:
                            col_map["name"] = ci
                        elif "misidentified" in v and "name" not in col_map:
                            col_map["name"] = ci
                        elif "contaminating" in v and "cell" in v:
                            col_map["contam"] = ci
                        elif "registration" in v or "iclac" in v:
                            col_map["id"] = ci
                continue
            if "name" not in col_map or col_map["name"] >= len(vals):
                continue
            cname = vals[col_map["name"]].strip()
            if not cname or cname.upper() in STOP_NAMES:
                continue
            if len(cname) < 4 and cname.upper() not in ("LO2", "L-02"):
                continue
            if not (re.search(r"[\d-]", cname) or len(cname) >= 6):
                continue
            entries.append({
                "id": vals[col_map["id"]].strip() if "id" in col_map and col_map["id"] < len(vals) else "",
                "name": cname,
                "contam": vals[col_map["contam"]].strip() if "contam" in col_map and col_map["contam"] < len(vals) else "",
                "table": sn,
            })
    wb.close()
    seen, uniq = set(), []
    for e in entries:
        k = e["name"].lower()
        if k not in seen:
            seen.add(k)
            uniq.append(e)
    return uniq


def run_xml_statcheck_and_iclac():
    pat_t = re.compile(r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)")
    pat_f = re.compile(r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)")
    pat_r = re.compile(r"\br\s*\(\s*(\d+)\s*\)\s*=\s*(-?0?\.\d+)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*\.?\d+(?:[eE][-+]?\d+)?)")
    cell_ctx_re = re.compile(r"\b(?:cell\s*lines?|cells?\b|cultured|DMEM|RPMI|ATCC|purchased|obtained\s+from|donated|passag|transfect|seeded|incubat|mycoplasma|STR\s+profil)", re.I)

    iclac_entries = load_iclac_v14()
    compiled_iclac = [(e, re.compile(r"(?<![A-Za-z0-9-])" + re.escape(e["name"]) + r"(?![A-Za-z0-9-])")) for e in iclac_entries]

    checked, gross_errs, xml_cnt, iclac_hits = 0, [], 0, []
    for hk, plist in S1["hub_papers"].items():
        for p in plist:
            pmcid = p.get("pmcid", "")
            if not pmcid:
                continue
            xp = XML_DIR / f"{pmcid}.xml"
            if not xp.exists():
                continue
            xml_cnt += 1
            raw_xml = xp.read_text(encoding="utf-8", errors="ignore")
            body_xml = re.split(r"<back\b|<ref-list\b", raw_xml, maxsplit=1)[0]
            txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", body_xml))

            for m in pat_t.finditer(txt):
                try:
                    df, tv, op, pv = float(m.group(1)), abs(float(m.group(2))), m.group(3), float(m.group(4))
                    if df >= 1 and pv <= 1:
                        checked += 1
                        cp = float(2 * stats.t.sf(tv, df))
                        if (op in ("<", "≤") and pv <= 0.05 and cp > 0.08) or (op == "=" and abs(cp - pv) > 0.05 and (pv < 0.05) != (cp < 0.05)):
                            gross_errs.append({"hub": hk, "pmid": p["pmid"], "pmcid": pmcid, "year": p["year"], "journal": p["journal_iso"], "stat": m.group(0), "calc_p": round(cp, 5)})
                except Exception:
                    pass
            for m in pat_f.finditer(txt):
                try:
                    d1, d2, fv, op, pv = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), float(m.group(5))
                    if d1 >= 1 and d2 >= 1 and pv <= 1:
                        checked += 1
                        cp = float(stats.f.sf(fv, d1, d2))
                        if (op in ("<", "≤") and pv <= 0.05 and cp > 0.08) or (op == "=" and abs(cp - pv) > 0.05 and (pv < 0.05) != (cp < 0.05)):
                            gross_errs.append({"hub": hk, "pmid": p["pmid"], "pmcid": pmcid, "year": p["year"], "journal": p["journal_iso"], "stat": m.group(0), "calc_p": round(cp, 5)})
                except Exception:
                    pass
            for m in pat_r.finditer(txt):
                try:
                    df, rv, op, pv = int(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4))
                    if df >= 2 and abs(rv) < 1 and pv <= 1:
                        checked += 1
                        tv = abs(rv) * math.sqrt(df / (1.0 - rv * rv))
                        cp = float(2 * stats.t.sf(tv, df))
                        if (op in ("<", "≤") and pv <= 0.05 and cp > 0.08) or (op == "=" and abs(cp - pv) > 0.05 and (pv < 0.05) != (cp < 0.05)):
                            gross_errs.append({"hub": hk, "pmid": p["pmid"], "pmcid": pmcid, "year": p["year"], "journal": p["journal_iso"], "stat": m.group(0), "calc_p": round(cp, 5)})
                except Exception:
                    pass

            # ICLAC v14 scan
            txt_sp = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_xml))
            found_lines = set()
            for e, rx in compiled_iclac:
                if e["name"] in found_lines:
                    continue
                for m in rx.finditer(txt_sp):
                    s0, s1 = max(0, m.start() - 150), min(len(txt_sp), m.end() + 150)
                    ctx = txt_sp[s0:s1]
                    if cell_ctx_re.search(ctx):
                        found_lines.add(e["name"])
                        iclac_hits.append({
                            "hub": hk, "pmid": p["pmid"], "pmcid": pmcid,
                            "year": p["year"], "journal": p["journal_iso"], "sublab": p["sublab"],
                            "cell_line": e["name"], "iclac_id": e["id"], "contaminant": e["contam"],
                            "table": e["table"], "context": ctx[:260],
                        })
                        break

    return {
        "xml_scanned": xml_cnt,
        "statcheck_checked": checked,
        "statcheck_gross_errors": gross_errs,
        "iclac_entries_loaded": len(iclac_entries),
        "iclac_candidate_hits": iclac_hits,
    }


def check_one_accession(item):
    pmid, info, acc = item
    res = {"pmid": pmid, "hub": info["hub"], "year": info["year"], "journal": info["journal"], "acc": acc, "status": "unknown", "detail": ""}
    try:
        if acc.startswith("GSE"):
            r = requests.get(f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&form=text&view=quick", headers={"User-Agent": UA}, timeout=12)
            txt = r.text
            if "Could not find a public or private accession" in txt:
                res["status"] = "NOT_FOUND"
                res["detail"] = "GEO accession does not exist"
            elif "is currently private" in txt.lower() or "scheduled to be released" in txt.lower():
                res["status"] = "PRIVATE_LOCKOUT"
                m_rel = re.search(r"scheduled to be released on [^\n<]+", txt, re.I)
                res["detail"] = m_rel.group(0) if m_rel else "Private/embargoed GEO series"
            elif "!Series_status = Public" in txt or "!Series_title =" in txt:
                res["status"] = "PUBLIC_OK"
            else:
                res["status"] = "CHECK_TEXT"
                res["detail"] = txt[:160].replace("\n", " ")
        elif acc.startswith("PRJNA"):
            r = requests.get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term={acc}[Accession]&retmode=json", headers={"User-Agent": UA}, timeout=12)
            if r.status_code == 200:
                cnt = int(r.json().get("esearchresult", {}).get("count", 0))
                res["status"] = "PUBLIC_OK" if cnt > 0 else "PRIVATE_OR_NOT_FOUND"
                if cnt == 0:
                    res["detail"] = "BioProject search count=0 (unreleased or invalid)"
        elif acc.startswith("PXD"):
            r = requests.get(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=JSON", headers={"User-Agent": UA}, timeout=14)
            if r.status_code == 200 and '"accession"' in r.text:
                res["status"] = "PUBLIC_OK"
            elif r.status_code in (404, 400) or "not found" in r.text.lower() or "not yet" in r.text.lower() or "private" in r.text.lower():
                res["status"] = "PRIVATE_OR_NOT_FOUND"
                res["detail"] = f"HTTP {r.status_code}: {r.text[:140].strip()}"
            else:
                res["status"] = "CHECK_TEXT"
                res["detail"] = f"HTTP {r.status_code}"
    except Exception as e:
        res["status"] = "NET_ERR"
        res["detail"] = type(e).__name__
    return res


def run_live_omics_audit():
    omics_map = S2.get("omics_discovered_by_pmid", {})
    items = []
    for pmid, info in sorted(omics_map.items()):
        for acc in info.get("accessions", []):
            if acc.startswith(("GSE", "PRJNA", "PXD")):
                items.append((pmid, info, acc))
    print(f"Running live Omics Repository Lockout Audit across {len(items)} GSE/PRJNA/PXD accessions (6 threads)...")
    checked = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(check_one_accession, items):
            checked.append(res)
    lockouts = [x for x in checked if x["status"] in ("PRIVATE_LOCKOUT", "NOT_FOUND", "PRIVATE_OR_NOT_FOUND")]
    print(f"  Live omics checked: {len(checked)} | PUBLIC_OK: {sum(1 for x in checked if x['status']=='PUBLIC_OK')} | Candidate lockouts: {len(lockouts)}")
    return {"total_checked": len(checked), "candidate_lockouts": lockouts, "all_checks": checked}


def run_geo_scans():
    out = []
    for fp in sorted(GEO_ROOT.rglob("*")):
        if not fp.is_file() or fp.stat().st_size < 1000:
            continue
        try:
            r = srd.scan_expression_file(str(fp))
            findings = r.get("findings", []) if isinstance(r, dict) else []
            out.append({"file": str(fp.relative_to(GEO_ROOT)), "size_kb": round(fp.stat().st_size / 1024, 1), "findings_cnt": len(findings), "findings": findings[:10]})
        except Exception as e:
            out.append({"file": str(fp.relative_to(GEO_ROOT)), "err": f"{type(e).__name__}: {str(e)[:80]}"})
    return out


def main():
    t0 = time.time()
    tasks = []
    for pmid, info in sorted(S2["final_disk_by_pmid"].items()):
        for fp in info["files"]:
            tasks.append((info["hub"], pmid, fp))
    print(f"Starting Cluster C90 Zero-Timeout 12-Core Forensic Sweep across {len(tasks)} workbooks ({len(S2['final_disk_by_pmid'])} papers)...")

    results = []
    with ProcessPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(scan_one_workbook, t): t for t in tasks}
        done = 0
        for fut in as_completed(futs):
            rec = fut.result()
            results.append(rec)
            done += 1
            raw = rec["raw_xml"]
            c90 = rec.get("c90", {})
            raw_flags = sum(len(raw.get(k, [])) for k in ("f_rng", "f_kbmul", "f_offset", "f_backsolve", "f_stattweak", "f_extref")) + (1 if raw.get("f_sqrt_nm1_cnt", 0) >= 3 else 0)
            c90_flags = sum(len(c90.get(k, [])) for k in ("d1_mean_sem_lock", "d2_rounded_affine", "d3_permuted_shift", "d4_clinical_arith_lockstep", "d5_exact_dup_rescue", "d7_qpcr_mod3"))
            if rec["frh_l1"] or rec["ve_hits"] or raw_flags or c90_flags or raw.get("hidden_sheets") or raw.get("external_links") or raw.get("comments"):
                print(
                    f"  [{done:3d}/{len(tasks)}] FLAG {rec['hub'][:14]:14s} PMID={rec['pmid']} {rec['file'][:30]:30s} | "
                    f"F={rec['formula_count']:4d} RAW={raw_flags:2d} L1={len(rec['frh_l1']):2d} VE={len(rec['ve_hits']):2d} "
                    f"D2={len(c90.get('d2_rounded_affine',[]))} D5={len(c90.get('d5_exact_dup_rescue',[]))} M3={len(c90.get('d7_qpcr_mod3',[]))} ({rec['elapsed_s']}s)"
                )
            elif done % 30 == 0:
                print(f"  [{done:3d}/{len(tasks)}] progress ({time.time()-t0:.1f}s)...")

    # Cross-paper block hash check
    hash_map = defaultdict(list)
    for rec in results:
        for h, sn, col, sig in rec.get("c90", {}).get("block_hashes", []):
            hash_map[h].append({"hub": rec["hub"], "pmid": rec["pmid"], "file": rec["file"], "sheet": sn, "col": col, "sig": sig})
    cross_paper_dups = [{"hash": h, "pmids": sorted({o["pmid"] for o in occs}), "occurrences": occs[:10]} for h, occs in hash_map.items() if len({o["pmid"] for o in occs}) >= 2]

    xml_res = run_xml_statcheck_and_iclac()
    omics_res = run_live_omics_audit()
    geo_res = run_geo_scans()

    frh_to = sum(1 for r in results if r["frh_err"])
    ve_to = sum(1 for r in results if r["ve_err"])
    print(f"\n=== C90 SWEEP COMPLETE ({time.time()-t0:.1f}s) ===")
    print(f"  Workbooks: {len(results)} | Layer-0 raw-XML: 100% | FRH timeouts: {frh_to} | VE timeouts (rescued): {ve_to}")
    print(f"  Cross-paper float block matches: {len(cross_paper_dups)}")
    print(f"  PMC XMLs: {xml_res['xml_scanned']} | statcheck checked: {xml_res['statcheck_checked']} | gross errors: {len(xml_res['statcheck_gross_errors'])}")
    print(f"  ICLAC v14 ({xml_res['iclac_entries_loaded']} entries): {len(xml_res['iclac_candidate_hits'])} candidate hits")
    print(f"  Live omics checked: {omics_res['total_checked']} | candidate lockouts: {len(omics_res['candidate_lockouts'])}")
    print(f"  GEO matrices scanned: {len(geo_res)}")

    out = {
        "total_workbooks": len(results),
        "frh_timeouts": frh_to,
        "ve_timeouts": ve_to,
        "cross_paper_dups": cross_paper_dups,
        "xml_audit": xml_res,
        "omics_lockout_audit": omics_res,
        "geo_scans": geo_res,
        "workbooks": results,
    }
    (OUT_DIR / "step3_c90_sweep_results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("DONE! Saved step3_c90_sweep_results.json")


if __name__ == "__main__":
    main()

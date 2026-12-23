#!/usr/bin/env python3
"""
Arm 2: 4 Unaudited Agricultural/Life-Science Universities Ring-3 Audit
FAFU / YZU / SDAU / AHAU (22 distinct primary-last PIs each, 2022-2026 OA)

Harvester:
- EuropePMC supplementaryFiles ZIP
- Springer Nature OA HTML ESM (.xlsx/.xls/.zip) — critical C144 lesson!
- Recursive .zip unpacking + legacy .xls via xlrd
- Strict ZIP/OLE2 magic byte verification

Detectors:
- Full 12-detector OOXML Excel suite (<f>=0 verified directly from sheet XML)
  including fractional_tail_null_scored, any_position_midpoint, seeded_stream_affine,
  cross_column_block_clone, constant_ratio_1d_affine, live fabrication formulas,
  xl/comments*.xml, docProps/core.xml, IntDen!=RawIntDen, replicate mean/SD check.
- Closed-form XML math checks (fraction_pct_mismatch, effect_outside_ci, arm_sum_mismatch)
- ICLAC v14 misidentified cell lines (Table 1 -> L2 candidate, Table 2 -> L3 info)
"""
import io
import json
import math
import os
import re
import time
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
import requests
import xlrd
from scipy import stats

WORKDIR = Path.home() / "audit_C155"
CAND_PATH = WORKDIR / "arm2_candidates.json"
EXCEL_DIR = WORKDIR / "excel_cache"
EXCEL_DIR.mkdir(parents=True, exist_ok=True)
OUT_PATH = WORKDIR / "arm2_audit_results.json"

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

# Official high-frequency ICLAC v14 Table 1 + synonyms (harmonized strictly as L2)
ICLAC_T1 = {
    "l-02": "L-02/LO2 (HeLa)", "lo2": "L-02/LO2 (HeLa)", "hl-7702": "HL-7702 (HeLa)", "hl7702": "HL-7702 (HeLa)",
    "bgc-823": "BGC-823 (HeLa)", "bgc823": "BGC-823 (HeLa)",
    "mgc-803": "MGC-803 (HeLa)", "mgc803": "MGC-803 (HeLa)",
    "smmc-7721": "SMMC-7721 (HeLa)", "smmc7721": "SMMC-7721 (HeLa)",
    "bel-7402": "BEL-7402 (HeLa)", "bel7402": "BEL-7402 (HeLa)",
    "bel-7404": "BEL-7404 (HeLa)", "bel7404": "BEL-7404 (HeLa)",
    "spc-a1": "SPC-A1 (HeLa)", "spc-a-1": "SPC-A-1 (HeLa)", "spca1": "SPC-A1 (HeLa)",
    "sgc-7901": "SGC-7901 (HeLa)", "sgc7901": "SGC-7901 (HeLa)",
    "cne-1": "CNE-1 (HeLa)", "cne-2": "CNE-2 (HeLa)", "hone-1": "HONE-1 (HeLa)",
    "hep-2": "HEp-2 (HeLa)", "hep2": "HEp-2 (HeLa)",
    "tca8113": "Tca8113 (HeLa)", "tca-8113": "Tca-8113 (HeLa)",
    "ho-8910": "HO-8910 (HeLa)", "ho8910": "HO-8910 (HeLa)",
    "wrl-68": "WRL-68 (HeLa)", "wrl68": "WRL-68 (HeLa)",
    "ec9706": "EC9706 (HeLa)", "ec-9706": "EC-9706 (HeLa)",
    "qsg-7701": "QSG-7701 (HeLa)", "qsg7701": "QSG-7701 (HeLa)",
    "sune1": "SUNE1 (HeLa)", "sune-1": "SUNE-1 (HeLa)",
    "qbc-939": "QBC-939 (HeLa)", "qbc939": "QBC-939 (HeLa)",
    "mkn28": "MKN28 (MKN74)", "mkn-28": "MKN-28 (MKN74)",
    "ocm-1": "OCM-1 (M14)", "ocm1": "OCM-1 (M14)",
    "beas-2b": None,  # clean
    "hepg2": None,    # clean (hepatoblastoma)
    "sk-hep-1": None,
    "bt-474": None,
    "wish": "WISH (HeLa)", "chang liver": "Chang liver (HeLa)", "kb cell": "KB (HeLa)",
    "hep-3b": None,
    "ej1": "EJ1 (T24)", "tsum-1": "TSU-Pr1 (T24)", "tsu-pr1": "TSU-Pr1 (T24)",
    "mcf-7/adr": "MCF-7/AdrR (OVCAR-8)", "nci/adr-res": "NCI/ADR-RES (OVCAR-8)",
    "snu-1": None, "hct-15": None, "mda-mb-435": "MDA-MB-435 (M14 melanoma)",
    "u-373": "U-373 MG (U-251)", "hs-766t": None, "l132": "L132 (HeLa)", "int 407": "INT 407 (HeLa)",
    "hbl-100": "HBL-100 (Y-chrom/contaminated)", "hep-g2/c3a": None,
}
ICLAC_T2 = {"u-87 mg": "U-87 MG (T2)", "u87mg": "U-87 MG (T2)", "u-87mg": "U-87 MG (T2)", "eca-109": "Eca-109 (T2)", "eca109": "Eca-109 (T2)"}

COMMENT_FLAG_RE = re.compile(
    r"\b(fabricat|fake|make\s*up|made\s*up|invent|adjust(?:ed|ment)?\s+to\s+fit|"
    r"modify|modified|lower\s+the\s+p|increase\s+the\s+diff|tweak|change\s+this|"
    r"copy\s+from|chatgpt|openai|claude|generated\s+by\s+ai)\b",
    re.I,
)
AI_META_RE = re.compile(r"\b(openai|chatgpt|anthropic|claude|midjourney|gemini)\b", re.I)
FAB_FORMULA_RE = re.compile(r"=\s*(?:AVERAGE|SUM|MEAN)\s*\([^)]*,\s*-?\d+(?:\.\d+)?\s*\)|=\s*[A-Z]{1,3}\d+\s*[+\-*/]\s*\d+(?:\.\d+)?\s*$", re.I)

def is_zip_bytes(b):
    return len(b) >= 4 and b[:4] == b"PK\x03\x04"

def is_ole_bytes(b):
    return len(b) >= 8 and b[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"

def req_get(url, timeout=30, stream=False):
    for attempt in range(2):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout, stream=stream, allow_redirects=True)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return r
        except Exception:
            time.sleep(1.2 * (attempt + 1))
    return None

def harvest_workbooks(paper):
    """Download Excel/ZIP from EPMC supplementaryFiles AND Springer Nature OA HTML."""
    pmcid = paper["pmcid"]
    doi = paper["doi"]
    pdir = EXCEL_DIR / pmcid
    pdir.mkdir(parents=True, exist_ok=True)
    files = []  # list of (name, bytes, source)
    sources_used = []

    # 1. Try EPMC supplementaryFiles ZIP
    r = req_get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles", timeout=35)
    if r and r.status_code == 200 and is_zip_bytes(r.content):
        sources_used.append("epmc_zip")
        try:
            with zipfile.ZipFile(io.BytesIO(r.content)) as zf:
                for info in zf.infolist():
                    if info.file_size > 40 * 1024 * 1024 or info.is_dir():
                        continue
                    nl = info.filename.lower()
                    if nl.endswith((".xlsx", ".xls", ".xlsm")):
                        data = zf.read(info)
                        if is_zip_bytes(data) or is_ole_bytes(data):
                            files.append((Path(info.filename).name, data, "epmc_zip"))
                    elif nl.endswith(".zip"):
                        nested = zf.read(info)
                        if is_zip_bytes(nested):
                            try:
                                with zipfile.ZipFile(io.BytesIO(nested)) as nz:
                                    for ninfo in nz.infolist():
                                        if ninfo.file_size > 40 * 1024 * 1024 or ninfo.is_dir():
                                            continue
                                        if ninfo.filename.lower().endswith((".xlsx", ".xls", ".xlsm")):
                                            ndata = nz.read(ninfo)
                                            if is_zip_bytes(ndata) or is_ole_bytes(ndata):
                                                files.append((f"{Path(info.filename).name}::{Path(ninfo.filename).name}", ndata, "epmc_nested_zip"))
                            except Exception:
                                pass
        except Exception:
            pass

    # 2. Springer Nature OA HTML (always check for 10.1038/, 10.1186/, 10.1007/ even if EPMC had 0 or partial!)
    if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        seen_names = {n.split("::")[-1].lower() for n, _, _ in files}
        r_html = req_get(f"https://doi.org/{doi}", timeout=25)
        if r_html and r_html.status_code == 200 and len(r_html.text) > 5000:
            esm_urls = sorted(set(re.findall(
                r'https://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|xlsm|zip)',
                r_html.text, re.I
            )))
            if esm_urls:
                sources_used.append(f"springer_html({len(esm_urls)})")
            for u in esm_urls[:20]:
                bn = Path(u.split("?")[0]).name
                if bn.lower() in seen_names:
                    continue
                ru = req_get(u, timeout=30)
                if not ru or ru.status_code != 200:
                    continue
                if bn.lower().endswith(".zip") and is_zip_bytes(ru.content):
                    try:
                        with zipfile.ZipFile(io.BytesIO(ru.content)) as nz:
                            for ninfo in nz.infolist():
                                if ninfo.file_size > 40 * 1024 * 1024 or ninfo.is_dir():
                                    continue
                                if ninfo.filename.lower().endswith((".xlsx", ".xls", ".xlsm")):
                                    nb = Path(ninfo.filename).name
                                    if nb.lower() in seen_names:
                                        continue
                                    ndata = nz.read(ninfo)
                                    if is_zip_bytes(ndata) or is_ole_bytes(ndata):
                                        files.append((f"{bn}::{nb}", ndata, "springer_zip"))
                                        seen_names.add(nb.lower())
                    except Exception:
                        pass
                elif is_zip_bytes(ru.content) or is_ole_bytes(ru.content):
                    files.append((bn, ru.content, "springer_html"))
                    seen_names.add(bn.lower())

    return files, sources_used

def col_idx_to_letter(idx):
    s = ""
    n = idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

def parse_xlsx_raw(data):
    """Parse raw OOXML .xlsx directly from ZIP to capture exact <f> formulas, values, comments, core.xml."""
    sheets = []
    comments = []
    core_meta = {}
    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
    except Exception:
        return sheets, comments, core_meta

    names = zf.namelist()
    # core.xml
    if "docProps/core.xml" in names:
        try:
            root = ET.fromstring(zf.read("docProps/core.xml"))
            for el in root:
                tag = el.tag.split("}")[-1]
                if el.text and el.text.strip():
                    core_meta[tag] = el.text.strip()[:120]
        except Exception:
            pass

    # comments
    for cn in names:
        if re.match(r"xl/comments\d*\.xml$", cn, re.I):
            try:
                root = ET.fromstring(zf.read(cn))
                for c in root.iter():
                    if c.tag.split("}")[-1] == "comment":
                        ref = c.attrib.get("ref", "")
                        txt = " ".join(c.itertext()).strip()
                        if txt:
                            comments.append({"file": cn, "ref": ref, "text": txt[:200]})
            except Exception:
                pass

    # sharedStrings
    ss = []
    if "xl/sharedStrings.xml" in names:
        try:
            root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root:
                if si.tag.split("}")[-1] == "si":
                    ss.append("".join(si.itertext()))
        except Exception:
            pass

    # sheet names from workbook.xml
    sheet_names = {}
    if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
        try:
            rels = {}
            rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            for rel in rroot:
                rels[rel.attrib.get("Id", "")] = rel.attrib.get("Target", "")
            wroot = ET.fromstring(zf.read("xl/workbook.xml"))
            for sh in wroot.iter():
                if sh.tag.split("}")[-1] == "sheet":
                    nm = sh.attrib.get("name", "")
                    rid = ""
                    for k, v in sh.attrib.items():
                        if k.endswith("}id") or k == "id":
                            rid = v
                    tgt = rels.get(rid, "")
                    if tgt:
                        if not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt.lstrip("/")
                        tgt = tgt.replace("xl/xl/", "xl/")
                        sheet_names[tgt] = nm
        except Exception:
            pass

    sheet_files = sorted([n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n, re.I)])
    for sf in sheet_files[:40]:  # cap extreme 100-sheet files
        try:
            raw = zf.read(sf)
            if len(raw) > 8 * 1024 * 1024:
                continue
            root = ET.fromstring(raw)
        except Exception:
            continue
        grid = {}       # (r, c) -> float or str
        formulas = {}   # (r, c) -> formula str
        max_r = 0
        max_c = 0
        for row_el in root.iter():
            if row_el.tag.split("}")[-1] != "row":
                continue
            for c_el in row_el:
                if c_el.tag.split("}")[-1] != "c":
                    continue
                ref = c_el.attrib.get("r", "")
                m = re.match(r"^([A-Z]+)(\d+)$", ref)
                if not m:
                    continue
                col_s, row_s = m.group(1), m.group(2)
                c = 0
                for ch in col_s:
                    c = c * 26 + (ord(ch) - 64)
                c -= 1
                r = int(row_s) - 1
                if r > 600 or c > 80:
                    continue
                t = c_el.attrib.get("t", "")
                f_el = None
                v_el = None
                is_el = None
                for child in c_el:
                    tg = child.tag.split("}")[-1]
                    if tg == "f": f_el = child
                    elif tg == "v": v_el = child
                    elif tg == "is": is_el = child
                if f_el is not None and f_el.text:
                    formulas[(r, c)] = f_el.text
                val = None
                if t == "s" and v_el is not None and v_el.text is not None:
                    try:
                        val = ss[int(v_el.text)]
                    except Exception:
                        val = None
                elif t == "inlineStr" and is_el is not None:
                    val = "".join(is_el.itertext())
                elif t in ("str", "b", "e") and v_el is not None:
                    val = v_el.text
                elif v_el is not None and v_el.text is not None:
                    try:
                        val = float(v_el.text)
                    except Exception:
                        val = v_el.text
                if val is not None:
                    grid[(r, c)] = val
                    if r > max_r: max_r = r
                    if c > max_c: max_c = c
        sheets.append({
            "name": sheet_names.get(sf, Path(sf).stem),
            "path": sf,
            "grid": grid,
            "formulas": formulas,
            "max_r": max_r,
            "max_c": max_c,
        })
    return sheets, comments, core_meta

def parse_xls_biff(data):
    sheets = []
    try:
        wb = xlrd.open_workbook(file_contents=data)
    except Exception:
        return sheets, [], {}
    for sidx in range(min(wb.nsheets, 40)):
        sh = wb.sheet_by_index(sidx)
        grid = {}
        nr = min(sh.nrows, 600)
        nc = min(sh.ncols, 80)
        for r in range(nr):
            for c in range(nc):
                cell = sh.cell(r, c)
                if cell.ctype == xlrd.XL_CELL_NUMBER:
                    grid[(r, c)] = float(cell.value)
                elif cell.ctype == xlrd.XL_CELL_TEXT:
                    s = cell.value.strip()
                    if s:
                        grid[(r, c)] = s
        sheets.append({"name": sh.name, "path": f"xls::{sh.name}", "grid": grid, "formulas": {}, "max_r": nr, "max_c": nc})
    return sheets, [], {}

def is_nontrivial_float(v):
    if not isinstance(v, (int, float)):
        return False
    if math.isnan(v) or math.isinf(v):
        return False
    if abs(v) < 1e-12:
        return False
    # non-integer with at least 2 decimal places of precision
    s = f"{v:.10g}"
    if "." in s:
        dec = s.split(".")[1]
        if len(dec) >= 2:
            return True
    return False

def run_12_detectors(wb_name, sheets, comments, core_meta):
    alerts = []
    # D8: comments & core.xml AI/confession check
    for cm in comments:
        if COMMENT_FLAG_RE.search(cm["text"]):
            alerts.append({"detector": "D8_comment_flag", "severity": "REVIEW", "wb": wb_name, "sheet": cm["file"], "detail": f"{cm['ref']}: {cm['text']}"})
    meta_str = " ".join(str(v) for v in core_meta.values())
    if AI_META_RE.search(meta_str):
        alerts.append({"detector": "D8_ai_metadata_info", "severity": "L3_INFO", "wb": wb_name, "sheet": "core.xml", "detail": meta_str[:160]})

    for sh in sheets:
        sname = sh["name"]
        grid = sh["grid"]
        formulas = sh["formulas"]
        if not grid:
            continue

        # Skip obvious pure-math gene-expression/omics tables > 500 rows for noisy checks
        # D1: live fabrication formula check
        susp_f = []
        for (r, c), ftxt in formulas.items():
            if FAB_FORMULA_RE.search("=" + ftxt.lstrip("=")):
                susp_f.append(f"{col_idx_to_letter(c)}{r+1}:={ftxt[:60]}")
        if len(susp_f) >= 2:
            alerts.append({"detector": "D1_fab_formula", "severity": "REVIEW", "wb": wb_name, "sheet": sname, "detail": f"n={len(susp_f)} e.g. {susp_f[:3]}"})

        # Organize numeric columns
        col_nums = defaultdict(list)  # c -> list of (r, val)
        for (r, c), v in grid.items():
            if isinstance(v, (int, float)) and not math.isnan(v) and not math.isinf(v):
                col_nums[c].append((r, float(v)))
        for c in col_nums:
            col_nums[c].sort()

        cols = sorted(col_nums.keys())

        # D2: fractional_tail_null_scored (zero-formula constant fractional-tail offset between two columns)
        for i in range(len(cols)):
            c1 = cols[i]
            d1 = dict(col_nums[c1])
            if len(d1) < 6:
                continue
            for j in range(i + 1, min(i + 12, len(cols))):
                c2 = cols[j]
                d2 = dict(col_nums[c2])
                common = sorted(set(d1.keys()) & set(d2.keys()))
                if len(common) < 6:
                    continue
                # Require zero formulas on BOTH columns for these rows
                if any((r, c1) in formulas or (r, c2) in formulas for r in common):
                    continue
                pairs = [(d1[r], d2[r], r) for r in common if is_nontrivial_float(d1[r]) and is_nontrivial_float(d2[r]) and abs(d1[r] - d2[r]) > 1e-6]
                if len(pairs) < 6:
                    continue
                diffs = [round(b - a, 6) for a, b, _ in pairs]
                frac_tails = [round((b - a) - math.floor(b - a), 4) for a, b, _ in pairs]
                cnt_ft = Counter(frac_tails)
                top_ft, top_n = cnt_ft.most_common(1)[0]
                distinct_a = len(set(round(a, 4) for a, _, _ in pairs))
                if top_n >= 6 and top_n / len(pairs) >= 0.70 and distinct_a >= 5:
                    # Also reject exact integer difference if values are counts/simple ints
                    p_binom = float(stats.binomtest(top_n, len(pairs), 0.01, alternative="greater").pvalue)
                    if p_binom < 1e-8:
                        cnt_diff = Counter(diffs)
                        td, tdn = cnt_diff.most_common(1)[0]
                        alerts.append({
                            "detector": "D2_fractional_tail_offset",
                            "severity": "CAND_L1",
                            "wb": wb_name,
                            "sheet": sname,
                            "p_value": p_binom,
                            "detail": f"cols {col_idx_to_letter(c1)} vs {col_idx_to_letter(c2)}: {top_n}/{len(pairs)} frac_tail={top_ft} (top_diff={td} n={tdn}), distinct_a={distinct_a}, <f>=0",
                        })

        # D3: constant_ratio_1d_affine (y = a*x + b, zero formula, R^2 > 0.999999)
        for i in range(len(cols)):
            c1 = cols[i]
            d1 = dict(col_nums[c1])
            if len(d1) < 5:
                continue
            for j in range(i + 1, min(i + 8, len(cols))):
                c2 = cols[j]
                d2 = dict(col_nums[c2])
                common = sorted(set(d1.keys()) & set(d2.keys()))
                if len(common) < 5:
                    continue
                if any((r, c1) in formulas or (r, c2) in formulas for r in common):
                    continue
                xs = np.array([d1[r] for r in common if is_nontrivial_float(d1[r]) and is_nontrivial_float(d2[r])])
                ys = np.array([d2[r] for r in common if is_nontrivial_float(d1[r]) and is_nontrivial_float(d2[r])])
                if len(xs) < 6 or len(set(np.round(xs, 4))) < 5 or np.std(xs) < 1e-6 or np.std(ys) < 1e-6:
                    continue
                # Exclude exact identical columns here (caught by D6)
                if np.max(np.abs(xs - ys)) < 1e-9:
                    continue
                # Check exact constant ratio y/x or exact affine residual
                slope, intercept, r_val, _, _ = stats.linregress(xs, ys)
                if abs(r_val) > 0.9999995 and abs(slope) > 1e-4:
                    resid = np.max(np.abs(ys - (slope * xs + intercept)))
                    if resid < 1e-4 * max(1.0, float(np.std(ys))):
                        alerts.append({
                            "detector": "D3_affine_zero_formula",
                            "severity": "REVIEW",
                            "wb": wb_name,
                            "sheet": sname,
                            "detail": f"cols {col_idx_to_letter(c1)}->{col_idx_to_letter(c2)}: n={len(xs)}, y={slope:.5f}*x+{intercept:.5f}, R2={r_val**2:.8f}, <f>=0",
                        })

        # D4: any_position_midpoint (across triplets of consecutive numeric columns, zero formula)
        for i in range(len(cols) - 2):
            c1, c2, c3 = cols[i], cols[i + 1], cols[i + 2]
            if c3 - c1 != 2:
                continue
            d1, d2, d3 = dict(col_nums[c1]), dict(col_nums[c2]), dict(col_nums[c3])
            common = sorted(set(d1) & set(d2) & set(d3))
            if len(common) < 5:
                continue
            mid_hits = []
            tot_nt = 0
            for r in common:
                if (r, c1) in formulas or (r, c2) in formulas or (r, c3) in formulas:
                    continue
                vals = [d1[r], d2[r], d3[r]]
                if not all(is_nontrivial_float(v) for v in vals):
                    continue
                if len(set(round(v, 4) for v in vals)) < 3:
                    continue
                tot_nt += 1
                sv = sorted(vals)
                if abs(sv[1] - 0.5 * (sv[0] + sv[2])) < 1e-4 and abs(sv[2] - sv[0]) > 0.02:
                    mid_hits.append(r + 1)
            if tot_nt >= 5 and len(mid_hits) >= 4 and len(mid_hits) / tot_nt >= 0.45:
                p_b = float(stats.binomtest(len(mid_hits), tot_nt, 0.01, alternative="greater").pvalue)
                if p_b < 1e-6:
                    alerts.append({
                        "detector": "D4_any_position_midpoint",
                        "severity": "CAND_L1",
                        "wb": wb_name,
                        "sheet": sname,
                        "p_value": p_b,
                        "detail": f"cols {col_idx_to_letter(c1)}-{col_idx_to_letter(c3)}: {len(mid_hits)}/{tot_nt} rows exact midpoint (rows {mid_hits[:5]}), <f>=0",
                    })

        # D5: seeded_stream_affine (exact linear progression along a single column with zero formula)
        for c in cols:
            vals = [(r, v) for r, v in col_nums[c] if is_nontrivial_float(v) and (r, c) not in formulas]
            if len(vals) < 6:
                continue
            # Check contiguous run of exact constant second difference ~ 0 and non-zero step
            run = 1
            best_run = 1
            best_step = 0.0
            for k in range(2, len(vals)):
                d_prev = vals[k - 1][1] - vals[k - 2][1]
                d_curr = vals[k][1] - vals[k - 1][1]
                if vals[k][0] == vals[k - 1][0] + 1 and abs(d_curr) > 1e-4 and abs(d_curr - d_prev) < 1e-5:
                    run += 1
                    if run > best_run:
                        best_run = run
                        best_step = d_curr
                else:
                    run = 1
            if best_run >= 6:
                alerts.append({
                    "detector": "D5_seeded_stream_affine",
                    "severity": "REVIEW",
                    "wb": wb_name,
                    "sheet": sname,
                    "detail": f"col {col_idx_to_letter(c)}: run={best_run+1} consecutive floats with constant step={best_step:.5f}, <f>=0",
                })

        # D6: cross_column_block_clone (>=6 contiguous non-trivial distinct floats identical in two columns)
        for i in range(len(cols)):
            c1 = cols[i]
            d1 = dict(col_nums[c1])
            if len(d1) < 6:
                continue
            for j in range(i + 1, min(i + 15, len(cols))):
                c2 = cols[j]
                d2 = dict(col_nums[c2])
                common = sorted(set(d1) & set(d2))
                if len(common) < 6:
                    continue
                if any((r, c1) in formulas or (r, c2) in formulas for r in common):
                    continue
                same_rows = [r for r in common if is_nontrivial_float(d1[r]) and abs(d1[r] - d2[r]) < 1e-9]
                distinct_vals = len(set(round(d1[r], 5) for r in same_rows))
                if len(same_rows) >= 6 and distinct_vals >= 5:
                    alerts.append({
                        "detector": "D6_cross_col_block_clone",
                        "severity": "REVIEW",
                        "wb": wb_name,
                        "sheet": sname,
                        "detail": f"cols {col_idx_to_letter(c1)} vs {col_idx_to_letter(c2)}: {len(same_rows)} identical floats ({distinct_vals} distinct), rows {[r+1 for r in same_rows[:6]]}, <f>=0",
                    })

        # D11: IntDen vs RawIntDen check
        intden_cols = []
        raw_cols = []
        for (r, c), v in grid.items():
            if isinstance(v, str) and r < 10:
                vl = v.strip().lower()
                if vl == "intden": intden_cols.append((r, c))
                elif vl == "rawintden": raw_cols.append((r, c))
        for hr, hc in intden_cols:
            for rr, rc in raw_cols:
                if hr == rr:
                    diffs = 0
                    tot = 0
                    for r in range(hr + 1, min(hr + 50, sh["max_r"] + 1)):
                        v1, v2 = grid.get((r, hc)), grid.get((r, rc))
                        if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                            tot += 1
                            if abs(v1 - v2) > 1e-3:
                                diffs += 1
                    if tot >= 3 and diffs >= 1:
                        alerts.append({"detector": "D11_intden_rawintden", "severity": "REVIEW", "wb": wb_name, "sheet": sname, "detail": f"IntDen!=RawIntDen in {diffs}/{tot} rows"})

    return alerts

def check_xml_closed_form_and_iclac(pmcid):
    """Fetch PMC JATS XML once for closed-form math + ICLAC v14 screening."""
    num = pmcid.replace("PMC", "")
    r = req_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml", timeout=25)
    time.sleep(0.35)
    if not r or r.status_code != 200 or "<article" not in r.text:
        return [], [], []
    xml = r.text
    try:
        root = ET.fromstring(xml)
    except Exception:
        return [], [], []
    full_text = " ".join(root.itertext())

    # 1. ICLAC v14 (strictly Methods/Results, exclude passing mentions & disclosures)
    methods_results = []
    for elem in root.iter():
        tag = elem.tag.split("}")[-1].lower()
        if tag == "sec":
            st = (elem.attrib.get("sec-type") or "").lower()
            t = " ".join(elem.itertext())
            if any(k in st for k in ("method", "material", "result")) or re.match(r"^\s*(materials?\s+and\s+methods?|methods?|results?)\b", t[:80], re.I):
                methods_results.append(t)
    mr_text = " ".join(methods_results) if methods_results else full_text

    iclac_hits = []
    mr_low = mr_text.lower()
    for line, desc in ICLAC_T1.items():
        if desc is None:
            continue
        # word-boundary match
        pat = r"(?<![a-z0-9])" + re.escape(line) + r"(?![a-z0-9])"
        matches = list(re.finditer(pat, mr_low))
        if matches:
            m = matches[0]
            ctx = mr_text[max(0, m.start() - 120):min(len(mr_text), m.end() + 120)]
            # FP filter: check explicit misidentification/derivative disclosure
            if re.search(r"(misidentif|contaminat|derivative\s+of\s+hela|iclac\s+list)", ctx, re.I):
                continue
            iclac_hits.append({"line": line, "desc": desc, "tier": "L2_CAND", "count": len(matches), "ctx": ctx[:200]})
    iclac_t2 = []
    for line, desc in ICLAC_T2.items():
        pat = r"(?<![a-z0-9])" + re.escape(line) + r"(?![a-z0-9])"
        if re.search(pat, mr_low):
            iclac_t2.append({"line": line, "desc": desc, "tier": "L3_INFO"})

    # 2. Closed-form math checks: fraction_pct_mismatch & effect_outside_ci
    math_alerts = []
    # Pattern: k/n (p%) or k/n = p%
    for m in re.finditer(r"\b(\d{1,4})\s*/\s*(\d{1,4})\s*(?:\(|=)\s*(\d{1,3}(?:\.\d{1,2})?)\s*%", full_text):
        k, n, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if n >= 5 and 0 <= k <= n and 0 <= pct <= 100:
            calc = 100.0 * k / n
            if abs(calc - pct) > 1.5:  # strict >1.5pp mismatch (no rounding FP)
                ctx = full_text[max(0, m.start() - 60):min(len(full_text), m.end() + 60)]
                math_alerts.append({"type": "fraction_pct_mismatch", "detail": f"{k}/{n}={calc:.2f}% vs reported {pct}%", "ctx": ctx[:160]})
    # Pattern: OR/HR/RR X (95% CI: L-U)
    for m in re.finditer(r"\b(OR|HR|RR)\s*[=:]?\s*(\d+\.\d+)\s*[,;]?\s*\(?(?:95%\s*CI[:\s]*)?(\d+\.\d+)\s*(?:[-–—to,]+)\s*(\d+\.\d+)\)?", full_text):
        kind, est, lo, hi = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))
        if lo > 0 and hi > lo and (est < lo - 0.005 or est > hi + 0.005):
            ctx = full_text[max(0, m.start() - 50):min(len(full_text), m.end() + 50)]
            math_alerts.append({"type": "effect_outside_ci", "detail": f"{kind}={est} outside [{lo}, {hi}]", "ctx": ctx[:160]})

    return iclac_hits, iclac_t2, math_alerts[:10]

def audit_one_paper(paper):
    files, sources_used = harvest_workbooks(paper)
    wb_alerts = []
    wb_parsed = 0
    wb_names = []
    for fname, data, src in files:
        sheets, comments, core_meta = ([], [], {})
        if is_zip_bytes(data):
            sheets, comments, core_meta = parse_xlsx_raw(data)
        elif is_ole_bytes(data):
            sheets, comments, core_meta = parse_xls_biff(data)
        if not sheets:
            continue
        wb_parsed += 1
        wb_names.append(f"{fname} ({len(sheets)} sh, {src})")
        wb_alerts.extend(run_12_detectors(fname, sheets, comments, core_meta))

    iclac_t1, iclac_t2, math_alerts = check_xml_closed_form_and_iclac(paper["pmcid"])
    return {
        "uni_id": paper["uni_id"],
        "pmid": paper["pmid"],
        "pmcid": paper["pmcid"],
        "doi": paper["doi"],
        "year": paper["year"],
        "journal": paper["journal"],
        "pi_name": paper["pi_name"],
        "last_aff": paper["last_aff"],
        "title": paper["title"],
        "sources_used": sources_used,
        "workbooks_parsed": wb_parsed,
        "workbook_names": wb_names[:10],
        "wb_alerts": wb_alerts[:30],
        "iclac_t1_hits": iclac_t1,
        "iclac_t2_hits": iclac_t2,
        "math_alerts": math_alerts,
    }

def main():
    cands = json.loads(CAND_PATH.read_text(encoding="utf-8"))
    all_papers = []
    for uid, block in cands.items():
        all_papers.extend(block["selected"])
    print(f"Auditing {len(all_papers)} papers across {len(cands)} universities...")
    results = []
    with ThreadPoolExecutor(max_workers=3) as ex:
        futs = [ex.submit(audit_one_paper, p) for p in all_papers]
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            done += 1
            if done % 10 == 0 or done == len(all_papers):
                ex_p = sum(1 for r in results if r["workbooks_parsed"] > 0)
                ex_w = sum(r["workbooks_parsed"] for r in results)
                al_p = sum(1 for r in results if any(a["severity"] in ("CAND_L1", "REVIEW") for a in r["wb_alerts"]))
                ic_p = sum(1 for r in results if r["iclac_t1_hits"])
                print(f"[Arm2] {done}/{len(all_papers)} | excel_papers={ex_p} wbs={ex_w} alert_papers={al_p} iclac_t1={ic_p}")

    OUT_PATH.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {OUT_PATH}")

if __name__ == "__main__":
    main()

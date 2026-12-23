#!/usr/bin/env python3
"""
Cluster C147 Multi-Modal Scanner:
1. 12-Detector OOXML Source Data Excel battery (raw XML <f>, comments, core.xml, .xls via xlrd)
2. audit.science-inspired closed-form clinical/ML table consistency rules on PMC JATS XML
3. ICLAC v14 Table-1 misidentified cell lines (harmonized strictly as L2)
Outputs ~/audit_C147/results/scan_candidates.json
"""
import hashlib
import json
import math
import re
import time
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
from scipy import stats

BASE = Path.home() / "audit_C147"
META = json.loads((BASE / "meta/manifest.json").read_text(encoding="utf-8"))
OUT_DIR = BASE / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# ICLAC v14 Table-1 high-confidence misidentified cell lines (selected canonical names)
# ---------------------------------------------------------------------------
ICLAC_TABLE1 = {
    "SMMC-7721": ("ICLAC-00151", "HeLa"),
    "SMMC7721": ("ICLAC-00151", "HeLa"),
    "BEL-7402": ("ICLAC-00017", "HeLa"),
    "BEL7402": ("ICLAC-00017", "HeLa"),
    "BEL-7404": ("ICLAC-00018", "HeLa"),
    "QGY-7701": ("ICLAC-00134", "HeLa"),
    "QGY-7703": ("ICLAC-00135", "HeLa"),
    "L-02": ("ICLAC-00572", "HeLa"),
    "L02": ("ICLAC-00572", "HeLa"),
    "LO2": ("ICLAC-00572", "HeLa"),
    "HL-7702": ("ICLAC-00572", "HeLa"),
    "HL7702": ("ICLAC-00572", "HeLa"),
    "BGC-823": ("ICLAC-00023", "HeLa"),
    "BGC823": ("ICLAC-00023", "HeLa"),
    "SGC-7901": ("ICLAC-00147", "HeLa"),
    "SGC7901": ("ICLAC-00147", "HeLa"),
    "MGC-803": ("ICLAC-00116", "HeLa"),
    "MGC803": ("ICLAC-00116", "HeLa"),
    "KB": ("ICLAC-00090", "HeLa"),
    "HEp-2": ("ICLAC-00072", "HeLa"),
    "HEP-2": ("ICLAC-00072", "HeLa"),
    "WISH": ("ICLAC-00172", "HeLa"),
    "Chang Liver": ("ICLAC-00041", "HeLa"),
    "Eca-109": ("ICLAC-00493", "EC109/unknown"),
    "EC9706": ("ICLAC-00580", "EC109/unknown"),
    "MDA-MB-435": ("ICLAC-00114", "M14 melanoma"),
    "BT-20": ("", ""),  # placeholder removed below
    "QBC939": ("ICLAC-00547", "HeLa"),
    "HO-8910": ("ICLAC-00076", "HeLa"),
    "HO8910": ("ICLAC-00076", "HeLa"),
    "HO-8910PM": ("ICLAC-00077", "HeLa"),
    "SKOV-3": ("", ""),
    "MKN-28": ("ICLAC-00117", "MKN74"),
    "MKN28": ("ICLAC-00117", "MKN74"),
    "TE-13": ("ICLAC-00269", "TE-8"),
    "PLC/PRF/5": ("", ""),
    "GES-1": ("", ""),
    "CNE-1": ("ICLAC-00046", "HeLa"),
    "CNE-2": ("ICLAC-00047", "HeLa"),
    "HNE-1": ("ICLAC-00074", "HeLa"),
    "5-8F": ("", ""),
    "6-10B": ("", ""),
    "SUNE-1": ("ICLAC-00516", "HeLa"),
    "EJ": ("ICLAC-00060", "T-24"),
    "EJ-1": ("ICLAC-00060", "T-24"),
    "HBL-100": ("ICLAC-00068", "Y-chromosome/male"),
    "HSG": ("ICLAC-00079", "HeLa"),
    "Tca-8113": ("ICLAC-00270", "HeLa"),
    "Tca8113": ("ICLAC-00270", "HeLa"),
    "Ketr-3": ("ICLAC-00545", "unknown"),
    "SPC-A-1": ("ICLAC-00153", "HeLa"),
    "SPCA1": ("ICLAC-00153", "HeLa"),
    "SPC-A1": ("ICLAC-00153", "HeLa"),
    "HFL-1": ("", ""),
    "NCI-H292": ("", ""),
    "LoVo": ("", ""),
    "SW480": ("", ""),
    "HCT-116": ("", ""),
    "A549": ("", ""),
    "RGC-5": ("ICLAC-00143", "661W mouse"),
    "HIC": ("", ""),
    "MHCC97H": ("", ""),
    "MHCC97L": ("", ""),
    "SK-N-MC": ("", ""),
    "WRL-68": ("ICLAC-00173", "HeLa"),
    "WRL68": ("ICLAC-00173", "HeLa"),
    "FL": ("", ""),
    "Intestine 407": ("ICLAC-00083", "HeLa"),
    "INT-407": ("ICLAC-00083", "HeLa"),
}
ICLAC_TABLE1 = {k: v for k, v in ICLAC_TABLE1.items() if v[0]}

SUSP_COMMENT_RE = re.compile(
    r"(fabricat|synthetic|fake|forg|cheat|manipulat|make\s*up|adjust.{0,15}mean|"
    r"replace.{0,15}outlier|chatgpt|openai|claude|llm|generated\s+data|"
    r"伪造|编造|造假|合成数据|教学用途|异常数据.{0,10}改|手动修改|凑数|调大|调小|改成|替换掉)",
    re.I
)

# ---------------------------------------------------------------------------
# Excel parsing (raw OOXML for .xlsx/.xlsm, xlrd for .xls)
# ---------------------------------------------------------------------------
def col_letter_to_idx(col_str):
    idx = 0
    for ch in col_str:
        if ch.isalpha():
            idx = idx * 26 + (ord(ch.upper()) - 64)
    return idx

def idx_to_col(idx):
    out = ""
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        out = chr(65 + rem) + out
    return out

def count_dp(val_str):
    s = val_str.strip()
    if "e" in s.lower():
        m = re.match(r"^-?\d+\.?(\d*)[eE]([+-]?\d+)$", s)
        if m:
            frac = len(m.group(1))
            exp = int(m.group(2))
            return max(0, frac - exp) if exp < 0 else frac
        return 0
    if "." in s:
        frac = s.split(".", 1)[1].rstrip("0")
        return len(frac)
    return 0

def parse_xlsx_raw(path):
    """Return dict: metadata, comments, sheets=[{name, cells:{(r,c): {v, raw_v, f, dp, is_num, s_val}}}]"""
    res = {"path": str(path), "file": Path(path).name, "sha256": "", "metadata": {}, "comments": [], "sheets": [], "error": None}
    try:
        fpath = Path(path)
        if fpath.stat().st_size > 0:
            with open(fpath, "rb") as _fh:
                res["sha256"] = hashlib.sha256(_fh.read(2_000_000)).hexdigest()[:16]
    except Exception as e:
        res["error"] = str(e)
        return res

    if Path(path).suffix.lower() == ".xls":
        return parse_xls_biff(path, res)

    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = set(zf.namelist())
            # docProps/core.xml
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(zf.read("docProps/core.xml"))
                    for elem in croot.iter():
                        tag = elem.tag.split("}")[-1]
                        if tag in ("creator", "lastModifiedBy", "created", "modified", "title") and elem.text:
                            res["metadata"][tag] = elem.text.strip()
                except Exception:
                    pass
            # comments
            for n in sorted(names):
                nl = n.lower()
                if ("comments" in nl or "threadedcomments" in nl) and nl.endswith(".xml"):
                    try:
                        croot = ET.fromstring(zf.read(n))
                        for elem in croot.iter():
                            tag = elem.tag.split("}")[-1]
                            if tag in ("t", "text") and elem.text and elem.text.strip():
                                txt = elem.text.strip()
                                if len(txt) >= 3:
                                    res["comments"].append({"xml": n, "text": txt[:400]})
                    except Exception:
                        pass
            # sharedStrings
            sst = []
            if "xl/sharedStrings.xml" in names and zf.getinfo("xl/sharedStrings.xml").file_size <= 20_000_000:
                try:
                    sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                    for si in sroot:
                        if si.tag.split("}")[-1] == "si":
                            parts = []
                            for t in si.iter():
                                if t.tag.split("}")[-1] == "t" and t.text:
                                    parts.append(t.text)
                            sst.append("".join(parts))
                except Exception:
                    pass
            # workbook sheet names + rels
            sheet_map = {}
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                try:
                    rels = {}
                    rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    for rel in rroot:
                        rid = rel.attrib.get("Id", "")
                        tgt = rel.attrib.get("Target", "").lstrip("/")
                        if not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        rels[rid] = tgt
                    wroot = ET.fromstring(zf.read("xl/workbook.xml"))
                    for sh in wroot.iter():
                        if sh.tag.split("}")[-1] == "sheet":
                            sname = sh.attrib.get("name", "")
                            rid = ""
                            for k, v in sh.attrib.items():
                                if k.endswith("id"):
                                    rid = v
                                    break
                            if rid in rels:
                                sheet_map[rels[rid]] = sname
                except Exception:
                    pass

            sheet_xmls = sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
            for sxml in sheet_xmls[:80]:  # cap giant 200-sheet files
                sname = sheet_map.get(sxml, Path(sxml).stem)
                cells = {}
                try:
                    info_z = zf.getinfo(sxml)
                    if info_z.file_size > 12_000_000:
                        continue
                    raw_xml = zf.read(sxml)
                    sroot = ET.fromstring(raw_xml)
                    for c in sroot.iter():
                        if c.tag.split("}")[-1] != "c":
                            continue
                        ref = c.attrib.get("r", "")
                        m = re.match(r"^([A-Z]+)(\d+)$", ref)
                        if not m:
                            continue
                        col_i = col_letter_to_idx(m.group(1))
                        row_i = int(m.group(2))
                        ctype = c.attrib.get("t", "")
                        f_txt = None
                        v_txt = None
                        is_str = None
                        for child in c:
                            ctag = child.tag.split("}")[-1]
                            if ctag == "f":
                                f_txt = (child.text or "").strip() if child.text else ""
                            elif ctag == "v":
                                v_txt = (child.text or "").strip() if child.text else None
                            elif ctag == "is":
                                is_str = "".join(t.text or "" for t in child.iter() if t.tag.split("}")[-1] == "t")
                        if ctype == "s" and v_txt is not None and v_txt.isdigit():
                            idx = int(v_txt)
                            sval = sst[idx] if 0 <= idx < len(sst) else ""
                            cells[(row_i, col_i)] = {"v": None, "raw_v": sval, "f": f_txt, "dp": 0, "is_num": False, "ref": ref}
                        elif ctype in ("str", "inlineStr", "b"):
                            sval = is_str if is_str is not None else (v_txt or "")
                            cells[(row_i, col_i)] = {"v": None, "raw_v": sval, "f": f_txt, "dp": 0, "is_num": False, "ref": ref}
                        elif v_txt is not None:
                            try:
                                fv = float(v_txt)
                                if math.isfinite(fv):
                                    cells[(row_i, col_i)] = {"v": fv, "raw_v": v_txt, "f": f_txt, "dp": count_dp(v_txt), "is_num": True, "ref": ref}
                            except ValueError:
                                cells[(row_i, col_i)] = {"v": None, "raw_v": v_txt, "f": f_txt, "dp": 0, "is_num": False, "ref": ref}
                except Exception:
                    continue
                if cells:
                    res["sheets"].append({"name": sname, "xml": sxml, "cells": cells})
    except Exception as e:
        res["error"] = str(e)
    return res

def parse_xls_biff(path, res):
    try:
        import xlrd
        wb = xlrd.open_workbook(str(path), formatting_info=False)
        for sname in wb.sheet_names()[:60]:
            sh = wb.sheet_by_name(sname)
            cells = {}
            for r in range(min(sh.nrows, 5000)):
                for c in range(min(sh.ncols, 120)):
                    ct = sh.cell_type(r, c)
                    val = sh.cell_value(r, c)
                    ref = f"{idx_to_col(c+1)}{r+1}"
                    if ct == xlrd.XL_CELL_NUMBER:
                        fv = float(val)
                        if math.isfinite(fv):
                            raw_s = repr(fv)
                            cells[(r+1, c+1)] = {"v": fv, "raw_v": raw_s, "f": None, "dp": count_dp(raw_s), "is_num": True, "ref": ref}
                    elif ct == xlrd.XL_CELL_TEXT and str(val).strip():
                        cells[(r+1, c+1)] = {"v": None, "raw_v": str(val).strip(), "f": None, "dp": 0, "is_num": False, "ref": ref}
            if cells:
                res["sheets"].append({"name": sname, "xml": sname, "cells": cells})
    except Exception as e:
        res["error"] = f"xls_err:{e}"
    return res

# ---------------------------------------------------------------------------
# Detectors
# ---------------------------------------------------------------------------
TRIVIAL_RATIOS = [1.0, 2.0, 0.5, 3.0, 1/3, 4.0, 0.25, 5.0, 0.2, 10.0, 0.1, 100.0, 0.01, 1000.0, 0.001, 1e6, 1e-6, -1.0]

def is_axis_like(vals):
    """Rule out monotonic axis/time/wavelength/row-index columns."""
    if len(vals) < 4:
        return False
    diffs = np.diff(vals)
    if np.all(diffs > 0) or np.all(diffs < 0):
        # Strictly monotonic integer or exact step
        if np.allclose(diffs, diffs[0], rtol=1e-6, atol=1e-9):
            return True
    # Common integer sequence 1,2,3... or 0,5,10...
    if np.all(np.abs(vals - np.round(vals)) < 1e-9) and (np.all(diffs > 0) or np.all(diffs < 0)):
        return True
    return False

def extract_series(sh):
    """Extract contiguous numeric column series (no formula) and row series."""
    cells = sh["cells"]
    by_col = defaultdict(list)
    by_row = defaultdict(list)
    for (r, c), info in cells.items():
        if info["is_num"] and info["f"] is None:
            by_col[c].append((r, info["v"], info["dp"], info["ref"]))
            by_row[r].append((c, info["v"], info["dp"], info["ref"]))

    col_series = []
    for c, items in by_col.items():
        items.sort()
        # Split into contiguous runs (gap <= 1)
        run = [items[0]]
        for it in items[1:]:
            if it[0] - run[-1][0] <= 2:
                run.append(it)
            else:
                if len(run) >= 4:
                    col_series.append((c, run))
                run = [it]
        if len(run) >= 4:
            col_series.append((c, run))

    row_series = []
    for r, items in by_row.items():
        items.sort()
        run = [items[0]]
        for it in items[1:]:
            if it[0] - run[-1][0] <= 2:
                run.append(it)
            else:
                if len(run) >= 4:
                    row_series.append((r, run))
                run = [it]
        if len(run) >= 4:
            row_series.append((r, run))
    return col_series, row_series

def get_header_text(cells, row_or_col, is_col=True):
    texts = []
    if is_col:
        for r in range(1, 6):
            info = cells.get((r, row_or_col))
            if info and not info["is_num"] and info["raw_v"]:
                texts.append(info["raw_v"][:40])
    else:
        for c in range(1, 4):
            info = cells.get((row_or_col, c))
            if info and not info["is_num"] and info["raw_v"]:
                texts.append(info["raw_v"][:40])
    return " | ".join(texts)[:80]

def scan_workbook(wb):
    findings = []
    fname = wb["file"]
    if wb["error"]:
        return findings

    # 1. Suspicious comments
    for cm in wb["comments"]:
        if SUSP_COMMENT_RE.search(cm["text"]):
            findings.append({
                "detector": "COMMENTS_XML_FORENSIC",
                "severity_hint": "HIGH",
                "file": fname, "sheet": cm["xml"],
                "detail": f"Comment match: {cm['text'][:240]}"
            })

    # Collect high-dp blocks across sheets for cross-sheet cloning
    block_index = defaultdict(list)  # tuple(rounded_vals) -> [(sheet_name, orient, hdr, ref_range, dp_avg)]

    for sh in wb["sheets"]:
        sname = sh["name"]
        cells = sh["cells"]

        # 2. Live fabrication formulas
        fab_formulas = []
        for (r, c), info in cells.items():
            f = info.get("f")
            if not f:
                continue
            fl = f.strip()
            # Flag AVERAGE/MEDIAN mixing cell refs with hardcoded numeric literal
            if len(fl) <= 120 and fl.upper().startswith(("AVERAGE(", "MEDIAN(")) and "," in fl and ":" not in fl:
                if re.search(r"[A-Z]+\d+", fl, re.I) and re.search(r",\s*\d+(?:\.\d+)?\s*[,)]", fl):
                    fab_formulas.append(f"{info['ref']}:={fl} (val={info['raw_v']})")
            # Flag raw cell ref +/- magic non-round decimal constant e.g. =A1+0.04329 or =B2*1.1234
            m_add = re.match(r"^\$?[A-Z]+\$?\d+\s*([+-])\s*(\d+\.\d{2,})$", fl)
            if m_add:
                fab_formulas.append(f"{info['ref']}:={fl} (val={info['raw_v']})")
            m_mul = re.match(r"^\$?[A-Z]+\$?\d+\s*\*\s*(\d+\.\d{3,})$", fl)
            if m_mul:
                const = float(m_mul.group(1))
                if not any(abs(const - tr) < 1e-4 for tr in (0.001, 0.01, 0.1, 0.5, 1.0, 2.0, 3.0, 10.0, 100.0, 1000.0, 0.1296, 0.14, 0.693, 2.303, 3.1416, 1.414, 1.732)):
                    fab_formulas.append(f"{info['ref']}:={fl} (val={info['raw_v']})")
        if fab_formulas:
            findings.append({
                "detector": "LIVE_FAB_FORMULA",
                "severity_hint": "MED",
                "file": fname, "sheet": sname,
                "detail": f"{len(fab_formulas)} suspicious formulas: " + "; ".join(fab_formulas[:6])
            })

        # 3. ImageJ IntDen vs RawIntDen check
        header_map = {}
        for (r, c), info in cells.items():
            if r <= 5 and not info["is_num"] and info["raw_v"]:
                hv = info["raw_v"].strip().lower()
                if hv in ("intden", "rawintden"):
                    header_map.setdefault(hv, []).append((r, c))
        if "intden" in header_map and "rawintden" in header_map:
            for (r1, c1) in header_map["intden"][:4]:
                # pair with closest rawintden on same row
                pairs = [(abs(c2 - c1), r2, c2) for (r2, c2) in header_map["rawintden"] if r2 == r1]
                if not pairs:
                    continue
                _, _, c2 = min(pairs)
                eq_cnt, diff_rows = 0, []
                for rr in range(r1 + 1, r1 + 500):
                    a = cells.get((rr, c1))
                    b = cells.get((rr, c2))
                    if a and b and a["is_num"] and b["is_num"]:
                        if abs(a["v"] - b["v"]) <= max(1e-3, 1e-6 * abs(b["v"])):
                            eq_cnt += 1
                        else:
                            diff_rows.append(f"R{rr}: IntDen={a['v']} vs RawIntDen={b['v']} (diff={a['v']-b['v']:+.4g})")
                tot = eq_cnt + len(diff_rows)
                if tot >= 5 and eq_cnt / tot >= 0.75 and 1 <= len(diff_rows) <= 8:
                    findings.append({
                        "detector": "IMAGEJ_INTDEN_MISMATCH",
                        "severity_hint": "HIGH",
                        "file": fname, "sheet": sname,
                        "detail": f"IntDen==RawIntDen in {eq_cnt}/{tot} rows, broken in {len(diff_rows)}: " + "; ".join(diff_rows[:5])
                    })

        # 4. Extract numeric series & run core mathematical detectors
        col_series, row_series = extract_series(sh)
        if len(row_series) > 500:
            row_series = row_series[:500]
        if len(col_series) > 120:
            col_series = col_series[:120]
        for orient, ser_list in (("col", col_series), ("row", row_series)):
            # Index 4-tuples of high-precision non-axis floats for exact cloning
            for pos, run in ser_list:
                vals = np.array([x[1] for x in run[:300]], dtype=float)
                dps = [x[2] for x in run[:300]]
                if is_axis_like(vals):
                    continue
                hdr = get_header_text(cells, pos, is_col=(orient == "col"))
                # High-precision sliding window of 4
                for i in range(0, min(len(run) - 3, 250)):
                    sub_dps = dps[i:i+4]
                    sub_vals = [run[i+k][1] for k in range(4)]
                    if len(set(round(v, 6) for v in sub_vals)) < 3:
                        continue
                    if sum(1 for d in sub_dps if d >= 4) >= 3:
                        key = tuple(round(v, 7) for v in sub_vals)
                        ref_rng = f"{run[i][3]}:{run[i+3][3]}"
                        block_index[key].append((sname, orient, hdr, ref_rng, sub_vals, sum(sub_dps)/4.0))

                # Seeded stream / constant-step arithmetic progression inside non-axis data
                if len(run) >= 7 and sum(1 for d in dps if d >= 3) >= 5:
                    diffs = np.diff(vals)
                    # Check if a contiguous sub-run of length >=6 has constant diff != 0
                    for i in range(len(diffs) - 4):
                        subd = diffs[i:i+5]
                        if abs(subd[0]) > 1e-6 and np.max(np.abs(subd - subd[0])) < 1e-7:
                            # Make sure header isn't obviously time/x/conc/axis
                            if not re.search(r"\b(time|day|hour|min|sec|week|month|year|temp|wave|nm|hz|mz|m/z|rt|dose|conc|age|idx|index|no\.|id)\b", hdr, re.I):
                                findings.append({
                                    "detector": "SEEDED_STREAM_AFFINE",
                                    "severity_hint": "MED",
                                    "file": fname, "sheet": sname,
                                    "detail": f"{orient} {hdr} {run[i][3]}:{run[i+5][3]} exact constant step d={subd[0]:.6g} across 6 high-dp cells: {vals[i:i+6].round(5).tolist()}"
                                })
                                break

                # Any-position arithmetic midpoint check (contiguous triplets or column/row length 3..12)
                if 3 <= len(run) <= 20 and sum(1 for d in dps if d >= 2) >= 3:
                    mid_hits = []
                    for i in range(0, len(run) - 2):
                        a, b, c = vals[i], vals[i+1], vals[i+2]
                        if len({round(a, 7), round(b, 7), round(c, 7)}) < 3:
                            continue
                        svals = sorted([(a, dps[i], run[i][3]), (b, dps[i+1], run[i+1][3]), (c, dps[i+2], run[i+2][3])])
                        low, mid, high = svals[0], svals[1], svals[2]
                        if abs(mid[0] - 0.5 * (low[0] + high[0])) < 1e-7 and abs(high[0] - low[0]) > 1e-4:
                            # Require high precision or half-unit parity leak
                            if (low[1] >= 2 and high[1] >= 2) or (mid[1] == max(low[1], high[1]) + 1 and str(round(mid[0], mid[1])).endswith("5")):
                                mid_hits.append(f"({low[2]}={low[0]}, {high[2]}={high[0]} -> {mid[2]}={mid[0]})")
                    if len(mid_hits) >= 3:
                        findings.append({
                            "detector": "ANY_POSITION_MIDPOINT",
                            "severity_hint": "HIGH",
                            "file": fname, "sheet": sname,
                            "detail": f"{orient} {hdr} {len(mid_hits)} exact arithmetic midpoints: " + "; ".join(mid_hits[:5])
                        })

            # Pairwise column/row checks within same sheet (constant offset, tail-preserving shift, constant ratio, 1D affine)
            if len(ser_list) >= 2 and len(ser_list) <= 60:
                aligned = []
                for pos, run in ser_list:
                    mp = {x[0]: (x[1], x[2], x[3]) for x in run}
                    vals = np.array([x[1] for x in run], dtype=float)
                    if is_axis_like(vals):
                        continue
                    aligned.append((pos, mp, get_header_text(cells, pos, is_col=(orient == "col"))))
                pair_checked = 0
                for a_i in range(len(aligned)):
                    for b_i in range(a_i + 1, len(aligned)):
                        pair_checked += 1
                        if pair_checked > 900:
                            break
                        pos1, mp1, hdr1 = aligned[a_i]
                        pos2, mp2, hdr2 = aligned[b_i]
                        common = sorted(set(mp1.keys()) & set(mp2.keys()))
                        if len(common) < 4:
                            continue
                        x = np.array([mp1[k][0] for k in common], dtype=float)
                        y = np.array([mp2[k][0] for k in common], dtype=float)
                        dps_x = [mp1[k][1] for k in common]
                        dps_y = [mp2[k][1] for k in common]
                        refs1 = f"{mp1[common[0]][2]}:{mp1[common[-1]][2]}"
                        refs2 = f"{mp2[common[0]][2]}:{mp2[common[-1]][2]}"
                        if np.std(x) < 1e-9 or np.std(y) < 1e-9:
                            continue
                        diff = y - x
                        # Exact constant offset shift (non-zero) on >=4 high-dp cells
                        if np.max(np.abs(diff)) > 1e-6 and sum(1 for dx, dy in zip(dps_x, dps_y) if dx >= 4 and dy >= 4) >= 4:
                            if np.max(np.abs(diff - diff[0])) < 1e-8:
                                findings.append({
                                    "detector": "CONST_OFFSET_SHIFT",
                                    "severity_hint": "HIGH",
                                    "file": fname, "sheet": sname,
                                    "detail": f"{orient} {refs1} ({hdr1}) vs {refs2} ({hdr2}): EXACT constant offset c={diff[0]:+.8g} across n={len(common)} high-dp rows"
                                })
                                continue
                        # Tail-preserving round/integer shifts
                        if sum(1 for dx, dy in zip(dps_x, dps_y) if dx >= 3 and dy >= 3) >= 4:
                            tail_match = 0
                            non_zero_round = 0
                            for xi, yi, dx, dy in zip(x, y, dps_x, dps_y):
                                if dx >= 3 and dy >= 3:
                                    d = yi - xi
                                    if abs(d - round(d, 0)) < 1e-7 or abs(d*10 - round(d*10, 0)) < 1e-7:
                                        tail_match += 1
                                        if abs(d) >= 0.09:
                                            non_zero_round += 1
                            if tail_match >= 4 and non_zero_round >= 2 and tail_match >= 0.75 * len(common):
                                findings.append({
                                    "detector": "TAIL_PRESERVING_INT_SHIFT",
                                    "severity_hint": "HIGH",
                                    "file": fname, "sheet": sname,
                                    "detail": f"{orient} {refs1} ({hdr1}) vs {refs2} ({hdr2}): {tail_match}/{len(common)} tail-preserving round shifts ({non_zero_round} non-zero): diffs={np.round(diff, 6).tolist()[:8]}"
                                })
                                continue
                        # Constant ratio (n >= 6)
                        if len(common) >= 6 and np.all(np.abs(x) > 1e-9) and np.all(np.abs(y) > 1e-9):
                            ratios = y / x
                            mean_r = float(np.mean(ratios))
                            cv_r = float(np.std(ratios) / max(abs(mean_r), 1e-12))
                            if cv_r < 1e-4 and not any(abs(mean_r - tr) < 1e-3 for tr in TRIVIAL_RATIOS):
                                if sum(1 for dx, dy in zip(dps_x, dps_y) if dx >= 3 and dy >= 3) >= 4:
                                    findings.append({
                                        "detector": "CONST_RATIO_SERIES",
                                        "severity_hint": "HIGH",
                                        "file": fname, "sheet": sname,
                                        "detail": f"{orient} {refs1} ({hdr1}) vs {refs2} ({hdr2}): constant ratio k={mean_r:.6g} (CV={cv_r:.2e}, n={len(common)})"
                                    })
                                    continue
                        # 1D affine synthesis (n >= 7)
                        if len(common) >= 7 and sum(1 for dx, dy in zip(dps_x, dps_y) if dx >= 3 and dy >= 3) >= 5:
                            r_val, _ = stats.pearsonr(x, y)
                            if abs(r_val) > 0.99999:
                                slope, intercept = np.polyfit(x, y, 1)
                                max_res = float(np.max(np.abs(y - (slope * x + intercept))))
                                if max_res < 1e-4 * float(np.std(y)) and not (abs(slope - 1.0) < 1e-4 and abs(intercept) < 1e-4):
                                    findings.append({
                                        "detector": "AFFINE_1D_SYNTHESIS",
                                        "severity_hint": "HIGH",
                                        "file": fname, "sheet": sname,
                                        "detail": f"{orient} {refs1} ({hdr1}) vs {refs2} ({hdr2}): y={slope:.6g}*x+{intercept:.6g}, |r|={abs(r_val):.8f}, max_res={max_res:.2e}, n={len(common)}"
                                    })

        # 5. Calibrated keyboard-walk decimal pairs on sheet
        adj_cnt = 0
        asc_cnt = 0
        tot_pairs = 0
        for (r, c), info in cells.items():
            if info["is_num"] and info["f"] is None and info["dp"] >= 2:
                s = info["raw_v"]
                if "." in s and "e" not in s.lower():
                    frac = s.split(".", 1)[1]
                    if len(frac) == 2 and frac.isdigit():
                        d1, d2 = int(frac[0]), int(frac[1])
                        tot_pairs += 1
                        if abs(d1 - d2) <= 1:
                            adj_cnt += 1
                        if d2 == d1 + 1:
                            asc_cnt += 1
        if tot_pairs >= 25:
            p_adj = stats.binomtest(adj_cnt, tot_pairs, 0.28, alternative="greater").pvalue
            p_asc = stats.binomtest(asc_cnt, tot_pairs, 0.08, alternative="greater").pvalue
            if p_adj < 1e-10 or p_asc < 1e-10:
                findings.append({
                    "detector": "KEYBOARD_WALK_SEQ",
                    "severity_hint": "MED",
                    "file": fname, "sheet": sname,
                    "detail": f"n={tot_pairs} 2-dp cells: adj={adj_cnt} (p={p_adj:.2e}), asc={asc_cnt} (p={p_asc:.2e})"
                })

    # 6. Cross-group/sheet exact block cloning summary
    clone_hits = []
    for key, occs in block_index.items():
        # Filter distinct locations (ignore same sheet same orient adjacent overlapping windows)
        uniq = []
        seen_loc = set()
        for o in occs:
            loc = (o[0], o[1], o[3])
            if loc not in seen_loc:
                seen_loc.add(loc)
                uniq.append(o)
        if len(uniq) >= 2:
            clone_hits.append((len(uniq), uniq))
    if clone_hits:
        clone_hits.sort(key=lambda x: -x[0])
        reported = 0
        seen_pair = set()
        for cnt, uniq in clone_hits:
            pair_sig = (uniq[0][0], uniq[0][3], uniq[1][0], uniq[1][3])
            if pair_sig in seen_pair:
                continue
            seen_pair.add(pair_sig)
            findings.append({
                "detector": "EXACT_CLONE_BLOCK",
                "severity_hint": "HIGH",
                "file": fname, "sheet": f"{uniq[0][0]} <-> {uniq[1][0]}",
                "detail": f"{uniq[0][1]} {uniq[0][3]} ({uniq[0][2]}) == {uniq[1][1]} {uniq[1][3]} ({uniq[1][2]}): vals={uniq[0][4]}"
            })
            reported += 1
            if reported >= 8:
                break

    return findings

# ---------------------------------------------------------------------------
# Closed-form clinical/ML XML rules + ICLAC v14
# ---------------------------------------------------------------------------
def strip_xml_text(elem):
    return re.sub(r"\s+", " ", "".join(elem.itertext())).strip()

def scan_xml_closedform_and_iclac(xml_path):
    findings = []
    iclac_hits = []
    if not xml_path or not Path(xml_path).exists():
        return findings, iclac_hits
    try:
        raw = Path(xml_path).read_text(encoding="utf-8", errors="ignore")
        root = ET.fromstring(raw)
    except Exception:
        return findings, iclac_hits

    full_text = strip_xml_text(root)
    full_lower = full_text.lower()

    # Extract Methods section text for ICLAC
    methods_texts = []
    for sec in root.iter():
        if sec.tag.split("}")[-1] == "sec":
            title_el = sec.find("title")
            t = strip_xml_text(title_el).lower() if title_el is not None else ""
            if any(k in t for k in ("method", "material", "cell culture", "experimental")):
                methods_texts.append(strip_xml_text(sec))
    methods_txt = " ".join(methods_texts) if methods_texts else full_text

    # Check ICLAC v14 Table-1
    disclosed = bool(re.search(r"(misidentif|contaminat.{0,25}hela|hela.{0,25}contaminat|iclac|no\s+authentic|str\s+authent|str\s+profil|short\s+tandem\s+repeat)", full_lower))
    found_lines = []
    for line, (iclac_id, contam) in ICLAC_TABLE1.items():
        if re.search(rf"(?<![A-Za-z0-9]){re.escape(line)}(?![A-Za-z0-9])", methods_txt):
            # Exclude obvious non-cell-line abbreviations like 'KB' (kilobase), 'L02' in model codes, etc.
            if line == "KB":
                if not re.search(r"\bKB\s+(cells?|cell\s+line)\b", methods_txt, re.I):
                    continue
            if line in ("L02", "LO2", "L-02"):
                if not re.search(rf"\b{re.escape(line)}\b.{{0,40}}(cell|liver|hepato|rpmi|dmem)", methods_txt, re.I):
                    continue
            found_lines.append(f"{line} ({iclac_id}: {contam})")
    if found_lines and not disclosed:
        iclac_hits.append({
            "detector": "ICLAC_TABLE1_UNDISCLOSED",
            "tier": "L2",
            "lines": sorted(set(found_lines)),
            "disclosed": False,
        })

    # Closed-form clinical/ML rules in prose + tables
    # 1. fraction_pct_mismatch: e.g. 12/45 (35.6%)
    frac_seen = 0
    for m in re.finditer(r"\b(\d{1,4})\s*/\s*(\d{1,4})\s*\(\s*(\d{1,3}(?:\.\d+)?)\s*%\s*\)", full_text):
        k, n, p = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if n < 10 or k > n or p > 100.0:
            continue
        expected = 100.0 * k / n
        # Rounding tolerance based on decimal places of reported p
        dp = len(m.group(3).split(".")[1]) if "." in m.group(3) else 0
        tol = 0.6 if dp == 0 else (0.15 if dp >= 1 else 0.6)
        tol = max(tol, 0.55) if dp == 0 else max(0.15, 0.1 + 0.05)
        if abs(expected - p) > max(1.5, tol):  # high-precision gate (>1.5% discrepancy)
            ctx = full_text[max(0, m.start()-40):min(len(full_text), m.end()+40)]
            findings.append({
                "detector": "fraction_pct_mismatch",
                "severity_hint": "MED",
                "detail": f"{k}/{n} = {expected:.2f}% vs reported {p}% (diff={p-expected:+.2f} pp) | '{ctx}'"
            })
            frac_seen += 1
            if frac_seen >= 5:
                break

    # 2. effect_outside_ci: e.g. OR = 1.45 (95% CI: 1.52–2.10)
    ci_seen = 0
    ci_pat = re.compile(
        r"\b(OR|HR|RR|aOR|aHR|aRR)\s*(?:=|:|of|was)?\s*(\d+(?:\.\d+)?)\s*"
        r"\(\s*(?:95%\s*CI\s*[:=,]?\s*)?(\d+(?:\.\d+)?)\s*(?:-|–|—|to|,)\s*(\d+(?:\.\d+)?)\s*\)",
        re.I
    )
    for m in ci_pat.finditer(full_text):
        est_name, est_s, lo_s, hi_s = m.group(1), m.group(2), m.group(3), m.group(4)
        est, lo, hi = float(est_s), float(lo_s), float(hi_s)
        if lo >= hi or est <= 0 or lo <= 0:
            continue
        if est < lo - 1e-4 or est > hi + 1e-4:
            ctx = full_text[max(0, m.start()-30):min(len(full_text), m.end()+30)]
            findings.append({
                "detector": "effect_outside_ci",
                "severity_hint": "HIGH",
                "detail": f"{est_name}={est} outside [{lo}, {hi}] | '{ctx}'"
            })
            ci_seen += 1
            if ci_seen >= 5:
                break

    # 3. Youden index, accuracy_outside_sens_spec, f1_exceeds_harmonic_bound in sentences & table rows
    chunks = []
    for tw in root.iter():
        if tw.tag.split("}")[-1] == "tr":
            chunks.append(" | ".join(strip_xml_text(td) for td in tw if td.tag.split("}")[-1] in ("td", "th")))
    for sent in re.split(r"(?<=[.!?])\s+", full_text):
        if any(k in sent.lower() for k in ("youden", "f1", "sensitivity", "specificity")):
            chunks.append(sent[:500])

    cf_cnt = 0
    for ch in chunks:
        cl = ch.lower()
        # Youden
        my = re.search(r"youden(?:\s+index)?\s*(?:=|of|was|:)?\s*(0?\.\d+|\d+(?:\.\d+)?)", cl)
        ms = re.search(r"sensitivit\w*\s*(?:=|of|was|:)?\s*(\d+(?:\.\d+)?)\s*(%)?", cl)
        mp = re.search(r"specificit\w*\s*(?:=|of|was|:)?\s*(\d+(?:\.\d+)?)\s*(%)?", cl)
        if my and ms and mp:
            y_val = float(my.group(1))
            sens = float(ms.group(1)) / (100.0 if (ms.group(2) or float(ms.group(1)) > 1.0) else 1.0)
            spec = float(mp.group(1)) / (100.0 if (mp.group(2) or float(mp.group(1)) > 1.0) else 1.0)
            if 0 <= sens <= 1 and 0 <= spec <= 1 and 0 <= y_val <= 1:
                exp_y = sens + spec - 1.0
                if abs(y_val - exp_y) > 0.02:
                    findings.append({
                        "detector": "youden_mismatch",
                        "severity_hint": "MED",
                        "detail": f"Youden={y_val:.3f} vs Sens({sens:.3f})+Spec({spec:.3f})-1={exp_y:.3f} | '{ch[:160]}'"
                    })
                    cf_cnt += 1
        # Accuracy outside [min(Sens, Spec), max(Sens, Spec)]
        ma = re.search(r"accurac\w*\s*(?:=|of|was|:)?\s*(\d+(?:\.\d+)?)\s*(%)?", cl)
        if ma and ms and mp:
            acc = float(ma.group(1)) / (100.0 if (ma.group(2) or float(ma.group(1)) > 1.0) else 1.0)
            sens = float(ms.group(1)) / (100.0 if (ms.group(2) or float(ms.group(1)) > 1.0) else 1.0)
            spec = float(mp.group(1)) / (100.0 if (mp.group(2) or float(mp.group(1)) > 1.0) else 1.0)
            if 0 <= acc <= 1 and 0 <= sens <= 1 and 0 <= spec <= 1:
                lo_b, hi_b = min(sens, spec), max(sens, spec)
                if acc < lo_b - 0.015 or acc > hi_b + 0.015:
                    findings.append({
                        "detector": "accuracy_outside_sens_spec",
                        "severity_hint": "HIGH",
                        "detail": f"Acc={acc:.3f} outside [{lo_b:.3f}, {hi_b:.3f}] | '{ch[:160]}'"
                    })
                    cf_cnt += 1
        # F1 exceeds harmonic bound
        mf = re.search(r"\bf1(?:-score|\s+score)?\s*(?:=|of|was|:)?\s*(\d+(?:\.\d+)?)\s*(%)?", cl)
        mpr = re.search(r"\bprecision\s*(?:=|of|was|:)?\s*(\d+(?:\.\d+)?)\s*(%)?", cl)
        mrc = re.search(r"\brecall\s*(?:=|of|was|:)?\s*(\d+(?:\.\d+)?)\s*(%)?", cl)
        if mf and mpr and mrc:
            f1 = float(mf.group(1)) / (100.0 if (mf.group(2) or float(mf.group(1)) > 1.0) else 1.0)
            pr = float(mpr.group(1)) / (100.0 if (mpr.group(2) or float(mpr.group(1)) > 1.0) else 1.0)
            rc = float(mrc.group(1)) / (100.0 if (mrc.group(2) or float(mrc.group(1)) > 1.0) else 1.0)
            if 0 < f1 <= 1 and 0 < pr <= 1 and 0 < rc <= 1:
                exp_f1 = 2 * pr * rc / (pr + rc)
                hb = 2 * max(pr, rc) / (1 + max(pr, rc))
                if f1 > hb + 0.015 or abs(f1 - exp_f1) > 0.025:
                    findings.append({
                        "detector": "f1_exceeds_harmonic_bound",
                        "severity_hint": "HIGH",
                        "detail": f"F1={f1:.3f} vs 2PR/(P+R)={exp_f1:.3f} (bound={hb:.3f}) | '{ch[:160]}'"
                    })
                    cf_cnt += 1
        if cf_cnt >= 6:
            break

    return findings, iclac_hits

import signal

class ScanTimeout(Exception):
    pass

def _alarm_handler(signum, frame):
    raise ScanTimeout()

def main():
    signal.signal(signal.SIGALRM, _alarm_handler)
    papers = META["papers"]
    all_results = []
    t0 = time.time()
    for idx, rec in enumerate(papers, 1):
        excel_findings = []
        wb_meta = []
        file_hashes = {}
        for fp in rec.get("excel_files", []):
            signal.alarm(20)
            try:
                wb = parse_xlsx_raw(fp)
                wb_meta.append({"file": wb["file"], "sha256": wb["sha256"], "metadata": wb["metadata"], "n_sheets": len(wb["sheets"]), "n_comments": len(wb["comments"])})
                if wb["sha256"]:
                    file_hashes.setdefault(wb["sha256"], []).append(wb["file"])
                excel_findings.extend(scan_workbook(wb))
            except ScanTimeout:
                wb_meta.append({"file": Path(fp).name, "timeout": True})
                print(f"  [TIMEOUT >20s] paper {idx} {rec['pmcid']} {Path(fp).name}", flush=True)
            except Exception as e:
                wb_meta.append({"file": Path(fp).name, "error": str(e)[:100]})
            finally:
                signal.alarm(0)

        xml_cf, iclac_hits = scan_xml_closedform_and_iclac(rec.get("xml_path", ""))
        all_results.append({
            "hub_id": rec["hub_id"],
            "stratum": rec["stratum"],
            "pmid": rec["pmid"],
            "pmcid": rec["pmcid"],
            "doi": rec["doi"],
            "pub_year": rec["pub_year"],
            "journal": rec["journal"],
            "title": rec["title"],
            "first_author": rec["first_author"],
            "last_author": rec["last_author"],
            "pi_name": rec["pi_name"],
            "institution": rec["institution"],
            "author_role": rec["author_role"],
            "has_xml": rec.get("has_xml", False),
            "n_excel": rec["n_excel"],
            "comments_corr": rec.get("comments_corr", []),
            "wb_meta": wb_meta,
            "excel_findings": excel_findings,
            "xml_closedform_findings": xml_cf,
            "iclac_hits": iclac_hits,
        })
        if idx % 10 == 0 or idx >= 80 or idx == len(papers):
            n_ex_flag = sum(1 for x in all_results if any(f["severity_hint"] == "HIGH" for f in x["excel_findings"]))
            n_cf_flag = sum(1 for x in all_results if x["xml_closedform_findings"])
            n_ic_flag = sum(1 for x in all_results if x["iclac_hits"])
            print(f"Scanned {idx}/{len(papers)} ({time.time()-t0:.1f}s) | excel_HIGH={n_ex_flag} | xml_cf={n_cf_flag} | iclac={n_ic_flag}", flush=True)

    out_path = OUT_DIR / "scan_candidates.json"
    out_path.write_text(json.dumps(all_results, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"SAVED {out_path}", flush=True)

if __name__ == "__main__":
    main()

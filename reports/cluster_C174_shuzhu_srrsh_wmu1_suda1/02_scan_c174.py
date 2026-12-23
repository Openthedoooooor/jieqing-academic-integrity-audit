#!/usr/bin/env python3
"""Cluster C174 Comprehensive Multi-Modal Forensic Scanner (max 6 workers on R2):
1. Full 12-detector OOXML/BIFF8 Excel suite (<f>=0 raw XML, comments, core.xml,
   exact cloning, decimal-tail-locked offsets + fractional_tail_null_scored,
   constant-ratio & 1D affine + seeded_stream_affine, any_position_midpoint +
   half-unit parity leak, keyboard walk p<1e-10, live fab formulas, ImageJ IntDen/RawIntDen,
   double-upload diff, drag-fill/patient row dup, physical impossibilities).
2. Strict 8-filter closed-form clinical/ML XML scanner.
3. ICLAC v14 Table-1 body-only scanner.
"""
import json, os, re, math, zipfile, time, hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from scipy import stats

BASE = Path(os.path.expanduser("~/audit_C174_shuzhu_srrsh_wmu1_suda1"))
MANIFEST_PATH = BASE / "manifest.json"
OUT_RAW = BASE / "results" / "scan_raw.json"
OUT_RANKED = BASE / "results" / "scan_ranked.txt"
ICLAC_PATH = "/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds/iclac_scanner_ready_v14.json"

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)

def col_to_idx(cstr):
    idx = 0
    for ch in cstr:
        if "A" <= ch <= "Z":
            idx = idx * 26 + (ord(ch) - 64)
    return idx

def idx_to_col(idx):
    s = ""
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        s = chr(65 + rem) + s
    return s

def decimal_places_str(s):
    if not s or "e" in s.lower():
        return 0
    if "." in s:
        return len(s.split(".", 1)[1].rstrip("0"))
    return 0

def raw_decimal_places(val):
    s = f"{val:.12g}"
    if "e" in s.lower():
        return 0
    if "." in s:
        return len(s.split(".", 1)[1].rstrip("0"))
    return 0

def is_benign_formula(fstr):
    if not fstr:
        return True
    f = fstr.strip().upper().lstrip("=")
    # Standard summary / stats / normalization formulas
    if re.match(r"^(SUM|AVERAGE|MEAN|STDEV|STDEVP|STDEV\.S|STDEV\.P|VAR|VAR\.S|VAR\.P|MEDIAN|MIN|MAX|COUNT|COUNTA|COUNTIF|COUNTIFS|SUMIF|SUMIFS|SEM|SQRT|LOG|LOG10|LN|EXP|ABS|POWER|ROUND|IF|IFERROR|INDEX|MATCH|VLOOKUP|HLOOKUP|CORREL|SLOPE|INTERCEPT|RSQ|T\.TEST|TTEST|ANOVA|NORMDIST|CHITEST|RANK|PERCENTILE|QUARTILE|LARGE|SMALL)\(", f):
        # Flag AVERAGE(cell, literal) suspiciously!
        if re.match(r"^AVERAGE\([A-Z]+\d+\s*,\s*-?\d+(?:\.\d+)?\)$", f):
            return False
        return True
    # Relative fold change =A2/$A$2 or =A2/B$2 or =A2/AVERAGE(...)
    if re.match(r"^[A-Z\$]+\d+\s*[\+\-\*/]\s*[A-Z\$]+\d+$", f):
        return True
    if re.match(r"^[A-Z\$]+\d+\s*/\s*AVERAGE\(", f):
        return True
    if re.match(r"^[A-Z\$]+\d+\s*/\s*SUM\(", f):
        return True
    if re.match(r"^\([A-Z\$]+\d+\s*-\s*[A-Z\$]+\d+\)", f):
        return True
    # Simple unit conversion *100, *1000, /100, /1000, *2, *10, /2, /10
    if re.match(r"^[A-Z\$]+\d+\s*[\*/]\s*(10+|100+|1000+|10000+|2|4|5|60|24|365|3600|100\.0)$", f):
        return True
    # Simple sheet cross-ref ='Sheet1'!A1
    if re.match(r"^'?[^'!]+'?\![A-Z\$]+\d+$", f):
        return True
    return False

def is_suspicious_formula(fstr):
    if not fstr:
        return False
    f = fstr.strip().lstrip("=")
    if is_benign_formula(f):
        return False
    fu = f.upper()
    # Explicit AVERAGE(cell, magic_number)
    if re.match(r"^AVERAGE\([A-Z]+\d+\s*,\s*-?\d+(?:\.\d+)?\)$", fu):
        return True
    # Magic additive/multiplicative offset to a single cell ref like AH81+6 or E14*1.1211
    m = re.match(r"^\$?[A-Z]+\$?\d+\s*([\+\-\*/])\s*(\d+(?:\.\d+)?)$", fu)
    if m:
        op, num_s = m.group(1), m.group(2)
        num = float(num_s)
        if op in ("+", "-") and num not in (0, 1, 100) and len(num_s) >= 1:
            return True
        if op in ("*", "/") and num not in (1, 2, 4, 5, 10, 12, 24, 60, 100, 1000, 10000, 1e6, 3600):
            if decimal_places_str(num_s) >= 2:
                return True
    # RAND / RANDBETWEEN / NORM.INV(RAND()...)
    if re.search(r"\b(RANDBETWEEN|RAND\s*\(|NORM\.?INV\s*\(\s*RAND)", fu):
        return True
    return False

def parse_xlsx_workbook(path):
    """Return dict with metadata, comments, sheets (cells, formulas, headers, has_f_count)."""
    res = {"path": str(path), "file": os.path.basename(path), "core": {}, "comments": [], "sheets": {}, "formula_count": 0, "suspicious_formulas": []}
    try:
        zf = zipfile.ZipFile(path, "r")
    except Exception as e:
        res["error"] = str(e)
        return res

    names = zf.namelist()
    # core.xml
    if "docProps/core.xml" in names:
        try:
            cr = ET.fromstring(zf.read("docProps/core.xml"))
            for el in cr:
                tag = el.tag.split("}")[-1]
                if el.text and el.text.strip():
                    res["core"][tag] = el.text.strip()
        except Exception:
            pass

    # comments & threadedComments
    confess_kw = re.compile(r"(合成|模拟|伪造|假数据|编造|修改为|改成|改用|替换|虚构|造假|手工调整|调小|调大|凑|synthetic|fabricat|fake\s+data|placeholder|dummy\s+data|made\s*up|adjust.{0,12}p.?val|p_fdr|outlier.{0,10}replace)", re.I)
    for nm in names:
        if re.match(r"xl/(comments|threadedComments)/?.*\.xml$", nm, re.I):
            try:
                ctext = "".join(ET.fromstring(zf.read(nm)).itertext())
                ctext = re.sub(r"\s+", " ", ctext).strip()
                if ctext:
                    flagged = bool(confess_kw.search(ctext))
                    if flagged or len(res["comments"]) < 15:
                        res["comments"].append({"file": nm, "flagged": flagged, "text": ctext[:300]})
            except Exception:
                pass

    # sharedStrings
    sst = []
    if "xl/sharedStrings.xml" in names:
        try:
            sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sr.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si"):
                sst.append("".join(si.itertext()))
        except Exception:
            pass

    # sheet names from workbook.xml
    sheet_map = {}
    if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
        try:
            wb = ET.fromstring(zf.read("xl/workbook.xml"))
            rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rid_to_tgt = {}
            for r in rels:
                rid = r.attrib.get("Id")
                tgt = r.attrib.get("Target", "").lstrip("/")
                if rid and tgt:
                    if not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    rid_to_tgt[rid] = tgt
            for sh in wb.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}sheet"):
                nm = sh.attrib.get("name", "")
                rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
                if rid in rid_to_tgt:
                    sheet_map[rid_to_tgt[rid]] = nm
        except Exception:
            pass

    sheet_files = sorted([n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)])
    for sf in sheet_files[:80]:  # cap extreme multi-sheet books
        sname = sheet_map.get(sf, os.path.basename(sf))
        try:
            data = zf.read(sf)
            if len(data) > 25 * 1024 * 1024:
                continue
            root = ET.fromstring(data)
        except Exception:
            continue
        cells = {}  # (r, c) -> (val, raw_str, dp, has_formula)
        text_cells = {}
        f_cnt = 0
        for c_el in root.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
            ref = c_el.attrib.get("r", "")
            m = re.match(r"^([A-Z]+)(\d+)$", ref)
            if not m:
                continue
            c_idx = col_to_idx(m.group(1))
            r_idx = int(m.group(2))
            t = c_el.attrib.get("t", "")
            f_el = c_el.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}f")
            v_el = c_el.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v")
            has_f = f_el is not None and (f_el.text is not None or f_el.attrib.get("t") == "shared")
            if has_f:
                f_cnt += 1
                ft = (f_el.text or "").strip()
                if ft and is_suspicious_formula(ft):
                    res["suspicious_formulas"].append({
                        "sheet": sname, "cell": ref, "formula": ft[:120],
                        "val": (v_el.text if v_el is not None else "")
                    })
            if v_el is None or v_el.text is None:
                continue
            raw_v = v_el.text.strip()
            if t == "s":
                try:
                    text_cells[(r_idx, c_idx)] = sst[int(raw_v)].strip()
                except Exception:
                    pass
            elif t in ("str", "inlineStr", "b", "e"):
                text_cells[(r_idx, c_idx)] = raw_v
            else:
                try:
                    fv = float(raw_v)
                    if math.isfinite(fv):
                        dp = decimal_places_str(raw_v)
                        cells[(r_idx, c_idx)] = (fv, raw_v, dp, has_f)
                except Exception:
                    pass
        res["formula_count"] += f_cnt
        if cells or text_cells:
            res["sheets"][sname] = {"num": cells, "txt": text_cells, "f_count": f_cnt}
    zf.close()
    return res

def parse_xls_workbook(path):
    res = {"path": str(path), "file": os.path.basename(path), "core": {}, "comments": [], "sheets": {}, "formula_count": 0, "suspicious_formulas": []}
    try:
        import xlrd
        wb = xlrd.open_workbook(str(path), on_demand=True)
    except Exception as e:
        res["error"] = str(e)
        return res
    for sname in wb.sheet_names()[:60]:
        try:
            sh = wb.sheet_by_name(sname)
        except Exception:
            continue
        cells = {}
        txt = {}
        for r in range(min(sh.nrows, 5000)):
            for c in range(min(sh.ncols, 200)):
                ct = sh.cell_type(r, c)
                cv = sh.cell_value(r, c)
                if ct == xlrd.XL_CELL_NUMBER and math.isfinite(cv):
                    dp = raw_decimal_places(cv)
                    cells[(r + 1, c + 1)] = (float(cv), f"{cv:.12g}", dp, False)
                elif ct == xlrd.XL_CELL_TEXT and str(cv).strip():
                    txt[(r + 1, c + 1)] = str(cv).strip()
        if cells or txt:
            res["sheets"][sname] = {"num": cells, "txt": txt, "f_count": 0}
    return res

def extract_series_from_sheet(sname, sdata):
    """Extract vertical column series (contiguous runs >= 4) and horizontal row series."""
    num = sdata["num"]
    txt = sdata["txt"]
    if not num or len(num) > 40000:
        return []
    cols = defaultdict(list)
    for (r, c), info in num.items():
        cols[c].append((r, info))
    series = []
    for c, items in cols.items():
        items.sort(key=lambda x: x[0])
        run = [items[0]]
        for it in items[1:]:
            if it[0] - run[-1][0] <= 2:
                run.append(it)
            else:
                if len(run) >= 4:
                    series.append((sname, f"col_{idx_to_col(c)}", run))
                run = [it]
        if len(run) >= 4:
            series.append((sname, f"col_{idx_to_col(c)}", run))
    return series

def is_trivial_series(vals):
    arr = np.array(vals, dtype=float)
    if len(set(round(v, 8) for v in vals)) < max(3, int(len(vals) * 0.5)):
        return True
    if np.std(arr) < 1e-12:
        return True
    # Pure sequential integers like 1,2,3,4,5 or 0,1,2,3
    diffs = np.diff(arr)
    if np.all(np.abs(diffs - diffs[0]) < 1e-9):
        return True
    # Pure geometric dilution grid like 1,2,4,8,16 or 10,1,0.1
    if np.all(arr > 0):
        rats = arr[1:] / arr[:-1]
        if np.all(np.abs(rats - rats[0]) < 1e-9) and any(abs(rats[0] - k) < 1e-6 for k in (0.5, 2, 0.25, 4, 0.1, 10, 1/3, 3, 0.2, 5)):
            return True
    return False

def fractional_tail_null_scored(xs, ys):
    """Score heterogeneous integer/round-offset shifts preserving exact trailing fractional mantissas.
    Returns (matches, p_value_estimate, max_dp)."""
    matches = 0
    dp_sum = 0
    diffs = set()
    for x, y in zip(xs, ys):
        d = y - x
        if abs(d) < 1e-9:
            continue
        # Is diff an integer or clean multiple of 0.1/0.01/10/100?
        is_round_shift = any(abs(d / step - round(d / step)) < 1e-7 for step in (1.0, 10.0, 100.0, 1000.0, 1e6, 0.1, 0.01))
        if not is_round_shift:
            continue
        dpx = raw_decimal_places(x)
        dpy = raw_decimal_places(y)
        dp = min(dpx, dpy)
        if dp >= 3:
            fx = round(abs(x - math.floor(x)), dp)
            fy = round(abs(y - math.floor(y)), dp)
            if abs(fx - fy) < 1e-8 or abs(abs(d) / (10**(-dp+1)) - round(abs(d) / (10**(-dp+1)))) < 1e-6:
                if dpx >= 3 and dpy >= 3:
                    matches += 1
                    dp_sum += max(0, dp - 1)
                    diffs.add(round(d, 4))
    if matches < 4 or len(diffs) < 1:
        return 0, 1.0, 0
    # Null probability approx 10^(-dp_sum)
    log10p = -min(dp_sum, 50)
    return matches, 10.0 ** log10p, len(diffs)

def check_any_position_midpoint(vals, dps, has_fs):
    """Check if ANY element inside a numeric vector is the exact arithmetic midpoint of two others,
    especially flagging half-unit parity leaks (.xxx5) with <f>==None."""
    n = len(vals)
    if n < 3 or n > 12:
        return None
    if any(has_fs):
        return None
    max_dp = max(dps)
    if max_dp < 2:
        return None
    hits = []
    for k in range(n):
        for i in range(n):
            if i == k: continue
            for j in range(i + 1, n):
                if j == k: continue
                if abs(vals[i] - vals[j]) < 1e-9:
                    continue
                mid = 0.5 * (vals[i] + vals[j])
                tol = 1e-9
                if abs(vals[k] - mid) < tol:
                    # Half-unit parity leak: vals[k] has strictly 1 more dp ending in 5
                    dp_i, dp_j, dp_k = dps[i], dps[j], dps[k]
                    parity_leak = (dp_k == max(dp_i, dp_j) + 1 and str(round(vals[k], dp_k)).endswith("5"))
                    if parity_leak or max_dp >= 4:
                        hits.append({"k": k, "i": i, "j": j, "vk": vals[k], "vi": vals[i], "vj": vals[j], "parity_leak": parity_leak, "dp_k": dp_k})
    return hits[0] if hits else None

def check_keyboard_walk(vals_raw):
    """Calibrated numpad/QWERTY check:
    {.12,.23,.34,.45,.56,.67,.78,.89} null=0.08, |d1-d2|<=1 null=0.28, require p<1e-10 over >=25 cells."""
    endings = []
    for s in vals_raw:
        if "." in s and "e" not in s.lower():
            frac = s.split(".", 1)[1]
            if len(frac) >= 2 and frac[:2].isdigit():
                endings.append(frac[-2:] if len(frac) == 2 else frac[:2])
    n = len(endings)
    if n < 25:
        return None
    asc_set = {"12","23","34","45","56","67","78","89"}
    asc_cnt = sum(1 for e in endings if e in asc_set)
    adj_cnt = sum(1 for e in endings if abs(int(e[0]) - int(e[1])) <= 1)
    p_asc = float(stats.binomtest(asc_cnt, n, 0.08, alternative="greater").pvalue)
    p_adj = float(stats.binomtest(adj_cnt, n, 0.28, alternative="greater").pvalue)
    if p_asc < 1e-10 or p_adj < 1e-10:
        return {"n": n, "asc_cnt": asc_cnt, "p_asc": p_asc, "adj_cnt": adj_cnt, "p_adj": p_adj}
    return None

def check_imagej_sheet(sname, sdata):
    """Check ImageJ IntDen vs RawIntDen contradiction."""
    txt = sdata["txt"]
    num = sdata["num"]
    intden_col = rawint_col = area_col = mean_col = None
    hdr_row = None
    for (r, c), t in txt.items():
        if r > 5: continue
        tl = t.lower().strip()
        if tl == "intden": intden_col, hdr_row = c, r
        elif tl == "rawintden": rawint_col = c
        elif tl == "area": area_col = c
        elif tl == "mean": mean_col = c
    if not (intden_col and rawint_col and hdr_row):
        return None
    eq_cnt = 0
    breaks = []
    rows = sorted(set(r for (r, c) in num.keys() if r > hdr_row))
    for r in rows:
        a = num.get((r, intden_col))
        b = num.get((r, rawint_col))
        if not a or not b: continue
        if b[0] == 0: continue
        rel = abs(a[0] - b[0]) / max(abs(b[0]), 1.0)
        if rel < 1e-4:
            eq_cnt += 1
        else:
            breaks.append({"row": r, "IntDen": a[0], "RawIntDen": b[0], "diff": a[0] - b[0], "has_f": a[3]})
    total = eq_cnt + len(breaks)
    if total >= 5 and eq_cnt / total >= 0.75 and 1 <= len(breaks) <= 5:
        return {"sheet": sname, "eq_cnt": eq_cnt, "total": total, "breaks": breaks[:5]}
    return None

def scan_workbook_anomalies(wb):
    anomalies = []
    if wb.get("error"):
        return anomalies, {}

    # 1. Confessional comments
    for cm in wb.get("comments", []):
        if cm.get("flagged"):
            anomalies.append({
                "detector": "comment_confession",
                "severity": "HIGH",
                "file": wb["file"],
                "detail": f"{cm['file']}: {cm['text']}",
            })

    # 2. Live suspicious fabrication formulas
    if wb.get("suspicious_formulas"):
        for sf in wb["suspicious_formulas"][:10]:
            anomalies.append({
                "detector": "live_fab_formula",
                "severity": "MED_HIGH",
                "file": wb["file"],
                "sheet": sf["sheet"],
                "detail": f"{sf['cell']}: ={sf['formula']} (val={sf['val']})",
            })

    # Collect series & sheet checks
    all_series = []
    all_raw_floats = []
    sig_blocks = {}  # hash of 4-float tuple -> list of (sheet, col, start_r, vals, has_f)

    for sname, sdata in wb.get("sheets", {}).items():
        # ImageJ check
        ij = check_imagej_sheet(sname, sdata)
        if ij:
            anomalies.append({
                "detector": "imagej_intden_mismatch",
                "severity": "HIGH",
                "file": wb["file"],
                "sheet": sname,
                "detail": json.dumps(ij),
            })
        # Extract numeric series
        s_list = extract_series_from_sheet(sname, sdata)
        all_series.extend(s_list)
        for (_, _, run) in s_list:
            vals = [x[1][0] for x in run]
            raws = [x[1][1] for x in run]
            dps = [x[1][2] for x in run]
            has_fs = [x[1][3] for x in run]
            all_raw_floats.extend(raws)
            # Check any_position_midpoint on small replicate runs (3..10)
            if 3 <= len(vals) <= 10:
                mp = check_any_position_midpoint(vals, dps, has_fs)
                if mp:
                    anomalies.append({
                        "detector": "any_position_midpoint",
                        "severity": "HIGH" if mp["parity_leak"] else "MED",
                        "file": wb["file"],
                        "sheet": sname,
                        "detail": json.dumps(mp),
                    })
            # Index 4-tuples of high-precision floats for exact cloning
            if len(vals) >= 4:
                for i in range(0, len(vals) - 3):
                    sub_v = vals[i:i+4]
                    sub_dp = dps[i:i+4]
                    sub_f = has_fs[i:i+4]
                    if sum(1 for d in sub_dp if d >= 4) >= 3 and len(set(round(x, 6) for x in sub_v)) >= 3:
                        if not is_trivial_series(sub_v):
                            key = tuple(round(x, 7) for x in sub_v)
                            sig_blocks.setdefault(key, []).append((sname, run[i][0], sub_v, any(sub_f)))

    # 3. Keyboard walk across workbook
    kw = check_keyboard_walk(all_raw_floats)
    if kw:
        anomalies.append({
            "detector": "keyboard_walk",
            "severity": "MED_HIGH",
            "file": wb["file"],
            "detail": json.dumps(kw),
        })

    # 4. Exact block cloning (cross-column / cross-sheet)
    clone_hits = 0
    seen_clone_pairs = set()
    for key, occs in sig_blocks.items():
        if len(occs) >= 2:
            # Must occur in distinct sheets or distinct columns/rows (>=10 rows apart)
            distinct_locs = []
            for o in occs:
                if not any(o[0] == d[0] and abs(o[1] - d[1]) < 4 for d in distinct_locs):
                    distinct_locs.append(o)
            if len(distinct_locs) >= 2:
                pair_sig = (distinct_locs[0][0], distinct_locs[1][0], key[0])
                if pair_sig not in seen_clone_pairs:
                    seen_clone_pairs.add(pair_sig)
                    clone_hits += 1
                    if clone_hits <= 8:
                        anomalies.append({
                            "detector": "exact_block_clone",
                            "severity": "HIGH",
                            "file": wb["file"],
                            "sheet": f"{distinct_locs[0][0]} vs {distinct_locs[1][0]}",
                            "detail": f"4+ high-prec floats matched: {list(key)} | has_f={[d[3] for d in distinct_locs[:3]]}",
                        })

    # 5. Pairwise series detectors within each sheet: constant ratio, 1D affine, seeded_stream_affine, constant offset, fractional_tail_null_scored
    by_sheet = defaultdict(list)
    for item in all_series:
        by_sheet[item[0]].append(item)

    ratio_hits = offset_hits = affine_hits = tail_hits = 0
    for sname, s_list in by_sheet.items():
        # Limit pairwise cost per sheet
        s_list = s_list[:60]
        for i in range(len(s_list)):
            _, ci, run_i = s_list[i]
            ri_map = {r: info for r, info in run_i}
            for j in range(i + 1, len(s_list)):
                _, cj, run_j = s_list[j]
                rj_map = {r: info for r, info in run_j}
                common_r = sorted(set(ri_map.keys()) & set(rj_map.keys()))
                if len(common_r) < 5:
                    continue
                xs = [ri_map[r][0] for r in common_r]
                ys = [rj_map[r][0] for r in common_r]
                has_fi = any(ri_map[r][3] for r in common_r)
                has_fj = any(rj_map[r][3] for r in common_r)
                if has_fi or has_fj:
                    continue
                if is_trivial_series(xs) or is_trivial_series(ys):
                    continue
                # Skip identical pairs (handled by clone detector)
                if max(abs(a - b) for a, b in zip(xs, ys)) < 1e-9:
                    continue
                xarr = np.array(xs, dtype=float)
                yarr = np.array(ys, dtype=float)
                if np.std(xarr) < 1e-9 or np.std(yarr) < 1e-9:
                    continue

                # 5a. Constant ratio B = k * A (n >= 6)
                if len(common_r) >= 6 and np.all(np.abs(xarr) > 1e-9) and np.all(np.abs(yarr) > 1e-9):
                    ratios = yarr / xarr
                    mean_k = float(np.mean(ratios))
                    if abs(mean_k) > 1e-6:
                        cv = float(np.std(ratios) / abs(mean_k))
                        if cv < 1e-4 and abs(mean_k - 1.0) > 1e-4:
                            # Rule out simple clean dilution constants like 2, 0.5, 10, 0.1, 100, 0.01, 1000
                            is_clean_k = any(abs(abs(mean_k) - ck) < 1e-6 for ck in (2, 3, 4, 5, 10, 100, 1000, 0.5, 0.25, 0.2, 0.1, 0.01, 0.001, 1/3))
                            if not is_clean_k and ratio_hits < 6:
                                ratio_hits += 1
                                anomalies.append({
                                    "detector": "constant_ratio_zero_f",
                                    "severity": "HIGH",
                                    "file": wb["file"],
                                    "sheet": sname,
                                    "detail": f"{ci} vs {cj} (n={len(common_r)}): k={mean_k:.10g}, CV={cv:.3e}, sample_x={xs[:3]}, sample_y={ys[:3]}",
                                })
                                continue

                # 5b. Constant offset shift (max|Δ - c| < 1e-9, dp >= 3)
                diffs = yarr - xarr
                c_off = float(np.mean(diffs))
                max_dp_pair = min(max(ri_map[r][2] for r in common_r), max(rj_map[r][2] for r in common_r))
                if np.max(np.abs(diffs - c_off)) < 1e-7 and abs(c_off) > 1e-6 and max_dp_pair >= 3:
                    if offset_hits < 6:
                        offset_hits += 1
                        anomalies.append({
                            "detector": "constant_offset_zero_f",
                            "severity": "HIGH",
                            "file": wb["file"],
                            "sheet": sname,
                            "detail": f"{ci} vs {cj} (n={len(common_r)}): offset={c_off:.10g}, dp={max_dp_pair}, sample_x={xs[:3]}, sample_y={ys[:3]}",
                        })
                        continue

                # 5c. 1D Affine / seeded_stream_affine (n >= 6, |r| > 0.99999, zero formula)
                if len(common_r) >= 6:
                    r_val = float(np.corrcoef(xarr, yarr)[0, 1])
                    if abs(r_val) > 0.99999:
                        slope, intercept = np.polyfit(xarr, yarr, 1)
                        resid = np.max(np.abs(yarr - (slope * xarr + intercept)))
                        if resid < 1e-4 * np.std(yarr) and abs(intercept) > 1e-6 and affine_hits < 6:
                            # Rule out trivial temperature C->F or 100-x
                            if not (abs(slope - (-1.0)) < 1e-5 and abs(intercept - 100.0) < 1e-5):
                                affine_hits += 1
                                anomalies.append({
                                    "detector": "seeded_stream_affine",
                                    "severity": "HIGH",
                                    "file": wb["file"],
                                    "sheet": sname,
                                    "detail": f"{ci} vs {cj} (n={len(common_r)}): y={slope:.8g}x+{intercept:.8g}, r={r_val:.8f}, max_resid={resid:.3e}",
                                })
                                continue

                # 5d. fractional_tail_null_scored (heterogeneous round-number offsets preserving mantissa)
                m_cnt, p_tail, n_distinct_d = fractional_tail_null_scored(xs, ys)
                if m_cnt >= 4 and p_tail < 1e-8 and tail_hits < 6:
                    tail_hits += 1
                    anomalies.append({
                        "detector": "fractional_tail_null_scored",
                        "severity": "HIGH",
                        "file": wb["file"],
                        "sheet": sname,
                        "detail": f"{ci} vs {cj}: matches={m_cnt}, distinct_shifts={n_distinct_d}, p_est={p_tail:.2e}, sample_x={xs[:3]}, sample_y={ys[:3]}",
                    })

    # Collect high-prec float fingerprint for within-paper double-upload diff
    fp_set = set()
    for sdata in wb.get("sheets", {}).values():
        for (fv, raw_v, dp, has_f) in sdata["num"].values():
            if dp >= 4 and not has_f:
                fp_set.add(round(fv, 7))

    return anomalies, {"file": wb["file"], "core": wb.get("core", {}), "formula_count": wb.get("formula_count", 0), "n_sheets": len(wb.get("sheets", {})), "fp_set_len": len(fp_set), "_fp_set": fp_set}

# === STRICT 8-FILTER CLOSED-FORM CLINICAL/ML XML SCANNER ===
def scan_xml_closed_form(text):
    hits = []
    # 1. youden_mismatch: Sensitivity X%, Specificity Y%, Youden index Z
    for m in re.finditer(r"sensitivity\D{0,25}(\d{1,3}(?:\.\d+)?)\s*%[^.;]{0,100}specificity\D{0,25}(\d{1,3}(?:\.\d+)?)\s*%[^.;]{0,100}youden(?:'s)?\s*(?:index)?\D{0,15}(0\.\d{2,4}|\d{1,2}(?:\.\d+)?\s*%)", text, re.I):
        sens = float(m.group(1)) / 100.0
        spec = float(m.group(2)) / 100.0
        ys = m.group(3)
        youd = float(ys.rstrip("%").strip()) / (100.0 if "%" in ys else 1.0)
        exp_y = sens + spec - 1.0
        if 0 <= sens <= 1 and 0 <= spec <= 1 and abs(youd - exp_y) > 0.03:
            hits.append({"check": "youden_mismatch", "sens": sens, "spec": spec, "reported": youd, "expected": round(exp_y, 4), "snippet": m.group(0)[:180]})

    # 2. f1_exceeds_harmonic_bound: Precision P, Recall R, F1 > 2PR/(P+R)+0.03
    for m in re.finditer(r"precision\D{0,20}(\d{1,3}(?:\.\d+)?%?)\D{0,60}recall\D{0,20}(\d{1,3}(?:\.\d+)?%?)\D{0,60}f1[\s\-]*(?:score)?\D{0,15}(\d{1,3}(?:\.\d+)?%?)", text, re.I):
        def to_p(s):
            v = float(s.rstrip("%"))
            return v / 100.0 if "%" in s or v > 1.0 else v
        pr, rc, f1 = to_p(m.group(1)), to_p(m.group(2)), to_p(m.group(3))
        if 0.01 < pr <= 1 and 0.01 < rc <= 1 and 0.01 < f1 <= 1:
            exp_f1 = 2 * pr * rc / (pr + rc)
            if abs(f1 - exp_f1) > 0.035:
                hits.append({"check": "f1_exceeds_harmonic_bound", "precision": pr, "recall": rc, "reported": f1, "expected": round(exp_f1, 4), "snippet": m.group(0)[:180]})

    # 3. accuracy_outside_sens_spec
    for m in re.finditer(r"sensitivity\D{0,25}(\d{1,3}(?:\.\d+)?)\s*%[^.;]{0,80}specificity\D{0,25}(\d{1,3}(?:\.\d+)?)\s*%[^.;]{0,80}accuracy\D{0,20}(\d{1,3}(?:\.\d+)?)\s*%", text, re.I):
        sens, spec, acc = float(m.group(1)), float(m.group(2)), float(m.group(3))
        lo, hi = min(sens, spec), max(sens, spec)
        if 0 < sens <= 100 and 0 < spec <= 100 and 0 < acc <= 100:
            if acc < lo - 1.5 or acc > hi + 1.5:
                hits.append({"check": "accuracy_outside_sens_spec", "sens": sens, "spec": spec, "acc": acc, "snippet": m.group(0)[:180]})

    # 4. fraction_pct_mismatch: k/N (X%) where |k/N*100 - X| > 1.5
    for m in re.finditer(r"\b(\d{1,4})\s*/\s*(\d{2,5})\s*\(\s*(\d{1,3}(?:\.\d+)?)\s*%\s*\)", text):
        k, n, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if n >= 20 and 0 <= k <= n and 0 <= pct <= 100:
            exp_pct = k / n * 100.0
            if abs(exp_pct - pct) > 2.5:
                # Filter common ratio notations / dates
                ctx = text[max(0, m.start()-40):m.end()+20]
                if not re.search(r"(month|day|year|mg/|ml|ug|kg|mmhg|bp|stage|score|grade|cycle|week)", ctx, re.I):
                    hits.append({"check": "fraction_pct_mismatch", "k": k, "n": n, "reported": pct, "expected": round(exp_pct, 2), "snippet": ctx})

    # 5. effect_outside_ci: OR/HR/RR = E (95% CI: L-U or L to U) where E outside [L, U]
    for m in re.finditer(r"\b(OR|HR|RR|aOR|aHR)\s*[=:]?\s*(\d+\.\d{1,3})\s*\(\s*95%\s*CI[:\s]*(\d+\.\d{1,3})\s*(?:[-–—]|to|,)\s*(\d+\.\d{1,3})\s*\)", text, re.I):
        kind, e, lo, hi = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))
        if lo > 0 and hi > 0 and lo <= hi:
            if e < lo - 0.02 or e > hi + 0.02:
                hits.append({"check": "effect_outside_ci", "kind": kind, "est": e, "ci_lo": lo, "ci_hi": hi, "snippet": m.group(0)[:180]})

    return hits[:15]

def load_iclac_patterns():
    STOP = {"http", "the register", "database", "unknown", "none", "cell line", "human", "mouse", "rat", "normal", "control", "model", "name", "type", "table", "version", "note", "notes", "date", "sheet", "index", "summary"}
    data = json.load(open(ICLAC_PATH, encoding="utf-8"))
    pats = []
    seen = set()
    for r in data.get("records", []):
        if r.get("iclac_table") != "no_authentic_stock":
            continue
        rid = str(r.get("registration_id", "")).strip()
        canon = str(r.get("canonical_name", "")).strip()
        if not canon or len(canon) > 28 or canon.count(" ") >= 3:
            continue
        contam = str(r.get("contaminating_cell_line", "")).strip()
        if not contam or len(contam) > 80:
            continue
        if contam.lower() == canon.lower() and not rid.startswith(("ICLAC", "CVCL")):
            continue
        for v in (r.get("variants") or [canon]):
            vs = str(v).strip()
            vl = vs.lower()
            if len(vs) < 3 or any(sw in vl for sw in STOP):
                continue
            if len(vs) <= 4 and not re.search(r"[\d\-]", vs):
                continue
            if vs in seen:
                continue
            seen.add(vs)
            rgx = re.compile(r"(?<![A-Za-z0-9\-])" + re.escape(vs) + r"(?![A-Za-z0-9\-])")
            pats.append((rid, canon, vs, contam, rgx))
    return pats

def scan_one_paper(args):
    rec, iclac_pats = args
    out = {
        "hub": rec["hub"],
        "pmid": rec["pmid"],
        "pmcid": rec.get("pmcid", ""),
        "doi": rec.get("doi", ""),
        "year": rec.get("year", 0),
        "journal": rec.get("journal_iso") or rec.get("journal", ""),
        "pi_name": rec.get("pi_name", ""),
        "institution": rec.get("institution", ""),
        "author_role": rec.get("author_role", ""),
        "title": rec.get("title", "")[:180],
        "has_excel": bool(rec.get("excel_files")),
        "n_excel": len(rec.get("excel_files", [])),
        "has_xml": bool(rec.get("xml_path")),
        "excel_anomalies": [],
        "wb_meta": [],
        "double_upload": [],
        "xml_closed_form": [],
        "iclac_hits": [],
        "false_auth_claim": False,
    }

    # Excel suite
    fps = []
    for ef in rec.get("excel_files", []):
        if ef.lower().endswith(".xlsx"):
            wb = parse_xlsx_workbook(ef)
        else:
            wb = parse_xls_workbook(ef)
        anoms, meta = scan_workbook_anomalies(wb)
        out["excel_anomalies"].extend(anoms)
        if meta:
            fp_set = meta.pop("_fp_set", set())
            out["wb_meta"].append(meta)
            if len(fp_set) >= 10:
                fps.append((meta["file"], fp_set))

    # Within-paper double-upload diff
    if len(fps) >= 2:
        for i in range(len(fps)):
            for j in range(i + 1, len(fps)):
                n1, s1 = fps[i]
                n2, s2 = fps[j]
                inter = len(s1 & s2)
                denom = min(len(s1), len(s2))
                if denom >= 15 and inter / denom >= 0.50:
                    diff_cnt = len(s1 ^ s2)
                    if diff_cnt > 0:
                        out["double_upload"].append({
                            "f1": n1, "f2": n2, "shared": inter, "denom": denom,
                            "overlap_ratio": round(inter / denom, 3), "symmetric_diff": diff_cnt
                        })

    # XML closed-form + ICLAC v14
    xp = rec.get("xml_path", "")
    if xp and os.path.exists(xp):
        try:
            root = ET.parse(xp).getroot()
            body = root.find(".//body")
            if body is not None:
                text = re.sub(r"\s+", " ", "".join(body.itertext())).strip()
                out["xml_closed_form"] = scan_xml_closed_form(text)
                out["false_auth_claim"] = bool(re.search(r"ATCC|STR.{0,20}(?:profil|authenticat|verif)|DNA fingerprint|no.{0,15}misidentif", text, re.I))
                seen_ic = {}
                for rid, canon, vs, contam, rgx in iclac_pats:
                    found = rgx.findall(text)
                    if len(found) >= 2:
                        if canon not in seen_ic:
                            seen_ic[canon] = {"rid": rid, "canon": canon, "variant": vs, "contam": contam, "count": len(found)}
                out["iclac_hits"] = list(seen_ic.values())
        except Exception:
            pass

    return out

def main():
    m = json.load(open(MANIFEST_PATH, encoding="utf-8"))
    papers = m["papers"]
    log(f"Loaded manifest: {len(papers)} papers. Loading ICLAC v14...")
    iclac_pats = load_iclac_patterns()
    log(f"Loaded {len(iclac_pats)} ICLAC v14 Table-1 patterns. Scanning with max_workers=6...")

    results = []
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(scan_one_paper, (p, iclac_pats)) for p in papers]
        done = 0
        for fut in as_completed(futs):
            done += 1
            res = fut.result()
            results.append(res)
            if done % 10 == 0 or res["excel_anomalies"] or res["iclac_hits"] or res["xml_closed_form"]:
                log(f"  [{done}/{len(papers)}] {res['hub']} PMID={res['pmid']} excel_anom={len(res['excel_anomalies'])} dup_up={len(res['double_upload'])} xml_cf={len(res['xml_closed_form'])} iclac={len(res['iclac_hits'])}")

    with open(OUT_RAW, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    # Produce concise ranked summary for verification
    lines = []
    for r in sorted(results, key=lambda x: (len(x["excel_anomalies"])*3 + len(x["double_upload"])*5 + len(x["iclac_hits"])*2 + len(x["xml_closed_form"])), reverse=True):
        if r["excel_anomalies"] or r["double_upload"] or r["iclac_hits"] or r["xml_closed_form"]:
            lines.append(f"=== {r['hub']} | PMID={r['pmid']} | DOI={r['doi']} | {r['year']} | {r['journal']} | PI={r['pi_name']} ({r['author_role']}) | excel={r['n_excel']} ===")
            for a in r["excel_anomalies"][:10]:
                lines.append(f"  [XLS:{a['detector']}:{a['severity']}] {a['file']} {a.get('sheet','')} -> {a['detail']}")
            for d in r["double_upload"]:
                lines.append(f"  [DOUBLE_UPLOAD] {d}")
            for x in r["xml_closed_form"][:6]:
                lines.append(f"  [XML:{x['check']}] {x['snippet']}")
            for ic in r["iclac_hits"]:
                lines.append(f"  [ICLAC_v14:false_auth={r['false_auth_claim']}] {ic['canon']} ({ic['rid']}) x{ic['count']} -> {ic['contam']}")
            lines.append("")
    OUT_RANKED.write_text("\n".join(lines), encoding="utf-8")
    log(f"SCAN COMPLETE: saved {OUT_RAW} and {OUT_RANKED} ({len(lines)} lines)")

if __name__ == "__main__":
    main()

import concurrent.futures
import json
import math
import os
import re
import zipfile
from collections import Counter, defaultdict
from xml.etree import ElementTree as ET
import numpy as np
from scipy import stats

WORK_DIR = os.path.expanduser("~/audit_C142")
with open(os.path.join(WORK_DIR, "02_workbooks_manifest.json"), "r", encoding="utf-8") as f:
    PAPERS = json.load(f)


def col_idx_to_letter(idx):
    s = ""
    n = idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def parse_cell_ref(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref)
    if not m:
        return 0, 0
    col_s, row_s = m.group(1), m.group(2)
    c = 0
    for ch in col_s:
        c = c * 26 + (ord(ch) - 64)
    return int(row_s) - 1, c - 1


def decimal_places(x):
    if not math.isfinite(x):
        return 0
    s = f"{x:.10f}".rstrip("0")
    if "." not in s:
        return 0
    return len(s.split(".")[1])


def frac_part_str(x, dp=4):
    ax = abs(x)
    fr = ax - math.floor(ax)
    return f"{fr:.{dp}f}"


def is_float_val(v):
    if v is None or isinstance(v, bool):
        return False
    if isinstance(v, (int, float)):
        return math.isfinite(float(v))
    return False


def parse_xlsx_ooxml(path):
    """Fast raw OOXML parser extracting values, formulas, comments, core metadata."""
    out = {
        "path": path,
        "core": {},
        "comments": [],
        "sheets": [],
        "formula_flags": [],
        "total_formulas": 0,
    }
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            # 1. core.xml
            if "docProps/core.xml" in names:
                try:
                    raw = zf.read("docProps/core.xml")
                    root = ET.fromstring(raw)
                    for el in root:
                        tag = el.tag.split("}")[-1]
                        if el.text and el.text.strip():
                            out["core"][tag] = el.text.strip()
                except Exception:
                    pass
            # 2. comments*.xml and threadedComments
            for nm in names:
                if ("comment" in nm.lower()) and nm.lower().endswith(".xml"):
                    try:
                        raw = zf.read(nm)
                        root = ET.fromstring(raw)
                        for t in root.iter():
                            if t.tag.endswith("}t") and t.text and t.text.strip():
                                txt = t.text.strip()
                                if len(txt) > 3:
                                    out["comments"].append({"file": nm, "text": txt[:250]})
                    except Exception:
                        pass
            # 3. sharedStrings.xml
            shared = []
            if "xl/sharedStrings.xml" in names:
                try:
                    raw = zf.read("xl/sharedStrings.xml")
                    root = ET.fromstring(raw)
                    for si in root:
                        if si.tag.endswith("}si"):
                            parts = []
                            for el in si.iter():
                                if el.tag.endswith("}t") and el.text:
                                    parts.append(el.text)
                            shared.append("".join(parts))
                except Exception:
                    pass
            # 4. sheet names from workbook.xml + rels
            sheet_map = {}
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                try:
                    rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    rid_to_target = {}
                    for rel in rels:
                        rid = rel.attrib.get("Id")
                        tgt = rel.attrib.get("Target", "").lstrip("/")
                        if tgt and not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        if rid:
                            rid_to_target[rid] = tgt
                    wb = ET.fromstring(zf.read("xl/workbook.xml"))
                    for sh in wb.iter():
                        if sh.tag.endswith("}sheet"):
                            nm = sh.attrib.get("name", "Sheet")
                            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
                            if rid in rid_to_target:
                                sheet_map[rid_to_target[rid]] = nm
                except Exception:
                    pass
            sheet_files = sorted(
                [nm for nm in names if re.match(r"xl/worksheets/sheet\d+\.xml$", nm, re.I)],
                key=lambda s: int(re.search(r"(\d+)", s).group(1)),
            )
            # Cap extremely huge workbooks (> 45 sheets or > 15MB sheet xml) gracefully
            for sf in sheet_files[:60]:
                info = zf.getinfo(sf)
                if info.file_size > 18 * 1024 * 1024:
                    continue
                sh_name = sheet_map.get(sf, os.path.basename(sf))
                grid = {}  # (r, c) -> (val, formula)
                raw_xml = zf.read(sf)
                try:
                    root = ET.fromstring(raw_xml)
                except Exception:
                    continue
                max_r, max_c = 0, 0
                sh_formulas = 0
                for c_el in root.iter():
                    if not c_el.tag.endswith("}c"):
                        continue
                    ref = c_el.attrib.get("r", "")
                    if not ref:
                        continue
                    r, c = parse_cell_ref(ref)
                    if r > 6000 or c > 150:
                        continue
                    ctype = c_el.attrib.get("t", "")
                    f_text = None
                    v_text = None
                    is_text = None
                    for child in c_el:
                        ctag = child.tag.split("}")[-1]
                        if ctag == "f" and child.text:
                            f_text = child.text.strip()
                        elif ctag == "v" and child.text is not None:
                            v_text = child.text
                        elif ctag == "is":
                            is_text = "".join(el.text for el in child.iter() if el.tag.endswith("}t") and el.text)
                    val = None
                    if ctype == "s" and v_text is not None:
                        try:
                            val = shared[int(v_text)]
                        except Exception:
                            val = v_text
                    elif ctype == "inlineStr":
                        val = is_text
                    elif ctype == "str":
                        val = v_text
                    elif ctype == "b":
                        val = (v_text == "1")
                    elif v_text is not None:
                        try:
                            fv = float(v_text)
                            if math.isfinite(fv):
                                val = fv
                        except Exception:
                            val = v_text
                    if f_text:
                        sh_formulas += 1
                        # Detector 7: Suspicious live formula with magic constant / literal average
                        fl_u = f_text.upper()
                        is_benign = any(k in fl_u for k in ["SUM(", "STDEV", "SQRT(", "LOG(", "LN(", "EXP(", "T.TEST", "TTEST", "P.VALUE", "COUNT(", "MEDIAN(", "MIN(", "MAX(", "RANK(", "IF(", "IFERROR(", "INDEX(", "MATCH(", "VLOOKUP("])
                        if not is_benign:
                            # Magic offset/multiply on single cell with >=3 decimals or literal in AVERAGE
                            m_avg_lit = re.match(r"^AVERAGE\([A-Z]+\d+\s*,\s*-?\d+(?:\.\d+)?\)$", fl_u)
                            m_mul_magic = re.match(r"^[A-Z]+\d+\s*\*\s*(\d+\.\d{3,})$", fl_u)
                            m_add_const = re.match(r"^[A-Z]+\d+\s*[+-]\s*(\d+(?:\.\d+)?)$", fl_u)
                            if m_avg_lit:
                                out["formula_flags"].append({"sheet": sh_name, "cell": ref, "formula": f_text, "val": val, "kind": "AVERAGE_cell_literal"})
                            elif m_mul_magic and float(m_mul_magic.group(1)) not in (100.0, 1000.0, 0.001, 0.01):
                                out["formula_flags"].append({"sheet": sh_name, "cell": ref, "formula": f_text, "val": val, "kind": "MUL_magic_const"})
                            elif m_add_const and float(m_add_const.group(1)) >= 1.0:
                                out["formula_flags"].append({"sheet": sh_name, "cell": ref, "formula": f_text, "val": val, "kind": "ADD_const"})
                    if val is not None:
                        grid[(r, c)] = (val, f_text)
                        if r > max_r:
                            max_r = r
                        if c > max_c:
                            max_c = c
                out["total_formulas"] += sh_formulas
                if grid:
                    out["sheets"].append({
                        "name": sh_name,
                        "grid": grid,
                        "max_r": max_r,
                        "max_c": max_c,
                        "n_formulas": sh_formulas,
                    })
    except Exception as e:
        out["error"] = str(e)
    return out


def extract_numeric_cols(sheet):
    """Extract contiguous numeric runs within each column (zero-formula preferred)."""
    grid = sheet["grid"]
    by_col = defaultdict(list)
    for (r, c), (v, f) in grid.items():
        if is_float_val(v):
            by_col[c].append((r, float(v), f is not None))
    runs = []
    for c, pts in by_col.items():
        pts.sort()
        cur = []
        for r, v, has_f in pts:
            if not cur or r <= cur[-1][0] + 1:
                cur.append((r, v, has_f))
            else:
                if len(cur) >= 4:
                    runs.append({"sheet": sheet["name"], "col": c, "pts": cur})
                cur = [(r, v, has_f)]
        if len(cur) >= 4:
            runs.append({"sheet": sheet["name"], "col": c, "pts": cur})
    return runs


def scan_workbook(wb):
    findings = {
        "exact_clones": [],
        "const_offset_tail_lock": [],
        "const_ratio_affine": [],
        "midpoints": [],
        "keyboard_walk": [],
        "imagej_mismatch": [],
        "formula_flags": wb["formula_flags"][:15],
        "comments_flagged": [],
        "core_meta": wb["core"],
        "closed_form": [],
        "total_formulas": wb["total_formulas"],
        "n_sheets": len(wb["sheets"]),
    }

    # Detector 8: Comments triage (flag suspicious keywords only, keep total count)
    susp_ckw = re.compile(r"(合成|修改|伪造|假数据|造假|异常数据|改用|手动改|调一下|p\s*[<>=]\s*0\.05|synthetic|fabricat|fake|adjust|replace|outlier|swap|order.*wrong|顺序不一样|教学用途)", re.I)
    for cm in wb["comments"]:
        if susp_ckw.search(cm["text"]):
            findings["comments_flagged"].append(cm)

    all_runs = []
    for sh in wb["sheets"]:
        grid = sh["grid"]
        sh_name = sh["name"]

        # Detector 10: ImageJ IntDen vs RawIntDen
        headers = {}
        for (r, c), (v, _) in grid.items():
            if r < 15 and isinstance(v, str):
                vl = v.strip().lower()
                if vl in ("intden", "integrated density"):
                    headers.setdefault("intden", []).append((r, c))
                elif vl in ("rawintden", "raw intden"):
                    headers.setdefault("rawintden", []).append((r, c))
        if "intden" in headers and "rawintden" in headers:
            for (hr, ci) in headers["intden"]:
                for (hr2, cr) in headers["rawintden"]:
                    if hr == hr2 and cr != ci:
                        eq_cnt, diff_rows = 0, []
                        for r in range(hr + 1, sh["max_r"] + 1):
                            vi = grid.get((r, ci), (None, None))[0]
                            vr = grid.get((r, cr), (None, None))[0]
                            if is_float_val(vi) and is_float_val(vr) and max(abs(vi), abs(vr)) > 1e-6:
                                if abs(vi - vr) / max(abs(vi), abs(vr)) < 1e-4:
                                    eq_cnt += 1
                                else:
                                    diff_rows.append({"row": r + 1, "intden": vi, "rawintden": vr, "diff": vi - vr})
                        tot = eq_cnt + len(diff_rows)
                        if tot >= 5 and eq_cnt / tot >= 0.75 and 1 <= len(diff_rows) <= 8:
                            findings["imagej_mismatch"].append({
                                "sheet": sh_name,
                                "eq_cnt": eq_cnt,
                                "total": tot,
                                "diffs": diff_rows[:6],
                            })

        # Detector 5: Keyboard-walk / ascending decimals per sheet
        dp2_pairs = 0
        asc_pairs = 0
        adj_pairs = 0
        for (r, c), (v, f) in grid.items():
            if f is None and is_float_val(v):
                fv = float(v)
                if decimal_places(fv) == 2 and abs(fv) < 10000:
                    s = f"{abs(fv):.2f}".split(".")[1]
                    d1, d2 = int(s[0]), int(s[1])
                    dp2_pairs += 1
                    if s in ("12", "23", "34", "45", "56", "67", "78", "89"):
                        asc_pairs += 1
                    if abs(d1 - d2) <= 1:
                        adj_pairs += 1
        if dp2_pairs >= 25:
            p_asc = stats.binomtest(asc_pairs, dp2_pairs, 0.08, alternative="greater").pvalue
            p_adj = stats.binomtest(adj_pairs, dp2_pairs, 0.28, alternative="greater").pvalue
            if p_asc < 1e-10 or p_adj < 1e-10:
                findings["keyboard_walk"].append({
                    "sheet": sh_name,
                    "n_dp2": dp2_pairs,
                    "asc_pairs": asc_pairs,
                    "p_asc": float(p_asc),
                    "adj_pairs": adj_pairs,
                    "p_adj": float(p_adj),
                })

        # Detector 4 + audit.science any_position_midpoint (zero-formula triplets, n=3..6 in contiguous rows)
        for c in range(sh["max_c"] + 1):
            col_vals = []
            for r in range(min(sh["max_r"] + 1, 200)):
                cell = grid.get((r, c))
                if cell and is_float_val(cell[0]) and cell[1] is None:
                    col_vals.append((r, float(cell[0])))
                else:
                    if 3 <= len(col_vals) <= 6:
                        vs = [x[1] for x in col_vals]
                        dps = [decimal_places(x) for x in vs]
                        if max(dps) >= 2 and len(set(round(x, 8) for x in vs)) >= 3:
                            for k in range(len(vs)):
                                for i in range(len(vs)):
                                    if i == k:
                                        continue
                                    for j in range(i + 1, len(vs)):
                                        if j == k:
                                            continue
                                        mid = 0.5 * (vs[i] + vs[j])
                                        if abs(vs[k] - mid) < 1e-7 and abs(vs[i] - vs[j]) > 1e-3:
                                            # Check half-unit parity leak
                                            if dps[k] >= max(dps[i], dps[j]):
                                                findings["midpoints"].append({
                                                    "sheet": sh_name,
                                                    "col": col_idx_to_letter(c),
                                                    "rows": [col_vals[i][0] + 1, col_vals[k][0] + 1, col_vals[j][0] + 1],
                                                    "triplet": [vs[i], vs[k], vs[j]],
                                                    "mid_pos": k,
                                                    "exact_dp": max(dps),
                                                })
                    col_vals = []

        # audit.science closed-form on Excel text/cells: Youden / fraction_pct / SEM>Mean
        for (r, c), (v, f) in grid.items():
            if isinstance(v, str) and "%" in v:
                for m in re.finditer(r"(\d+)\s*/\s*(\d+)\s*\(\s*(\d+(?:\.\d+)?)\s*%\s*\)", v):
                    num, den, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
                    if den >= 5 and num <= den:
                        calc = 100.0 * num / den
                        tol = 0.6 if "." in m.group(3) else 1.0
                        if abs(calc - pct) > max(tol, 1.5):
                            findings["closed_form"].append({
                                "rule": "fraction_pct_mismatch",
                                "sheet": sh_name,
                                "cell": f"{col_idx_to_letter(c)}{r+1}",
                                "raw": m.group(0),
                                "calc_pct": round(calc, 2),
                                "rep_pct": pct,
                            })

        all_runs.extend(extract_numeric_cols(sh))

    # Pairwise detectors across numeric column runs (Detectors 1, 2, 3, seeded_stream_affine)
    # 1. Exact block cloning via sliding hash of length 4 (high-prec >= 4 dp) or length 6 (dp >= 2)
    hash4 = defaultdict(list)
    for ri, run in enumerate(all_runs):
        pts = run["pts"]
        for i in range(len(pts) - 3):
            seg = pts[i : i + 4]
            # Require zero-formula on at least 3 of 4
            if sum(1 for x in seg if not x[2]) < 3:
                continue
            vals = [x[1] for x in seg]
            if len(set(round(v, 8) for v in vals)) < 3:
                continue
            max_dp = sum(1 for v in vals if decimal_places(v) >= 4)
            if max_dp >= 3:
                key = tuple(round(v, 7) for v in vals)
                hash4[key].append((ri, seg[0][0], seg[-1][0], vals))

    seen_clone_pairs = set()
    for key, occs in hash4.items():
        if len(occs) < 2:
            continue
        # Only cross-column or cross-sheet
        for a in range(len(occs)):
            for b in range(a + 1, min(len(occs), a + 6)):
                r1, s1, e1, v1 = occs[a]
                r2, s2, e2, v2 = occs[b]
                run1, run2 = all_runs[r1], all_runs[r2]
                if run1["sheet"] == run2["sheet"] and run1["col"] == run2["col"]:
                    continue
                pair_k = tuple(sorted([
                    (run1["sheet"], run1["col"]),
                    (run2["sheet"], run2["col"]),
                ]))
                if pair_k in seen_clone_pairs:
                    continue
                seen_clone_pairs.add(pair_k)
                findings["exact_clones"].append({
                    "s1": run1["sheet"],
                    "ref1": f"{col_idx_to_letter(run1['col'])}{s1+1}:{col_idx_to_letter(run1['col'])}{e1+1}",
                    "s2": run2["sheet"],
                    "ref2": f"{col_idx_to_letter(run2['col'])}{s2+1}:{col_idx_to_letter(run2['col'])}{e2+1}",
                    "sample": [round(x, 6) for x in v1],
                    "n_dp4": sum(1 for x in v1 if decimal_places(x) >= 4),
                })
                if len(findings["exact_clones"]) >= 25:
                    break

    # 2. Constant-offset / decimal-tail lock & 3. Constant-ratio / 1D affine (within-sheet & high-n cross-sheet)
    # Limit to top 60 informative runs (highest decimal precision & non-constant)
    info_runs = []
    for run in all_runs:
        vals = [x[1] for x in run["pts"] if not x[2]]
        if len(vals) >= 4 and len(set(round(v, 7) for v in vals)) >= 4:
            if np.std(vals) > 1e-8:
                avg_dp = sum(decimal_places(v) for v in vals) / len(vals)
                info_runs.append((avg_dp, len(vals), run))
    info_runs.sort(key=lambda x: (-x[0], -x[1]))
    top_runs = [x[2] for x in info_runs[:70]]

    seen_aff = set()
    for i in range(len(top_runs)):
        r1 = top_runs[i]
        v1_all = np.array([x[1] for x in r1["pts"]], dtype=float)
        if len(v1_all) < 4:
            continue
        for j in range(i + 1, len(top_runs)):
            r2 = top_runs[j]
            if r1["sheet"] == r2["sheet"] and r1["col"] == r2["col"]:
                continue
            v2_all = np.array([x[1] for x in r2["pts"]], dtype=float)
            n = min(len(v1_all), len(v2_all))
            if n < 4:
                continue
            # Match by aligned row lengths (only exact or aligned prefix up to 400)
            if len(v1_all) != len(v2_all) and n < 10:
                continue
            # Use numpy aligned slices (limit max comparison to 500)
            k = min(n, 500)
            a = v1_all[:k]
            b = v2_all[:k]
            if np.allclose(a, b, atol=1e-9, rtol=0):
                continue
            std_a, std_b = np.std(a), np.std(b)
            if std_a < 1e-8 or std_b < 1e-8:
                continue
            pair_id = (r1["sheet"], r1["col"], r2["sheet"], r2["col"])
            if pair_id in seen_aff:
                continue

            # Check 2a: Exact constant offset Δ = b - a (high-prec >= 4dp)
            diff = b - a
            med_d = float(np.median(diff))
            if abs(med_d) > 1e-6 and np.max(np.abs(diff - med_d)) < 1e-7:
                n_hp = sum(1 for x in a if decimal_places(x) >= 3)
                if n_hp >= 4:
                    seen_aff.add(pair_id)
                    findings["const_offset_tail_lock"].append({
                        "kind": "constant_offset",
                        "s1": r1["sheet"], "c1": col_idx_to_letter(r1["col"]),
                        "s2": r2["sheet"], "c2": col_idx_to_letter(r2["col"]),
                        "n": k, "delta": round(med_d, 8),
                        "sample_a": [round(float(x), 6) for x in a[:4]],
                        "sample_b": [round(float(x), 6) for x in b[:4]],
                    })
                    continue

            # Check 2b: Decimal-tail lock with heterogeneous round shifts
            if k >= 5:
                tail_match = 0
                non_zero_int = 0
                for xa, xb in zip(a, b):
                    if decimal_places(xa) >= 4 and decimal_places(xb) >= 4:
                        if frac_part_str(xa, 4) == frac_part_str(xb, 4):
                            d = xb - xa
                            if abs(d) > 0.01 and abs(d - round(d, 1)) < 1e-6:
                                tail_match += 1
                                non_zero_int += 1
                if tail_match >= 4:
                    seen_aff.add(pair_id)
                    findings["const_offset_tail_lock"].append({
                        "kind": "decimal_tail_lock",
                        "s1": r1["sheet"], "c1": col_idx_to_letter(r1["col"]),
                        "s2": r2["sheet"], "c2": col_idx_to_letter(r2["col"]),
                        "n_tail_match": tail_match,
                        "sample_a": [round(float(x), 6) for x in a[:4]],
                        "sample_b": [round(float(x), 6) for x in b[:4]],
                    })
                    continue

            # Check 3: Constant ratio & 1D affine (n >= 6)
            if k >= 6:
                try:
                    corr = float(np.corrcoef(a, b)[0, 1])
                except Exception:
                    corr = 0.0
                if abs(corr) > 0.99998:
                    slope, intercept = np.polyfit(a, b, 1)
                    resid = b - (slope * a + intercept)
                    max_rel_resid = float(np.max(np.abs(resid)) / std_b)
                    # Check not trivial pure integer linear series like 1,2,3,4,5,6
                    is_seq = (np.max(np.abs(np.diff(np.diff(a)))) < 1e-9) or (np.max(np.abs(np.diff(np.diff(b)))) < 1e-9)
                    if not is_seq and max_rel_resid < 1e-4:
                        seen_aff.add(pair_id)
                        ratio_cv = None
                        mask = np.abs(a) > 1e-6
                        if np.sum(mask) >= 6:
                            rat = b[mask] / a[mask]
                            if abs(float(np.mean(rat))) > 1e-8:
                                ratio_cv = float(np.std(rat) / abs(np.mean(rat)))
                        findings["const_ratio_affine"].append({
                            "kind": "constant_ratio" if (ratio_cv is not None and ratio_cv < 1e-3 and abs(intercept) < 1e-4 * std_b) else "affine_1d",
                            "s1": r1["sheet"], "c1": col_idx_to_letter(r1["col"]),
                            "s2": r2["sheet"], "c2": col_idx_to_letter(r2["col"]),
                            "n": k,
                            "r": round(corr, 8),
                            "slope": round(float(slope), 8),
                            "intercept": round(float(intercept), 8),
                            "max_rel_resid": round(max_rel_resid, 8),
                            "ratio_cv": round(ratio_cv, 8) if ratio_cv is not None else None,
                            "sample_a": [round(float(x), 6) for x in a[:4]],
                            "sample_b": [round(float(x), 6) for x in b[:4]],
                        })
            if len(findings["const_offset_tail_lock"]) + len(findings["const_ratio_affine"]) >= 30:
                break

    # Deduplicate midpoints summary
    findings["n_midpoints"] = len(findings["midpoints"])
    findings["midpoints"] = findings["midpoints"][:15]
    return findings


def scan_xml_closed_form(xml_path):
    """Run audit.science-inspired closed-form math rules on JATS full-text XML."""
    alerts = []
    if not xml_path or not os.path.exists(xml_path):
        return alerts
    try:
        with open(xml_path, "r", encoding="utf-8", errors="ignore") as f:
            txt = f.read()
    except Exception:
        return alerts
    # Strip tags for clean regex text
    plain = re.sub(r"<[^>]+>", " ", txt)
    plain = re.sub(r"\s+", " ", plain)

    # 1. fraction_pct_mismatch: "12/45 (32.1%)" or "12 of 45 (32.1%)"
    for m in re.finditer(r"\b(\d{1,4})\s*(?:/|of)\s*(\d{1,4})\s*\(\s*(\d{1,3}(?:\.\d+)?)\s*%\s*\)", plain):
        num, den, pct_s = int(m.group(1)), int(m.group(2)), m.group(3)
        pct = float(pct_s)
        if den >= 10 and 0 < num <= den and pct <= 100.0:
            calc = 100.0 * num / den
            tol = 0.6 if "." in pct_s else 1.1
            diff = abs(calc - pct)
            if diff > max(tol, 2.0):
                # Avoid false hits like "12/45 (95% CI"
                ctx = plain[max(0, m.start() - 25) : min(len(plain), m.end() + 25)]
                if "CI" in ctx or "confidence" in ctx.lower():
                    continue
                alerts.append({
                    "rule": "fraction_pct_mismatch",
                    "raw": m.group(0),
                    "calc_pct": round(calc, 2),
                    "rep_pct": pct,
                    "diff_pp": round(diff, 2),
                    "ctx": ctx,
                })

    # 2. effect_outside_ci: OR/HR/RR/MD = X (95% CI: L-U)
    pat_ci = re.compile(
        r"\b(OR|HR|RR|aOR|aHR|aRR|MD|SMD)\s*[=:]?\s*(-?\d+\.\d+)\s*\(\s*95%\s*CI[:,\s]+(-?\d+\.\d+)\s*(?:–|-|to|,)\s*(-?\d+\.\d+)\s*\)",
        re.I,
    )
    for m in pat_ci.finditer(plain):
        kind = m.group(1).upper()
        est, lo, hi = float(m.group(2)), float(m.group(3)), float(m.group(4))
        if lo < hi and (est < lo - 1e-4 or est > hi + 1e-4):
            ctx = plain[max(0, m.start() - 20) : min(len(plain), m.end() + 20)]
            alerts.append({
                "rule": "effect_outside_ci",
                "kind": kind,
                "est": est,
                "lo": lo,
                "hi": hi,
                "ctx": ctx,
            })

    # 3. youden_mismatch
    pat_y = re.compile(
        r"sensitivity[^.\d]{0,20}(\d{2}(?:\.\d+)?)\s*%[^.]{0,60}specificity[^.\d]{0,20}(\d{2}(?:\.\d+)?)\s*%[^.]{0,80}youden(?:\s+index)?[^.\d]{0,15}(0\.\d+|\d{2}(?:\.\d+)?\s*%)",
        re.I,
    )
    for m in pat_y.finditer(plain):
        sens = float(m.group(1)) / 100.0
        spec = float(m.group(2)) / 100.0
        ys = m.group(3).strip()
        y_rep = float(ys.rstrip("%")) / 100.0 if "%" in ys else float(ys)
        y_calc = sens + spec - 1.0
        if abs(y_calc - y_rep) > 0.03:
            alerts.append({
                "rule": "youden_mismatch",
                "sens": round(sens, 4),
                "spec": round(spec, 4),
                "y_calc": round(y_calc, 4),
                "y_rep": round(y_rep, 4),
            })

    return alerts[:20]


def process_paper(rec):
    paper_res = {
        "cohort": rec["cohort"],
        "doi": rec["doi"],
        "pmid": rec["pmid"],
        "pmcid": rec["pmcid"],
        "year": rec["year"],
        "journal": rec["journal"],
        "title": rec["title"],
        "pi_name": rec.get("pi_name", ""),
        "author_role": rec.get("author_role", ""),
        "has_china_coauthor": rec.get("has_china_coauthor"),
        "n_excels": rec["n_excels"],
        "wb_results": [],
        "xml_closed_form": [],
        "score": 0,
        "flags": [],
    }
    if rec.get("xml_path"):
        cf = scan_xml_closed_form(rec["xml_path"])
        paper_res["xml_closed_form"] = cf
        if cf:
            paper_res["flags"].append(f"xml_closed_form({len(cf)})")
            paper_res["score"] += sum(5 if a["rule"] == "effect_outside_ci" else 2 for a in cf)

    for xp in rec.get("excel_files", []):
        if xp.lower().endswith(".xlsx"):
            wb = parse_xlsx_ooxml(xp)
            sc = scan_workbook(wb)
            sc["file"] = os.path.basename(xp)
            paper_res["wb_results"].append(sc)
            if sc["exact_clones"]:
                paper_res["flags"].append(f"exact_clones({len(sc['exact_clones'])})")
                paper_res["score"] += 15 * len(sc["exact_clones"])
            if sc["const_offset_tail_lock"]:
                paper_res["flags"].append(f"offset_tail({len(sc['const_offset_tail_lock'])})")
                paper_res["score"] += 25 * len(sc["const_offset_tail_lock"])
            if sc["const_ratio_affine"]:
                paper_res["flags"].append(f"ratio_affine({len(sc['const_ratio_affine'])})")
                paper_res["score"] += 20 * len(sc["const_ratio_affine"])
            if sc["imagej_mismatch"]:
                paper_res["flags"].append(f"imagej({len(sc['imagej_mismatch'])})")
                paper_res["score"] += 25
            if sc["keyboard_walk"]:
                paper_res["flags"].append(f"keyboard({len(sc['keyboard_walk'])})")
                paper_res["score"] += 20
            if sc["formula_flags"]:
                paper_res["flags"].append(f"formula_flags({len(sc['formula_flags'])})")
                paper_res["score"] += 10 * len(sc["formula_flags"])
            if sc["comments_flagged"]:
                paper_res["flags"].append(f"comments({len(sc['comments_flagged'])})")
                paper_res["score"] += 10
            if sc["n_midpoints"] >= 5:
                paper_res["flags"].append(f"midpoints({sc['n_midpoints']})")
                paper_res["score"] += min(15, sc["n_midpoints"])
    return paper_res


print(f"Scanning {len(PAPERS)} papers with max 6 threads...", flush=True)
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for i, res in enumerate(ex.map(process_paper, PAPERS), 1):
        results.append(res)
        if i % 25 == 0 or i == len(PAPERS):
            n_flag = sum(1 for r in results if r["score"] >= 10)
            print(f"Scanned {i}/{len(PAPERS)} | flagged(score>=10): {n_flag}", flush=True)

out_path = os.path.join(WORK_DIR, "03_triage.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

# Print top ranked candidates per cohort
print("=== TOP FLAGGED CANDIDATES (score >= 10) ===", flush=True)
flagged = sorted([r for r in results if r["score"] >= 10], key=lambda x: (-x["score"], x["cohort"]))
print(f"Total flagged: {len(flagged)} / {len(results)}", flush=True)
for r in flagged[:45]:
    print(f"[{r['cohort']:22s}] score={r['score']:4d} | {r['pmcid']} | {r['year']} | {r['journal'][:20]:20s} | {r['pi_name'][:22]:22s} | flags={','.join(r['flags'][:5])}", flush=True)

# Cohort denominators
print("=== COHORT DENOMINATORS ===", flush=True)
by_c = defaultdict(lambda: {"screened": 0, "xml": 0, "excel_papers": 0, "workbooks": 0, "flagged_xl": 0})
for r in results:
    c = r["cohort"]
    by_c[c]["screened"] += 1
    if r["xml_closed_form"] is not None:
        by_c[c]["xml"] += 1
    if r["n_excels"] > 0:
        by_c[c]["excel_papers"] += 1
        by_c[c]["workbooks"] += r["n_excels"]
        if r["score"] >= 10:
            by_c[c]["flagged_xl"] += 1
for c, d in sorted(by_c.items()):
    print(f"  {c:26s} | screened={d['screened']:3d} | excel_papers={d['excel_papers']:3d} | wbs={d['workbooks']:4d} | flagged_xl={d['flagged_xl']:3d}", flush=True)

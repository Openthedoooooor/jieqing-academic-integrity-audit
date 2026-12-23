#!/usr/bin/env python3
"""
RT-34: Weaponized FP-13 Hunter
Scans raw OOXML workbooks for all midpoint-flagged L1 papers (+ positive control
10.1038/s42255-025-01379-7) and tests whether flagged exact midpoint triplets
(a, b, c) with a + c == 2*b lie on a discrete integer lattice k * Delta
(e.g., integer counts / microscope field area, integer counts / total N,
exact integers / 1-2 dp rounded values), involve (0 + 2x)/2 == x, or trivial ties.
"""
import concurrent.futures
import json
import math
import os
import re
import sys
import time
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict

TARGETS_PATH = os.path.expanduser("~/rt_work/rt34/targets.json")
OUT_PATH = os.path.expanduser("~/rt_work/rt34/scan_results.json")
SEARCH_ROOTS = [
    "/home/auditor/10T3/paper_audit",
    "/home/auditor",
]
MAX_WORKERS = 6

# Positive control from RT-27
POS_CONTROL_DOI = "10.1038/s42255-025-01379-7"

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def col_to_idx(col_str):
    idx = 0
    for ch in col_str:
        if "A" <= ch <= "Z":
            idx = idx * 26 + (ord(ch) - 64)
        elif "a" <= ch <= "z":
            idx = idx * 26 + (ord(ch) - 96)
    return idx


def parse_cell_ref(ref):
    m = re.match(r"^([A-Za-z]+)(\d+)$", ref)
    if not m:
        return None, None
    return int(m.group(2)), col_to_idx(m.group(1))


def doi_to_tokens(doi):
    """Return distinctive filename substring tokens for a DOI."""
    d = doi.lower().strip()
    tokens = []
    # Nature/Springer: 10.1038/s41467-026-70153-4 -> 41467_2026_70153
    m = re.match(r"10\.1038/s(\d+)-(\d{4})-(\d+)-[a-z0-9]", d)
    if m:
        j, y, num = m.groups()
        tokens.append(f"{j}_{y}_{num}")
        tokens.append(f"s{j}-{y}-{num}")
        return tokens
    # eLife: 10.7554/elife.109297
    m = re.match(r"10\.7554/elife\.(\d+)", d)
    if m:
        tokens.append(f"elife-{m.group(1)}")
        tokens.append(f"elife_{m.group(1)}")
        tokens.append(f"elife{m.group(1)}")
        return tokens
    # PLOS: 10.1371/journal.pbio.3003649
    m = re.match(r"10\.1371/journal\.([a-z]+)\.(\d+)", d)
    if m:
        tokens.append(f"{m.group(1)}.{m.group(2)}")
        tokens.append(f"{m.group(2)}")
        return tokens
    # Science / SciAdv / SciTranslMed: 10.1126/sciadv.abk1210
    m = re.match(r"10\.1126/([a-z]+)\.([a-z0-9]+)", d)
    if m:
        tokens.append(m.group(2))
        return tokens
    # JCI: 10.1172/jci172468
    m = re.match(r"10\.1172/(jci\d+)", d)
    if m:
        tokens.append(m.group(1))
        return tokens
    # iScience: 10.1016/j.isci.2023.107514
    m = re.match(r"10\.1016/j\.isci\.(\d{4})\.(\d+)", d)
    if m:
        tokens.append(m.group(2))
        return tokens
    # ACS: 10.1021/acscentsci.2c00107
    m = re.match(r"10\.1021/([a-z0-9]+)\.([a-z0-9]+)", d)
    if m:
        tokens.append(m.group(2))
        return tokens
    # Fallback: suffix after /
    suf = d.split("/", 1)[-1]
    if len(suf) >= 5:
        tokens.append(re.sub(r"[^a-z0-9]", "", suf))
    return tokens


def build_file_index(targets):
    """Walk R2 cache directories once and map target DOIs to unique .xlsx/.xlsm paths."""
    doi_tokens = {}
    for t in targets:
        doi = t["doi"].lower().strip()
        toks = doi_to_tokens(doi)
        pmcid = (t.get("pmcid") or "").lower().strip()
        if pmcid and pmcid.startswith("pmc"):
            toks.append(pmcid)
        pmid = (t.get("pmid") or "").strip()
        if pmid and len(pmid) >= 7:
            toks.append(pmid)
        doi_tokens[doi] = [tok for tok in toks if len(tok) >= 5]

    matched = defaultdict(list)
    seen_real = defaultdict(set)

    # Collect candidate dirs without scanning huge unrelated dirs in /home/auditor/10T3
    scan_dirs = ["/home/auditor/10T3/paper_audit"]
    for entry in os.listdir("/home/auditor"):
        if entry.startswith(("adv", "audit", "rt_work")):
            p = os.path.join("/home/auditor", entry)
            if os.path.isdir(p):
                scan_dirs.append(p)

    all_files = []
    for root_dir in scan_dirs:
        for dirpath, _, filenames in os.walk(root_dir):
            for fn in filenames:
                low = fn.lower()
                if low.endswith(".xlsx") or low.endswith(".xlsm"):
                    full = os.path.join(dirpath, fn)
                    all_files.append((full, full.lower()))

    print(f"Indexed {len(all_files)} xlsx/xlsm files across {len(scan_dirs)} root dirs.", flush=True)

    # Match files to DOIs
    for full, full_low in all_files:
        bn = os.path.basename(full_low)
        for doi, toks in doi_tokens.items():
            hit = False
            for tok in toks:
                if tok in bn:
                    hit = True
                    break
            if not hit:
                # Only match folder path for strong Nature/PMC tokens
                for tok in toks:
                    if ("_" in tok and tok.count("_") >= 2) or tok.startswith("pmc"):
                        if tok in full_low:
                            hit = True
                            break
            if hit:
                try:
                    sz = os.path.getsize(full)
                except OSError:
                    continue
                if sz < 1000:
                    continue
                key = (os.path.basename(full), sz)
                if key not in seen_real[doi]:
                    seen_real[doi].add(key)
                    matched[doi].append(full)

    return matched


def read_sheet_names(zf):
    """Map sheet xml path -> human sheet name."""
    name_map = {}
    try:
        wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {}
        for rel in rels_xml:
            rid = rel.attrib.get("Id")
            tgt = rel.attrib.get("Target", "")
            if rid and tgt:
                tgt = tgt.lstrip("/")
                if not tgt.startswith("xl/"):
                    tgt = "xl/" + tgt
                rid_to_target[rid] = tgt
        for elem in wb_xml.iter():
            if elem.tag.endswith("}sheet") or elem.tag == "sheet":
                sname = elem.attrib.get("name", "Sheet")
                rid = None
                for k, v in elem.attrib.items():
                    if k.endswith("}id") or k == "r:id":
                        rid = v
                        break
                if rid and rid in rid_to_target:
                    name_map[rid_to_target[rid]] = sname
    except Exception:
        pass
    return name_map


def parse_workbook_ooxml(path):
    """Parse raw OOXML workbook into {sheet_name: {cells: {(r,c): (val, has_f)}, total_f: int}}."""
    sheets = {}
    total_formulas = 0
    try:
        with zipfile.ZipFile(path, "r") as zf:
            name_map = read_sheet_names(zf)
            sheet_paths = sorted(
                p for p in zf.namelist()
                if p.startswith("xl/worksheets/sheet") and p.endswith(".xml")
            )
            for sp in sheet_paths:
                sname = name_map.get(sp, os.path.basename(sp))
                cells = {}
                sheet_f = 0
                raw = zf.read(sp)
                root = ET.fromstring(raw)
                for c_elem in root.iter():
                    if not (c_elem.tag.endswith("}c") or c_elem.tag == "c"):
                        continue
                    t_attr = c_elem.attrib.get("t", "")
                    if t_attr in ("s", "str", "inlineStr", "b", "e"):
                        # still count formulas if present
                        for ch in c_elem:
                            if ch.tag.endswith("}f") or ch.tag == "f":
                                sheet_f += 1
                                break
                        continue
                    ref = c_elem.attrib.get("r", "")
                    r, c = parse_cell_ref(ref)
                    if r is None:
                        continue
                    has_f = False
                    v_text = None
                    for ch in c_elem:
                        tag = ch.tag
                        if tag.endswith("}f") or tag == "f":
                            has_f = True
                        elif tag.endswith("}v") or tag == "v":
                            v_text = ch.text
                    if has_f:
                        sheet_f += 1
                    if v_text is not None:
                        try:
                            val = float(v_text)
                            if math.isfinite(val):
                                cells[(r, c)] = (val, has_f)
                        except ValueError:
                            pass
                total_formulas += sheet_f
                if cells:
                    sheets[sname] = {"cells": cells, "formulas": sheet_f}
    except Exception as e:
        return None, 0, str(e)
    return sheets, total_formulas, None


def is_multiple(val, delta, tol=1e-4):
    if delta <= 0:
        return False, 0, 1.0
    k = val / delta
    rk = round(k)
    err = abs(k - rk)
    return err < tol, int(rk), err


def detect_decimal_quantum(vals):
    """Return smallest decimal place quantum (1, 0.1, 0.01, 0.001) if all vals fit."""
    pos = [v for v in vals if v != 0.0]
    if not pos:
        return None
    for q in (1.0, 0.1, 0.01, 0.001):
        ok = True
        for v in pos:
            r = round(v / q)
            if abs(v - r * q) > max(1e-9 * abs(v), 1e-10):
                ok = False
                break
        if ok:
            return q
    return None


def find_lattice_quantum(group_vals, triplet_vals):
    """
    Core FP-13 detector:
    Given distinct positive finite values in the containing column/group and the
    exact triplet values, test whether they sit on a discrete integer lattice k * Delta
    with small integer k (k <= 200 for group-level, or k <= 50 for triplet-only).
    """
    # Filter to non-zero values
    g_nz = sorted({abs(v) for v in group_vals if abs(v) > 1e-12})
    t_nz = sorted({abs(v) for v in triplet_vals if abs(v) > 1e-12})
    if not t_nz:
        return {"hit": False, "kind": "all_zero"}

    # Check exact integer / decimal quantum first on group
    dec_g = detect_decimal_quantum(g_nz if len(g_nz) >= 3 else t_nz)
    if dec_g == 1.0 and max(g_nz or t_nz) <= 2000:
        return {
            "hit": True,
            "kind": "integer_lattice",
            "delta": 1.0,
            "inv_delta": 1.0,
            "max_k": int(max(t_nz)),
            "group_fit_frac": 1.0,
            "group_n": len(g_nz),
            "max_err": 0.0,
            "triplet_ks": [round(v) for v in triplet_vals],
        }

    # Build candidate deltas from group (preferred) or triplet
    ref_vals = g_nz if len(g_nz) >= 3 else t_nz
    candidates = []

    # 1. From consecutive differences of sorted unique positive values
    diffs = []
    for i in range(len(ref_vals) - 1):
        d = ref_vals[i + 1] - ref_vals[i]
        if d > 1e-10:
            diffs.append(d)
    if diffs:
        d_min = min(diffs)
        for q in (1, 2, 3, 4, 5, 6, 8, 10):
            candidates.append(d_min / q)
        # Also include smallest 3 diffs
        for d in sorted(diffs)[:3]:
            candidates.append(d)

    # 2. From smallest positive value / k for k in 1..200
    v_min = ref_vals[0]
    if len(g_nz) >= 4:
        for k in range(1, 201):
            candidates.append(v_min / k)
    else:
        for k in range(1, 51):
            candidates.append(v_min / k)

    # Deduplicate roughly
    best = None
    for delta in candidates:
        if delta <= 0:
            continue
        # Quick check: max k on triplet must be reasonable
        if max(t_nz) / delta > 200.5:
            continue
        if min(t_nz) / delta < 0.9999:
            continue
        # Must fit all triplet values tightly
        t_ok = True
        t_max_err = 0.0
        for tv in triplet_vals:
            if abs(tv) <= 1e-12:
                continue
            ok, rk, err = is_multiple(tv, delta, tol=1e-4)
            if not ok or abs(rk) > 200:
                t_ok = False
                break
            t_max_err = max(t_max_err, err)
        if not t_ok:
            continue

        # Check group fit
        if len(g_nz) >= 4:
            fits = 0
            g_max_err = 0.0
            for gv in g_nz:
                ok, rk, err = is_multiple(gv, delta, tol=1e-4)
                if ok and rk >= 1 and rk <= 500:
                    fits += 1
                    g_max_err = max(g_max_err, err)
            fit_frac = fits / len(g_nz)
            if fit_frac < 0.80:
                continue
            # Prefer larger delta (smaller k), tighter fit, higher fit_frac
            score = (
                1 if g_max_err < 1e-6 else 0,
                round(fit_frac, 2),
                -int(round(max(t_nz) / delta)),
                delta,
            )
            if best is None or score > best[0]:
                # Compute refined delta by least squares over fitting group values
                num = 0.0
                den = 0.0
                for gv in g_nz:
                    ok, rk, _ = is_multiple(gv, delta, tol=1e-4)
                    if ok and rk >= 1 and rk <= 500:
                        num += gv * rk
                        den += rk * rk
                r_delta = num / den if den > 0 else delta
                r_err = 0.0
                for gv in g_nz:
                    ok, rk, err = is_multiple(gv, r_delta, tol=1e-4)
                    if ok and rk >= 1 and rk <= 500:
                        r_err = max(r_err, err)
                kind = "fp13_field_area_or_ratio_quantum" if r_err < 1e-6 else "fp13_approx_quantum"
                # Check if 100/delta or 1/delta is an exact small integer (percentage / fraction)
                inv = 1.0 / r_delta if r_delta > 0 else 0.0
                if abs(inv - round(inv)) < 1e-4 and 2 <= round(inv) <= 500:
                    kind = "fp13_count_over_N_fraction"
                elif abs(100.0 * inv - round(100.0 * inv)) < 1e-4 and 2 <= round(100.0 * inv) <= 500:
                    kind = "fp13_count_over_N_percent"
                best = (score, {
                    "hit": True,
                    "kind": kind,
                    "delta": r_delta,
                    "inv_delta": inv,
                    "max_k": int(round(max(t_nz) / r_delta)),
                    "group_fit_frac": round(fit_frac, 4),
                    "group_n": len(g_nz),
                    "max_err": float(f"{r_err:.3e}"),
                    "triplet_ks": [round(v / r_delta) for v in triplet_vals],
                })
        else:
            # Triplet-only check: require very tight fit & small integers k <= 50
            if t_max_err < 1e-7 and max(t_nz) / delta <= 50.5:
                ks = [round(v / delta) for v in triplet_vals]
                # Require gcd of nonzero ks == 1
                nz_ks = [abs(k) for k in ks if k != 0]
                g = math.gcd(*nz_ks) if nz_ks else 1
                if g > 1:
                    continue
                score = (0, 1.0, -max(nz_ks), delta)
                if best is None or score > best[0]:
                    best = (score, {
                        "hit": True,
                        "kind": "fp13_triplet_small_int_ratio",
                        "delta": delta,
                        "inv_delta": 1.0 / delta,
                        "max_k": max(nz_ks),
                        "group_fit_frac": 1.0,
                        "group_n": len(g_nz),
                        "max_err": float(f"{t_max_err:.3e}"),
                        "triplet_ks": ks,
                    })

    if best is not None:
        return best[1]

    # Check 0.1 or 0.01 decimal rounding as fallback
    if dec_g in (0.1, 0.01, 0.001):
        span = max(t_nz) - min(t_nz)
        return {
            "hit": dec_g in (0.1, 0.01),
            "kind": f"decimal_lattice_{dec_g}",
            "delta": dec_g,
            "inv_delta": 1.0 / dec_g,
            "max_k": int(round(max(t_nz) / dec_g)),
            "group_fit_frac": 1.0,
            "group_n": len(g_nz),
            "max_err": 0.0,
            "triplet_ks": [round(v / dec_g) for v in triplet_vals],
            "note": f"rounded_to_{dec_g}, span={span:.4g}",
        }

    return {"hit": False, "kind": "continuous_float_off_lattice", "group_n": len(g_nz)}


def analyze_sheet(sname, sheet_data, wb_basename, wb_total_formulas):
    cells = sheet_data["cells"]
    sheet_formulas = sheet_data["formulas"]
    if len(cells) < 3:
        return []

    # Organize by row and by column
    rows = defaultdict(list)
    cols = defaultdict(list)
    for (r, c), (v, hf) in cells.items():
        rows[r].append((c, v, hf))
        cols[c].append((r, v, hf))
    for r in rows:
        rows[r].sort()
    for c in cols:
        cols[c].sort()

    col_vals_all = {c: [v for _, v, _ in lst] for c, lst in cols.items()}
    row_vals_all = {r: [v for _, v, _ in lst] for r, lst in rows.items()}

    triplets = []
    seen_trip = set()

    def check_triplet(a, b, c, orient, loc, group_vals, any_f):
        # Skip trivial equal values (x, x, x)
        if abs(a - b) <= 1e-12 and abs(b - c) <= 1e-12:
            return
        sv = sorted([a, b, c])
        lo, mid, hi = sv
        scale = max(abs(lo), abs(mid), abs(hi), 1e-12)
        diff = abs((lo + hi) - 2.0 * mid)
        if diff > max(1e-10 * scale, 1e-11):
            return
        # Deduplicate identical triplet in same sheet+orientation+location bucket
        sig = (orient, loc[0], round(lo, 8), round(mid, 8), round(hi, 8))
        if sig in seen_trip:
            return
        seen_trip.add(sig)

        is_zero_2x = (abs(lo) <= 1e-12 and abs(hi - 2.0 * mid) <= max(1e-10 * scale, 1e-11))
        lat = find_lattice_quantum(group_vals, sv)

        # Classify triplet
        if any_f:
            tclass = "FP1_LIVE_FORMULA"
        elif is_zero_2x:
            tclass = "FP13_ZERO_2X"
        elif lat.get("hit") and lat.get("kind") in (
            "integer_lattice",
            "fp13_field_area_or_ratio_quantum",
            "fp13_count_over_N_fraction",
            "fp13_count_over_N_percent",
            "fp13_approx_quantum",
        ):
            tclass = "FP13_LATTICE_QUANTUM"
        elif lat.get("hit") and lat.get("kind") in ("decimal_lattice_0.1", "decimal_lattice_0.01"):
            tclass = "FP4_DECIMAL_ROUNDING"
        elif lat.get("hit") and lat.get("kind") == "fp13_triplet_small_int_ratio":
            tclass = "FP13_SMALL_INT_RATIO"
        else:
            tclass = "TRUE_CONTINUOUS_MIDPOINT"

        triplets.append({
            "wb": wb_basename,
            "sheet": sname,
            "orient": orient,
            "loc": f"{loc[0]}:{loc[1]}",
            "vals": [lo, mid, hi],
            "any_formula": any_f,
            "sheet_formulas": sheet_formulas,
            "wb_total_formulas": wb_total_formulas,
            "is_zero_2x": is_zero_2x,
            "tclass": tclass,
            "lattice": lat,
        })

    # 1. Contiguous 3-cell horizontal runs & sorted triplets in rows of length 3..8
    for r, items in rows.items():
        if len(items) < 3:
            continue
        # Contiguous horizontal triplets
        for i in range(len(items) - 2):
            c1, v1, f1 = items[i]
            c2, v2, f2 = items[i + 1]
            c3, v3, f3 = items[i + 2]
            if c2 - c1 <= 2 and c3 - c2 <= 2:
                # Use combined column+row context for lattice detection
                gvals = row_vals_all[r]
                if len(gvals) < 6:
                    # Also include the whole sheet's numeric values if sheet is small
                    gvals = col_vals_all[c1] + col_vals_all[c2] + col_vals_all[c3]
                check_triplet(v1, v2, v3, "row_contig", (f"R{r}", f"C{c1}-C{c3}"), gvals, f1 or f2 or f3)

    # 2. Contiguous 3-cell vertical runs
    for c, items in cols.items():
        if len(items) < 3:
            continue
        gvals = col_vals_all[c]
        for i in range(len(items) - 2):
            r1, v1, f1 = items[i]
            r2, v2, f2 = items[i + 1]
            r3, v3, f3 = items[i + 2]
            if r2 - r1 <= 2 and r3 - r2 <= 2:
                check_triplet(v1, v2, v3, "col_contig", (f"C{c}", f"R{r1}-R{r3}"), gvals, f1 or f2 or f3)

    return triplets


def scan_paper(args):
    target, wb_paths = args
    doi = target["doi"]
    t0 = time.time()
    all_triplets = []
    wb_summaries = []
    errors = []
    total_wb_formulas = 0

    for wp in wb_paths:
        bn = os.path.basename(wp)
        sheets, wb_f, err = parse_workbook_ooxml(wp)
        if err:
            errors.append({"wb": bn, "error": err})
            continue
        total_wb_formulas += wb_f
        wb_trips = []
        for sname, sdata in sheets.items():
            # Skip huge data sheets (>10000 cells) to avoid noise/slowness
            if len(sdata["cells"]) > 10000:
                continue
            trips = analyze_sheet(sname, sdata, bn, wb_f)
            wb_trips.extend(trips)
        all_triplets.extend(wb_trips)
        wb_summaries.append({
            "wb": bn,
            "sheets": len(sheets),
            "formulas": wb_f,
            "midpoints": len(wb_trips),
        })

    # Count by class
    counts = defaultdict(int)
    for tr in all_triplets:
        counts[tr["tclass"]] += 1

    # Pick representative samples: up to 5 FP-13/zero and up to 5 true continuous
    fp13_samples = [tr for tr in all_triplets if tr["tclass"].startswith("FP13")][:5]
    cont_samples = [tr for tr in all_triplets if tr["tclass"] == "TRUE_CONTINUOUS_MIDPOINT"][:5]
    fp4_samples = [tr for tr in all_triplets if tr["tclass"] == "FP4_DECIMAL_ROUNDING"][:3]
    fp1_samples = [tr for tr in all_triplets if tr["tclass"] == "FP1_LIVE_FORMULA"][:3]

    elapsed = round(time.time() - t0, 2)
    return {
        "doi": doi,
        "pmid": target.get("pmid", ""),
        "pmcid": target.get("pmcid", ""),
        "journal": target.get("journal", ""),
        "pub_year": target.get("pub_year", ""),
        "excel_mechanisms": target.get("excel_mechanisms", ""),
        "evidence_brief": target.get("evidence_brief", ""),
        "redteam_verdict_prior": target.get("redteam_verdict", ""),
        "is_pos_control": doi.lower() == POS_CONTROL_DOI,
        "n_workbooks": len(wb_paths),
        "workbooks": wb_summaries,
        "errors": errors,
        "total_formulas": total_wb_formulas,
        "total_triplets": len(all_triplets),
        "counts": dict(counts),
        "samples": {
            "fp13": fp13_samples,
            "continuous": cont_samples,
            "fp4_decimal": fp4_samples,
            "fp1_formula": fp1_samples,
        },
        "elapsed_s": elapsed,
    }


def main():
    with open(TARGETS_PATH, "r", encoding="utf-8") as f:
        targets = json.load(f)

    # Inject positive control if not already present
    if not any(t["doi"].lower() == POS_CONTROL_DOI for t in targets):
        targets.append({
            "doi": POS_CONTROL_DOI,
            "pmid": "40987840",
            "pmcid": "PMC12552130",
            "journal": "Nature Metabolism",
            "pub_year": "2025",
            "excel_mechanisms": "symmetric_midpoints",
            "evidence_brief": "[POSITIVE CONTROL RT-27 FP-13] MOESM9 Fig 3g 9/9 IEEE-754 midpoints",
            "redteam_verdict": "RETRACT_CLAIM_FP",
        })

    print(f"Loaded {len(targets)} target papers (incl. positive control).", flush=True)
    matched = build_file_index(targets)
    found_papers = sum(1 for t in targets if matched.get(t["doi"].lower().strip()))
    print(f"Matched cached workbooks for {found_papers}/{len(targets)} papers.", flush=True)

    tasks = [(t, matched.get(t["doi"].lower().strip(), [])) for t in targets]
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        for i, res in enumerate(ex.map(scan_paper, tasks), 1):
            results.append(res)
            c = res["counts"]
            print(
                f"[{i:2d}/{len(targets)}] {res['doi']:30s} wbs={res['n_workbooks']:2d} "
                f"f={res['total_formulas']:4d} trips={res['total_triplets']:3d} "
                f"FP13={c.get('FP13_LATTICE_QUANTUM',0)+c.get('FP13_ZERO_2X',0)+c.get('FP13_SMALL_INT_RATIO',0):3d} "
                f"CONT={c.get('TRUE_CONTINUOUS_MIDPOINT',0):3d} "
                f"FP4={c.get('FP4_DECIMAL_ROUNDING',0):3d} "
                f"FP1={c.get('FP1_LIVE_FORMULA',0):3d} ({res['elapsed_s']}s)",
                flush=True,
            )

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"Saved results to {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()

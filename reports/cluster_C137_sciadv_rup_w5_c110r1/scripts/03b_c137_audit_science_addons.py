#!/usr/bin/env python3
"""
Step 3b (C137): audit.science-inspired high-precision addon scanners for Cluster C137.
Runs on R2 (max 6 workers) across ALL 143 harvested open-Excel papers (540 workbooks)
AND ALL 146 Arm-2 OA PMC XMLs (extracting <table-wrap> clinical/summary tables).

Detectors added:
  1. fraction_pct_mismatch  (Excel sheets + PMC XML <table-wrap>)
  2. arm_sum_mismatch       (Excel sheets + PMC XML <table-wrap>)
  3. effect_outside_ci      (Excel sheets + PMC XML <table-wrap>, plus reversed_ci)
  4. seeded_stream_affine   (Excel <f>==None non-trivial 1D affine y=a*x+b with b!=0,
                             plus quick affine-transformed seeded-PRNG check for seeds 0..50)
  5. any_position_midpoint  (Excel <f>==None exact midpoint in ANY of the 3 replicate positions,
                             with half-unit parity leak detection)

Strict 0% FP guards:
  - Always verify <f> == None (zero formula) on Excel raw-data flags.
  - Exclude summary/Total/Mean/SD/SEM/Median/IQR/CI/FC/RichFactor headers where appropriate.
  - Exclude arithmetic progressions (time axes, grid steps), dates, IDs, coordinates.
  - Exclude <ref-list> from PMC XML table scans.
"""
import os, re, json, math, time, zipfile, random
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import openpyxl
import numpy as np

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C137_sciadv_rup_w5_c110r1"
RES = BASE / "results"
RES.mkdir(exist_ok=True)

# ---------------------------------------------------------
# Regex patterns for closed-form table checks
# ---------------------------------------------------------
# Matches "k/N (p%)" or "k / N (p %)"
FRAC_PCT_RE = re.compile(
    r"(?<!\d)(\d{1,5})\s*/\s*(\d{1,5})\s*\(\s*(\d{1,3}(?:\.\d{1,2})?)\s*%?\s*\)"
)
# Matches "k (p%)" when a column/row denominator N is explicitly given
COUNT_PCT_RE = re.compile(
    r"^\s*(\d{1,5})\s*\(\s*(\d{1,3}(?:\.\d{1,2})?)\s*%\s*\)\s*$"
)
N_HDR_RE = re.compile(r"\(\s*[nN]\s*=\s*(\d{1,6})\s*\)|\b[nN]\s*=\s*(\d{1,6})\b")

# Matches "est (low-high)" / "est [low, high]" / "est (low to high)"
DASH = r"[\-–—−]"
NUM_TOK = r"[−\-]?\d+(?:\.\d+)?"
EFFECT_CI_RE = re.compile(
    rf"(?<![\w/])({NUM_TOK})\s*[\(\[]\s*(?:95%\s*CI[:\s]*)?({NUM_TOK})\s*(?:{DASH}|\bto\b|,)\s*({NUM_TOK})\s*[\)\]]",
    re.I
)

CI_HEADER_HINT = re.compile(
    r"\b(or|hr|rr|irr|shr|beta|β|odds|hazard|risk\s*ratio|relative\s*risk|mean\s*diff|md|smd|auc|sensitivity|specificity|ppv|npv|accuracy|95%?\s*ci|ci|effect|estimate)\b",
    re.I
)
NON_CI_SKIP = re.compile(
    r"\b(chr\d+|exon|bp|nt|aa|id|pmid|doi|fig|table|step|range|iqr|min|max|age|year|month|day|page|volume|ref|median|p\s*value)\b",
    re.I
)
AXIS_HDR_SKIP = re.compile(
    r"\b(time|hour|min|sec|day|week|month|year|wavelength|mz|m/z|rt|retention|temp|temperature|dose|conc|concentration|position|index|rank|row|col|id|chr|start|end|coord|mean|average|avg|sum|total|sd|sem|se|ci|lower|upper|fdr|padj|qvalue|richfactor|foldenrichment)\b",
    re.I
)
OVERLAP_HINT = re.compile(
    r"\b(multiple|overlap|more than one|not mutually exclusive|comorbid|co-?exist|checkbox|select all|≥\s*1|at least one|per\s+patient)\b",
    re.I
)

def parse_float(s):
    return float(s.replace("−", "-").strip())

def decimals_of(s):
    s = s.replace("−", "-").strip()
    return len(s.split(".")[1]) if "." in s else 0

def check_table_grid(rows, src_info, col_is_formula=None):
    """
    Run fraction_pct_mismatch, arm_sum_mismatch, and effect_outside_ci
    on a 2D list of string cells `rows`.
    """
    out = {
        "fraction_pct_mismatch": [],
        "arm_sum_mismatch": [],
        "effect_outside_ci": [],
        "reversed_ci": [],
    }
    if not rows or len(rows) < 2:
        return out

    title_ctx = " ".join(str(x) for x in rows[0][:8]).strip()
    n_cols = max(len(r) for r in rows[:min(len(rows), 200)])
    # Gather column headers from first 3 non-empty rows
    col_hdrs = [""] * n_cols
    col_N = [None] * n_cols
    for r in rows[:3]:
        for c in range(min(n_cols, len(r))):
            val = str(r[c]).strip()
            if val:
                col_hdrs[c] = (col_hdrs[c] + " " + val).strip()[:120]
                mn = N_HDR_RE.search(val)
                if mn and col_N[c] is None:
                    nv = int(mn.group(1) or mn.group(2))
                    if 5 <= nv <= 200000:
                        col_N[c] = nv

    # Check 2: arm_sum_mismatch (header N total vs sum of arm Ns)
    full_hdr_text = " ".join(col_hdrs)
    if not OVERLAP_HINT.search(full_hdr_text) and not OVERLAP_HINT.search(title_ctx):
        tot_cols = [c for c in range(n_cols) if col_N[c] is not None and re.search(r"\b(total|overall|all\s+patients|all\s+subjects|entire|cohort)\b", col_hdrs[c], re.I)]
        arm_cols = [c for c in range(n_cols) if col_N[c] is not None and c not in tot_cols and not re.search(r"\b(p[\s\-]*value|total|overall|all\b|difference|diff)\b", col_hdrs[c], re.I)]
        if len(tot_cols) == 1 and 2 <= len(arm_cols) <= 6:
            tc = tot_cols[0]
            s_arms = sum(col_N[c] for c in arm_cols)
            if s_arms != col_N[tc] and abs(s_arms - col_N[tc]) >= 1:
                # Only flag if arms look plausibly close to total (avoid unrelated N's in multi-part tables)
                ratio = s_arms / max(1, col_N[tc])
                if 0.5 <= ratio <= 1.8:
                    out["arm_sum_mismatch"].append({
                        **src_info,
                        "kind": "header_n_sum_mismatch",
                        "total_col": col_hdrs[tc][:60],
                        "declared_total": col_N[tc],
                        "arm_sum": s_arms,
                        "diff": s_arms - col_N[tc],
                        "arms": [(col_hdrs[c][:40], col_N[c]) for c in arm_cols],
                    })

    # Scan body rows for fraction_pct_mismatch & effect_outside_ci
    for r_idx, r in enumerate(rows[:300]):
        row_lbl = str(r[0]).strip()[:60] if r else ""
        if re.search(r"\b(ref|pmid|doi|table|fig|note|footnote)\b", row_lbl, re.I):
            continue
        for c_idx in range(min(len(r), n_cols)):
            cell = str(r[c_idx]).strip()
            if not cell or len(cell) > 120:
                continue
            if col_is_formula and (r_idx, c_idx) in col_is_formula:
                continue
            hdr = col_hdrs[c_idx]

            # 1a) Inline "k/N (p%)"
            for m in FRAC_PCT_RE.finditer(cell):
                k, n, p_str = int(m.group(1)), int(m.group(2)), m.group(3)
                if n < 5 or n > 500000:
                    continue
                if k > n:
                    out["fraction_pct_mismatch"].append({
                        **src_info, "row": r_idx + 1, "col": c_idx + 1,
                        "kind": "k_gt_n", "raw": m.group(0), "k": k, "n": n, "rep_pct": float(p_str),
                    })
                    continue
                # Ensure it's really a percentage (either % sign present or matches 0-100 scale plausibly)
                has_pct = "%" in m.group(0)
                if not has_pct and "%" not in hdr:
                    continue
                rep = float(p_str)
                if rep > 100.0:
                    continue
                exp = 100.0 * k / n
                d = decimals_of(p_str)
                tol = 0.55 if d == 0 else max(0.15, 0.55 * (10 ** (-d)) + 0.05)
                if abs(rep - exp) > tol and abs(rep - exp) >= 0.5:
                    out["fraction_pct_mismatch"].append({
                        **src_info, "row": r_idx + 1, "col": c_idx + 1,
                        "kind": "inline_frac_pct", "raw": m.group(0),
                        "k": k, "n": n, "rep_pct": rep, "exp_pct": round(exp, 2), "diff_pp": round(rep - exp, 2),
                        "row_lbl": row_lbl, "hdr": hdr[:50],
                    })

            # 1b) "k (p%)" against explicit column header N (skip if row label suggests missing/subtotal!)
            if col_N[c_idx] is not None and not re.search(r"\b(missing|unknown|other|subset|subgroup|among|of those|valid|available)\b", row_lbl, re.I):
                m2 = COUNT_PCT_RE.match(cell)
                if m2:
                    k, p_str = int(m2.group(1)), m2.group(2)
                    n = col_N[c_idx]
                    rep = float(p_str)
                    if n >= 10 and 0 <= k <= n and rep <= 100.0:
                        exp = 100.0 * k / n
                        d = decimals_of(p_str)
                        tol = 0.55 if d == 0 else max(0.25, 0.55 * (10 ** (-d)) + 0.1)
                        # Require >= 1.5 pp gap for column-N inference to guarantee zero denominator-subset FP
                        if abs(rep - exp) > max(tol, 1.5):
                            out["fraction_pct_mismatch"].append({
                                **src_info, "row": r_idx + 1, "col": c_idx + 1,
                                "kind": "colN_count_pct", "raw": cell,
                                "k": k, "n": n, "rep_pct": rep, "exp_pct": round(exp, 2), "diff_pp": round(rep - exp, 2),
                                "row_lbl": row_lbl, "hdr": hdr[:50],
                            })

            # 3) effect_outside_ci & reversed_ci
            if ("(" in cell or "[" in cell) and not NON_CI_SKIP.search(hdr) and not NON_CI_SKIP.search(row_lbl):
                # Require CI hint in header, cell, or row label to avoid matching benign ranges like "45 (22-68)" age!
                if CI_HEADER_HINT.search(hdr) or "ci" in cell.lower() or CI_HEADER_HINT.search(row_lbl):
                    for me in EFFECT_CI_RE.finditer(cell):
                        est_s, lo_s, hi_s = me.group(1), me.group(2), me.group(3)
                        # Guard against dates like "2021 (10-12)" or integers where it's clearly count (min-max)
                        if re.match(r"^(19|20)\d\d$", est_s):
                            continue
                        if decimals_of(est_s) == 0 and decimals_of(lo_s) == 0 and decimals_of(hi_s) == 0 and "ci" not in cell.lower() and not re.search(r"\b(or|hr|rr|beta)\b", hdr, re.I):
                            continue
                        try:
                            est, lo, hi = parse_float(est_s), parse_float(lo_s), parse_float(hi_s)
                        except Exception:
                            continue
                        if lo == 0 and hi == 0 and est == 0:
                            continue
                        tol = max(1e-3, 0.55 * (10 ** (-max(decimals_of(est_s), decimals_of(lo_s), decimals_of(hi_s)))))
                        if lo > hi + tol:
                            out["reversed_ci"].append({
                                **src_info, "row": r_idx + 1, "col": c_idx + 1,
                                "raw": me.group(0), "est": est, "lo": lo, "hi": hi,
                                "row_lbl": row_lbl, "hdr": hdr[:50],
                            })
                        elif est < lo - tol or est > hi + tol:
                            out["effect_outside_ci"].append({
                                **src_info, "row": r_idx + 1, "col": c_idx + 1,
                                "raw": me.group(0), "est": est, "lo": lo, "hi": hi,
                                "row_lbl": row_lbl, "hdr": hdr[:50],
                            })

    # Limit per-table noise
    for k in out:
        out[k] = out[k][:12]
    return out

# ---------------------------------------------------------
# Precompute small Python MT19937 random() streams for quick check
# ---------------------------------------------------------
SEED_STREAMS = {}
for s in range(0, 51):
    rng = random.Random(s)
    SEED_STREAMS[s] = [rng.random() for _ in range(16)]

def is_arithmetic_seq(vals, tol=1e-6):
    if len(vals) < 4:
        return False
    diffs = [vals[i+1] - vals[i] for i in range(len(vals) - 1)]
    d0 = diffs[0]
    return all(abs(d - d0) <= tol * max(1.0, abs(d0)) for d in diffs)

def has_half_unit_parity_leak(v1, v2, vm):
    """True when vm has 1 more decimal place ending in '5' than both v1 and v2."""
    def dp(x):
        s = f"{abs(x):.8f}".rstrip("0")
        return len(s.split(".")[1]) if "." in s else 0
    d1, d2, dm = dp(v1), dp(v2), dp(vm)
    s_m = f"{abs(vm):.8f}".rstrip("0")
    return dm == max(d1, d2) + 1 and s_m.endswith("5")

def audit_excel_paper(task):
    group_id, paper_id, pdir_str = task
    pdir = Path(pdir_str)
    xlsxs = sorted([f for f in pdir.iterdir() if f.is_file() and f.suffix.lower() == ".xlsx"])
    res = {
        "group_id": group_id,
        "paper_id": paper_id,
        "n_xlsx": len(xlsxs),
        "fraction_pct_mismatch": [],
        "arm_sum_mismatch": [],
        "effect_outside_ci": [],
        "reversed_ci": [],
        "seeded_stream_affine": [],
        "any_position_midpoint": [],
        "errors": [],
    }

    for xf in xlsxs[:45]:
        if xf.stat().st_size > 25_000_000:
            continue
        try:
            wb_v = openpyxl.load_workbook(str(xf), data_only=True, read_only=True)
            wb_f = openpyxl.load_workbook(str(xf), data_only=False, read_only=True)
        except Exception as e:
            res["errors"].append(f"open:{xf.name}:{str(e)[:60]}")
            continue
        try:
            for sh in wb_v.sheetnames[:35]:
                ws_v = wb_v[sh]
                ws_f = wb_f[sh]
                str_rows = []
                formula_coords = set()
                cols_num = defaultdict(dict)
                cols_hdr = defaultdict(list)

                for r_idx, (rv, rf) in enumerate(zip(ws_v.iter_rows(values_only=True), ws_f.iter_rows(values_only=True)), 1):
                    if r_idx > 2500:
                        break
                    srow = []
                    for c_idx, (vv, vf) in enumerate(zip(rv, rf), 1):
                        if c_idx > 100:
                            break
                        is_f = isinstance(vf, str) and vf.startswith("=")
                        if is_f:
                            formula_coords.add((r_idx - 1, c_idx - 1))
                        srow.append("" if vv is None else str(vv))
                        if isinstance(vv, str) and vv.strip() and len(cols_hdr[c_idx]) < 3:
                            cols_hdr[c_idx].append(vv.strip()[:50])
                        elif isinstance(vv, (int, float)) and not isinstance(vv, bool) and math.isfinite(vv):
                            if not is_f:
                                cols_num[c_idx][r_idx] = float(vv)
                    if r_idx <= 300:
                        str_rows.append(srow)

                # Closed-form table checks on Excel sheet
                src_info = {"file": xf.name, "sheet": sh}
                tbl_res = check_table_grid(str_rows, src_info, col_is_formula=formula_coords)
                for k in ("fraction_pct_mismatch", "arm_sum_mismatch", "effect_outside_ci", "reversed_ci"):
                    if tbl_res[k]:
                        res[k].extend(tbl_res[k])

                active_cols = sorted([c for c, m in cols_num.items() if len(m) >= 5])
                if len(active_cols) > 70:
                    active_cols = active_cols[:70]

                # 4) seeded_stream_affine:
                # 4a) Check non-trivial 1D affine y = a*x + b (a != 0,1; b != 0) on <f>==None float columns
                for i_idx in range(len(active_cols)):
                    c1 = active_cols[i_idx]
                    h1 = " ".join(cols_hdr[c1]).lower()
                    if AXIS_HDR_SKIP.search(h1):
                        continue
                    m1 = cols_num[c1]
                    # 4b) Quick seeded Python random() affine match (len>=7)
                    if len(m1) >= 7:
                        rows1 = sorted(m1.keys())
                        v1_list = [m1[r] for r in rows1[:10]]
                        if len(set(v1_list)) >= 6 and all(abs(x - round(x)) > 1e-4 for x in v1_list):
                            v_arr = np.array(v1_list, dtype=float)
                            if np.std(v_arr) > 1e-6:
                                vn = (v_arr - v_arr.mean()) / np.std(v_arr)
                                for seed, svals in SEED_STREAMS.items():
                                    u = np.array(svals[:len(v_arr)], dtype=float)
                                    un = (u - u.mean()) / np.std(u)
                                    r_corr = float(np.dot(vn, un) / len(v_arr))
                                    if abs(r_corr) > 0.99995:
                                        res["seeded_stream_affine"].append({
                                            "file": xf.name, "sheet": sh, "kind": "mt19937_python_seed_affine",
                                            "col": c1, "hdr": h1[:40], "seed": seed, "n": len(v_arr),
                                            "pearson_r": round(r_corr, 8), "samples": [round(x, 6) for x in v1_list[:6]],
                                        })
                                        break

                    for j_idx in range(i_idx + 1, len(active_cols)):
                        c2 = active_cols[j_idx]
                        h2 = " ".join(cols_hdr[c2]).lower()
                        if AXIS_HDR_SKIP.search(h2):
                            continue
                        m2 = cols_num[c2]
                        sr = sorted(set(m1.keys()) & set(m2.keys()))
                        if len(sr) < 8:
                            continue
                        x = np.array([m1[r] for r in sr[:200]], dtype=float)
                        y = np.array([m2[r] for r in sr[:200]], dtype=float)
                        # Require non-trivial floats, non-constant, non-arithmetic axes
                        if np.std(x) < 1e-6 or np.std(y) < 1e-6:
                            continue
                        if len(set(np.round(x, 5))) < 6 or len(set(np.round(y, 5))) < 6:
                            continue
                        if sum(1 for v in x if abs(v - round(v)) > 1e-5) < 6:
                            continue
                        if sum(1 for v in y if abs(v - round(v)) > 1e-5) < 6:
                            continue
                        if is_arithmetic_seq(x[:12]) or is_arithmetic_seq(y[:12]):
                            continue
                        r_val = float(np.corrcoef(x, y)[0, 1])
                        if not math.isfinite(r_val) or abs(r_val) < 0.999999:
                            continue
                        slope, intercept = np.polyfit(x, y, 1)
                        # Non-trivial affine: slope not 0, ±1, powers of 10; intercept clearly nonzero!
                        if abs(slope) < 1e-4 or any(abs(abs(slope) - p) < 1e-4 for p in (1.0, 2.0, 0.5, 10.0, 100.0, 1000.0, 0.1, 0.01, 0.001, 1.8, 0.555556)):
                            continue
                        if abs(intercept) < 1e-3 * max(1.0, float(np.std(y))):
                            continue
                        resid = y - (slope * x + intercept)
                        max_res = float(np.max(np.abs(resid)))
                        if max_res < 1e-4 * max(1.0, float(np.std(y))) and max_res < 5e-3:
                            res["seeded_stream_affine"].append({
                                "file": xf.name, "sheet": sh, "kind": "zero_formula_1d_affine",
                                "c1": c1, "c2": c2, "h1": h1[:35], "h2": h2[:35],
                                "n": len(x), "slope": round(float(slope), 7), "intercept": round(float(intercept), 7),
                                "r": round(r_val, 9), "max_resid": round(max_res, 8),
                                "samples": [(sr[k], round(float(x[k]), 5), round(float(y[k]), 5)) for k in range(min(5, len(x)))],
                            })

                # 5) any_position_midpoint: check ALL 3 positions (0, 1, 2) among nearby column triples
                for idx_c in range(len(active_cols) - 2):
                    c1, c2, c3 = active_cols[idx_c], active_cols[idx_c + 1], active_cols[idx_c + 2]
                    if c3 - c1 > 5:
                        continue
                    hs = [" ".join(cols_hdr[c]).lower() for c in (c1, c2, c3)]
                    if any(AXIS_HDR_SKIP.search(h) for h in hs):
                        continue
                    m1, m2, m3 = cols_num[c1], cols_num[c2], cols_num[c3]
                    sr = sorted(set(m1.keys()) & set(m2.keys()) & set(m3.keys()))
                    if len(sr) < 4:
                        continue
                    # Skip if all 3 rows look like arithmetic steps horizontally
                    hits_pos = {0: [], 1: [], 2: []}
                    parity_pos = {0: 0, 1: 0, 2: 0}
                    tot_non_eq = 0
                    for r in sr[:200]:
                        v = (m1[r], m2[r], m3[r])
                        if max(v) - min(v) < 1e-3:
                            continue
                        # Require at least 2 non-integer values OR half-unit leak
                        if sum(1 for x in v if abs(x - round(x)) > 1e-5) < 2:
                            continue
                        tot_non_eq += 1
                        for mid_i in (0, 1, 2):
                            o1, o2 = [x for i, x in enumerate(v) if i != mid_i]
                            if abs(v[mid_i] - (o1 + o2) / 2.0) < 5e-5:
                                hits_pos[mid_i].append((r, round(v[0], 5), round(v[1], 5), round(v[2], 5)))
                                if has_half_unit_parity_leak(o1, o2, v[mid_i]):
                                    parity_pos[mid_i] += 1
                    if tot_non_eq < 4:
                        continue
                    for mid_i in (0, 1, 2):
                        h_list = hits_pos[mid_i]
                        # High precision gate: either >=5 exact midpoints with >=75% rate, OR >=4 with >=3 parity leaks!
                        if (len(h_list) >= 5 and len(h_list) / tot_non_eq >= 0.75) or (len(h_list) >= 4 and parity_pos[mid_i] >= 3):
                            res["any_position_midpoint"].append({
                                "file": xf.name, "sheet": sh,
                                "cols": [c1, c2, c3],
                                "midpoint_pos": mid_i + 1,
                                "midpoint_col": (c1, c2, c3)[mid_i],
                                "hdrs": [h[:25] for h in hs],
                                "n_exact": len(h_list), "n_tot": tot_non_eq,
                                "parity_leaks": parity_pos[mid_i],
                                "samples": h_list[:6],
                            })
        finally:
            wb_v.close()
            wb_f.close()

    for k in ("fraction_pct_mismatch", "arm_sum_mismatch", "effect_outside_ci", "reversed_ci", "seeded_stream_affine", "any_position_midpoint"):
        res[k] = res[k][:15]
    return res

def extract_xml_tables(xml_path: Path):
    """Extract <table-wrap> tables from a PMC JATS XML as list of (label, rows)."""
    raw = xml_path.read_text(encoding="utf-8", errors="ignore")
    # Strip <ref-list>
    raw = re.sub(r"<ref-list\b.*?</ref-list>", " ", raw, flags=re.S | re.I)
    try:
        root = ET.fromstring(raw)
    except Exception:
        return []
    tables = []
    for tw in root.iter():
        if tw.tag.split("}")[-1] != "table-wrap":
            continue
        lbl = ""
        for ch in tw:
            tg = ch.tag.split("}")[-1]
            if tg == "label":
                lbl = " ".join("".join(ch.itertext()).split()).strip()
        rows = []
        for tr in tw.iter():
            if tr.tag.split("}")[-1] == "tr":
                cells = []
                for td in tr:
                    if td.tag.split("}")[-1] in ("td", "th"):
                        txt = " ".join("".join(td.itertext()).split()).strip()
                        colspan = 1
                        try:
                            colspan = min(10, int(td.attrib.get("colspan", "1")))
                        except Exception:
                            colspan = 1
                        cells.append(txt)
                        for _ in range(colspan - 1):
                            cells.append("")
                if cells:
                    rows.append(cells)
        if rows:
            tables.append((lbl or "Table", rows))
    return tables

def audit_xml_tables():
    out = {
        "n_xmls": 0,
        "n_tables": 0,
        "fraction_pct_mismatch": [],
        "arm_sum_mismatch": [],
        "effect_outside_ci": [],
        "reversed_ci": [],
    }
    xml_root = BASE / "pmc_xml_arm2"
    if not xml_root.exists():
        return out
    for hdir in sorted(xml_root.iterdir()):
        if not hdir.is_dir():
            continue
        for xf in sorted(hdir.glob("*.xml")):
            out["n_xmls"] += 1
            for lbl, rows in extract_xml_tables(xf):
                out["n_tables"] += 1
                src = {"hub": hdir.name, "pmcid": xf.stem, "table": lbl}
                tr = check_table_grid(rows, src)
                for k in ("fraction_pct_mismatch", "arm_sum_mismatch", "effect_outside_ci", "reversed_ci"):
                    if tr[k]:
                        out[k].extend(tr[k])
    return out

if __name__ == "__main__":
    t0 = time.time()
    tasks = []
    scan_roots = [
        ("Arm1A_SciAdv_China", BASE / "xlsx_arm1a_sciadv"),
        ("Arm1B_RUP_JCB_China", BASE / "xlsx_arm1b_rup" / "JCB"),
        ("Arm1B_RUP_JEM_China", BASE / "xlsx_arm1b_rup" / "JEM"),
        ("Arm1C_IntlCtrl_eLife", BASE / "xlsx_arm1c_ctrl" / "eLife"),
        ("Arm1C_IntlCtrl_EMBO", BASE / "xlsx_arm1c_ctrl" / "EMBO"),
        ("Arm1C_IntlCtrl_SciAdv", BASE / "xlsx_arm1c_ctrl" / "SciAdv"),
    ]
    for hub_dir in sorted((BASE / "xlsx_arm2_hubs").iterdir()):
        if hub_dir.is_dir():
            scan_roots.append((hub_dir.name, hub_dir))

    for gid, rdir in scan_roots:
        if not rdir.exists():
            continue
        for pdir in sorted(rdir.iterdir()):
            if pdir.is_dir() and any(f.is_file() and f.suffix.lower() == ".xlsx" for f in pdir.iterdir()):
                tasks.append((gid, pdir.name, str(pdir)))

    print(f"[03b] Launching audit.science addons across {len(tasks)} Excel papers (max 6 workers)...", flush=True)
    excel_results = []
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(audit_excel_paper, t): t for t in tasks}
        done = 0
        for fu in as_completed(futs):
            done += 1
            excel_results.append(fu.result())
            if done % 30 == 0 or done == len(tasks):
                print(f"  [03b] Excel {done}/{len(tasks)} ({time.time()-t0:.1f}s)", flush=True)

    counts = {k: sum(1 for r in excel_results if r[k]) for k in ("fraction_pct_mismatch", "arm_sum_mismatch", "effect_outside_ci", "reversed_ci", "seeded_stream_affine", "any_position_midpoint")}
    print(f"[03b] Excel paper-level hit counts: {counts}", flush=True)

    xml_res = audit_xml_tables()
    print(f"[03b] XML table audit: {xml_res['n_xmls']} XMLs, {xml_res['n_tables']} tables | "
          f"frac_pct={len(xml_res['fraction_pct_mismatch'])}, arm_sum={len(xml_res['arm_sum_mismatch'])}, "
          f"effect_ci={len(xml_res['effect_outside_ci'])}, rev_ci={len(xml_res['reversed_ci'])}", flush=True)

    payload = {
        "n_excel_papers": len(excel_results),
        "excel_paper_hit_counts": counts,
        "excel_results": excel_results,
        "xml_tables_result": xml_res,
        "elapsed_s": round(time.time() - t0, 1),
    }
    (RES / "c137_audit_science_addons.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"[03b] DONE in {time.time()-t0:.1f}s -> results/c137_audit_science_addons.json", flush=True)

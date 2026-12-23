#!/usr/bin/env python3
"""
Method Wave M6 Deterministic Closed-Form Consistency Scanner.
Runs on R2 with max 8 worker processes.
Checks EVERY table & abstract in manifest_m6.csv for:
  1. effect_outside_ci
  2. regression_exp_beta
  3. pooled_outside_subgroups
  4. arm_sum_mismatch
  5. fraction_pct_mismatch
  6. repeated_stat_collision
Outputs candidate JSONL files strictly separated by arm:
  - candidates_armA_china.jsonl
  - candidates_armB_useu.jsonl
  - scan_summary.json
"""
import csv
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

BASE_DIR = Path.home() / "audit_M6_meta_mr_epi"
MANIFEST_CSV = BASE_DIR / "manifest_m6.csv"
OUT_ARMA = BASE_DIR / "candidates_armA_china.jsonl"
OUT_ARMB = BASE_DIR / "candidates_armB_useu.jsonl"
SUMMARY_JSON = BASE_DIR / "scan_summary.json"

MINUS_MAP = str.maketrans({"−": "-", "–": "-", "—": "-", "‑": "-", "‐": "-", "−": "-"})

NUM_RE = r"[+-]?\d+(?:\.\d+)?"
EFFECT_CI_INLINE_RE = re.compile(
    rf"(?P<val>{NUM_RE})\s*[\(\[]\s*(?:95%\s*CI[:\s]*)?(?P<lo>{NUM_RE})\s*(?:,|;|to|\s-\s|(?<=\d)-(?=[+-]?\d))\s*(?P<hi>{NUM_RE})\s*[\)\]]",
    re.I,
)
CI_PAIR_RE = re.compile(
    rf"^\s*[\(\[]?\s*(?P<lo>{NUM_RE})\s*(?:,|;|to|\s-\s|(?<=\d)-(?=[+-]?\d))\s*(?P<hi>{NUM_RE})\s*[\)\]]?\s*$",
    re.I,
)
ABSTRACT_EFFECT_RE = re.compile(
    rf"\b(?P<metric>a?OR|a?HR|a?RR|SMD|WMD|MD|β|beta|odds\s+ratio|hazard\s+ratio|risk\s+ratio)\s*(?:=|of|was|were|:)?\s*"
    rf"(?P<val>{NUM_RE})\s*[\(\[]\s*(?:95%\s*(?:CI|confidence\s+interval)[:\s]*)?(?P<lo>{NUM_RE})\s*(?:,|;|to|\s-\s|(?<=\d)-(?=[+-]?\d))\s*(?P<hi>{NUM_RE})\s*[\)\]]",
    re.I,
)
N_PCT_RE = re.compile(r"^\s*(?P<n>\d{1,7})\s*\(\s*(?P<pct>\d+(?:\.\d+)?)\s*%?\s*\)\s*$")
HEADER_N_RE = re.compile(r"[\(\[,;\s][nN]\s*=\s*(?P<N>\d{1,3}(?:,\d{3})+|\d+)")
SINGLE_NUM_RE = re.compile(rf"^\s*(?P<num>{NUM_RE})\s*[*†‡§#]*\s*$")
P_VAL_RE = re.compile(r"^\s*(?:<\s*)?(?:0?\.\d+|\d+(?:\.\d+)?\s*[eE][+-]?\d+|\d+(?:\.\d+)?\s*[×xX]\s*10\s*[\^−-]?\d+)\s*$")

BAD_EFFECT_HDR_RE = re.compile(
    r"\b(p[\s\-]?value|pval|iqr|interquartile|range|median|mean|sd|se|std|standard\s+deviation|"
    r"event|total|cases|controls|sample|age|year|bmi|i2|i²|q[\s\-]?stat|heterogeneity|egg|power|f[\s\-]?stat|snp)\b",
    re.I,
)
EFFECT_HDR_RE = re.compile(
    r"\b(a?or|a?hr|a?rr|odds\s*ratio|hazard\s*ratio|risk\s*ratio|relative\s*risk|smd|wmd|md|"
    r"mean\s*difference|effect\s*size|ivw|beta|β|coeff|estimate)\b",
    re.I,
)
RATIO_HDR_RE = re.compile(
    r"\b(a?or|a?hr|a?rr|odds\s*ratio|hazard\s*ratio|risk\s*ratio|relative\s*risk)\b",
    re.I,
)
BETA_HDR_RE = re.compile(
    r"(\bbeta\b|β|\bcoef(?:ficient)?\b|\blog[\s\-]?(?:or|hr|rr)\b|\bb\s*\(se\)|\bregression\s*coeff)",
    re.I,
)
SCALING_HDR_RE = re.compile(
    r"\b(sd|standardiz|z[\s\-]?score|iqr|log2|log10|ln\(|per\s+\d+|quartile|tertile|quintile|change)\b",
    re.I,
)
CI_HDR_RE = re.compile(r"(95%\s*ci|confidence\s*interval|\bci\b|lci|uci|lower|upper)", re.I)
MODEL_NUM_RE = re.compile(r"\b(model\s*\d+|crude|unadjusted|adjusted|univariate|multivariate|multivariable|fully\s+adjusted|minimally\s+adjusted)\b", re.I)

POOLED_ROW_RE = re.compile(
    r"^\s*(overall|pooled|total|combined|summary|all\s+studies|meta[\s\-]?analysis|random[\s\-]?effects?|fixed[\s\-]?effects?|re\s+model|fe\s+model)\b",
    re.I,
)
SKIP_SUBGROUP_ROW_RE = re.compile(
    r"(sensitivity|leave[\s\-]?one|heterogeneity|i2|i²|q[\s\-]?value|p[\s\-]?for|egger|begg|intercept|"
    r"pleiotropy|mr[\s\-]?presso|cochran|global\s+test|model\s+fit|reference|ref\.?|1\.00\s*\(ref)",
    re.I,
)
TABLE1_CAPTION_RE = re.compile(
    r"\b(baseline|characteristics?|demographics?|clinical\s+features?|table\s+1\b)\b",
    re.I,
)


def norm(s):
    if not s:
        return ""
    return " ".join(s.translate(MINUS_MAP).split())


def text_of(el):
    if el is None:
        return ""
    return norm("".join(el.itertext()))


def decimals_of(s):
    s = s.strip().lstrip("+-")
    if "." in s:
        return len(s.split(".")[1])
    return 0


def parse_table_grid(table_el):
    """Expand thead and tbody respecting rowspan and colspan."""
    def expand_section(rows):
        grid = []
        occupied = {}  # (r, c) -> text
        for r_idx, tr in enumerate(rows):
            row = []
            c_idx = 0
            for cell in tr:
                if cell.tag not in ("th", "td"):
                    continue
                while (r_idx, c_idx) in occupied:
                    row.append(occupied[(r_idx, c_idx)])
                    c_idx += 1
                txt = text_of(cell)
                try:
                    rs = max(1, min(50, int(cell.attrib.get("rowspan", 1))))
                except ValueError:
                    rs = 1
                try:
                    cs = max(1, min(30, int(cell.attrib.get("colspan", 1))))
                except ValueError:
                    cs = 1
                for dc in range(cs):
                    row.append(txt)
                    for dr in range(1, rs):
                        occupied[(r_idx + dr, c_idx + dc)] = txt
                c_idx += cs
            while (r_idx, c_idx) in occupied:
                row.append(occupied[(r_idx, c_idx)])
                c_idx += 1
            grid.append(row)
        if not grid:
            return []
        max_c = max(len(r) for r in grid)
        for r in grid:
            if len(r) < max_c:
                r.extend([""] * (max_c - len(r)))
        return grid

    thead_rows = table_el.findall("./thead/tr")
    tbody_rows = table_el.findall("./tbody/tr")
    if not tbody_rows:
        tbody_rows = table_el.findall("./tr")
    head_grid = expand_section(thead_rows)
    body_grid = expand_section(tbody_rows)

    ncols = 0
    if head_grid:
        ncols = max(ncols, len(head_grid[0]))
    if body_grid:
        ncols = max(ncols, len(body_grid[0]))
    if ncols == 0:
        return [], []

    # Pad grids to same column count
    for g in (head_grid, body_grid):
        for r in g:
            if len(r) < ncols:
                r.extend([""] * (ncols - len(r)))

    # Build composite headers
    headers = []
    for c in range(ncols):
        parts = []
        for hr in head_grid:
            t = hr[c].strip()
            if t and (not parts or parts[-1] != t):
                parts.append(t)
        headers.append(" | ".join(parts))
    return headers, body_grid


def model_tag(hdr):
    m = MODEL_NUM_RE.findall(hdr)
    if not m:
        return ""
    return "|".join(x.lower().replace(" ", "") for x in m)


def check_effect_ci(val_s, lo_s, hi_s, metric_hint=""):
    try:
        v = float(val_s)
        lo = float(lo_s)
        hi = float(hi_s)
    except ValueError:
        return None
    if lo > hi:
        # Exclude weird ranges like negative? No, lo > hi is truly inverted if both positive or valid numbers
        return {"kind": "inverted_ci", "val": v, "lo": lo, "hi": hi, "gap": round(lo - hi, 6)}
    if lo == hi:
        return None
    # Rounding tolerance
    d_min = min(decimals_of(val_s), decimals_of(lo_s), decimals_of(hi_s))
    if d_min == 0:
        tol = 1.05
    elif d_min == 1:
        tol = 0.11
    elif d_min == 2:
        tol = 0.016
    else:
        tol = max(0.005, 1.5 * (10 ** (-d_min)))

    if v < lo - tol:
        gap = lo - v
        if gap > tol:
            return {"kind": "below_ci", "val": v, "lo": lo, "hi": hi, "gap": round(gap, 6)}
    elif v > hi + tol:
        gap = v - hi
        if gap > tol:
            return {"kind": "above_ci", "val": v, "lo": lo, "hi": hi, "gap": round(gap, 6)}
    return None


def scan_paper(row):
    xml_path = Path(row["xml_path"])
    if not xml_path.exists():
        return {"ok": False, "meta": row, "findings": []}
    try:
        art = ET.parse(xml_path).getroot()
    except Exception:
        return {"ok": False, "meta": row, "findings": []}

    findings = []
    # Check abstract text
    abs_els = art.findall(".//article-meta/abstract")
    abs_text = " ".join(text_of(a) for a in abs_els)
    if abs_text:
        for m in ABSTRACT_EFFECT_RE.finditer(abs_text):
            val_s, lo_s, hi_s = m.group("val"), m.group("lo"), m.group("hi")
            res = check_effect_ci(val_s, lo_s, hi_s, m.group("metric"))
            if res:
                findings.append({
                    "check": "effect_outside_ci",
                    "location": "abstract",
                    "metric": m.group("metric"),
                    "raw": m.group(0)[:180],
                    "detail": res,
                    "context": abs_text[max(0, m.start() - 80):min(len(abs_text), m.end() + 80)],
                })

    # Inspect every table
    for t_idx, tw in enumerate(art.findall(".//table-wrap")):
        t_label = text_of(tw.find("./label")) or f"Table {t_idx + 1}"
        t_cap = text_of(tw.find("./caption"))[:400]
        t_foot = text_of(tw.find("./table-wrap-foot"))[:400]
        tbl = tw.find(".//table")
        if tbl is None:
            continue
        headers, body = parse_table_grid(tbl)
        if not body:
            continue
        ncols = len(headers)

        # ---- CHECK 1: effect_outside_ci (inline + adjacent column) ----
        for c in range(ncols):
            hdr = headers[c]
            if BAD_EFFECT_HDR_RE.search(hdr) and not EFFECT_HDR_RE.search(hdr):
                continue
            hdr_is_effect = bool(EFFECT_HDR_RE.search(hdr))
            hdr_is_ratio_or_ci = hdr_is_effect or bool(CI_HDR_RE.search(hdr))
            # Check inline "val (lo-hi)" cells
            if hdr_is_ratio_or_ci or any(EFFECT_CI_INLINE_RE.search(r[c]) for r in body[:15]):
                for r_idx, r in enumerate(body):
                    cell = r[c]
                    if not cell or len(cell) > 80:
                        continue
                    # Skip mean (range) or IQR cells explicitly labeled
                    row_lbl = r[0][:120]
                    if re.search(r"\b(iqr|range|median|mean|min[\s\-]max|q1[\s\-]q3|percentile|age|year|follow[\s\-]?up|bmi|weight|height|dose|duration)\b", row_lbl, re.I) and not EFFECT_HDR_RE.search(hdr):
                        continue
                    if re.search(r"\b(median|iqr|range|age|year|follow[\s\-]?up|days?|months?|weeks?|hours?)\b", hdr, re.I):
                        continue
                    m = EFFECT_CI_INLINE_RE.search(cell)
                    if m:
                        # Must either have an effect header or look like OR/HR/RR (95% CI in header/caption)
                        if not (EFFECT_HDR_RE.search(hdr) or re.search(r"95%\s*ci|confidence\s+interval", hdr, re.I) or re.search(r"\b(or|hr|rr|beta|β|smd|md|wmd)\b", t_cap, re.I)):
                            continue
                        # Avoid catching "val (p = 0.01)" etc
                        res = check_effect_ci(m.group("val"), m.group("lo"), m.group("hi"), hdr)
                        if res:
                            # Reject p-value misparsed as lo/hi like 1.2 (0.8-0.01) or extreme non-CI
                            findings.append({
                                "check": "effect_outside_ci",
                                "location": t_label,
                                "caption": t_cap[:250],
                                "row_idx": r_idx,
                                "row_label": row_lbl,
                                "col_header": hdr[:150],
                                "raw": cell[:150],
                                "detail": res,
                                "mode": "inline",
                            })

            # Adjacent column check: col c is effect, col c+1 is 95% CI
            if hdr_is_effect and c + 1 < ncols and CI_HDR_RE.search(headers[c + 1]) and not re.search(r"p[\s\-]?value|pval", headers[c + 1], re.I):
                for r_idx, r in enumerate(body):
                    m1 = SINGLE_NUM_RE.match(r[c])
                    m2 = CI_PAIR_RE.match(r[c + 1])
                    if m1 and m2:
                        res = check_effect_ci(m1.group("num"), m2.group("lo"), m2.group("hi"), hdr)
                        if res:
                            findings.append({
                                "check": "effect_outside_ci",
                                "location": t_label,
                                "caption": t_cap[:250],
                                "row_idx": r_idx,
                                "row_label": r[0][:120],
                                "col_header": f"{hdr[:100]} || {headers[c+1][:100]}",
                                "raw": f"{r[c]} || {r[c+1]}",
                                "detail": res,
                                "mode": "adjacent_col",
                            })

        # ---- CHECK 2: regression_exp_beta ----
        beta_cols = [
            c for c in range(ncols)
            if BETA_HDR_RE.search(headers[c])
            and not RATIO_HDR_RE.search(headers[c])
            and not CI_HDR_RE.search(headers[c])
            and not SCALING_HDR_RE.search(headers[c])
            and not BAD_EFFECT_HDR_RE.search(headers[c])
        ]
        ratio_cols = [
            c for c in range(ncols)
            if RATIO_HDR_RE.search(headers[c])
            and not BETA_HDR_RE.search(headers[c])
            and not SCALING_HDR_RE.search(headers[c])
            and not re.search(r"\b(p[\s\-]?value|pval)\b", headers[c], re.I)
        ]
        # Skip if table caption mentions standardized / per SD / Z-score
        cap_scaling = bool(re.search(r"\b(per\s+sd|per\s+1[\s\-]sd|standardized|z[\s\-]?score)\b", t_cap + " " + t_foot, re.I))
        if beta_cols and ratio_cols and not cap_scaling:
            for bc in beta_cols:
                bm = model_tag(headers[bc])
                for rc in ratio_cols:
                    rm = model_tag(headers[rc])
                    if bm and rm and bm != rm:
                        continue
                    # Pair only if same model tag (or neither has a model tag) and reasonably close
                    if abs(bc - rc) > 4:
                        continue
                    for r_idx, r in enumerate(body):
                        mb = SINGLE_NUM_RE.match(r[bc])
                        mr_inline = EFFECT_CI_INLINE_RE.match(r[rc])
                        mr_single = SINGLE_NUM_RE.match(r[rc])
                        if not mb:
                            continue
                        or_s = mr_single.group("num") if mr_single else (mr_inline.group("val") if mr_inline else None)
                        if not or_s:
                            continue
                        try:
                            beta = float(mb.group("num"))
                            ratio = float(or_s)
                        except ValueError:
                            continue
                        if abs(beta) > 10 or ratio <= 0:
                            continue
                        exp_b = math.exp(beta)
                        abs_diff = abs(ratio - exp_b)
                        rel_err = abs_diff / ratio if ratio != 0 else 999.0
                        if rel_err > 0.05 and abs_diff > 0.05:
                            findings.append({
                                "check": "regression_exp_beta",
                                "location": t_label,
                                "caption": t_cap[:250],
                                "row_idx": r_idx,
                                "row_label": r[0][:120],
                                "col_header": f"{headers[bc][:90]} vs {headers[rc][:90]}",
                                "raw": f"beta={r[bc]}, ratio={r[rc]}",
                                "detail": {
                                    "beta": beta,
                                    "reported_ratio": ratio,
                                    "exp_beta": round(exp_b, 4),
                                    "abs_diff": round(abs_diff, 4),
                                    "rel_err": round(rel_err, 4),
                                },
                            })

        # ---- CHECK 3: pooled_outside_subgroups ----
        if row["subtype"] == "Meta" or re.search(r"\b(meta[\s\-]?analysis|pooled|forest|random[\s\-]?effects|fixed[\s\-]?effects)\b", t_cap, re.I):
            eff_cols = [c for c in range(1, ncols) if EFFECT_HDR_RE.search(headers[c]) and not BAD_EFFECT_HDR_RE.search(headers[c]) and not BETA_HDR_RE.search(headers[c])]
            for ec in eff_cols:
                def extract_est(cell):
                    m1 = EFFECT_CI_INLINE_RE.match(cell)
                    if m1:
                        return float(m1.group("val"))
                    m2 = SINGLE_NUM_RE.match(cell)
                    if m2:
                        return float(m2.group("num"))
                    return None

                pooled_rows = []
                sub_vals = []
                for r_idx, r in enumerate(body):
                    lbl = r[0].strip()
                    if not lbl or SKIP_SUBGROUP_ROW_RE.search(lbl):
                        continue
                    v = extract_est(r[ec])
                    if v is None:
                        continue
                    if POOLED_ROW_RE.match(lbl):
                        pooled_rows.append((r_idx, lbl, v))
                    else:
                        sub_vals.append((r_idx, lbl, v))

                if len(pooled_rows) == 1 and len(sub_vals) >= 3:
                    p_idx, p_lbl, p_val = pooled_rows[0]
                    vals = [x[2] for x in sub_vals]
                    vmin, vmax = min(vals), max(vals)
                    tol = max(0.02, 0.01 * abs(p_val))
                    if p_val < vmin - tol or p_val > vmax + tol:
                        findings.append({
                            "check": "pooled_outside_subgroups",
                            "location": t_label,
                            "caption": t_cap[:250],
                            "row_idx": p_idx,
                            "row_label": p_lbl[:120],
                            "col_header": headers[ec][:120],
                            "raw": f"pooled={p_val} vs {len(vals)} rows [{vmin}, {vmax}]",
                            "detail": {
                                "pooled": p_val,
                                "sub_min": vmin,
                                "sub_max": vmax,
                                "n_subgroups": len(vals),
                                "sample_subgroups": [(x[1][:40], x[2]) for x in sub_vals[:8]],
                            },
                        })

        # ---- CHECK 4: arm_sum_mismatch (Table 1 headers with n=N) ----
        if TABLE1_CAPTION_RE.search(t_cap) and ncols >= 4:
            col_ns = []
            for c in range(1, ncols):
                m = HEADER_N_RE.search(" " + headers[c])
                if m:
                    col_ns.append((c, headers[c], int(m.group("N").replace(",", ""))))
            if len(col_ns) >= 3:
                total_candidates = [x for x in col_ns if re.search(r"\b(total|overall|all)\b", x[1], re.I)]
                arm_candidates = [x for x in col_ns if not re.search(r"\b(total|overall|all)\b", x[1], re.I)]
                if len(total_candidates) == 1 and len(arm_candidates) >= 2:
                    t_c, t_h, t_N = total_candidates[0]
                    a_sum = sum(x[2] for x in arm_candidates)
                    if t_N > 0 and a_sum != t_N:
                        findings.append({
                            "check": "arm_sum_mismatch",
                            "location": t_label,
                            "caption": t_cap[:250],
                            "row_idx": -1,
                            "row_label": "HEADER_N",
                            "col_header": f"{t_h[:80]} vs {len(arm_candidates)} arms",
                            "raw": f"Total={t_N}, Sum={a_sum}, diff={a_sum - t_N}",
                            "detail": {
                                "total_N": t_N,
                                "arm_sum": a_sum,
                                "diff": a_sum - t_N,
                                "arms": [(x[1][:50], x[2]) for x in arm_candidates],
                            },
                        })

        # ---- CHECK 5: fraction_pct_mismatch ----
        for c in range(1, ncols):
            m = HEADER_N_RE.search(" " + headers[c])
            if not m:
                continue
            col_N = int(m.group("N").replace(",", ""))
            if col_N < 10:
                continue
            col_checks = 0
            col_mismatches = []
            for r_idx, r in enumerate(body):
                mp = N_PCT_RE.match(r[c])
                if not mp:
                    continue
                n_val = int(mp.group("n"))
                pct = float(mp.group("pct"))
                if pct < 0 or pct > 100:
                    continue
                col_checks += 1
                exp_pct = 100.0 * n_val / col_N
                diff = abs(exp_pct - pct)
                if diff > 1.0:
                    col_mismatches.append((r_idx, r[0][:100], r[c], n_val, pct, round(exp_pct, 2), round(diff, 2)))
            # Anti-FP: if >50% of cells in column mismatch (and >=3), it's likely row-% or different denominator
            if col_checks >= 2 and col_mismatches and len(col_mismatches) / col_checks <= 0.5:
                for (r_idx, rlbl, raw, n_val, pct, exp_pct, diff) in col_mismatches:
                    findings.append({
                        "check": "fraction_pct_mismatch",
                        "location": t_label,
                        "caption": t_cap[:250],
                        "row_idx": r_idx,
                        "row_label": rlbl,
                        "col_header": headers[c][:120],
                        "raw": raw,
                        "detail": {
                            "n": n_val,
                            "col_N": col_N,
                            "reported_pct": pct,
                            "expected_pct": exp_pct,
                            "diff_pp": diff,
                        },
                    })

        # ---- CHECK 6: repeated_stat_collision ----
        stat_map = defaultdict(list)  # tuple_sig -> list of (r_idx, row_label, col_idx, raw)
        p_cols = [c for c in range(ncols) if re.search(r"\bp[\s\-]?value\b|\bpval\b|^\s*p\s*$", headers[c], re.I)]
        for r_idx, r in enumerate(body):
            rlbl = re.sub(r"\s+", " ", r[0].strip()).lower()
            if not rlbl or rlbl in ("total", "overall", "all", "reference", "ref", "unadjusted", "model 1", "model 2", "model 3", "ivw", "mr egger", "weighted median"):
                continue
            for c in range(1, ncols):
                cell = r[c]
                m = EFFECT_CI_INLINE_RE.match(cell)
                if m:
                    vs, ls, hs = m.group("val"), m.group("lo"), m.group("hi")
                    # High precision required: >= 2 decimals on all three numbers
                    if decimals_of(vs) >= 2 and decimals_of(ls) >= 2 and decimals_of(hs) >= 2:
                        if vs == "1.00" and ls == "1.00" and hs == "1.00":
                            continue
                        p_str = ""
                        for pc in p_cols:
                            if pc > c and abs(pc - c) <= 3 and r[pc].strip():
                                p_str = r[pc].strip()
                                break
                        # Require p-value present with >= 2 decimals, OR very high precision (>= 3 decimals) on effect+CI
                        high_prec = (decimals_of(vs) >= 3 and decimals_of(ls) >= 3 and decimals_of(hs) >= 3)
                        if (p_str and P_VAL_RE.match(p_str) and not p_str.startswith("<") and decimals_of(p_str) >= 2) or high_prec:
                            sig = (c, vs, ls, hs, p_str)
                            stat_map[sig].append((r_idx, r[0][:100], cell, p_str))

        for sig, hits in stat_map.items():
            distinct_labels = set(re.sub(r"\s+", " ", h[1].strip()).lower() for h in hits)
            if len(distinct_labels) >= 2:
                findings.append({
                    "check": "repeated_stat_collision",
                    "location": t_label,
                    "caption": t_cap[:250],
                    "row_idx": hits[0][0],
                    "row_label": " vs ".join(h[1][:50] for h in hits[:3]),
                    "col_header": headers[sig[0]][:120],
                    "raw": f"{sig[1]} ({sig[2]}-{sig[3]}) p={sig[4]}",
                    "detail": {
                        "n_collisions": len(distinct_labels),
                        "rows": [{"r": h[0], "label": h[1], "cell": h[2], "p": h[3]} for h in hits[:5]],
                    },
                })

    return {"ok": True, "meta": row, "findings": findings}


def main():
    if not MANIFEST_CSV.exists():
        print(f"ERROR: {MANIFEST_CSV} not found", file=sys.stderr)
        sys.exit(1)

    with MANIFEST_CSV.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"Loaded {len(rows)} papers from {MANIFEST_CSV}", flush=True)

    armA_papers = 0
    armB_papers = 0
    armA_findings = 0
    armB_findings = 0
    by_check = defaultdict(Counter)
    by_subtype = defaultdict(lambda: Counter())
    by_arm_paper_hit = {"ArmA": defaultdict(set), "ArmB": defaultdict(set)}

    with OUT_ARMA.open("w", encoding="utf-8") as fa, OUT_ARMB.open("w", encoding="utf-8") as fb:
        with ProcessPoolExecutor(max_workers=8) as ex:
            futs = [ex.submit(scan_paper, r) for r in rows]
            done = 0
            for fut in as_completed(futs):
                done += 1
                res = fut.result()
                if not res["ok"]:
                    continue
                meta = res["meta"]
                arm = meta["arm"]
                sub = meta["subtype"]
                pmcid = meta["pmcid"]
                if arm == "ArmA":
                    armA_papers += 1
                else:
                    armB_papers += 1
                by_subtype[f"{arm}_{sub}"]["papers"] += 1

                if res["findings"]:
                    rec = {
                        "pmcid": pmcid,
                        "pmid": meta["pmid"],
                        "doi": meta["doi"],
                        "year": meta["year"],
                        "journal": meta["journal"],
                        "title": meta["title"],
                        "corresp_author": meta["corresp_author"],
                        "primary_institution": meta["primary_institution"],
                        "arm": arm,
                        "subtype": sub,
                        "country": meta["country"],
                        "n_findings": len(res["findings"]),
                        "checks": sorted(set(x["check"] for x in res["findings"])),
                        "findings": res["findings"],
                    }
                    if arm == "ArmA":
                        fa.write(json.dumps(rec, ensure_ascii=False) + "\n")
                        armA_findings += len(res["findings"])
                    else:
                        fb.write(json.dumps(rec, ensure_ascii=False) + "\n")
                        armB_findings += len(res["findings"])
                    for x in res["findings"]:
                        ck = x["check"]
                        by_check[arm][ck] += 1
                        by_arm_paper_hit[arm][ck].add(pmcid)
                        by_subtype[f"{arm}_{sub}"][f"raw_{ck}"] += 1
                    by_subtype[f"{arm}_{sub}"]["flagged_papers"] += 1

                if done % 200 == 0 or done == len(rows):
                    print(f"Scanned {done}/{len(rows)} papers (ArmA flagged={armA_findings} alerts, ArmB={armB_findings} alerts)", flush=True)

    summary = {
        "armA_papers_scanned": armA_papers,
        "armB_papers_scanned": armB_papers,
        "armA_raw_alerts": armA_findings,
        "armB_raw_alerts": armB_findings,
        "by_check_raw_alerts": {k: dict(v) for k, v in by_check.items()},
        "by_check_unique_papers": {
            arm: {ck: len(ps) for ck, ps in d.items()} for arm, d in by_arm_paper_hit.items()
        },
        "by_subtype": {k: dict(v) for k, v in by_subtype.items()},
    }
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("SCAN SUMMARY:")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

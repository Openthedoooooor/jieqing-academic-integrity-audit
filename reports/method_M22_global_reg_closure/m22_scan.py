#!/usr/bin/env python3
"""
Method Wave M22 Scanner:
Exact M13 4-Way Multivariable Regression Closure (C1-C4) + M1 Closed-Form Clinical-Math (R1-R7).
Runs on R1 with MAX_WORKERS = 6.
Zero drift from M13's hardened parser & check thresholds.
"""
import json
import math
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from scipy.stats import norm, chi2

WORK_DIR = Path.home() / "audit_M22_global_reg_closure"
XML_DIR = WORK_DIR / "xmls"
MANIFEST_PATH = WORK_DIR / "cohort_manifest.json"
OUT_CANDIDATES = WORK_DIR / "m22_raw_candidates.json"
OUT_M1_CANDIDATES = WORK_DIR / "m22_m1_raw_candidates.json"
OUT_DENOMS = WORK_DIR / "m22_denominators.json"
OUT_PAPER_LOG = WORK_DIR / "m22_per_paper.json"

MAX_WORKERS = 6

# ---------- Normalization helpers (exact M13) ----------
def clean_txt(s):
    if not s:
        return ""
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").replace("\u2010", "-")
    s = s.replace("\u00a0", " ").replace("\u2009", " ").replace("\u202f", " ").replace("\u00b7", ".")
    s = re.sub(r"\s+", " ", s).strip()
    return s

def elem_text(el):
    if el is None:
        return ""
    return clean_txt("".join(el.itertext()))

NUM_RE = re.compile(r"^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?$")

def parse_single_float(s):
    s = clean_txt(s)
    if not s or s.lower() in ("-", "na", "n/a", "ref", "ref.", "reference", "—", "–", ""):
        return None, 0
    s_clean = re.sub(r"[\*†‡§#]+$", "", s).strip()
    s_clean = s_clean.replace(",", "")
    if re.match(r"^[<>≤≥]", s_clean):
        return None, 0
    if NUM_RE.match(s_clean):
        try:
            val = float(s_clean)
            dec = len(s_clean.split(".")[1].split("e")[0].split("E")[0]) if "." in s_clean and "e" not in s_clean.lower() else 0
            return val, dec
        except Exception:
            return None, 0
    return None, 0

def parse_p_value(s):
    s = clean_txt(s)
    if not s:
        return None, ""
    s = re.sub(r"[\*†‡§#]+$", "", s).strip().replace(",", "")
    m_lt = re.match(r"^[<≤]\s*(\d*\.?\d+(?:[eE][+-]?\d+)?)$", s)
    if m_lt:
        try:
            return float(m_lt.group(1)), "<"
        except Exception:
            return None, ""
    m_gt = re.match(r"^[>≥]\s*(\d*\.?\d+(?:[eE][+-]?\d+)?)$", s)
    if m_gt:
        try:
            return float(m_gt.group(1)), ">"
        except Exception:
            return None, ""
    val, _ = parse_single_float(s)
    if val is not None:
        return val, "="
    return None, ""

OR_CI_RE = re.compile(
    r"^\s*([+-]?\d*\.?\d+)\s*[\(\[]\s*([+-]?\d*\.?\d+)\s*(?:[-–—,~]|to)\s*([+-]?\d*\.?\d+)\s*[\)\]]"
)

def parse_or_ci(s):
    s = clean_txt(s)
    s_no_star = re.sub(r"[\*†‡§#]+", "", s).strip()
    m = OR_CI_RE.match(s_no_star)
    if not m:
        m2 = re.match(r"^\s*([+-]?\d*\.?\d+)\s*[\(\[]\s*([+-]?\d*\.?\d+)\s*,\s*([+-]?\d*\.?\d+)\s*[\)\]]", s_no_star)
        if m2:
            m = m2
    if not m:
        return None
    try:
        pt = float(m.group(1))
        lo = float(m.group(2))
        hi = float(m.group(3))
        dec_pt = len(m.group(1).split(".")[1]) if "." in m.group(1) else 0
        dec_lo = len(m.group(2).split(".")[1]) if "." in m.group(2) else 0
        dec_hi = len(m.group(3).split(".")[1]) if "." in m.group(3) else 0
        return pt, lo, hi, dec_pt, dec_lo, dec_hi
    except Exception:
        return None

def parse_ci_only(s):
    s = clean_txt(s)
    s = re.sub(r"[\*†‡§#]+", "", s).strip()
    if not s or len(s) > 45:
        return None
    m = re.match(r"^\s*[\(\[]?\s*([+-]?\d*\.?\d+)\s*(?:[-–—~]|to|,)\s*([+-]?\d*\.?\d+)\s*[\)\]]?\s*$", s)
    if not m:
        return None
    try:
        lo = float(m.group(1))
        hi = float(m.group(2))
        dec_lo = len(m.group(1).split(".")[1]) if "." in m.group(1) else 0
        dec_hi = len(m.group(2).split(".")[1]) if "." in m.group(2) else 0
        return lo, hi, dec_lo, dec_hi
    except Exception:
        return None

def expand_section(section_el):
    if section_el is None:
        return []
    rows = section_el.findall("./tr")
    grid = {}
    max_r = len(rows)
    max_c = 0
    for r_idx, tr in enumerate(rows):
        c_idx = 0
        for cell in list(tr):
            tag = cell.tag.split("}")[-1].lower()
            if tag not in ("th", "td"):
                continue
            while (r_idx, c_idx) in grid:
                c_idx += 1
            rs = 1
            cs = 1
            try:
                rs = max(1, min(15, int(cell.attrib.get("rowspan", "1"))))
            except Exception:
                rs = 1
            try:
                cs = max(1, min(20, int(cell.attrib.get("colspan", "1"))))
            except Exception:
                cs = 1
            txt = elem_text(cell)
            for dr in range(rs):
                for dc in range(cs):
                    grid[(r_idx + dr, c_idx + dc)] = txt
            c_idx += cs
            if c_idx > max_c:
                max_c = c_idx
    return [[grid.get((r, c), "") for c in range(max_c)] for r in range(max_r)]

# ---------- Exact M13 column role classification ----------
def classify_col_header(h_low, h_top):
    hl = h_low.lower().strip()
    if re.search(r"std\.?\s*beta|standardized|std\s*coef|β\s*'|beta\s*'|\br2\b|r-square|vif|tolerance|brier|auc|c-index", hl):
        return "other"
    if re.search(r"\bexp\s*\(\s*[bβ]\s*\)", hl) and re.search(r"95%?\s*ci|ci", hl):
        return "OR_CI"
    if re.search(r"\b(a?or|a?hr|rr|irr|odds\s*ratio|hazard\s*ratio)\b", hl) and re.search(r"95%?\s*ci|ci", hl):
        return "OR_CI"
    if re.search(r"\b(95%?\s*ci|confidence\s*interval)\b", hl):
        if re.search(r"\b(lower|low|ll|lcl)\b", hl):
            return "CI_L"
        if re.search(r"\b(upper|up|ul|ucl|high)\b", hl):
            return "CI_H"
        if re.search(r"\bb\b|\bbeta\b|β|coef", hl) and not re.search(r"\b(or|hr|exp)\b", hl):
            return "other"
        return "CI"
    if re.search(r"\b(lower|lcl|95%?\s*ci\s*lower)\b", hl):
        return "CI_L"
    if re.search(r"\b(upper|ucl|95%?\s*ci\s*upper)\b", hl):
        return "CI_H"
    if re.search(r"\bexp\s*\(\s*[bβ]\s*\)|\b(a?or|a?hr|odds\s*ratio|hazard\s*ratio)\b", hl):
        return "OR"
    if re.search(r"\bwald\b|wald\s*[χxχ²2]|wald\s*chi", hl):
        return "Wald"
    if re.search(r"^s\.?e\.?$|\bstandard\s*error\b|\bstd\.?\s*error\b|\bstd\.?\s*err\b|\bs\.e\.\b|\bse\b", hl):
        return "SE"
    if re.search(r"^p$|^p[\s\-]?value$|^sig\.?$|^pr\s*\(\s*>\s*\|z\|\s*\)$|\bp[\s\-]?val\b|^p\s*\(", hl):
        return "P"
    if re.search(r"^z$|^z[\s\-]?(value|score|stat|statistic)?$", hl):
        return "z"
    if re.search(r"^t$|^t[\s\-]?(value|score|stat|statistic)?$", hl):
        return "t"
    if re.search(r"^b$|^β$|^beta$|^log[\s\-]?(or|hr)$|^coef\.?$|^coefficient$|^reg\.?\s*coef|^estimate$|^b\s*value$|^β\s*value$", hl):
        return "B"
    if re.search(r"^[χx]2$|^[χx]²$|chi[\s\-]?square", hl):
        return "Wald"
    return "other"

def build_blocks(header_grid):
    if not header_grid:
        return [], [], [], []
    ncols = max(len(r) for r in header_grid)
    low_hdr = header_grid[-1]
    top_hdr = [" ".join(r[c] for r in header_grid[:-1] if c < len(r)) for c in range(ncols)]
    roles = [classify_col_header(low_hdr[c] if c < len(low_hdr) else "", top_hdr[c]) for c in range(ncols)]

    blocks = []
    cur = {}
    cur_group = None
    for c in range(ncols):
        r = roles[c]
        if r == "other":
            continue
        grp = top_hdr[c].strip().lower()
        if cur and (r in cur or (grp and cur_group and grp != cur_group)):
            if len(cur) >= 2:
                blocks.append((cur_group or "Block", cur))
            cur = {}
        cur[r] = c
        if grp:
            cur_group = grp
    if len(cur) >= 2:
        blocks.append((cur_group or "Block", cur))
    return blocks, roles, low_hdr, top_hdr

LINEAR_CTX_RE = re.compile(
    r"(multiple\s+linear\s+regression|linear\s+regression\s+analysis|multivariate\s+linear|"
    r"adjusted\s+r2|adjusted\s+r²|std\.?\s*beta|standardized\s+coefficient)",
    re.I,
)
LOGISTIC_COX_CTX_RE = re.compile(
    r"(logistic\s+regression|cox\s+(?:proportional\s+hazards?|regression)|"
    r"odds\s+ratio|hazard\s+ratio|\bexp\s*\(\s*[bβ]\s*\)|\bwald\b)",
    re.I,
)
PER_SD_RE = re.compile(r"(per[\s\-]?sd|per\s+1[\s\-]?sd|per\s+standard\s+deviation|z[\s\-]?score|standardized|per\s+log|log2|log10)", re.I)
REF_ROW_RE = re.compile(r"\b(ref|reference|constant|intercept|baseline)\b", re.I)

# ---------- M1 Closed-Form Clinical-Math helpers ----------
EXPLICIT_FRAC_PCT_RE = re.compile(r"\b(\d{1,5})\s*/\s*(\d{1,5})\s*\(\s*(\d{1,3}(?:\.\d+)?)\s*%?\s*\)")
COL_N_RE = re.compile(r"[\(\[]\s*[nN]\s*=\s*(\d{1,6}(?:,\d{3})*)\s*[\)\]]")
MED_IQR_RE = re.compile(
    r"^\s*([+-]?\d+(?:\.\d+)?)\s*[\(\[]\s*([+-]?\d+(?:\.\d+)?)\s*(?:[-–—,~;]|to)\s*([+-]?\d+(?:\.\d+)?)\s*[\)\]]\s*$"
)
MEAN_SD_RE = re.compile(r"^\s*([+-]?\d+(?:\.\d+)?)\s*(?:±|\+/-|\+\-)\s*([+-]?\d+(?:\.\d+)?)\s*$")
NONNEG_VAR_RE = re.compile(
    r"\b(age|bmi|body\s+mass\s+index|weight|height|systolic|diastolic|heart\s+rate|"
    r"glucose|creatinine|albumin|cholesterol|duration|length\s+of\s+stay|follow[\s\-]?up|"
    r"hospital\s+stay|operation\s+time|blood\s+loss|survival\s+time)\b",
    re.I,
)

def scan_m1_table(label, caption, foot, thead_grid, tbody_grid, meta):
    m1_findings = []
    ncols = max(len(r) for r in thead_grid) if thead_grid else 0
    low_hdr = thead_grid[-1] if thead_grid else []
    full_hdrs = [" | ".join(r) for r in thead_grid]
    hdr_joined = " | ".join(full_hdrs)
    ctx_txt = f"{label} {caption} {foot}"

    # R1: Explicit k/N (p%) in same cell
    for r_idx, row in enumerate(tbody_grid):
        var_name = clean_txt(row[0]) if row else ""
        for c_idx, cell_raw in enumerate(row[1:], start=1):
            c_txt = clean_txt(cell_raw)
            for m in EXPLICIT_FRAC_PCT_RE.finditer(c_txt):
                k = int(m.group(1))
                N = int(m.group(2))
                p_rep = float(m.group(3))
                if N >= 10 and 0 <= k <= N:
                    exact = 100.0 * k / N
                    # Allow generous rounding tolerance (1.5 pp)
                    if abs(p_rep - exact) > 1.5:
                        m1_findings.append({
                            "pmcid": meta["pmcid"], "pmid": meta["pmid"], "doi": meta["doi"],
                            "arm": meta["arm"], "country": meta["country"],
                            "journal_display": meta["journal_display"], "year": meta["year"],
                            "institution": meta["institution"], "title": meta["title"],
                            "rule": "M1_R1_fraction_pct_mismatch",
                            "table_label": label, "caption": caption[:220], "foot": foot[:200],
                            "hdr": hdr_joined[:240], "row_idx": r_idx, "variable": var_name[:80],
                            "cell": c_txt[:100],
                            "detail": f"Explicit {k}/{N} = {exact:.2f}% vs printed {p_rep:.2f}% (diff={abs(p_rep-exact):.2f} pp)",
                            "diff_pp": round(abs(p_rep - exact), 2),
                        })

    # R3: Median outside [IQR] / [Min, Max]
    for c_idx in range(min(ncols, len(low_hdr))):
        h_full = " ".join(r[c_idx] for r in thead_grid if c_idx < len(r)).lower()
        is_med_hdr = bool(re.search(r"\bmedian\b", h_full)) and bool(re.search(r"\biqr\b|interquartile|range|min|max|q1|p25|25th", h_full))
        for r_idx, row in enumerate(tbody_grid):
            if c_idx >= len(row):
                continue
            var_name = clean_txt(row[0]) if row else ""
            row_is_med = bool(re.search(r"\bmedian\b", var_name, re.I)) and bool(re.search(r"\biqr\b|range|q1|p25", var_name, re.I))
            if not (is_med_hdr or row_is_med):
                continue
            # Skip mean/SD rows
            if re.search(r"\bmean\b|\bsd\b|\bor\b|\bhr\b|\baor\b|\bahr\b|odds\s+ratio|hazard\s+ratio|95%?\s*ci", var_name + " " + h_full, re.I):
                continue
            c_txt = clean_txt(row[c_idx])
            m = MED_IQR_RE.match(c_txt)
            if not m:
                continue
            med, lo, hi = float(m.group(1)), float(m.group(2)), float(m.group(3))
            if lo < hi and (med < lo - 0.01 or med > hi + 0.01):
                m1_findings.append({
                    "pmcid": meta["pmcid"], "pmid": meta["pmid"], "doi": meta["doi"],
                    "arm": meta["arm"], "country": meta["country"],
                    "journal_display": meta["journal_display"], "year": meta["year"],
                    "institution": meta["institution"], "title": meta["title"],
                    "rule": "M1_R3_median_outside_iqr",
                    "table_label": label, "caption": caption[:220], "foot": foot[:200],
                    "hdr": hdr_joined[:240], "row_idx": r_idx, "variable": var_name[:80],
                    "cell": c_txt[:100],
                    "detail": f"Median {med} strictly outside [{lo}, {hi}]",
                    "diff_pp": 0.0,
                })

    # R4: Impossible SD <= 0 or negative Mean for non-negative variables
    for r_idx, row in enumerate(tbody_grid):
        var_name = clean_txt(row[0]) if row else ""
        if re.search(r"change|diff|delta|Δ|z[\s\-]?score|t[\s\-]?score", var_name, re.I):
            continue
        is_nonneg = bool(NONNEG_VAR_RE.search(var_name))
        for c_idx, cell_raw in enumerate(row[1:], start=1):
            c_txt = clean_txt(cell_raw)
            m = MEAN_SD_RE.match(c_txt)
            if not m:
                continue
            mean_v, sd_v = float(m.group(1)), float(m.group(2))
            if sd_v < 0:
                m1_findings.append({
                    "pmcid": meta["pmcid"], "pmid": meta["pmid"], "doi": meta["doi"],
                    "arm": meta["arm"], "country": meta["country"],
                    "journal_display": meta["journal_display"], "year": meta["year"],
                    "institution": meta["institution"], "title": meta["title"],
                    "rule": "M1_R4_impossible_sd",
                    "table_label": label, "caption": caption[:220], "foot": foot[:200],
                    "hdr": hdr_joined[:240], "row_idx": r_idx, "variable": var_name[:80],
                    "cell": c_txt[:100],
                    "detail": f"Negative SD in {c_txt}",
                    "diff_pp": 0.0,
                })
            elif is_nonneg and mean_v < 0:
                m1_findings.append({
                    "pmcid": meta["pmcid"], "pmid": meta["pmid"], "doi": meta["doi"],
                    "arm": meta["arm"], "country": meta["country"],
                    "journal_display": meta["journal_display"], "year": meta["year"],
                    "institution": meta["institution"], "title": meta["title"],
                    "rule": "M1_R4_impossible_sd",
                    "table_label": label, "caption": caption[:220], "foot": foot[:200],
                    "hdr": hdr_joined[:240], "row_idx": r_idx, "variable": var_name[:80],
                    "cell": c_txt[:100],
                    "detail": f"Negative Mean for non-negative variable '{var_name}': {c_txt}",
                    "diff_pp": 0.0,
                })

    # R5: Impossible P > 1.000 in ANY clinical table
    for c_idx in range(min(ncols, len(low_hdr))):
        h_l = low_hdr[c_idx].lower().strip()
        if not re.search(r"^p$|^p[\s\-]?value$|^sig\.?$|\bp[\s\-]?val\b", h_l):
            continue
        for r_idx, row in enumerate(tbody_grid):
            if c_idx >= len(row):
                continue
            p_raw = clean_txt(row[c_idx])
            pv, pop = parse_p_value(p_raw)
            if pv is not None and pv > 1.0001 and pop == "=":
                # Reject EU decimal comma like 0,5
                if re.fullmatch(r"0,\d+", p_raw.strip()):
                    continue
                m1_findings.append({
                    "pmcid": meta["pmcid"], "pmid": meta["pmid"], "doi": meta["doi"],
                    "arm": meta["arm"], "country": meta["country"],
                    "journal_display": meta["journal_display"], "year": meta["year"],
                    "institution": meta["institution"], "title": meta["title"],
                    "rule": "M1_R5_p_gt_1",
                    "table_label": label, "caption": caption[:220], "foot": foot[:200],
                    "hdr": hdr_joined[:240], "row_idx": r_idx, "variable": clean_txt(row[0])[:80],
                    "cell": p_raw[:100],
                    "detail": f"Impossible P={p_raw} (> 1.000)",
                    "diff_pp": 0.0,
                })

    # R6: Youden Index mismatch (Youden != Sens + Spec - 1)
    sens_c = spec_c = youd_c = None
    for c_idx in range(min(ncols, len(low_hdr))):
        hl = low_hdr[c_idx].lower().strip()
        if re.search(r"sensitiv", hl) and not re.search(r"ci", hl):
            sens_c = c_idx
        elif re.search(r"specific", hl) and not re.search(r"1\s*-\s*spec|ci", hl):
            spec_c = c_idx
        elif re.search(r"youden", hl) and not re.search(r"cutoff|cut-off|threshold|value", hl):
            youd_c = c_idx
    if sens_c is not None and spec_c is not None and youd_c is not None:
        for r_idx, row in enumerate(tbody_grid):
            if max(sens_c, spec_c, youd_c) >= len(row):
                continue
            sv, _ = parse_single_float(row[sens_c].replace("%", ""))
            pv, _ = parse_single_float(row[spec_c].replace("%", ""))
            yv, _ = parse_single_float(row[youd_c].replace("%", ""))
            if sv is None or pv is None or yv is None:
                continue
            if sv > 1.05 or pv > 1.05:
                if sv <= 100.5 and pv <= 100.5:
                    sv, pv = sv / 100.0, pv / 100.0
                else:
                    continue
            y_norm = yv / 100.0 if ("%" in row[youd_c] or (yv > 2.0 and yv <= 100.5)) else yv
            expected = sv + pv - 1.0
            if abs(y_norm - expected) > 0.03:
                m1_findings.append({
                    "pmcid": meta["pmcid"], "pmid": meta["pmid"], "doi": meta["doi"],
                    "arm": meta["arm"], "country": meta["country"],
                    "journal_display": meta["journal_display"], "year": meta["year"],
                    "institution": meta["institution"], "title": meta["title"],
                    "rule": "M1_R6_youden_mismatch",
                    "table_label": label, "caption": caption[:220], "foot": foot[:200],
                    "hdr": hdr_joined[:240], "row_idx": r_idx, "variable": clean_txt(row[0])[:80],
                    "cell": f"Sens={row[sens_c]}, Spec={row[spec_c]}, Youden={row[youd_c]}",
                    "detail": f"Youden printed {y_norm:.3f} vs exact Sens+Spec-1 = {expected:.3f} (diff={abs(y_norm-expected):.3f})",
                    "diff_pp": round(abs(y_norm - expected) * 100, 2),
                })

    # R2: Male + Female strictly > column N
    for c_idx in range(1, min(ncols, len(low_hdr))):
        h_all = " ".join(r[c_idx] for r in thead_grid if c_idx < len(r))
        m_n = COL_N_RE.search(h_all)
        if not m_n:
            continue
        col_n = int(m_n.group(1).replace(",", ""))
        if col_n < 20:
            continue
        male_v = fem_v = None
        for r_idx, row in enumerate(tbody_grid):
            if c_idx >= len(row):
                continue
            v0 = clean_txt(row[0]).lower().strip()
            mc = re.match(r"^(\d{1,6}(?:,\d{3})*)\s*\(", clean_txt(row[c_idx]))
            if not mc:
                continue
            cnt = int(mc.group(1).replace(",", ""))
            if re.fullmatch(r"(male|men|boys)(?:\s*,?\s*n\s*\(%\))?", v0) and male_v is None:
                male_v = cnt
            elif re.fullmatch(r"(female|women|girls)(?:\s*,?\s*n\s*\(%\))?", v0) and fem_v is None:
                fem_v = cnt
        if male_v is not None and fem_v is not None and (male_v + fem_v > col_n + 1):
            m1_findings.append({
                "pmcid": meta["pmcid"], "pmid": meta["pmid"], "doi": meta["doi"],
                "arm": meta["arm"], "country": meta["country"],
                "journal_display": meta["journal_display"], "year": meta["year"],
                "institution": meta["institution"], "title": meta["title"],
                "rule": "M1_R2_subgroup_sum_gt_N",
                "table_label": label, "caption": caption[:220], "foot": foot[:200],
                "hdr": hdr_joined[:240], "row_idx": 0, "variable": f"Male+Female col '{low_hdr[c_idx]}'",
                "cell": f"{male_v} + {fem_v} = {male_v+fem_v} > N={col_n}",
                "detail": f"Male ({male_v}) + Female ({fem_v}) = {male_v+fem_v} strictly exceeds column N={col_n}",
                "diff_pp": float(male_v + fem_v - col_n),
            })

    return m1_findings

def scan_paper(args):
    xml_path_str, meta = args
    xml_path = Path(xml_path_str)
    try:
        raw_bytes = xml_path.read_bytes()
        root = ET.fromstring(raw_bytes)
    except Exception:
        return None

    tables = root.findall(".//table-wrap")
    findings = []
    m1_findings = []

    paper_flags = {
        "has_reg_block": False,
        "has_B_OR": False,
        "has_B_SE_Wald": False,
        "has_B_SE_z": False,
        "has_OR_CI": False,
        "has_B_SE_CI": False,
        "has_CI_P": False,
        "has_Wald_P": False,
        "n_tables": len(tables),
    }

    for t_idx, tw in enumerate(tables):
        label = elem_text(tw.find("./label")) or f"Table_{t_idx+1}"
        caption = elem_text(tw.find("./caption"))
        foot = elem_text(tw.find("./table-wrap-foot"))
        table_el = tw.find(".//table")
        if table_el is None:
            continue

        thead_grid = expand_section(table_el.find("./thead"))
        tbody_grid = expand_section(table_el.find("./tbody"))
        if not tbody_grid or len(tbody_grid) < 2:
            continue
        if not thead_grid:
            thead_grid = [tbody_grid[0]]
            tbody_grid = tbody_grid[1:]

        # Run M1 closed-form clinical-math checks on ALL tables
        m1_findings.extend(scan_m1_table(label, caption, foot, thead_grid, tbody_grid, meta))

        # Run EXACT M13 regression closure checks
        ctx = f"{label} {caption} {foot}"
        is_linear_only = bool(LINEAR_CTX_RE.search(ctx)) and not bool(LOGISTIC_COX_CTX_RE.search(ctx))
        if is_linear_only:
            continue
        has_rescaled_note = bool(PER_SD_RE.search(foot))

        blocks, roles, low_hdr, top_hdr = build_blocks(thead_grid)
        if not blocks:
            continue

        raw_hdrs = [" | ".join(r) for r in thead_grid]

        for b_name, b_cols in blocks:
            has_or = ("OR" in b_cols or "OR_CI" in b_cols)
            has_ci = ("OR_CI" in b_cols or "CI" in b_cols or ("CI_L" in b_cols and "CI_H" in b_cols))
            has_b = ("B" in b_cols)
            has_se = ("SE" in b_cols)
            has_wald = ("Wald" in b_cols)
            has_z = ("z" in b_cols)
            has_p = ("P" in b_cols)
            has_t = ("t" in b_cols)

            if not (has_or or (has_b and has_se and (has_wald or has_z))):
                continue
            if has_t and not has_or:
                continue

            paper_flags["has_reg_block"] = True
            if has_b and has_or:
                paper_flags["has_B_OR"] = True
            if has_b and has_se and has_wald:
                paper_flags["has_B_SE_Wald"] = True
            if has_b and has_se and has_z:
                paper_flags["has_B_SE_z"] = True
            if has_or and has_ci:
                paper_flags["has_OR_CI"] = True
            if has_b and has_se and has_or and has_ci:
                paper_flags["has_B_SE_CI"] = True
            if has_or and has_ci and has_p:
                paper_flags["has_CI_P"] = True
            if (has_wald or has_z) and has_p:
                paper_flags["has_Wald_P"] = True

            for r_idx, row in enumerate(tbody_grid):
                if not row:
                    continue
                var_name = clean_txt(row[0]) if len(row) > 0 else ""
                if not var_name:
                    continue
                if REF_ROW_RE.search(var_name):
                    continue
                row_full = " ".join(row)
                if re.search(r"\b(ref|reference)\b", row_full, re.I) and "1.00" in row_full:
                    continue

                def cell(role):
                    c = b_cols.get(role)
                    if c is None or c >= len(row):
                        return ""
                    return clean_txt(row[c])

                b_raw = cell("B")
                se_raw = cell("SE")
                wald_raw = cell("Wald")
                z_raw = cell("z")
                or_ci_raw = cell("OR_CI")
                or_raw = cell("OR")
                ci_raw = cell("CI")
                cil_raw = cell("CI_L")
                cih_raw = cell("CI_H")
                p_raw = cell("P")

                b_val, b_dec = parse_single_float(b_raw) if b_raw else (None, 0)
                se_val, se_dec = parse_single_float(se_raw) if se_raw else (None, 0)
                wald_val, wald_dec = parse_single_float(wald_raw) if wald_raw else (None, 0)
                z_val, z_dec = parse_single_float(z_raw) if z_raw else (None, 0)

                or_val, or_dec = None, 0
                lo_val, hi_val, lo_dec, hi_dec = None, None, 0, 0

                if or_ci_raw:
                    parsed = parse_or_ci(or_ci_raw)
                    if parsed:
                        or_val, lo_val, hi_val, or_dec, lo_dec, hi_dec = parsed
                else:
                    if or_raw:
                        or_val, or_dec = parse_single_float(or_raw)
                    if ci_raw:
                        parsed_ci = parse_ci_only(ci_raw)
                        if parsed_ci:
                            lo_val, hi_val, lo_dec, hi_dec = parsed_ci
                    elif cil_raw and cih_raw:
                        lo_val, lo_dec = parse_single_float(cil_raw)
                        hi_val, hi_dec = parse_single_float(cih_raw)

                p_val, p_op = parse_p_value(p_raw) if p_raw else (None, "")
                row_issues = []

                # ---- CHECK 1: OR/HR == exp(B) ----
                if b_val is not None and or_val is not None and not has_rescaled_note:
                    if or_val > 0 and abs(b_val) <= 15.0:
                        if not (abs(b_val) <= 0.02 and abs(or_val - 1.0) <= 0.05):
                            step_b = 0.5 * (10 ** (-min(b_dec, 6)))
                            step_or = 0.5 * (10 ** (-min(or_dec, 6)))
                            exp_b = math.exp(b_val)
                            exp_lo = math.exp(b_val - step_b)
                            exp_hi = math.exp(b_val + step_b)
                            in_env = (or_val + step_or >= exp_lo and or_val - step_or <= exp_hi)
                            rel_err = abs(or_val - exp_b) / exp_b if exp_b > 0 else 999.0
                            ratio = max(or_val / exp_b, exp_b / or_val) if exp_b > 0 and or_val > 0 else 999.0
                            sign_flip = (b_val > 0.05 and or_val < 0.95) or (b_val < -0.05 and or_val > 1.05)
                            if sign_flip:
                                row_issues.append({
                                    "check": "C1_sign_flip_B_vs_OR",
                                    "detail": f"B={b_raw} (exp(B)={exp_b:.3f}) vs OR/HR={or_val} (ratio={ratio:.2f}x)",
                                    "ratio": round(ratio, 3), "rel_err": round(rel_err, 3),
                                })
                            elif (not in_env) and rel_err > 0.08 and abs(or_val - exp_b) > 0.04:
                                row_issues.append({
                                    "check": "C1_expB_mismatch",
                                    "detail": f"B={b_raw} (exp(B)={exp_b:.3f}) vs OR/HR={or_val} (rel_err={rel_err*100:.1f}%, ratio={ratio:.2f}x)",
                                    "ratio": round(ratio, 3), "rel_err": round(rel_err, 3),
                                })

                # ---- CHECK 2: Wald == (B/SE)^2 or z == B/SE ----
                if b_val is not None and se_val is not None and se_val > 0:
                    z_calc = b_val / se_val
                    step_b = 0.5 * (10 ** (-min(b_dec, 6)))
                    step_se = 0.5 * (10 ** (-min(se_dec, 6)))
                    if abs(z_calc) >= 1.5 and abs(z_calc) < 100.0:
                        if wald_val is not None and wald_val >= 0:
                            wald_calc = z_calc ** 2
                            z_lo = max(0.0, (abs(b_val) - step_b) / (se_val + step_se))
                            z_hi = (abs(b_val) + step_b) / max(1e-9, se_val - step_se)
                            w_lo, w_hi = z_lo ** 2, z_hi ** 2
                            step_w = 0.5 * (10 ** (-min(wald_dec, 6)))
                            in_env = (wald_val + step_w >= w_lo and wald_val - step_w <= w_hi)
                            rel_err = abs(wald_val - wald_calc) / wald_calc if wald_calc > 0 else 999.0
                            ratio = max(wald_val / wald_calc, wald_calc / wald_val) if wald_val > 0 and wald_calc > 0 else 999.0
                            if (not in_env) and rel_err > 0.25 and abs(wald_val - wald_calc) > 0.5:
                                row_issues.append({
                                    "check": "C2_wald_mismatch",
                                    "detail": f"B={b_raw}, SE={se_raw} => (B/SE)^2={wald_calc:.2f} vs printed Wald={wald_raw} (rel_err={rel_err*100:.1f}%, ratio={ratio:.2f}x)",
                                    "ratio": round(ratio, 3), "rel_err": round(rel_err, 3),
                                })
                        if z_val is not None:
                            z_lo = (abs(b_val) - step_b) / (se_val + step_se)
                            z_hi = (abs(b_val) + step_b) / max(1e-9, se_val - step_se)
                            step_z = 0.5 * (10 ** (-min(z_dec, 6)))
                            in_env = (abs(z_val) + step_z >= z_lo and abs(z_val) - step_z <= z_hi)
                            rel_err = abs(abs(z_val) - abs(z_calc)) / abs(z_calc)
                            ratio = max(abs(z_val) / abs(z_calc), abs(z_calc) / abs(z_val)) if abs(z_val) > 0 else 999.0
                            if (not in_env) and rel_err > 0.25 and abs(abs(z_val) - abs(z_calc)) > 0.4:
                                row_issues.append({
                                    "check": "C2_z_mismatch",
                                    "detail": f"B={b_raw}, SE={se_raw} => B/SE={z_calc:.2f} vs printed z={z_raw} (rel_err={rel_err*100:.1f}%, ratio={ratio:.2f}x)",
                                    "ratio": round(ratio, 3), "rel_err": round(rel_err, 3),
                                })

                # ---- CHECK 3: 95% CI == exp(B ± 1.96*SE) & effect_outside_ci & P > 1.0 ----
                if p_val is not None and p_val > 1.0001 and p_op == "=":
                    row_issues.append({
                        "check": "C3_p_gt_1",
                        "detail": f"Impossible P={p_raw} (> 1.000)",
                        "ratio": round(p_val, 3), "rel_err": round(p_val - 1.0, 3),
                    })
                if or_val is not None and or_val < 0:
                    row_issues.append({
                        "check": "C3_or_negative",
                        "detail": f"Negative OR/HR={or_val}",
                        "ratio": 999.0, "rel_err": 1.0,
                    })
                if lo_val is not None and hi_val is not None:
                    if lo_val > hi_val + 1e-4:
                        row_issues.append({
                            "check": "C3_ci_inverted",
                            "detail": f"Inverted 95% CI: [{lo_val}, {hi_val}]",
                            "ratio": 999.0, "rel_err": 1.0,
                        })
                    elif lo_val < 0 and has_or:
                        row_issues.append({
                            "check": "C3_ci_negative_or",
                            "detail": f"Negative lower bound for OR/HR 95% CI: [{lo_val}, {hi_val}]",
                            "ratio": 999.0, "rel_err": 1.0,
                        })
                    elif or_val is not None:
                        step_or = 0.5 * (10 ** (-min(or_dec, 6)))
                        step_lo = 0.5 * (10 ** (-min(lo_dec, 6)))
                        step_hi = 0.5 * (10 ** (-min(hi_dec, 6)))
                        if or_val + step_or < lo_val - step_lo - 1e-4 or or_val - step_or > hi_val + step_hi + 1e-4:
                            row_issues.append({
                                "check": "C3_effect_outside_ci",
                                "detail": f"OR/HR={or_val} strictly outside 95% CI [{lo_val}, {hi_val}]",
                                "ratio": 999.0, "rel_err": 1.0,
                            })
                    if b_val is not None and se_val is not None and se_val > 0 and has_or and not has_rescaled_note:
                        if abs(b_val) <= 10 and se_val <= 5 and lo_val > 0 and hi_val > 0:
                            c_lo = math.exp(b_val - 1.96 * se_val)
                            c_hi = math.exp(b_val + 1.96 * se_val)
                            err_lo = abs(lo_val - c_lo) / c_lo if c_lo > 0 else 0
                            err_hi = abs(hi_val - c_hi) / c_hi if c_hi > 0 else 0
                            if (err_lo > 0.20 and abs(lo_val - c_lo) > 0.05) or (err_hi > 0.20 and abs(hi_val - c_hi) > 0.05):
                                ratio_ci = max(
                                    max(lo_val / c_lo, c_lo / lo_val) if c_lo > 0 else 1,
                                    max(hi_val / c_hi, c_hi / hi_val) if c_hi > 0 else 1,
                                )
                                row_issues.append({
                                    "check": "C3_ci_exp_mismatch",
                                    "detail": f"B={b_raw}, SE={se_raw} => exp(B±1.96SE)=[{c_lo:.3f}, {c_hi:.3f}] vs printed [{lo_val}, {hi_val}] (max_ratio={ratio_ci:.2f}x)",
                                    "ratio": round(ratio_ci, 3), "rel_err": round(max(err_lo, err_hi), 3),
                                })

                # ---- CHECK 4: P-value vs Wald/z & 95% CI decision flip ----
                if p_val is not None and 0 <= p_val <= 1.0:
                    if lo_val is not None and hi_val is not None and lo_val <= hi_val and has_or:
                        if (lo_val > 1.05 or hi_val < 0.95) and (p_val > 0.10 and p_op in ("=", ">")):
                            row_issues.append({
                                "check": "C4_ci_p_flip",
                                "detail": f"95% CI [{lo_val}, {hi_val}] excludes 1.0 cleanly yet P={p_raw}",
                                "ratio": round(p_val / 0.05, 2), "rel_err": 1.0,
                            })
                        elif (lo_val < 0.85 and hi_val > 1.15) and (p_val < 0.01 and p_op in ("=", "<")):
                            row_issues.append({
                                "check": "C4_ci_p_flip",
                                "detail": f"95% CI [{lo_val}, {hi_val}] widely spans 1.0 yet P={p_raw}",
                                "ratio": round(0.05 / max(p_val, 1e-6), 2), "rel_err": 1.0,
                            })
                    if wald_val is not None and wald_val >= 0:
                        p_calc = float(chi2.sf(wald_val, 1))
                        if p_calc < 0.01 and p_val > 0.05 and p_op in ("=", ">") and (p_val / max(p_calc, 1e-12) > 5.0):
                            row_issues.append({
                                "check": "C4_wald_p_flip",
                                "detail": f"Wald={wald_raw} => p={p_calc:.4g} vs printed P={p_raw}",
                                "ratio": round(p_val / max(p_calc, 1e-9), 2), "rel_err": 1.0,
                            })
                        elif p_calc > 0.05 and p_val < 0.01 and p_op in ("=", "<") and (p_calc / max(p_val, 1e-12) > 5.0):
                            row_issues.append({
                                "check": "C4_wald_p_flip",
                                "detail": f"Wald={wald_raw} => p={p_calc:.4g} vs printed P={p_raw}",
                                "ratio": round(p_calc / max(p_val, 1e-9), 2), "rel_err": 1.0,
                            })
                    if z_val is not None:
                        p_calc = float(2.0 * norm.sf(abs(z_val)))
                        if p_calc < 0.01 and p_val > 0.05 and p_op in ("=", ">") and (p_val / max(p_calc, 1e-12) > 5.0):
                            row_issues.append({
                                "check": "C4_z_p_flip",
                                "detail": f"z={z_raw} => p={p_calc:.4g} vs printed P={p_raw}",
                                "ratio": round(p_val / max(p_calc, 1e-9), 2), "rel_err": 1.0,
                            })
                        elif p_calc > 0.05 and p_val < 0.01 and p_op in ("=", "<") and (p_calc / max(p_val, 1e-12) > 5.0):
                            row_issues.append({
                                "check": "C4_z_p_flip",
                                "detail": f"z={z_raw} => p={p_calc:.4g} vs printed P={p_raw}",
                                "ratio": round(p_calc / max(p_val, 1e-9), 2), "rel_err": 1.0,
                            })

                if row_issues:
                    findings.append({
                        "pmcid": meta["pmcid"],
                        "pmid": meta["pmid"],
                        "doi": meta["doi"],
                        "arm": meta["arm"],
                        "country": meta["country"],
                        "journal_key": meta["journal_key"],
                        "journal_display": meta["journal_display"],
                        "year": meta["year"],
                        "institution": meta["institution"],
                        "title": meta["title"],
                        "table_label": label,
                        "table_caption": caption[:280],
                        "table_foot": foot[:280],
                        "raw_hdrs": raw_hdrs[:5],
                        "block_name": b_name,
                        "block_roles": b_cols,
                        "row_idx": r_idx,
                        "row_raw": [clean_txt(x)[:60] for x in row[:12]],
                        "variable": var_name[:80],
                        "raw_cells": {k: cell(k) for k in ("B", "SE", "Wald", "z", "OR_CI", "OR", "CI", "CI_L", "CI_H", "P") if k in b_cols},
                        "issues": row_issues,
                    })

    return {
        "pmcid": meta["pmcid"],
        "pmid": meta["pmid"],
        "doi": meta["doi"],
        "arm": meta["arm"],
        "country": meta["country"],
        "journal_key": meta["journal_key"],
        "journal_display": meta["journal_display"],
        "year": meta["year"],
        "institution": meta["institution"],
        "flags": paper_flags,
        "n_findings": len(findings),
        "n_m1_findings": len(m1_findings),
        "findings": findings,
        "m1_findings": m1_findings,
    }

def main():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    records = manifest.get("records", [])
    print(f"[SCAN] M22 scan starting on {len(records)} papers (workers={MAX_WORKERS})...", flush=True)

    tasks = [(str(XML_DIR / rec["xml_file"]), rec) for rec in records if (XML_DIR / rec["xml_file"]).exists()]
    per_paper = []
    all_findings = []
    all_m1 = []

    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(scan_paper, t) for t in tasks]
        done = 0
        for f in as_completed(futs):
            res = f.result()
            done += 1
            if res:
                all_findings.extend(res["findings"])
                all_m1.extend(res["m1_findings"])
                per_paper.append({k: v for k, v in res.items() if k not in ("findings", "m1_findings")})
            if done % 200 == 0 or done == len(tasks):
                print(f"  progress: {done}/{len(tasks)} | reg_alerts={len(all_findings)} | m1_alerts={len(all_m1)}", flush=True)

    denom_by_country = {}
    denom_by_year = {}
    for p in per_paper:
        for bucket, key in [(denom_by_country, p["country"]), (denom_by_year, f"{p['country']}|{p['year']}")]:
            d = bucket.setdefault(key, {
                "total": 0, "has_reg_block": 0, "has_B_OR": 0,
                "has_B_SE_Wald": 0, "has_B_SE_z": 0, "has_OR_CI": 0,
                "has_B_SE_CI": 0, "has_CI_P": 0, "has_Wald_P": 0,
                "papers_with_reg_alert": 0, "papers_with_m1_alert": 0,
            })
            d["total"] += 1
            for fk, fv in p["flags"].items():
                if fk != "n_tables" and fv:
                    d[fk] += 1
            if p["n_findings"] > 0:
                d["papers_with_reg_alert"] += 1
            if p["n_m1_findings"] > 0:
                d["papers_with_m1_alert"] += 1

    by_paper = {}
    for f in all_findings:
        by_paper.setdefault(f["pmcid"], []).append(f)

    m1_by_paper = {}
    for f in all_m1:
        m1_by_paper.setdefault(f["pmcid"], []).append(f)

    OUT_CANDIDATES.write_text(json.dumps({
        "total_row_alerts": len(all_findings),
        "total_flagged_papers": len(by_paper),
        "by_paper": by_paper,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    OUT_M1_CANDIDATES.write_text(json.dumps({
        "total_row_alerts": len(all_m1),
        "total_flagged_papers": len(m1_by_paper),
        "by_paper": m1_by_paper,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    OUT_DENOMS.write_text(json.dumps({
        "by_country": denom_by_country,
        "by_year": denom_by_year,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    OUT_PAPER_LOG.write_text(json.dumps(per_paper, ensure_ascii=False), encoding="utf-8")

    print(f"[DONE] Scanned={len(per_paper)} | reg_flagged_papers={len(by_paper)} | m1_flagged_papers={len(m1_by_paper)}", flush=True)
    for k, v in sorted(denom_by_country.items()):
        print(f"  {k}: total={v['total']} reg={v['has_reg_block']} reg_alert={v['papers_with_reg_alert']} m1_alert={v['papers_with_m1_alert']}", flush=True)

if __name__ == "__main__":
    main()

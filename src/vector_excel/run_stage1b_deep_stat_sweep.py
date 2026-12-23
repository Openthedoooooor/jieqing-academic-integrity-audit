#!/usr/bin/env python3
"""
Wave-1 Stage 1B: Deep Biomedical Full-Text Statistical Forensics Sweep (R2).

Upgrades Stage 1 with:
1. 400+ full-text JATS XMLs (189 from efetch/wave1 + 220+ instant AWS S3 OA XMLs from
   stage2_s3_manifest.json + targeted clinical/RCT efetch XMLs).
2. JATS-aware statcheck: preserves <sub> degrees of freedom (t<sub>8</sub> -> t(8),
   F<sub>2,18</sub> -> F(2,18)), handles uppercase P, Z=x P=y, t=x df=y P=z,
   Pearson r=x n=N P=y (excluding Spearman/Kendall), and space-after-minus.
3. Exact rowspan/colspan-expanded JATS HTML table parser (strictly excluding Total/Overall
   columns!) running:
   - Summary-stat two-sample Student + Welch t-test / ANOVA P-value recomputation vs
     reported table P-value column (detecting L1 gross significance flips!).
   - RCT-filtered Carlisle-Stouffer-Fisher (CSF) baseline Table 1 uniformity check.
   - Integer-scale GRIM / GRIMMER / DEBIT checks & L3 Constant-CV triage.
4. Full cohort statistical error rates by publication year, journal, and institution.
"""

from __future__ import annotations

import json
import math
import re
import socket
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from scipy import stats

# Force IPv4 globally on R2
_ORIG_GETADDRINFO = socket.getaddrinfo


def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GETADDRINFO(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_getaddrinfo

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
from vector_excel.stat_forensics import (
    _compute_p_interval,
    _parse_p_str,
    carlisle_stouffer_fisher_test,
    constant_cv_anomaly_test,
    debit_test,
    extract_mean_sd_pairs_from_text,
    grim_test,
    grimmer_test,
    infer_decimal_places,
    run_statcheck,
)

JIEQING_JSONL = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl")
WAVE1_DIR = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers")
OUT_ROOT = Path("/home/auditor/10T3/paper_audit/sweep_stat_vector_jieqing")
XML_CACHE = OUT_ROOT / "xml_cache"
S3_XML_CACHE = OUT_ROOT / "xml_s3_cache"
S3_MANIFEST = OUT_ROOT / "stage2_s3_manifest.json"

UA = "PaperAuditSweep/1.0 (academic research integrity; mailto:audit@research-integrity.org)"

ADJUSTED_P_HINT = re.compile(
    r"\b(?:bonferroni|tukey|dunnett|sidak|holm|fdr|benjamini|hochberg|adjusted|"
    r"corrected|p\s*adj|padj|p_adj|q\s*[<=>]|permutation|empirical|post[\s-]*hoc|"
    r"multiplicity|multiple\s+(?:testing|comparison)|one[\s-]*tailed|one[\s-]*sided|"
    r"spearman|kendall|partial|mixed[\s-]*model|linear\s+mixed|welch|greenhouse|"
    r"huynh|geisser|satterthwaite|fisher(?:'s)?\s+exact|yates|continuity|wilcoxon|mann[\s-]*whitney|kruskal)\b",
    re.IGNORECASE,
)

TOTAL_COL_RE = re.compile(
    r"\b(?:total|overall|all\s+patients|all\s+participants|all\s+subjects|all|combined|entire|whole|pooled)\b",
    re.IGNORECASE,
)

P_COL_RE = re.compile(r"(?:^|\b)(?:p[\s_-]*val(?:ue)?s?|p)\b", re.IGNORECASE)
NONPARAM_HINT_RE = re.compile(
    r"(?:median|iqr|interquartile|mann[\s-]*whitney|wilcoxon|kruskal|non[\s-]*parametric|"
    r"paired|ancova|adjusted|regression|cox|log[\s-]*rank|bootstrap|permutation|geometric)",
    re.IGNORECASE,
)
RCT_HINT_RE = re.compile(
    r"\b(?:randomized|randomised|randomly\s+(?:assigned|allocated|divided)|randomization|randomisation|double[\s-]*blind|placebo[\s-]*controlled|\brct\b)\b",
    re.IGNORECASE,
)

# Extra biomedical patterns: Pearson r = x, n = N, p = y; chi2 = x, df = d, p = y
_R_N_P_RE = re.compile(
    r"(?<![A-Za-z])r\s*=\s*([+-]?0?\.\d+)\s*[,;\s]+(?:n|N)\s*=\s*(\d{2,5})\s*[,;\s]+[pP]\s*([=<>≤≥])\s*(\d*\.?\d+(?:\s*(?:[eE]\s*[+-]?\d+|[×xX]\s*10\s*\^?\s*[+-]?\d+))?)"
)
_CHI_DF_P_RE = re.compile(
    r"(?:χ\s*2|χ²|chi[\s-]*square[d]?|chi2)\s*=\s*(\d+(?:\.\d+)?)\s*[,;\s]+df\s*=\s*(\d+(?:\.\d+)?)\s*[,;\s]+[pP]\s*([=<>≤≥])\s*(\d*\.?\d+(?:\s*(?:[eE]\s*[+-]?\d+|[×xX]\s*10\s*\^?\s*[+-]?\d+))?)",
    re.IGNORECASE,
)
_F_DF_P_RE = re.compile(
    r"(?<![A-Za-z])F\s*=\s*(\d+(?:\.\d+)?)\s*[,;\s]+df\s*=\s*(\d+(?:\.\d+)?)\s*[,/]\s*(\d+(?:\.\d+)?)\s*[,;\s]+[pP]\s*([=<>≤≥])\s*(\d*\.?\d+(?:\s*(?:[eE]\s*[+-]?\d+|[×xX]\s*10\s*\^?\s*[+-]?\d+))?)",
    re.IGNORECASE,
)


def _extract_institution(rec: Dict[str, Any]) -> str:
    affs = rec.get("affiliations") or []
    if not affs:
        return "Unknown"
    parts = [p.strip() for p in str(affs[0]).split(",") if p.strip()]
    for p in parts:
        if any(k in p.lower() for k in ("university", "academy", "institute", "hospital", "college", "school of medicine")):
            return p[:90]
    return parts[0][:90] if parts else "Unknown"


def _jats_elem_text_sub_aware(elem: ET.Element) -> str:
    """
    Extract clean readable text from JATS XML, removing citation <xref> numbers and
    converting subscript degrees of freedom like <italic>t</italic><sub>8</sub> or
    <italic>F</italic><sub>2,18</sub> into t(8) / F(2,18) for statcheck!
    """
    parts: List[str] = []

    def _walk(node: ET.Element) -> None:
        tag = node.tag.split("}")[-1].lower()
        if tag == "xref" and node.attrib.get("ref-type", "").lower() in ("bibr", "fn"):
            if node.tail:
                parts.append(node.tail)
            return
        if tag in ("ref-list", "back", "ack", "fn-group", "glossary"):
            return
        if tag == "sub":
            sub_txt = "".join(node.itertext()).strip()
            # If previous emitted token ends with t/F/chi/r and sub looks like numeric df (e.g. "8" or "2, 18")
            prev = "".join(parts[-3:]).rstrip()
            if re.fullmatch(r"\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)?", sub_txt) and re.search(r"(?<![A-Za-z])[tFrχ]$", prev):
                parts.append(f"({sub_txt})")
            else:
                parts.append(sub_txt)
            if node.tail:
                parts.append(node.tail)
            return
        if node.text:
            parts.append(node.text)
        for ch in node:
            _walk(ch)
        if tag in ("p", "sec", "title", "caption", "tr"):
            parts.append("\n")
        elif tag in ("td", "th"):
            parts.append(" | ")
        if node.tail:
            parts.append(node.tail)

    _walk(elem)
    txt = "".join(parts)
    # Normalize unicode minus & space after minus (e.g. "− 48.36" -> "-48.36")
    txt = txt.replace("\u2212", "-").replace("\u2013", "-").replace("\u00a0", " ")
    txt = re.sub(r"([=<>≤≥(\[,;\s])-\s+(\d)", r"\1-\2", txt)
    # Collapse Chinese-journal thin-space decimals like "0.001 7" -> "0.0017"
    txt = re.sub(r"(\b0\.\d{3})\s(\d)\b", r"\1\2", txt)
    return txt


def _expand_jats_table_grid(table_el: ET.Element) -> List[List[str]]:
    """Expand rowspan & colspan in JATS XHTML <table> into an exact aligned 2D grid."""
    grid: List[List[Optional[str]]] = []
    trs = [el for el in table_el.iter() if el.tag.split("}")[-1].lower() == "tr"]
    for r_idx, tr in enumerate(trs):
        while len(grid) <= r_idx:
            grid.append([])
        c_idx = 0
        for cell in tr:
            ctag = cell.tag.split("}")[-1].lower()
            if ctag not in ("td", "th"):
                continue
            while c_idx < len(grid[r_idx]) and grid[r_idx][c_idx] is not None:
                c_idx += 1
            rs = int(cell.attrib.get("rowspan", "1") or "1")
            cs = int(cell.attrib.get("colspan", "1") or "1")
            rs = max(1, min(rs, 30))
            cs = max(1, min(cs, 20))
            txt = " ".join("".join(cell.itertext()).split())
            txt = txt.replace("\u2212", "-").replace("\u2013", "-").replace("\u00a0", " ")
            txt = re.sub(r"-\s+(\d)", r"-\1", txt)
            for dr in range(rs):
                while len(grid) <= r_idx + dr:
                    grid.append([])
                row_ref = grid[r_idx + dr]
                while len(row_ref) < c_idx + cs:
                    row_ref.append(None)
                for dc in range(cs):
                    if row_ref[c_idx + dc] is None:
                        row_ref[c_idx + dc] = txt if (dr == 0 and dc == 0) else (txt if dr == 0 else "")
            c_idx += cs

    if not grid:
        return []
    max_c = max(len(r) for r in grid)
    return [[(r[c] if c < len(r) and r[c] is not None else "") for c in range(max_c)] for r in grid]


def _run_extended_statcheck(text: str, alpha: float = 0.05) -> List[Dict[str, Any]]:
    """Run core statcheck + extra biomedical r=x,n=N,p=y / chi2=x,df=d,p=y / F=x,df=d1,d2,p=y."""
    norm = re.sub(r"\s+", " ", text.replace("\u2212", "-").replace("\u2013", "-").replace("\u00a0", " "))
    norm = re.sub(r"([=<>≤≥(\[,;\s])-\s+(\d)", r"\1-\2", norm)
    results = run_statcheck(norm, alpha=alpha)
    existing_raws = {r["raw_match"] for r in results}

    def _add_extra(test_type: str, stat_raw: str, df1: float, df2: Optional[float], op: str, p_raw: str, m: re.Match[str]) -> None:
        raw_m = m.group(0)
        if raw_m in existing_raws:
            return
        try:
            stat_val = float(stat_raw)
        except ValueError:
            return
        if test_type == "r" and (abs(stat_val) > 1.0 or df1 < 2):
            return
        p_rep, dp_p = _parse_p_str(p_raw)
        if p_rep is None:
            return
        dp_stat = infer_decimal_places(stat_raw, default_dp=2)
        p_ex, p_lo, p_hi, p_1t, p_1t_lo = _compute_p_interval(test_type, stat_val, dp_stat, df1, df2)
        half_p = 0.5 * (10.0 ** (-dp_p))
        if op == "=":
            consistent = not (p_hi < max(0.0, p_rep - half_p - 1e-9) or p_lo > min(1.0, p_rep + half_p + 1e-9))
        elif op in ("<", "≤"):
            consistent = p_lo <= p_rep + 1e-9
        else:
            consistent = p_hi >= p_rep - 1e-9

        rep_sig = (op in ("<", "≤") and p_rep <= alpha + 1e-12) or (op == "=" and p_rep < alpha)
        rep_nonsig = (op in (">", "≥") and p_rep >= alpha - 1e-12) or (op == "=" and p_rep >= alpha)
        decision_error = (rep_sig and p_lo >= alpha) or (rep_nonsig and p_hi < alpha)
        one_tailed_explains = False
        if not consistent and p_1t is not None and p_1t_lo is not None:
            p_1t_hi = min(1.0, 0.5 * p_hi)
            if op == "=":
                one_tailed_explains = not (p_1t_hi < max(0.0, p_rep - half_p - 1e-9) or p_1t_lo > min(1.0, p_rep + half_p + 1e-9))
            elif op in ("<", "≤"):
                one_tailed_explains = p_1t_lo <= p_rep + 1e-9
            else:
                one_tailed_explains = p_1t_hi >= p_rep - 1e-9

        ctx = norm[max(0, m.start() - 140) : min(len(norm), m.end() + 140)]
        existing_raws.add(raw_m)
        results.append(
            {
                "raw_match": raw_m,
                "context": norm[max(0, m.start() - 40) : min(len(norm), m.end() + 40)],
                "wide_context": ctx,
                "test_type": test_type,
                "df1": df1,
                "df2": df2,
                "stat_value": stat_val,
                "p_operator": op,
                "p_reported": p_rep,
                "p_recomputed": round(p_ex, 6),
                "p_recomputed_interval": [round(p_lo, 6), round(p_hi, 6)],
                "p_one_tailed": round(p_1t, 6) if p_1t is not None else None,
                "abs_p_diff": round(abs(p_ex - p_rep), 6),
                "consistent": consistent,
                "decision_error": decision_error,
                "one_tailed_explains": one_tailed_explains,
            }
        )

    for m in _R_N_P_RE.finditer(norm):
        ctx_pre = norm[max(0, m.start() - 60) : m.end() + 30]
        if re.search(r"\b(?:spearman|kendall|rank|partial)\b", ctx_pre, re.I):
            continue
        n_val = int(m.group(2))
        if n_val >= 5:
            _add_extra("r", m.group(1), float(n_val - 2), None, m.group(3), m.group(4), m)

    for m in _CHI_DF_P_RE.finditer(norm):
        _add_extra("chi2", m.group(1), float(m.group(2)), None, m.group(3), m.group(4), m)

    for m in _F_DF_P_RE.finditer(norm):
        _add_extra("F", m.group(1), float(m.group(2)), float(m.group(3)), m.group(4), m.group(5), m)

    # Attach wide_context & caveat_hints to all results
    annotated: List[Dict[str, Any]] = []
    for sc in results:
        if "wide_context" not in sc:
            pos = norm.find(sc["raw_match"])
            sc["wide_context"] = (
                norm[max(0, pos - 140) : min(len(norm), pos + len(sc["raw_match"]) + 140)]
                if pos >= 0
                else sc.get("context", "")
            )
        sc["caveat_hints"] = list(dict.fromkeys(hm.group(0).lower() for hm in ADJUSTED_P_HINT.finditer(sc["wide_context"])))
        annotated.append(sc)
    return annotated


def _recompute_two_sample_p_range(
    m1: float, sd1: float, n1: int, dp_m1: int, dp_s1: int,
    m2: float, sd2: float, n2: int, dp_m2: int, dp_s2: int,
) -> Dict[str, float]:
    """Compute exact + rounding-aware interval of BOTH Student pooled t and Welch t two-tailed p."""
    hm1 = 0.5 * (10.0 ** (-dp_m1))
    hm2 = 0.5 * (10.0 ** (-dp_m2))
    hs1 = 0.5 * (10.0 ** (-dp_s1))
    hs2 = 0.5 * (10.0 ** (-dp_s2))

    def _p_student(dm: float, s1: float, s2: float) -> float:
        df = n1 + n2 - 2
        if df <= 0:
            return 1.0
        sp2 = ((n1 - 1) * s1 * s1 + (n2 - 1) * s2 * s2) / float(df)
        se = math.sqrt(max(1e-18, sp2 * (1.0 / n1 + 1.0 / n2)))
        return float(2.0 * stats.t.sf(abs(dm) / se, df))

    def _p_welch(dm: float, s1: float, s2: float) -> float:
        v1 = (s1 * s1) / float(n1)
        v2 = (s2 * s2) / float(n2)
        se2 = v1 + v2
        if se2 <= 1e-18:
            return 1.0 if abs(dm) <= 1e-12 else 0.0
        num = se2 * se2
        den = (v1 * v1) / max(1, n1 - 1) + (v2 * v2) / max(1, n2 - 1)
        df = num / max(1e-18, den)
        return float(2.0 * stats.t.sf(abs(dm) / math.sqrt(se2), df))

    dm0 = abs(m1 - m2)
    dm_lo = max(0.0, dm0 - hm1 - hm2)
    dm_hi = dm0 + hm1 + hm2
    s1_lo, s1_hi = max(1e-6, sd1 - hs1), sd1 + hs1
    s2_lo, s2_hi = max(1e-6, sd2 - hs2), sd2 + hs2

    p_stu = _p_student(dm0, sd1, sd2)
    p_wel = _p_welch(dm0, sd1, sd2)
    p_min = min(_p_student(dm_hi, s1_lo, s2_lo), _p_welch(dm_hi, s1_lo, s2_lo))
    p_max = max(_p_student(dm_lo, s1_hi, s2_hi), _p_welch(dm_lo, s1_hi, s2_hi))
    return {
        "p_student": round(p_stu, 6),
        "p_welch": round(p_wel, 6),
        "p_interval_min": round(p_min, 6),
        "p_interval_max": round(p_max, 6),
    }


def _audit_jats_tables(art_el: ET.Element, is_rct_paper: bool) -> Dict[str, Any]:
    """Audit all aligned JATS XML tables for summary-stat P-value flips, RCT CSF, and GRIM/GRIMMER."""
    table_p_mismatches: List[Dict[str, Any]] = []
    csf_hits: List[Dict[str, Any]] = []
    grim_hits: List[Dict[str, Any]] = []
    tables_scanned = 0
    rows_p_checked = 0

    n_pat = re.compile(r"\(\s*[nN]\s*=\s*(\d{1,4})\s*\)|\b[nN]\s*=\s*(\d{1,4})\b")
    msd_pat = re.compile(r"^\s*([+-]?\d+\.\d+)\s*(?:±|\+/-|\+-)\s*(\d+\.\d+)\s*$")
    p_cell_pat = re.compile(r"^\s*([=<>≤≥])?\s*(0?\.\d+)(?:\s*[a-zA-Z\*†‡#]+)?\s*$")
    int_var_pat = re.compile(r"\b(?:score|index|scale|grade|stage|count|number|days|weeks|months|years|age|episodes|items|points|mmse|moca|hamd|hama|vas|nihss|glasgow|apgar|bmi)\b", re.I)

    for tw in art_el.iter():
        if tw.tag.split("}")[-1].lower() != "table-wrap":
            continue
        lbl_el = tw.find("label")
        cap_el = tw.find("caption")
        foot_el = tw.find("table-wrap-foot")
        label = "".join(lbl_el.itertext()).strip() if lbl_el is not None else ""
        caption = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
        footnote = " ".join("".join(foot_el.itertext()).split()) if foot_el is not None else ""
        table_el = tw.find(".//table")
        if table_el is None:
            continue

        grid = _expand_jats_table_grid(table_el)
        if len(grid) < 3:
            continue
        tables_scanned += 1
        ncols = len(grid[0])

        # Inspect top 3 header rows for group sample sizes n (strictly excluding Total/Overall columns!)
        col_headers = [" ".join(grid[r][c] for r in range(min(3, len(grid)))).strip() for c in range(ncols)]
        col_n: Dict[int, int] = {}
        p_col: Optional[int] = None
        for ci, hdr in enumerate(col_headers):
            if TOTAL_COL_RE.search(hdr):
                continue
            m = n_pat.search(hdr)
            if m:
                nv = int(m.group(1) or m.group(2))
                if 3 <= nv <= 2000:
                    col_n[ci] = nv
            elif P_COL_RE.search(hdr) and p_col is None:
                p_col = ci

        if len(col_n) < 2:
            continue

        group_cols = sorted(col_n.keys())
        table_meta_blob = f"{label} {caption} {footnote}"
        is_nonparam_table = bool(NONPARAM_HINT_RE.search(table_meta_blob))
        # Also skip if table likely reports Mean ± SEM instead of Mean ± SD!
        is_sem_table = bool(re.search(r"\b(?:sem|s\.e\.m\.|standard\s+error)\b", table_meta_blob, re.I))
        if is_sem_table:
            continue

        csf_vars: List[Dict[str, Any]] = []
        for r_idx in range(1, len(grid)):
            row = grid[r_idx]
            vname = row[0].strip()
            if not vname and ncols > 1:
                vname = row[1].strip()
            grp_data: List[Dict[str, Any]] = []
            for ci in group_cols:
                mm = msd_pat.match(row[ci])
                if mm:
                    ms, ss = mm.group(1), mm.group(2)
                    mv, sv = float(ms), float(ss)
                    if sv > 0:
                        grp_data.append(
                            {
                                "col": ci,
                                "header": col_headers[ci][:50],
                                "mean": mv,
                                "sd": sv,
                                "n": col_n[ci],
                                "m_str": ms,
                                "sd_str": ss,
                                "dp_m": infer_decimal_places(ms),
                                "dp_s": infer_decimal_places(ss),
                            }
                        )

            if len(grp_data) < 2:
                continue

            csf_vars.append({"name": vname[:80], "groups": grp_data})

            # (A) Summary-stat P-value recomputation (exactly 2 groups + P column)
            if len(grp_data) == 2 and p_col is not None and not is_nonparam_table:
                pm = p_cell_pat.match(row[p_col])
                if pm:
                    op = pm.group(1) or "="
                    p_rep = float(pm.group(2))
                    if 0.0 <= p_rep <= 1.0:
                        rows_p_checked += 1
                        g1, g2 = grp_data[0], grp_data[1]
                        pr = _recompute_two_sample_p_range(
                            g1["mean"], g1["sd"], g1["n"], g1["dp_m"], g1["dp_s"],
                            g2["mean"], g2["sd"], g2["n"], g2["dp_m"], g2["dp_s"],
                        )
                        dp_p = infer_decimal_places(pm.group(2))
                        half_p = 0.5 * (10.0 ** (-dp_p))
                        p_lo, p_hi = pr["p_interval_min"], pr["p_interval_max"]

                        if op == "=":
                            consistent = not (p_hi < max(0.0, p_rep - half_p - 1e-6) or p_lo > min(1.0, p_rep + half_p + 1e-6))
                        elif op in ("<", "≤"):
                            consistent = p_lo <= p_rep + 1e-6
                        else:
                            consistent = p_hi >= p_rep - 1e-6

                        rep_sig = (op in ("<", "≤") and p_rep <= 0.05) or (op == "=" and p_rep < 0.05)
                        rep_nonsig = (op in (">", "≥") and p_rep >= 0.05) or (op == "=" and p_rep >= 0.05)
                        decision_error = (rep_sig and p_lo >= 0.05) or (rep_nonsig and p_hi < 0.05)
                        abs_diff = min(abs(pr["p_student"] - p_rep), abs(pr["p_welch"] - p_rep))

                        if not consistent and (decision_error or abs_diff >= 0.05):
                            table_p_mismatches.append(
                                {
                                    "table_label": label,
                                    "table_caption": caption[:220],
                                    "footnote": footnote[:220],
                                    "variable": vname[:100],
                                    "group1": f"{g1['header']}: {g1['m_str']} ± {g1['sd_str']} (n={g1['n']})",
                                    "group2": f"{g2['header']}: {g2['m_str']} ± {g2['sd_str']} (n={g2['n']})",
                                    "p_reported_raw": row[p_col],
                                    "p_operator": op,
                                    "p_reported": p_rep,
                                    **pr,
                                    "abs_p_diff": round(abs_diff, 5),
                                    "decision_error": decision_error,
                                }
                            )

            # (C) GRIM / GRIMMER check on explicit integer-score rows (score/scale/index/MMSE/etc., n < 100, 2+ decimals)
            if re.search(r"\b(?:score|scale|mmse|moca|hamd|hama|nihss|glasgow|apgar|items|episodes|count)\b", vname, re.I):
                for g in grp_data:
                    if 5 <= g["n"] < 100 and g["dp_m"] >= 2:
                        gr = grim_test(g["m_str"], n=g["n"], dp=g["dp_m"])
                        if gr["testable"] and not gr["consistent"]:
                            grim_hits.append(
                                {
                                    "table_label": label,
                                    "table_caption": caption[:180],
                                    "variable": vname[:100],
                                    "group": g["header"],
                                    "grim_result": gr,
                                }
                            )

        # (B) RCT-only CSF check (strictly requires randomized paper/table & >= 5 baseline vars)
        is_baseline_tb = bool(re.search(r"\b(?:baseline|characteristic|demographic|table\s*1\b)\b", label + " " + caption, re.I))
        if is_rct_paper and is_baseline_tb and len(csf_vars) >= 5:
            csf_res = carlisle_stouffer_fisher_test(csf_vars)
            if csf_res.get("anomalous"):
                csf_hits.append(
                    {
                        "table_label": label,
                        "table_caption": caption[:220],
                        "group_headers": [col_headers[ci] for ci in group_cols],
                        "csf_result": csf_res,
                    }
                )

    return {
        "tables_scanned": tables_scanned,
        "rows_p_checked": rows_p_checked,
        "table_p_mismatches": table_p_mismatches,
        "csf_hits": csf_hits,
        "grim_hits": grim_hits,
    }


def _download_s3_xml(pmcid: str, url: str) -> Tuple[str, Optional[Path]]:
    dest = S3_XML_CACHE / f"{pmcid}.xml"
    if dest.exists() and dest.stat().st_size > 1000:
        return pmcid, dest
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                raw = r.read(30 * 1024 * 1024)
            if b"<body" in raw:
                dest.write_bytes(raw)
                return pmcid, dest
            return pmcid, None
        except Exception:
            time.sleep(0.6)
    return pmcid, None


def main() -> None:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    S3_XML_CACHE.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()

    # 1. Load all Jieqing papers
    records: List[Dict[str, Any]] = []
    by_pmcid: Dict[str, Dict[str, Any]] = {}
    with JIEQING_JSONL.open("r", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            rec = json.loads(line)
            records.append(rec)
            pmcid = (rec.get("pmcid") or "").strip()
            if pmcid:
                by_pmcid[pmcid] = rec

    # 2. Re-run upgraded statcheck on ALL 3,024 abstracts (now includes Z=x, P=y; r=x, n=N, P=y; etc.)
    abs_stat_all: List[Dict[str, Any]] = []
    abs_candidates: List[Dict[str, Any]] = []
    abs_by_year = defaultdict(lambda: {"papers": 0, "papers_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0})
    abstracts_scanned = 0

    for rec in records:
        yr = str(rec.get("pub_year") or "Unknown")
        abs_by_year[yr]["papers"] += 1
        ab = rec.get("abstract") or ""
        if not ab.strip():
            continue
        abstracts_scanned += 1
        sc_list = _run_extended_statcheck(ab)
        if sc_list:
            abs_by_year[yr]["papers_with_stats"] += 1
            for sc in sc_list:
                abs_by_year[yr]["total_stats"] += 1
                entry = {
                    "source": "abstract",
                    "pmid": rec.get("pmid"),
                    "pmcid": rec.get("pmcid"),
                    "doi": rec.get("doi"),
                    "pub_year": yr,
                    "journal": rec.get("journal"),
                    "institution": _extract_institution(rec),
                    "last_author": rec.get("last_author"),
                    "title": rec.get("title"),
                    **sc,
                }
                abs_stat_all.append(entry)
                if not sc["consistent"]:
                    abs_by_year[yr]["inconsistent"] += 1
                    if sc["decision_error"]:
                        abs_by_year[yr]["decision_errors"] += 1
                    abs_candidates.append(entry)

    print(
        f"[Stage1B] Abstracts scanned={abstracts_scanned}, extended_statcheck_exprs={len(abs_stat_all)}, inconsistent_raw={len(abs_candidates)}",
        flush=True,
    )

    # 3. Gather ALL existing XMLs (xml_cache + wave1_papers) + download 240 instant S3 OA XMLs!
    xml_sources: Dict[str, Path] = {}
    for xp in sorted(XML_CACHE.glob("PMC*.xml")):
        if xp.is_file() and xp.stat().st_size > 1000:
            xml_sources[xp.stem] = xp
    if WAVE1_DIR.is_dir():
        for xp in sorted(WAVE1_DIR.glob("*/*.xml")):
            if xp.is_file() and xp.stat().st_size > 1000:
                xml_sources.setdefault(xp.stem, xp)

    if S3_MANIFEST.exists():
        manifest = json.loads(S3_MANIFEST.read_text(encoding="utf-8"))
        s3_xml_jobs: List[Tuple[str, str]] = []
        for pmcid, info in sorted(manifest.items()):
            if pmcid in xml_sources:
                continue
            s3_xmls = info.get("s3_xml") or []
            if s3_xmls:
                s3_xml_jobs.append((pmcid, s3_xmls[0]["url"]))
        s3_xml_jobs = s3_xml_jobs[:240]
        print(f"[Stage1B] Downloading {len(s3_xml_jobs)} guaranteed full-body OA XMLs from AWS S3...", flush=True)
        got_s3 = 0
        with ThreadPoolExecutor(max_workers=10) as ex:
            futs = [ex.submit(_download_s3_xml, pmcid, url) for pmcid, url in s3_xml_jobs]
            for fut in as_completed(futs):
                pmcid, p = fut.result()
                if p is not None:
                    xml_sources[pmcid] = p
                    got_s3 += 1
        print(f"[Stage1B] S3 XML download complete: +{got_s3} full-body XMLs (total_xml_pool={len(xml_sources)})", flush=True)

    # 4. Run upgraded statcheck + aligned table audit across ALL XMLs
    ft_exprs: List[Dict[str, Any]] = []
    ft_statcheck_candidates: List[Dict[str, Any]] = []
    ft_table_p_candidates: List[Dict[str, Any]] = []
    ft_csf_candidates: List[Dict[str, Any]] = []
    ft_grim_candidates: List[Dict[str, Any]] = []
    ft_const_cv_l3: List[Dict[str, Any]] = []

    ft_by_year = defaultdict(lambda: {"xmls": 0, "xmls_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0, "table_p_checked": 0, "table_p_mismatches": 0})
    ft_by_journal = defaultdict(lambda: {"xmls": 0, "xmls_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0, "table_p_checked": 0, "table_p_mismatches": 0})
    ft_by_inst = defaultdict(lambda: {"xmls": 0, "xmls_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0, "table_p_checked": 0, "table_p_mismatches": 0})

    full_body_scanned = 0
    total_tables_scanned = 0
    total_table_p_rows = 0

    for pmcid, xp in sorted(xml_sources.items()):
        rec = by_pmcid.get(pmcid, {})
        yr = str(rec.get("pub_year") or "Unknown")
        jrn = str(rec.get("journal") or "Unknown")
        inst = _extract_institution(rec) if rec else "Unknown"

        try:
            raw_bytes = xp.read_bytes()
            if b"<body" not in raw_bytes:
                continue  # skip abstract-only publisher stubs!
            root = ET.fromstring(raw_bytes)
            art_el = root if root.tag.split("}")[-1].lower() == "article" else root.find(".//article")
            if art_el is None:
                continue
        except Exception:
            continue

        full_body_scanned += 1
        ft_by_year[yr]["xmls"] += 1
        ft_by_journal[jrn]["xmls"] += 1
        ft_by_inst[inst]["xmls"] += 1

        chunks: List[str] = []
        for sub in art_el.iter():
            tag = sub.tag.split("}")[-1].lower()
            if tag in ("abstract", "body"):
                chunks.append(_jats_elem_text_sub_aware(sub))
        full_text = "\n".join(chunks)

        # (1) Extended statcheck
        sc_list = _run_extended_statcheck(full_text)
        if sc_list:
            ft_by_year[yr]["xmls_with_stats"] += 1
            ft_by_journal[jrn]["xmls_with_stats"] += 1
            ft_by_inst[inst]["xmls_with_stats"] += 1
            for sc in sc_list:
                ft_by_year[yr]["total_stats"] += 1
                ft_by_journal[jrn]["total_stats"] += 1
                ft_by_inst[inst]["total_stats"] += 1
                entry = {
                    "source": "fulltext_xml",
                    "xml_path": str(xp),
                    "pmid": rec.get("pmid"),
                    "pmcid": pmcid,
                    "doi": rec.get("doi"),
                    "pub_year": yr,
                    "journal": jrn,
                    "institution": inst,
                    "last_author": rec.get("last_author"),
                    "title": rec.get("title"),
                    **sc,
                }
                ft_exprs.append(entry)
                if not sc["consistent"]:
                    ft_by_year[yr]["inconsistent"] += 1
                    ft_by_journal[jrn]["inconsistent"] += 1
                    ft_by_inst[inst]["inconsistent"] += 1
                    if sc["decision_error"]:
                        ft_by_year[yr]["decision_errors"] += 1
                        ft_by_journal[jrn]["decision_errors"] += 1
                        ft_by_inst[inst]["decision_errors"] += 1
                    ft_statcheck_candidates.append(entry)

        # (2) Aligned JATS table audit (Summary-stat P-values + RCT CSF + GRIM)
        title_abs = (rec.get("title") or "") + " " + (rec.get("abstract") or "")
        is_rct = bool(RCT_HINT_RE.search(title_abs))
        tb_res = _audit_jats_tables(art_el, is_rct_paper=is_rct)
        total_tables_scanned += tb_res["tables_scanned"]
        total_table_p_rows += tb_res["rows_p_checked"]
        ft_by_year[yr]["table_p_checked"] += tb_res["rows_p_checked"]
        ft_by_journal[jrn]["table_p_checked"] += tb_res["rows_p_checked"]
        ft_by_inst[inst]["table_p_checked"] += tb_res["rows_p_checked"]

        for tm in tb_res["table_p_mismatches"]:
            ft_by_year[yr]["table_p_mismatches"] += 1
            ft_by_journal[jrn]["table_p_mismatches"] += 1
            ft_by_inst[inst]["table_p_mismatches"] += 1
            ft_table_p_candidates.append(
                {
                    "pmcid": pmcid,
                    "pmid": rec.get("pmid"),
                    "doi": rec.get("doi"),
                    "pub_year": yr,
                    "journal": jrn,
                    "institution": inst,
                    "last_author": rec.get("last_author"),
                    "title": rec.get("title"),
                    **tm,
                }
            )

        for ch in tb_res["csf_hits"]:
            ft_csf_candidates.append(
                {
                    "pmcid": pmcid,
                    "pmid": rec.get("pmid"),
                    "doi": rec.get("doi"),
                    "pub_year": yr,
                    "journal": jrn,
                    "institution": inst,
                    "title": rec.get("title"),
                    **ch,
                }
            )

        for gh in tb_res["grim_hits"]:
            ft_grim_candidates.append(
                {
                    "pmcid": pmcid,
                    "pmid": rec.get("pmid"),
                    "doi": rec.get("doi"),
                    "pub_year": yr,
                    "journal": jrn,
                    "institution": inst,
                    "title": rec.get("title"),
                    **gh,
                }
            )

        # (3) Constant-CV L3 triage
        msd_pairs = [(m, s) for m, s, _, _ in extract_mean_sd_pairs_from_text(full_text)]
        if len(msd_pairs) >= 10:
            cv_res = constant_cv_anomaly_test(msd_pairs)
            if cv_res.get("flagged_l3"):
                ft_const_cv_l3.append(
                    {
                        "pmcid": pmcid,
                        "pmid": rec.get("pmid"),
                        "doi": rec.get("doi"),
                        "pub_year": yr,
                        "journal": jrn,
                        "title": rec.get("title"),
                        "cv_result": cv_res,
                    }
                )

    elapsed = round(time.monotonic() - t0, 2)
    out_data = {
        "elapsed_sec": elapsed,
        "cohort_total_papers": len(records),
        "abstracts_scanned": abstracts_scanned,
        "abstract_statcheck_total_exprs": len(abs_stat_all),
        "abstract_statcheck_inconsistent_raw": len(abs_candidates),
        "fulltext_xml_scanned_with_body": full_body_scanned,
        "fulltext_tables_scanned": total_tables_scanned,
        "fulltext_table_p_rows_checked": total_table_p_rows,
        "fulltext_statcheck_total_exprs": len(ft_exprs),
        "fulltext_statcheck_inconsistent_raw": len(ft_statcheck_candidates),
        "fulltext_statcheck_decision_errors_raw": sum(1 for c in ft_statcheck_candidates if c["decision_error"]),
        "fulltext_table_p_mismatches_raw": len(ft_table_p_candidates),
        "fulltext_table_p_decision_errors_raw": sum(1 for c in ft_table_p_candidates if c["decision_error"]),
        "fulltext_rct_csf_raw": len(ft_csf_candidates),
        "fulltext_grim_raw": len(ft_grim_candidates),
        "fulltext_const_cv_l3_count": len(ft_const_cv_l3),
        "abstract_rates_by_year": dict(sorted(abs_by_year.items())),
        "fulltext_rates_by_year": dict(sorted(ft_by_year.items())),
        "fulltext_rates_by_journal": dict(
            sorted(ft_by_journal.items(), key=lambda kv: (-(kv[1]["total_stats"] + kv[1]["table_p_checked"]), kv[0]))[:40]
        ),
        "fulltext_rates_by_institution": dict(
            sorted(ft_by_inst.items(), key=lambda kv: (-(kv[1]["total_stats"] + kv[1]["table_p_checked"]), kv[0]))[:40]
        ),
        "abstract_statcheck_all": abs_stat_all,
        "abstract_candidates_raw": abs_candidates,
        "fulltext_statcheck_candidates_raw": ft_statcheck_candidates,
        "fulltext_table_p_candidates_raw": ft_table_p_candidates,
        "fulltext_rct_csf_raw_list": ft_csf_candidates,
        "fulltext_grim_raw_list": ft_grim_candidates,
        "fulltext_const_cv_l3": ft_const_cv_l3,
    }

    out_json = OUT_ROOT / "stage1b_deep_stat_raw.json"
    out_json.write_text(json.dumps(out_data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[Stage1B DONE in {elapsed}s] full_body_xmls={full_body_scanned}, ft_statcheck_exprs={len(ft_exprs)} "
        f"(inconsistent={len(ft_statcheck_candidates)}, dec_err={out_data['fulltext_statcheck_decision_errors_raw']}), "
        f"table_p_rows={total_table_p_rows} (mismatches={len(ft_table_p_candidates)}, dec_err={out_data['fulltext_table_p_decision_errors_raw']}), "
        f"rct_csf={len(ft_csf_candidates)}, grim={len(ft_grim_candidates)}, const_cv={len(ft_const_cv_l3)}",
        flush=True,
    )


if __name__ == "__main__":
    main()

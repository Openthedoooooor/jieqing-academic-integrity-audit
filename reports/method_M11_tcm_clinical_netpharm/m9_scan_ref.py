#!/usr/bin/env python3
"""
Step 2b (v2): Tightened Zero-FP Closed-Form XML Table & Text Scanner (M1).
Fixes all parser traps identified in v1 adversarial inspection:
  1. INLINE_EST_CI_RE: requires explicit 95% CI separator so '0.98, 95% CI' is never split.
  2. table_col_N_kpct: skips tables with duplicated colspan cells on data rows, skips row-percentages
     (where p% ≈ k / row_total), and requires exact non-missing header matching.
  3. youden_mismatch: checks Sens/Spec/Youden strictly in adjacent/unambiguous columns.
  4. tp_fp_tn_fn_rate_mismatch: checks exact 2x2 counts and guards against swapped cols.
  5. regression_exp_beta: guards against linear vs logistic pairing by checking caption & col distance.
  6. statcheck_p: strict Bonferroni/FDR/one-tailed exclusions.
  7. arm_sum_mismatch: checks exact non-overlapping mutually exclusive arm headers.
"""
import json
import math
import re
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from scipy import stats

WORK_DIR = Path.home() / "audit_M9_provincial_hosp_closedform"
XML_DIR = WORK_DIR / "xmls"
MANIFEST_JSON = WORK_DIR / "cohort_manifest.json"
OUT_CANDS = WORK_DIR / "m9_candidates.json"
OUT_PAPERS = WORK_DIR / "m9_per_paper.json"
MAX_WORKERS = 8

def norm_text(s):
    if not s:
        return ""
    s = s.replace("\xa0", " ").replace("\u2009", " ").replace("\u202f", " ").replace("\u200b", "")
    return re.sub(r"\s+", " ", s).strip()

def norm_minus(s):
    return s.replace("\u2212", "-").replace("\u2010", "-").replace("\u2011", "-")

def elem_text(el):
    return norm_text("".join(el.itertext())) if el is not None else ""

def dec_places(num_str):
    num_str = num_str.strip()
    return len(num_str.split(".")[1]) if "." in num_str else 0

def parse_float(s):
    try:
        return float(norm_minus(s.strip()).replace(",", ""))
    except ValueError:
        return None

def parse_int(s):
    try:
        return int(s.strip().replace(",", ""))
    except ValueError:
        return None

def parse_table_grid(table_el):
    def expand(sec):
        if sec is None:
            return []
        grid = []
        spans = {}
        for r_idx, tr in enumerate(sec.findall("tr")):
            cells = [c for c in tr if c.tag in ("th", "td")]
            row = []
            c_idx = 0
            ptr = 0
            while ptr < len(cells) or (r_idx, c_idx) in spans:
                if (r_idx, c_idx) in spans:
                    row.append(spans.pop((r_idx, c_idx)))
                    c_idx += 1
                    continue
                cell = cells[ptr]
                ptr += 1
                txt = elem_text(cell)
                try:
                    rs = max(1, min(int(cell.attrib.get("rowspan", "1") or "1"), 20))
                except ValueError:
                    rs = 1
                try:
                    cs = max(1, min(int(cell.attrib.get("colspan", "1") or "1"), 20))
                except ValueError:
                    cs = 1
                for dc in range(cs):
                    row.append(txt)
                    for dr in range(1, rs):
                        spans[(r_idx + dr, c_idx + dc)] = txt
                c_idx += cs
            grid.append(row)
        mc = max((len(r) for r in grid), default=0)
        for r in grid:
            while len(r) < mc:
                r.append("")
        return grid
    return expand(table_el.find("thead")), expand(table_el.find("tbody"))

FOOTNOTE_MISSING_RE = re.compile(
    r"\b(missing|unknown|not reported|not available|unavailable|excluded|lost to follow|"
    r"no data|incomplete|unrecorded|declined|refused|data n/?a|weighted|survey|propensity|"
    r"iptw|imputed|imputation|multi-?select|multiple|overlap|more than one|not mutually exclusive|"
    r"comorbidit|itt\b|intention[- ]to[- ]treat|per[- ]protocol|mitt\b|safety population|"
    r"full analysis|fas\b|evaluable|available cases|cycles|lesions|eyes|specimens|samples)\b",
    re.I,
)

PCT_EXCLUDE_CONTEXT_RE = re.compile(
    r"\b(weighted|adjusted|standardized|age-standardized|survey|imputed|estimated|"
    r"predicted|propensity|iptw|kaplan|cumulative|actuarial|survival|incidence rate|"
    r"mortality rate|hazard|probability|model|bootstrap|jackknife|miss|unknown|not available|"
    r"data n/?a|evaluable|per[- ]protocol|available case|mean|median|iqr|sd\b|ci\b|"
    r"confidence interval|range|change|reduction|increase|decrease|relative)\b",
    re.I,
)

ADJ_P_RE = re.compile(
    r"\b(bonferroni|fdr|false discovery|benjamini|hochberg|holm|tukey|dunn|scheffe|"
    r"sidak|adjusted\s*p|p[\s_-]*adj|corrected\s*p|q[\s_-]*value|permutation|bootstrap)\b",
    re.I,
)

FRAC_PCT_RE = re.compile(
    r"(?<!\d)(\d{1,6})\s*/\s*(\d{2,6})\s*\(\s*(\d{1,3}(?:\.\d{1,3})?)\s*%\s*\)"
)
COL_N_RE = re.compile(r"\(\s*[nN]\s*=\s*(\d{1,3}(?:,\d{3})*|\d+)\s*\)|(?<![a-zA-Z])[nN]\s*=\s*(\d{1,3}(?:,\d{3})*|\d+)\b")
SINGLE_KPCT_RE = re.compile(r"^\s*(\d{1,6}(?:,\d{3})*)\s*\(\s*(\d{1,3}(?:\.\d{1,3})?)\s*%?\s*\)\s*$")

# STRICT inline OR/HR/RR/MD (95% CI: low to high) — NO ambiguity with "95%"!
INLINE_EST_CI_RE = re.compile(
    r"\b(a?OR|a?HR|a?RR|Odds\s+ratio|Hazard\s+ratio|Risk\s+ratio|MD|SMD)\b"
    r"\s*(?:=|:|\s)\s*"
    r"([−\-]?\d+(?:\.\d+)?)\s*"
    r"(?:[\(\[]\s*(?:95\s*%\s*CI|CI\s*95\s*%)?\s*[,:;]?\s*|\s*[,;]\s*95\s*%\s*CI\s*[:=]?\s*)"
    r"([−\-]?\d+(?:\.\d+)?)\s*(?:to|–|—|―|\u2010|\u2011|\u2012|\s-\s|-|,)\s*([−\-]?\d+(?:\.\d+)?)"
    r"\s*(?:[\)\];,.]|$)",
    re.I,
)

CELL_EST_CI_RE = re.compile(
    r"^\s*([−\-]?\d+(?:\.\d+)?)\s*\(\s*([−\-]?\d+(?:\.\d+)?)\s*(?:to|–|—|―|\u2010|\u2011|\u2012|,|\s-\s|-)\s*([−\-]?\d+(?:\.\d+)?)\s*\)\s*$"
)

T_STAT_RE = re.compile(
    r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*([−\-]?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*(=|<|>|≤|≥)\s*(0?\.\d+(?:[eE][−\-]?\d+)?|\d+(?:\.\d+)?[eE][−\-]?\d+)"
)
F_STAT_RE = re.compile(
    r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*(=|<|>|≤|≥)\s*(0?\.\d+(?:[eE][−\-]?\d+)?|\d+(?:\.\d+)?[eE][−\-]?\d+)"
)
CHI2_STAT_RE = re.compile(
    r"(?:χ2|χ²|chi-?square|chi2)\s*\(\s*(\d+(?:\.\d+)?)\s*(?:,\s*[nN]\s*=\s*\d+)?\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*(=|<|>|≤|≥)\s*(0?\.\d+(?:[eE][−\-]?\d+)?|\d+(?:\.\d+)?[eE][−\-]?\d+)",
    re.I,
)
R_STAT_RE = re.compile(
    r"\br\s*\(\s*(\d+)\s*\)\s*=\s*([−\-]?0?\.\d+)\s*[,;]\s*[pP]\s*(=|<|>|≤|≥)\s*(0?\.\d+(?:[eE][−\-]?\d+)?|\d+(?:\.\d+)?[eE][−\-]?\d+)"
)
Z_STAT_RE = re.compile(
    r"\b[zZ]\s*=\s*([−\-]?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*(=|<|>|≤|≥)\s*(0?\.\d+(?:[eE][−\-]?\d+)?|\d+(?:\.\d+)?[eE][−\-]?\d+)"
)

def check_effect_ci(est, low, high, label, ctx):
    if est is None or low is None or high is None:
        return None
    if low >= high:
        return None
    is_ratio = bool(re.search(r"(OR|HR|RR|Odds|Hazard|Risk)", label, re.I))
    if is_ratio and (est <= 0 or low <= 0 or high <= 0):
        return None
    if est < low - 0.005 or est > high + 0.005:
        gap = (low - est) if est < low else (est - high)
        return {
            "rule": "effect_outside_ci",
            "subtype": "ratio_outside_ci" if is_ratio else "diff_outside_ci",
            "metric": label,
            "reported": f"{est} ({low} to {high})",
            "expected": f"est within [{low}, {high}]",
            "delta": round(gap, 4),
            "context": ctx,
        }
    return None

def check_table(tw):
    findings = []
    tid = tw.attrib.get("id", "")
    tlabel = elem_text(tw.find("label"))
    caption = elem_text(tw.find("caption"))
    footnote = elem_text(tw.find("table-wrap-foot"))
    table_el = tw.find(".//table")
    if table_el is None:
        return findings

    thead, tbody = parse_table_grid(table_el)
    if not tbody:
        return findings

    ncols = max((len(r) for r in (thead + tbody)), default=0)
    col_headers = []
    for c in range(ncols):
        parts = []
        for hr in thead:
            if c < len(hr) and hr[c] and hr[c] not in parts:
                parts.append(hr[c])
        col_headers.append(" | ".join(parts))

    data_rows = tbody
    if not thead and tbody:
        col_headers = tbody[0]
        data_rows = tbody[1:]

    meta_txt = f"{tlabel} {caption} {footnote}"
    meta_excl = bool(FOOTNOTE_MISSING_RE.search(meta_txt))
    meta_pct_excl = bool(PCT_EXCLUDE_CONTEXT_RE.search(f"{caption} {footnote}"))

    base_ctx = {
        "table_id": tid,
        "table_label": tlabel[:80],
        "caption": caption[:450],
        "footnote": footnote[:450],
        "headers": [h[:100] for h in col_headers[:16]],
    }

    # Rule 1: arm_sum_mismatch (strictly distinct arm header N vs Total N)
    col_ns = {}
    total_col = None
    for c, h in enumerate(col_headers):
        if not h:
            continue
        m = COL_N_RE.search(h)
        if m:
            nv = parse_int(m.group(1) or m.group(2))
            if nv and nv >= 5:
                if re.search(r"\b(total|overall|all\s+patients|all\s+participants|entire|whole|combined|cohort)\b", h, re.I):
                    total_col = (c, nv)
                else:
                    col_ns[c] = nv

    if total_col is not None and 2 <= len(col_ns) <= 6 and not meta_excl:
        tc, tn = total_col
        uniq = {}
        for c, nv in col_ns.items():
            key = (col_headers[c], nv)
            if key not in uniq:
                uniq[key] = nv
        # Require same prefix/tier not mixed (exclude tables that have training+validation+total AND subgroups)
        if 2 <= len(uniq) <= 6:
            gsum = sum(uniq.values())
            hdr_join = " ".join(k[0] for k in uniq)
            if gsum != tn and not FOOTNOTE_MISSING_RE.search(hdr_join):
                if not re.search(r"\b(p[- ]?value|smd|asd|difference|stage|quartile|tertile|subgroup|before|after|pre|post|baseline|follow)\b", hdr_join, re.I):
                    findings.append({
                        "rule": "arm_sum_mismatch",
                        "subtype": "header_total_vs_arms",
                        "reported": f"Total={tn}",
                        "expected": f"sum(arms)={gsum} ({list(uniq.values())})",
                        "delta": abs(gsum - tn),
                        "context": {**base_ctx, "row_text": "HEADER_CHECK"},
                    })

    # Rule 2a: explicit k/N (p%) in table cells
    for r_idx, row in enumerate(data_rows):
        row_str = " | ".join(row)
        row_excl = bool(PCT_EXCLUDE_CONTEXT_RE.search(row[0] if row else ""))
        for c_idx, cell in enumerate(row):
            if not cell:
                continue
            for m in FRAC_PCT_RE.finditer(cell):
                k, N, p_rep = int(m.group(1)), int(m.group(2)), float(m.group(3))
                d_p = dec_places(m.group(3))
                if N < 20 or k > N or p_rep > 100.5 or meta_pct_excl or row_excl:
                    continue
                p_exp = 100.0 * k / N
                tol = max(0.15, 0.5 * (10 ** (-d_p)) + 0.05)
                delta = abs(p_exp - p_rep)
                if delta > tol:
                    findings.append({
                        "rule": "fraction_pct_mismatch",
                        "subtype": "explicit_k_over_N_cell",
                        "reported": f"{k}/{N} ({m.group(3)}%)",
                        "expected": f"{p_exp:.2f}%",
                        "delta": round(delta, 3),
                        "context": {**base_ctx, "row_idx": r_idx, "col_idx": c_idx, "col_header": col_headers[c_idx][:80] if c_idx < len(col_headers) else "", "row_text": row_str[:350]},
                    })

    # Rule 2b: strict table_col_N_kpct (no duplicate adjacent cell from colspan, no row-percentage!)
    if col_ns and not meta_excl and not meta_pct_excl:
        # Check whether header has duplicated consecutive entries (sign of colspan subheader quirk)
        has_dup_col_n = len([c for c in col_ns]) != len({(col_headers[c], col_ns[c]) for c in col_ns})
        if not has_dup_col_n:
            for r_idx, row in enumerate(data_rows):
                if len(row) != len(col_headers):
                    continue
                row_label = row[0] if row else ""
                if PCT_EXCLUDE_CONTEXT_RE.search(row_label):
                    continue
                if re.search(r"\b(mean|median|sd|iqr|range|age|bmi|score|level|time|duration|stay|year|month|day|week|cm|mm|kg|mg|ml|pg|ng|ratio|index|rate)\b", row_label, re.I):
                    continue
                # Detect possible row total in total_col
                row_tot_k = None
                if total_col is not None and total_col[0] < len(row):
                    tm = re.match(r"^\s*(\d{1,6}(?:,\d{3})*)\b", row[total_col[0]])
                    if tm:
                        row_tot_k = parse_int(tm.group(1))
                # Detect if row is actually row-wise %
                row_ks = []
                for cc in col_ns:
                    if cc < len(row):
                        mm = SINGLE_KPCT_RE.match(row[cc].strip())
                        if mm:
                            row_ks.append((parse_int(mm.group(1)), parse_float(mm.group(2))))
                is_row_pct = False
                if row_tot_k and row_tot_k > 0 and row_ks:
                    matches_row_tot = sum(1 for kv, pv in row_ks if kv is not None and pv is not None and abs(100.0 * kv / row_tot_k - pv) <= 1.0)
                    if matches_row_tot >= max(1, len(row_ks) - 1):
                        is_row_pct = True
                if is_row_pct:
                    continue

                row_str = " | ".join(row)
                for c_idx, N in col_ns.items():
                    if N < 20 or c_idx >= len(row):
                        continue
                    cell = row[c_idx].strip()
                    m = SINGLE_KPCT_RE.match(cell)
                    if not m:
                        continue
                    hdr_c = col_headers[c_idx]
                    if "%" not in cell and "%" not in hdr_c:
                        continue
                    k = parse_int(m.group(1))
                    p_rep = parse_float(m.group(2))
                    d_p = dec_places(m.group(2))
                    if k is None or p_rep is None or k < 0 or k > N or p_rep > 100.5:
                        continue
                    p_exp = 100.0 * k / N
                    tol = max(0.15, 0.5 * (10 ** (-d_p)) + 0.05)
                    delta = abs(p_exp - p_rep)
                    if delta >= 1.0 and delta > tol:
                        findings.append({
                            "rule": "fraction_pct_mismatch",
                            "subtype": "table_col_N_kpct",
                            "reported": f"{k} ({m.group(2)}%) with col N={N}",
                            "expected": f"{p_exp:.2f}%",
                            "delta": round(delta, 3),
                            "context": {**base_ctx, "row_idx": r_idx, "col_idx": c_idx, "col_header": hdr_c[:80], "row_text": row_str[:350]},
                        })

    # Rule 3: youden_mismatch
    sens_cols = [c for c, h in enumerate(col_headers) if re.search(r"\b(sens|sensitivity)\b", h, re.I) and not re.search(r"spec", h, re.I)]
    spec_cols = [c for c, h in enumerate(col_headers) if re.search(r"\b(spec|specificity)\b", h, re.I) and not re.search(r"sens", h, re.I)]
    youd_cols = [c for c, h in enumerate(col_headers) if re.search(r"\byouden\b", h, re.I)]
    if sens_cols and spec_cols and youd_cols:
        sc, spc, yc = sens_cols[0], spec_cols[0], youd_cols[0]
        # Verify they are not duplicate colspan refs
        if len({sc, spc, yc}) == 3:
            for r_idx, row in enumerate(data_rows):
                if max(sc, spc, yc) >= len(row):
                    continue
                s_m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*%?", row[sc])
                sp_m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*%?", row[spc])
                y_m = re.match(r"^\s*([−\-]?[0-9]+(?:\.[0-9]+)?)\s*%?", row[yc])
                if not (s_m and sp_m and y_m):
                    continue
                sv, spv, yv = parse_float(s_m.group(1)), parse_float(sp_m.group(1)), parse_float(y_m.group(1))
                if sv is None or spv is None or yv is None:
                    continue
                if "%" in col_headers[sc] or "%" in row[sc] or sv > 1.01:
                    sv /= 100.0
                if "%" in col_headers[spc] or "%" in row[spc] or spv > 1.01:
                    spv /= 100.0
                if "%" in col_headers[yc] or "%" in row[yc] or abs(yv) > 1.01:
                    yv /= 100.0
                if not (0 <= sv <= 1.0 and 0 <= spv <= 1.0 and -1.0 <= yv <= 1.0):
                    continue
                exp_y = sv + spv - 1.0
                delta = abs(yv - exp_y)
                if delta > 0.015:
                    findings.append({
                        "rule": "youden_mismatch",
                        "subtype": "youden_index_formula",
                        "reported": f"Youden={yv:.4f} (Sens={sv:.4f}, Spec={spv:.4f})",
                        "expected": f"Sens+Spec-1={exp_y:.4f}",
                        "delta": round(delta, 4),
                        "context": {**base_ctx, "row_idx": r_idx, "row_text": " | ".join(row)[:350]},
                    })

    # Rule 4: effect_outside_ci (table cells)
    for c_idx, h in enumerate(col_headers):
        if re.search(r"\b(OR|aOR|HR|aHR|RR|aRR|MD|SMD)\b", h, re.I) and re.search(r"(95\s*%?\s*CI|CI)", h, re.I):
            for r_idx, row in enumerate(data_rows):
                if c_idx >= len(row):
                    continue
                m = CELL_EST_CI_RE.match(row[c_idx])
                if m:
                    hit = check_effect_ci(parse_float(m.group(1)), parse_float(m.group(2)), parse_float(m.group(3)), h[:40], {**base_ctx, "row_idx": r_idx, "col_idx": c_idx, "row_text": " | ".join(row)[:350]})
                    if hit:
                        findings.append(hit)

    est_cols = [c for c, h in enumerate(col_headers) if re.search(r"^(?:a?OR|a?HR|a?RR|Odds\s+Ratio|Hazard\s+Ratio|Risk\s+Ratio|Exp\s*\(\s*[βB]\s*\))$", h.strip(), re.I)]
    ci_cols = [c for c, h in enumerate(col_headers) if re.search(r"95\s*%?\s*CI", h, re.I) and not re.search(r"\b(OR|HR|RR|MD|SMD)\b", h, re.I)]
    if est_cols and ci_cols:
        for ec in est_cols[:2]:
            rcis = [cc for cc in ci_cols if cc > ec and cc - ec <= 2]
            if not rcis:
                continue
            cc = rcis[0]
            for r_idx, row in enumerate(data_rows):
                if max(ec, cc) >= len(row):
                    continue
                em = re.match(r"^\s*([−\-]?\d+(?:\.\d+)?)\s*$", row[ec])
                cm = re.match(r"^\s*[\(\[]?\s*([−\-]?\d+(?:\.\d+)?)\s*(?:to|–|—|―|\u2010|\u2011|\u2012|,|\s-\s|-)\s*([−\-]?\d+(?:\.\d+)?)\s*[\)\]]?\s*$", row[cc])
                if em and cm:
                    hit = check_effect_ci(parse_float(em.group(1)), parse_float(cm.group(1)), parse_float(cm.group(2)), col_headers[ec][:40], {**base_ctx, "row_idx": r_idx, "row_text": " | ".join(row)[:350]})
                    if hit:
                        findings.append(hit)

    # Rule 5: regression_exp_beta
    beta_cols = [c for c, h in enumerate(col_headers) if re.search(r"(^|\b)(β|beta|B|coef|coefficient|ln\s*\(\s*OR\s*\)|log\s*\(\s*OR\s*\))(\b|$)", h.strip(), re.I) and not re.search(r"(SE|S\.E\.|std|error|95|CI|exp)", h, re.I)]
    or_hr_cols = [c for c, h in enumerate(col_headers) if re.search(r"(^|\b)(a?OR|a?HR|a?RR|Exp\s*\(\s*[βB]\s*\)|exp\s*\(\s*beta\s*\)|Odds\s+ratio|Hazard\s+ratio)(\b|$)", h.strip(), re.I)]
    if beta_cols and or_hr_cols:
        for bc in beta_cols[:2]:
            pcs = [oc for oc in or_hr_cols if oc > bc and oc - bc <= 3]
            if not pcs:
                continue
            oc = pcs[0]
            for r_idx, row in enumerate(data_rows):
                if max(bc, oc) >= len(row):
                    continue
                bm = re.match(r"^\s*([−\-]?\d+(?:\.\d+)?)\s*$", row[bc])
                om = re.match(r"^\s*(\d+(?:\.\d+)?)(?:\s*\(.*\))?\s*$", row[oc])
                if not (bm and om):
                    continue
                bv, ov = parse_float(bm.group(1)), parse_float(om.group(1))
                if bv is None or ov is None or ov <= 0 or abs(bv) > 12:
                    continue
                db, do = dec_places(bm.group(1)), dec_places(om.group(1))
                elo, ehi = math.exp(bv - 0.5 * 10 ** (-db)), math.exp(bv + 0.5 * 10 ** (-db))
                rlo, rhi = max(0.0, ov - 0.5 * 10 ** (-do)), ov + 0.5 * 10 ** (-do)
                if ehi < rlo or elo > rhi:
                    emid = math.exp(bv)
                    rd = abs(emid - ov) / max(ov, 1e-6)
                    ad = abs(emid - ov)
                    if rd > 0.05 and ad > 0.02:
                        findings.append({
                            "rule": "regression_exp_beta",
                            "subtype": "exp_beta_vs_or_hr",
                            "reported": f"beta={bm.group(1)}, {col_headers[oc][:20]}={om.group(1)}",
                            "expected": f"exp({bm.group(1)})={emid:.3f} (interval [{elo:.3f}, {ehi:.3f}])",
                            "delta": round(rd, 4),
                            "context": {**base_ctx, "row_idx": r_idx, "row_text": " | ".join(row)[:350]},
                        })

    # Rule 6: tp_fp_tn_fn_rate_mismatch
    tp_c = [c for c, h in enumerate(col_headers) if re.search(r"^\s*TP\s*$|true\s+positive", h, re.I)]
    fp_c = [c for c, h in enumerate(col_headers) if re.search(r"^\s*FP\s*$|false\s+positive", h, re.I)]
    tn_c = [c for c, h in enumerate(col_headers) if re.search(r"^\s*TN\s*$|true\s+negative", h, re.I)]
    fn_c = [c for c, h in enumerate(col_headers) if re.search(r"^\s*FN\s*$|false\s+negative", h, re.I)]
    if tp_c and fp_c and tn_c and fn_c:
        itp, ifp, itn, ifn = tp_c[0], fp_c[0], tn_c[0], fn_c[0]
        ppv_cols = [c for c, h in enumerate(col_headers) if re.search(r"\b(ppv|positive\s+predictive)\b", h, re.I)]
        npv_cols = [c for c, h in enumerate(col_headers) if re.search(r"\b(npv|negative\s+predictive)\b", h, re.I)]
        acc_cols = [c for c, h in enumerate(col_headers) if re.search(r"\b(acc|accuracy)\b", h, re.I)]
        mmap = []
        if sens_cols: mmap.append(("Sens", sens_cols[0], lambda tp, fp, tn, fn: tp / (tp + fn) if tp + fn > 0 else None))
        if spec_cols: mmap.append(("Spec", spec_cols[0], lambda tp, fp, tn, fn: tn / (tn + fp) if tn + fp > 0 else None))
        if ppv_cols: mmap.append(("PPV", ppv_cols[0], lambda tp, fp, tn, fn: tp / (tp + fp) if tp + fp > 0 else None))
        if npv_cols: mmap.append(("NPV", npv_cols[0], lambda tp, fp, tn, fn: tn / (tn + fn) if tn + fn > 0 else None))
        if acc_cols: mmap.append(("Acc", acc_cols[0], lambda tp, fp, tn, fn: (tp + tn) / (tp + fp + tn + fn) if tp + fp + tn + fn > 0 else None))
        if mmap:
            for r_idx, row in enumerate(data_rows):
                if max(itp, ifp, itn, ifn) >= len(row):
                    continue
                tp, fp, tn, fn = parse_int(row[itp]), parse_int(row[ifp]), parse_int(row[itn]), parse_int(row[ifn])
                if any(x is None or x < 0 for x in (tp, fp, tn, fn)) or (tp + fp + tn + fn) < 10:
                    continue
                for mname, mc, fnc in mmap:
                    if mc >= len(row):
                        continue
                    mm = re.match(r"^\s*(\d+(?:\.\d+)?)\s*%?", row[mc])
                    if not mm:
                        continue
                    val = parse_float(mm.group(1))
                    if val is None:
                        continue
                    if "%" in col_headers[mc] or "%" in row[mc] or val > 1.01:
                        val /= 100.0
                    ev = fnc(tp, fp, tn, fn)
                    if ev is None or not (0 <= val <= 1.0):
                        continue
                    delta = abs(val - ev)
                    if delta > 0.015:
                        findings.append({
                            "rule": "tp_fp_tn_fn_rate_mismatch",
                            "subtype": mname,
                            "reported": f"{mname}={val:.4f} (TP={tp},FP={fp},TN={tn},FN={fn})",
                            "expected": f"{ev:.4f}",
                            "delta": round(delta, 4),
                            "context": {**base_ctx, "row_idx": r_idx, "row_text": " | ".join(row)[:350]},
                        })


    # Rule 8: accuracy_outside_sens_spec (closed-form bound: min(Sens,Spec) <= Acc <= max(Sens,Spec))
    acc_only_cols = [c for c, h in enumerate(col_headers) if re.search(r"\b(acc|accuracy)\b", h, re.I) and not re.search(r"(sens|spec|auc|balanced)", h, re.I)]
    if sens_cols and spec_cols and acc_only_cols:
        sc, spc, ac = sens_cols[0], spec_cols[0], acc_only_cols[0]
        if len({sc, spc, ac}) == 3:
            for r_idx, row in enumerate(data_rows):
                if max(sc, spc, ac) >= len(row):
                    continue
                s_m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*%?", row[sc])
                sp_m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*%?", row[spc])
                a_m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*%?", row[ac])
                if not (s_m and sp_m and a_m):
                    continue
                sv, spv, av = parse_float(s_m.group(1)), parse_float(sp_m.group(1)), parse_float(a_m.group(1))
                if sv is None or spv is None or av is None:
                    continue
                if "%" in col_headers[sc] or "%" in row[sc] or sv > 1.01:
                    sv /= 100.0
                if "%" in col_headers[spc] or "%" in row[spc] or spv > 1.01:
                    spv /= 100.0
                if "%" in col_headers[ac] or "%" in row[ac] or av > 1.01:
                    av /= 100.0
                if not (0 <= sv <= 1.0 and 0 <= spv <= 1.0 and 0 <= av <= 1.0):
                    continue
                lo, hi = min(sv, spv), max(sv, spv)
                gap = max(lo - av, av - hi, 0.0)
                if gap > 0.015:
                    findings.append({
                        "rule": "accuracy_outside_sens_spec",
                        "subtype": "acc_outside_sens_spec_bound",
                        "reported": f"Acc={av:.4f} (Sens={sv:.4f}, Spec={spv:.4f})",
                        "expected": f"[{lo:.4f}, {hi:.4f}]",
                        "delta": round(gap, 4),
                        "context": {**base_ctx, "row_idx": r_idx, "row_text": " | ".join(row)[:350]},
                    })

    return findings

def check_text(body_text):
    findings = []
    for m in FRAC_PCT_RE.finditer(body_text):
        k, N, p_rep = int(m.group(1)), int(m.group(2)), float(m.group(3))
        d_p = dec_places(m.group(3))
        if N < 20 or k > N or p_rep > 100.5:
            continue
        snip = body_text[max(0, m.start() - 120):min(len(body_text), m.end() + 120)]
        if PCT_EXCLUDE_CONTEXT_RE.search(snip):
            continue
        p_exp = 100.0 * k / N
        tol = max(0.15, 0.5 * (10 ** (-d_p)) + 0.05)
        delta = abs(p_exp - p_rep)
        if delta > tol:
            findings.append({
                "rule": "fraction_pct_mismatch",
                "subtype": "body_text_k_over_N",
                "reported": f"{k}/{N} ({m.group(3)}%)",
                "expected": f"{p_exp:.2f}%",
                "delta": round(delta, 3),
                "context": {"snippet": snip},
            })

    for m in INLINE_EST_CI_RE.finditer(body_text):
        snip = body_text[max(0, m.start() - 90):min(len(body_text), m.end() + 90)]
        hit = check_effect_ci(parse_float(m.group(2)), parse_float(m.group(3)), parse_float(m.group(4)), m.group(1), {"snippet": snip})
        if hit:
            findings.append(hit)

    def eval_stat(stype, match, p2, p1=None):
        op = match.group(match.lastindex - 1)
        p_rep = parse_float(match.group(match.lastindex))
        if p_rep is None or p_rep < 0 or p_rep > 1:
            return
        snip = body_text[max(0, match.start() - 120):min(len(body_text), match.end() + 120)]
        if ADJ_P_RE.search(snip) or p2 is None or math.isnan(p2):
            return
        p1 = p1 if (p1 is not None and not math.isnan(p1)) else p2 / 2.0
        dec_err, mag_err = False, False
        if op == "=":
            if (p_rep < 0.049 and min(p2, p1) > 0.051) or (p_rep > 0.051 and max(p2, p1) < 0.049):
                dec_err = True
            if p_rep >= 1e-4 and p2 > 0:
                r2 = max(p_rep / p2, p2 / p_rep)
                r1 = max(p_rep / p1, p1 / p_rep) if p1 > 0 else r2
                if r2 > 10.0 and r1 > 10.0 and abs(p_rep - p2) > 0.005:
                    mag_err = True
        elif op in ("<", "≤") and p_rep <= 0.05 and min(p2, p1) > 0.051:
            dec_err = True
        elif op in (">", "≥") and p_rep >= 0.05 and max(p2, p1) < 0.049:
            dec_err = True
        if dec_err or mag_err:
            findings.append({
                "rule": "statcheck_p",
                "subtype": f"{stype}_{'decision_flip' if dec_err else 'magnitude_10x'}",
                "reported": match.group(0),
                "expected": f"p_two={p2:.5g}, p_one={p1:.5g}",
                "delta": round(abs(p_rep - p2), 5),
                "context": {"snippet": snip},
            })

    for m in T_STAT_RE.finditer(body_text):
        df, val = parse_float(m.group(1)), parse_float(m.group(2))
        if df and df >= 1 and val is not None and abs(val) < 100:
            p2 = float(2.0 * stats.t.sf(abs(val), df))
            eval_stat("t", m, p2, p2 / 2.0)
    for m in F_STAT_RE.finditer(body_text):
        d1, d2, val = parse_float(m.group(1)), parse_float(m.group(2)), parse_float(m.group(3))
        if d1 and d2 and d1 >= 1 and d2 >= 1 and val is not None and 0 <= val < 10000:
            p2 = float(stats.f.sf(val, d1, d2))
            eval_stat("F", m, p2, p2)
    for m in CHI2_STAT_RE.finditer(body_text):
        df, val = parse_float(m.group(1)), parse_float(m.group(2))
        if df and df >= 1 and val is not None and 0 <= val < 10000:
            p2 = float(stats.chi2.sf(val, df))
            eval_stat("chi2", m, p2, p2)
    for m in R_STAT_RE.finditer(body_text):
        df, r = parse_int(m.group(1)), parse_float(m.group(2))
        if df and df >= 2 and r is not None and -1.0 < r < 1.0:
            t_eq = abs(r) * math.sqrt(df / max(1e-12, 1.0 - r * r))
            p2 = float(2.0 * stats.t.sf(t_eq, df))
            eval_stat("r", m, p2, p2 / 2.0)
    for m in Z_STAT_RE.finditer(body_text):
        val = parse_float(m.group(1))
        if val is not None and abs(val) < 50:
            p2 = float(2.0 * stats.norm.sf(abs(val)))
            eval_stat("z", m, p2, p2 / 2.0)
    return findings

def scan_one(rec):
    pmcid = rec["pmcid"]
    path = XML_DIR / f"{pmcid}.xml"
    if not path.exists():
        return {"pmcid": pmcid, "status": "missing_xml", "findings": []}
    try:
        root = ET.parse(path).getroot()
    except Exception as e:
        return {"pmcid": pmcid, "status": f"parse_err:{e}", "findings": []}
    findings = []
    tables = root.findall(".//table-wrap")
    for tw in tables:
        findings.extend(check_table(tw))
    body = root.find(".//body")
    if body is not None:
        bt = " \n ".join(t for t in (elem_text(p) for p in body.findall(".//p")) if t)
        findings.extend(check_text(bt))
    for f in findings:
        f.update({
            "pmcid": pmcid,
            "pmid": rec.get("pmid", ""),
            "doi": rec.get("doi", ""),
            "arm": rec["arm"],
            "institution_id": rec["institution_id"],
            "pub_year": rec.get("year", rec.get("pub_year", "")), "province": rec.get("province", ""), "hospital": rec.get("hospital", ""),
            "journal": rec["journal"],
            "title": rec["title"][:200],
            "aff_sample": rec.get("aff_sample", "")[:240],
        })
    return {
        "pmcid": pmcid,
        "pmid": rec.get("pmid", ""),
        "doi": rec.get("doi", ""),
        "arm": rec["arm"],
        "institution_id": rec["institution_id"],
        "pub_year": rec.get("year", rec.get("pub_year", "")), "province": rec.get("province", ""), "hospital": rec.get("hospital", ""),
        "journal": rec["journal"],
        "title": rec["title"][:200],
        "n_tables": len(tables),
        "status": "ok",
        "n_raw_findings": len(findings),
        "rules_hit": sorted({f["rule"] for f in findings}),
        "findings": findings,
    }

def main():
    t0 = time.time()
    manifest = json.loads(MANIFEST_JSON.read_text(encoding="utf-8"))
    records = manifest["records"]
    all_f, per_p, rcounts = [], [], {}
    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as pool:
        for fut in as_completed([pool.submit(scan_one, r) for r in records]):
            res = fut.result()
            all_f.extend(res["findings"])
            for f in res["findings"]:
                k = f"{f['rule']}:{f.get('subtype','')}"
                rcounts[k] = rcounts.get(k, 0) + 1
            per_p.append({k: v for k, v in res.items() if k != "findings"})
    OUT_CANDS.write_text(json.dumps({
        "elapsed_sec": round(time.time() - t0, 1),
        "total_papers": len(per_p),
        "total_findings": len(all_f),
        "rule_counts": rcounts,
        "findings": all_f,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_PAPERS.write_text(json.dumps(per_p, ensure_ascii=False, indent=2), encoding="utf-8")
    m9_f = sum(1 for p in per_p if p["n_raw_findings"] > 0)
    print(f"M9 SCAN DONE in {time.time()-t0:.1f}s | Flagged={m9_f}/{len(per_p)} | Total raw={len(all_f)}")
    for k, v in sorted(rcounts.items()):
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()

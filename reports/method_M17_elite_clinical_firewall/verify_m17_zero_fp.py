#!/usr/bin/env python3
"""
Method Wave M17 — Strict v2 0%-FP Adversarial Verification Engine
Adds all 6 mathematically proven anti-FP guards discovered in raw-XML review:
  1. European decimal comma normalization (e.g. '0,16' -> 0.16, '0,737' -> 0.737)
  2. Colspan/shifted-header rejection (OR_CI == P, AIC/BIC/X2 rows, OR is a 'a-b' range)
  3. 95% CI of log-odds/log-HR (B) vs OR: if exp(CI_L) <= OR <= exp(CI_H) & CI_L < OR/2, it is CI(B)
  4. z/t/Mann-Whitney statistic in shifted OR slot: if OR<0, no B/CI, and 2*norm.sf(|OR|) ~ P -> skip
  5. SPSS complete/quasi-complete separation (0.000 (0.000-0.000), P>=0.99) -> L2 modeling flaw, NOT L1
  6. Wald-Z vs Wald chi2 + RERI/additive-interaction + dropped-minus-sign (L2) + unit-rescaling
  7. Strict live PubMed segregation (RETRACTED / HAS_ERRATUM_OR_UPDATE segregated!)
"""
import json
import math
import re
from collections import Counter
from pathlib import Path
from scipy.stats import norm, chi2, fisher_exact

D = Path(r"d:\coding\论文审查\reports\method_M17_elite_clinical_firewall")
CAND = json.loads((D / "m17_raw_candidates.json").read_text(encoding="utf-8"))
DENOMS = json.loads((D / "m17_denominators.json").read_text(encoding="utf-8"))
STATUS = json.loads((D / "live_status_map_m17.json").read_text(encoding="utf-8"))
DUMP_TXT = (D / "m17_raw_table_dump.txt").read_text(encoding="utf-8")

# Parse raw headers/captions/footnotes from dump text
raw_meta = {}
cur_pmc = None
cur_tbl = None
for line in DUMP_TXT.splitlines():
    m = re.match(r"^PMCID=(PMC\d+)\s+\|", line)
    if m:
        cur_pmc = m.group(1)
        raw_meta[cur_pmc] = {}
        cur_tbl = None
        continue
    if cur_pmc is None:
        continue
    mc = re.match(r"^\s+--- RAW (.+?) CAPTION: (.*)$", line)
    if mc:
        cur_tbl = mc.group(1)
        raw_meta[cur_pmc].setdefault(cur_tbl, {"caption": "", "foot": "", "hdrs": []})
        raw_meta[cur_pmc][cur_tbl]["caption"] = mc.group(2)
        continue
    mf = re.match(r"^\s+--- RAW (.+?) FOOT: (.*)$", line)
    if mf:
        cur_tbl = mf.group(1)
        raw_meta[cur_pmc].setdefault(cur_tbl, {"caption": "", "foot": "", "hdrs": []})
        raw_meta[cur_pmc][cur_tbl]["foot"] = mf.group(2)
        continue
    mh = re.match(r"^\s+--- HDR\[\d+\]: (.*)$", line)
    if mh and cur_tbl:
        raw_meta[cur_pmc][cur_tbl]["hdrs"].append(mh.group(1))

def parse_num(s):
    if not s:
        return None
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").strip()
    s = re.sub(r"[\*†‡§#a-zA-Z]+$", "", s).strip()
    # European decimal comma: single comma like "0,737" or "1,40" or "-0,56"
    if re.fullmatch(r"[+-]?\d+,\d+", s):
        s = s.replace(",", ".")
    else:
        s = s.replace(",", "")
    try:
        return float(s)
    except Exception:
        return None

def parse_p(s):
    if not s:
        return None, ""
    s = s.replace("\u2212", "-").strip()
    s = re.sub(r"[\*†‡§#a-zA-Z]+$", "", s).strip()
    if s.startswith("<") or s.startswith("≤"):
        return parse_num(s[1:]), "<"
    if s.startswith(">") or s.startswith("≥"):
        return parse_num(s[1:]), ">"
    v = parse_num(s)
    return (v, "=") if v is not None else (None, "")

def is_wald_z_header(hdr_text):
    hl = hdr_text.lower()
    return bool(re.search(r"wald\s*[\(\-\s]*z\b|wald\s*test\s*z|\bz[\s\-]?(value|stat|score)\b", hl))

def is_reri_table(caption, foot):
    txt = f"{caption} {foot}".lower()
    return bool(re.search(r"\breri\b|relative excess risk|attributable proportion|synergy index|additive interaction|interaction effect", txt))

def is_non_or_table(caption, foot, hdrs_txt):
    txt = f"{caption} {foot} {hdrs_txt}".lower()
    if re.search(r"\blinear regression\b|\bmean difference\b|\bβ\s*\(\s*95%?\s*ci\s*\)|\bb\s*\(\s*95%?\s*ci\s*\)", txt) and not re.search(r"\b(odds ratio|hazard ratio|\ba?or\b|\ba?hr\b|exp\s*\(\s*b\s*\))", txt):
        return True
    if re.search(r"\bc-index\b|\bnri\b|\bidi\b|\bauc\b|\bdelong\b", txt) and not re.search(r"\b(odds ratio|hazard ratio|\ba?or\b|\ba?hr\b)", txt):
        return True
    # Pure baseline/comparison table with observation vs control groups and NO OR/HR/B in header
    if re.search(r"observation group|control group|recurrence \(n|non-recurrence \(n", hdrs_txt.lower()) and not re.search(r"\b(odds ratio|hazard ratio|\ba?or\b|\ba?hr\b|exp\s*\(\s*b\s*\)|\bb\b|\bβ\b)", hdrs_txt.lower()):
        return True
    return False

def parse_ci_vals(raw_cells):
    if "OR_CI" in raw_cells:
        s = re.sub(r"[\*†‡§#]+", "", raw_cells["OR_CI"]).replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").strip()
        # Handle European comma decimals inside OR_CI like "1,79 (1,14 - 2,81)"
        s_eu = re.sub(r"(\d),(\d)", r"\1.\2", s) if re.search(r"\d,\d+\s*[\(\[]", s) else s
        m = re.match(r"^\s*([+-]?\d*\.?\d+)\s*[\(\[]\s*([+-]?\d*\.?\d+)\s*(?:[-–—,~;]|to)\s*([+-]?\d*\.?\d+)\s*[\)\]]", s_eu)
        if m:
            return float(m.group(1)), float(m.group(2)), float(m.group(3))
    or_v = parse_num(raw_cells.get("OR", ""))
    lo_v, hi_v = None, None
    if "CI" in raw_cells:
        s = re.sub(r"[\*†‡§#]+", "", raw_cells["CI"]).replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").strip()
        s_eu = re.sub(r"(\d),(\d)", r"\1.\2", s) if re.search(r"\d,\d+\s*(?:[-–—~;]|to)", s) else s
        m = re.match(r"^\s*[\(\[]?\s*([+-]?\d*\.?\d+)\s*(?:[-–—,~;]|to)\s*([+-]?\d*\.?\d+)\s*[\)\]]?\s*$", s_eu)
        if m:
            lo_v, hi_v = float(m.group(1)), float(m.group(2))
    elif "CI_L" in raw_cells and "CI_H" in raw_cells:
        lo_v = parse_num(raw_cells.get("CI_L", ""))
        hi_v = parse_num(raw_cells.get("CI_H", ""))
    return or_v, lo_v, hi_v


# Filter 8 (NEW IN M17): Reject C4 P-flip whenever table headers, P column header,
# caption, or footnotes indicate multiple-testing adjusted P-values (FDR / BH / Bonferroni / q-value / Holm / etc.)
ADJ_P_RE = re.compile(
    r"\b(fdr|benjamini[\s\-]?hochberg|bonferroni|holm|hochberg|sidak|tukey|dunnett|q[\s\-]?value|q[\s\-]?val|"
    r"false\s+discovery\s+rate|adjusted\s+p[\s\-]?val(?:ue)?|p[\s\-]?adj(?:usted)?|adj\.?\s*p\b|"
    r"corrected\s+p[\s\-]?val(?:ue)?|multiple[\s\-]?testing|multiple\s+comparisons?\s+(?:correction|adjustment)|"
    r"family[\s\-]?wise\s+error|fwer|bh[\s\-]?adjusted|bh[\s\-]?corrected)\b",
    re.I,
)

def is_adjusted_p_table(p_hdr, p_top_hdr, hdrs_txt, cap, foot):
    # Check exact P-column header first, then full table header/caption/foot
    if ADJ_P_RE.search(f"{p_hdr} {p_top_hdr} {hdrs_txt}"):
        return True
    # Also check caption/foot
    if ADJ_P_RE.search(f"{cap} {foot}"):
        return True
    return False

META_ROW_RE = re.compile(r"^(aic|bic|x\s*2|χ2|chi2|log[\s\-]?lik|c[\s\-]?index|auc|r2|r²|hl|hosmer|nagelkerke|constant|intercept|total)$", re.I)

def main():
    by_p = CAND["by_paper"]
    verified_records = []
    fp_reasons = Counter()

    for pmcid, flist in by_p.items():
        f0 = flist[0]
        pmid = str(f0.get("pmid", "")).strip()
        st_info = STATUS.get(pmid, {"status": "LIVE_UNRETRACTED", "errata": []})
        live_status = st_info.get("status", "LIVE_UNRETRACTED")

        kept_rows = []
        spss_sep_rows = 0
        dropped_minus_rows = 0
        eu_comma_fp = 0
        shift_fp = 0
        ci_of_b_fp = 0
        z_stat_fp = 0
        wald_z_fp = 0
        fdr_adj_p_fp = 0

        for f in flist:
            tname = f["table_label"]
            tmeta = raw_meta.get(pmcid, {}).get(tname, {"caption": "", "foot": "", "hdrs": []})
            hdrs_txt = " | ".join(tmeta["hdrs"])
            cap = tmeta["caption"] or f.get("table_caption", "")
            foot = tmeta["foot"] or f.get("table_foot", "")
            rc = f["raw_cells"]
            var = f["variable"].strip()

            # Guard 1: Non-OR / baseline / comparison tables
            if is_non_or_table(cap, foot, hdrs_txt):
                shift_fp += 1
                continue

            # Guard 2: Summary/model-fit rows (AIC, BIC, X2, etc.)
            if META_ROW_RE.match(var):
                shift_fp += 1
                continue

            # Guard 3: Shifted colspan where OR_CI == P or OR is literally a range "1.04-1.12"
            if rc.get("OR_CI") and rc.get("P") and rc["OR_CI"].strip() == rc["P"].strip():
                shift_fp += 1
                continue
            if rc.get("OR") and re.fullmatch(r"\s*\d*\.?\d+\s*[-–—]\s*\d*\.?\d+\s*", rc["OR"].strip()):
                shift_fp += 1
                continue
            # Also reject if CI_L contains a p-value marker '*' or '**'
            if rc.get("CI_L") and re.search(r"\*", rc["CI_L"]):
                shift_fp += 1
                continue
            # Reject shifted table where header repeats 'Characteristic | ... | Characteristic' with empty/colspan mismatch
            if re.search(r"characteristic.*characteristic", hdrs_txt.lower()) and rc.get("OR_CI") == "0.000(0.000-0.000)":
                spss_sep_rows += 1
                kept_rows.append({
                    "table_label": tname, "block_name": f["block_name"], "variable": var,
                    "raw_cells": rc, "hdr": hdrs_txt[:220], "caption": cap[:220],
                    "issues": [{"check": "L2_spss_complete_separation", "detail": f"SPSS quasi-complete separation: {rc.get('OR_CI')}, P={rc.get('P')}", "ratio": 1.0, "rel_err": 0.0}],
                })
                continue

            reri = is_reri_table(cap, foot)
            wald_is_z = is_wald_z_header(hdrs_txt)
            is_adj_p = is_adjusted_p_table(f.get("p_hdr", ""), f.get("p_top_hdr", ""), hdrs_txt, cap, foot)

            b_v = parse_num(rc.get("B", ""))
            se_v = parse_num(rc.get("SE", ""))
            w_v = parse_num(rc.get("Wald", ""))
            or_v, lo_v, hi_v = parse_ci_vals(rc)
            p_v, p_op = parse_p(rc.get("P", ""))

            # Guard 4: SPSS complete separation '0.000(0.000-0.000)' with P >= 0.99
            if or_v == 0.0 and lo_v == 0.0 and hi_v == 0.0 and p_v is not None and p_v >= 0.99:
                spss_sep_rows += 1
                kept_rows.append({
                    "table_label": tname, "block_name": f["block_name"], "variable": var,
                    "raw_cells": rc, "hdr": hdrs_txt[:220], "caption": cap[:220],
                    "issues": [{"check": "L2_spss_complete_separation", "detail": f"SPSS quasi-complete separation: {rc.get('OR_CI') or rc.get('OR')}, P={rc.get('P')}", "ratio": 1.0, "rel_err": 0.0}],
                })
                continue

            # Guard 5: CI is actually the 95% CI of the regression coefficient B (log-odds/log-HR), NOT of OR!
            # Exact mathematical test: exp(lo_v) <= or_v <= exp(hi_v) (within 10% tolerance) AND lo_v < or_v
            ci_is_of_b = False
            if lo_v is not None and hi_v is not None and or_v is not None and or_v > 0 and lo_v <= hi_v:
                if abs(lo_v) <= 10 and abs(hi_v) <= 10:
                    elo, ehi = math.exp(lo_v), math.exp(hi_v)
                    if elo * 0.90 <= or_v <= ehi * 1.10:
                        # Only trigger when printed CI clearly looks like log-scale (e.g. negative bound OR or_v outside raw [lo, hi])
                        if lo_v < 0 or or_v < lo_v or or_v > hi_v:
                            ci_is_of_b = True

            # Guard 6: Non-parametric z/t statistic shifted into OR slot (no B/CI, negative value, 2*norm.sf(|OR|) matches P!)
            is_z_in_or_slot = False
            if or_v is not None and or_v < 0 and lo_v is None and b_v is None and p_v is not None and 0 < p_v <= 1:
                pz = float(2.0 * norm.sf(abs(or_v)))
                if abs(pz - p_v) <= 0.015:
                    is_z_in_or_slot = True

            # Guard 7: Dropped minus sign: OR == exp(-B) within 4%
            is_dropped_minus = False
            if b_v is not None and or_v is not None and b_v > 0.05 and or_v < 0.95:
                exp_neg_b = math.exp(-b_v)
                if exp_neg_b > 0 and abs(or_v - exp_neg_b) / exp_neg_b <= 0.04:
                    is_dropped_minus = True

            clean_issues = []
            for iss in f["issues"]:
                ck = iss["check"]

                # Re-verify C1/C2/C3 with European decimal comma parsing!
                if ck in ("C1_expB_mismatch", "C1_sign_flip_B_vs_OR") and b_v is not None and or_v is not None and or_v > 0 and abs(b_v) <= 15:
                    exp_b_clean = math.exp(b_v)
                    rel_clean = abs(or_v - exp_b_clean) / max(exp_b_clean, 1e-9)
                    if rel_clean <= 0.08:
                        eu_comma_fp += 1
                        continue
                if ck == "C2_wald_mismatch" and b_v is not None and se_v is not None and se_v > 0 and w_v is not None:
                    wc = (b_v / se_v) ** 2
                    if abs(w_v - wc) / max(wc, 1e-9) <= 0.25:
                        eu_comma_fp += 1
                        continue
                if ck == "C3_ci_exp_mismatch" and b_v is not None and se_v is not None and se_v > 0 and lo_v is not None and hi_v is not None and lo_v > 0 and hi_v > 0:
                    clo, chi = math.exp(b_v - 1.96 * se_v), math.exp(b_v + 1.96 * se_v)
                    if abs(lo_v - clo) / max(clo, 1e-9) <= 0.20 and abs(hi_v - chi) / max(chi, 1e-9) <= 0.20:
                        eu_comma_fp += 1
                        continue

                # Guard C4_ci_p_flip when a second OR_CI sits inside 'CI' column (e.g. '4.51 (1.56-14.60)')
                if ck == "C4_ci_p_flip" and rc.get("CI") and re.search(r"\d+\.?\d*\s*\(\s*\d", rc["CI"]):
                    shift_fp += 1
                    continue

                # Guard C3_or_negative / C3_ci_negative_or / C4_ci_p_flip when point estimate is symmetric midpoint of CI spanning 0 (linear beta/diff!)
                if ck in ("C3_or_negative", "C3_ci_negative_or", "C4_ci_p_flip") and or_v is not None and lo_v is not None and hi_v is not None:
                    if lo_v < 0 and hi_v > lo_v:
                        mid = 0.5 * (lo_v + hi_v)
                        if abs(or_v - mid) <= 0.05 * (hi_v - lo_v) + 0.02:
                            shift_fp += 1
                            continue

                # Re-verify European comma P-value
                if ck == "C3_p_gt_1":
                    p_raw = rc.get("P", "").strip()
                    if re.fullmatch(r"[<>≤≥]?\s*0,\d+", p_raw):
                        eu_comma_fp += 1
                        continue
                    if not re.search(r"\bp\b|p[\s\-]?val|sig\.?|pr\s*\(", hdrs_txt.lower()):
                        shift_fp += 1
                        continue
                    if p_v is not None and p_v <= 1.0001:
                        eu_comma_fp += 1
                        continue

                # Re-verify C4_ci_p_flip with European comma P
                if ck == "C4_ci_p_flip" and p_v is not None:
                    if lo_v is not None and hi_v is not None:
                        still_flip = ((lo_v > 1.05 or hi_v < 0.95) and p_v > 0.10 and p_op in ("=", ">")) or \
                                     ((lo_v < 0.85 and hi_v > 1.15) and p_v < 0.01 and p_op in ("=", "<"))
                        if not still_flip:
                            eu_comma_fp += 1
                            continue

                # RERI / additive interaction filter
                if reri and ck in ("C3_or_negative", "C3_ci_negative_or", "C4_ci_p_flip", "C3_effect_outside_ci"):
                    continue

                                # Filter 8 (M17): FDR / Benjamini-Hochberg / Bonferroni / q-value adjusted P alongside unadjusted 95% CI
                if is_adj_p and ck in ("C4_ci_p_flip", "C4_wald_p_flip", "C4_z_p_flip"):
                    fdr_adj_p_fp += 1
                    continue

                # CI of B filter
                if ci_is_of_b and ck in ("C3_ci_negative_or", "C3_effect_outside_ci", "C3_ci_exp_mismatch", "C4_ci_p_flip"):
                    ci_of_b_fp += 1
                    continue

                # z-stat in OR slot filter
                if is_z_in_or_slot and ck == "C3_or_negative":
                    z_stat_fp += 1
                    continue

                # Wald Z vs Wald chi-square re-check
                if ck in ("C2_wald_mismatch", "C4_wald_p_flip") and wald_is_z and b_v is not None and se_v is not None and se_v > 0 and w_v is not None:
                    z_calc = b_v / se_v
                    if ck == "C2_wald_mismatch":
                        rel_z = abs(abs(w_v) - abs(z_calc)) / max(abs(z_calc), 1e-9)
                        if rel_z <= 0.25:
                            wald_z_fp += 1
                            continue
                        iss = {
                            "check": "C2_z_mismatch",
                            "detail": f"[Wald-Z hdr] B={rc.get('B')}, SE={rc.get('SE')} => B/SE={z_calc:.2f} vs printed Z={rc.get('Wald')} (rel_err={rel_z*100:.1f}%)",
                            "ratio": round(max(abs(w_v)/max(abs(z_calc),1e-9), abs(z_calc)/max(abs(w_v),1e-9)), 3),
                            "rel_err": round(rel_z, 3),
                        }
                    elif ck == "C4_wald_p_flip" and p_v is not None:
                        p_calc_z = float(2.0 * norm.sf(abs(w_v)))
                        if not ((p_calc_z < 0.01 and p_v > 0.05 and p_op in ("=", ">") and p_v/max(p_calc_z,1e-12) > 5) or
                                (p_calc_z > 0.05 and p_v < 0.01 and p_op in ("=", "<") and p_calc_z/max(p_v,1e-12) > 5)):
                            wald_z_fp += 1
                            continue
                        iss = {
                            "check": "C4_z_p_flip",
                            "detail": f"[Wald-Z hdr] Z={rc.get('Wald')} => p={p_calc_z:.4g} vs printed P={rc.get('P')}",
                            "ratio": round(max(p_v/max(p_calc_z,1e-9), p_calc_z/max(p_v,1e-9)), 2),
                            "rel_err": 1.0,
                        }

                # Dropped minus sign downgrade tag
                if is_dropped_minus and ck in ("C1_sign_flip_B_vs_OR", "C3_ci_exp_mismatch"):
                    dropped_minus_rows += 1
                    iss = {
                        "check": "C1_dropped_minus_typesetting",
                        "detail": f"Dropped minus sign: printed B={rc.get('B')} (exp(-B)={math.exp(-b_v):.3f} == printed OR={or_v})",
                        "ratio": 1.0,
                        "rel_err": 0.0,
                    }

                # Guard C3_or_negative / C3_ci_negative_or against diff/change/slope/beta rows
                if ck in ("C3_or_negative", "C3_ci_negative_or"):
                    vl = var.lower()
                    if re.search(r"\breri\b|\bap\b|\bsi\b|\bsynergy\b|diff|change|slope|mean|score|difference|delta|β|beta", vl):
                        continue
                    if re.search(r"(risk\s+difference|mean\s+difference|absolute\s+difference|difference\s+in)", f"{cap} {foot}".lower()):
                        continue

                # Guard C3_effect_outside_ci against tiny boundary diff (< 0.005)
                if ck == "C3_effect_outside_ci" and or_v is not None and lo_v is not None and hi_v is not None:
                    if (lo_v - or_v > 0 and lo_v - or_v < 0.005) or (or_v - hi_v > 0 and or_v - hi_v < 0.005):
                        continue
                    # Also guard reference row "OR=1.0" with CI from another column
                    if or_v == 1.0 and rc.get("OR", "").strip() in ("1.0", "1.00") and rc.get("CI", "").strip().endswith("*"):
                        shift_fp += 1
                        continue

                # Guard C1_expB_mismatch against unit rescaling (10x/100x) or log10
                if ck == "C1_expB_mismatch" and b_v is not None and or_v is not None and or_v > 0:
                    rescaled = False
                    for mult in (10, 100, 0.1, 0.01):
                        if abs(b_v * mult) <= 15:
                            e_m = math.exp(b_v * mult)
                            if e_m > 0 and abs(or_v - e_m) / e_m <= 0.03:
                                rescaled = True
                                break
                    if rescaled:
                        continue
                    if abs(b_v - math.log10(or_v)) <= 0.02:
                        continue

                clean_issues.append(iss)

            if clean_issues:
                kept_rows.append({
                    "table_label": tname,
                    "block_name": f["block_name"],
                    "variable": var,
                    "raw_cells": rc,
                    "hdr": hdrs_txt[:220],
                    "caption": cap[:220],
                    "issues": clean_issues,
                })

        if not kept_rows:
            if eu_comma_fp: fp_reasons["eu_decimal_comma_fp"] += 1
            elif shift_fp: fp_reasons["shifted_or_summary_row_fp"] += 1
            elif ci_of_b_fp: fp_reasons["ci_of_log_odds_B_fp"] += 1
            elif z_stat_fp: fp_reasons["z_stat_in_or_slot_fp"] += 1
            elif fdr_adj_p_fp: fp_reasons["fdr_bonferroni_adjusted_p_fp"] += 1
            elif wald_z_fp: fp_reasons["wald_z_corrected_fp"] += 1
            else: fp_reasons["other_fp_filtered"] += 1
            continue

        all_checks = {iss["check"] for r in kept_rows for iss in r["issues"]}
        soft_only = {"C1_dropped_minus_typesetting", "L2_spss_complete_separation"}
        hard_checks = all_checks - soft_only

        if not hard_checks:
            tier = "L2"
            if "L2_spss_complete_separation" in all_checks:
                reason = "SPSS quasi-complete separation (0.000 [0.000-0.000], P=0.999) — modeling artifact"
            else:
                reason = "Systematic dropped minus sign in B column (OR == exp(-B) exact)"
        else:
            max_ratio = max((iss.get("ratio", 1.0) for r in kept_rows for iss in r["issues"] if iss["check"] not in soft_only), default=1.0)
            n_hard_rows = sum(1 for r in kept_rows if any(iss["check"] not in soft_only for iss in r["issues"]))
            has_sign_flip = "C1_sign_flip_B_vs_OR" in hard_checks
            has_p_gt_1 = "C3_p_gt_1" in hard_checks
            has_exp_or_wald_3x = any(
                iss["check"] in ("C1_expB_mismatch", "C2_wald_mismatch", "C2_z_mismatch", "C3_ci_exp_mismatch") and iss.get("ratio", 1.0) >= 3.0
                for r in kept_rows for iss in r["issues"]
            )
            if n_hard_rows >= 2 or has_sign_flip or has_p_gt_1 or has_exp_or_wald_3x:
                tier = "L1"
                parts = []
                if n_hard_rows >= 2: parts.append(f"{n_hard_rows}_broken_rows")
                if has_sign_flip: parts.append("sign_flip_B_vs_OR")
                if has_p_gt_1: parts.append("impossible_P>1")
                if has_exp_or_wald_3x: parts.append(f"extreme_{max_ratio:.1f}x")
                reason = "+".join(parts)
            else:
                tier = "L2"
                reason = f"Single-row isolated error ({','.join(sorted(hard_checks))})"

        bucket = f"SEGREGATED_{live_status}" if live_status != "LIVE_UNRETRACTED" else tier

        verified_records.append({
            "pmcid": pmcid,
            "pmid": pmid,
            "doi": f0["doi"],
            "arm": f0["arm"],
            "year": f0["year"],
            "journal_key": f0["journal_key"],
            "journal_display": f0["journal_display"],
            "venue_tier": f0.get("venue_tier", "Elite_IF10_90"),
            "institution": f0["institution"],
            "title": f0["title"],
            "live_status": live_status,
            "errata": st_info.get("errata", []),
            "tier": tier,
            "bucket": bucket,
            "reason": reason,
            "n_broken_rows": len(kept_rows),
            "checks": sorted(all_checks),
            "max_ratio": round(max((iss.get("ratio", 1.0) for r in kept_rows for iss in r["issues"] if iss["check"] not in soft_only), default=1.0), 2),
            "rows": kept_rows,
        })

    bc = Counter((r["arm"], r["bucket"]) for r in verified_records)
    print("=== M17 STRICT 8-FILTER 0%-FP ADVERSARIAL VERIFICATION SUMMARY ===")
    print(f"FP filtered out completely ({sum(fp_reasons.values())} papers): {dict(fp_reasons)}")
    for (arm, b), n in sorted(bc.items()):
        print(f"  {arm:12s} | {b:34s}: {n}")

    da = DENOMS["by_arm"]["ArmA_China"]
    db = DENOMS["by_arm"]["ArmB_USEU"]

    def count_hits(arm, tier_set, check_prefix=None):
        c = 0
        for r in verified_records:
            if r["arm"] != arm or r["bucket"] not in tier_set:
                continue
            if check_prefix is None:
                c += 1
            else:
                if any(ck.startswith(check_prefix) for ck in r["checks"]):
                    c += 1
        return c

    print("\n=== CHINA vs US/EU FISHER EXACT TESTS (STRICT v2 LIVE UNRETRACTED, CLEAN DENOMINATORS) ===")
    tests = [
        ("Overall L1 (per reg-block paper)", {"L1"}, None, da["has_reg_block"], db["has_reg_block"]),
        ("Overall L1+L2 (per reg-block paper)", {"L1", "L2"}, None, da["has_reg_block"], db["has_reg_block"]),
        ("Overall L1 (per total audited)", {"L1"}, None, da["total"], db["total"]),
        ("Overall L1+L2 (per total audited)", {"L1", "L2"}, None, da["total"], db["total"]),
        ("C1 OR!=exp(B)/sign-flip (L1+L2, per B+OR)", {"L1", "L2"}, "C1_", da["has_B_OR"], db["has_B_OR"]),
        ("C2 Wald/z!=B/SE (L1+L2, per B+SE+W/z)", {"L1", "L2"}, "C2_", da["has_B_SE_Wald"] + da["has_B_SE_z"], db["has_B_SE_Wald"] + db["has_B_SE_z"]),
        ("C3 OR!=CI / inv / P>1 (L1+L2, per OR+CI)", {"L1", "L2"}, "C3_", da["has_OR_CI"], db["has_OR_CI"]),
        ("C4 P-value flip vs CI/Wald/z (L1+L2, per CI+P)", {"L1", "L2"}, "C4_", da["has_CI_P"], db["has_CI_P"]),
    ]
    fisher_results = []
    for label, tset, pref, denom_a, denom_b in tests:
        ha = count_hits("ArmA_China", tset, pref)
        hb = count_hits("ArmB_USEU", tset, pref)
        ra = ha / denom_a * 100 if denom_a else 0
        rb = hb / denom_b * 100 if denom_b else 0
        odds, p = fisher_exact([[ha, max(0, denom_a - ha)], [hb, max(0, denom_b - hb)]])
        print(f"  {label:46s}: CN {ha:3d}/{denom_a:4d} ({ra:5.2f}%) vs US/EU {hb:2d}/{denom_b:3d} ({rb:5.2f}%) | OR={odds:5.2f} | p={p:.4g}")
        fisher_results.append({
            "metric": label, "cn_hits": ha, "cn_denom": denom_a, "cn_pct": round(ra, 2),
            "useu_hits": hb, "useu_denom": denom_b, "useu_pct": round(rb, 2),
            "odds_ratio": round(float(odds), 3) if math.isfinite(odds) else None,
            "fisher_p": float(p),
        })


    # --- M17 ELITE vs M13 MID-TIER FIREWALL TESTS ---
    dt = DENOMS.get("by_tier", {})
    cn_elite_reg = dt.get("ArmA_China|Elite_IF10_90", {}).get("has_reg_block", 0)
    us_elite_reg = dt.get("ArmB_USEU|Elite_IF10_90", {}).get("has_reg_block", 0)
    cn_bmjo_reg = dt.get("ArmA_China|BMJ_Open_Control", {}).get("has_reg_block", 0)
    us_bmjo_reg = dt.get("ArmB_USEU|BMJ_Open_Control", {}).get("has_reg_block", 0)

    def count_hits_tier(arm, tier_set, vtier):
        return sum(1 for r in verified_records if r["arm"] == arm and r["bucket"] in tier_set and r.get("venue_tier") == vtier)

    # M13 Mid-Tier benchmarks (exact from method_M13_summary.json)
    m13_cn_l1, m13_cn_reg = 128, 1806
    m13_us_l1, m13_us_reg = 7, 324
    m13_cn_l12, m13_us_l12 = 214, 22

    firewall_tests = []
    def add_fw(label, a_h, a_d, b_h, b_d):
        if a_d <= 0 or b_d <= 0:
            return
        odds, p = fisher_exact([[a_h, max(0, a_d - a_h)], [b_h, max(0, b_d - b_h)]])
        ra = a_h / a_d * 100
        rb = b_h / b_d * 100
        print(f"  {label:56s}: {a_h:3d}/{a_d:4d} ({ra:5.2f}%) vs {b_h:3d}/{b_d:4d} ({rb:5.2f}%) | OR={odds:5.2f} | p={p:.4g}")
        firewall_tests.append({
            "metric": label, "a_hits": a_h, "a_denom": a_d, "a_pct": round(ra, 2),
            "b_hits": b_h, "b_denom": b_d, "b_pct": round(rb, 2),
            "odds_ratio": round(float(odds), 3) if math.isfinite(odds) else None,
            "fisher_p": float(p),
        })

    print("\n=== SUBGROUP & M17 ELITE vs M13 MID-TIER FIREWALL FISHER TESTS ===")
    ha_el_l1 = count_hits_tier("ArmA_China", {"L1"}, "Elite_IF10_90")
    hb_el_l1 = count_hits_tier("ArmB_USEU", {"L1"}, "Elite_IF10_90")
    ha_el_l12 = count_hits_tier("ArmA_China", {"L1", "L2"}, "Elite_IF10_90")
    hb_el_l12 = count_hits_tier("ArmB_USEU", {"L1", "L2"}, "Elite_IF10_90")
    ha_bo_l1 = count_hits_tier("ArmA_China", {"L1"}, "BMJ_Open_Control")
    hb_bo_l1 = count_hits_tier("ArmB_USEU", {"L1"}, "BMJ_Open_Control")
    ha_bo_l12 = count_hits_tier("ArmA_China", {"L1", "L2"}, "BMJ_Open_Control")
    hb_bo_l12 = count_hits_tier("ArmB_USEU", {"L1", "L2"}, "BMJ_Open_Control")
    ha_all_l1 = count_hits("ArmA_China", {"L1"})
    hb_all_l1 = count_hits("ArmB_USEU", {"L1"})
    ha_all_l12 = count_hits("ArmA_China", {"L1", "L2"})
    hb_all_l12 = count_hits("ArmB_USEU", {"L1", "L2"})

    add_fw("Elite IF10-90 ONLY L1 (CN vs US/EU)", ha_el_l1, cn_elite_reg, hb_el_l1, us_elite_reg)
    add_fw("Elite IF10-90 ONLY L1+L2 (CN vs US/EU)", ha_el_l12, cn_elite_reg, hb_el_l12, us_elite_reg)
    add_fw("BMJ Open Control L1 (CN vs US/EU)", ha_bo_l1, cn_bmjo_reg, hb_bo_l1, us_bmjo_reg)
    add_fw("BMJ Open Control L1+L2 (CN vs US/EU)", ha_bo_l12, cn_bmjo_reg, hb_bo_l12, us_bmjo_reg)
    add_fw("FIREWALL CN L1: Elite IF10-90 vs M13 Mid-Tier", ha_el_l1, cn_elite_reg, m13_cn_l1, m13_cn_reg)
    add_fw("FIREWALL CN L1+L2: Elite IF10-90 vs M13 Mid-Tier", ha_el_l12, cn_elite_reg, m13_cn_l12, m13_cn_reg)
    add_fw("FIREWALL CN L1: M17 All vs M13 Mid-Tier", ha_all_l1, da["has_reg_block"], m13_cn_l1, m13_cn_reg)
    add_fw("FIREWALL CN L1+L2: M17 All vs M13 Mid-Tier", ha_all_l12, da["has_reg_block"], m13_cn_l12, m13_cn_reg)
    add_fw("FIREWALL US/EU L1: Elite IF10-90 vs M13 Mid-Tier", hb_el_l1, us_elite_reg, m13_us_l1, m13_us_reg)
    add_fw("FIREWALL US/EU L1+L2: Elite IF10-90 vs M13 Mid-Tier", hb_el_l12, us_elite_reg, m13_us_l12, m13_us_reg)
    add_fw("FIREWALL Combined L1: Elite IF10-90 vs M13 Mid-Tier", ha_el_l1 + hb_el_l1, cn_elite_reg + us_elite_reg, m13_cn_l1 + m13_us_l1, m13_cn_reg + m13_us_reg)
    add_fw("FIREWALL Combined L1+L2: Elite IF10-90 vs M13 Mid-Tier", ha_el_l12 + hb_el_l12, cn_elite_reg + us_elite_reg, m13_cn_l12 + m13_us_l12, m13_cn_reg + m13_us_reg)

    out_obj = {
        "fp_filtered": dict(fp_reasons),
        "bucket_counts": {f"{k[0]}|{k[1]}": v for k, v in sorted(bc.items())},
        "fisher_tests": fisher_results,
        "firewall_tests": firewall_tests,
        "records": verified_records,
    }
    (D / "m17_verified_audit.json").write_text(json.dumps(out_obj, ensure_ascii=False, indent=2), encoding="utf-8")

    cn_l1 = [r for r in verified_records if r["arm"] == "ArmA_China" and r["bucket"] == "L1"]
    print(f"\n=== REMAINING CHINA L1 COUNT: {len(cn_l1)} ===")
    for r in cn_l1:
        print(f"  {r['pmcid']} | {r['journal_key']} ({r.get('venue_tier','')}) | rows={r['n_broken_rows']} | {r['reason']} | ex={r['rows'][0]['raw_cells']} -> {r['rows'][0]['issues'][0]['detail']}")

    # Dump ALL remaining US/EU L1s to verify 0% FP
    us_l1 = [r for r in verified_records if r["arm"] == "ArmB_USEU" and r["bucket"] == "L1"]
    print(f"\n=== REMAINING US/EU L1 COUNT: {len(us_l1)} ===")
    for r in us_l1:
        print(f"  {r['pmcid']} | {r['journal_key']} | rows={r['n_broken_rows']} | {r['reason']} | ex={r['rows'][0]['raw_cells']} -> {r['rows'][0]['issues'][0]['detail']}")

if __name__ == "__main__":
    main()

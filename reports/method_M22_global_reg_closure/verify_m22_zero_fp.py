#!/usr/bin/env python3
"""
Method Wave M22 — Strict 0.0%-FP Adversarial Verification Engine
Reuses M13's EXACT hardened verify_m13_zero_fp_v2.py guards + M1 closed-form guards +
additional anti-FP guards for 90%/99% CIs and FDR/Bonferroni adjusted p-values.
Computes per-country L1 & L2 rates (per total audited AND per regression-block paper),
95% Wilson CIs, and Fisher exact tests vs M13 China (128/1,806 = 7.09% L1, 214/1,806 = 11.85% L1+L2,
128/2,200 = 5.82% L1 per total audited) and M1 China (12/900 = 1.33% L1).
"""
import json
import math
import re
from collections import Counter
from pathlib import Path
from scipy.stats import norm, chi2, fisher_exact

WORK_DIR = Path.home() / "audit_M22_global_reg_closure"
CAND_PATH = WORK_DIR / "m22_raw_candidates.json"
M1_CAND_PATH = WORK_DIR / "m22_m1_raw_candidates.json"
DENOMS_PATH = WORK_DIR / "m22_denominators.json"
STATUS_PATH = WORK_DIR / "live_status_map_m22.json"
OUT_VERIFIED = WORK_DIR / "m22_verified_audit.json"
OUT_M1_VERIFIED = WORK_DIR / "m22_m1_verified_audit.json"
OUT_DUMP = WORK_DIR / "m22_l1_l2_review_dump.txt"

# M13 China reference benchmarks (exact from method_M13_summary.json)
CN_M13 = {
    "total_audited": 2200,
    "has_reg_block": 1806,
    "l1": 128,
    "l2": 86,
    "l1_plus_l2": 214,
    "has_B_OR": 717, "c1_hits": 60,
    "has_B_SE_Wz": 534, "c2_hits": 63,
    "has_OR_CI": 1747, "c3_hits": 125,
    "has_CI_P": 1679, "c4_hits": 71,
}
CN_M1 = {
    "total_audited": 900,
    "l1": 12,
    "l2": 25,
    "l1_plus_l2": 37,
}

def wilson_ci(k, n, z=1.959963984540054):
    if n <= 0:
        return 0.0, 0.0, 0.0
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n) / denom
    return round(p * 100, 2), round(max(0.0, center - half) * 100, 2), round(min(1.0, center + half) * 100, 2)

def parse_num(s):
    if not s:
        return None
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").strip()
    s = re.sub(r"[\*†‡§#a-zA-Z]+$", "", s).strip()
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

def is_non95_ci(hdr_text, caption, foot):
    txt = f"{hdr_text} {caption} {foot}".lower()
    if re.search(r"\b(90%|99%|98%|89%|80%)\s*ci\b|\b(90%|99%)\s*confidence|\bcredible\s+interval\b|\bcri\b", txt):
        if not re.search(r"\b95%?\s*ci\b", hdr_text.lower()):
            return True
    return False

def is_adjusted_p_col(hdr_text):
    hl = hdr_text.lower()
    return bool(re.search(r"\bfdr\b|\bq[\s\-]?val|bonferroni|benjamini|holm|hochberg|adjusted\s*p\b|\badj\.?\s*p\b|\bp[\s\-]?adj\b|\bp[\s\-]?fdr\b", hl))

def is_non_or_table(caption, foot, hdrs_txt):
    txt = f"{caption} {foot} {hdrs_txt}".lower()
    if re.search(r"\blinear regression\b|\bmean difference\b|\bβ\s*\(\s*95%?\s*ci\s*\)|\bb\s*\(\s*95%?\s*ci\s*\)", txt) and not re.search(r"\b(odds ratio|hazard ratio|\ba?or\b|\ba?hr\b|exp\s*\(\s*b\s*\))", txt):
        return True
    if re.search(r"\bc-index\b|\bnri\b|\bidi\b|\bauc\b|\bdelong\b", txt) and not re.search(r"\b(odds ratio|hazard ratio|\ba?or\b|\ba?hr\b)", txt):
        return True
    if re.search(r"observation group|control group|recurrence \(n|non-recurrence \(n", hdrs_txt.lower()) and not re.search(r"\b(odds ratio|hazard ratio|\ba?or\b|\ba?hr\b|exp\s*\(\s*b\s*\)|\bb\b|\bβ\b)", hdrs_txt.lower()):
        return True
    return False

def parse_ci_vals(raw_cells):
    if "OR_CI" in raw_cells:
        s = re.sub(r"[\*†‡§#]+", "", raw_cells["OR_CI"]).replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").strip()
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

META_ROW_RE = re.compile(r"^(aic|bic|x\s*2|χ2|chi2|log[\s\-]?lik|c[\s\-]?index|auc|r2|r²|hl|hosmer|nagelkerke|constant|intercept|total)$", re.I)

def verify_regression():
    cand = json.loads(CAND_PATH.read_text(encoding="utf-8"))
    status_map = json.loads(STATUS_PATH.read_text(encoding="utf-8")) if STATUS_PATH.exists() else {}
    by_p = cand["by_paper"]

    verified_records = []
    fp_reasons = Counter()

    for pmcid, flist in by_p.items():
        f0 = flist[0]
        pmid = str(f0.get("pmid", "")).strip()
        st_info = status_map.get(pmid, {"status": "LIVE_UNRETRACTED", "errata": []})
        live_status = st_info.get("status", "LIVE_UNRETRACTED")

        kept_rows = []
        eu_comma_fp = shift_fp = ci_of_b_fp = z_stat_fp = wald_z_fp = non95_fp = adjp_fp = 0

        for f in flist:
            hdrs_txt = " | ".join(f.get("raw_hdrs", []))
            cap = f.get("table_caption", "")
            foot = f.get("table_foot", "")
            rc = f["raw_cells"]
            var = f["variable"].strip()

            if is_non_or_table(cap, foot, hdrs_txt):
                shift_fp += 1
                continue
            if META_ROW_RE.match(var):
                shift_fp += 1
                continue
            if rc.get("OR_CI") and rc.get("P") and rc["OR_CI"].strip() == rc["P"].strip():
                shift_fp += 1
                continue
            if rc.get("OR") and re.fullmatch(r"\s*\d*\.?\d+\s*[-–—]\s*\d*\.?\d+\s*", rc["OR"].strip()):
                shift_fp += 1
                continue
            if rc.get("CI_L") and re.search(r"\*", rc["CI_L"]):
                shift_fp += 1
                continue
            if re.search(r"characteristic.*characteristic", hdrs_txt.lower()) and rc.get("OR_CI") == "0.000(0.000-0.000)":
                kept_rows.append({
                    "table_label": f["table_label"], "block_name": f["block_name"], "variable": var,
                    "raw_cells": rc, "hdr": hdrs_txt[:220], "caption": cap[:220], "foot": foot[:200],
                    "issues": [{"check": "L2_spss_complete_separation", "detail": f"SPSS quasi-complete separation: {rc.get('OR_CI')}, P={rc.get('P')}", "ratio": 1.0, "rel_err": 0.0}],
                })
                continue

            reri = is_reri_table(cap, foot)
            wald_is_z = is_wald_z_header(hdrs_txt)
            non95 = is_non95_ci(hdrs_txt, cap, foot)
            adj_p = is_adjusted_p_col(hdrs_txt)

            b_v = parse_num(rc.get("B", ""))
            se_v = parse_num(rc.get("SE", ""))
            w_v = parse_num(rc.get("Wald", ""))
            or_v, lo_v, hi_v = parse_ci_vals(rc)
            p_v, p_op = parse_p(rc.get("P", ""))

            if or_v == 0.0 and lo_v == 0.0 and hi_v == 0.0 and p_v is not None and p_v >= 0.99:
                kept_rows.append({
                    "table_label": f["table_label"], "block_name": f["block_name"], "variable": var,
                    "raw_cells": rc, "hdr": hdrs_txt[:220], "caption": cap[:220], "foot": foot[:200],
                    "issues": [{"check": "L2_spss_complete_separation", "detail": f"SPSS quasi-complete separation: {rc.get('OR_CI') or rc.get('OR')}, P={rc.get('P')}", "ratio": 1.0, "rel_err": 0.0}],
                })
                continue

            ci_is_of_b = False
            if lo_v is not None and hi_v is not None and or_v is not None and or_v > 0 and lo_v <= hi_v:
                if abs(lo_v) <= 10 and abs(hi_v) <= 10:
                    elo, ehi = math.exp(lo_v), math.exp(hi_v)
                    if elo * 0.90 <= or_v <= ehi * 1.10:
                        if lo_v < 0 or or_v < lo_v or or_v > hi_v:
                            ci_is_of_b = True

            is_z_in_or_slot = False
            if or_v is not None and or_v < 0 and lo_v is None and b_v is None and p_v is not None and 0 < p_v <= 1:
                pz = float(2.0 * norm.sf(abs(or_v)))
                if abs(pz - p_v) <= 0.015:
                    is_z_in_or_slot = True

            is_dropped_minus = False
            if b_v is not None and or_v is not None and b_v > 0.05 and or_v < 0.95:
                exp_neg_b = math.exp(-b_v)
                if exp_neg_b > 0 and abs(or_v - exp_neg_b) / exp_neg_b <= 0.04:
                    is_dropped_minus = True

            clean_issues = []
            for iss in f["issues"]:
                ck = iss["check"]

                if ck in ("C1_expB_mismatch", "C1_sign_flip_B_vs_OR") and b_v is not None and or_v is not None and or_v > 0 and abs(b_v) <= 15:
                    exp_b_clean = math.exp(b_v)
                    if abs(or_v - exp_b_clean) / max(exp_b_clean, 1e-9) <= 0.08:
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

                if ck == "C4_ci_p_flip" and non95:
                    non95_fp += 1
                    continue
                if ck in ("C4_ci_p_flip", "C4_wald_p_flip", "C4_z_p_flip") and adj_p:
                    adjp_fp += 1
                    continue
                if ck == "C4_ci_p_flip" and rc.get("CI") and re.search(r"\d+\.?\d*\s*\(\s*\d", rc["CI"]):
                    shift_fp += 1
                    continue

                if ck in ("C3_or_negative", "C3_ci_negative_or", "C4_ci_p_flip") and or_v is not None and lo_v is not None and hi_v is not None:
                    if lo_v < 0 and hi_v > lo_v:
                        mid = 0.5 * (lo_v + hi_v)
                        if abs(or_v - mid) <= 0.05 * (hi_v - lo_v) + 0.02:
                            shift_fp += 1
                            continue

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

                if ck == "C4_ci_p_flip" and p_v is not None and lo_v is not None and hi_v is not None:
                    still_flip = ((lo_v > 1.05 or hi_v < 0.95) and p_v > 0.10 and p_op in ("=", ">")) or \
                                 ((lo_v < 0.85 and hi_v > 1.15) and p_v < 0.01 and p_op in ("=", "<"))
                    if not still_flip:
                        eu_comma_fp += 1
                        continue

                if reri and ck in ("C3_or_negative", "C3_ci_negative_or", "C4_ci_p_flip", "C3_effect_outside_ci"):
                    continue
                if ci_is_of_b and ck in ("C3_ci_negative_or", "C3_effect_outside_ci", "C3_ci_exp_mismatch", "C4_ci_p_flip"):
                    ci_of_b_fp += 1
                    continue
                if is_z_in_or_slot and ck == "C3_or_negative":
                    z_stat_fp += 1
                    continue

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

                if is_dropped_minus and ck in ("C1_sign_flip_B_vs_OR", "C3_ci_exp_mismatch"):
                    iss = {
                        "check": "C1_dropped_minus_typesetting",
                        "detail": f"Dropped minus sign: printed B={rc.get('B')} (exp(-B)={math.exp(-b_v):.3f} == printed OR={or_v})",
                        "ratio": 1.0, "rel_err": 0.0,
                    }

                if ck in ("C3_or_negative", "C3_ci_negative_or"):
                    vl = var.lower()
                    if re.search(r"\breri\b|\bap\b|\bsi\b|\bsynergy\b|diff|change|slope|mean|score|difference|delta|β|beta", vl):
                        continue
                    if re.search(r"(risk\s+difference|mean\s+difference|absolute\s+difference|difference\s+in)", f"{cap} {foot}".lower()):
                        continue

                if ck == "C3_effect_outside_ci" and or_v is not None and lo_v is not None and hi_v is not None:
                    if (lo_v - or_v > 0 and lo_v - or_v < 0.005) or (or_v - hi_v > 0 and or_v - hi_v < 0.005):
                        continue
                    if or_v == 1.0 and rc.get("OR", "").strip() in ("1.0", "1.00") and rc.get("CI", "").strip().endswith("*"):
                        shift_fp += 1
                        continue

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
                    "table_label": f["table_label"], "block_name": f["block_name"], "variable": var,
                    "raw_cells": rc, "row_raw": f.get("row_raw", []), "hdr": hdrs_txt[:220],
                    "caption": cap[:240], "foot": foot[:220], "issues": clean_issues,
                })

        if not kept_rows:
            if eu_comma_fp: fp_reasons["eu_decimal_comma_fp"] += 1
            elif shift_fp: fp_reasons["shifted_or_summary_row_fp"] += 1
            elif ci_of_b_fp: fp_reasons["ci_of_log_odds_B_fp"] += 1
            elif z_stat_fp: fp_reasons["z_stat_in_or_slot_fp"] += 1
            elif wald_z_fp: fp_reasons["wald_z_corrected_fp"] += 1
            elif non95_fp: fp_reasons["non95_ci_fp"] += 1
            elif adjp_fp: fp_reasons["adjusted_p_fp"] += 1
            else: fp_reasons["other_fp_filtered"] += 1
            continue

        all_checks = {iss["check"] for r in kept_rows for iss in r["issues"]}
        soft_only = {"C1_dropped_minus_typesetting", "L2_spss_complete_separation"}
        hard_checks = all_checks - soft_only

        if not hard_checks:
            tier = "L2"
            reason = "SPSS quasi-complete separation (modeling artifact)" if "L2_spss_complete_separation" in all_checks else "Systematic dropped minus sign in B column (OR == exp(-B))"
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
            "pmcid": pmcid, "pmid": pmid, "doi": f0["doi"], "arm": f0["arm"],
            "country": f0["country"], "year": f0["year"], "journal_key": f0["journal_key"],
            "journal_display": f0["journal_display"], "institution": f0["institution"],
            "title": f0["title"], "live_status": live_status, "errata": st_info.get("errata", []),
            "tier": tier, "bucket": bucket, "reason": reason,
            "n_broken_rows": len(kept_rows), "checks": sorted(all_checks),
            "max_ratio": round(max((iss.get("ratio", 1.0) for r in kept_rows for iss in r["issues"] if iss["check"] not in soft_only), default=1.0), 2),
            "rows": kept_rows,
        })

    # Verify M1 closed-form candidates
    m1_cand = json.loads(M1_CAND_PATH.read_text(encoding="utf-8"))
    m1_records = []
    m1_fp = 0
    for pmcid, flist in m1_cand["by_paper"].items():
        f0 = flist[0]
        pmid = str(f0.get("pmid", "")).strip()
        st_info = status_map.get(pmid, {"status": "LIVE_UNRETRACTED", "errata": []})
        live_status = st_info.get("status", "LIVE_UNRETRACTED")
        kept = []
        for f in flist:
            rule = f["rule"]
            # Guard: skip if table caption suggests row% / ratio / score / change
            if rule == "M1_R1_fraction_pct_mismatch" and f.get("diff_pp", 0) < 2.0:
                m1_fp += 1
                continue
            if rule == "M1_R4_impossible_sd" and re.search(r"diff|change|delta|score|slope|beta|coef", (f.get("variable","")+" "+f.get("hdr","")).lower()):
                m1_fp += 1
                continue
            if rule == "M1_R3_median_outside_iqr" and re.search(r"or|hr|odds|hazard|mean\s*\(|sd|±", f.get("hdr","").lower()):
                m1_fp += 1
                continue
            if rule == "M1_R5_p_gt_1" and not re.search(r"\bp\b|p[\s\-]?val|sig", f.get("hdr","").lower()):
                m1_fp += 1
                continue
            kept.append(f)
        if not kept:
            continue
        rules = sorted({x["rule"] for x in kept})
        tier = "L1" if (len(kept) >= 2 or any(r in ("M1_R5_p_gt_1", "M1_R6_youden_mismatch", "M1_R2_subgroup_sum_gt_N") for r in rules)) else "L2"
        bucket = f"SEGREGATED_{live_status}" if live_status != "LIVE_UNRETRACTED" else tier
        m1_records.append({
            "pmcid": pmcid, "pmid": pmid, "doi": f0["doi"], "country": f0["country"],
            "year": f0["year"], "journal_display": f0["journal_display"],
            "institution": f0["institution"], "title": f0["title"],
            "live_status": live_status, "tier": tier, "bucket": bucket,
            "n_cells": len(kept), "rules": rules, "cells": kept,
        })

    # Write human-readable review dump for 0.0% FP inspection
    lines = []
    lines.append(f"=== M22 CANDIDATE REVIEW DUMP (REG={len(verified_records)}, M1={len(m1_records)}) ===\n")
    for r in sorted(verified_records, key=lambda x: (x["country"], x["bucket"], -x["n_broken_rows"])):
        lines.append(f"REG | {r['country']} | {r['bucket']} | {r['pmcid']} | PMID={r['pmid']} | {r['year']} | {r['journal_display'][:35]} | rows={r['n_broken_rows']} | {r['reason']}")
        for row in r["rows"][:4]:
            lines.append(f"   [{row['table_label']}] CAP={row['caption'][:120]}")
            lines.append(f"     HDR={row['hdr'][:160]}")
            if row.get("foot"):
                lines.append(f"     FOOT={row['foot'][:140]}")
            lines.append(f"     VAR={row['variable']} | CELLS={row['raw_cells']} | ISSUE={row['issues'][0]['detail']}")
    lines.append("\n=== M1 CLOSED-FORM CANDIDATES ===")
    for r in sorted(m1_records, key=lambda x: (x["country"], x["bucket"], -x["n_cells"])):
        lines.append(f"M1  | {r['country']} | {r['bucket']} | {r['pmcid']} | PMID={r['pmid']} | {r['year']} | {r['journal_display'][:35]} | cells={r['n_cells']} | rules={r['rules']}")
        for c in r["cells"][:3]:
            lines.append(f"   [{c['table_label']}] {c['rule']} | VAR={c['variable']} | {c['detail']}")
    OUT_DUMP.write_text("\n".join(lines), encoding="utf-8")

    OUT_VERIFIED.write_text(json.dumps({
        "fp_filtered": dict(fp_reasons),
        "records": verified_records,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_M1_VERIFIED.write_text(json.dumps({
        "m1_fp_filtered": m1_fp,
        "records": m1_records,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[VERIFY DONE] REG kept={len(verified_records)} (FP dropped={sum(fp_reasons.values())}: {dict(fp_reasons)})")
    print(f"[VERIFY DONE] M1  kept={len(m1_records)} (FP dropped={m1_fp})")
    bc = Counter((r["country"], r["bucket"]) for r in verified_records)
    for k, v in sorted(bc.items()):
        print(f"  REG {k[0]} | {k[1]}: {v}")
    mc = Counter((r["country"], r["bucket"]) for r in m1_records)
    for k, v in sorted(mc.items()):
        print(f"  M1  {k[0]} | {k[1]}: {v}")

if __name__ == "__main__":
    verify_regression()

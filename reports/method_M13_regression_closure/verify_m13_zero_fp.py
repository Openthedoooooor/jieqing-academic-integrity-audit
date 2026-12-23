#!/usr/bin/env python3
"""
Method Wave M13 — Rigorous 0%-FP Adversarial Verification & Classification Engine
Audits EVERY one of the 288 flagged candidate papers against raw XML table structure,
headers, captions, footnotes, mathematical invariants, and live PubMed status.

Eliminates ALL known parser/formatting FPs:
  1. 'Wald Z' / 'Wald z' column treated as z = B/SE (NOT chi2 = (B/SE)^2)
  2. Additive interaction tables (RERI, AP, S) where null is 0 (NOT 1)
  3. Non-OR/HR linear/mean-difference/regression-beta rows
  4. Dropped minus-sign typesetting artifacts (OR == exp(-B) exactly -> L2, NOT L1)
  5. Comma/decimal & column-shift P>1 artifacts (must verify raw header is P/p-value)
  6. Segregates RETRACTED and HAS_ERRATUM_OR_UPDATE papers strictly!

Outputs:
  - m13_verified_audit.json  (all classified L1 / L2 / FP / segregated records)
  - m13_l1_review_dump.txt   (human-auditable dump of EVERY L1 paper!)
"""
import json
import math
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from scipy.stats import norm, chi2, fisher_exact

D = Path(r"d:\coding\论文审查\reports\method_M13_regression_closure")
CAND = json.loads((D / "m13_raw_candidates.json").read_text(encoding="utf-8"))
DENOMS = json.loads((D / "m13_denominators.json").read_text(encoding="utf-8"))
STATUS = json.loads((D / "live_status_map_m13.json").read_text(encoding="utf-8"))
DUMP_TXT = (D / "m13_raw_table_dump.txt").read_text(encoding="utf-8")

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
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").replace(",", "").strip()
    s = re.sub(r"[\*†‡§#]+$", "", s).strip()
    try:
        return float(s)
    except Exception:
        return None

def parse_p(s):
    if not s:
        return None, ""
    s = s.replace("\u2212", "-").replace(",", "").strip()
    s = re.sub(r"[\*†‡§#]+$", "", s).strip()
    if s.startswith("<") or s.startswith("≤"):
        return parse_num(s[1:]), "<"
    if s.startswith(">") or s.startswith("≥"):
        return parse_num(s[1:]), ">"
    v = parse_num(s)
    return (v, "=") if v is not None else (None, "")

def is_wald_z_header(hdr_text):
    hl = hdr_text.lower()
    # Explicitly catch "Wald Z", "Wald-Z", "Wald z", "Wald (Z)", "Z-value", "Z score"
    return bool(re.search(r"wald\s*[\(\-\s]*z\b|wald\s*test\s*z|\bz[\s\-]?(value|stat|score)\b", hl))

def is_reri_table(caption, foot):
    txt = f"{caption} {foot}".lower()
    return bool(re.search(r"\breri\b|relative excess risk|attributable proportion|synergy index|additive interaction|interaction effect", txt))

def is_non_or_table(caption, foot, hdrs_txt):
    txt = f"{caption} {foot} {hdrs_txt}".lower()
    # Linear regression / difference / AUC / slope tables mistakenly parsed
    if re.search(r"\blinear regression\b|\bmean difference\b|\bβ\s*\(\s*95%?\s*ci\s*\)|\bb\s*\(\s*95%?\s*ci\s*\)", txt) and not re.search(r"\b(odds ratio|hazard ratio|\ba?or\b|\ba?hr\b|exp\s*\(\s*b\s*\))", txt):
        return True
    if re.search(r"\bc-index\b|\bnri\b|\bidi\b|\bauc\b|\bdelong\b", txt) and not re.search(r"\b(odds ratio|hazard ratio|\ba?or\b|\ba?hr\b)", txt):
        return True
    return False

def is_valid_or_ci(raw_cells):
    # Ensure CI really comes from an OR/HR column, not negative regression beta
    if "OR_CI" in raw_cells:
        return True
    if "OR" in raw_cells and ("CI" in raw_cells or ("CI_L" in raw_cells and "CI_H" in raw_cells)):
        return True
    return False

def parse_ci_vals(raw_cells):
    if "OR_CI" in raw_cells:
        s = re.sub(r"[\*†‡§#]+", "", raw_cells["OR_CI"]).replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").strip()
        m = re.match(r"^\s*([+-]?\d*\.?\d+)\s*[\(\[]\s*([+-]?\d*\.?\d+)\s*(?:[-–—,~]|to)\s*([+-]?\d*\.?\d+)\s*[\)\]]", s)
        if m:
            return float(m.group(1)), float(m.group(2)), float(m.group(3))
    or_v = parse_num(raw_cells.get("OR", ""))
    lo_v, hi_v = None, None
    if "CI" in raw_cells:
        s = re.sub(r"[\*†‡§#]+", "", raw_cells["CI"]).replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").strip()
        m = re.match(r"^\s*[\(\[]?\s*([+-]?\d*\.?\d+)\s*(?:[-–—,~]|to)\s*([+-]?\d*\.?\d+)\s*[\)\]]?\s*$", s)
        if m:
            lo_v, hi_v = float(m.group(1)), float(m.group(2))
    elif "CI_L" in raw_cells and "CI_H" in raw_cells:
        lo_v = parse_num(raw_cells.get("CI_L", ""))
        hi_v = parse_num(raw_cells.get("CI_H", ""))
    return or_v, lo_v, hi_v

def main():
    by_p = CAND["by_paper"]
    verified_records = []
    fp_reasons = Counter()

    for pmcid, flist in by_p.items():
        f0 = flist[0]
        pmid = str(f0.get("pmid", "")).strip()
        st_info = STATUS.get(pmid, {"status": "LIVE_UNRETRACTED", "errata": []})
        live_status = st_info.get("status", "LIVE_UNRETRACTED")

        # Re-evaluate every single row issue adversarially
        kept_rows = []
        dropped_minus_rows = 0
        wald_z_corrected = 0
        reri_skipped = 0

        for f in flist:
            tname = f["table_label"]
            tmeta = raw_meta.get(pmcid, {}).get(tname, {"caption": "", "foot": "", "hdrs": []})
            hdrs_txt = " | ".join(tmeta["hdrs"])
            cap = tmeta["caption"]
            foot = tmeta["foot"]
            rc = f["raw_cells"]

            # Skip clearly non-OR/HR tables
            if is_non_or_table(cap, foot, hdrs_txt):
                continue

            reri = is_reri_table(cap, foot)
            wald_is_z = is_wald_z_header(hdrs_txt)

            # Check if C1 sign flip is simply dropped minus sign: OR == exp(-B) within 4%
            b_v = parse_num(rc.get("B", ""))
            se_v = parse_num(rc.get("SE", ""))
            w_v = parse_num(rc.get("Wald", ""))
            z_v = parse_num(rc.get("z", ""))
            or_v, lo_v, hi_v = parse_ci_vals(rc)
            p_v, p_op = parse_p(rc.get("P", ""))

            # Detect dropped minus sign
            is_dropped_minus = False
            if b_v is not None and or_v is not None and b_v > 0.05 and or_v < 0.95:
                exp_neg_b = math.exp(-b_v)
                if exp_neg_b > 0 and abs(or_v - exp_neg_b) / exp_neg_b <= 0.04:
                    is_dropped_minus = True

            # Also check if header says "OR" vs "β" in a malformed single-block row
            # Re-verify each issue
            clean_issues = []
            for iss in f["issues"]:
                ck = iss["check"]

                # RERI / additive interaction filter
                if reri and ck in ("C3_or_negative", "C3_ci_negative_or", "C4_ci_p_flip", "C3_effect_outside_ci"):
                    reri_skipped += 1
                    continue

                # Wald Z vs Wald chi-square re-check!
                if ck in ("C2_wald_mismatch", "C4_wald_p_flip") and wald_is_z and b_v is not None and se_v is not None and se_v > 0 and w_v is not None:
                    z_calc = b_v / se_v
                    if ck == "C2_wald_mismatch":
                        rel_z = abs(abs(w_v) - abs(z_calc)) / max(abs(z_calc), 1e-9)
                        if rel_z <= 0.25:
                            wald_z_corrected += 1
                            continue
                        # Otherwise it's STILL a genuine z-mismatch!
                        iss = {
                            "check": "C2_z_mismatch",
                            "detail": f"[Wald-Z hdr] B={rc.get('B')}, SE={rc.get('SE')} => B/SE={z_calc:.2f} vs printed Z={rc.get('Wald')} (rel_err={rel_z*100:.1f}%)",
                            "ratio": round(max(abs(w_v)/max(abs(z_calc),1e-9), abs(z_calc)/max(abs(w_v),1e-9)), 3),
                            "rel_err": round(rel_z, 3),
                        }
                    elif ck == "C4_wald_p_flip" and p_v is not None:
                        p_calc_z = float(2.0 * norm.sf(abs(w_v)))
                        # Check if exact normal p matches printed P
                        if not ((p_calc_z < 0.01 and p_v > 0.05 and p_op in ("=", ">") and p_v/max(p_calc_z,1e-12) > 5) or
                                (p_calc_z > 0.05 and p_v < 0.01 and p_op in ("=", "<") and p_calc_z/max(p_v,1e-12) > 5)):
                            wald_z_corrected += 1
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

                # Guard C3_p_gt_1 against obvious shifted headers or 'P' meaning something else
                if ck == "C3_p_gt_1":
                    p_raw = rc.get("P", "").strip()
                    # Check if comma-separated integer like "9,521" (clearly OCR/typo of 0.521!) or decimal like "1.23" or "2.56"
                    # Still an impossible printed P > 1.000! Keep if raw header confirms P column
                    if not re.search(r"\bp\b|p[\s\-]?val|sig\.?|pr\s*\(", hdrs_txt.lower()):
                        continue
                    # Skip common missing-leading-zero typo where text is literally integer >100 like "123"?? No, 9,521 IS literally printed P=9,521 in Table 5!
                    # Keep it and note raw value!

                # Guard C3_or_negative / C3_ci_negative_or: skip if row variable indicates interaction/diff/slope/change/beta
                if ck in ("C3_or_negative", "C3_ci_negative_or"):
                    vl = f["variable"].lower()
                    if re.search(r"\breri\b|\bap\b|\bsi\b|\bsynergy\b|diff|change|slope|mean|score|difference|delta|β|beta", vl):
                        continue
                    # Also check if hdrs_txt actually mentions β or MD or difference alongside OR
                    if re.search(r"\b(diff|md|smd|wmd|beta|β)\s*\(?\s*95%?\s*ci", hdrs_txt.lower()) and not re.search(r"\b(or|hr|aor|ahr)\s*\(?\s*95%?\s*ci", hdrs_txt.lower()):
                        continue
                    # In Table footnotes, skip if "risk difference" or "percentage change" or "log-OR"
                    if re.search(r"(risk\s+difference|mean\s+difference|absolute\s+difference|difference\s+in)", f"{cap} {foot}".lower()):
                        continue

                # Guard C3_effect_outside_ci against exact-boundary / typo with comma-as-decimal in EU papers
                if ck == "C3_effect_outside_ci" and or_v is not None and lo_v is not None and hi_v is not None:
                    # Skip if rounding diff is tiny (< 0.005)
                    if (lo_v - or_v > 0 and lo_v - or_v < 0.005) or (or_v - hi_v > 0 and or_v - hi_v < 0.005):
                        continue

                # Guard C1_expB_mismatch against missing footnote / rescaling (e.g., B is per-unit while OR is per-10-unit or per-SD)
                if ck == "C1_expB_mismatch" and b_v is not None and or_v is not None and or_v > 0:
                    exp_b = math.exp(b_v)
                    # Check if exp(10*B) or exp(100*B) or exp(B/10) or exp(B/100) matches OR (common unit rescaling!)
                    rescaled = False
                    for mult in (10, 100, 0.1, 0.01):
                        if abs(b_v * mult) <= 15:
                            e_m = math.exp(b_v * mult)
                            if e_m > 0 and abs(or_v - e_m) / e_m <= 0.03:
                                rescaled = True
                                break
                    if rescaled:
                        continue
                    # Also check if printed B is actually exp(B) or log10(OR)
                    if abs(or_v) > 0 and abs(b_v - math.log10(or_v)) <= 0.02:
                        continue

                clean_issues.append(iss)

            if clean_issues:
                kept_rows.append({
                    "table_label": tname,
                    "block_name": f["block_name"],
                    "variable": f["variable"],
                    "raw_cells": rc,
                    "hdr": hdrs_txt[:220],
                    "caption": cap[:220],
                    "issues": clean_issues,
                })

        if not kept_rows:
            if wald_z_corrected > 0:
                fp_reasons["wald_z_corrected_fp"] += 1
            elif reri_skipped > 0:
                fp_reasons["reri_interaction_fp"] += 1
            else:
                fp_reasons["other_fp_filtered"] += 1
            continue

        # Classify severity: L1 vs L2
        all_checks = {iss["check"] for r in kept_rows for iss in r["issues"]}
        hard_checks = all_checks - {"C1_dropped_minus_typesetting"}

        if not hard_checks:
            # Only dropped minus signs -> L2 typesetting artifact
            tier = "L2"
            reason = "Systematic dropped minus sign in B column (OR == exp(-B) exact)"
        else:
            max_ratio = max((iss.get("ratio", 1.0) for r in kept_rows for iss in r["issues"] if iss["check"] != "C1_dropped_minus_typesetting"), default=1.0)
            n_hard_rows = sum(1 for r in kept_rows if any(iss["check"] != "C1_dropped_minus_typesetting" for iss in r["issues"]))
            has_sign_flip = "C1_sign_flip_B_vs_OR" in hard_checks
            has_p_gt_1 = "C3_p_gt_1" in hard_checks
            has_outside_or_inv = bool(hard_checks & {"C3_effect_outside_ci", "C3_ci_inverted", "C3_or_negative", "C3_ci_negative_or"})
            has_exp_or_wald_3x = any(
                iss["check"] in ("C1_expB_mismatch", "C2_wald_mismatch", "C2_z_mismatch", "C3_ci_exp_mismatch") and iss.get("ratio", 1.0) >= 3.0
                for r in kept_rows for iss in r["issues"]
            )
            # Strict L1 rule per M13 brief:
            # >=2 hard broken rows OR sign-inverted B vs OR OR impossible P>1.0 OR extreme >=3x exp(B)/Wald/CI contradiction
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

        # Segregate retracted / erratum
        if live_status != "LIVE_UNRETRACTED":
            bucket = f"SEGREGATED_{live_status}"
        else:
            bucket = tier

        verified_records.append({
            "pmcid": pmcid,
            "pmid": pmid,
            "doi": f0["doi"],
            "arm": f0["arm"],
            "year": f0["year"],
            "journal_key": f0["journal_key"],
            "journal_display": f0["journal_display"],
            "institution": f0["institution"],
            "title": f0["title"],
            "live_status": live_status,
            "errata": st_info.get("errata", []),
            "tier": tier,
            "bucket": bucket,
            "reason": reason,
            "n_broken_rows": len(kept_rows),
            "checks": sorted(all_checks),
            "max_ratio": round(max((iss.get("ratio", 1.0) for r in kept_rows for iss in r["issues"]), default=1.0), 2),
            "rows": kept_rows,
        })

    # Summary stats
    bc = Counter((r["arm"], r["bucket"]) for r in verified_records)
    print("=== ADVERSARIAL VERIFICATION SUMMARY (0%-FP GATE) ===")
    print(f"FP filtered out completely: {dict(fp_reasons)}")
    for (arm, b), n in sorted(bc.items()):
        print(f"  {arm:12s} | {b:34s}: {n}")

    # Check-specific Fisher's exact tests (Arm A China vs Arm B US/EU) on CLEAN testable denominators!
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

    print("\n=== CHINA vs US/EU FISHER EXACT TESTS (UNRETRACTED LIVE, EXACT TESTABLE DENOMINATORS) ===")
    tests = [
        ("Overall L1 (per reg-block paper)", {"L1"}, None, da["has_reg_block"], db["has_reg_block"]),
        ("Overall L1+L2 (per reg-block paper)", {"L1", "L2"}, None, da["has_reg_block"], db["has_reg_block"]),
        ("Overall L1 (per total audited)", {"L1"}, None, da["total"], db["total"]),
        ("Overall L1+L2 (per total audited)", {"L1", "L2"}, None, da["total"], db["total"]),
        ("C1 OR!=exp(B) / sign-flip (L1+L2, per B+OR)", {"L1", "L2"}, "C1_", da["has_B_OR"], db["has_B_OR"]),
        ("C2 Wald/z != B/SE (L1+L2, per B+SE+W/z)", {"L1", "L2"}, "C2_", da["has_B_SE_Wald"] + da["has_B_SE_z"], db["has_B_SE_Wald"] + db["has_B_SE_z"]),
        ("C3 OR outside CI / inv / P>1 (L1+L2, per OR+CI)", {"L1", "L2"}, "C3_", da["has_OR_CI"], db["has_OR_CI"]),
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

    # Save verified JSON
    out_obj = {
        "fp_filtered": dict(fp_reasons),
        "bucket_counts": {f"{k[0]}|{k[1]}": v for k, v in sorted(bc.items())},
        "fisher_tests": fisher_results,
        "records": verified_records,
    }
    (D / "m13_verified_audit.json").write_text(json.dumps(out_obj, ensure_ascii=False, indent=2), encoding="utf-8")

    # Dump ALL L1 papers for final human-eye audit!
    l1_lines = []
    l1s = [r for r in verified_records if r["tier"] == "L1"]
    l1s.sort(key=lambda x: (x["arm"], x["bucket"] != "L1", -x["n_broken_rows"], -x["max_ratio"]))
    l1_lines.append(f"TOTAL L1 (incl segregated): {len(l1s)}\n")
    for r in l1s:
        l1_lines.append(f"[{r['bucket']}] {r['arm']} | {r['pmcid']} | PMID={r['pmid']} | {r['year']} | {r['journal_key']} | {r['institution']} | rows={r['n_broken_rows']} | {r['reason']}")
        for row in r["rows"][:4]:
            l1_lines.append(f"   ({row['table_label']}) {row['variable'][:40]} | {row['raw_cells']} | hdr={row['hdr'][:90]}")
            for iss in row["issues"]:
                l1_lines.append(f"      -> {iss['check']}: {iss['detail']}")
        l1_lines.append("")
    (D / "m13_l1_review_dump.txt").write_text("\n".join(l1_lines), encoding="utf-8")
    print(f"\nSaved m13_verified_audit.json & m13_l1_review_dump.txt ({len(l1s)} L1 papers)")

if __name__ == "__main__":
    main()

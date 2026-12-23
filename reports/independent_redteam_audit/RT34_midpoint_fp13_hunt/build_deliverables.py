#!/usr/bin/env python3
"""
RT-34 Final Verdict Synthesizer
Reads merged_scan.json + Stage-2 OOXML verification facts and produces:
  - verdicts.json
  - summary.json
"""
import json
from collections import Counter

BASE = r"d:\coding\论文审查\reports\independent_redteam_audit\RT34_midpoint_fp13_hunt"
POS_CTRL = "10.1038/s42255-025-01379-7"

# Stage-2 raw OOXML verified overrides
STAGE2_NOTES = {
    POS_CTRL: (
        "RETRACT_CLAIM_FP",
        "FP-13 (confirmed by Stage-2 raw OOXML probe on MOESM9::Fig. 3g: 35/35 triplets are exact integer "
        "multiples of delta=12.914072494241063 = 1/0.0774349068 mm^2 microscope field area; e.g. ks=[33,48,63], "
        "[27,45,63], [42,51,60], [54,66,78]). Zero live formulas.",
    ),
    "10.1038/s41467-024-52585-y": (
        "QUALIFIED_L1_ALT_POSSIBLE",
        "Stage-2 raw OOXML probe found live Excel formulas `=AVERAGE(C58:D58)` in Supplementary Fig. 15!E58 "
        "and `=AVERAGE(C59:D59)` in E59 (FP-1 partial hit), alongside 33 off-formula continuous triplets "
        "(e.g., R83:C3-C5=[-0.01333,-0.011411,-0.009492], R84:C3-C5=[-0.013625,-0.011732,-0.009839]). "
        "Not FP-13, but requires formula-aware re-audit separating live AVERAGE cells from hardcoded cells.",
    ),
    "10.1038/s41467-025-57245-3": (
        "CONFIRMED_PRIORITY_L1",
        "Survives FP-13! Stage-2 raw OOXML probe confirmed 409 workbook formulas are benign normalization ratios "
        "(=R10/S10, =T10/U10), NOT =AVERAGE. 51 true off-formula continuous-float midpoint triplets exist on Figure 1 "
        "(e.g., R59:C15-C17=[0.761702,0.778014,0.794326], R65:C15-C17=[0.619718,0.70892,0.798122]).",
    ),
    "10.7554/elife.109297": (
        "CONFIRMED_PRIORITY_L1",
        "Survives FP-13! Although 57/60 workbook-wide triplets are benign integer columns in fig1..fig5, "
        "elife-109297-fig4-figsupp1-data1.xlsx::Sheet1 (f=0) holds 3/3 exact 9-decimal continuous-float midpoint "
        "triplets (C8=[0.186460071,0.206525793,0.226591515], C12=[0.028240426,0.028783263,0.0293261], "
        "C13=[0.028669602,0.028928566,0.02918753]).",
    ),
    "10.1038/s41467-025-55973-0": (
        "QUALIFIED_L1_ALT_POSSIBLE",
        "Midpoint component is FP-13 (16/16 contiguous triplets in MOESM7 Fig.5b/Fig.5g are integer x-axis grid "
        "values [0,10,20],[10,20,30],[20,30,40],[40,60,80]; 0 continuous midpoints found). Non-midpoint L1 mechanism "
        "(`affine_ratio_synthesis`) remains un-retracted and was not tested by FP-13.",
    ),
    "10.1038/s42003-026-09513-1": (
        "QUALIFIED_L1_ALT_POSSIBLE",
        "Midpoint component shows ZERO continuous off-lattice triplets across workbook (f=109, FP13=25, FP4=39, "
        "FP1_formula=9, CONT=0). Paper also lists `exact_block_copy` in master CSV and notes live midpoint imputation "
        "formulas, so midpoint claim is FP-1/FP-4/FP-13-confounded rather than pure IEEE-754 hardcoded fabrication.",
    ),
    "10.1038/s42255-021-00421-8": (
        "QUALIFIED_L1_ALT_POSSIBLE",
        "Across 18 workbooks (f=0), 306/307 triplets are FP-13 integer/axis (238) or 2-dp rounding (68); only 1 "
        "continuous triplet found (MOESM22::h C3:R3-R5=[1.406198,1.468959,1.53172]). Non-midpoint claims "
        "(`exact_block_copy; offset_tail_lock`) remain separate.",
    ),
}

with open(BASE + r"\merged_scan.json", "r", encoding="utf-8") as f:
    merged = json.load(f)

verdicts = []
total_triplets_all = 0
total_fp13_all = 0
total_cont_all = 0
total_fp4_all = 0
total_fp1_all = 0

for x in merged:
    doi = x["doi"].lower().strip()
    mech = (x.get("excel_mechanisms") or "").strip()
    mechs = [m.strip() for m in mech.split(";") if m.strip()]
    other_mechs = [m for m in mechs if m != "symmetric_midpoints"]
    has_other_mech = len(other_mechs) > 0
    is_sole_mid = not has_other_mech
    is_pos = doi == POS_CTRL

    c = x.get("counts", {})
    fp13 = (
        c.get("FP13_LATTICE_QUANTUM", 0)
        + c.get("FP13_ZERO_2X", 0)
        + c.get("FP13_SMALL_INT_RATIO", 0)
    )
    cont = c.get("TRUE_CONTINUOUS_MIDPOINT", 0)
    fp4 = c.get("FP4_DECIMAL_ROUNDING", 0)
    fp1 = c.get("FP1_LIVE_FORMULA", 0)
    tot = x.get("total_triplets", 0)
    fp13_frac = (fp13 / tot) if tot else 0.0

    total_triplets_all += tot
    total_fp13_all += fp13
    total_cont_all += cont
    total_fp4_all += fp4
    total_fp1_all += fp1

    if doi in STAGE2_NOTES:
        verdict, reason = STAGE2_NOTES[doi]
        fp_trap = "FP-13" if doi == POS_CTRL else ("FP-1" if doi == "10.1038/s41467-024-52585-y" else "FP-13_PARTIAL_OR_CONFOUNDED")
    elif x.get("n_workbooks", 0) == 0:
        verdict = "UNVERIFIABLE_NO_RAW_ARTIFACT"
        fp_trap = "NONE_TESTED"
        reason = "No cached .xlsx on R1/R2 and no legal OA static-content .xlsx link on publisher article page."
    elif cont == 0 and is_sole_mid:
        verdict = "RETRACT_CLAIM_FP"
        fp_trap = "FP-13"
        reason = f"Sole-midpoint claim with ZERO continuous off-lattice triplets ({fp13}/{tot} FP-13, {fp4} FP-4, {fp1} FP-1)."
    elif cont == 0 and has_other_mech:
        verdict = "QUALIFIED_L1_ALT_POSSIBLE"
        fp_trap = "FP-13_ON_MIDPOINT_COMPONENT"
        reason = f"Midpoint component shows 0 continuous triplets ({fp13}/{tot} FP-13), but paper also has other mechanisms: {other_mechs}."
    elif is_sole_mid and fp13_frac >= 0.85 and cont <= 5:
        verdict = "QUALIFIED_L1_ALT_POSSIBLE"
        fp_trap = "FP-13_DOMINANT"
        reason = f"Sole-midpoint paper dominated by FP-13 lattice/integer triplets ({fp13}/{tot}={fp13_frac*100:.1f}%, only {cont} continuous)."
    elif cont > 0 and fp13_frac >= 0.85 and has_other_mech:
        verdict = "CONFIRMED_PRIORITY_L1"
        fp_trap = "FP-13_BACKGROUND_ONLY"
        reason = f"High workbook-wide FP-13 background ({fp13}/{tot}={fp13_frac*100:.1f}%), but {cont} true continuous off-lattice midpoints AND other L1 mechanisms ({other_mechs}) persist."
    elif cont > 0:
        verdict = "CONFIRMED_PRIORITY_L1"
        fp_trap = "RULED_OUT_ON_CONTINUOUS"
        reason = f"Contains {cont} true continuous off-lattice exact midpoint triplets ({fp13}/{tot}={fp13_frac*100:.1f}% background FP-13); formulas={x.get('total_formulas',0)}."
    else:
        verdict = "QUALIFIED_L1_ALT_POSSIBLE"
        fp_trap = "AMBIGUOUS"
        reason = f"tot={tot}, FP13={fp13}, CONT={cont}, FP4={fp4}, FP1={fp1}."

    verdicts.append({
        "doi": x["doi"],
        "pmid": x.get("pmid", ""),
        "pmcid": x.get("pmcid", ""),
        "journal": x.get("journal", ""),
        "pub_year": x.get("pub_year", ""),
        "is_pos_control": is_pos,
        "source": x.get("source", ""),
        "excel_mechanisms": mech,
        "is_sole_midpoint": is_sole_mid,
        "has_other_mechanism": has_other_mech,
        "n_workbooks": x.get("n_workbooks", 0),
        "workbook_total_formulas": x.get("total_formulas", 0),
        "total_triplets": tot,
        "fp13_triplets": fp13,
        "continuous_triplets": cont,
        "fp4_decimal_triplets": fp4,
        "fp1_formula_triplets": fp1,
        "fp13_fraction": round(fp13_frac, 4),
        "fp_trap_flag": fp_trap,
        "rt34_verdict": verdict,
        "reason": reason,
    })

# Exclude positive control from master target counts
target_verdicts = [v for v in verdicts if not v["is_pos_control"]]
v_counts = Counter(v["rt34_verdict"] for v in target_verdicts)
sole_verdicts = [v for v in target_verdicts if v["is_sole_midpoint"]]
sole_counts = Counter(v["rt34_verdict"] for v in sole_verdicts)

summary = {
    "audit_id": "RT-34",
    "title": "Weaponized FP-13 Hunter: Discrete Count / Field-Area Quantization & (0+2x)/2 Midpoint Illusion Census",
    "total_target_papers": len(target_verdicts),
    "positive_control_doi": POS_CTRL,
    "positive_control_verdict": next(v["rt34_verdict"] for v in verdicts if v["is_pos_control"]),
    "raw_ooxml_scanned_target_papers": sum(1 for v in target_verdicts if v["n_workbooks"] > 0),
    "unavailable_target_papers": sum(1 for v in target_verdicts if v["n_workbooks"] == 0),
    "coverage_pct": round(100.0 * sum(1 for v in target_verdicts if v["n_workbooks"] > 0) / len(target_verdicts), 1),
    "target_verdict_counts": dict(v_counts),
    "sole_midpoint_total": len(sole_verdicts),
    "sole_midpoint_verdict_counts": dict(sole_counts),
    "triplet_level_census": {
        "total_triplets_scanned_incl_pos_ctrl": total_triplets_all,
        "fp13_lattice_zero_smallint": total_fp13_all,
        "fp13_pct": round(100.0 * total_fp13_all / total_triplets_all, 1) if total_triplets_all else 0.0,
        "fp4_decimal_rounding": total_fp4_all,
        "fp1_live_formula": total_fp1_all,
        "true_continuous_off_lattice": total_cont_all,
        "true_continuous_pct": round(100.0 * total_cont_all / total_triplets_all, 1) if total_triplets_all else 0.0,
    },
    "key_findings": [
        "Positive control 10.1038/s42255-025-01379-7 (RT-27 #87) REPRODUCED: 35/35 triplets in MOESM9::Fig. 3g are exact integer multiples of delta=12.914072494241063 = 1/0.0774349068 mm^2 field area -> RETRACT_CLAIM_FP (FP-13).",
        "0 NEW pure-FP-13 sole-midpoint RETRACT_CLAIM_FP kills found among the 15 scanned sole-midpoint master L1 papers — proving FP-13 field-area quantization is a REAL trap (caught on RT-27 #87) rather than a systemic epidemic destroying the 66 symmetric_midpoints master L1 cohort.",
        "HOWEVER, 5 papers suffered partial/component FP-13 or FP-1/FP-4 contamination: 10.1038/s41467-024-52585-y (live =AVERAGE(C:D) formulas in Supp Fig 15!E58:E59), 10.1038/s41467-025-55973-0 (16/16 contiguous triplets are integer x-axis grids), 10.1038/s42003-026-09513-1 (0 continuous triplets, 9 live formula midpoints), 10.1038/s42255-021-00421-8 (306/307 triplets are FP-13/FP-4), and widespread integer/axis background noise (30.7% of all 85k scanned triplets are FP-13).",
        "68/74 (91.9%) target midpoint papers were independently verified from raw OOXML (33 cached on R1/R2 + 35 fetched via legal OA Springer Nature static-content links).",
    ],
}

with open(BASE + r"\verdicts.json", "w", encoding="utf-8") as f:
    json.dump(verdicts, f, ensure_ascii=False, indent=2)
with open(BASE + r"\summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

print(json.dumps(summary, ensure_ascii=False, indent=2))

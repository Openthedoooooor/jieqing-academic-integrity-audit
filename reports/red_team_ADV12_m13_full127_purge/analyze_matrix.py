import json, math, re
from collections import Counter

d = json.load(open(r"d:\coding\论文审查\reports\red_team_ADV12_m13_full127_purge\m13_all127_forensic.json", encoding="utf-8"))
non = [r for r in d if not r["is_adv8"]]

lines = []
for i, r in enumerate(non, 1):
    rows = r["analyzed_rows"]
    n = len(rows)
    n_zw = sum(1 for x in rows if "Z_LABELED_AS_WALD" in x["flags"])
    n_wz = sum(1 for x in rows if "WALD_CHI2_LABELED_AS_Z" in x["flags"])
    n_bz = sum(1 for x in rows if "B_IS_ACTUALLY_Z_SQ_WALD" in x["flags"] or "B_IS_ACTUALLY_Z" in x["flags"])
    n_dm = sum(1 for x in rows if "DROPPED_MINUS_SIGN" in x["flags"])
    n_dd = sum(1 for x in rows if "DROPPED_LEADING_DIGIT_CI" in x["flags"])
    n_expok = sum(1 for x in rows if x["expB_ok"])
    n_in = sum(1 for x in rows if x["or_inside_ci"] is True)
    n_out = sum(1 for x in rows if x["or_inside_ci"] is False)
    n_inv = sum(1 for x in rows if x["ci_inverted"])
    n_lrt = sum(1 for x in rows if "WALD_MATCHES_P_POSSIBLE_LRT" in x["flags"])
    n_p1 = sum(1 for x in rows if "P_GT_1" in x["flags"])
    n_infl = sum(1 for x in rows if "PARSER_SHIFT_INFLECTION" in x["flags"])
    n_lin = sum(1 for x in rows if "NO_OR_HEADER_POSSIBLE_LINEAR" in x["flags"])
    n_rnd = sum(1 for x in rows if "ROUNDING_2DP_CI_BOUND" in x["flags"])
    mf = [m for m in r["method_flags"] if m in ("firth","profile_likelihood","penalized_regression","exact_logistic","likelihood_ratio_test","score_test","bootstrap_ci","linear_regression")]
    chks = ",".join(r["v2_checks"])
    lines.append(f"#{i:02d} {r['pmcid']} n={n:2d} xml={r['xml_source']:6s} chks=[{chks}] | zw={n_zw} wz={n_wz} bz={n_bz} lrt={n_lrt} dm={n_dm} dd={n_dd} expok={n_expok} in={n_in} out={n_out} inv={n_inv} p1={n_p1} infl={n_infl} lin={n_lin} rnd={n_rnd} | mf={mf}")

out = "\n".join(lines)
open(r"d:\coding\论文审查\reports\red_team_ADV12_m13_full127_purge\m13_97_matrix.txt", "w", encoding="utf-8").write(out)
print(out)

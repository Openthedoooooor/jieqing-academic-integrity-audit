import json

d = json.load(open(r"d:\coding\论文审查\reports\red_team_ADV12_m13_full127_purge\m13_all127_forensic.json", encoding="utf-8"))
non = [r for r in d if not r["is_adv8"]]

lines = []
for i, r in enumerate(non, 1):
    mf = [m for m in r["method_flags"] if m in ("firth","profile_likelihood","penalized_regression","exact_logistic","likelihood_ratio_test","score_test","bootstrap_ci","linear_regression")]
    lines.append(f"=== #{i:02d} {r['pmcid']} | {r['journal']} ({r['pub_year']}) | xml={r['xml_source']} | chks={r['v2_checks']} | n={len(r['analyzed_rows'])} | mf={mf}")
    for tk, t in list(r["claimed_tables"].items())[:1]:
        hdr = " / ".join(" | ".join(hr[:8]) for hr in t["header_rows"][:1])
        lines.append(f"  TBL {t['label']}: {t['caption'][:100]} || HDR: {hdr[:140]}")
    for ri, x in enumerate(r["analyzed_rows"][:4]):
        rc = x["raw_cells"]
        fl = ",".join(x["flags"])
        lines.append(f"  R{ri}: [{x['variable'][:22]}] {x['checks']} raw={rc} flags=[{fl}]")
    if len(r["analyzed_rows"]) > 4:
        lines.append(f"  ... +{len(r['analyzed_rows'])-4} rows (all flags={r['all_row_flags']})")

out_path = r"d:\coding\论文审查\reports\red_team_ADV12_m13_full127_purge\m13_97_compact_proof.txt"
open(out_path, "w", encoding="utf-8").write("\n".join(lines))
print(f"Wrote {len(lines)} lines to {out_path}")

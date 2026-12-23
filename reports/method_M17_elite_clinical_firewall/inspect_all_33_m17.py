import json
from pathlib import Path

d = Path(r"d:\coding\论文审查\reports\method_M17_elite_clinical_firewall")
v = json.loads((d / "m17_verified_audit.json").read_text(encoding="utf-8"))

lines = []
for bucket in ("L1", "L2", "SEGREGATED_HAS_ERRATUM_OR_UPDATE"):
    for arm in ("ArmA_China", "ArmB_USEU"):
        recs = [r for r in v["records"] if r["arm"] == arm and r["bucket"] == bucket]
        lines.append(f"\n{'='*90}\n{arm} | {bucket} ({len(recs)} papers)\n{'='*90}")
        for r in recs:
            lines.append(f"\n[{r['pmcid']}] PMID={r['pmid']} | DOI={r['doi']} | {r['journal_key']} ({r['venue_tier']}) | yr={r['year']} | {r['institution']}")
            lines.append(f"  REASON={r['reason']} | rows={r['n_broken_rows']} | status={r['live_status']} | errata={len(r['errata'])}")
            lines.append(f"  TITLE={r['title'][:150]}")
            for row in r["rows"][:6]:
                lines.append(f"    [{row['table_label']} / {row['block_name']}] var='{row['variable'][:40]}' raw={row['raw_cells']}")
                lines.append(f"       HDR={row['hdr'][:160]}")
                for iss in row["issues"]:
                    lines.append(f"       -> {iss['check']}: {iss['detail']}")

out = d / "m17_full_36_review.txt"
out.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {out} ({len(lines)} lines)")

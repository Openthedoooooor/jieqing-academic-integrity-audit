import csv
from pathlib import Path

OUT = Path(r"d:\coding\论文审查\reports\red_team_ADV9_nature_flagships_sample40")
mf = list(csv.DictReader((OUT / "adv9_sample40_manifest.csv").open(encoding="utf-8-sig")))
lines = []
blanks = []
for r in mf:
    lines.append(f"### {r['adv9_id']} | {r['doi']} | {r['journal_clean']} ({r['pub_year']}) | PMID:{r['pmid']} | {r['mech_stratum']}")
    lines.append(f"CLUSTERS: {r['clusters']}")
    lines.append(f"MECH: {r['excel_mechanisms']}")
    lines.append(f"BRIEF: {r['evidence_brief']}")
    lines.append("")
    if not r["evidence_brief"].strip():
        blanks.append((r["adv9_id"], r["doi"], r["clusters"]))

(OUT / "adv9_all40_briefs.txt").write_text("\n".join(lines), encoding="utf-8")
print("Blank briefs:", blanks)
print("Total briefs:", len(mf))

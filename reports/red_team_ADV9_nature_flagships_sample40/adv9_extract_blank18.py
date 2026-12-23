import json, csv, re
from pathlib import Path

OUT = Path(r"d:\coding\论文审查\reports\red_team_ADV9_nature_flagships_sample40")
REPORTS = Path(r"d:\coding\论文审查\reports")
fetch = {x["adv9_id"]: x for x in json.loads((OUT / "adv9_fetch_results.json").read_text(encoding="utf-8"))}

print("=== GUARDRAIL #1: BIBLIOGRAPHIC PMID LOCK CHECK ===")
for aid in sorted(fetch):
    fe = fetch[aid]
    lp = str(fe.get("ledger_pmid", "")).replace(".0", "").strip()
    if lp == "nan": lp = ""
    pp = str(fe.get("pmid", "")).strip()
    if lp != pp:
        print(f"  MISMATCH {aid} {fe['doi']}: ledger_pmid='{lp}' vs live_pubmed_pmid='{pp}' (PM status: {fe['pm_status']})")

blanks = ["ADV9-04","ADV9-08","ADV9-10","ADV9-11","ADV9-12","ADV9-13","ADV9-15","ADV9-16","ADV9-17","ADV9-18","ADV9-19","ADV9-22","ADV9-24","ADV9-25","ADV9-27","ADV9-37","ADV9-39","ADV9-40"]
out_lines = []
for aid in blanks:
    fe = fetch[aid]
    doi = fe["doi"].lower()
    clusters = [c.strip() for c in str(fe.get("clusters", "")).split(";") if c.strip() and c.strip() != "nan"]
    out_lines.append(f"\n==================== {aid} | {fe['doi']} | {fe['ledger_journal']} ({fe['cr_year']}) ====================")
    found = False
    search_dirs = [REPORTS / c for c in clusters if (REPORTS / c).exists()]
    if not search_dirs:
        search_dirs = list(REPORTS.glob("cluster_*"))
    for d in search_dirs:
        for f in sorted(d.glob("*report*.md")):
            txt = f.read_text(encoding="utf-8", errors="ignore")
            if doi in txt.lower():
                idx = txt.lower().find(doi)
                # grab section around match (up to 1600 chars)
                start = max(0, idx - 250)
                end = min(len(txt), idx + 1500)
                out_lines.append(f"--- [{f.relative_to(REPORTS)}] ---")
                out_lines.append(txt[start:end].strip())
                found = True
                break
        if found:
            break
    if not found:
        # fallback to verified_new_hits.csv
        for d in search_dirs:
            for f in sorted(d.glob("*verified*.csv")):
                txt = f.read_text(encoding="utf-8", errors="ignore")
                if doi in txt.lower():
                    for line in txt.splitlines():
                        if doi in line.lower():
                            out_lines.append(f"--- [{f.relative_to(REPORTS)}] ---")
                            out_lines.append(line[:1500])
                            found = True
                            break
            if found: break
    if not found:
        out_lines.append("(NO LOCAL CLUSTER REPORT HIT FOUND)")

(OUT / "adv9_blank18_full_claims.txt").write_text("\n".join(out_lines), encoding="utf-8")
print(f"Wrote adv9_blank18_full_claims.txt ({len(out_lines)} lines)")

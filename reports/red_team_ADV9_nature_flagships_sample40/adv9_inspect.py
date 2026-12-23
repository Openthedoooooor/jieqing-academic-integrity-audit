import json
from pathlib import Path

OUT = Path(r"d:\coding\论文审查\reports\red_team_ADV9_nature_flagships_sample40")
fetch = {x["adv9_id"]: x for x in json.loads((OUT / "adv9_fetch_results.json").read_text(encoding="utf-8"))}
forn = {x["adv9_id"]: x for x in json.loads((OUT / "adv9_forensics_results.json").read_text(encoding="utf-8"))}

for k in sorted(fetch):
    fe = fetch[k]
    fo = forn[k]
    sc = fo["paper_summary_counts"]
    print(f"{k} | {fe['doi']} | {fe['ledger_journal']} ({fe['cr_year']}) | PMID:{fe['pmid'] or 'NONE'} | CR:{fe['cr_status']} PM:{fe['pm_status']} | xlsx:{fo['excel_count']} f:{fo['workbook_total_formulas_all']}")
    if fe["cr_status"] != "CLEAN" or fe["pm_status"] not in ("CLEAN", "NO_PMID"):
        for e in fe.get("pm_errata", []):
            print(f"   PM_ERRATA: {e['type']} | {e['source']} | PMID:{e['pmid']}")
        for u in fe.get("cr_updates", []):
            print(f"   CR_UPDATE: {u.get('type')} | {u.get('label')} | DOI:{u.get('DOI')}")
    print(f"   STRATUM: {fe['mech_stratum']} | MECH: {fe['excel_mechanisms']}")
    print(f"   BRIEF: {str(fe['evidence_brief'])[:320]}")
    print(f"   SCAN: dup={sc['exact_dup_blocks']}({sc['exact_dup_untrapped']}) off={sc['offset_tail_locks']}({sc['offset_untrapped']}) aff={sc['affine_ratios']}({sc['affine_untrapped']}) mid={sc['symmetric_midpoints']} sf={sc['suspicious_formulas']} sc={sc['suspicious_comments']}")

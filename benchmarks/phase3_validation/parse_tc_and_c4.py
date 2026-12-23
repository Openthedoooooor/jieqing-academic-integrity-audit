import json
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real")
REPRO = BASE / "repro_outputs"

print("=== TEXT_CITATION 14-PAPER SUMMARY (5 Case2 Ret + 5 Case2 Clean + 4 Case3 Ret) ===")
tc_summary = {}
for grp in ["case2_retracted", "case2_clean", "case3_retracted"]:
    tc_summary[grp] = []
    d = REPRO / "case2_text_citation" / grp
    for jf in sorted(d.rglob("*_tc.json")):
        j = json.load(open(jf, encoding="utf-8"))
        us = j.get("unified_summary", {})
        tr = j.get("target_retraction", {})
        ts = j.get("text_scan", {}).get("summary", {})
        rec = {
            "pmcid": jf.stem.replace("_tc", ""),
            "doi": j.get("paper_metadata", {}).get("doi"),
            "elapsed_sec": j.get("elapsed_seconds"),
            "highest_severity": us.get("highest_severity"),
            "l1": us.get("l1_flags", 0),
            "l2": us.get("l2_flags", 0),
            "l3": us.get("l3_flags", 0),
            "is_retracted_rw": tr.get("is_retracted"),
            "rw_date": tr.get("earliest_retraction_date"),
            "pps_distinct": ts.get("tortured_distinct_count", 0),
            "llm_markers": ts.get("llm_marker_count", 0),
        }
        tc_summary[grp].append(rec)
        print(f"  [{grp:15s}] {rec['pmcid']:11s} | sev={str(rec['highest_severity']):4s} | L1={rec['l1']} L2={rec['l2']} L3={rec['l3']} | rw_retracted={rec['is_retracted_rw']} | pps={rec['pps_distinct']} | {rec['elapsed_sec']}s")

with open(REPRO / "text_citation_benchmark_parsed.json", "w", encoding="utf-8") as f:
    json.dump(tc_summary, f, indent=2, ensure_ascii=False)

# Also inspect PMC10507034 retraction excerpt!
dl234 = json.load(open(BASE / "discovery/downloaded_cases_2_3c_4.json", encoding="utf-8"))
for item in dl234["case4_retracted"]:
    if item["pmcid"] == "PMC10507034":
        print("\n=== PMC10507034 RETRACTION EXCERPT ===")
        print("Title:", item["title"])
        print("RW Reason:", item["rw_reason"])
        print("Excerpt:", item["retraction_excerpt"])

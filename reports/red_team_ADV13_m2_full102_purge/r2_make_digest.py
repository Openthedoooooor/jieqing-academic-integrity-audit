#!/usr/bin/env python3
import json, os
from collections import Counter

BASE = os.path.expanduser("~/adv13_work")
with open(os.path.join(BASE, "adv13_extracted_65.json"), "r", encoding="utf-8") as f:
    results = json.load(f)

print("Total:", len(results))
print("Fetch counts:", dict(Counter(r["fetch_status"] for r in results)))
fails = [(r["pmcid"], r["doi"], r["fetch_status"], r["journal"]) for r in results if r.get("error")]
print("Fails:", len(fails))
for x in fails:
    print("  FAIL:", x)

lines = []
for idx, r in enumerate(results, 1):
    lines.append("=" * 90)
    lines.append(f"#{idx:02d} | {r['pmcid']} | {r['doi']} | {r['pub_year']} | {r['journal']} | fetch={r['fetch_status']} | tables={r.get('n_total_tables', 0)}")
    lines.append(f"TITLE: {r['title']}")
    for h in r["hits"][:4]:
        lines.append(f"  CLAIM: [{h['top_detector']}] {h['table_label']} | row={h['row_label']} | obs={h['observed']} exp={h['expected']} diff={h['diff']} | {h['summary_en'][:160]}")
    if r.get("error"):
        lines.append(f"  ERROR: {r['error']}")
    for hint in r.get("hints", []):
        lines.append("  HINT: " + hint[:260])
    for t in r.get("matched_tables", [])[:3]:
        lines.append(f"  --- TABLE: {t['label']} | rows={t['n_rows']} | thead={t['thead_rows']} ---")
        if t["caption"]:
            lines.append("  CAP: " + t["caption"][:260])
        if t["foot"]:
            lines.append("  FOOT: " + t["foot"][:300])
        if t["tbody_rowspans"]:
            lines.append("  TBODY_ROWSPANS: " + "; ".join(t["tbody_rowspans"][:8]))
        if t["tbody_colspans"]:
            lines.append("  TBODY_COLSPANS: " + "; ".join(t["tbody_colspans"][:8]))
        aa = t.get("auto_audit", {})
        if aa:
            lines.append("  AUTO_AUDIT: " + json.dumps(aa, ensure_ascii=False)[:320])
        for r_i, row in enumerate(t["grid"][:30]):
            lines.append(f"    R{r_i:02d}: " + " | ".join(c[:42] for c in row[:13]))
        if len(t["grid"]) > 30:
            lines.append(f"    ... ({len(t['grid']) - 30} more rows)")

out = os.path.join(BASE, "adv13_digest_65.txt")
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print(f"Digest: {out} ({os.path.getsize(out)} bytes, {len(lines)} lines)")

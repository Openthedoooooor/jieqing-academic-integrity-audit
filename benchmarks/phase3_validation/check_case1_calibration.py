import json
from collections import Counter
from pathlib import Path

p = Path("/home/auditor/10T3/paper_audit/benchmarks_real/repro_outputs/case1_phase2_engine/10.1038_s41586-025-08835-0_audit.json")
d = json.load(open(p, encoding="utf-8"))
findings = d["findings"]

t1 = [f for f in findings if f.get("category") == "excel_tier1_exact_duplicate"]
t2 = [f for f in findings if f.get("category") == "excel_tier2_offset_duplicate"]
t3 = [f for f in findings if f.get("category") == "excel_tier3_linear_duplicate"]

print(f"Tier1={len(t1)}, Tier2={len(t2)}, Tier3={len(t3)}")

# Check orientation in Phase 2 findings (column ranges like A1:A10 vs row ranges like A1:J1)
def is_row_range(title):
    # look for same row number on both sides of ':' e.g., C6:AW6
    import re
    for m in re.finditer(r'([A-Z]+)(\d+):([A-Z]+)(\d+)', title or ""):
        if m.group(2) == m.group(4) and m.group(1) != m.group(3):
            return True
    return False

print("Tier1 horizontal-row findings:", sum(1 for f in t1 if is_row_range(f.get("title"))))
print("Tier2 horizontal-row findings:", sum(1 for f in t2 if is_row_range(f.get("title"))))
print("Tier3 horizontal-row findings:", sum(1 for f in t3 if is_row_range(f.get("title"))))

# Analyze Tier 2 offsets & lengths & whether values are floats vs integers
t2_lens = Counter()
t2_offs = Counter()
t2_float_hits = []
for f in t2:
    ev = f.get("evidence", {})
    va = ev.get("raw_values_a", [])
    deltas = ev.get("pointwise_deltas", [])
    t2_lens[len(va)] += 1
    if deltas:
        t2_offs[round(abs(float(deltas[0])), 4)] += 1
    if any("." in str(x) or "e" in str(x).lower() for x in va):
        t2_float_hits.append((len(va), deltas[0] if deltas else None, f.get("title"), va[:5], ev.get("raw_values_b", [])[:5]))

print("Tier2 length dist:", sorted(t2_lens.items()))
print("Tier2 top 20 |offset|:", t2_offs.most_common(20))
print(f"Tier2 with decimal floats: {len(t2_float_hits)}")
for item in sorted(t2_float_hits, key=lambda x: -x[0])[:20]:
    print("  T2_FLOAT:", item)

# Also check Tier 1 longest findings
t1_sorted = sorted(t1, key=lambda x: -len(x.get("evidence", {}).get("raw_values_a", [])))
print("\nTop 10 longest Tier1 exact duplicates:")
for f in t1_sorted[:10]:
    ev = f.get("evidence", {})
    print(f"  len={len(ev.get('raw_values_a', []))} | {f.get('title')} | loc={f.get('location')}")

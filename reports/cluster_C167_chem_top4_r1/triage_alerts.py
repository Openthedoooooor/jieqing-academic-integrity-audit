import json
from collections import Counter
from pathlib import Path

P = Path(r"d:\coding\论文审查\reports\cluster_C167_chem_top4_r1\alerts_C167.json")
alerts_papers = json.load(open(P, encoding="utf-8"))

type_counts = Counter()
rows = []
for p in alerts_papers:
    for a in p["alerts"]:
        type_counts[a["type"]] += 1
        rows.append((a["type"], a.get("score", 0), p["hub"], p["doi"], p["year"], p["journal"], p["author_role"], p["pi_name"], a))

print("Alert type breakdown across 50 papers:", dict(type_counts))
print("\n=== TOP EXACT_BLOCK_COPY ===")
for r in sorted([x for x in rows if x[0] == "exact_block_copy"], key=lambda z: -z[8]["n"])[:45]:
    t, sc, hub, doi, yr, jr, role, pi, a = r
    print(f"{hub} | {doi} ({yr}) | {a['sheet']} | C{a['c1']}({a['h1'][:28]}) vs C{a['c2']}({a['h2'][:28]}) | n={a['n']} dp={a['mean_dp']} f={a['formulas_in_wb']} | x={a['sample_x'][:3]}")

print("\n=== TOP CONSTANT_RATIO ===")
for r in sorted([x for x in rows if x[0] == "constant_ratio"], key=lambda z: -z[8]["n"])[:45]:
    t, sc, hub, doi, yr, jr, role, pi, a = r
    print(f"{hub} | {doi} ({yr}) | {a['sheet']} | C{a['c1']}({a['h1'][:28]}) vs C{a['c2']}({a['h2'][:28]}) | n={a['n']} r={a['ratio']} cv={a['cv']:.2e} f={a['formulas_in_wb']} | x={a['sample_x'][:3]} y={a['sample_y'][:3]}")

print("\n=== TOP AFFINE_1D ===")
for r in sorted([x for x in rows if x[0] == "affine_1d"], key=lambda z: -z[8]["n"])[:30]:
    t, sc, hub, doi, yr, jr, role, pi, a = r
    print(f"{hub} | {doi} ({yr}) | {a['sheet']} | C{a['c1']}({a['h1'][:28]}) vs C{a['c2']}({a['h2'][:28]}) | n={a['n']} slope={a['slope']} int={a['intercept']} r={a['corr']:.8f} f={a['formulas_in_wb']}")

print("\n=== SAMPLE CONSTANT_OFFSET_SHIFT (non-round offsets, high dp) ===")
offs = [x for x in rows if x[0] == "constant_offset_shift"]
for r in sorted(offs, key=lambda z: -z[8]["mean_dp"])[:30]:
    t, sc, hub, doi, yr, jr, role, pi, a = r
    off = a.get("offset", 0)
    is_round = (abs(off - round(off)) < 1e-5) or (abs(off*10 - round(off*10)) < 1e-4)
    if is_round:
        continue
    print(f"{hub} | {doi} ({yr}) | {a['sheet']} | C{a['c1']}({a['h1'][:25]}) vs C{a['c2']}({a['h2'][:25]}) | n={a['n']} off={off} std={a['diff_std']:.2e} dp={a['mean_dp']} f={a['formulas_in_wb']}")

import json, re
from collections import Counter
from pathlib import Path

BASE = Path(r"d:\coding\论文审查\reports\cluster_C177_chem_wave2")
alerts_data = json.load(open(BASE / "alerts_C177.json", encoding="utf-8"))
scan_data = json.load(open(BASE / "scan_results_C177.json", encoding="utf-8"))

print(f"Total scan results: {len(scan_data)}")
print(f"Total alert papers: {len(alerts_data)}")

tc = Counter()
for p in alerts_data:
    for a in p["alerts"]:
        tc[a["type"]] += 1
print("Alert types:", dict(tc))

# Filter high-specificity alerts (exclude obvious stacked plot / benign)
print("\n=== ALL EXACT_BLOCK_COPY & CROSS_SHEET_EXACT_COPY (formulas==0, non-empty headers) ===")
high_pri = []
for p in alerts_data:
    for a in p["alerts"]:
        if a["type"] in ("exact_block_copy", "cross_sheet_exact_copy"):
            f0 = a.get("formulas_in_wb", -1)
            h1 = (a.get("h1") or "").strip()
            h2 = (a.get("h2") or "").strip()
            # Filter out identical x-axis style names
            if re.search(r"^(time|temp|vol|curr|pot|angle|2theta|wave|energy|freq|cycle|p/p0)", h1, re.I) and re.search(r"^(time|temp|vol|curr|pot|angle|2theta|wave|energy|freq|cycle|p/p0)", h2, re.I):
                continue
            score = a["n"] * (2 if f0 == 0 else 1)
            high_pri.append((score, p["hub"], p["doi"], p["pi_name"], a["type"], a["sheet"], a.get("c1"), a.get("c2"), a["n"], f0, h1[:35], h2[:35], a.get("sample_x", [])[:3]))

high_pri.sort(reverse=True)
print(f"Found {len(high_pri)} candidate exact/cross-sheet alerts:")
for row in high_pri[:45]:
    print(f"  [{row[1]}] {row[2]} ({row[3]}) | {row[4]} | sh='{row[5]}' C{row[6]}/C{row[7]} n={row[8]} f={row[9]} | '{row[10]}' vs '{row[11]}' | {row[12]}")

print("\n=== TOP CONSTANT_RATIO & AFFINE_1D (formulas==0) ===")
ratio_pri = []
for p in alerts_data:
    for a in p["alerts"]:
        if a["type"] in ("constant_ratio", "affine_1d"):
            f0 = a.get("formulas_in_wb", -1)
            if f0 != 0:
                continue
            ratio_pri.append((a["n"], p["hub"], p["doi"], p["pi_name"], a["type"], a["sheet"], a.get("c1"), a.get("c2"), a.get("ratio", a.get("slope")), a.get("h1","")[:30], a.get("h2","")[:30]))
ratio_pri.sort(reverse=True)
print(f"Found {len(ratio_pri)} ratio/affine alerts (f=0):")
for row in ratio_pri[:25]:
    print(f"  [{row[1]}] {row[2]} ({row[3]}) | {row[4]} | sh='{row[5]}' C{row[6]}/C{row[7]} n={row[0]} k={row[8]} | '{row[9]}' vs '{row[10]}'")

print("\n=== ARM 1 ALL ALERTS (every single one!) ===")
for p in alerts_data:
    if p["arm"] == "arm1_ring1":
        print(f"  [{p['hub']}] {p['doi']} ({p['pi_name']}) wbs={p['workbooks_scanned']} alerts={p['alert_count']}:")
        for a in p["alerts"]:
            print(f"     - {a['type']} | sh='{a['sheet']}' C{a.get('c1')}/C{a.get('c2')} n={a['n']} f={a.get('formulas_in_wb')} | '{str(a.get('h1',''))[:30]}' vs '{str(a.get('h2',''))[:30]}'")

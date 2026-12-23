#!/usr/bin/env python3
import json, os, re, xml.etree.ElementTree as ET
from scipy import stats

BASE = "/tmp/adv7_closedform_statcheck"
with open(os.path.join(BASE, "fetched_meta_and_tables.json"), encoding="utf-8") as f:
    data = json.load(f)
by_id = {f"{x['group']}#{x['rank_in_group']:02d}": x for x in data}

def get_text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""

print("=== 1. SC#01 PMC10007818 F-tests ===")
xp = by_id["STATCHECK#01"]["xml_path"]
root = ET.parse(xp).getroot()
btxt = get_text(root.find(".//body"))
mismatches = []
for m in re.finditer(r"F\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)\s*=\s*([0-9.]+)\s*[,;]\s*[Pp]\s*([=<>\u2264\u2265])\s*([0-9.]+)", btxt):
    df1, df2, fval, op, pval = int(m.group(1)), int(m.group(2)), float(m.group(3)), m.group(4), float(m.group(5))
    exact_p = float(stats.f.sf(fval, df1, df2))
    bad = False
    if op == "=" and abs(exact_p - pval) > 0.01:
        bad = True
    if op in ("<", "\u2264") and exact_p > pval * 1.1:
        bad = True
    if op in (">", "\u2265") and exact_p < pval * 0.9:
        bad = True
    if bad:
        ctx = btxt[max(0, m.start()-40):m.end()+20]
        mismatches.append((df1, df2, fval, op, pval, exact_p, ctx))
print(f"Found {len(mismatches)} mismatched F-tests in SC#01:")
for x in mismatches[:12]:
    print(f"  F({x[0]},{x[1]})={x[2]}, reported P {x[3]} {x[4]} | exact P={x[5]:.6g}")

print("\n=== 2. SC#06 PMC11708065 Table 4 ALL Liver rows ===")
for t in by_id["STATCHECK#06"]["tables"]:
    if "4" in t["label"]:
        for r in t["rows"][-8:]:
            print("  |", " | ".join(r["cells"]), "|")

print("\n=== 3. CF#07 PMC11467325 Classifier C context ===")
root7 = ET.parse(by_id["CLOSED_FORM_TOP40#07"]["xml_path"]).getroot()
b7 = get_text(root7.find(".//body"))
for m in re.finditer(r"(.{0,180}(?:Classifier C|0\.788|F-score|precision).{0,180})", b7, re.I):
    print("  *", m.group(1))
    break
for t in by_id["CLOSED_FORM_TOP40#07"]["tables"]:
    if "1" in t["label"]:
        print("  FOOT:", t["foot"][:400])
        for r in t["rows"]:
            print("  |", " | ".join(r["cells"]), "|")

print("\n=== 4. CF#28 PMC11060228 main text VSG/APG ===")
root28 = ET.parse(by_id["CLOSED_FORM_TOP40#28"]["xml_path"]).getroot()
b28 = get_text(root28.find(".//body"))
for m in re.finditer(r"(.{0,150}(?:2\.9|1\.89|0\.36|VSG|APG).{0,150})", b28):
    print("  *", m.group(1))

print("\n=== 5. CF#40 PMC8157695 Table 3 ===")
for t in by_id["CLOSED_FORM_TOP40#40"]["tables"]:
    if "3" in t["label"]:
        print("  CAP:", t["caption"])
        print("  FOOT:", t["foot"][:400])
        for r in t["rows"]:
            print("  |", " | ".join(r["cells"]), "|")

print("\n=== 6. CF#12 PMC8873940 Table 5 bottom rows ===")
for t in by_id["CLOSED_FORM_TOP40#12"]["tables"]:
    if "5" in t["label"]:
        for r in t["rows"][20:]:
            print("  |", " | ".join(r["cells"]), "|")

print("\n=== 7. CF#38 PMC8979591 Table 2 Test Cohort bottom rows ===")
for t in by_id["CLOSED_FORM_TOP40#38"]["tables"]:
    if "2" in t["label"]:
        for r in t["rows"][25:]:
            print("  |", " | ".join(r["cells"]), "|")

print("\n=== 8. CF#03 PMC10956097 Table 2 Disease stage check + Table 1 Peasantry ===")
for t in by_id["CLOSED_FORM_TOP40#03"]["tables"]:
    if "2" in t["label"]:
        for r in t["rows"][:8]:
            print("  |", " | ".join(r["cells"]), "|")

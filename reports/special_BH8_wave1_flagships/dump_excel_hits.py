# -*- coding: utf-8 -*-
import json

data = json.load(open(r"d:\coding\论文审查\reports\special_BH8_wave1_flagships\bh8_excel_audit_raw.json", encoding="utf-8"))
for wb in data:
    print(f"\n*** {wb['file']} ({wb['paper']}) ***")
    for f in wb["findings"]:
        if f["type"] == "LAST_DIGIT_BIAS":
            print(f"  [{f['sheet']}] LAST_DIGIT_BIAS n={f['n']} chi2={f['chi2']} counts={f['counts']}")
            continue
        print(f"  [{f['sheet']}] {f['type']} (count={f.get('count', f.get('count_all'))}):")
        for ex in f.get("examples", [])[:15]:
            print(f"    {ex}")

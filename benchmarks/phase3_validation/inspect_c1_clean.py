import json
p = "/home/auditor/10T3/paper_audit/benchmarks_real/repro_outputs/v11_validation/case1_clean/10.1038_s41586-024-07196-4_audit.json"
j = json.load(open(p))
print("Total:", len(j["findings"]))
for f in j["findings"][:15]:
    print(f["category"], f["location"].get("orientation"), f["location"].get("range_a"), "vs", f["location"].get("range_b"),
          "| A=", f["evidence"].get("raw_values_a", [])[:6], "B=", f["evidence"].get("raw_values_b", [])[:6])

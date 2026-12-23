import json
import subprocess
from collections import Counter
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real")
OUT = BASE / "repro_outputs/v11_validation"
OUT.mkdir(parents=True, exist_ok=True)
PY = "/home/auditor/10T3/paper_audit/vector_excel/venv/bin/python"
CLI = "/home/auditor/10T3/paper_audit/vector_excel/audit_vector_excel.py"

# 1. Unit tests
print("=== [1] UNIT TEST SUITE: test_vector_excel.py ===")
p = subprocess.run([PY, "/home/auditor/10T3/paper_audit/vector_excel/test_vector_excel.py"], capture_output=True, text=True)
print("rc =", p.returncode)
assert p.returncode == 0, p.stderr + "\n" + p.stdout
print("ALL_VECTOR_EXCEL_TESTS_PASSED!")

# 2. Case 1 Fraud (21 workbooks)
print("\n=== [2] CASE 1 FRAUD (10.1038/s41586-025-08835-0, 21 workbooks) ===")
c1_dir = BASE / "case1_nature_2025_sourcedata"
c1_xlsx = sorted(c1_dir.glob("*.xlsx")) + sorted((c1_dir / "moesm4_extracted").rglob("*.xlsx"))
c1_out = OUT / "case1_fraud"
c1_out.mkdir(parents=True, exist_ok=True)
p = subprocess.run([PY, CLI, "--paper-id", "10.1038/s41586-025-08835-0", "--excel", *[str(x) for x in c1_xlsx], "--out-dir", str(c1_out), "--submission-date", "2023-12-15"], capture_output=True, text=True)
assert p.returncode == 0, p.stderr
j_c1 = json.load(open(c1_out / "10.1038_s41586-025-08835-0_audit.json"))
print("Summary:", json.dumps(j_c1["summary"]))
fs = j_c1["findings"]
t1_row = [f for f in fs if f["category"] == "excel_tier1_exact_duplicate" and f["location"].get("orientation") == "row"]
t2_row = [f for f in fs if f["category"] == "excel_tier2_offset_duplicate" and f["location"].get("orientation") == "row"]
t2_col = [f for f in fs if f["category"] == "excel_tier2_offset_duplicate" and f["location"].get("orientation") == "col"]
print(f"Horizontal ROW findings: Tier1={len(t1_row)}, Tier2={len(t2_row)} | Vertical COL Tier2={len(t2_col)}")
t2_row_sorted = sorted(t2_row, key=lambda x: -x["metrics"]["length"])
print("Top 15 Horizontal ROW Tier-2 Constant-Offset Findings:")
for f in t2_row_sorted[:15]:
    print(f"  len={f['metrics']['length']} off={f['metrics']['constant_offset']:+.4f} res={f['metrics']['max_offset_residual']:.2e} | {f['location']['range_a']} vs {f['location']['range_b']}")
# Verify all 5 smoking-gun offsets (-38, -40, -20, +/-26, +100) are caught!
row_offs = {round(abs(f["metrics"]["constant_offset"]), 1) for f in t2_row}
print("Distinct |offsets| caught in horizontal rows (top):", sorted(row_offs)[:20])
for target in (38.0, 40.0, 20.0, 26.0, 100.0):
    print(f"  Smoking gun |offset|={target}: {'CAUGHT' if target in row_offs else 'MISSED'}")
# Verify zero integer-only len<6 Tier-2 hits
int_lt6 = [
    f for f in fs
    if f["category"] == "excel_tier2_offset_duplicate"
    and f["metrics"]["length"] < 6
    and all(abs(float(v) - round(float(v))) < 1e-9 for v in f["evidence"]["raw_values_a"])
]
print(f"Integer-only Tier-2 hits with len<6 (MUST BE 0): {len(int_lt6)}")

# 3. Case 1 Clean Control (4 workbooks)
print("\n=== [3] CASE 1 CLEAN CONTROL (10.1038/s41586-024-07196-4, 4 workbooks) ===")
cc_dir = BASE / "case1_clean_nature_control"
cc_out = OUT / "case1_clean"
cc_out.mkdir(parents=True, exist_ok=True)
p = subprocess.run([PY, CLI, "--paper-id", "10.1038/s41586-024-07196-4", "--excel", *[str(x) for x in sorted(cc_dir.glob("*.xlsx"))], "--out-dir", str(cc_out)], capture_output=True, text=True)
assert p.returncode == 0, p.stderr
j_cc = json.load(open(cc_out / "10.1038_s41586-024-07196-4_audit.json"))
print("Clean Control Summary:", json.dumps(j_cc["summary"]))

# 4. Case 4 Vector PDF Spectra (Retracted PMC10507034 vs Clean PMC12868849 & PMC12855986)
print("\n=== [4] CASE 4 VECTOR PDF SPECTRA (RETRACTED vs CLEAN CONTROLS) ===")
c4_res = {}
for label, pdf_p in [
    ("retracted_PMC10507034", BASE / "case4_vector_spectra/retracted/PMC10507034/PMC10507034.pdf"),
    ("clean_PMC12868849", BASE / "case4_vector_spectra/clean_controls/PMC12868849/PMC12868849.pdf"),
    ("clean_PMC12855986", BASE / "case4_vector_spectra/clean_controls/PMC12855986/PMC12855986.pdf"),
]:
    o = OUT / "case4_vector" / label
    o.mkdir(parents=True, exist_ok=True)
    p = subprocess.run([PY, CLI, "--paper-id", label, "--pdf", str(pdf_p), "--out-dir", str(o)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    j = json.load(open(o / f"{label}_audit.json"))
    c4_res[label] = j["summary"]
    print(f"  [{label}] summary={json.dumps(j['summary'])}")
    for f in j["findings"][:6]:
        print(f"    -> {f['tier']} | {f['category']} | {f['title']}")

with open(OUT / "r2_v11_validation_summary.json", "w", encoding="utf-8") as f:
    json.dump({
        "case1_fraud": j_c1["summary"],
        "case1_fraud_row_t1": len(t1_row),
        "case1_fraud_row_t2": len(t2_row),
        "case1_fraud_smoking_guns": {str(t): (t in row_offs) for t in (38.0, 40.0, 20.0, 26.0, 100.0)},
        "case1_int_lt6_t2": len(int_lt6),
        "case1_clean": j_cc["summary"],
        "case4_vector": c4_res,
    }, f, indent=2)

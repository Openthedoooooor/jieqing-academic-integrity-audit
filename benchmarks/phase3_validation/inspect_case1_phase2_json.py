import json
import math
from collections import Counter
from pathlib import Path
import openpyxl

JSON_PATH = Path("/home/auditor/10T3/paper_audit/benchmarks_real/repro_outputs/case1_phase2_engine/10.1038_s41586-025-08835-0_audit.json")
d = json.load(open(JSON_PATH, encoding="utf-8"))
findings = d.get("findings", [])
print("Total findings in Phase 2 engine JSON:", len(findings))
print("Summary:", json.dumps(d.get("summary", {}), indent=2))

by_cat = Counter(f.get("category") for f in findings)
print("Counts by category:", dict(by_cat))

t1 = [f for f in findings if f.get("category") == "excel_tier1_exact_duplicate"]
t2 = [f for f in findings if f.get("category") == "excel_tier2_offset_duplicate"]
t3 = [f for f in findings if f.get("category") == "excel_tier3_linear_duplicate"]
meta = [f for f in findings if f.get("category") == "excel_post_submission_modification"]
stat = [f for f in findings if f.get("engine") == "stat_forensics"]

print("\n--- SAMPLE TIER 1 (EXACT DUPLICATE) ---")
for f in t1[:8]:
    print(" ", f.get("tier"), f.get("summary") or f.get("title"), "| ev:", str(f.get("evidence"))[:300])

print("\n--- TIER 2 (CONSTANT OFFSET) OFFSET HISTOGRAM ---")
offs = Counter()
exact_02_03 = []
for f in t2:
    ev = f.get("evidence", {})
    off = ev.get("offset", ev.get("constant_offset", ev.get("delta")))
    if off is not None:
        aoff = round(abs(float(off)), 4)
        offs[aoff] += 1
        if abs(aoff - 0.2) < 0.01 or abs(aoff - 0.3) < 0.01 or abs(aoff - 0.1) < 0.01:
            exact_02_03.append(f)
print("Top 30 |offset| in Phase 2 Tier2:", offs.most_common(30))
print(f"Tier2 findings near +/-0.1, +/-0.2, +/-0.3: {len(exact_02_03)}")
for f in exact_02_03[:15]:
    print("  [0.1/0.2/0.3]:", f.get("tier"), f.get("summary") or f.get("title"), "| ev:", str(f.get("evidence"))[:320])

print("\n--- SAMPLE 15 TIER 2 FINDINGS (LARGEST LENGTH / HIGHEST CONFIDENCE) ---")
t2_sorted = sorted(t2, key=lambda x: -(x.get("evidence", {}).get("length", 0) or x.get("evidence", {}).get("n_points", 0) or 0))
for f in t2_sorted[:15]:
    print(" ", f.get("tier"), f.get("summary") or f.get("title"), "| ev:", str(f.get("evidence"))[:320])

print("\n--- SAMPLE 5 TIER 3 (LINEAR) FINDINGS ---")
t3_sorted = sorted(t3, key=lambda x: -(x.get("evidence", {}).get("length", 0) or x.get("evidence", {}).get("n_points", 0) or 0))
for f in t3_sorted[:5]:
    print(" ", f.get("tier"), f.get("summary") or f.get("title"), "| ev:", str(f.get("evidence"))[:320])

print("\n--- METADATA & STAT FINDINGS ---")
for f in meta[:5]:
    print("  META:", f.get("tier"), f.get("summary") or f.get("title"), "| ev:", str(f.get("evidence"))[:240])
for f in stat[:5]:
    print("  STAT:", f.get("tier"), f.get("summary") or f.get("title"), "| ev:", str(f.get("evidence"))[:240])

# Also directly check in ALL 21 workbooks if there are ANY exact +0.2 or +0.3 offsets (even len=3) across any two cells/runs
BASE_DIR = Path("/home/auditor/10T3/paper_audit/benchmarks_real/case1_nature_2025_sourcedata")
xlsx_files = sorted(BASE_DIR.glob("*.xlsx")) + sorted((BASE_DIR / "moesm4_extracted").rglob("*.xlsx"))
print("\n--- DIRECT SEARCH FOR EXACT +0.2 / +0.3 DIFFERENCES (ANY ORIENTATION, LEN>=3, TOL=1e-4) ---")
hits_02_03 = []
for xf in xlsx_files:
    wb = openpyxl.load_workbook(xf, data_only=True, read_only=True)
    for sn in wb.sheetnames:
        ws = wb[sn]
        rows = list(ws.iter_rows(values_only=True))
        # check row-to-row aligned exact +0.2 or +0.3
        num_rows = []
        for r_i, row in enumerate(rows, 1):
            mp = {c_i: float(v) for c_i, v in enumerate(row, 1) if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)}
            if len(mp) >= 3:
                num_rows.append((r_i, mp))
        if len(num_rows) <= 300:
            for a in range(len(num_rows)):
                r1, m1 = num_rows[a]
                for b in range(a+1, len(num_rows)):
                    r2, m2 = num_rows[b]
                    common = sorted(set(m1) & set(m2))
                    if len(common) < 3:
                        continue
                    for target in (0.2, -0.2, 0.3, -0.3):
                        matched = [c for c in common if abs((m2[c] - m1[c]) - target) < 1e-4]
                        if len(matched) >= 3:
                            vals = [m1[c] for c in matched]
                            if len(set(round(v, 4) for v in vals)) >= 3:
                                hits_02_03.append(("row_aligned", str(xf.relative_to(BASE_DIR)), sn, f"R{r1} vs R{r2}", target, len(matched), vals[:5], [m2[c] for c in matched[:5]]))
    wb.close()
print(f"Direct row-aligned +/-0.2/+/-0.3 hits (len>=3, tol=1e-4): {len(hits_02_03)}")
for h in hits_02_03[:20]:
    print(" ", h)

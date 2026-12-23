#!/usr/bin/env python3
"""Laser-focused triage of live_hunt_v2.json (981 real files, 74,099 formulas)."""
import json
from collections import Counter

data = json.load(open("/home/auditor/10T3/paper_audit/formula_rng_hunter/live_hunt_v2.json", "r", encoding="utf-8"))

print("=== 1. ALL F2c_EXT_LINK, F3_HIDDEN_SHEET, S2a_SYNTHETIC_DIST, S2b_EXCEL_DATE_GENE ===")
for sec in ("l1_findings", "l2_findings", "provenance_findings"):
    for f in data.get(sec, []):
        if f["detector"] in ("F2c_EXT_LINK", "F3_HIDDEN_SHEET", "S2a_SYNTHETIC_DIST", "S2b_EXCEL_DATE_GENE", "F1_RNG_FORMULA", "F2b_STAT_TWEAK", "F2d_CACHE_MISMATCH", "F3_COMMENT", "F4b_CONSTANT_CV"):
            print(f"  [{f['severity']}] {f['detector']} | {f['cohort']} | {f['file']} | {f.get('sheet') or f.get('scope')} | {f['location']}")
            print(f"      {f['summary']}")
            print(f"      ev={json.dumps(f.get('evidence', {}), ensure_ascii=False)[:260]}")

print("\n=== 2. F2a_PERTURB_FORMULA BY FILE ===")
f2a_files = Counter()
f2a_samples = {}
for sec in ("l1_findings", "l2_findings"):
    for f in data.get(sec, []):
        if f["detector"] == "F2a_PERTURB_FORMULA":
            key = (f["severity"], f["cohort"], f["file"], f.get("sheet"))
            f2a_files[key] += 1
            f2a_samples.setdefault(key, f)
for k, cnt in f2a_files.most_common(30):
    f = f2a_samples[k]
    print(f"  [{k[0]}] x{cnt} | {k[1]} | {k[2]} | sheet={k[3]} | loc={f['location']} | {f['summary'][:140]}")

print("\n=== 3. TOP FILES BY TOTAL FORMULAS (check where 43k non-whitelisted came from) ===")
top_form = sorted(
    [( (r.get("excel_stats") or {}).get("total_formulas", 0), (r.get("excel_stats") or {}).get("benign_formulas", 0), (r.get("excel_stats") or {}).get("suspicious_formulas", 0), r["cohort"], r["file"] )
     for r in data.get("file_results", [])],
    reverse=True
)[:12]
for tot, ben, susp, coh, fp in top_form:
    if tot > 0:
        print(f"  tot={tot:6d} | benign={ben:6d} | susp={susp:6d} | {coh} | {fp}")

print("\n=== 4. F4c_CONST_OFFSET_CLONE BY FILE (TOP 25) ===")
f4c_files = Counter()
f4c_samples = {}
for f in data.get("l1_findings", []):
    if f["detector"] == "F4c_CONST_OFFSET_CLONE":
        ori = f.get("evidence", {}).get("orientation", "?")
        key = (ori, f["cohort"], f["file"], f.get("sheet"))
        f4c_files[key] += 1
        f4c_samples.setdefault(key, f)
for k, cnt in f4c_files.most_common(25):
    f = f4c_samples[k]
    print(f"  [ori={k[0]}] x{cnt:2d} | {k[1]} | {k[2].split('/')[-2]}/{k[2].split('/')[-1]} | sh={k[3]} | {f['summary'][:130]}")

print("\n=== 5. S1a_EXACT_CLONE BY FILE (ALL) ===")
s1a_files = Counter()
s1a_samples = {}
for f in data.get("l1_findings", []):
    if f["detector"] == "S1a_EXACT_CLONE":
        key = (f["cohort"], f["file"], f.get("sheet"))
        s1a_files[key] += 1
        s1a_samples.setdefault(key, f)
for k, cnt in s1a_files.most_common(35):
    f = s1a_samples[k]
    print(f"  x{cnt:2d} | {k[0]} | {k[1].split('/')[-2]}/{k[1].split('/')[-1]} | sh={k[2]} | loc={f['location']} | {f['summary'][:110]}")

print("\n=== 6. F4a_JITTER_CLONE L1 BREAKDOWN BY ORIENTATION & TOP 15 FILES ===")
ori_cnt = Counter(f.get("evidence", {}).get("orientation", "?") for f in data.get("l1_findings", []) if f["detector"] == "F4a_JITTER_CLONE")
print("  L1 F4a by orientation:", dict(ori_cnt))
f4a_files = Counter()
f4a_samples = {}
for f in data.get("l1_findings", []):
    if f["detector"] == "F4a_JITTER_CLONE":
        ori = f.get("evidence", {}).get("orientation", "?")
        key = (ori, f["cohort"], f["file"], f.get("sheet"))
        f4a_files[key] += 1
        f4a_samples.setdefault(key, f)
for k, cnt in f4a_files.most_common(15):
    f = f4a_samples[k]
    print(f"  [ori={k[0]}] x{cnt:3d} | {k[1]} | {k[2].split('/')[-2]}/{k[2].split('/')[-1]} | sh={k[3]} | {f['summary'][:120]}")

print("\n=== 7. F3_HIDDEN_ROWS_COLS (ALL) ===")
for f in data.get("l2_findings", []):
    if f["detector"] == "F3_HIDDEN_ROWS_COLS":
        print(f"  {f['cohort']} | {f['file'].split('/')[-2]}/{f['file'].split('/')[-1]} | sh={f.get('sheet')} | {f['summary']}")

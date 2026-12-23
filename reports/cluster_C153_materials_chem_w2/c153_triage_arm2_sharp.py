import json, re
from pathlib import Path

BASE = Path.home() / "audit_C153_materials_chem_w2"
res = json.loads((BASE / "arm2_scan_results.json").read_text(encoding="utf-8"))

PRIORITY_TYPES = ("constant_ratio", "constant_offset_shift", "affine_1d", "exact_midpoint_triplet", "suspicious_formula", "comment_alert")

def is_xps_benign(f):
    txt = (f.get("col_a","") + " " + f.get("col_b","")).lower()
    return any(k in txt for k in ["backgnd", "background", "envelope", "fit", "fitting", "model", "sim", "calc", "theo", "time (s)", "binding energy", "2theta", "wavelength", "wavenumber", "raman shift"])

print("=== ARM 2 HIGH-SPECIFICITY SIGNALS (constant_ratio / constant_offset / affine / midpoint / formula / comment) ===")
hits = []
for r in res:
    good = []
    for f in r["findings"]:
        t = f["type"]
        if t in PRIORITY_TYPES:
            if t == "constant_ratio" and f.get("is_round_scale"):
                continue
            if is_xps_benign(f):
                continue
            good.append(f)
    if good:
        hits.append((r, good))

print(f"Found {len(hits)} papers with high-specificity non-trivial signals:")
for r, good in sorted(hits, key=lambda x: max(f["score"] for f in x[1]), reverse=True):
    print(f"\n[{r['journal']}] {r['doi']} ({r['year']}) | {r['pi_name']} ({r['institution']}) | is_oa={r['is_oa']}")
    seen = set()
    for f in good:
        k = (f["type"], f.get("workbook",""), f.get("sheet",""))
        if k in seen:
            continue
        seen.add(k)
        print(f"  - {f['type']} (score={f['score']:.1f}, <f>={f.get('formula_count','?')}): {f.get('workbook')} [{f.get('sheet')}] | {f.get('col_a')} vs {f.get('col_b')} | {f.get('detail')}")

print("\n=== ARM 2 NON-MONOTONIC EXACT_BLOCK_COPY (sample check, excluding obvious x-axis) ===")
ec_hits = []
for r in res:
    good = []
    for f in r["findings"]:
        if f["type"] != "exact_block_copy":
            continue
        if is_xps_benign(f):
            continue
        if f.get("n_pts", 0) >= 20 and f.get("median_dp", 0) >= 3:
            good.append(f)
    if good:
        ec_hits.append((r, good))
print(f"Found {len(ec_hits)} papers with non-trivial exact_block_copy:")
for r, good in ec_hits[:25]:
    f = good[0]
    print(f"  [{r['journal']}] {r['doi']} | {f.get('workbook')} [{f.get('sheet')}] | {f.get('col_a')} vs {f.get('col_b')} | {f.get('detail')}")

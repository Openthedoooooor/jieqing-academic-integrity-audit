#!/usr/bin/env python3
"""Inspects live_hunt JSON results in detail to verify real hits vs false positives."""
import json
import sys
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "/home/auditor/10T3/paper_audit/formula_rng_hunter/live_hunt_pass1.json"
data = json.load(open(path, "r", encoding="utf-8"))

print("=== SUMMARY ===")
for k in ("files_scanned", "files_by_cohort", "total_formulas_inspected", "benign_formulas_whitelisted", "rng_formulas_found", "l1_count", "l2_count", "detector_severity_breakdown"):
    print(f"  {k}: {data.get(k)}")

print("\n=== L1 FINDINGS (ALL, grouped by file/detector) ===")
by_file = Counter((f["cohort"], f["file"], f["detector"]) for f in data.get("l1_findings", []))
for (coh, fp, det), cnt in by_file.most_common(40):
    print(f"  [{coh}] {det} x{cnt} -> {fp}")

print("\n=== FIRST 25 DETAILED L1 FINDINGS ===")
for idx, f in enumerate(data.get("l1_findings", [])[:25], 1):
    print(f"\n[{idx}] {f['severity']} | {f['detector']} | cohort={f['cohort']}")
    print(f"    file: {f['file']}")
    print(f"    sheet/scope: {f.get('sheet') or f.get('scope')} | loc: {f['location']}")
    print(f"    summary: {f['summary']}")
    print(f"    evidence: {json.dumps(f.get('evidence', {}), ensure_ascii=False)[:350]}")

print("\n=== L2 FINDINGS BY FILE/DETECTOR (TOP 20) ===")
by_file_l2 = Counter((f["cohort"], f["file"], f["detector"]) for f in data.get("l2_findings", []))
for (coh, fp, det), cnt in by_file_l2.most_common(20):
    print(f"  [{coh}] {det} x{cnt} -> {fp}")

print("\n=== SAMPLE 10 L2 FINDINGS ===")
for idx, f in enumerate(data.get("l2_findings", [])[:10], 1):
    print(f"\n[L2-{idx}] {f['detector']} | {f['file']} | {f.get('sheet') or f.get('scope')} | {f['location']}")
    print(f"    {f['summary']}")

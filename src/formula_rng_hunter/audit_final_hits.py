#!/usr/bin/env python3
"""Comprehensive raw-cell & raw-XML verification of ALL L1 hits, F2a formula hits, F3 hidden hits, and S2b provenance hits."""
import json
import sys
import numpy as np
import pandas as pd

path = sys.argv[1]
data = json.load(open(path, "r", encoding="utf-8"))

print("================ ALL 27 L1 FINDINGS ================")
for idx, f in enumerate(data.get("l1_findings", []), 1):
    sh = f.get("sheet") or f.get("scope")
    print(f"\n[L1-{idx}] {f['detector']} | cohort={f['cohort']} | sheet={sh} | loc={f['location']}")
    print(f"    FILE: {f['file']}")
    print(f"    SUMMARY: {f['summary']}")
    print(f"    EVIDENCE: {json.dumps(f.get('evidence', {}), ensure_ascii=False)}")

print("\n================ ALL F2a / F2b / F2c / F2d / F3 L2 FINDINGS ================")
for idx, f in enumerate(data.get("l2_findings", []), 1):
    if f["detector"].startswith(("F1", "F2", "F3")):
        sh = f.get("sheet") or f.get("scope")
        print(f"\n[L2-F-{idx}] {f['detector']} | cohort={f['cohort']} | sheet={sh} | loc={f['location']}")
        print(f"    FILE: {f['file']}")
        print(f"    SUMMARY: {f['summary']}")
        print(f"    EVIDENCE: {json.dumps(f.get('evidence', {}), ensure_ascii=False)[:350]}")

print("\n================ ALL S1b L2 FINDINGS ================")
for idx, f in enumerate(data.get("l2_findings", []), 1):
    if f["detector"].startswith("S1"):
        sh = f.get("sheet") or f.get("scope")
        print(f"\n[L2-S-{idx}] {f['detector']} | cohort={f['cohort']} | sheet={sh} | loc={f['location']}")
        print(f"    FILE: {f['file']}")
        print(f"    SUMMARY: {f['summary']}")

print("\n================ ALL PROVENANCE (S2b) FINDINGS ================")
for idx, f in enumerate(data.get("provenance_findings", []), 1):
    sh = f.get("sheet") or f.get("scope")
    print(f"\n[PROV-{idx}] {f['detector']} | cohort={f['cohort']} | sheet={sh} | loc={f['location']}")
    print(f"    FILE: {f['file']}")
    print(f"    SUMMARY: {f['summary']}")
    print(f"    EVIDENCE: {json.dumps(f.get('evidence', {}), ensure_ascii=False)}")

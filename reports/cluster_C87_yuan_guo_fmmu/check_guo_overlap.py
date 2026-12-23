#!/usr/bin/env python3
"""Quick 2-second check: inspect Feifan Guo / Dahai Hu / Ti-Fei Yuan skipped clusters + check if any Feifan Guo paper was ONLY in un-audited portfolios (never actually harvested/audited in C1-C86!)."""
import json
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C87_yuan_guo_fmmu"
pf = json.loads((OUT / "c87_portfolios.json").read_text(encoding="utf-8"))

print("=== 1. RETRACTIONS DETECTED IN STEP 1 ===")
for k, v in pf["retractions_detected"].items():
    if v:
        print(f"  {k}: {len(v)}")
        for r in v:
            print("   ", r)

print("\n=== 2. C87_A2_Feifan_Guo PAPERS KEPT (32) ===")
for p in pf["hubs"]["C87_A2_Feifan_Guo"]:
    print(f"  {p['key']:13s} | {p['year']} | {p['journal']:28s} | {p['doi']}")

print("\n=== 3. SEARCH WHICH PRIOR CLUSTERS CONTAIN 'Feifan Guo' OR 'Guo, Feifan' ===")
for cdir in sorted(ROOT.glob("cluster_C*")):
    if not cdir.is_dir() or cdir.name == OUT.name:
        continue
    for fp in list(cdir.glob("*.json")) + list(cdir.glob("*.csv")):
        if fp.stat().st_size > 15_000_000:
            continue
        txt = fp.read_text(encoding="utf-8", errors="ignore")
        if "Feifan Guo" in txt or "Guo, Feifan" in txt or "feifan guo" in txt.lower():
            print(f"  FOUND in {cdir.name}/{fp.name} ({fp.stat().st_size} bytes)")

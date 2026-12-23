import json
import re
from collections import Counter
from pathlib import Path

d = Path(r"d:\coding\论文审查\reports\method_M13_regression_closure")
cand = json.loads((d / "m13_raw_candidates.json").read_text(encoding="utf-8"))
status = json.loads((d / "live_status_map_m13.json").read_text(encoding="utf-8"))
by_p = cand["by_paper"]

chk_papers = Counter()
chk_rows = Counter()
arm_chk_papers = Counter()
for pmcid, flist in by_p.items():
    arm = flist[0]["arm"]
    seen = set()
    for f in flist:
        for iss in f["issues"]:
            c = iss["check"]
            chk_rows[c] += 1
            seen.add(c)
    for c in seen:
        chk_papers[c] += 1
        arm_chk_papers[(arm, c)] += 1

print("=== PAPERS BY CHECK (RAW) ===")
for c, n in chk_papers.most_common():
    cn = arm_chk_papers[("ArmA_China", c)]
    us = arm_chk_papers[("ArmB_USEU", c)]
    print(f"  {c:26s}: papers={n:4d} (CN={cn:3d}, USEU={us:2d}) | rows={chk_rows[c]:4d}")

print("\n=== RETRACTED / ERRATUM CANDIDATES ===")
for pmcid, flist in by_p.items():
    pid = str(flist[0]["pmid"])
    st = status.get(pid, {}).get("status", "?")
    if st != "LIVE_UNRETRACTED":
        print(f"  {pmcid} PMID={pid} ARM={flist[0]['arm']} STATUS={st} rows={len(flist)} err={status.get(pid,{}).get('errata',[])}")

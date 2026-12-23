#!/usr/bin/env python3
import json
from collections import Counter
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C73_hust_qkwang_chem_gzlab_taoxu")
S2 = json.loads((OUT_DIR / "step2_c73_harvest_manifest.json").read_text(encoding="utf-8"))

# 1. 36806755 exact arm counts
f368 = Path(S2["final_disk_by_pmid"]["36806755"]["files"][0])
wb = openpyxl.load_workbook(f368, data_only=True, read_only=True)
rows = [list(r[:13]) for r in wb["Sheet1"].iter_rows(values_only=True)]
wb.close()
arms = Counter(r[0] for r in rows[2:] if r[0])
tertiles = Counter((r[0], r[1]) for r in rows[2:] if r[0])
print("36806755 arms:", dict(arms), "total=", sum(arms.values()))
print("36806755 (arm, tertile):", dict(tertiles))

# 2. 32312989 exact Fig 7 Col 27/28/30 coordinates & row labels
f323 = Path(S2["final_disk_by_pmid"]["32312989"]["files"][0])
wb = openpyxl.load_workbook(f323, data_only=True, read_only=True)
ws = wb["Figure 7"]
r7 = [list(r[:35]) for r in ws.iter_rows(values_only=True)]
wb.close()
for idx in (41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53):
    print(f"32312989 Fig7 R{idx+1:2d}: colA={r7[idx][0]!r} colB={r7[idx][1]!r} | AA={r7[idx][26]!r} AB={r7[idx][27]!r} AC={r7[idx][28]!r} AD={r7[idx][29]!r}")

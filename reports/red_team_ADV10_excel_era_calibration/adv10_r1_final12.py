#!/usr/bin/env python3
import openpyxl, math
from pathlib import Path
from collections import Counter

BASE = Path.home() / "adv10_excel_era" / "data"
out = []

def get_rows(p, sn_sub):
    wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
    res = {}
    for sn in wb.sheetnames:
        if sn_sub.lower() in sn.lower():
            ws = wb[sn]
            res[sn] = [list(r[:40]) for _, r in zip(range(300), ws.iter_rows(values_only=True))]
    wb.close()
    return res

# A02 Figure 5
p = BASE / "A02" / "41467_2025_64361_MOESM6_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "Figure 5").items():
        out.append(f"=== A02 [{sn}] ===")
        for ri in range(1, min(14, len(rows)+1)):
            if any(x is not None for x in rows[ri-1][:10]):
                out.append(f"  r{ri}: {rows[ri-1][:10]}")

# A08 Fig. 3i
p = BASE / "A08" / "41467_2026_79002_MOESM4_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "3i").items():
        out.append(f"=== A08 [{sn}] ===")
        for ri in range(1, min(12, len(rows)+1)):
            if any(x is not None for x in rows[ri-1][:12]):
                out.append(f"  r{ri}: {rows[ri-1][:10]}")

# A25 Figure 1g
p = BASE / "A25" / "41592_2023_1997_MOESM7_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "1g").items():
        out.append(f"=== A25 [{sn}] rows={len(rows)} ===")
        for ri in (1, 2, 3, 52, 53, 54, 100):
            if ri-1 < len(rows): out.append(f"  r{ri}: {rows[ri-1][:8]}")

# B09 Figure 26c
p = BASE / "B09" / "41557_2024_1480_MOESM10_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "26c").items():
        out.append(f"=== B09 [{sn}] rows={len(rows)} ===")
        for ri in (1, 2, 3, 4, 5, 100, 101):
            if ri-1 < len(rows): out.append(f"  r{ri}: {rows[ri-1][:8]}")

# B10 Figure1 vs Figure S2
p = BASE / "B10" / "41392_2026_2758_MOESM2_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "Figure1").items():
        out.append(f"=== B10 [{sn}] ===")
        for ri in range(1, min(11, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:18]}")
    for sn, rows in get_rows(p, "S2").items():
        out.append(f"=== B10 [{sn}] ===")
        for ri in range(1, min(11, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:10]}")

# B17 Fig.4H
p = BASE / "B17" / "41467_2026_75822_MOESM6_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "4H").items():
        out.append(f"=== B17 [{sn}] ===")
        for ri in range(1, min(13, len(rows)+1)):
            if any(x is not None for x in rows[ri-1][:10]):
                out.append(f"  r{ri}: {rows[ri-1][:10]}")

# B18 fig.4b 20% vs 30% strain ratio
p = BASE / "B18" / "44160_2022_167_MOESM3_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "4b").items():
        out.append(f"=== B18 [{sn}] ===")
        for ri in range(1, min(12, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:18]}")

# B23 Fig3b
p = BASE / "B23" / "41467_2026_74219_MOESM5_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "3b").items():
        out.append(f"=== B23 [{sn}] ===")
        for ri in (1, 2, 3, 4, 5, 6, 50, 100):
            if ri-1 < len(rows): out.append(f"  r{ri}: {rows[ri-1][:14]}")

# B25 MOESM8 Figure3
p = BASE / "B25" / "41467_2025_62448_MOESM8_ESM.xlsx"
if p.exists():
    for sn, rows in get_rows(p, "Figure3").items():
        out.append(f"=== B25 [{sn}] ===")
        for ri in range(1, min(15, len(rows)+1)):
            if any(x is not None for x in rows[ri-1][:14]):
                out.append(f"  r{ri}: {rows[ri-1][:14]}")

Path.home().joinpath("adv10_excel_era/adv10_final12.txt").write_text("\n".join(out), encoding="utf-8")
print("Wrote", len(out), "lines")

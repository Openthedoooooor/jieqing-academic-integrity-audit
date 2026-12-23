#!/usr/bin/env python3
import openpyxl, json, math, re
from pathlib import Path

BASE = Path.home() / "adv10_excel_era" / "data"
out = []

def load_s(p, sn_sub=None):
    wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
    res = {}
    for sn in wb.sheetnames:
        if sn_sub is None or sn_sub.lower() in sn.lower():
            ws = wb[sn]
            res[sn] = [list(r[:40]) for _, r in zip(range(120), ws.iter_rows(values_only=True))]
    wb.close()
    return res

# A03: MOESM12 Fig. 1h G18, E20, G21
p = BASE / "A03" / "41589_2024_1776_MOESM12_ESM.xlsx"
if p.exists():
    s = load_s(p)
    sn = list(s.keys())[0]
    rows = s[sn]
    out.append(f"=== A03 MOESM12 [{sn}] ===")
    for ri in (16, 17, 18, 19, 20, 21):
        if ri-1 < len(rows): out.append(f"  r{ri}: {rows[ri-1][:10]}")

# A04: MOESM4 Extended Data Fig.3g
p = BASE / "A04" / "41588_2025_2253_MOESM4_ESM.xlsx"
if p.exists():
    s = load_s(p, "3g")
    for sn, rows in s.items():
        out.append(f"=== A04 MOESM4 [{sn}] ===")
        for ri in range(1, min(16, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:11]}")

# A05: Supplementary Fig.11B
p = BASE / "A05" / "41467_2025_58059_MOESM4_ESM.xlsx"
if p.exists():
    s = load_s(p, "11B")
    for sn, rows in s.items():
        out.append(f"=== A05 [{sn}] ===")
        for ri in [1,2,3,4,5,6,23,24,25,26]:
            if ri-1 < len(rows): out.append(f"  r{ri}: {rows[ri-1][:6]}")

# A09: Supplementary Fig.9 b & d, Supplementary Fig.14 a
p = BASE / "A09" / "z_Source data .xlsx"
if p.exists():
    s = load_s(p, "Fig.9")
    for sn, rows in s.items():
        out.append(f"=== A09 [{sn}] ===")
        for ri in range(1, min(12, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:10]}")

# B05: Figure 7 (7C)
p = BASE / "B05" / "41556_2019_352_MOESM3_ESM.xlsx"
if p.exists():
    s = load_s(p, "Figure 7")
    for sn, rows in s.items():
        out.append(f"=== B05 [{sn}] ===")
        for ri in range(24, min(30, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:12]}")

# B24: MOESM7 1.25x ratio check on enzyme pairs
p = BASE / "B24" / "41467_2025_63891_MOESM7_ESM.xlsx"
if p.exists():
    wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
    out.append(f"=== B24 MOESM7 sheets ({len(wb.sheetnames)}): {wb.sheetnames[:15]} ===")
    for sn in wb.sheetnames:
        if any(k in sn for k in ("WfGH168", "RiGH168", "VbGH168", "Pb41GH168", "Fig.2", "Fig. 2", "SEC", "HPLC")):
            ws = wb[sn]
            r0 = [list(r[:8]) for _, r in zip(range(4), ws.iter_rows(values_only=True))]
            out.append(f"  [{sn}] head: {r0[:2]}")
    wb.close()

# A02, A13, A24, A25, B10, B18 quick sheet names dump
for idx in ("A02", "A13", "A24", "A25", "B10", "B18"):
    d = BASE / idx
    files = sorted([x for x in d.glob("*.xlsx")])
    out.append(f"=== {idx} files={len(files)} ===")
    for ef in files[:3]:
        try:
            wb = openpyxl.load_workbook(ef, data_only=True, read_only=True)
            out.append(f"  {ef.name}: {wb.sheetnames[:12]}")
            wb.close()
        except Exception as e:
            out.append(f"  {ef.name}: ERR {e}")

# B24 specific check: verify exact 1.250000 ratio in MOESM7 across two enzyme sheets
p = BASE / "B24" / "41467_2025_63891_MOESM7_ESM.xlsx"
if p.exists():
    wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
    # check sheets with > 1000 rows
    big = []
    for sn in wb.sheetnames:
        ws = wb[sn]
        vals = []
        for i, r in enumerate(ws.iter_rows(values_only=True)):
            if i < 5: continue
            if i > 20: break
            vals.append(r[:6])
        if vals:
            big.append((sn, vals[:2]))
    wb.close()
    out.append(f"  B24 MOESM7 sample: {big[:4]}")

# B03 check ratio 1.01961 (blank/1.02) on Supplementary Figure 13
p = BASE / "B03" / "41467_2023_41250_MOESM3_ESM.xlsx"
if p.exists():
    s = load_s(p, "13")
    for sn, rows in s.items():
        out.append(f"=== B03 [{sn}] ===")
        for ri in range(1, min(7, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:8]}")

# B08 check Figure 4d 35C vs 55C ratio 0.95
p = BASE / "B08" / "41467_2026_74731_MOESM4_ESM.xlsx"
if p.exists():
    s = load_s(p, "4d")
    for sn, rows in s.items():
        out.append(f"=== B08 [{sn}] ===")
        for ri in range(1, min(8, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:6]}")

# B25 check TPM vs FPKM header
p = BASE / "B25" / "41467_2025_62448_MOESM3_ESM.xlsx"
if p.exists():
    s = load_s(p)
    for sn, rows in s.items():
        out.append(f"=== B25 MOESM3 [{sn}] ===")
        for ri in range(1, min(5, len(rows)+1)):
            out.append(f"  r{ri}: {rows[ri-1][:10]}")

Path.home().joinpath("adv10_excel_era/adv10_surgical.txt").write_text("\n".join(out), encoding="utf-8")
print("Wrote", len(out), "lines")

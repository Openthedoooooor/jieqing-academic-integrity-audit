#!/usr/bin/env python3
"""
BH-3 Step 8: Complete Panel-Level Zero-FP Verification of:
  1. PMID 39261719 (2024 Nat Cell Biol, 1st=Huafeng Zhang, 14th=Jingwei Ma, 15th=Ke Tang, last=Bo Huang)
     — Check ALL rows in ALL 12 workbooks where |x1 - (x2+x3)/2| <= 0.0051 (rounded 2-dp midpoint!).
     — Compute exact joint probability on Figure 1p & Figure 1q and check every other panel!
  2. PMID 31871320 (2020 Nat Cell Biol, 1st=Huafeng Zhang, 3rd=Jingwei Ma, last=Bo Huang)
     — Check exact formulas & raw values in MOESM6 R88..R96 and MOESM21 R1..R40.
"""
import json, math, os
import openpyxl
from scipy import stats

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
MANIFEST = json.load(open(os.path.join(BASE, "harvest_manifest.json"), encoding="utf-8"))
BY_PM = {p["pmid"]: p for p in MANIFEST["papers"]}

def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def check_39261719():
    p = BY_PM["39261719"]
    print("=== PMID 39261719 (2024 Nat Cell Biol) — FULL PANEL-LEVEL |x_mid - (x_a+x_c)/2| <= 0.0051 SCAN ===")
    for wp in sorted(p["excel_files"]):
        bn = os.path.basename(wp)
        wb = openpyxl.load_workbook(wp, data_only=True, read_only=True)
        for sn in wb.sheetnames:
            rows = [list(r) for r in wb[sn].iter_rows(max_row=200, max_col=20, values_only=True)]
            # Track panel headers
            cur_panel = ""
            panel_rows = []
            panels = []
            for ri, row in enumerate(rows, 1):
                joined = " ".join(str(x) for x in row if x is not None).strip()
                if joined and (joined.lower().startswith("figure") or joined.lower().startswith("extended") or joined.lower().startswith("fig")):
                    if panel_rows:
                        panels.append((cur_panel, panel_rows))
                        panel_rows = []
                    cur_panel = joined[:40]
                # Check if row has exactly 3 contiguous numbers
                nums = [(ci, v) for ci, v in enumerate(row) if is_num(v)]
                if len(nums) == 3 and nums[2][0] - nums[0][0] == 2:
                    vals = [x[1] for x in nums]
                    if len(set(round(x, 6) for x in vals)) == 3:
                        a, b, c = sorted(vals)
                        span = c - a
                        if span >= 0.08:  # non-trivial spread (>= 8 grid units at 2dp)
                            err = abs((a + c) / 2.0 - b)
                            lbl = " ".join(str(x) for x in row[:nums[0][0]] if x is not None)[:26]
                            panel_rows.append((ri, lbl, vals, round(err, 6), round(span, 4)))
            if panel_rows:
                panels.append((cur_panel, panel_rows))
            for pname, prows in panels:
                if len(prows) >= 3:
                    near_mid = [r for r in prows if r[3] <= 0.0051]
                    if len(near_mid) >= 3 and len(near_mid) / len(prows) >= 0.5:
                        # Compute exact joint prob using discrete 0.01 grid: P(|mid - (a+c)/2| <= 0.0051) <= 2 / (span*100) for Exp1 fixed, or 3*(2/(span*100)) conservative
                        p_joint_exp1 = 1.0
                        p_joint_any = 1.0
                        for r in near_mid:
                            u = max(2.0, r[4] * 100.0)
                            # Allow 1 exact + 1 half-step = 2/u for specific position (Exp1); 3*2/u = 6/u for any position
                            p_joint_exp1 *= min(0.5, 2.0 / u)
                            p_joint_any *= min(0.5, 6.0 / u)
                        # Print every row in the panel
                        print(f"\n  [{bn} :: {pname}] near-midpoint = {len(near_mid)}/{len(prows)} rows! (p_Exp1={p_joint_exp1:.2e}, p_any_pos={p_joint_any:.2e})")
                        for r in prows:
                            tag = "  <-- EXACT MID" if r[3] < 1e-6 else ("  <-- ±0.005 ROUNDED MID" if r[3] <= 0.0051 else "")
                            print(f"    R{r[0]:3d} ({r[1]:24s}) | {[round(x,4) for x in r[2]]} | err={r[3]:.5f} span={r[4]:.3f}{tag}")
        wb.close()

def check_31871320():
    p = BY_PM["31871320"]
    print("\n\n=== PMID 31871320 (2020 Nat Cell Biol) — RAW VALUES & FORMULAS IN MOESM6 & MOESM21 ===")
    for target in ("MOESM6", "MOESM21"):
        wp = [x for x in p["excel_files"] if target in x][0]
        wb_v = openpyxl.load_workbook(wp, data_only=True, read_only=True)
        wb_f = openpyxl.load_workbook(wp, data_only=False, read_only=True)
        ws_v = wb_v.active
        ws_f = wb_f.active
        print(f"\n  [{os.path.basename(wp)}]")
        ranges = [(86, 98)] if target == "MOESM6" else [(1, 10), (24, 42)]
        for r1, r2 in ranges:
            for ri in range(r1, r2 + 1):
                rv = list(ws_v.iter_rows(min_row=ri, max_row=ri, max_col=12, values_only=True))[0]
                rf = list(ws_f.iter_rows(min_row=ri, max_row=ri, max_col=12, values_only=True))[0]
                if any(x is not None for x in rv):
                    forms = [x for x in rf if isinstance(x, str) and x.startswith("=")]
                    print(f"    R{ri:3d} VAL={rv[:8]} | FORM={forms[:3]}")
        wb_v.close()
        wb_f.close()

if __name__ == "__main__":
    check_39261719()
    check_31871320()

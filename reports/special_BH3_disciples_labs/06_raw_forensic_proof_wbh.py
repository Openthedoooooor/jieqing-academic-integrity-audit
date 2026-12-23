#!/usr/bin/env python3
"""
BH-3 Step 6: Raw Cell-by-Cell Zero-FP Forensic Proof Extractor for the 7 Real WITH-Bo-Huang Papers.
Checks exact <f> formula status, sheet names, group labels, raw values, and midpoint/clone/shift
significance (rule out shared controls, integer quantization, rounding, or formula outputs!).
"""
import json
import math
import os
import re
import openpyxl
from collections import defaultdict

try:
    import xlrd
except Exception:
    xlrd = None

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
MANIFEST = json.load(open(os.path.join(BASE, "harvest_manifest.json"), encoding="utf-8"))
TRUE_WITH_BH_PMIDS = ["39261719", "31871320", "38360940", "37919525", "33432230", "29230018", "41927796"]

def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def dp(v):
    s = f"{v:.10f}".rstrip("0")
    return len(s.split(".")[1]) if "." in s else 0

def exact_midpoints_in_sheet(ws_v, ws_f, sname):
    rv = [list(r) for r in ws_v.iter_rows(max_row=160, max_col=40, values_only=True)]
    rf = [list(r) for r in ws_f.iter_rows(max_row=160, max_col=40, values_only=True)]
    hits = []
    for r_i, row in enumerate(rv):
        # Find contiguous non-formula numeric slices of length 3..6
        seg = []
        for c_i, v in enumerate(row):
            fv = rf[r_i][c_i] if r_i < len(rf) and c_i < len(rf[r_i]) else None
            is_f = isinstance(fv, str) and fv.startswith("=")
            if is_num(v) and not is_f:
                seg.append((c_i, v))
            else:
                if 3 <= len(seg) <= 6:
                    vals = [x[1] for x in seg]
                    if max(dp(x) for x in vals) >= 2 and len(set(round(x, 8) for x in vals)) >= 3:
                        for i in range(len(vals)):
                            for j in range(i+1, len(vals)):
                                for k in range(j+1, len(vals)):
                                    a, b, c = sorted([vals[i], vals[j], vals[k]])
                                    if b - a > 1e-9 and c - b > 1e-9 and abs((a + c) / 2.0 - b) < 1e-9:
                                        lbl = str(row[0] or "")[:25]
                                        hits.append((r_i+1, lbl, [round(x, 6) for x in vals], (round(a, 6), round(b, 6), round(c, 6)), max(dp(x) for x in (a,b,c))))
                                        break
                                else:
                                    continue
                                break
                            else:
                                continue
                            break
                seg = []
        if 3 <= len(seg) <= 6:
            vals = [x[1] for x in seg]
            if max(dp(x) for x in vals) >= 2 and len(set(round(x, 8) for x in vals)) >= 3:
                for i in range(len(vals)):
                    for j in range(i+1, len(vals)):
                        for k in range(j+1, len(vals)):
                            a, b, c = sorted([vals[i], vals[j], vals[k]])
                            if b - a > 1e-9 and c - b > 1e-9 and abs((a + c) / 2.0 - b) < 1e-9:
                                lbl = str(row[0] or "")[:25]
                                hits.append((r_i+1, lbl, [round(x, 6) for x in vals], (round(a, 6), round(b, 6), round(c, 6)), max(dp(x) for x in (a,b,c))))
                                break
                        else:
                            continue
                        break
                    else:
                        continue
                    break
    return hits

def main():
    by_pm = {p["pmid"]: p for p in MANIFEST["papers"]}
    for pm in TRUE_WITH_BH_PMIDS:
        p = by_pm.get(pm)
        if not p:
            continue
        print(f"\n============================================================")
        print(f"PMID {pm} | {p['year']} {p['journal']} | DOI={p['doi']}")
        print(f"Title: {p['title']}")
        print(f"Workbooks: {len(p['excel_files'])}")
        print(f"============================================================")

        for wp in sorted(p["excel_files"]):
            bn = os.path.basename(wp)
            if wp.lower().endswith(".xlsx"):
                wb_v = openpyxl.load_workbook(wp, data_only=True, read_only=True)
                wb_f = openpyxl.load_workbook(wp, data_only=False, read_only=True)
                for sn in wb_v.sheetnames:
                    hits = exact_midpoints_in_sheet(wb_v[sn], wb_f[sn], sn)
                    # Check how many high-dp (>=3 dp) exact midpoints!
                    hi_hits = [h for h in hits if h[4] >= 3]
                    if len(hits) >= 2 or hi_hits:
                        print(f"\n  [{bn} :: {sn}] total_midpoints={len(hits)} (dp>=3: {len(hi_hits)})")
                        for h in (hi_hits[:10] if hi_hits else hits[:6]):
                            print(f"    Row {h[0]:3d} ({h[1]:22s}) | slice={h[2]} | EXACT [{h[3][0]}, {h[3][1]}, {h[3][2]}] (max_dp={h[4]})")
                wb_v.close()
                wb_f.close()

        # Specific checks for 38360940 (Figure 9 clones) & 41927796 (Fig 6 clones) & 33432230 (kb6)
        if pm == "38360940":
            wp = p["excel_files"][0]
            wb = openpyxl.load_workbook(wp, data_only=True, read_only=True)
            if "Figure 9" in wb.sheetnames:
                ws = wb["Figure 9"]
                print("\n  [SPECIAL CHECK: 38360940 :: Figure 9 first 12 rows]")
                for ri, row in enumerate(ws.iter_rows(max_row=12, max_col=12, values_only=True), 1):
                    print(f"    R{ri:2d}: {list(row)}")
            wb.close()

        if pm == "41927796" and xlrd:
            for wp in p["excel_files"]:
                if "MOESM8" in wp:
                    wb = xlrd.open_workbook(wp)
                    print(f"\n  [SPECIAL CHECK: 41927796 :: {os.path.basename(wp)} sheets={wb.sheet_names()}]")
                    for sn in wb.sheet_names()[:5]:
                        sh = wb.sheet_by_name(sn)
                        print(f"    Sheet {sn}:")
                        for ri in range(min(8, sh.nrows)):
                            print(f"      R{ri+1}: {[sh.cell_value(ri, ci) for ci in range(min(8, sh.ncols))]}")

        if pm == "33432230":
            for wp in p["excel_files"]:
                wb = openpyxl.load_workbook(wp, data_only=True, read_only=True)
                for sn in wb.sheetnames:
                    ws = wb[sn]
                    for ri, row in enumerate(ws.iter_rows(max_row=200, max_col=40, values_only=True), 1):
                        for ci, v in enumerate(row, 1):
                            if is_num(v) and dp(v) >= 4:
                                sv = f"{v:.10f}".rstrip("0").replace(".", "")
                                if re.search(r"(123456|234567|345678|456789|987654|876543|765432|654321)", sv):
                                    print(f"  [KB6 in 33432230] {os.path.basename(wp)}::{sn} R{ri}C{ci} = {v}")
                wb.close()

if __name__ == "__main__":
    main()

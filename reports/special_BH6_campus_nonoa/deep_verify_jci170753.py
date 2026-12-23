#!/usr/bin/env python3
"""Deep surgical raw-OOXML forensic verification of JCI170753.sdval.xlsx (PMID 38099490)."""
import json
import math
import re
import zipfile
from collections import Counter, defaultdict

import numpy as np
import openpyxl
import pymupdf
from scipy import stats

XLSX = r"d:\coding\论文审查\data\bohuang_campus_downloads\38099490_10.1172_jci170753\JCI170753.sdval.xlsx"
PDF = r"d:\coding\论文审查\data\bohuang_campus_downloads\38099490_10.1172_jci170753\pdf.pdf"

wb = openpyxl.load_workbook(XLSX, data_only=True)
wb_f = openpyxl.load_workbook(XLSX, data_only=False)

print("=== 1. EXACT docProps/core.xml ===")
with zipfile.ZipFile(XLSX) as zf:
    print(zf.read("docProps/core.xml").decode("utf-8", "ignore"))
    print("=== Raw XML sheet map ===")
    for nm in sorted(zf.namelist()):
        if nm.startswith("xl/worksheets/sheet") and nm.endswith(".xml"):
            txt = zf.read(nm).decode("utf-8", "ignore")
            n_f = len(re.findall(r"<f(?:\s[^>]*)?>", txt))
            print(f"  {nm}: {len(txt):,} bytes, <f> count = {n_f}")

print("\n=== 2. FIGURE 5B & SUPP FIG 5B: EXACT MIDPOINT CHECK (RAW XML FORMULA=0!) ===")
for sn, c1, c2, c3, start_r, end_r, grp in [
    ("Figure 5", 3, 4, 5, 3, 9, "control"),
    ("Figure 5", 6, 7, 8, 3, 9, "ddp"),
    ("Supplementary Figure 5", 4, 5, 6, 4, 10, "control"),
    ("Supplementary Figure 5", 7, 8, 9, 4, 10, "5fu"),
]:
    ws = wb[sn]
    wsf = wb_f[sn]
    exact = 0
    total = 0
    print(f"\n  [{sn} | {grp}]")
    for r in range(start_r, end_r + 1):
        a, b, c = ws.cell(r, c1).value, ws.cell(r, c2).value, ws.cell(r, c3).value
        af, bf, cf = wsf.cell(r, c1).value, wsf.cell(r, c2).value, wsf.cell(r, c3).value
        if all(isinstance(x, (int, float)) for x in (a, b, c)):
            total += 1
            err = abs(c - (a + b) / 2.0)
            is_formula = any(isinstance(x, str) and x.startswith("=") for x in (af, bf, cf))
            if err < 1e-6:
                exact += 1
            print(f"    R{r} ({ws.cell(r,2).value}): [{a}, {b}, {c}] | (a+b)/2={(a+b)/2:.9f} | err={err:.2e} | formula={is_formula}")
    print(f"  --> {exact}/{total} exact midpoints (col3 == (col1+col2)/2)")

print("\n=== 3. ALL EXACT INTEGER-OFFSET SHIFTS PRESERVING >= 5 DECIMAL DIGITS ===")
tail5 = defaultdict(list)
all_floats = []
for sn in wb.sheetnames:
    ws = wb[sn]
    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            v = ws.cell(r, c).value
            if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                all_floats.append((sn, r, c, v))
                sv = f"{abs(v):.10f}".rstrip("0")
                if "." in sv:
                    frac = sv.split(".")[1]
                    if len(frac) >= 5:
                        tail5[frac[:5]].append((sn, r, c, v))
                        if len(frac) >= 6:
                            tail5[frac].append((sn, r, c, v))

shift_hits = []
for frac, lst in tail5.items():
    if len(frac) < 6 or len(lst) < 2:
        continue
    if re.fullmatch(r"(.)\1+", frac):
        continue
    vals_seen = {}
    for sn, r, c, v in lst:
        rv = round(v, 9)
        vals_seen.setdefault(rv, []).append((sn, r, c, v))
    if len(vals_seen) >= 2:
        keys = sorted(vals_seen.keys())
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                diff = keys[j] - keys[i]
                if abs(diff - round(diff)) < 1e-6 and abs(round(diff)) >= 1:
                    shift_hits.append((frac, int(round(diff)), vals_seen[keys[i]][0], vals_seen[keys[j]][0]))

print(f"Found {len(shift_hits)} exact integer-shift pairs preserving >=6 decimal digits:")
for h in shift_hits[:30]:
    print(" ", h)

print("\n=== 4. ALL KEYBOARD/PATTERNED DECIMAL STRINGS IN FIGURE 2 & ENTIRE WORKBOOK ===")
pat = re.compile(r"(?:0123|1234|2345|3456|4567|5678|6789|9876|8765|7654|6543|5432|4321|3210)")
kb_all = []
for sn, r, c, v in all_floats:
    sv = f"{v:.10f}".rstrip("0")
    if "." in sv and len(sv.split(".")[1]) >= 5:
        frac = sv.split(".")[1]
        if re.search(r"(?:01234|12345|23456|34567|45678|56789|98765|87654|76543|65432|54321|43210)", frac):
            kb_all.append((sn, r, c, sv))
print(f"5-digit monotonic keyboard runs in decimals: {len(kb_all)}")
for k in kb_all[:30]:
    print(" ", k)

print("\n=== 5. DIGIT FREQUENCY CHECK ON FIGURE 2 (LAST 4 DECIMAL DIGITS, >= 5 dp) ===")
fig2_digits = Counter()
fig2_4dp_vals = []
for sn, r, c, v in all_floats:
    if sn != "Figure 2":
        continue
    sv = f"{abs(v):.10f}".rstrip("0")
    if "." in sv:
        frac = sv.split(".")[1]
        if len(frac) >= 5:
            fig2_4dp_vals.append(frac)
            for ch in frac:
                fig2_digits[ch] += 1
tot_d = sum(fig2_digits.values())
print(f"Figure 2 decimal strings (>=5 dp): n={len(fig2_4dp_vals)}, total digits={tot_d}")
if tot_d > 0:
    obs = [fig2_digits.get(str(d), 0) for d in range(10)]
    exp = [tot_d / 10.0] * 10
    chi2, pval = stats.chisquare(obs, exp)
    print("  Digit counts 0..9:", dict(zip(range(10), obs)))
    print(f"  Chi2 vs uniform = {chi2:.2f}, p = {pval:.3e}")

print("\n=== 6. CHECK SUPPLEMENTARY FIGURE 7 ROWS 265-282 AROUND .4201984 ===")
ws7 = wb["Supplementary Figure 7"]
for r in range(260, min(285, ws7.max_row + 1)):
    vals = [ws7.cell(r, c).value for c in range(1, min(14, ws7.max_column + 1))]
    if any(v is not None for v in vals):
        print(f"  R{r}: {vals}")

print("\n=== 7. CHECK FIGURE 2 & FIGURE 5 LEGENDS IN JCI PDF ===")
doc = pymupdf.open(PDF)
print(f"PDF pages: {len(doc)}")
for i, page in enumerate(doc):
    txt = page.get_text("text")
    if "Figure 5." in txt or "Figure 5\n" in txt:
        idx = txt.find("Figure 5")
        print(f"\n--- Page {i+1} Figure 5 caption snippet ---")
        print(txt[idx : idx + 1200])
    if "Figure 2." in txt or "Figure 2\n" in txt:
        idx = txt.find("Figure 2")
        print(f"\n--- Page {i+1} Figure 2 caption snippet ---")
        print(txt[idx : idx + 800])
doc.close()

#!/usr/bin/env python3
"""
BH-3 Step 7: Laser-precise Raw OOXML + Exact Binomial/Permutation Verification
of the [M-d, M, M+d] symmetric midpoint signature in:
  - PMID 39261719 (2024 Nat Cell Biol, 1st=Huafeng Zhang, creator='zhang huafeng')
  - PMID 31871320 (2020 Nat Cell Biol, 1st=Huafeng Zhang, creator='huafeng zhang')
  - PMID 37919525 (2023 Nat Immunol, 1st=Li Zhou, lastModifiedBy='Bo Huang')
Also inspects raw XML <f> formula count directly from ZIP sheet*.xml (not just openpyxl).
"""
import math
import os
import re
import zipfile
import json
import openpyxl
from scipy import stats

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
MANIFEST = json.load(open(os.path.join(BASE, "harvest_manifest.json"), encoding="utf-8"))
BY_PM = {p["pmid"]: p for p in MANIFEST["papers"]}

def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def count_raw_xml_f_tags(xlsx_path):
    tot = 0
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            for nm in zf.namelist():
                if re.match(r"xl/worksheets/sheet\d+\.xml$", nm, re.I):
                    txt = zf.read(nm).decode("utf-8", "ignore")
                    tot += len(re.findall(r"<f(?:\s|>)", txt))
    except Exception:
        pass
    return tot

def inspect_n3_midpoints(pmid, target_files=None):
    p = BY_PM[pmid]
    print(f"\n==================================================================")
    print(f"EXACT n=3 MIDPOINT AUDIT: PMID {pmid} ({p['year']} {p['journal']})")
    print(f"DOI: {p['doi']} | Title: {p['title']}")
    print(f"==================================================================")

    total_n3_rows = 0
    exact_n3_hits = 0
    sum_expected = 0.0
    total_raw_f = 0

    for wp in sorted(p["excel_files"]):
        bn = os.path.basename(wp)
        if not wp.lower().endswith(".xlsx"):
            continue
        f_cnt = count_raw_xml_f_tags(wp)
        total_raw_f += f_cnt
        wb = openpyxl.load_workbook(wp, data_only=True, read_only=True)
        ws_hits = []
        ws_n3 = 0
        for sn in wb.sheetnames:
            ws = wb[sn]
            rows = [list(r) for r in ws.iter_rows(max_row=200, max_col=25, values_only=True)]
            for ri, row in enumerate(rows):
                # Contiguous numeric slice
                seg = []
                def flush_seg(seg):
                    nonlocal total_n3_rows, exact_n3_hits, sum_expected, ws_n3
                    if len(seg) == 3:
                        vals = [x[1] for x in seg]
                        # Exclude trivial integers/zeros/all-equal
                        if len(set(round(x, 8) for x in vals)) == 3:
                            a, b, c = sorted(vals)
                            # Quantization unit q (0.01 for 2dp, 0.001 for 3dp, 0.0001 for 4dp)
                            dps = [len(f"{x:.8f}".rstrip("0").split(".")[1]) if "." in f"{x:.8f}".rstrip("0") else 0 for x in vals]
                            mx_dp = max(dps)
                            if mx_dp >= 2:
                                span_units = max(1.0, (c - a) * (10 ** mx_dp))
                                # Null probability that the 3rd value hits exact midpoint (a+c)/2
                                # on the discrete grid of width (c-a): conservatively 3 / span_units (any of 3 positions!)
                                p_null_row = min(0.5, 3.0 / span_units)
                                total_n3_rows += 1
                                ws_n3 += 1
                                sum_expected += p_null_row
                                if abs((a + c) / 2.0 - b) < 1e-8:
                                    exact_n3_hits += 1
                                    # Find nearest label left of seg or header above
                                    lbl = ""
                                    for lc in range(seg[0][0] - 1, -1, -1):
                                        if row[lc] is not None and str(row[lc]).strip():
                                            lbl = str(row[lc]).strip()[:22]
                                            break
                                    ws_hits.append((sn, ri + 1, lbl, vals, round(b - a, 6), mx_dp, round(span_units, 1)))
                for ci, v in enumerate(row):
                    if is_num(v):
                        seg.append((ci, v))
                    else:
                        flush_seg(seg)
                        seg = []
                flush_seg(seg)
        wb.close()
        if ws_hits or (target_files and any(tf in bn for tf in target_files)):
            print(f"\n  File: {bn} | raw_xml_<f>={f_cnt} | n=3 rows={ws_n3} | EXACT [M-d,M,M+d]={len(ws_hits)}")
            for h in ws_hits[:12]:
                print(f"    {h[0]} R{h[1]:3d} ({h[2]:20s}) | raw={[round(x,6) for x in h[3]]} | delta=±{h[4]} ({h[6]} grid units, {h[5]} dp)")

    # Conservative Poisson / binomial p-value vs exact discrete-grid null
    if total_n3_rows > 0:
        p_avg = sum_expected / total_n3_rows
        pv = stats.binomtest(exact_n3_hits, total_n3_rows, p_avg, alternative="greater").pvalue
        print(f"\n  >>> SUMMARY PMID {pmid}: total_raw_<f>={total_raw_f} | exact_n3_midpoints = {exact_n3_hits}/{total_n3_rows} ({100*exact_n3_hits/total_n3_rows:.1f}%)")
        print(f"  >>> Expected under discrete-grid null = {sum_expected:.2f} ({100*p_avg:.2f}%) | EXACT Binomial p = {pv:.3e}")

def dump_moesm2_block():
    """Dump exact rows 118..136 of 39261719 MOESM2_ESM.xlsx with column headers."""
    p = BY_PM["39261719"]
    wp = [x for x in p["excel_files"] if "MOESM2_ESM" in x][0]
    wb = openpyxl.load_workbook(wp, data_only=True, read_only=True)
    ws = wb.active
    print("\n\n=== EXACT DUMP: PMID 39261719 :: MOESM2_ESM.xlsx Rows 118..136 ===")
    for ri, row in enumerate(ws.iter_rows(min_row=118, max_row=136, max_col=12, values_only=True), 118):
        if any(x is not None for x in row):
            print(f"  R{ri:3d}: {list(row)}")
    wb.close()

if __name__ == "__main__":
    inspect_n3_midpoints("39261719", ["MOESM2", "MOESM11"])
    dump_moesm2_block()
    inspect_n3_midpoints("31871320", ["MOESM6", "MOESM11", "MOESM21"])
    inspect_n3_midpoints("37919525", ["MOESM3"])

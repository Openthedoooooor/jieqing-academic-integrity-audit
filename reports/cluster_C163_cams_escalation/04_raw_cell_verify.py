#!/usr/bin/env python3
"""
Targeted 0%-FP Raw-Evidence Verification on ALL high-priority C163 candidates.
Prints exact headers, surrounding rows/columns, raw <f> formulas, and stats (scipy.stats).
"""
import json, math, os, zipfile, xml.etree.ElementTree as ET
import openpyxl, xlrd

BASE = os.path.expanduser("~/audit_C163_cams_escalation")
DL = os.path.join(BASE, "downloads")


def dump_xlsx_cols(path, sheet_name, cols, r_start, r_end, label=""):
    print(f"\n--- {label}: {os.path.basename(path)} :: {sheet_name} R{r_start}:R{r_end} C{cols} ---")
    wb_v = openpyxl.load_workbook(path, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(path, data_only=False, read_only=True)
    if sheet_name not in wb_v.sheetnames:
        print(f"  (sheet not found; available={wb_v.sheetnames[:15]})")
        wb_v.close(); wb_f.close()
        return
    ws_v = wb_v[sheet_name]
    ws_f = wb_f[sheet_name]
    rows_v = [r for i, r in enumerate(ws_v.iter_rows(values_only=True), 1) if r_start <= i <= r_end]
    rows_f = [r for i, r in enumerate(ws_f.iter_rows(values_only=True), 1) if r_start <= i <= r_end]
    for offset, (rv, rf) in enumerate(zip(rows_v, rows_f)):
        rn = r_start + offset
        parts = []
        for c in cols:
            ci = c - 1
            vv = rv[ci] if ci < len(rv) else None
            ff = rf[ci] if ci < len(rf) else None
            fstr = f" [F:{ff}]" if (isinstance(ff, str) and ff.startswith("=")) else ""
            parts.append(f"C{c}={repr(vv)}{fstr}")
        print(f"  R{rn:03d}: " + " | ".join(parts))
    wb_v.close(); wb_f.close()


def check_kb_per_sheet(path):
    ASC = {12, 23, 34, 45, 56, 67, 78, 89}
    from scipy import stats
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    print(f"\n--- KB_PER_SHEET: {os.path.basename(path)} ---")
    for sn in wb.sheetnames:
        ws = wb[sn]
        tot, asc = 0, 0
        samp = []
        for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
            if ri > 1500: break
            for ci, x in enumerate(row[:60], 1):
                if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and x != 0:
                    s = f"{abs(x):.10f}".rstrip("0")
                    if "." in s and len(s.split(".")[1]) == 2:
                        f2 = int(round((abs(x) - math.floor(abs(x))) * 100)) % 100
                        tot += 1
                        if f2 in ASC:
                            asc += 1
                            if len(samp) < 10: samp.append(f"R{ri}C{ci}:{x}")
        if tot >= 15:
            p = float(stats.binomtest(asc, tot, 0.08, alternative="greater").pvalue)
            print(f"  {sn:20s}: {asc:3d}/{tot:3d} ({100*asc/tot:5.1f}%) p={p:.2e}  {samp[:6]}")
    wb.close()


# [1] arm1_bing_cui 10.1038/s41467-023-43548-w (PMC10667515)
p1 = os.path.join(DL, "arm1_bing_cui/PMC10667515/41467_2023_43548_MOESM4_ESM.xlsx")
if os.path.exists(p1):
    check_kb_per_sheet(p1)
    dump_xlsx_cols(p1, "Fig.2", [1,2,3,4,8,9,10], 1, 16, "[1] Bing Cui 2023 Fig.2 clone")
    dump_xlsx_cols(p1, "Fig.5", [5,6,7,8,9,10], 30, 38, "[1] Bing Cui 2023 Fig.5 clone")

# [3] arm1_bing_cui 10.1038/s41467-020-20107-1 (PMC7725785)
p3 = os.path.join(DL, "arm1_bing_cui/PMC7725785/41467_2020_20107_MOESM4_ESM.xlsx")
if os.path.exists(p3):
    dump_xlsx_cols(p3, "Fig 1.data", [1,9,10,11,12,16,17,18,19], 1, 14, "[3] Bing Cui 2020 Fig 1g vs 1h Spleen vs LN")

# [14] arm2_cams_ibms_ring3 Ye Zhang 2025 10.1038/s42003-025-08309-z (PMC12145428)
p14 = os.path.join(DL, "arm2_cams_ibms_ring3/PMC12145428/42003_2025_8309_MOESM4_ESM.xlsx")
if os.path.exists(p14):
    dump_xlsx_cols(p14, "Myocardial injury", [1,2,3,4,7,8,9,10], 1, 20, "[14] Ye Zhang 2025 Myocardial injury")
    dump_xlsx_cols(p14, "Qpcr", [1,2,3,4,5,6,7,8,9,10], 12, 24, "[14] Ye Zhang 2025 Qpcr midpoints")

# [19] arm2_cams_imm_ring3 Xiaohui Liu 2026 10.1038/s41467-026-70638-2 (PMC13150024)
p19 = os.path.join(DL, "arm2_cams_imm_ring3/PMC13150024/41467_2026_70638_MOESM4_ESM.xlsx")
if os.path.exists(p19):
    dump_xlsx_cols(p19, "SFig.2", [8,9,10,11,16,17,18,19,33,34,35,36], 1, 18, "[19] Xiaohui Liu 2026 SFig.2 midpoints")
    dump_xlsx_cols(p19, "SFig.5", [1,2,3,4,5,6], 1, 16, "[19] Xiaohui Liu 2026 SFig.5 0.987654")

# [9] arm1_yao_ma 10.1038/s41467-026-73944-x (PMC13396238)
p9 = os.path.join(DL, "arm1_yao_ma/PMC13396238/41467_2026_73944_MOESM6_ESM.xlsx")
if os.path.exists(p9):
    check_kb_per_sheet(p9)

# [6] arm1_yanni_ma 10.1038/s41467-025-63700-y (PMC12480842)
p6_7 = os.path.join(DL, "arm1_yanni_ma/PMC12480842/41467_2025_63700_MOESM7_ESM.xlsx")
if os.path.exists(p6_7):
    dump_xlsx_cols(p6_7, "Fig.2l", [1,2,3,4,5,6,7,8], 1, 15, "[6] Yanni Ma 2025 MOESM7 Fig.2l")

# [26] arm3_cams_ihs Xiaohong Wang 2024 10.1038/s41467-024-53601-x (PMC11522279)
p26 = os.path.join(DL, "arm3_cams_ihs/PMC11522279/41467_2024_53601_MOESM4_ESM.xlsx")
if os.path.exists(p26):
    dump_xlsx_cols(p26, "Figure 2E", [1,4,5,6,7,8,9,10], 1, 8, "[26] Xiaohong Wang 2024 Fig 2E hdr")
    dump_xlsx_cols(p26, "Figure 2E", [1,4,5,6,7,8,9,10], 85, 92, "[26] Xiaohong Wang 2024 Fig 2E R85:92")

# [33] arm3_cams_irm Saijun Fan 2026 10.1038/s41467-026-72494-6 (PMC13346918)
p33 = os.path.join(DL, "arm3_cams_irm/PMC13346918/41467_2026_72494_MOESM4_ESM.xlsx")
if os.path.exists(p33):
    dump_xlsx_cols(p33, "Fig. 4d", [1,2,3,4,5], 1, 10, "[33] Saijun Fan 2026 Fig.4d")
    dump_xlsx_cols(p33, "Fig. 4e", [1,2,3,4,5], 1, 10, "[33] Saijun Fan 2026 Fig.4e")

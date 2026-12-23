import os, json, re, zipfile, math
import openpyxl, xlrd

R = os.path.expanduser("~/adv1_top30/esm_files")

def is_num(v):
    return (not isinstance(v, bool)) and isinstance(v, (int, float)) and math.isfinite(v)

def fcount(path):
    if not path.lower().endswith(".xlsx"): return 0, {}
    tot = 0; per = {}
    with zipfile.ZipFile(path) as zf:
        for n in sorted(zf.namelist()):
            if re.match(r"xl/worksheets/sheet\d+\.xml$", n):
                c = zf.read(n).count(b"<f")
                per[os.path.basename(n)] = c
                tot += c
    return tot, per

out = {}

# #26: SI_Fig.3 inside unpacked r26
f26 = [f for f in os.listdir(os.path.join(R, "r26")) if "3" in f and ("si" in f.lower() or "fig" in f.lower()) and f.endswith(".xlsx")]
if f26:
    p = os.path.join(R, "r26", f26[0])
    wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
    ws = wb["b"]
    rows = [list(r[:15]) for i, r in enumerate(ws.iter_rows(values_only=True)) if i < 20]
    eq = sum(1 for c in range(2, 12) if c < len(rows[11]) and c < len(rows[12]) and is_num(rows[11][c]) and is_num(rows[12][c]) and abs(rows[11][c]-rows[12][c])<1e-9)
    wb.close()
    totf, perf = fcount(p)
    out["26"] = {"file": f26[0], "wb_f": totf, "r12_lbl": rows[11][:2], "r13_lbl": rows[12][:2], "C12L12_vs_C13L13": f"{eq}/10", "r12_vals": rows[11][2:7], "r13_vals": rows[12][2:7]}
else:
    out["26"] = {"files": os.listdir(os.path.join(R, "r26"))}

# #29: unz_Fig 3.xlsx & unz_Fig 6.xlsx
p29_3 = os.path.join(R, "r29", "unz_Fig 3.xlsx")
p29_6 = os.path.join(R, "r29", "unz_Fig 6.xlsx")
wb3 = openpyxl.load_workbook(p29_3, data_only=True, read_only=True)
ws3f = wb3["f"]
rows3f = [list(r[:18]) for i, r in enumerate(ws3f.iter_rows(values_only=True)) if i < 12]
eq3f = sum(1 for r in range(2, 7) for c in range(3) if is_num(rows3f[r][9+c]) and is_num(rows3f[r][12+c]) and abs(rows3f[r][9+c]-rows3f[r][12+c])<1e-9)
wb3.close()
wb6 = openpyxl.load_workbook(p29_6, data_only=True, read_only=True)
ws6c = wb6["c"]
rows6c = [list(r[:15]) for i, r in enumerate(ws6c.iter_rows(values_only=True)) if i < 20]
wb6.close()
# Count exact midpoints in Fig 6c (rows with 3 replicates)
mp_exact = 0; mp_tot = 0; mp_off = []
for r_i, r in enumerate(rows6c):
    for c in range(0, len(r)-2):
        a, b, d = r[c], r[c+1], r[c+2]
        if is_num(a) and is_num(b) and is_num(d) and abs(a-b) > 1e-4:
            mp_tot += 1
            diff = d - (a+b)/2.0
            if abs(diff) < 1e-5:
                mp_exact += 1
            elif abs(abs(diff) - 0.5) < 1e-4:
                mp_off.append((r_i+1, r[0], round(diff, 6)))
out["29"] = {"f3_wb_f": fcount(p29_3)[0], "f6_wb_f": fcount(p29_6)[0], "f3_f_hdr": rows3f[:2], "f3_f_J3L7_vs_M3O7": f"{eq3f}/15",
             "f6_c_hdr": rows6c[:2], "f6_c_exact_midpoints": f"{mp_exact}/{mp_tot}", "f6_c_0.5_offsets": mp_off[:5]}

# #4: SI-Table 3 exact constant-scalar check
p4 = os.path.join(R, "r04", "41586_2018_415_MOESM3_ESM.xlsx")
wb4 = openpyxl.load_workbook(p4, data_only=True, read_only=True)
ws4 = wb4["SI-Table 3"]
r4 = [list(r[:16]) for i, r in enumerate(ws4.iter_rows(values_only=True)) if i < 65]
wb4.close()
const_genes = 0; tot_genes = 0
for row in r4[2:]:
    # Check pairs of triplets (WT vs mutant or rep ratio)
    nums = [float(x) for x in row[1:13] if is_num(x)]
    if len(nums) >= 6:
        tot_genes += 1
        # Check if any 3-val block is constant ratio to another 3-val block
        found = False
        for i in range(0, len(nums)-5, 3):
            for j in range(i+3, len(nums)-2, 3):
                a = nums[i:i+3]; b = nums[j:j+3]
                if all(abs(x)>1e-6 for x in a):
                    ratios = [y/x for x, y in zip(a, b)]
                    if max(ratios)-min(ratios) < 1e-4:
                        found = True
        if found: const_genes += 1
out["4"] = {"wb_f": fcount(p4)[0], "sheet": "SI-Table 3", "hdr": r4[:3], "row4": r4[3][:13] if len(r4)>3 else [], "const_ratio_genes": f"{const_genes}/{tot_genes}"}

# #1: Check Fig 4a PDO #4 vs PDO #5 directly in MOESM12/13/14 (.xls)
for fn in sorted(os.listdir(os.path.join(R, "r01"))):
    if fn.endswith(".xls"):
        wb1 = xlrd.open_workbook(os.path.join(R, "r01", fn))
        for sn in wb1.sheet_names():
            if "4a" in sn.lower() or "fig 4" in sn.lower() or "fig4" in sn.lower():
                ws1 = wb1.sheet_by_name(sn)
                sample = [[ws1.cell_value(r, c) for c in range(min(ws1.ncols, 10))] for r in range(min(ws1.nrows, 24))]
                flat = " ".join(str(x) for row in sample for x in row)
                if "PDO" in flat or "4" in sn:
                    # Check diff between rows 3..9 (PDO4) and 15..21 (PDO5)
                    int_diffs = 0; non100 = 0
                    if ws1.nrows >= 22 and ws1.ncols >= 9:
                        for dr in range(7):
                            for c in range(2, 9):
                                v1, v2 = ws1.cell_value(3+dr, c), ws1.cell_value(15+dr, c)
                                if is_num(v1) and is_num(v2) and abs(v1-100)>1e-6:
                                    non100 += 1
                                    d = v2 - v1
                                    if abs(d - round(d)) < 1e-4:
                                        int_diffs += 1
                    out.setdefault("1_fig4a", []).append({"file": fn, "sheet": sn, "hdr_r1": sample[0][:8], "int_tail_locked": f"{int_diffs}/{non100}", "r4": sample[3][:9] if len(sample)>3 else [], "r16": sample[15][:9] if len(sample)>15 else []})

# #22: Verify exact +90 and +300 in Fig 4f
p22 = os.path.join(R, "r22", "41590_2023_1738_MOESM8_ESM.xlsx")
wb22 = openpyxl.load_workbook(p22, data_only=True, read_only=True)
ws22 = wb22["Fig. 4f"]
r22 = [list(r[:20]) for i, r in enumerate(ws22.iter_rows(values_only=True)) if i < 20]
wb22.close()
diffs_7_9 = []
if len(r22) > 8:
    # Check Vehicle day rows
    for c in range(1, 10):
        v1 = r22[5][c] if c < len(r22[5]) else None
        v2 = r22[6][c] if c < len(r22[6]) else None
        if is_num(v1) and is_num(v2):
            diffs_7_9.append(round(v2 - v1, 6))
out["22"] = {"wb_f": fcount(p22)[0], "rows_0_9": [[x for x in r[:10]] for r in r22[:10]], "sample_step_diffs": diffs_7_9}

# #10: Check Fig 1e exact clones (120000 plants ha-1)
p10 = os.path.join(R, "r10", "41586_2024_7669_MOESM3_ESM.xlsx")
wb10 = openpyxl.load_workbook(p10, data_only=True, read_only=True)
ws10 = wb10["Fig.1e"]
r10 = [list(r[:12]) for i, r in enumerate(ws10.iter_rows(values_only=True)) if i < 15]
wb10.close()
out["10"] = {"wb_f": fcount(p10)[0], "rows_0_11": r10[:12]}

# #9: Check MOESM21 Extended Fig.7a-b vs 7e-f Day-7 row exact overlap!
p9 = os.path.join(R, "r09", "41556_2020_562_MOESM21_ESM.xlsx")
wb9 = openpyxl.load_workbook(p9, data_only=True, read_only=True)
s_ab = wb9["Extended Fig.7a-b"]
s_ef = wb9["Extended Fig.7e-f"]
rab = [list(r[:50]) for i, r in enumerate(s_ab.iter_rows(values_only=True)) if i < 20]
ref = [list(r[:50]) for i, r in enumerate(s_ef.iter_rows(values_only=True)) if i < 20]
wb9.close()
ab_nums = set()
ef_nums = set()
for rr in rab:
    for v in rr:
        if is_num(v) and v != 0: ab_nums.add(round(float(v), 5))
for rr in ref:
    for v in rr:
        if is_num(v) and v != 0: ef_nums.add(round(float(v), 5))
# Find row with Day 7
d7_ab = next((rr for rr in rab if rr and "7" in str(rr[0]) and "day" in str(rr[0]).lower()), [])
d7_ef = next((rr for rr in ref if rr and "7" in str(rr[0]) and "day" in str(rr[0]).lower()), [])
ov_d7 = sum(1 for x in d7_ab[1:] if is_num(x) and any(is_num(y) and abs(float(x)-float(y))<1e-6 for y in d7_ef[1:]))
out["9"] = {"wb_f": fcount(p9)[0], "d7_ab_hdr": rab[0][:8], "d7_ab_r": d7_ab[:10], "d7_ef_hdr": ref[0][:8], "d7_ef_r": d7_ef[:10],
            "day7_overlap_count": ov_d7, "day7_ab_len": sum(1 for x in d7_ab[1:] if is_num(x)), "total_shared_unique_vals": len(ab_nums & ef_nums)}

with open(os.path.expanduser("~/adv1_top30/step3b_patches.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2, default=str)
print("DONE step3b_patches.py")
for k, v in out.items():
    print(f"  [{k}] {json.dumps(v, ensure_ascii=False)[:220]}")

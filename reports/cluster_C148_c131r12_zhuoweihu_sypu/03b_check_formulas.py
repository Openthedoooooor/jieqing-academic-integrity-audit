import openpyxl, os

p1 = os.path.expanduser("~/audit_C148/xlsx/arm1_cams_imm_zhuowei_hu/38172124/41467_2023_44270_MOESM6_ESM.xlsx")
wb_v = openpyxl.load_workbook(p1, data_only=True, read_only=True)
wb_f = openpyxl.load_workbook(p1, data_only=False, read_only=True)
ws = wb_v["Supplementary Fig. 5 graphs"]
wsf = wb_f["Supplementary Fig. 5 graphs"]
print("=== 38172124 Supplementary Fig. 5 graphs (rows 1..30) ===")
for i, (rv, rf) in enumerate(zip(ws.iter_rows(min_row=1, max_row=30, max_col=10, values_only=True), wsf.iter_rows(min_row=1, max_row=30, max_col=10, values_only=True)), 1):
    if any(x is not None for x in rv):
        tag = "[F]" if any(isinstance(x, str) and x.startswith("=") for x in rf) else "   "
        d = [round(x, 6) if isinstance(x, float) else x for x in rv]
        print(f"R{i:2d} {tag}: {d}")
wsf5 = wb_f["Fig. 5 graphs"]
r6 = list(wsf5.iter_rows(min_row=6, max_row=6, min_col=10, max_col=10, values_only=True))[0][0]
print("38172124 Fig. 5 graphs R6C10 raw (<f>?):", repr(r6))
wb_v.close(); wb_f.close()

p2 = os.path.expanduser("~/audit_C148/xlsx/arm4_sypu_ring3/40854890/41467_2025_63198_MOESM4_ESM.xlsx")
wb_f2 = openpyxl.load_workbook(p2, data_only=False, read_only=True)
wsf2 = wb_f2["Supplementary Fig.24"]
f_cnt = sum(1 for row in wsf2.iter_rows(max_row=60, max_col=20, values_only=True) for v in row if isinstance(v, str) and v.startswith("="))
print("40854890 Supplementary Fig.24 formula count:", f_cnt)
wb_f2.close()

p3 = os.path.expanduser("~/audit_C148/xlsx/arm4_sypu_ring3/36650139/41467_2023_35895_MOESM6_ESM.xlsx")
wb_3 = openpyxl.load_workbook(p3, data_only=True, read_only=True)
for sn in ["Figure 3", "Supplementary Fig. 7"]:
    ws3 = wb_3[sn]
    print(f"=== 36650139 {sn} headers ===")
    for i, r in enumerate(ws3.iter_rows(min_row=1, max_row=3, max_col=16, values_only=True), 1):
        print(f"  R{i}: {[x for x in r if x is not None][:8]}")
wb_3.close()

import openpyxl
from scipy.stats import binom

wbp3 = "/home/auditor/audit_C144/c109_r1_nature_sd/C109_R1_ZJCH_ChengDu/41162389/41467_2025_64571_MOESM3_ESM.xlsx"
wb = openpyxl.load_workbook(wbp3, data_only=False, read_only=True)
for sn in ["Supplementary Data 32", "Supplementary Data 33"]:
    ws = wb[sn]
    rows = list(ws.iter_rows(values_only=True))
    print(f"=== {sn} ===")
    for i in range(4):
        print(f"  R{i+1}: {rows[i][:24]}")
    print("  SAMPLE MATCHING ROW (row 6):")
    for idx in (5, 15, 18):
        if idx < len(rows):
            print(f"  R{idx+1}: {rows[idx][:24]}")
wb.close()

# Binomial p-value for 25 exact 6-dp matches out of 174 (even conservatively assuming p=1e-4 per match)
print("\nBinomial P(X>=25 | n=174, p=1e-4):", binom.sf(24, 174, 1e-4))
print("Binomial P(X>=25 | n=174, p=1e-6):", binom.sf(24, 174, 1e-6))

import openpyxl, numpy as np, zipfile, re
from pathlib import Path

p = Path.home() / "audit_C177_chem_wave2/workbooks/10.1038_s41467-026-72337-4/41467_2026_72337_MOESM5_ESM.xlsx"
with zipfile.ZipFile(p) as zf:
    f_cnt = sum(
        len(re.findall(r"<f(?:\s[^>]*)?>", zf.read(n).decode("utf-8", "ignore")))
        for n in zf.namelist()
        if n.lower().startswith("xl/worksheets/sheet") and n.lower().endswith(".xml")
    )
    core = zf.read("docProps/core.xml").decode("utf-8", "ignore") if "docProps/core.xml" in zf.namelist() else ""
print("FORMULAS_TOTAL:", f_cnt)
print("CORE_CREATOR:", re.findall(r"<dc:creator[^>]*>(.*?)</dc:creator>", core))
print("CORE_LASTMOD:", re.findall(r"<cp:lastModifiedBy[^>]*>(.*?)</cp:lastModifiedBy>", core))

wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
print("SHEET_COUNT:", len(wb.sheetnames))

for s1, s2 in [("Figure S11", "Figure S12"), ("Figure S13", "Figure S14")]:
    r1 = list(wb[s1].iter_rows(values_only=True))
    r2 = list(wb[s2].iter_rows(values_only=True))
    x = np.array([float(r[1]) for r in r1[2:] if len(r) > 1 and isinstance(r[1], (int, float))])
    y = np.array([float(r[1]) for r in r2[2:] if len(r) > 1 and isinstance(r[1], (int, float))])
    n = min(len(x), len(y))
    print(f"{s1} (hdr={r1[0][:2]}) vs {s2} (hdr={r2[0][:2]}): len1={len(x)}, len2={len(y)}, max_abs_diff={np.max(np.abs(x[:n]-y[:n])):.6g}, exact_eq={int(np.sum(x[:n]==y[:n]))}/{n}, std={np.std(x[:n]):.4f}")

r5 = list(wb["Figure S5"].iter_rows(values_only=True))
r8 = list(wb["Figure S8"].iter_rows(values_only=True))
x5 = np.array([float(r[5]) for r in r5[2:] if len(r) > 5 and isinstance(r[5], (int, float))])
y8 = np.array([float(r[1]) for r in r8[2:] if len(r) > 1 and isinstance(r[1], (int, float))])
n = min(len(x5), len(y8))
print(f"Figure S5 C6 (hdr={r5[0][4:6]}) vs Figure S8 C2 (hdr={r8[0][:2]}): len1={len(x5)}, len2={len(y8)}, max_abs_diff={np.max(np.abs(x5[:n]-y8[:n])):.6g}, exact_eq={int(np.sum(x5[:n]==y8[:n]))}/{n}, std={np.std(x5[:n]):.4f}")

# Also check if S11, S12, S13, S14 have ANY other identical columns
print("\nFull 1H/125Te row count verification:")
for s in ["Figure S4", "Figure S5", "Figure S8", "Figure S9", "Figure S10", "Figure S11", "Figure S12", "Figure S13", "Figure S14"]:
    if s in wb.sheetnames:
        rows = list(wb[s].iter_rows(max_row=5, values_only=True))
        print(f"  {s}: R1={rows[0][:6]} | R2={rows[1][:6]}")
wb.close()

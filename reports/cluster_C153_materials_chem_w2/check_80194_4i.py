from pathlib import Path
import numpy as np, openpyxl

p = Path.home() / "audit_C153_materials_chem_w2/data/10.1038_s41467-026-80194-4/41467_2026_80194_MOESM6_ESM.xlsx"
wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
print("Sheets:", wb.sheetnames)
for sn in ["Fig. 4i", "Fig. 4j"]:
    if sn not in wb.sheetnames:
        continue
    ws = wb[sn]
    rows = list(ws.iter_rows(values_only=True))
    print(f"\n=== {sn} ===")
    for r in rows[:5]:
        print(" ", r[:6])
    data = []
    for r in rows[2:]:
        if r and len(r) >= 4:
            try:
                vals = [float(r[i]) for i in range(4)]
                data.append(vals)
            except Exception:
                pass
    if len(data) >= 5:
        arr = np.array(data)
        print(f"  n={len(arr)}")
        for (i, j) in [(1,2), (2,3), (1,3)]:
            rat = arr[:,i] / arr[:,j]
            print(f"  col{i+1}/col{j+1}: mean={rat.mean():.8f}, std={rat.std():.3e}, CV={rat.std()/rat.mean():.3e}")
wb.close()

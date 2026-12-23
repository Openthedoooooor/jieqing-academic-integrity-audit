import openpyxl
wb = openpyxl.load_workbook(
    "/home/auditor/audit_C144/c109_r1_nature_sd/C109_R1_ZJCH_ChengDu/41162389/41467_2025_64571_MOESM6_ESM.xlsx",
    data_only=False, read_only=True
)
ws = wb["Fig6c"]
rows = list(ws.iter_rows(values_only=True))
print("total rows:", len(rows))
print("hdr:", rows[0][:10])
hits = [(i+1, r[1], r[4], r[5]) for i, r in enumerate(rows) if i >= 2 and len(r) > 5 and r[4] is not None and r[4] == r[5] and str(r[4]) != "-"]
print("exact P_ILD==P_Asthma matches:", len(hits))
for h in hits[:20]:
    print(" ", h)
# Also check total non-empty unique rsIDs vs repeated blocks!
rsids = [r[1] for r in rows[2:] if len(r) > 1 and r[1]]
print("total rsids:", len(rsids), "unique rsids:", len(set(rsids)))
wb.close()

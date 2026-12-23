import openpyxl
for path, sheet in [
    ("/home/auditor/audit_C144/c109_r1_files/C109_R1_CIP_ZhangWangZhang/PMC11810897/d0_Table4.xlsx", "neg"),
    ("/home/auditor/audit_C144/c109_r1_files/C109_R1_CIP_ZhangWangZhang/PMC11246857/d0_Table_14.xlsx", "Table S14"),
]:
    print("=== FILE:", path.split("/")[-2], path.split("/")[-1], "::", sheet, "===")
    wb = openpyxl.load_workbook(path, data_only=False, read_only=True)
    ws = wb[sheet]
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i < 20:
            print(f"R{i+1}:", r[:12])
    wb.close()

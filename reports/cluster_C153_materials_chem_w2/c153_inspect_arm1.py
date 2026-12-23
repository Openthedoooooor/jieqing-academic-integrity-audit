import json, zipfile
from pathlib import Path
import openpyxl

BASE = Path.home() / "audit_C153_materials_chem_w2"
DATA = BASE / "data"

def dump_sheet_top(xlsx_path, sheet_name, max_r=15, max_c=16):
    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    ws = wb[sheet_name]
    print(f"\n--- {xlsx_path.name} :: [{sheet_name}] ---")
    for r_i, row in enumerate(ws.iter_rows(max_row=max_r, max_col=max_c, values_only=True), 1):
        if any(v is not None for v in row):
            vals = [f"{v:.6g}" if isinstance(v, float) else str(v)[:18] if v is not None else "" for v in row]
            print(f"  r{r_i:02d}: " + " | ".join(vals))
    wb.close()

# 1) BUCEA Chong-Chen Wang: 10.1038/s41467-024-51525-0
print("=== 1) BUCEA Chong-Chen Wang: 10.1038/s41467-024-51525-0 ===")
res = json.loads((BASE / "arm1_scan_results.json").read_text())
for r in res:
    if r["doi"] in ("10.1038/s41467-024-51525-0", "10.1038/s41467-026-80194-4", "10.1038/s41467-025-66045-8", "10.1038/s41893-026-01823-w", "10.1038/s41467-025-64955-1", "10.1038/s41467-025-57082-4"):
        print(f"\nPAPER: {r['doi']} | {r['pi_name']} ({r['author_role']}) | {r['title'][:90]}")
        for f in r["findings"][:8]:
            print(f"  {f['type']} [{f.get('sheet')}] {f.get('col_a')} vs {f.get('col_b')} | {f.get('detail')}")

# Dump actual top rows of key suspicious sheets
p_80194 = DATA / "10.1038_s41467-026-80194-4" / "41467_2026_80194_MOESM6_ESM.xlsx"
if p_80194.exists():
    dump_sheet_top(p_80194, "Fig. 4j", max_r=15, max_c=10)

p_66045 = DATA / "10.1038_s41467-025-66045-8" / "41467_2025_66045_MOESM8_ESM.xlsx"
if p_66045.exists():
    dump_sheet_top(p_66045, "Fig. S2a", max_r=10, max_c=8)
    dump_sheet_top(p_66045, "Fig. S15d", max_r=10, max_c=12)

p_51525 = list((DATA / "10.1038_s41467-024-51525-0").glob("*.xlsx"))
if p_51525:
    for r in res:
        if r["doi"] == "10.1038/s41467-024-51525-0":
            sheets = sorted({f["sheet"] for f in r["findings"] if f["type"] == "exact_midpoint_triplet"})
            for s in sheets[:3]:
                dump_sheet_top(p_51525[0], s, max_r=15, max_c=12)

p_64955 = list((DATA / "10.1038_s41467-025-64955-1").glob("*MOESM6*.xlsx"))
if p_64955:
    dump_sheet_top(p_64955[0], "S22", max_r=10, max_c=14)

p_1823 = list((DATA / "10.1038_s41893-026-01823-w").glob("*MOESM7*.xlsx"))
if p_1823:
    dump_sheet_top(p_1823[0], "Fig. 3d", max_r=10, max_c=12)

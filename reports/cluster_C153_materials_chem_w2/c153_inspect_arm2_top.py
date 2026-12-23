from pathlib import Path
import openpyxl, xlrd

BASE = Path.home() / "audit_C153_materials_chem_w2/data"

TARGETS = [
    ("10.1038_s41929-026-01601-z", "41929_2026_1601_MOESM4_ESM.xlsx", "Figure 2i", 20, 28),
    ("10.1038_s41929-026-01650-4", "41929_2026_1650_MOESM5_ESM.xlsx", "Figure 4d", 1, 12),
    ("10.1038_s44160-026-01203-4", "44160_2026_1203_MOESM6_ESM.xlsx", "Fig.5a", 1, 10),
    ("10.1038_s44160-026-01203-4", "44160_2026_1203_MOESM6_ESM.xlsx", "Fig.5b", 1, 10),
    ("10.1038_s41467-026-79294-y", "41467_2026_79294_MOESM3_ESM.xlsx", "Supplementary Fig. 22", 90, 108),
    ("10.1038_s41467-026-79598-z", "41467_2026_79598_MOESM3_ESM.xlsx", "Fig. 4h", 1, 12),
    ("10.1038_s41467-026-79395-8", "41467_2026_79395_MOESM3_ESM.xlsx", "Supplementary Fig. 19", 1, 8),
    ("10.1038_s41557-026-02283-7", "41557_2026_2283_MOESM2_ESM.xlsx", "FigS23", 1, 22),
    ("10.1038_s41557-026-02275-7", "41557_2026_2275_MOESM5_ESM.xlsx", "4e", 1, 8),
    ("10.1038_s41565-026-02309-8", "41565_2026_2309_MOESM5_ESM.xls", "Fig.4h", 1, 6),
    ("10.1038_s41929-026-01554-3", "41929_2026_1554_MOESM4_ESM.xlsx", "Fig4a", 1, 10),
    ("10.1038_s41929-026-01585-w", "41929_2026_1585_MOESM9_ESM.xlsx", "Fig_3d", 30, 36),
    ("10.1038_s41467-026-80234-z", "41467_2026_80234_MOESM4_ESM.xlsx", "Figure S21", 1, 22),
]

for ddir, fname, sheet, c1, c2 in TARGETS:
    p = BASE / ddir / fname
    print(f"\n=== {ddir} | {fname} [{sheet}] cols {c1}..{c2} ===")
    if not p.exists():
        print("  FILE MISSING")
        continue
    try:
        if fname.endswith(".xls"):
            wb = xlrd.open_workbook(str(p))
            ws = wb.sheet_by_name(sheet)
            for r in range(min(10, ws.nrows)):
                vals = [f"{ws.cell_value(r,c):.6g}" if ws.cell_type(r,c)==xlrd.XL_CELL_NUMBER else str(ws.cell_value(r,c))[:18] for c in range(c1-1, min(c2, ws.ncols))]
                print(f"  r{r+1:02d}: " + " | ".join(vals))
        else:
            wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
            ws = wb[sheet]
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=10, min_col=c1, max_col=c2, values_only=True), 1):
                if any(v is not None for v in row):
                    vals = [f"{v:.6g}" if isinstance(v, float) else str(v)[:18] if v is not None else "" for v in row]
                    print(f"  r{ri:02d}: " + " | ".join(vals))
            wb.close()
    except Exception as e:
        print(f"  ERR: {e}")

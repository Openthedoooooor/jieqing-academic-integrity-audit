import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl
import pymupdf

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs/harvest")
OUT = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs/audit_results/step5f_micro_checks.txt")
lines = []
def log(s=""):
    lines.append(str(s))

# 1. PMC9592609 Supplementary Fig 4 and Supplementary Fig 15
log("=== 1. PMC9592609 Supplementary Fig 4 & 15 ===")
d959 = BASE / "C8_3_Dali_Li_ECNU" / "PMC9592609"
log(f"Files: {[p.name for p in d959.iterdir()]}")
for pdf in d959.glob("*.pdf"):
    doc = pymupdf.open(pdf)
    for i, pg in enumerate(doc, 1):
        txt = pg.get_text("text")
        for pat in [r"Supplementary\s+Fig(?:ure)?\.?\s*15", r"Supplementary\s+Fig(?:ure)?\.?\s*4\b", r"Extended\s+Data\s+Fig(?:ure)?\.?\s*15"]:
            for m in re.finditer(pat, txt, re.I):
                log(f"  [{pdf.name} p.{i} | {pat}] " + txt[max(0, m.start()-150):m.end()+350].replace("\n", " "))
    doc.close()

# 2. PMC13470269 Fig S4.C full cols + PDF mention + Fig 6.D-F full header
log("\n=== 2. PMC13470269 Fig 6.D-F & Fig S4.C ===")
d134 = BASE / "C8_3_Dali_Li_ECNU" / "PMC13470269"
log(f"Files: {[p.name for p in d134.iterdir()]}")
xf134 = d134 / "nat_43856_2026_1598_MOESM5_ESM.xlsx"
wb = openpyxl.load_workbook(xf134, data_only=True)
ws6 = wb["Fig 6.D-F"]
log("--- Fig 6.D-F rows 1..15 & 30..41 (cols A..W) ---")
for r in list(range(1, 16)) + list(range(30, 41)):
    vals = [ws6.cell(r, c).value for c in range(1, 24)]
    if any(x is not None for x in vals):
        log(f"  R{r:2d}: {vals}")
wss4 = wb["Fig S4.C"]
log("--- Fig S4.C all rows (cols A..Z) ---")
for r in range(1, wss4.max_row + 1):
    vals = [wss4.cell(r, c).value for c in range(1, min(wss4.max_column + 1, 26))]
    if any(x is not None for x in vals):
        log(f"  R{r:2d}: {vals}")
wb.close()
for pdf in d134.glob("*.pdf"):
    doc = pymupdf.open(pdf)
    for i, pg in enumerate(doc, 1):
        txt = pg.get_text("text")
        for pat in [r"Supplementary\s+Fig(?:ure)?\.?\s*4", r"Fig\.\s*S4", r"\bSAHA\b", r"\bTSA\b", r"Fig\.\s*6"]:
            for m in re.finditer(pat, txt, re.I):
                log(f"  [{pdf.name} p.{i} | {pat}] " + txt[max(0, m.start()-120):m.end()+280].replace("\n", " "))
    doc.close()

# 3. PMC6744433 Figure 3 full cols A..K rows 13..35 + Supp Fig 1b
log("\n=== 3. PMC6744433 Figure 3 & Supplementary Figure 1b ===")
d674 = BASE / "C8_3_Dali_Li_ECNU" / "PMC6744433"
xf674 = d674 / "nat_41467_2019_11839_MOESM4_ESM.xlsx"
wb = openpyxl.load_workbook(xf674, data_only=True)
ws3 = wb["Figure 3"]
for r in range(13, 35):
    vals = [ws3.cell(r, c).value for c in range(1, 11)]
    if any(x is not None for x in vals):
        log(f"  Fig3 R{r:2d}: {vals}")
if "Supplementary Figure 1" in wb.sheetnames:
    wss1 = wb["Supplementary Figure 1"]
    for r in range(1, 25):
        vals = [wss1.cell(r, c).value for c in range(1, 12)]
        if any(x is not None for x in vals):
            log(f"  SuppFig1 R{r:2d}: {vals}")
else:
    log(f"  Sheets: {wb.sheetnames}")
wb.close()

# 4. PMC12909977 Figure 2C exact duplicate audit
log("\n=== 4. PMC12909977 Figure 2C exact value matches ===")
d129 = BASE / "C8_1_Yanan_Du_Tsinghua" / "PMC12909977"
xf129 = d129 / "nat_41467_2025_68033_MOESM6_ESM.xlsx"
wb = openpyxl.load_workbook(xf129, data_only=True)
ws2c = wb["Figure 2C"]
val_locs = {}
for r in range(3, ws2c.max_row + 1):
    for c in range(1, 4):
        v = ws2c.cell(r, c).value
        if isinstance(v, (int, float)):
            col_l = chr(64 + c)
            val_locs.setdefault(round(v, 6), []).append(f"{col_l}{r}")
for v, locs in sorted(val_locs.items(), key=lambda kv: -len(kv[1])):
    if len(locs) > 1:
        log(f"  DUP {v} -> {locs}")
wb.close()

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {OUT} ({len(lines)} lines)")

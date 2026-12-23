#!/usr/bin/env python3
import json
import os
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
import openpyxl
import xlrd

BASE = Path(os.path.expanduser("~/audit_C172_tcm_big4"))
OUT = BASE / "results" / "stage2_verify_c172.txt"
lines = []


def log(s=""):
    lines.append(s)


# 1. PMC13314964 FULL WORKBOOK AUDIT (41467_2026_72044_MOESM4_ESM.xlsx)
p1 = next(BASE.rglob("41467_2026_72044_MOESM4_ESM.xlsx"))
log("=== PMC13314964 FULL WORKBOOK AUDIT ===")
with zipfile.ZipFile(p1) as zf:
    core = zf.read("docProps/core.xml").decode("utf-8", "ignore") if "docProps/core.xml" in zf.namelist() else ""
    comments = [n for n in zf.namelist() if "comment" in n.lower()]
    f_cnt = sum(zf.read(n).count(b"<f") for n in zf.namelist() if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"))
    log(f"  <f> count: {f_cnt} | comment files: {comments}")
    log(f"  core.xml: {re.sub(r'\\s+', ' ', core)[:500]}")

wb = openpyxl.load_workbook(p1, data_only=True)
# Scan every sheet (except Figure 7 shared correlation axis check, still print if cross-group) for exact >=4-element float column matches
def is_high_dp_num(v):
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return False
    s = f"{v:.10g}"
    return ("." in s) and (len(s.split(".")[1]) >= 3)

col_vecs = []
for sn in wb.sheetnames:
    ws = wb[sn]
    for c in range(1, ws.max_column + 1):
        vals = []
        hdrs = []
        for r in range(1, ws.max_row + 1):
            v = ws.cell(r, c).value
            if r <= 3 and isinstance(v, str) and v.strip():
                hdrs.append(v.strip()[:50])
            vals.append((r, v))
        # Find contiguous runs of >=4 high-dp numbers
        run = []
        for r, v in vals:
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                run.append((r, round(float(v), 6)))
            else:
                if len(run) >= 4:
                    hp = sum(1 for _, x in run if is_high_dp_num(x))
                    if hp >= 3:
                        col_vecs.append((sn, openpyxl.utils.get_column_letter(c), run[0][0], run[-1][0], tuple(x for _, x in run), " | ".join(hdrs)))
                run = []
        if len(run) >= 4:
            hp = sum(1 for _, x in run if is_high_dp_num(x))
            if hp >= 3:
                col_vecs.append((sn, openpyxl.utils.get_column_letter(c), run[0][0], run[-1][0], tuple(x for _, x in run), " | ".join(hdrs)))

# Exact full-run matches on sheets != Figure 7
by_sig = {}
for item in col_vecs:
    by_sig.setdefault(item[4], []).append(item)

log("  --- EXACT FULL-COLUMN HIGH-DP CLONES (ALL SHEETS) ---")
for sig, grp in by_sig.items():
    if len(grp) >= 2:
        sheets = {g[0] for g in grp}
        if sheets == {"Figure 7"}:
            continue
        log(f"  MATCH ({len(grp)} cols, len={len(sig)}): {list(sig[:6])}")
        for g in grp:
            log(f"    {g[0]}!{g[1]}{g[2]}:{g[1]}{g[3]}  hdr='{g[5]}'")

# Also check Figure 3j caption in JATS XML
xp1 = next(BASE.rglob("PMC13314964.xml"))
root1 = ET.parse(xp1).getroot()
full1 = re.sub(r"\s+", " ", "".join(root1.itertext()))
log("\n  --- PMC13314964 Figure 3 caption (around 3j / TNF) ---")
for m in re.finditer(r"Fig\.?\s*3[^.]{0,80}(?:j|TNF).{0,300}", full1):
    log("    " + m.group(0)[:360])
    if len(lines) > 120:
        break

# Print full Fig. 3j & Fig. 3k area
ws3 = wb["Figure 3"]
log("\n  --- Figure 3 cols BP..BY rows 1-10 ---")
for r in range(1, 10):
    log(f"    R{r}: {[ws3.cell(r, c).value for c in range(68, min(78, ws3.max_column + 1))]}")

# Check exact core metadata for creator/modifier
wb.close()

# 2. PMC12958734 Table S7.
log("\n=== PMC12958734 Table S7. ===")
p2 = next(BASE.rglob("13020_2026_1350_MOESM5_ESM.xlsx"))
wb2 = openpyxl.load_workbook(p2, data_only=True, read_only=True)
ws2 = wb2["Table S7."]
for i, row in enumerate(ws2.iter_rows(min_row=1, max_row=8, max_col=10, values_only=True)):
    log(f"  R{i+1}: {list(row)}")
wb2.close()

# 3. PMC13339562 S3-Results & S5-Hypoxia & S5-Oncogenic
log("\n=== PMC13339562 S3-Results / S5-Hypoxia / S5-Oncogenic ===")
p3 = next(BASE.rglob("12943_2026_2661_MOESM2_ESM.xls"))
bk3 = xlrd.open_workbook(p3)
for sn in ["S3-Results", "S5-Hypoxia", "S5-Oncogenic", "S5-Metabolism"]:
    sh = bk3.sheet_by_name(sn)
    log(f"  [{sn}] ({sh.nrows}x{sh.ncols})")
    for r in range(min(5, sh.nrows)):
        log(f"    R{r}: {sh.row_values(r)[:8]}")

# 4. PMC12866375 L02 check in XML
log("\n=== PMC12866375 L02 FULL SECTION CHECK ===")
xp4 = next(BASE.rglob("PMC12866375.xml"))
root4 = ET.parse(xp4).getroot()
for sec in root4.findall(".//sec"):
    st = re.sub(r"\s+", " ", "".join(sec.itertext()))
    title = "".join(sec.find("title").itertext()) if sec.find("title") is not None else ""
    if re.search(r"\bL[- ]?02\b|\bLO2\b", st, re.I) and len(st) < 4000:
        log(f"  SEC[{title[:60]}]: ...{st[:400]}...")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {OUT} ({len(lines)} lines)")

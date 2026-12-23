import re, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
from scipy import stats

BASE = Path.home() / "audit_C158"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}

# 1. Exact stats for Qingxun Hu* PMC12583496 Figure s2l (C vs D)
p_hu = list(BASE.rglob("41467_2025_64652_MOESM4_ESM.xlsx"))[0]
with zipfile.ZipFile(p_hu) as z:
    sr = ET.fromstring(z.read("xl/worksheets/sheet101.xml"))
    cols = {"A": [], "B": [], "C": [], "D": []}
    for c in sr.findall(".//m:sheetData/m:row/m:c", NS):
        ref = c.attrib.get("r", "")
        m = re.match(r"([A-Z]+)(\d+)", ref)
        if not m: continue
        col, rn = m.group(1), int(m.group(2))
        if col in cols and rn >= 2:
            v = c.find("m:v", NS)
            if v is not None and v.text:
                cols[col].append((rn, float(v.text)))

c_all = np.array([v for _, v in cols["C"]])
c_dedup = np.array([v for rn, v in cols["C"] if rn not in (70, 71, 72, 73, 74, 75, 76)])
d_all = np.array([v for _, v in cols["D"]])
print("=== QINGXUN HU* Figure s2l STATS ===")
print(f"  Col C ALL (n={len(c_all)}): mean={c_all.mean():.6f}, sd={c_all.std(ddof=1):.6f}")
print(f"  Col C DEDUP (n={len(c_dedup)}): mean={c_dedup.mean():.6f}, sd={c_dedup.std(ddof=1):.6f}")
print(f"  Col D (n={len(d_all)}): mean={d_all.mean():.6f}, sd={d_all.std(ddof=1):.6f}")
print(f"  Welch t (ALL):   t={stats.ttest_ind(c_all, d_all, equal_var=False).statistic:.4f}, p={stats.ttest_ind(c_all, d_all, equal_var=False).pvalue:.6f}")
print(f"  Welch t (DEDUP): t={stats.ttest_ind(c_dedup, d_all, equal_var=False).statistic:.4f}, p={stats.ttest_ind(c_dedup, d_all, equal_var=False).pvalue:.6f}")

# 2. Check CQU Wei Ji PMC13260807 41467_2026_71734_MOESM3_ESM.xlsx headers
p_ji = list(BASE.rglob("41467_2026_71734_MOESM3_ESM.xlsx"))[0]
with zipfile.ZipFile(p_ji) as z:
    ss = ["".join(si.itertext()) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))] if "xl/sharedStrings.xml" in z.namelist() else []
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rm = {r.attrib["Id"]: r.attrib["Target"] for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    print("\n=== CQU Wei Ji PMC13260807 HEADERS ===")
    for sh in wb.findall(".//m:sheet", NS):
        nm = sh.attrib.get("name", "")
        if nm in ("Fig. 5k", "Supplementary Fig. 13c-i", "Supplementary Fig. 7c-i"):
            tgt = "xl/" + rm[sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]].lstrip("/").replace("xl/","")
            sr = ET.fromstring(z.read(tgt))
            hdr = []
            for c in sr.findall(".//m:sheetData/m:row/m:c", NS):
                ref = c.attrib.get("r", "")
                m = re.match(r"([A-Z]+)(\d+)", ref)
                if not m or int(m.group(2)) > 3: continue
                v = c.find("m:v", NS)
                if v is not None and v.text:
                    val = ss[int(v.text)] if c.attrib.get("t")=="s" else v.text
                    hdr.append(f"{ref}={val[:30]}")
            print(f"  [{nm}] " + " | ".join(hdr[:30]))

# 3. Check 42003_2025_7538_MOESM4_ESM.xlsx quick clone count
p_csu = list(BASE.rglob("42003_2025_7538_MOESM4_ESM.xlsx"))
if p_csu:
    with zipfile.ZipFile(p_csu[0]) as z:
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        sheets = [s.attrib.get("name","") for s in wb.findall(".//m:sheet", NS)]
        print(f"\n=== CSU Basic PMC11747120 42003_2025_7538_MOESM4_ESM.xlsx: {len(sheets)} sheets ===")
        print(f"  sheets={sheets}")

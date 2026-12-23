#!/usr/bin/env python3
"""Deep raw-evidence inspection for top C169 candidates on R2."""
import json, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
import openpyxl

work = Path("/home/auditor/audit_C169_hnu_neu_buct_njtech")

targets = [
    ("NJTech", "PMC13129103", "41467_2026_70549_MOESM5_ESM.xlsx", "Fig. S12"),
    ("BUCT", "PMC12855986", "41467_2025_67878_MOESM5_ESM.xlsx", "Figure 2a"),
    ("NJTech", "PMC13136414", "41467_2026_70738_MOESM5_ESM.xlsx", None),
    ("NJTech", "PMC13328721", "41467_2026_72523_MOESM3_ESM.xlsx", "Supplementary Fig. 8"),
    ("NJTech", "PMC13381932", "41467_2026_73466_MOESM3_ESM.xlsx", "Figure 6a"),
    ("BUCT", "PMC12905375", "41467_2026_68326_MOESM3_ESM.xlsx", "Fig. 4c"),
    ("BUCT", "PMC13454444", "41467_2026_74878_MOESM6_ESM.xls", "S5"),
    ("NEU", "PMC13522509", "41467_2026_76023_MOESM9_ESM.xlsx", "Figure 1"),
    ("HNU", "PMC13458526", "41467_2026_75018_MOESM3_ESM.xlsx", "Figure 2"),
    ("HNU", "PMC13194868", "41467_2026_71149_MOESM3_ESM.xlsx", "Fig 2b"),
    ("HNU", "PMC13194868", "41467_2026_71149_MOESM3_ESM.xlsx", "Fig 3b"),
    ("NEU", "PMC13714256", "41467_2026_77648_MOESM5_ESM.xlsx", "Figure2"),
    ("NEU", "PMC13424325", "41467_2026_75746_MOESM8_ESM.xlsx", "Fig. 3"),
]

for hub, pmcid, fname, sname in targets:
    pdir = work / "papers" / hub / pmcid
    fp = pdir / fname
    print(f"\n================ {hub} {pmcid} | {fname} | sheet={sname} ================")
    if not fp.exists():
        print("MISSING", fp)
        continue
    # Print article title & DOI
    xp = pdir / "article.xml"
    if xp.exists():
        try:
            r = ET.fromstring(xp.read_bytes())
            title = " ".join("".join(r.find(".//{*}article-title").itertext()).split())
            print("TITLE:", title[:140])
            for aid in r.findall(".//{*}article-id"):
                if aid.attrib.get("pub-id-type") in ("doi", "pmid"):
                    print(f"  {aid.attrib['pub-id-type']}: {aid.text}")
        except Exception as e:
            print("XML ERR", e)
    # Inspect workbook sheet headers & sample rows
    if fp.suffix.lower() == ".xls":
        try:
            import xlrd
            wb = xlrd.open_workbook(str(fp))
            print("SHEETS(.xls):", wb.sheet_names()[:15])
            if sname in wb.sheet_names():
                sh = wb.sheet_by_name(sname)
                for r in range(min(8, sh.nrows)):
                    vals = [sh.cell_value(r, c) for c in range(min(10, sh.ncols))]
                    print(f"    R{r+1} (c1-10): {vals}")
                if sh.ncols >= 75:
                    for r in range(min(8, sh.nrows)):
                        print(f"    R{r+1} c38={sh.cell_value(r,37)} c74={sh.cell_value(r,73)}")
        except Exception as e:
            print("XLS ERR", e)
        continue
    try:
        wb = openpyxl.load_workbook(fp, data_only=False, read_only=True)
        print("SHEETS:", wb.sheetnames[:15])
        to_show = [sname] if sname and sname in wb.sheetnames else wb.sheetnames[:6]
        for sn in to_show:
            ws = wb[sn]
            print(f"  --- Sheet '{sn}' (first 8 rows) ---")
            for idx, row in enumerate(ws.iter_rows(max_row=8, max_col=16, values_only=True)):
                if any(v is not None for v in row):
                    print(f"    R{idx+1}: {list(row)[:14]}")
            if sn == "Fig. S12":
                print("  --- Sheet 'Fig. S12' rows 1-15 cols 10-15 ---")
                for idx, row in enumerate(ws.iter_rows(min_row=1, max_row=15, min_col=10, max_col=15, values_only=True)):
                    print(f"    R{idx+1}: {list(row)}")
            if sn == "Figure 2a":
                print("  --- Sheet 'Figure 2a' rows 145-150 ---")
                for idx, row in enumerate(ws.iter_rows(min_row=145, max_row=150, max_col=12, values_only=True)):
                    print(f"    R{145+idx}: {list(row)[:10]}")
            if sn == "Fig 2b":
                print("  --- Sheet 'Fig 2b' rows 265-272 ---")
                for idx, row in enumerate(ws.iter_rows(min_row=265, max_row=272, max_col=12, values_only=True)):
                    print(f"    R{265+idx}: {list(row)[:10]}")
            if sn == "Fig. 3":
                print("  --- Sheet 'Fig. 3' rows 24-30 ---")
                for idx, row in enumerate(ws.iter_rows(min_row=24, max_row=30, max_col=12, values_only=True)):
                    print(f"    R{24+idx}: {list(row)[:10]}")
            if sn == "Figure 2":
                print("  --- Sheet 'Figure 2' rows 1-6 cols 26-33 ---")
                for idx, row in enumerate(ws.iter_rows(min_row=1, max_row=6, min_col=26, max_col=33, values_only=True)):
                    print(f"    R{idx+1}: {list(row)}")
        wb.close()
    except Exception as e:
        print("XLSX ERR", e)

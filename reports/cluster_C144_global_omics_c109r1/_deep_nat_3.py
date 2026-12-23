import json
from pathlib import Path
import openpyxl

WORK = Path.home() / "audit_C144"

# Check omics_rct_results.json if complete
p = WORK / "omics_rct_results.json"
if p.exists():
    d = json.loads(p.read_text(encoding="utf-8"))
    if "summaries" in d:
        print("=== OMICS RCT ANNOT RESULTS ===")
        print(json.dumps({"summaries": d["summaries"], "fisher": d.get("fisher_exact_tests")}, indent=2))

# Deep check Shanghai Sixth PMID 33674561 (41467_2021_21744_MOESM3_ESM.xlsx)
wbp = WORK / "c109_r1_nature_sd" / "C109_R1_SJTU6_JiaZheng" / "33674561" / "41467_2021_21744_MOESM3_ESM.xlsx"
if wbp.exists():
    print("\n=== DEEP CHECK PMID 33674561 (Nat Commun 2021) ===")
    wb = openpyxl.load_workbook(wbp, data_only=False, read_only=True)
    for sn in ["Fig1a", "Fig1d", "Fig1e"]:
        if sn in wb.sheetnames:
            ws = wb[sn]
            rows = [r[:12] for _, r in zip(range(10), ws.iter_rows(values_only=True))]
            print(f"Sheet {sn}:")
            for i, r in enumerate(rows):
                print(f"  R{i+1}: {r}")
    wb.close()

# Deep check Shanghai Sixth PMID 37591886 (41467_2023_40552_MOESM6_ESM.xlsx)
wbp2 = WORK / "c109_r1_nature_sd" / "C109_R1_SJTU6_JiaZheng" / "37591886" / "41467_2023_40552_MOESM6_ESM.xlsx"
if wbp2.exists():
    print("\n=== DEEP CHECK PMID 37591886 (Nat Commun 2023) ===")
    wb = openpyxl.load_workbook(wbp2, data_only=False, read_only=True)
    print("Sheets:", wb.sheetnames[:15])
    for sn in ["Figure.1", "Figure.2"]:
        if sn in wb.sheetnames:
            ws = wb[sn]
            rows = [r[:15] for _, r in zip(range(8), ws.iter_rows(values_only=True))]
            print(f"Sheet {sn}:")
            for i, r in enumerate(rows):
                print(f"  R{i+1}: {r}")
    wb.close()

# Deep check Zhejiang Cancer Hospital PMID 41162389 (41467_2025_64571_MOESM6_ESM.xlsx::Fig6c)
wbp3 = WORK / "c109_r1_nature_sd" / "C109_R1_ZJCH_ChengDu" / "41162389" / "41467_2025_64571_MOESM6_ESM.xlsx"
if wbp3.exists():
    print("\n=== DEEP CHECK PMID 41162389 (Nat Commun 2025) Fig6c ===")
    wb = openpyxl.load_workbook(wbp3, data_only=False, read_only=True)
    if "Fig6c" in wb.sheetnames:
        ws = wb["Fig6c"]
        for i, r in enumerate(ws.iter_rows(values_only=True)):
            if i < 15:
                print(f"  R{i+1}: {r[:10]}")
    wb.close()

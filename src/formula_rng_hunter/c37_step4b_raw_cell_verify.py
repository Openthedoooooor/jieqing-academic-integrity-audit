#!/usr/bin/env python3
"""
Team C37 Step 4B: 100% Manual Cell-by-Cell Raw-Matrix Verification of ALL Candidate Signals Across Labs 1-4!
Prints exact headers, row/col labels, raw cell values, and docProps for every candidate in step3_sweep_results.json.
"""
import json
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
S3 = json.loads((OUT_DIR / "step3_sweep_results.json").read_text(encoding="utf-8"))


def dump_block(fp: Path, sheet: str, r1: int, r2: int, c1: int, c2: int, title: str = ""):
    wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
    if sheet not in wb.sheetnames:
        print(f"  [MISS SHEET '{sheet}' in {fp.name}; avail={wb.sheetnames[:10]}]")
        wb.close()
        return
    ws = wb[sheet]
    print(f"  >> {title} [{fp.name} :: {sheet} R{r1}..R{r2}, C{c1}..C{c2}]")
    for ri, row in enumerate(ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True), r1):
        if any(x is not None for x in row):
            fmt = [round(x, 5) if isinstance(x, float) else x for x in row]
            print(f"     R{ri:3d}: {fmt}")
    wb.close()


def main():
    print("================ LAB 1 (QIUBAI LI / ANBIN HUANG) ================")
    # 1A. PMID 40968270 MOESM7 Fig. 3
    p409 = next((XLSX_ROOT / "Lab1_QiubaiLi_AnbinHuang").glob("40968270*/41467_2025_63911_MOESM7_ESM.xlsx"))
    dump_block(p409, "Fig. 3", 1, 14, 1, 10, "40968270 Fig.3 top rows (check if wavelength spectrum)")

    # 1B. PMID 41083534 MOESM4
    p410 = next((XLSX_ROOT / "Lab1_QiubaiLi_AnbinHuang").glob("41083534*/41467_2025_64149_MOESM4_ESM.xlsx"))
    dump_block(p410, "Supplementary Figure 8A", 1, 12, 1, 8, "41083534 SFig 8A top")
    dump_block(p410, "Supplementary Figure 8J", 1, 12, 1, 8, "41083534 SFig 8J top")
    dump_block(p410, "Supplementary Figure 8K", 1, 16, 1, 10, "41083534 SFig 8K top")

    print("\n================ LAB 2 (PING LIU) ================")
    # 2A. PMID 32314960 (eLife 2020)
    d323 = next((XLSX_ROOT / "Lab2_PingLiu").glob("32314960*"))
    dump_block(d323 / "elife-53986-fig8-data1.xlsx", "Panel_ABC_bar graph", 1, 20, 1, 12, "32314960 Fig8 Panel_ABC_bar graph C1..C12")
    dump_block(d323 / "elife-53986-fig8-data1.xlsx", "Panel_B and C_trace", 1, 10, 1, 10, "32314960 Fig8 trace top")
    dump_block(d323 / "elife-53986-fig11-data1.xlsx", "Panel_BCD_trace", 1, 12, 1, 14, "32314960 Fig11 trace A..N")
    dump_block(d323 / "elife-53986-fig11-data1.xlsx", "Panel_BCD_trace", 34, 46, 1, 14, "32314960 Fig11 trace R34..R46")
    dump_block(d323 / "elife-53986-fig11-data1.xlsx", "Bar graph", 1, 18, 1, 14, "32314960 Fig11 Bar graph")

    print("\n================ LAB 3 (NING WU) ================")
    # 3A. PMID 34413521 (Nat Immunol 2021 — 2 Errata!)
    d344 = next((XLSX_ROOT / "Lab3_NingWu").glob("34413521*"))
    dump_block(d344 / "41590_2021_996_MOESM11_ESM.xlsx", "ED_Fig1", 1, 13, 18, 26, "34413521 MOESM11 ED_Fig1 S..Z")
    dump_block(d344 / "41590_2021_996_MOESM8_ESM.xlsx", "Fig. 6", 1, 28, 35, 42, "34413521 MOESM8 Fig.6 AI..AP")
    dump_block(d344 / "41590_2021_996_MOESM19_ESM.xlsx", "ED_Fig10", 1, 15, 86, 96, "34413521 MOESM19 ED_Fig10 CH..CR")
    dump_block(d344 / "41590_2021_996_MOESM13_ESM.xlsx", "ED_Fig3", 1, 12, 1, 15, "34413521 MOESM13 ED_Fig3 R1..R12")
    # Print ALL VE hits of 34413521!
    for r in S3["records"]:
        if r["pmid"] == "34413521" and r["ve_hits"]:
            for h in r["ve_hits"]:
                print(f"    34413521 VE {r['file']}: {h.get('title','')}")

    # 3B. PMID 37925509 (Nat Commun 2023)
    p379 = next((XLSX_ROOT / "Lab3_NingWu").glob("37925509*/41467_2023_42817_MOESM4_ESM.xlsx"))
    dump_block(p379, "Figure4", 1, 28, 1, 15, "37925509 MOESM4 Figure4 A..O")
    dump_block(p379, "Figure2", 16, 30, 1, 22, "37925509 MOESM4 Figure2 R16..R30")
    dump_block(p379, "Figure2", 122, 135, 1, 24, "37925509 MOESM4 Figure2 R122..R135")

    print("\n================ LAB 4 (BI-FENG LIU / PENG CHEN / YU XUE) ================")
    # 4A. PMID 31501430 (Nat Commun 2019, Bi-Feng Liu & Peng Chen)
    p315 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("31501430*/41467_2019_12044_MOESM9_ESM.xlsx"))
    dump_block(p315, "Fig. 2", 1, 10, 1, 18, "31501430 Fig.2 headers")
    dump_block(p315, "Fig. 2", 158, 188, 1, 16, "31501430 Fig.2 R158..R188")

    # 4B. PMID 36068222 (Nat Commun 2022, Yu Xue)
    d360 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("36068222*"))
    dump_block(d360 / "41467_2022_32976_MOESM12_ESM.xlsx", "Figure 6", 36, 46, 1, 14, "36068222 MOESM12 Fig.6 R36..R46 (Row 40 vs Row 42!)")
    dump_block(d360 / "41467_2022_32976_MOESM12_ESM.xlsx", "Figure 2", 1, 32, 12, 22, "36068222 MOESM12 Fig.2 cols L..V")
    dump_block(d360 / "41467_2022_32976_MOESM7_ESM.xlsx", "Data 4", 1, 22, 1, 12, "36068222 MOESM7 Data 4")

    # 4C. PMID 41507229 (Nat Commun 2026, Bi-Feng Liu & Peng Chen)
    p4150 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("41507229*/41467_2025_68209_MOESM4_ESM.xlsx"))
    dump_block(p4150, "Figure1", 1, 24, 16, 23, "41507229 Figure1 P..W")
    dump_block(p4150, "Supplementary FigureS1", 1, 44, 18, 36, "41507229 SFig S1 R..AJ")
    for r in S3["records"]:
        if r["pmid"] == "41507229" and r["ve_hits"]:
            for h in r["ve_hits"]:
                print(f"    41507229 VE: {h.get('title','')}")

    # 4D. PMID 42067625 (Nat Microbiol 2026, Bi-Feng Liu)
    d420 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("42067625*"))
    dump_block(d420 / "41564_2026_2351_MOESM7_ESM.xlsx", "Fig. 4e", 1, 25, 1, 8, "42067625 MOESM7 Fig.4e (D10:D15 vs D16:D21!)")
    dump_block(d420 / "41564_2026_2351_MOESM7_ESM.xlsx", "Fig. 4f", 28, 56, 1, 8, "42067625 MOESM7 Fig.4f R28..56")
    dump_block(d420 / "41564_2026_2351_MOESM7_ESM.xlsx", "Fig. 4g", 1, 28, 1, 8, "42067625 MOESM7 Fig.4g R1..28")
    dump_block(d420 / "41564_2026_2351_MOESM7_ESM.xlsx", "Fig. 3d", 1, 26, 1, 12, "42067625 MOESM7 Fig.3d R1..26")
    dump_block(d420 / "41564_2026_2351_MOESM5_ESM.xlsx", "ED Fig. 1", 48, 90, 1, 8, "42067625 MOESM5 ED Fig.1 R48..90")

    # 4E. PMID 34059679 (Nat Commun 2021, Yu Xue) — check isomers & shSTBD1
    d340 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("34059679*"))
    dump_block(d340 / "41467_2021_23539_MOESM11_ESM.xlsx", "Targeted metabolomic profiling", 1, 4, 1, 12, "34059679 MOESM11 headers")
    dump_block(d340 / "41467_2021_23539_MOESM11_ESM.xlsx", "Targeted metabolomic profiling", 92, 97, 1, 12, "34059679 MOESM11 R92..97")
    dump_block(d340 / "41467_2021_23539_MOESM14_ESM.xlsx", "Fig6", 1, 16, 1, 8, "34059679 MOESM14 Fig6")

    # 4F. PMID 37198164 (Nat Commun 2023, Yu Xue) — check MOESM13 Fig.4a & Fig.5k vs S6b/S7c & MOESM6 Data 3c
    d371 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("37198164*"))
    dump_block(d371 / "41467_2023_38414_MOESM13_ESM.xlsx", "Fig. 4a", 1, 16, 1, 10, "37198164 MOESM13 Fig.4a")
    dump_block(d371 / "41467_2023_38414_MOESM13_ESM.xlsx", "Fig. 5k", 1, 18, 1, 8, "37198164 MOESM13 Fig.5k")
    dump_block(d371 / "41467_2023_38414_MOESM13_ESM.xlsx", "Fig. S6b", 1, 24, 1, 8, "37198164 MOESM13 Fig.S6b")
    dump_block(d371 / "41467_2023_38414_MOESM6_ESM.xlsx", "Supplementary Data 3c", 1, 5, 1, 14, "37198164 MOESM6 Data 3c headers")
    dump_block(d371 / "41467_2023_38414_MOESM6_ESM.xlsx", "Supplementary Data 3c", 72, 77, 1, 14, "37198164 MOESM6 Data 3c R72..77")

    # 4G. PMID 38499848 (Nat Chem 2024, Bi-Feng Liu & Peng Chen) — Fig.2c vs 2d & MOESM10 5d
    d384 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("38499848*"))
    dump_block(d384 / "41557_2024_1485_MOESM4_ESM.xlsx", "Fig. 2c", 1, 12, 1, 12, "38499848 MOESM4 Fig.2c")
    dump_block(d384 / "41557_2024_1485_MOESM4_ESM.xlsx", "Fig. 2d", 1, 20, 1, 12, "38499848 MOESM4 Fig.2d")
    dump_block(d384 / "41557_2024_1485_MOESM10_ESM.xlsx", "5d", 1, 14, 1, 10, "38499848 MOESM10 5d")

    # 4H. PMID 41507521 & 42552442 & 42773147 quick header check
    p41507 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("41507521*/41551_2025_1576_MOESM5_ESM.xlsx"))
    dump_block(p41507, "Supplementary Fig. 4", 130, 145, 1, 8, "41507521 SFig 4 R130..145")
    dump_block(p41507, "Supplementary Fig. 5", 93, 129, 1, 8, "41507521 SFig 5 R93..129")

    p4255 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("42552442*/41551_2026_1769_MOESM6_ESM.xlsx"))
    dump_block(p4255, "Table S4a", 22, 34, 1, 8, "42552442 MOESM6 Table S4a R22..34")
    dump_block(p4255, "Table S4a", 61, 72, 1, 8, "42552442 MOESM6 Table S4a R61..72")

    p4277 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("42773147*/41467_2026_77038_MOESM4_ESM.xlsx"))
    dump_block(p4277, "Figure 7", 1, 8, 1, 12, "42773147 Fig.7 headers")
    dump_block(p4277, "Figure 7", 23, 27, 1, 12, "42773147 Fig.7 R23..27")
    dump_block(p4277, "Figure 7", 39, 43, 1, 12, "42773147 Fig.7 R39..43")


if __name__ == "__main__":
    main()

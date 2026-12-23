"""
Step 5D: Raw cell-by-cell dump for Candidates A-K (zero assumptions, 100% raw cell verification).
"""
import json
from pathlib import Path
import openpyxl

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs")
MANI = json.load(open(OUT / "harvest_manifest.json", encoding="utf-8"))
by_key = {(p["lab_id"], p["paper_key"]): p for p in MANI["papers"]}


def find_xlsx(lab_id, pkey, substr=""):
    prec = by_key.get((lab_id, pkey))
    if not prec:
        return None
    for x in prec.get("xlsxs", []):
        if not substr or substr.lower() in Path(x).name.lower():
            if x.lower().endswith(".xlsx"):
                return x
    return None


def dump(xlsx_path, sheet_name, r1, r2, c1, c2, title=""):
    if not xlsx_path:
        print(f"[MISSING XLSX for {title}]")
        return
    print(f"\n=== {title} | {Path(xlsx_path).name} :: {sheet_name} R{r1}..R{r2} C{c1}..C{c2} ===")
    wb_v = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(xlsx_path, data_only=False, read_only=True)
    if sheet_name not in wb_v.sheetnames:
        print(f"  Missing sheet {sheet_name}; available={wb_v.sheetnames[:15]}")
        wb_v.close(); wb_f.close(); return
    ws_v, ws_f = wb_v[sheet_name], wb_f[sheet_name]
    rv_list = list(ws_v.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    rf_list = list(ws_f.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    for i, (rv, rf) in enumerate(zip(rv_list, rf_list), r1):
        out = []
        for v, f in zip(rv, rf):
            if isinstance(f, str) and f.startswith("="):
                out.append(f"{v}[F:{f}]")
            else:
                out.append(repr(v) if v is not None else "")
        if any(out):
            print(f"  R{i:03d}: " + " | ".join(out))
    wb_v.close(); wb_f.close()


# A. Yanan Du PMC10113370 Fig. 2b & LDA xenograft & Suppl Fig 3a
dump(find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC10113370", "MOESM11"), "Fig. 2b", 1, 14, 1, 22, "A1 YananDu PMC10113370 Fig.2b")
dump(find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC10113370", "MOESM11"), "Suppl. Fig. 3a", 1, 14, 1, 12, "A2 YananDu PMC10113370 SupplFig3a")
dump(find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC10113370", "MOESM7"), "LDA xenograft", 1, 22, 1, 10, "A3 YananDu PMC10113370 MOESM7 LDA")
dump(find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC10113370", "MOESM5"), "LDA xenograft", 1, 22, 1, 10, "A4 YananDu PMC10113370 MOESM5 LDA")

# B. Dali Li co-author PMC9592609 Extended Data Fig 4c & Fig 7h vs ED Fig 15c
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC9592609", "MOESM4"), "Extended Data Figure 4c", 1, 12, 1, 16, "B1 PMC9592609 ED4c")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC9592609", "MOESM4"), "Figure 7h", 1, 12, 1, 12, "B2 PMC9592609 Fig7h")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC9592609", "MOESM4"), "Extended Data Figure 15c", 1, 12, 1, 12, "B3 PMC9592609 ED15c")

# C. Dali Li PMC13031901 Fig 5!K8:L13, Supp Fig9!G4:I10, Fig 4!E37:F43, Fig 6!G74:H82
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC13031901", "MOESM7"), "Fig 5", 1, 20, 1, 14, "C1 PMC13031901 Fig 5")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC13031901", "MOESM7"), "Supplementary Fig9", 1, 16, 1, 12, "C2 PMC13031901 SuppFig9")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC13031901", "MOESM7"), "Fig 4", 35, 45, 1, 10, "C3 PMC13031901 Fig 4 R35..45")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC13031901", "MOESM7"), "Fig 6", 70, 85, 1, 10, "C4 PMC13031901 Fig 6 R70..85")

# D. Dali Li PMC13518996 Sup Fig 1c, Sup Fig 2b, Sup Fig 12b
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC13518996", "MOESM10"), "Sup Fig. 1c", 1, 35, 1, 16, "D1 PMC13518996 SupFig1c")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC13518996", "MOESM10"), "Sup Fig. 2b", 1, 40, 1, 16, "D2 PMC13518996 SupFig2b")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC13518996", "MOESM10"), "Sup Fig. 12b", 1, 22, 12, 18, "D3 PMC13518996 SupFig12b")

# E. Dali Li PMID_32393889 (Nat Cell Biol 2020) Fig 1d, Fig 4a, ED Fig 3, ED Fig 4
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMID_32393889", "MOESM3"), "Fig.1d", 28, 42, 1, 12, "E1 PMID_32393889 Fig1d")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMID_32393889", "MOESM7"), "Fig.4a", 1, 28, 1, 14, "E2 PMID_32393889 Fig4a")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMID_32393889", "MOESM12"), "Extended Data Fig.3", 1, 20, 1, 14, "E3 PMID_32393889 ED3")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMID_32393889", "MOESM14"), "Extended Data Fig.4", 115, 130, 1, 12, "E4 PMID_32393889 ED4")

# F. Dali Li PMC9452296 Nature 2022 Ext data Fig 2c vs 2d + check Fig 2g full
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC9452296", "MOESM16"), "Ext. data Fig. 2c", 1, 12, 1, 12, "F1 PMC9452296 ED2c")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC9452296", "MOESM16"), "Ext. data Fig. 2d", 1, 12, 1, 12, "F2 PMC9452296 ED2d")

# G. Dali Li co-author PMC10349869 Suppl Fig 1z
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC10349869", "MOESM15"), "Suppl. Fig. 1z", 1, 38, 1, 10, "G1 PMC10349869 SupplFig1z")

# H. Dali Li PMID_42486984 Nature 2026 Fig 3c & Fig 3g
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMID_42486984", "MOESM7"), "Fig. 3c", 1, 20, 1, 18, "H1 PMID_42486984 Fig3c")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMID_42486984", "MOESM7"), "Fig. 3g", 26, 44, 1, 12, "H2 PMID_42486984 Fig3g")

# I. Yanan Du PMC11695936 Fig S7 & Fig 3
dump(find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC11695936", "MOESM7"), "Fig. S7", 1, 20, 1, 12, "I1 PMC11695936 FigS7")
dump(find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC11695936", "MOESM7"), "Fig. 3", 1, 12, 1, 14, "I2 PMC11695936 Fig3")

# J. Yanan Du PMID_40410557 Fig 4g & Fig 5f
dump(find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMID_40410557", "MOESM10"), "Fig. 4g", 1, 28, 1, 6, "J1 PMID_40410557 Fig4g")
dump(find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMID_40410557", "MOESM10"), "Fig. 5f", 1, 45, 1, 10, "J2 PMID_40410557 Fig5f")

# K. Yang Yu sanity checks: PMC11686133 Figure 4a-c, PMC11707242 Table 9a, PMC8403220 Old-specific, PMC6744433 SuppFig1
dump(find_xlsx("C8_2_Yang_Yu_PKU3H", "PMC11686133", "MOESM4"), "Figure 4a-c", 15, 32, 1, 25, "K1 YangYu PMC11686133 Fig4a-c")
dump(find_xlsx("C8_2_Yang_Yu_PKU3H", "PMC11707242", "MOESM10"), "Table 9a_Metabolome data", 450, 455, 1, 16, "K2a YangYu PMC11707242 T9a R452")
dump(find_xlsx("C8_2_Yang_Yu_PKU3H", "PMC11707242", "MOESM10"), "Table 9a_Metabolome data", 624, 629, 1, 16, "K2b YangYu PMC11707242 T9a R626")
dump(find_xlsx("C8_3_Dali_Li_ECNU", "PMC6744433", "MOESM4"), "Supplementary Figure 1", 1, 15, 1, 8, "K3 PMC6744433 SuppFig1")

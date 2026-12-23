#!/usr/bin/env python3
"""Deep manual verification of the 9 high-priority live hits from live_hunt_final.json."""
import openpyxl
import pandas as pd
import numpy as np

TARGETS = [
    ("1_41467_2026_78104_SuppFig17", "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41467-026-78104-9/41467_2026_78104_MOESM5_ESM.xlsx", "Supplementary Fig. 17"),
    ("2a_41586_2024_8225_ED7d", "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41586-024-08225-y/41586_2024_8225_MOESM8_ESM.xlsx", "Extended Data Fig. 7d"),
    ("2b_41586_2024_8225_ED7f", "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41586-024-08225-y/41586_2024_8225_MOESM8_ESM.xlsx", "Extended Data Fig. 7f"),
    ("2c_41586_2024_8225_ED6i", "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41586-024-08225-y/41586_2024_8225_MOESM7_ESM.xlsx", "Extended Data Fig. 6i"),
    ("2d_41586_2024_8225_ED6f", "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41586-024-08225-y/41586_2024_8225_MOESM7_ESM.xlsx", "Extended Data Fig. 6f"),
    ("3_41586_2023_5767_Fig2a", "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41586-023-05767-5/41586_2023_5767_MOESM6_ESM.xlsx", "Fig. 2a"),
    ("4_41587_2025_2685_Fig1b", "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_jieqing_supp/10.1038_s41587-025-02685-x/41587_2025_2685_MOESM5_ESM.xlsx", "Fig. 1b"),
    ("5_41587_2025_2553_Fig1i", "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_jieqing_supp/10.1038_s41587-025-02553-8/41587_2025_2553_MOESM9_ESM.xlsx", "Fig.1i"),
    ("6_PMC12234773_Fig7d", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12234773/suppl/41467_2025_61587_MOESM6_ESM.xls", "Figure 7d"),
    ("7_41586_2023_6332_HIDDEN_Fig4g", "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41586-023-06332-w/41586_2023_6332_MOESM5_ESM.xlsx", "Fig. 4g"),
    ("8_41564_2025_2236_Fig4e", "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_jieqing_supp/10.1038_s41564-025-02236-9/41564_2025_2236_MOESM7_ESM.xlsx", "Fig.4e"),
    ("9_41467_2025_55903_MOESM4", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC11733290/suppl/41467_2025_55903_MOESM4_ESM.xlsx", "WT-Trypsin&Asp-N"),
    ("10_Nature2025_SuppFig11_g", "/home/auditor/10T3/paper_audit/benchmarks_real/case1_nature_2025_sourcedata/moesm4_extracted/2023-12-22794B-s4/2023-12-22794B-Source Data Supplementary Figure 11.xlsx", "g"),
]

for tag, fp, sh in TARGETS:
    print("\n" + "=" * 95)
    print(f"[{tag}] {fp} | sheet={sh}")
    try:
        df = pd.read_excel(fp, sheet_name=sh, nrows=14)
        print(f"SHAPE(first 14 rows): {df.shape}")
        print(df.iloc[:10, :12].to_string())
        if tag == "1_41467_2026_78104_SuppFig17":
            print("Headers row 0-2 cols 0..45:")
            print(df.iloc[:3, [1, 3, 5, 8, 10, 12, 15, 21, 26, 32, 37, 43]].to_string())
        if tag == "4_41587_2025_2685_Fig1b":
            df_all = pd.read_excel(fp, sheet_name=sh)
            print("Cols matching C.2 / A.7:", [c for c in df_all.columns if str(c).startswith(("C", "A"))][:15])
            if "C.2" in df_all.columns and "A.7" in df_all.columns:
                print(df_all[["C.2", "A.7"]].head(12).to_string())
        if tag == "10_Nature2025_SuppFig11_g":
            df_all = pd.read_excel(fp, sheet_name=sh)
            print("Col names around 25..34:", list(enumerate(df_all.columns))[25:35])
            print(df_all.iloc[:10, 26:32].to_string())
        if tag == "7_41586_2023_6332_HIDDEN_Fig4g":
            wb = openpyxl.load_workbook(fp, data_only=False)
            print("All sheets and states:", [(s.title, s.sheet_state) for s in wb.worksheets])
            df_all = pd.read_excel(fp, sheet_name=sh)
            print("Full hidden sheet Fig. 4g:")
            print(df_all.to_string())
        if tag == "3_41586_2023_5767_Fig2a":
            df_all = pd.read_excel(fp, sheet_name=sh)
            print("Cols 120..126 and 168..173:")
            print(df_all.iloc[:8, [0, 123, 170]].to_string())
    except Exception as e:
        print(f"ERROR: {e}")

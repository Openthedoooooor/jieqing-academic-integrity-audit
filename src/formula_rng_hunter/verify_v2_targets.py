#!/usr/bin/env python3
"""Raw-cell forensic verification of top brand-new candidates from live_hunt_v2.json (981 files)."""
import json
import openpyxl
import pandas as pd

data = json.load(open("/home/auditor/10T3/paper_audit/formula_rng_hunter/live_hunt_v2.json", "r", encoding="utf-8"))

print("=== A. THE ONLY 2 VERTICAL (col) L1 F4a_JITTER_CLONE HITS ACROSS 981 FILES ===")
for f in data["l1_findings"]:
    if f["detector"] == "F4a_JITTER_CLONE" and f.get("evidence", {}).get("orientation") == "col":
        print(f"  {f['cohort']} | {f['file']} | sh={f['sheet']} | {f['location']} | {f['summary']}")

TARGETS = [
    ("1_43587_2025_1028_ED1b", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12823430/suppl/43587_2025_1028_MOESM15_ESM.xlsx", "Extended Data Fig. 1b"),
    ("1b_43587_2025_1028_ED1d", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12823430/suppl/43587_2025_1028_MOESM15_ESM.xlsx", "Extended Data Fig. 1d"),
    ("1c_43587_2025_1028_ED1e", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12823430/suppl/43587_2025_1028_MOESM15_ESM.xlsx", "Extended Data Fig. 1e"),
    ("2_41586_2020_2223_HIDDEN_Ext", "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41586-020-2223-y/41586_2020_2223_MOESM7_ESM.xlsx", "Extended"),
    ("3_41467_2024_50754_Fig5c", "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41467-024-50754-7/41467_2024_50754_MOESM9_ESM.xlsx", "Figure 5c"),
    ("4_41467_2021_25800_Fig2c", "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41467-021-25800-3/41467_2021_25800_MOESM8_ESM.xlsx", "Fig 2c"),
    ("5_PMC13223304_Fig3", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC13223304/suppl/41467_2026_71681_MOESM16_ESM.xlsx", "Figure 3"),
    ("6_PMC7289932_TableS2", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC7289932/suppl/12284_2020_393_MOESM2_ESM.xlsx", "Table S2"),
    ("7_41586_2022_4782_MOESM7", "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41586-022-04782-2/41586_2022_4782_MOESM7_ESM.xlsx", None),
    ("8_41467_2024_48575_MOESM14", "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41467-024-48575-9/41467_2024_48575_MOESM14_ESM.xlsx", None),
    ("9_41587_2025_2685_SupFig1b", "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_jieqing_supp/10.1038_s41587-025-02685-x/41587_2025_2685_MOESM4_ESM.xlsx", "Sup Fig. 1b"),
    ("10_41467_2024_55589_Lact", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC11707114/suppl/41467_2024_55589_MOESM19_ESM.xlsx", "Lactylome"),
    ("11_43587_2022_186_MOESM9", "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s43587-022-00186-z/43587_2022_186_MOESM9_ESM.xlsx", None),
    ("12_41556_2026_1960_MOESM18", "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12945759/suppl/41556_2026_1960_MOESM18_ESM.xlsx", None),
]

# Resolve actual file paths from live_hunt_v2.json in case subdir differs
all_fps = [r["file"] for r in data["file_results"]]
def _resolve(fp):
    import os
    if os.path.isfile(fp):
        return fp
    bn = os.path.basename(fp)
    for x in all_fps:
        if os.path.basename(x) == bn:
            return x
    return fp

for tag, fp0, sh in TARGETS:
    fp = _resolve(fp0)
    print("\n" + "=" * 92)
    print(f"[{tag}] {fp} | sh={sh}")
    try:
        wb = openpyxl.load_workbook(fp, data_only=False, read_only=True)
        sheets_info = [(s.title, getattr(s, "sheet_state", "visible")) for s in wb.worksheets]
        wb.close()
        print("  SHEETS:", sheets_info[:10])
        if sh is None:
            # Find which sheet had the L1 finding
            for f in data["l1_findings"]:
                if f["file"] == fp:
                    sh = f.get("sheet") or f.get("scope")
                    print(f"  (from finding: {f['detector']} | sh={sh} | loc={f['location']})")
                    break
        df = pd.read_excel(fp, sheet_name=sh, nrows=32)
        print(f"  SHAPE(top 32): {df.shape}")
        if tag.startswith("1_43587") or tag.startswith("1b_") or tag.startswith("1c_"):
            print(df.iloc[:30, :10].to_string())
        elif tag == "4_41467_2021_25800_Fig2c":
            print(df.iloc[:15, :12].to_string())
        elif tag == "3_41467_2024_50754_Fig5c":
            print(df.iloc[:15, :15].to_string())
        elif tag == "9_41587_2025_2685_SupFig1b":
            print(df.iloc[18:30, :12].to_string())
        else:
            print(df.iloc[:10, :10].to_string())
    except Exception as e:
        print(f"  ERR: {e}")

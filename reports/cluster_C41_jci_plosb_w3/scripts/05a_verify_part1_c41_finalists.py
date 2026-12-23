#!/usr/bin/env python3
"""Step 5a: Cell-by-cell openpyxl (values + formulas) forensic verification dump for ALL
Part-1 Cluster C41 finalists across the 4 labs."""

import json
import warnings
from pathlib import Path
import openpyxl

warnings.filterwarnings("ignore")

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
X1 = BASE / "xlsx_part1"

def dump_block(path: Path, sheet_name: str, r1: int, r2: int, c1: int, c2: int, title: str, out: list):
    out.append(f"  -- {title} [{path.name} :: {sheet_name} R{r1}:{r2} C{c1}:{c2}] --")
    if not path.exists():
        out.append("    [FILE NOT FOUND]")
        return
    wb_v = openpyxl.load_workbook(path, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(path, data_only=False, read_only=True)
    if sheet_name not in wb_v.sheetnames:
        out.append(f"    [SHEET NOT FOUND; available={wb_v.sheetnames[:10]}]")
        wb_v.close(); wb_f.close()
        return
    ws_v = wb_v[sheet_name]
    ws_f = wb_f[sheet_name]
    v_rows = list(ws_v.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    f_rows = list(ws_f.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    for i, (vr, fr) in enumerate(zip(v_rows, f_rows), start=r1):
        cells_s = []
        for j, (v, f) in enumerate(zip(vr, fr), start=c1):
            if v is None and f is None:
                continue
            col_l = openpyxl.utils.get_column_letter(j)
            if isinstance(f, str) and f.startswith("="):
                cells_s.append(f"{col_l}={v!r}[F:{f}]")
            else:
                vs = f"{v:.6g}" if isinstance(v, float) else repr(v)
                cells_s.append(f"{col_l}={vs}")
        if cells_s:
            out.append(f"    R{i:03d}: " + " | ".join(cells_s[:16]))
    wb_v.close(); wb_f.close()

def main():
    out = []
    # ---------------- LAB 1: JIE ZHANG (XMU, 81925010) ----------------
    out.append("================ LAB 1: JIE ZHANG (XMU, 81925010) ================")

    out.append("\n[1.1] PMID_42192197 (Nat Neurosci 2026) — MOESM14 vs MOESM15 & MOESM17")
    d = X1 / "C41_L1_JieZhang_XMU/PMID_42192197"
    dump_block(d / "41593_2026_2317_MOESM14_ESM.xlsx", "Sheet1", 72, 82, 1, 16, "MOESM14 R72:82", out)
    dump_block(d / "41593_2026_2317_MOESM15_ESM.xlsx", "Sheet1", 25, 35, 1, 16, "MOESM15 R25:35", out)
    dump_block(d / "41593_2026_2317_MOESM17_ESM.xlsx", "Sheet1", 1, 18, 1, 12, "MOESM17 R1:18", out)

    out.append("\n[1.2] PMID_41419666 (Nat Aging 2026) — MOESM9 ExData Fig. 3 (+20/+40/+60!) & Fig. 4")
    d = X1 / "C41_L1_JieZhang_XMU/PMID_41419666"
    dump_block(d / "43587_2025_1026_MOESM9_ESM.xlsx", "ExData Fig. 3", 1, 8, 1, 18, "ExData Fig. 3 headers", out)
    dump_block(d / "43587_2025_1026_MOESM9_ESM.xlsx", "ExData Fig. 3", 48, 62, 1, 18, "ExData Fig. 3 R48:62", out)

    out.append("\n[1.3] PMID_36203054 (Nat Metab 2022) — MOESM15 (5n/5o), MOESM11 (3l,m), MOESM10 (2k-m), MOESM8 (1m), MOESM27 (E6a,b)")
    d = X1 / "C41_L1_JieZhang_XMU/PMID_36203054"
    dump_block(d / "42255_2022_643_MOESM15_ESM.xlsx", "5n", 1, 13, 1, 14, "MOESM15 5n", out)
    dump_block(d / "42255_2022_643_MOESM15_ESM.xlsx", "5o", 1, 13, 1, 16, "MOESM15 5o", out)
    dump_block(d / "42255_2022_643_MOESM11_ESM.xlsx", "3l, m", 34, 44, 1, 12, "MOESM11 3l,m R34:44", out)
    dump_block(d / "42255_2022_643_MOESM10_ESM.xlsx", "2k-m", 42, 58, 1, 10, "MOESM10 2k-m R42:58", out)
    dump_block(d / "42255_2022_643_MOESM8_ESM.xlsx", "1m", 1, 20, 1, 12, "MOESM8 1m R1:20", out)
    dump_block(d / "42255_2022_643_MOESM27_ESM.xlsx", "E6a, b", 190, 208, 1, 12, "MOESM27 E6a,b R190:208", out)

    # ---------------- LAB 2: QIANG ZOU (SJTU, 82225020) ----------------
    out.append("\n================ LAB 2: QIANG ZOU (SJTU, 82225020) ================")

    out.append("\n[2.1] PMID_41073667 (Nat Microbiol 2025) — Fig.1j/1k (1.23456!), Fig.2c/2m/2n, Fig.6b, ED_Fig.1k")
    d = X1 / "C41_L2_QiangZou_SJTU/PMID_41073667"
    dump_block(d / "41564_2025_2140_MOESM4_ESM.xlsx", "Source Data for Fig.1j", 1, 12, 1, 12, "MOESM4 Fig.1j", out)
    dump_block(d / "41564_2025_2140_MOESM4_ESM.xlsx", "Source Data for Fig.1k", 1, 12, 1, 12, "MOESM4 Fig.1k", out)
    dump_block(d / "41564_2025_2140_MOESM5_ESM.xlsx", "Source Data for Fig.2c", 1, 8, 1, 10, "MOESM5 Fig.2c", out)
    dump_block(d / "41564_2025_2140_MOESM5_ESM.xlsx", "Source Data for Fig.2m", 1, 8, 1, 10, "MOESM5 Fig.2m", out)
    dump_block(d / "41564_2025_2140_MOESM5_ESM.xlsx", "Source Data for Fig.2n", 1, 8, 1, 10, "MOESM5 Fig.2n", out)
    dump_block(d / "41564_2025_2140_MOESM9_ESM.xlsx", "Source Data for Fig.6b", 1, 15, 1, 12, "MOESM9 Fig.6b", out)
    dump_block(d / "41564_2025_2140_MOESM10_ESM.xlsx", "Source Data for ED_Fig.1k", 1, 15, 1, 12, "MOESM10 ED_Fig.1k", out)

    out.append("\n[2.2] PMC9605972 (Nat Commun 2022) — Fig S2 (B49:60==D49:60 + col5/6 int edits) & Fig2 vs Fig S3")
    d = X1 / "C41_L2_QiangZou_SJTU/PMC9605972"
    dump_block(d / "Statistical _sourceData_Fig S2.xlsx", "Sheet1", 1, 18, 1, 10, "Fig S2 R1:18", out)
    dump_block(d / "Statistical _sourceData_Fig S2.xlsx", "Sheet1", 45, 68, 1, 10, "Fig S2 R45:68", out)
    dump_block(d / "Statistical _sourceData_Fig2.xlsx", "Sheet1", 36, 46, 1, 10, "Fig2 R36:46", out)
    dump_block(d / "Statistical _sourceData_Fig S3.xlsx", "Sheet1", 36, 46, 1, 10, "Fig S3 R36:46", out)
    dump_block(d / "Statistical _sourceData_Fig2.xlsx", "Sheet1", 72, 92, 1, 10, "Fig2 R72:92", out)
    dump_block(d / "Statistical _sourceData_Fig S3.xlsx", "Sheet1", 72, 92, 1, 10, "Fig S3 R72:92", out)

    out.append("\n[2.3] PMC13262734 (JCI 2026) — SFig 14 & SFig 19")
    d = X1 / "C41_L2_QiangZou_SJTU/PMC13262734"
    dump_block(d / "jci-136-199108-s263.xlsx", "Supplemental Figure 14", 72, 88, 1, 10, "SFig 14 R72:88", out)
    dump_block(d / "jci-136-199108-s263.xlsx", "Supplemental Figure 19", 15, 26, 1, 10, "SFig 19 R15:26", out)

    out.append("\n[2.4] PMID_40781141 (Nat Cell Biol 2025) — Fig 1 & Fig 7")
    d = X1 / "C41_L2_QiangZou_SJTU/PMID_40781141"
    dump_block(d / "41556_2025_1716_MOESM3_ESM.xlsx", "Figure 1", 1, 22, 1, 10, "Fig 1 R1:22", out)
    dump_block(d / "41556_2025_1716_MOESM9_ESM.xlsx", "Figure 7", 14, 28, 1, 10, "Fig 7 R14:28", out)

    out.append("\n[2.5] PMC10761945 (Nat Commun 2024) — SFig 2 vs SFig 7")
    d = X1 / "C41_L2_QiangZou_SJTU/PMC10761945"
    dump_block(d / "41467_2023_44391_MOESM4_ESM.xlsx", "Supplementary Figure2", 14, 24, 1, 12, "SFig2 R14:24", out)
    dump_block(d / "41467_2023_44391_MOESM4_ESM.xlsx", "Supplementary Figure7", 8, 18, 1, 12, "SFig7 R8:18", out)

    # ---------------- LAB 3: DAWANG ZHOU (XMU, 81925016) ----------------
    out.append("\n================ LAB 3: DAWANG ZHOU (XMU, 81925016) ================")

    out.append("\n[3.1] PMID_29358703 (Nat Cell Biol 2018) — Fig.2 (+2.00 offset & int-prefix edits!), Fig.6 (exact 8/8!), Fig.1")
    d = X1 / "C41_L3_DawangZhou_XMU/PMID_29358703"
    dump_block(d / "41556_2017_22_MOESM3_ESM.xlsx", "Fig.2", 34, 60, 16, 30, "Fig.2 R34:60 C16:30 (P..AD)", out)
    dump_block(d / "41556_2017_22_MOESM3_ESM.xlsx", "Fig.6", 19, 34, 1, 16, "Fig.6 R19:34 C1:16", out)
    dump_block(d / "41556_2017_22_MOESM3_ESM.xlsx", "Fig.1", 1, 25, 1, 8, "Fig.1 R1:25", out)

    out.append("\n[3.2] PMC9203792 (Nat Commun 2022) — Sup Data 1 (F6_SYM_TRIPLICATE)")
    d = X1 / "C41_L3_DawangZhou_XMU/PMC9203792"
    dump_block(d / "41467_2022_31187_MOESM4_ESM.xlsx", "Sup Data 1", 1, 16, 1, 17, "Sup Data 1 R1:16 C1:17", out)

    out.append("\n[3.3] PMC9584821 (Nat Metab 2022) — MOESM4 Fig 2/6 int-tail & MOESM10 3h")
    d = X1 / "C41_L3_DawangZhou_XMU/PMC9584821"
    dump_block(d / "42255_2022_642_MOESM4_ESM.xlsx", "Figure 2", 1, 15, 1, 12, "MOESM4 Fig2 R1:15", out)
    dump_block(d / "42255_2022_642_MOESM10_ESM.xlsx", "3h", 1, 22, 1, 10, "MOESM10 3h R1:22", out)

    out.append("\n[3.4] PMC6488588 (Nat Commun 2019) — Supp Fig 5 & Fig 8")
    d = X1 / "C41_L3_DawangZhou_XMU/PMC6488588"
    dump_block(d / "41467_2019_9955_MOESM7_ESM.xlsx", "Supp. Fig. 5", 1, 16, 14, 24, "Supp Fig 5 C14:24", out)

    # ---------------- LAB 4: JIA-WEI WANG (CEMPS, 32025020) ----------------
    out.append("\n================ LAB 4: JIA-WEI WANG (CEMPS, 32025020) ================")

    out.append("\n[4.1] PMC9671898 (Nat Commun 2022) — MOESM10 Figure 1, 2, 5")
    d = X1 / "C41_L4_JiaWeiWang_CEMPS/PMC9671898"
    dump_block(d / "41467_2022_34886_MOESM10_ESM.xlsx", "Figure 1", 1, 25, 11, 28, "MOESM10 Fig 1 C11:28", out)
    dump_block(d / "41467_2022_34886_MOESM10_ESM.xlsx", "Figure 2", 1, 18, 1, 14, "MOESM10 Fig 2", out)
    dump_block(d / "41467_2022_34886_MOESM10_ESM.xlsx", "Figure 5", 1, 16, 1, 14, "MOESM10 Fig 5", out)

    out.append("\n[4.2] PMC12827465 (Nat Commun 2025) — Figure 2 vs Supp Fig 4, Figure 3, Supp Fig 5")
    d = X1 / "C41_L4_JiaWeiWang_CEMPS/PMC12827465"
    dump_block(d / "41467_2025_67587_MOESM11_ESM.xlsx", "Figure 2", 1, 14, 1, 8, "Fig 2", out)
    dump_block(d / "41467_2025_67587_MOESM11_ESM.xlsx", "Supplementary Figure 4", 1, 14, 1, 8, "SFig 4", out)
    dump_block(d / "41467_2025_67587_MOESM11_ESM.xlsx", "Figure 3", 1, 12, 1, 20, "Fig 3", out)
    dump_block(d / "41467_2025_67587_MOESM11_ESM.xlsx", "Supplementary Figure 5", 1, 18, 1, 12, "SFig 5", out)

    out.append("\n[4.3] PMC9849336 (Nat Commun 2023) — MOESM6 & MOESM13")
    d = X1 / "C41_L4_JiaWeiWang_CEMPS/PMC9849336"
    dump_block(d / "41467_2023_35966_MOESM6_ESM.xlsx", "Sheet1", 1, 24, 1, 10, "MOESM6 Sheet1", out)
    dump_block(d / "41467_2023_35966_MOESM13_ESM.xlsx", "Figure 2d", 1, 20, 1, 8, "MOESM13 Fig 2d", out)
    dump_block(d / "41467_2023_35966_MOESM13_ESM.xlsx", "Figure 5a", 1, 20, 1, 8, "MOESM13 Fig 5a", out)

    out.append("\n[4.4] PMC13136490 (Nat Commun 2026) & PMID_35318444 (Nat Plants 2022) & PMC8762864 (Genome Biol 2022)")
    d = X1 / "C41_L4_JiaWeiWang_CEMPS/PMC13136490"
    dump_block(d / "41467_2026_70563_MOESM4_ESM.xlsx", "Fig.3 e", 45, 58, 1, 10, "PMC13136490 Fig3e R45:58", out)
    dump_block(d / "41467_2026_70563_MOESM4_ESM.xlsx", "Fig.3 e", 114, 126, 1, 10, "PMC13136490 Fig3e R114:126", out)
    d = X1 / "C41_L4_JiaWeiWang_CEMPS/PMID_35318444"
    dump_block(d / "41477_2022_1110_MOESM3_ESM.xlsx", "miRNA in mutants", 1, 20, 1, 12, "PMID_35318444 miRNA mutants", out)
    d = X1 / "C41_L4_JiaWeiWang_CEMPS/PMC8762864"
    dump_block(d / "13059_2021_2598_MOESM2_ESM.xlsx", "Col-0", 1, 6, 1, 12, "PMC8762864 Col-0 headers", out)
    dump_block(d / "13059_2021_2598_MOESM2_ESM.xlsx", "Col-0", 314, 322, 8, 12, "PMC8762864 Col-0 R314:322", out)

    out_p = BASE / "results/verify_part1_c41.txt"
    out_p.write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {len(out)} lines to {out_p}")

if __name__ == "__main__":
    main()

import csv
import html
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
SRC_DIR = Path(r"d:\coding\论文审查\reports\cams_full_career_audits\fang_hua")
OUT_CN_DIR = Path(r"d:\coding\论文审查\具体案例\花芳_中国医学科学院药物研究所")
OUT_EN_DIR = Path(r"d:\coding\论文审查\case_studies\Fang_Hua_IMM_CAMS")

TABLES_DIR = OUT_CN_DIR / "tables"
FIG_CN_DIR = OUT_CN_DIR / "figures"
FIG_EN_DIR = OUT_EN_DIR / "figures"

for d in (TABLES_DIR, FIG_CN_DIR, FIG_EN_DIR):
    d.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Build sanitized zero-PII CSV tables
# ---------------------------------------------------------------------------
def build_tables():
    # (a) career_ledger_69.csv
    src_ledger = SRC_DIR / "career_ledger.csv"
    with src_ledger.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 69, f"Expected 69 rows, got {len(rows)}"

    zwh_true = sum(1 for r in rows if r["with_zhuowei_hu"] == "True")
    zwh_false = sum(1 for r in rows if r["with_zhuowei_hu"] == "False")
    print(f"Verified career_ledger_69: total={len(rows)}, with_ZWH={zwh_true}, without_ZWH={zwh_false}")

    out_ledger = TABLES_DIR / "career_ledger_69.csv"
    fieldnames = list(rows[0].keys())
    with out_ledger.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            clean = {k: html.unescape(v).strip() for k, v in r.items()}
            writer.writerow(clean)

    # (b) official_notices_6.csv
    src_notices = SRC_DIR / "official_notices.csv"
    with src_notices.open("r", encoding="utf-8-sig", newline="") as f:
        nrows = list(csv.DictReader(f))
    assert len(nrows) == 6, f"Expected 6 notices, got {len(nrows)}"

    out_notices = TABLES_DIR / "official_notices_6.csv"
    nfields = list(nrows[0].keys())
    if "scope_status" not in nfields:
        nfields.append("scope_status")
    with out_notices.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=nfields)
        writer.writeheader()
        for r in nrows:
            clean = {k: html.unescape(v).strip() for k, v in r.items()}
            if clean["article_pmid"] == "37996458":
                clean["note"] = (
                    "Author Correction (2026-02-09, PMC12887014): amends ONLY the Fig. 5p "
                    "bioluminescence image and its statistical analysis. Fig. 5n (13/14 cloned cells) "
                    "and Fig. 5S/6S/7S ascending 2-dp digit-pair defects remain unaddressed."
                )
                clean["scope_status"] = "PARTIAL_FIG5P_ONLY_EXCEL_UNADDRESSED"
            elif clean["article_pmid"] == "19654875":
                clean["scope_status"] = "FULL_RETRACTION"
            else:
                clean["scope_status"] = "STANDARD_CORRECTION"
            writer.writerow(clean)

    # (c) verified_anomalies_summary.csv
    # Covers all 5 OA Excel workbooks audited (2 confirmed L1s + 3 clean OA Excel controls,
    # one of which — 32694521 — carries the verified ICLAC v14 L2 cell-line note).
    summary_rows = [
        {
            "pmid": "37996458",
            "doi": "10.1038/s41467-023-43548-w",
            "pmcid": "PMC10667515",
            "year": 2023,
            "journal": "Nat Commun",
            "fh_role": "LAST_CO_CORR",
            "fh_pos": "21/21",
            "with_zhuowei_hu": "False",
            "cohort": "Independent (without Z.-W. Hu)",
            "excel_file": "41467_2023_43548_MOESM4_ESM.xlsx",
            "workbook_total_formulas": 2,
            "target_range_formulas": 0,
            "asc2dp_count": 131,
            "asc2dp_total": 698,
            "asc2dp_pct": 18.77,
            "asc2dp_p_vs_8pct": "8.48e-20",
            "excel_verdict": "CONFIRMED_PRIORITY_L1",
            "xml_iclac_l2": "NONE",
            "notice_status": "Author Correction 2026-02-09 (Fig. 5p only; Excel defects unaddressed)",
            "key_evidence": (
                "Fig. 5n: 13/14 exact cloned tumor volume cells across two distinct groups "
                "(7-9 sig digits, 0 formulas). Ascending 2-dp endings: Fig. 6S 29/79 (36.7%, p=9.30e-13), "
                "Fig. 5S 11/37 (29.7%, p=1.03e-04), Fig. 7S 19/85 (22.4%, p=3.47e-05), "
                "workbook total 131/698 (18.8%, p=8.48e-20)."
            ),
        },
        {
            "pmid": "33298911",
            "doi": "10.1038/s41467-020-20107-1",
            "pmcid": "PMC7725785",
            "year": 2020,
            "journal": "Nat Commun",
            "fh_role": "MIDDLE",
            "fh_pos": "9/17",
            "with_zhuowei_hu": "True",
            "cohort": "Collaborative (with Z.-W. Hu*)",
            "excel_file": "41467_2020_20107_MOESM4_ESM.xlsx",
            "workbook_total_formulas": 29,
            "target_range_formulas": 0,
            "asc2dp_count": 106,
            "asc2dp_total": 879,
            "asc2dp_pct": 12.06,
            "asc2dp_p_vs_8pct": "1.95e-05",
            "excel_verdict": "CONFIRMED_PRIORITY_L1",
            "xml_iclac_l2": "NONE",
            "notice_status": "UNRETRACTED_UNADDRESSED",
            "key_evidence": (
                "Fig. 1.data: 6/7 exact 4-dp clones (WT spleen vs lymph nodes) + 6/6 tenth-gram offsets. "
                "Fig. 7 and 8.data (Fig. 8 tumor weight, 0 formulas): cross-PDX cloning & exact "
                "+/-0.1/0.2/0.3 g decimal-preserving edits across DLBCLT64->FLT151 and FLT174->TCLT3; "
                "asc2dp 92/660 (13.9%, p=1.78e-07)."
            ),
        },
        {
            "pmid": "32694521",
            "doi": "10.1038/s41467-020-17385-0",
            "pmcid": "PMC7374170",
            "year": 2020,
            "journal": "Nat Commun",
            "fh_role": "MIDDLE",
            "fh_pos": "16/17",
            "with_zhuowei_hu": "True",
            "cohort": "Collaborative (with Z.-W. Hu*)",
            "excel_file": "41467_2020_17385_MOESM4_ESM.xlsx",
            "workbook_total_formulas": 0,
            "target_range_formulas": 0,
            "asc2dp_count": 80,
            "asc2dp_total": 961,
            "asc2dp_pct": 8.32,
            "asc2dp_p_vs_8pct": "0.372",
            "excel_verdict": "CLEAN_OA_EXCEL_CONTROL",
            "xml_iclac_l2": "NCI-H157 (CVCL_0463, ICLAC v14 Table 1)",
            "notice_status": "UNRETRACTED_CLEAN_EXCEL_ICLAC_L2",
            "key_evidence": (
                "Excel acquitted (shared LUAD cohort in Fig. 1/S1; log10 2-fold dilution grid in "
                "Fig. 8/S6/S9; asc2dp 80/961 = 8.3%, p=0.372). XML body scan flagged verified use of "
                "misidentified cell line NCI-H157 (CVCL_0463, L2 authenticity note only)."
            ),
        },
        {
            "pmid": "31844113",
            "doi": "10.1038/s41467-019-13700-6",
            "pmcid": "PMC6915745",
            "year": 2019,
            "journal": "Nat Commun",
            "fh_role": "MIDDLE",
            "fh_pos": "5/20",
            "with_zhuowei_hu": "True",
            "cohort": "Collaborative (with Z.-W. Hu*)",
            "excel_file": "41467_2019_13700_MOESM3_ESM.xlsx",
            "workbook_total_formulas": 0,
            "target_range_formulas": 0,
            "asc2dp_count": 16,
            "asc2dp_total": 292,
            "asc2dp_pct": 5.48,
            "asc2dp_p_vs_8pct": "0.961",
            "excel_verdict": "CLEAN_OA_EXCEL_CONTROL",
            "xml_iclac_l2": "NONE",
            "notice_status": "UNRETRACTED_CLEAN_OA_EXCEL",
            "key_evidence": (
                "Excel acquitted (symmetric +/- offsets in Fig. 6/Fig. 3 Data are pasted Mean, Mean+SD, "
                "and Mean-SD summary columns). asc2dp 16/292 (5.5%, p=0.961)."
            ),
        },
        {
            "pmid": "42436164",
            "doi": "10.1038/s41467-026-74713-6",
            "pmcid": "PMC13388672",
            "year": 2026,
            "journal": "Nat Commun",
            "fh_role": "SOLE_LAST_CORR",
            "fh_pos": "11/11",
            "with_zhuowei_hu": "False",
            "cohort": "Independent (without Z.-W. Hu)",
            "excel_file": "41467_2026_74713_MOESM4_ESM.xlsx",
            "workbook_total_formulas": 0,
            "target_range_formulas": 0,
            "asc2dp_count": 31,
            "asc2dp_total": 309,
            "asc2dp_pct": 10.03,
            "asc2dp_p_vs_8pct": "0.115",
            "excel_verdict": "CLEAN_OA_EXCEL_CONTROL",
            "xml_iclac_l2": "NONE",
            "notice_status": "UNRETRACTED_CLEAN_OA_EXCEL",
            "key_evidence": (
                "Sole last/corresponding author clean control. Single Fig. 2 overlap reflects two "
                "Trib3f/f mice sharing a 22.5 g baseline weight (0.1 g balance quantization = 4/9% steps). "
                "asc2dp 31/309 (10.0%, p=0.115). No anomaly detected."
            ),
        },
    ]
    out_anom = TABLES_DIR / "verified_anomalies_summary.csv"
    with out_anom.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"Wrote tables to {TABLES_DIR}")
    return rows


# ---------------------------------------------------------------------------
# 2. Plot helper (The Economist editorial aesthetic)
# ---------------------------------------------------------------------------
ECON_RED = "#E3120B"
COL_ZWH = "#2364AA"       # collaborative with ZWH (steel blue)
COL_INDEP = "#1E8E7A"     # independent without ZWH (teal)
COL_CRIMSON = "#C81E1E"   # L1 high excess
COL_CORAL = "#D9483B"     # L1 elevated excess
COL_BRICK = "#8F1D1D"     # workbook total
COL_AMBER = "#D99B26"     # correction marker
COL_SLATE = "#64748B"     # clean collaborative control
COL_GRID = "#E2E8F0"
COL_TEXT = "#1E293B"
COL_MUTED = "#475569"


def make_figure(rows, lang="zh", out_path=None):
    if lang == "zh":
        plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "Noto Sans SC", "DejaVu Sans"]
    else:
        plt.rcParams["font.sans-serif"] = ["Arial", "Segoe UI", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    # Aggregate yearly counts
    years = list(range(2008, 2027))
    zwh_counts = [0] * len(years)
    indep_counts = [0] * len(years)
    corr_years = {}
    retr_years = {}

    for r in rows:
        y = int(r["year"])
        idx = y - 2008
        if r["with_zhuowei_hu"] == "True":
            zwh_counts[idx] += 1
        else:
            indep_counts[idx] += 1
        if r["official_notice"] == "CORRECTION":
            corr_years[y] = corr_years.get(y, 0) + 1
        elif r["official_notice"] == "RETRACTION":
            retr_years[y] = retr_years.get(y, 0) + 1

    totals = [z + i for z, i in zip(zwh_counts, indep_counts)]

    fig = plt.figure(figsize=(16.0, 7.2), facecolor="white", dpi=300)

    # Economist signature top-left red bar
    fig.patches.append(
        mpatches.Rectangle(
            (0.045, 0.945), 0.055, 0.016,
            transform=fig.transFigure, facecolor=ECON_RED, edgecolor="none"
        )
    )

    # Header titles
    if lang == "zh":
        title = "花芳（中国医学科学院药物研究所）全生涯论文核查与原始数据取证概览"
        subtitle = "2008–2026 去重后独立论文 69 篇（排除同名 65 篇）｜严格区分合作期（含胡卓伟，56 篇）与独立课题组期（不含胡卓伟，13 篇）"
        footer = "数据来源：PubMed、PMC JATS XML（22 篇）及出版商开放获取原始数据附件（5 份 Excel 工作簿）。零个人隐私信息；仅列可独立复核的客观证据。"
    else:
        title = "Fang Hua (IMM, CAMS): Full-Career Publication & Source Data Audit Profile"
        subtitle = "69 disambiguated articles, 2008–2026 (65 homonyms purged) | Separated into collaborative (with Z.-W. Hu, n = 56) vs. independent (without Z.-W. Hu, n = 13)"
        footer = "Sources: PubMed, PMC JATS XML (22 articles), and open-access publisher Source Data attachments (5 Excel workbooks). Zero personal contact data; objectively reproducible evidence only."

    fig.text(0.045, 0.902, title, fontsize=15.5, fontweight="bold", color="#0F172A", ha="left", va="center")
    fig.text(0.045, 0.866, subtitle, fontsize=9.8, color=COL_MUTED, ha="left", va="center")

    # Axes layout
    ax1 = fig.add_axes([0.048, 0.195, 0.455, 0.605])
    ax2 = fig.add_axes([0.618, 0.275, 0.345, 0.500])

    # -----------------------------------------------------------------------
    # PANEL A: 69-paper career timeline (2008–2026)
    # -----------------------------------------------------------------------
    x = np.arange(len(years))
    bw = 0.72
    ax1.bar(x, zwh_counts, width=bw, color=COL_ZWH, edgecolor="white", linewidth=0.5,
            label=("合作期/共同署名（含胡卓伟，n=56）" if lang == "zh" else "Collaborative (with Z.-W. Hu, n=56)"), zorder=3)
    ax1.bar(x, indep_counts, bottom=zwh_counts, width=bw, color=COL_INDEP, edgecolor="white", linewidth=0.5,
            label=("独立课题组期（不含胡卓伟，n=13）" if lang == "zh" else "Independent (without Z.-W. Hu, n=13)"), zorder=3)

    # Bar value labels
    for i, tot in enumerate(totals):
        if tot > 0:
            ax1.text(i, tot + 0.14, str(tot), ha="center", va="bottom", fontsize=7.6, color=COL_TEXT, fontweight="medium")

    # Official notice dots (retraction = red triangle, correction = amber diamond)
    for y in sorted(retr_years):
        i = y - 2008
        ax1.scatter([i], [totals[i] + 0.82], marker="v", s=46, color=ECON_RED, zorder=5,
                    label=("撤稿通告（n=1）" if lang == "zh" else "Retraction notice (n=1)"))
    first_corr = True
    for y in sorted(corr_years):
        i = y - 2008
        ax1.scatter([i], [totals[i] + 0.82], marker="D", s=30, color=COL_AMBER, edgecolor="white", linewidth=0.4, zorder=5,
                    label=(("更正/勘误（n=5）" if lang == "zh" else "Correction/Erratum (n=5)") if first_corr else None))
        first_corr = False

    # Carefully placed non-overlapping callout annotations
    # 2009 retraction (index 1, height 2)
    ax1.annotate(
        ("2009 撤稿\n19654875 (中间作者)" if lang == "zh" else "2009 Retraction\n19654875 (mid.)"),
        xy=(1, 2.95), xytext=(0.4, 5.2),
        fontsize=7.3, color=ECON_RED, fontweight="bold", ha="left", va="bottom",
        arrowprops=dict(arrowstyle="->", color=ECON_RED, lw=0.9, connectionstyle="arc3,rad=0.12"),
        bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=ECON_RED, lw=0.7)
    )

    # 2020 collaborative findings (index 12, height 5)
    ax1.annotate(
        ("2020 合作期 (中间作者)\n33298911: Excel L1\n32694521: ICLAC L2" if lang == "zh"
         else "2020 With Z.-W. Hu (mid.)\n33298911: Excel L1\n32694521: ICLAC L2"),
        xy=(12, 5.95), xytext=(9.3, 8.7),
        fontsize=7.2, color="#1E3A8A", ha="center", va="bottom",
        arrowprops=dict(arrowstyle="->", color=COL_ZWH, lw=0.9, connectionstyle="arc3,rad=-0.10"),
        bbox=dict(boxstyle="round,pad=0.28", fc="#EFF6FF", ec=COL_ZWH, lw=0.7)
    )

    # 2023 independent L1 (index 15, height 4 + correction diamond at 4.82)
    ax1.annotate(
        ("2023 Nat Commun\n37996458 末位/共通讯\nExcel L1（仅更正 Fig.5p）" if lang == "zh"
         else "2023 Nat Commun\n37996458 Last/Co-corr.\nExcel L1 (Fig.5p-only corr.)"),
        xy=(15.05, 5.18), xytext=(15.4, 7.6),
        fontsize=7.2, color=COL_CRIMSON, fontweight="bold", ha="center", va="bottom",
        arrowprops=dict(arrowstyle="->", color=COL_CRIMSON, lw=0.95, connectionstyle="arc3,rad=-0.12"),
        bbox=dict(boxstyle="round,pad=0.28", fc="#FFF5F5", ec=COL_CRIMSON, lw=0.8)
    )

    # 2026 clean sole-last control (index 18, height 2)
    ax1.annotate(
        ("2026 Nat Commun\n42436164 唯一末位\n核查正常 (p=0.115)" if lang == "zh"
         else "2026 Nat Commun\n42436164 Sole Last\nClean Control (p=0.115)"),
        xy=(18, 2.55), xytext=(17.3, 5.0),
        fontsize=7.1, color="#0F766E", fontweight="bold", ha="center", va="bottom",
        arrowprops=dict(arrowstyle="->", color=COL_INDEP, lw=0.9, connectionstyle="arc3,rad=-0.12"),
        bbox=dict(boxstyle="round,pad=0.25", fc="#F0FDFA", ec=COL_INDEP, lw=0.75)
    )

    ax1.set_xticks(x)
    ax1.set_xticklabels([str(y) if (y % 2 == 0 or y == 2023) else "" for y in years], fontsize=7.8, color=COL_TEXT)
    ax1.set_yticks([0, 2, 4, 6, 8, 10, 12])
    ax1.set_ylim(0, 11.4)
    ax1.set_xlim(-0.7, len(years) - 0.3)
    ax1.grid(axis="y", color=COL_GRID, linewidth=0.7, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.spines["left"].set_visible(False)
    ax1.spines["bottom"].set_color("#94A3B8")
    ax1.tick_params(axis="y", length=0, labelsize=8, colors=COL_MUTED)
    ax1.tick_params(axis="x", length=3, color="#94A3B8")

    ax1.set_title(
        ("A. 全生涯发表时间线与责任归属分层（2008–2026，n = 69 篇）" if lang == "zh"
         else "A. Career Publication Timeline & Attribution Stratification (2008–2026, n = 69)"),
        fontsize=10.8, fontweight="bold", color="#0F172A", loc="left", pad=12
    )
    ax1.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#E2E8F0",
               fontsize=7.3, ncol=2, columnspacing=1.0, handletextpad=0.5)

    # Compact Excel audit summary bar under Panel A
    ax1_sub = fig.add_axes([0.048, 0.068, 0.455, 0.076])
    ax1_sub.set_xlim(0, 5)
    ax1_sub.set_ylim(0, 1.15)
    ax1_sub.axis("off")
    ax1_sub.barh([0.42], [2], height=0.68, left=0, color=COL_CRIMSON, edgecolor="white", linewidth=1.2)
    ax1_sub.barh([0.42], [1], height=0.68, left=2, color=COL_AMBER, edgecolor="white", linewidth=1.2)
    ax1_sub.barh([0.42], [2], height=0.68, left=3, color=COL_INDEP, edgecolor="white", linewidth=1.2)
    if lang == "zh":
        ax1_sub.text(0, 0.88, "开放获取 Source Data Excel 普查（n = 5 份，覆盖 2019–2026 Nat Commun）",
                     fontsize=8.2, fontweight="bold", color="#0F172A", va="bottom")
        ax1_sub.text(1.0, 0.42, "2 份 L1 异常\n(37996458, 33298911)", ha="center", va="center", color="white", fontsize=6.9, fontweight="bold")
        ax1_sub.text(2.5, 0.42, "Excel 正常 +\nICLAC L2 (32694521)", ha="center", va="center", color="white", fontsize=6.3, fontweight="bold")
        ax1_sub.text(4.0, 0.42, "2 份完全正常对照\n(31844113, 2026: 42436164)", ha="center", va="center", color="white", fontsize=6.8, fontweight="bold")
    else:
        ax1_sub.text(0, 0.88, "Open-Access Source Data Excel Audit (n = 5 workbooks, Nat Commun 2019–2026)",
                     fontsize=8.2, fontweight="bold", color="#0F172A", va="bottom")
        ax1_sub.text(1.0, 0.42, "2 Confirmed L1\n(37996458, 33298911)", ha="center", va="center", color="white", fontsize=6.9, fontweight="bold")
        ax1_sub.text(2.5, 0.42, "Excel Clean +\nICLAC L2 (32694521)", ha="center", va="center", color="white", fontsize=6.3, fontweight="bold")
        ax1_sub.text(4.0, 0.42, "2 Fully Clean Controls\n(31844113, 2026: 42436164)", ha="center", va="center", color="white", fontsize=6.8, fontweight="bold")

    # -----------------------------------------------------------------------
    # PANEL B: Nat Commun 2023 (37996458) ascending 2-dp digit-pair excess
    # -----------------------------------------------------------------------
    if lang == "zh":
        labels = [
            "2019 合作对照 (31844113)",
            "2020 合作对照 (32694521)",
            "2026 独立对照 (42436164)",
            "37996458 全表合计",
            "37996458  Fig. 7S",
            "37996458  Fig. 5S",
            "37996458  Fig. 6S",
        ]
    else:
        labels = [
            "2019 Collab. Control (31844113)",
            "2020 Collab. Control (32694521)",
            "2026 Indep. Control (42436164)",
            "37996458 Workbook Total",
            "37996458  Fig. 7S",
            "37996458  Fig. 5S",
            "37996458  Fig. 6S",
        ]

    values = [5.48, 8.32, 10.03, 18.77, 22.35, 29.73, 36.71]
    fracs = ["16/292  (p = 0.96)", "80/961  (p = 0.37)", "31/309  (p = 0.11)",
             "131/698  (p = 8.5e-20)", "19/85  (p = 3.5e-05)", "11/37  (p = 1.0e-04)",
             "29/79  (p = 9.3e-13)"]
    colors = [COL_SLATE, COL_SLATE, COL_INDEP, COL_BRICK, COL_CORAL, COL_CRIMSON, COL_CRIMSON]

    y_pos = np.arange(len(labels))
    bars = ax2.barh(y_pos, values, height=0.60, color=colors, edgecolor="white", linewidth=0.6, zorder=3)

    # Theoretical uniform null line at 8.0%
    ax2.axvline(8.0, color="#0F172A", linestyle="--", linewidth=1.2, zorder=4)
    ax2.text(8.3, 6.56,
             ("理论基准 8.0%" if lang == "zh" else "Uniform null: 8.0%"),
             fontsize=7.3, fontweight="bold", color="#0F172A", ha="left", va="center")

    # Separator line between controls and 37996458 blocks
    ax2.axhline(2.5, color="#CBD5E1", linestyle=":", linewidth=1.0, zorder=2)

    # Direct percentage + fraction labels (clean white halo so 8% dashed line never slices text)
    for i, (val, frac) in enumerate(zip(values, fracs)):
        ax2.text(val + 0.75, i, f"{val:.1f}%   {frac}",
                 va="center", ha="left", fontsize=7.25, zorder=5,
                 fontweight=("bold" if i >= 3 else "normal"),
                 color=(COL_BRICK if i >= 3 else COL_TEXT),
                 bbox=dict(boxstyle="square,pad=0.14", fc="white", ec="none", alpha=0.92))

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels, fontsize=8.0, color=COL_TEXT)
    ax2.set_xlim(0, 56.5)
    ax2.set_xticks([0, 10, 20, 30, 40])
    ax2.set_xticklabels(["0%", "10%", "20%", "30%", "40%"], fontsize=7.8, color=COL_MUTED)
    ax2.set_ylim(-0.65, 6.95)
    ax2.grid(axis="x", color=COL_GRID, linewidth=0.7, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.spines["left"].set_color("#94A3B8")
    ax2.spines["bottom"].set_color("#94A3B8")
    ax2.tick_params(axis="y", length=0)
    ax2.tick_params(axis="x", length=3, color="#94A3B8")

    ax2.set_title(
        ("B. Nat Commun 2023 (37996458) 两位小数递增尾数占比" if lang == "zh"
         else "B. Ascending 2-dp Digit-Pair Endings: 37996458 vs. Controls"),
        fontsize=10.8, fontweight="bold", color="#0F172A", loc="left", pad=12
    )

    # Compact evidence callout box under Panel B
    box_text = (
        "独立课题组代表性异常核验（PMID 37996458，2023 Nat Commun）\n"
        "• Fig. 5n 肿瘤体积：两组间 13/14 单元格完全克隆（7–9 位有效数字，0 公式）\n"
        "• 2026-02-09 官方更正（PMC12887014）仅修改 Fig. 5p 图片，未回应 Excel 缺陷"
        if lang == "zh" else
        "Key Independent-Lab Anomaly (PMID 37996458, Nat Commun 2023)\n"
        "• Fig. 5n tumor volumes: 13/14 exact cloned cells (7–9 sig. digits, 0 formulas)\n"
        "• Feb 2026 Correction (PMC12887014) amended Fig. 5p only; Excel unaddressed"
    )
    fig.text(
        0.548, 0.132, box_text,
        fontsize=7.6, color=COL_TEXT, ha="left", va="center", linespacing=1.48,
        bbox=dict(boxstyle="round,pad=0.55", fc="#FFF8F8", ec="#E5A4A4", lw=0.9)
    )

    # Footer
    fig.text(0.045, 0.025, footer, fontsize=7.6, color="#64748B", ha="left", va="center")

    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)
    print(f"Saved chart: {out_path}")


if __name__ == "__main__":
    ledger_rows = build_tables()
    make_figure(ledger_rows, lang="zh", out_path=FIG_CN_DIR / "fig1_career_and_audit_profile.png")
    make_figure(ledger_rows, lang="en", out_path=FIG_EN_DIR / "fig1_career_and_audit_profile_en.png")

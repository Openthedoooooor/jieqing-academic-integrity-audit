#!/usr/bin/env python3
"""
Generate bilingual The Economist-style cross-institute CAMS/PUMC overview charts
directly from cams_multi_lab_comparison.json.

Re-run in ~2 seconds whenever Fang Hua or pending image audits finish:
    $env:OMP_NUM_THREADS='1'
    python d:\\coding\\论文审查\\reports\\cams_full_career_audits\\generate_cams_overview_charts.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


ROOT = Path(r"d:\coding\论文审查")
DATA_JSON = ROOT / "reports" / "cams_full_career_audits" / "cams_multi_lab_comparison.json"
OUT_ZH = ROOT / "具体案例" / "figures" / "cams_cross_lab_overview.png"
OUT_EN = ROOT / "case_studies" / "figures" / "cams_cross_lab_overview_en.png"


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    """Return 95% Wilson score interval in percentage [0, 100]."""
    if n <= 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n) / denom
    return (max(0.0, 100.0 * (center - half)), min(100.0, 100.0 * (center + half)))


def build_chart(data: dict, lang: str, out_path: Path) -> None:
    is_zh = lang == "zh"
    if is_zh:
        plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DengXian", "DejaVu Sans"]
    else:
        plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Segoe UI"]
    plt.rcParams["axes.unicode_minus"] = False

    # Palette — The Economist editorial style
    BG = "#FFFFFF"
    INK = "#1D242B"
    MUTED = "#5B6670"
    GRID = "#E5E8EB"
    ECON_RED = "#E3120B"
    COL_MULTI = "#C0392B"        # Audited multi-defect lab (n >= 3)
    COL_SMALL = "#D97736"        # Small OA Excel denominator (n < 3)
    COL_STRAT = "#7C5295"        # Stratified collaborator (Bing Cui)
    COL_CLEAN = "#1E7F74"        # Clean-Excel contrast control (Yan Wang)
    COL_RET = "#8E1B1B"          # Retractions
    COL_EOC = "#D97706"          # EOC / Editor's Notes
    COL_CORR = "#64748B"         # Corrections / Errata

    rows = [r for r in data["investigators"] if r["excel_audit_status"] == "COMPLETE"]
    # Sort: highest rate first, tie-break by larger denominator first, clean control at bottom
    rows.sort(
        key=lambda r: (
            r["role_group"] == "clean_excel_control",
            -r["oa_excel_l1_rate_pct"],
            -r["oa_excel_papers_audited"],
            r["investigator_en"],
        )
    )
    rows = list(reversed(rows))  # y=0 is bottom (Yan Wang clean control)

    n_rows = len(rows)
    y = np.arange(n_rows)

    fig = plt.figure(figsize=(14.4, 8.4), dpi=300, facecolor=BG)
    # Explicit axes coordinates for pixel-clean margins and zero overlap
    ax1 = fig.add_axes([0.195, 0.245, 0.330, 0.520], facecolor=BG)
    ax2 = fig.add_axes([0.625, 0.245, 0.255, 0.520], facecolor=BG, sharey=ax1)

    # Economist top red bar and kicker
    fig.lines.append(
        plt.Line2D([0.03, 0.97], [0.955, 0.955], transform=fig.transFigure, color=ECON_RED, linewidth=2.2)
    )
    fig.patches.append(
        mpatches.Rectangle((0.03, 0.955), 0.055, 0.013, transform=fig.transFigure, facecolor=ECON_RED, edgecolor="none")
    )

    if is_zh:
        title = "中国医学科学院／北京协和医学院已核查实验室跨所对比"
        subtitle = "开放源数据 Excel 一级异常率（左，附 95% Wilson 置信区间）与官方撤稿／关注／勘误公告统计（右）"
        kicker = "跨所核查总览  |  开放源数据与出版状态"
        p1_title = "A. 开放源数据 Excel 一级异常率（%）"
        p2_title = "B. 官方撤稿、关注声明与勘误数（篇）"
        p1_xlabel = "经复核一级异常论文占比（%，含 95% Wilson 置信区间）"
        p2_xlabel = "已核查全生涯论文的官方出版公告总数（篇）"
        bench_lbl = "← 顶尖对照基准 0/153 (0.0%)"
        source_text = (
            "注：① 异常率分母为各学者可合法获取的开放 Source Data Excel 论文数；张业 (1/2)、马瑶 (1/2)、耿轶群 (1/1) 样本量较小 (n<3)，以琥珀色区分并展示 95% Wilson 区间。\n"
            "② *崔冰与*花芳按是否与胡卓伟合作分层：崔冰合作期 (34 篇) 含 1 篇共一撤稿、1 篇通讯 L1 与 1 篇中间 L1，独立/他组期 (21 篇) 无独立通讯 L1；花芳 (69 篇，56 篇合作 / 13 篇独立) 含 2/5 OA Excel L1（独立 1/2，合作 1/3）及 1 篇撤稿、5 篇勘误。\n"
            "③ 王艳（肿瘤医院分子肿瘤国重）为洁净 Excel 对照组 (0/11，图像 0/29)；其独立序列核查另见 1 篇 F=R 引物异常及 2 篇 L2 错配细胞系，勘误 6 篇均为中间作者。\n"
            "④ 花芳、胡卓伟、马燕妮、李平平、张业、马瑶、黄波、王艳之开放图像复核均已完成 (0 未撤稿新增 L1；胡卓伟阳性对照复现已撤稿 2017 Nat Commun 流式图)；张森另见 2/8 篇 BLAST L1 及 2/36 篇 L2 细胞系，其与崔冰、耿轶群图像复核仍待完成。"
        )
        leg_labels_a = [
            ("多缺陷实验室 (n≥3)", COL_MULTI),
            ("小样本 OA Excel (n<3)", COL_SMALL),
            ("分层协作者 (*崔冰/*花芳)", COL_STRAT),
            ("洁净 Excel 对照组 (王艳)", COL_CLEAN),
        ]
        leg_labels_b = [
            ("撤稿", COL_RET),
            ("编辑关注 / 编者按", COL_EOC),
            ("勘误 / 更正", COL_CORR),
        ]
    else:
        title = "Cross-Institute Comparison of Audited CAMS/PUMC Laboratories"
        subtitle = "OA Source Data Excel confirmed L1 rate with 95% Wilson CIs (left) vs. official publication notices across career corpora (right)"
        kicker = "CROSS-INSTITUTE OVERVIEW  |  OA SOURCE DATA & NOTICES"
        p1_title = "A. OA Source Data Excel L1 Rate (%)"
        p2_title = "B. Official Publication Notices (count)"
        p1_xlabel = "Confirmed L1 Excel papers (% with 95% Wilson CI)"
        p2_xlabel = "Official notices in disambiguated career corpus (papers)"
        bench_lbl = "← Elite benchmark 0/153 (0.0%)"
        source_text = (
            "Notes: (1) Denominators cover legally accessible OA Source Data Excel papers. Small-n labs (n < 3: Ye Zhang 1/2, Yao Ma 1/2, Yiqun Geng 1/1) are shaded amber with wide 95% Wilson CIs.\n"
            "(2) *Bing Cui & *Fang Hua are stratified by Zhuo-Wei Hu co-authorship: Cui WITH ZWH (34) = 1 retracted co-first, 1 last/co-corr L1, 1 middle L1; WITHOUT ZWH (21) = 0 independent last/corr L1s.\n"
            "     Hua (69: 56 w/ ZWH, 13 indep.) = 2/5 OA Excel L1 (1/2 indep., 1/3 collab), 1 retraction, 5 corrections.\n"
            "(3) Yan Wang (SKLMO, Cancer Hospital) serves as the clean-Excel contrast control (0/11 Excel L1; 0/29 OA image-scanned papers); separate Seq/XML found 1 F=R primer L1 and 2 L2 ICLAC papers.\n"
            "(4) OA image screening is COMPLETE for Fang Hua, Zhuo-Wei Hu, Yanni Ma, Pingping Li, Ye Zhang, Yao Ma, Bo Huang & Yan Wang (0 unretracted new L1; Hu CV re-detected retracted 2017 Nat Commun\n"
            "     flow plot). Sen Zhang has 2/8 BLAST L1 + 2/36 ICLAC L2; image scans remain PENDING for Sen Zhang, Bing Cui & Yiqun Geng."
        )
        leg_labels_a = [
            ("Multi-defect lab (n ≥ 3)", COL_MULTI),
            ("Small OA Excel sample (n < 3)", COL_SMALL),
            ("Stratified collaborator (*Cui / *Hua)", COL_STRAT),
            ("Clean-Excel control (Yan Wang)", COL_CLEAN),
        ]
        leg_labels_b = [
            ("Retractions", COL_RET),
            ("EOC / Editor's Notes", COL_EOC),
            ("Corrections / Errata", COL_CORR),
        ]

    fig.text(0.03, 0.922, kicker, fontsize=8.8, fontweight="bold", color=ECON_RED, ha="left", va="bottom")
    fig.text(0.03, 0.876, title, fontsize=16.5, fontweight="bold", color=INK, ha="left", va="bottom")
    fig.text(0.03, 0.840, subtitle, fontsize=10.2, color=MUTED, ha="left", va="bottom")

    # Panel A: OA Excel L1 Rate + 95% Wilson CI
    y_labels = []
    bar_colors = []
    for r in rows:
        if is_zh:
            lbl = f"{r['investigator_zh']}（{r['institute_zh']}）"
        else:
            lbl = f"{r['investigator_en']} ({r['institute_en']})"
        y_labels.append(lbl)

        if r["role_group"] == "clean_excel_control":
            bar_colors.append(COL_CLEAN)
        elif r["role_group"] == "stratified_collab":
            bar_colors.append(COL_STRAT)
        elif r.get("small_n_flag", False):
            bar_colors.append(COL_SMALL)
        else:
            bar_colors.append(COL_MULTI)

    rates = [r["oa_excel_l1_rate_pct"] for r in rows]
    ks = [r["oa_excel_l1_confirmed"] for r in rows]
    ns = [r["oa_excel_papers_audited"] for r in rows]

    # Subtle horizontal alternating zebra band across clean control row
    ax1.axhspan(-0.46, 0.46, color="#EAF4F2", alpha=0.85, zorder=0)
    ax2.axhspan(-0.46, 0.46, color="#EAF4F2", alpha=0.85, zorder=0)

    bars = ax1.barh(y, rates, height=0.58, color=bar_colors, edgecolor="none", zorder=3)

    # Wilson 95% CIs
    for idx, (k, n, rate) in enumerate(zip(ks, ns, rates)):
        lo, hi = wilson_ci(k, n)
        ax1.plot([lo, hi], [idx, idx], color="#2C353D", linewidth=1.25, zorder=4)
        ax1.plot([lo, lo], [idx - 0.13, idx + 0.13], color="#2C353D", linewidth=1.15, zorder=4)
        ax1.plot([hi, hi], [idx - 0.13, idx + 0.13], color="#2C353D", linewidth=1.15, zorder=4)

        # Clean right-hand aligned label column (never overlaps bar or whisker)
        txt = f"{k}/{n} ({rate:.1f}%)"
        txt_col = COL_CLEAN if k == 0 else INK
        fw = "bold" if (k == 0 or r_is_bo(rows[idx])) else "normal"
        ax1.text(105.0, idx, txt, va="center", ha="left", fontsize=8.4, color=txt_col, fontweight=fw, clip_on=False)

    # Clean benchmark vertical dashed line at 0.0%
    ax1.axvline(0.0, color=COL_CLEAN, linestyle="--", linewidth=1.35, zorder=2)
    ax1.text(
        1.8,
        n_rows - 0.18,
        bench_lbl,
        fontsize=7.6,
        color=COL_CLEAN,
        fontweight="bold",
        va="bottom",
        ha="left",
        clip_on=False,
    )

    ax1.set_yticks(y)
    ax1.set_yticklabels(y_labels, fontsize=9.1, color=INK)
    ax1.set_xlim(-2.0, 102.0)
    ax1.set_ylim(-0.62, n_rows - 0.35)
    ax1.set_xticks([0, 20, 40, 60, 80, 100])
    ax1.set_xticklabels(["0%", "20%", "40%", "60%", "80%", "100%"], fontsize=8.6, color=MUTED)
    ax1.set_xlabel(p1_xlabel, fontsize=9.1, color=MUTED, labelpad=7)
    ax1.set_title(p1_title, fontsize=10.8, fontweight="bold", color=INK, loc="left", pad=26)
    ax1.xaxis.grid(True, color=GRID, linewidth=0.8, zorder=1)
    ax1.set_axisbelow(True)
    for sp in ["top", "right"]:
        ax1.spines[sp].set_visible(False)
    ax1.spines["left"].set_color("#C5CCD3")
    ax1.spines["bottom"].set_color("#C5CCD3")
    ax1.tick_params(axis="y", length=0, pad=6)

    # Highlight Yan Wang y-tick label subtly
    ax1.get_yticklabels()[0].set_color(COL_CLEAN)
    ax1.get_yticklabels()[0].set_fontweight("bold")

    # Panel B: Stacked official notices (Retractions + EOC/Editor's Notes + Corrections)
    rets = np.array([r["retractions"] for r in rows], dtype=float)
    eocs = np.array([r["eoc_or_editors_notes"] for r in rows], dtype=float)
    corrs = np.array([r["corrections_errata"] for r in rows], dtype=float)
    totals = rets + eocs + corrs

    ax2.barh(y, rets, height=0.58, color=COL_RET, zorder=3)
    ax2.barh(y, eocs, left=rets, height=0.58, color=COL_EOC, zorder=3)
    ax2.barh(y, corrs, left=rets + eocs, height=0.58, color=COL_CORR, zorder=3)

    max_tot = max(18.0, float(np.max(totals)) + 1.0)
    for idx, r in enumerate(rows):
        tot = int(totals[idx])
        cp = r["true_career_papers"]
        ret_n = int(rets[idx])
        img_tag = "IMG✓" if r["image_audit_status"] == "COMPLETE" else "IMG…"
        if is_zh:
            lbl = f"{tot} 篇  (N={cp})"
            if ret_n > 0:
                lbl = f"{tot} 篇 [含撤稿{ret_n}] (N={cp})"
        else:
            lbl = f"{tot}  (N={cp})"
            if ret_n > 0:
                lbl = f"{tot} [{ret_n} retr.] (N={cp})"
        ax2.text(tot + 0.38, idx, lbl, va="center", ha="left", fontsize=8.3, color=INK, clip_on=False)

    ax2.set_xlim(0.0, 20.5)
    ax2.set_xticks([0, 5, 10, 15, 20])
    ax2.set_xticklabels(["0", "5", "10", "15", "20"], fontsize=8.6, color=MUTED)
    ax2.set_xlabel(p2_xlabel, fontsize=9.1, color=MUTED, labelpad=7)
    ax2.set_title(p2_title, fontsize=10.8, fontweight="bold", color=INK, loc="left", pad=26)
    ax2.xaxis.grid(True, color=GRID, linewidth=0.8, zorder=1)
    ax2.set_axisbelow(True)
    for sp in ["top", "right"]:
        ax2.spines[sp].set_visible(False)
    ax2.spines["left"].set_color("#C5CCD3")
    ax2.spines["bottom"].set_color("#C5CCD3")
    ax2.tick_params(axis="y", left=False, labelleft=False)

    # Compact inline legends just below each panel's x-axis
    handles_a = [mpatches.Patch(facecolor=c, label=l) for l, c in leg_labels_a]
    ax1.legend(
        handles=handles_a,
        loc="upper center",
        bbox_to_anchor=(0.48, -0.175),
        ncol=2,
        frameon=False,
        fontsize=8.2,
        handlelength=1.2,
        handletextpad=0.5,
        columnspacing=1.5,
    )

    handles_b = [mpatches.Patch(facecolor=c, label=l) for l, c in leg_labels_b]
    ax2.legend(
        handles=handles_b,
        loc="upper center",
        bbox_to_anchor=(0.45, -0.175),
        ncol=3,
        frameon=False,
        fontsize=8.2,
        handlelength=1.2,
        handletextpad=0.5,
        columnspacing=1.2,
    )

    # Footer / notes
    fig.lines.append(
        plt.Line2D([0.03, 0.97], [0.095, 0.095], transform=fig.transFigure, color="#D5DBE0", linewidth=0.8)
    )
    fig.text(0.03, 0.088, source_text, fontsize=7.0, color=MUTED, ha="left", va="top", linespacing=1.38)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300, facecolor=BG)
    plt.close(fig)


def r_is_bo(row: dict) -> bool:
    return row.get("id") == "bo_huang"


def main() -> None:
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    build_chart(data, "zh", OUT_ZH)
    build_chart(data, "en", OUT_EN)
    print(f"Saved: {OUT_ZH}")
    print(f"Saved: {OUT_EN}")


if __name__ == "__main__":
    main()

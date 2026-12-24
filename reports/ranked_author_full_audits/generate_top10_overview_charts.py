#!/usr/bin/env python3
"""
Generate bilingual The Economist-style cross-investigator overview charts for the
China Top-10 Ranked Authors (Batches 1 & 2) directly from
top10_batches1_2_comparison.json.

Re-run in ~2 seconds whenever pending modalities finish:
    $env:OMP_NUM_THREADS='1'
    python d:\\coding\\论文审查\\reports\\ranked_author_full_audits\\generate_top10_overview_charts.py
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
DATA_JSON = ROOT / "reports" / "ranked_author_full_audits" / "top10_batches1_2_comparison.json"
OUT_ZH = ROOT / "具体案例" / "figures" / "top10_batches1_2_overview.png"
OUT_EN = ROOT / "case_studies" / "figures" / "top10_batches1_2_overview_en.png"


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
    COL_BATCH1 = "#C0392B"       # Batch 1 investigators
    COL_BATCH2 = "#2B6CB0"       # Batch 2 investigators
    COL_PEND = "#CBD5E1"         # Pending Excel audit
    COL_CLEAN = "#1E7F74"        # Elite benchmark line
    COL_RET = "#8E1B1B"          # Retractions
    COL_EOC = "#D97706"          # EOC / Editor's Notes
    COL_CORR = "#64748B"         # Corrections / Errata

    rows = list(data["investigators"])
    # Sort: complete Excel audits highest rate first, pending Excel audits at bottom
    rows.sort(
        key=lambda r: (
            r["excel_audit_status"] != "COMPLETE",
            -(r["oa_excel_l1_rate_pct"] or -1.0),
            -(r["oa_excel_papers_audited"] or 0),
            r["investigator_en"],
        )
    )
    rows = list(reversed(rows))  # y=0 is bottom

    n_rows = len(rows)
    y = np.arange(n_rows)

    fig = plt.figure(figsize=(14.8, 8.6), dpi=300, facecolor=BG)
    ax1 = fig.add_axes([0.210, 0.250, 0.315, 0.515], facecolor=BG)
    ax2 = fig.add_axes([0.640, 0.250, 0.245, 0.515], facecolor=BG, sharey=ax1)

    # Economist top red bar and kicker
    fig.lines.append(
        plt.Line2D([0.03, 0.97], [0.955, 0.955], transform=fig.transFigure, color=ECON_RED, linewidth=2.2)
    )
    fig.patches.append(
        mpatches.Rectangle((0.03, 0.955), 0.055, 0.013, transform=fig.transFigure, facecolor=ECON_RED, edgecolor="none")
    )

    if is_zh:
        title = "全国前 10 位重点核查学者跨团队对比（第一、二批）"
        subtitle = "开放源数据 Excel 一级异常率（左，附 95% Wilson 置信区间）与全生涯官方撤稿／关注／勘误统计（右）"
        kicker = "全国前十总览  |  开放源数据与出版状态"
        p1_title = "A. 开放源数据 Excel 一级异常率（%）"
        p2_title = "B. 官方撤稿、关注声明与勘误数（篇）"
        p1_xlabel = "经复核一级异常论文占比（%，含 95% Wilson 置信区间）"
        p2_xlabel = "已核查全生涯论文的官方出版公告总数（篇）"
        bench_lbl = "← 顶尖对照基准 0/153 (0.0%)"
        source_text = (
            "注：① 所有分母均严格限定为可合法获取的开放 Source Data Excel / PMC JATS XML / S3 开放图像资产；10 位学者 × 3 大模态已全部完成（零待完成项）。\n"
            "② *江鹏：左图显示 6/12 未撤稿异常（5 篇既往 + 1 篇新增 Nature Cancer 2025）；若计入已撤稿 Nat Microbiol 2025 则为 7/12 (58.3%)。序列/XML 已完成：0 L1 BLAST，1 L2（PMC8223876 ATF1 sgRNA），0/26 ICLAC。\n"
            "③ *张智：4/11 共同通讯原文逐格确认 L1（另 4 篇非通讯对照全净）。*田剑波：6/10 既往 L1 全与缪小平合作（3/3 非既往对照全净）；图像 1/48 L1（PMC12485374 中间作者 #23/27）。魏海明：322 篇主文献，0 撤稿（已剔除霍普金斯同名），3/10 OA Excel L1（7/7 新增对照全净，2 篇受限种子已标注）。\n"
            "④ 全生涯合法开放图像核查 10/10 全部完成 [图完]：8 位确认 0 篇新增未撤稿 L1（其中白晓春 2/117 L2 同条件对照复用，高平盲测复现 2 篇既往已勘误）；陈玉国 1/137 L1（PMC6239100 IHC 复用），田剑波 1/48 L1（PMC12485374 JC-1 复用）。"
        )
        leg_labels_a = [
            ("第一批重点学者", COL_BATCH1),
            ("第二批重点学者", COL_BATCH2),
        ]
        leg_labels_b = [
            ("撤稿", COL_RET),
            ("编辑关注 / 编者按", COL_EOC),
            ("勘误 / 更正", COL_CORR),
        ]
    else:
        title = "Cross-Investigator Comparison of China Top-10 Ranked Authors (Batches 1 & 2)"
        subtitle = "OA Source Data Excel confirmed L1 rate with 95% Wilson CIs (left) vs. official publication notices across career corpora (right)"
        kicker = "TOP-10 OVERVIEW  |  OA SOURCE DATA & NOTICES"
        p1_title = "A. OA Source Data Excel L1 Rate (%)"
        p2_title = "B. Official Publication Notices (count)"
        p1_xlabel = "Confirmed L1 Excel papers (% with 95% Wilson CI)"
        p2_xlabel = "Official notices in disambiguated career corpus (papers)"
        bench_lbl = "← Elite benchmark 0/153 (0.0%)"
        source_text = (
            "Notes: (1) All denominators are strictly limited to legally accessible OA Source Data Excel / PMC JATS XML / S3 OA image assets. All 10 investigators x 3 modalities are COMPLETE (zero pending).\n"
            "(2) *Peng Jiang: 6/12 unretracted anomaly papers (5 seed + 1 new Nature Cancer 2025); including retracted Nat Microbiol 2025 yields 7/12 (58.3%). Seq/XML complete: 0 L1 BLAST, 1 L2 (PMC8223876 ATF1 sgRNA), 0/26 ICLAC.\n"
            "(3) *Zhi Zhang: 4/11 co-corr verbatim-confirmed L1 Excel (4 clean non-corr controls). *Jianbo Tian: 6/10 seed-reverified L1s w/ X. Miao (3/3 non-seed clean); image 1/48 L1 (PMC12485374, middle #23/27).\n"
            "     Haiming Wei: 322 primary papers, 0 retractions (JHU homonym purged), 3/10 OA Excel L1 (7/7 new clean controls; 2 non-Nature gate-blocked seeds noted).\n"
            "(4) Full-career legal OA image forensics 10/10 complete [Img OK]: 8/10 show 0 new unretracted L1 (Xiaochun Bai: 2/117 L2 control reuse; Ping Gao: 2 prior-corrected blind recalls); Yuguo Chen: 1/137 L1 (PMC6239100 IHC), Jianbo Tian: 1/48 L1 (PMC12485374 JC-1)."
        )
        leg_labels_a = [
            ("Batch-1 investigator", COL_BATCH1),
            ("Batch-2 investigator", COL_BATCH2),
        ]
        leg_labels_b = [
            ("Retractions", COL_RET),
            ("EOC / Editor's Notes", COL_EOC),
            ("Corrections / Errata", COL_CORR),
        ]

    fig.text(0.03, 0.922, kicker, fontsize=8.8, fontweight="bold", color=ECON_RED, ha="left", va="bottom")
    fig.text(0.03, 0.876, title, fontsize=15.8, fontweight="bold", color=INK, ha="left", va="bottom")
    fig.text(0.03, 0.840, subtitle, fontsize=10.0, color=MUTED, ha="left", va="bottom")

    y_labels = []
    bar_colors = []
    rates_plot = []

    for r in rows:
        star = "*" if r["id"] in ("peng_jiang", "zhi_zhang", "jianbo_tian") else ""
        if is_zh:
            lbl = f"{star}{r['investigator_zh']}（{r['institute_zh']}）"
        else:
            lbl = f"{star}{r['investigator_en']} ({r['institute_en']})"
        y_labels.append(lbl)

        if r["excel_audit_status"] != "COMPLETE":
            bar_colors.append(COL_PEND)
            rates_plot.append(0.0)
        else:
            bar_colors.append(COL_BATCH1 if r["batch"] == "Batch-1" else COL_BATCH2)
            rates_plot.append(float(r["oa_excel_l1_rate_pct"]))

    ax1.barh(y, rates_plot, height=0.58, color=bar_colors, edgecolor="none", zorder=3)

    for idx, r in enumerate(rows):
        if r["excel_audit_status"] != "COMPLETE":
            pending_txt = "待完成 (PENDING)" if is_zh else "PENDING"
            ax1.text(2.5, idx, pending_txt, va="center", ha="left", fontsize=8.2, color=MUTED, style="italic")
            ax1.text(104.5, idx, "—", va="center", ha="left", fontsize=8.4, color=MUTED, clip_on=False)
            continue

        k = int(r["oa_excel_l1_confirmed"])
        n = int(r["oa_excel_papers_audited"])
        rate = float(r["oa_excel_l1_rate_pct"])
        lo, hi = wilson_ci(k, n)
        ax1.plot([lo, hi], [idx, idx], color="#2C353D", linewidth=1.25, zorder=4)
        ax1.plot([lo, lo], [idx - 0.13, idx + 0.13], color="#2C353D", linewidth=1.15, zorder=4)
        ax1.plot([hi, hi], [idx - 0.13, idx + 0.13], color="#2C353D", linewidth=1.15, zorder=4)
        txt = f"{k}/{n} ({rate:.1f}%)"
        ax1.text(104.5, idx, txt, va="center", ha="left", fontsize=8.4, color=INK, clip_on=False)

    ax1.axvline(0.0, color=COL_CLEAN, linestyle="--", linewidth=1.35, zorder=2)
    ax1.text(
        1.8,
        n_rows - 0.16,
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

    # Panel B: Stacked official notices
    rets = np.array([r["retractions"] for r in rows], dtype=float)
    eocs = np.array([r["eoc_or_editors_notes"] for r in rows], dtype=float)
    corrs = np.array([r["corrections_errata"] for r in rows], dtype=float)
    totals = rets + eocs + corrs

    ax2.barh(y, rets, height=0.58, color=COL_RET, zorder=3)
    ax2.barh(y, eocs, left=rets, height=0.58, color=COL_EOC, zorder=3)
    ax2.barh(y, corrs, left=rets + eocs, height=0.58, color=COL_CORR, zorder=3)

    for idx, r in enumerate(rows):
        tot = int(totals[idx])
        cp = r["true_career_papers"]
        ret_n = int(rets[idx])
        img_tag = "Img OK" if r["image_audit_status"] == "COMPLETE" else "Pending"
        if is_zh:
            zh_img_tag = "图完" if r["image_audit_status"] == "COMPLETE" else "图待"
            lbl = f"{tot} 篇  (N={cp})  [{zh_img_tag}]"
            if ret_n > 0:
                lbl = f"{tot} 篇 [撤{ret_n}] (N={cp}) [{zh_img_tag}]"
        else:
            lbl = f"{tot}  (N={cp})  [{img_tag}]"
            if ret_n > 0:
                lbl = f"{tot} [{ret_n}r] (N={cp}) [{img_tag}]"
        ax2.text(tot + 0.35, idx, lbl, va="center", ha="left", fontsize=8.0, color=INK, clip_on=False)

    ax2.set_xlim(0.0, 21.0)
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

    handles_a = [mpatches.Patch(facecolor=c, label=l) for l, c in leg_labels_a]
    ax1.legend(
        handles=handles_a,
        loc="upper center",
        bbox_to_anchor=(0.48, -0.175),
        ncol=len(leg_labels_a),
        frameon=False,
        fontsize=8.1,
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
        fontsize=8.1,
        handlelength=1.2,
        handletextpad=0.5,
        columnspacing=1.2,
    )

    fig.lines.append(
        plt.Line2D([0.03, 0.97], [0.098, 0.098], transform=fig.transFigure, color="#D5DBE0", linewidth=0.8)
    )
    fig.text(0.03, 0.090, source_text, fontsize=6.9, color=MUTED, ha="left", va="top", linespacing=1.40)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300, facecolor=BG)
    plt.close(fig)


def main() -> None:
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    build_chart(data, "zh", OUT_ZH)
    build_chart(data, "en", OUT_EN)
    print(f"Saved: {OUT_ZH}")
    print(f"Saved: {OUT_EN}")


if __name__ == "__main__":
    main()

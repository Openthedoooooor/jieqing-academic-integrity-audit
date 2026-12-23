import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 180
plt.rcParams["savefig.dpi"] = 180

OUT = r"d:\coding\论文审查\docs\figures"
os.makedirs(OUT, exist_ok=True)

NAVY = "#1B365D"
BLUE = "#2B6CB0"
TEAL = "#0D9488"
RED = "#C53030"
AMBER = "#D97706"
SLATE = "#475569"
LIGHT_BG = "#F8FAFC"
GRID = "#E2E8F0"


def style_ax(ax):
    ax.set_facecolor(LIGHT_BG)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.grid(axis="x", linestyle="--", alpha=0.6, color=GRID, zorder=0)


# =========================================================================
# FIG 1: Global Mechanistic Bifurcation (Domestic vs International Blinded)
# =========================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.4), gridspec_kw={"width_ratios": [1.35, 1.0]})
fig.patch.set_facecolor("white")

cohorts = [
    "纯欧美 Nature 系列汇总\n(N=240, 1,035 工作簿)",
    "盲测 Nat Commun — 纯欧美\n(M36+M38, N=100)",
    "盲测 Nat Commun — 中国大陆\n(M36+M38, N=100)",
    "盲测生医 Nature 旗舰 — 欧美\n(M41, N=40)",
    "盲测生医 Nature 旗舰 — 大陆\n(M41, N=40)",
    "盲测 Sci Adv / PNAS — 欧美\n(M31, N=60)",
    "盲测 Sci Adv / PNAS — 大陆\n(M31, N=60)",
    "东亚对照 — 日本 / 韩国\n(M40, 各 N=20)",
    "东亚对照 — 新加坡 (零大陆关联)\n(M40, N=20)",
]
exact_copy = [3.33, 3.00, 2.00, 2.50, 2.50, 0.00, 1.67, 0.00, 0.00]
synthetic =  [0.00, 0.00, 0.00, 0.00, 0.00, 1.67, 0.00, 0.00, 10.00]

y = np.arange(len(cohorts))[::-1]
h = 0.36
style_ax(ax1)
b1 = ax1.barh(y + h/2, exact_copy, height=h, color=BLUE, label="1.0× 原样复制粘贴（制表/拼装错误）", zorder=3)
b2 = ax1.barh(y - h/2, synthetic, height=h, color=RED, label="非平凡数学合成（k≠1 倍乘 / 平移 / 活公式）", zorder=3)

ax1.set_yticks(y)
ax1.set_yticklabels(cohorts, fontsize=8.8)
ax1.set_xlabel("检出率 (%)", fontsize=10, fontweight="bold", color=NAVY)
ax1.set_xlim(0, 13.0)
ax1.set_title("A. 顶刊 Source Data 盲法对照：全球机制分水岭", fontsize=11.5, fontweight="bold", color=NAVY, pad=10)

for bar, val in zip(b1, exact_copy):
    if val > 0:
        ax1.text(val + 0.18, bar.get_y() + bar.get_height()/2, f"{val:.2f}%", va="center", fontsize=8, color=BLUE, fontweight="bold")
for bar, val in zip(b2, synthetic):
    lbl = f"{val:.2f}%" if val > 0 else "0.00%"
    col = RED if val > 0 else "#94A3B8"
    ax1.text(val + 0.18, bar.get_y() + bar.get_height()/2, lbl, va="center", fontsize=8, color=col, fontweight="bold" if val > 0 else "normal")

ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.2)

# Panel B: 10-Yr Locked Clinical Regression XML (M34) + Exposure-Matched Global Reg (M22/M24)
style_ax(ax2)
ax2.grid(axis="x", visible=False)
ax2.grid(axis="y", linestyle="--", alpha=0.6, color=GRID, zorder=0)

groups_b = [
    "M34 临床回归\n中国大陆\n(15/700)",
    "M34 临床回归\n欧美对照\n(0/350)",
    "M34 医学 AI\n中国大陆*\n(3/300)",
    "M34 医学 AI\n欧美对照\n(4/150)",
    "M22 暴露匹配\n中国大陆\n(107/1806)",
    "M22 暴露匹配\n发达六国\n(17/1188)",
]
vals_b = [2.14, 0.00, 1.00, 2.67, 5.92, 1.43]
cols_b = [RED, BLUE, AMBER, BLUE, RED, BLUE]
xb = np.arange(len(groups_b))
bars_b = ax2.bar(xb, vals_b, width=0.58, color=cols_b, zorder=3)
ax2.set_xticks(xb)
ax2.set_xticklabels(groups_b, fontsize=8.2)
ax2.set_ylabel("L1 异常检出率 (%)", fontsize=10, fontweight="bold", color=NAVY)
ax2.set_ylim(0, 7.6)
ax2.set_title("B. 开放全文 XML 闭合数学跨区域对照（红队校准）", fontsize=11.5, fontweight="bold", color=NAVY, pad=10)

for bar, v in zip(bars_b, vals_b):
    ax2.text(bar.get_x() + bar.get_width()/2, v + 0.15, f"{v:.2f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY)

ax2.annotate("p = 0.00385**", xy=(0.5, 2.75), ha="center", fontsize=8.5, fontweight="bold", color=RED,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8))
ax2.annotate("p = 0.229 (NS)", xy=(2.5, 3.35), ha="center", fontsize=8.2, color=SLATE,
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#CBD5E1", lw=0.8))
ax2.annotate("OR = 4.34\np = 2.08e-10", xy=(4.5, 6.55), ha="center", fontsize=8.2, fontweight="bold", color=RED,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8))

fig.suptitle("国内外双盲对比：1.0× 制表复制全球持平，非平凡合成与临床回归闭合异常呈显著分化", fontsize=13, fontweight="bold", color=NAVY, y=0.98)
fig.text(0.5, 0.01, "注：全部国际对照已由 40 路独立红队在 R1 补齐 .xls/Rule #7 统一重扫（1,228 工作簿零新增欧美日韩合成假阴性，零泄漏进入内地主账）；*M34 医学 AI 已剔除 1 篇红队撤回 FP。",
         ha="center", fontsize=8, color=SLATE)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig1_global_mechanistic_bifurcation.png"))
plt.close()


# =========================================================================
# FIG 2: 17-Year Temporal Trends (ICLAC 5x Drop vs Primer BLAST Flat) + Domain Split
# =========================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.0), gridspec_kw={"width_ratios": [1.55, 1.0]})
fig.patch.set_facecolor("white")

eras = ["2010–2014\n(前 STR 时代\nN=78 / 54含序)", "2015–2019\n(过渡期\nN=180 / 115含序)", "2020–2024\n(后 STR 时代\nN=474 / 201含序)", "2025–2026\n(近两年\nN=452 / 142含序)"]
# Compute exact 2020-2024 & 2025-2026 from CSV rows:
# 2020-2024: scanned=99+132+43+47+153=474, iclac=2+4+2+0+4=12 (2.53%), seq=43+54+14+24+66=201, l1=5+6+0+4+7=22 (10.95%)
# 2025-2026: scanned=137+315=452, iclac=1+2=3 (0.66%), seq=38+104=142, l1=1+9=10 (7.04%)
iclac_era = [7.69, 8.33, 12/474*100, 3/452*100]
blast_era = [9.26, 8.70, 22/201*100, 10/142*100]

x = np.arange(len(eras))
ax1.set_facecolor(LIGHT_BG)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.grid(axis="y", linestyle="--", alpha=0.6, color=GRID, zorder=0)

ax1.plot(x, blast_era, marker="o", lw=2.8, ms=8.5, color=RED, label="引物/shRNA 错靶硬 L1（17 年零改善：8.88% → 9.33%, p=0.79）", zorder=4)
ax1.plot(x, iclac_era, marker="s", lw=2.8, ms=8.5, color=TEAL, label="ICLAC 误认细胞系 L2（暴跌 5.0×：8.14% → 1.62%, p=1.42e-6）", zorder=4)

for xi, (bv, iv) in enumerate(zip(blast_era, iclac_era)):
    ax1.text(xi, bv + 0.55, f"{bv:.2f}%", ha="center", fontsize=9, fontweight="bold", color=RED)
    offset = -1.15 if xi == 1 else (0.55 if xi >= 2 else -1.15)
    ax1.text(xi, iv + offset, f"{iv:.2f}%", ha="center", fontsize=9, fontweight="bold", color=TEAL)

ax1.set_xticks(x)
ax1.set_xticklabels(eras, fontsize=8.8)
ax1.set_ylabel("检出率 (%)", fontsize=10, fontweight="bold", color=NAVY)
ax1.set_ylim(0, 15.8)
ax1.set_title("A. 17 年双轨趋势（N=1,184 统一队列）：工具可查项暴跌，隐蔽错靶零改善", fontsize=10.8, fontweight="bold", color=NAVY, pad=10)
ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.2)
ax1.annotate("2026 单年降至 0.63%", xy=(3, 0.95), xytext=(2.15, 4.8),
             arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
             fontsize=8.5, fontweight="bold", color=TEAL,
             bbox=dict(boxstyle="round,pad=0.25", fc="#F0FDFA", ec=TEAL, lw=0.8))

# Panel B: Medicine vs Life Science split
ax2.set_facecolor(LIGHT_BG)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.grid(axis="y", linestyle="--", alpha=0.6, color=GRID, zorder=0)

dom_labels = ["引物/shRNA 错靶\n(硬 L1)", "ICLAC 误认细胞系\n(L2)"]
med_vals = [13.42, 3.67]
life_vals = [2.88, 2.23]
xd = np.arange(len(dom_labels))
w = 0.32
bm = ax2.bar(xd - w/2, med_vals, width=w, color=RED, label="纯医学科学部 (8*)\n(N=681 / 298 含序)", zorder=3)
bl = ax2.bar(xd + w/2, life_vals, width=w, color=BLUE, label="纯生命科学部 (3*)\n(N=494 / 208 含序)", zorder=3)

for bar, v in zip(bm, med_vals):
    ax2.text(bar.get_x() + bar.get_width()/2, v + 0.3, f"{v:.2f}%", ha="center", fontsize=9, fontweight="bold", color=RED)
for bar, v in zip(bl, life_vals):
    ax2.text(bar.get_x() + bar.get_width()/2, v + 0.3, f"{v:.2f}%", ha="center", fontsize=9, fontweight="bold", color=BLUE)

ax2.set_xticks(xd)
ax2.set_xticklabels(dom_labels, fontsize=9.5, fontweight="bold")
ax2.set_ylabel("检出率 (%)", fontsize=10, fontweight="bold", color=NAVY)
ax2.set_ylim(0, 17.5)
ax2.set_title("B. 医学 vs 生命科学分化（4.7× 落差）", fontsize=10.8, fontweight="bold", color=NAVY, pad=10)
ax2.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.2)
ax2.annotate("4.7× 显著落差\np = 2.79e-5", xy=(0, 13.8), xytext=(0.15, 15.2), ha="center",
             fontsize=8.5, fontweight="bold", color=RED,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8))

fig.suptitle("趋势性发现（2010–2026）：显性细胞系治理成效显著，隐蔽试剂序列与源数据异常持续顽固", fontsize=12.8, fontweight="bold", color=NAVY, y=0.98)
fig.text(0.5, 0.01, "数据来源：jieqing_17yr_primer_iclac_timeseries_v2.csv（经 RT-18/RT-39 复核算术精确、零跨波重复、零非内地漏网）。",
         ha="center", fontsize=8, color=SLATE)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig2_17yr_temporal_trends.png"))
plt.close()


# =========================================================================
# FIG 3: Institution & Discipline Unbiased Baselines (Red-Team Calibrated!)
# =========================================================================
fig, ax = plt.subplots(figsize=(12.2, 5.6))
fig.patch.set_facecolor("white")
style_ax(ax)

inst_labels = [
    "顶尖大学校本部 Ring-3 基线（C1+C4 汇总, 0/58）",
    "国家综合旗舰医院补充队列（C208 零预扣, 1/80）",
    "国家顶级癌症中心 4 院（C252 零预扣, 1/78）",
    "国家 Top-10 综合旗舰医院（C216+C218+C246 校准, 4/240）",
    "国家顶级专科医院 4 院（C257 零预扣, 1/58）",
    "生医 Nature 旗舰子刊中国对照基线（M26 盲测, 3/100）",
    "C9 顶尖高校物理/工程/材料（C240+C242 去重校准, 10/158）",
    "211 理工高校化学/材料（C219+C226, 10/156）",
    "附属临床医院 Ring-3 基线（C3+C5+C11 严格通讯校准, 7/96）",
    "化学旗舰 Nature Chemistry（C238+C247 去漏校准, 3/39）",
    "地方头部附属临床医院 Ring-3（ZZU1H 严格通讯校准, 3/30）",
    "地方高校化学/材料队列（ZZU 化材去重去误校准, 3/29）",
]
inst_rates = [0.00, 1.25, 1.28, 1.67, 1.72, 3.00, 6.33, 6.41, 7.29, 7.69, 10.00, 10.34]
inst_colors = [
    TEAL, TEAL, TEAL, TEAL, TEAL,
    BLUE,
    AMBER, AMBER,
    RED, AMBER, RED, RED,
]

yi = np.arange(len(inst_labels))[::-1]
bars = ax.barh(yi, inst_rates, height=0.62, color=inst_colors, zorder=3)
ax.set_yticks(yi)
ax.set_yticklabels(inst_labels, fontsize=9)
ax.set_xlabel("开放 Source Data L1 异常检出率（%，红队校准无偏口径）", fontsize=10, fontweight="bold", color=NAVY)
ax.set_xlim(0, 12.6)
ax.set_title("机构层级与学科结构对比（全部采用 40 路独立红队校准后的真实分母与严格通讯口径）", fontsize=12, fontweight="bold", color=NAVY, pad=12)

for bar, val in zip(bars, inst_rates):
    ax.text(val + 0.18, bar.get_y() + bar.get_height()/2, f"{val:.2f}%", va="center", fontsize=8.8, fontweight="bold", color=NAVY)

# Legend patches
from matplotlib.patches import Patch
legend_handles = [
    Patch(facecolor=TEAL, label="低风险洁净基线（校本部与国家顶级旗舰医院：0.0%–1.7%）"),
    Patch(facecolor=BLUE, label="生医顶刊盲测基线（3.0%）"),
    Patch(facecolor=AMBER, label="化学/材料/工程学科高发带（C9 与 211 完全持平：6.3%–7.7%）"),
    Patch(facecolor=RED, label="高风险结构热点（部分地方医院与地方化材：7.3%–10.3%）"),
]
ax.legend(handles=legend_handles, loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.3)

fig.text(0.5, 0.01, "红队纠偏说明：本图已剔除原 v3 中被证伪的“Top-10 医院 0/300”（实为 4/240）、预扣 5 万+ DOI 队列、发现种子偏差（HMU 药学）及跨校重名/非内地漏网。",
         ha="center", fontsize=8, color=SLATE)
plt.tight_layout(rect=[0, 0.04, 1, 0.98])
plt.savefig(os.path.join(OUT, "fig3_institution_discipline_comparison.png"))
plt.close()


# =========================================================================
# FIG 4: Dual Panel — Left: 8 Manipulation Mechanisms; Right: 40-Agent Red Team Calibration
# =========================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.3), gridspec_kw={"width_ratios": [1.25, 1.0]})
fig.patch.set_facecolor("white")

mechs = [
    "① 精确整块 / 跨组 / 跨基因克隆",
    "② 恒定平移偏置 + 高精小数尾数锁定",
    "③ 零公式恒定倍乘 (B=k×A) / 1D 仿射",
    "④ 键盘顺序敲击 / 人工递增小数",
    "⑤ 临床患者队列整行 / 多指标克隆",
    "⑥ 硬编码对称中点三复孔 [M±δ, M]",
    "⑦ 活体 OOXML 合成公式 / 未删批注",
    "⑧ 排序断裂 / 代数反推 / 守恒律违背",
]
mech_cnts = [892, 230, 113, 87, 73, 66, 21, 16]
mech_pcts = [c / 1037 * 100 for c in mech_cnts]

ym = np.arange(len(mechs))[::-1]
style_ax(ax1)
bm = ax1.barh(ym, mech_pcts, height=0.6, color=BLUE, zorder=3)
bm[0].set_color(NAVY)
bm[1].set_color(RED)
bm[2].set_color(RED)
bm[5].set_color(AMBER)
bm[6].set_color(RED)

ax1.set_yticks(ym)
ax1.set_yticklabels(mechs, fontsize=8.8)
ax1.set_xlabel("占 Source Data Excel L1 论文比例（%，单篇可并存多种手法）", fontsize=9.5, fontweight="bold", color=NAVY)
ax1.set_xlim(0, 105)
ax1.set_title("A. 未撤稿顶刊 Source Data 八大异常手法谱系（N=1,037）", fontsize=11.2, fontweight="bold", color=NAVY, pad=10)

for bar, pct, cnt in zip(bm, mech_pcts, mech_cnts):
    ax1.text(pct + 1.2, bar.get_y() + bar.get_height()/2, f"{pct:.1f}% ({cnt} 篇)", va="center", fontsize=8.4, fontweight="bold", color=NAVY)

# Panel B: 40-Agent Red Team Reconciliation of 1,539 Master L1 Rows
rt_cats = [
    "确证优先调查 L1\n(1,228 直验 + 6 继承)",
    "限定保留 (QUALIFIED)\n须分栏单列",
    "降级 L2 (DEMOTE)\n含管道 L2 泄漏",
    "非中国内地漏网\n(FP-10 隔离)",
    "已有针对性勘误/EOC\n(FP-9 移出未处置)",
    "纯假阳性误报\n(RETRACT_CLAIM_FP)",
    "无公开原件待查\n(跨服抢救 65→10)",
]
rt_cnts = [1234, 195, 34, 28, 27, 11, 10]
rt_cols = [NAVY, AMBER, "#64748B", "#7C3AED", BLUE, RED, "#94A3B8"]

yr = np.arange(len(rt_cats))[::-1]
style_ax(ax2)
br = ax2.barh(yr, rt_cnts, height=0.6, color=rt_cols, zorder=3)
ax2.set_yticks(yr)
ax2.set_yticklabels(rt_cats, fontsize=8.6)
ax2.set_xlabel("独立论文篇数（总计 1,539 篇，99.6% 逐篇复核）", fontsize=9.5, fontweight="bold", color=NAVY)
ax2.set_xlim(0, 1520)
ax2.set_title("B. 40 路独立红队对 1,539 篇主总账全量校准裁决", fontsize=11.2, fontweight="bold", color=NAVY, pad=10)

for bar, cnt in zip(br, rt_cnts):
    pct = cnt / 1539 * 100
    ax2.text(cnt + 18, bar.get_y() + bar.get_height()/2, f"{cnt} ({pct:.2f}%)", va="center", fontsize=8.5, fontweight="bold", color=NAVY)

fig.suptitle("异常手法谱系与 40 路独立红队去噪质控：实测纯假阳性 0.71%，已撤稿残留 0.00%", fontsize=12.8, fontweight="bold", color=NAVY, y=0.98)
fig.text(0.5, 0.01, "注：红队在 1,539 篇中强制剥离 100 篇（6.50%：34 降级 L2 + 28 非内地 + 27 已勘误/EOC + 11 纯 FP），另单列 195 篇限定保留，确保零过度断言。",
         ha="center", fontsize=8, color=SLATE)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig4_mechanisms_and_redteam_audit.png"))
plt.close()

print("Generated 4 figures successfully in", OUT)

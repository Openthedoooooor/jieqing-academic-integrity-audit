import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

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
    "欧美 Nature 系列汇总\n(N=240, 1,035 份工作簿)",
    "Nat Commun 盲测 — 欧美\n(M36+M38, N=100)",
    "Nat Commun 盲测 — 中国内地\n(M36+M38, N=100)",
    "生医 Nature 旗舰盲测 — 欧美\n(M41, N=40)",
    "生医 Nature 旗舰盲测 — 中国内地\n(M41, N=40)",
    "Sci Adv / PNAS 盲测 — 欧美\n(M31, N=60)",
    "Sci Adv / PNAS 盲测 — 中国内地\n(M31, N=60)",
    "东亚对照 — 日本 / 韩国\n(M40, 各 N=20)",
    "东亚对照 — 新加坡（无内地关联）\n(M40, N=20)",
]
exact_copy = [3.33, 3.00, 2.00, 2.50, 2.50, 0.00, 1.67, 0.00, 0.00]
synthetic =  [0.00, 0.00, 0.00, 0.00, 0.00, 1.67, 0.00, 0.00, 10.00]

y = np.arange(len(cohorts))[::-1]
h = 0.36
style_ax(ax1)
b1 = ax1.barh(y + h/2, exact_copy, height=h, color=BLUE, label="1.0× 原样复制粘贴（制表或拼装失误）", zorder=3)
b2 = ax1.barh(y - h/2, synthetic, height=h, color=RED, label="非平凡数学合成（k≠1 缩放 / 平移 / 合成公式）", zorder=3)

ax1.set_yticks(y)
ax1.set_yticklabels(cohorts, fontsize=8.8)
ax1.set_xlabel("异常检出率 (%)", fontsize=10, fontweight="bold", color=NAVY)
ax1.set_xlim(0, 13.0)
ax1.set_title("A. 顶刊公开源数据双盲对照：复制失误与数学合成的分野", fontsize=11.0, fontweight="bold", color=NAVY, pad=10)

for bar, val in zip(b1, exact_copy):
    if val > 0:
        ax1.text(val + 0.18, bar.get_y() + bar.get_height()/2, f"{val:.2f}%", va="center", fontsize=8, color=BLUE, fontweight="bold")
for bar, val in zip(b2, synthetic):
    lbl = f"{val:.2f}%" if val > 0 else "0.00%"
    col = RED if val > 0 else "#94A3B8"
    ax1.text(val + 0.18, bar.get_y() + bar.get_height()/2, lbl, va="center", fontsize=8, color=col, fontweight="bold" if val > 0 else "normal")

ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.2)

# Panel B
style_ax(ax2)
ax2.grid(axis="x", visible=False)
ax2.grid(axis="y", linestyle="--", alpha=0.6, color=GRID, zorder=0)

groups_b = [
    "临床回归\n中国内地\n(15/700)",
    "临床回归\n欧美对照\n(0/350)",
    "医学 AI\n中国内地*\n(3/300)",
    "医学 AI\n欧美对照\n(4/150)",
    "暴露匹配回归\n中国内地\n(107/1806)",
    "暴露匹配回归\n发达六国\n(17/1188)",
]
vals_b = [2.14, 0.00, 1.00, 2.67, 5.92, 1.43]
cols_b = [RED, BLUE, AMBER, BLUE, RED, BLUE]
xb = np.arange(len(groups_b))
bars_b = ax2.bar(xb, vals_b, width=0.58, color=cols_b, zorder=3)
ax2.set_xticks(xb)
ax2.set_xticklabels(groups_b, fontsize=8.2)
ax2.set_ylabel("确证异常率 (%)", fontsize=10, fontweight="bold", color=NAVY)
ax2.set_ylim(0, 7.6)
ax2.set_title("B. 开放全文统计表格算术一致性跨区域对照", fontsize=11.0, fontweight="bold", color=NAVY, pad=10)

for bar, v in zip(bars_b, vals_b):
    ax2.text(bar.get_x() + bar.get_width()/2, v + 0.15, f"{v:.2f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY)

ax2.annotate("p = 0.00385**", xy=(0.5, 2.75), ha="center", fontsize=8.5, fontweight="bold", color=RED,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8))
ax2.annotate("p = 0.229 (无显著差异)", xy=(2.5, 3.35), ha="center", fontsize=8.0, color=SLATE,
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#CBD5E1", lw=0.8))
ax2.annotate("OR = 4.34\np = 2.08e-10", xy=(4.5, 6.55), ha="center", fontsize=8.2, fontweight="bold", color=RED,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8))

fig.suptitle("国内外双盲对比：原样表格复制全球趋同，非平凡数学合成与临床回归异常显著分化", fontsize=12.6, fontweight="bold", color=NAVY, y=0.98)
fig.text(0.5, 0.01, "注：全部 1,228 份国际对照工作簿均经统一高敏口径重扫（含旧版 .xls 与部分组平移检测）；*医学 AI 内地组已扣除 1 例交叉复核撤回误报。",
         ha="center", fontsize=8, color=SLATE)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig1_global_mechanistic_bifurcation.png"))
plt.close()


# =========================================================================
# FIG 2: 17-Year Temporal Trends + Domain Split
# =========================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.0), gridspec_kw={"width_ratios": [1.55, 1.0]})
fig.patch.set_facecolor("white")

eras = [
    "2010–2014\n(前 STR 规范期\nN=78 / 54含序)",
    "2015–2019\n(过渡期\nN=180 / 115含序)",
    "2020–2024\n(后 STR 时期\nN=474 / 201含序)",
    "2025–2026\n(近两年\nN=452 / 142含序)",
]
iclac_era = [7.69, 8.33, 12/474*100, 3/452*100]
blast_era = [9.26, 8.70, 22/201*100, 10/142*100]

x = np.arange(len(eras))
ax1.set_facecolor(LIGHT_BG)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.grid(axis="y", linestyle="--", alpha=0.6, color=GRID, zorder=0)

ax1.plot(x, blast_era, marker="o", lw=2.8, ms=8.5, color=RED, label="引物/shRNA 错靶异常（17 年无下降：8.88% → 9.33%, p=0.79）", zorder=4)
ax1.plot(x, iclac_era, marker="s", lw=2.8, ms=8.5, color=TEAL, label="ICLAC 误认细胞系（下降 5.0 倍：8.14% → 1.62%, p=1.42e-6）", zorder=4)

for xi, (bv, iv) in enumerate(zip(blast_era, iclac_era)):
    ax1.text(xi, bv + 0.55, f"{bv:.2f}%", ha="center", fontsize=9, fontweight="bold", color=RED)
    offset = -1.2 if xi <= 1 else (0.55 if xi == 2 else 0.7)
    ax1.text(xi, iv + offset, f"{iv:.2f}%", ha="center", fontsize=9, fontweight="bold", color=TEAL)

ax1.set_xticks(x)
ax1.set_xticklabels(eras, fontsize=8.8)
ax1.set_ylabel("检出率 (%)", fontsize=10, fontweight="bold", color=NAVY)
ax1.set_ylim(0, 15.8)
ax1.set_title("A. 17 年纵向追踪（N=1,184）：显性缺陷快速收窄，隐蔽错靶长期滞留", fontsize=10.6, fontweight="bold", color=NAVY, pad=10)
ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.2)
ax1.annotate("2026 年单年降至 0.63%", xy=(2.95, 0.85), xytext=(2.0, 5.2),
             arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
             fontsize=8.5, fontweight="bold", color=TEAL,
             bbox=dict(boxstyle="round,pad=0.25", fc="#F0FDFA", ec=TEAL, lw=0.8))

# Panel B
ax2.set_facecolor(LIGHT_BG)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.grid(axis="y", linestyle="--", alpha=0.6, color=GRID, zorder=0)

dom_labels = ["引物/shRNA 错靶\n（一级异常）", "ICLAC 误认细胞系\n（二级规范缺陷）"]
med_vals = [13.42, 3.67]
life_vals = [2.88, 2.23]
xd = np.arange(len(dom_labels))
w = 0.32
bm = ax2.bar(xd - w/2, med_vals, width=w, color=RED, label="纯医学科学部\n(N=681 / 298 含序)", zorder=3)
bl = ax2.bar(xd + w/2, life_vals, width=w, color=BLUE, label="纯生命科学部\n(N=494 / 208 含序)", zorder=3)

for bar, v in zip(bm, med_vals):
    ax2.text(bar.get_x() + bar.get_width()/2, v + 0.3, f"{v:.2f}%", ha="center", fontsize=9, fontweight="bold", color=RED)
for bar, v in zip(bl, life_vals):
    ax2.text(bar.get_x() + bar.get_width()/2, v + 0.3, f"{v:.2f}%", ha="center", fontsize=9, fontweight="bold", color=BLUE)

ax2.set_xticks(xd)
ax2.set_xticklabels(dom_labels, fontsize=9.2, fontweight="bold")
ax2.set_ylabel("检出率 (%)", fontsize=10, fontweight="bold", color=NAVY)
ax2.set_ylim(0, 17.5)
ax2.set_title("B. 医学与基础生命科学的显著分化（4.7 倍落差）", fontsize=10.6, fontweight="bold", color=NAVY, pad=10)
ax2.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.2)
ax2.annotate("4.7× 落差\np = 2.79e-5", xy=(0, 13.8), xytext=(0.15, 15.2), ha="center",
             fontsize=8.5, fontweight="bold", color=RED,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8))

fig.suptitle("2010–2026 年长期趋势：期刊制度能拦截显性细胞系错误，但难以触及隐蔽序列与源数据", fontsize=12.4, fontweight="bold", color=NAVY, y=0.98)
fig.text(0.5, 0.01, "数据来源：17 年杰青生命科学与医学统一无偏队列（N=1,184 篇全文，512 篇含可比对序列，零跨波重复）。",
         ha="center", fontsize=8, color=SLATE)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig2_17yr_temporal_trends.png"))
plt.close()


# =========================================================================
# FIG 3: Institution & Discipline Unbiased Baselines
# =========================================================================
fig, ax = plt.subplots(figsize=(12.2, 5.6))
fig.patch.set_facecolor("white")
style_ax(ax)

inst_labels = [
    "顶尖大学校本部基础学院基线（0/58）",
    "国家综合旗舰医院补充样本（零预扣, 1/80）",
    "国家顶级癌症中心 4 院（零预扣, 1/78）",
    "国家 Top-10 综合旗舰医院（去重校准, 4/240）",
    "国家顶级专科医院 4 院（零预扣, 1/58）",
    "生医 Nature 旗舰子刊内地盲测基线（3/100）",
    "C9 高校物理 / 工程 / 材料（去重校准, 10/158）",
    "211 理工高校化学 / 材料（10/156）",
    "地方及附属临床医院独立基线（严格通讯口径, 7/96）",
    "化学旗舰 Nature Chemistry（去漏校准, 3/39）",
    "地方头部附属医院独立基线（严格通讯口径, 3/30）",
    "地方高校化学 / 材料样本（去重校准, 3/29）",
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
ax.set_xlabel("公开 Source Data 一级异常检出率（%，交叉复核校准无偏口径）", fontsize=10, fontweight="bold", color=NAVY)
ax.set_xlim(0, 12.6)
ax.set_title("机构层级与学科结构对比：头部医院与基础学院整体洁净，化材理工跨校趋同高发", fontsize=11.8, fontweight="bold", color=NAVY, pad=12)

for bar, val in zip(bars, inst_rates):
    ax.text(val + 0.18, bar.get_y() + bar.get_height()/2, f"{val:.2f}%", va="center", fontsize=8.8, fontweight="bold", color=NAVY)

legend_handles = [
    Patch(facecolor=TEAL, label="低风险区间（校本部与国家头部医院：0.0%–1.7%）"),
    Patch(facecolor=BLUE, label="生医顶刊盲测参考线（3.0%）"),
    Patch(facecolor=AMBER, label="化学/材料/工程高发带（C9 与 211 持平：6.3%–7.7%）"),
    Patch(facecolor=RED, label="结构性高发样本（部分地方临床医院与地方化材：7.3%–10.3%）"),
]
ax.legend(handles=legend_handles, loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.3)

fig.text(0.5, 0.01, "口径说明：全部样本均经独立交叉复核校正分母，已剔除预先排除既往 DOI 导致的残差偏差、发现种子纳入偏差及跨校重名错配。",
         ha="center", fontsize=8, color=SLATE)
plt.tight_layout(rect=[0, 0.04, 1, 0.98])
plt.savefig(os.path.join(OUT, "fig3_institution_discipline_comparison.png"))
plt.close()


# =========================================================================
# FIG 4: Dual Panel — Left: 8 Manipulation Mechanisms; Right: Cross-Verification Funnel
# =========================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.3), gridspec_kw={"width_ratios": [1.25, 1.0]})
fig.patch.set_facecolor("white")

mechs = [
    "① 精确整块 / 跨组 / 跨基因复制",
    "② 恒定平移偏置 + 高精小数尾数锁定",
    "③ 无公式恒定倍乘 (B=k×A) / 1D 仿射",
    "④ 键盘顺序敲击 / 人工递增小数",
    "⑤ 临床患者队列整行 / 多指标克隆",
    "⑥ 硬编码对称中点三复孔 [M±δ, M]",
    "⑦ 残留合成公式 / 未删批注泄露",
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
ax1.set_xlabel("占 Source Data 异常论文比例（%，单篇可并存多种特征）", fontsize=9.5, fontweight="bold", color=NAVY)
ax1.set_xlim(0, 105)
ax1.set_title("A. 未撤稿顶刊 Source Data 八大异常手法分布（N=1,037）", fontsize=11.0, fontweight="bold", color=NAVY, pad=10)

for bar, pct, cnt in zip(bm, mech_pcts, mech_cnts):
    ax1.text(pct + 1.2, bar.get_y() + bar.get_height()/2, f"{pct:.1f}% ({cnt} 篇)", va="center", fontsize=8.4, fontweight="bold", color=NAVY)

# Panel B
rt_cats = [
    "确证优先核查\n（1,228 直验 + 6 继承）",
    "限定保留（存在替代解释）\n单列披露、不计入铁证",
    "降级为二级缺陷\n（含汇总规则误升）",
    "非中国内地通讯论文\n（移出内地统计）",
    "已有针对性勘误或关注声明\n（移出未处置清单）",
    "复核撤回误报\n（实测纯误报率 0.71%）",
    "缺少公开原件待查\n（经跨库回溯压降至 10 篇）",
]
rt_cnts = [1234, 195, 34, 28, 27, 11, 10]
rt_cols = [NAVY, AMBER, "#64748B", "#7C3AED", BLUE, RED, "#94A3B8"]

yr = np.arange(len(rt_cats))[::-1]
style_ax(ax2)
br = ax2.barh(yr, rt_cnts, height=0.6, color=rt_cols, zorder=3)
ax2.set_yticks(yr)
ax2.set_yticklabels(rt_cats, fontsize=8.5)
ax2.set_xlabel("独立论文篇数（总计 1,539 篇，99.6% 逐篇原件复核）", fontsize=9.5, fontweight="bold", color=NAVY)
ax2.set_xlim(0, 1520)
ax2.set_title("B. 1,539 篇候选异常论文的独立交叉复核分级结果", fontsize=11.0, fontweight="bold", color=NAVY, pad=10)

for bar, cnt in zip(br, rt_cnts):
    pct = cnt / 1539 * 100
    ax2.text(cnt + 18, bar.get_y() + bar.get_height()/2, f"{cnt} ({pct:.2f}%)", va="center", fontsize=8.5, fontweight="bold", color=NAVY)

fig.suptitle("异常手法谱系与交叉复核去噪：实测纯误报率 0.71%，已撤稿残留 0.00%", fontsize=12.6, fontweight="bold", color=NAVY, y=0.98)
fig.text(0.5, 0.01, "注：独立交叉复核从 1,539 篇候选中剔除或剥离 100 篇（6.50%），并将 195 篇存在替代解释的案例单列，避免过度定性。",
         ha="center", fontsize=8, color=SLATE)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig4_mechanisms_and_redteam_audit.png"))
plt.close()

print("Regenerated 4 Economist-style figures successfully.")

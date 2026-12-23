import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "Helvetica", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 180
plt.rcParams["savefig.dpi"] = 180

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures_en")
os.makedirs(OUT, exist_ok=True)

NAVY = "#1B365D"
BLUE = "#2B6CB0"
TEAL = "#0D9488"
RED = "#C53030"
AMBER = "#D97706"
SLATE = "#475569"
LIGHT_BG = "#F8FAFC"
GRID = "#E2E8F0"


def style_ax(ax, grid_axis="x"):
    ax.set_facecolor(LIGHT_BG)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.tick_params(colors="#1E293B")
    ax.grid(axis=grid_axis, linestyle="--", alpha=0.65, color=GRID, zorder=0)


# =========================================================================
# FIG 1: Global Mechanistic Bifurcation (Domestic vs International Blinded)
# =========================================================================
fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(14.4, 5.8), gridspec_kw={"width_ratios": [1.38, 1.0]}
)
fig.patch.set_facecolor("white")

cohorts = [
    "Western Nature-family pooled\n(N = 240; 1,035 workbooks)",
    "Nat Commun blinded — West\n(M36+M38, N = 100)",
    "Nat Commun blinded — China\n(M36+M38, N = 100)",
    "Biomed Nature flagships — West\n(M41, N = 40)",
    "Biomed Nature flagships — China\n(M41, N = 40)",
    "Sci Adv / PNAS blinded — West\n(M31, N = 60)",
    "Sci Adv / PNAS blinded — China\n(M31, N = 60)",
    "East Asia control — Japan / S. Korea\n(M40, N = 20 each)",
    "East Asia control — Singapore*\n(M40, N = 20; no China link)",
]
exact_copy = [3.33, 3.00, 2.00, 2.50, 2.50, 0.00, 1.67, 0.00, 0.00]
synthetic =  [0.00, 0.00, 0.00, 0.00, 0.00, 1.67, 0.00, 0.00, 10.00]

y = np.arange(len(cohorts))[::-1]
h = 0.36
style_ax(ax1, grid_axis="x")
b1 = ax1.barh(
    y + h / 2, exact_copy, height=h, color=BLUE,
    label="1.0× exact block copy-paste (spreadsheet / assembly error)", zorder=3
)
b2 = ax1.barh(
    y - h / 2, synthetic, height=h, color=RED,
    label="Non-trivial mathematical synthesis (k ≠ 1 scaling / shift / formula)", zorder=3
)

ax1.set_yticks(y)
ax1.set_yticklabels(cohorts, fontsize=8.4)
ax1.set_xlabel("Anomaly detection rate (%)", fontsize=9.8, fontweight="bold", color=NAVY)
ax1.set_xlim(0, 13.0)
ax1.set_title(
    "A. Double-blind source-data controls: copy error vs. synthesis",
    fontsize=10.8, fontweight="bold", color=NAVY, pad=10
)

for bar, val in zip(b1, exact_copy):
    if val > 0:
        ax1.text(
            val + 0.16, bar.get_y() + bar.get_height() / 2,
            f"{val:.2f}%", va="center", fontsize=7.9, color=BLUE, fontweight="bold"
        )
for bar, val in zip(b2, synthetic):
    lbl = f"{val:.2f}%" if val > 0 else "0.00%"
    col = RED if val > 0 else "#94A3B8"
    ax1.text(
        val + 0.16, bar.get_y() + bar.get_height() / 2,
        lbl, va="center", fontsize=7.9, color=col,
        fontweight="bold" if val > 0 else "normal"
    )

ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.0)

# Panel B
style_ax(ax2, grid_axis="y")
groups_b = [
    "Clinical\nregression\nChina\n(15/700)",
    "Clinical\nregression\nWest\n(0/350)",
    "Medical AI\nmetrics\nChina†\n(3/300)",
    "Medical AI\nmetrics\nWest\n(4/150)",
    "Exposure-\nmatched\nChina\n(107/1,806)",
    "Exposure-\nmatched\n6 Dev. Econ.\n(17/1,188)",
]
vals_b = [2.14, 0.00, 1.00, 2.67, 5.92, 1.43]
cols_b = [RED, BLUE, AMBER, BLUE, RED, BLUE]
xb = np.arange(len(groups_b))
bars_b = ax2.bar(xb, vals_b, width=0.58, color=cols_b, zorder=3)
ax2.set_xticks(xb)
ax2.set_xticklabels(groups_b, fontsize=8.0)
ax2.set_ylabel("Confirmed anomaly rate (%)", fontsize=9.8, fontweight="bold", color=NAVY)
ax2.set_ylim(0, 7.9)
ax2.set_title(
    "B. Open-text statistical table arithmetic consistency",
    fontsize=10.8, fontweight="bold", color=NAVY, pad=10
)

for bar, v in zip(bars_b, vals_b):
    ax2.text(
        bar.get_x() + bar.get_width() / 2, v + 0.14,
        f"{v:.2f}%", ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=NAVY
    )

ax2.annotate(
    "p = 0.00385**", xy=(0.5, 2.95), ha="center", fontsize=8.1, fontweight="bold", color=RED,
    bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8)
)
ax2.annotate(
    "p = 0.229\n(n.s.)", xy=(2.5, 3.55), ha="center", fontsize=7.9, color=SLATE,
    bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#CBD5E1", lw=0.8)
)
ax2.annotate(
    "OR = 4.34\np = 2.08e-10", xy=(4.5, 6.75), ha="center", fontsize=8.0, fontweight="bold", color=RED,
    bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8)
)

fig.suptitle(
    "Global Double-Blind Comparison: Exact Copy-Paste Matches, Synthetic Manipulation Diverges",
    fontsize=12.6, fontweight="bold", color=NAVY, y=0.975
)
fig.text(
    0.5, 0.012,
    "Note: All 1,228 international control workbooks were re-scanned under a unified high-sensitivity detector "
    "(including legacy .xls and partial-group shifts). *Zero mainland/HK/MO/TW affiliation. †Excludes 1 retracted false positive.",
    ha="center", fontsize=7.8, color=SLATE
)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig1_global_mechanistic_bifurcation.png"))
plt.close()


# =========================================================================
# FIG 2: 17-Year Temporal Trends + Domain Split
# =========================================================================
fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(13.8, 5.3), gridspec_kw={"width_ratios": [1.55, 1.0]}
)
fig.patch.set_facecolor("white")

eras = [
    "2010–2014\n(Pre-STR era\nN=78 / 54 seq.)",
    "2015–2019\n(Transition era\nN=180 / 115 seq.)",
    "2020–2024\n(Post-STR era\nN=474 / 201 seq.)",
    "2025–2026\n(Most recent\nN=452 / 142 seq.)",
]
iclac_era = [7.69, 8.33, 12 / 474 * 100, 3 / 452 * 100]
blast_era = [9.26, 8.70, 22 / 201 * 100, 10 / 142 * 100]

x = np.arange(len(eras))
style_ax(ax1, grid_axis="y")

ax1.plot(
    x, blast_era, marker="o", lw=2.8, ms=8.5, color=RED,
    label="Primer / shRNA off-target errors (17-yr flat: 8.88% → 9.33%, p = 0.79)", zorder=4
)
ax1.plot(
    x, iclac_era, marker="s", lw=2.8, ms=8.5, color=TEAL,
    label="ICLAC misidentified cell lines (5.0× drop: 8.14% → 1.62%, p = 1.42e-6)", zorder=4
)

for xi, (bv, iv) in enumerate(zip(blast_era, iclac_era)):
    ax1.text(xi, bv + 0.60, f"{bv:.2f}%", ha="center", fontsize=8.8, fontweight="bold", color=RED)
    offset = -1.15 if xi <= 1 else (0.58 if xi == 2 else 0.62)
    ax1.text(xi, iv + offset, f"{iv:.2f}%", ha="center", fontsize=8.8, fontweight="bold", color=TEAL)

ax1.set_xticks(x)
ax1.set_xticklabels(eras, fontsize=8.6)
ax1.set_ylabel("Detection rate (%)", fontsize=9.8, fontweight="bold", color=NAVY)
ax1.set_ylim(0, 16.5)
ax1.set_title(
    "A. 17-year trajectory (N = 1,184): visible errors fell, hidden ones persisted",
    fontsize=10.5, fontweight="bold", color=NAVY, pad=10
)
ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.0)
ax1.annotate(
    "0.63% in 2026 alone",
    xy=(2.96, 0.80), xytext=(1.95, 4.9),
    arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
    fontsize=8.3, fontweight="bold", color=TEAL,
    bbox=dict(boxstyle="round,pad=0.25", fc="#F0FDFA", ec=TEAL, lw=0.8)
)

# Panel B
style_ax(ax2, grid_axis="y")
dom_labels = ["Primer / shRNA\noff-target error\n(primary anomaly)", "ICLAC misidentified\ncell line\n(secondary defect)"]
med_vals = [13.42, 3.67]
life_vals = [2.88, 2.23]
xd = np.arange(len(dom_labels))
w = 0.32
bm = ax2.bar(xd - w / 2, med_vals, width=w, color=RED, label="Clinical medicine\n(N = 681; 298 seq.)", zorder=3)
bl = ax2.bar(xd + w / 2, life_vals, width=w, color=BLUE, label="Basic life sciences\n(N = 494; 208 seq.)", zorder=3)

for bar, v in zip(bm, med_vals):
    ax2.text(
        bar.get_x() + bar.get_width() / 2, v + 0.32,
        f"{v:.2f}%", ha="center", fontsize=8.8, fontweight="bold", color=RED
    )
for bar, v in zip(bl, life_vals):
    ax2.text(
        bar.get_x() + bar.get_width() / 2, v + 0.32,
        f"{v:.2f}%", ha="center", fontsize=8.8, fontweight="bold", color=BLUE
    )

ax2.set_xticks(xd)
ax2.set_xticklabels(dom_labels, fontsize=8.8, fontweight="bold")
ax2.set_ylabel("Detection rate (%)", fontsize=9.8, fontweight="bold", color=NAVY)
ax2.set_ylim(0, 18.2)
ax2.set_title(
    "B. Clinical medicine vs. basic life sciences (4.7× gap)",
    fontsize=10.5, fontweight="bold", color=NAVY, pad=10
)
ax2.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.0)
ax2.annotate(
    "4.7× gap\np = 2.79e-5", xy=(-0.16, 13.7), xytext=(-0.10, 15.6), ha="center",
    fontsize=8.3, fontweight="bold", color=RED,
    bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=RED, lw=0.8)
)

fig.suptitle(
    "2010–2026 Trends: Journal Rules Curbed Cell-Line Errors but Missed Hidden Sequences",
    fontsize=12.4, fontweight="bold", color=NAVY, y=0.975
)
fig.text(
    0.5, 0.012,
    "Source: 17-year unified unbiased life-sciences and clinical-medicine cohort "
    "(N = 1,184 full-text articles; 512 with alignable sequences; zero cross-wave duplicates).",
    ha="center", fontsize=7.9, color=SLATE
)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig2_17yr_temporal_trends.png"))
plt.close()


# =========================================================================
# FIG 3: Institution & Discipline Unbiased Baselines
# =========================================================================
fig, ax = plt.subplots(figsize=(13.2, 5.9))
fig.patch.set_facecolor("white")
style_ax(ax, grid_axis="x")

inst_labels = [
    "Elite university basic-science schools baseline (0/58)",
    "National flagship hospitals supplementary, zero-exclusion (1/80)",
    "National top 4 cancer centers, zero-exclusion (1/78)",
    "National top-10 general flagship hospitals, deduplicated (4/240)",
    "National top 4 specialty hospitals, zero-exclusion (1/58)",
    "Biomed Nature flagships — China blinded baseline (3/100)",
    "C9 League physics / engineering / materials, deduplicated (10/158)",
    "Project 211 STEM universities chemistry / materials (10/156)",
    "Provincial & affiliated clinical hospitals, strict corr. author (7/96)",
    "Nature Chemistry flagship, omission-adjusted (3/39)",
    "Leading provincial affiliated hospital, strict corr. author (3/30)",
    "Provincial universities chemistry / materials, deduplicated (3/29)",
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
ax.set_yticklabels(inst_labels, fontsize=8.8)
ax.set_xlabel(
    "Open Source Data primary anomaly rate (%, independently verified & clean-denominator adjusted)",
    fontsize=9.8, fontweight="bold", color=NAVY
)
ax.set_xlim(0, 13.0)
ax.set_title(
    "Institution Tier & Discipline Baselines: Elite Core & Flagships Low, Chemistry/Materials Converge High",
    fontsize=11.6, fontweight="bold", color=NAVY, pad=12
)

for bar, val in zip(bars, inst_rates):
    ax.text(
        val + 0.18, bar.get_y() + bar.get_height() / 2,
        f"{val:.2f}%", va="center", fontsize=8.6, fontweight="bold", color=NAVY
    )

legend_handles = [
    Patch(facecolor=TEAL, label="Low-risk tier (core schools & national flagships: 0.0%–1.7%)"),
    Patch(facecolor=BLUE, label="Biomed Nature flagship blinded reference (3.0%)"),
    Patch(facecolor=AMBER, label="Chemistry / materials / engineering band (C9 ≈ 211: 6.3%–7.7%)"),
    Patch(facecolor=RED, label="Elevated tier (selected provincial hospitals & chem/mat: 7.3%–10.3%)"),
]
ax.legend(handles=legend_handles, loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.1)

fig.text(
    0.5, 0.012,
    "Note: All denominators are independently cross-verified to eliminate prior-DOI pre-exclusion bias, "
    "discovery-seed inclusion bias, and cross-institution homonym mismatches.",
    ha="center", fontsize=7.9, color=SLATE
)
plt.tight_layout(rect=[0, 0.04, 1, 0.98])
plt.savefig(os.path.join(OUT, "fig3_institution_discipline_comparison.png"))
plt.close()


# =========================================================================
# FIG 4: Dual Panel — Left: 8 Manipulation Mechanisms; Right: Verification Funnel
# =========================================================================
fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(14.4, 5.6), gridspec_kw={"width_ratios": [1.26, 1.0]}
)
fig.patch.set_facecolor("white")

mechs = [
    "1. Exact block / cross-group / cross-gene cloning",
    "2. Constant shift + locked high-precision decimals",
    "3. Formula-free constant scaling (B = k × A) / 1D affine",
    "4. Sequential keyboard runs / stepped decimals",
    "5. Clinical patient-row / multi-metric cloning",
    "6. Hard-coded symmetric midpoints [M − δ, M, M + δ]",
    "7. Residual live synthetic formulas / leaked comments",
    "8. Sort breaks / PRNG streams / conservation failures",
]
mech_cnts = [892, 230, 113, 87, 73, 66, 21, 16]
mech_pcts = [c / 1037 * 100 for c in mech_cnts]

ym = np.arange(len(mechs))[::-1]
style_ax(ax1, grid_axis="x")
bm = ax1.barh(ym, mech_pcts, height=0.60, color=BLUE, zorder=3)
bm[0].set_color(NAVY)
bm[1].set_color(RED)
bm[2].set_color(RED)
bm[5].set_color(AMBER)
bm[6].set_color(RED)

ax1.set_yticks(ym)
ax1.set_yticklabels(mechs, fontsize=8.5)
ax1.set_xlabel(
    "Share of Source Data anomaly papers (%, non-exclusive)",
    fontsize=9.4, fontweight="bold", color=NAVY
)
ax1.set_xlim(0, 115)
ax1.set_title(
    "A. Eight Source Data anomaly mechanisms (N = 1,037)",
    fontsize=10.8, fontweight="bold", color=NAVY, pad=10
)

for bar, pct, cnt in zip(bm, mech_pcts, mech_cnts):
    ax1.text(
        pct + 1.3, bar.get_y() + bar.get_height() / 2,
        f"{pct:.1f}% ({cnt})", va="center", fontsize=8.2, fontweight="bold", color=NAVY
    )

# Panel B
rt_cats = [
    "Confirmed priority anomalies\n(1,228 direct + 6 inherited)",
    "Qualified / caveat retained\n(alternative explanations listed)",
    "Downgraded to secondary defect\n(minor/packaging/1-nt errors)",
    "Non-mainland corr. author\n(quarantined from China total)",
    "Targeted correction / EoC\n(removed from unresolved count)",
    "Retracted false positives\n(measured FP rate: 0.71%)",
    "Missing public raw file\n(held pending archive retrieval)",
]
rt_cnts = [1234, 195, 34, 28, 27, 11, 10]
rt_cols = [NAVY, AMBER, "#64748B", "#7C3AED", BLUE, RED, "#94A3B8"]

yr = np.arange(len(rt_cats))[::-1]
style_ax(ax2, grid_axis="x")
br = ax2.barh(yr, rt_cnts, height=0.60, color=rt_cols, zorder=3)
ax2.set_yticks(yr)
ax2.set_yticklabels(rt_cats, fontsize=8.2)
ax2.set_xlabel(
    "Unique papers (total N = 1,539; 99.6% independently re-checked)",
    fontsize=9.4, fontweight="bold", color=NAVY
)
ax2.set_xlim(0, 1750)
ax2.set_title(
    "B. Independent cross-verification funnel (N = 1,539)",
    fontsize=10.8, fontweight="bold", color=NAVY, pad=10
)

for bar, cnt in zip(br, rt_cnts):
    pct = cnt / 1539 * 100
    ax2.text(
        cnt + 20, bar.get_y() + bar.get_height() / 2,
        f"{cnt:,} ({pct:.2f}%)", va="center", fontsize=8.2, fontweight="bold", color=NAVY
    )

fig.suptitle(
    "Taxonomy & Verification Funnel: 0.71% Measured False-Positive Rate, 0.00% Retracted Residual",
    fontsize=12.5, fontweight="bold", color=NAVY, y=0.975
)
fig.text(
    0.5, 0.012,
    "Note: Independent cross-verification and falsification removed or reclassified 100 of 1,539 candidates (6.50%) "
    "and separated 195 qualified cases to prevent over-claiming.",
    ha="center", fontsize=7.9, color=SLATE
)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig(os.path.join(OUT, "fig4_mechanisms_and_verification_funnel.png"))
plt.close()

print("Generated 4 English Economist-style figures successfully in:", OUT)

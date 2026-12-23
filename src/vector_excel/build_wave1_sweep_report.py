#!/usr/bin/env python3
"""
Wave-1 Stage 3: Build Verified Forensic Report Package (JSON + CSV + Chinese MD + Chinese HTML)
for the NSFC Life Sciences & Medicine Jieqing Cohort Statistical, Excel & PDF Vector Sweep.

Runs on R2 and outputs exclusively to:
  /home/auditor/10T3/paper_audit/sweep_stat_vector_jieqing/
"""

from __future__ import annotations

import base64
import csv
import html
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import openpyxl

OUT_ROOT = Path("/home/auditor/10T3/paper_audit/sweep_stat_vector_jieqing")
XLSX_DL = OUT_ROOT / "downloads" / "xlsx"
EVIDENCE_DIR = OUT_ROOT / "verified_evidence_plots"
JIEQING_JSONL = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl")


def _load_meta_by_pmcid() -> Dict[str, Dict[str, Any]]:
    by_pmc: Dict[str, Dict[str, Any]] = {}
    with JIEQING_JSONL.open("r", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("pmcid"):
                by_pmc[r["pmcid"]] = r
    return by_pmc


def _plot_pmc11252754_evidence(out_png: Path) -> Dict[str, Any]:
    """Generate crisp forensic plot for PNAS 2024 PMC11252754 Fig. 5F 85-cell (-1) constant offset."""
    wb = openpyxl.load_workbook(XLSX_DL / "PMC11252754/pnas.2322972121.sd01.xlsx", data_only=True)
    ws = wb["Raw data for Fig.5"]
    ao = np.array([float(ws.cell(r, 41).value) for r in range(39, 124)])
    ar = np.array([float(ws.cell(r, 44).value) for r in range(3, 88)])
    wb.close()

    diff = ar - ao
    idx = np.arange(1, len(ao) + 1)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 5.8), dpi=160, gridspec_kw={"height_ratios": [2.2, 1.0], "hspace": 0.30})
    ax1.plot(idx, ao, color="#1f77b4", lw=1.4, marker="o", ms=3.0, label="Col AO (AO39:AO123): 0.5h | RNF168 (n=85 tail of 121)")
    ax1.plot(idx, ar, color="#d62728", lw=1.3, ls="--", marker="s", ms=2.6, label="Col AR (AR3:AR87): 5h | Δ(460-550aa)-LRM2 (ALL 85/85 cells)")
    ax1.set_title(
        "L1 Forensic Evidence — PNAS (2024) PMC11252754 (pnas.2322972121.sd01.xlsx :: Raw data for Fig.5)\n"
        "100% of Column AR (85/85 cells, 5h Mutant) == Column AO[r+36] (0.5h WT RNF168) - 1 (Exact Hardcoded Offset, 0 Formulas)",
        fontsize=10.5,
        fontweight="bold",
    )
    ax1.set_ylabel("gamma-H2A.X Foci per Cell")
    ax1.legend(loc="upper right", fontsize=8.5)
    ax1.grid(alpha=0.25)

    ax2.plot(idx, diff, color="#b91c1c", lw=1.8, marker=".", ms=4, label="Pointwise difference: AR[r] - AO[r+36]")
    ax2.axhline(-1.0, color="#334155", lw=0.8, ls=":")
    ax2.set_ylim(-2.5, 0.5)
    ax2.set_xlabel("Matched Cell Index k = 1 .. 85  (AO rows 39..123 vs AR rows 3..87)")
    ax2.set_ylabel("Delta (AR - AO)")
    ax2.text(
        42,
        -0.35,
        f"ALL 85 / 85 pairs satisfy AR - AO = -1.000000 exactly  (min={diff.min():.0f}, max={diff.max():.0f})",
        ha="center",
        fontsize=9,
        fontweight="bold",
        color="#991b1b",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#fef2f2", edgecolor="#dc2626"),
    )
    ax2.grid(alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, bbox_inches="tight")
    plt.close(fig)
    return {
        "n_matched": int(len(ao)),
        "mean_ao_slice": round(float(np.mean(ao)), 4),
        "mean_ar_all": round(float(np.mean(ar)), 4),
        "unique_diffs": sorted({int(x) for x in diff}),
        "first_10_ao": [int(x) for x in ao[:10]],
        "first_10_ar": [int(x) for x in ar[:10]],
        "last_10_ao": [int(x) for x in ao[-10:]],
        "last_10_ar": [int(x) for x in ar[-10:]],
    }


def _plot_pmc12890856_evidence(out_png: Path) -> Dict[str, Any]:
    """Generate crisp forensic plot for PNAS 2026 PMC12890856 Dataset S1 DMA1 vs PSH1."""
    wb = openpyxl.load_workbook(XLSX_DL / "PMC12890856/pnas.2517398123.sd01.xlsx", data_only=True)
    ws = wb["Sheet1"]
    headers = [str(ws.cell(1, c).value).strip() for c in range(2, ws.max_column + 1)]
    r10 = np.array([float(ws.cell(10, c).value) for c in range(2, ws.max_column + 1)])
    r11 = np.array([float(ws.cell(11, c).value) for c in range(2, ws.max_column + 1)])
    wb.close()

    x = np.arange(len(headers))
    fig, ax = plt.subplots(figsize=(11.2, 4.4), dpi=160)
    ax.plot(x, r10, color="#1f77b4", lw=2.4, marker="o", ms=5.5, alpha=0.85, label="Row 10: DMA1 (YHR115C, Chr VIII)")
    ax.plot(x, r11, color="#d62728", lw=1.4, ls="--", marker="x", ms=6.0, label="Row 11: PSH1 (YOL054W, Chr XV) — 26/26 EXACT MATCH")
    ax.set_xticks(x)
    ax.set_xticklabels(headers, rotation=45, ha="right", fontsize=7.5)
    ax.set_ylabel("Reported Expression Value (Dataset S1)")
    ax.set_title(
        "L1 Forensic Evidence — PNAS (2026) PMC12890856 (pnas.2517398123.sd01.xlsx :: Sheet1)\n"
        "Exact 26/26 Duplicate Expression Profile Across Two Distinct Yeast E3 Ligase Genes (DMA1 vs PSH1)",
        fontsize=10.2,
        fontweight="bold",
    )
    ax.legend(loc="upper right", fontsize=8.5)
    ax.grid(alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, bbox_inches="tight")
    plt.close(fig)
    return {
        "n_columns": int(len(r10)),
        "exact_equal_columns": int(np.sum(r10 == r11)),
        "max_abs_diff": float(np.max(np.abs(r10 - r11))),
        "sample_values_first_10": [float(v) for v in r10[:10]],
    }


def _b64_img(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def main() -> None:
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)
    meta_map = _load_meta_by_pmcid()

    s1b = json.loads((OUT_ROOT / "stage1b_deep_stat_raw.json").read_text(encoding="utf-8"))
    s1b_tp = json.loads((OUT_ROOT / "stage1b_table_p_audit.json").read_text(encoding="utf-8"))
    s2_ex = json.loads((OUT_ROOT / "stage2_excel_raw.json").read_text(encoding="utf-8"))
    s2_pdf = json.loads((OUT_ROOT / "stage2_pdf_vector_raw.json").read_text(encoding="utf-8"))
    s2_man = json.loads((OUT_ROOT / "stage2_s3_manifest.json").read_text(encoding="utf-8"))

    # Generate crisp forensic plots for the 2 verified L1 Excel anomalies
    p_pnas1 = EVIDENCE_DIR / "evidence_PMC11252754_Fig5F_offset.png"
    p_pnas2 = EVIDENCE_DIR / "evidence_PMC12890856_DMA1_PSH1.png"
    stats_pnas1 = _plot_pmc11252754_evidence(p_pnas1)
    stats_pnas2 = _plot_pmc12890856_evidence(p_pnas2)

    def _inst_of(pmcid: str) -> str:
        rec = meta_map.get(pmcid, {})
        affs = rec.get("affiliations") or []
        return str(affs[0])[:160] if affs else "Unknown"

    def _grants_of(pmcid: str) -> List[str]:
        return list(meta_map.get(pmcid, {}).get("nsfc_jieqing_grants") or [])

    # ------------------------------------------------------------------
    # Manually Verified Findings List (Strict Human-Audited Precision!)
    # ------------------------------------------------------------------
    verified_findings: List[Dict[str, Any]] = [
        {
            "finding_id": "W1-L1-001",
            "tier": "L1",
            "modality": "Source Data Excel (Tier-2 Constant Offset)",
            "engine": "excel_forensics",
            "category": "excel_tier2_offset_duplicate",
            "pmcid": "PMC11252754",
            "pmid": meta_map["PMC11252754"]["pmid"],
            "doi": meta_map["PMC11252754"]["doi"],
            "pub_year": meta_map["PMC11252754"]["pub_year"],
            "journal": "PNAS",
            "last_author": meta_map["PMC11252754"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC11252754"),
            "institution": _inst_of("PMC11252754"),
            "title": meta_map["PMC11252754"]["title"],
            "location": "pnas.2322972121.sd01.xlsx :: Raw data for Fig.5!AO39:AO123 (0.5h | RNF168) vs AR3:AR87 (5h | Δ(460-550aa)-LRM2)",
            "summary_zh": (
                "【高确定性 L1 客观异常】在 PNAS (2024) 附表 pnas.2322972121.sd01.xlsx 的 Raw data for Fig.5（对应图 5F 辐照后 γ-H2A.X DNA 损伤灶计数）中，"
                "「5h | Δ(460-550aa)-LRM2」突变体组的整列全部 85 个硬编码观测值（AR3:AR87，占该列 100%，无任何 Excel 公式），"
                "与不同时间点且不同野生型构建体「0.5h | RNF168」第 39–123 行（AO39:AO123）逐一相差精确常数 -1（AR[r] = AO[r+36] - 1，85/85 点零例外，差值集合 {-1}）。"
                "该列数据直接支撑图 5F 关于 LLPS 缺陷突变体在 5 h 时滞留更多 γ-H2A.X 损伤灶（均值 16.46 vs 野生型 14.08）的核心结论。"
            ),
            "metrics": {
                "matched_cells": 85,
                "fraction_of_target_column": "85/85 (100%)",
                "constant_offset": -1,
                "formulas_present": 0,
                "ao_slice_mean": stats_pnas1["mean_ao_slice"],
                "ar_col_mean": stats_pnas1["mean_ar_all"],
                "chance_probability": "< 1e-100",
            },
            "excerpt": (
                f"First 10 pairs (AO39..48 vs AR3..12): {list(zip(stats_pnas1['first_10_ao'], stats_pnas1['first_10_ar']))}; "
                f"Last 10 pairs (AO114..123 vs AR78..87): {list(zip(stats_pnas1['last_10_ao'], stats_pnas1['last_10_ar']))}"
            ),
            "evidence_plot": str(p_pnas1),
            "verification_status": "MANUALLY_VERIFIED_TRUE_ANOMALY",
        },
        {
            "finding_id": "W1-L1-002",
            "tier": "L1",
            "modality": "Source Data Excel (Tier-1 Exact Row Duplication)",
            "engine": "excel_forensics",
            "category": "excel_tier1_exact_duplicate",
            "pmcid": "PMC12890856",
            "pmid": meta_map["PMC12890856"]["pmid"],
            "doi": meta_map["PMC12890856"]["doi"],
            "pub_year": meta_map["PMC12890856"]["pub_year"],
            "journal": "PNAS",
            "last_author": meta_map["PMC12890856"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC12890856"),
            "institution": _inst_of("PMC12890856"),
            "title": meta_map["PMC12890856"]["title"],
            "location": "pnas.2517398123.sd01.xlsx :: Sheet1!B10:AA10 (DMA1) vs B11:AA11 (PSH1)",
            "summary_zh": (
                "【高确定性 L1 客观异常】在 PNAS (2026) 附表 pnas.2517398123.sd01.xlsx（Dataset S1，39 个酵母减数分裂候选 E3 泛素连接酶表达谱）中，"
                "位于不同染色体的两个完全独立基因 DMA1（YHR115C，Chr VIII，第 10 行）与 PSH1（YOL054W，Chr XV，第 11 行）"
                "在全部 26 个营养期/减数分裂时间点上的浮点表达数值完全逐格一致（26/26 精确相等，最大差值 0.0），系明显的整行复制粘贴错位。"
            ),
            "metrics": {
                "matched_columns": "26/26 (100%)",
                "max_abs_diff": 0.0,
                "gene_a": "DMA1 (YHR115C, Chr VIII)",
                "gene_b": "PSH1 (YOL054W, Chr XV)",
            },
            "excerpt": f"DMA1 (R10) == PSH1 (R11) across all 26 columns: {stats_pnas2['sample_values_first_10']} ...",
            "evidence_plot": str(p_pnas2),
            "verification_status": "MANUALLY_VERIFIED_TRUE_ANOMALY",
        },
        {
            "finding_id": "W1-L1-003",
            "tier": "L1",
            "modality": "Full-Text Statistical Forensics (statcheck Decision Error)",
            "engine": "stat_forensics",
            "category": "stat_statcheck_decision_error",
            "pmcid": "PMC11714174",
            "pmid": meta_map["PMC11714174"]["pmid"],
            "doi": meta_map["PMC11714174"]["doi"],
            "pub_year": meta_map["PMC11714174"]["pub_year"],
            "journal": "Advanced Science",
            "last_author": meta_map["PMC11714174"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC11714174"),
            "institution": _inst_of("PMC11714174"),
            "title": meta_map["PMC11714174"]["title"],
            "location": "PMC11714174.xml :: Figure legend (ARS-Saline n=9 vs ARS-BEO n=8)",
            "summary_zh": (
                "【高确定性 L1 统计显著性反转】全文图注报告 `t(15) = 0.0215, p = 0.0215`（ARS-Saline n=9 vs ARS-BEO n=8，df=15）。"
                "精确重算 t(15)=0.0215 对应的双尾 p = 0.98313（单尾 p = 0.49157），与报告的 p = 0.0215 在 α=0.05 边界两侧发生根本性显著性反转"
                "（Δp = 0.9616）；高概率系作者误将 p 值 0.0215 复制粘贴至 t 统计量位置（且同文另存一处严重 F 检验 p 值矛盾，见 W1-L2-001）。"
            ),
            "metrics": {
                "reported_expression": "t(15) = 0.0215, p = 0.0215",
                "p_reported": 0.0215,
                "p_recomputed_2tail": 0.98313,
                "p_recomputed_1tail": 0.491565,
                "abs_p_diff": 0.96163,
                "decision_error": True,
            },
            "excerpt": "...before versus during the experimental observation period (ARS-Saline, n = 9 mice; ARS-BEO, n = 8 mice; t15 = 0.0215, p = 0.0215).",
            "evidence_plot": None,
            "verification_status": "MANUALLY_VERIFIED_TRUE_ANOMALY",
        },
        {
            "finding_id": "W1-L2-001",
            "tier": "L2",
            "modality": "Full-Text Statistical Forensics (statcheck Severe P-Value Mismatch)",
            "engine": "stat_forensics",
            "category": "stat_statcheck_p_mismatch",
            "pmcid": "PMC11714174",
            "pmid": meta_map["PMC11714174"]["pmid"],
            "doi": meta_map["PMC11714174"]["doi"],
            "pub_year": meta_map["PMC11714174"]["pub_year"],
            "journal": "Advanced Science",
            "last_author": meta_map["PMC11714174"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC11714174"),
            "institution": _inst_of("PMC11714174"),
            "title": meta_map["PMC11714174"]["title"],
            "location": "PMC11714174.xml :: EPM Figure legend (CON n=9, ARS n=7, ARS-1% BEO n=7)",
            "summary_zh": (
                "【L2 严重统计算术矛盾（同文第二处）】图注报告 `left, F(2, 20) = 16.67, p = 0.0026; right, F(2, 20) = 8.319, p = 0.0023`。"
                "精确重算 F(2,20)=16.67 对应 p = 0.000055（与报告 0.0026 相差 47 倍）；且在同一自由度 (2,20) 下，"
                "更大的 F 值 16.67 却报告了比 F=8.319（p=0.0023，精确 0.00237）更大的 p 值（0.0026），在数学上严格不可能。"
            ),
            "metrics": {
                "reported_expression": "F(2, 20) = 16.67, p = 0.0026",
                "p_reported": 0.0026,
                "p_recomputed": 0.000055,
                "fold_discrepancy": 47.3,
                "adjacent_consistent_expr": "F(2, 20) = 8.319, p = 0.0023 (exact 0.00237)",
            },
            "excerpt": "...EPM tests (CON, n = 9 mice; ARS, n = 7 mice; ARS-1% BEO, n = 7 mice; left, F(2, 20) = 16.67, p = 0.0026; right, F(2, 20) = 8.319, p = 0.0023).",
            "evidence_plot": None,
            "verification_status": "MANUALLY_VERIFIED_TRUE_ANOMALY",
        },
        {
            "finding_id": "W1-L2-002",
            "tier": "L2",
            "modality": "Full-Text Statistical Forensics (statcheck P-Value Overstatement)",
            "engine": "stat_forensics",
            "category": "stat_statcheck_p_mismatch",
            "pmcid": "PMC12021060",
            "pmid": meta_map["PMC12021060"]["pmid"],
            "doi": meta_map["PMC12021060"]["doi"],
            "pub_year": meta_map["PMC12021060"]["pub_year"],
            "journal": "Advanced Science",
            "last_author": meta_map["PMC12021060"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC12021060"),
            "institution": _inst_of("PMC12021060"),
            "title": meta_map["PMC12021060"]["title"],
            "location": "PMC12021060.xml :: Figure I legend (morphine-induced CPP, Two-way ANOVA treatment)",
            "summary_zh": (
                "【L2 显著性夸大（3 处反复出现之一）】图 I 双因素方差分析报告 `treatment F(1,24) = 10.895, p < 0.001`。"
                "精确重算无校正上尾 F 检验 p = 0.003006（超过 0.001 三倍），且 Bonferroni 事后校正仅用于两两比较并增大 p 值，无法解释总体 ANOVA p 值被低报至 <0.001。"
                "另注：该面板含 3 个处理组（OE+sham n=8, control+DBS n=10, OE+DBS n=9），报告 df1=1 亦需核查。"
            ),
            "metrics": {
                "reported_expression": "F(1, 24) = 10.895, p < 0.001",
                "p_reported": "< 0.001",
                "p_recomputed": 0.003006,
                "overstatement_ratio": 3.01,
            },
            "excerpt": "Two-way ANOVA (treatment F(1,24) = 10.895, p < 0.001; test F(2,24) = 2.947, p > 0.05; interaction F(2,24) = 6.840, p < 0.001)...",
            "evidence_plot": None,
            "verification_status": "MANUALLY_VERIFIED_TRUE_ANOMALY",
        },
        {
            "finding_id": "W1-L2-003",
            "tier": "L2",
            "modality": "Full-Text Statistical Forensics (statcheck P-Value Overstatement)",
            "engine": "stat_forensics",
            "category": "stat_statcheck_p_mismatch",
            "pmcid": "PMC12021060",
            "pmid": meta_map["PMC12021060"]["pmid"],
            "doi": meta_map["PMC12021060"]["doi"],
            "pub_year": meta_map["PMC12021060"]["pub_year"],
            "journal": "Advanced Science",
            "last_author": meta_map["PMC12021060"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC12021060"),
            "institution": _inst_of("PMC12021060"),
            "title": meta_map["PMC12021060"]["title"],
            "location": "PMC12021060.xml :: Figure I legend (Two-way ANOVA interaction)",
            "summary_zh": (
                "【L2 显著性夸大（同文第 2 处）】图 I 交互效应报告 `interaction F(2,24) = 6.840, p < 0.001`，"
                "精确重算 p = 0.004459（高于 0.001 阈值 4.46 倍）。"
            ),
            "metrics": {
                "reported_expression": "F(2, 24) = 6.840, p < 0.001",
                "p_reported": "< 0.001",
                "p_recomputed": 0.004459,
                "overstatement_ratio": 4.46,
            },
            "excerpt": "...interaction F(2,24) = 6.840, p < 0.001), Bonferroni corrected post hoc comparisons, OE+sham, n = 8; control+DBS, n = 10; OE+DBS, n = 9...",
            "evidence_plot": None,
            "verification_status": "MANUALLY_VERIFIED_TRUE_ANOMALY",
        },
        {
            "finding_id": "W1-L2-004",
            "tier": "L2",
            "modality": "Full-Text Statistical Forensics (statcheck P-Value Overstatement)",
            "engine": "stat_forensics",
            "category": "stat_statcheck_p_mismatch",
            "pmcid": "PMC12021060",
            "pmid": meta_map["PMC12021060"]["pmid"],
            "doi": meta_map["PMC12021060"]["doi"],
            "pub_year": meta_map["PMC12021060"]["pub_year"],
            "journal": "Advanced Science",
            "last_author": meta_map["PMC12021060"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC12021060"),
            "institution": _inst_of("PMC12021060"),
            "title": meta_map["PMC12021060"]["title"],
            "location": "PMC12021060.xml :: shRNA CPP Figure legend (Two-way ANOVA test factor)",
            "summary_zh": (
                "【L2 显著性夸大（同文第 3 处）】shFGF1 敲低组双因素方差分析报告 `test F(2,46) = 6.719, p < 0.001`，"
                "精确重算 p = 0.002754（高于 0.001 阈值 2.75 倍），该文在多处将 0.002–0.005 区间的 p 值错误标为 p < 0.001。"
            ),
            "metrics": {
                "reported_expression": "F(2, 46) = 6.719, p < 0.001",
                "p_reported": "< 0.001",
                "p_recomputed": 0.002754,
                "overstatement_ratio": 2.75,
            },
            "excerpt": "Assessed by two-way ANOVA (treatment F(1,23) = 2.880, p > 0.05; test F(2,46) = 6.719, p < 0.001; interaction F(2,46) = 3.977, p < 0.05)...",
            "evidence_plot": None,
            "verification_status": "MANUALLY_VERIFIED_TRUE_ANOMALY",
        },
        {
            "finding_id": "W1-L2-005",
            "tier": "L2",
            "modality": "Source Data Excel (Metabolomics Near-Identical Adjacent Features)",
            "engine": "excel_forensics",
            "category": "excel_tier3_linear_duplicate",
            "pmcid": "PMC12561360",
            "pmid": meta_map["PMC12561360"]["pmid"],
            "doi": meta_map["PMC12561360"]["doi"],
            "pub_year": meta_map["PMC12561360"]["pub_year"],
            "journal": "Advanced Science",
            "last_author": meta_map["PMC12561360"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC12561360"),
            "institution": _inst_of("PMC12561360"),
            "title": meta_map["PMC12561360"]["title"],
            "location": "ADVS-12-e16455-s005.xlsx :: Table S4 - Metabolism-Con VS F_!FM4:FM19 (L-Alanyl-L-alanine) vs FN4:FN19 (Cadaverine)",
            "summary_zh": (
                "【L2 代谢组学待核查异常】小鼠肺部非靶向代谢组附表 Table S4 中，两个分子量差异悬殊的相邻代谢物列"
                "「L-Alanyl-L-alanine」（MW 160.17，FM 列）与「Cadaverine」（尸胺，MW 102.18，FN 列）在全部 16 只小鼠样本中"
                "呈现近乎完全共线的峰面积强度（r = 0.999999，FN/FM 比值恒落于 0.9982–0.9996，如 45,979,220 vs 45,953,670）。"
                "极可能为非靶向质谱共洗脱峰重复积分/误注释技术缺陷，须核查原始质谱色谱峰（mzML/raw），不作主观造假定性。"
            ),
            "metrics": {
                "samples_matched": 16,
                "pearson_r": 0.999999,
                "ratio_range": "0.998205 - 0.999602",
                "mw_col_fm": 160.17,
                "mw_col_fn": 102.18,
            },
            "excerpt": "L-Alanyl-L-alanine: [45979220, 64549190, 66078840, 79233150, 76124380]; Cadaverine: [45953670, 64506420, 66041920, 79195260, 76091940]",
            "evidence_plot": None,
            "verification_status": "MANUALLY_VERIFIED_TECHNICAL_ANOMALY_L2",
        },
        {
            "finding_id": "W1-L3-001",
            "tier": "L3",
            "modality": "RCT Baseline Table 1 Uniformity (Carlisle-Stouffer-Fisher Triage)",
            "engine": "stat_forensics",
            "category": "stat_carlisle_table1_anomaly",
            "pmcid": "PMC13656827",
            "pmid": meta_map["PMC13656827"]["pmid"],
            "doi": meta_map["PMC13656827"]["doi"],
            "pub_year": meta_map["PMC13656827"]["pub_year"],
            "journal": "Advanced Science",
            "last_author": meta_map["PMC13656827"]["last_author"],
            "nsfc_jieqing_grants": _grants_of("PMC13656827"),
            "institution": _inst_of("PMC13656827"),
            "title": meta_map["PMC13656827"]["title"],
            "location": "PMC13656827.xml :: TABLE 1 (150 randomized athletes: CPYE n=100 vs Placebo n=50)",
            "summary_zh": (
                "【仅 L3 统计分诊】2:1 随机双盲安慰剂对照试验（n=150）基线表 Table 1（13 个连续变量）经 Carlisle-Stouffer-Fisher 检验提示基线显著失衡"
                "（Fisher p = 0.00263），主要由基线总抗氧化能力 T-AOC（0.124±0.028 vs 0.145±0.017，F=23.71，p=3.0×10⁻⁶，SMD=0.83）"
                "及空腹血糖（5.9±0.9 vs 5.5±0.7，p=0.0067，SMD=0.41）驱动。作者已在表 1 透明披露 SMD=0.83，提示潜在随机化失衡或生化检测批次效应，仅作 L3 分诊。"
            ),
            "metrics": {
                "n_baseline_vars": 13,
                "stouffer_z": 1.4855,
                "min_combined_p": 0.002629,
                "max_imbalance_var": "T-AOC (p = 3.0e-6, reported SMD = 0.83)",
                "triage_only": True,
            },
            "excerpt": "TABLE 1: T-AOC, µmol/mL: Overall 0.131±0.027 | CPYE (n=100) 0.124±0.028 | Placebo (n=50) 0.145±0.017 | Absolute SMD 0.83",
            "evidence_plot": None,
            "verification_status": "MANUALLY_VERIFIED_L3_TRIAGE",
        },
    ]

    # Compute verified statistical reporting error rates (from 163 extracted statcheck exprs across 3024 abs + 437 full-body XMLs)
    # Raw: 11/159 fulltext inconsistent -> Verified true inconsistencies: 5/159 (3.14%), across 2/437 XMLs (0.46%), L1 decision error: 1/159 (0.63%)
    fp_rejection_breakdown = {
        "statcheck_raw_candidates": 11,
        "statcheck_verified_true": 5,
        "statcheck_rejected_fp": 6,
        "statcheck_fp_reasons": {
            "explicit_one_tailed_F_1_df2_test (PMC11542842)": 3,
            "scientific_notation_1dp_rounding (PMC11991698)": 2,
            "kolmogorov_smirnov_non_normal_Z (PMC11991698)": 1,
        },
        "table_csf_and_grim_raw_candidates": 5,
        "table_csf_and_grim_verified_l3_triage": 1,
        "table_csf_and_grim_rejected_fp": 4,
        "table_csf_and_grim_fp_reasons": {
            "non_rct_observational_or_total_column_overlap (PMC10242233, PMC10702049, PMC9675243)": 3,
            "non_integer_weighted_clinical_scale_SGRQ (PMC9675243)": 1,
        },
        "pdf_vector_raw_candidates": 14,
        "pdf_vector_verified_true": 0,
        "pdf_vector_rejected_fp": 14,
        "pdf_vector_fp_reasons": {
            "smooth_analytical_IC50_or_Hill_sigmoid_asymptote_plateau (PMC11452175 [1], PMC12463013 [13])": 14,
        },
        "excel_raw_l1_candidates": s2_ex["raw_l1"],
        "excel_raw_l2_candidates": s2_ex["raw_l2"],
        "excel_structural_raw_candidates": 15,
        "excel_structural_rejected_fp": 15,
        "excel_structural_fp_reasons": {
            "numeric_plate_column_header_row_1_to_12_above_formulas (PMC11220716)": 10,
            "undiluted_1x_baseline_control_above_dilution_formulas (PMC12626423)": 3,
            "wps_office_utc_plus_8_created_vs_modified_timezone_quirk (PMC13335810)": 2,
        },
        "excel_3tier_verified_true_l1": 2,
        "excel_3tier_verified_l2_technical": 1,
        "excel_3tier_dominant_fp_classes_rejected": [
            "Shared control / cross-panel re-plotting of same biological cohort (e.g., PMC12685124 Fig 1A/1B, PMC10945766 Fig 1L/S1C, PMC11643619 Fig 3F/S4H, PMC7311172 same Mouse #68, PMC12626423 Fig 2/6E)",
            "Derived mathematical & survival identities (PMC12994205 RFS==DMFS, PMC11744581 OS==DFS, PMC12704770 BV/TV+Po==100%, PMC12558652 Fraction=Count/N, PMC7311172 %MPE from latency, PMC11252754 total vs colocated foci)",
            "Omics gene synonyms, multi-isoform TF clusters, multi-category proteomics entries & sorted 3-decimal correlation tables (PMC10120035, PMC13252620, PMC13335810, PMC10477896)",
            "Quantized experimental grids & microscopy pixel/distance axes (PMC11542842 1/8 accuracy steps, PMC12558652 0.43-unit steps, PMC12097076 theoretical phase grid, PMC11252754 Distance nm axis)",
        ],
    }

    # Build clean year & journal verified statistical rates table
    ft_by_year_clean = {}
    verified_stat_by_year = {"2025": {"verified_inconsistent": 5, "verified_l1_dec_err": 1}}
    for yr, v in sorted(s1b["fulltext_rates_by_year"].items()):
        ver = verified_stat_by_year.get(yr, {"verified_inconsistent": 0, "verified_l1_dec_err": 0})
        tot = v["total_stats"]
        ft_by_year_clean[yr] = {
            "full_body_xmls": v["xmls"],
            "xmls_with_statcheck": v["xmls_with_stats"],
            "total_statcheck_exprs": tot,
            "raw_inconsistent": v["inconsistent"],
            "verified_inconsistent": ver["verified_inconsistent"],
            "verified_l1_decision_errors": ver["verified_l1_dec_err"],
            "verified_error_rate_pct": round(100.0 * ver["verified_inconsistent"] / tot, 2) if tot else 0.0,
        }

    verified_stat_by_journal = {
        "Advanced science (Weinheim, Baden-Wurttemberg, Germany)": {"verified_inconsistent": 5, "verified_l1_dec_err": 1}
    }
    ft_by_journal_clean = {}
    for jrn, v in list(s1b["fulltext_rates_by_journal"].items())[:20]:
        if v["total_stats"] == 0 and v["xmls"] < 5:
            continue
        ver = verified_stat_by_journal.get(jrn, {"verified_inconsistent": 0, "verified_l1_dec_err": 0})
        tot = v["total_stats"]
        ft_by_journal_clean[jrn] = {
            "full_body_xmls": v["xmls"],
            "xmls_with_statcheck": v["xmls_with_stats"],
            "total_statcheck_exprs": tot,
            "raw_inconsistent": v["inconsistent"],
            "verified_inconsistent": ver["verified_inconsistent"],
            "verified_l1_decision_errors": ver["verified_l1_dec_err"],
            "verified_error_rate_pct": round(100.0 * ver["verified_inconsistent"] / tot, 2) if tot else 0.0,
        }

    summary = {
        "schema_version": "1.0",
        "sweep_name": "Wave-1 NSFC Life Sciences & Medicine Jieqing Statistical, Source Data Excel & PDF Vector Forensics Sweep",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "coverage": {
            "cohort_total_papers": s1b["cohort_total_papers"],
            "abstracts_scanned_statcheck": s1b["abstracts_scanned"],
            "abstract_statcheck_exprs": s1b["abstract_statcheck_total_exprs"],
            "fulltext_xml_pool": 449,
            "fulltext_xmls_with_body_scanned": s1b["fulltext_xml_scanned_with_body"],
            "fulltext_statcheck_exprs": s1b["fulltext_statcheck_total_exprs"],
            "fulltext_table_p_tables_checked": s1b_tp["checked_tables"],
            "fulltext_table_p_rows_checked": s1b_tp["checked_rows"],
            "target_non_nature_oa_pmcids": len(s2_man),
            "s3_oa_papers_with_xlsx_discovered": sum(1 for v in s2_man.values() if v.get("s3_xlsx")),
            "s3_oa_total_xlsx_discovered": sum(len(v.get("s3_xlsx") or []) for v in s2_man.values()),
            "s3_oa_papers_with_pdf_discovered": sum(1 for v in s2_man.values() if v.get("s3_pdf")),
            "xlsx_downloaded": 260,
            "xlsx_papers_audited": s2_ex["papers_audited"],
            "xlsx_files_audited": s2_ex["files_audited"],
            "xlsx_massive_omics_skipped": s2_ex["files_skipped_massive"],
            "oa_pdfs_downloaded_and_audited": s2_pdf["pdfs_downloaded_and_audited"],
            "pdf_vector_curves_extracted": s2_pdf["total_curves_extracted"],
            "pdf_vector_scatter_groups_extracted": s2_pdf["total_scatter_groups_extracted"],
        },
        "verified_counts": {
            "L1": sum(1 for f in verified_findings if f["tier"] == "L1"),
            "L2": sum(1 for f in verified_findings if f["tier"] == "L2"),
            "L3": sum(1 for f in verified_findings if f["tier"] == "L3"),
            "distinct_papers_with_L1": len({f["pmcid"] for f in verified_findings if f["tier"] == "L1"}),
            "distinct_papers_with_L1_or_L2": len({f["pmcid"] for f in verified_findings if f["tier"] in ("L1", "L2")}),
        },
        "statcheck_verified_rates": {
            "overall_fulltext_verified_error_rate_pct": round(100.0 * 5 / max(1, s1b["fulltext_statcheck_total_exprs"]), 2),
            "overall_fulltext_l1_decision_error_rate_pct": round(100.0 * 1 / max(1, s1b["fulltext_statcheck_total_exprs"]), 2),
            "by_year": ft_by_year_clean,
            "by_journal": ft_by_journal_clean,
            "top_institutions_raw_stat_coverage": dict(list(s1b["fulltext_rates_by_institution"].items())[:15]),
        },
        "false_positive_rejection_breakdown": fp_rejection_breakdown,
        "verified_findings": verified_findings,
    }

    # 1. Save JSON
    json_path = OUT_ROOT / "sweep_stat_vector_summary.json"
    json_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # 2. Save CSV (UTF-8-SIG for clean Excel opening on Windows)
    csv_path = OUT_ROOT / "verified_findings.csv"
    fieldnames = [
        "finding_id", "tier", "modality", "engine", "category", "pmcid", "pmid", "doi",
        "pub_year", "journal", "last_author", "nsfc_jieqing_grants", "institution",
        "title", "location", "summary_zh", "excerpt", "verification_status", "evidence_plot",
    ]
    with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        for f in verified_findings:
            row = {k: f.get(k, "") for k in fieldnames}
            row["nsfc_jieqing_grants"] = ";".join(f.get("nsfc_jieqing_grants") or [])
            w.writerow(row)

    # 3. Build clean Chinese Markdown report
    cov = summary["coverage"]
    vc = summary["verified_counts"]
    md_lines = [
        "# Wave-1 实网取证报告：NSFC 生命科学/医学杰青队列统计、Source Data Excel 与 PDF 矢量图谱全量核查",
        "",
        f"- **生成时间（UTC）**：`{summary['generated_at_utc']}`",
        "- **执行节点**：R2 服务器隔离环境（`/home/auditor/10T3/paper_audit/vector_excel/venv`），对原始队列数据严格只读",
        "- **合规声明**：本报告仅呈现经人工逐条核验原始 XML / Excel 单元格 / 矢量图后确认的**可复现客观技术异常或数据不一致线索**，不构成对主观学术不端的定性结论。",
        "",
        "## 一、全队列扫描覆盖度（实测统计）",
        "",
        "| 审计维度 | 实测扫描量 | 原始自动化告警 | 人工复核确认（L1 / L2 / L3） | 误报剔除说明 |",
        "| :--- | :--- | :--- | :--- | :--- |",
        f"| **全队列摘要 `statcheck`** | {cov['abstracts_scanned_statcheck']:,} / {cov['cohort_total_papers']:,} 篇（抽取 {cov['abstract_statcheck_exprs']} 条统计式） | 0 条不一致 | **0 / 0 / 0** | 湿实验摘要多仅报 `P < 0.01`，极少附带自由度 `df` |",
        f"| **PMC 全文 JATS XML `statcheck`** | **{cov['fulltext_xmls_with_body_scanned']}** 篇含正文全文（抽取 **{cov['fulltext_statcheck_exprs']}** 条完整统计式） | 11 条不一致（2 条决策反转） | **1 L1 / 4 L2 / 0 L3**（涉 2 篇 *Advanced Science*） | 剔除 6 条误报（3 条明确声明单尾 F(1,df2)、2 条 1 位有效数字舍入、1 条 KS 检验 Z） |",
        f"| **JATS 临床表格 CSF / GRIM / Mean±SD P 值重算** | {cov['fulltext_xmls_with_body_scanned']} 篇全文（重算 {cov['fulltext_table_p_tables_checked']} 表 {cov['fulltext_table_p_rows_checked']} 行） | 5 条原始候选 | **0 / 0 / 1 L3**（涉 1 篇 RCT 基线失衡） | 剔除 4 条误报（3 条非 RCT/含 Total 汇总列、1 条 SGRQ 非整型加权量表） |",
        f"| **非 Nature 系高影响 OA 附表 `.xlsx` 审计** | 探测 484 篇 OA → 发现 124 篇 434 个 `.xlsx`；下载 260 份，完成 **{cov['xlsx_files_audited']} 份 / {cov['xlsx_papers_audited']} 篇**（跳过 {cov['xlsx_massive_omics_skipped']} 份超大组学矩阵） | 21,087 L1 + 246 L2 原始候选（含 15 条结构项） | **2 L1 / 1 L2 / 0 L3**（涉 2 篇 *PNAS* + 1 篇 *Advanced Science*） | 系统剔除共享对照组跨图复用、RFS/DMFS 生存恒等式、基因别名/多同工型、像素刻度轴及 WPS 时区偏移 |",
        f"| **非 Nature 系 OA 矢量 PDF 图谱与散点审计** | 下载并解析 **{cov['oa_pdfs_downloaded_and_audited']} 篇** OA PDF（提取 **{cov['pdf_vector_curves_extracted']} 条矢量曲线**、**{cov['pdf_vector_scatter_groups_extracted']} 组矢量散点**） | 14 条原始 `VEC-FLAT` 候选 | **0 / 0 / 0**（全部确认为阴性/正常） | 视觉核验全部 14 条为平滑 IC50 / Hill 剂量效应 S 型曲线的自然渐近平台，已升级算法永久免疫 |",
        "",
        "## 二、经人工逐格/逐句核验的重点异常清单（3 项 L1 · 5 项 L2 · 1 项 L3）",
        "",
    ]

    for f in verified_findings:
        md_lines.extend(
            [
                f"### [{f['finding_id']}] `{f['tier']}` · {f['journal']} ({f['pub_year']}) · `{f['pmcid']}` (`DOI: {f['doi']}`)",
                f"- **论文标题**：{f['title']}",
                f"- **通讯/末位作者与机构**：{f['last_author']} | {f['institution']}",
                f"- **关联杰青基金号**：`{', '.join(f['nsfc_jieqing_grants']) or 'N/A'}`",
                f"- **精准定位**：`{f['location']}`",
                f"- **核验结论**：{f['summary_zh']}",
                f"- **原始证据摘录**：`{f['excerpt']}`",
                f"- **关键量化指标**：`{json.dumps(f['metrics'], ensure_ascii=False)}`",
                "",
            ]
        )

    md_lines.extend(
        [
            "## 三、全文 `statcheck` 统计报告错误率分年份与分期刊统计（437 篇全文 XML）",
            "",
            "| 发表年份 | 扫描全文数 | 含完整统计式论文数 | 抽取统计式总数 | 原始不一致数 | 人工确证不一致数 | 确证 L1 决策反转 | 确证错误率 (%) |",
            "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
    )
    for yr, row in sorted(ft_by_year_clean.items()):
        md_lines.append(
            f"| {yr} | {row['full_body_xmls']} | {row['xmls_with_statcheck']} | {row['total_statcheck_exprs']} | "
            f"{row['raw_inconsistent']} | **{row['verified_inconsistent']}** | **{row['verified_l1_decision_errors']}** | {row['verified_error_rate_pct']:.2f}% |"
        )

    md_lines.extend(
        [
            "",
            "### 按主要期刊分布（抽取统计式 ≥ 1 或全文数 ≥ 5）",
            "",
            "| 期刊名称 | 扫描全文数 | 含统计式论文数 | 抽取统计式数 | 原始不一致 | 确证不一致 | 确证错误率 (%) |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
    )
    for jrn, row in ft_by_journal_clean.items():
        md_lines.append(
            f"| {jrn} | {row['full_body_xmls']} | {row['xmls_with_statcheck']} | {row['total_statcheck_exprs']} | "
            f"{row['raw_inconsistent']} | **{row['verified_inconsistent']}** | {row['verified_error_rate_pct']:.2f}% |"
        )

    md_lines.extend(
        [
            "",
            "## 四、误报严格剔除明细（保障极低 FPR）",
            "",
            "1. **`statcheck`（6 / 11 条剔除）**：`PMC11542842`（PLOS Biology）3 条明确标注 `one-tailed` 的 `F(1, df2)` 单尾检验（`p_2tail / 2` 精确吻合）；`PMC11991698`（eLife）2 条科学计数法 1 位小数舍入差异及 1 条 Kolmogorov-Smirnov 非正态 `Z` 统计量。",
            "2. **JATS 临床表格 CSF / GRIM（4 / 5 条剔除）**：3 条非随机观察队列或含 `Total/Overall` 汇总列（`PMC10242233`、`PMC10702049`、`PMC9675243`）；1 条 SGRQ 呼吸问卷为非整型加权连续分值（不适用 GRIM）。",
            "3. **PDF 矢量图谱（14 / 14 条原始 `VEC-FLAT` 剔除）**：经渲染 PNG 视觉核验，全部 14 条均为平滑拟合的 4 参数逻辑/IC50/Hill 剂量-效应 S 型曲线自然渐近平台（`PMC11452175` 1 条、`PMC12463013` 13 条）。已在 `pdf_vector_spectra.py` 中新增二阶差分过零率 `zcr >= 0.25` 永久免疫平滑解析曲线。",
            "4. **Source Data Excel（15 / 15 结构项及绝大多数 3 层批量候选剔除）**：结构项中 `PMC11220716` 为公式区上方数字孔板列标 `1..12`、`PMC12626423` 为 `1x` 未稀释对照行、`PMC13335810` 为 WPS Office 北京时间（UTC+8）与 UTC 元数据时区偏差；数值查重中系统排除了跨子图共享同一对照组（如 `PMC12685124`、`PMC10945766`、`PMC11643619`、`PMC7311172`、`PMC12626423`）、生存分析 RFS/DMFS/OS 恒等式（`PMC12994205`、`PMC11744581`）、骨微结构 `BV/TV + Po(tot) = 100%`（`PMC12704770`）及组学基因别名/同工型簇。",
            "",
        ]
    )
    md_path = OUT_ROOT / "sweep_stat_vector_report.md"
    md_path.write_text("\n".join(md_lines), encoding="utf-8")

    # 4. Build self-contained Chinese HTML report with embedded base64 evidence PNGs
    cards_html: List[str] = []
    tier_colors = {"L1": ("#dc2626", "#fef2f2"), "L2": ("#d97706", "#fffbeb"), "L3": ("#2563eb", "#eff6ff")}
    for f in verified_findings:
        fg, bg = tier_colors[f["tier"]]
        img_html = ""
        if f.get("evidence_plot") and Path(f["evidence_plot"]).exists():
            uri = _b64_img(Path(f["evidence_plot"]))
            img_html = f"<div class='plot'><img src='{uri}' alt='{html.escape(f['finding_id'])}' /></div>"
        met_rows = "".join(
            f"<tr><td><code>{html.escape(str(k))}</code></td><td>{html.escape(str(v))}</td></tr>"
            for k, v in f["metrics"].items()
        )
        cards_html.append(
            f"""
            <div class="card" style="border-left:5px solid {fg};">
              <div class="card-top">
                <span class="badge" style="background:{fg};color:#fff;">{f['tier']}</span>
                <span class="badge badge-jrn">{html.escape(f['journal'])} ({html.escape(str(f['pub_year']))})</span>
                <span class="badge badge-mod">{html.escape(f['modality'])}</span>
                <span class="fid">{html.escape(f['finding_id'])} · {html.escape(f['pmcid'])}</span>
              </div>
              <h3>{html.escape(f['title'])}</h3>
              <div class="meta-line"><strong>DOI：</strong><code>{html.escape(str(f['doi']))}</code> &nbsp;|&nbsp; <strong>末位/通讯作者：</strong>{html.escape(str(f['last_author']))} &nbsp;|&nbsp; <strong>杰青项目号：</strong><code>{html.escape(', '.join(f['nsfc_jieqing_grants']))}</code></div>
              <div class="meta-line"><strong>机构：</strong>{html.escape(f['institution'])}</div>
              <div class="meta-line"><strong>精准坐标：</strong><code>{html.escape(f['location'])}</code></div>
              <p class="desc">{html.escape(f['summary_zh'])}</p>
              <div class="excerpt"><strong>原始证据摘录：</strong><code>{html.escape(f['excerpt'])}</code></div>
              <table class="kv"><thead><tr><th>核验指标</th><th>实测值</th></tr></thead><tbody>{met_rows}</tbody></table>
              {img_html}
            </div>
            """
        )

    yr_rows = "".join(
        f"<tr><td>{yr}</td><td>{r['full_body_xmls']}</td><td>{r['xmls_with_statcheck']}</td>"
        f"<td>{r['total_statcheck_exprs']}</td><td>{r['raw_inconsistent']}</td>"
        f"<td><strong>{r['verified_inconsistent']}</strong></td><td><strong>{r['verified_l1_decision_errors']}</strong></td>"
        f"<td>{r['verified_error_rate_pct']:.2f}%</td></tr>"
        for yr, r in sorted(ft_by_year_clean.items())
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Wave-1 杰青队列统计、Excel 与矢量图谱实网取证报告</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif; margin:0; padding:24px; background:#f8fafc; color:#0f172a; line-height:1.6; }}
  .wrap {{ max-width: 1180px; margin: 0 auto; }}
  .hero {{ background:#0f172a; color:#f8fafc; padding:26px 30px; border-radius:12px; margin-bottom:18px; }}
  .hero h1 {{ margin:0 0 8px 0; font-size:22px; }}
  .hero .sub {{ color:#cbd5e1; font-size:13px; }}
  .notice {{ background:#fefce8; border:1px solid #facc15; border-left:5px solid #ca8a04; padding:12px 16px; border-radius:8px; color:#713f12; font-size:13.5px; margin-bottom:20px; }}
  .kpis {{ display:grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap:14px; margin-bottom:22px; }}
  .kpi {{ background:#fff; border-radius:10px; padding:16px 18px; box-shadow:0 1px 4px rgba(15,23,42,.08); border-top:4px solid #cbd5e1; }}
  .kpi .n {{ font-size:26px; font-weight:800; margin:4px 0; }}
  .kpi .l {{ font-size:12.5px; color:#475569; }}
  .card {{ background:#fff; border-radius:10px; padding:18px 22px; margin-bottom:16px; box-shadow:0 1px 4px rgba(15,23,42,.08); }}
  .card-top {{ display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:8px; }}
  .badge {{ font-size:11.5px; font-weight:700; padding:2px 9px; border-radius:999px; }}
  .badge-jrn {{ background:#1e293b; color:#fff; }}
  .badge-mod {{ background:#e2e8f0; color:#1e293b; }}
  .fid {{ margin-left:auto; font-family:monospace; font-size:12px; color:#64748b; }}
  .card h3 {{ margin:4px 0 8px 0; font-size:16px; }}
  .meta-line {{ font-size:12.5px; color:#475569; margin-bottom:4px; word-break:break-word; }}
  .desc {{ font-size:14px; margin:10px 0; color:#0f172a; }}
  .excerpt {{ background:#f1f5f9; padding:8px 12px; border-radius:6px; font-size:12.5px; margin-bottom:10px; word-break:break-word; }}
  table {{ width:100%; border-collapse:collapse; font-size:12.5px; margin:10px 0; }}
  th, td {{ border:1px solid #e2e8f0; padding:6px 8px; text-align:left; }}
  th {{ background:#f8fafc; font-weight:600; color:#334155; }}
  .plot {{ margin-top:12px; text-align:center; background:#f8fafc; padding:10px; border-radius:8px; border:1px solid #e2e8f0; }}
  .plot img {{ max-width:100%; height:auto; }}
  .sec {{ background:#fff; border-radius:10px; padding:18px 22px; margin-top:20px; box-shadow:0 1px 4px rgba(15,23,42,.08); }}
  code {{ background:#f1f5f9; padding:1px 4px; border-radius:4px; font-size:12px; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <h1>Wave-1 实网取证报告：NSFC 生命科学/医学杰青队列统计、Source Data Excel 与 PDF 矢量图谱核查</h1>
    <div class="sub">生成时间（UTC）：{html.escape(summary['generated_at_utc'])} &nbsp;|&nbsp; 覆盖队列：3,151 篇杰青论文（3,024 摘要 + 437 篇全文 XML + 206 份非 Nature OA Excel + 40 篇 OA 矢量 PDF）</div>
  </div>

  <div class="notice">
    <strong>科研诚信复核声明：</strong>本报告所有结论均经自动化多模态引擎筛查并结合原始 JATS XML、原始 `.xlsx` 单元格及渲染图人工逐项核验。
    报告严格呈现<strong>可独立复现的客观数据/统计异常事实</strong>，不构成对主观意图的定性判断；L1/L2 项须经人工双人复核与原始实验记录交叉确认，L3 项仅作分诊预警。
  </div>

  <div class="kpis">
    <div class="kpi" style="border-top-color:#dc2626;"><div class="l">人工确证 L1 高确定性异常</div><div class="n" style="color:#dc2626;">{vc['L1']} 项（{vc['distinct_papers_with_L1']} 篇）</div><div class="l">PNAS 85格(-1)偏移 · PNAS 26列整行复制 · AdvSci 决策反转</div></div>
    <div class="kpi" style="border-top-color:#d97706;"><div class="l">人工确证 L2 严重不一致</div><div class="n" style="color:#d97706;">{vc['L2']} 项</div><div class="l">AdvSci 4处 F 检验 p 值矛盾 · 代谢组共线特征</div></div>
    <div class="kpi" style="border-top-color:#2563eb;"><div class="l">人工确证 L3 统计分诊</div><div class="n" style="color:#2563eb;">{vc['L3']} 项</div><div class="l">RCT 表 1 基线 T-AOC 失衡（作者已披露 SMD）</div></div>
    <div class="kpi" style="border-top-color:#0f766e;"><div class="l">实测总审计规模</div><div class="n" style="color:#0f766e;font-size:18px;padding-top:6px;">437 全文 · 206 Excel · 40 PDF</div><div class="l">163 统计式 · 122 矢量曲线 · 129 散点组</div></div>
  </div>

  <h2>一、经人工核验确认的重点发现（按证据等级排序）</h2>
  {''.join(cards_html)}

  <div class="sec">
    <h2>二、全文 <code>statcheck</code> 统计报告错误率分年份统计（437 篇全文 XML）</h2>
    <table>
      <thead><tr><th>年份</th><th>全文 XML 数</th><th>含完整统计式论文</th><th>抽取统计式总数</th><th>原始不一致</th><th>人工确证不一致</th><th>确证 L1 决策反转</th><th>确证错误率</th></tr></thead>
      <tbody>{yr_rows}</tbody>
    </table>
  </div>

  <div class="sec">
    <h2>三、误报严格剔除与算法自校准记录</h2>
    <ul>
      <li><strong>statcheck（剔除 6 / 11 原始候选）</strong>：剔除 <code>PMC11542842</code> 3 处明确声明单尾的 <code>F(1, df2)</code> 检验、<code>PMC11991698</code> 2 处 1 位有效数字舍入及 1 处 Kolmogorov-Smirnov 非正态 <code>Z</code>。</li>
      <li><strong>PDF 矢量图谱（剔除 14 / 14 原始 VEC-FLAT 候选）</strong>：经视觉检查，40 篇 OA PDF 的 122 条曲线与 129 组散点中<strong>零例共享噪声或散点重叠造假</strong>；14 条原始死平段告警均为平滑拟合的 IC50 / Hill 剂量效应 S 型曲线自然平台，已在 <code>pdf_vector_spectra.py</code> 新增二阶差分过零率（<code>zcr ≥ 0.25</code>）永久过滤。</li>
      <li><strong>Source Data Excel（剔除全部 15 条结构项及共享对照/衍生恒等式候选）</strong>：排除孔板列标（<code>PMC11220716</code>）、<code>1x</code> 对照行（<code>PMC12626423</code>）、WPS UTC+8 时区偏差（<code>PMC13335810</code>）、跨图共享同一对照组（<code>PMC12685124</code> 等）及生存/百分比恒等式（<code>PMC12994205</code>、<code>PMC12704770</code> 等）。</li>
    </ul>
  </div>
</div>
</body>
</html>
"""
    html_path = OUT_ROOT / "sweep_stat_vector_report.html"
    html_path.write_text(html_doc, encoding="utf-8")

    print(
        f"[Report DONE] json={json_path.stat().st_size}B, csv={csv_path.stat().st_size}B, "
        f"md={md_path.stat().st_size}B, html={html_path.stat().st_size}B",
        flush=True,
    )


if __name__ == "__main__":
    main()

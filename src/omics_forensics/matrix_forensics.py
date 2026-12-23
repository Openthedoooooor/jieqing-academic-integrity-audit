#!/usr/bin/env python3
"""Expression & Proteomics Matrix Forensics Engine (R2 Module).

Audits GEO / supplementary gene expression matrices (raw counts, TPM, FPKM, log-normalized)
and proteomics intensity matrices for:
  1. Non-integer or negative values in supposed raw count matrices.
  2. Identical, constant-offset (`y = x + c`), linear-transformed (`y = a*x + b`), and
     near-identical (`Pearson r > 0.9995`) sample columns.
  3. Human biological sex inference via `XIST` vs Y-chromosome markers
     (`RPS4Y1`, `DDX3Y`, `KDM5D`, `UTY`, `EIF1AY`) cross-checked against clinical metadata.
  4. Official TCGA 33-cancer-type sample-count sanity reference check (catching impossible
     TCGA tumor/normal cohort sizes cited in bioinfo / paper-mill manuscripts).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

try:
    from . import ForensicFinding, sort_findings, utc_now_iso
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from __init__ import ForensicFinding, sort_findings, utc_now_iso  # type: ignore

# Human biological sex marker genes (HGNC symbol & Ensembl stable ID without version)
FEMALE_MARKERS = {"XIST"}
Y_CHR_MARKERS = {"RPS4Y1", "DDX3Y", "KDM5D", "UTY", "EIF1AY"}
ENSEMBL_TO_SEX_SYMBOL = {
    "ENSG00000229807": "XIST",
    "ENSG00000129824": "RPS4Y1",
    "ENSG00000067048": "DDX3Y",
    "ENSG00000012817": "KDM5D",
    "ENSG00000183878": "UTY",
    "ENSG00000198692": "EIF1AY",
}

# Official TCGA 33-cancer-type reference sample counts (GDC / PanCanAtlas STAR-Counts & clinical cases).
# Tracks rnaseq_tumor, rnaseq_normal (Solid Tissue Normal), and total_cases_max (clinical/microarray upper bound)
# to avoid false positives on microarray cohorts (e.g. GBM/OV) while catching fabricated cohort counts.
TCGA_33_REFERENCE: Dict[str, Dict[str, Any]] = {
    "ACC":  {"name": "Adrenocortical Carcinoma", "rnaseq_tumor": 79, "rnaseq_normal": 0, "total_cases_max": 92},
    "BLCA": {"name": "Bladder Urothelial Carcinoma", "rnaseq_tumor": 414, "rnaseq_normal": 19, "total_cases_max": 436},
    "BRCA": {"name": "Breast Invasive Carcinoma", "rnaseq_tumor": 1109, "rnaseq_normal": 113, "total_cases_max": 1226},
    "CESC": {"name": "Cervical Squamous Cell Carcinoma", "rnaseq_tumor": 306, "rnaseq_normal": 3, "total_cases_max": 312},
    "CHOL": {"name": "Cholangiocarcinoma", "rnaseq_tumor": 36, "rnaseq_normal": 9, "total_cases_max": 51},
    "COAD": {"name": "Colon Adenocarcinoma", "rnaseq_tumor": 480, "rnaseq_normal": 41, "total_cases_max": 524},
    "DLBC": {"name": "Diffuse Large B-cell Lymphoma", "rnaseq_tumor": 48, "rnaseq_normal": 0, "total_cases_max": 58},
    "ESCA": {"name": "Esophageal Carcinoma", "rnaseq_tumor": 162, "rnaseq_normal": 11, "total_cases_max": 198},
    "GBM":  {"name": "Glioblastoma Multiforme", "rnaseq_tumor": 169, "rnaseq_normal": 5, "total_cases_max": 619},
    "HNSC": {"name": "Head and Neck Squamous Cell Carcinoma", "rnaseq_tumor": 502, "rnaseq_normal": 44, "total_cases_max": 566},
    "KICH": {"name": "Kidney Chromophobe", "rnaseq_tumor": 65, "rnaseq_normal": 25, "total_cases_max": 113},
    "KIRC": {"name": "Kidney Renal Clear Cell Carcinoma", "rnaseq_tumor": 539, "rnaseq_normal": 72, "total_cases_max": 613},
    "KIRP": {"name": "Kidney Renal Papillary Cell Carcinoma", "rnaseq_tumor": 289, "rnaseq_normal": 32, "total_cases_max": 323},
    "LAML": {"name": "Acute Myeloid Leukemia", "rnaseq_tumor": 151, "rnaseq_normal": 0, "total_cases_max": 200},
    "LGG":  {"name": "Brain Lower Grade Glioma", "rnaseq_tumor": 529, "rnaseq_normal": 0, "total_cases_max": 532},
    "LIHC": {"name": "Liver Hepatocellular Carcinoma", "rnaseq_tumor": 374, "rnaseq_normal": 50, "total_cases_max": 424},
    "LUAD": {"name": "Lung Adenocarcinoma", "rnaseq_tumor": 535, "rnaseq_normal": 59, "total_cases_max": 598},
    "LUSC": {"name": "Lung Squamous Cell Carcinoma", "rnaseq_tumor": 502, "rnaseq_normal": 49, "total_cases_max": 553},
    "MESO": {"name": "Mesothelioma", "rnaseq_tumor": 86, "rnaseq_normal": 0, "total_cases_max": 87},
    "OV":   {"name": "Ovarian Serous Cystadenocarcinoma", "rnaseq_tumor": 379, "rnaseq_normal": 0, "total_cases_max": 608},
    "PAAD": {"name": "Pancreatic Adenocarcinoma", "rnaseq_tumor": 178, "rnaseq_normal": 4, "total_cases_max": 185},
    "PCPG": {"name": "Pheochromocytoma and Paraganglioma", "rnaseq_tumor": 183, "rnaseq_normal": 3, "total_cases_max": 187},
    "PRAD": {"name": "Prostate Adenocarcinoma", "rnaseq_tumor": 499, "rnaseq_normal": 52, "total_cases_max": 554},
    "READ": {"name": "Rectum Adenocarcinoma", "rnaseq_tumor": 167, "rnaseq_normal": 10, "total_cases_max": 177},
    "SARC": {"name": "Sarcoma", "rnaseq_tumor": 263, "rnaseq_normal": 2, "total_cases_max": 265},
    "SKCM": {"name": "Skin Cutaneous Melanoma", "rnaseq_tumor": 471, "rnaseq_normal": 1, "total_cases_max": 473},
    "STAD": {"name": "Stomach Adenocarcinoma", "rnaseq_tumor": 375, "rnaseq_normal": 32, "total_cases_max": 443},
    "TGCT": {"name": "Testicular Germ Cell Tumors", "rnaseq_tumor": 156, "rnaseq_normal": 0, "total_cases_max": 156},
    "THCA": {"name": "Thyroid Carcinoma", "rnaseq_tumor": 510, "rnaseq_normal": 58, "total_cases_max": 572},
    "THYM": {"name": "Thymoma", "rnaseq_tumor": 119, "rnaseq_normal": 2, "total_cases_max": 124},
    "UCEC": {"name": "Uterine Corpus Endometrial Carcinoma", "rnaseq_tumor": 552, "rnaseq_normal": 35, "total_cases_max": 589},
    "UCS":  {"name": "Uterine Carcinosarcoma", "rnaseq_tumor": 56, "rnaseq_normal": 0, "total_cases_max": 57},
    "UVM":  {"name": "Uveal Melanoma", "rnaseq_tumor": 80, "rnaseq_normal": 0, "total_cases_max": 80},
}


def load_expression_matrix(path: Path) -> pd.DataFrame:
    """Load CSV/TSV/TXT (optionally .gz) expression matrix with genes as index and numeric samples as columns."""
    suffixes = "".join(path.suffixes).lower()
    if suffixes.endswith(".csv") or suffixes.endswith(".csv.gz"):
        sep = ","
    else:
        sep = "\t"
    df = pd.read_csv(path, sep=sep, index_col=0)
    # Fallback delimiter detection if single column read
    if df.shape[1] == 0:
        alt_sep = "\t" if sep == "," else ","
        df = pd.read_csv(path, sep=alt_sep, index_col=0)
    df = df.apply(pd.to_numeric, errors="coerce")
    df.index = df.index.astype(str).str.strip()
    df.columns = [str(c).strip() for c in df.columns]
    return df


def _canonicalize_gene_id(gene_id: str) -> str:
    g = str(gene_id).strip().upper()
    if g.startswith("ENSG"):
        g_base = g.split(".")[0]
        return ENSEMBL_TO_SEX_SYMBOL.get(g_base, g_base)
    return g


def _normalize_sex_label(label: Any) -> Optional[str]:
    if label is None or (isinstance(label, float) and math.isnan(label)):
        return None
    s = str(label).strip().lower()
    if s in {"m", "male", "man", "boy", "男", "男性"}:
        return "Male"
    if s in {"f", "female", "woman", "girl", "女", "女性"}:
        return "Female"
    return None


def check_raw_count_integrity(
    df: pd.DataFrame,
    matrix_type: str = "auto",
) -> Tuple[Dict[str, Any], List[ForensicFinding]]:
    """Detect non-integer or negative values in supposed raw count matrices."""
    vals = df.to_numpy(dtype=np.float64, copy=False)
    finite_mask = np.isfinite(vals)
    total_finite = int(finite_mask.sum())
    finite_vals = vals[finite_mask]

    neg_mask = finite_mask & (vals < 0)
    neg_count = int(neg_mask.sum())

    frac_mask = finite_mask & (np.abs(vals - np.rint(vals)) > 1e-6)
    non_int_count = int(frac_mask.sum())
    non_int_ratio = non_int_count / float(total_finite) if total_finite else 0.0

    per_sample_non_int: Dict[str, int] = {}
    for col_idx, col_name in enumerate(df.columns):
        cnt = int(frac_mask[:, col_idx].sum())
        if cnt > 0:
            per_sample_non_int[col_name] = cnt

    sample_examples: List[Dict[str, Any]] = []
    if non_int_count > 0:
        rows, cols = np.where(frac_mask)
        for r, c in list(zip(rows, cols))[:10]:
            sample_examples.append(
                {
                    "gene": str(df.index[r]),
                    "sample": str(df.columns[c]),
                    "value": round(float(vals[r, c]), 6),
                }
            )

    summary = {
        "matrix_type_claimed": matrix_type,
        "total_finite_cells": total_finite,
        "negative_cell_count": neg_count,
        "non_integer_cell_count": non_int_count,
        "non_integer_ratio": round(non_int_ratio, 6),
        "samples_with_non_integers": len(per_sample_non_int),
        "examples": sample_examples,
    }

    findings: List[ForensicFinding] = []
    if matrix_type.lower() in {"raw_counts", "counts", "count"}:
        if neg_count > 0:
            findings.append(
                ForensicFinding(
                    finding_id="MAT-CNT-NEG",
                    module="matrix_forensics",
                    severity="L1",
                    code="NEGATIVE_VALUES_IN_RAW_COUNTS",
                    title_zh=f"声称原始 Count 矩阵中出现 {neg_count} 个负数值（数学上不可能）",
                    detail_zh=(
                        f"原始测序 Read Count 矩阵理论上必须为非负整数，但检测到 {neg_count} 个负值单元格，"
                        "表明矩阵并非原始 counts 或遭到错误归一化/篡改。"
                    ),
                    evidence=summary,
                )
            )
        if non_int_count > 0:
            # Isolated/partial fractional cells in a mostly integer raw-count matrix are especially suspicious;
            # widespread non-integers may be RSEM/Salmon expected counts mislabeled as raw integer counts.
            if non_int_ratio < 0.15:
                sev = "L1"
                note = "局部单元格出现非整数小数（其余为整数），高度疑似手工改数或局部合成"
            else:
                sev = "L2"
                note = "大面积出现非整数小数，可能系将 RSEM/Salmon 估计值或 TPM/FPKM 误标为原始 raw counts"
            findings.append(
                ForensicFinding(
                    finding_id="MAT-CNT-NONINT",
                    module="matrix_forensics",
                    severity=sev,
                    code="NON_INTEGER_RAW_COUNTS",
                    title_zh=f"声称原始 Count 矩阵中检出 {non_int_count} 个非整数值（占比 {non_int_ratio:.2%}）",
                    detail_zh=f"{note}。示例单元格：{sample_examples[:5]}。",
                    evidence=summary,
                )
            )

    return summary, findings


def check_column_duplication_and_shifts(
    df: pd.DataFrame,
    pearson_threshold: float = 0.9995,
    min_expressed_genes: int = 30,
) -> Tuple[Dict[str, Any], List[ForensicFinding]]:
    """Detect exact duplicates, constant-offset shifts, linear transforms, and r > 0.9995 columns."""
    cols = list(df.columns)
    n_cols = len(cols)
    mat = df.to_numpy(dtype=np.float64, copy=False)

    suspicious_pairs: List[Dict[str, Any]] = []
    findings: List[ForensicFinding] = []
    max_offdiag_r = -1.0

    # Precompute column means/stds for fast Pearson screening
    for i in range(n_cols):
        x_full = mat[:, i]
        for j in range(i + 1, n_cols):
            y_full = mat[:, j]
            valid = np.isfinite(x_full) & np.isfinite(y_full)
            if int(valid.sum()) < min_expressed_genes:
                continue
            x = x_full[valid]
            y = y_full[valid]

            # Guard against zero-dominated matrices creating trivial correlation
            expr_mask = (np.abs(x) > 1e-12) | (np.abs(y) > 1e-12)
            n_expr = int(expr_mask.sum())
            if n_expr < min_expressed_genes:
                continue

            std_x = float(np.std(x))
            std_y = float(np.std(y))
            if std_x < 1e-12 or std_y < 1e-12:
                continue

            # Compute Pearson r on full valid vector and on expressed union
            r_full = float(np.corrcoef(x, y)[0, 1])
            xe, ye = x[expr_mask], y[expr_mask]
            r_expr = float(np.corrcoef(xe, ye)[0, 1]) if (np.std(xe) > 1e-12 and np.std(ye) > 1e-12) else r_full
            if r_full > max_offdiag_r:
                max_offdiag_r = r_full

            diff = y - x
            max_abs_diff = float(np.max(np.abs(diff)))
            mean_diff = float(np.mean(diff))
            std_diff = float(np.std(diff))

            s1, s2 = cols[i], cols[j]

            # 1) Exact duplicate column
            if max_abs_diff <= 1e-9:
                rec = {
                    "sample_a": s1,
                    "sample_b": s2,
                    "anomaly_type": "exact_duplicate",
                    "pearson_r": round(r_full, 6),
                    "pearson_r_expressed": round(r_expr, 6),
                    "max_abs_diff": max_abs_diff,
                }
                suspicious_pairs.append(rec)
                findings.append(
                    ForensicFinding(
                        finding_id=f"MAT-DUP-{i:03d}-{j:03d}",
                        module="matrix_forensics",
                        severity="L1",
                        code="EXACT_DUPLICATE_COLUMN",
                        title_zh=f"表达矩阵样本列 {s1} 与 {s2} 完全重复（逐基因数值一致）",
                        detail_zh=(
                            f"样本 {s1} 与 {s2} 在全部 {len(x)} 个有效基因上的最大绝对差仅为 {max_abs_diff:.2e}，"
                            "属于完全复制粘贴的重复样本列。"
                        ),
                        evidence=rec,
                    )
                )
                continue

            # 2) Constant-offset shifted column: y = x + c (checks both full vector and expressed subset)
            diff_expr = ye - xe
            is_const_shift_full = (std_diff <= 1e-5 * max(1.0, std_x)) and (abs(mean_diff) > 1e-6)
            is_const_shift_expr = (
                float(np.std(diff_expr)) <= 1e-5 * max(1.0, float(np.std(xe)))
                and abs(float(np.mean(diff_expr))) > 1e-6
                and n_expr >= min_expressed_genes
            )
            if is_const_shift_full or is_const_shift_expr:
                offset = mean_diff if is_const_shift_full else float(np.mean(diff_expr))
                shift_sd = std_diff if is_const_shift_full else float(np.std(diff_expr))
                rec = {
                    "sample_a": s1,
                    "sample_b": s2,
                    "anomaly_type": "constant_offset_shift",
                    "offset_c": round(offset, 6),
                    "offset_residual_std": round(shift_sd, 8),
                    "pearson_r": round(r_full, 6),
                    "pearson_r_expressed": round(r_expr, 6),
                }
                suspicious_pairs.append(rec)
                findings.append(
                    ForensicFinding(
                        finding_id=f"MAT-OFF-{i:03d}-{j:03d}",
                        module="matrix_forensics",
                        severity="L1",
                        code="CONSTANT_OFFSET_COLUMN",
                        title_zh=f"样本列 {s2} 疑似为 {s1} 整体恒定平移复制（偏移量 c={offset:+.4f}）",
                        detail_zh=(
                            f"样本 {s2} 与 {s1} 的逐基因差值标准差仅为 {shift_sd:.2e}，整体呈恒定平移 "
                            f"y ≈ x + ({offset:+.4f})（Pearson r={r_full:.6f}），在真实独立测序样本中几乎不可能发生。"
                        ),
                        evidence=rec,
                    )
                )
                continue

            # 3) Linear-transformed column: y = a * x + b (with r >= 0.9999 and tiny residual)
            if r_full >= 0.9999 and r_expr >= 0.9999:
                slope = float(np.cov(x, y, ddof=0)[0, 1] / np.var(x))
                intercept = float(np.mean(y) - slope * np.mean(x))
                resid = y - (slope * x + intercept)
                rel_rmse = float(np.sqrt(np.mean(resid ** 2)) / std_y)
                if rel_rmse <= 5e-3:
                    rec = {
                        "sample_a": s1,
                        "sample_b": s2,
                        "anomaly_type": "linear_transformed",
                        "slope_a": round(slope, 6),
                        "intercept_b": round(intercept, 6),
                        "rel_rmse": round(rel_rmse, 6),
                        "pearson_r": round(r_full, 6),
                        "pearson_r_expressed": round(r_expr, 6),
                    }
                    suspicious_pairs.append(rec)
                    findings.append(
                        ForensicFinding(
                            finding_id=f"MAT-LIN-{i:03d}-{j:03d}",
                            module="matrix_forensics",
                            severity="L1",
                            code="LINEAR_TRANSFORMED_COLUMN",
                            title_zh=(
                                f"样本列 {s2} 与 {s1} 呈严格线性变换关系"
                                f"（y = {slope:.4f}x + {intercept:+.4f}, r={r_full:.6f}）"
                            ),
                            detail_zh=(
                                f"样本 {s2} 可由 {s1} 经线性变换 y = {slope:.4f}*x + ({intercept:+.4f}) 精确拟合"
                                f"（相对残差 RMSE={rel_rmse:.2e}, r={r_full:.6f}），强烈提示人为缩放/平移复制样本列。"
                            ),
                            evidence=rec,
                        )
                    )
                    continue

            # 4) Near-identical columns (r > pearson_threshold on both full and expressed union)
            if r_full > pearson_threshold and r_expr > pearson_threshold:
                sev = "L1" if r_full >= 0.9999 else "L2"
                rec = {
                    "sample_a": s1,
                    "sample_b": s2,
                    "anomaly_type": "near_identical",
                    "pearson_r": round(r_full, 6),
                    "pearson_r_expressed": round(r_expr, 6),
                }
                suspicious_pairs.append(rec)
                findings.append(
                    ForensicFinding(
                        finding_id=f"MAT-CORR-{i:03d}-{j:03d}",
                        module="matrix_forensics",
                        severity=sev,
                        code="NEAR_IDENTICAL_COLUMN",
                        title_zh=f"样本列 {s1} 与 {s2} 表达谱异常高度雷同（Pearson r={r_full:.6f}）",
                        detail_zh=(
                            f"样本 {s1} 与 {s2} 在全基因与表达基因子集上的皮尔逊相关系数均超过阈值 {pearson_threshold}"
                            f"（r_full={r_full:.6f}, r_expr={r_expr:.6f}），请核查是否为重复提交或仅加微噪的复制列。"
                        ),
                        evidence=rec,
                    )
                )

    summary = {
        "sample_count": n_cols,
        "gene_count": int(df.shape[0]),
        "pearson_threshold": pearson_threshold,
        "max_offdiagonal_pearson_r": round(max_offdiag_r, 6) if max_offdiag_r >= -1.0 else None,
        "suspicious_pair_count": len(suspicious_pairs),
        "suspicious_pairs": suspicious_pairs,
    }
    return summary, findings


def check_biological_sex(
    df: pd.DataFrame,
    clinical_sex_map: Optional[Dict[str, str]] = None,
) -> Tuple[Dict[str, Any], List[ForensicFinding]]:
    """Infer human biological sex from XIST vs Y-chromosome markers and cross-check clinical metadata."""
    # Map canonical gene symbols to row indices (averaging duplicates if multiple transcripts map to same gene)
    canon_to_rows: Dict[str, List[int]] = {}
    for idx, raw_gene in enumerate(df.index):
        sym = _canonicalize_gene_id(raw_gene)
        if sym in FEMALE_MARKERS or sym in Y_CHR_MARKERS:
            canon_to_rows.setdefault(sym, []).append(idx)

    found_female = sorted(FEMALE_MARKERS & set(canon_to_rows.keys()))
    found_y = sorted(Y_CHR_MARKERS & set(canon_to_rows.keys()))

    if not found_female and not found_y:
        return {
            "status": "markers_not_found",
            "found_female_markers": [],
            "found_y_markers": [],
            "samples": {},
        }, []

    # Auto-detect whether expression values are linear (counts/TPM/FPKM) or already log-scaled
    vals_all = df.to_numpy(dtype=np.float64, copy=False)
    pos_vals = vals_all[np.isfinite(vals_all) & (vals_all > 0)]
    p99 = float(np.percentile(pos_vals, 99)) if pos_vals.size > 0 else 0.0
    is_linear_scale = p99 > 30.0

    def get_gene_log2_vec(sym: str) -> np.ndarray:
        rows = canon_to_rows[sym]
        sub = df.iloc[rows].to_numpy(dtype=np.float64, copy=False)
        vec = np.nanmean(sub, axis=0)
        if is_linear_scale:
            vec = np.log2(np.clip(vec, 0.0, None) + 1.0)
        return vec

    xist_vec = get_gene_log2_vec("XIST") if "XIST" in canon_to_rows else None
    y_vecs = {g: get_gene_log2_vec(g) for g in found_y}

    # Normalize clinical map keys for resilient matching
    clin_norm: Dict[str, str] = {}
    for k, v in (clinical_sex_map or {}).items():
        sex_std = _normalize_sex_label(v)
        if sex_std:
            clin_norm[str(k).strip()] = sex_std

    sample_results: Dict[str, Dict[str, Any]] = {}
    findings: List[ForensicFinding] = []
    mismatches: List[Dict[str, Any]] = []

    for col_idx, sid in enumerate(df.columns):
        xist_val = float(xist_vec[col_idx]) if xist_vec is not None and np.isfinite(xist_vec[col_idx]) else None
        y_vals = {
            g: round(float(v[col_idx]), 4)
            for g, v in y_vecs.items()
            if np.isfinite(v[col_idx])
        }
        y_mean = float(np.mean(list(y_vals.values()))) if y_vals else 0.0
        y_median = float(np.median(list(y_vals.values()))) if y_vals else 0.0
        y_expr_n = sum(1 for val in y_vals.values() if val >= 1.5)
        y_min_required = 2 if len(y_vals) >= 2 else 1

        inferred = "Indeterminate"
        confidence = "low"
        note = ""

        if xist_val is not None and y_vals:
            if xist_val >= 2.0 and y_mean <= 0.8 and (xist_val - y_mean) >= 1.5:
                inferred = "Female"
                confidence = "high"
            elif xist_val <= 1.0 and y_mean >= 1.5 and y_expr_n >= y_min_required and (y_mean - xist_val) >= 1.0:
                inferred = "Male"
                confidence = "high"
            elif xist_val >= 2.0 and y_mean >= 2.0 and y_expr_n >= y_min_required:
                inferred = "Ambiguous_HighBoth"
                confidence = "medium"
                note = "XIST 与多条 Y 染色体基因同时高表达，疑似跨性别样本混样/污染或 XXY"
            elif xist_val <= 1.0 and y_mean <= 0.8:
                inferred = "Indeterminate_LowSignal"
                confidence = "low"
                note = "XIST 与 Y 染色体标志基因均低表达（可能系男性肿瘤 Y 染色体丢失 LOY 或极低测序深度）"
        elif xist_val is not None:
            if xist_val >= 2.5:
                inferred, confidence = "Female", "medium"
            elif xist_val <= 0.5:
                inferred, confidence = "Male", "low"
        elif y_vals:
            if y_mean >= 2.0 and y_expr_n >= y_min_required:
                inferred, confidence = "Male", "medium"

        claimed = clin_norm.get(sid)
        is_mismatch = (
            claimed in {"Male", "Female"}
            and inferred in {"Male", "Female"}
            and confidence == "high"
            and claimed != inferred
        )

        rec = {
            "sample_id": sid,
            "claimed_sex": claimed,
            "inferred_sex": inferred,
            "confidence": confidence,
            "xist_log2": round(xist_val, 4) if xist_val is not None else None,
            "y_markers_log2": y_vals,
            "y_mean_log2": round(y_mean, 4),
            "y_median_log2": round(y_median, 4),
            "y_expressed_markers": y_expr_n,
            "mismatch": is_mismatch,
            "note": note,
        }
        sample_results[sid] = rec

        if is_mismatch:
            mismatches.append(rec)
            findings.append(
                ForensicFinding(
                    finding_id=f"MAT-SEX-{sid}",
                    module="matrix_forensics",
                    severity="L1",
                    code="BIOLOGICAL_SEX_MISMATCH",
                    title_zh=f"样本 {sid} 临床标注性别（{claimed}）与转录组生物性别（{inferred}）严重矛盾",
                    detail_zh=(
                        f"样本 {sid} 临床表标注为 {claimed}，但表达谱显示 XIST={rec['xist_log2']}、"
                        f"Y 染色体标志基因均值={rec['y_mean_log2']}（高表达 Y 基因数={y_expr_n}/{len(y_vals)}），"
                        f"高置信度推断生物性别为 {inferred}，提示样本互换、标签错乱或临床表编造。"
                    ),
                    evidence=rec,
                )
            )
        elif inferred == "Ambiguous_HighBoth":
            findings.append(
                ForensicFinding(
                    finding_id=f"MAT-SEXCONTAM-{sid}",
                    module="matrix_forensics",
                    severity="L2",
                    code="SEX_MARKER_DUAL_EXPRESSION_CONTAMINATION",
                    title_zh=f"样本 {sid} 同时高表达 XIST 与多条 Y 染色体基因（疑似跨性别混样/污染）",
                    detail_zh=(
                        f"样本 {sid} XIST={rec['xist_log2']} 且 Y 染色体标志均值={rec['y_mean_log2']}，"
                        "建议排查细胞系/组织交叉污染或混合文库。"
                    ),
                    evidence=rec,
                )
            )

    summary = {
        "status": "checked",
        "detected_scale": "linear_converted_to_log2" if is_linear_scale else "already_log_scale",
        "found_female_markers": found_female,
        "found_y_markers": found_y,
        "samples_checked": len(sample_results),
        "samples_with_clinical_sex": sum(1 for r in sample_results.values() if r["claimed_sex"]),
        "mismatch_count": len(mismatches),
        "samples": sample_results,
    }
    return summary, findings


def extract_tcga_claims_from_text(text: str) -> List[Dict[str, Any]]:
    """Extract claimed TCGA cancer type tumor/normal/total sample counts from manuscript text."""
    claims: List[Dict[str, Any]] = []
    codes = "|".join(sorted(TCGA_33_REFERENCE.keys()))
    # Pattern 1: TCGA-LIHC (374 tumor and 50 normal) or TCGA-CHOL (500 tumor, 200 normal)
    pat_pair = re.compile(
        rf"\bTCGA[-_\s]?({codes})\b[^.;\n]{{0,80}}?"
        rf"(\d{{1,5}})\s*(?:tumor|cancer|carcinoma|primary|cases?|samples?)\s*(?:and|,|/|vs\.?|with)\s*"
        rf"(\d{{1,5}})\s*(?:normal|adjacent|control|non-?tumor)",
        re.IGNORECASE,
    )
    seen = set()
    for m in pat_pair.finditer(text):
        cancer = m.group(1).upper()
        t_cnt = int(m.group(2))
        n_cnt = int(m.group(3))
        window = text[max(0, m.start() - 60): min(len(text), m.end() + 80)]
        mentions_gtex = bool(re.search(r"\bGTEx\b", window, re.I))
        key = (cancer, t_cnt, n_cnt)
        if key not in seen:
            seen.add(key)
            claims.append(
                {
                    "cancer_type": cancer,
                    "claimed_tumor": t_cnt,
                    "claimed_normal": n_cnt,
                    "mentions_gtex": mentions_gtex,
                    "context": re.sub(r"\s+", " ", window).strip(),
                }
            )
    return claims


def check_tcga_cohort_sanity(
    claimed_cohorts: List[Dict[str, Any]],
) -> Tuple[Dict[str, Any], List[ForensicFinding]]:
    """Audit claimed TCGA sample counts against the official 33-cancer-type GDC reference table."""
    checked: List[Dict[str, Any]] = []
    findings: List[ForensicFinding] = []

    for idx, claim in enumerate(claimed_cohorts, start=1):
        code = str(claim.get("cancer_type", "")).upper().replace("TCGA-", "").strip()
        if code not in TCGA_33_REFERENCE:
            checked.append({"cancer_type": code, "status": "unknown_tcga_code", "claim": claim})
            findings.append(
                ForensicFinding(
                    finding_id=f"TCGA-{idx:03d}-UNK",
                    module="matrix_forensics",
                    severity="L2",
                    code="UNKNOWN_TCGA_CANCER_CODE",
                    title_zh=f"论文引用了非标准 TCGA 癌种缩写：{code}",
                    detail_zh=f"官方 TCGA 共计 33 个标准癌种项目，未收录缩写 {code}，请核实数据源拼写或真实性。",
                    evidence={"claim": claim},
                )
            )
            continue

        ref = TCGA_33_REFERENCE[code]
        c_tumor = claim.get("claimed_tumor")
        c_normal = claim.get("claimed_normal")
        c_total = claim.get("claimed_total")
        mentions_gtex = bool(claim.get("mentions_gtex", False))
        # Allow modest GDC release version drift (+10% or +10 samples) for normal discrepancies,
        # and flag impossible counts (>25% + 10 above max reference).
        ref_t_max = max(ref["rnaseq_tumor"], ref["total_cases_max"])
        ref_n = ref["rnaseq_normal"]
        issues: List[str] = []

        # 1) Impossible TCGA normal count (especially 0-normal cohorts like OV, LAML, LGG, UVM, UCS, ACC, DLBC, MESO, TGCT)
        if c_normal is not None and c_normal > 0 and not mentions_gtex:
            if ref_n == 0 and c_normal >= 5:
                issues.append("impossible_tcga_normal_in_zero_normal_cohort")
                findings.append(
                    ForensicFinding(
                        finding_id=f"TCGA-{idx:03d}-NORM0",
                        module="matrix_forensics",
                        severity="L1",
                        code="TCGA_IMPOSSIBLE_NORMAL_COUNT",
                        title_zh=f"TCGA-{code} 声称含 {c_normal} 例 TCGA 正常对照样本（官方 TCGA-{code} 正常样本数为 0）",
                        detail_zh=(
                            f"官方 GDC TCGA-{code}（{ref['name']}）RNA-Seq 正常组织样本数为 0 例，"
                            f"但论文在未声明引入 GTEx 的情况下声称使用了 {c_normal} 例正常样本，属于典型生信套路文数据矛盾。"
                        ),
                        evidence={"cancer_type": code, "claim": claim, "official_reference": ref},
                    )
                )
            elif ref_n > 0 and c_normal > max(ref_n * 1.35 + 5, ref_n + 15):
                issues.append("impossible_tcga_normal_count")
                findings.append(
                    ForensicFinding(
                        finding_id=f"TCGA-{idx:03d}-NORM",
                        module="matrix_forensics",
                        severity="L1",
                        code="TCGA_IMPOSSIBLE_NORMAL_COUNT",
                        title_zh=f"TCGA-{code} 声称正常样本数（{c_normal}）远超官方上限（{ref_n}）",
                        detail_zh=(
                            f"官方 TCGA-{code} 正常对照样本仅约 {ref_n} 例，论文声称 {c_normal} 例（且未说明合并 GTEx），"
                            "显著违背 TCGA 真实队列规模。"
                        ),
                        evidence={"cancer_type": code, "claim": claim, "official_reference": ref},
                    )
                )

        # 2) Impossible TCGA tumor / total cohort size
        if c_tumor is not None and c_tumor > max(ref_t_max * 1.25 + 10, ref_t_max + 25):
            issues.append("impossible_tcga_tumor_count")
            findings.append(
                ForensicFinding(
                    finding_id=f"TCGA-{idx:03d}-TUM",
                    module="matrix_forensics",
                    severity="L1",
                    code="TCGA_IMPOSSIBLE_COHORT_SIZE",
                    title_zh=f"TCGA-{code} 声称肿瘤样本数（{c_tumor}）远超官方全部病例上限（{ref_t_max}）",
                    detail_zh=(
                        f"官方 TCGA-{code}（{ref['name']}）RNA-Seq 肿瘤样本约 {ref['rnaseq_tumor']} 例"
                        f"（总病例上限约 {ref_t_max} 例），但论文声称包含 {c_tumor} 例，数值在官方 TCGA 库中不可能成立。"
                    ),
                    evidence={"cancer_type": code, "claim": claim, "official_reference": ref},
                )
            )
        elif c_total is not None and c_total > max((ref_t_max + ref_n) * 1.25 + 10, ref_t_max + ref_n + 25):
            if not mentions_gtex:
                issues.append("impossible_tcga_total_count")
                findings.append(
                    ForensicFinding(
                        finding_id=f"TCGA-{idx:03d}-TOT",
                        module="matrix_forensics",
                        severity="L1",
                        code="TCGA_IMPOSSIBLE_COHORT_SIZE",
                        title_zh=f"TCGA-{code} 声称总样本数（{c_total}）远超官方总容量（{ref_t_max + ref_n}）",
                        detail_zh=(
                            f"官方 TCGA-{code} 总样本容量上限约 {ref_t_max + ref_n} 例，论文声称 {c_total} 例，"
                            "超出合理版本波动范围。"
                        ),
                        evidence={"cancer_type": code, "claim": claim, "official_reference": ref},
                    )
                )

        checked.append(
            {
                "cancer_type": code,
                "status": "flagged" if issues else "consistent",
                "issues": issues,
                "claim": claim,
                "official_reference": ref,
            }
        )

    return {
        "reference_cancer_types_count": len(TCGA_33_REFERENCE),
        "claims_checked": len(checked),
        "flagged_claims": sum(1 for c in checked if c["status"] != "consistent"),
        "details": checked,
    }, findings


def audit_expression_matrix(
    df: Optional[pd.DataFrame] = None,
    matrix_type: str = "auto",
    clinical_sex_map: Optional[Dict[str, str]] = None,
    tcga_claims: Optional[List[Dict[str, Any]]] = None,
    pearson_threshold: float = 0.9995,
) -> Dict[str, Any]:
    """Run all matrix forensics checks and return a unified structured result."""
    all_findings: List[ForensicFinding] = []
    raw_count_res: Dict[str, Any] = {}
    col_dup_res: Dict[str, Any] = {}
    sex_res: Dict[str, Any] = {}
    tcga_res: Dict[str, Any] = {}

    if df is not None:
        raw_count_res, f1 = check_raw_count_integrity(df, matrix_type=matrix_type)
        col_dup_res, f2 = check_column_duplication_and_shifts(df, pearson_threshold=pearson_threshold)
        sex_res, f3 = check_biological_sex(df, clinical_sex_map=clinical_sex_map)
        all_findings.extend(f1 + f2 + f3)

    if tcga_claims:
        tcga_res, f4 = check_tcga_cohort_sanity(tcga_claims)
        all_findings.extend(f4)

    return {
        "module": "matrix_forensics",
        "generated_at": utc_now_iso(),
        "raw_count_integrity": raw_count_res,
        "column_duplication": col_dup_res,
        "biological_sex_check": sex_res,
        "tcga_cohort_sanity": tcga_res,
        "tcga_reference_count": len(TCGA_33_REFERENCE),
        "findings": sort_findings([f.to_dict() for f in all_findings]),
    }


def _load_clinical_sex_file(path: Path) -> Dict[str, str]:
    if path.suffix.lower() == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    sep = "," if path.suffix.lower() == ".csv" else "\t"
    cdf = pd.read_csv(path, sep=sep)
    sample_col = next((c for c in cdf.columns if c.lower() in {"sample_id", "sample", "id"}), cdf.columns[0])
    sex_col = next((c for c in cdf.columns if c.lower() in {"sex", "gender", "biological_sex"}), cdf.columns[1])
    return {str(r[sample_col]).strip(): str(r[sex_col]).strip() for _, r in cdf.iterrows()}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit expression/proteomics matrices for count integrity, duplicate/shifted columns, sex mismatch, and TCGA cohort sanity."
    )
    parser.add_argument("--matrix", type=str, help="Expression matrix CSV/TSV(.gz) path.")
    parser.add_argument(
        "--matrix-type",
        choices=["auto", "raw_counts", "tpm", "fpkm", "log_normalized", "proteomics"],
        default="auto",
    )
    parser.add_argument("--clinical", type=str, help="Clinical metadata JSON/CSV/TSV mapping sample_id -> sex.")
    parser.add_argument("--tcga-claims", type=str, help="JSON file containing claimed TCGA cohorts list.")
    parser.add_argument("--text-file", type=str, help="Paper text file to auto-extract TCGA cohort claims.")
    parser.add_argument("--pearson-threshold", type=float, default=0.9995)
    parser.add_argument("--out-json", type=str, help="Output JSON report path.")
    args = parser.parse_args()

    df = load_expression_matrix(Path(args.matrix)) if args.matrix else None
    clin = _load_clinical_sex_file(Path(args.clinical)) if args.clinical else None
    tcga_claims: List[Dict[str, Any]] = []
    if args.tcga_claims:
        tcga_claims.extend(json.loads(Path(args.tcga_claims).read_text(encoding="utf-8")))
    if args.text_file:
        tcga_claims.extend(extract_tcga_claims_from_text(Path(args.text_file).read_text(encoding="utf-8", errors="ignore")))

    res = audit_expression_matrix(
        df=df,
        matrix_type=args.matrix_type,
        clinical_sex_map=clin,
        tcga_claims=tcga_claims or None,
        pearson_threshold=args.pearson_threshold,
    )

    payload = json.dumps(res, ensure_ascii=False, indent=2)
    if args.out_json:
        out_p = Path(args.out_json)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(payload, encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

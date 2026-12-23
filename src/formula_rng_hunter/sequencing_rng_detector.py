#!/usr/bin/env python3
"""
sequencing_rng_detector.py
--------------------------
Forensic detector for synthetic, RNG-fabricated, and jitter-cloned omics datasets:
  1. GEO / Supplementary Expression Matrices (Raw Counts / TPM / FPKM / Proteomics /
     Log2 normalized matrices in .tsv/.csv/.txt/.gz/.xlsx/.xls):
     - Detector S1a (L1): Exact Sample Clones or Exact Constant-Multiplier Clones.
     - Detector S1b (L1/L2): Box-Bounded Uniform Jitter-Cloned Samples
       (log2FC or raw diff strictly box-bounded with excess kurtosis < -0.85,
       range/std < 3.75, high outer-10% edge density > 12%, >99% inside hard box).
     - Detector S1c (L1): RNA-seq Negative-Binomial / Poisson Mean-Variance Physics Violation
       (low-expression raw count genes 10..50 violating the Poisson shot-noise lower bound
       AND exhibiting flat or inverted low-vs-high expression variance ratio).
     - Detector S2a (L1): Synthetic/Random Count Tables (missing biological dynamic range,
       Zipfian/right-skew tail, and zero-inflation; flat/uniform or symmetric random counts).
     - Detector S2b (INFO_PROVENANCE): Excel Date-Mangled Gene Symbol Provenance Clue
       (e.g., 1-Mar, 2-Sep, 4-Oct, 1-Dec, Mar-01, Sep-02 — proves manual Excel editing).
  2. Sampled FASTQ Reads (.fastq/.fq/.fastq.gz/.fq.gz):
     - Detector S3a (L1): Synthetic Flat-Phred Quality Profile (zero 3'-end decay combined
       with either constant single Q-score or flat box-uniform random ASCII Q-scores).
     - Detector S3b (L1): Synthetic Uniform-Random Base & K-mer Composition (flat 25% A/C/G/T
       across all sequencing cycles, zero 5' priming bias, near-maximal 4-mer Shannon entropy
       > 0.997, and unnaturally neutral CpG O/E ≈ 1.0).

Author: Agent 11 (Formula-Leak, RNG-Fabrication & Synthetic-Omics Fraud Hunter)
"""

from __future__ import annotations

import csv
import gzip
import json
import math
import os
import re
import warnings
from collections import Counter
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=RuntimeWarning)

# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------

@dataclass
class OmicsFinding:
    detector: str       # S1a_EXACT_CLONE, S1b_JITTER_CLONE, S1c_POISSON_VIOLATION, S2a_SYNTHETIC_DIST, S2b_EXCEL_DATE_GENE, S3a_FLAT_PHRED, S3b_UNIFORM_SEQ
    severity: str       # L1_SMOKING_GUN, L2_NEEDS_INSPECTION, INFO_PROVENANCE
    file: str
    scope: str          # sheet name or "(matrix)" or "(fastq)"
    location: str       # sample pair or column/metric
    summary: str
    evidence: Dict[str, Any] = field(default_factory=dict)


# Excel auto-date mangled gene symbols (Ziemann et al., Genome Biology 2016; Abeysooriya et al., PLoS CB 2021)
EXCEL_DATE_GENE_RE = re.compile(
    r"^(?:"
    r"(?:[1-9]|[12]\d|3[01])[-/](?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)|"
    r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[-/](?:0?[1-9]|[12]\d|3[01])|"
    r"(?:19|20)\d{2}[-/](?:0?[1-9]|1[0-2])[-/](?:0?[1-9]|[12]\d|3[01])"
    r")$",
    re.IGNORECASE,
)

# Columns that are annotations / statistics rather than biological expression samples
NON_SAMPLE_COL_RE = re.compile(
    r"(?:^|\b)(?:p[\-_.]?val|padj|p[\-_.]?adj|fdr|q[\-_.]?val|log2?fc|logfc|fold[\-_.]?change|"
    r"lfcse|stat|t[\-_.]?stat|z[\-_.]?score|basemean|aveexpr|mean|median|std|sd|sem|var|cv|"
    r"chr|chrom|chromosome|start|end|strand|length|width|entrez|ensembl|gene_?id|symbol|id|name|"
    r"description|biotype|rank|index|row|annotation|go_|kegg_|pathway|score|pct|percent|ratio|"
    r"diff|delta|ci_|lower|upper|min|max|sum|total|read_?count|total_?reads|count_?diff|"
    r"age|gender|sex|stage|survival|animal_?id|session_?id|cell_?id|time_?point|condition|genotype|"
    r"gridscore|borderscore|mrate|hdstd|mvl|time|frame|distance|area|diameter|volume|weight)(?:\b|$)",
    re.IGNORECASE,
)

NON_OMICS_TABLE_RE = re.compile(
    r"(?:^|\b)(?:animalid|sessionid|cellid|survival|gender|stage|age|gridscore|borderscore|"
    r"mrate|hdstd|cell\s+length|ld\s+area|frap|recovery|bodipy|nile\s+red|force|pN|μm|um2)(?:\b|$)",
    re.IGNORECASE,
)


def _white_noise_check(vec: np.ndarray) -> Tuple[float, float]:
    """Returns (abs_lag1_autocorr, abs_spearman_with_index). True RNG jitter has both near 0."""
    n = len(vec)
    if n < 10 or np.std(vec) < 1e-12:
        return 1.0, 1.0
    try:
        ac1 = float(np.corrcoef(vec[:-1], vec[1:])[0, 1])
        if not math.isfinite(ac1):
            ac1 = 0.0
    except Exception:
        ac1 = 0.0
    try:
        sp, _ = stats.spearmanr(np.arange(n), vec)
        if not math.isfinite(sp):
            sp = 0.0
    except Exception:
        sp = 0.0
    return abs(ac1), abs(sp)


def _promote_real_header(df: pd.DataFrame) -> pd.DataFrame:
    """If >= 50% of columns are 'Unnamed:', promote the first string-dense row (0..3) to headers."""
    cols_s = [str(c) for c in df.columns]
    unnamed_frac = sum(1 for c in cols_s if c.startswith("Unnamed:")) / max(1, len(cols_s))
    if unnamed_frac < 0.50 or df.shape[0] < 5:
        return df
    for r in range(min(4, df.shape[0] - 2)):
        row_vals = df.iloc[r].tolist()
        str_nonnull = [str(v).strip() for v in row_vals if pd.notna(v) and isinstance(v, str) and str(v).strip()]
        if len(str_nonnull) >= max(3, int(0.4 * df.shape[1])):
            new_cols = []
            seen: Dict[str, int] = {}
            for idx, v in enumerate(row_vals):
                nm = str(v).strip() if pd.notna(v) and str(v).strip() else f"Unnamed: {idx}"
                if nm in seen:
                    seen[nm] += 1
                    nm = f"{nm}__{seen[nm]}"
                else:
                    seen[nm] = 0
                new_cols.append(nm)
            out = df.iloc[r + 1 :].copy()
            out.columns = new_cols
            out.reset_index(drop=True, inplace=True)
            return out
    return df


# ---------------------------------------------------------------------------
# Expression Matrix Loader
# ---------------------------------------------------------------------------

def _load_matrix_tables(file_path: str, max_rows: int = 15000, max_cols: int = 250) -> List[Tuple[str, pd.DataFrame]]:
    """Loads one or more DataFrames from CSV/TSV/TXT(.gz) or XLSX/XLS (fast streaming read_only for xlsx)."""
    lp = file_path.lower()
    tables: List[Tuple[str, pd.DataFrame]] = []
    try:
        if lp.endswith((".xlsx", ".xlsm")):
            import openpyxl
            wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)
            try:
                for sname in wb.sheetnames[:20]:
                    ws = wb[sname]
                    rows = []
                    for r_idx, row in enumerate(ws.iter_rows(values_only=True)):
                        if r_idx >= max_rows:
                            break
                        rows.append(row[:max_cols])
                    if len(rows) < 26:
                        continue
                    # Build DataFrame from first row as header (uniquify duplicate/None headers)
                    raw_hdr = rows[0]
                    cols = []
                    seen: Dict[str, int] = {}
                    for ci, h in enumerate(raw_hdr):
                        nm = str(h).strip() if (h is not None and str(h).strip()) else f"Unnamed: {ci}"
                        if nm in seen:
                            seen[nm] += 1
                            nm = f"{nm}.{seen[nm]}"
                        else:
                            seen[nm] = 0
                        cols.append(nm)
                    df = pd.DataFrame(rows[1:], columns=cols)
                    if df.shape[0] >= 25 and df.shape[1] >= 3:
                        tables.append((sname, df))
            finally:
                wb.close()
        elif lp.endswith(".xls"):
            xl = pd.ExcelFile(file_path)
            for sname in xl.sheet_names[:20]:
                try:
                    df = xl.parse(sname, nrows=max_rows)
                    if df.shape[0] >= 25 and df.shape[1] >= 3:
                        tables.append((sname, df))
                except Exception:
                    continue
        else:
            opener = gzip.open if lp.endswith(".gz") else open
            # Detect comment header lines & delimiter
            skip_rows = 0
            sample_lines: List[str] = []
            with opener(file_path, "rt", encoding="utf-8", errors="replace") as fh:
                for idx in range(100):
                    ln = fh.readline()
                    if not ln:
                        break
                    if ln.startswith(("!", "#")) or not ln.strip():
                        if not sample_lines:
                            skip_rows += 1
                        continue
                    sample_lines.append(ln)
                    if len(sample_lines) >= 15:
                        break
            if len(sample_lines) < 5:
                return []
            head_txt = "".join(sample_lines)
            if head_txt.count("\t") >= head_txt.count(","):
                sep = "\t"
            else:
                sep = ","
            df = pd.read_csv(
                file_path,
                sep=sep,
                skiprows=skip_rows,
                nrows=max_rows,
                low_memory=False,
                on_bad_lines="skip",
            )
            if df.shape[0] >= 25 and df.shape[1] >= 3:
                tables.append(("(matrix)", df))
    except Exception:
        return []
    return tables


def _extract_numeric_sample_matrix(df: pd.DataFrame) -> Tuple[List[str], List[str], np.ndarray]:
    """
    Returns (gene_symbols, sample_names, numeric_matrix[n_genes, n_samples]).
    Excludes obvious non-sample statistical/annotation columns (pvalue, padj, log2FC, start/end, etc.).
    """
    gene_symbols: List[str] = []
    # Find first string-like ID column
    for c in df.columns[:4]:
        ser = df[c]
        if ser.dtype == object or str(ser.dtype).startswith("str"):
            vals = ser.dropna().astype(str).head(5000).tolist()
            if vals and sum(1 for v in vals[:50] if any(ch.isalpha() for ch in v)) >= 20:
                gene_symbols = vals
                break

    sample_names: List[str] = []
    cols_data: List[np.ndarray] = []
    for c in df.columns:
        cname = str(c).strip()
        if NON_SAMPLE_COL_RE.search(cname):
            continue
        ser = pd.to_numeric(df[c], errors="coerce")
        arr = ser.to_numpy(dtype=float)
        finite_frac = float(np.mean(np.isfinite(arr)))
        if finite_frac < 0.70:
            continue
        vals = arr[np.isfinite(arr)]
        if len(vals) < 25 or np.std(vals) < 1e-10:
            continue
        # Exclude monotonic coordinate/index columns
        diffs = np.diff(vals[: min(500, len(vals))])
        if np.all(diffs >= 0) or np.all(diffs <= 0):
            continue
        sample_names.append(cname)
        cols_data.append(arr)

    if len(cols_data) < 2:
        return gene_symbols, [], np.empty((0, 0))
    mat = np.column_stack(cols_data)
    return gene_symbols, sample_names, mat


def _classify_matrix_scale(mat: np.ndarray) -> str:
    """
    Classifies expression matrix scale:
      - 'raw_counts': non-negative, >=95% integer, max >= 500
      - 'linear_expr': non-negative continuous (TPM/FPKM/intensity), max >= 50
      - 'log_expr': already log2/log10 transformed (typically max <= 40, may have small negatives)
      - 'zscore_or_beta': centered around 0 or bounded [0, 1]
    """
    finite = mat[np.isfinite(mat)]
    if len(finite) == 0:
        return "unknown"
    vmin = float(np.min(finite))
    vmax = float(np.max(finite))
    vmed = float(np.median(finite))
    p99 = float(np.percentile(finite, 99))

    if vmin >= -1e-9 and vmax <= 1.0001 and p99 <= 1.0001:
        return "zscore_or_beta"
    if vmin < -1.0 and abs(vmed) < 1.5 and vmax < 25.0:
        return "zscore_or_beta"
    if vmin >= -1e-9:
        frac_int = float(np.mean(np.abs(finite - np.round(finite)) < 1e-6))
        if frac_int >= 0.95 and vmax >= 500:
            return "raw_counts"
        if vmax >= 50.0 and p99 >= 20.0:
            return "linear_expr"
    if -5.0 <= vmin and vmax <= 40.0:
        return "log_expr"
    return "linear_expr"


# ---------------------------------------------------------------------------
# Expression Matrix Detectors (S1 & S2)
# ---------------------------------------------------------------------------

def analyze_expression_matrix(
    df: pd.DataFrame,
    file_path: str,
    scope: str = "(matrix)",
) -> Dict[str, Any]:
    findings: List[OmicsFinding] = []
    df = _promote_real_header(df)
    all_hdr_text = " ".join(str(c) for c in df.columns[:20])
    gene_symbols, sample_names, mat = _extract_numeric_sample_matrix(df)
    n_genes, n_samples = mat.shape if mat.size else (0, 0)
    scale = _classify_matrix_scale(mat) if mat.size else "unknown"

    meta: Dict[str, Any] = {
        "file": file_path,
        "scope": scope,
        "n_genes": int(n_genes),
        "n_samples": int(n_samples),
        "scale": scale,
        "excel_date_genes": [],
        "pairs_checked": 0,
    }

    # ---- S2b: Excel Date-Mangled Gene Symbols (Provenance Clue) ----
    if gene_symbols:
        mangled = [g for g in gene_symbols if EXCEL_DATE_GENE_RE.match(g.strip())]
        uniq_mangled = sorted(set(mangled))
        if uniq_mangled:
            meta["excel_date_genes"] = uniq_mangled[:30]
            findings.append(OmicsFinding(
                detector="S2b_EXCEL_DATE_GENE",
                severity="INFO_PROVENANCE",
                file=file_path,
                scope=scope,
                location="gene_symbol_column",
                summary=(
                    f"Detected {len(uniq_mangled)} Excel date-mangled gene symbol(s) "
                    f"(e.g. {', '.join(uniq_mangled[:6])}) — proves manual Excel editing/saving"
                ),
                evidence={"count": len(uniq_mangled), "examples": uniq_mangled[:20]},
            ))

    if n_genes < 25 or n_samples < 2:
        return {"meta": meta, "findings": [asdict(f) for f in findings]}

    # ---- S2a: Synthetic / Random Count Table Detector ----
    # Strictly qualify as an omics expression matrix (has unique gene/protein IDs, >= 400 features, >= 3 samples,
    # comparable sample scales, NOT clinical metadata / morphometry / electrophysiology tables!)
    uniq_gene_frac = (len(set(gene_symbols)) / max(1, len(gene_symbols))) if gene_symbols else 0.0
    is_patient_or_meta_id = bool(
        gene_symbols and sum(1 for g in gene_symbols[:50] if re.match(r"^(?:TCGA|SAMPLE|PATIENT|MOUSE|RAT|CELL|ANIMAL|ID_)", g, re.I)) >= 15
    )
    looks_like_omics_matrix = (
        scale in ("raw_counts", "linear_expr")
        and n_genes >= 400
        and n_samples >= 3
        and len(gene_symbols) >= 400
        and uniq_gene_frac >= 0.70
        and not is_patient_or_meta_id
        and not NON_OMICS_TABLE_RE.search(all_hdr_text)
    )
    if looks_like_omics_matrix:
        # Check comparable scales across sample columns (exclude heterogeneous metadata tables)
        col_meds = [float(np.nanmedian(mat[:, j])) for j in range(min(n_samples, 30))]
        pos_meds = [m for m in col_meds if m > 0]
        if len(pos_meds) >= 3 and (max(pos_meds) / min(pos_meds)) < 25.0:
            sample_skews = []
            sample_kurts = []
            sample_dyn = []
            sample_zero_fracs = []
            for j in range(min(n_samples, 30)):
                col = mat[:, j]
                col = col[np.isfinite(col) & (col >= 0)]
                if len(col) < 400:
                    continue
                sample_skews.append(float(stats.skew(col)))
                sample_kurts.append(float(stats.kurtosis(col, fisher=True)))
                p50 = float(np.percentile(col, 50))
                p99 = float(np.percentile(col, 99))
                sample_dyn.append(p99 / max(p50, 1.0))
                sample_zero_fracs.append(float(np.mean(col == 0)))

            if sample_skews:
                med_skew = float(np.median(sample_skews))
                med_kurt = float(np.median(sample_kurts))
                med_dyn = float(np.median(sample_dyn))
                med_zero = float(np.median(sample_zero_fracs))
                if med_skew < 0.85 and med_kurt < 0.5 and med_dyn < 2.8 and med_zero < 0.03:
                    findings.append(OmicsFinding(
                        detector="S2a_SYNTHETIC_DIST",
                        severity="L1_SMOKING_GUN",
                        file=file_path,
                        scope=scope,
                        location=f"all_{n_samples}_samples",
                        summary=(
                            f"Synthetic/random expression distribution detected ({scale}, n_genes={n_genes}): "
                            f"median skewness={med_skew:.2f}, kurtosis={med_kurt:.2f}, p99/p50={med_dyn:.2f}, "
                            f"zero_frac={med_zero:.3f} (lacks biological Zipfian dynamic range)"
                        ),
                        evidence={
                            "scale": scale,
                            "n_genes": n_genes,
                            "median_skewness": round(med_skew, 4),
                            "median_kurtosis": round(med_kurt, 4),
                            "median_p99_over_p50": round(med_dyn, 4),
                            "median_zero_frac": round(med_zero, 4),
                        },
                    ))

    # ---- Select sample pairs to check (all pairs for <= 50 samples, else top correlated pairs) ----
    pairs: List[Tuple[int, int]] = []
    if n_samples <= 50:
        for i in range(n_samples):
            for j in range(i + 1, n_samples):
                pairs.append((i, j))
    else:
        # Fast log-space correlation prefilter
        work = np.where(np.isfinite(mat), mat, 0.0)
        if scale in ("raw_counts", "linear_expr"):
            work = np.log2(np.maximum(work, 0.0) + 1.0)
        stds = np.std(work, axis=0)
        stds[stds == 0] = 1.0
        z = (work - np.mean(work, axis=0)) / stds
        corr = (z.T @ z) / n_genes
        for i in range(n_samples):
            for j in range(i + 1, n_samples):
                if corr[i, j] > 0.90:
                    pairs.append((i, j))

    meta["pairs_checked"] = len(pairs)

    # Expression threshold for pairwise log2FC analysis
    if scale == "raw_counts":
        expr_thresh = 10.0
    elif scale == "linear_expr":
        expr_thresh = 1.0
    else:
        expr_thresh = None

    s1_hits = 0
    for i, j in pairs:
        if s1_hits >= 40:
            break
        si = mat[:, i]
        sj = mat[:, j]
        sname_i, sname_j = sample_names[i], sample_names[j]

        if scale in ("raw_counts", "linear_expr"):
            mask = np.isfinite(si) & np.isfinite(sj) & (si > expr_thresh) & (sj > expr_thresh)
            if np.sum(mask) < 25:
                continue
            xi, xj = si[mask], sj[mask]
            lfc = np.log2(xj / xi)
            raw_diff = xj - xi
        elif scale == "log_expr":
            mask = np.isfinite(si) & np.isfinite(sj)
            if np.sum(mask) < 25:
                continue
            xi, xj = si[mask], sj[mask]
            # Exclude constant-zero floor if many zeros
            nz = (np.abs(xi) > 1e-6) | (np.abs(xj) > 1e-6)
            xi, xj = xi[nz], xj[nz]
            if len(xi) < 25:
                continue
            lfc = xj - xi
            raw_diff = xj - xi
        else:
            continue

        n_expr = len(lfc)
        std_lfc = float(np.std(lfc, ddof=1))
        med_lfc = float(np.median(lfc))
        frac_exact = float(np.mean(np.abs(xj - xi) < 1e-9))

        # ---- S1a: Exact Sample Clone or Exact Constant Multiplier ----
        if std_lfc < 1e-5 and n_expr >= 50:
            findings.append(OmicsFinding(
                detector="S1a_EXACT_CLONE",
                severity="L1_SMOKING_GUN",
                file=file_path,
                scope=scope,
                location=f"{sname_i} vs {sname_j}",
                summary=(
                    f"Exact or constant-multiplier sample clone ({n_expr} expressed genes): "
                    f"SD(log2FC)={std_lfc:.2e}, median(log2FC)={med_lfc:.4f}, exact_equal={frac_exact*100:.1f}%"
                ),
                evidence={
                    "sample_i": sname_i, "sample_j": sname_j, "n_expressed": n_expr,
                    "std_lfc": std_lfc, "median_lfc": round(med_lfc, 6), "frac_exact": round(frac_exact, 4),
                },
            ))
            s1_hits += 1
            continue

        # ---- S1b: Box-Bounded Uniform Jitter-Cloned Samples ----
        # Check BOTH log2FC (multiplicative jitter) and raw_diff (additive jitter).
        # For raw integer counts, also test high-count subset (>50) so low-count integer
        # rounding (+/- 0.5/15) does not blur the box-uniform ratio boundary!
        flagged_jitter = False
        candidate_vecs: List[Tuple[str, np.ndarray, np.ndarray]] = [
            ("log2FC_multiplicative", lfc, xi),
            ("raw_diff_additive", raw_diff, xi),
        ]
        if scale == "raw_counts":
            for thresh in (200.0, 50.0):
                hi_m = (xi >= thresh) & (xj >= thresh)
                if np.sum(hi_m) >= 50:
                    candidate_vecs.insert(0, (f"log2FC_counts_ge_{int(thresh)}", np.log2(xj[hi_m] / xi[hi_m]), xi[hi_m]))
                    break

        for mode_name, vec, ref_vec in candidate_vecs:
            s_v = float(np.std(vec, ddof=1))
            if s_v < 1e-9 or len(vec) < 50:
                continue
            # Narrow band & Signal-to-Noise Coupling check (prevents independent low-variance columns from firing!)
            if "log2FC" in mode_name:
                if s_v > 0.35:
                    continue
                if scale in ("raw_counts", "linear_expr"):
                    log_ref = np.log2(np.maximum(ref_vec, 1e-9))
                else:
                    log_ref = ref_vec
                std_ref_log = float(np.std(log_ref, ddof=1))
                if std_ref_log < 1e-6 or (s_v / std_ref_log) > 0.25:
                    continue
            if mode_name == "raw_diff_additive":
                ref_std = float(np.std(ref_vec, ddof=1))
                if ref_std < 1e-9 or (s_v / ref_std) > 0.10:
                    continue

            kurt_v = float(stats.kurtosis(vec, fisher=True))
            q01, q99 = float(np.percentile(vec, 1.0)), float(np.percentile(vec, 99.0))
            vmin, vmax = float(np.min(vec)), float(np.max(vec))
            span_98 = q99 - q01
            span_full = vmax - vmin
            if span_98 <= 0 or span_full <= 0:
                continue
            # Robust 98% box width / std: Uniform = 0.98 * sqrt(12) = 3.395; Normal = 4.653; biological RNA-seq >= 4.8
            q98_over_std = span_98 / s_v
            rng_std = span_full / s_v
            # Outer 10% edge density evaluated inside [q01, q99] (immune to 1-2 rounding outliers):
            # Uniform = 0.20; Normal = ~0.045; heavy-tailed RNA-seq < 0.03
            in_box = vec[(vec >= q01) & (vec <= q99)]
            outer_frac = float(np.mean((in_box <= q01 + 0.10 * span_98) | (in_box >= q99 - 0.10 * span_98))) if len(in_box) >= 30 else 0.0
            # Hard-box containment: fraction of full span covered by 99% quantile interval
            q005, q995 = float(np.percentile(vec, 0.5)), float(np.percentile(vec, 99.5))
            box_ratio = (q995 - q005) / span_full
            # White-noise independence gate: eliminates smooth diverging curves (FRAP, AFM, kinetics, time-series)!
            ac1_v, sp_v = _white_noise_check(vec)

            if (
                kurt_v < -0.85
                and q98_over_std < 3.65
                and rng_std < 4.20
                and outer_frac >= 0.12
                and box_ratio >= 0.85
                and ac1_v < 0.35
                and sp_v < 0.40
            ):
                sev = "L1_SMOKING_GUN" if (kurt_v < -0.95 and q98_over_std < 3.55 and outer_frac >= 0.14 and len(vec) >= 100 and ac1_v < 0.30) else "L2_NEEDS_INSPECTION"
                findings.append(OmicsFinding(
                    detector="S1b_JITTER_CLONE",
                    severity=sev,
                    file=file_path,
                    scope=scope,
                    location=f"{sname_i} vs {sname_j}",
                    summary=(
                        f"Box-bounded uniform jitter-cloned omics sample pair ({mode_name}, n={len(vec)}): "
                        f"interval=[{vmin:.4f}, {vmax:.4f}], kurtosis={kurt_v:.3f}, "
                        f"q98/std={q98_over_std:.2f} (Normal=4.65), outer10%_density={outer_frac*100:.1f}%, ac1={ac1_v:.2f}"
                    ),
                    evidence={
                        "mode": mode_name,
                        "sample_i": sname_i, "sample_j": sname_j, "n_expressed": int(len(vec)),
                        "min": round(vmin, 6), "max": round(vmax, 6),
                        "std": round(s_v, 6), "excess_kurtosis": round(kurt_v, 4),
                        "q98_over_std": round(q98_over_std, 4),
                        "range_over_std": round(rng_std, 4),
                        "outer_10pct_frac": round(outer_frac, 4),
                        "box_99pct_span_ratio": round(box_ratio, 4),
                        "lag1_autocorr": round(ac1_v, 4),
                        "spearman_index": round(sp_v, 4),
                    },
                ))
                s1_hits += 1
                flagged_jitter = True
                break

        # ---- S1c: RNA-seq Poisson / Negative-Binomial Mean-Variance Physics Violation ----
        # Strictly for raw integer count tables! (Run even if S1b fired so BOTH smoking guns are recorded!)
        if scale == "raw_counts" and n_expr >= 100:
            mean_expr = 0.5 * (xi + xj)
            low_mask = (mean_expr >= 15.0) & (mean_expr <= 50.0)
            high_mask = mean_expr >= 500.0
            n_low = int(np.sum(low_mask))
            n_high = int(np.sum(high_mask))
            if n_low >= 30 and n_high >= 30:
                lfc_low = lfc[low_mask]
                lfc_high = lfc[high_mask]
                sd_low = float(np.std(lfc_low, ddof=1))
                sd_high = float(np.std(lfc_high, ddof=1))
                # Theoretical Poisson shot-noise floor for independent count samples at mean mu:
                # Var(log2(Xj/Xi)) >= 2 / (mu * (ln 2)^2)
                mean_mu_low = float(np.mean(mean_expr[low_mask]))
                poisson_floor_sd = math.sqrt(2.0 / mean_mu_low) / math.log(2.0)  # ~0.36 at mu=30

                # Real RNA-seq ALWAYS has sd_low >= poisson_floor_sd (typically 0.45..1.5)
                # AND sd_low > sd_high!
                # Multiplicative jitter clone (Xj = round(Xi * (1 + eps))) gives sd_low << poisson_floor_sd
                # AND sd_low ≈ sd_high!
                low_to_high = sd_low / max(sd_high, 1e-6)
                if sd_low < 0.65 * poisson_floor_sd and low_to_high < 1.35:
                    findings.append(OmicsFinding(
                        detector="S1c_POISSON_VIOLATION",
                        severity="L1_SMOKING_GUN",
                        file=file_path,
                        scope=scope,
                        location=f"{sname_i} vs {sname_j}",
                        summary=(
                            f"RNA-seq Poisson/NB mean-variance physics violation: low-count genes (15..50, n={n_low}) "
                            f"have SD(log2FC)={sd_low:.3f} < Poisson shot-noise floor {poisson_floor_sd:.3f} "
                            f"(high-count SD={sd_high:.3f}, ratio={low_to_high:.2f})"
                        ),
                        evidence={
                            "sample_i": sname_i, "sample_j": sname_j,
                            "n_low": n_low, "n_high": n_high,
                            "mean_mu_low": round(mean_mu_low, 2),
                            "sd_lfc_low": round(sd_low, 4),
                            "sd_lfc_high": round(sd_high, 4),
                            "poisson_floor_sd": round(poisson_floor_sd, 4),
                            "low_to_high_sd_ratio": round(low_to_high, 4),
                        },
                    ))
                    s1_hits += 1

    return {"meta": meta, "findings": [asdict(f) for f in findings]}


def scan_expression_file(file_path: str) -> Dict[str, Any]:
    tables = _load_matrix_tables(file_path)
    all_meta = []
    all_findings = []
    for scope, df in tables:
        res = analyze_expression_matrix(df, file_path, scope=scope)
        all_meta.append(res["meta"])
        all_findings.extend(res["findings"])
    return {"file": file_path, "tables": all_meta, "findings": all_findings}


# ---------------------------------------------------------------------------
# Detector S3: Sampled FASTQ Synthetic/RNG Read Forensics
# ---------------------------------------------------------------------------

def scan_fastq_file(file_path: str, max_reads: int = 5000) -> Dict[str, Any]:
    """
    Streams up to `max_reads` reads from .fastq / .fq / .fastq.gz / .fq.gz and checks for:
      - S3a_FLAT_PHRED: completely flat per-position Phred quality (zero 3' decay + uniform/constant Q)
      - S3b_UNIFORM_SEQ: unnaturally uniform 25% A/C/G/T across all cycles + maximal 4-mer entropy + CpG O/E ≈ 1.0
    """
    findings: List[OmicsFinding] = []
    opener = gzip.open if file_path.lower().endswith(".gz") else open

    seqs: List[str] = []
    quals: List[str] = []
    try:
        with opener(file_path, "rt", encoding="ascii", errors="replace") as fh:
            while len(seqs) < max_reads:
                h = fh.readline()
                if not h:
                    break
                s = fh.readline().strip().upper()
                plus = fh.readline()
                q = fh.readline().strip()
                if not s or not q or len(s) != len(q):
                    continue
                seqs.append(s)
                quals.append(q)
    except Exception as e:
        return {"file": file_path, "error": str(e), "findings": []}

    n_reads = len(seqs)
    if n_reads < 100:
        return {"file": file_path, "n_reads": n_reads, "error": "too_few_reads", "findings": []}

    # Use modal read length (or minimum common length up to 150bp) for per-cycle profile
    lengths = [len(s) for s in seqs]
    min_len = int(np.percentile(lengths, 10))
    L = min(max(min_len, 25), 150)
    eligible = [(s[:L], q[:L]) for s, q in zip(seqs, quals) if len(s) >= L]
    if len(eligible) < 100:
        return {"file": file_path, "n_reads": n_reads, "error": "short_reads", "findings": []}

    # Detect Phred offset (Phred+33 vs Phred+64)
    sample_q_ords = [ord(ch) for _, q in eligible[:200] for ch in q]
    phred_offset = 64 if min(sample_q_ords) >= 59 and max(sample_q_ords) > 75 else 33

    # Build Q-matrix (N x L) and base counts per position
    q_mat = np.array([[ord(ch) - phred_offset for ch in q] for _, q in eligible], dtype=float)
    pos_mean_q = np.mean(q_mat, axis=0)
    pos_q_std_across_cycles = float(np.std(pos_mean_q))
    q_quarter = max(5, L // 4)
    mean_q_5p = float(np.mean(pos_mean_q[:q_quarter]))
    mean_q_3p = float(np.mean(pos_mean_q[-q_quarter:]))
    q_decay_5p_to_3p = mean_q_5p - mean_q_3p
    all_q_flat = q_mat.ravel()
    all_q_std = float(np.std(all_q_flat))
    all_q_kurt = float(stats.kurtosis(all_q_flat, fisher=True)) if all_q_std > 1e-6 else 0.0
    uniq_q_count = len(np.unique(all_q_flat))

    # Base composition per position (A, C, G, T)
    base_counts = np.zeros((L, 4), dtype=float)
    base_map = {"A": 0, "C": 1, "G": 2, "T": 3}
    kmer4_counts: Counter = Counter()
    dinuc_counts: Counter = Counter()
    total_acgt = 0
    for s, _ in eligible:
        for pos, ch in enumerate(s):
            bi = base_map.get(ch)
            if bi is not None:
                base_counts[pos, bi] += 1
                total_acgt += 1
        # 4-mer & dinucleotide counts
        for k in range(len(s) - 3):
            km = s[k : k + 4]
            if "N" not in km:
                kmer4_counts[km] += 1
        for k in range(len(s) - 1):
            dn = s[k : k + 2]
            if "N" not in dn:
                dinuc_counts[dn] += 1

    pos_totals = np.maximum(np.sum(base_counts, axis=1, keepdims=True), 1.0)
    pos_freqs = base_counts / pos_totals  # shape (L, 4)
    global_freqs = np.sum(base_counts, axis=0) / max(1, total_acgt)
    max_global_dev_25 = float(np.max(np.abs(global_freqs - 0.25)))
    mean_pos_dev_25 = float(np.mean(np.abs(pos_freqs - 0.25)))
    first10_std = float(np.mean(np.std(pos_freqs[: min(10, L), :], axis=0)))

    # 4-mer normalized Shannon entropy (max = 8.0 bits for 256 4-mers)
    total_4mers = sum(kmer4_counts.values())
    if total_4mers > 0:
        probs = np.array(list(kmer4_counts.values()), dtype=float) / total_4mers
        h4 = float(-np.sum(probs * np.log2(probs)))
        h4_norm = h4 / 8.0
    else:
        h4_norm = 0.0

    # CpG observed / expected ratio
    tot_dn = max(1, sum(dinuc_counts.values()))
    p_cg = dinuc_counts["CG"] / tot_dn
    p_c = global_freqs[1]
    p_g = global_freqs[2]
    cpg_oe = float(p_cg / max(1e-9, p_c * p_g))

    metrics = {
        "n_reads": n_reads,
        "analyzed_len": L,
        "phred_offset": phred_offset,
        "mean_q_5p": round(mean_q_5p, 3),
        "mean_q_3p": round(mean_q_3p, 3),
        "q_decay_5p_to_3p": round(q_decay_5p_to_3p, 3),
        "pos_q_std_across_cycles": round(pos_q_std_across_cycles, 4),
        "all_q_std": round(all_q_std, 4),
        "all_q_kurtosis": round(all_q_kurt, 4),
        "unique_q_values": int(uniq_q_count),
        "global_ACGT": [round(float(x), 4) for x in global_freqs],
        "max_global_dev_from_25pct": round(max_global_dev_25, 4),
        "mean_pos_dev_from_25pct": round(mean_pos_dev_25, 4),
        "first10_cycle_base_std": round(first10_std, 4),
        "kmer4_norm_entropy": round(h4_norm, 5),
        "cpg_oe": round(cpg_oe, 4),
    }

    # ---- S3a: Synthetic Flat-Phred Quality Profile ----
    # Trigger if:
    # (1) Zero variance across all bases (100% identical constant Q char), OR
    # (2) Completely flat across cycles (pos_q_std < 0.15 and |decay| < 0.15) AND uniform random Q-scores (kurtosis < -0.90, uniq_q >= 8)
    is_constant_q = (all_q_std < 1e-6)
    is_uniform_rng_q = (
        pos_q_std_across_cycles < 0.20
        and abs(q_decay_5p_to_3p) < 0.20
        and all_q_kurt < -0.90
        and uniq_q_count >= 8
    )
    if is_constant_q or is_uniform_rng_q:
        reason = "100% constant Phred score across every base" if is_constant_q else "zero 3'-end decay with box-uniform random Phred scores"
        findings.append(OmicsFinding(
            detector="S3a_FLAT_PHRED",
            severity="L1_SMOKING_GUN",
            file=file_path,
            scope="(fastq)",
            location=f"cycles 1..{L} ({len(eligible)} reads)",
            summary=(
                f"Synthetic FASTQ Phred quality profile ({reason}): "
                f"5'_Q={mean_q_5p:.2f}, 3'_Q={mean_q_3p:.2f}, cycle_SD={pos_q_std_across_cycles:.3f}, "
                f"Q_kurtosis={all_q_kurt:.2f}"
            ),
            evidence=metrics,
        ))

    # ---- S3b: Synthetic Uniform 25% Base & Maximal 4-mer Entropy ----
    if (
        max_global_dev_25 < 0.015
        and mean_pos_dev_25 < 0.025
        and first10_std < 0.020
        and h4_norm > 0.996
        and 0.92 <= cpg_oe <= 1.08
    ):
        findings.append(OmicsFinding(
            detector="S3b_UNIFORM_SEQ",
            severity="L1_SMOKING_GUN",
            file=file_path,
            scope="(fastq)",
            location=f"cycles 1..{L} ({len(eligible)} reads)",
            summary=(
                f"Synthetic i.i.d. uniform RNG FASTQ sequences detected: "
                f"ACGT={metrics['global_ACGT']}, 4-mer_norm_entropy={h4_norm:.5f}, "
                f"CpG_O/E={cpg_oe:.3f}, 5'_cycle_SD={first10_std:.4f}"
            ),
            evidence=metrics,
        ))

    return {"file": file_path, "metrics": metrics, "findings": [asdict(f) for f in findings]}


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    import argparse

    ap = argparse.ArgumentParser(description="Sequencing Matrix & FASTQ Synthetic/RNG Fraud Detector")
    ap.add_argument("targets", nargs="+", help="Expression matrices or FASTQ files/directories")
    ap.add_argument("--out", default="", help="Optional JSON output path")
    args = ap.parse_args()

    fastq_exts = (".fastq", ".fq", ".fastq.gz", ".fq.gz")
    mat_exts = (".csv", ".tsv", ".txt", ".csv.gz", ".tsv.gz", ".txt.gz", ".xlsx", ".xlsm", ".xls")

    files: List[str] = []
    for t in args.targets:
        tp = Path(t)
        if tp.is_file():
            files.append(str(tp))
        elif tp.is_dir():
            for root, dirs, fnames in os.walk(tp):
                dirs[:] = [d for d in dirs if d not in ("venv", ".venv", "__pycache__", ".git", "site-packages")]
                for fn in fnames:
                    if fn.lower().endswith(fastq_exts + mat_exts):
                        files.append(os.path.join(root, fn))

    results = []
    for fp in sorted(set(files)):
        if fp.lower().endswith(fastq_exts):
            results.append(scan_fastq_file(fp))
        else:
            results.append(scan_expression_file(fp))

    summary = {
        "files_scanned": len(results),
        "l1_findings": sum(1 for r in results for f in r.get("findings", []) if f["severity"] == "L1_SMOKING_GUN"),
        "l2_findings": sum(1 for r in results for f in r.get("findings", []) if f["severity"] == "L2_NEEDS_INSPECTION"),
        "results": results,
    }
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(summary, fh, indent=2, ensure_ascii=False)
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, indent=2))


if __name__ == "__main__":
    main()

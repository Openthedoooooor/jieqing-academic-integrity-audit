#!/usr/bin/env python3
"""Stage 2 (Wave-1): Live GEO SOFT Metadata, Embargo/Dead-Accession Audit &
Deep Supplementary Expression Matrix Forensics on NSFC Jieqing Datasets.

Runs on R2 using `/home/auditor/10T3/paper_audit/omics_r2/venv/bin/python`
with `PYTHONPATH=/home/auditor/10T3/paper_audit/cohort_geo_hunt/pylibs` (for openpyxl).

Forensic Checks on EVERY Downloaded Matrix:
  A. Residual Excel Formulas & RNG (=RAND(), =RANDBETWEEN(), hardcoded offsets)
  B. Exact / Near-Exact Duplicated Sample Columns (r > 0.9998, hash match, offset/linear)
  C. Copy + Uniform Random Jitter Clones (box-uniform kurtosis < -0.85, >98% narrow window)
     & RNA-seq Mean-Variance Physics Violation (flat relative CV across expression bins)
  D. Raw Count Integrity (non-integers in non-RSEM raw counts) & Excel Date-Corrupted Gene Names
  E. Human Biological Sex Check (XIST vs RPS4Y1/DDX3Y/KDM5D/UTY/EIF1AY vs GEO clinical sex)
"""

from __future__ import annotations

import gzip
import hashlib
import io
import json
import math
import os
import re
import sys
import time
import urllib.parse
import zipfile
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from xml.etree import ElementTree as ET

import numpy as np
import pandas as pd
import requests
from scipy import stats

try:
    import openpyxl
except ImportError:
    openpyxl = None

BASE_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt")
META_DIR = BASE_DIR / "metadata"
MAT_DIR = BASE_DIR / "matrices"
RES_DIR = BASE_DIR / "results"
MAT_DIR.mkdir(parents=True, exist_ok=True)
RES_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "JieqingGeoSraAudit/1.0 (scientific-integrity-research)"}
GEO_SLEEP = 0.55
MAX_FILE_BYTES = 50 * 1024 * 1024  # 50 MB cap
MIN_FILE_BYTES = 512
TARGET_MATRICES = 60  # Download up to 60 real GEO expression matrices (aiming 40-60)
MAX_GEO_AUDIT = 240   # Audit ALL unlinked PMC-only GSEs first + up to 240 total unique GSEs via live GEO SOFT

# Current audit reference date
AUDIT_DATE = datetime(2026, 12, 15)

# Non-expression / statistical column exclusion patterns
NON_EXPR_COL_RE = re.compile(
    r"^(?:gene|symbol|ensembl|entrez|id|probe|transcript|name|chr|chrom|chromosome|"
    r"start|end|strand|length|width|biotype|description|desc|alias|loc|locus|type|class|"
    r"st_gene_id|gene_id|gene_start|gene_end|start_position|end_position|gene_length|tx_length|"
    r"basemean|log2?fc|log2foldchange|foldchange|fc|lfcse|stat|pval|p_val|pvalue|p\.value|"
    r"padj|p_adj|fdr|qval|qvalue|adj\.p\.val|mean|median|std|sd|var|cv|sum|total|rank|"
    r"cluster|pct\.1|pct\.2|avg_log|unnamed:\s*\d+|index|rowname|v\d+|x)$",
    re.I,
)
NON_EXPR_SUBSTR_RE = re.compile(
    r"(?:foldchange|log2fc|p_?val|padj|fdr|q_?val|basemean|description|biotype|chromosome|coord|"
    r"annotation|entrez|ensembl|symbol|start_pos|end_pos|gene_start|gene_end|gene_length|^average_)",
    re.I,
)

# Excel date-corrupted gene symbol patterns (classic Ziemann et al. Genome Biology 2016)
EXCEL_DATE_GENE_RE = re.compile(
    r"^(?:(?:\d{1,2})-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)|"
    r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)-\d{1,2}|"
    r"\d{4}/\d{1,2}/\d{1,2}|\d{1,2}/\d{1,2}/\d{2,4})$",
    re.I,
)

# Human biological sex markers
ENSEMBL_TO_SEX = {
    "ENSG00000229807": "XIST",
    "ENSG00000129824": "RPS4Y1",
    "ENSG00000067048": "DDX3Y",
    "ENSG00000012817": "KDM5D",
    "ENSG00000183878": "UTY",
    "ENSG00000198692": "EIF1AY",
}
Y_MARKERS = {"RPS4Y1", "DDX3Y", "KDM5D", "UTY", "EIF1AY"}

# Filename filters for expression matrices
GOOD_EXTS = (".txt.gz", ".tsv.gz", ".csv.gz", ".tab.gz", ".xlsx", ".txt", ".tsv", ".csv")
SKIP_PATTERNS = re.compile(
    r"(?:\.tar(?:\.gz)?$|\.h5(?:ad)?$|\.mtx(?:\.gz)?$|\.bed(?:\.gz)?$|\.bw$|\.bigwig$|"
    r"\.wig(?:\.gz)?$|\.bam$|\.rds$|\.rdata$|\.loom$|\.pdf$|\.png$|\.jpg$|\.zip$|"
    r"barcodes\.tsv|features\.tsv|genes\.tsv|peaks|narrowpeak|broadpeak|summits|"
    r"filelist\.txt|readme|md5|metadata|sample_info|pheno|clinical|colData|design|"
    r"diff|deg|deseq|edger|pathway|go_|kegg|gsea|motif|peak|bedgraph|methyl|beta_val|"
    r"hic|cooler|mcool|pairs|vcf|maf|fasta|fastq|\.fa\.gz|\.fq\.gz)",
    re.I,
)
PREFER_MATRIX_RE = re.compile(
    r"(?:count|counts|fpkm|tpm|rpkm|cpm|expr|expression|matrix|mat|norm|rna|gene|abundance|quant)",
    re.I,
)


SESSION = requests.Session()
SESSION.headers.update(HEADERS)


def http_get(url: str, timeout: int = 40, stream: bool = False, max_retries: int = 8) -> requests.Response:
    global SESSION
    for attempt in range(max_retries):
        time.sleep(GEO_SLEEP if attempt == 0 else min(5.0, 1.0 + attempt * 0.8))
        try:
            r = SESSION.get(url, timeout=timeout, stream=stream)
            if r.status_code in (429, 500, 502, 503, 504):
                wait = min(15.0, 1.5 * (attempt + 1))
                time.sleep(wait)
                continue
            return r
        except requests.RequestException:
            SESSION = requests.Session()
            SESSION.headers.update(HEADERS)
            if attempt == max_retries - 1:
                raise
    raise RuntimeError(f"GET failed: {url}")


def parse_soft_brief(text: str, acc: str) -> Dict[str, Any]:
    """Parse GEO acc.cgi?acc=GSE...&targ=self&form=text&view=brief response."""
    info: Dict[str, Any] = {
        "accession": acc,
        "exists": False,
        "status": "UNKNOWN",
        "is_private": False,
        "private_until": "",
        "title": "",
        "submission_date": "",
        "last_update_date": "",
        "pubmed_ids": [],
        "types": [],
        "organisms": [],
        "contributors": [],
        "sample_ids": [],
        "n_samples": 0,
        "supplementary_files": [],
        "relations": [],
        "bioprojects": [],
        "srp_ids": [],
        "raw_error": "",
    }
    low = text.lower()
    if (
        "could not find a public or private accession" in low
        or "invalid accession" in low
        or "was not found" in low
        or (not text.strip())
    ):
        info["status"] = "NOT_FOUND_404"
        info["raw_error"] = text.strip()[:300]
        return info

    if "is currently private" in low or "remains private" in low:
        info["exists"] = True
        info["is_private"] = True
        info["status"] = "PRIVATE_EMBARGOED"
        m = re.search(r"scheduled to be released on\s+([A-Za-z]+\s+\d{1,2},\s+\d{4})", text, re.I)
        if m:
            info["private_until"] = m.group(1)
        info["raw_error"] = text.strip()[:400]
        return info

    if "^SERIES" not in text and "!Series_" not in text:
        info["status"] = "UNEXPECTED_RESPONSE"
        info["raw_error"] = text.strip()[:300]
        return info

    info["exists"] = True
    for line in text.splitlines():
        if not line.startswith("!Series_"):
            continue
        if "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        v = v.strip()
        if k == "!Series_title":
            info["title"] = v
        elif k == "!Series_status":
            info["status"] = v
            if "private" in v.lower():
                info["is_private"] = True
        elif k == "!Series_submission_date":
            info["submission_date"] = v
        elif k == "!Series_last_update_date":
            info["last_update_date"] = v
        elif k == "!Series_pubmed_id":
            info["pubmed_ids"].append(v)
        elif k == "!Series_type":
            info["types"].append(v)
        elif k == "!Series_sample_taxid" or k == "!Series_organism":
            if v not in info["organisms"]:
                info["organisms"].append(v)
        elif k == "!Series_contributor":
            info["contributors"].append(v)
        elif k == "!Series_sample_id":
            info["sample_ids"].append(v)
        elif k == "!Series_supplementary_file":
            if v and v.upper() != "NONE":
                info["supplementary_files"].append(v)
        elif k == "!Series_relation":
            info["relations"].append(v)
            for bp in re.findall(r"PRJ[NED]A?\d+", v, re.I):
                if bp.upper() not in info["bioprojects"]:
                    info["bioprojects"].append(bp.upper())
            for srp in re.findall(r"[SED]RP\d+", v, re.I):
                if srp.upper() not in info["srp_ids"]:
                    info["srp_ids"].append(srp.upper())

    info["n_samples"] = len(info["sample_ids"])
    return info


def fetch_gse_gsm_metadata(gse: str) -> Dict[str, Any]:
    """Fetch per-GSM sample titles, organisms, data processing, and sex annotations."""
    url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={gse}&targ=gsm&form=text&view=brief"
    r = http_get(url, timeout=45)
    samples: Dict[str, Dict[str, Any]] = {}
    cur_gsm = None
    organisms: Counter = Counter()
    processing_notes: List[str] = []

    for line in r.text.splitlines():
        if line.startswith("^SAMPLE ="):
            cur_gsm = line.split("=", 1)[1].strip()
            samples[cur_gsm] = {
                "gsm": cur_gsm,
                "title": "",
                "source": "",
                "organism": "",
                "characteristics": [],
                "sex": None,
                "description": [],
            }
        elif cur_gsm and line.startswith("!Sample_") and "=" in line:
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip()
            s = samples[cur_gsm]
            if k == "!Sample_title":
                s["title"] = v
            elif k == "!Sample_source_name_ch1":
                s["source"] = v
            elif k == "!Sample_organism_ch1":
                s["organism"] = v
                organisms[v] += 1
            elif k == "!Sample_characteristics_ch1":
                s["characteristics"].append(v)
                m = re.match(r"^(?:sex|gender)\s*:\s*(.+)$", v, re.I)
                if m:
                    val = m.group(1).strip().lower()
                    if val in ("male", "m", "man", "boy"):
                        s["sex"] = "Male"
                    elif val in ("female", "f", "woman", "girl"):
                        s["sex"] = "Female"
            elif k == "!Sample_description":
                s["description"].append(v)
            elif k == "!Sample_data_processing" and len(processing_notes) < 8:
                if v not in processing_notes:
                    processing_notes.append(v)

    return {
        "n_gsm": len(samples),
        "organisms": dict(organisms),
        "data_processing": processing_notes,
        "samples": samples,
    }


def parse_paper_age_months(pub_date: str, pub_year: str) -> Optional[float]:
    if not pub_year or not pub_year.isdigit():
        return None
    yr = int(pub_year)
    mon = 6
    day = 15
    parts = [p for p in re.split(r"[\-\s/]+", pub_date or "") if p]
    month_map = {
        "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
        "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
    }
    if len(parts) >= 2:
        p1 = parts[1].lower()[:3]
        if p1 in month_map:
            mon = month_map[p1]
        elif parts[1].isdigit() and 1 <= int(parts[1]) <= 12:
            mon = int(parts[1])
    if len(parts) >= 3 and parts[2].isdigit() and 1 <= int(parts[2]) <= 31:
        day = int(parts[2])
    try:
        dt = datetime(yr, mon, day)
        return round((AUDIT_DATE - dt).days / 30.44, 1)
    except ValueError:
        return round((AUDIT_DATE.year - yr) * 12.0, 1)


def ftp_to_https(url: str) -> str:
    if url.startswith("ftp://ftp.ncbi.nlm.nih.gov/"):
        return "https://ftp.ncbi.nlm.nih.gov/" + url[len("ftp://ftp.ncbi.nlm.nih.gov/"):]
    return url


def is_candidate_matrix_url(url: str) -> Tuple[bool, int]:
    fname = urllib.parse.unquote(url.rstrip("/").split("/")[-1])
    low = fname.lower()
    if not any(low.endswith(ext) for ext in GOOD_EXTS):
        return False, 0
    if SKIP_PATTERNS.search(low):
        return False, 0
    score = 1
    if PREFER_MATRIX_RE.search(low):
        score += 3
    if low.endswith(".xlsx"):
        score += 2  # High forensic value: Excel formulas/RNG!
    if low.endswith((".txt.gz", ".csv.gz", ".tsv.gz")):
        score += 1
    return True, score


def audit_xlsx_formulas(path: Path) -> Dict[str, Any]:
    """Inspect .xlsx raw XML for residual formulas, RNG calls, and arithmetic offsets."""
    res: Dict[str, Any] = {
        "is_xlsx": True,
        "sheet_names": [],
        "total_formula_cells": 0,
        "rng_formulas": [],
        "arithmetic_offset_formulas": [],
        "other_formula_samples": [],
        "formula_types_count": {},
    }
    rng_re = re.compile(r"\b(?:RAND|RANDBETWEEN|RANDARRAY|NORMINV\s*\(\s*RAND)\s*\(", re.I)
    # Detect hardcoded offset/scale like =B2+0.12 or =C5*1.03 or =A1-0.5
    offset_re = re.compile(r"^[A-Za-z]{1,3}\d+\s*[\+\-\*\/]\s*\d+(?:\.\d+)?$")
    func_re = re.compile(r"\b([A-Z][A-Z0-9_.]+)\s*\(")

    func_counts: Counter = Counter()
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            sheet_xmls = sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
            res["sheet_names"] = sheet_xmls
            for sxml in sheet_xmls:
                data = zf.read(sxml)
                try:
                    root = ET.fromstring(data)
                except ET.ParseError:
                    continue
                for elem in root.iter():
                    tag = elem.tag.split("}")[-1]
                    if tag == "c":
                        cell_ref = elem.attrib.get("r", "?")
                        f_el = None
                        for child in elem:
                            if child.tag.split("}")[-1] == "f":
                                f_el = child
                                break
                        if f_el is not None and (f_el.text or "").strip():
                            ftxt = f_el.text.strip()
                            res["total_formula_cells"] += 1
                            funcs = func_re.findall(ftxt.upper())
                            for fn in funcs:
                                func_counts[fn] += 1
                            if rng_re.search(ftxt):
                                if len(res["rng_formulas"]) < 25:
                                    res["rng_formulas"].append({"sheet": sxml, "cell": cell_ref, "formula": ftxt})
                            elif offset_re.match(ftxt.lstrip("=")):
                                if len(res["arithmetic_offset_formulas"]) < 25:
                                    res["arithmetic_offset_formulas"].append({"sheet": sxml, "cell": cell_ref, "formula": ftxt})
                            else:
                                if len(res["other_formula_samples"]) < 15:
                                    res["other_formula_samples"].append({"sheet": sxml, "cell": cell_ref, "formula": ftxt[:120]})
    except Exception as exc:
        res["xml_error"] = str(exc)

    res["formula_types_count"] = dict(func_counts.most_common(15))
    return res


def load_matrix_robust(path: Path) -> Tuple[Optional[pd.DataFrame], Dict[str, Any]]:
    """Robustly load GEO expression matrix (.txt/.tsv/.csv optionally .gz, or .xlsx)."""
    meta: Dict[str, Any] = {"file": path.name, "size_bytes": path.stat().st_size, "load_status": "OK"}
    low = path.name.lower()

    try:
        if low.endswith(".xlsx"):
            if openpyxl is None:
                meta["load_status"] = "NO_OPENPYXL"
                return None, meta
            xls = pd.ExcelFile(path, engine="openpyxl")
            meta["sheets"] = xls.sheet_names
            # Pick the largest sheet with numeric matrix structure
            best_df = None
            best_score = -1
            best_sheet = None
            for sh in xls.sheet_names[:8]:
                try:
                    df_try = pd.read_excel(xls, sheet_name=sh, nrows=30000)
                except Exception:
                    continue
                if df_try.shape[0] < 50 or df_try.shape[1] < 3:
                    continue
                num_cols = sum(
                    pd.to_numeric(df_try[c], errors="coerce").notna().mean() > 0.7
                    for c in df_try.columns[1:]
                )
                sc = df_try.shape[0] * num_cols
                if sc > best_score and num_cols >= 2:
                    best_score = sc
                    best_df = df_try
                    best_sheet = sh
            if best_df is None:
                meta["load_status"] = "NO_MATRIX_SHEET"
                return None, meta
            meta["selected_sheet"] = best_sheet
            df = best_df
        else:
            # Peek first 30 lines to detect comment lines and delimiter
            opener = gzip.open if low.endswith(".gz") else open
            preview_lines: List[str] = []
            with opener(path, "rt", encoding="utf-8", errors="replace") as fh:
                for _ in range(30):
                    ln = fh.readline()
                    if not ln:
                        break
                    preview_lines.append(ln)
            skip_rows = 0
            for ln in preview_lines:
                s = ln.strip()
                if not s or s.startswith(("#", "!")):
                    skip_rows += 1
                else:
                    break
            data_lines = [ln for ln in preview_lines[skip_rows:] if ln.strip()]
            if len(data_lines) < 3:
                meta["load_status"] = "TOO_SHORT"
                return None, meta
            # Delimiter detection
            sample_ln = data_lines[1] if len(data_lines) > 1 else data_lines[0]
            tab_cnt = sample_ln.count("\t")
            comma_cnt = sample_ln.count(",")
            space_cnt = len(sample_ln.split()) - 1
            if tab_cnt >= 2 and tab_cnt >= comma_cnt:
                sep = "\t"
            elif comma_cnt >= 2:
                sep = ","
            elif space_cnt >= 2:
                sep = r"\s+"
            else:
                sep = "\t"
            df = pd.read_csv(
                path,
                sep=sep,
                skiprows=skip_rows,
                low_memory=False,
                nrows=65000,
                on_bad_lines="skip",
                engine="python" if sep == r"\s+" else "c",
            )

        if df is None or df.shape[0] < 100 or df.shape[1] < 3:
            meta["load_status"] = f"TOO_SMALL_{None if df is None else df.shape}"
            return None, meta

        # Check gene identifier column (usually column 0, or first string column)
        gene_col = df.columns[0]
        if pd.to_numeric(df[gene_col], errors="coerce").notna().mean() > 0.9:
            # First column is numeric (maybe row index or Entrez ID); check col 1 for gene symbol
            for cand in df.columns[:4]:
                if pd.to_numeric(df[cand], errors="coerce").notna().mean() < 0.2:
                    gene_col = cand
                    break

        genes = df[gene_col].astype(str).str.strip()
        meta["gene_col"] = str(gene_col)
        meta["raw_rows"] = int(df.shape[0])
        meta["raw_cols"] = int(df.shape[1])

        # Select genuine numeric sample columns
        num_data: Dict[str, np.ndarray] = {}
        excluded_cols: List[str] = []
        for col in df.columns:
            col_s = str(col).strip()
            if col == gene_col:
                continue
            if NON_EXPR_COL_RE.match(col_s) or NON_EXPR_SUBSTR_RE.search(col_s):
                excluded_cols.append(col_s)
                continue
            vals = pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=np.float64)
            finite_mask = np.isfinite(vals)
            if finite_mask.mean() < 0.7:
                excluded_cols.append(col_s)
                continue
            v_fin = vals[finite_mask]
            # Require variance and >= 150 non-zero entries
            if np.count_nonzero(v_fin) < 150 or np.nanstd(v_fin) < 1e-9:
                excluded_cols.append(col_s)
                continue
            # Ensure unique column names
            key = col_s
            idx_k = 1
            while key in num_data:
                idx_k += 1
                key = f"{col_s}__dup{idx_k}"
            num_data[key] = vals

        if len(num_data) < 2:
            meta["load_status"] = f"TOO_FEW_EXPR_COLS_{len(num_data)}"
            return None, meta

        out_df = pd.DataFrame(num_data, index=genes)
        meta["n_genes"] = int(out_df.shape[0])
        meta["n_samples"] = int(out_df.shape[1])
        meta["sample_cols"] = list(out_df.columns)
        meta["excluded_cols_count"] = len(excluded_cols)
        return out_df, meta
    except Exception as exc:
        meta["load_status"] = f"ERROR: {str(exc)[:180]}"
        return None, meta


def classify_matrix_scale(df: pd.DataFrame, fname: str, processing_notes: List[str]) -> Dict[str, Any]:
    """Determine if matrix looks like raw counts, RSEM/Salmon expected counts, TPM/FPKM, or log-transformed."""
    vals = df.to_numpy(dtype=np.float64)
    fin = vals[np.isfinite(vals)]
    if fin.size == 0:
        return {"scale": "EMPTY"}
    vmin = float(np.min(fin))
    vmax = float(np.max(fin))
    p95 = float(np.percentile(fin, 95))
    p99 = float(np.percentile(fin, 99))
    non_zero = fin[fin != 0]
    frac_int = float(np.mean(np.abs(non_zero - np.round(non_zero)) < 1e-6)) if non_zero.size > 0 else 1.0
    neg_frac = float(np.mean(fin < 0))

    low_fn = fname.lower()
    proc_str = " ".join(processing_notes).lower()
    claims_raw_count = bool(
        re.search(r"(?:^|[_\-\.])(raw_?counts?|counts?|read_?counts?|htseq|featurecounts)(?:[_\-\.]|$)", low_fn)
        and not re.search(r"(?:norm|fpkm|tpm|rpkm|cpm|deseq|vst|rlog|log2|rsem|salmon|kallisto|tximport|scaled|zscore)", low_fn)
    )
    uses_expected_count_tool = bool(re.search(r"\b(?:rsem|salmon|kallisto|tximport|stringtie|cufflinks|cuffnorm|edger|deseq2)\b", proc_str))

    if neg_frac > 0.01:
        scale = "LOG_OR_ZSCORE"
    elif vmax <= 35.0 and frac_int < 0.5:
        scale = "LOG_NORMALIZED"
    elif frac_int > 0.999 and vmax > 100:
        scale = "RAW_INTEGER_COUNTS"
    elif vmax > 50 and frac_int < 0.99:
        scale = "CONTINUOUS_TPM_FPKM_OR_EST_COUNTS"
    else:
        scale = "OTHER_CONTINUOUS"

    return {
        "scale": scale,
        "min": round(vmin, 4),
        "p95": round(p95, 4),
        "p99": round(p99, 4),
        "max": round(vmax, 4),
        "frac_integer_nonzero": round(frac_int, 5),
        "neg_frac": round(neg_frac, 5),
        "claims_raw_count_filename": claims_raw_count,
        "geo_mentions_est_count_tool": uses_expected_count_tool,
    }


def check_excel_date_genes(gene_index: pd.Index) -> Dict[str, Any]:
    hits: List[str] = []
    for g in gene_index:
        if g is None or (isinstance(g, float) and math.isnan(g)):
            continue
        gs = str(g).strip()
        if EXCEL_DATE_GENE_RE.match(gs):
            hits.append(gs)
    # Deduplicate keeping order
    uniq = list(dict.fromkeys(hits))
    return {
        "corrupted_count": len(hits),
        "unique_corrupted_symbols": uniq[:30],
    }


def check_pairwise_duplication_and_jitter(
    df: pd.DataFrame,
    scale_info: Dict[str, Any],
    max_cols_pairwise: int = 80,
) -> Dict[str, Any]:
    """Check ALL sample column pairs for:
      B. Exact duplicate, constant offset, linear scale, or near-exact duplicate (r > 0.9998)
      C. Copy + Uniform Random Jitter clones (multiplicative & additive box-uniform kurtosis < -0.85,
         >98% in razor-sharp narrow window, AND RNA-seq mean-variance physics violation)
    """
    cols = list(df.columns)
    truncated = False
    if len(cols) > max_cols_pairwise:
        cols = cols[:max_cols_pairwise]
        truncated = True
    sub = df[cols]
    X = sub.to_numpy(dtype=np.float64)
    n_rows, n_cols = X.shape

    # Compute column hashes on rounded values for exact duplicates
    col_hashes: Dict[str, List[int]] = defaultdict(list)
    for j in range(n_cols):
        v = np.nan_to_num(X[:, j], nan=-999999.0)
        h = hashlib.md5(np.round(v, 6).tobytes()).hexdigest()
        col_hashes[h].append(j)

    exact_dup_pairs: List[Dict[str, Any]] = []
    near_dup_pairs: List[Dict[str, Any]] = []
    linear_offset_pairs: List[Dict[str, Any]] = []
    jitter_candidates: List[Dict[str, Any]] = []

    # Fast vectorized Pearson correlation matrix (fill NaN with column median)
    X_clean = np.where(np.isfinite(X), X, 0.0)
    means = X_clean.mean(axis=0, keepdims=True)
    Xc = X_clean - means
    norms = np.linalg.norm(Xc, axis=0, keepdims=True)
    norms[norms == 0] = 1.0
    corr_mat = (Xc.T @ Xc) / (norms.T @ norms)

    # Also compute log1p correlation for RNA-seq count/TPM matrices (Pearson on raw counts can be dominated by 1 gene!)
    is_nonneg = scale_info.get("neg_frac", 0.0) < 0.005
    if is_nonneg:
        X_log = np.log2(np.maximum(X_clean, 0.0) + 1.0)
        Xl_c = X_log - X_log.mean(axis=0, keepdims=True)
        nl = np.linalg.norm(Xl_c, axis=0, keepdims=True)
        nl[nl == 0] = 1.0
        log_corr_mat = (Xl_c.T @ Xl_c) / (nl.T @ nl)
    else:
        log_corr_mat = corr_mat

    scale = scale_info.get("scale", "")
    # Expression threshold for Test C (jitter)
    if scale == "RAW_INTEGER_COUNTS":
        expr_thresh = 10.0
    elif scale in ("LOG_NORMALIZED", "LOG_OR_ZSCORE"):
        expr_thresh = 1.0
    else:
        expr_thresh = 1.0

    for i in range(n_cols):
        for j in range(i + 1, n_cols):
            r_raw = float(corr_mat[i, j])
            r_log = float(log_corr_mat[i, j])
            if max(r_raw, r_log) < 0.90:
                continue

            xi = X[:, i]
            xj = X[:, j]
            valid = np.isfinite(xi) & np.isfinite(xj)
            if np.sum(valid) < 200:
                continue
            a = xi[valid]
            b = xj[valid]

            diff = b - a
            max_abs_diff = float(np.max(np.abs(diff)))
            nz_mask = (a != 0) | (b != 0)
            n_nz = int(np.sum(nz_mask))
            if n_nz < 150:
                continue

            # 1. Exact duplicate
            if max_abs_diff < 1e-6:
                exact_dup_pairs.append(
                    {
                        "col_i": cols[i],
                        "col_j": cols[j],
                        "r_raw": round(r_raw, 6),
                        "r_log": round(r_log, 6),
                        "n_nonzero_genes": n_nz,
                        "max_abs_diff": max_abs_diff,
                    }
                )
                continue

            # 2. Constant offset (y = x + c) on non-zero genes
            diff_nz = diff[nz_mask]
            std_diff_nz = float(np.std(diff_nz))
            mean_diff_nz = float(np.mean(diff_nz))
            if std_diff_nz < 1e-5 and abs(mean_diff_nz) > 1e-5:
                linear_offset_pairs.append(
                    {
                        "col_i": cols[i],
                        "col_j": cols[j],
                        "type": "CONSTANT_OFFSET",
                        "offset_c": round(mean_diff_nz, 6),
                        "std_diff": std_diff_nz,
                        "r_raw": round(r_raw, 6),
                        "r_log": round(r_log, 6),
                    }
                )
                continue

            # 3. Exact linear scaling (y = k * x + c) on expressed genes
            expr_mask = (a > expr_thresh) & (b > expr_thresh)
            n_expr = int(np.sum(expr_mask))
            if n_expr >= 300:
                ae = a[expr_mask]
                be = b[expr_mask]
                # Check ratio constancy (y = k*x)
                ratios = be / ae
                rel_cv = float(np.std(ratios) / (np.mean(ratios) + 1e-12))
                if rel_cv < 1e-4:
                    linear_offset_pairs.append(
                        {
                            "col_i": cols[i],
                            "col_j": cols[j],
                            "type": "EXACT_LINEAR_SCALE",
                            "scale_k": round(float(np.mean(ratios)), 6),
                            "ratio_cv": rel_cv,
                            "n_expr": n_expr,
                            "r_raw": round(r_raw, 6),
                            "r_log": round(r_log, 6),
                        }
                    )
                    continue

            # 4. Near-exact duplicate: require BOTH raw AND log correlation > 0.9998
            # (or log correlation > 0.9998 AND median abs log2 ratio < 0.01) to avoid
            # single-outlier-gene false positives in Pearson raw r!
            if r_raw > 0.9998 and r_log > 0.9995:
                med_abs_l2r = float(np.median(np.abs(np.log2(b[expr_mask] / a[expr_mask])))) if n_expr >= 200 else float("nan")
                frac_exact_eq = float(np.mean(np.abs(diff_nz) < 1e-6))
                near_dup_pairs.append(
                    {
                        "col_i": cols[i],
                        "col_j": cols[j],
                        "r_raw": round(r_raw, 6),
                        "r_log": round(r_log, 6),
                        "n_expr": n_expr,
                        "frac_exact_equal_nonzero": round(frac_exact_eq, 5),
                        "median_abs_log2_ratio": round(med_abs_l2r, 6) if math.isfinite(med_abs_l2r) else None,
                    }
                )

            # 5. Test C: Copy + Uniform Random Jitter & Mean-Variance Physics Violation
            if n_expr >= 500:
                ae = a[expr_mask]
                be = b[expr_mask]

                # C1: Multiplicative jitter via log2(S_j / S_i)
                l2r = np.log2(be / ae)
                l2r_std = float(np.std(l2r))
                if 1e-4 < l2r_std < 0.6:
                    kurt_m = float(stats.kurtosis(l2r, fisher=True))  # Normal=0, Uniform=-1.2
                    # Trim extreme 0.5% to check box boundaries, and check fraction inside razor window
                    p01, p05, p50, p95, p99 = np.percentile(l2r, [1, 5, 50, 95, 99])
                    half_w = max(abs(p99 - p50), abs(p50 - p01), 1e-9)
                    max_dev = float(np.max(np.abs(l2r - p50)))
                    p95_dev = float(np.percentile(np.abs(l2r - p50), 95))
                    # Box-uniform wall ratio: for U[-a, a], max/p95 = 1.0526; for Normal, max/p95 > 1.8-2.5
                    wall_ratio = max_dev / (p95_dev + 1e-12)
                    frac_in_box = float(np.mean(np.abs(l2r - p50) <= half_w * 1.02))

                    # Mean-variance physics check: compare std(l2r) in Q1 (low expr) vs Q4 (high expr)
                    q25, q75 = np.percentile(ae, [25, 75])
                    low_m = ae <= q25
                    high_m = ae >= q75
                    std_low = float(np.std(l2r[low_m])) if np.sum(low_m) >= 50 else float("nan")
                    std_high = float(np.std(l2r[high_m])) if np.sum(high_m) >= 50 else float("nan")
                    mv_ratio = std_low / (std_high + 1e-12) if (math.isfinite(std_low) and math.isfinite(std_high)) else float("nan")

                    # Flag ONLY genuine box-uniform signature: kurtosis < -0.85 AND razor-sharp box (>98% in tight range & low wall ratio)
                    if kurt_m < -0.85 and frac_in_box >= 0.98 and wall_ratio < 1.35:
                        # KS test against fitted uniform [min, max]
                        u_min, u_max = float(np.min(l2r)), float(np.max(l2r))
                        ks_stat, ks_p = stats.kstest(l2r, "uniform", args=(u_min, max(u_max - u_min, 1e-9)))
                        jitter_candidates.append(
                            {
                                "mode": "MULTIPLICATIVE_LOG2_RATIO",
                                "col_i": cols[i],
                                "col_j": cols[j],
                                "n_expr": n_expr,
                                "r_log": round(r_log, 6),
                                "kurtosis": round(kurt_m, 4),
                                "p01_p99_width": round(float(p99 - p01), 5),
                                "wall_ratio_max_over_p95": round(wall_ratio, 4),
                                "frac_in_box": round(frac_in_box, 5),
                                "std_low_expr": round(std_low, 5),
                                "std_high_expr": round(std_high, 5),
                                "mv_ratio_low_over_high": round(mv_ratio, 4),
                                "ks_uniform_stat": round(float(ks_stat), 4),
                                "ks_uniform_p": round(float(ks_p), 5),
                            }
                        )

                # C2: Additive jitter via S_j - S_i
                adiff = be - ae
                adiff_std = float(np.std(adiff))
                if adiff_std > 1e-5:
                    kurt_a = float(stats.kurtosis(adiff, fisher=True))
                    if kurt_a < -0.85:
                        p01a, p50a, p99a = np.percentile(adiff, [1, 50, 99])
                        half_wa = max(abs(p99a - p50a), abs(p50a - p01a), 1e-9)
                        max_deva = float(np.max(np.abs(adiff - p50a)))
                        p95_deva = float(np.percentile(np.abs(adiff - p50a), 95))
                        wall_a = max_deva / (p95_deva + 1e-12)
                        frac_box_a = float(np.mean(np.abs(adiff - p50a) <= half_wa * 1.02))
                        if frac_box_a >= 0.98 and wall_a < 1.35:
                            q25, q75 = np.percentile(ae, [25, 75])
                            std_la = float(np.std(adiff[ae <= q25]))
                            std_ha = float(np.std(adiff[ae >= q75]))
                            u_min, u_max = float(np.min(adiff)), float(np.max(adiff))
                            ks_stat, ks_p = stats.kstest(adiff, "uniform", args=(u_min, max(u_max - u_min, 1e-9)))
                            jitter_candidates.append(
                                {
                                    "mode": "ADDITIVE_DIFF",
                                    "col_i": cols[i],
                                    "col_j": cols[j],
                                    "n_expr": n_expr,
                                    "r_log": round(r_log, 6),
                                    "kurtosis": round(kurt_a, 4),
                                    "p01_p99_width": round(float(p99a - p01a), 5),
                                    "wall_ratio_max_over_p95": round(wall_a, 4),
                                    "frac_in_box": round(frac_box_a, 5),
                                    "std_low_expr": round(std_la, 5),
                                    "std_high_expr": round(std_ha, 5),
                                    "mv_ratio_low_over_high": round(std_la / (std_ha + 1e-12), 4),
                                    "ks_uniform_stat": round(float(ks_stat), 4),
                                    "ks_uniform_p": round(float(ks_p), 5),
                                }
                            )

    return {
        "n_cols_checked": n_cols,
        "truncated_cols": truncated,
        "exact_duplicate_pairs": exact_dup_pairs[:40],
        "exact_duplicate_count": len(exact_dup_pairs),
        "linear_offset_pairs": linear_offset_pairs[:40],
        "linear_offset_count": len(linear_offset_pairs),
        "near_duplicate_pairs": near_dup_pairs[:40],
        "near_duplicate_count": len(near_dup_pairs),
        "jitter_candidates": jitter_candidates[:40],
        "jitter_candidate_count": len(jitter_candidates),
    }


def check_human_biological_sex(
    df: pd.DataFrame,
    gsm_meta: Dict[str, Any],
) -> Dict[str, Any]:
    """Cross-check XIST vs Y-chr gene expression against GEO GSM sex annotations."""
    orgs = " ".join(gsm_meta.get("organisms", {}).keys()).lower()
    if "homo sapiens" not in orgs:
        return {"applicable": False, "reason": "non_human"}

    # Canonicalize gene index
    gene_map: Dict[str, List[int]] = defaultdict(list)
    for idx_i, g in enumerate(df.index):
        if g is None or (isinstance(g, float) and math.isnan(g)):
            continue
        gu = str(g).strip().upper()
        if gu.startswith("ENSG"):
            gu = ENSEMBL_TO_SEX.get(gu.split(".")[0], gu.split(".")[0])
        if gu == "XIST" or gu in Y_MARKERS:
            gene_map[gu].append(idx_i)

    if "XIST" not in gene_map or len([m for m in Y_MARKERS if m in gene_map]) < 2:
        return {
            "applicable": False,
            "reason": f"missing_markers (found: {sorted(gene_map.keys())})",
        }

    # Build sex-annotated sample lookup from GSM metadata
    gsm_samples = gsm_meta.get("samples", {})
    annotated_by_key: Dict[str, Tuple[str, str]] = {}
    for gsm, s in gsm_samples.items():
        if s.get("sex"):
            annotated_by_key[gsm.lower()] = (s["sex"], f"{gsm}|{s['title']}")
            if s.get("title"):
                annotated_by_key[s["title"].strip().lower()] = (s["sex"], f"{gsm}|{s['title']}")

    if not annotated_by_key:
        return {"applicable": False, "reason": "no_geo_sex_annotations"}

    # Compute XIST and max/mean Y expression per column
    xist_vals = df.iloc[gene_map["XIST"]].max(axis=0)
    y_rows = [r for m in Y_MARKERS if m in gene_map for r in gene_map[m]]
    y_vals = df.iloc[y_rows].mean(axis=0)

    # Cohort adaptive thresholds: check if cohort spans both sexes or clearly high/low
    x_med_hi = max(float(np.percentile(xist_vals.dropna(), 75)) * 0.15, 2.0)
    y_med_hi = max(float(np.percentile(y_vals.dropna(), 75)) * 0.15, 2.0)

    matched = []
    mismatches = []
    for col in df.columns:
        cl = str(col).strip().lower()
        ann = annotated_by_key.get(cl)
        if ann is None:
            # Try substring match on GSM ID inside column name
            m_gsm = re.search(r"(gsm\d+)", cl)
            if m_gsm and m_gsm.group(1) in annotated_by_key:
                ann = annotated_by_key[m_gsm.group(1)]
        if ann is None:
            continue
        reported_sex, gsm_label = ann
        xv = float(xist_vals[col])
        yv = float(y_vals[col])
        if not (math.isfinite(xv) and math.isfinite(yv)):
            continue
        # High-confidence sex inference
        if xv >= x_med_hi and yv <= y_med_hi * 0.15:
            inferred = "Female"
        elif yv >= y_med_hi and xv <= x_med_hi * 0.15:
            inferred = "Male"
        else:
            inferred = "Ambiguous"
        rec = {
            "sample_col": str(col),
            "gsm_label": gsm_label,
            "reported_sex": reported_sex,
            "inferred_sex": inferred,
            "xist_expr": round(xv, 3),
            "y_mean_expr": round(yv, 3),
        }
        matched.append(rec)
        if inferred in ("Male", "Female") and inferred != reported_sex:
            mismatches.append(rec)

    return {
        "applicable": True,
        "markers_found": sorted(gene_map.keys()),
        "annotated_samples_matched": len(matched),
        "mismatches": mismatches,
        "mismatch_count": len(mismatches),
        "sample_preview": matched[:12],
    }


def main() -> None:
    t0 = time.time()
    catalog_path = META_DIR / "jieqing_geo_sra_catalog.json"
    if not catalog_path.exists():
        raise FileNotFoundError(f"Missing Stage 1 catalog: {catalog_path}")
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    accessions: Dict[str, Dict[str, Any]] = catalog["accessions"]

    # Select GSE accessions prioritized by deposition confidence
    gse_entries = [
        (acc, rec)
        for acc, rec in accessions.items()
        if rec["type"] == "GSE"
    ]
    # Put unlinked PMC-extracted DEPOSITED_LIKELY GSEs FIRST so we NEVER miss still-private/404 IDs
    # that NCBI elink omits, followed by elink-confirmed GSEs!
    role_order = {
        "DEPOSITED_LIKELY": 0,
        "DEPOSITED_CONFIRMED_ELINK": 1,
        "AMBIGUOUS": 2,
        "REANALYZED_LIKELY": 3,
    }
    # Sort: DEPOSITED_LIKELY from PMC first alongside elink (so we audit BOTH dead/private PMC IDs AND public elink IDs!)
    # Actually audit ALL DEPOSITED_CONFIRMED_ELINK and ALL DEPOSITED_LIKELY up to MAX_GEO_AUDIT!
    gse_entries.sort(
        key=lambda kv: (
            role_order.get(kv[1]["best_role"], 9),
            -int(kv[1]["linked_papers"][0].get("pub_year") or 0),
        )
    )
    print(f"[Wave-1] Total GSEs in catalog: {len(gse_entries)}. Auditing up to {MAX_GEO_AUDIT} via live GEO SOFT...", flush=True)

    gse_audit_results: Dict[str, Dict[str, Any]] = {}
    embargo_or_dead_flags: List[Dict[str, Any]] = []
    matrix_download_queue: List[Dict[str, Any]] = []

    ckpt_path = RES_DIR / "wave1_geo_metadata_audit.json"
    if ckpt_path.exists():
        print(f"[Wave-1] Loading cached 240-GSE live GEO SOFT checkpoint from {ckpt_path}...", flush=True)
        ck = json.loads(ckpt_path.read_text(encoding="utf-8"))
        gse_audit_results = ck.get("gse_audit_results", {})
        embargo_or_dead_flags = ck.get("embargo_or_dead_flags", [])
        for gse, soft in gse_audit_results.items():
            rec = accessions.get(gse)
            if not rec:
                continue
            pmid_matched = bool(soft.get("pmid_matched_on_geo"))
            if soft.get("exists") and not soft.get("is_private") and (pmid_matched or rec["best_role"] == "DEPOSITED_LIKELY"):
                cands = []
                for f_url in soft.get("supplementary_files", []):
                    ok, sc = is_candidate_matrix_url(f_url)
                    if ok:
                        cands.append((sc, ftp_to_https(f_url)))
                cands.sort(key=lambda x: -x[0])
                for sc, hurl in cands[:2]:
                    matrix_download_queue.append(
                        {
                            "gse": gse,
                            "score": sc + (5 if pmid_matched else 0),
                            "url": hurl,
                            "filename": urllib.parse.unquote(hurl.rstrip("/").split("/")[-1]),
                            "n_samples_geo": soft.get("n_samples", 0),
                            "pmid_matched": pmid_matched,
                            "title": soft.get("title", ""),
                            "papers": rec["linked_papers"][:2],
                        }
                    )
        audited_list = []
    else:
        audited_list = gse_entries[:MAX_GEO_AUDIT]
    for idx, (gse, rec) in enumerate(audited_list, 1):
        url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={gse}&targ=self&form=text&view=brief"
        try:
            r = http_get(url, timeout=30)
            soft = parse_soft_brief(r.text, gse)
        except Exception as exc:
            soft = {"accession": gse, "exists": False, "status": f"FETCH_ERROR: {exc}", "supplementary_files": []}

        # Determine earliest paper age among linked papers claiming deposition
        dep_papers = [
            p for p in rec["linked_papers"]
            if p["role"] in ("DEPOSITED_CONFIRMED_ELINK", "DEPOSITED_LIKELY")
        ]
        all_p = dep_papers if dep_papers else rec["linked_papers"]
        ages = [parse_paper_age_months(p.get("pub_date", ""), p.get("pub_year", "")) for p in all_p]
        valid_ages = [a for a in ages if a is not None]
        max_age_months = max(valid_ages) if valid_ages else None

        # Verify ownership: does Series_pubmed_id match any linked paper PMID, or elink confirmed?
        linked_pmids = {str(p["pmid"]) for p in rec["linked_papers"]}
        geo_pmids = set(soft.get("pubmed_ids", []))
        pmid_matched = bool(linked_pmids & geo_pmids) or rec["best_role"] == "DEPOSITED_CONFIRMED_ELINK"

        soft["best_role"] = rec["best_role"]
        soft["pmid_matched_on_geo"] = pmid_matched
        soft["max_paper_age_months"] = max_age_months
        soft["linked_papers"] = rec["linked_papers"][:3]
        gse_audit_results[gse] = soft

        # Flag L2: Non-existent / 404 OR Still Private > 6 months after publication
        if dep_papers and max_age_months is not None and max_age_months >= 6.0:
            if soft["status"] == "NOT_FOUND_404":
                embargo_or_dead_flags.append(
                    {
                        "severity": "L2_CANDIDATE",
                        "issue": "GEO_NOT_FOUND_404",
                        "accession": gse,
                        "paper_age_months": max_age_months,
                        "geo_status": soft["status"],
                        "raw_error": soft.get("raw_error", ""),
                        "papers": dep_papers[:2],
                    }
                )
            elif soft.get("is_private"):
                embargo_or_dead_flags.append(
                    {
                        "severity": "L2_CANDIDATE",
                        "issue": "GEO_STILL_PRIVATE_OVERDUE",
                        "accession": gse,
                        "paper_age_months": max_age_months,
                        "geo_status": soft["status"],
                        "private_until": soft.get("private_until", ""),
                        "raw_error": soft.get("raw_error", ""),
                        "papers": dep_papers[:2],
                    }
                )
        elif dep_papers and soft["status"] == "NOT_FOUND_404":
            embargo_or_dead_flags.append(
                {
                    "severity": "L2_CANDIDATE",
                    "issue": "GEO_NOT_FOUND_404_RECENT",
                    "accession": gse,
                    "paper_age_months": max_age_months,
                    "geo_status": soft["status"],
                    "papers": dep_papers[:2],
                }
            )

        # Queue candidate supplementary expression matrices from owned/deposited public GSEs
        if soft.get("exists") and not soft.get("is_private") and (pmid_matched or rec["best_role"] == "DEPOSITED_LIKELY"):
            cands = []
            for f_url in soft.get("supplementary_files", []):
                ok, sc = is_candidate_matrix_url(f_url)
                if ok:
                    cands.append((sc, ftp_to_https(f_url)))
            cands.sort(key=lambda x: -x[0])
            # Take up to 2 best matrix files per GSE (to maximize distinct GSE coverage!)
            for sc, hurl in cands[:2]:
                matrix_download_queue.append(
                    {
                        "gse": gse,
                        "score": sc + (5 if pmid_matched else 0),
                        "url": hurl,
                        "filename": urllib.parse.unquote(hurl.rstrip("/").split("/")[-1]),
                        "n_samples_geo": soft.get("n_samples", 0),
                        "pmid_matched": pmid_matched,
                        "title": soft.get("title", ""),
                        "papers": rec["linked_papers"][:2],
                    }
                )

        if idx % 25 == 0 or idx == len(audited_list):
            print(
                f"  -> Audited {idx}/{len(audited_list)} GSEs | dead/private flags: {len(embargo_or_dead_flags)} | matrix candidates queued: {len(matrix_download_queue)}",
                flush=True,
            )

    # Save GEO metadata checkpoint immediately so we never redo the 240 live GEO SOFT fetches!
    (RES_DIR / "wave1_geo_metadata_audit.json").write_text(
        json.dumps(
            {
                "summary": {
                    "gse_audited": len(gse_audit_results),
                    "gse_public": sum(1 for v in gse_audit_results.values() if v.get("exists") and not v.get("is_private")),
                    "gse_private": sum(1 for v in gse_audit_results.values() if v.get("is_private")),
                    "gse_not_found_404": sum(1 for v in gse_audit_results.values() if v.get("status") == "NOT_FOUND_404"),
                    "embargo_or_dead_flags_count": len(embargo_or_dead_flags),
                },
                "embargo_or_dead_flags": embargo_or_dead_flags,
                "gse_audit_results": gse_audit_results,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    # Sort matrix download queue: prioritize verified PMID-matched + .xlsx + expression matrices, diversifying GSEs
    matrix_download_queue.sort(key=lambda x: (-x["score"], x["gse"]))
    # Interleave: first 1 file per unique GSE, then second files
    seen_gse: Set[str] = set()
    round1, round2 = [], []
    for item in matrix_download_queue:
        if item["gse"] not in seen_gse:
            seen_gse.add(item["gse"])
            round1.append(item)
        else:
            round2.append(item)
    ordered_queue = round1 + round2

    print(
        f"\n[Wave-1] Downloading & auditing up to {TARGET_MATRICES} GEO supplementary matrices "
        f"(from {len(ordered_queue)} queued across {len(seen_gse)} GSEs)...",
        flush=True,
    )

    matrix_audits: List[Dict[str, Any]] = []
    gsm_cache: Dict[str, Dict[str, Any]] = {}
    downloaded_count = 0

    for item in ordered_queue:
        if downloaded_count >= TARGET_MATRICES:
            break
        gse = item["gse"]
        url = item["url"]
        fname = item["filename"]
        # Clean safe local filename
        safe_name = re.sub(r"[^A-Za-z0-9._\-]", "_", f"{gse}__{fname}")
        dest = MAT_DIR / safe_name

        # Check size via HEAD before downloading
        try:
            hr = requests.head(url, headers=HEADERS, timeout=20, allow_redirects=True)
            clen = int(hr.headers.get("Content-Length", "0") or "0")
            if clen > MAX_FILE_BYTES:
                print(f"  [SKIP >50MB] {gse} {fname} ({clen/1e6:.1f} MB)", flush=True)
                continue
            if 0 < clen < MIN_FILE_BYTES:
                continue
        except Exception:
            pass

        # Download file (streaming with 50 MB hard abort)
        if not dest.exists():
            try:
                r = http_get(url, timeout=60, stream=True)
                if r.status_code != 200:
                    continue
                nbytes = 0
                too_big = False
                with open(dest, "wb") as fh:
                    for chunk in r.iter_content(chunk_size=131072):
                        if not chunk:
                            continue
                        nbytes += len(chunk)
                        if nbytes > MAX_FILE_BYTES:
                            too_big = True
                            break
                        fh.write(chunk)
                if too_big or nbytes < MIN_FILE_BYTES:
                    dest.unlink(missing_ok=True)
                    continue
            except Exception as exc:
                dest.unlink(missing_ok=True)
                print(f"  [DL ERR] {gse} {fname}: {exc}", flush=True)
                continue

        # Fetch GSM metadata once per GSE (skip huge >80-sample single-cell GSM SOFT pages to avoid hanging!)
        if gse not in gsm_cache:
            if item.get("n_samples_geo", 0) > 80:
                gsm_cache[gse] = {
                    "n_gsm": item.get("n_samples_geo", 0),
                    "organisms": {o: 1 for o in gse_audit_results.get(gse, {}).get("organisms", [])},
                    "data_processing": ["skipped_large_gsm_soft_gt80"],
                    "samples": {},
                }
            else:
                try:
                    gsm_cache[gse] = fetch_gse_gsm_metadata(gse)
                except Exception:
                    gsm_cache[gse] = {"n_gsm": 0, "organisms": {}, "data_processing": [], "samples": {}}

        gsm_meta = gsm_cache[gse]

        # Test A: Excel formulas/RNG (always run on .xlsx even if tabular parsing fails!)
        xlsx_audit = audit_xlsx_formulas(dest) if dest.name.lower().endswith(".xlsx") else None

        # Load matrix & run Tests B, C, D, E
        df, load_meta = load_matrix_robust(dest)
        if df is None:
            # Still record xlsx formula audit if it was an .xlsx
            if xlsx_audit and xlsx_audit["total_formula_cells"] > 0:
                matrix_audits.append(
                    {
                        "gse": gse,
                        "filename": fname,
                        "local_path": str(dest),
                        "url": url,
                        "papers": item["papers"],
                        "load_meta": load_meta,
                        "xlsx_audit": xlsx_audit,
                    }
                )
            else:
                # Keep downloaded only if parsed, else remove junk non-matrix file
                dest.unlink(missing_ok=True)
            continue

        try:
            scale_info = classify_matrix_scale(df, fname, gsm_meta.get("data_processing", []))
            date_genes = check_excel_date_genes(df.index)
            pair_res = check_pairwise_duplication_and_jitter(df, scale_info)
            sex_res = check_human_biological_sex(df, gsm_meta)
        except Exception as exc:
            print(f"  [AUDIT ERR] {gse} {fname}: {exc}", flush=True)
            continue

        downloaded_count += 1

        # Raw count non-integer anomaly flag (excluding RSEM/Salmon/Kallisto expected counts!)
        raw_count_non_int_flag = (
            scale_info.get("claims_raw_count_filename", False)
            and not scale_info.get("geo_mentions_est_count_tool", False)
            and scale_info.get("frac_integer_nonzero", 1.0) < 0.98
        )

        # Summarize any red flags for immediate console visibility
        flags: List[str] = []
        if xlsx_audit and xlsx_audit["rng_formulas"]:
            flags.append(f"L1_XLSX_RNG({len(xlsx_audit['rng_formulas'])})")
        if xlsx_audit and xlsx_audit["arithmetic_offset_formulas"]:
            flags.append(f"L1_XLSX_OFFSET({len(xlsx_audit['arithmetic_offset_formulas'])})")
        if pair_res["exact_duplicate_count"] > 0:
            flags.append(f"EXACT_DUP_COLS({pair_res['exact_duplicate_count']})")
        if pair_res["linear_offset_count"] > 0:
            flags.append(f"LINEAR_OFFSET_COLS({pair_res['linear_offset_count']})")
        if pair_res["near_duplicate_count"] > 0:
            flags.append(f"NEAR_DUP_COLS({pair_res['near_duplicate_count']})")
        if pair_res["jitter_candidate_count"] > 0:
            flags.append(f"UNIFORM_JITTER({pair_res['jitter_candidate_count']})")
        if raw_count_non_int_flag:
            flags.append(f"RAW_COUNT_NON_INT({scale_info['frac_integer_nonzero']})")
        if date_genes["corrupted_count"] > 0:
            flags.append(f"EXCEL_DATE_GENES({date_genes['corrupted_count']})")
        if sex_res.get("mismatch_count", 0) > 0:
            flags.append(f"SEX_MISMATCH({sex_res['mismatch_count']})")

        rec_out = {
            "gse": gse,
            "filename": fname,
            "local_path": str(dest),
            "url": url,
            "pmid_matched": item["pmid_matched"],
            "geo_title": item["title"],
            "geo_n_samples": gsm_meta.get("n_gsm", item["n_samples_geo"]),
            "geo_organisms": gsm_meta.get("organisms", {}),
            "geo_data_processing": gsm_meta.get("data_processing", []),
            "papers": item["papers"],
            "load_meta": load_meta,
            "scale_info": scale_info,
            "xlsx_audit": xlsx_audit,
            "excel_date_genes": date_genes,
            "raw_count_non_int_flag": raw_count_non_int_flag,
            "pairwise_audit": pair_res,
            "sex_audit": sex_res,
            "flags": flags,
        }
        matrix_audits.append(rec_out)
        print(
            f"  [{downloaded_count:02d}/{TARGET_MATRICES}] {gse} | {fname[:45]} | "
            f"{df.shape[0]}g x {df.shape[1]}s | {scale_info['scale']} | flags={flags}",
            flush=True,
        )

    # Save Wave-1 comprehensive results
    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "gse_audited": len(gse_audit_results),
        "gse_public": sum(1 for v in gse_audit_results.values() if v.get("exists") and not v.get("is_private")),
        "gse_private": sum(1 for v in gse_audit_results.values() if v.get("is_private")),
        "gse_not_found_404": sum(1 for v in gse_audit_results.values() if v.get("status") == "NOT_FOUND_404"),
        "embargo_or_dead_flags_count": len(embargo_or_dead_flags),
        "matrices_downloaded_and_audited": downloaded_count,
        "unique_gses_with_audited_matrices": len({m["gse"] for m in matrix_audits}),
        "matrices_with_any_flag": sum(1 for m in matrix_audits if m.get("flags")),
        "flag_breakdown": dict(
            Counter(f.split("(")[0] for m in matrix_audits for f in m.get("flags", []))
        ),
    }

    (RES_DIR / "wave1_geo_metadata_audit.json").write_text(
        json.dumps(
            {
                "summary": summary,
                "embargo_or_dead_flags": embargo_or_dead_flags,
                "gse_audit_results": gse_audit_results,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    (RES_DIR / "wave1_matrix_forensics.json").write_text(
        json.dumps(
            {
                "summary": summary,
                "matrix_audits": matrix_audits,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print("\n=== WAVE-1 SUMMARY ===", flush=True)
    print(json.dumps(summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

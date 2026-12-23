#!/usr/bin/env python3
"""Phase B: Deep GEO Expression Matrix Forensics across Clusters C1-C7 + SD-L2-01 (R2).

Downloads all public GEO supplementary expression matrices (<= 50 MB/file) discovered in
Phase A and runs five complementary forensic detectors:
  1. matrix_forensics.py core: exact duplicates, constant-offset (`y = x + c`),
     linear-transformed (`y = a*x + b`), near-identical (`r > 0.9995`), raw-count
     non-integer / negative checks.
  2. Human biological sex inference (`XIST` vs Y-chr markers) cross-checked against
     GEO GSM sample clinical metadata (`sex`/`gender` characteristics).
  3. Copy + Uniform-Random-Jitter detector (`log2(S2/S1)` & `S2-S1` excess kurtosis < -0.85
     with uniform box-ratio IQR/(P99-P01) >= 0.42 on expressed genes).
  4. Poisson / Negative-Binomial Shot-Noise Physics Violation detector on integer count pairs
     (library-size-normalized `(X - Y)^2 / (X + Y)` median < 0.15 across high-count genes).
  5. Excel `.xlsx` formula leak (`=RAND()`, `=RANDBETWEEN()`, offset formulas) & hidden sheet scan.
"""

from __future__ import annotations

import gzip
import io
import json
import math
import re
import sys
import tarfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
from scipy import stats
import requests

OMICS_R2 = Path("/home/auditor/10T3/paper_audit/omics_r2")
OUT_DIR = Path("/home/auditor/10T3/paper_audit/sweep_omics_clusters_C1_C7")
MAT_DIR = OUT_DIR / "matrices"

if str(OMICS_R2) not in sys.path:
    sys.path.insert(0, str(OMICS_R2))
import matrix_forensics  # type: ignore

USER_AGENT = "PaperIntegrityAudit-Wave2MatrixForensics/1.0"
MAX_FILE_BYTES = 50 * 1024 * 1024  # 50 MB hard cap

SKIP_EXT_RE = re.compile(
    r"\.(bw|bigwig|bed|narrowpeak|broadpeak|wig|bedgraph|h5|h5ad|mtx|loom|rds|rdata|rda|"
    r"pdf|png|jpg|jpeg|bam|bai|vcf|bcf|fastq|fq|cel|idat|gpr|pair|maf|seg|gtf|gff|gff3|"
    r"fa|fasta|fna|zip|rar|7z)(\.gz)?$",
    re.I,
)
MATRIX_EXT_RE = re.compile(r"\.(txt|tsv|csv|tab|counts|fpkm|tpm|rpkm|cpm|expr|matrix|xlsx)(\.gz)?$", re.I)

NON_SAMPLE_COL_RE = re.compile(
    r"^(gene|gene_?id|gene_?name|gene_?symbol|symbol|ensembl|ensembl_?id|transcript|probe|id|"
    r"chr|chrom|chromosome|start|end|strand|length|gene_?length|width|biotype|gene_?type|"
    r"description|desc|entrez|entrez_?id|log2?fc|log2foldchange|foldchange|fc|pvalue|p_?val|"
    r"padj|fdr|qvalue|basemean|stat|lfcse|aveexpr|t|b|mean|median|sd|std|sum|total)$",
    re.I,
)


def _ftp_to_https(url: str) -> str:
    if url.startswith("ftp://ftp.ncbi.nlm.nih.gov/"):
        return "https://ftp.ncbi.nlm.nih.gov/" + url[len("ftp://ftp.ncbi.nlm.nih.gov/"):]
    return url


def _infer_matrix_type(filename: str) -> str:
    fn = filename.lower()
    if any(k in fn for k in ("tpm",)):
        return "tpm"
    if any(k in fn for k in ("fpkm", "rpkm")):
        return "fpkm"
    if any(k in fn for k in ("cpm", "norm", "log2", "log_", "vst", "rlog", "deseq", "edgeR".lower(), "rsem", "expected")):
        return "log_normalized"
    if any(k in fn for k in ("raw_count", "rawcount", "read_count", "readcount", "counts", "count_matrix", "count.")):
        return "raw_counts"
    return "auto"


def download_if_within_limit(session: requests.Session, url: str, dest: Path) -> Tuple[bool, str, int]:
    """Download URL to dest if <= 50 MB; returns (ok, reason, size_bytes)."""
    https_url = _ftp_to_https(url)
    if dest.exists() and dest.stat().st_size > 0:
        return True, "cached", dest.stat().st_size
    try:
        h = session.head(https_url, timeout=20, allow_redirects=True)
        cl = h.headers.get("Content-Length")
        if cl and cl.isdigit() and int(cl) > MAX_FILE_BYTES:
            return False, f"exceeds_50MB ({int(cl)/(1024*1024):.1f} MB)", int(cl)
    except Exception:
        pass
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(dest.suffix + ".part")
        total = 0
        with session.get(https_url, stream=True, timeout=45) as r:
            if not r.ok:
                return False, f"HTTP_{r.status_code}", 0
            with tmp.open("wb") as fh:
                for chunk in r.iter_content(chunk_size=131072):
                    if not chunk:
                        continue
                    total += len(chunk)
                    if total > MAX_FILE_BYTES:
                        fh.close()
                        tmp.unlink(missing_ok=True)
                        return False, f"stream_exceeded_50MB", total
                    fh.write(chunk)
        tmp.rename(dest)
        return True, "downloaded", total
    except Exception as exc:
        return False, f"download_err:{str(exc)[:100]}", 0


def parse_matrix_file(path: Path) -> Tuple[Optional[pd.DataFrame], str, Dict[str, Any]]:
    """Load CSV/TSV/TXT(.gz) or XLSX into a clean numeric gene x sample DataFrame."""
    excel_audit: Dict[str, Any] = {}
    name_l = path.name.lower()

    if name_l.endswith(".xlsx"):
        try:
            import openpyxl
            wb_f = openpyxl.load_workbook(path, data_only=False, read_only=False)
            hidden_sheets = [ws.title for ws in wb_f.worksheets if ws.sheet_state != "visible"]
            suspicious_formulas: List[Dict[str, Any]] = []
            for ws in wb_f.worksheets:
                for row in ws.iter_rows(values_only=False):
                    for cell in row:
                        v = cell.value
                        if isinstance(v, str) and v.startswith("="):
                            if re.search(r"\b(RAND|RANDBETWEEN|NORMINV)\s*\(", v, re.I) or re.search(
                                r"^\s*=[A-Z]{1,3}\d+\s*[\+\-\*\/]\s*\d", v, re.I
                            ):
                                if len(suspicious_formulas) < 30:
                                    suspicious_formulas.append(
                                        {"sheet": ws.title, "cell": cell.coordinate, "formula": v[:120]}
                                    )
            excel_audit = {
                "sheet_count": len(wb_f.sheetnames),
                "hidden_sheets": hidden_sheets,
                "suspicious_formulas_count": len(suspicious_formulas),
                "suspicious_formulas_sample": suspicious_formulas[:10],
            }
            wb_f.close()
        except Exception as exc:
            excel_audit = {"excel_inspect_error": str(exc)[:120]}

        try:
            df = pd.read_excel(path, index_col=0)
        except Exception as exc:
            return None, f"xlsx_read_err:{exc}", excel_audit
    else:
        try:
            opener = gzip.open if name_l.endswith(".gz") else open
            with opener(path, "rt", encoding="utf-8", errors="replace") as fh:
                head_lines = []
                for _ in range(15):
                    ln = fh.readline()
                    if not ln:
                        break
                    head_lines.append(ln)
            # Skip comment header lines starting with '#' or '!'
            skiprows = 0
            for ln in head_lines:
                if ln.startswith("!") or ln.startswith("#"):
                    skiprows += 1
                else:
                    break
            sample_ln = head_lines[skiprows] if skiprows < len(head_lines) else (head_lines[0] if head_lines else "")
            if "\t" in sample_ln:
                sep = "\t"
            elif "," in sample_ln:
                sep = ","
            else:
                sep = r"\s+"
            df = pd.read_csv(path, sep=sep, index_col=0, skiprows=skiprows, low_memory=False)
        except Exception as exc:
            return None, f"csv_read_err:{str(exc)[:120]}", excel_audit

    if df.shape[0] < 50 or df.shape[1] < 2:
        return None, f"too_small_shape_{df.shape}", excel_audit

    # Keep only numeric sample columns and filter out annotation/stat/coordinate columns
    keep_cols = []
    for c in df.columns:
        c_str = str(c).strip()
        if NON_SAMPLE_COL_RE.match(c_str):
            continue
        ser = pd.to_numeric(df[c], errors="coerce")
        if ser.notna().mean() >= 0.70:
            df[c] = ser
            keep_cols.append(c)

    if len(keep_cols) < 2:
        return None, f"insufficient_numeric_sample_cols ({len(keep_cols)})", excel_audit

    # Cap pathological giant single-cell barcode matrices (> 400 cols) to top 200 highest-sum cells/samples for speed
    note = "ok"
    if len(keep_cols) > 400:
        # Check if scRNA cell-barcode matrix (sparse cell barcodes) -> skip bulk-column pairwise or note
        return None, f"skipped_high_dim_scrna_barcodes ({len(keep_cols)} cols)", excel_audit

    sub = df[keep_cols].copy()
    sub.index = sub.index.astype(str).str.strip()
    sub.columns = [str(c).strip() for c in sub.columns]
    # Also promote a gene_symbol column to index if index is pure integer 0..N-1
    if all(x.isdigit() for x in list(sub.index[:20])):
        for c in df.columns:
            if re.search(r"symbol|gene_?name|gene_?id|ensembl", str(c), re.I):
                sub.index = df[c].astype(str).str.strip()
                break
    return sub, note, excel_audit


def extract_clinical_sex_from_gsm(gsm_samples: Dict[str, Dict[str, Any]], matrix_cols: List[str]) -> Dict[str, str]:
    """Map GEO GSM characteristics (`sex: male/female`, `gender: ...`) to expression matrix column names."""
    sex_map: Dict[str, str] = {}
    if not gsm_samples:
        return sex_map

    # Build lookup of gsm_id & normalized title -> sex
    key_to_sex: Dict[str, str] = {}
    for gsm_id, info in gsm_samples.items():
        sex_val = None
        for ch in info.get("characteristics", []):
            m = re.match(r"^(?:sex|gender)\s*[:=]\s*(.+)$", ch.strip(), re.I)
            if m:
                std = matrix_forensics._normalize_sex_label(m.group(1))
                if std:
                    sex_val = std
                    break
        if sex_val:
            key_to_sex[gsm_id.lower()] = sex_val
            t = (info.get("title") or "").strip().lower()
            if t:
                key_to_sex[t] = sex_val
                key_to_sex[re.sub(r"[^a-z0-9]+", "_", t).strip("_")] = sex_val

    for col in matrix_cols:
        cl = col.lower()
        cn = re.sub(r"[^a-z0-9]+", "_", cl).strip("_")
        if cl in key_to_sex:
            sex_map[col] = key_to_sex[cl]
        elif cn in key_to_sex:
            sex_map[col] = key_to_sex[cn]
        else:
            # Check if a GSM ID is embedded in column name
            m_gsm = re.search(r"(gsm\d+)", cl)
            if m_gsm and m_gsm.group(1) in key_to_sex:
                sex_map[col] = key_to_sex[m_gsm.group(1)]
    return sex_map


def detect_copy_jitter_and_shot_noise(
    df: pd.DataFrame,
    is_integer_counts: bool,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Detect (a) Copy + Uniform-Random-Jitter (`kurtosis < -0.85`) and (b) Sub-Poisson Shot-Noise Violations."""
    cols = list(df.columns)
    mat = df.to_numpy(dtype=np.float64, copy=False)
    n_cols = len(cols)

    pos_all = mat[np.isfinite(mat) & (mat > 0)]
    p99 = float(np.percentile(pos_all, 99)) if pos_all.size > 0 else 0.0
    is_linear = p99 > 30.0

    jitter_hits: List[Dict[str, Any]] = []
    physics_hits: List[Dict[str, Any]] = []

    for i in range(n_cols):
        x_raw = mat[:, i]
        for j in range(i + 1, n_cols):
            y_raw = mat[:, j]
            valid = np.isfinite(x_raw) & np.isfinite(y_raw)
            if int(valid.sum()) < 200:
                continue
            x, y = x_raw[valid], y_raw[valid]
            if np.std(x) < 1e-12 or np.std(y) < 1e-12:
                continue
            max_diff = float(np.max(np.abs(y - x)))
            if max_diff <= 1e-9:
                continue  # already caught by exact duplicate detector

            r_full = float(np.corrcoef(x, y)[0, 1])
            if r_full < 0.96:
                continue

            # 1) Copy + Uniform-Random-Jitter check on expressed genes
            if is_linear:
                mask = (x >= 10.0) & (y >= 10.0)
                if int(mask.sum()) >= 200:
                    ratios = np.log2(y[mask] / x[mask])
                    std_r = float(np.std(ratios))
                    if 1e-5 < std_r < 0.6:
                        kurt = float(stats.kurtosis(ratios, fisher=True))
                        p01, p25, p75, p99_r = np.percentile(ratios, [1, 25, 75, 99])
                        span = float(p99_r - p01)
                        iqr_ratio = float((p75 - p25) / span) if span > 1e-9 else 0.0
                        if kurt < -0.85 and iqr_ratio >= 0.42:
                            jitter_hits.append(
                                {
                                    "sample_a": cols[i],
                                    "sample_b": cols[j],
                                    "scale": "linear_log2_ratio",
                                    "n_expressed_genes": int(mask.sum()),
                                    "pearson_r": round(r_full, 6),
                                    "excess_kurtosis": round(kurt, 4),
                                    "iqr_to_p99_p01_ratio": round(iqr_ratio, 4),
                                    "ratio_std": round(std_r, 5),
                                    "ratio_p01_p99": [round(float(p01), 4), round(float(p99_r), 4)],
                                }
                            )
            else:
                mask = (x >= 1.5) & (y >= 1.5)
                if int(mask.sum()) >= 200:
                    diffs = y[mask] - x[mask]
                    std_d = float(np.std(diffs))
                    if 1e-5 < std_d < 0.8:
                        kurt = float(stats.kurtosis(diffs, fisher=True))
                        p01, p25, p75, p99_d = np.percentile(diffs, [1, 25, 75, 99])
                        span = float(p99_d - p01)
                        iqr_ratio = float((p75 - p25) / span) if span > 1e-9 else 0.0
                        if kurt < -0.85 and iqr_ratio >= 0.42:
                            jitter_hits.append(
                                {
                                    "sample_a": cols[i],
                                    "sample_b": cols[j],
                                    "scale": "log_diff",
                                    "n_expressed_genes": int(mask.sum()),
                                    "pearson_r": round(r_full, 6),
                                    "excess_kurtosis": round(kurt, 4),
                                    "iqr_to_p99_p01_ratio": round(iqr_ratio, 4),
                                    "diff_std": round(std_d, 5),
                                    "diff_p01_p99": [round(float(p01), 4), round(float(p99_d), 4)],
                                }
                            )

            # 2) Sub-Poisson Shot-Noise Physics Violation (for integer raw count matrices)
            if is_integer_counts and r_full >= 0.99:
                sum_x, sum_y = float(np.sum(np.clip(x, 0, None))), float(np.sum(np.clip(y, 0, None)))
                if sum_x > 1e4 and sum_y > 1e4:
                    scale_f = sum_x / sum_y
                    y_s = y * scale_f
                    m_hi = (x >= 50.0) & (y_s >= 50.0) & (x <= 10000.0)
                    if int(m_hi.sum()) >= 200:
                        # Under independent Poisson shot noise, E[(X - Y_s)^2 / (X + Y_s)] >= 1.0 (chi^2_1 median ~0.455)
                        # Real RNA-seq replicates have overdispersion -> median typically 1.5 - 50!
                        # Median < 0.12 means variance is 4x+ BELOW theoretical quantum Poisson shot noise!
                        z2 = ((x[m_hi] - y_s[m_hi]) ** 2) / (x[m_hi] + y_s[m_hi])
                        med_z2 = float(np.median(z2))
                        mean_z2 = float(np.mean(z2))
                        if med_z2 < 0.12:
                            physics_hits.append(
                                {
                                    "sample_a": cols[i],
                                    "sample_b": cols[j],
                                    "n_high_count_genes": int(m_hi.sum()),
                                    "pearson_r": round(r_full, 6),
                                    "median_poisson_dispersion_ratio": round(med_z2, 5),
                                    "mean_poisson_dispersion_ratio": round(mean_z2, 5),
                                    "library_scale_factor": round(scale_f, 4),
                                }
                            )

    return jitter_hits, physics_hits


def merge_per_sample_tar_files(tar_path: Path, ext_dir: Path, max_members: int = 150) -> Tuple[Optional[pd.DataFrame], str]:
    """If a GEO _RAW.tar holds per-sample GSM count/FPKM/TPM tables (1 numeric col each), merge them into gene x sample."""
    ext_dir.mkdir(parents=True, exist_ok=True)
    series_dict: Dict[str, pd.Series] = {}
    sample_names_used: set[str] = set()
    first_ext_name = ""

    with tarfile.open(tar_path, "r:*") as tf:
        members = [
            m for m in tf.getmembers()
            if m.isfile() and 200 <= m.size <= MAX_FILE_BYTES
            and MATRIX_EXT_RE.search(Path(m.name).name)
            and not SKIP_EXT_RE.search(Path(m.name).name)
        ]
        if len(members) < 2:
            return None, "tar_lt2_matrix_members"
        # Skip if members are huge scRNA matrices (> 5 MB each for > 20 members)
        for mem in members[:max_members]:
            bn = Path(mem.name).name
            if not first_ext_name:
                first_ext_name = bn
            out_m = ext_dir / bn
            if not out_m.exists():
                f_in = tf.extractfile(mem)
                if f_in:
                    out_m.write_bytes(f_in.read())
            try:
                opener = gzip.open if bn.lower().endswith(".gz") else open
                with opener(out_m, "rt", encoding="utf-8", errors="replace") as fh:
                    sample_lines = [fh.readline() for _ in range(8)]
                skip = 0
                for ln in sample_lines:
                    if ln.startswith("#") or ln.startswith("!"):
                        skip += 1
                    else:
                        break
                s_ln = sample_lines[skip] if skip < len(sample_lines) else (sample_lines[0] if sample_lines else "")
                sep = "\t" if "\t" in s_ln else ("," if "," in s_ln else r"\s+")
                df1 = pd.read_csv(out_m, sep=sep, skiprows=skip, low_memory=False)
                if df1.shape[0] < 100 or df1.shape[1] < 2 or df1.shape[1] > 15:
                    continue
                # Find gene index column (first string-like col) and expression value column (last numeric non-meta col)
                gene_col = df1.columns[0]
                val_col = None
                for c in reversed(list(df1.columns[1:])):
                    if NON_SAMPLE_COL_RE.match(str(c).strip()):
                        continue
                    ser = pd.to_numeric(df1[c], errors="coerce")
                    if ser.notna().mean() >= 0.80:
                        val_col = c
                        df1[c] = ser
                        break
                if val_col is None:
                    # Fallback for headerless 2-column htseq-count files (gene\tcount)
                    df1_nh = pd.read_csv(out_m, sep=sep, header=None, skiprows=skip, low_memory=False)
                    if df1_nh.shape[1] >= 2:
                        ser = pd.to_numeric(df1_nh.iloc[:, -1], errors="coerce")
                        if ser.notna().mean() >= 0.85:
                            genes = df1_nh.iloc[:, 0].astype(str).str.strip()
                            s_obj = pd.Series(ser.to_numpy(), index=genes)
                            s_obj = s_obj[~s_obj.index.str.startswith("__")]
                            s_obj = s_obj[~s_obj.index.duplicated(keep="first")]
                            col_label = re.sub(r"\.(txt|tsv|csv|counts|fpkm|tpm)(\.gz)?$", "", bn, flags=re.I)
                            if col_label not in sample_names_used:
                                sample_names_used.add(col_label)
                                series_dict[col_label] = s_obj
                    continue

                genes = df1[gene_col].astype(str).str.strip()
                s_obj = pd.Series(df1[val_col].to_numpy(), index=genes)
                s_obj = s_obj[~s_obj.index.str.startswith("__")]
                s_obj = s_obj[~s_obj.index.duplicated(keep="first")]
                col_label = re.sub(r"\.(txt|tsv|csv|counts|fpkm|tpm)(\.gz)?$", "", bn, flags=re.I)
                if col_label not in sample_names_used:
                    sample_names_used.add(col_label)
                    series_dict[col_label] = s_obj
            except Exception:
                continue

    if len(series_dict) < 2:
        return None, f"tar_merged_lt2 ({len(series_dict)})"
    merged = pd.DataFrame(series_dict)
    merged.index = merged.index.astype(str).str.strip()
    return merged, f"merged_{len(series_dict)}_gsm_files ({first_ext_name})"


def main() -> int:
    phase_a_path = OUT_DIR / "phaseA_cluster_discovery.json"
    phase_a = json.loads(phase_a_path.read_text(encoding="utf-8"))
    geo_meta = phase_a.get("geo_metadata", {})

    MAT_DIR.mkdir(parents=True, exist_ok=True)
    audited_files: List[Dict[str, Any]] = []
    skipped_files: List[Dict[str, Any]] = []
    all_findings: List[Dict[str, Any]] = []

    # Build download job list (supp files + series_matrix fallback for array/expression GSEs)
    dl_jobs: List[Tuple[str, Dict[str, Any], str, Path]] = []
    for gse, meta in sorted(geo_meta.items()):
        if meta.get("status") != "public":
            continue
        clusters = meta.get("clusters", [])
        supp_urls = list(meta.get("supplementary_files", []))
        # Also include GEO series_matrix.txt.gz for microarray or multi-sample expression series (tiny & clean!)
        if any("array" in t.lower() for t in meta.get("series_types", [])):
            prefix = gse[:-3] + "nnn" if len(gse) > 6 else "GSEnnn"
            sm_url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{prefix}/{gse}/matrix/{gse}_series_matrix.txt.gz"
            supp_urls.append(sm_url)

        for url in supp_urls:
            fname = url.rstrip("/").split("/")[-1]
            if SKIP_EXT_RE.search(fname):
                skipped_files.append({"gse": gse, "clusters": clusters, "file": fname, "reason": "non_matrix_extension"})
                continue
            if not (MATRIX_EXT_RE.search(fname) or fname.lower().endswith(".tar")):
                skipped_files.append({"gse": gse, "clusters": clusters, "file": fname, "reason": "unrecognized_ext"})
                continue
            dl_jobs.append((gse, meta, url, MAT_DIR / gse / fname))

    print(f"[Phase B] Downloading {len(dl_jobs)} GEO matrix/tar files (<= 50 MB each, 4 workers) across {len(geo_meta)} GSEs ...")

    def _dl_worker(job: Tuple[str, Dict[str, Any], str, Path]):
        gse, meta, url, dest = job
        sess = requests.Session()
        sess.headers.update({"User-Agent": USER_AGENT})
        ok, reason, fbytes = download_if_within_limit(sess, url, dest)
        return gse, meta, url, dest, ok, reason, fbytes

    downloaded_items: List[Tuple[str, Dict[str, Any], Path]] = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = [pool.submit(_dl_worker, j) for j in dl_jobs]
        for idx, fut in enumerate(as_completed(futs), start=1):
            gse, meta, url, dest, ok, reason, fbytes = fut.result()
            if ok:
                downloaded_items.append((gse, meta, dest))
                print(f"  [DL {idx}/{len(dl_jobs)}] OK {gse}/{dest.name} ({reason}, {fbytes/(1024*1024):.2f} MB)")
            else:
                skipped_files.append({"gse": gse, "clusters": meta.get("clusters", []), "file": dest.name, "reason": reason, "bytes": fbytes})
                print(f"  [DL {idx}/{len(dl_jobs)}] SKIP {gse}/{dest.name} ({reason})")

    downloaded_items.sort(key=lambda x: (x[0], x[2].name))
    print(f"\n[Phase B] Auditing {len(downloaded_items)} downloaded files (incl. per-sample _RAW.tar merging) ...")

    for gse, meta, dest in downloaded_items:
        clusters = meta.get("clusters", [])
        fname = dest.name
        parsed_matrices: List[Tuple[str, pd.DataFrame, Dict[str, Any], int]] = []

        if fname.lower().endswith(".tar"):
            ext_dir = MAT_DIR / gse / "tar_extracted"
            # First try merging per-sample GSM expression files inside _RAW.tar!
            merged_df, m_status = merge_per_sample_tar_files(dest, ext_dir, max_members=150)
            if merged_df is not None:
                parsed_matrices.append((f"{fname}::{m_status}", merged_df, {}, dest.stat().st_size))
            else:
                # Fallback: check if tar contains any standalone multi-column matrix file
                try:
                    with tarfile.open(dest, "r:*") as tf:
                        for mem in tf.getmembers()[:20]:
                            if not mem.isfile() or mem.size > MAX_FILE_BYTES or mem.size < 200:
                                continue
                            bn = Path(mem.name).name
                            if MATRIX_EXT_RE.search(bn) and not SKIP_EXT_RE.search(bn):
                                out_m = ext_dir / bn
                                if not out_m.exists():
                                    f_in = tf.extractfile(mem)
                                    if f_in:
                                        out_m.write_bytes(f_in.read())
                                df_m, st_m, ex_m = parse_matrix_file(out_m)
                                if df_m is not None:
                                    parsed_matrices.append((bn, df_m, ex_m, out_m.stat().st_size))
                                    if len(parsed_matrices) >= 3:
                                        break
                except Exception as exc:
                    skipped_files.append({"gse": gse, "clusters": clusters, "file": fname, "reason": f"tar_err:{exc}"})
                    continue
                if not parsed_matrices:
                    skipped_files.append({"gse": gse, "clusters": clusters, "file": fname, "reason": m_status})
                    continue
        else:
            df_m, st_m, ex_m = parse_matrix_file(dest)
            if df_m is None:
                skipped_files.append({"gse": gse, "clusters": clusters, "file": fname, "reason": st_m})
                continue
            parsed_matrices.append((fname, df_m, ex_m, dest.stat().st_size))

        for mlabel, df, excel_audit, fbytes in parsed_matrices:
            mtype = _infer_matrix_type(mlabel)
            clin_sex = extract_clinical_sex_from_gsm(meta.get("gsm_samples", {}), list(df.columns))
            base_res = matrix_forensics.audit_expression_matrix(
                df=df,
                matrix_type=mtype,
                clinical_sex_map=clin_sex or None,
                pearson_threshold=0.9995,
            )

            raw_ci = base_res.get("raw_count_integrity", {})
            vals_np = df.to_numpy(dtype=np.float64, copy=False)
            finite_np = vals_np[np.isfinite(vals_np)]
            max_v = float(np.max(finite_np)) if finite_np.size > 0 else 0.0
            is_int_counts = (
                raw_ci.get("non_integer_ratio", 1.0) < 0.005
                and raw_ci.get("negative_cell_count", 1) == 0
                and max_v >= 100.0
            )
            jitter_hits, physics_hits = detect_copy_jitter_and_shot_noise(df, is_integer_counts=is_int_counts)

            file_findings = list(base_res.get("findings", []))
            for jh in jitter_hits:
                file_findings.append(
                    {
                        "finding_id": f"MAT-JITTER-{gse}",
                        "module": "matrix_forensics_wave2",
                        "severity": "L1",
                        "code": "COPY_PLUS_UNIFORM_JITTER",
                        "title_zh": f"{gse} ({mlabel}) 样本列 {jh['sample_a']} 与 {jh['sample_b']} 检出“复制+均匀随机抖动”特征（kurtosis={jh['excess_kurtosis']}）",
                        "detail_zh": (
                            f"两样本在 {jh['n_expressed_genes']} 个表达基因上的对数比/差值呈现平顶箱形均匀分布"
                            f"（超额峰度={jh['excess_kurtosis']} < -0.85，IQR/span={jh['iqr_to_p99_p01_ratio']}，r={jh['pearson_r']}），"
                            "显著违背真实测序数据的重尾负二项分布物理特征。"
                        ),
                        "evidence": jh,
                    }
                )
            for ph in physics_hits:
                file_findings.append(
                    {
                        "finding_id": f"MAT-POISSON-{gse}",
                        "module": "matrix_forensics_wave2",
                        "severity": "L1",
                        "code": "SUB_POISSON_PHYSICS_VIOLATION",
                        "title_zh": f"{gse} ({mlabel}) 整数计数列 {ph['sample_a']} 与 {ph['sample_b']} 离散度远低于泊松散粒噪声物理下限",
                        "detail_zh": (
                            f"经文库大小归一化后，两列在 {ph['n_high_count_genes']} 个高表达基因上的泊松离散比中位数仅 "
                            f"{ph['median_poisson_dispersion_ratio']}（远低于独立测序物理散粒噪声理论下限），高度疑似复制后微调整数计数。"
                        ),
                        "evidence": ph,
                    }
                )
            if excel_audit.get("suspicious_formulas_count", 0) > 0:
                file_findings.append(
                    {
                        "finding_id": f"MAT-XLSX-FORM-{gse}",
                        "module": "matrix_forensics_wave2",
                        "severity": "L1",
                        "code": "EXCEL_SYNTHETIC_FORMULA_LEAK",
                        "title_zh": f"{gse} ({mlabel}) Excel 表达矩阵残留可疑随机/偏移公式（{excel_audit['suspicious_formulas_count']} 处）",
                        "detail_zh": f"示例公式：{excel_audit['suspicious_formulas_sample'][:5]}",
                        "evidence": excel_audit,
                    }
                )

            for f in file_findings:
                f["gse"] = gse
                f["clusters"] = clusters
                f["matrix_file"] = mlabel
                f["geo_title"] = meta.get("title", "")[:120]
                all_findings.append(f)

            rec_out = {
                "gse": gse,
                "clusters": clusters,
                "geo_title": meta.get("title", "")[:120],
                "organisms": meta.get("organisms", []),
                "file": mlabel,
                "bytes": fbytes,
                "shape": [int(df.shape[0]), int(df.shape[1])],
                "matrix_type_inferred": mtype,
                "is_integer_counts": is_int_counts,
                "max_offdiag_pearson_r": base_res.get("column_duplication", {}).get("max_offdiagonal_pearson_r"),
                "clinical_sex_matched_cols": len(clin_sex),
                "sex_mismatches": base_res.get("biological_sex_check", {}).get("mismatch_count", 0),
                "jitter_hits_count": len(jitter_hits),
                "poisson_physics_hits_count": len(physics_hits),
                "excel_audit": excel_audit,
                "findings_count": len(file_findings),
                "status": "FLAGGED" if file_findings else "CLEAN",
            }
            audited_files.append(rec_out)
            print(
                f"  [MATRIX] {gse} ({','.join(clusters)}) {mlabel} shape={df.shape} "
                f"max_r={rec_out['max_offdiag_pearson_r']} sex_chk={len(clin_sex)} -> {rec_out['status']} ({len(file_findings)} findings)"
            )

    out_payload = {
        "total_matrices_audited": len(audited_files),
        "clean_matrices": sum(1 for x in audited_files if x["status"] == "CLEAN"),
        "flagged_matrices": sum(1 for x in audited_files if x["status"] == "FLAGGED"),
        "skipped_files_count": len(skipped_files),
        "audited_matrices": audited_files,
        "skipped_files": skipped_files,
        "findings": all_findings,
    }
    out_file = OUT_DIR / "phaseB_matrix_forensics.json"
    out_file.write_text(json.dumps(out_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"\nPHASE B COMPLETE: audited={len(audited_files)}, clean={out_payload['clean_matrices']}, "
        f"flagged={out_payload['flagged_matrices']}, total_findings={len(all_findings)} -> {out_file}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

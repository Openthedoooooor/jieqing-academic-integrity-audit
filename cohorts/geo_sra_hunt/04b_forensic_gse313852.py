#!/usr/bin/env python3
"""Deep forensic autopsy of GSE313852 (WT-1/2/3 & KO-1/2/3 all r=0.99996!)."""

import json
import math
from pathlib import Path
import numpy as np
import pandas as pd
import requests
from scipy import stats

MAT_FILE = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/matrices/GSE313852__GSE313852_expr_allSamples.txt.gz")
META = json.loads(Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/results/wave1_geo_metadata_audit.json").read_text(encoding="utf-8"))

ginfo = META["gse_audit_results"].get("GSE313852", {})
print("=== GSE313852 METADATA ===")
print(json.dumps({k: ginfo.get(k) for k in ("accession", "title", "status", "submission_date", "last_update_date", "pubmed_ids", "n_samples", "bioprojects", "srp_ids", "relations", "linked_papers")}, indent=2, ensure_ascii=False))

# Fetch GSM metadata live
r = requests.get("https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE313852&targ=gsm&form=text&view=brief", timeout=30)
print("\n=== GSE313852 GSM BRIEF ===")
for line in r.text.splitlines():
    if any(line.startswith(p) for p in ("^SAMPLE", "!Sample_title", "!Sample_source", "!Sample_characteristics", "!Sample_data_processing", "!Sample_relation", "!Sample_supplementary")):
        print(" ", line)

df = pd.read_csv(MAT_FILE, sep="\t", low_memory=False)
print(f"\n=== MATRIX SHAPE: {df.shape} | COLS: {list(df.columns)} ===")
cols = list(df.columns[1:])
X = df[cols].apply(pd.to_numeric, errors="coerce")

print("\n=== PER-COLUMN SUMMARY STATS ===")
for c in cols:
    v = X[c].dropna().to_numpy()
    nz = v[v != 0]
    neg = v[v < 0]
    print(f"  {c:8s}: n={len(v)} | min={v.min():.5f} | p10={np.percentile(v,10):.4f} | p50={np.percentile(v,50):.4f} | p90={np.percentile(v,90):.4f} | max={v.max():.5f} | zeros={(v==0).sum()} | neg={len(neg)} | mean_nz={nz.mean():.4f}")

print("\n=== SAMPLE 20 EXPRESSED ROWS (WT-1 > 5) ===")
sub = df[X[cols[0]] > 5].head(20)
print(sub.to_string())

print("\n=== ALL 15 PAIRWISE CORRELATIONS & DIFFERENCE PHYSICS ===")
for i in range(len(cols)):
    for j in range(i + 1, len(cols)):
        ci, cj = cols[i], cols[j]
        a = X[ci].to_numpy(dtype=np.float64)
        b = X[cj].to_numpy(dtype=np.float64)
        ok = np.isfinite(a) & np.isfinite(b)
        a, b = a[ok], b[ok]
        nz = (a != 0) | (b != 0)
        both_nz = (a != 0) & (b != 0)
        diff = b[both_nz] - a[both_nz]
        r_all = float(np.corrcoef(a, b)[0, 1])
        r_nz = float(np.corrcoef(a[both_nz], b[both_nz])[0, 1])
        # Check zero-pattern concordance!
        a_zero = (a == 0)
        b_zero = (b == 0)
        zero_agree = float(np.mean(a_zero == b_zero))
        only_a_nz = int(np.sum((~a_zero) & b_zero))
        only_b_nz = int(np.sum(a_zero & (~b_zero)))

        # Binned std(diff) across expression quartiles of a[both_nz] (Mean-Variance physics!)
        ae = a[both_nz]
        de = diff
        q25, q50, q75 = np.percentile(ae, [25, 50, 75])
        s_q1 = float(np.std(de[ae <= q25]))
        s_q2 = float(np.std(de[(ae > q25) & (ae <= q50)]))
        s_q3 = float(np.std(de[(ae > q50) & (ae <= q75)]))
        s_q4 = float(np.std(de[ae > q75]))
        kurt_d = float(stats.kurtosis(de, fisher=True))
        mean_d = float(np.mean(de))
        std_d = float(np.std(de))
        max_abs_d = float(np.max(np.abs(de)))
        # Test normality on diff
        _, p_norm = stats.normaltest(de[:5000])
        print(
            f"  {ci:5s} vs {cj:5s} | r_all={r_all:.6f} r_bnz={r_nz:.6f} | "
            f"zero_agree={zero_agree:.5f} (onlyA={only_a_nz}, onlyB={only_b_nz}) | "
            f"diff: mean={mean_d:+.5f} std={std_d:.5f} max={max_abs_d:.4f} kurt={kurt_d:.3f} | "
            f"std_Q1..Q4=[{s_q1:.4f}, {s_q2:.4f}, {s_q3:.4f}, {s_q4:.4f}]"
        )

# Check ENA runs for any linked BioProject!
for bp in ginfo.get("bioprojects", []):
    re_ena = requests.get(
        "https://www.ebi.ac.uk/ena/portal/api/filereport",
        params={"accession": bp, "result": "read_run", "fields": "run_accession,sample_title,experiment_title,read_count,fastq_ftp", "format": "json"},
        timeout=30,
    )
    print(f"\n=== ENA RUNS FOR {bp} (HTTP {re_ena.status_code}) ===")
    print(re_ena.text[:2000])

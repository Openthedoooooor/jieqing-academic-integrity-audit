#!/usr/bin/env python3
"""Deep forensic autopsy of GSE260684 (matrix #60: NEAR_DUP_COLS(1) + EXCEL_DATE_GENES(23))."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import requests
from scipy import stats

FP = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/matrices/GSE260684__GSE260684_CON_DFO_FAC.txt.gz")
df = pd.read_csv(FP, sep="\t", low_memory=False)
print("SHAPE:", df.shape)
print("COLS:", list(df.columns))
print("HEAD(5):")
print(df.iloc[:5, :12].to_string())

# Check all pairs > 0.995
cols = [c for c in df.columns[1:] if pd.to_numeric(df[c], errors="coerce").notna().mean() > 0.7]
X = df[cols].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=np.float64)
print("\n=== PAIRS WITH r > 0.995 ===")
for i in range(len(cols)):
    for j in range(i + 1, len(cols)):
        a, b = X[:, i], X[:, j]
        ok = np.isfinite(a) & np.isfinite(b)
        aa, bb = a[ok], b[ok]
        r_raw = float(np.corrcoef(aa, bb)[0, 1])
        r_log = float(np.corrcoef(np.log2(np.maximum(aa, 0) + 1), np.log2(np.maximum(bb, 0) + 1))[0, 1])
        if r_raw > 0.995 or r_log > 0.995:
            hi = (aa > 10) & (bb > 10)
            ord_idx = np.argsort(aa + bb)[:-10]
            r_notop = float(np.corrcoef(aa[ord_idx], bb[ord_idx])[0, 1])
            rho = float(stats.spearmanr(aa, bb).statistic)
            eq_frac = float(np.mean(np.abs(aa[hi] - bb[hi]) < 1e-6)) if hi.sum() > 20 else -1
            l2r = np.log2(bb[hi] / aa[hi]) if hi.sum() > 20 else np.array([])
            iqr = float(np.percentile(l2r, 75) - np.percentile(l2r, 25)) if l2r.size else -1
            kurt = float(stats.kurtosis(l2r, fisher=True)) if l2r.size else 0
            print(f"  {cols[i]} vs {cols[j]} | r_raw={r_raw:.6f} r_noTop10={r_notop:.6f} r_log={r_log:.6f} rho={rho:.6f} | eq_gt10={eq_frac:.5f} | l2r_iqr={iqr:.5f} kurt={kurt:.3f}")

# Fetch GEO GSM brief for GSE260684
r = requests.get("https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE260684&targ=gsm&form=text&view=brief", timeout=30)
print("\n=== GSE260684 GSM TITLES & PROCESSING ===")
for ln in r.text.splitlines():
    if ln.startswith(("^SAMPLE", "!Sample_title", "!Sample_characteristics", "!Sample_data_processing")):
        print(" ", ln)

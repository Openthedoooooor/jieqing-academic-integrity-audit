#!/usr/bin/env python3
"""Quick read-only deep forensic inspection of flagged matrices already on disk on R2."""

import gzip
import json
from collections import Counter
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

MAT_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/matrices")
FQ_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/sra/fastq_samples")
META = json.loads(Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/results/wave1_geo_metadata_audit.json").read_text(encoding="utf-8"))

TARGETS = ["GSE301343", "GSE313852", "GSE263864", "GSE308694", "GSE193282", "GSE249865"]

for gse in TARGETS:
    print("=" * 90)
    ginfo = META["gse_audit_results"].get(gse, {})
    print(f"GSE: {gse} | title: {ginfo.get('title','')}")
    print(f"  n_samples={ginfo.get('n_samples')} | bioprojects={ginfo.get('bioprojects')} | srp={ginfo.get('srp_ids')}")
    for p in ginfo.get("linked_papers", [])[:2]:
        print(f"  PAPER: PMID={p['pmid']} | DOI={p['doi']} | {p['journal']} ({p['pub_year']}) | grants={p['jieqing_grants']} | PI={p['pi_last_author']}")
        print(f"         TITLE: {p['title']}")
    files = sorted(MAT_DIR.glob(f"{gse}__*"))
    for fp in files:
        print(f"  FILE: {fp.name} ({fp.stat().st_size/1024:.1f} KB)")
        if fp.name.endswith(".xlsx"):
            df = pd.read_excel(fp, nrows=30000, engine="openpyxl")
        else:
            sep = "," if (fp.name.endswith(".csv") or fp.name.endswith(".csv.gz")) else "\t"
            df = pd.read_csv(fp, sep=sep, low_memory=False, nrows=65000, on_bad_lines="skip")
        print(f"  SHAPE: {df.shape} | COLS: {list(df.columns)[:25]}")
        if len(df.columns) > 25:
            print(f"         MORE COLS: {list(df.columns)[25:50]}")
        print("  HEAD(4):")
        print(df.iloc[:4, :min(10, df.shape[1])].to_string())

        # Numeric columns check
        num_cols = []
        for c in df.columns[1:]:
            v = pd.to_numeric(df[c], errors="coerce")
            if v.notna().mean() > 0.7 and (v.fillna(0) != 0).sum() >= 150 and v.std() > 1e-9:
                num_cols.append(c)
        if not num_cols:
            continue
        X = df[num_cols].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=np.float64)
        Xc = np.nan_to_num(X, nan=0.0)
        # Check exact & near-exact pairs
        exact_p, high_p = [], []
        for i in range(len(num_cols)):
            for j in range(i + 1, len(num_cols)):
                a, b = X[:, i], X[:, j]
                ok = np.isfinite(a) & np.isfinite(b)
                if ok.sum() < 200:
                    continue
                aa, bb = a[ok], b[ok]
                maxd = float(np.max(np.abs(aa - bb)))
                if maxd < 1e-6:
                    exact_p.append((num_cols[i], num_cols[j], maxd, int(((aa != 0) | (bb != 0)).sum())))
                else:
                    r_raw = float(np.corrcoef(aa, bb)[0, 1])
                    if r_raw > 0.9998:
                        rho = float(stats.spearmanr(aa, bb).statistic)
                        hi = (aa > 10) & (bb > 10)
                        frac_eq = float(np.mean(np.abs(aa[hi] - bb[hi]) < 1e-6)) if hi.sum() > 50 else -1.0
                        l2r = np.log2(bb[hi] / aa[hi]) if hi.sum() > 50 else np.array([])
                        iqr = float(np.percentile(l2r, 75) - np.percentile(l2r, 25)) if l2r.size else -1.0
                        kurt = float(stats.kurtosis(l2r, fisher=True)) if l2r.size else 0.0
                        # Without top 10 highest genes
                        ord_idx = np.argsort(aa + bb)[:-10]
                        r_notop = float(np.corrcoef(aa[ord_idx], bb[ord_idx])[0, 1])
                        high_p.append((num_cols[i], num_cols[j], round(r_raw, 6), round(r_notop, 6), round(rho, 6), round(frac_eq, 5), round(iqr, 5), round(kurt, 3)))
        print(f"  EXACT DUP PAIRS ({len(exact_p)}):")
        for ep in exact_p[:15]:
            print(f"    EXACT: {ep}")
        print(f"  NEAR DUP PAIRS r>0.9998 ({len(high_p)}):")
        for hp in high_p[:15]:
            print(f"    NEAR: col_i={hp[0]} vs col_j={hp[1]} | r={hp[2]} | r_noTop10={hp[3]} | spearman={hp[4]} | exact_eq_gt10={hp[5]} | l2r_iqr={hp[6]} | l2r_kurt={hp[7]}")

print("\n" + "=" * 90)
print("SHARED READS CHECK: SRR25667423 (PRJNA1006367) vs SRR27154011 (PRJNA1050310)")
p1 = FQ_DIR / "SRR25667423_sample_50000.fastq.gz"
p2 = FQ_DIR / "SRR27154011_sample_50000.fastq.gz"
if p1.exists() and p2.exists():
    c1, c2 = Counter(), Counter()
    for p, c in ((p1, c1), (p2, c2)):
        with gzip.open(p, "rt") as fh:
            for i, line in enumerate(fh):
                if i % 4 == 1:
                    c[line.strip().upper()] += 1
    sh = set(c1) & set(c2)
    top = sorted(sh, key=lambda s: -(c1[s] + c2[s]))[:8]
    print(f"unique1={len(c1)}, unique2={len(c2)}, shared_unique={len(sh)}, truseq_hits={sum(1 for s in sh if 'AGATCGGAAGAGC' in s)}")
    for s in top:
        print(f"  c1={c1[s]:4d} c2={c2[s]:4d} len={len(s)} seq={s[:85]}")

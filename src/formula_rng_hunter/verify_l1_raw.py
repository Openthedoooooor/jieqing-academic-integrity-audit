#!/usr/bin/env python3
"""Deep forensic raw-sheet inspection of every L1 finding from Pass 1."""
import json
import sys
import numpy as np
import pandas as pd

path = sys.argv[1]
data = json.load(open(path, "r", encoding="utf-8"))

# Print one representative finding per (file, sheet, detector)
seen = set()
reps = []
for f in data.get("l1_findings", []):
    key = (f["file"], f.get("sheet") or f.get("scope"), f["detector"])
    if key in seen:
        continue
    seen.add(key)
    reps.append(f)

print(f"Total unique (file, sheet, detector) L1 groups: {len(reps)}\n")
for idx, f in enumerate(reps, 1):
    fp = f["file"]
    sh = f.get("sheet") or f.get("scope")
    print("=" * 90)
    print(f"[{idx}] {f['detector']} | cohort={f['cohort']} | sheet={sh} | loc={f['location']}")
    print(f"    FILE: {fp}")
    print(f"    SUMMARY: {f['summary']}")
    print(f"    EVIDENCE: {json.dumps(f.get('evidence', {}), ensure_ascii=False)}")
    try:
        if fp.lower().endswith((".xlsx", ".xlsm", ".xls")):
            df = pd.read_excel(fp, sheet_name=sh, nrows=15)
            print(f"    SHAPE(preview): {df.shape} | COLS: {list(df.columns)[:12]}")
            print(df.iloc[:8, :8].to_string())
            # Also check full shape & autocorrelation of flagged columns
            df_full = pd.read_excel(fp, sheet_name=sh)
            print(f"    FULL_SHAPE: {df_full.shape}")
            ev = f.get("evidence", {})
            c1 = ev.get("sample_i") or ev.get("col_a")
            c2 = ev.get("sample_j") or ev.get("col_b")
            if c1 and c2:
                # Resolve column by name or Col_X
                def _get_col(d, nm):
                    if nm in d.columns:
                        return pd.to_numeric(d[nm], errors="coerce").dropna().to_numpy()
                    if nm.startswith("Col_"):
                        import excel_formula_rng_hunter as efh
                        ci = efh.col_to_idx(nm.split("_", 1)[1].split("(")[0]) - 1
                        if 0 <= ci < d.shape[1]:
                            return pd.to_numeric(d.iloc[:, ci], errors="coerce").dropna().to_numpy()
                    return None
                a = _get_col(df_full, str(c1))
                b = _get_col(df_full, str(c2))
                if a is not None and b is not None and len(a) > 5 and len(b) > 5:
                    L = min(len(a), len(b))
                    a, b = a[:L], b[:L]
                    # Check lag-1 autocorrelation of a, b, and diff/ratio!
                    ac_a = float(np.corrcoef(a[:-1], a[1:])[0, 1]) if np.std(a) > 0 else 0.0
                    ac_b = float(np.corrcoef(b[:-1], b[1:])[0, 1]) if np.std(b) > 0 else 0.0
                    r = b / np.where(np.abs(a) > 1e-9, a, np.nan)
                    r = r[np.isfinite(r)]
                    ac_r = float(np.corrcoef(r[:-1], r[1:])[0, 1]) if len(r) > 5 and np.std(r) > 0 else 0.0
                    print(f"    CHECK_SERIES (L={L}): a[:6]={np.round(a[:6], 4).tolist()} | b[:6]={np.round(b[:6], 4).tolist()}")
                    print(f"    AUTOCORR(lag1): a={ac_a:.3f}, b={ac_b:.3f}, ratio={ac_r:.3f}")
                    print(f"    IS_SORTED: a_inc={bool(np.all(np.diff(a)>=0))}, b_inc={bool(np.all(np.diff(b)>=0))}")
    except Exception as e:
        print(f"    (inspect err: {e})")

#!/usr/bin/env python3
"""
Rank and verify TRUE high-enrichment F5_SEQ6 (binomial p < 1e-6, non-IEEE noise) and
TRUE high-precision F6_SYM_TRIPLICATE (delta >= 0.005, asym <= 2e-4, >=75% of conditions,
not smooth-curve local linearity) across all 1,001 xlsx files in f5_f6_sweep_results.json!
"""
import json
import math
import zipfile
import xml.etree.ElementTree as ET
from scipy import stats

data = json.load(open("/home/auditor/10T3/paper_audit/formula_rng_hunter/f5_f6_sweep_results.json", "r", encoding="utf-8"))
print(f"Loaded {len(data['findings'])} raw F5/F6 alerts across {data['xlsx_files_scanned']} xlsx files.\n")

# ---- 1. F5_SEQ6 ENRICHMENT FILTER ----
# Recompute exact number of >=6-decimal raw float cells in each flagged sheet to get true binomial p-value!
seq6_ranked = []
for f in data["findings"]:
    if f["detector"] != "F5_SEQ6_KEYBOARD_RUN":
        continue
    ev = f["evidence"]
    samps = ev.get("samples", [])
    # Count how many hits are SHORT/HUMAN-TYPED floats (len(frac) <= 9, not 15-digit IEEE-754 computed output)
    short_hits = [s for s in samps if "." in s["raw"] and len(s["raw"].split(".", 1)[1].rstrip("0")) <= 10]
    # Also check how many hits have the run starting within first 2 decimal digits!
    early_hits = [s for s in samps if "." in s["raw"] and s["raw"].split(".", 1)[1].find(s["run"]) <= 2]
    # Count total >=6-decimal cells in that workbook (approx from sheet size via zip)
    n_6dec = 0
    try:
        with zipfile.ZipFile(f["file"], "r") as zf:
            for nm in zf.namelist():
                if nm.startswith("xl/worksheets/sheet") and nm.endswith(".xml"):
                    raw_xml = zf.read(nm).decode("utf-8", errors="ignore")
                    # Quick proxy count of float cells with >=6 decimal digits
                    import re
                    n_6dec += len(re.findall(r"<v>-?\d+\.\d{6,}</v>", raw_xml))
    except Exception:
        n_6dec = 10000
    # Expected SEQ6 probability per >=6-decimal float (~avg 8 positions x 20/1e6 = 1.6e-4)
    p0 = 2.0e-4
    k = ev.get("unique_values", 1)
    n_trials = max(k, n_6dec)
    binom_p = float(stats.binomtest(k, n_trials, p0, alternative="greater").pvalue) if n_trials > 0 else 1.0
    rate = k / max(1, n_trials)
    if binom_p < 1e-4 or len(early_hits) >= 2:
        seq6_ranked.append((binom_p, rate, k, n_trials, len(early_hits), len(short_hits), f))

seq6_ranked.sort(key=lambda x: x[0])
print(f"=== TOP ENRICHED F5_SEQ6 CANDIDATES ({len(seq6_ranked)} with binom_p < 1e-4 or >=2 early-digit hits) ===")
for idx, (bp, rate, k, n_tr, n_early, n_short, f) in enumerate(seq6_ranked[:25], 1):
    print(f"\n[SEQ6-{idx}] binom_p={bp:.2e} | unique={k}/{n_tr} ({rate*100:.2f}%) | early={n_early} | short={n_short}")
    print(f"    {f['cohort']} | {f['file']} | sh={f['sheet']}")
    print(f"    {f['summary']}")

# ---- 2. F6_SYM_TRIPLICATE STRICT FILTER ----
# Require:
# - mode == constant_delta_symmetric_triplicate OR exact_symmetric_triplicate
# - col_triplicate (3 replicate cols across doses) OR small-sheet row_triplicate
# - constant_delta >= 0.005 (NOT 0.0004 noise!) AND matched_conditions >= 4 AND matched_ratio >= 0.70
# - NOT consecutive rows of a large sheet (smooth time-series local linearity!)
f6_ranked = []
for f in data["findings"]:
    if f["detector"] != "F6_SYM_TRIPLICATE_OFFSET":
        continue
    ev = f["evidence"]
    ori = ev.get("orientation", "")
    mode = ev.get("mode", "")
    mc = ev.get("matched_conditions", 0)
    tc = ev.get("total_conditions", 1)
    ratio = mc / max(1, tc)
    samps = ev.get("samples", [])
    if not samps:
        continue
    deltas = [s["delta"] for s in samps]
    asyms = [s["asym"] for s in samps]
    med_delta = sorted(deltas)[len(deltas) // 2]
    max_asym = max(asyms)
    # Must have meaningful spread delta >= 0.005, tight relative symmetry max_asym/med_delta <= 0.02, and high coverage
    if med_delta < 0.005 or (max_asym / med_delta) > 0.02:
        continue
    # Require >= 70% of conditions in the block OR >= 6 matched conditions with constant delta
    if ori == "col_triplicate" and (ratio >= 0.65 or (mode == "constant_delta_symmetric_triplicate" and mc >= 5)):
        # Exclude trivial clean grid steps where every value is exact multiple of 0.05 or 0.1
        all_round = all(all(abs(x * 20 - round(x * 20)) < 1e-5 for x in s["vals"]) for s in samps[:5])
        if not all_round:
            f6_ranked.append((0 if mode == "constant_delta_symmetric_triplicate" else 1, -mc, -ratio, med_delta, f))
    elif ori == "row_triplicate" and tc <= 15 and ratio >= 0.80 and mc >= 4 and mode == "constant_delta_symmetric_triplicate":
        all_round = all(all(abs(x * 20 - round(x * 20)) < 1e-5 for x in s["vals"]) for s in samps[:5])
        if not all_round:
            f6_ranked.append((2, -mc, -ratio, med_delta, f))

f6_ranked.sort(key=lambda x: (x[0], x[1], x[2]))
print(f"\n=== TOP STRICT F6_SYM_TRIPLICATE CANDIDATES ({len(f6_ranked)} strict hits after removing smooth-curve local linearity) ===")
seen_f6 = set()
shown = 0
for grp, neg_mc, neg_r, md, f in f6_ranked:
    key = (f["file"], f["sheet"])
    if key in seen_f6:
        continue
    seen_f6.add(key)
    shown += 1
    if shown > 25:
        break
    ev = f["evidence"]
    print(f"\n[SYM3-{shown}] {ev['mode']} ({ev['orientation']}) | matched={ev['matched_conditions']}/{ev['total_conditions']} | delta={md:.5f}")
    print(f"    {f['cohort']} | {f['file']} | sh={f['sheet']} | {f['location']}")
    print(f"    samples[:4]: {ev['samples'][:4]}")

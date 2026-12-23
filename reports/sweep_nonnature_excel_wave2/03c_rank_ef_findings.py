#!/usr/bin/env python3
import json
from collections import defaultdict

AUDIT_PATH = "/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2/results/wave2_raw_audit.json"
OUT_PATH = "/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2/results/stage3c_ef_ranked.txt"

with open(AUDIT_PATH, "r", encoding="utf-8") as f:
    raw = json.load(f)
data = raw["papers"]

def dec_stats(raw_vals):
    nums = []
    dec2 = 0
    dec3 = 0
    for s in raw_vals:
        s = str(s).strip()
        try:
            nums.append(float(s))
        except Exception:
            continue
        if "." in s and "e" not in s.lower():
            frac = s.split(".")[1].rstrip("0")
            if len(frac) >= 2:
                dec2 += 1
            if len(frac) >= 3:
                dec3 += 1
    uniq = set(round(x, 7) for x in nums)
    return len(nums), len(uniq), dec2, dec3

lines = []

# 1. Rank ALL Tier-1 Exact Duplicates (high-signal: non-formula, >=4 unique vals, >=2 decimals OR >=5 distinct large ints, distinct headers or cross-sheet!)
t1_by_paper = defaultdict(list)
for p in data:
    pmcid = p["pmcid"]
    j = p.get("journal", "")
    yr = p.get("pub_year", "")
    for h in p.get("ef_l1_findings", []):
        if h.get("category") != "excel_tier1_exact_duplicate":
            continue
        loc = h.get("location", {})
        met = h.get("metrics", {})
        ev = h.get("evidence", {})
        if met.get("formula_linked"):
            continue
        va = ev.get("raw_values_a", [])
        n_tot, n_uniq, dec2, dec3 = dec_stats(va)
        if n_uniq < 4:
            continue
        ha = str(loc.get("header_a", "")).strip()
        hb = str(loc.get("header_b", "")).strip()
        ra = str(loc.get("range_a", ""))
        rb = str(loc.get("range_b", ""))
        xsh = bool(loc.get("cross_sheet"))
        xwb = bool(loc.get("cross_workbook"))
        length = int(met.get("length", n_tot))
        max_dp = int(met.get("max_decimal_places", 0))
        # Skip trivial small-int-only 0..10 sequences unless long or cross-sheet
        nums = []
        for s in va:
            try:
                nums.append(float(s))
            except Exception:
                pass
        max_abs = max((abs(x) for x in nums), default=0.0)
        if dec2 == 0 and max_abs < 20 and length < 8:
            continue

        score = 0
        if xwb:
            score += 70
        elif xsh:
            score += 50
        if dec3 >= 3:
            score += 45 + min(dec3, 20)
        elif dec2 >= 3:
            score += 30 + min(dec2, 20)
        elif max_abs >= 20 and n_uniq >= 5:
            score += 22
        score += min(length, 30)
        if ha and hb and ha.lower() != hb.lower():
            score += 25
        # Penalize obvious identical GO/gene-table row headers
        if any(tok in (ha + " " + hb).lower() for tok in ("go:", "kegg", "ensg", "ensmusg", "pvalue", "padj", "fdr", "qvalue")):
            score -= 30
        t1_by_paper[(pmcid, j, yr)].append((score, h))

lines.append(f"=== HIGH-SIGNAL TIER-1 EXACT DUPLICATES ({len(t1_by_paper)} papers) ===")
for (pmcid, j, yr), hits in sorted(t1_by_paper.items(), key=lambda kv: (max(s for s, _ in kv[1]), len(kv[1])), reverse=True):
    hits.sort(key=lambda x: x[0], reverse=True)
    top_sc = hits[0][0]
    if top_sc < 45:
        continue
    lines.append(f"\n[{pmcid}] ({j}, {yr}) — {len(hits)} filtered T1 hits, top_sc={top_sc}")
    seen = set()
    shown = 0
    for sc, h in hits:
        loc = h.get("location", {})
        met = h.get("metrics", {})
        ev = h.get("evidence", {})
        ra = str(loc.get("range_a", ""))
        rb = str(loc.get("range_b", ""))
        ha = str(loc.get("header_a", ""))[:40]
        hb = str(loc.get("header_b", ""))[:40]
        sig = (ra.split("!")[0], rb.split("!")[0], ha, hb)
        if sig in seen:
            continue
        seen.add(sig)
        va = ev.get("raw_values_a", [])[:6]
        lines.append(
            f"  sc={sc:3d} len={met.get('length')} dp={met.get('max_decimal_places')} "
            f"xsh={loc.get('cross_sheet')} xwb={loc.get('cross_workbook')} | "
            f"{ra}({ha}) == {rb}({hb}) | vals={va}"
        )
        shown += 1
        if shown >= 6:
            break

# 2. Rank ALL Tier-2 Constant-Offset Duplicates (non-formula, >=4 unique)
t2_by_paper = defaultdict(list)
for p in data:
    pmcid = p["pmcid"]
    j = p.get("journal", "")
    yr = p.get("pub_year", "")
    for h in p.get("ef_l1_findings", []):
        if h.get("category") != "excel_tier2_offset_duplicate":
            continue
        loc = h.get("location", {})
        met = h.get("metrics", {})
        ev = h.get("evidence", {})
        if met.get("formula_linked"):
            continue
        va = ev.get("raw_values_a", [])
        n_tot, n_uniq, dec2, dec3 = dec_stats(va)
        if n_uniq < 4:
            continue
        sc = 30 + min(int(met.get("length", 0)), 30) + min(dec2 * 5, 25)
        if loc.get("cross_sheet") or loc.get("cross_workbook"):
            sc += 40
        t2_by_paper[(pmcid, j, yr)].append((sc, h))

lines.append(f"\n=== ALL TIER-2 CONSTANT-OFFSET DUPLICATES ({len(t2_by_paper)} papers) ===")
for (pmcid, j, yr), hits in sorted(t2_by_paper.items(), key=lambda kv: (max(s for s, _ in kv[1]), len(kv[1])), reverse=True):
    hits.sort(key=lambda x: x[0], reverse=True)
    lines.append(f"\n[{pmcid}] ({j}, {yr}) — {len(hits)} T2 hits, top_sc={hits[0][0]}")
    seen = set()
    shown = 0
    for sc, h in hits:
        loc = h.get("location", {})
        met = h.get("metrics", {})
        ev = h.get("evidence", {})
        ra = str(loc.get("range_a", ""))
        rb = str(loc.get("range_b", ""))
        ha = str(loc.get("header_a", ""))[:35]
        hb = str(loc.get("header_b", ""))[:35]
        sig = (ra.split("!")[0], rb.split("!")[0], ha, hb, round(float(met.get("constant_offset", 0)), 4))
        if sig in seen:
            continue
        seen.add(sig)
        lines.append(
            f"  sc={sc:3d} len={met.get('length')} off={met.get('constant_offset')} res={met.get('max_offset_residual'):.2e} | "
            f"{ra}({ha}) vs {rb}({hb}) | a={ev.get('raw_values_a', [])[:5]} b={ev.get('raw_values_b', [])[:5]}"
        )
        shown += 1
        if shown >= 6:
            break

# 3. Rank HIGH-SIGNAL Tier-3 Linear / Constant-Ratio Scaling (B = k*A, intercept~0, r>0.9999, >=5 unique non-zero vals!)
t3_by_paper = defaultdict(list)
for p in data:
    pmcid = p["pmcid"]
    j = p.get("journal", "")
    yr = p.get("pub_year", "")
    for h in p.get("ef_l1_findings", []):
        if h.get("category") != "excel_tier3_linear_duplicate":
            continue
        loc = h.get("location", {})
        met = h.get("metrics", {})
        ev = h.get("evidence", {})
        if met.get("formula_linked"):
            continue
        va = ev.get("raw_values_a", [])
        n_tot, n_uniq, dec2, dec3 = dec_stats(va)
        if n_uniq < 5:
            continue
        sl = float(met.get("slope", 0))
        ic = float(met.get("intercept", 0))
        r = float(met.get("pearson_r", 0))
        res_max = float(met.get("max_abs_residual", 999))
        # Filter out trivial complementary percentages (slope ~ -1, intercept ~ 100 or 1)
        if abs(sl + 1.0) < 1e-3 and (abs(ic - 100.0) < 0.5 or abs(ic - 1.0) < 0.01):
            continue
        # Focus on super-tight scaling (r >= 0.99995, non-trivial slope, especially intercept ~ 0!)
        if abs(r) < 0.9999:
            continue
        sc = 20 + min(int(met.get("length", 0)), 25) + min(dec2 * 4, 20)
        if abs(ic) < 1e-3:
            sc += 35
        if loc.get("cross_sheet") or loc.get("cross_workbook"):
            sc += 30
        if res_max < 1e-3:
            sc += 25
        t3_by_paper[(pmcid, j, yr)].append((sc, h))

lines.append(f"\n=== HIGH-SIGNAL TIER-3 LINEAR / SCALING DUPLICATES ({len(t3_by_paper)} papers) ===")
for (pmcid, j, yr), hits in sorted(t3_by_paper.items(), key=lambda kv: (max(s for s, _ in kv[1]), len(kv[1])), reverse=True):
    hits.sort(key=lambda x: x[0], reverse=True)
    if hits[0][0] < 70:
        continue
    lines.append(f"\n[{pmcid}] ({j}, {yr}) — {len(hits)} filtered T3 hits, top_sc={hits[0][0]}")
    seen = set()
    shown = 0
    for sc, h in hits:
        loc = h.get("location", {})
        met = h.get("metrics", {})
        ev = h.get("evidence", {})
        ra = str(loc.get("range_a", ""))
        rb = str(loc.get("range_b", ""))
        ha = str(loc.get("header_a", ""))[:32]
        hb = str(loc.get("header_b", ""))[:32]
        sig = (ra.split("!")[0], rb.split("!")[0], ha, hb)
        if sig in seen:
            continue
        seen.add(sig)
        lines.append(
            f"  sc={sc:3d} len={met.get('length')} sl={met.get('slope'):.5f} ic={met.get('intercept'):.5f} "
            f"r={met.get('pearson_r'):.7f} maxRes={met.get('max_abs_residual'):.2e} | "
            f"{ra}({ha}) vs {rb}({hb}) | a={ev.get('raw_values_a', [])[:4]} b={ev.get('raw_values_b', [])[:4]}"
        )
        shown += 1
        if shown >= 5:
            break

with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Wrote {len(lines)} lines to {OUT_PATH}")

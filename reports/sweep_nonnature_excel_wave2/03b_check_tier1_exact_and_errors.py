#!/usr/bin/env python3
import inspect
import json
import sys
from collections import Counter, defaultdict

sys.path.insert(0, "/home/auditor/10T3/paper_audit/s3_fast_feeder_wave2")
import s3_wave2_audit as w2_eng

AUDIT_PATH = "/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2/results/wave2_raw_audit.json"
OUT_PATH = "/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2/results/stage3b_tier1_and_errors.txt"

with open(AUDIT_PATH, "r", encoding="utf-8") as f:
    raw = json.load(f)
data = raw["papers"]

lines = []
lines.append("=== w2_eng.detect_ratio_and_tail01_for_workbook return dict check ===")
src = inspect.getsource(w2_eng.detect_ratio_and_tail01_for_workbook)
for ln in src.splitlines():
    if "return " in ln or "_hits" in ln or "out[" in ln or "res[" in ln or "hits" in ln:
        lines.append("  " + ln)

# 1. Inspect the 21 errors and which papers timed out
lines.append("\n=== PAPERS WITH ERRORS (21) ===")
for p in data:
    if p.get("errors"):
        lines.append(
            f"  {p['pmcid']} ({p['journal']}, {p['pub_year']}, files={p['n_files']}) | "
            f"efL1={len(p['ef_l1_findings'])} rngL1={len(p['rng_l1_findings'])} | errs={p['errors']}"
        )

# 2. Inspect exact JSON structure of ef_l1_findings by check_type
shown_types = set()
type_counts = Counter()
for p in data:
    for h in p.get("ef_l1_findings", []):
        ct = h.get("check_type") or h.get("category") or h.get("type")
        type_counts[ct] += 1
        if ct not in shown_types:
            shown_types.add(ct)
            lines.append(f"\n--- Sample ef_l1_findings [{ct}] ({p['pmcid']}) ---")
            lines.append(json.dumps(h, ensure_ascii=False)[:1000])

lines.append(f"\nef_l1_findings type counts: {dict(type_counts)}")

def extract_nums(h):
    ev = h.get("evidence", {})
    for k in ("sample_values", "values_a", "values", "series_a_values", "matched_values", "a_values", "vals_a", "example_values"):
        v = ev.get(k)
        if isinstance(v, list) and v:
            return v
    for k, v in ev.items():
        if isinstance(v, list) and v and all(isinstance(x, (int, float)) for x in v[:4]):
            return v
    return []

def dec_stats(vals):
    nums = []
    for x in vals:
        try:
            nums.append(float(x))
        except Exception:
            pass
    uniq = set(round(x, 6) for x in nums)
    dec_cnt = 0
    for x in nums:
        if abs(x - round(x)) > 1e-6:
            s = f"{x:.6f}".rstrip("0")
            if "." in s and len(s.split(".")[1]) >= 2:
                dec_cnt += 1
    return len(nums), len(uniq), dec_cnt

# 3. Rank ALL Tier-1 exact duplicates across papers!
tier1_by_paper = defaultdict(list)
for p in data:
    pmcid = p["pmcid"]
    journal = p.get("journal", "")
    year = p.get("pub_year", "")
    for h in p.get("ef_l1_findings", []):
        ct = h.get("check_type") or h.get("category") or ""
        if "tier1" not in ct.lower() and "exact" not in ct.lower():
            continue
        ev = h.get("evidence", {})
        vals = extract_nums(h)
        n_tot, n_uniq, dec_cnt = dec_stats(vals)
        sh_a = str(ev.get("sheet_a", ""))
        sh_b = str(ev.get("sheet_b", ""))
        wb_a = str(ev.get("workbook_a", ev.get("file_a", "")))
        wb_b = str(ev.get("workbook_b", ev.get("file_b", "")))
        lbl_a = str(ev.get("header_a", ev.get("label_a", "")))
        lbl_b = str(ev.get("header_b", ev.get("label_b", "")))
        n_matched = ev.get("matched_length", ev.get("n_matched", ev.get("length", len(vals))))
        # Score high for: cross-sheet/cross-workbook, >=3 multi-decimal floats, distinct non-empty labels
        score = 0
        if wb_a != wb_b:
            score += 60
        elif sh_a != sh_b:
            score += 45
        if dec_cnt >= 3 and n_uniq >= 4:
            score += 40 + min(dec_cnt, 20)
        elif n_uniq >= 4:
            score += 15
        if isinstance(n_matched, int) and n_matched >= 5:
            score += min(n_matched, 25)
        if lbl_a and lbl_b and lbl_a.strip().lower() != lbl_b.strip().lower():
            score += 20
        tier1_by_paper[(pmcid, journal, year)].append((score, h))

lines.append(f"\n=== TIER-1 EXACT DUPLICATE PAPERS ({len(tier1_by_paper)} papers) ===")
for (pmcid, journal, year), hits in sorted(tier1_by_paper.items(), key=lambda kv: (max(s for s, _ in kv[1]), len(kv[1])), reverse=True):
    hits_sorted = sorted(hits, key=lambda x: x[0], reverse=True)
    top_sc = hits_sorted[0][0]
    lines.append(f"\n[{pmcid}] ({journal}, {year}) — {len(hits)} tier1 hits, top_sc={top_sc}")
    seen = set()
    shown = 0
    for sc, h in hits_sorted:
        ev = h.get("evidence", {})
        wb_a = str(ev.get("workbook_a", ev.get("file_a", "")))
        wb_b = str(ev.get("workbook_b", ev.get("file_b", "")))
        sh_a = str(ev.get("sheet_a", ""))
        sh_b = str(ev.get("sheet_b", ""))
        rng_a = str(ev.get("range_a", ""))
        rng_b = str(ev.get("range_b", ""))
        lbl_a = str(ev.get("header_a", ev.get("label_a", "")))[:38]
        lbl_b = str(ev.get("header_b", ev.get("label_b", "")))[:38]
        sig = (wb_a, sh_a, lbl_a, wb_b, sh_b, lbl_b)
        if sig in seen:
            continue
        seen.add(sig)
        vals = extract_nums(h)[:7]
        desc = str(h.get("description", h.get("summary", "")))[:160]
        lines.append(f"  sc={sc} | {wb_a}:{sh_a}:{rng_a}({lbl_a}) == {wb_b}:{sh_b}:{rng_b}({lbl_b}) | vals={vals} | {desc}")
        shown += 1
        if shown >= 6:
            break

# 4. Also rank ALL Tier-3 linear / scaling papers!
tier3_by_paper = defaultdict(list)
for p in data:
    pmcid = p["pmcid"]
    journal = p.get("journal", "")
    year = p.get("pub_year", "")
    for h in p.get("ef_l1_findings", []):
        ct = h.get("check_type") or h.get("category") or ""
        if "tier3" not in ct.lower() and "linear" not in ct.lower():
            continue
        ev = h.get("evidence", {})
        slope = ev.get("slope", ev.get("a"))
        ic = ev.get("intercept", ev.get("b"))
        # Score high if non-trivial slope (not ~1, not ~-1) OR intercept ~ 0 (pure scaling B=k*A!)
        sc = 10
        try:
            sf = float(slope)
            if abs(sf) > 1e-6 and abs(abs(sf) - 1.0) > 1e-3:
                sc += 30
            if ic is not None and abs(float(ic)) < 1e-4:
                sc += 25
        except Exception:
            pass
        if str(ev.get("sheet_a", "")) != str(ev.get("sheet_b", "")):
            sc += 20
        tier3_by_paper[(pmcid, journal, year)].append((sc, h))

lines.append(f"\n=== TIER-3 LINEAR / SCALING PAPERS ({len(tier3_by_paper)} papers) ===")
for (pmcid, journal, year), hits in sorted(tier3_by_paper.items(), key=lambda kv: (max(s for s, _ in kv[1]), len(kv[1])), reverse=True):
    hits_sorted = sorted(hits, key=lambda x: x[0], reverse=True)
    lines.append(f"\n[{pmcid}] ({journal}, {year}) — {len(hits)} tier3 hits, top_sc={hits_sorted[0][0]}")
    seen = set()
    shown = 0
    for sc, h in hits_sorted:
        ev = h.get("evidence", {})
        wb_a = str(ev.get("workbook_a", ev.get("file_a", "")))
        sh_a = str(ev.get("sheet_a", ""))
        sh_b = str(ev.get("sheet_b", ""))
        rng_a = str(ev.get("range_a", ""))
        rng_b = str(ev.get("range_b", ""))
        lbl_a = str(ev.get("header_a", ev.get("label_a", "")))[:35]
        lbl_b = str(ev.get("header_b", ev.get("label_b", "")))[:35]
        sl = ev.get("slope", ev.get("a"))
        ic = ev.get("intercept", ev.get("b"))
        sig = (sh_a, lbl_a, sh_b, lbl_b)
        if sig in seen:
            continue
        seen.add(sig)
        desc = str(h.get("description", h.get("summary", "")))[:140]
        lines.append(f"  sc={sc} | {wb_a} | {sh_a}:{rng_a}({lbl_a}) vs {sh_b}:{rng_b}({lbl_b}) | slope={sl}, int={ic} | {desc}")
        shown += 1
        if shown >= 5:
            break

with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Wrote {len(lines)} lines to {OUT_PATH}")
for ln in lines[:85]:
    print(ln)

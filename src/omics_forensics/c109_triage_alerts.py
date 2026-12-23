#!/usr/bin/env python3
"""
Cluster C109 Step 5A (R2): Symmetric, Zero-Bias Full Triage of ALL alerts across:
  - Arm1_MTBLS_Locked401 (79 Excel papers)
  - Arm1_MTBLS_Public200_Control (49 Excel papers)
  - Arm2 Six Ring-1 Hubs (50 Excel papers)
  - All 406 OA XMLs (statcheck, ICLAC, cross-paper hits, AI/suspicious comments, timeouts)
"""
import json, re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C109_metabolights_w3_rct_lifeomics_r1")
AUDIT = json.loads((BASE / "c109_phase3_audit_raw.json").read_text())

print("=== GLOBAL PHASE 3 SUMMARY ===")
for k in ("excel_papers_parsed", "workbooks_parsed", "xml_papers_scanned", "statcheck_tests_parsed", "statcheck_raw_inconsistencies"):
    print(f"  {k}: {AUDIT.get(k)}")
print(f"  cross_paper_hits: {len(AUDIT.get('cross_paper_hits', []))}")
for xp in AUDIT.get("cross_paper_hits", [])[:20]:
    print("   XP:", json.dumps(xp, ensure_ascii=False)[:300])

# Check timeouts / skipped core_ef
timeouts = []
by_hub_parsed = Counter()
by_hub_wb = Counter()
by_hub_xml = Counter()
iclac_all = []
ai_comments_all = []
all_comments_susp = []
stat_all = []

for p in AUDIT["paper_results"]:
    hub = p["hub"]
    if p.get("workbooks_parsed", 0) > 0:
        by_hub_parsed[hub] += 1
        by_hub_wb[hub] += p["workbooks_parsed"]
    if p.get("statcheck") is not None:
        by_hub_xml[hub] += 1
        for inc in (p["statcheck"].get("inconsistencies") or []):
            stat_all.append((hub, p["pmid"], p["journal"], p["pub_year"], inc))
    for sk in p.get("skipped_files", []):
        if "core_ef" in str(sk.get("file", "")) or "timeout" in str(sk.get("reason", "")):
            timeouts.append((hub, p["pmid"], sk))
    for ic in p.get("iclac_hits", []):
        iclac_all.append((hub, p["pmid"], p["pub_year"], p["journal"], ic))
    ef = p.get("ext_findings") or {}
    for ac in ef.get("ai_comment_hits", []):
        ai_comments_all.append((hub, p["pmid"], p["pub_year"], p["journal"], ac))
    for cm in ef.get("comment_hits", []):
        t = cm.get("text", "")
        if any(w in t.lower() for w in ("gpt", "ai", "改", "删", "假", "替换", "调整", "显著", "p值", "重复", "复制", "fake", "copy", "delete", "change", "edit", "outlier", "remove", "exclude")):
            all_comments_susp.append((hub, p["pmid"], cm))

print("\n=== PER-HUB PARSED COUNTS ===")
for h in sorted(set(by_hub_parsed) | set(by_hub_xml)):
    print(f"  {h:32s} | excel_parsed={by_hub_parsed[h]:3d} ({by_hub_wb[h]:3d} wb) | xml_scanned={by_hub_xml[h]:3d}")

print(f"\n=== CORE_EF TIMEOUTS: {len(timeouts)} ===")
for t in timeouts:
    print(" ", t)

print(f"\n=== AI / SUSPICIOUS EXCEL COMMENTS (ai_comment_hits={len(ai_comments_all)}, extra_kw={len(all_comments_susp)}) ===")
for x in ai_comments_all:
    print("  AI_HIT:", x)
for x in all_comments_susp[:25]:
    print("  KW_CMT:", x)

print(f"\n=== ICLAC CONTAMINATED CELL LINES (n={len(iclac_all)}) ===")
for x in iclac_all:
    print("  ICLAC:", x)

print(f"\n=== STATCHECK INCONSISTENCIES (n={len(stat_all)}) ===")
for x in stat_all:
    print("  STAT:", x[0], x[1], x[2][:28], x[3], x[4].get("decision_error"), x[4].get("raw_match"), "-> p=", x[4].get("computed_p"))

# =========================================================================
# HIGH-SIGNAL EXCEL CANDIDATE TRIAGE (SYMMETRIC ACROSS ALL HUBS!)
# =========================================================================
OMICS_NOISE_RE = re.compile(
    r"(p[\._-]?val|padj|fdr|q[\._-]?val|fold|log2?fc|score|rank|coverage|peptide|unique|razor|psm|"
    r"mw\s*\[|kda|m/z|mz$|rt\b|retention|mass|area|length|start|end|exon|chr|pos|pathway|go\s|kegg|"
    r"enrichment|gene\s*ratio|bg\s*ratio|count|overlap|degree|centrality|shortest|clustering|neighbor|"
    r"participant|patient|sample\s*id|time\s*\(|day|week|hour|min\b|depth|read|base|gc|q20|q30|"
    r"otuid|asv|tax|shannon|simpson|chao|ace|alpha|beta|pcoa|nmds|lda|vip\b|roc|auc|tpr|fpr)",
    re.I,
)

def is_likely_rational_81(val_s):
    try:
        fv = float(val_s)
        for denom in (81, 810, 8100, 99, 999, 9999, 27, 270):
            if abs(fv * denom - round(fv * denom)) < 1e-4:
                return True
    except Exception:
        pass
    return False

print("\n\n=== HIGH-SIGNAL EXCEL CANDIDATES BY HUB (SYMMETRIC FILTER, ALL ARMS) ===")
high_signal_pmids = defaultdict(list)

for p in AUDIT["paper_results"]:
    if p.get("workbooks_parsed", 0) == 0:
        continue
    hub = p["hub"]
    pmid = str(p["pmid"])
    ef = p.get("ext_findings") or {}
    cfs = p.get("core_findings") or []

    signals = []
    # 1. RNG / Offset / Formula mismatch / Hardcoded override / Hidden sheet
    for k in ("rng_formula_hits", "offset_formula_hits", "ai_comment_hits", "kbd_dec_hits"):
        if ef.get(k):
            signals.append((k, len(ef[k]), json.dumps(ef[k][:2], ensure_ascii=False)[:260]))
    for cf in cfs:
        cat = cf.get("category", "")
        if cat in ("excel_formula_cache_mismatch", "excel_hardcoded_override", "excel_hidden_sheet"):
            signals.append((cat, 1, f"{cf.get('title','')} | {cf.get('summary_zh','')[:180]}"))

    # 2. Tail lock, Midpoint, SymTrip, non-81 Seq6
    for k in ("tail_lock_hits", "midpoint_hits", "sym_trip_hits"):
        items = ef.get(k) or []
        # Filter obvious omics headers for tail_lock
        kept = []
        for it in items:
            s_it = json.dumps(it, ensure_ascii=False)
            if k == "tail_lock_hits" and OMICS_NOISE_RE.search(it.get("header_a", "") + " " + it.get("header_b", "")):
                continue
            kept.append(it)
        if kept:
            signals.append((k, len(kept), json.dumps(kept[:2], ensure_ascii=False)[:280]))

    # Seq6 excluding rational k/81
    seq6_clean = []
    for it in (ef.get("seq6_hits") or []):
        s_sum = it.get("summary", "")
        nums = re.findall(r"=([0-9.]+)\s*\[", s_sum)
        if nums and all(is_likely_rational_81(x) for x in nums):
            continue
        seq6_clean.append(it)
    if seq6_clean:
        signals.append(("seq6_non81", len(seq6_clean), json.dumps(seq6_clean[:2], ensure_ascii=False)[:260]))

    # 3. Tier-1 exact & Tier-2 offset duplicates on NON-omics headers!
    t1_good = []
    t2_good = []
    for cf in cfs:
        cat = cf.get("category", "")
        t = cf.get("title", "")
        sz = cf.get("summary_zh", "")
        if cat == "excel_tier1_exact_duplicate":
            if OMICS_NOISE_RE.search(sz):
                continue
            t1_good.append(f"{t} :: {sz[:140]}")
        elif cat == "excel_tier2_offset_duplicate":
            if OMICS_NOISE_RE.search(sz):
                continue
            t2_good.append(f"{t} :: {sz[:140]}")
    if t1_good:
        signals.append(("T1_exact_nonOmics", len(t1_good), " || ".join(t1_good[:3])))
    if t2_good:
        signals.append(("T2_offset_nonOmics", len(t2_good), " || ".join(t2_good[:3])))

    # 4. Horizontal exact/offset duplicates on non-omics sheets (e.g. Fig / Source Data / Table S1 clinical)
    hz_good = []
    for it in (ef.get("horizontal_hits") or []):
        ra = it.get("range_a", "")
        rb = it.get("range_b", "")
        la = it.get("label_a", "")
        lb = it.get("label_b", "")
        if la and lb and la == lb:
            # Same label across different sheets/figures might STILL be real (e.g. "WT" or "0 hr"!)
            # Skip only if same sheet & looks like GO/KEGG/protein
            if OMICS_NOISE_RE.search(ra + " " + la):
                continue
        if OMICS_NOISE_RE.search(ra + " " + rb):
            continue
        # Check if vals have >=2 decimal digits or >=5 diverse integers
        vals = it.get("vals_a", [])
        if len(set(vals)) < 3:
            continue
        hz_good.append(it)
    if hz_good:
        signals.append(("horiz_nonOmics", len(hz_good), json.dumps(hz_good[:2], ensure_ascii=False)[:300]))

    # 5. Copy-jitter hits on non-omics sheets (small tables / Fig sheets)
    cj_good = []
    for it in (ef.get("copy_jitter_hits") or []):
        ra = it.get("range_a", "")
        if OMICS_NOISE_RE.search(ra + " " + it.get("header_a", "")):
            continue
        if it.get("length", 0) <= 60:
            cj_good.append(it)
    if cj_good:
        signals.append(("copy_jitter_nonOmics", len(cj_good), json.dumps(cj_good[:2], ensure_ascii=False)[:280]))

    if signals:
        high_signal_pmids[hub].append((pmid, p["pub_year"], p["journal"], p["workbooks_parsed"], signals))

for hub in sorted(high_signal_pmids):
    lst = high_signal_pmids[hub]
    print(f"\n#################### {hub} ({len(lst)} candidate papers) ####################")
    for pmid, yr, j, wb, sigs in lst:
        print(f"\n  >> PMID={pmid} | {yr} | {j[:45]} | wb={wb}")
        for k, cnt, desc in sigs:
            print(f"     [{k} x{cnt}] {desc}")

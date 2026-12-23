#!/usr/bin/env python3
"""
Step 5A: High-signal triage of c46_raw_forensics.json!
Outputs concise, rich human-readable triage report (c46_triage_report.txt) covering:
  - Verification that the 3 C8 trigger seeds (PMC6744433, PMC9592609, PMC13470269) were caught (positive control!)
  - ALL NEW non-seed, non-prior-cluster candidates across:
      (1) OOXML RNG formulas & non-trivial comments
      (2) FRAC_PRESERVE_INT_SHIFT (integer-shifted fractional-digit preservation!)
      (3) v1.1 Excel L1/L2 high-entropy non-omics candidates (filtering out 1-decimal/zero/p-value/gene-table bulk noise, showing exact values & sheet names!)
      (4) Constant-Ratio, Exact Midpoint, Copy+Jitter candidates
      (5) Cross-Paper high-precision Excel matches
      (6) XML statcheck decision errors & gross inconsistencies
      (7) XML ICLAC v14 misidentified cell-line hits (showing exact snippets!)
      (8) Omics compliance rates per sub-cluster & Ring-3 baseline (plus notable withheld-on-request Nature/top-tier papers)
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds")
RAW_JSON = OUT / "audit_results" / "c46_raw_forensics.json"
TRIAGE_TXT = OUT / "audit_results" / "c46_triage_report.txt"

data = json.loads(RAW_JSON.read_text(encoding="utf-8"))
papers = data["paper_results"]

lines = []
def log(s=""):
    lines.append(str(s))

log("=" * 95)
log("CLUSTER C46 FORENSIC TRIAGE REPORT (PRE-MANUAL RAW-XML VERIFICATION)")
log(f"Runtime: {data['runtime_sec']}s | Total audited papers: {len(papers)} | Cross-paper raw matches: {data['cross_paper_total']}")
log("=" * 95)

log("\n--- 0. SUMMARY BY SUBCLUSTER ---")
for sc, st in sorted(data["summary_by_subcluster"].items()):
    log(f"  {sc:28s}: aud={st['papers_audited']:3d} | xlsx={st['papers_with_xlsx']:2d}({st['unique_xlsx_files']:3d}) | xml={st['papers_with_xml']:3d} | ev11_p={st['papers_excel_v11_raw']:2d}({st['raw_excel_v11_total']:4d}) | frac={st['raw_frac_shift']:2d} | rng={st['raw_ooxml_rng']} | cmt={st['raw_ooxml_comments']:2d} | rat={st['raw_ratio']:2d} | mid={st['raw_midpoint']:2d} | jit={st['raw_jitter']:2d} | sc_err={st['raw_statcheck_decision_err']} | iclac_p={st['raw_iclac_papers']} | omics_miss={st['omics_missing_accession']}/{st['omics_claiming_papers']} (withheld={st['omics_withheld_no_acc']})")

def pi_tag(r):
    if r["ring"] == "RING3_INSTITUTION_BASELINE":
        return "RING3_BASELINE"
    return "; ".join(f"{m['pi']}({m['role']})" for m in r.get("matched_pis", []))

def paper_hdr(r):
    flags = []
    if r.get("is_trigger_seed"):
        flags.append("TRIGGER_SEED")
    if r.get("in_prior_cluster_hits"):
        flags.append("PRIOR_CLUSTER_HIT")
    if r.get("has_erratum"):
        flags.append("HAS_ERRATUM")
    ftag = f" [{'|'.join(flags)}]" if flags else ""
    return f"{r['subcluster']} | {r['key']} | {r['journal']} ({r['year']}) | {r['doi']} | PIs: {pi_tag(r)}{ftag}"

# 1. Positive control check on 3 trigger seeds
log("\n" + "=" * 95)
log("1. POSITIVE CONTROL CHECK ON 3 TRIGGER SEEDS (EXCLUDED FROM NEW HITS)")
log("=" * 95)
for r in papers:
    if r.get("is_trigger_seed"):
        log(f"  [SEED] {paper_hdr(r)}")
        log(f"         ev11={r.get('excel_v11_total_l1_l2', len(r['excel_v11_findings']))} | frac={len(r['frac_shift_hits'])} | ratio={len(r['ratio_hits'])} | jit={len(r['jitter_hits'])}")

# Separate NEW papers (exclude trigger seeds & prior cluster hits for NEW candidate listing, but flag if prior hit!)
new_papers = [r for r in papers if not r.get("is_trigger_seed")]

# 2. OOXML RNG formulas & Comments
log("\n" + "=" * 95)
log("2. OOXML RNG FORMULAS & COMMENTS")
log("=" * 95)
for r in new_papers:
    if r["ooxml_rng_hits"]:
        log(f"  [RNG] {paper_hdr(r)}")
        for h in r["ooxml_rng_hits"][:10]:
            log(f"        {h}")
for r in new_papers:
    if r["ooxml_comments"]:
        log(f"  [COMMENT] {paper_hdr(r)} ({len(r['ooxml_comments'])} comments)")
        for c in r["ooxml_comments"][:6]:
            log(f"        {c['file']} {c['ref']}: {c['text'][:140]}")

# 3. FRAC_PRESERVE_INT_SHIFT (C46-A Seed Signature!)
log("\n" + "=" * 95)
log("3. FRAC_PRESERVE_INT_SHIFT CANDIDATES (INTEGER-SHIFTED FRACTIONAL-DIGIT PRESERVATION)")
log("=" * 95)
for r in new_papers:
    if r["frac_shift_hits"]:
        log(f"  [FRAC] {paper_hdr(r)} ({len(r['frac_shift_hits'])} hits)")
        for h in r["frac_shift_hits"][:10]:
            log(f"        {h['file']} :: {h['sheet']} ({h['orient']}) {h['loc_a']} vs {h['loc_b']} | n={h['n_match']} shifts={h['n_int_shifts']} | {h['sample'][:6]}")

# 4. High-Signal v1.1 Excel L1/L2 (rank by experimental figure sheets & high decimal precision, skip obvious GO/DEG/p-value sheets)
OMICS_SHEET_RE = re.compile(r"(?:deg|deseq|diff|fpkm|tpm|rpkm|cpm|gsea|kegg|go_|gene|protein|peptid|metabol|lipid|peak|atac|chip|motif|table\s*s?\d|supp.*table|data\s*s?\d|matrix|count|list|cluster|marker|pathway|enrich)", re.I)

log("\n" + "=" * 95)
log("4. HIGH-SIGNAL v1.1 EXCEL L1/L2 CANDIDATES (PRIORITIZING FIGURE SOURCE DATA & HIGH-PRECISION FLOATS)")
log("=" * 95)
ranked_excel = []
for r in new_papers:
    fs = r.get("excel_v11_findings", [])
    if not fs:
        continue
    good = []
    for f in fs:
        ev = f.get("evidence", {}) or {}
        rule = f.get("rule_id", "")
        tier = f.get("tier", "")
        summary = f.get("summary", "")
        loc_a = str(ev.get("loc_a", ev.get("location_a", f.get("location", ""))))
        loc_b = str(ev.get("loc_b", ev.get("location_b", "")))
        # Check if figure sheet vs giant omics supplementary table
        is_omics_tab = bool(OMICS_SHEET_RE.search(loc_a) or OMICS_SHEET_RE.search(loc_b))
        # Inspect numeric values if present
        vals_a = ev.get("values_a", ev.get("sample_a", []))
        vals_b = ev.get("values_b", ev.get("sample_b", []))
        # Score high if: non-omics sheet, high decimal precision, offset/linear/exact/hidden/cache
        score = 0
        if tier == "L1":
            score += 50
        elif tier == "L2":
            score += 25
        if not is_omics_tab:
            score += 40
        if any(k in loc_a.lower() for k in ("fig", "ed ", "ext", "panel", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8")):
            score += 30
        if "OFFSET" in rule.upper() or "LINEAR" in rule.upper() or "CACHE" in rule.upper() or "HIDDEN" in rule.upper():
            score += 20
        # Check decimals in values_a
        max_dp = 0
        distinct_v = set()
        for v in (vals_a or [])[:10]:
            try:
                fv = float(v)
                distinct_v.add(round(fv, 5))
                sv = f"{fv:.6f}".rstrip("0")
                if "." in sv:
                    max_dp = max(max_dp, len(sv.split(".")[1]))
            except Exception:
                pass
        if max_dp >= 3:
            score += 25
        elif max_dp == 2:
            score += 12
        if len(distinct_v) >= 4:
            score += 15
        # Downrank obvious tiny p-values (<1e-4) or all-integers
        if vals_a and all(abs(float(x)) < 1e-3 for x in vals_a if isinstance(x, (int, float))):
            score -= 60
        good.append((score, tier, rule, loc_a, loc_b, summary, vals_a[:6] if isinstance(vals_a, list) else vals_a, vals_b[:6] if isinstance(vals_b, list) else vals_b))
    good.sort(key=lambda x: -x[0])
    top_score = good[0][0]
    ranked_excel.append((top_score, r, good))

ranked_excel.sort(key=lambda x: -x[0])
log(f"Total new papers with >=1 raw v1.1 Excel finding: {len(ranked_excel)}")
for top_score, r, good in ranked_excel[:55]:
    log(f"\n  [EXCEL score={top_score} | raw_total={r.get('excel_v11_total_l1_l2', len(r['excel_v11_findings']))}] {paper_hdr(r)}")
    # Print top 6 distinct (rule, sheet_pair) items
    seen_pairs = set()
    shown = 0
    for sc, tier, rule, la, lb, summ, va, vb in good:
        pk = (rule, la.split("!")[0], lb.split("!")[0])
        if pk in seen_pairs and shown >= 3:
            continue
        seen_pairs.add(pk)
        log(f"      ({sc:3d}) [{tier}|{rule}] {la} vs {lb}")
        log(f"            {summ[:190]}")
        if va:
            log(f"            A={va} | B={vb}")
        shown += 1
        if shown >= 6:
            break

# 5. Constant-Ratio, Midpoint, Jitter
log("\n" + "=" * 95)
log("5. CONSTANT-RATIO, EXACT-MIDPOINT, AND COPY+JITTER CANDIDATES")
log("=" * 95)
for r in new_papers:
    if r["ratio_hits"] or r["midpoint_hits"] or r["jitter_hits"]:
        log(f"  [DEEP] {paper_hdr(r)} | ratio={len(r['ratio_hits'])} mid={len(r['midpoint_hits'])} jit={len(r['jitter_hits'])}")
        for h in r["ratio_hits"][:4]:
            log(f"         [RATIO] {h}")
        for h in r["midpoint_hits"][:4]:
            log(f"         [MIDPT] {h}")
        for h in r["jitter_hits"][:4]:
            log(f"         [JITTR] {h}")

# 6. Cross-Paper High-Precision Excel Matches
log("\n" + "=" * 95)
log("6. CROSS-PAPER HIGH-PRECISION EXCEL MATCHES")
log("=" * 95)
for h in data.get("cross_paper_excel_hits", [])[:40]:
    log(f"  [XPAPER] {h['parent_subcluster']} | n_papers={h['n_papers']} | vals={h['values']}")
    for oc in h["occurrences"][:6]:
        log(f"           {oc}")

# 7. XML statcheck Decision Errors & Gross Inconsistencies
log("\n" + "=" * 95)
log("7. XML STATCHECK DECISION ERRORS & GROSS INCONSISTENCIES")
log("=" * 95)
for r in new_papers:
    if r["statcheck_decision_errors"] or r["statcheck_gross"]:
        log(f"  [STATCHECK] {paper_hdr(r)} | decision_err={len(r['statcheck_decision_errors'])} gross={len(r['statcheck_gross'])}")
        for e in (r["statcheck_decision_errors"] + r["statcheck_gross"])[:6]:
            log(f"              {e}")

# 8. XML ICLAC v14 Cell-Line Hits
log("\n" + "=" * 95)
log("8. XML ICLAC v14 MISIDENTIFIED CELL-LINE HITS (BODY TEXT ONLY, NO REF-LIST)")
log("=" * 95)
for r in new_papers:
    if r["iclac_hits"]:
        log(f"  [ICLAC] {paper_hdr(r)} ({len(r['iclac_hits'])} hits)")
        for h in r["iclac_hits"]:
            log(f"          [{h.get('tier')}] {h.get('canonical_name')} (matched={h.get('matched_text')}, contam={h.get('contaminating_cell_line')}, disclosed={h.get('disclosed_by_author')})")
            for sn in (h.get("snippets") or [])[:2]:
                log(f"            ctx: {sn[:200]}")

# 9. Omics Data-Availability Compliance Summary & Withheld-on-Request Papers
log("\n" + "=" * 95)
log("9. OMICS DATA-AVAILABILITY COMPLIANCE SUMMARY")
log("=" * 95)
for r in new_papers:
    oc = r.get("omics_compliance") or {}
    if oc.get("withheld_without_accession"):
        log(f"  [OMICS_WITHHELD] {paper_hdr(r)} | mods={oc.get('omics_modalities')} | das={oc.get('das_snippet','')[:180]}")

TRIAGE_TXT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {TRIAGE_TXT} ({len(lines)} lines, {TRIAGE_TXT.stat().st_size:,} bytes)")

#!/usr/bin/env python3
"""Step 4: Merge full_excel_raw_audit.json + part1_zip_extra_audit.json, then perform
exhaustive zero-blind-spot triage and ranking across ALL engines for:
  - Part 1 (Cluster C41: 4 labs)
  - Part 2 (Wave-3 JCI & PLOS Biology)
Also lists every paper where `ef` timed out so we can run fast per-file fallback with zero blind spots.
"""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")

def parse_float_safe(s):
    try:
        return float(str(s).strip())
    except Exception:
        return None

def score_ef_finding(f: dict) -> dict:
    loc = f.get("location") or {}
    met = f.get("metrics") or {}
    ev = f.get("evidence") or {}
    va = ev.get("raw_values_a") or []
    vb = ev.get("raw_values_b") or []
    n_pts = int(met.get("n_points") or met.get("overlap_len") or max(len(va), len(vb)))

    # Count >=2-decimal and >=4-decimal precision & unique non-trivial values
    dec2 = 0
    dec4 = 0
    uniq_a = set()
    for x in va:
        sx = str(x).strip()
        fv = parse_float_safe(sx)
        if fv is not None:
            uniq_a.add(round(fv, 6))
        if "." in sx and "e" not in sx.lower():
            frac = sx.split(".")[1].rstrip("0")
            if len(frac) >= 2:
                dec2 += 1
            if len(frac) >= 4:
                dec4 += 1

    # Detect category
    sub = str(f.get("sub_type") or f.get("subtype") or f.get("pattern") or f.get("category") or f.get("check_name") or "").lower()
    title = str(f.get("title") or f.get("description") or "").lower()
    kind = "exact"
    if "offset" in sub or "offset" in title or (met.get("offset") is not None and abs(float(met.get("offset") or 0)) > 1e-7):
        kind = "offset"
    elif "linear" in sub or "scale" in sub or "linear" in title or (met.get("slope") is not None and abs(float(met.get("slope") or 1) - 1.0) > 1e-4):
        kind = "linear"

    # High-priority score: rewards >=4-decimal & >=2-decimal unique non-trivial vectors, offset/linear, cross-sheet
    cross_sheet = bool(loc.get("cross_sheet") or loc.get("cross_workbook"))
    ha = str(loc.get("header_a") or "")
    hb = str(loc.get("header_b") or "")
    diff_headers = (ha.strip().lower() != hb.strip().lower()) and bool(ha.strip() or hb.strip())

    # Penalize pure-integer tiny counts (e.g. 0,1,2,3) or all-identical constant vectors (len(uniq_a) <= 2)
    if len(uniq_a) <= 2:
        score = -100
    else:
        score = (
            dec4 * 5
            + dec2 * 2.5
            + min(len(uniq_a), 20) * 1.5
            + (15 if kind == "offset" else (12 if kind == "linear" else 6))
            + (10 if cross_sheet else 0)
            + (8 if diff_headers else 0)
            + (min(n_pts, 40) * 0.4)
        )
        # Penalize obvious time/axis/coord/gene-pos headers
        hl = (ha + " " + hb).lower()
        if any(k in hl for k in ["time", "day", "hour", "minute", "sec", "wavelength", "position", "start", "end", "chr", "bin", "bp", "kb", "m/z", "retention", "wavelength", "cycles", "week"]):
            score -= 40

    return {
        "score": round(score, 1),
        "kind": kind,
        "n_pts": n_pts,
        "n_uniq": len(uniq_a),
        "dec2": dec2,
        "dec4": dec4,
        "cross": cross_sheet,
        "file_a": loc.get("file_a") or loc.get("workbook_a") or "",
        "sheet_a": loc.get("sheet_a") or "",
        "range_a": loc.get("range_a") or "",
        "header_a": ha[:45],
        "file_b": loc.get("file_b") or loc.get("workbook_b") or "",
        "sheet_b": loc.get("sheet_b") or "",
        "range_b": loc.get("range_b") or "",
        "header_b": hb[:45],
        "offset": met.get("offset"),
        "slope": met.get("slope"),
        "intercept": met.get("intercept"),
        "r2": met.get("r2"),
        "va": [str(x)[:14] for x in va[:7]],
        "vb": [str(x)[:14] for x in vb[:7]],
        "raw_title": (f.get("title") or f.get("check_name") or "")[:70],
    }

def main():
    main_raw = json.loads((BASE / "results/full_excel_raw_audit.json").read_text(encoding="utf-8"))
    papers = list(main_raw["papers"])
    seen = {(p["cohort"], p["paper_id"]) for p in papers}

    zip_p = BASE / "results/part1_zip_extra_audit.json"
    if zip_p.exists():
        zrows = json.loads(zip_p.read_text(encoding="utf-8"))
        for zr in zrows:
            k = (zr["cohort"], zr["paper_id"])
            if k not in seen:
                papers.append(zr)
                seen.add(k)

    papers.sort(key=lambda x: (x["cohort"], x["bucket"], -(int(x["year"] or 0)), x["paper_id"]))
    (BASE / "results/merged_excel_raw_audit.json").write_text(
        json.dumps({"n_papers": len(papers), "papers": papers}, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    lines = []
    lines.append(f"=== MERGED AUDIT OVERVIEW: {len(papers)} PAPERS, {sum(p['n_files'] for p in papers)} WORKBOOKS ===")
    by_b = defaultdict(lambda: [0, 0])
    for p in papers:
        by_b[f"{p['cohort']}:{p['bucket']}"][0] += 1
        by_b[f"{p['cohort']}:{p['bucket']}"][1] += p["n_files"]
    for bk, (np_, nw_) in sorted(by_b.items()):
        lines.append(f"  {bk}: {np_} papers, {nw_} workbooks")

    # 1. Timeouts / Errors
    lines.append("\n=== 1. PAPERS WITH EF TIMEOUT OR ERRORS ===")
    for p in papers:
        if p["errors"]:
            lines.append(f"  [{p['cohort']}/{p['bucket']}] {p['paper_id']} ({p['journal']} {p['year']}, files={p['n_files']}): {p['errors']}")

    # 2. Non-EF High-Signal Engines (OOXML, RNG L1, Ratio, Tail01, IntPrefixTail, IntraColDup, SEQ6, SYM_TRIP, Chi2)
    lines.append("\n=== 2. HIGH-SIGNAL NON-EF ENGINE HITS (ALL COHORTS) ===")
    for eng in [
        "ooxml_flags", "rng_l1_findings", "ratio_hits", "tail01_hits",
        "int_prefix_tail_hits", "intra_col_dup_hits", "seq6_hits", "sym_trip_hits", "digit_chi2_hits"
    ]:
        hit_papers = [p for p in papers if p.get(eng)]
        lines.append(f"\n--- ENGINE: {eng} ({len(hit_papers)} papers, {sum(len(p[eng]) for p in hit_papers)} hits) ---")
        for p in hit_papers:
            lines.append(f"  [{p['cohort']}/{p['bucket']}] {p['paper_id']} (PMID={p['pmid']}, {p['journal']} {p['year']}) -> {len(p[eng])} hits:")
            for h in p[eng][:6]:
                s = json.dumps(h, ensure_ascii=False)
                lines.append(f"    * {s[:280]}")

    # 3. Ranked EF L1 Findings (separate Top lists for Part 1 C41, Part 2 JCI, Part 2 PLOS Biology)
    for grp_name, pred in [
        ("PART 1: CLUSTER C41 (ALL 4 LABS)", lambda p: p["cohort"] == "Part1_C41"),
        ("PART 2: WAVE-3 JCI", lambda p: p["cohort"] == "Part2_Wave3" and p["bucket"] == "JCI"),
        ("PART 2: WAVE-3 PLOS BIOLOGY", lambda p: p["cohort"] == "Part2_Wave3" and p["bucket"] == "PLOS_Biology"),
    ]:
        lines.append(f"\n=== 3. RANKED EF_L1 FINDINGS: {grp_name} ===")
        paper_scored = []
        for p in papers:
            if not pred(p):
                continue
            scored = [score_ef_finding(f) for f in p.get("ef_l1_findings", [])]
            # Keep only meaningful candidates (score >= 18 and dec2 >= 2 or n_uniq >= 5)
            good = [s for s in scored if s["score"] >= 18]
            good.sort(key=lambda x: -x["score"])
            if good:
                paper_scored.append((good[0]["score"], p, good))
        paper_scored.sort(key=lambda x: -x[0])
        lines.append(f"  Papers with score>=18 EF_L1 candidates: {len(paper_scored)}")
        for top_sc, p, good in paper_scored:
            # Summarize top 4 distinct findings per paper (dedup by sheet_a+sheet_b+kind)
            lines.append(
                f"\n  >>> [{p['bucket']}] {p['paper_id']} (PMID={p['pmid']}, {p['journal']} {p['year']}) "
                f"top_score={top_sc} | total_efL1={len(p['ef_l1_findings'])} | good={len(good)}"
            )
            seen_pair = set()
            shown = 0
            for g in good:
                pk = (g["sheet_a"], g["sheet_b"], g["kind"], g["header_a"], g["header_b"])
                if pk in seen_pair:
                    continue
                seen_pair.add(pk)
                extra = ""
                if g["kind"] == "offset":
                    extra = f" off={g['offset']}"
                elif g["kind"] == "linear":
                    extra = f" slope={g['slope']} int={g['intercept']} r2={g['r2']}"
                lines.append(
                    f"      sc={g['score']:5.1f} [{g['kind']:6s}] n={g['n_pts']:3d} u={g['n_uniq']:2d} d2={g['dec2']:2d} d4={g['dec4']:2d}{extra} | "
                    f"{g['file_a']}::{g['sheet_a']}!{g['range_a']}({g['header_a']}) <-> "
                    f"{g['file_b']}::{g['sheet_b']}!{g['range_b']}({g['header_b']})"
                )
                lines.append(f"        A={g['va']} | B={g['vb']}")
                shown += 1
                if shown >= 5:
                    break

    out_txt = BASE / "results/step4_triage_ranked.txt"
    out_txt.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(lines)} lines to {out_txt}")
    # Also print compact summary to stdout
    for l in lines[:85]:
        print(l)

if __name__ == "__main__":
    main()

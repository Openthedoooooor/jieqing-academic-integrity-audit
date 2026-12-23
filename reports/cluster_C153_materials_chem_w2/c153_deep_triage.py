#!/usr/bin/env python3
"""
Cluster C153 — Deep Zero-FP Triage & Evidence Dump
Prints compact, exact raw-cell summaries of top candidates from arm1/arm2 scan_results.json
so the LLM auditor can rigorously distinguish genuine L1 fabrication vs benign stacked plotting / L2 overwrite.
"""
import argparse
import json
import re
from pathlib import Path

BASE = Path.home() / "audit_C153_materials_chem_w2"

def is_obviously_benign_hdr(col_a, col_b):
    both = (col_a + " " + col_b).lower()
    if any(k in both for k in [
        "fit", "model", "sim", "calc", "theo", "baseline", "bg", "bkg",
        "background", "axis", "theta", "wavelength", "wavenumber", "binding energy",
        "raman shift", "energy (ev)", "time (s)", "time (min)", "x_value", "error bar",
        "offset", "stack", "shift", "reference", "ref", "standard", "foil", "blank",
        "ctrl", "control", "bare", "pristine", "unmodified", "lower", "upper", "ci ",
        "percentile", "q25", "q75", "min", "max", "median", "mean", "avg", "average", "std", "sd", "sem"
    ]):
        return True
    return False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", default="arm1")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    res_path = BASE / f"{args.prefix}_scan_results.json"
    results = json.loads(res_path.read_text(encoding="utf-8"))
    print(f"=== DEEP TRIAGE: {args.prefix} ({len(results)} papers) ===")
    lines = []
    high_prio = []
    for r in sorted(results, key=lambda x: x["top_score"], reverse=True):
        if not r["findings"]:
            continue
        kept = []
        for f in r["findings"]:
            t = f["type"]
            # Always keep suspicious_formula, comment_alert, constant_ratio (non-round), constant_offset_shift (high dp or large n), affine_1d, exact_block_copy, exact_midpoint_triplet
            if t == "constant_ratio" and f.get("is_round_scale"):
                continue
            if t == "decimal_tail_lock":
                # often XRD/XPS integer-shifted stacked plotting; still note if high dp AND small n
                kept.append(f)
            else:
                kept.append(f)
        if not kept:
            continue
        # Prioritize non-decimal_tail_lock findings
        top_f = sorted(kept, key=lambda x: (
            0 if x["type"] in ("constant_ratio", "constant_offset_shift", "exact_block_copy", "exact_midpoint_triplet", "affine_1d", "suspicious_formula", "comment_alert") else 1,
            -x["score"]
        ))[0]
        benign_hint = is_obviously_benign_hdr(top_f.get("col_a",""), top_f.get("col_b",""))
        high_prio.append((r, kept, top_f, benign_hint))

    for r, kept, top_f, bh in high_prio:
        tag = "[BENIGN_HDR?]" if bh else "[CHECK!]"
        print(f"\n{tag} {r['doi']} | {r['journal']} ({r['year']}) | {r['pi_name']} ({r['institution']}) | role={r['author_role']} | arm={r['arm']}")
        print(f"  title: {r['title'][:100]}")
        print(f"  workbooks={r['n_workbooks']} | total_findings={r['n_findings']} | is_oa={r['is_oa']}")
        seen_t = set()
        shown = 0
        for f in kept:
            key = (f["type"], f.get("workbook",""), f.get("sheet",""))
            if key in seen_t:
                continue
            seen_t.add(key)
            print(f"    - {f['type']} (score={f['score']:.1f}, <f>={f.get('formula_count','?')}): {f.get('workbook')} [{f.get('sheet')}] | {f.get('col_a')} vs {f.get('col_b')} | {f.get('detail')}")
            shown += 1
            if shown >= 5:
                break

if __name__ == "__main__":
    main()

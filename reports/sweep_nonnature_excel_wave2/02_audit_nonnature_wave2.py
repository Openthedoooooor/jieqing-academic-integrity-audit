#!/usr/bin/env python3
"""Stage 2: Full Multi-Weapon L1 Excel Forensics Battery for Non-Nature Flagship Wave-2 Sweep.

Runs ALL battle-tested L1 weapons across every harvested .xlsx/.xlsm/.xls workbook (parallelized via multiprocessing):
  1. v1.1 `excel_forensics.py` (vertical + horizontal 3-tier exact / constant-offset / linear + workbook structure)
  2. `formula_rng_hunter/excel_formula_rng_hunter.py` (F1-F6: RNG <f>, perturbation formulas, hidden/veryHidden sheets,
     comments, post-paste uniform jitter / constant-CV, SEQ6 with k/81 & k/162 rational guard, SYM_TRIP; supports .xlsx + .xls!)
  3. `s3_wave2_audit.py` Engine 4+5: Constant-multiplier replicate scaling (B = k*A), 0.1-tail perturbation, SEQ6, SYM_TRIP
  4. Engine 4c (NEW Killer Upgrade): Integer-Prefix / Hundreds-Digit Decimal-Tail-Preserving Edit Detector
     (catches e.g. 123.45 -> 223.45 or 12.345 -> 13.345 where exact >=2-decimal fractional tails match across >=4 rows
     even when leading integers/hundreds digits differ!)
  5. Engine 6: Keyboard-Digit Chi-Square Uniformity Detector on non-integer decimal sheets (>=50 unique multi-decimal values,
     guarding against rational k/81, k/162 grids & formulas)
  6. Raw OOXML `<f>` / hidden sheets / comments direct ZIP inspector!

Runs on R2 with `/home/auditor/10T3/paper_audit/vector_excel/venv/bin/python` (per-paper wall timeout 90s).
"""

from __future__ import annotations

import json
import math
import multiprocessing as mp
import os
import re
import signal
import sys
import time
import warnings
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from xml.etree import ElementTree as ET

import numpy as np
from scipy import stats

warnings.filterwarnings("ignore")

# Read-only imports of verified R2 engines!
sys.path.insert(0, "/home/auditor/10T3/paper_audit")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/formula_rng_hunter")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/s3_fast_feeder_wave2")

from vector_excel import excel_forensics  # noqa: E402
import excel_formula_rng_hunter as rng_hunter  # noqa: E402
import s3_wave2_audit as w2_eng  # noqa: E402

WORK = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2")
RES_DIR = WORK / "results"

SUMMARY_STAT_HEADER_RE = re.compile(
    r"(?:^|\b)(?:mean|avg|average|sd|sem|std|stdev|se|median|min|max|sum|total|fold|fc|log2|"
    r"pval|p[-_\s]?val|padj|fdr|qval|stat|t[-_\s]?val|z[-_\s]?score|ratio|percent|pct|%|"
    r"time|day|hour|min|sec|wavelength|nm|mz|m/z|rt|retention|coord|chr|start|end|pos|index|rank)(?:\b|$)",
    re.I,
)


class _WallTimeout(Exception):
    pass


def _alarm_handler(signum, frame):
    raise _WallTimeout("Per-paper wall timeout exceeded")


def detect_int_prefix_tail_edits_and_digit_chi2(xlsx_path: Path) -> Dict[str, Any]:
    """
    Engine 4c: Integer-prefix / hundreds-digit decimal-tail-preserving edit detector
               (catches B - A = exact non-zero integer or exact 0.1 multiple across >=4 multi-decimal cells!)
    Engine 6:  Keyboard-digit chi-square test on final non-zero digit of multi-decimal literal values
               (guarded against k/81, k/162 rational grids & formulas).
    """
    out: Dict[str, Any] = {"int_prefix_tail_hits": [], "digit_chi2_hits": [], "error": None}
    try:
        wb = excel_forensics._parse_xlsx_xml(xlsx_path)

        # --- Engine 6: Keyboard-digit chi2 on non-formula >=2-decimal literals per sheet ---
        for sheet in wb["sheets"]:
            sname = sheet["name"]
            cells = sheet["cells"]
            raw_num_cells: List[Tuple[str, str, float]] = []
            last_digits: List[int] = []
            uniq_vals: set = set()
            for coord, crec in cells.items():
                if crec.formula:
                    continue
                if crec.num_val is None or not math.isfinite(crec.num_val):
                    continue
                rs = (crec.raw_value or "").strip()
                raw_num_cells.append((coord, rs, float(crec.num_val)))
                if "." not in rs or "e" in rs.lower():
                    continue
                frac = rs.split(".")[1].rstrip("0")
                if len(frac) < 2 or len(frac) > 4:
                    continue  # Focus on 2-4 decimal human-typed measurements (not raw 15-digit IEEE floats!)
                v_round = round(float(crec.num_val), 6)
                if v_round in uniq_vals:
                    continue
                uniq_vals.add(v_round)
                d = int(frac[-1])
                if 1 <= d <= 9:
                    last_digits.append(d)

            if len(last_digits) >= 60:
                # Guard against rational k/81 or k/162 grids!
                if rng_hunter._sheet_is_rational_81_grid(raw_num_cells):
                    continue
                obs = np.array([last_digits.count(d) for d in range(1, 10)], dtype=np.float64)
                exp = np.full(9, len(last_digits) / 9.0, dtype=np.float64)
                chi2_val, p_val = stats.chisquare(obs, exp)
                cramers_v = math.sqrt(float(chi2_val) / (len(last_digits) * 8.0))
                if p_val < 1e-7 and cramers_v >= 0.25:
                    out["digit_chi2_hits"].append({
                        "kind": "keyboard_digit_chi2",
                        "file": xlsx_path.name,
                        "sheet": sname,
                        "n_unique_2to4dec_cells": len(last_digits),
                        "chi2": round(float(chi2_val), 3),
                        "p_value": float(p_val),
                        "cramers_v": round(cramers_v, 4),
                        "digit_counts_1_to_9": {str(d): int(obs[d - 1]) for d in range(1, 10)},
                    })

        # --- Engine 4c: Integer-prefix / hundreds-digit decimal-tail-preserving edit detector ---
        col_segs = excel_forensics._extract_numeric_segments([wb])
        row_segs = excel_forensics._extract_horizontal_row_segments([wb])

        for orient, segs in (("col", col_segs), ("row", row_segs)):
            by_sheet: Dict[str, List[Any]] = defaultdict(list)
            for s in segs:
                if len(s.values) < 4 or len(s.values) > 400:
                    continue
                if all(s.has_formulas):
                    continue
                if SUMMARY_STAT_HEADER_RE.search(s.header or ""):
                    continue
                if excel_forensics.is_benign_sequence(s.values, s.raw_strings, s.header):
                    continue
                # Require >= 2 decimal places on at least 50% of entries!
                dec2_cnt = sum(
                    1 for rs in s.raw_strings
                    if "." in rs and "e" not in rs.lower() and len(rs.split(".")[1].rstrip("0")) >= 2
                )
                if dec2_cnt >= max(4, int(len(s.values) * 0.5)):
                    by_sheet[s.sheet_name].append(s)

            for sname, s_list in by_sheet.items():
                if len(s_list) < 2 or len(out["int_prefix_tail_hits"]) >= 30:
                    continue
                # Compare pairs of same-length segments within the sheet (cap at 40 segments/sheet)
                s_list = s_list[:40]
                for i in range(len(s_list)):
                    for j in range(i + 1, len(s_list)):
                        s1, s2 = s_list[i], s_list[j]
                        if len(s1.values) != len(s2.values):
                            continue
                        n = len(s1.values)
                        a, b = s1.values, s2.values
                        diffs = b - a
                        # Count indices where a[k] != b[k], both have >=2 decimal places, AND (b[k]-a[k]) is an exact integer (e.g. +100, -100, +1, +10)
                        int_edit_idxs = []
                        for k in range(n):
                            if abs(diffs[k]) < 1e-6:
                                continue
                            rs_a, rs_b = s1.raw_strings[k], s2.raw_strings[k]
                            if "." not in rs_a or "." not in rs_b or "e" in rs_a.lower() or "e" in rs_b.lower():
                                continue
                            fa = rs_a.split(".")[1].rstrip("0")
                            fb = rs_b.split(".")[1].rstrip("0")
                            if len(fa) >= 2 and fa == fb and abs(diffs[k] - round(diffs[k])) < 1e-5:
                                int_edit_idxs.append(k)
                        if len(int_edit_idxs) >= 4:
                            # Ensure non-constant values & distinct fractional tails (avoid e.g. all .25/.50/.75 rational grid!)
                            tails = {s1.raw_strings[k].split(".")[1].rstrip("0") for k in int_edit_idxs}
                            if len(tails) >= 3:
                                deltas = [int(round(float(diffs[k]))) for k in int_edit_idxs]
                                out["int_prefix_tail_hits"].append({
                                    "kind": "integer_prefix_decimal_tail_edit",
                                    "orientation": orient,
                                    "file": xlsx_path.name,
                                    "sheet": sname,
                                    "range_a": s1.cell_range(0, n),
                                    "header_a": s1.header,
                                    "range_b": s2.cell_range(0, n),
                                    "header_b": s2.header,
                                    "matched_tail_cells": len(int_edit_idxs),
                                    "total_len": n,
                                    "unique_decimal_tails": len(tails),
                                    "integer_deltas": deltas[:12],
                                    "values_a": [s1.raw_strings[k] for k in int_edit_idxs[:10]],
                                    "values_b": [s2.raw_strings[k] for k in int_edit_idxs[:10]],
                                })
    except Exception as exc:
        out["error"] = str(exc)[:200]
    return out


def audit_one_paper(task: Tuple[str, Dict[str, Any], List[Dict[str, Any]]]) -> Dict[str, Any]:
    pmcid, pmeta, file_recs = task
    t0 = time.time()
    signal.signal(signal.SIGALRM, _alarm_handler)
    signal.alarm(90)

    res: Dict[str, Any] = {
        "pmcid": pmcid,
        "pmid": pmeta.get("pmid", ""),
        "doi": pmeta.get("doi", ""),
        "journal": pmeta.get("journal", ""),
        "journal_tier": pmeta.get("journal_tier", 3),
        "pub_year": pmeta.get("pub_year", 0),
        "nsfc_jieqing_grants": pmeta.get("nsfc_jieqing_grants", []),
        "last_author": pmeta.get("last_author", ""),
        "title": pmeta.get("title", ""),
        "n_files": len(file_recs),
        "xlsx_files": [],
        "xls_files": [],
        "ef_l1_findings": [],
        "ef_l2_findings": [],
        "rng_l1_findings": [],
        "rng_l2_findings": [],
        "ratio_hits": [],
        "tail01_hits": [],
        "seq6_hits": [],
        "sym_trip_hits": [],
        "int_prefix_tail_hits": [],
        "digit_chi2_hits": [],
        "ooxml_flags": [],
        "errors": [],
        "elapsed_sec": 0.0,
    }

    try:
        xlsx_paths: List[Path] = []
        xls_paths: List[Path] = []
        for fr in file_recs:
            p = Path(fr["local_path"])
            if not p.exists():
                continue
            if p.suffix.lower() == ".xls":
                xls_paths.append(p)
                res["xls_files"].append(p.name)
            else:
                xlsx_paths.append(p)
                res["xlsx_files"].append(p.name)

        # 1. v1.1 excel_forensics (jointly across all .xlsx/.xlsm of this paper -> catches cross-workbook duplicates too!)
        if xlsx_paths:
            try:
                ef_out = excel_forensics.audit_excel_files(xlsx_paths)
                for f in ef_out.get("findings", []):
                    sev = str(f.get("tier") or f.get("severity") or "").upper()
                    if sev.startswith("L1"):
                        res["ef_l1_findings"].append(f)
                    elif sev.startswith("L2"):
                        res["ef_l2_findings"].append(f)
                # Cap extreme noise if one giant file explodes
                res["ef_l1_findings"] = res["ef_l1_findings"][:50]
                res["ef_l2_findings"] = res["ef_l2_findings"][:30]
            except Exception as exc:
                res["errors"].append(f"ef:{str(exc)[:140]}")

        # 2. Per-workbook engines (formula_rng_hunter F1-F6 + w2_eng 4a/4b/5a/5b + raw OOXML + 4c int-prefix tail + 6 chi2)
        for p in xlsx_paths:
            # 2a. formula_rng_hunter F1-F6
            try:
                rh = rng_hunter.scan_file(str(p))
                for f in rh.get("findings", []):
                    f_dict = f if isinstance(f, dict) else vars(f)
                    sev = str(f_dict.get("severity") or f_dict.get("tier") or "").upper()
                    if sev.startswith("L1"):
                        res["rng_l1_findings"].append({"file": p.name, **f_dict})
                    elif sev.startswith("L2"):
                        res["rng_l2_findings"].append({"file": p.name, **f_dict})
            except Exception as exc:
                res["errors"].append(f"rng({p.name}):{str(exc)[:120]}")

            # 2b. w2_eng Engine 4a/4b/5a/5b (constant ratio, 0.1-tail, SEQ6, SYM_TRIP)
            try:
                rt = w2_eng.detect_ratio_and_tail01_for_workbook(p)
                res["ratio_hits"].extend(rt.get("ratio_hits", [])[:15])
                res["tail01_hits"].extend(rt.get("tail01_hits", [])[:15])
                res["seq6_hits"].extend(rt.get("seq6_hits", [])[:15])
                res["sym_trip_hits"].extend(rt.get("sym_trip_hits", [])[:15])
            except Exception as exc:
                res["errors"].append(f"rt({p.name}):{str(exc)[:120]}")

            # 2c. Raw OOXML scan (<f> RNG, veryHidden, comments)
            try:
                ox = w2_eng.scan_raw_ooxml(p)
                if (
                    ox.get("rng_formulas")
                    or ox.get("suspicious_offset_formulas")
                    or ox.get("hidden_sheets")
                    or ox.get("comments_suspicious")
                ):
                    res["ooxml_flags"].append({"file": p.name, **ox})
            except Exception as exc:
                res["errors"].append(f"ooxml({p.name}):{str(exc)[:120]}")

            # 2d. Engine 4c (int-prefix decimal tail edits) + Engine 6 (keyboard digit chi2)
            try:
                e46 = detect_int_prefix_tail_edits_and_digit_chi2(p)
                res["int_prefix_tail_hits"].extend(e46.get("int_prefix_tail_hits", [])[:15])
                res["digit_chi2_hits"].extend(e46.get("digit_chi2_hits", [])[:10])
            except Exception as exc:
                res["errors"].append(f"e46({p.name}):{str(exc)[:120]}")

        # 3. Legacy .xls via formula_rng_hunter (xlrd if available)
        for p in xls_paths:
            try:
                rh = rng_hunter.scan_file(str(p))
                for f in rh.get("findings", []):
                    f_dict = f if isinstance(f, dict) else vars(f)
                    sev = str(f_dict.get("severity") or f_dict.get("tier") or "").upper()
                    if sev.startswith("L1"):
                        res["rng_l1_findings"].append({"file": p.name, **f_dict})
                    elif sev.startswith("L2"):
                        res["rng_l2_findings"].append({"file": p.name, **f_dict})
            except Exception as exc:
                res["errors"].append(f"xls({p.name}):{str(exc)[:120]}")

    except _WallTimeout:
        res["errors"].append("WALL_TIMEOUT_90S")
    except Exception as exc:
        res["errors"].append(f"FATAL:{str(exc)[:140]}")
    finally:
        signal.alarm(0)
        res["elapsed_sec"] = round(time.time() - t0, 2)

    return res


def main() -> None:
    t0 = time.time()
    manifest = json.loads((RES_DIR / "harvest_manifest.json").read_text(encoding="utf-8"))
    by_pmc: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for f in manifest["files"]:
        by_pmc[f["pmcid"]].append(f)

    tasks = [(pc, manifest["papers"][pc], by_pmc[pc]) for pc in sorted(by_pmc.keys()) if pc in manifest["papers"]]
    print(f"[Stage 2] Auditing {len(tasks)} untouched unflagged non-Nature papers ({len(manifest['files'])} Excel files) using 8 worker processes...", flush=True)

    results: List[Dict[str, Any]] = []
    done = 0
    with mp.Pool(processes=8) as pool:
        for r in pool.imap_unordered(audit_one_paper, tasks):
            done += 1
            results.append(r)
            tot_hits = (
                len(r["ef_l1_findings"])
                + len(r["rng_l1_findings"])
                + len(r["ratio_hits"])
                + len(r["tail01_hits"])
                + len(r["seq6_hits"])
                + len(r["sym_trip_hits"])
                + len(r["int_prefix_tail_hits"])
                + len(r["digit_chi2_hits"])
                + len(r["ooxml_flags"])
            )
            if tot_hits > 0 or done % 20 == 0 or done == len(tasks):
                print(
                    f"  [{done:03d}/{len(tasks)}] {r['pmcid']} ({r['journal'][:26]}, {r['pub_year']}) | "
                    f"files={r['n_files']} | efL1={len(r['ef_l1_findings'])} rngL1={len(r['rng_l1_findings'])} "
                    f"ratio={len(r['ratio_hits'])} t01={len(r['tail01_hits'])} intTail={len(r['int_prefix_tail_hits'])} "
                    f"seq6={len(r['seq6_hits'])} sym={len(r['sym_trip_hits'])} chi2={len(r['digit_chi2_hits'])} "
                    f"ooxml={len(r['ooxml_flags'])} | {r['elapsed_sec']}s",
                    flush=True,
                )

    results.sort(key=lambda r: (r["journal_tier"], -(r["pub_year"] or 0), r["pmcid"]))

    # Build raw triage summary
    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "papers_audited": len(results),
        "total_excel_files_audited": sum(r["n_files"] for r in results),
        "xlsx_files_audited": sum(len(r["xlsx_files"]) for r in results),
        "xls_files_audited": sum(len(r["xls_files"]) for r in results),
        "papers_with_any_l1_candidate": sum(
            1 for r in results
            if any(
                len(r[k]) > 0
                for k in (
                    "ef_l1_findings", "rng_l1_findings", "ratio_hits", "tail01_hits",
                    "seq6_hits", "sym_trip_hits", "int_prefix_tail_hits", "digit_chi2_hits", "ooxml_flags"
                )
            )
        ),
        "raw_hit_counts": {
            "ef_l1": sum(len(r["ef_l1_findings"]) for r in results),
            "ef_l2": sum(len(r["ef_l2_findings"]) for r in results),
            "rng_l1": sum(len(r["rng_l1_findings"]) for r in results),
            "rng_l2": sum(len(r["rng_l2_findings"]) for r in results),
            "ratio_hits": sum(len(r["ratio_hits"]) for r in results),
            "tail01_hits": sum(len(r["tail01_hits"]) for r in results),
            "seq6_hits": sum(len(r["seq6_hits"]) for r in results),
            "sym_trip_hits": sum(len(r["sym_trip_hits"]) for r in results),
            "int_prefix_tail_hits": sum(len(r["int_prefix_tail_hits"]) for r in results),
            "digit_chi2_hits": sum(len(r["digit_chi2_hits"]) for r in results),
            "ooxml_flags": sum(len(r["ooxml_flags"]) for r in results),
        },
        "papers_with_errors": sum(1 for r in results if r["errors"]),
    }

    out_raw = RES_DIR / "wave2_raw_audit.json"
    out_raw.write_text(json.dumps({"summary": summary, "papers": results}, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== STAGE 2 RAW AUDIT SUMMARY ===", flush=True)
    print(json.dumps(summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

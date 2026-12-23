#!/usr/bin/env python3
"""Step 3: Full Multi-Weapon L1 Excel Forensics Battery for Cluster C41 (Part 1) + JCI/PLOSB Wave-3 (Part 2).

Runs ALL battle-tested L1 weapons on 8 CPU cores on R2 (strictly read-only reuse of shared engines):
  1. v1.1 `excel_forensics.py` (vertical + horizontal 3-tier exact / constant-offset / linear + cross-workbook)
  2. `excel_formula_rng_hunter.py` (F1-F6 with k/81, k/162 rational guard; handles .xlsx and .xls)
  3. `s3_wave2_audit.py`: constant-multiplier replicate scaling (`B = k*A`), 0.1-tail perturbation, SEQ6, SYM_TRIP
  4. Engine 4c: Integer-prefix / hundreds-digit / 0.1-digit decimal-tail-preserving edit detector
  5. Engine 4d: Intra-column high-precision duplicate padding detector (catches PMC10801921-style column padding!)
  6. Engine 6:  Keyboard-digit chi-square uniformity detector on 2-4 decimal literal values (guarded against k/81, k/162)
  7. Raw OOXML: Direct ZIP/XML scan for RNG formulas, offset/scale formulas, hidden sheets, non-Metascape comments, external links.
"""

from __future__ import annotations

import json
import math
import multiprocessing as mp
import re
import signal
import sys
import time
import warnings
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
from scipy import stats

warnings.filterwarnings("ignore")

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/formula_rng_hunter")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/s3_fast_feeder_wave2")

from vector_excel import excel_forensics  # noqa: E402
import excel_formula_rng_hunter as rng_hunter  # noqa: E402
import s3_wave2_audit as w2_eng  # noqa: E402

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")

SUMMARY_STAT_HEADER_RE = re.compile(
    r"(?:^|\b)(?:mean|avg|average|sd|sem|std|stdev|se|median|min|max|sum|total|fold|fc|log2|"
    r"pval|p[-_\s]?val|padj|fdr|qval|stat|t[-_\s]?val|z[-_\s]?score|ratio|percent|pct|%|"
    r"time|day|hour|min|sec|wavelength|nm|mz|m/z|rt|retention|coord|chr|start|end|pos|index|rank)(?:\b|$)",
    re.I,
)


class _TO(Exception):
    pass


def _ah(signum, frame):
    raise _TO("Timeout")


def detect_extra_engines_one_xlsx(xlsx_path: Path) -> Dict[str, Any]:
    """Run Engine 4c (int-prefix / 0.1-tail edits), Engine 4d (intra-col high-precision dup padding),
    Engine 6 (keyboard-digit chi2), and Raw OOXML on a single .xlsx."""
    out: Dict[str, Any] = {
        "int_prefix_tail_hits": [],
        "intra_col_dup_hits": [],
        "digit_chi2_hits": [],
        "ooxml_flag": None,
        "error": None,
    }
    signal.signal(signal.SIGALRM, _ah)
    signal.alarm(30)
    try:
        # 1. Raw OOXML
        ox = w2_eng.scan_raw_ooxml(xlsx_path)
        if (
            ox.get("rng_formulas")
            or ox.get("offset_or_scale_formulas")
            or ox.get("hidden_sheets")
            or ox.get("comments_non_metascape")
            or ox.get("external_links")
        ):
            out["ooxml_flag"] = {"file": xlsx_path.name, **ox}

        # 2. Parse XML cells once
        wb = excel_forensics._parse_xlsx_xml(xlsx_path)

        # Engine 6: Keyboard-digit chi2
        for sheet in wb["sheets"]:
            sname = sheet["name"]
            cells = sheet["cells"]
            raw_num_cells: List[Tuple[str, str, float]] = []
            last_digits: List[int] = []
            uniq_vals: set = set()
            for coord, crec in cells.items():
                if crec.formula:
                    continue
                if crec.float_value is None or not math.isfinite(crec.float_value):
                    continue
                rs = (crec.raw_value_str or "").strip()
                raw_num_cells.append((str(coord), rs, float(crec.float_value)))
                if "." not in rs or "e" in rs.lower():
                    continue
                frac = rs.split(".")[1].rstrip("0")
                if len(frac) < 2 or len(frac) > 4:
                    continue
                vr = round(float(crec.float_value), 6)
                if vr in uniq_vals:
                    continue
                uniq_vals.add(vr)
                d = int(frac[-1])
                if 1 <= d <= 9:
                    last_digits.append(d)

            if len(last_digits) >= 60:
                if rng_hunter._sheet_is_rational_81_grid(raw_num_cells):
                    continue
                obs = np.array([last_digits.count(d) for d in range(1, 10)], dtype=np.float64)
                exp = np.full(9, len(last_digits) / 9.0, dtype=np.float64)
                chi2_val, p_val = stats.chisquare(obs, exp)
                cramers_v = math.sqrt(float(chi2_val) / (len(last_digits) * 8.0))
                # Skip 25fps even-only video tracking (all odd counts == 0 and even counts > 0)
                odd_sum = int(obs[0] + obs[2] + obs[4] + obs[6] + obs[8])
                if odd_sum == 0:
                    continue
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

        # Extract numeric segments for Engine 4c and Engine 4d
        col_segs = excel_forensics._extract_numeric_segments([wb])
        row_segs = excel_forensics._extract_horizontal_row_segments([wb])

        # Engine 4d: Intra-column high-precision duplicate padding (PMC10801921 signature!)
        for s in col_segs:
            n = len(s.values)
            if n < 8 or n > 250:
                continue
            if all(s.has_formulas):
                continue
            if SUMMARY_STAT_HEADER_RE.search(s.header or ""):
                continue
            if excel_forensics.is_benign_sequence(s.values, s.raw_strings, s.header):
                continue
            # Count exact duplicates among non-formula >=4-decimal non-zero floats (very low chance collision!)
            hp_vals = []
            for k in range(n):
                if s.has_formulas[k]:
                    continue
                rs = s.raw_strings[k]
                v = float(s.values[k])
                if abs(v) < 1e-9 or "." not in rs or "e" in rs.lower():
                    continue
                frac = rs.split(".")[1].rstrip("0")
                if len(frac) >= 4:
                    hp_vals.append((round(v, 8), rs))
            if len(hp_vals) >= 8:
                cnt = Counter(x[0] for x in hp_vals)
                extra_dups = sum(c - 1 for c in cnt.values() if c >= 2)
                n_distinct_duped = sum(1 for c in cnt.values() if c >= 2)
                # Require >=4 extra duplicate cells from >=3 distinct high-precision values (avoids single plateau/LOD!)
                if extra_dups >= 4 and n_distinct_duped >= 3 and len(cnt) >= 5:
                    # Check not on uniform quantization grid (like pixel step): check min non-zero diff
                    uniq_sorted = sorted(cnt.keys())
                    diffs = [uniq_sorted[i+1] - uniq_sorted[i] for i in range(len(uniq_sorted)-1)]
                    # Check if ratios of diffs are small integers (pixel grid)
                    min_d = min(d for d in diffs if d > 1e-7) if any(d > 1e-7 for d in diffs) else 0.0
                    is_grid = False
                    if min_d > 0:
                        rem_ok = sum(1 for d in diffs if abs(d / min_d - round(d / min_d)) < 0.015)
                        if rem_ok >= len(diffs) * 0.85:
                            is_grid = True
                    if not is_grid and len(out["intra_col_dup_hits"]) < 20:
                        top_dups = [(k, c) for k, c in cnt.most_common(6) if c >= 2]
                        out["intra_col_dup_hits"].append({
                            "kind": "intra_column_high_precision_dup",
                            "file": xlsx_path.name,
                            "sheet": s.sheet_name,
                            "range": s.cell_range(0, n),
                            "header": s.header,
                            "n_total": n,
                            "n_hp_vals": len(hp_vals),
                            "extra_dup_cells": extra_dups,
                            "distinct_duped_values": n_distinct_duped,
                            "top_dups": top_dups,
                        })

        # Engine 4c: Integer-prefix / hundreds-digit / 0.1-digit decimal-tail-preserving edits
        for orient, segs in (("col", col_segs), ("row", row_segs)):
            by_sheet: Dict[str, List[Any]] = defaultdict(list)
            for s in segs:
                if len(s.values) < 4 or len(s.values) > 300:
                    continue
                if all(s.has_formulas):
                    continue
                if SUMMARY_STAT_HEADER_RE.search(s.header or ""):
                    continue
                if excel_forensics.is_benign_sequence(s.values, s.raw_strings, s.header):
                    continue
                dec2_cnt = sum(
                    1 for rs in s.raw_strings
                    if "." in rs and "e" not in rs.lower() and len(rs.split(".")[1].rstrip("0")) >= 2
                )
                if dec2_cnt >= max(4, int(len(s.values) * 0.5)):
                    by_sheet[s.sheet_name].append(s)

            for sname, s_list in by_sheet.items():
                if len(s_list) < 2 or len(out["int_prefix_tail_hits"]) >= 25:
                    continue
                s_list = s_list[:35]
                for i in range(len(s_list)):
                    for j in range(i + 1, len(s_list)):
                        s1, s2 = s_list[i], s_list[j]
                        if len(s1.values) != len(s2.values):
                            continue
                        n = len(s1.values)
                        a, b = s1.values, s2.values
                        diffs = b - a
                        int_idxs, t01_idxs = [], []
                        for k in range(n):
                            if abs(diffs[k]) < 1e-6:
                                continue
                            rsa, rsb = s1.raw_strings[k], s2.raw_strings[k]
                            if "." not in rsa or "." not in rsb or "e" in rsa.lower() or "e" in rsb.lower():
                                continue
                            fa = rsa.split(".")[1].rstrip("0")
                            fb = rsb.split(".")[1].rstrip("0")
                            if len(fa) >= 2 and fa == fb and abs(diffs[k] - round(diffs[k])) < 1e-5:
                                int_idxs.append(k)
                            elif len(fa) >= 3 and len(fb) >= 3 and fa[1:] == fb[1:] and abs(diffs[k] * 10.0 - round(diffs[k] * 10.0)) < 1e-4:
                                t01_idxs.append(k)
                        for mode_name, idxs in (("int_prefix_tail_edit", int_idxs), ("tenth_digit_tail_edit", t01_idxs)):
                            if len(idxs) >= 4:
                                tails = {s1.raw_strings[k].split(".")[1].rstrip("0") for k in idxs}
                                if len(tails) >= 3:
                                    deltas = [round(float(diffs[k]), 4) for k in idxs]
                                    out["int_prefix_tail_hits"].append({
                                        "kind": mode_name,
                                        "orientation": orient,
                                        "file": xlsx_path.name,
                                        "sheet": sname,
                                        "range_a": s1.cell_range(0, n),
                                        "header_a": s1.header,
                                        "range_b": s2.cell_range(0, n),
                                        "header_b": s2.header,
                                        "matched_tail_cells": len(idxs),
                                        "total_len": n,
                                        "unique_decimal_tails": len(tails),
                                        "deltas": deltas[:12],
                                        "values_a": [s1.raw_strings[k] for k in idxs[:10]],
                                        "values_b": [s2.raw_strings[k] for k in idxs[:10]],
                                    })
    except _TO:
        out["error"] = "EXTRA_TIMEOUT_30S"
    except Exception as exc:
        out["error"] = str(exc)[:180]
    finally:
        signal.alarm(0)
    return out


def audit_one_paper(task: Dict[str, Any]) -> Dict[str, Any]:
    t0 = time.time()
    res: Dict[str, Any] = {
        "cohort": task["cohort"],
        "bucket": task["bucket"],
        "paper_id": task["paper_id"],
        "pmid": task["pmid"],
        "pmcid": task["pmcid"],
        "doi": task["doi"],
        "journal": task["journal"],
        "year": task["year"],
        "title": task["title"],
        "n_files": len(task["files"]),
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
        "intra_col_dup_hits": [],
        "digit_chi2_hits": [],
        "ooxml_flags": [],
        "errors": [],
        "elapsed_sec": 0.0,
    }

    xlsx_paths: List[Path] = []
    xls_paths: List[Path] = []
    for f in task["files"]:
        p = Path(f["path"])
        if not p.exists():
            continue
        if p.suffix.lower() == ".xls":
            xls_paths.append(p)
            res["xls_files"].append(p.name)
        else:
            xlsx_paths.append(p)
            res["xlsx_files"].append(p.name)

    # 1. v1.1 excel_forensics (isolated 65s alarm so timeouts don't kill other engines!)
    if xlsx_paths:
        signal.signal(signal.SIGALRM, _ah)
        signal.alarm(65)
        try:
            ef_out = excel_forensics.audit_excel_files(xlsx_paths)
            for f in ef_out.get("findings", []):
                sev = str(f.get("tier") or f.get("severity") or "").upper()
                if sev.startswith("L1"):
                    res["ef_l1_findings"].append(f)
                elif sev.startswith("L2"):
                    res["ef_l2_findings"].append(f)
            res["ef_l1_findings"] = res["ef_l1_findings"][:60]
            res["ef_l2_findings"] = res["ef_l2_findings"][:30]
        except _TO:
            res["errors"].append("ef:TIMEOUT_65S")
        except Exception as exc:
            res["errors"].append(f"ef:{str(exc)[:140]}")
        finally:
            signal.alarm(0)

    # 2. Per-workbook engines
    for p in xlsx_paths:
        # 2a. formula_rng_hunter F1-F6
        signal.signal(signal.SIGALRM, _ah)
        signal.alarm(30)
        try:
            rh = rng_hunter.scan_file(str(p))
            for f in rh.get("findings", []):
                f_dict = f if isinstance(f, dict) else vars(f)
                sev = str(f_dict.get("severity") or f_dict.get("tier") or "").upper()
                if sev.startswith("L1"):
                    res["rng_l1_findings"].append({"file": p.name, **f_dict})
                elif sev.startswith("L2"):
                    res["rng_l2_findings"].append({"file": p.name, **f_dict})
        except _TO:
            res["errors"].append(f"rng({p.name}):TIMEOUT_30S")
        except Exception as exc:
            res["errors"].append(f"rng({p.name}):{str(exc)[:120]}")
        finally:
            signal.alarm(0)

        # 2b. w2_eng Engine 4a/4b/5a/5b
        signal.signal(signal.SIGALRM, _ah)
        signal.alarm(30)
        try:
            rt = w2_eng.detect_ratio_and_tail01_for_workbook(p)
            res["ratio_hits"].extend(rt.get("ratio_hits", [])[:15])
            res["tail01_hits"].extend(rt.get("tail01_hits", [])[:15])
            res["seq6_hits"].extend(rt.get("seq6_hits", [])[:15])
            res["sym_trip_hits"].extend(rt.get("sym_trip_hits", [])[:15])
        except _TO:
            res["errors"].append(f"rt({p.name}):TIMEOUT_30S")
        except Exception as exc:
            res["errors"].append(f"rt({p.name}):{str(exc)[:120]}")
        finally:
            signal.alarm(0)

        # 2c. Extra engines (4c, 4d, 6, Raw OOXML)
        e_out = detect_extra_engines_one_xlsx(p)
        res["int_prefix_tail_hits"].extend(e_out["int_prefix_tail_hits"][:15])
        res["intra_col_dup_hits"].extend(e_out["intra_col_dup_hits"][:15])
        res["digit_chi2_hits"].extend(e_out["digit_chi2_hits"][:10])
        if e_out["ooxml_flag"]:
            res["ooxml_flags"].append(e_out["ooxml_flag"])
        if e_out["error"]:
            res["errors"].append(f"extra({p.name}):{e_out['error']}")

    # 3. Legacy .xls via formula_rng_hunter
    for p in xls_paths:
        signal.signal(signal.SIGALRM, _ah)
        signal.alarm(25)
        try:
            rh = rng_hunter.scan_file(str(p))
            for f in rh.get("findings", []):
                f_dict = f if isinstance(f, dict) else vars(f)
                sev = str(f_dict.get("severity") or f_dict.get("tier") or "").upper()
                if sev.startswith("L1"):
                    res["rng_l1_findings"].append({"file": p.name, **f_dict})
                elif sev.startswith("L2"):
                    res["rng_l2_findings"].append({"file": p.name, **f_dict})
        except _TO:
            res["errors"].append(f"xls({p.name}):TIMEOUT_25S")
        except Exception as exc:
            res["errors"].append(f"xls({p.name}):{str(exc)[:120]}")
        finally:
            signal.alarm(0)

    res["elapsed_sec"] = round(time.time() - t0, 2)
    return res


def main():
    t0 = time.time()
    p1 = json.loads((BASE / "metadata/part1_harvest_manifest.json").read_text(encoding="utf-8"))
    p2 = json.loads((BASE / "metadata/part2_harvest_manifest.json").read_text(encoding="utf-8"))

    tasks = []
    for r in p1:
        if r["xlsx_files"]:
            tasks.append({
                "cohort": "Part1_C41",
                "bucket": r["lab_id"],
                "paper_id": r["pmcid"] if r["pmcid"] else f"PMID_{r['pmid']}",
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "journal": r["journal"],
                "year": r["year"],
                "title": r["title"],
                "files": r["xlsx_files"],
            })

    for jkey, d in p2.items():
        for r in d["papers"]:
            if r["xlsx_files"]:
                tasks.append({
                    "cohort": "Part2_Wave3",
                    "bucket": jkey,
                    "paper_id": r["pmcid"],
                    "pmid": r["pmid"],
                    "pmcid": r["pmcid"],
                    "doi": r["doi"],
                    "journal": r["journal"],
                    "year": r["year"],
                    "title": r["title"],
                    "files": r["xlsx_files"],
                })

    n_files = sum(len(t["files"]) for t in tasks)
    print(f"[Step 3] Auditing {len(tasks)} papers ({n_files} Excel workbooks) across Part 1 + Part 2 on 8 cores...", flush=True)

    results = []
    done = 0
    with mp.Pool(processes=8) as pool:
        for r in pool.imap_unordered(audit_one_paper, tasks):
            done += 1
            results.append(r)
            tot = sum(len(r[k]) for k in (
                "ef_l1_findings", "rng_l1_findings", "ratio_hits", "tail01_hits",
                "seq6_hits", "sym_trip_hits", "int_prefix_tail_hits", "intra_col_dup_hits",
                "digit_chi2_hits", "ooxml_flags"
            ))
            if tot > 0 or done % 20 == 0 or done == len(tasks):
                print(
                    f"  [{done:03d}/{len(tasks)}] {r['cohort']}/{r['bucket']} {r['paper_id']} ({r['journal'][:20]}, {r['year']}) "
                    f"f={r['n_files']} | efL1={len(r['ef_l1_findings'])} rngL1={len(r['rng_l1_findings'])} "
                    f"rat={len(r['ratio_hits'])} t01={len(r['tail01_hits'])} int={len(r['int_prefix_tail_hits'])} "
                    f"icDup={len(r['intra_col_dup_hits'])} seq={len(r['seq6_hits'])} sym={len(r['sym_trip_hits'])} "
                    f"chi2={len(r['digit_chi2_hits'])} ox={len(r['ooxml_flags'])} err={len(r['errors'])} | {r['elapsed_sec']}s",
                    flush=True,
                )

    results.sort(key=lambda x: (x["cohort"], x["bucket"], -(int(x["year"] or 0)), x["paper_id"]))

    by_bucket = defaultdict(lambda: {"papers": 0, "workbooks": 0, "papers_with_cand": 0})
    for r in results:
        b = by_bucket[f"{r['cohort']}:{r['bucket']}"]
        b["papers"] += 1
        b["workbooks"] += r["n_files"]
        if any(len(r[k]) > 0 for k in (
            "ef_l1_findings", "rng_l1_findings", "ratio_hits", "tail01_hits",
            "seq6_hits", "sym_trip_hits", "int_prefix_tail_hits", "intra_col_dup_hits",
            "digit_chi2_hits", "ooxml_flags"
        )):
            b["papers_with_cand"] += 1

    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_papers_audited": len(results),
        "total_workbooks_audited": sum(r["n_files"] for r in results),
        "by_bucket": dict(by_bucket),
        "raw_hit_counts": {
            k: sum(len(r[k]) for r in results)
            for k in (
                "ef_l1_findings", "ef_l2_findings", "rng_l1_findings", "rng_l2_findings",
                "ratio_hits", "tail01_hits", "seq6_hits", "sym_trip_hits",
                "int_prefix_tail_hits", "intra_col_dup_hits", "digit_chi2_hits", "ooxml_flags"
            )
        },
        "papers_with_errors": sum(1 for r in results if r["errors"]),
    }

    out_p = BASE / "results/full_excel_raw_audit.json"
    out_p.write_text(json.dumps({"summary": summary, "papers": results}, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== STEP 3 RAW AUDIT SUMMARY ===", flush=True)
    print(json.dumps(summary, indent=2, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()

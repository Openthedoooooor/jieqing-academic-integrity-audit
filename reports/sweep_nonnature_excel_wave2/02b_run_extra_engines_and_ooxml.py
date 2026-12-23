#!/usr/bin/env python3
"""Stage 2b: Fast 8-Core Pass of:
  - Engine 4c: Integer-Prefix / Hundreds-Digit / 0.1-Digit Decimal-Tail-Preserving Edit Detector
               (catches 123.45 -> 223.45, 12.345 -> 12.445, PDO#4->PDO#5, hundreds-digit tumor edits!)
  - Engine 6:  Keyboard-Digit Chi-Square Uniformity Detector on 2-4 decimal literal values (guarded against k/81, k/162!)
  - Raw OOXML: Direct ZIP/XML scan for RNG formulas, offset/scale formulas, hidden/veryHidden sheets, and comments!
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
from collections import defaultdict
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

WORK = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2")
RES_DIR = WORK / "results"

SUMMARY_STAT_HEADER_RE = re.compile(
    r"(?:^|\b)(?:mean|avg|average|sd|sem|std|stdev|se|median|min|max|sum|total|fold|fc|log2|"
    r"pval|p[-_\s]?val|padj|fdr|qval|stat|t[-_\s]?val|z[-_\s]?score|ratio|percent|pct|%|"
    r"time|day|hour|min|sec|wavelength|nm|mz|m/z|rt|retention|coord|chr|start|end|pos|index|rank)(?:\b|$)",
    re.I,
)


class _TO(Exception):
    pass


def _ah(s, f):
    raise _TO()


def scan_one_xlsx(task: Tuple[str, str]) -> Dict[str, Any]:
    pmcid, fpath_s = task
    p = Path(fpath_s)
    signal.signal(signal.SIGALRM, _ah)
    signal.alarm(30)
    res: Dict[str, Any] = {
        "pmcid": pmcid,
        "file": p.name,
        "path": fpath_s,
        "int_prefix_tail_hits": [],
        "digit_chi2_hits": [],
        "ooxml_flag": None,
        "error": None,
    }
    try:
        # 1. Raw OOXML scan (exact keys from s3_wave2_audit.scan_raw_ooxml!)
        ox = w2_eng.scan_raw_ooxml(p)
        if (
            ox.get("rng_formulas")
            or ox.get("offset_or_scale_formulas")
            or ox.get("hidden_sheets")
            or ox.get("comments_non_metascape")
            or ox.get("external_links")
        ):
            res["ooxml_flag"] = ox

        # 2. Parse XML cells once
        wb = excel_forensics._parse_xlsx_xml(p)

        # Engine 6: Keyboard-digit chi2 on non-formula 2-4 decimal literal numbers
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
                raw_num_cells.append((coord, rs, float(crec.float_value)))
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
                if p_val < 1e-7 and cramers_v >= 0.25:
                    res["digit_chi2_hits"].append({
                        "kind": "keyboard_digit_chi2",
                        "file": p.name,
                        "sheet": sname,
                        "n_unique_2to4dec_cells": len(last_digits),
                        "chi2": round(float(chi2_val), 3),
                        "p_value": float(p_val),
                        "cramers_v": round(cramers_v, 4),
                        "digit_counts_1_to_9": {str(d): int(obs[d - 1]) for d in range(1, 10)},
                    })

        # Engine 4c: Integer-prefix / hundreds-digit / 0.1-digit decimal-tail-preserving edit detector
        col_segs = excel_forensics._extract_numeric_segments([wb])
        row_segs = excel_forensics._extract_horizontal_row_segments([wb])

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
                if len(s_list) < 2 or len(res["int_prefix_tail_hits"]) >= 25:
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
                        # Case 1: exact integer difference preserving >=2-decimal fractional tail (e.g. +1, +10, +100, -100)
                        # Case 2: exact 0.1-multiple difference preserving >=3-decimal tail (e.g. 12.345 -> 12.445)
                        int_idxs = []
                        t01_idxs = []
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
                                    res["int_prefix_tail_hits"].append({
                                        "kind": mode_name,
                                        "orientation": orient,
                                        "file": p.name,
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
        res["error"] = "TIMEOUT_30S"
    except Exception as exc:
        res["error"] = str(exc)[:180]
    finally:
        signal.alarm(0)
    return res


def main() -> None:
    t0 = time.time()
    manifest = json.loads((RES_DIR / "harvest_manifest.json").read_text(encoding="utf-8"))
    tasks = [
        (f["pmcid"], f["local_path"])
        for f in manifest["files"]
        if Path(f["local_path"]).exists() and not f["local_path"].lower().endswith(".xls")
    ]
    print(f"[Stage 2b] Scanning {len(tasks)} .xlsx workbooks for Engine 4c (int-prefix/0.1-tail), Engine 6 (digit chi2), and Raw OOXML on 8 cores...", flush=True)
    results = []
    with mp.Pool(processes=8) as pool:
        for r in pool.imap_unordered(scan_one_xlsx, tasks):
            results.append(r)

    int_hits = [r for r in results if r["int_prefix_tail_hits"]]
    chi2_hits = [r for r in results if r["digit_chi2_hits"]]
    ox_hits = [r for r in results if r["ooxml_flag"]]
    errs = [r for r in results if r["error"]]

    summary = {
        "elapsed_sec": round(time.time() - t0, 1),
        "xlsx_scanned": len(results),
        "files_with_int_prefix_or_tenth_tail_hits": len(int_hits),
        "total_int_prefix_tail_hits": sum(len(r["int_prefix_tail_hits"]) for r in int_hits),
        "files_with_digit_chi2_hits": len(chi2_hits),
        "files_with_ooxml_flags": len(ox_hits),
        "errors": len(errs),
    }
    out_p = RES_DIR / "wave2b_extra_engines.json"
    out_p.write_text(
        json.dumps(
            {
                "summary": summary,
                "int_prefix_tail_hits": int_hits,
                "digit_chi2_hits": chi2_hits,
                "ooxml_flags": ox_hits,
                "errors": errs[:20],
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    print("=== STAGE 2B SUMMARY ===", flush=True)
    print(json.dumps(summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

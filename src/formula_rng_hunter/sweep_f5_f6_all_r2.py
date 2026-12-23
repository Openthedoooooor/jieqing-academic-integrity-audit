#!/usr/bin/env python3
"""
sweep_f5_f6_all_r2.py
---------------------
Ultra-fast 32-worker OOXML sweep of Detector F5 (SEQ6 cyclic 6-digit keyboard runs)
and Detector F6 (Symmetric rounded triplicate offsets Rep2=Rep1+δ, Rep3=Rep1-δ)
across ALL real .xlsx/.xlsm workbooks on R2 (read-only).

Author: Agent 11
"""

from __future__ import annotations

import concurrent.futures
import json
import math
import os
import sys
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from dataclasses import asdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import excel_formula_rng_hunter as efh


def scan_f5_f6_one(task: Tuple[str, str]) -> Dict[str, Any]:
    cohort, fp = task
    findings: List[Dict[str, Any]] = []
    if not os.path.isfile(fp) or os.path.getsize(fp) > 45 * 1024 * 1024:
        return {"cohort": cohort, "file": fp, "findings": []}
    try:
        with zipfile.ZipFile(fp, "r") as zf:
            names = set(zf.namelist())
            shared_strings = efh._parse_xlsx_shared_strings(zf)
            rel_map: Dict[str, str] = {}
            if "xl/_rels/workbook.xml.rels" in names:
                rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                for rel in rr:
                    rid = rel.attrib.get("Id", "")
                    tgt = rel.attrib.get("Target", "").lstrip("/")
                    if rid and tgt:
                        rel_map[rid] = tgt if tgt.startswith("xl/") else "xl/" + tgt

            sheet_entries: List[Tuple[str, str]] = []
            if "xl/workbook.xml" in names:
                wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
                for el in wb_root.iter():
                    if efh._strip_ns(el.tag) == "sheet":
                        sn = el.attrib.get("name", "Sheet")
                        rid = el.attrib.get(f"{{{efh.NS_REL}}}id", "")
                        tgt = rel_map.get(rid, "")
                        if tgt in names:
                            sheet_entries.append((sn, tgt))
            if not sheet_entries:
                sheet_entries = [(Path(n).stem, n) for n in sorted(names) if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")]

            for sname, tgt in sheet_entries:
                try:
                    ws_root = ET.fromstring(zf.read(tgt))
                except Exception:
                    continue
                s_headers: Dict[int, str] = {}
                s_num_cols: Dict[int, Dict[int, float]] = defaultdict(dict)
                s_raw_nums: List[Tuple[str, str, float]] = []

                for el in ws_root.iter():
                    if efh._strip_ns(el.tag) != "c":
                        continue
                    cref = el.attrib.get("r", "")
                    ctype = el.attrib.get("t", "n")
                    parsed = efh.parse_cell_ref(cref)
                    if not parsed:
                        continue
                    ci, ri = parsed
                    f_el = None
                    v_el = None
                    for ch in el:
                        ct = efh._strip_ns(ch.tag)
                        if ct == "f":
                            f_el = ch
                        elif ct == "v":
                            v_el = ch
                    if ctype == "s" and v_el is not None and v_el.text and v_el.text.isdigit():
                        idx_ss = int(v_el.text)
                        if 0 <= idx_ss < len(shared_strings) and ri <= 5 and ci not in s_headers:
                            s_headers[ci] = shared_strings[idx_ss].strip()
                    elif ctype not in ("str", "e", "b", "inlineStr") and v_el is not None and v_el.text:
                        try:
                            fv = float(v_el.text)
                            if math.isfinite(fv):
                                s_num_cols[ci][ri] = fv
                                if f_el is None:
                                    s_raw_nums.append((cref, v_el.text, fv))
                        except ValueError:
                            pass

                for f in efh.detect_seq6_keyboard_runs(s_raw_nums, fp, sname):
                    findings.append({"cohort": cohort, **asdict(f)})
                for f in efh.detect_symmetric_triplicate_offsets(s_num_cols, s_headers, fp, sname):
                    findings.append({"cohort": cohort, **asdict(f)})
    except Exception:
        pass
    return {"cohort": cohort, "file": fp, "findings": findings}


def main() -> None:
    roots = [
        ("benchmarks_real", "/home/auditor/10T3/paper_audit/benchmarks_real"),
        ("benchmarks", "/home/auditor/10T3/paper_audit/benchmarks"),
        ("cohort_sourcedata", "/home/auditor/10T3/paper_audit/cohort_sourcedata"),
        ("cohort_jieqing", "/home/auditor/10T3/paper_audit/cohort_jieqing"),
        ("harvested_jieqing_supp", "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_jieqing_supp"),
        ("harvested_geo_matrices", "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_geo_matrices"),
    ]
    tasks: List[Tuple[str, str]] = []
    seen = set()
    skip = {"venv", ".venv", "__pycache__", ".git", "site-packages", "test_run"}
    for coh, rd in roots:
        if not os.path.isdir(rd):
            continue
        for r, dirs, files in os.walk(rd):
            dirs[:] = [d for d in dirs if d not in skip and not d.startswith(".venv")]
            for fn in sorted(files):
                if fn.lower().endswith((".xlsx", ".xlsm")) and not fn.startswith("~$"):
                    full = os.path.join(r, fn)
                    if full not in seen:
                        seen.add(full)
                        tasks.append((coh, full))

    t0 = time.time()
    all_findings: List[Dict[str, Any]] = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=32) as ex:
        for res in ex.map(scan_f5_f6_one, tasks, chunksize=4):
            all_findings.extend(res["findings"])

    counts = Counter(f"{f['severity']}|{f['detector']}" for f in all_findings)
    out = {
        "xlsx_files_scanned": len(tasks),
        "elapsed_sec": round(time.time() - t0, 2),
        "breakdown": dict(counts),
        "findings": all_findings,
    }
    out_path = "/home/auditor/10T3/paper_audit/formula_rng_hunter/f5_f6_sweep_results.json"
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)
    print(f"F5/F6 SWEEP COMPLETE: {len(tasks)} xlsx files in {out['elapsed_sec']}s -> {dict(counts)}")
    for idx, f in enumerate(all_findings[:40], 1):
        print(f"  [{idx}] {f['severity']} | {f['detector']} | {f['cohort']} | {f['file']} | sh={f['sheet']} | {f['location']}")
        print(f"      {f['summary']}")


if __name__ == "__main__":
    main()

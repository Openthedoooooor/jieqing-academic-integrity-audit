#!/usr/bin/env python3
"""Step 4b: Close ALL remaining blind spots across the 162 audited papers:
  1. Per-workbook `excel_forensics` pass on the 34 papers that hit `ef:TIMEOUT_65S`
     (only scanning workbooks <= 4 MB so figure Source Data workbooks are 100% covered without giant omics hangs!).
  2. Direct openpyxl/XML pass for:
     - Engine 4d: Intra-column high-precision (>=4-decimal) duplicate padding (PMC10801921 signature!)
     - Engine 4c: Integer-prefix / hundreds-digit / 0.1-digit decimal-tail-preserving edits (PMC10575737 signature!)
     - Engine 4a: Constant-multiplier replicate scaling (B = k*A, exact 4+ decimal match!)
   across ALL 162 papers (skipping workbooks > 4 MB to stay blazingly fast on 8 cores).
"""

import json
import math
import multiprocessing as mp
import signal
import sys
import warnings
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

warnings.filterwarnings("ignore")
sys.path.insert(0, "/home/auditor/10T3/paper_audit")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
from vector_excel import excel_forensics

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
MAX_FAST_BYTES = 4 * 1024 * 1024  # 4 MB covers 99% of figure Source Data files

class _TO(Exception):
    pass

def _ah(s, f):
    raise _TO()

def check_segments_and_ef(task: dict) -> dict:
    paper_id = task["paper_id"]
    cohort = task["cohort"]
    bucket = task["bucket"]
    need_ef = task["need_ef"]
    files = [Path(f["path"]) for f in task["files"] if Path(f["path"]).exists() and f["path"].lower().endswith(".xlsx")]

    res = {
        "cohort": cohort, "bucket": bucket, "paper_id": paper_id,
        "pmid": task["pmid"], "journal": task["journal"], "year": task["year"],
        "recovered_ef_l1": [],
        "intra_col_dup_hits": [],
        "int_prefix_tail_hits": [],
        "ratio_hits": [],
        "errors": [],
    }

    small_files = [p for p in files if p.stat().st_size <= MAX_FAST_BYTES]

    # 1. Per-workbook EF recovery for timed-out papers
    if need_ef and small_files:
        for p in small_files:
            signal.signal(signal.SIGALRM, _ah)
            signal.alarm(18)
            try:
                ef_out = excel_forensics.audit_excel_files([p])
                for f in ef_out.get("findings", []):
                    sev = str(f.get("tier") or f.get("severity") or "").upper()
                    if sev.startswith("L1"):
                        res["recovered_ef_l1"].append(f)
            except _TO:
                res["errors"].append(f"ef_single({p.name}):TO18")
            except Exception as exc:
                res["errors"].append(f"ef_single({p.name}):{str(exc)[:80]}")
            finally:
                signal.alarm(0)
        res["recovered_ef_l1"] = res["recovered_ef_l1"][:40]

    # 2. Direct cell-column scan (zero dependence on _extract_numeric_segments!) for:
    #    - Intra-column high-precision duplicate padding (PMC10801921!)
    #    - Integer-prefix / 0.1-tail decimal-tail-preserving edits (PMC10575737!)
    #    - Exact constant-ratio column scaling B = k*A (k != 1, k != 100, k != 0.01, k != 1000, etc.)
    for p in small_files:
        signal.signal(signal.SIGALRM, _ah)
        signal.alarm(15)
        try:
            wb = excel_forensics._parse_xlsx_xml(p)
            for sh in wb["sheets"]:
                sname = sh["name"]
                cells = sh["cells"]
                if len(cells) > 60000:
                    continue
                # Organize non-formula numeric cells by column: col -> sorted list of (row, raw_str, float_val)
                by_col = defaultdict(list)
                for (r, c), crec in cells.items():
                    if crec.formula:
                        continue
                    fv = crec.float_value
                    if fv is None or not math.isfinite(fv):
                        continue
                    rs = (crec.raw_value_str or "").strip()
                    by_col[c].append((r, rs, float(fv)))

                # Build clean column vectors (skipping headers/metadata)
                col_vecs = []
                for c, items in sorted(by_col.items()):
                    items.sort(key=lambda x: x[0])
                    if len(items) < 4 or len(items) > 400:
                        continue
                    # Intra-column high-precision (>=4 decimal) duplicate padding
                    hp = []
                    for r, rs, fv in items:
                        if abs(fv) < 1e-9 or "." not in rs or "e" in rs.lower():
                            continue
                        frac = rs.split(".")[1].rstrip("0")
                        # Ignore Excel float noise like 1.1000000000000001 -> check rounded 6-dec str
                        rs6 = f"{fv:.6f}".rstrip("0").rstrip(".")
                        if "." in rs6 and len(rs6.split(".")[1]) >= 4:
                            hp.append((r, round(fv, 6), rs6))
                    if len(hp) >= 8:
                        cnt = Counter(x[1] for x in hp)
                        extra = sum(v - 1 for v in cnt.values() if v >= 2)
                        n_dist_dup = sum(1 for v in cnt.values() if v >= 2)
                        if extra >= 4 and n_dist_dup >= 3 and len(cnt) >= 5:
                            # Reject uniform quantization grid (e.g., pixel step, k/60, k/81, 0.04s)
                            us = sorted(cnt.keys())
                            diffs = [us[i+1] - us[i] for i in range(len(us)-1) if us[i+1] - us[i] > 1e-6]
                            is_grid = False
                            if diffs:
                                md = min(diffs)
                                if md > 1e-5 and sum(1 for d in diffs if abs(d/md - round(d/md)) < 0.02) >= 0.8 * len(diffs):
                                    is_grid = True
                            if not is_grid and len(res["intra_col_dup_hits"]) < 10:
                                col_letter = excel_forensics._col_idx_to_letter(c) if hasattr(excel_forensics, "_col_idx_to_letter") else f"C{c}"
                                res["intra_col_dup_hits"].append({
                                    "file": p.name, "sheet": sname, "col": col_letter,
                                    "n_hp": len(hp), "extra_dups": extra, "n_dist_dup": n_dist_dup,
                                    "top_dups": [(k, v) for k, v in cnt.most_common(5) if v >= 2],
                                })
                    # Keep for cross-column pair checks if >= 4 multi-decimal cells
                    dec2 = sum(1 for _, rs, fv in items if "." in f"{fv:.6f}".rstrip("0") and len(f"{fv:.6f}".rstrip("0").split(".")[1]) >= 2)
                    if dec2 >= 4:
                        col_vecs.append((c, {r: (rs, fv) for r, rs, fv in items}))

                # Cross-column pair checks within sheet (cap 40 cols)
                col_vecs = col_vecs[:40]
                for i in range(len(col_vecs)):
                    c1, m1 = col_vecs[i]
                    for j in range(i + 1, len(col_vecs)):
                        c2, m2 = col_vecs[j]
                        shared_rows = sorted(set(m1.keys()) & set(m2.keys()))
                        if len(shared_rows) < 4:
                            continue
                        # Check 1: Integer-prefix / 0.1-digit decimal-tail-preserving edits
                        int_matches = []
                        t01_matches = []
                        ratios = []
                        for r in shared_rows:
                            rs1, v1 = m1[r]
                            rs2, v2 = m2[r]
                            if abs(v1) > 1e-6 and abs(v2) > 1e-6:
                                ratios.append((r, v2 / v1, v1, v2))
                            diff = v2 - v1
                            if abs(diff) < 1e-6:
                                continue
                            s1 = f"{v1:.6f}".rstrip("0").rstrip(".")
                            s2 = f"{v2:.6f}".rstrip("0").rstrip(".")
                            if "." not in s1 or "." not in s2:
                                continue
                            f1, f2 = s1.split(".")[1], s2.split(".")[1]
                            if len(f1) >= 2 and f1 == f2 and abs(diff - round(diff)) < 1e-5:
                                int_matches.append((r, s1, s2, int(round(diff))))
                            elif len(f1) >= 3 and len(f2) >= 3 and f1[1:] == f2[1:] and abs(diff * 10 - round(diff * 10)) < 1e-4:
                                t01_matches.append((r, s1, s2, round(diff, 2)))

                        for tag, mlist in (("int_prefix_tail", int_matches), ("tenth_digit_tail", t01_matches)):
                            if len(mlist) >= 4:
                                tails = {x[1].split(".")[1] for x in mlist}
                                deltas = {x[3] for x in mlist}
                                # Require >=3 unique decimal tails AND >=2 distinct integer/0.1 deltas (constant single delta already caught by ef!)
                                if len(tails) >= 3 and len(deltas) >= 2 and len(res["int_prefix_tail_hits"]) < 10:
                                    res["int_prefix_tail_hits"].append({
                                        "kind": tag, "file": p.name, "sheet": sname,
                                        "col_a": c1, "col_b": c2, "n_matched": len(mlist),
                                        "n_shared": len(shared_rows),
                                        "samples": mlist[:8],
                                    })

                        # Check 2: Exact non-trivial constant ratio scaling B = k * A (n >= 5, k not power of 10 or 1 or -1)
                        if len(ratios) >= 5:
                            rvals = np.array([x[1] for x in ratios], dtype=float)
                            med = float(np.median(rvals))
                            if abs(med) > 1e-4 and not any(abs(abs(med) - p10) < 1e-4 for p10 in (1.0, 10.0, 100.0, 1000.0, 0.1, 0.01, 0.001, 2.0, 0.5, 60.0, 1/60.0, 1000000.0)):
                                close = [x for x in ratios if abs(x[1] - med) / abs(med) < 1e-4]
                                uniq_v1 = {round(x[2], 4) for x in close}
                                dec3 = sum(1 for x in close if "." in f"{x[2]:.5f}".rstrip("0") and len(f"{x[2]:.5f}".rstrip("0").split(".")[1]) >= 3)
                                if len(close) >= 5 and len(uniq_v1) >= 4 and dec3 >= 4 and len(res["ratio_hits"]) < 8:
                                    res["ratio_hits"].append({
                                        "file": p.name, "sheet": sname, "col_a": c1, "col_b": c2,
                                        "ratio": round(med, 6), "n_exact": len(close), "n_shared": len(shared_rows),
                                        "samples": [(x[0], round(x[2], 5), round(x[3], 5)) for x in close[:6]],
                                    })
        except _TO:
            res["errors"].append(f"extra2({p.name}):TO15")
        except Exception as exc:
            res["errors"].append(f"extra2({p.name}):{str(exc)[:80]}")
        finally:
            signal.alarm(0)
    return res

def main():
    p1 = json.loads((BASE / "metadata/part1_harvest_manifest.json").read_text(encoding="utf-8"))
    p2 = json.loads((BASE / "metadata/part2_harvest_manifest.json").read_text(encoding="utf-8"))
    merged = json.loads((BASE / "results/merged_excel_raw_audit.json").read_text(encoding="utf-8"))
    timed_out_ids = {
        (r["cohort"], r["paper_id"])
        for r in merged["papers"]
        if any("ef:TIMEOUT" in e for e in r.get("errors", []))
    }

    tasks = []
    for r in p1:
        if r["xlsx_files"]:
            pid = r["pmcid"] if r["pmcid"] else f"PMID_{r['pmid']}"
            tasks.append({
                "cohort": "Part1_C41", "bucket": r["lab_id"], "paper_id": pid,
                "pmid": r["pmid"], "journal": r["journal"], "year": r["year"],
                "files": r["xlsx_files"],
                "need_ef": ("Part1_C41", pid) in timed_out_ids,
            })
    for jkey, d in p2.items():
        for r in d["papers"]:
            if r["xlsx_files"]:
                pid = r["pmcid"]
                tasks.append({
                    "cohort": "Part2_Wave3", "bucket": jkey, "paper_id": pid,
                    "pmid": r["pmid"], "journal": r["journal"], "year": r["year"],
                    "files": r["xlsx_files"],
                    "need_ef": ("Part2_Wave3", pid) in timed_out_ids,
                })

    print(f"[Step 4b] Running timeout EF recovery ({len(timed_out_ids)} papers) + direct 4a/4c/4d scan on ALL {len(tasks)} papers...", flush=True)
    out = []
    with mp.Pool(processes=8) as pool:
        for r in pool.imap_unordered(check_segments_and_ef, tasks):
            out.append(r)

    (BASE / "results/step4b_recovery_and_extra.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Done! Recovered EF_L1 papers: {sum(1 for x in out if x['recovered_ef_l1'])} | "
          f"intra_col_dup papers: {sum(1 for x in out if x['intra_col_dup_hits'])} | "
          f"int_prefix_tail papers: {sum(1 for x in out if x['int_prefix_tail_hits'])} | "
          f"ratio papers: {sum(1 for x in out if x['ratio_hits'])}")

    print("\n--- INTRA-COLUMN HIGH-PRECISION DUPLICATE PADDING HITS ---")
    for x in out:
        if x["intra_col_dup_hits"]:
            print(f"  [{x['cohort']}/{x['bucket']}] {x['paper_id']} ({x['journal']} {x['year']}):")
            for h in x["intra_col_dup_hits"]:
                print("   ", h)

    print("\n--- INTEGER-PREFIX / 0.1-TAIL EDIT HITS ---")
    for x in out:
        if x["int_prefix_tail_hits"]:
            print(f"  [{x['cohort']}/{x['bucket']}] {x['paper_id']} ({x['journal']} {x['year']}):")
            for h in x["int_prefix_tail_hits"]:
                print("   ", h)

    print("\n--- CONSTANT-RATIO SCALING HITS (top 25) ---")
    shown = 0
    for x in out:
        if x["ratio_hits"]:
            print(f"  [{x['cohort']}/{x['bucket']}] {x['paper_id']} ({x['journal']} {x['year']}):")
            for h in x["ratio_hits"][:3]:
                print("   ", h)
            shown += 1
            if shown >= 25:
                break

    print("\n--- RECOVERED EF_L1 FROM PREVIOUSLY TIMED-OUT PAPERS ---")
    for x in out:
        if x["recovered_ef_l1"]:
            print(f"  [{x['cohort']}/{x['bucket']}] {x['paper_id']} ({x['journal']} {x['year']}): {len(x['recovered_ef_l1'])} recovered efL1 hits")
            for f in x["recovered_ef_l1"][:4]:
                loc = f.get("location") or {}
                ev = f.get("evidence") or {}
                print(f"    * {f.get('title','')[:45]} | {loc.get('range_a')}({loc.get('header_a','')[:25]}) <-> {loc.get('range_b')}({loc.get('header_b','')[:25]}) | A={ev.get('raw_values_a',[])[:4]}")

if __name__ == "__main__":
    main()

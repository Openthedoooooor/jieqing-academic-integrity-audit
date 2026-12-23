#!/usr/bin/env python3
"""
Wave-1 Stage 2B: Fast Parallel Excel Forensics (259+ downloaded S3 .xlsx) +
Wall-Time-Guarded OA PDF Download & Vector Spectral/Scatter Forensics on R2.
"""

from __future__ import annotations

import json
import os
import socket
import sys
import time
import urllib.request
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Tuple

_ORIG_GETADDRINFO = socket.getaddrinfo


def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GETADDRINFO(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_getaddrinfo

sys.path.insert(0, "/home/auditor/10T3/paper_audit")

OUT_ROOT = Path("/home/auditor/10T3/paper_audit/sweep_stat_vector_jieqing")
MANIFEST_PATH = OUT_ROOT / "stage2_s3_manifest.json"
DL_XLSX = OUT_ROOT / "downloads" / "xlsx"
DL_PDF = OUT_ROOT / "downloads" / "pdf"
PLOTS_ROOT = OUT_ROOT / "vector_plots"
UA = "PaperAuditSweep/1.0 (academic research integrity; mailto:audit@research-integrity.org)"


def _download_pdf_guarded(job: Tuple[str, Dict[str, Any], Dict[str, Any], Path]) -> Tuple[str, Dict[str, Any], str, bool, str]:
    pmcid, meta, obj, dest = job
    if dest.exists() and dest.stat().st_size > 10000 and dest.read_bytes()[:5] == b"%PDF-":
        return pmcid, meta, str(dest), True, "cached"
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".pdf.part")
    req = urllib.request.Request(obj["url"], headers={"User-Agent": UA})
    t0 = time.monotonic()
    max_wall = 40.0
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            first = b""
            total = 0
            with tmp.open("wb") as fh:
                while True:
                    if time.monotonic() - t0 > max_wall:
                        fh.close()
                        tmp.unlink(missing_ok=True)
                        return pmcid, meta, str(dest), False, "wall_timeout"
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    if not first:
                        first = chunk[:16]
                        if not first.startswith(b"%PDF-"):
                            fh.close()
                            tmp.unlink(missing_ok=True)
                            return pmcid, meta, str(dest), False, "not_pdf"
                    total += len(chunk)
                    if total > 18 * 1024 * 1024:
                        fh.close()
                        tmp.unlink(missing_ok=True)
                        return pmcid, meta, str(dest), False, "too_big"
                    fh.write(chunk)
        if total < 5000:
            tmp.unlink(missing_ok=True)
            return pmcid, meta, str(dest), False, "too_small"
        tmp.replace(dest)
        return pmcid, meta, str(dest), True, f"ok:{total}"
    except Exception as exc:
        tmp.unlink(missing_ok=True)
        return pmcid, meta, str(dest), False, f"err:{exc}"


def _audit_paper_xlsx_worker(task: Tuple[str, Dict[str, Any], List[str]]) -> Dict[str, Any]:
    import signal

    sys.path.insert(0, "/home/auditor/10T3/paper_audit")
    from vector_excel.excel_forensics import audit_excel_files

    pmcid, meta, file_paths = task
    usable: List[str] = []
    skipped_large: List[Dict[str, Any]] = []
    for fp in file_paths:
        p = Path(fp)
        if not p.exists():
            continue
        try:
            with zipfile.ZipFile(p, "r") as zf:
                sheet_sizes = [i.file_size for i in zf.infolist() if "worksheets/sheet" in i.filename]
                max_s = max(sheet_sizes, default=0)
                tot_s = sum(sheet_sizes)
            if max_s > 4 * 1024 * 1024 or tot_s > 8 * 1024 * 1024:
                skipped_large.append({"file": p.name, "reason": "massive_omics_sheet_xml", "total_xml_bytes": tot_s})
                continue
            usable.append(str(p))
        except Exception as exc:
            skipped_large.append({"file": p.name, "reason": f"bad_zip:{exc}"})

    if not usable:
        return {
            "pmcid": pmcid,
            "meta": meta,
            "files_audited": [],
            "skipped_files": skipped_large,
            "summary": {"total_findings": 0, "counts_by_tier": {"L1": 0, "L2": 0, "L3": 0}},
            "findings": [],
        }

    def _alarm_handler(signum, frame):
        raise TimeoutError("worker_35s_alarm")

    t0 = time.monotonic()
    signal.signal(signal.SIGALRM, _alarm_handler)
    signal.alarm(35)
    try:
        res = audit_excel_files(usable)
    except TimeoutError:
        signal.alarm(0)
        # Fallback: audit each file individually with 12s cap so we never lose a paper's clean files!
        per_findings = []
        per_audited = []
        per_wbs = []
        per_segs = 0
        for ufp in usable:
            signal.alarm(12)
            try:
                r1 = audit_excel_files([ufp])
                per_audited.extend(r1.get("files_audited", []))
                per_wbs.extend(r1.get("workbook_summaries", []))
                per_segs += r1.get("numeric_segments_scanned", 0)
                per_findings.extend(r1.get("findings", []))
            except Exception:
                skipped_large.append({"file": Path(ufp).name, "reason": "per_file_timeout_12s"})
            finally:
                signal.alarm(0)
        return {
            "pmcid": pmcid,
            "meta": meta,
            "elapsed_sec": round(time.monotonic() - t0, 2),
            "files_audited": per_audited,
            "skipped_files": skipped_large,
            "numeric_segments_scanned": per_segs,
            "workbook_summaries": per_wbs,
            "summary": {
                "total_findings": len(per_findings),
                "counts_by_tier": {
                    "L1": sum(1 for f in per_findings if f.get("tier") == "L1"),
                    "L2": sum(1 for f in per_findings if f.get("tier") == "L2"),
                    "L3": sum(1 for f in per_findings if f.get("tier") == "L3"),
                },
            },
            "findings": per_findings,
        }
    finally:
        signal.alarm(0)

    res.pop("_finding_objects", None)
    res.pop("non_benign_raw_numbers_sample", None)
    return {
        "pmcid": pmcid,
        "meta": meta,
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "files_audited": res.get("files_audited", []),
        "skipped_files": skipped_large,
        "numeric_segments_scanned": res.get("numeric_segments_scanned", 0),
        "workbook_summaries": res.get("workbook_summaries", []),
        "summary": res.get("summary", {}),
        "findings": res.get("findings", []),
    }


def _audit_pdf_worker(task: Tuple[str, Dict[str, Any], str, str]) -> Dict[str, Any]:
    sys.path.insert(0, "/home/auditor/10T3/paper_audit")
    from vector_excel.pdf_vector_spectra import audit_pdf_vectors

    pmcid, meta, pdf_path, plots_dir = task
    t0 = time.monotonic()
    res = audit_pdf_vectors(pdf_path, plots_dir=plots_dir)
    res.pop("_finding_objects", None)
    return {
        "pmcid": pmcid,
        "meta": meta,
        "pdf_path": pdf_path,
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "pdf_summaries": res.get("pdf_summaries", []),
        "curves_count": len(res.get("curve_inventory", [])),
        "scatter_groups_count": len(res.get("scatter_inventory", [])),
        "summary": res.get("summary", {}),
        "findings": res.get("findings", []),
    }


def main() -> None:
    t0 = time.monotonic()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    # Clean up any leftover .part files
    for part in DL_XLSX.glob("*/*.part"):
        part.unlink(missing_ok=True)

    # 1. Run parallel excel_forensics on ALL already-downloaded .xlsx files (259 files!)
    xlsx_tasks: List[Tuple[str, Dict[str, Any], List[str]]] = []
    total_xlsx_on_disk = 0
    for pdir in sorted(DL_XLSX.iterdir()):
        if not pdir.is_dir():
            continue
        pmcid = pdir.name
        files = sorted(str(p) for p in pdir.glob("*.xlsx") if p.stat().st_size > 200)
        if not files:
            continue
        total_xlsx_on_disk += len(files)
        m = manifest.get(pmcid, {"pmcid": pmcid})
        slim = {k: m.get(k) for k in ("pmcid", "pmid", "doi", "journal", "target_group", "pub_year", "last_author", "title", "affiliations")}
        xlsx_tasks.append((pmcid, slim, files))

    print(f"[Stage2B] Auditing {total_xlsx_on_disk} downloaded .xlsx files across {len(xlsx_tasks)} papers (12 workers)...", flush=True)
    excel_results: List[Dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=12) as pool:
        futs = {pool.submit(_audit_paper_xlsx_worker, t): t[0] for t in xlsx_tasks}
        done = 0
        for fut in as_completed(futs):
            pmcid = futs[fut]
            done += 1
            try:
                res = fut.result(timeout=120)
                excel_results.append(res)
            except Exception as exc:
                excel_results.append({"pmcid": pmcid, "error": str(exc), "findings": []})
            if done % 15 == 0 or done == len(xlsx_tasks):
                l1c = sum(1 for r in excel_results for f in r.get("findings", []) if f.get("tier") == "L1")
                l2c = sum(1 for r in excel_results for f in r.get("findings", []) if f.get("tier") == "L2")
                print(f"  [Excel {done}/{len(xlsx_tasks)} papers] raw_L1={l1c}, raw_L2={l2c}", flush=True)

    ex_files_audited = sum(len(r.get("files_audited", [])) for r in excel_results)
    ex_files_skipped = sum(len(r.get("skipped_files", [])) for r in excel_results)
    ex_l1 = sum(1 for r in excel_results for f in r.get("findings", []) if f.get("tier") == "L1")
    ex_l2 = sum(1 for r in excel_results for f in r.get("findings", []) if f.get("tier") == "L2")
    print(
        f"[Stage2B] EXCEL DONE in {time.monotonic()-t0:.1f}s: papers={len(excel_results)}, "
        f"files_audited={ex_files_audited} (skipped_massive={ex_files_skipped}), raw_L1={ex_l1}, raw_L2={ex_l2}",
        flush=True,
    )
    # Save Excel results immediately!
    (OUT_ROOT / "stage2_excel_raw.json").write_text(
        json.dumps(
            {
                "elapsed_sec": round(time.monotonic() - t0, 2),
                "papers_audited": len(excel_results),
                "files_audited": ex_files_audited,
                "files_skipped_massive": ex_files_skipped,
                "raw_l1": ex_l1,
                "raw_l2": ex_l2,
                "excel_results": excel_results,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"[Stage2B EXCEL-ONLY ALL DONE in {time.monotonic()-t0:.1f}s] -> {OUT_ROOT / 'stage2_excel_raw.json'}", flush=True)


if __name__ == "__main__":
    main()

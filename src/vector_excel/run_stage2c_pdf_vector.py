#!/usr/bin/env python3
"""
Wave-1 Stage 2C: Independent Fast OA PDF Download & Vector Spectral/Scatter Audit on R2.
"""

from __future__ import annotations

import json
import socket
import sys
import time
import urllib.request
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
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            first = b""
            total = 0
            with tmp.open("wb") as fh:
                while True:
                    if time.monotonic() - t0 > 45.0:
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
                    if total > 15 * 1024 * 1024:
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
    DL_PDF.mkdir(parents=True, exist_ok=True)
    PLOTS_ROOT.mkdir(parents=True, exist_ok=True)

    by_grp = defaultdict(list)
    for pmcid, v in manifest.items():
        pdfs = v.get("s3_pdf") or []
        main_pdfs = [o for o in pdfs if o["name"].upper().startswith("PMC") and 15000 <= o["size"] <= 7 * 1024 * 1024]
        if not main_pdfs:
            main_pdfs = [o for o in pdfs if 15000 <= o["size"] <= 7 * 1024 * 1024]
        if main_pdfs:
            main_pdfs.sort(key=lambda o: o["size"])
            by_grp[v["target_group"]].append((v, main_pdfs[0]))

    quotas = [
        ("Advanced Science", 35),
        ("eLife", 15),
        ("PNAS", 12),
        ("Molecular Cancer", 4),
        ("Nucleic Acids Research", 4),
        ("PLOS Biology", 1),
        ("PLOS Pathogens", 1),
    ]
    pdf_jobs: List[Tuple[str, Dict[str, Any], Dict[str, Any], Path]] = []
    for grp, q in quotas:
        items = by_grp.get(grp, [])
        items.sort(key=lambda tup: (-tup[0].get("spectra_score", 0), tup[1]["size"], tup[0]["pmcid"]))
        for v, o in items[:q]:
            slim = {k: v.get(k) for k in ("pmcid", "pmid", "doi", "journal", "target_group", "pub_year", "last_author", "title", "affiliations", "spectra_score")}
            pdf_jobs.append((v["pmcid"], slim, o, DL_PDF / v["pmcid"] / o["name"]))

    print(f"[Stage2C] Downloading {len(pdf_jobs)} compact OA PDFs (<=7 MB, 45s cap, 10 threads)...", flush=True)
    pdf_ready: List[Tuple[str, Dict[str, Any], str, str]] = []
    pdf_fail = Counter()
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = [ex.submit(_download_pdf_guarded, j) for j in pdf_jobs]
        done = 0
        for fut in as_completed(futs):
            pmcid, slim, fpath, ok, st = fut.result()
            done += 1
            if ok:
                pdf_ready.append((pmcid, slim, fpath, str(PLOTS_ROOT / pmcid)))
            else:
                pdf_fail[st.split(":")[0]] += 1
            if done % 15 == 0 or done == len(pdf_jobs):
                print(f"  [PDF DL {done}/{len(pdf_jobs)}] ok={len(pdf_ready)}, fail={dict(pdf_fail)}", flush=True)

    print(f"[Stage2C] Running pdf_vector_spectra on {len(pdf_ready)} OA PDFs (12 workers)...", flush=True)
    pdf_results: List[Dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=12) as pool:
        futs = {pool.submit(_audit_pdf_worker, t): t[0] for t in pdf_ready}
        done = 0
        for fut in as_completed(futs):
            pmcid = futs[fut]
            done += 1
            try:
                res = fut.result(timeout=120)
                pdf_results.append(res)
            except Exception as exc:
                pdf_results.append({"pmcid": pmcid, "error": str(exc), "findings": []})
            if done % 10 == 0 or done == len(pdf_ready):
                vl1 = sum(1 for r in pdf_results for f in r.get("findings", []) if f.get("tier") == "L1")
                vl2 = sum(1 for r in pdf_results for f in r.get("findings", []) if f.get("tier") == "L2")
                print(f"  [PDF Audit {done}/{len(pdf_ready)}] raw_L1={vl1}, raw_L2={vl2}", flush=True)

    vec_l1 = sum(1 for r in pdf_results for f in r.get("findings", []) if f.get("tier") == "L1")
    vec_l2 = sum(1 for r in pdf_results for f in r.get("findings", []) if f.get("tier") == "L2")
    total_curves = sum(r.get("curves_count", 0) for r in pdf_results)
    total_scatters = sum(r.get("scatter_groups_count", 0) for r in pdf_results)
    out_path = OUT_ROOT / "stage2_pdf_vector_raw.json"
    out_path.write_text(
        json.dumps(
            {
                "elapsed_sec": round(time.monotonic() - t0, 2),
                "pdfs_attempted": len(pdf_jobs),
                "pdfs_downloaded_and_audited": len(pdf_results),
                "pdf_download_fail": dict(pdf_fail),
                "total_curves_extracted": total_curves,
                "total_scatter_groups_extracted": total_scatters,
                "raw_l1": vec_l1,
                "raw_l2": vec_l2,
                "pdf_results": pdf_results,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(
        f"[Stage2C DONE in {time.monotonic()-t0:.1f}s] pdfs={len(pdf_results)}, curves={total_curves}, scatters={total_scatters}, raw_L1={vec_l1}, raw_L2={vec_l2} -> {out_path}",
        flush=True,
    )


if __name__ == "__main__":
    main()

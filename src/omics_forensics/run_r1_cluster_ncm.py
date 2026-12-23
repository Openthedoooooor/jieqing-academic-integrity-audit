#!/usr/bin/env python3
"""Phase D: R1 Alignment-Free Human SNP Genotype Escalation via /biotools/NGSCheckMate.

Streams 1.2M-1.5M reads per human RNA-seq/WES run directly from ENA HTTPS onto R1's 11TB data4 disk
(NEVER transferring raw FASTQs over frp!), then runs R1's pre-installed `/biotools/NGSCheckMate/ncm_fastq.py`
(via `ngscheckmate_runner.py` with `/usr/bin/python2`, `NCM_HOME=/biotools/NGSCheckMate`, `SNP/SNP.pt`, `-nz`)
to verify human donor genotype consistency (detecting cross-patient duplicates & claimed-donor swaps).
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List

R1_OMICS_DIR = Path("/home/auditor/data4/paper_audit/omics_r1")
R1_WORK_DIR = R1_OMICS_DIR / "clusters_C1_C7"
if str(R1_OMICS_DIR) not in sys.path:
    sys.path.insert(0, str(R1_OMICS_DIR))

import ngscheckmate_runner  # type: ignore

USER_AGENT = "PaperIntegrityAudit-R1NGSCheckMate/1.0"


def stream_ena_fastq_r1(run_acc: str, fastq_ftp: str, out_dir: Path, max_reads: int = 1200000) -> Dict[str, Any]:
    """Stream up to `max_reads` reads from ENA HTTPS gzipped FASTQ directly to R1 data4 using stdlib."""
    t0 = time.monotonic()
    out_dir.mkdir(parents=True, exist_ok=True)
    # Reuse any already-downloaded sample FASTQ for this run_acc (e.g. from earlier 1M-read pass)
    existing = sorted(out_dir.glob(f"{run_acc}_ncm_*.fastq.gz"))
    for ex in existing:
        if ex.stat().st_size > 200_000:
            return {"run_accession": run_acc, "ok": True, "cached": True, "fastq_path": str(ex), "bytes": ex.stat().st_size}
    out_path = out_dir / f"{run_acc}_ncm_{max_reads}.fastq.gz"

    urls = [u.strip() for u in fastq_ftp.split(";") if u.strip()]
    if not urls:
        return {"run_accession": run_acc, "ok": False, "error": "empty_fastq_ftp"}
    target_url = "https://" + urls[0].lstrip("/")

    lines_needed = max_reads * 4
    lines_written = 0
    bytes_dl = 0
    decomp = zlib.decompressobj(16 + zlib.MAX_WBITS)
    leftover = b""

    tmp_path = out_path.with_suffix(".gz.part")
    req = urllib.request.Request(target_url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            with gzip.open(tmp_path, "wb", compresslevel=3) as out_gz:
                while lines_written < lines_needed:
                    if (time.monotonic() - t0) > 45.0 and lines_written >= 120000:
                        break
                    if (time.monotonic() - t0) > 70.0:
                        break
                    chunk = resp.read(131072)
                    if not chunk:
                        break
                    bytes_dl += len(chunk)
                    data = leftover + decomp.decompress(chunk)
                    parts = data.split(b"\n")
                    leftover = parts.pop()
                    for ln in parts:
                        out_gz.write(ln + b"\n")
                        lines_written += 1
                        if lines_written >= lines_needed:
                            break
        if lines_written < 20000:
            tmp_path.unlink(missing_ok=True)
            return {"run_accession": run_acc, "ok": False, "error": f"stalled_too_few_reads:{lines_written // 4}"}
        tmp_path.rename(out_path)
        return {
            "run_accession": run_acc,
            "ok": True,
            "cached": False,
            "fastq_path": str(out_path),
            "reads_sampled": lines_written // 4,
            "bytes_downloaded": bytes_dl,
            "elapsed_sec": round(time.monotonic() - t0, 1),
        }
    except Exception as exc:
        tmp_path.unlink(missing_ok=True)
        return {"run_accession": run_acc, "ok": False, "error": str(exc)[:150]}


def run_study_ncm(study_id: str, study_cfg: Dict[str, Any], max_reads: int = 1200000, threads: int = 12) -> Dict[str, Any]:
    runs = study_cfg.get("runs", [])
    clusters = study_cfg.get("clusters", [])
    fq_dir = R1_WORK_DIR / "fastqs" / study_id
    # Reuse existing completed ncm_fastq output if already computed for this study!
    existing_all = R1_WORK_DIR / "ncm_runs" / study_id / f"{study_id}_ncm_work" / f"{study_id}_all.txt"
    if existing_all.is_file() and existing_all.stat().st_size > 200:
        pairs, corr_mat = ngscheckmate_runner.parse_ncm_all_file(existing_all)
        if pairs:
            print(f"\n[R1 NCM] === Reusing completed {study_id} ({','.join(clusters)}): pairs={len(pairs)} ===")
            return {
                "study_id": study_id,
                "clusters": clusters,
                "sample_count": len(corr_mat),
                "pair_results": pairs,
                "correlation_matrix": corr_mat,
                "summary": {
                    "total_pairs": len(pairs),
                    "matched_pairs": sum(1 for p in pairs if p["ncm_call"] == "matched"),
                    "unmatched_pairs": sum(1 for p in pairs if p["ncm_call"] == "unmatched"),
                },
                "cached_ncm": True,
            }

    print(f"\n[R1 NCM] === Study {study_id} ({','.join(clusters)}) | {len(runs)} runs x {max_reads} reads ===")

    dl_ok: List[Dict[str, Any]] = []
    dl_fail: List[Dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = {
            pool.submit(stream_ena_fastq_r1, r["run_accession"], r["fastq_ftp"], fq_dir, max_reads): r
            for r in runs
        }
        for fut in as_completed(futs):
            r_meta = futs[fut]
            res = fut.result()
            merged = {**r_meta, **res}
            if res.get("ok"):
                dl_ok.append(merged)
                print(f"  dl OK {r_meta['run_accession']} ({r_meta.get('sample_title','')[:40]}) -> {res.get('reads_sampled','cached')} reads")
            else:
                dl_fail.append(merged)
                print(f"  dl FAIL {r_meta['run_accession']}: {res.get('error')}")

    if len(dl_ok) < 2:
        return {
            "study_id": study_id,
            "clusters": clusters,
            "status": "insufficient_fastqs",
            "downloaded": len(dl_ok),
            "failed": dl_fail,
        }

    dl_ok.sort(key=lambda x: x["run_accession"])
    ncm_samples = [
        {
            "sample_id": f"{x['run_accession']}__{x.get('sample_title', '')[:30]}",
            "fastq1": x["fastq_path"],
            "fastq2": None,
            "donor_id": x.get("donor_id"),
            "run_accession": x["run_accession"],
            "sample_title": x.get("sample_title", ""),
        }
        for x in dl_ok
    ]

    ncm_res = ngscheckmate_runner.run_ngscheckmate_fastq(
        samples=ncm_samples,
        out_dir=R1_WORK_DIR / "ncm_runs" / study_id,
        prefix=study_id,
        assay="rnaseq",
        threads=threads,
        nonzero_depth=True,
        run_seqkit_qc=True,
    )
    ncm_res["study_id"] = study_id
    ncm_res["clusters"] = clusters
    ncm_res["failed_downloads"] = dl_fail
    print(
        f"  [R1 NCM DONE] {study_id}: pairs={ncm_res['summary']['total_pairs']}, "
        f"matched={ncm_res['summary']['matched_pairs']}, unmatched={ncm_res['summary']['unmatched_pairs']}, "
        f"elapsed={ncm_res['elapsed_sec']}s"
    )
    return ncm_res


def main() -> int:
    parser = argparse.ArgumentParser(description="Run R1 NGSCheckMate across C1-C7 human cohorts.")
    parser.add_argument("--manifest", type=str, required=True, help="JSON manifest of studies & runs to audit.")
    parser.add_argument("--max-reads", type=int, default=1200000)
    parser.add_argument("--threads", type=int, default=12)
    parser.add_argument("--out-json", type=str, default=str(R1_WORK_DIR / "phaseD_r1_ngscheckmate.json"))
    args = parser.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    results: Dict[str, Any] = {}
    for study_id, scfg in manifest.items():
        try:
            results[study_id] = run_study_ncm(study_id, scfg, max_reads=args.max_reads, threads=args.threads)
        except Exception as exc:
            results[study_id] = {"study_id": study_id, "status": "error", "error": str(exc)}
            print(f"  [ERROR] {study_id}: {exc}")

    out_p = Path(args.out_json)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nALL R1 NGSCHECKMATE RUNS COMPLETE -> {out_p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

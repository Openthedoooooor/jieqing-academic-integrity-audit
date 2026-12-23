#!/usr/bin/env python3
"""Phase C: Bandwidth-Smart ENA Partial FASTQ Streaming (50k reads/run) + sourmash + Header + Synthetic Phred/ACGT Forensics (R2).

Samples 60-100 SRR/ERR runs spanning all C1-C7 + SD-L2-01 studies via ENA HTTPS partial gzip streaming
(downloading only ~3-8 MB per run instead of multi-GB full files), then runs:
  1. All-vs-all sourmash MinHash (k=31, scaled=1000) within-study AND cross-study across C1-C7
  2. FASTQ @Header instrument/run/flowcell/lane fingerprinting + Read ID & complex-seq overlap
  3. Synthetic Flat-Phred quality & Uniform-ACGT artificial read detection
  4. Selects human cohorts & suspicious pairs for Phase D R1 NGSCheckMate escalation.
"""

from __future__ import annotations

import json
import math
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

import numpy as np

OMICS_R2 = Path("/home/auditor/10T3/paper_audit/omics_r2")
OUT_DIR = Path("/home/auditor/10T3/paper_audit/sweep_omics_clusters_C1_C7")
FQ_DIR = OUT_DIR / "fastqs"
SIG_DIR = OUT_DIR / "sig_index_clusters"

if str(OMICS_R2) not in sys.path:
    sys.path.insert(0, str(OMICS_R2))
import fastq_forensics  # type: ignore


def inspect_phred_and_base_composition(fastq_path: Path, max_reads: int = 10000) -> Dict[str, Any]:
    """Detect synthetic flat Phred quality scores or synthetic uniform A=C=G=T=25% reads."""
    base_counts: Counter[str] = Counter()
    qual_chars: Counter[str] = Counter()
    gc_fracs: List[float] = []
    read_mean_qs: List[float] = []
    pos_q_first10: List[int] = []
    pos_q_last10: List[int] = []
    n_reads = 0

    for _hdr, seq, qual in fastq_forensics.iter_fastq_records(fastq_path, max_reads=max_reads):
        if not seq or not qual:
            continue
        n_reads += 1
        su = seq.upper()
        base_counts.update(su)
        qual_chars.update(qual)
        gc = (su.count("G") + su.count("C")) / float(len(su))
        gc_fracs.append(gc)
        qvals = [ord(c) - 33 for c in qual]
        read_mean_qs.append(sum(qvals) / float(len(qvals)))
        if len(qvals) >= 20:
            pos_q_first10.append(sum(qvals[:10]) / 10.0)
            pos_q_last10.append(sum(qvals[-10:]) / 10.0)

    total_acgt = sum(base_counts[b] for b in "ACGT")
    freqs = {b: round(base_counts[b] / float(total_acgt), 5) for b in "ACGT"} if total_acgt else {}
    gc_mean = float(np.mean(gc_fracs)) if gc_fracs else 0.0
    gc_std = float(np.std(gc_fracs)) if gc_fracs else 0.0
    q_mean = float(np.mean(read_mean_qs)) if read_mean_qs else 0.0
    q_std = float(np.std(read_mean_qs)) if read_mean_qs else 0.0
    unique_q_syms = len(qual_chars)
    top_q_frac = (qual_chars.most_common(1)[0][1] / sum(qual_chars.values())) if qual_chars else 0.0

    # Flat Phred flag: <= 2 distinct quality symbols OR >98% identical single Phred char with std < 0.2
    # Note: NovaSeq binned quality (4 bins: #, F, :, ,) has 4 unique symbols & top_q_frac ~0.85-0.95 -> do NOT false-flag NovaSeq!
    flat_phred = (n_reads >= 200) and (unique_q_syms <= 2 or (top_q_frac >= 0.995 and q_std < 0.15))

    # Uniform synthetic ACGT flag: all 4 bases within 0.004 of 0.25 AND GC std extremely tight around binomial sqrt(0.25/L)
    uniform_acgt = (
        n_reads >= 500
        and bool(freqs)
        and all(abs(freqs[b] - 0.25) < 0.004 for b in "ACGT")
        and gc_std < 0.048
    )

    return {
        "reads_checked": n_reads,
        "base_freqs": freqs,
        "gc_mean": round(gc_mean, 4),
        "gc_std": round(gc_std, 4),
        "phred_mean": round(q_mean, 2),
        "phred_read_std": round(q_std, 3),
        "unique_phred_symbols": unique_q_syms,
        "top_phred_char_frac": round(top_q_frac, 4),
        "flat_phred_flag": flat_phred,
        "uniform_acgt_flag": uniform_acgt,
    }


def select_balanced_srr_runs(
    ena_studies: Dict[str, Dict[str, Any]],
    target_total: int = 88,
    max_per_study: int = 8,
) -> List[Dict[str, Any]]:
    """Select 60-100 diverse SRR/ERR runs across all C1-C7 BioProjects, deduplicating SRP/PRJNA aliases."""
    # Deduplicate studies sharing the exact same run_accession set (e.g. PRJNA733490 == SRP321796)
    seen_srrs: Set[str] = set()
    unique_studies: List[Tuple[str, Dict[str, Any]]] = []
    # Prefer PRJNA* over SRP* when deduplicating
    ordered_keys = sorted(
        ena_studies.keys(),
        key=lambda k: (0 if k.startswith("PRJ") else 1, k),
    )
    for sacc in ordered_keys:
        st = ena_studies[sacc]
        runs = [r for r in st.get("runs", []) if r.get("fastq_ftp") and r.get("run_accession")]
        if not runs:
            continue
        new_runs = [r for r in runs if r["run_accession"] not in seen_srrs]
        if not new_runs:
            continue
        for r in new_runs:
            seen_srrs.add(r["run_accession"])
        unique_studies.append((sacc, {**st, "runs": new_runs}))

    # Prioritize C1-C5 & seed datasets first, then C6-C7 & SD_L2_01, taking evenly spaced runs across each study!
    priority_order = {"C1": 0, "C2": 1, "C3": 2, "C4": 3, "C5": 4, "SD_L2_01": 5, "C6_Jiang": 6, "C6_Wang": 7, "C7_Xie": 8, "C7_Chen": 9, "C7_Hu": 10, "C7_Xu": 11}
    unique_studies.sort(key=lambda kv: min(priority_order.get(c, 99) for c in kv[1].get("clusters", ["Z"])))

    selected: List[Dict[str, Any]] = []
    # Two-pass selection: first guarantee >= 4 runs per study across all clusters, then top up to target_total
    per_study_cap = max(4, min(max_per_study, target_total // max(1, len(unique_studies)) + 1))

    for sacc, st in unique_studies:
        runs = st["runs"]
        k = min(len(runs), per_study_cap)
        # Evenly spread indices across the study to cover multiple conditions/donors
        if len(runs) <= k:
            chosen = runs
        else:
            idxs = sorted({int(round(i * (len(runs) - 1) / float(k - 1))) for i in range(k)})
            chosen = [runs[i] for i in idxs]
        for r in chosen:
            selected.append(
                {
                    "run_accession": r["run_accession"],
                    "study_accession": sacc,
                    "clusters": st.get("clusters", []),
                    "organism": r.get("scientific_name", ""),
                    "strategy": r.get("library_strategy", ""),
                    "instrument": r.get("instrument_model", ""),
                    "sample_accession": r.get("sample_accession", ""),
                    "sample_title": r.get("sample_title") or r.get("experiment_title") or r.get("sample_alias") or "",
                    "first_public": r.get("first_public", ""),
                    "fastq_ftp": r.get("fastq_ftp", ""),
                }
            )
            if len(selected) >= target_total:
                return selected
    return selected


def download_one_run(item: Dict[str, Any], max_reads: int = 50000) -> Dict[str, Any]:
    srr = item["run_accession"]
    sacc = item["study_accession"]
    out_dir = FQ_DIR / sacc
    out_path = out_dir / f"{srr}_sample_{max_reads}.fastq.gz"
    if out_path.exists() and out_path.stat().st_size > 5000:
        return {**item, "ok": True, "cached": True, "output_fastq": str(out_path), "output_bytes": out_path.stat().st_size}
    try:
        res = fastq_forensics.sample_sra_via_ena_stream(srr, out_dir, max_reads=max_reads, timeout=45)
        if res.get("reads_sampled", 0) >= 1000:
            return {**item, "ok": True, "cached": False, **res}
        return {**item, "ok": False, "error": f"too_few_reads:{res.get('reads_sampled')}"}
    except Exception as exc:
        # Fallback to sratoolkit 3.2.1 on R2 for first 50k reads
        try:
            res2 = fastq_forensics.sample_sra_via_sratoolkit(
                srr, out_dir, max_reads=max_reads, tmp_dir=str(OUT_DIR / "tmp_sra"), timeout=120
            )
            if res2.get("reads_sampled", 0) >= 1000:
                return {**item, "ok": True, "cached": False, **res2}
            return {**item, "ok": False, "error": f"sratoolkit_few_reads:{res2.get('reads_sampled')}"}
        except Exception as exc2:
            return {**item, "ok": False, "error": f"ena:{str(exc)[:80]} | tk:{str(exc2)[:80]}"}


def main() -> int:
    t0 = time.monotonic()
    phase_a = json.loads((OUT_DIR / "phaseA_cluster_discovery.json").read_text(encoding="utf-8"))
    ena_studies = phase_a.get("ena_studies", {})

    selected = select_balanced_srr_runs(ena_studies, target_total=88, max_per_study=7)
    print(f"[Phase C] Selected {len(selected)} SRR/ERR runs across {len({x['study_accession'] for x in selected})} studies for 50k-read streaming ...")

    FQ_DIR.mkdir(parents=True, exist_ok=True)
    sampled_ok: List[Dict[str, Any]] = []
    sampled_fail: List[Dict[str, Any]] = []

    # Polite 6-worker concurrent ENA HTTPS partial streaming on R2
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = {pool.submit(download_one_run, item, 50000): item for item in selected}
        done_n = 0
        for fut in as_completed(futs):
            done_n += 1
            res = fut.result()
            if res.get("ok"):
                sampled_ok.append(res)
            else:
                sampled_fail.append(res)
            if done_n % 10 == 0 or done_n == len(selected):
                print(f"  streamed {done_n}/{len(selected)} | ok={len(sampled_ok)} fail={len(sampled_fail)} ({time.monotonic()-t0:.1f}s)")

    sampled_ok.sort(key=lambda x: (x["study_accession"], x["run_accession"]))
    print(f"[Phase C] Running all-vs-all sourmash (k=31, scaled=1000) + Header + Phred/ACGT forensics on {len(sampled_ok)} FASTQs ...")

    # Build cohort sample manifest for fastq_forensics.audit_fastq_cohort
    cohort_samples = []
    for x in sampled_ok:
        pub_year = str(x.get("first_public") or "")[:4]
        cohort_samples.append(
            {
                "sample_id": f"{x['study_accession']}__{x['run_accession']}",
                "fastq_path": x["output_fastq"],
                "study_id": x["study_accession"],
                "year": pub_year,
                "center": ",".join(x.get("clusters", [])),
                "clusters": x.get("clusters", []),
                "organism": x.get("organism", ""),
                "strategy": x.get("strategy", ""),
                "sample_title": x.get("sample_title", ""),
                "run_accession": x["run_accession"],
            }
        )

    fq_res = fastq_forensics.audit_fastq_cohort(
        samples=cohort_samples,
        study_id="Wave2_Clusters_C1_C7",
        max_reads=50000,
        ksize=31,
        scaled=1000,
        sig_index_dir=SIG_DIR,
        update_catalog=True,
        containment_l1=0.80,
        containment_l2=0.45,
        jaccard_l1=0.70,
    )

    # Run synthetic Phred & ACGT checks on every sampled FASTQ
    qc_by_sample: Dict[str, Dict[str, Any]] = {}
    synth_findings: List[Dict[str, Any]] = []
    for cs in cohort_samples:
        sid = cs["sample_id"]
        qc = inspect_phred_and_base_composition(Path(cs["fastq_path"]), max_reads=10000)
        qc_by_sample[sid] = qc
        if qc["flat_phred_flag"]:
            synth_findings.append(
                {
                    "finding_id": f"FQ-PHRED-{cs['run_accession']}",
                    "module": "fastq_forensics_wave2",
                    "severity": "L2",
                    "code": "SYNTHETIC_FLAT_PHRED_QUALITY",
                    "title_zh": f"{sid} FASTQ 质量值呈异常平直恒定（unique_phred={qc['unique_phred_symbols']}, std={qc['phred_read_std']}）",
                    "detail_zh": f"抽样检查 {qc['reads_checked']} 条 reads，质量符号仅 {qc['unique_phred_symbols']} 种且最高占比 {qc['top_phred_char_frac']:.2%}，提示可能被脚本重写或人工合成质量行。",
                    "evidence": {**qc, "sample_id": sid, "clusters": cs["clusters"]},
                }
            )
        if qc["uniform_acgt_flag"]:
            synth_findings.append(
                {
                    "finding_id": f"FQ-ACGT-{cs['run_accession']}",
                    "module": "fastq_forensics_wave2",
                    "severity": "L1",
                    "code": "SYNTHETIC_UNIFORM_ACGT_READS",
                    "title_zh": f"{sid} 呈现人工随机均匀碱基分布（A/C/G/T≈25%, GC_std={qc['gc_std']}）",
                    "detail_zh": f"碱基频率 {qc['base_freqs']} 极度接近 25% 且 GC 标准差仅 {qc['gc_std']}，违背真实基因组/转录组结构。",
                    "evidence": {**qc, "sample_id": sid, "clusters": cs["clusters"]},
                }
            )

    # Summarize top pairs (both within-study and cross-study!)
    top_within = []
    top_cross = []
    meta_by_sid = {c["sample_id"]: c for c in cohort_samples}
    for pr in fq_res.get("pairwise_comparisons", []):
        sa, sb = pr["sample_a"], pr["sample_b"]
        ma, mb = meta_by_sid[sa], meta_by_sid[sb]
        same_study = ma["study_id"] == mb["study_id"]
        score = max(pr["sourmash_max_containment"], pr["read_id_containment"], pr["seq_containment"])
        entry = {
            **pr,
            "study_a": ma["study_id"],
            "study_b": mb["study_id"],
            "clusters_a": ma["clusters"],
            "clusters_b": mb["clusters"],
            "title_a": ma["sample_title"][:80],
            "title_b": mb["sample_title"][:80],
            "organism_a": ma["organism"],
            "organism_b": mb["organism"],
        }
        if same_study:
            if score >= 0.25:
                top_within.append(entry)
        else:
            if score >= 0.10:
                top_cross.append(entry)

    top_within.sort(key=lambda x: x["sourmash_max_containment"], reverse=True)
    top_cross.sort(key=lambda x: x["sourmash_max_containment"], reverse=True)

    # Identify human RNA-seq/WES studies for Phase D R1 NGSCheckMate escalation
    human_cohorts_for_r1: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for x in sampled_ok:
        if "homo sapiens" in (x.get("organism") or "").lower() and x.get("fastq_ftp"):
            human_cohorts_for_r1[x["study_accession"]].append(x)

    out_payload = {
        "elapsed_sec": round(time.monotonic() - t0, 1),
        "runs_selected": len(selected),
        "runs_sampled_ok": len(sampled_ok),
        "runs_sampled_fail": len(sampled_fail),
        "studies_audited": sorted({x["study_accession"] for x in sampled_ok}),
        "sampled_runs_manifest": sampled_ok,
        "failed_runs": sampled_fail,
        "shared_flowcell_groups": fq_res.get("shared_flowcell_groups", []),
        "top_within_study_pairs": top_within[:50],
        "top_cross_study_pairs": top_cross[:50],
        "phred_acgt_qc": qc_by_sample,
        "findings": fq_res.get("findings", []) + synth_findings,
        "human_cohorts_candidates_for_r1_ncm": {
            k: [{"run_accession": r["run_accession"], "sample_title": r["sample_title"], "clusters": r["clusters"], "fastq_ftp": r["fastq_ftp"]} for r in v]
            for k, v in human_cohorts_for_r1.items()
            if len(v) >= 2
        },
    }
    out_file = OUT_DIR / "phaseC_fastq_forensics.json"
    out_file.write_text(json.dumps(out_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"\nPHASE C COMPLETE in {out_payload['elapsed_sec']}s: ok={len(sampled_ok)}/{len(selected)} runs | "
        f"findings={len(out_payload['findings'])} | top_within(>=0.25)={len(top_within)} | "
        f"top_cross(>=0.10)={len(top_cross)} | human_cohorts_for_R1={len(out_payload['human_cohorts_candidates_for_r1_ncm'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

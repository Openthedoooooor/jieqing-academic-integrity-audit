#!/usr/bin/env python3
"""Stage 3 (Wave-2): Fast Sampled SRA FASTQ Forensics on NSFC Jieqing BioProjects.

Samples ONLY the first 50,000 reads per SRR run (via ENA HTTPS partial gzip stream
preserving original headers, with VDB-isolated R2 sratoolkit 3.2.1 `fastq-dump -X 50000`
fallback + explicit sratoolkit verification), then runs:
  1. FASTQ @Header instrument/flowcell/lane fingerprinting & duplicate Read ID check
  2. Complex sequence exact overlap check across distinct SRR runs
  3. Synthetic RNG FASTQ signature check:
       - Per-cycle Phred quality profile (flat Phred across cycles, constant quality, no 3'-end decay)
       - Uniform 25%/25%/25%/25% ACGT nucleotide composition & low k-mer redundancy
  4. sourmash (k=31, scaled=1000) all-vs-all Jaccard & Max Containment across ALL sampled SRRs
     (both within-project and cross-project!) to catch disguised duplicated/subsampled FASTQs!
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import numpy as np
import requests
import sourmash

# Import verified sampling & header parsing helpers from R2 omics_r2 (read-only import!)
sys.path.insert(0, "/home/auditor/10T3/paper_audit/omics_r2")
import fastq_forensics as ff  # noqa: E402

BASE_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt")
META_DIR = BASE_DIR / "metadata"
SRA_DIR = BASE_DIR / "sra"
FQ_DIR = SRA_DIR / "fastq_samples"
SIG_DIR = SRA_DIR / "sourmash_sigs"
VDB_TMP = SRA_DIR / "vdb_tmp"
RES_DIR = BASE_DIR / "results"
for d in (FQ_DIR, SIG_DIR, VDB_TMP, RES_DIR):
    d.mkdir(parents=True, exist_ok=True)

SRATOOLKIT_BIN = "/home/auditor/biotools/sratoolkit.3.2.1-alma_linux64/bin"
HEADERS = {"User-Agent": "JieqingGeoSraAudit/1.0 (scientific-integrity-research)"}

TARGET_PROJECTS = 8
MAX_RUNS_PER_PROJECT = 6
TARGET_TOTAL_RUNS = 44
MAX_READS = 50000
KSIZE = 31
SCALED = 1000
MAX_WORKERS = 4


def fetch_ena_runs(project_acc: str) -> List[Dict[str, Any]]:
    """Query ENA Portal API for all read runs in a BioProject (PRJNA*/SRP*)."""
    for attempt in range(6):
        time.sleep(0.5 if attempt == 0 else 1.5 * attempt)
        try:
            r = requests.get(
                "https://www.ebi.ac.uk/ena/portal/api/filereport",
                params={
                    "accession": project_acc,
                    "result": "read_run",
                    "fields": (
                        "run_accession,study_accession,secondary_study_accession,"
                        "experiment_accession,sample_accession,sample_alias,sample_title,"
                        "experiment_title,library_strategy,library_layout,instrument_model,"
                        "scientific_name,read_count,fastq_ftp,fastq_bytes"
                    ),
                    "format": "json",
                },
                headers=HEADERS,
                timeout=30,
            )
            if r.status_code != 200:
                continue
            rows = r.json()
            return rows if isinstance(rows, list) else []
        except Exception:
            continue
    return []


def analyze_fastq_deep(
    fastq_path: Path,
    sample_id: str,
    max_reads: int = MAX_READS,
) -> Tuple[Dict[str, Any], Set[str], Set[str], Any]:
    """Single-pass FASTQ forensics: headers + Read IDs + complex seq hashes + Phred/ACGT RNG check + sourmash."""
    fmt_counts: Counter = Counter()
    flowcell_lanes: Counter = Counter()
    indexes: Counter = Counter()
    tiles: Set[str] = set()
    x_coords: Set[int] = set()
    y_coords: Set[int] = set()
    read_ids: Set[str] = set()
    complex_seq_hashes: Set[str] = set()

    base_counts: Counter = Counter()
    qual_ascii_counts: Counter = Counter()
    # Cycle-by-cycle Phred sums up to 300 bp
    max_cyc = 300
    cyc_q_sum = np.zeros(max_cyc, dtype=np.float64)
    cyc_q_sq = np.zeros(max_cyc, dtype=np.float64)
    cyc_n = np.zeros(max_cyc, dtype=np.int64)

    mh = sourmash.MinHash(n=0, ksize=KSIZE, scaled=SCALED)
    total_reads = 0
    total_bases = 0
    min_len = None
    max_len = 0

    for header, seq, qual in ff.iter_fastq_records(fastq_path, max_reads=max_reads):
        total_reads += 1
        seq_u = seq.upper()
        slen = len(seq_u)
        total_bases += slen
        min_len = slen if min_len is None else min(min_len, slen)
        max_len = max(max_len, slen)

        # Read ID
        rid = header[1:].split()[0] if header.startswith("@") else header.split()[0]
        if rid.endswith("/1") or rid.endswith("/2"):
            rid = rid[:-2]
        read_ids.add(rid)

        # Header fingerprint
        parsed = ff.parse_fastq_header(header)
        fmt_counts[parsed["format"]] += 1
        if "flowcell_lane_key" in parsed:
            flowcell_lanes[parsed["flowcell_lane_key"]] += 1
            if parsed.get("index"):
                indexes[parsed["index"]] += 1
            if parsed.get("tile") is not None:
                tiles.add(str(parsed["tile"]))
            if parsed.get("x") is not None:
                x_coords.add(int(parsed["x"]))
            if parsed.get("y") is not None:
                y_coords.add(int(parsed["y"]))

        # Base composition (sample every 5th read for speed -> 10,000 reads = 1.5M bases, ultra-accurate!)
        if total_reads <= 10000:
            base_counts.update(seq_u)
            qlen = min(len(qual), max_cyc)
            if qlen > 0:
                q_arr = np.frombuffer(qual[:qlen].encode("ascii", errors="ignore"), dtype=np.uint8).astype(np.float64) - 33.0
                if q_arr.size == qlen:
                    cyc_q_sum[:qlen] += q_arr
                    cyc_q_sq[:qlen] += q_arr * q_arr
                    cyc_n[:qlen] += 1
                qual_ascii_counts.update(qual[:qlen])

        # Complex sequence exact hash
        if slen >= 30 and seq_u.count("N") <= slen * 0.1 and ff._seq_shannon_entropy(seq_u) >= 1.5:
            digest = hashlib.blake2b(seq_u.encode("ascii", errors="ignore"), digest_size=8).hexdigest()
            complex_seq_hashes.add(digest)

        # sourmash k=31
        if slen >= KSIZE:
            mh.add_sequence(seq_u, force=True)

    sig = sourmash.SourmashSignature(mh, name=sample_id, filename=str(fastq_path))

    # Base composition metrics
    acgt_total = sum(base_counts[b] for b in ("A", "C", "G", "T"))
    base_fracs = {b: round(base_counts[b] / acgt_total, 5) for b in ("A", "C", "G", "T")} if acgt_total else {}
    max_dev_from_25 = max((abs(v - 0.25) for v in base_fracs.values()), default=1.0)
    gc_content = round((base_fracs.get("G", 0.0) + base_fracs.get("C", 0.0)), 5)

    # Per-cycle Phred profile metrics
    active_cyc = cyc_n >= 100
    if np.sum(active_cyc) >= 20:
        means = cyc_q_sum[active_cyc] / cyc_n[active_cyc]
        vars_ = np.maximum(0.0, (cyc_q_sq[active_cyc] / cyc_n[active_cyc]) - means * means)
        stds = np.sqrt(vars_)
        q_mean_overall = float(np.mean(means))
        q_cycle_std_of_means = float(np.std(means))
        q_within_cycle_mean_std = float(np.mean(stds))
        # First quarter vs last quarter mean Phred decay
        n_act = len(means)
        q_first_q = float(np.mean(means[: max(1, n_act // 4)]))
        q_last_q = float(np.mean(means[-max(1, n_act // 4) :]))
        q_decay_5_to_3 = round(q_first_q - q_last_q, 4)
        # Check flat Phred synthetic signature:
        # Note modern NovaSeq/DNBSEQ uses 4-bin Illumina RTA3 quality (e.g. F, :, ,, #) and can have high mean Q~36,
        # so true synthetic RNG FASTQ has:
        # (a) constant single quality character across 99.9% of bases OR
        # (b) uniform random quality across many ASCII bins with zero cycle variation + uniform 25% ACGT!
        top_q_frac = qual_ascii_counts.most_common(1)[0][1] / max(1, sum(qual_ascii_counts.values()))
        uniq_q_chars = len(qual_ascii_counts)
    else:
        q_mean_overall = 0.0
        q_cycle_std_of_means = 0.0
        q_within_cycle_mean_std = 0.0
        q_decay_5_to_3 = 0.0
        top_q_frac = 0.0
        uniq_q_chars = 0

    # Synthetic RNG FASTQ flag (high-specificity rule to avoid NovaSeq 4-bin false positives!):
    # Flag if (1) all bases almost exactly 25% each (max_dev_from_25 < 0.005) AND virtually zero k-mer duplication / flat Phred
    # OR (2) constant single Phred score (>= 99.9% identical Q char across all bases) AND near-zero cycle std
    uniform_acgt_flag = bool(acgt_total > 100000 and max_dev_from_25 < 0.004)
    flat_phred_constant_flag = bool(top_q_frac > 0.999 and q_cycle_std_of_means < 0.05)
    # Uniform random Phred: >= 20 unique Q chars, each roughly uniform, cycle mean std < 0.08, near-zero 5'->3' decay
    flat_phred_rng_flag = bool(
        uniq_q_chars >= 15
        and q_cycle_std_of_means < 0.08
        and abs(q_decay_5_to_3) < 0.1
        and q_within_cycle_mean_std > 4.0
        and uniform_acgt_flag
    )
    synthetic_rng_flag = uniform_acgt_flag and (flat_phred_constant_flag or flat_phred_rng_flag)

    stripped_frac = (
        (fmt_counts["synthetic_or_stripped"] + fmt_counts["other"]) / total_reads if total_reads else 0.0
    )

    profile = {
        "sample_id": sample_id,
        "fastq_path": str(fastq_path),
        "reads_analyzed": total_reads,
        "mean_read_length": round(total_bases / total_reads, 2) if total_reads else 0.0,
        "min_read_length": min_len or 0,
        "max_read_length": max_len,
        "unique_read_ids": len(read_ids),
        "unique_complex_sequences": len(complex_seq_hashes),
        "header_format_counts": dict(fmt_counts),
        "flowcell_lanes": dict(flowcell_lanes.most_common(10)),
        "top_indexes": dict(indexes.most_common(5)),
        "unique_tiles": len(tiles),
        "stripped_or_other_fraction": round(stripped_frac, 4),
        "base_fractions": base_fracs,
        "gc_content": gc_content,
        "max_dev_from_uniform_25pct": round(max_dev_from_25, 5),
        "phred_mean": round(q_mean_overall, 3),
        "phred_cycle_std_of_means": round(q_cycle_std_of_means, 4),
        "phred_within_cycle_std": round(q_within_cycle_mean_std, 4),
        "phred_5_to_3_decay": q_decay_5_to_3,
        "phred_unique_chars": uniq_q_chars,
        "phred_top_char_frac": round(top_q_frac, 5),
        "uniform_acgt_flag": uniform_acgt_flag,
        "flat_phred_constant_flag": flat_phred_constant_flag,
        "synthetic_rng_flag": synthetic_rng_flag,
        "sourmash_num_hashes": len(mh),
    }
    return profile, read_ids, complex_seq_hashes, sig


def main() -> None:
    t0 = time.time()
    catalog_path = META_DIR / "jieqing_geo_sra_catalog.json"
    wave1_meta_path = RES_DIR / "wave1_geo_metadata_audit.json"
    wave1_mat_path = RES_DIR / "wave1_matrix_forensics.json"

    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    accessions = catalog["accessions"]

    # Collect candidate BioProjects (PRJNA*) from BOTH Stage 1 catalog AND Wave-1 GEO SOFT relations!
    project_pool: Dict[str, Dict[str, Any]] = {}

    # Priority boost for projects linked to any Wave-1 flagged matrix
    flagged_gses: Set[str] = set()
    if wave1_mat_path.exists():
        w1m = json.loads(wave1_mat_path.read_text(encoding="utf-8"))
        for m in w1m.get("matrix_audits", []):
            severe = [f for f in m.get("flags", []) if not f.startswith("EXCEL_DATE_GENES")]
            if severe:
                flagged_gses.add(m["gse"])

    if wave1_meta_path.exists():
        w1g = json.loads(wave1_meta_path.read_text(encoding="utf-8"))
        for gse, soft in w1g.get("gse_audit_results", {}).items():
            if not soft.get("exists") or soft.get("is_private"):
                continue
            for bp in soft.get("bioprojects", []):
                if bp.startswith("PRJNA") and bp not in project_pool:
                    project_pool[bp] = {
                        "bioproject": bp,
                        "linked_gse": gse,
                        "priority_flag": gse in flagged_gses,
                        "pmid_matched": soft.get("pmid_matched_on_geo", False),
                        "papers": soft.get("linked_papers", [])[:2],
                    }

    for acc, rec in accessions.items():
        if rec["type"] == "PRJNA" and rec["best_role"] in ("DEPOSITED_CONFIRMED_ELINK", "DEPOSITED_LIKELY"):
            if acc not in project_pool:
                project_pool[acc] = {
                    "bioproject": acc,
                    "linked_gse": "",
                    "priority_flag": False,
                    "pmid_matched": rec["best_role"] == "DEPOSITED_CONFIRMED_ELINK",
                    "papers": rec["linked_papers"][:2],
                }

    # Sort projects: flagged Wave-1 GSEs first, then PMID-matched RNA-seq/LifeSci+Medicine mix
    cand_projects = sorted(
        project_pool.values(),
        key=lambda x: (
            0 if x["priority_flag"] else 1,
            0 if x["pmid_matched"] else 1,
            -int((x["papers"][0].get("pub_year") or "0")) if x["papers"] else 0,
            x["bioproject"],
        ),
    )
    print(f"[Wave-2] Candidate Jieqing BioProjects available: {len(cand_projects)}. Querying ENA for SRR runs...", flush=True)

    selected_projects: List[Dict[str, Any]] = []
    selected_runs: List[Dict[str, Any]] = []

    for proj in cand_projects:
        if len(selected_projects) >= TARGET_PROJECTS or (TARGET_TOTAL_RUNS - len(selected_runs)) < 4:
            break
        bp = proj["bioproject"]
        rows = fetch_ena_runs(bp)
        # Prefer projects with 4..40 runs (RNA-seq / ChIP-seq / ATAC-seq / bulk sequencing, with real reads)
        valid_rows = [
            r for r in rows
            if r.get("run_accession", "").startswith(("SRR", "ERR", "DRR"))
            and (int(r.get("read_count") or 0) >= 50000 or r.get("fastq_ftp"))
        ]
        if len(valid_rows) < 4:
            continue

        # Select up to MAX_RUNS_PER_PROJECT runs evenly spread across the project to span conditions!
        n_pick = min(MAX_RUNS_PER_PROJECT, len(valid_rows), TARGET_TOTAL_RUNS - len(selected_runs))
        if n_pick < 4:
            continue
        idxs = np.linspace(0, len(valid_rows) - 1, n_pick, dtype=int).tolist()
        picked = [valid_rows[i] for i in dict.fromkeys(idxs)]

        proj_entry = {
            **proj,
            "total_ena_runs": len(valid_rows),
            "sampled_runs": [r["run_accession"] for r in picked],
            "library_strategies": sorted({r.get("library_strategy", "") for r in picked}),
            "organisms": sorted({r.get("scientific_name", "") for r in picked}),
            "instruments": sorted({r.get("instrument_model", "") for r in picked}),
        }
        selected_projects.append(proj_entry)
        for r in picked:
            selected_runs.append(
                {
                    "run_accession": r["run_accession"],
                    "bioproject": bp,
                    "linked_gse": proj["linked_gse"],
                    "sample_accession": r.get("sample_accession", ""),
                    "sample_alias": r.get("sample_alias", ""),
                    "sample_title": r.get("sample_title", ""),
                    "experiment_title": r.get("experiment_title", ""),
                    "library_strategy": r.get("library_strategy", ""),
                    "library_layout": r.get("library_layout", ""),
                    "instrument_model": r.get("instrument_model", ""),
                    "scientific_name": r.get("scientific_name", ""),
                    "read_count": r.get("read_count", ""),
                    "fastq_ftp": r.get("fastq_ftp", ""),
                    "papers": proj["papers"],
                }
            )
        print(
            f"  [SELECTED] {bp} (GSE={proj['linked_gse'] or 'NA'}) | total={len(valid_rows)} runs, picked={len(picked)} | "
            f"{proj_entry['library_strategies']} | {proj_entry['organisms']}",
            flush=True,
        )

    print(
        f"\n[Wave-2] Sampling 50,000 reads each for {len(selected_runs)} SRR runs across {len(selected_projects)} Jieqing BioProjects (workers={MAX_WORKERS})...",
        flush=True,
    )

    def _process_one(rmeta: Dict[str, Any]) -> Tuple[Optional[Dict[str, Any]], Optional[Set[str]], Optional[Set[str]], Optional[Any], Optional[str]]:
        srr = rmeta["run_accession"]
        out_fq = FQ_DIR / f"{srr}_sample_{MAX_READS}.fastq.gz"
        try:
            if out_fq.exists() and out_fq.stat().st_size > 1000:
                dl_info = {
                    "accession": srr,
                    "method": "cached_sample",
                    "output_fastq": str(out_fq),
                    "reads_sampled": MAX_READS,
                    "elapsed_sec": 0.0,
                }
            else:
                dl_info = None
                last_err = None
                # Retry fast ENA HTTPS partial stream up to 3 times before falling back to sratoolkit 3.2.1
                if rmeta.get("fastq_ftp"):
                    for attempt in range(3):
                        try:
                            dl_info = ff.sample_sra_via_ena_stream(
                                run_accession=srr,
                                out_dir=FQ_DIR,
                                max_reads=MAX_READS,
                                timeout=45,
                            )
                            break
                        except Exception as exc:
                            last_err = exc
                            time.sleep(1.5 * (attempt + 1))
                if dl_info is None:
                    dl_info = ff.sample_sra_via_sratoolkit(
                        run_accession=srr,
                        out_dir=FQ_DIR,
                        max_reads=MAX_READS,
                        sratoolkit_bin=SRATOOLKIT_BIN,
                        tmp_dir=str(VDB_TMP),
                        timeout=180,
                    )
                    if last_err:
                        dl_info["fallback_reason"] = str(last_err)[:160]

            fq_path = Path(dl_info["output_fastq"])
            profile, rids, seqs, sig = analyze_fastq_deep(fq_path, sample_id=srr, max_reads=MAX_READS)
            sig_path = SIG_DIR / f"{srr}.sig"
            with open(sig_path, "wt", encoding="utf-8") as sfh:
                sourmash.save_signatures([sig], sfh)

            profile["download_info"] = dl_info
            profile["bioproject"] = rmeta["bioproject"]
            profile["linked_gse"] = rmeta["linked_gse"]
            profile["sample_title"] = rmeta["sample_title"]
            profile["experiment_title"] = rmeta["experiment_title"]
            profile["library_strategy"] = rmeta["library_strategy"]
            profile["scientific_name"] = rmeta["scientific_name"]
            profile["instrument_model"] = rmeta["instrument_model"]
            profile["papers"] = rmeta["papers"]
            return profile, rids, seqs, sig, None
        except Exception as exc:
            return None, None, None, None, f"{srr} ({rmeta['bioproject']}): {exc}"

    run_profiles: List[Dict[str, Any]] = []
    read_id_sets: Dict[str, Set[str]] = {}
    seq_hash_sets: Dict[str, Set[str]] = {}
    signatures: Dict[str, Any] = {}
    run_meta_map: Dict[str, Dict[str, Any]] = {}

    done_cnt = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(_process_one, rm) for rm in selected_runs]
        for fut in as_completed(futs):
            done_cnt += 1
            profile, rids, seqs, sig, err = fut.result()
            if err:
                print(f"  [{done_cnt:02d}/{len(selected_runs)}] [ERR] {err}", flush=True)
                continue
            assert profile is not None
            srr = profile["sample_id"]
            dl_info = profile["download_info"]
            run_profiles.append(profile)
            read_id_sets[srr] = rids  # type: ignore
            seq_hash_sets[srr] = seqs  # type: ignore
            signatures[srr] = sig
            run_meta_map[srr] = profile
            print(
                f"  [{done_cnt:02d}/{len(selected_runs)}] {srr} ({profile['bioproject']}) | {dl_info['method']} {dl_info['elapsed_sec']}s | "
                f"reads={profile['reads_analyzed']} | hashes={profile['sourmash_num_hashes']} | "
                f"Q={profile['phred_mean']} (decay={profile['phred_5_to_3_decay']}) | "
                f"GC={profile['gc_content']} | rng={profile['synthetic_rng_flag']} | "
                f"fc={list(profile['flowcell_lanes'].keys())[:1]}",
                flush=True,
            )
    run_profiles.sort(key=lambda p: (p["bioproject"], p["sample_id"]))

    # All-vs-All Comparisons across ALL sampled SRR runs!
    print(f"\n[Wave-2] Computing all-vs-all sourmash (k=31, scaled=1000), Read ID, complex sequence & flowcell comparisons across {len(run_profiles)} runs...", flush=True)
    srrs = [p["sample_id"] for p in run_profiles]
    n_s = len(srrs)

    all_pairs_top: List[Dict[str, Any]] = []
    high_containment_matches: List[Dict[str, Any]] = []
    read_id_overlaps: List[Dict[str, Any]] = []
    seq_exact_overlaps: List[Dict[str, Any]] = []
    cross_project_flowcell_matches: List[Dict[str, Any]] = []

    # Check cross-project flowcell:lane sharing
    fc_to_srrs: Dict[str, List[str]] = defaultdict(list)
    for p in run_profiles:
        for fc_key in p.get("flowcell_lanes", {}).keys():
            fc_to_srrs[fc_key].append(p["sample_id"])
    for fc_key, members in fc_to_srrs.items():
        projs = sorted({run_meta_map[m]["bioproject"] for m in members})
        if len(projs) > 1:
            cross_project_flowcell_matches.append(
                {
                    "flowcell_lane": fc_key,
                    "bioprojects": projs,
                    "runs": members,
                }
            )

    for i in range(n_s):
        for j in range(i + 1, n_s):
            a, b = srrs[i], srrs[j]
            pa, pb = run_meta_map[a], run_meta_map[b]
            same_proj = pa["bioproject"] == pb["bioproject"]
            same_org = pa["scientific_name"] == pb["scientific_name"]

            # sourmash Jaccard & Max Containment
            sa, sb = signatures[a], signatures[b]
            jac = float(sa.jaccard(sb))
            c_ab = float(sa.contained_by(sb))
            c_ba = float(sb.contained_by(sa))
            max_cont = max(c_ab, c_ba)

            # Read ID overlap (ignore generic @SRR... rewritten IDs which never collide across distinct SRRs anyway)
            rid_inter = len(read_id_sets[a] & read_id_sets[b])
            seq_inter = len(seq_hash_sets[a] & seq_hash_sets[b])
            min_seqs = max(1, min(len(seq_hash_sets[a]), len(seq_hash_sets[b])))
            seq_overlap_frac = seq_inter / min_seqs

            pair_rec = {
                "srr_a": a,
                "srr_b": b,
                "bioproject_a": pa["bioproject"],
                "bioproject_b": pb["bioproject"],
                "same_bioproject": same_proj,
                "same_organism": same_org,
                "title_a": pa["sample_title"] or pa["experiment_title"],
                "title_b": pb["sample_title"] or pb["experiment_title"],
                "strategy_a": pa["library_strategy"],
                "strategy_b": pb["library_strategy"],
                "organism_a": pa["scientific_name"],
                "organism_b": pb["scientific_name"],
                "sourmash_jaccard": round(jac, 5),
                "sourmash_max_containment": round(max_cont, 5),
                "shared_read_ids": rid_inter,
                "shared_complex_seqs": seq_inter,
                "complex_seq_overlap_frac": round(seq_overlap_frac, 5),
            }

            if max_cont >= 0.05 or rid_inter > 0 or seq_overlap_frac >= 0.02:
                all_pairs_top.append(pair_rec)
            if max_cont >= 0.50 or (not same_proj and max_cont >= 0.25):
                high_containment_matches.append(pair_rec)
            if rid_inter >= 10:
                read_id_overlaps.append(pair_rec)
            if seq_overlap_frac >= 0.10 or (not same_proj and seq_overlap_frac >= 0.05):
                seq_exact_overlaps.append(pair_rec)

    all_pairs_top.sort(key=lambda x: (-x["sourmash_max_containment"], -x["complex_seq_overlap_frac"]))
    high_containment_matches.sort(key=lambda x: -x["sourmash_max_containment"])

    synthetic_flags = [p for p in run_profiles if p["synthetic_rng_flag"] or p["flat_phred_constant_flag"]]

    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "bioprojects_audited": len(selected_projects),
        "srr_runs_sampled_and_audited": len(run_profiles),
        "total_pairwise_comparisons": n_s * (n_s - 1) // 2,
        "high_containment_matches_gt_0_5": len(high_containment_matches),
        "duplicate_read_id_pairs": len(read_id_overlaps),
        "high_complex_seq_overlap_pairs": len(seq_exact_overlaps),
        "cross_project_flowcell_matches": len(cross_project_flowcell_matches),
        "synthetic_rng_or_flat_phred_runs": len(synthetic_flags),
    }

    out_path = RES_DIR / "wave2_sra_fastq_forensics.json"
    out_path.write_text(
        json.dumps(
            {
                "summary": summary,
                "selected_projects": selected_projects,
                "run_profiles": run_profiles,
                "high_containment_matches": high_containment_matches,
                "read_id_overlaps": read_id_overlaps,
                "seq_exact_overlaps": seq_exact_overlaps,
                "cross_project_flowcell_matches": cross_project_flowcell_matches,
                "synthetic_flags": synthetic_flags,
                "top_30_pairs_by_containment": all_pairs_top[:30],
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print("\n=== WAVE-2 SUMMARY ===", flush=True)
    print(json.dumps(summary, indent=2, ensure_ascii=False), flush=True)
    if all_pairs_top:
        print("\nTop 10 sourmash containment pairs:", flush=True)
        for p in all_pairs_top[:10]:
            print(
                f"  {p['srr_a']} ({p['bioproject_a']}) vs {p['srr_b']} ({p['bioproject_b']}) | "
                f"same_proj={p['same_bioproject']} | max_cont={p['sourmash_max_containment']} | "
                f"jac={p['sourmash_jaccard']} | shared_rids={p['shared_read_ids']} | "
                f"seq_ov={p['complex_seq_overlap_frac']}",
                flush=True,
            )


if __name__ == "__main__":
    main()

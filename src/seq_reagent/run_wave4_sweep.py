#!/usr/bin/env python3
"""Wave-4 R1 Live Hunt Stage 2:
v1.1 Seek & Blastn (--threads 10 cap) + ICLAC v14 + ESM (.docx/.xlsx/.csv/.tsv) & BioC Supp Extractor
+ Wave-1/Wave-2/Wave-3 Cross-Paper Broken Primer Recurrence Watchlist (100+ sequences)
+ Read-only seeded wave4_fingerprints.sqlite (never mutates Wave-1/2/3 DBs).
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import pickle
import shutil
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from typing import Any, Dict, List, Optional, Set, Tuple

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from extract_sequences import EXOGENOUS_TARGETS, NON_MRNA_REFERENCE_TARGETS, ExtractedSequence
from gene_alias_db import GeneAliasDB
from run_jieqing_sweep import check_sequences_against_hg38_genome
from run_wave3_sweep import (
    PRIOR_BROKEN_WATCHLIST,
    _init_worker,
    _process_one_paper,
)
from verify_primers_blast import (
    DEFAULT_BLASTN,
    DEFAULT_DB_DIR,
    PrimerFingerprintDB,
    SequenceVerification,
    _hit_to_summary_dict,
    _preferred_real_genes,
    _run_insilico_pcr,
    _strong_hits,
    _unique_genes,
    _very_strong_hits,
    reverse_complement,
    run_batch_blastn,
)


def build_wave4_watchlist(wave3_l1_csv: str) -> Dict[str, Dict[str, str]]:
    """Combine Wave-1 + Wave-2 + PMC11842857 + ALL 55 Wave-3 verified broken sequences!"""
    wl = dict(PRIOR_BROKEN_WATCHLIST)
    if os.path.isfile(wave3_l1_csv):
        with open(wave3_l1_csv, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                seq = (row.get("sequence_5_to_3") or "").strip().upper()
                if seq and seq not in wl:
                    wl[seq] = {
                        "origin": f"W3:{row.get('pmcid','')}",
                        "pi": row.get("corresponding_authors") or row.get("seed_lab") or "",
                        "label": f"{row.get('claimed_gene','')} ({row.get('blast_actual_target','')[:45]})",
                    }
    return wl


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-4 v1.1 BLAST (--threads 10 cap) + ICLAC v14 + ESM Supp Sweep on R1.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave4")
    parser.add_argument("--wave3-fp-db", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/wave3_fingerprints.sqlite")
    parser.add_argument("--wave3-l1-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/verified_primer_l1_wave3.csv")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR)
    parser.add_argument("--blastn", default=DEFAULT_BLASTN)
    parser.add_argument("--threads", type=int, default=10)
    args = parser.parse_args()

    # Enforce strict <= 10 thread cap on R1 so sibling agents share smoothly
    eff_threads = max(1, min(args.threads, 10))

    t0 = time.perf_counter()
    manifest_path = os.path.join(args.work_dir, "manifest_wave4.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest_obj = json.load(f)

    papers = [r for r in manifest_obj["records"] if r.get("verified_cohort_member")]
    papers_a = [r for r in papers if r["cohort"] == "TargetA_C26_C50"]
    papers_b = [r for r in papers if r["cohort"] == "TargetB_Jieqing500"]
    print(f"[wave4_sweep] Loaded {len(papers)} verified Wave-4 papers (TargetA={len(papers_a)}, TargetB={len(papers_b)}, threads={eff_threads})", flush=True)

    # Seed fresh wave4_fingerprints.sqlite read-only from wave3_fingerprints.sqlite
    fp_db_path = os.path.join(args.work_dir, "wave4_fingerprints.sqlite")
    if os.path.isfile(args.wave3_fp_db):
        shutil.copy2(args.wave3_fp_db, fp_db_path)
        print(f"[wave4_sweep] Seeded fresh {fp_db_path} from Wave-3 fingerprint DB", flush=True)

    gene_db = GeneAliasDB(os.path.join(args.db_dir, "gene_aliases.sqlite"))
    watchlist = build_wave4_watchlist(args.wave3_l1_csv)
    print(f"[wave4_sweep] Loaded {len(watchlist)} W1+W2+W3 verified broken sequences into recurrence watchlist", flush=True)

    watch_lookup: Dict[str, Tuple[str, Dict[str, str]]] = {}
    for seq_k, info in watchlist.items():
        watch_lookup[seq_k] = ("exact", info)
        watch_lookup[reverse_complement(seq_k)] = ("revcomp", info)

    all_extracted: List[ExtractedSequence] = []
    paper_seq_map: Dict[str, List[ExtractedSequence]] = {}
    paper_ctx_map: Dict[str, Dict[str, Any]] = {}
    all_iclac_hits: List[Dict[str, Any]] = []
    watchlist_hits: List[Dict[str, Any]] = []
    supp_stats = Counter()
    global_seq_idx = 0

    print(f"[wave4_sweep] Parallel extraction (workers={eff_threads}) across {len(papers)} papers (JATS XML + ESM .docx/.xlsx + BioC + v1.1 ICLAC)...", flush=True)
    t_ext0 = time.perf_counter()
    p_by_id = {p["pmcid"]: p for p in papers}
    done_n = 0
    with ProcessPoolExecutor(max_workers=eff_threads, initializer=_init_worker, initargs=(args.db_dir,)) as ex:
        for res in ex.map(_process_one_paper, papers, chunksize=4):
            done_n += 1
            pmcid = res["pmcid"]
            p = p_by_id[pmcid]
            for k, v in res["supp_counts"].items():
                supp_stats[k] += v
            dedup_pseqs: List[ExtractedSequence] = res["seqs"]
            for s in dedup_pseqs:
                global_seq_idx += 1
                s.seq_id = f"SEQ{global_seq_idx:06d}"
            if dedup_pseqs:
                paper_seq_map[pmcid] = dedup_pseqs
                all_extracted.extend(dedup_pseqs)
                for s in dedup_pseqs:
                    if s.sequence_dna in watch_lookup:
                        mtype, winfo = watch_lookup[s.sequence_dna]
                        watchlist_hits.append({
                            "wave4_pmcid": pmcid,
                            "wave4_cohort": p["cohort"],
                            "wave4_seed_labs": p.get("seed_labs_verified", []),
                            "wave4_year": p.get("year"),
                            "wave4_doi": p.get("doi"),
                            "wave4_journal": p.get("journal"),
                            "wave4_grants": p.get("nsfc_jieqing_grants", []),
                            "wave4_source_file": os.path.basename(s.source_file or ""),
                            "wave4_claimed_gene": s.claimed_gene,
                            "wave4_role": s.role,
                            "wave4_sequence": s.sequence_dna,
                            "wave4_context": s.context_snippet,
                            "match_type": mtype,
                            "prior_origin": winfo,
                        })
            paper_ctx_map[pmcid] = res["pctx"]
            all_iclac_hits.extend(res["iclac_hits"])
            if done_n % 50 == 0 or done_n == len(papers):
                tot_supp_seqs = sum(v for k, v in supp_stats.items() if k.startswith("seqs_"))
                print(f"  [extract] {done_n}/{len(papers)} papers | seqs={len(all_extracted)} (supp={tot_supp_seqs}) | iclac_raw={len(all_iclac_hits)} | watchlist={len(watchlist_hits)} | dt={time.perf_counter()-t_ext0:.1f}s", flush=True)

    t_extract = time.perf_counter() - t_ext0
    tot_supp_files = sum(v for k, v in supp_stats.items() if k.startswith("files_"))
    tot_supp_seqs = sum(v for k, v in supp_stats.items() if k.startswith("seqs_"))
    print(f"[wave4_sweep] Extraction DONE in {t_extract:.1f}s: {len(all_extracted)} seqs ({len({s.sequence_dna for s in all_extracted})} unique) across {len(paper_seq_map)} papers | supp_files={tot_supp_files}, supp_seqs={tot_supp_seqs} ({dict(supp_stats)})", flush=True)
    if watchlist_hits:
        print(f"  [ALERT] PRIOR W1/W2/W3 BROKEN PRIMER WATCHLIST HITS: {len(watchlist_hits)}!!", flush=True)
        for wh in watchlist_hits[:15]:
            print(f"    {wh['wave4_pmcid']} ({wh['wave4_seed_labs'] or wh['wave4_cohort']}) claimed={wh['wave4_claimed_gene']} seq={wh['wave4_sequence']} -> {wh['prior_origin']}", flush=True)

    # Deduplicated batch BLAST across human_transcripts and mouse_transcripts (strictly 10 threads!)
    unique_seq_to_rep_id: Dict[str, str] = {}
    rep_seqs: List[ExtractedSequence] = []
    for s in all_extracted:
        if s.sequence_dna not in unique_seq_to_rep_id:
            unique_seq_to_rep_id[s.sequence_dna] = s.seq_id
            rep_seqs.append(s)

    blast_cache_path = os.path.join(args.work_dir, "blast_cache_wave4.pkl")
    if os.path.isfile(blast_cache_path):
        print(f"[wave4_sweep] Loading cached dual-species BLAST from {blast_cache_path}...", flush=True)
        with open(blast_cache_path, "rb") as f:
            cache_obj = pickle.load(f)
        u_human_hits = cache_obj["u_human_hits"]
        u_mouse_hits = cache_obj["u_mouse_hits"]
        t_human = cache_obj["t_human"]
        t_mouse = cache_obj["t_mouse"]
    else:
        print(f"[wave4_sweep] Running batch blastn-short on {len(rep_seqs)} unique seqs (from {len(all_extracted)} total, threads={eff_threads})...", flush=True)
        human_db = os.path.join(args.db_dir, "human_transcripts")
        mouse_db = os.path.join(args.db_dir, "mouse_transcripts")
        u_human_hits, t_human = run_batch_blastn(
            rep_seqs,
            blastn_bin=args.blastn,
            db_path=human_db,
            species="human",
            threads=eff_threads,
        )
        u_mouse_hits, t_mouse = run_batch_blastn(
            rep_seqs,
            blastn_bin=args.blastn,
            db_path=mouse_db,
            species="mouse",
            threads=eff_threads,
        )
        print(f"[wave4_sweep] Dual-species BLAST DONE: human={t_human:.2f}s, mouse={t_mouse:.2f}s, total={t_human+t_mouse:.2f}s", flush=True)
        with open(blast_cache_path, "wb") as f:
            pickle.dump({"u_human_hits": u_human_hits, "u_mouse_hits": u_mouse_hits, "t_human": t_human, "t_mouse": t_mouse}, f)
        print(f"[wave4_sweep] Cached dual-species BLAST results to {blast_cache_path}", flush=True)

    human_hits_map = {s.seq_id: u_human_hits.get(unique_seq_to_rep_id[s.sequence_dna], []) for s in all_extracted}
    mouse_hits_map = {s.seq_id: u_mouse_hits.get(unique_seq_to_rep_id[s.sequence_dna], []) for s in all_extracted}

    fp_db = PrimerFingerprintDB(fp_db_path)
    all_verifications: List[Dict[str, Any]] = []
    all_pair_checks: List[Dict[str, Any]] = []
    candidate_l1_seqs: List[Dict[str, Any]] = []
    candidate_l1_pairs: List[Dict[str, Any]] = []
    cross_paper_l2_hits: List[Dict[str, Any]] = []
    per_paper_vers: Dict[str, List[SequenceVerification]] = {}

    for p in papers:
        pmcid = p["pmcid"]
        pseqs = paper_seq_map.get(pmcid, [])
        if not pseqs:
            continue
        pvers: List[SequenceVerification] = []
        ver_by_id: Dict[str, SequenceVerification] = {}

        for s in pseqs:
            h_all = human_hits_map.get(s.seq_id, [])
            m_all = mouse_hits_map.get(s.seq_id, [])
            h_strong = _strong_hits(h_all)
            m_strong = _strong_hits(m_all)
            h_vstrong = _very_strong_hits(h_all)
            m_vstrong = _very_strong_hits(m_all)

            top_h_genes = _unique_genes(_preferred_real_genes(h_strong))
            top_m_genes = _unique_genes(_preferred_real_genes(m_strong))
            best_h = _preferred_real_genes(h_strong)[0] if h_strong else (h_all[0] if h_all else None)
            best_m = _preferred_real_genes(m_strong)[0] if m_strong else (m_all[0] if m_all else None)

            verdict = "UNCLAIMED_VERIFIED"
            tier = None
            category = None
            confidence = 0.0
            matched_claimed = False
            match_reason = "no_claimed_gene"
            summary_zh = ""

            if s.is_negative_control or s.role == "nc":
                nc_targets_h = [h for h in h_vstrong if h.length >= 18 and h.effective_mismatches <= 1]
                nc_targets_m = [h for h in m_vstrong if h.length >= 18 and h.effective_mismatches <= 1]
                nc_hits = (_preferred_real_genes(nc_targets_m) or _preferred_real_genes(nc_targets_h)) if s.claimed_species == "mouse" else (_preferred_real_genes(nc_targets_h) or _preferred_real_genes(nc_targets_m))
                if nc_hits:
                    top = nc_hits[0]
                    target_genes = _unique_genes(nc_hits, limit=5)
                    verdict = "NC_TARGETS_REAL_GENE"
                    tier = "L1"
                    category = "primer_nc_targets_real_gene"
                    confidence = 0.99 if top.effective_mismatches == 0 else 0.95
                    match_reason = f"nc_hits_{top.species}:{top.gene_symbol}"
                    summary_zh = f"阴性对照 `{s.claimed_gene_raw or 'NC'}` 命中真实 {top.species} 基因 {', '.join(target_genes)} ({top.sseqid}, {top.pident:.1f}%, {top.length}/{top.qlen} nt)"
                else:
                    verdict = "VALID_NC"
                    confidence = 0.95
                    match_reason = "no_real_transcript_target"
            elif s.claimed_gene and (
                s.claimed_gene.upper() in EXOGENOUS_TARGETS
                or s.claimed_gene.upper() in NON_MRNA_REFERENCE_TARGETS
            ):
                verdict = "SKIPPED_EXOGENOUS"
                confidence = 0.90
                match_reason = "exogenous_or_non_mrna_reference_target"
            elif s.claimed_gene:
                claimed_res = gene_db.resolve_gene(s.claimed_gene_raw or s.claimed_gene)

                def _matches_in(hit_list):
                    matched_list = []
                    reason = ""
                    for h in hit_list:
                        ok, r = gene_db.is_same_gene(s.claimed_gene_raw or s.claimed_gene, h.gene_symbol, h.ensg_id, h.species)
                        if ok:
                            matched_list.append(h)
                            if not reason:
                                reason = r
                    return matched_list, reason

                h_claimed_strong, h_reason = _matches_in(h_strong)
                m_claimed_strong, m_reason = _matches_in(m_strong)
                h_relaxed = [h for h in h_all if h.effective_mismatches <= 3 and h.qcov >= 0.80]
                m_relaxed = [h for h in m_all if h.effective_mismatches <= 3 and h.qcov >= 0.80]
                h_claimed_relaxed, _ = _matches_in(h_relaxed)
                m_claimed_relaxed, _ = _matches_in(m_relaxed)

                if s.claimed_species == "human" and h_claimed_strong:
                    best_h = _preferred_real_genes(h_claimed_strong)[0]
                    verdict = "VALID"
                    matched_claimed = True
                    match_reason = f"human:{h_reason}"
                    confidence = 0.99 if best_h.effective_mismatches == 0 else 0.92
                elif s.claimed_species == "mouse" and m_claimed_strong:
                    best_m = _preferred_real_genes(m_claimed_strong)[0]
                    verdict = "VALID"
                    matched_claimed = True
                    match_reason = f"mouse:{m_reason}"
                    confidence = 0.99 if best_m.effective_mismatches == 0 else 0.92
                elif s.claimed_species is None and (h_claimed_strong or m_claimed_strong):
                    verdict = "VALID"
                    matched_claimed = True
                    match_reason = f"human:{h_reason}" if h_claimed_strong else f"mouse:{m_reason}"
                    confidence = 0.98
                elif s.claimed_species == "mouse" and not m_claimed_strong and not m_claimed_relaxed and h_claimed_strong and _very_strong_hits(h_claimed_strong):
                    top_h = _preferred_real_genes(_very_strong_hits(h_claimed_strong))[0]
                    best_h = top_h
                    verdict = "SPECIES_MISMATCH"
                    tier = "L1"
                    category = "primer_species_mismatch"
                    confidence = 0.98 if top_h.effective_mismatches == 0 else 0.93
                    match_reason = f"claimed_mouse_but_human_only:{top_h.gene_symbol}"
                    summary_zh = f"声称鼠源 `{s.claimed_gene}`，鼠转录组无匹配，人源 `{top_h.gene_symbol}` 匹配 ({top_h.pident:.1f}%, {top_h.length}/{top_h.qlen} nt)"
                elif s.claimed_species == "human" and not h_claimed_strong and not h_claimed_relaxed and m_claimed_strong and _very_strong_hits(m_claimed_strong):
                    top_m = _preferred_real_genes(_very_strong_hits(m_claimed_strong))[0]
                    best_m = top_m
                    verdict = "SPECIES_MISMATCH"
                    tier = "L1"
                    category = "primer_species_mismatch"
                    confidence = 0.98 if top_m.effective_mismatches == 0 else 0.93
                    match_reason = f"claimed_human_but_mouse_only:{top_m.gene_symbol}"
                    summary_zh = f"声称人源 `{s.claimed_gene}`，人转录组无匹配，鼠源 `{top_m.gene_symbol}` 匹配 ({top_m.pident:.1f}%, {top_m.length}/{top_m.qlen} nt)"
                elif (not h_claimed_relaxed and not m_claimed_relaxed) and (h_vstrong or m_vstrong):
                    if s.is_genomic_context:
                        verdict = "UNVERIFIED_GENOMIC"
                        confidence = 0.50
                        match_reason = "genomic_chip_or_cloning_context_excluded"
                    else:
                        cand = (_preferred_real_genes(m_vstrong) or _preferred_real_genes(h_vstrong)) if s.claimed_species == "mouse" else (_preferred_real_genes(h_vstrong) or _preferred_real_genes(m_vstrong))
                        top = cand[0]
                        actual_genes = _unique_genes(cand, limit=5)
                        verdict = "WRONG_GENE"
                        tier = "L1"
                        category = "primer_wrong_gene_target"
                        confidence = 0.99 if top.effective_mismatches == 0 else 0.94
                        match_reason = f"claimed_{s.claimed_gene}_actual_{top.species}:{top.gene_symbol}"
                        summary_zh = f"声称 `{s.claimed_gene}`，实际命中 {top.species} `{', '.join(actual_genes)}` ({top.sseqid}, {top.pident:.1f}%, {top.length}/{top.qlen} nt)"
                elif not h_relaxed and not m_relaxed:
                    if s.is_genomic_context:
                        verdict = "UNVERIFIED_GENOMIC"
                        confidence = 0.50
                        match_reason = "genomic_or_cloning_context"
                    elif claimed_res.known:
                        verdict = "NO_MATCH_NONSENSE"
                        tier = "L1"
                        category = "primer_no_match_nonsense"
                        confidence = 0.92
                        match_reason = "no_match_in_human_or_mouse_transcriptome"
                        summary_zh = f"声称已知基因 `{s.claimed_gene}`，但在人/鼠全转录组库均无匹配"
                    else:
                        verdict = "UNVERIFIED_GENOMIC"
                        confidence = 0.40
                        match_reason = "unknown_gene_no_hit"
                elif h_claimed_relaxed or m_claimed_relaxed:
                    verdict = "VALID"
                    matched_claimed = True
                    match_reason = "relaxed_match"
                    confidence = 0.80
                else:
                    verdict = "UNVERIFIED_GENOMIC"
                    confidence = 0.50
                    match_reason = "ambiguous_partial"

            ver = SequenceVerification(
                seq_id=s.seq_id,
                sequence_dna=s.sequence_dna,
                length=s.length,
                claimed_gene=s.claimed_gene,
                claimed_gene_raw=s.claimed_gene_raw,
                claimed_species=s.claimed_species,
                role=s.role,
                is_negative_control=s.is_negative_control,
                is_genomic_context=s.is_genomic_context,
                pair_group=s.pair_group,
                verdict=verdict,
                tier=tier,
                category=category,
                confidence=confidence,
                matched_claimed_gene=matched_claimed,
                match_reason=match_reason,
                top_human_genes=top_h_genes,
                top_mouse_genes=top_m_genes,
                best_human_hit=_hit_to_summary_dict(best_h),
                best_mouse_hit=_hit_to_summary_dict(best_m),
                cross_paper_matches=[],
                summary_zh=summary_zh,
                location=s.location,
                source_file=s.source_file,
                context_snippet=s.context_snippet,
            )
            pvers.append(ver)
            ver_by_id[s.seq_id] = ver

        per_paper_vers[pmcid] = pvers
        fp_db.register_batch(pmcid, p.get("doi"), pvers)

        pairs = _run_insilico_pcr(pseqs, ver_by_id, human_hits_map, mouse_hits_map, gene_db)
        for pr in pairs:
            pr_dict = asdict(pr)
            pr_dict.update({
                "pmcid": pmcid,
                "cohort": p["cohort"],
                "seed_labs_verified": p.get("seed_labs_verified", []),
                "doi": p.get("doi"),
                "year": p.get("year"),
                "grants": p.get("nsfc_jieqing_grants", []),
            })
            all_pair_checks.append(pr_dict)
            if pr.tier == "L1":
                pr_dict["paper_title"] = p.get("title")
                pr_dict["paper_ctx"] = paper_ctx_map.get(pmcid, {})
                candidate_l1_pairs.append(pr_dict)

    # Pass 2: Cross-paper fingerprint check across Wave-1 + Wave-2 + Wave-3 + Wave-4!
    for p in papers:
        pmcid = p["pmcid"]
        for ver in per_paper_vers.get(pmcid, []):
            raw_cross = fp_db.find_cross_paper_matches(ver.sequence_dna, pmcid)
            sig = []
            for cm in raw_cross:
                is_hk = gene_db.is_housekeeping(ver.claimed_gene or "") or gene_db.is_housekeeping(cm.get("claimed_gene") or "")
                gene_conflict = False
                if ver.claimed_gene and cm.get("claimed_gene") and not ver.is_negative_control:
                    same_g, _ = gene_db.is_same_gene(ver.claimed_gene, cm["claimed_gene"])
                    gene_conflict = not same_g
                cm["is_housekeeping"] = is_hk
                cm["gene_conflict"] = gene_conflict
                cm["either_anomalous"] = bool(ver.tier == "L1" or cm.get("is_anomalous"))
                if cm["either_anomalous"] or cm["gene_conflict"] or not cm["is_housekeeping"]:
                    sig.append(cm)
            ver.cross_paper_matches = sig
            if sig:
                cross_paper_l2_hits.append({
                    "pmcid": pmcid,
                    "cohort": p["cohort"],
                    "seed_labs_verified": p.get("seed_labs_verified", []),
                    "doi": p.get("doi"),
                    "seq_id": ver.seq_id,
                    "sequence_dna": ver.sequence_dna,
                    "claimed_gene": ver.claimed_gene,
                    "verdict": ver.verdict,
                    "source_file": os.path.basename(ver.source_file or ""),
                    "matched_papers": sig[:8],
                })

            vd = asdict(ver)
            vd.update({
                "pmcid": pmcid,
                "cohort": p["cohort"],
                "seed_labs_verified": p.get("seed_labs_verified", []),
                "doi": p.get("doi"),
                "year": p.get("year"),
                "grants": p.get("nsfc_jieqing_grants", []),
            })
            all_verifications.append(vd)
            if ver.tier == "L1":
                vd_rev = dict(vd)
                vd_rev.update({
                    "paper_title": p.get("title"),
                    "journal": p.get("journal"),
                    "corresponding_authors": p.get("corresponding_authors", []),
                    "affiliations": p.get("affiliations", []),
                    "paper_ctx": paper_ctx_map.get(pmcid, {}),
                })
                candidate_l1_seqs.append(vd_rev)

    fp_db.close()
    gene_db.close()

    print(f"[wave4_sweep] Secondary GRCh38 genomic DNA BLAST on {len(candidate_l1_seqs)} candidate L1 seqs (threads={eff_threads})...", flush=True)
    genome_query_map = {c["seq_id"]: c["sequence_dna"] for c in candidate_l1_seqs}
    genome_hits = check_sequences_against_hg38_genome(genome_query_map, threads=eff_threads)
    for c in candidate_l1_seqs:
        c["hg38_genome_hit"] = genome_hits.get(c["seq_id"])

    a_seq_papers = sum(1 for p in papers_a if p["pmcid"] in paper_seq_map)
    b_seq_papers = sum(1 for p in papers_b if p["pmcid"] in paper_seq_map)

    raw_summary = {
        "total_verified_wave4_papers": len(papers),
        "target_a_verified_papers": len(papers_a),
        "target_a_papers_with_sequences": a_seq_papers,
        "target_a_by_lab": manifest_obj.get("target_a_by_lab", {}),
        "target_b_verified_papers": len(papers_b),
        "target_b_papers_with_sequences": b_seq_papers,
        "papers_with_sequences": len(paper_seq_map),
        "supp_parse_stats": dict(supp_stats),
        "supp_files_parsed": tot_supp_files,
        "supp_seqs_extracted": tot_supp_seqs,
        "total_sequences_extracted": len(all_extracted),
        "unique_sequences": len({s.sequence_dna for s in all_extracted}),
        "verdict_counts": dict(Counter(v["verdict"] for v in all_verifications)),
        "candidate_l1_seq_count": len(candidate_l1_seqs),
        "candidate_l1_seq_by_cohort": dict(Counter(c["cohort"] for c in candidate_l1_seqs)),
        "candidate_l1_categories": dict(Counter(c["category"] for c in candidate_l1_seqs)),
        "total_primer_pairs": len(all_pair_checks),
        "pair_verdict_counts": dict(Counter(p["verdict"] for p in all_pair_checks)),
        "candidate_l1_pair_count": len(candidate_l1_pairs),
        "cross_paper_l2_count": len(cross_paper_l2_hits),
        "prior_watchlist_recurrence_count": len(watchlist_hits),
        "raw_iclac_hit_count": len(all_iclac_hits),
        "raw_iclac_by_cohort": dict(Counter(h["cohort"] for h in all_iclac_hits)),
        "raw_iclac_unique_papers": len({h["pmcid"] for h in all_iclac_hits}),
        "raw_iclac_line_counts": dict(Counter(h["canonical_name"] for h in all_iclac_hits)),
        "timing": {
            "extract_sec": round(t_extract, 2),
            "human_blast_sec": round(t_human, 3),
            "mouse_blast_sec": round(t_mouse, 3),
            "total_blast_sec": round(t_human + t_mouse, 3),
            "total_sweep_sec": round(time.perf_counter() - t0, 2),
        },
    }

    with open(os.path.join(args.work_dir, "raw_wave4_summary.json"), "w", encoding="utf-8") as f:
        json.dump(raw_summary, f, indent=2, ensure_ascii=False)
    with open(os.path.join(args.work_dir, "candidate_l1_review_wave4.json"), "w", encoding="utf-8") as f:
        json.dump(
            {
                "candidate_l1_sequences": candidate_l1_seqs,
                "candidate_l1_pairs": candidate_l1_pairs,
                "cross_paper_l2_hits": cross_paper_l2_hits,
            },
            f,
            indent=2,
            ensure_ascii=False,
        )
    with open(os.path.join(args.work_dir, "candidate_iclac_review_wave4.json"), "w", encoding="utf-8") as f:
        json.dump(all_iclac_hits, f, indent=2, ensure_ascii=False)
    with open(os.path.join(args.work_dir, "watchlist_recurrence_hits.json"), "w", encoding="utf-8") as f:
        json.dump(watchlist_hits, f, indent=2, ensure_ascii=False)

    print("\n=== RAW WAVE-4 SWEEP SUMMARY ===", flush=True)
    print(json.dumps(raw_summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

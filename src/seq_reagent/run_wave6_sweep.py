#!/usr/bin/env python3
"""Wave-6 R1 Live Hunt Stage 2:
v1.1 Seek & Blastn (--threads 10 strict cap) + ICLAC v14 + ESM (.docx/.xlsx) & BioC Supp Extractor
across THREE strictly isolated cohorts:
  - TargetA_C65_C87 (China C65-C87 hubs)
  - TargetB_CN_Flagship_2024_2026 (China unflagged 2024-2026 baseline)
  - TargetC_USEU_Top6_Control (N=100 US/EU Top-6 external control — STRICT QUARANTINE!)

STRICT QUARANTINE GUARANTEE:
  - China Target A + Target B sequences register into wave6_fingerprints.sqlite (read-only copy of Wave-5 DB)
    and write raw candidates to candidate_l1_review_wave6_china.json & candidate_iclac_review_wave6_china.json.
  - Target C US/EU Top-6 papers NEVER enter China's fingerprint DB or China's candidate JSONs; they write
    exclusively to quarantined candidate_l1_review_wave6_intl.json & candidate_iclac_review_wave6_intl.json!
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
from typing import Any, Dict, List, Tuple

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from extract_sequences import EXOGENOUS_TARGETS, NON_MRNA_REFERENCE_TARGETS, ExtractedSequence
from gene_alias_db import GeneAliasDB
from run_wave3_sweep import _init_worker, _process_one_paper
from run_wave5_sweep import build_wave5_watchlist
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


def build_wave6_watchlist(w3_csv: str, w4_csv: str, w5_csv: str) -> Dict[str, Dict[str, str]]:
    """Combine Wave-1..Wave-5 verified broken sequences into cross-paper recurrence watchlist!"""
    wl = build_wave5_watchlist(w3_csv, w4_csv)
    if os.path.isfile(w5_csv):
        with open(w5_csv, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                for col in ("forward_seq", "reverse_seq"):
                    seq = (row.get(col) or "").strip().upper()
                    if len(seq) >= 16 and seq not in wl:
                        wl[seq] = {
                            "origin": f"W5:{row.get('pmcid','')}",
                            "pi": row.get("seed_pi_verified") or row.get("corresponding_authors") or "",
                            "label": f"{row.get('claimed_gene','')} -> {row.get('actual_target','')[:45]}",
                        }
    return wl


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-6 v1.1 BLAST (--threads 10) + ICLAC v14 + Quarantined US/EU Top-6 Control on R1.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave6")
    parser.add_argument("--wave5-fp-db", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave5/wave5_fingerprints.sqlite")
    parser.add_argument("--wave3-l1-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/verified_primer_l1_wave3.csv")
    parser.add_argument("--wave4-l1-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave4/verified_primer_l1_wave4.csv")
    parser.add_argument("--wave5-l1-csv", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave5/verified_primer_l1_wave5.csv")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR)
    parser.add_argument("--blastn", default=DEFAULT_BLASTN)
    parser.add_argument("--threads", type=int, default=10)
    args = parser.parse_args()

    eff_threads = max(1, min(args.threads, 10))
    t0 = time.perf_counter()

    mpath = os.path.join(args.work_dir, "manifest_wave6.json")
    manifest_obj = json.load(open(mpath, "r", encoding="utf-8"))
    papers = [r for r in manifest_obj["records"] if r.get("verified_cohort_member")]
    papers_a = [r for r in papers if r["cohort"] == "TargetA_C65_C87"]
    papers_b = [r for r in papers if r["cohort"] == "TargetB_CN_Flagship_2024_2026"]
    papers_c = [r for r in papers if r["cohort"] == "TargetC_USEU_Top6_Control"]
    print(f"[wave6_sweep] Loaded {len(papers)} verified papers (A={len(papers_a)}, B={len(papers_b)}, C_USEU={len(papers_c)}, threads={eff_threads})", flush=True)

    # Read-only seed wave6_fingerprints.sqlite from Wave-5 DB (China cohorts ONLY!)
    fp_db_path = os.path.join(args.work_dir, "wave6_fingerprints.sqlite")
    if os.path.isfile(args.wave5_fp_db):
        shutil.copy2(args.wave5_fp_db, fp_db_path)
        print(f"[wave6_sweep] Seeded fresh {fp_db_path} read-only from Wave-5 DB", flush=True)

    gene_db = GeneAliasDB(os.path.join(args.db_dir, "gene_aliases.sqlite"))
    watchlist = build_wave6_watchlist(args.wave3_l1_csv, args.wave4_l1_csv, args.wave5_l1_csv)
    print(f"[wave6_sweep] Loaded {len(watchlist)} W1-W5 verified broken sequences into watchlist", flush=True)
    watch_lookup = {}
    for seq_k, info in watchlist.items():
        watch_lookup[seq_k] = ("exact", info)
        watch_lookup[reverse_complement(seq_k)] = ("revcomp", info)

    all_extracted: List[ExtractedSequence] = []
    paper_seq_map: Dict[str, List[ExtractedSequence]] = {}
    paper_ctx_map: Dict[str, Dict[str, Any]] = {}
    iclac_china: List[Dict[str, Any]] = []
    iclac_intl: List[Dict[str, Any]] = []
    watchlist_hits_china: List[Dict[str, Any]] = []
    watchlist_hits_intl: List[Dict[str, Any]] = []
    supp_stats_all = Counter()
    supp_stats_by_cohort: Dict[str, Counter] = {
        "TargetA_C65_C87": Counter(),
        "TargetB_CN_Flagship_2024_2026": Counter(),
        "TargetC_USEU_Top6_Control": Counter(),
    }
    seq_count_by_cohort = Counter()
    seq_papers_by_cohort = Counter()
    global_seq_idx = 0

    print(f"[wave6_sweep] Parallel extraction (workers={eff_threads}) across {len(papers)} papers (XML + ESM .docx/.xlsx + BioC + ICLAC v14)...", flush=True)
    t_ext0 = time.perf_counter()
    p_by_id = {p["pmcid"]: p for p in papers}
    done_n = 0
    with ProcessPoolExecutor(max_workers=eff_threads, initializer=_init_worker, initargs=(args.db_dir,)) as ex:
        for res in ex.map(_process_one_paper, papers, chunksize=4):
            done_n += 1
            pmcid = res["pmcid"]
            p = p_by_id[pmcid]
            coh = p["cohort"]
            is_intl = bool(p.get("is_intl_control"))
            for k, v in res["supp_counts"].items():
                supp_stats_all[k] += v
                supp_stats_by_cohort[coh][k] += v
            dedup: List[ExtractedSequence] = res["seqs"]
            for s in dedup:
                global_seq_idx += 1
                s.seq_id = f"SEQ{global_seq_idx:06d}"
            if dedup:
                paper_seq_map[pmcid] = dedup
                all_extracted.extend(dedup)
                seq_papers_by_cohort[coh] += 1
                seq_count_by_cohort[coh] += len(dedup)
                for s in dedup:
                    if s.sequence_dna in watch_lookup:
                        mt, wi = watch_lookup[s.sequence_dna]
                        rec_w = {
                            "wave6_pmcid": pmcid,
                            "wave6_cohort": coh,
                            "wave6_claimed_gene": s.claimed_gene,
                            "wave6_sequence": s.sequence_dna,
                            "match_type": mt,
                            "prior_origin": wi,
                            "wave6_context": s.context_snippet,
                        }
                        (watchlist_hits_intl if is_intl else watchlist_hits_china).append(rec_w)
            paper_ctx_map[pmcid] = res["pctx"]
            for ih in res["iclac_hits"]:
                ih["cohort"] = coh
                ih["is_intl_control"] = is_intl
                ih["useu_institution"] = p.get("useu_institution", "")
                (iclac_intl if is_intl else iclac_china).append(ih)
            if done_n % 60 == 0 or done_n == len(papers):
                tot_supp_s = sum(v for k, v in supp_stats_all.items() if k.startswith("seqs_"))
                print(f"  [extract] {done_n}/{len(papers)} | seqs={len(all_extracted)} (supp={tot_supp_s}) | iclac_cn={len(iclac_china)} iclac_intl={len(iclac_intl)} | dt={time.perf_counter()-t_ext0:.1f}s", flush=True)

    t_extract = time.perf_counter() - t_ext0
    print(f"[wave6_sweep] Extraction DONE in {t_extract:.1f}s: seq_papers={dict(seq_papers_by_cohort)} seqs={dict(seq_count_by_cohort)}", flush=True)

    # Deduplicated batch BLAST across human_transcripts & mouse_transcripts (--threads 10 strict cap!)
    uniq_to_rep: Dict[str, str] = {}
    rep_seqs: List[ExtractedSequence] = []
    for s in all_extracted:
        if s.sequence_dna not in uniq_to_rep:
            uniq_to_rep[s.sequence_dna] = s.seq_id
            rep_seqs.append(s)

    blast_cache_path = os.path.join(args.work_dir, "blast_cache_wave6.pkl")
    if os.path.isfile(blast_cache_path):
        print(f"[wave6_sweep] Loading cached BLAST from {blast_cache_path}...", flush=True)
        cache = pickle.load(open(blast_cache_path, "rb"))
        u_h, u_m, t_h, t_m = cache["u_h"], cache["u_m"], cache["t_h"], cache["t_m"]
    else:
        print(f"[wave6_sweep] Running batch blastn-short on {len(rep_seqs)} unique seqs (from {len(all_extracted)} total, threads={eff_threads})...", flush=True)
        u_h, t_h = run_batch_blastn(rep_seqs, blastn_bin=args.blastn, db_path=os.path.join(args.db_dir, "human_transcripts"), species="human", threads=eff_threads)
        u_m, t_m = run_batch_blastn(rep_seqs, blastn_bin=args.blastn, db_path=os.path.join(args.db_dir, "mouse_transcripts"), species="mouse", threads=eff_threads)
        print(f"[wave6_sweep] Dual-species BLAST DONE: human={t_h:.1f}s, mouse={t_m:.1f}s, total={t_h+t_m:.1f}s", flush=True)
        pickle.dump({"u_h": u_h, "u_m": u_m, "t_h": t_h, "t_m": t_m}, open(blast_cache_path, "wb"))

    human_hits_map = {s.seq_id: u_h.get(uniq_to_rep[s.sequence_dna], []) for s in all_extracted}
    mouse_hits_map = {s.seq_id: u_m.get(uniq_to_rep[s.sequence_dna], []) for s in all_extracted}

    fp_db = PrimerFingerprintDB(fp_db_path)
    cand_l1_seqs_cn: List[Dict[str, Any]] = []
    cand_l1_pairs_cn: List[Dict[str, Any]] = []
    cand_l1_seqs_intl: List[Dict[str, Any]] = []
    cand_l1_pairs_intl: List[Dict[str, Any]] = []
    verdict_counts_cn = Counter()
    verdict_counts_intl = Counter()
    pair_verdicts_cn = Counter()
    pair_verdicts_intl = Counter()

    for p in papers:
        pmcid = p["pmcid"]
        pseqs = paper_seq_map.get(pmcid, [])
        if not pseqs:
            continue
        is_intl = bool(p.get("is_intl_control"))
        pvers: List[SequenceVerification] = []
        ver_by_id: Dict[str, SequenceVerification] = {}

        for s in pseqs:
            h_all = human_hits_map.get(s.seq_id, [])
            m_all = mouse_hits_map.get(s.seq_id, [])
            h_strong = _strong_hits(h_all); m_strong = _strong_hits(m_all)
            h_vstrong = _very_strong_hits(h_all); m_vstrong = _very_strong_hits(m_all)
            top_h_genes = _unique_genes(_preferred_real_genes(h_strong))
            top_m_genes = _unique_genes(_preferred_real_genes(m_strong))
            best_h = _preferred_real_genes(h_strong)[0] if h_strong else (h_all[0] if h_all else None)
            best_m = _preferred_real_genes(m_strong)[0] if m_strong else (m_all[0] if m_all else None)
            verdict = "UNCLAIMED_VERIFIED"; tier = None; category = None; confidence = 0.0; matched_claimed = False; match_reason = "no_claimed_gene"; summary_zh = ""

            if s.is_negative_control or s.role == "nc":
                nc_h = [h for h in h_vstrong if h.length >= 18 and h.effective_mismatches <= 1]
                nc_m = [h for h in m_vstrong if h.length >= 18 and h.effective_mismatches <= 1]
                nc_hits = (_preferred_real_genes(nc_m) or _preferred_real_genes(nc_h)) if s.claimed_species == "mouse" else (_preferred_real_genes(nc_h) or _preferred_real_genes(nc_m))
                if nc_hits:
                    top = nc_hits[0]; verdict = "NC_TARGETS_REAL_GENE"; tier = "L1"; category = "primer_nc_targets_real_gene"; confidence = 0.98
                    match_reason = f"nc_hits_{top.species}:{top.gene_symbol}"
                    summary_zh = f"NC hits {top.species}:{top.gene_symbol}"
                else:
                    verdict = "VALID_NC"; confidence = 0.95; match_reason = "no_real_target"
            elif s.claimed_gene and (s.claimed_gene.upper() in EXOGENOUS_TARGETS or s.claimed_gene.upper() in NON_MRNA_REFERENCE_TARGETS):
                verdict = "SKIPPED_EXOGENOUS"; confidence = 0.90; match_reason = "exogenous"
            elif s.claimed_gene:
                claimed_res = gene_db.resolve_gene(s.claimed_gene_raw or s.claimed_gene)
                def _mi(hl):
                    ml = []; rs = ""
                    for h in hl:
                        ok, r = gene_db.is_same_gene(s.claimed_gene_raw or s.claimed_gene, h.gene_symbol, h.ensg_id, h.species)
                        if ok:
                            ml.append(h)
                            if not rs: rs = r
                    return ml, rs
                h_cs, h_r = _mi(h_strong); m_cs, m_r = _mi(m_strong)
                h_rel = [h for h in h_all if h.effective_mismatches <= 3 and h.qcov >= 0.80]
                m_rel = [h for h in m_all if h.effective_mismatches <= 3 and h.qcov >= 0.80]
                h_cr, _ = _mi(h_rel); m_cr, _ = _mi(m_rel)
                if s.claimed_species == "human" and h_cs:
                    verdict = "VALID"; matched_claimed = True; match_reason = f"human:{h_r}"; confidence = 0.98
                elif s.claimed_species == "mouse" and m_cs:
                    verdict = "VALID"; matched_claimed = True; match_reason = f"mouse:{m_r}"; confidence = 0.98
                elif s.claimed_species is None and (h_cs or m_cs):
                    verdict = "VALID"; matched_claimed = True; match_reason = "valid"; confidence = 0.95
                elif s.claimed_species == "mouse" and not m_cs and not m_cr and h_cs and _very_strong_hits(h_cs):
                    top_h = _preferred_real_genes(_very_strong_hits(h_cs))[0]; best_h = top_h
                    verdict = "SPECIES_MISMATCH"; tier = "L1"; category = "primer_species_mismatch"; confidence = 0.97
                    match_reason = f"claimed_mouse_but_human_only:{top_h.gene_symbol}"
                elif s.claimed_species == "human" and not h_cs and not h_cr and m_cs and _very_strong_hits(m_cs):
                    top_m = _preferred_real_genes(_very_strong_hits(m_cs))[0]; best_m = top_m
                    verdict = "SPECIES_MISMATCH"; tier = "L1"; category = "primer_species_mismatch"; confidence = 0.97
                    match_reason = f"claimed_human_but_mouse_only:{top_m.gene_symbol}"
                elif (not h_cr and not m_cr) and (h_vstrong or m_vstrong):
                    if s.is_genomic_context:
                        verdict = "UNVERIFIED_GENOMIC"; confidence = 0.50; match_reason = "genomic"
                    else:
                        cand = (_preferred_real_genes(m_vstrong) or _preferred_real_genes(h_vstrong)) if s.claimed_species == "mouse" else (_preferred_real_genes(h_vstrong) or _preferred_real_genes(m_vstrong))
                        top = cand[0]
                        verdict = "WRONG_GENE"; tier = "L1"; category = "primer_wrong_gene_target"; confidence = 0.98
                        match_reason = f"claimed_{s.claimed_gene}_actual_{top.species}:{top.gene_symbol}"
                elif not h_rel and not m_rel:
                    if s.is_genomic_context or not claimed_res.known:
                        verdict = "UNVERIFIED_GENOMIC"; confidence = 0.45; match_reason = "genomic_or_unk"
                    else:
                        verdict = "NO_MATCH_NONSENSE"; tier = "L1"; category = "primer_no_match_nonsense"; confidence = 0.90; match_reason = "no_match"
                elif h_cr or m_cr:
                    verdict = "VALID"; matched_claimed = True; match_reason = "relaxed"; confidence = 0.80
                else:
                    verdict = "UNVERIFIED_GENOMIC"; confidence = 0.50; match_reason = "ambiguous"

            (verdict_counts_intl if is_intl else verdict_counts_cn)[verdict] += 1
            ver = SequenceVerification(
                seq_id=s.seq_id, sequence_dna=s.sequence_dna, length=s.length, claimed_gene=s.claimed_gene,
                claimed_gene_raw=s.claimed_gene_raw, claimed_species=s.claimed_species, role=s.role,
                is_negative_control=s.is_negative_control, is_genomic_context=s.is_genomic_context, pair_group=s.pair_group,
                verdict=verdict, tier=tier, category=category, confidence=confidence, matched_claimed_gene=matched_claimed,
                match_reason=match_reason, top_human_genes=top_h_genes, top_mouse_genes=top_m_genes,
                best_human_hit=_hit_to_summary_dict(best_h), best_mouse_hit=_hit_to_summary_dict(best_m),
                cross_paper_matches=[], summary_zh=summary_zh, location=s.location, source_file=s.source_file, context_snippet=s.context_snippet,
            )
            pvers.append(ver)
            ver_by_id[s.seq_id] = ver
            if tier == "L1":
                vd = asdict(ver)
                vd.update({
                    "pmcid": pmcid, "cohort": p["cohort"], "is_intl_control": is_intl,
                    "seed_labs_verified": p.get("seed_labs_verified", []), "useu_institution": p.get("useu_institution", ""),
                    "doi": p.get("doi"), "year": p.get("year"), "grants": p.get("nsfc_jieqing_grants", []),
                    "paper_title": p.get("title"), "journal": p.get("journal"),
                    "corresponding_authors": p.get("corresponding_authors", []), "affiliations": p.get("affiliations", []),
                })
                (cand_l1_seqs_intl if is_intl else cand_l1_seqs_cn).append(vd)

        # STRICT QUARANTINE: Register ONLY China cohorts in wave6_fingerprints.sqlite!
        if not is_intl:
            fp_db.register_batch(pmcid, p.get("doi"), pvers)

        for pr in _run_insilico_pcr(pseqs, ver_by_id, human_hits_map, mouse_hits_map, gene_db):
            (pair_verdicts_intl if is_intl else pair_verdicts_cn)[pr.verdict] += 1
            if pr.tier == "L1":
                pd = asdict(pr)
                pd.update({
                    "pmcid": pmcid, "cohort": p["cohort"], "is_intl_control": is_intl,
                    "seed_labs_verified": p.get("seed_labs_verified", []), "useu_institution": p.get("useu_institution", ""),
                    "doi": p.get("doi"), "year": p.get("year"), "grants": p.get("nsfc_jieqing_grants", []),
                    "paper_title": p.get("title"), "journal": p.get("journal"),
                })
                (cand_l1_pairs_intl if is_intl else cand_l1_pairs_cn).append(pd)

    fp_db.close()
    gene_db.close()

    # Save strictly quarantined China vs US/EU review artifacts
    raw_sum = {
        "total_verified_wave6_papers": len(papers),
        "target_a_verified": len(papers_a),
        "target_b_verified": len(papers_b),
        "target_c_useu_verified": len(papers_c),
        "seq_papers_by_cohort": dict(seq_papers_by_cohort),
        "seq_count_by_cohort": dict(seq_count_by_cohort),
        "supp_stats_all": dict(supp_stats_all),
        "supp_stats_by_cohort": {k: dict(v) for k, v in supp_stats_by_cohort.items()},
        "total_sequences_extracted": len(all_extracted),
        "unique_sequences": len(uniq_to_rep),
        "china_verdicts": dict(verdict_counts_cn),
        "china_pair_verdicts": dict(pair_verdicts_cn),
        "china_cand_l1_seqs": len(cand_l1_seqs_cn),
        "china_cand_l1_pairs": len(cand_l1_pairs_cn),
        "china_raw_iclac": len(iclac_china),
        "intl_verdicts": dict(verdict_counts_intl),
        "intl_pair_verdicts": dict(pair_verdicts_intl),
        "intl_cand_l1_seqs": len(cand_l1_seqs_intl),
        "intl_cand_l1_pairs": len(cand_l1_pairs_intl),
        "intl_raw_iclac": len(iclac_intl),
        "timing": {"extract_sec": round(t_extract, 1), "human_blast_sec": round(t_h, 1), "mouse_blast_sec": round(t_m, 1), "total_sec": round(time.perf_counter() - t0, 1)},
    }
    json.dump(raw_sum, open(os.path.join(args.work_dir, "raw_wave6_summary.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump({"candidate_l1_sequences": cand_l1_seqs_cn, "candidate_l1_pairs": cand_l1_pairs_cn}, open(os.path.join(args.work_dir, "candidate_l1_review_wave6_china.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump({"candidate_l1_sequences": cand_l1_seqs_intl, "candidate_l1_pairs": cand_l1_pairs_intl}, open(os.path.join(args.work_dir, "candidate_l1_review_wave6_intl.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump(iclac_china, open(os.path.join(args.work_dir, "candidate_iclac_review_wave6_china.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump(iclac_intl, open(os.path.join(args.work_dir, "candidate_iclac_review_wave6_intl.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump(watchlist_hits_china, open(os.path.join(args.work_dir, "watchlist_wave6_china.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump(watchlist_hits_intl, open(os.path.join(args.work_dir, "watchlist_wave6_intl.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("\n=== WAVE-6 SWEEP DONE ===", flush=True)
    print(json.dumps(raw_sum, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

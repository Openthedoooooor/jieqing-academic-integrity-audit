#!/usr/bin/env python3
"""Wave-2 R1 Live Hunt Stage 2: v1.1 Seek & Blastn (--threads 12) + ICLAC v14 + Wave-1 Broken Primer Recurrence Sweep."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict
from typing import Any, Dict, List, Optional, Set, Tuple

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from cell_line_scanner import ICLACScanner
from extract_sequences import (
    EXOGENOUS_TARGETS,
    NON_MRNA_REFERENCE_TARGETS,
    ExtractedSequence,
)
from gene_alias_db import GeneAliasDB
from run_jieqing_sweep import (
    check_sequences_against_hg38_genome,
    extract_from_bioc_json,
    extract_from_jats_xml,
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

# Explicit Watchlist of all 25 Wave-1 Verified Erroneous Sequences (exact + revcomp check!)
WAVE1_BROKEN_WATCHLIST: Dict[str, Dict[str, str]] = {
    # Yufeng Zhang (PMC10192316, WHU Stomatology, 82025011)
    "CACCACGCTCTTCTGTCTACTGAA": {"w1_pmcid": "PMC10192316", "pi": "Yufeng Zhang", "label": "Runx2-F (actual Mouse Tnf)"},
    "TGCCACAAGCAGGAATGAG":      {"w1_pmcid": "PMC10192316", "pi": "Yufeng Zhang", "label": "Runx2-R (actual Mouse Tnf)"},
    "CCTCCTCAGCTCACCTTCTC":     {"w1_pmcid": "PMC10192316", "pi": "Yufeng Zhang", "label": "Col1-F (actual Human SP7)"},
    "GTTGGGAGCCCAAATAGAAA":     {"w1_pmcid": "PMC10192316", "pi": "Yufeng Zhang", "label": "Col1-R (actual Human SP7)"},
    "CCTTGAGTCCTTGCGCGGCA":     {"w1_pmcid": "PMC10192316", "pi": "Yufeng Zhang", "label": "Alp-F (NO_MATCH)"},
    "TTGGCCCTCCTCCTCCAGCC":     {"w1_pmcid": "PMC10192316", "pi": "Yufeng Zhang", "label": "Alp-R (actual Mouse Gfap)"},
    "GACTGATGTTGTTGACAGCCACTG": {"w1_pmcid": "PMC10192316", "pi": "Yufeng Zhang", "label": "Gapdh-F (NO_MATCH)"},
    "TAGCCACTCCTTCTGTGACTCTAAC":{"w1_pmcid": "PMC10192316", "pi": "Yufeng Zhang", "label": "Gapdh-R (NO_MATCH)"},
    # Bin Li (PMC10189809, Soochow Univ, 81925027)
    "TGAGACTGGCAGTGGTTTGC":     {"w1_pmcid": "PMC10189809", "pi": "Bin Li", "label": "OPN-F (Rat Spp1 in Mouse MC3T3-E1)"},
    "CCACTTTCACCGGGAGACA":      {"w1_pmcid": "PMC10189809", "pi": "Bin Li", "label": "OPN-R (Rat Spp1 w/ 3'-end mm in Mouse)"},
    "CCTAGCAACATGCCAATCTTTACA": {"w1_pmcid": "PMC10189809", "pi": "Bin Li", "label": "Col I-F (Rat Col1a2 in Mouse MC3T3-E1)"},
    "TTGTCCACGCGGTCCTCT":       {"w1_pmcid": "PMC10189809", "pi": "Bin Li", "label": "Col I-R (Rat Col1a2 in Mouse MC3T3-E1)"},
    # Wen Liu (PMC10233356, Xiamen Univ, 82125028)
    "TGTCCAAGGTGGTAAAGGGTG":    {"w1_pmcid": "PMC10233356", "pi": "Wen Liu", "label": "OASL-F (actual Human OAS1)"},
    "CCGGCGATTTAACTGATCCTG":    {"w1_pmcid": "PMC10233356", "pi": "Wen Liu", "label": "OASL-R (actual Human OAS1)"},
    # Nankai (PMC11775132, 32425032)
    "CCTCCCATTCATTATCGCCGCCCTTGC": {"w1_pmcid": "PMC11775132", "pi": "Deling Kong/Xinglu Huang", "label": "MT-CO2-F (actual Rat MT-CYB)"},
    "GTCTGGGTCTCCTAGTAGGTCTGGGAA": {"w1_pmcid": "PMC11775132", "pi": "Deling Kong/Xinglu Huang", "label": "MT-CO2-R (actual Rat MT-CYB)"},
    # Dalian Med (PMC13771510, 82325004)
    "AGCAGCAGTACCTGAGGAAC":     {"w1_pmcid": "PMC13771510", "pi": "Yunlong Xia", "label": "mouse KRT16-F (NO_MATCH)"},
    "TGTAGTCACCTCGTAGTCCG":     {"w1_pmcid": "PMC13771510", "pi": "Yunlong Xia", "label": "mouse KRT16-R (NO_MATCH)"},
    # Nanjing Med (PMC13850548, 82325048)
    "CGTCTGAGCATATTACGGCAA":    {"w1_pmcid": "PMC13850548", "pi": "Qi-Gang Zhou", "label": "GABBR1 shRNA 3 (NO_MATCH)"},
    # Jinan Univ (PMC10186316, 82125038)
    "CTACCCGTTGGCTCTGTTTTAC":   {"w1_pmcid": "PMC10186316", "pi": "Rong-rong He/Yi-fang Li", "label": "Lpcat3-F (Mouse in Human SH-SY5Y)"},
    "TGAAGCACGACACATAGCAAG":    {"w1_pmcid": "PMC10186316", "pi": "Rong-rong He/Yi-fang Li", "label": "Lpcat3-R (Mouse in Human SH-SY5Y)"},
    "TCAATGAGTACCGCAAACGC":     {"w1_pmcid": "PMC10186316", "pi": "Rong-rong He/Yi-fang Li", "label": "Ptgs2-F (Mouse in Human SH-SY5Y)"},
    "TGGTCTCCCCAAAGATAGCA":     {"w1_pmcid": "PMC10186316", "pi": "Rong-rong He/Yi-fang Li", "label": "Ptgs2-R (Mouse in Human SH-SY5Y)"},
    # 1-nt Indel Typos
    "CCGGATCATACGAAAATCAATT":   {"w1_pmcid": "PMC12222077", "pi": "Hongyang Wang/Lei Chen", "label": "PAK2 siRNA 1-nt A insertion"},
    "GGACCTTATGAGACCTTCAAGA":   {"w1_pmcid": "PMC13771115", "pi": "Kai Jiao", "label": "p65 siRNA 1-nt T insertion"},
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-2 v1.1 BLAST (--threads 12) + ICLAC v14 Sweep on R1.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave2")
    parser.add_argument("--wave1-fp-db", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing/jieqing_fingerprints.sqlite")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR)
    parser.add_argument("--blastn", default=DEFAULT_BLASTN)
    parser.add_argument("--threads", type=int, default=12)
    args = parser.parse_args()

    t0 = time.perf_counter()
    manifest_path = os.path.join(args.work_dir, "manifest_wave2.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest_obj = json.load(f)

    papers = [r for r in manifest_obj["records"] if r.get("verified_cohort_member")]
    papers_a = [r for r in papers if r["cohort"] == "TargetA_SeedLabs"]
    papers_b = [r for r in papers if r["cohort"] == "TargetB_Jieqing300"]
    print(f"[wave2_sweep] Loaded {len(papers)} verified Wave-2 papers (TargetA={len(papers_a)}, TargetB={len(papers_b)})", flush=True)

    # Copy Wave-1 fingerprint SQLite DB into Wave-2 workspace (strict isolation: NEVER mutate Wave-1 DB!)
    fp_db_path = os.path.join(args.work_dir, "wave2_fingerprints.sqlite")
    if os.path.isfile(args.wave1_fp_db) and not os.path.isfile(fp_db_path):
        shutil.copy2(args.wave1_fp_db, fp_db_path)
        print(f"[wave2_sweep] Seeded {fp_db_path} from Wave-1 fingerprint DB", flush=True)
    elif os.path.isfile(args.wave1_fp_db):
        # Fresh copy so re-runs don't duplicate entries
        shutil.copy2(args.wave1_fp_db, fp_db_path)
        print(f"[wave2_sweep] Refreshed {fp_db_path} from Wave-1 fingerprint DB", flush=True)

    gene_db = GeneAliasDB(os.path.join(args.db_dir, "gene_aliases.sqlite"))
    iclac_scanner = ICLACScanner(os.path.join(args.db_dir, "iclac_register.json"))

    all_extracted: List[ExtractedSequence] = []
    paper_seq_map: Dict[str, List[ExtractedSequence]] = {}
    paper_ctx_map: Dict[str, Dict[str, Any]] = {}
    all_iclac_hits: List[Dict[str, Any]] = []
    watchlist_hits: List[Dict[str, Any]] = []

    supp_files_parsed = 0
    supp_seqs_extracted = 0
    seq_counter = [0]

    # Build fast lookup with revcomp too
    watch_lookup: Dict[str, Tuple[str, Dict[str, str]]] = {}
    for seq_k, info in WAVE1_BROKEN_WATCHLIST.items():
        watch_lookup[seq_k] = ("exact", info)
        watch_lookup[reverse_complement(seq_k)] = ("revcomp", info)

    print("[wave2_sweep] Extracting sequences (JATS XML + BioC supp) & scanning v1.1 ICLAC v14...", flush=True)
    t_ext0 = time.perf_counter()
    for idx, p in enumerate(papers, 1):
        pmcid = p["pmcid"]
        xml_path = p["xml_path"]
        if not os.path.isfile(xml_path):
            continue
        pseqs, non_ref_text, methods_text, pctx = extract_from_jats_xml(xml_path, pmcid, gene_db, seq_counter)

        # BioC supplementary files
        for sf in p.get("downloaded_supp_files", []):
            if not os.path.isfile(sf) or not sf.endswith(".bioc.json"):
                continue
            try:
                sseqs, s_txt = extract_from_bioc_json(sf, pmcid, gene_db, seq_counter, pctx["doc_species"])
                supp_files_parsed += 1
                supp_seqs_extracted += len(sseqs)
                pseqs.extend(sseqs)
                if s_txt:
                    non_ref_text += "\n" + s_txt
            except Exception as e:
                print(f"  [WARN] BioC parse failed {sf}: {e}", flush=True)

        # Deduplicate sequences within same paper (same seq_dna + same claimed_gene + same role)
        dedup_pseqs: List[ExtractedSequence] = []
        seen_local: Set[Tuple[str, Optional[str], str]] = set()
        for s in pseqs:
            key = (s.sequence_dna, s.claimed_gene, s.role)
            if key not in seen_local:
                seen_local.add(key)
                dedup_pseqs.append(s)

        if dedup_pseqs:
            paper_seq_map[pmcid] = dedup_pseqs
            all_extracted.extend(dedup_pseqs)
            # Check Wave-1 Broken Primer Watchlist!
            for s in dedup_pseqs:
                if s.sequence_dna in watch_lookup:
                    mtype, winfo = watch_lookup[s.sequence_dna]
                    watchlist_hits.append({
                        "wave2_pmcid": pmcid,
                        "wave2_cohort": p["cohort"],
                        "wave2_seed_labs": p.get("seed_labs_verified", []),
                        "wave2_year": p.get("year"),
                        "wave2_doi": p.get("doi"),
                        "wave2_journal": p.get("journal"),
                        "wave2_grants": p.get("nsfc_jieqing_grants", []),
                        "wave2_claimed_gene": s.claimed_gene,
                        "wave2_role": s.role,
                        "wave2_sequence": s.sequence_dna,
                        "wave2_context": s.context_snippet,
                        "match_type": mtype,
                        "wave1_origin": winfo,
                    })

        paper_ctx_map[pmcid] = pctx

        # Scan non-reference full text with v1.1 ICLAC scanner
        hits = iclac_scanner.scan_text(non_ref_text, source_file=f"{pmcid}.xml")
        for h in hits:
            hd = asdict(h)
            hd.update({
                "pmcid": pmcid,
                "cohort": p["cohort"],
                "seed_labs_verified": p.get("seed_labs_verified", []),
                "doi": p.get("doi"),
                "title": p.get("title"),
                "journal": p.get("journal"),
                "year": p.get("year"),
                "nsfc_jieqing_grants": p.get("nsfc_jieqing_grants", []),
                "domains": p.get("domains", []),
                "corresponding_authors": p.get("corresponding_authors", []),
                "affiliations": p.get("affiliations", []),
            })
            all_iclac_hits.append(hd)

        if idx % 75 == 0 or idx == len(papers):
            print(f"  [extract] {idx}/{len(papers)} papers | seqs={len(all_extracted)} (supp={supp_seqs_extracted}) | iclac_raw={len(all_iclac_hits)} | watchlist_hits={len(watchlist_hits)}", flush=True)

    t_extract = time.perf_counter() - t_ext0
    print(f"[wave2_sweep] Extraction complete in {t_extract:.1f}s: {len(all_extracted)} seqs ({len({s.sequence_dna for s in all_extracted})} unique) across {len(paper_seq_map)} papers", flush=True)
    if watchlist_hits:
        print(f"  [ALERT!] Wave-1 Broken Primer Watchlist RECURRENCE HITS: {len(watchlist_hits)}!!", flush=True)
        for wh in watchlist_hits:
            print(f"    -> {wh['wave2_pmcid']} ({wh['wave2_seed_labs']}) clm={wh['wave2_claimed_gene']} matches W1 {wh['wave1_origin']}", flush=True)

    # Batch dual-species BLAST (--threads 12!)
    print(f"[wave2_sweep] Running dual-species blastn-short (threads={args.threads}) on {len(all_extracted)} sequences...", flush=True)
    human_hits_map, t_human = run_batch_blastn(
        all_extracted,
        blastn_bin=args.blastn,
        db_path=os.path.join(args.db_dir, "human_transcripts"),
        species="human",
        threads=args.threads,
    )
    mouse_hits_map, t_mouse = run_batch_blastn(
        all_extracted,
        blastn_bin=args.blastn,
        db_path=os.path.join(args.db_dir, "mouse_transcripts"),
        species="mouse",
        threads=args.threads,
    )
    print(f"[wave2_sweep] Dual-species BLAST DONE: human={t_human:.2f}s + mouse={t_mouse:.2f}s = {t_human+t_mouse:.2f}s", flush=True)

    fp_db = PrimerFingerprintDB(fp_db_path)

    all_verifications: List[Dict[str, Any]] = []
    all_pair_checks: List[Dict[str, Any]] = []
    candidate_l1_seqs: List[Dict[str, Any]] = []
    candidate_l1_pairs: List[Dict[str, Any]] = []
    cross_paper_l2_hits: List[Dict[str, Any]] = []

    per_paper_vers: Dict[str, List[SequenceVerification]] = {}
    ver_by_id: Dict[str, SequenceVerification] = {}

    for p in papers:
        pmcid = p["pmcid"]
        pseqs = paper_seq_map.get(pmcid, [])
        if not pseqs:
            continue
        pvers: List[SequenceVerification] = []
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
            # v1.1 calibration: skip exogenous/viral AND non-mRNA reference targets (U6 / RNU6-1 / 18S / 28S / ITS)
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
                    # v1.1 calibration: exclude genomic/ChIP/cloning context from mRNA WRONG_GENE!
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

    # Pass 2: Query cross-paper fingerprint matches across Wave-1 + Wave-2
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

    # Secondary GRCh38 full-genome BLAST on candidate L1 sequences (--threads 12)
    print(f"[wave2_sweep] Secondary GRCh38 genomic DNA BLAST on {len(candidate_l1_seqs)} candidate L1 seqs (threads={args.threads})...", flush=True)
    genome_query_map = {c["seq_id"]: c["sequence_dna"] for c in candidate_l1_seqs}
    genome_hits = check_sequences_against_hg38_genome(genome_query_map, threads=args.threads)
    for c in candidate_l1_seqs:
        c["hg38_genome_hit"] = genome_hits.get(c["seq_id"])

    # Per-cohort raw breakdown
    a_seq_papers = sum(1 for p in papers_a if p["pmcid"] in paper_seq_map)
    b_seq_papers = sum(1 for p in papers_b if p["pmcid"] in paper_seq_map)

    raw_summary = {
        "total_verified_wave2_papers": len(papers),
        "target_a_verified_papers": len(papers_a),
        "target_a_papers_with_sequences": a_seq_papers,
        "target_a_by_lab": manifest_obj.get("target_a_by_lab", {}),
        "target_b_verified_papers": len(papers_b),
        "target_b_papers_with_sequences": b_seq_papers,
        "papers_with_sequences": len(paper_seq_map),
        "supp_files_parsed": supp_files_parsed,
        "supp_seqs_extracted": supp_seqs_extracted,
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
        "wave1_watchlist_recurrence_count": len(watchlist_hits),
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

    with open(os.path.join(args.work_dir, "raw_wave2_summary.json"), "w", encoding="utf-8") as f:
        json.dump(raw_summary, f, indent=2, ensure_ascii=False)
    with open(os.path.join(args.work_dir, "candidate_l1_review_wave2.json"), "w", encoding="utf-8") as f:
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
    with open(os.path.join(args.work_dir, "candidate_iclac_review_wave2.json"), "w", encoding="utf-8") as f:
        json.dump(all_iclac_hits, f, indent=2, ensure_ascii=False)
    with open(os.path.join(args.work_dir, "watchlist_recurrence_hits.json"), "w", encoding="utf-8") as f:
        json.dump(watchlist_hits, f, indent=2, ensure_ascii=False)

    print("\n=== RAW WAVE-2 SWEEP SUMMARY ===", flush=True)
    print(json.dumps(raw_summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

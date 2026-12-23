#!/usr/bin/env python3
"""Wave-5 Target B Top-Up (+~190 strictly unflagged 2019-2026 NSFC Jieqing OA papers)
to bring Target B from 326 -> ~510 verified papers and cumulative R1 BLAST coverage past 3,850+!
Runs into /home/auditor/data4/paper_audit/sweep_seq_jieqing_wave5/topup_b/ (strict --threads 10).
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from typing import Any, Dict, List, Set

import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from fetch_jieqing_pmc import fetch_xml_batches, parse_xml_manifest_entry
from fetch_wave3_pmc import (
    EXCLUDE_NON_HM,
    HM_FILTER,
    MOL_FILTER,
    WAVE3_JIEQING_GRANT_RE,
    load_jieqing_registry,
)
from fetch_wave5_pmc import (
    SPRINGER_ESM_TA,
    download_esm_and_bioc_supp_wave5,
    esearch_ids_post,
    load_all_prior_pmcids_wave5,
)
from extract_sequences import EXOGENOUS_TARGETS, NON_MRNA_REFERENCE_TARGETS, ExtractedSequence
from gene_alias_db import GeneAliasDB
from run_jieqing_sweep import check_sequences_against_hg38_genome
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


def main() -> None:
    w5_dir = "/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave5"
    top_dir = os.path.join(w5_dir, "topup_b")
    os.makedirs(top_dir, exist_ok=True)
    xml_dir = os.path.join(top_dir, "pmc_xml")
    supp_dir = os.path.join(top_dir, "supp_files")

    # Exclude ALL prior sweeps + ALL already-fetched Wave-5 PMCIDs!
    prior_excl, _ = load_all_prior_pmcids_wave5("/home/auditor/data4/paper_audit")
    m5 = json.load(open(os.path.join(w5_dir, "manifest_wave5.json"), encoding="utf-8"))
    w5_existing = {r["pmcid"] for r in m5["records"]}
    exclude_all = prior_excl | w5_existing
    print(f"[topup_b] Excluding {len(exclude_all)} unique PMCIDs (prior={len(prior_excl)}, w5_main={len(w5_existing)})", flush=True)

    unflagged_grants, flagged_grants, _ = load_jieqing_registry(
        "/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/jieqing_pis_summary.csv"
    )
    clean_grants = sorted(unflagged_grants - {"81925019"})
    # Interleave Med and Life
    ug_med = [g for g in clean_grants if g.startswith("8")]
    ug_life = [g for g in clean_grants if g.startswith("3")]
    inter = []
    for i in range(max(len(ug_med), len(ug_life))):
        if i < len(ug_med): inter.append(ug_med[i])
        if i < len(ug_life): inter.append(ug_life[i])

    session = requests.Session()
    target_raw = 205
    collected: List[str] = []
    seen = set(exclude_all)

    # Pass 1: Clean unflagged registry grants + MOL_FILTER + HM_FILTER (broader than SUPP_PRIMER_FILTER, 0% flagged!)
    batch_sz = 30
    for start in range(0, len(inter), batch_sz):
        if len(collected) >= target_raw:
            break
        grp = inter[start:start + batch_sz]
        g_expr = " OR ".join(f'"{g}"[Text Word]' for g in grp)
        q = f"({g_expr}) AND 2019:2026[pdat] AND open access[filter] AND {MOL_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}"
        tot, ids = esearch_ids_post(session, q, retmax=100, retstart=0, label=f"top_reg_{start}")
        added = 0
        for p in ids:
            if p not in seen:
                seen.add(p)
                collected.append(p)
                added += 1
                if len(collected) >= target_raw:
                    break
        if added > 0:
            print(f"  [top_reg@{start:3d}] pool={tot:3d} added={added:2d} cum={len(collected)}/{target_raw}", flush=True)

    # Pass 2: If still < target_raw, clean registry grants without HM_FILTER (just MOL_FILTER)
    if len(collected) < target_raw:
        for start in range(0, len(inter), batch_sz):
            if len(collected) >= target_raw:
                break
            grp = inter[start:start + batch_sz]
            g_expr = " OR ".join(f'"{g}"[Text Word]' for g in grp)
            q = f"({g_expr}) AND 2019:2026[pdat] AND open access[filter] AND {MOL_FILTER} {EXCLUDE_NON_HM}"
            tot, ids = esearch_ids_post(session, q, retmax=100, retstart=0, label=f"top_reg2_{start}")
            added = 0
            for p in ids:
                if p not in seen:
                    seen.add(p)
                    collected.append(p)
                    added += 1
                    if len(collected) >= target_raw:
                        break
            if added > 0:
                print(f"  [top_reg2@{start:3d}] pool={tot:3d} added={added:2d} cum={len(collected)}/{target_raw}", flush=True)

    assert not (set(collected) & exclude_all)
    print(f"[topup_b] Fetching {len(collected)} JATS XMLs...", flush=True)
    saved_map = fetch_xml_batches(session, collected, xml_dir, batch_size=20)

    records: List[Dict[str, Any]] = []
    verified_n = 0
    rej = Counter()
    for pmcid in collected:
        xfp = saved_map.get(pmcid)
        if not xfp or not os.path.isfile(xfp):
            continue
        entry = parse_xml_manifest_entry(xfp)
        if not entry:
            continue
        raw_txt = open(xfp, "r", encoding="utf-8", errors="ignore").read()
        grants = sorted(set(WAVE3_JIEQING_GRANT_RE.findall(raw_txt)))
        entry["nsfc_jieqing_grants"] = grants
        doms = []
        if any(g.startswith("3") for g in grants): doms.append("Life Sciences")
        if any(g.startswith("8") for g in grants): doms.append("Medicine")
        entry["domains"] = doms
        entry["cohort"] = "TargetB_Jieqing500_W5"
        entry["seed_labs_verified"] = []
        yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
        is_ret = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))
        has_flg = any(g in flagged_grants for g in grants)
        if not grants:
            entry["verified_cohort_member"] = False; rej["no_grant"] += 1
        elif yr < 2019 or yr > 2026:
            entry["verified_cohort_member"] = False; rej["bad_yr"] += 1
        elif has_flg or is_ret:
            entry["verified_cohort_member"] = False; rej["flagged"] += 1
        else:
            entry["verified_cohort_member"] = True; verified_n += 1
        records.append(entry)

    print(f"[topup_b] Verified={verified_n}/{len(records)} | rej={dict(rej)}", flush=True)
    supp_map, supp_stats_dl = download_esm_and_bioc_supp_wave5(
        session, records, supp_dir, max_esm_a=0, max_esm_b=100, max_bioc_a=0, max_bioc_b=30
    )
    for r in records:
        r["downloaded_supp_files"] = supp_map.get(r["pmcid"], [])

    with open(os.path.join(top_dir, "manifest_topup_b.json"), "w", encoding="utf-8") as f:
        json.dump({"verified": verified_n, "rej": dict(rej), "supp_stats": supp_stats_dl, "records": records}, f, indent=2, ensure_ascii=False)

    # Now extract + 10-thread BLAST + register into wave5_fingerprints.sqlite!
    papers = [r for r in records if r.get("verified_cohort_member")]
    gene_db = GeneAliasDB(os.path.join(DEFAULT_DB_DIR, "gene_aliases.sqlite"))
    watchlist = build_wave5_watchlist(
        "/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/verified_primer_l1_wave3.csv",
        "/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave4/verified_primer_l1_wave4.csv",
    )
    watch_lookup = {}
    for seq_k, info in watchlist.items():
        watch_lookup[seq_k] = ("exact", info)
        watch_lookup[reverse_complement(seq_k)] = ("revcomp", info)

    all_extracted: List[ExtractedSequence] = []
    paper_seq_map: Dict[str, List[ExtractedSequence]] = {}
    paper_ctx_map: Dict[str, Dict[str, Any]] = {}
    all_iclac_hits: List[Dict[str, Any]] = []
    watchlist_hits: List[Dict[str, Any]] = []
    supp_stats = Counter()
    g_idx = 50000

    t0 = time.perf_counter()
    p_by_id = {p["pmcid"]: p for p in papers}
    with ProcessPoolExecutor(max_workers=10, initializer=_init_worker, initargs=(DEFAULT_DB_DIR,)) as ex:
        for res in ex.map(_process_one_paper, papers, chunksize=4):
            pmcid = res["pmcid"]
            p = p_by_id[pmcid]
            for k, v in res["supp_counts"].items():
                supp_stats[k] += v
            dedup = res["seqs"]
            for s in dedup:
                g_idx += 1
                s.seq_id = f"SEQ{g_idx:06d}"
            if dedup:
                paper_seq_map[pmcid] = dedup
                all_extracted.extend(dedup)
                for s in dedup:
                    if s.sequence_dna in watch_lookup:
                        mt, wi = watch_lookup[s.sequence_dna]
                        watchlist_hits.append({"wave5_pmcid": pmcid, "wave5_claimed_gene": s.claimed_gene, "wave5_sequence": s.sequence_dna, "match_type": mt, "prior_origin": wi, "wave5_context": s.context_snippet})
            paper_ctx_map[pmcid] = res["pctx"]
            all_iclac_hits.extend(res["iclac_hits"])
    t_ext = time.perf_counter() - t0
    print(f"[topup_b] Extracted {len(all_extracted)} seqs across {len(paper_seq_map)} papers in {t_ext:.1f}s (supp={dict(supp_stats)}, iclac={len(all_iclac_hits)})", flush=True)

    uniq_map = {}
    rep_seqs = []
    for s in all_extracted:
        if s.sequence_dna not in uniq_map:
            uniq_map[s.sequence_dna] = s.seq_id
            rep_seqs.append(s)

    u_h, t_h = run_batch_blastn(rep_seqs, blastn_bin=DEFAULT_BLASTN, db_path=os.path.join(DEFAULT_DB_DIR, "human_transcripts"), species="human", threads=10)
    u_m, t_m = run_batch_blastn(rep_seqs, blastn_bin=DEFAULT_BLASTN, db_path=os.path.join(DEFAULT_DB_DIR, "mouse_transcripts"), species="mouse", threads=10)
    print(f"[topup_b] BLAST DONE: human={t_h:.1f}s, mouse={t_m:.1f}s", flush=True)

    human_hits_map = {s.seq_id: u_h.get(uniq_map[s.sequence_dna], []) for s in all_extracted}
    mouse_hits_map = {s.seq_id: u_m.get(uniq_map[s.sequence_dna], []) for s in all_extracted}

    fp_db = PrimerFingerprintDB(os.path.join(w5_dir, "wave5_fingerprints.sqlite"))
    cand_l1_seqs = []
    cand_l1_pairs = []
    all_pair_verdicts = Counter()
    all_seq_verdicts = Counter()

    for p in papers:
        pmcid = p["pmcid"]
        pseqs = paper_seq_map.get(pmcid, [])
        if not pseqs:
            continue
        pvers = []
        ver_by_id = {}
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

            all_seq_verdicts[verdict] += 1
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
                vd.update({"pmcid": pmcid, "cohort": p["cohort"], "seed_labs_verified": [], "doi": p.get("doi"), "year": p.get("year"), "grants": p.get("nsfc_jieqing_grants", []), "paper_title": p.get("title"), "journal": p.get("journal"), "corresponding_authors": p.get("corresponding_authors", []), "affiliations": p.get("affiliations", []), "paper_ctx": paper_ctx_map.get(pmcid, {})})
                cand_l1_seqs.append(vd)

        fp_db.register_batch(pmcid, p.get("doi"), pvers)
        for pr in _run_insilico_pcr(pseqs, ver_by_id, human_hits_map, mouse_hits_map, gene_db):
            all_pair_verdicts[pr.verdict] += 1
            if pr.tier == "L1":
                pd = asdict(pr)
                pd.update({"pmcid": pmcid, "cohort": p["cohort"], "seed_labs_verified": [], "doi": p.get("doi"), "year": p.get("year"), "grants": p.get("nsfc_jieqing_grants", []), "paper_title": p.get("title")})
                cand_l1_pairs.append(pd)

    fp_db.close()
    gene_db.close()

    top_sum = {
        "verified_papers": len(papers),
        "papers_with_sequences": len(paper_seq_map),
        "supp_parse_stats": dict(supp_stats),
        "supp_files_parsed": sum(v for k, v in supp_stats.items() if k.startswith("files_")),
        "supp_seqs_extracted": sum(v for k, v in supp_stats.items() if k.startswith("seqs_")),
        "total_sequences_extracted": len(all_extracted),
        "unique_sequences": len(uniq_map),
        "seq_verdicts": dict(all_seq_verdicts),
        "pair_verdicts": dict(all_pair_verdicts),
        "cand_l1_seqs": len(cand_l1_seqs),
        "cand_l1_pairs": len(cand_l1_pairs),
        "raw_iclac_hits": len(all_iclac_hits),
        "timing": {"extract_sec": round(t_ext, 1), "human_blast_sec": round(t_h, 1), "mouse_blast_sec": round(t_m, 1)},
    }
    with open(os.path.join(top_dir, "raw_topup_b_summary.json"), "w", encoding="utf-8") as f:
        json.dump(top_sum, f, indent=2, ensure_ascii=False)
    with open(os.path.join(top_dir, "candidate_l1_topup_b.json"), "w", encoding="utf-8") as f:
        json.dump({"candidate_l1_sequences": cand_l1_seqs, "candidate_l1_pairs": cand_l1_pairs}, f, indent=2, ensure_ascii=False)
    with open(os.path.join(top_dir, "candidate_iclac_topup_b.json"), "w", encoding="utf-8") as f:
        json.dump(all_iclac_hits, f, indent=2, ensure_ascii=False)
    with open(os.path.join(top_dir, "watchlist_topup_b.json"), "w", encoding="utf-8") as f:
        json.dump(watchlist_hits, f, indent=2, ensure_ascii=False)
    print("\n=== TOPUP-B DONE ===", flush=True)
    print(json.dumps(top_sum, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

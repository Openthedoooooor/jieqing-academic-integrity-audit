#!/usr/bin/env python3
"""Wave-6 Mini Top-Up:
- Adds EXACTLY +10 verified US/EU Top-6 External Control papers (Harvard/Oxford/Cambridge/MIT/Stanford/MaxPlanck,
  2024-2026 Nature Portfolio/Sci Adv/Adv Sci/EMBO, ZERO mainland China senior authors!) -> EXACT N=100 Target C!
- Adds +~15 verified strictly unflagged 2024-2026 Chinese flagship/Jieqing OA papers -> Target B >= 405!
Runs strictly into /home/auditor/data4/paper_audit/sweep_seq_jieqing_wave6/topup_bc/ (--threads 8 cap),
with ZERO overlap against all prior sweeps + Wave-6 main manifest_wave6.json!
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from typing import Any, Dict, List, Set

import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from extract_sequences import EXOGENOUS_TARGETS, NON_MRNA_REFERENCE_TARGETS, ExtractedSequence
from fetch_jieqing_pmc import fetch_xml_batches, parse_xml_manifest_entry
from fetch_wave3_pmc import EXCLUDE_NON_HM, HM_FILTER, WAVE3_JIEQING_GRANT_RE, load_jieqing_registry
from fetch_wave4_pmc import SUPP_PRIMER_FILTER
from fetch_wave5_pmc import esearch_ids_post
from fetch_wave6_pmc import (
    FLAGSHIP_ALL_TA,
    MAINLAND_CHINA_RE,
    USEU_TOP6_SPECS,
    download_esm_and_bioc_supp_wave6,
    load_all_prior_pmcids_wave6,
    verify_useu_top6_strict,
)
from gene_alias_db import GeneAliasDB
from run_wave3_sweep import _init_worker, _process_one_paper
from verify_primers_blast import (
    DEFAULT_BLASTN,
    DEFAULT_DB_DIR,
    SequenceVerification,
    _hit_to_summary_dict,
    _preferred_real_genes,
    _run_insilico_pcr,
    _strong_hits,
    _unique_genes,
    _very_strong_hits,
    run_batch_blastn,
)


def main() -> None:
    w6_dir = "/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave6"
    top_dir = os.path.join(w6_dir, "topup_bc")
    os.makedirs(top_dir, exist_ok=True)
    xml_dir = os.path.join(top_dir, "pmc_xml")
    supp_dir = os.path.join(top_dir, "supp_files")

    prior_excl, _ = load_all_prior_pmcids_wave6("/home/auditor/data4/paper_audit")
    m6 = json.load(open(os.path.join(w6_dir, "manifest_wave6.json"), encoding="utf-8"))
    w6_existing = {r["pmcid"] for r in m6["records"]}
    exclude_all = prior_excl | w6_existing

    c_have = m6["target_c_verified"]
    c_need = max(0, 100 - c_have)
    b_have = m6["target_b_verified"]
    b_need = max(0, 405 - b_have)
    c_by_inst = Counter(m6.get("target_c_by_institution", {}))
    print(f"[topup_bc] Excluding {len(exclude_all)} PMCIDs | TargetB have={b_have} need=+{b_need} | TargetC have={c_have} need=+{c_need} (by_inst={dict(c_by_inst)})", flush=True)

    _, flagged_grants, _ = load_jieqing_registry("/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3/jieqing_pis_summary.csv")
    session = requests.Session()
    seen = set(exclude_all)

    # 1. Fetch Target C top-up (focus on institutions below quota: Harvard, Cambridge, Oxford!)
    c_ids: List[str] = []
    pmcid_to_inst: Dict[str, Dict[str, Any]] = {}
    if c_need > 0:
        for spec in sorted(USEU_TOP6_SPECS, key=lambda s: c_by_inst[s["inst_id"]] - s["quota"]):
            deficit = max(2, spec["quota"] - c_by_inst[spec["inst_id"]])
            raw_q = int(deficit * 3)
            q = (
                f'({spec["query_aff"]}) NOT "China"[Affiliation] AND 2024:2026[pdat] '
                f'AND open access[filter] AND {FLAGSHIP_ALL_TA} AND {SUPP_PRIMER_FILTER} '
                f'AND {HM_FILTER} {EXCLUDE_NON_HM}'
            )
            tot, ids = esearch_ids_post(session, q, retmax=60, retstart=45, label=f"topc_{spec['inst_id']}")
            added = 0
            for p in ids:
                if p not in seen:
                    seen.add(p); c_ids.append(p); pmcid_to_inst[p] = spec; added += 1
                    if added >= raw_q: break
            print(f"  [topC:{spec['inst_id']}] added_raw={added} (deficit={deficit})", flush=True)
            if len(c_ids) >= c_need * 3:
                break

    # 2. Fetch Target B top-up (+~20 raw 2024-2026 unflagged China flagship biomedical OA)
    b_ids: List[str] = []
    if b_need > 0:
        q_b = f'"China"[Affiliation] AND 2024:2026[pdat] AND open access[filter] AND {FLAGSHIP_ALL_TA} AND {SUPP_PRIMER_FILTER} AND {HM_FILTER} {EXCLUDE_NON_HM}'
        tot, ids = esearch_ids_post(session, q_b, retmax=80, retstart=480, label="topb_cn")
        for p in ids:
            if p not in seen:
                seen.add(p); b_ids.append(p)
                if len(b_ids) >= b_need + 12: break
        print(f"  [topB:CN_2024_2026] added_raw={len(b_ids)}", flush=True)

    all_ids = b_ids + c_ids
    assert not (set(all_ids) & exclude_all)
    saved_map = fetch_xml_batches(session, all_ids, xml_dir, batch_size=20)

    records: List[Dict[str, Any]] = []
    b_ver = 0
    c_passing: List[Dict[str, Any]] = []
    for pmcid in all_ids:
        xfp = saved_map.get(pmcid)
        if not xfp or not os.path.isfile(xfp):
            continue
        entry = parse_xml_manifest_entry(xfp)
        if not entry:
            continue
        raw_txt = open(xfp, "r", encoding="utf-8", errors="ignore").read()
        grants = sorted(set(WAVE3_JIEQING_GRANT_RE.findall(raw_txt)))
        entry["nsfc_jieqing_grants"] = grants
        yr = int(entry.get("year") or 0) if str(entry.get("year") or "").isdigit() else 0
        is_ret = bool(re.search(r"retraction|erratum|corrigendum|correction|expression of concern", str(entry.get("title") or ""), re.I))

        if pmcid in pmcid_to_inst:
            spec = pmcid_to_inst[pmcid]
            entry["cohort"] = "TargetC_USEU_Top6_Control"
            entry["is_intl_control"] = True
            entry["seed_labs_verified"] = []
            entry["useu_institution"] = spec["inst_id"]
            if 2024 <= yr <= 2026 and not is_ret:
                ok, reason, s_names = verify_useu_top6_strict(xfp, spec)
                entry["useu_check_reason"] = reason
                entry["useu_senior_authors"] = s_names
                if ok:
                    c_passing.append(entry)
                else:
                    entry["verified_cohort_member"] = False
                    records.append(entry)
            else:
                entry["verified_cohort_member"] = False
                records.append(entry)
        else:
            entry["cohort"] = "TargetB_CN_Flagship_2024_2026"
            entry["is_intl_control"] = False
            entry["seed_labs_verified"] = []
            has_flg = any(g in flagged_grants for g in grants)
            try:
                at = (ET.fromstring(raw_txt).attrib.get("article-type") or "").lower()
            except Exception:
                at = ""
            has_cn = bool(MAINLAND_CHINA_RE.search(" ".join(entry.get("affiliations") or [])))
            if 2024 <= yr <= 2026 and not has_flg and not is_ret and (not at or at == "research-article") and (grants or has_cn) and b_ver < b_need + 5:
                entry["verified_cohort_member"] = True
                entry["target_b_subtier"] = "NSFC_Jieqing_2024_2026" if grants else "CN_Flagship_OA_2024_2026"
                b_ver += 1
            else:
                entry["verified_cohort_member"] = False
            records.append(entry)

    # Take EXACTLY c_need Target C papers (prioritizing ESM/supp primer mentions and institutions below quota!)
    c_passing.sort(key=lambda e: (c_by_inst[e["useu_institution"]] - next(s["quota"] for s in USEU_TOP6_SPECS if s["inst_id"] == e["useu_institution"]), 0 if e.get("has_supp_primer_mention") else 1, e["pmcid"]))
    c_ver = 0
    for e in c_passing:
        if c_ver < c_need:
            e["verified_cohort_member"] = True
            c_ver += 1
        else:
            e["verified_cohort_member"] = False
        records.append(e)

    print(f"[topup_bc] Verified: TargetB=+{b_ver} (new total={b_have+b_ver}) | TargetC=+{c_ver} (new total={c_have+c_ver})", flush=True)
    supp_map, supp_dl = download_esm_and_bioc_supp_wave6(session, records, supp_dir, max_esm_a=0, max_esm_b=30, max_esm_c=20, max_bioc_a=0, max_bioc_b=15, max_bioc_c=15)
    for r in records:
        r["downloaded_supp_files"] = supp_map.get(r["pmcid"], [])
    json.dump({"b_verified": b_ver, "c_verified": c_ver, "supp_dl": supp_dl, "records": records}, open(os.path.join(top_dir, "manifest_topup_bc.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    # Extract + 8-thread BLAST cleanly
    papers = [r for r in records if r.get("verified_cohort_member")]
    gene_db = GeneAliasDB(os.path.join(DEFAULT_DB_DIR, "gene_aliases.sqlite"))
    all_ext: List[ExtractedSequence] = []
    p_seq_map: Dict[str, List[ExtractedSequence]] = {}
    ic_cn: List[Dict[str, Any]] = []
    ic_intl: List[Dict[str, Any]] = []
    supp_by_coh = {"TargetB_CN_Flagship_2024_2026": Counter(), "TargetC_USEU_Top6_Control": Counter()}
    seq_p_coh = Counter()
    seq_n_coh = Counter()
    g_idx = 90000

    p_by_id = {p["pmcid"]: p for p in papers}
    with ProcessPoolExecutor(max_workers=8, initializer=_init_worker, initargs=(DEFAULT_DB_DIR,)) as ex:
        for res in ex.map(_process_one_paper, papers, chunksize=2):
            pmcid = res["pmcid"]; p = p_by_id[pmcid]; coh = p["cohort"]; is_intl = bool(p.get("is_intl_control"))
            for k, v in res["supp_counts"].items(): supp_by_coh[coh][k] += v
            dedup = res["seqs"]
            for s in dedup:
                g_idx += 1; s.seq_id = f"SEQ{g_idx:06d}"
            if dedup:
                p_seq_map[pmcid] = dedup; all_ext.extend(dedup)
                seq_p_coh[coh] += 1; seq_n_coh[coh] += len(dedup)
            for ih in res["iclac_hits"]:
                ih["cohort"] = coh; ih["is_intl_control"] = is_intl; ih["useu_institution"] = p.get("useu_institution", "")
                (ic_intl if is_intl else ic_cn).append(ih)

    uniq = {}; reps = []
    for s in all_ext:
        if s.sequence_dna not in uniq:
            uniq[s.sequence_dna] = s.seq_id; reps.append(s)
    u_h, t_h = run_batch_blastn(reps, blastn_bin=DEFAULT_BLASTN, db_path=os.path.join(DEFAULT_DB_DIR, "human_transcripts"), species="human", threads=8) if reps else ({}, 0.0)
    u_m, t_m = run_batch_blastn(reps, blastn_bin=DEFAULT_BLASTN, db_path=os.path.join(DEFAULT_DB_DIR, "mouse_transcripts"), species="mouse", threads=8) if reps else ({}, 0.0)
    h_map = {s.seq_id: u_h.get(uniq[s.sequence_dna], []) for s in all_ext}
    m_map = {s.seq_id: u_m.get(uniq[s.sequence_dna], []) for s in all_ext}

    cand_s_cn = []; cand_p_cn = []; cand_s_intl = []; cand_p_intl = []
    for p in papers:
        pmcid = p["pmcid"]; pseqs = p_seq_map.get(pmcid, [])
        if not pseqs: continue
        is_intl = bool(p.get("is_intl_control"))
        ver_by_id = {}
        for s in pseqs:
            h_all = h_map.get(s.seq_id, []); m_all = m_map.get(s.seq_id, [])
            hs = _strong_hits(h_all); ms = _strong_hits(m_all)
            hv = _very_strong_hits(h_all); mv = _very_strong_hits(m_all)
            bh = _preferred_real_genes(hs)[0] if hs else (h_all[0] if h_all else None)
            bm = _preferred_real_genes(ms)[0] if ms else (m_all[0] if m_all else None)
            verdict = "UNCLAIMED_VERIFIED"; tier = None; cat = None; conf = 0.0; mc = False; mr = "no_claimed"; sz = ""
            if s.is_negative_control or s.role == "nc":
                nch = [h for h in hv if h.length >= 18 and h.effective_mismatches <= 1]
                ncm = [h for h in mv if h.length >= 18 and h.effective_mismatches <= 1]
                nchits = (_preferred_real_genes(ncm) or _preferred_real_genes(nch)) if s.claimed_species == "mouse" else (_preferred_real_genes(nch) or _preferred_real_genes(ncm))
                if nchits:
                    verdict = "NC_TARGETS_REAL_GENE"; tier = "L1"; cat = "primer_nc_targets_real_gene"; conf = 0.98; mr = f"nc:{nchits[0].gene_symbol}"
                else: verdict = "VALID_NC"
            elif s.claimed_gene and (s.claimed_gene.upper() in EXOGENOUS_TARGETS or s.claimed_gene.upper() in NON_MRNA_REFERENCE_TARGETS):
                verdict = "SKIPPED_EXOGENOUS"
            elif s.claimed_gene:
                cr = gene_db.resolve_gene(s.claimed_gene_raw or s.claimed_gene)
                def _mi(hl):
                    return [h for h in hl if gene_db.is_same_gene(s.claimed_gene_raw or s.claimed_gene, h.gene_symbol, h.ensg_id, h.species)[0]]
                hcs = _mi(hs); mcs = _mi(ms)
                hrel = [h for h in h_all if h.effective_mismatches <= 3 and h.qcov >= 0.80]
                mrel = [h for h in m_all if h.effective_mismatches <= 3 and h.qcov >= 0.80]
                hcr = _mi(hrel); mcr = _mi(mrel)
                if (s.claimed_species == "human" and hcs) or (s.claimed_species == "mouse" and mcs) or (s.claimed_species is None and (hcs or mcs)):
                    verdict = "VALID"; mc = True
                elif s.claimed_species == "mouse" and not mcs and not mcr and hcs and _very_strong_hits(hcs):
                    verdict = "SPECIES_MISMATCH"; tier = "L1"; cat = "primer_species_mismatch"; conf = 0.97; bh = _preferred_real_genes(_very_strong_hits(hcs))[0]
                elif s.claimed_species == "human" and not hcs and not hcr and mcs and _very_strong_hits(mcs):
                    verdict = "SPECIES_MISMATCH"; tier = "L1"; cat = "primer_species_mismatch"; conf = 0.97; bm = _preferred_real_genes(_very_strong_hits(mcs))[0]
                elif (not hcr and not mcr) and (hv or mv) and not s.is_genomic_context:
                    verdict = "WRONG_GENE"; tier = "L1"; cat = "primer_wrong_gene_target"; conf = 0.98
                elif not hrel and not mrel and not s.is_genomic_context and cr.known:
                    verdict = "NO_MATCH_NONSENSE"; tier = "L1"; cat = "primer_no_match_nonsense"; conf = 0.90
                else:
                    verdict = "VALID" if (hcr or mcr) else "UNVERIFIED_GENOMIC"
            ver = SequenceVerification(
                seq_id=s.seq_id, sequence_dna=s.sequence_dna, length=s.length, claimed_gene=s.claimed_gene,
                claimed_gene_raw=s.claimed_gene_raw, claimed_species=s.claimed_species, role=s.role,
                is_negative_control=s.is_negative_control, is_genomic_context=s.is_genomic_context, pair_group=s.pair_group,
                verdict=verdict, tier=tier, category=cat, confidence=conf, matched_claimed_gene=mc, match_reason=mr,
                top_human_genes=_unique_genes(_preferred_real_genes(hs)), top_mouse_genes=_unique_genes(_preferred_real_genes(ms)),
                best_human_hit=_hit_to_summary_dict(bh), best_mouse_hit=_hit_to_summary_dict(bm),
                cross_paper_matches=[], summary_zh=sz, location=s.location, source_file=s.source_file, context_snippet=s.context_snippet,
            )
            ver_by_id[s.seq_id] = ver
            if tier == "L1":
                vd = asdict(ver); vd.update({"pmcid": pmcid, "cohort": p["cohort"], "is_intl_control": is_intl, "useu_institution": p.get("useu_institution",""), "doi": p.get("doi"), "year": p.get("year"), "grants": p.get("nsfc_jieqing_grants",[]), "paper_title": p.get("title"), "journal": p.get("journal"), "corresponding_authors": p.get("corresponding_authors",[])})
                (cand_s_intl if is_intl else cand_s_cn).append(vd)
        for pr in _run_insilico_pcr(pseqs, ver_by_id, h_map, m_map, gene_db):
            if pr.tier == "L1":
                pd = asdict(pr); pd.update({"pmcid": pmcid, "cohort": p["cohort"], "is_intl_control": is_intl, "useu_institution": p.get("useu_institution",""), "doi": p.get("doi"), "year": p.get("year"), "grants": p.get("nsfc_jieqing_grants",[]), "paper_title": p.get("title"), "journal": p.get("journal")})
                (cand_p_intl if is_intl else cand_p_cn).append(pd)
    gene_db.close()

    out_sum = {
        "b_verified": b_ver, "c_verified": c_ver,
        "seq_papers_by_cohort": dict(seq_p_coh), "seq_count_by_cohort": dict(seq_n_coh),
        "supp_stats_by_cohort": {k: dict(v) for k, v in supp_by_coh.items()},
        "cn_cand_seqs": len(cand_s_cn), "cn_cand_pairs": len(cand_p_cn), "cn_raw_iclac": len(ic_cn),
        "intl_cand_seqs": len(cand_s_intl), "intl_cand_pairs": len(cand_p_intl), "intl_raw_iclac": len(ic_intl),
        "timing": {"human_blast": round(t_h, 1), "mouse_blast": round(t_m, 1)},
    }
    json.dump(out_sum, open(os.path.join(top_dir, "raw_topup_bc_summary.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump({"candidate_l1_sequences": cand_s_cn, "candidate_l1_pairs": cand_p_cn}, open(os.path.join(top_dir, "candidate_l1_topup_cn.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump({"candidate_l1_sequences": cand_s_intl, "candidate_l1_pairs": cand_p_intl}, open(os.path.join(top_dir, "candidate_l1_topup_intl.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump(ic_cn, open(os.path.join(top_dir, "candidate_iclac_topup_cn.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump(ic_intl, open(os.path.join(top_dir, "candidate_iclac_topup_intl.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("\n=== TOPUP-BC DONE ===", flush=True)
    print(json.dumps(out_sum, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

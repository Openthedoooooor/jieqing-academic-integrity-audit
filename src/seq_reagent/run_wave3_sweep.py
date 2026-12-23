#!/usr/bin/env python3
"""Wave-3 R1 Live Hunt Stage 2:
v1.1 Seek & Blastn (--threads 12) + ICLAC v14 + ESM (.docx/.xlsx/.csv/.tsv) & BioC Supp Extractor
+ Wave-1/Wave-2/PMC11842857 Cross-Paper Broken Primer Recurrence Sweep.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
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
    _extract_from_free_text,
    _extract_from_table_rows,
    detect_species_in_text,
    extract_from_csv_tsv,
    extract_from_docx,
    extract_from_excel,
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

# Combined Wave-1 + Wave-2 + PMC11842857 Verified Broken Sequence Watchlist (56 sequences)
PRIOR_BROKEN_WATCHLIST: Dict[str, Dict[str, str]] = {
    # Wave-1
    "CACCACGCTCTTCTGTCTACTGAA": {"origin": "W1:PMC10192316", "pi": "Yufeng Zhang", "label": "Runx2-F (Mouse Tnf)"},
    "TGCCACAAGCAGGAATGAG":      {"origin": "W1:PMC10192316", "pi": "Yufeng Zhang", "label": "Runx2-R (Mouse Tnf)"},
    "CCTCCTCAGCTCACCTTCTC":     {"origin": "W1:PMC10192316", "pi": "Yufeng Zhang", "label": "Col1-F (Human SP7)"},
    "GTTGGGAGCCCAAATAGAAA":     {"origin": "W1:PMC10192316", "pi": "Yufeng Zhang", "label": "Col1-R (Human SP7)"},
    "CCTTGAGTCCTTGCGCGGCA":     {"origin": "W1:PMC10192316", "pi": "Yufeng Zhang", "label": "Alp-F (NO_MATCH)"},
    "TTGGCCCTCCTCCTCCAGCC":     {"origin": "W1:PMC10192316", "pi": "Yufeng Zhang", "label": "Alp-R (Mouse Gfap)"},
    "GACTGATGTTGTTGACAGCCACTG": {"origin": "W1/W2:PMC10192316+PMC10902347", "pi": "Yufeng Zhang", "label": "Gapdh-F (NO_MATCH)"},
    "TAGCCACTCCTTCTGTGACTCTAAC":{"origin": "W1/W2:PMC10192316+PMC10902347", "pi": "Yufeng Zhang", "label": "Gapdh-R/Igf1-F/R (NO_MATCH)"},
    "TGAGACTGGCAGTGGTTTGC":     {"origin": "W1:PMC10189809", "pi": "Bin Li", "label": "OPN-F (Rat Spp1)"},
    "CCACTTTCACCGGGAGACA":      {"origin": "W1:PMC10189809", "pi": "Bin Li", "label": "OPN-R (Rat Spp1)"},
    "CCTAGCAACATGCCAATCTTTACA": {"origin": "W1:PMC10189809", "pi": "Bin Li", "label": "Col I-F (Rat Col1a2)"},
    "TTGTCCACGCGGTCCTCT":       {"origin": "W1:PMC10189809", "pi": "Bin Li", "label": "Col I-R (Rat Col1a2)"},
    "TGTCCAAGGTGGTAAAGGGTG":    {"origin": "W1:PMC10233356", "pi": "Wen Liu", "label": "OASL-F (Human OAS1)"},
    "CCGGCGATTTAACTGATCCTG":    {"origin": "W1:PMC10233356", "pi": "Wen Liu", "label": "OASL-R (Human OAS1)"},
    "CCTCCCATTCATTATCGCCGCCCTTGC": {"origin": "W1:PMC11775132", "pi": "Deling Kong", "label": "MT-CO2-F (Rat MT-CYB)"},
    "GTCTGGGTCTCCTAGTAGGTCTGGGAA": {"origin": "W1:PMC11775132", "pi": "Deling Kong", "label": "MT-CO2-R (Rat MT-CYB)"},
    "AGCAGCAGTACCTGAGGAAC":     {"origin": "W1:PMC13771510", "pi": "Yunlong Xia", "label": "mouse KRT16-F (NO_MATCH)"},
    "TGTAGTCACCTCGTAGTCCG":     {"origin": "W1:PMC13771510", "pi": "Yunlong Xia", "label": "mouse KRT16-R (NO_MATCH)"},
    "CGTCTGAGCATATTACGGCAA":    {"origin": "W1:PMC13850548", "pi": "Qi-Gang Zhou", "label": "GABBR1 shRNA 3 (NO_MATCH)"},
    "CTACCCGTTGGCTCTGTTTTAC":   {"origin": "W1:PMC10186316", "pi": "Rong-rong He", "label": "Lpcat3-F (Mouse in Human)"},
    "TGAAGCACGACACATAGCAAG":    {"origin": "W1:PMC10186316", "pi": "Rong-rong He", "label": "Lpcat3-R (Mouse in Human)"},
    "TCAATGAGTACCGCAAACGC":     {"origin": "W1:PMC10186316", "pi": "Rong-rong He", "label": "Ptgs2-F (Mouse in Human)"},
    "TGGTCTCCCCAAAGATAGCA":     {"origin": "W1:PMC10186316", "pi": "Rong-rong He", "label": "Ptgs2-R (Mouse in Human)"},
    # Wave-2 + C5 PMC11842857
    "CACCACGAGATCACATGCTCT":    {"origin": "W2:PMC13187029", "pi": "Yufeng Zhang", "label": "Runx2-F (Mouse Ifitm5)"},
    "GGATGTTGTAGCACTTGGCTT":    {"origin": "W2:PMC13187029", "pi": "Yufeng Zhang", "label": "Runx2-R (Mouse Ifitm5)"},
    "GGCGCGAGCTGCTCTTCAACG":    {"origin": "W2:PMC13496282", "pi": "Lei Li", "label": "CYLD shRNA #1 (Human PAK4)"},
    "GACCATAGGGGTCTTGACCAA":    {"origin": "W2:PMC12360853", "pi": "Lei Zheng", "label": "Mouse GAPDH-F (Mouse Mx1)"},
    "AGACTTGCTCTTTCTGAAAAGCC":  {"origin": "W2:PMC12360853", "pi": "Lei Zheng", "label": "Mouse GAPDH-R (Mouse Mx1)"},
    "TGGATTTGGACGCATTGGTC":     {"origin": "W2:PMC11336831", "pi": "Hui Xie", "label": "Mouse Gapdh-F (Mouse Gapdhs)"},
    "TTTGCACTGGTACGTGTTGAT":    {"origin": "W2:PMC11336831", "pi": "Hui Xie", "label": "Mouse Gapdh-R (Mouse Gapdhs)"},
    "TGCCAACAACGTCATGTCG":      {"origin": "W2:PMC11344439+PMC12781770", "pi": "Hui Xie", "label": "aSMA-F (Human ACTA1)"},
    "CAGCGCGGTGATCTCTTTCT":     {"origin": "W2:PMC11344439+PMC12781770", "pi": "Hui Xie", "label": "aSMA-R (Human ACTA1)"},
    "GAGCCTTCTCTGCTCCCTGATA":   {"origin": "W2:PMC13634475", "pi": "Lili Chen", "label": "IL12B-F (Human IL23A)"},
    "GACTGAGGCTTGGAATCTGCTG":   {"origin": "W2:PMC13634475", "pi": "Lili Chen", "label": "IL12B-R (Human IL23A)"},
    "ACGAGAGGATGATAAACTGGTGG":  {"origin": "W2:PMC13325828", "pi": "Yan Liu", "label": "FATP4-F (Human FABP4)"},
    "GCGAACTTCAGTCCAGGTCAAC":   {"origin": "W2:PMC13325828", "pi": "Yan Liu", "label": "FATP4-R (Human FABP4)"},
    "AATCTACCATCCTCCGTGAAACC":  {"origin": "W2:PMC13365430", "pi": "Peng-Fei Tu", "label": "Tert-F (mtDNA D-loop)"},
    "TCAGTTTAGCTACCCCCAAGTTTAA":{"origin": "W2:PMC13365430", "pi": "Peng-Fei Tu", "label": "Tert-R (mtDNA D-loop)"},
    "GCAATACCATTGACCTGCCG":     {"origin": "W2:PMC13390087", "pi": "Lei Zhang", "label": "Soc3-F (Rat Stat3)"},
    "AACGTGAGCGACTCAAACTG":     {"origin": "W2:PMC13390087", "pi": "Lei Zhang", "label": "Soc3-R (Rat Stat3)"},
    "CACCAGCTCTGAACAGATCATGA":  {"origin": "W2:PMC13429629", "pi": "Xuliang Deng", "label": "TNFa-F (Rat/Mouse Bax)"},
    "TCAGCCCATCTTCTTCCAGATGGT": {"origin": "W2:PMC13429629", "pi": "Xuliang Deng", "label": "TNFa-R (Rat/Mouse Bax)"},
    "CTGACAAGCACGGCTTCA":       {"origin": "W2:PMC13469093", "pi": "Li Zhang", "label": "TBX2-F (Same-strand Human TBX2)"},
    "GACAAGCACGGCTTCACC":       {"origin": "W2:PMC13469093", "pi": "Li Zhang", "label": "TBX2-R (Same-strand Human TBX2)"},
    "GCAAAGGTACGACGATCTA":      {"origin": "W2:PMC13500632", "pi": "Yongping Bai", "label": "siSIRT2 (Human MEIS1)"},
    "CGGCCACATTACCCTCCAA":      {"origin": "W2:PMC12987974", "pi": "Wei Zhao", "label": "Mouse Kdm4b siRNA (Human KDM4B)"},
    "TCCACCATTGAGAAGAGCACC":    {"origin": "W2_CM:PMC11842857", "pi": "Lili Zhou", "label": "Human CD44-F (Rat Cd44)"},
    "CTGAGCTGTTGCATGGCTTTT":    {"origin": "W2_CM:PMC11842857", "pi": "Lili Zhou", "label": "Human CD44-R (Rat Cd44)"},
}


def extract_from_esm_docx_enhanced(
    docx_path: str,
    gene_db: GeneAliasDB,
    seq_counter: List[int],
    fallback_species: Optional[str],
) -> Tuple[List[ExtractedSequence], str]:
    """Enhanced DOCX extractor that ALSO expands multiline single-cell primer tables (like PMC11842857!)."""
    import docx

    d = docx.Document(docx_path)
    para_texts = [p.text for p in d.paragraphs if p.text and p.text.strip()]
    table_chunks: List[str] = []
    expanded_tables: List[List[List[str]]] = []

    for t in d.tables:
        expanded_rows: List[List[str]] = []
        for row in t.rows:
            raw_cells = [c.text.strip() for c in row.cells]
            table_chunks.append(" | ".join(raw_cells))
            # Detect multiline single-cell or merged-cell primer table (e.g. >=3 non-empty lines with ACGT seqs)
            if len(raw_cells) <= 2 and any(len(c.splitlines()) >= 3 for c in raw_cells):
                for cell_txt in raw_cells:
                    lines = [ln.strip() for ln in cell_txt.splitlines() if ln.strip()]
                    if len(lines) >= 3 and sum(1 for ln in lines if re.search(r"[ACGTUacgtu]{15,}", ln)) >= 2:
                        for ln in lines:
                            parts = re.split(r"\s{2,}|\t+", ln)
                            if len(parts) == 1:
                                # Split on 5'-...-3' boundaries if single-spaced
                                parts = [x.strip() for x in re.split(r"(?=\b[53]['’′]\s*-)", ln) if x.strip()]
                            expanded_rows.append(parts)
                    else:
                        expanded_rows.append([cell_txt.replace("\n", " ").strip()])
            else:
                expanded_rows.append([c.replace("\n", " ").strip() for c in raw_cells])
        expanded_tables.append(expanded_rows)

    full_text = "\n".join(para_texts + table_chunks)
    doc_species, _, _ = detect_species_in_text(full_text)
    eff_species = doc_species or fallback_species

    extracted: List[ExtractedSequence] = []
    seen_seqs: Set[Tuple[str, Optional[str]]] = set()

    for t_idx, rows in enumerate(expanded_tables):
        # Track inline species section headers ("Mouse:" / "Human:") inside expanded tables!
        cur_section_sp: Optional[str] = None
        sub_blocks: List[Tuple[Optional[str], List[List[str]]]] = []
        header_row = rows[0] if rows else []
        cur_rows: List[List[str]] = []
        for r in rows:
            joined = " ".join(r).strip()
            if re.match(r"^(?:mouse|mice|mus\s+musculus)\s*:?$", joined, re.I):
                if cur_rows:
                    sub_blocks.append((cur_section_sp, cur_rows))
                    cur_rows = []
                cur_section_sp = "mouse"
                if header_row:
                    cur_rows.append(header_row)
                continue
            if re.match(r"^(?:human|homo\s+sapiens)\s*:?$", joined, re.I):
                if cur_rows:
                    sub_blocks.append((cur_section_sp, cur_rows))
                    cur_rows = []
                cur_section_sp = "human"
                if header_row:
                    cur_rows.append(header_row)
                continue
            cur_rows.append(r)
        if cur_rows:
            sub_blocks.append((cur_section_sp, cur_rows))

        for blk_sp, blk_rows in sub_blocks:
            tab_seqs = _extract_from_table_rows(
                blk_rows,
                source_file=docx_path,
                source_type="esm_docx_table",
                base_location={"file": os.path.basename(docx_path), "table_index": t_idx + 1},
                doc_species=blk_sp or eff_species,
                gene_db=gene_db,
                seq_counter=seq_counter,
                table_context=(f"{blk_sp} " if blk_sp else "") + full_text[:900],
            )
            for s in tab_seqs:
                if blk_sp:
                    s.claimed_species = blk_sp
                    s.species_source = "table_section_header"
                extracted.append(s)
                seen_seqs.add((s.sequence_dna, (s.claimed_gene or "").upper() or None))

    para_joined = "\n".join(para_texts)
    if para_joined:
        text_seqs = _extract_from_free_text(
            para_joined,
            source_file=docx_path,
            source_type="esm_docx_text",
            base_location={"file": os.path.basename(docx_path)},
            doc_species=eff_species,
            gene_db=gene_db,
            seq_counter=seq_counter,
            already_seen_seqs=seen_seqs,
        )
        extracted.extend(text_seqs)

    return extracted, full_text


def extract_from_esm_excel_fast(
    xlsx_path: str,
    gene_db: GeneAliasDB,
    seq_counter: List[int],
    fallback_species: Optional[str],
    max_rows_per_sheet: int = 2500,
    max_seq_rows_per_sheet: int = 350,
) -> Tuple[List[ExtractedSequence], str]:
    """Fast Excel primer extractor: skips huge RNA-seq/proteomics/genome-wide library sheets in milliseconds!"""
    import openpyxl

    dna_fast_re = re.compile(r"(?<![A-Za-z])[ACGTUacgtu]{15,70}(?![A-Za-z])|[53]['’′]\s*-\s*[ACGTUacgtu]{8,}")
    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    extracted: List[ExtractedSequence] = []
    text_parts: List[str] = []
    try:
        for s_idx, name in enumerate(wb.sheetnames[:12]):
            ws = wb[name]
            header_rows: List[List[str]] = []
            seq_rows: List[List[str]] = []
            row_n = 0
            is_giant_library = False
            for row in ws.iter_rows(values_only=True):
                row_n += 1
                if row_n > max_rows_per_sheet:
                    break
                str_row = [str(c).strip() if c is not None else "" for c in row[:18]]
                if not any(str_row):
                    continue
                if len(header_rows) < 3:
                    header_rows.append(str_row)
                joined = " ".join(c for c in str_row if c)
                if dna_fast_re.search(joined) or re.match(r"^(?:mouse|human|rat)\b", joined, re.I):
                    seq_rows.append(str_row)
                    if len(seq_rows) > max_seq_rows_per_sheet:
                        is_giant_library = True
                        break
                    if len(text_parts) < 300:
                        text_parts.append(joined[:200])
            if not seq_rows or is_giant_library:
                continue
            hdr_set = {tuple(h) for h in header_rows}
            rows = header_rows + [r for r in seq_rows if tuple(r) not in hdr_set]
            sheet_ctx = f"{name} " + " ".join(" ".join(r) for r in header_rows)
            sp, _, _ = detect_species_in_text(sheet_ctx + " " + " ".join(" ".join(r) for r in seq_rows[:20]))
            tab_seqs = _extract_from_table_rows(
                rows,
                source_file=xlsx_path,
                source_type="esm_excel",
                base_location={"file": os.path.basename(xlsx_path), "sheet": name, "table_index": s_idx + 1},
                doc_species=sp or fallback_species,
                gene_db=gene_db,
                seq_counter=seq_counter,
                table_context=sheet_ctx[:1000],
            )
            extracted.extend(tab_seqs)
    finally:
        wb.close()
    return extracted, "\n".join(text_parts)


def extract_from_supp_file(
    sf: str,
    pmcid: str,
    gene_db: GeneAliasDB,
    seq_counter: List[int],
    doc_species: Optional[str],
) -> Tuple[List[ExtractedSequence], str, str]:
    """Dispatch supplementary file extraction for BioC JSON, ESM DOCX, XLSX, CSV/TSV."""
    low = sf.lower()
    if low.endswith(".bioc.json"):
        seqs, txt = extract_from_bioc_json(sf, pmcid, gene_db, seq_counter, doc_species)
        return seqs, txt, "bioc"
    if low.endswith(".docx"):
        seqs, txt = extract_from_esm_docx_enhanced(sf, gene_db, seq_counter, doc_species)
        for s in seqs:
            if s.claimed_species is None and doc_species:
                s.claimed_species = doc_species
                s.species_source = "xml_document_context"
        return seqs, txt, "esm_docx"
    if low.endswith((".xlsx", ".xlsm")):
        seqs, txt = extract_from_esm_excel_fast(sf, gene_db, seq_counter, doc_species)
        for s in seqs:
            if s.claimed_species is None and doc_species:
                s.claimed_species = doc_species
                s.species_source = "xml_document_context"
        return seqs, txt, "esm_xlsx"
    if low.endswith((".csv", ".tsv")):
        seqs, txt = extract_from_csv_tsv(sf, gene_db=gene_db, seq_counter=seq_counter)
        for s in seqs:
            if s.claimed_species is None and doc_species:
                s.claimed_species = doc_species
                s.species_source = "xml_document_context"
        return seqs, txt, "esm_csv"
    return [], "", "unsupported"


# Worker globals for ProcessPoolExecutor (read-only per worker process)
_W_GENE_DB: Optional[GeneAliasDB] = None
_W_ICLAC: Optional[ICLACScanner] = None


def _init_worker(db_dir: str) -> None:
    global _W_GENE_DB, _W_ICLAC
    _W_GENE_DB = GeneAliasDB(os.path.join(db_dir, "gene_aliases.sqlite"))
    _W_ICLAC = ICLACScanner(os.path.join(db_dir, "iclac_register.json"))


def _process_one_paper(p: Dict[str, Any]) -> Dict[str, Any]:
    pmcid = p["pmcid"]
    xml_path = p["xml_path"]
    if not os.path.isfile(xml_path):
        return {"pmcid": pmcid, "seqs": [], "pctx": {}, "iclac_hits": [], "supp_counts": {}}
    local_counter = [0]
    pseqs, non_ref_text, _methods_text, pctx = extract_from_jats_xml(xml_path, pmcid, _W_GENE_DB, local_counter)

    supp_counts: Dict[str, int] = {}
    has_supp_seqs = False
    for sf in p.get("downloaded_supp_files", []):
        if not os.path.isfile(sf):
            continue
        try:
            sseqs, s_txt, kind = extract_from_supp_file(sf, pmcid, _W_GENE_DB, local_counter, pctx.get("doc_species"))
            supp_counts[f"files_{kind}"] = supp_counts.get(f"files_{kind}", 0) + 1
            supp_counts[f"seqs_{kind}"] = supp_counts.get(f"seqs_{kind}", 0) + len(sseqs)
            if sseqs:
                has_supp_seqs = True
            pseqs.extend(sseqs)
            if s_txt and len(s_txt) < 250_000:
                non_ref_text += "\n" + s_txt
        except Exception:
            supp_counts["parse_errors"] = supp_counts.get("parse_errors", 0) + 1
    if has_supp_seqs:
        supp_counts["papers_with_supp_seqs"] = 1

    dedup_pseqs: List[ExtractedSequence] = []
    seen_local: Set[Tuple[str, Optional[str], str]] = set()
    for s in pseqs:
        key = (s.sequence_dna, s.claimed_gene, s.role)
        if key not in seen_local:
            seen_local.add(key)
            dedup_pseqs.append(s)

    iclac_hits_out: List[Dict[str, Any]] = []
    hits = _W_ICLAC.scan_text(non_ref_text, source_file=f"{pmcid}.xml")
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
        iclac_hits_out.append(hd)

    return {
        "pmcid": pmcid,
        "seqs": dedup_pseqs,
        "pctx": pctx,
        "iclac_hits": iclac_hits_out,
        "supp_counts": supp_counts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-3 v1.1 BLAST (--threads 12) + ICLAC v14 + ESM Supp Sweep on R1.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave3")
    parser.add_argument("--wave2-fp-db", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave2/wave2_fingerprints.sqlite")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR)
    parser.add_argument("--blastn", default=DEFAULT_BLASTN)
    parser.add_argument("--threads", type=int, default=10)
    args = parser.parse_args()

    t0 = time.perf_counter()
    manifest_path = os.path.join(args.work_dir, "manifest_wave3.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest_obj = json.load(f)

    papers = [r for r in manifest_obj["records"] if r.get("verified_cohort_member")]
    papers_a = [r for r in papers if r["cohort"] == "TargetA_C10_C25"]
    papers_b = [r for r in papers if r["cohort"] == "TargetB_Jieqing400"]
    print(f"[wave3_sweep] Loaded {len(papers)} verified Wave-3 papers (TargetA={len(papers_a)}, TargetB={len(papers_b)})", flush=True)

    # Seed fresh wave3_fingerprints.sqlite read-only from wave2_fingerprints.sqlite (NEVER mutate Wave-1 or Wave-2!)
    fp_db_path = os.path.join(args.work_dir, "wave3_fingerprints.sqlite")
    if os.path.isfile(args.wave2_fp_db):
        shutil.copy2(args.wave2_fp_db, fp_db_path)
        print(f"[wave3_sweep] Seeded fresh {fp_db_path} from Wave-2 fingerprint DB", flush=True)

    gene_db = GeneAliasDB(os.path.join(args.db_dir, "gene_aliases.sqlite"))

    all_extracted: List[ExtractedSequence] = []
    paper_seq_map: Dict[str, List[ExtractedSequence]] = {}
    paper_ctx_map: Dict[str, Dict[str, Any]] = {}
    all_iclac_hits: List[Dict[str, Any]] = []
    watchlist_hits: List[Dict[str, Any]] = []

    supp_stats = Counter()
    global_seq_idx = 0

    watch_lookup: Dict[str, Tuple[str, Dict[str, str]]] = {}
    for seq_k, info in PRIOR_BROKEN_WATCHLIST.items():
        watch_lookup[seq_k] = ("exact", info)
        watch_lookup[reverse_complement(seq_k)] = ("revcomp", info)

    n_workers = max(1, min(args.threads, 10))
    print(f"[wave3_sweep] Parallel extraction (workers={n_workers}) across {len(papers)} papers (JATS XML + ESM .docx/.xlsx + BioC + v1.1 ICLAC)...", flush=True)
    t_ext0 = time.perf_counter()
    p_by_id = {p["pmcid"]: p for p in papers}
    done_n = 0
    with ProcessPoolExecutor(max_workers=n_workers, initializer=_init_worker, initargs=(args.db_dir,)) as ex:
        for res in ex.map(_process_one_paper, papers, chunksize=4):
            done_n += 1
            pmcid = res["pmcid"]
            p = p_by_id[pmcid]
            for k, v in res["supp_counts"].items():
                supp_stats[k] += v
            dedup_pseqs: List[ExtractedSequence] = res["seqs"]
            # Reassign globally unique seq_id across all workers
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
                            "wave3_pmcid": pmcid,
                            "wave3_cohort": p["cohort"],
                            "wave3_seed_labs": p.get("seed_labs_verified", []),
                            "wave3_year": p.get("year"),
                            "wave3_doi": p.get("doi"),
                            "wave3_journal": p.get("journal"),
                            "wave3_grants": p.get("nsfc_jieqing_grants", []),
                            "wave3_source_file": os.path.basename(s.source_file or ""),
                            "wave3_claimed_gene": s.claimed_gene,
                            "wave3_role": s.role,
                            "wave3_sequence": s.sequence_dna,
                            "wave3_context": s.context_snippet,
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
    print(f"[wave3_sweep] Extraction DONE in {t_extract:.1f}s: {len(all_extracted)} seqs ({len({s.sequence_dna for s in all_extracted})} unique) across {len(paper_seq_map)} papers | supp_files={tot_supp_files}, supp_seqs={tot_supp_seqs} ({dict(supp_stats)})", flush=True)
    if watchlist_hits:
        print(f"  [ALERT!] Prior Broken Primer Watchlist RECURRENCE HITS: {len(watchlist_hits)}!!", flush=True)
        for wh in watchlist_hits[:20]:
            print(f"    -> {wh['wave3_pmcid']} ({wh['wave3_seed_labs']}) clm={wh['wave3_claimed_gene']} matches {wh['prior_origin']}", flush=True)

    # Batch dual-species BLAST (--threads 12!)
    print(f"[wave3_sweep] Running dual-species blastn-short (threads={args.threads}) on {len(all_extracted)} sequences...", flush=True)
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
    print(f"[wave3_sweep] Dual-species BLAST DONE: human={t_human:.2f}s + mouse={t_mouse:.2f}s = {t_human+t_mouse:.2f}s", flush=True)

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

    # Pass 2: Query cross-paper fingerprint matches across Wave-1 + Wave-2 + Wave-3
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

    # Secondary GRCh38 full-genome BLAST on candidate L1 sequences (--threads 12)
    print(f"[wave3_sweep] Secondary GRCh38 genomic DNA BLAST on {len(candidate_l1_seqs)} candidate L1 seqs (threads={args.threads})...", flush=True)
    genome_query_map = {c["seq_id"]: c["sequence_dna"] for c in candidate_l1_seqs}
    genome_hits = check_sequences_against_hg38_genome(genome_query_map, threads=args.threads)
    for c in candidate_l1_seqs:
        c["hg38_genome_hit"] = genome_hits.get(c["seq_id"])

    a_seq_papers = sum(1 for p in papers_a if p["pmcid"] in paper_seq_map)
    b_seq_papers = sum(1 for p in papers_b if p["pmcid"] in paper_seq_map)

    raw_summary = {
        "total_verified_wave3_papers": len(papers),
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

    with open(os.path.join(args.work_dir, "raw_wave3_summary.json"), "w", encoding="utf-8") as f:
        json.dump(raw_summary, f, indent=2, ensure_ascii=False)
    with open(os.path.join(args.work_dir, "candidate_l1_review_wave3.json"), "w", encoding="utf-8") as f:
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
    with open(os.path.join(args.work_dir, "candidate_iclac_review_wave3.json"), "w", encoding="utf-8") as f:
        json.dump(all_iclac_hits, f, indent=2, ensure_ascii=False)
    with open(os.path.join(args.work_dir, "watchlist_recurrence_hits.json"), "w", encoding="utf-8") as f:
        json.dump(watchlist_hits, f, indent=2, ensure_ascii=False)

    print("\n=== RAW WAVE-3 SWEEP SUMMARY ===", flush=True)
    print(json.dumps(raw_summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

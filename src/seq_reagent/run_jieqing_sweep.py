#!/usr/bin/env python3
"""Wave-1 Live Hunt Stage 2: Native JATS XML + Supplementary Primer BLAST & ICLAC v14 Sweep on R1.

Processes all fetched verified NSFC Jieqing papers on R1:
  1. Native JATS XML extraction of <table-wrap> tables (exact row/col grid) and <body>/<abstract> prose
     (EXCLUDING <ref-list> bibliography so cited papers never cause false ICLAC hits!).
  2. Supplementary .xlsx/.docx/.pdf/.csv extraction via extract_sequences.py.
  3. ONE batched R1 blastn (-task blastn-short, 16 threads) against human_transcripts (GRCh38)
     and ONE against mouse_transcripts (GRCm39), resolved with gene_aliases.sqlite (HGNC+MGI+NCBI).
  4. Persistent cross-paper primer fingerprint SQLite DB across all scanned Jieqing papers.
  5. Secondary full-genome GRCh38 BLAST verification on all candidate L1 anomalies to immediately
     separate genuine ChIP/promoter/intronic/genomic/CRISPR primers from real mRNA primer errors!
  6. Official ICLAC v14 scan across all verified Jieqing papers with full context snippets.
"""

from __future__ import annotations

import argparse
import html as html_mod
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict
from dataclasses import asdict
from typing import Any, Dict, List, Optional, Set, Tuple

from lxml import etree

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from cell_line_scanner import ICLACScanner
from extract_sequences import (
    ExtractedSequence,
    _extract_from_free_text,
    _extract_from_table_rows,
    detect_species_in_text,
    extract_from_csv_tsv,
    extract_from_docx,
    extract_from_excel,
    extract_from_pdf,
)
from gene_alias_db import GeneAliasDB
from verify_primers_blast import (
    DEFAULT_BLASTN,
    DEFAULT_DB_DIR,
    verify_sequences,
)

HG38_GENOME_BLASTDB = "/home/auditor/data/reference/human/hg38/Homo_sapiens_assembly38_HBV.fasta"

# Broad genomic/cloning/mutagenesis/CRISPR/adapter context regex for FP tagging during review
EXTENDED_GENOMIC_CLONING_RE = re.compile(
    r"\b(?:ChIP(?:[- ]?q?PCR)?|CUT&Tag|CUT&RUN|ATAC|promoter|enhancer|TSS|bisulfite|methylation|"
    r"MSP|BSP|genomic\s+DNA|gDNA|intron(?:ic)?|genotyping|knockout|knock[-\s]?in|CRISPR|sgRNA|gRNA|"
    r"Cas9|mutagenesis|site[-\s]?directed|point\s+mutation|cloning|subcloning|overexpression\s+vector|"
    r"restriction\s+site|BamHI|EcoRI|XhoI|HindIII|KpnI|NotI|SalI|NheI|AgeI|BbsI|BsmBI|XbaI|SpeI|"
    r"pLKO|pGL3|pcDNA|pLV|pX330|pX459|lentiCRISPR|plasmid|vector|luciferase\s+reporter|3['’′]-?UTR\s+cloning|"
    r"adapter|barcode|UMI|RACE|EMSA|FISH|ChIRP|RIP|Sanger|sequencing\s+primer|amplicon\s+sequencing|"
    r"Southern|Northern|telomere|mtDNA|mitochondrial\s+DNA|16S\s+rRNA|V3-V4|metagenom)\b",
    re.I,
)

# Detect non-human/mouse primary model organisms
NON_HM_ORGANISM_RE = re.compile(
    r"\b(?:Arabidopsis|Oryza\s+sativa|rice|Triticum|wheat|Zea\s+mays|maize|Glycine\s+max|soybean|"
    r"Drosophila|Caenorhabditis\s+elegans|C\.\s*elegans|Danio\s+rerio|zebrafish|Xenopus|"
    r"Rattus\s+norvegicus|Sprague[-\s]?Dawley|Wistar\s+rats?|SD\s+rats?|"
    r"Saccharomyces\s+cerevisiae|Schizosaccharomyces|Candida\s+albicans|Aspergillus|"
    r"Escherichia\s+coli|Staphylococcus|Pseudomonas|Mycobacterium\s+tuberculosis|Salmonella|"
    r"Sus\s+scrofa|porcine|Gallus\s+gallus|chicken|Bos\s+taurus|bovine|Ovis\s+aries|sheep|"
    r"Macaca|macaque|cynomolgus|rhesus\s+monkey|Bombyx\s+mori|silkworm|Plasmodium|Toxoplasma)\b",
    re.I,
)


def _elem_text(el: Optional[etree._Element]) -> str:
    if el is None:
        return ""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def _parse_jats_table_grid(table_el: etree._Element) -> List[List[str]]:
    """Convert a JATS <table> element into a clean 2D grid handling colspan and rowspan."""
    rows_out: List[List[str]] = []
    # Track active rowspans: (col_idx) -> (remaining_rows, text)
    rowspan_carry: Dict[int, Tuple[int, str]] = {}

    for tr in table_el.findall(".//tr"):
        row_cells: List[str] = []
        col = 0
        cells = list(tr.findall("th")) + list(tr.findall("td"))
        # Preserve document order of th/td
        cells = [c for c in tr if etree.QName(c).localname in ("th", "td")]
        c_ptr = 0
        while c_ptr < len(cells) or any(k >= col for k in rowspan_carry):
            if col in rowspan_carry:
                rem, txt = rowspan_carry[col]
                row_cells.append(txt)
                if rem <= 1:
                    del rowspan_carry[col]
                else:
                    rowspan_carry[col] = (rem - 1, txt)
                col += 1
            elif c_ptr < len(cells):
                cell = cells[c_ptr]
                c_ptr += 1
                txt = _elem_text(cell)
                try:
                    cspan = max(1, int(cell.get("colspan") or "1"))
                except ValueError:
                    cspan = 1
                try:
                    rspan = max(1, int(cell.get("rowspan") or "1"))
                except ValueError:
                    rspan = 1
                for k in range(cspan):
                    row_cells.append(txt)
                    if rspan > 1:
                        rowspan_carry[col + k] = (rspan - 1, txt)
                col += cspan
            else:
                break
        if any(x.strip() for x in row_cells):
            rows_out.append(row_cells)
    return rows_out


def extract_from_jats_xml(
    xml_path: str,
    pmcid: str,
    gene_db: GeneAliasDB,
    seq_counter: List[int],
) -> Tuple[List[ExtractedSequence], str, str, Dict[str, Any]]:
    """Extract sequences from JATS XML tables & body prose, plus non-reference text for ICLAC scan.

    Returns (sequences, non_ref_body_text, methods_text, paper_context_info).
    """
    parser = etree.XMLParser(recover=True, huge_tree=True)
    tree = etree.parse(xml_path, parser=parser)
    root = tree.getroot()

    title_txt = _elem_text(root.find(".//front//article-title"))
    abstract_txt = _elem_text(root.find(".//front//abstract"))

    # Collect body text EXCLUDING <ref-list> and EXCLUDING <table-wrap> (tables parsed structurally)
    body_el = root.find(".//body")
    body_paras: List[str] = []
    methods_paras: List[str] = []

    if body_el is not None:
        # Walk sections so we know which paragraphs are in Methods
        for sec in body_el.findall(".//sec"):
            stitle = _elem_text(sec.find("title"))
            is_methods = bool(re.search(r"method|material|experiment|cell\s+culture|primer|reagent|procedure", stitle, re.I))
            for p in sec.findall("p"):
                pt = _elem_text(p)
                if pt:
                    body_paras.append(pt)
                    if is_methods:
                        methods_paras.append(pt)
        # Direct paragraphs under body not inside sec
        for p in body_el.findall("p"):
            pt = _elem_text(p)
            if pt:
                body_paras.append(pt)

    # Also grab figure/table captions (for ICLAC cell line mentions in figure legends!)
    caption_texts = [_elem_text(c) for c in root.findall(".//body//caption") if _elem_text(c)]

    body_text = "\n".join(body_paras)
    methods_text = "\n".join(methods_paras)
    non_ref_text = "\n\n".join([title_txt, abstract_txt, body_text, "\n".join(caption_texts)])

    doc_species, h_cnt, m_cnt = detect_species_in_text(non_ref_text)

    # Detect non-human/mouse primary organism clues in title + abstract + methods
    non_hm_title_abs = sorted(set(m.group(0) for m in NON_HM_ORGANISM_RE.finditer(title_txt + " " + abstract_txt)))
    non_hm_methods = sorted(set(m.group(0) for m in NON_HM_ORGANISM_RE.finditer(methods_text[:8000])))

    extracted: List[ExtractedSequence] = []
    seen_seqs: Set[Tuple[str, Optional[str]]] = set()

    # 1. Structured XML <table-wrap> extraction
    table_wraps = root.findall(".//table-wrap")
    for t_idx, tw in enumerate(table_wraps):
        tw_label = _elem_text(tw.find("label")) or f"Table_{t_idx + 1}"
        tw_cap = _elem_text(tw.find("caption"))
        tw_foot = _elem_text(tw.find("table-wrap-foot"))
        t_ctx = f"{tw_label} {tw_cap} {tw_foot}"
        for tbl in tw.findall(".//table"):
            grid = _parse_jats_table_grid(tbl)
            if not grid:
                continue
            tab_seqs = _extract_from_table_rows(
                grid,
                source_file=xml_path,
                source_type="jats_xml_table",
                base_location={
                    "file": os.path.basename(xml_path),
                    "pmcid": pmcid,
                    "figure_or_table": tw_label,
                    "table_index": t_idx + 1,
                    "table_caption": tw_cap[:200],
                },
                doc_species=doc_species,
                gene_db=gene_db,
                seq_counter=seq_counter,
                table_context=t_ctx,
            )
            for s in tab_seqs:
                if EXTENDED_GENOMIC_CLONING_RE.search(s.context_snippet + " " + t_ctx):
                    s.is_genomic_context = True
                extracted.append(s)
                seen_seqs.add((s.sequence_dna, (s.claimed_gene or "").upper() or None))

    # 2. Body prose extraction (excluding <ref-list>)
    prose_seqs = _extract_from_free_text(
        body_text,
        source_file=xml_path,
        source_type="jats_xml_text",
        base_location={"file": os.path.basename(xml_path), "pmcid": pmcid},
        doc_species=doc_species,
        gene_db=gene_db,
        seq_counter=seq_counter,
        already_seen_seqs=seen_seqs,
    )
    for s in prose_seqs:
        if EXTENDED_GENOMIC_CLONING_RE.search(s.context_snippet):
            s.is_genomic_context = True
        extracted.append(s)

    ctx_info = {
        "doc_species": doc_species,
        "human_clue_count": h_cnt,
        "mouse_clue_count": m_cnt,
        "non_hm_title_abs": non_hm_title_abs,
        "non_hm_methods": non_hm_methods[:10],
        "n_xml_tables": len(table_wraps),
        "body_chars": len(body_text),
    }
    return extracted, non_ref_text, methods_text, ctx_info


def check_sequences_against_hg38_genome(
    seqs_by_id: Dict[str, str],
    threads: int = 16,
) -> Dict[str, Optional[Dict[str, Any]]]:
    """Secondary check: BLAST candidate L1 sequences against R1's full Human GRCh38 genome DB!

    Immediately identifies whether an apparent 'NO_MATCH_NONSENSE' primer actually hits
    human genomic DNA (intron, promoter, ChIP site, CRISPR cut site, genotyping locus).
    """
    out: Dict[str, Optional[Dict[str, Any]]] = {k: None for k in seqs_by_id}
    if not seqs_by_id or not os.path.isfile(HG38_GENOME_BLASTDB + ".nsq"):
        return out

    with tempfile.NamedTemporaryFile("w", suffix=".fa", delete=False, encoding="utf-8") as fq:
        fa = fq.name
        for sid, dna in seqs_by_id.items():
            fq.write(f">{sid}\n{dna}\n")

    try:
        cmd = [
            DEFAULT_BLASTN,
            "-task", "blastn-short",
            "-word_size", "7",
            "-evalue", "100",
            "-dust", "no",
            "-soft_masking", "false",
            "-max_target_seqs", "10",
            "-num_threads", str(threads),
            "-db", HG38_GENOME_BLASTDB,
            "-query", fa,
            "-outfmt", "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen sstrand",
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
        for line in proc.stdout.splitlines():
            p = line.split("\t")
            if len(p) < 14:
                continue
            qid = p[0]
            pident = float(p[2])
            length = int(p[3])
            mm = int(p[4])
            go = int(p[5])
            qs, qe, qlen = int(p[6]), int(p[7]), int(p[12])
            eff = mm + go + (qs - 1) + (qlen - qe)
            rec = {
                "chrom": p[1],
                "pident": pident,
                "align_len": length,
                "qlen": qlen,
                "effective_mismatches": eff,
                "sstart": int(p[8]),
                "send": int(p[9]),
                "sstrand": p[13],
                "bitscore": float(p[11]),
            }
            prev = out[qid]
            if prev is None or eff < prev["effective_mismatches"] or (eff == prev["effective_mismatches"] and rec["bitscore"] > prev["bitscore"]):
                out[qid] = rec
    finally:
        if os.path.exists(fa):
            os.remove(fa)
    return out


def extract_from_bioc_json(
    bioc_path: str,
    pmcid: str,
    gene_db: GeneAliasDB,
    seq_counter: List[int],
    doc_species: Optional[str],
) -> Tuple[List[ExtractedSequence], str]:
    """Extract sequences from a BioC Supplementary Materials JSON file."""
    with open(bioc_path, "r", encoding="utf-8", errors="replace") as f:
        data = json.load(f)
    collections = data if isinstance(data, list) else [data]
    all_lines: List[str] = []
    tab_rows: List[List[str]] = []

    for col in collections:
        for doc in col.get("documents", []):
            for p in doc.get("passages", []):
                txt = html_mod.unescape(str(p.get("text") or "")).strip()
                if not txt:
                    continue
                all_lines.append(txt)
                # Detect tab-separated or multi-column rows inside BioC table passages
                if "\t" in txt:
                    for subline in txt.splitlines():
                        cells = [c.strip() for c in subline.split("\t")]
                        if len(cells) >= 2 and any(cells):
                            tab_rows.append(cells)

    full_txt = "\n".join(all_lines)
    sp = doc_species or detect_species_in_text(full_txt)[0]
    extracted: List[ExtractedSequence] = []
    seen: Set[Tuple[str, Optional[str]]] = set()

    if tab_rows:
        tseqs = _extract_from_table_rows(
            tab_rows,
            source_file=bioc_path,
            source_type="bioc_supp_table",
            base_location={"file": os.path.basename(bioc_path), "pmcid": pmcid, "table_index": 1},
            doc_species=sp,
            gene_db=gene_db,
            seq_counter=seq_counter,
            table_context=full_txt[:1200],
        )
        for s in tseqs:
            extracted.append(s)
            seen.add((s.sequence_dna, (s.claimed_gene or "").upper() or None))

    fseqs = _extract_from_free_text(
        full_txt,
        source_file=bioc_path,
        source_type="bioc_supp_text",
        base_location={"file": os.path.basename(bioc_path), "pmcid": pmcid},
        doc_species=sp,
        gene_db=gene_db,
        seq_counter=seq_counter,
        already_seen_seqs=seen,
    )
    extracted.extend(fseqs)
    return extracted, full_txt


def main() -> None:
    parser = argparse.ArgumentParser(description="Wave-1 Jieqing Seek & Blastn + ICLAC v14 Sweep on R1.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR)
    parser.add_argument("--threads", type=int, default=16)
    args = parser.parse_args()

    t0 = time.perf_counter()
    manifest_path = os.path.join(args.work_dir, "manifest.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest_data = json.load(f)

    # Filter strictly to verified NSFC Jieqing papers
    papers = [m for m in manifest_data["records"] if m.get("has_verified_jieqing_grant")]
    print(f"[sweep] Starting Wave-1 sweep across {len(papers)} verified NSFC Jieqing papers...", flush=True)

    gene_db = GeneAliasDB(os.path.join(args.db_dir, "gene_aliases.sqlite"))
    iclac_scanner = ICLACScanner(os.path.join(args.db_dir, "iclac_register.json"))

    fp_db_path = os.path.join(args.work_dir, "jieqing_fingerprints.sqlite")
    if os.path.exists(fp_db_path):
        os.remove(fp_db_path)

    all_extracted: List[ExtractedSequence] = []
    seq_to_paper: Dict[str, Dict[str, Any]] = {}
    paper_seq_map: Dict[str, List[ExtractedSequence]] = defaultdict(list)
    paper_ctx_map: Dict[str, Dict[str, Any]] = {}
    all_iclac_hits: List[Dict[str, Any]] = []
    supp_files_parsed = 0
    supp_seqs_extracted = 0

    seq_counter = [0]

    for idx, p in enumerate(papers, 1):
        pmcid = p["pmcid"]
        xml_path = p["xml_path"]
        if not os.path.isfile(xml_path):
            continue

        # 1. Extract from JATS XML
        seqs, non_ref_text, methods_text, ctx_info = extract_from_jats_xml(
            xml_path, pmcid, gene_db, seq_counter
        )
        paper_ctx_map[pmcid] = ctx_info

        # 2. Extract from downloaded supplementary files (if any)
        supp_texts: List[str] = []
        for sfp in p.get("downloaded_supp_files", []):
            if not os.path.isfile(sfp):
                continue
            ext = os.path.splitext(sfp)[1].lower()
            try:
                if sfp.endswith(".bioc.json"):
                    s_seqs, s_txt = extract_from_bioc_json(sfp, pmcid, gene_db, seq_counter, ctx_info["doc_species"])
                elif ext in (".xlsx", ".xlsm"):
                    s_seqs, s_txt = extract_from_excel(sfp, gene_db=gene_db, seq_counter=seq_counter)
                elif ext == ".docx":
                    s_seqs, s_txt = extract_from_docx(sfp, gene_db=gene_db, seq_counter=seq_counter)
                elif ext == ".pdf":
                    s_seqs, s_txt = extract_from_pdf(sfp, gene_db=gene_db, seq_counter=seq_counter)
                elif ext in (".csv", ".tsv"):
                    s_seqs, s_txt = extract_from_csv_tsv(sfp, gene_db=gene_db, seq_counter=seq_counter)
                else:
                    continue
                supp_files_parsed += 1
                supp_seqs_extracted += len(s_seqs)
                supp_texts.append(s_txt)
                for s in s_seqs:
                    s.location["pmcid"] = pmcid
                    if s.claimed_species is None and ctx_info["doc_species"]:
                        s.claimed_species = ctx_info["doc_species"]
                        s.species_source = "document_context"
                    if EXTENDED_GENOMIC_CLONING_RE.search(s.context_snippet):
                        s.is_genomic_context = True
                    seqs.append(s)
            except Exception as e:
                print(f"  [WARN] supp parse err {pmcid}/{os.path.basename(sfp)}: {e}", flush=True)

        for s in seqs:
            all_extracted.append(s)
            seq_to_paper[s.seq_id] = p
            paper_seq_map[pmcid].append(s)

        # 3. Scan non-reference paper text (abstract + body + captions) against ICLAC v14
        chits = iclac_scanner.scan_text(non_ref_text, source_file=xml_path)
        for ch in chits:
            rec = asdict(ch)
            rec["pmcid"] = pmcid
            rec["doi"] = p.get("doi")
            rec["title"] = p.get("title")
            rec["journal"] = p.get("journal")
            rec["year"] = p.get("year")
            rec["nsfc_jieqing_grants"] = p.get("nsfc_jieqing_grants", [])
            rec["domains"] = p.get("domains", [])
            rec["corresponding_authors"] = p.get("corresponding_authors", [])
            rec["affiliations"] = p.get("affiliations", [])
            all_iclac_hits.append(rec)

        if idx % 50 == 0 or idx == len(papers):
            print(
                f"  [extract] {idx}/{len(papers)} papers processed | seqs={len(all_extracted)} "
                f"(from supp={supp_seqs_extracted}) | iclac_raw={len(all_iclac_hits)}",
                flush=True,
            )

    t_extract = time.perf_counter() - t0
    print(f"[sweep] Extraction complete in {t_extract:.1f}s: {len(all_extracted)} sequences across {len(paper_seq_map)} papers with sequences!", flush=True)

    # 4. Run ONE unified batched R1 BLAST across ALL extracted sequences!
    # We run verify_sequences in two stages: first get ALL BLAST hits in ONE fast dual-species batch,
    # then register per-paper fingerprints so cross-paper tracking tracks paper_id = PMCID accurately!
    from verify_primers_blast import PrimerFingerprintDB, run_batch_blastn, _run_insilico_pcr, _strong_hits, _very_strong_hits, _preferred_real_genes, _unique_genes, _hit_to_summary_dict, SequenceVerification
    from extract_sequences import EXOGENOUS_TARGETS

    print(f"[sweep] Running batched R1 blastn (--threads {args.threads}) on {len(all_extracted)} sequences ({len({s.sequence_dna for s in all_extracted})} unique)...", flush=True)
    human_hits_map, t_human = run_batch_blastn(
        all_extracted,
        os.path.join(args.db_dir, "human_transcripts"),
        species="human",
        threads=args.threads,
    )
    mouse_hits_map, t_mouse = run_batch_blastn(
        all_extracted,
        os.path.join(args.db_dir, "mouse_transcripts"),
        species="mouse",
        threads=args.threads,
    )
    print(f"[sweep] Dual-species BLAST DONE: human={t_human:.2f}s + mouse={t_mouse:.2f}s = {t_human+t_mouse:.2f}s!", flush=True)

    # Reuse verify_sequences logic cleanly per-paper using precomputed hits? Even cleaner: call a helper!
    # Actually we can evaluate every paper cleanly using the exact same verification logic AND register into jieqing_fingerprints.sqlite!
    fp_db = PrimerFingerprintDB(fp_db_path)

    all_verifications: List[Dict[str, Any]] = []
    all_pair_checks: List[Dict[str, Any]] = []
    candidate_l1_seqs: List[Dict[str, Any]] = []
    candidate_l1_pairs: List[Dict[str, Any]] = []
    cross_paper_l2_hits: List[Dict[str, Any]] = []

    # Pre-verify each sequence using the exact logic of verify_primers_blast (without re-running BLAST!)
    from verify_primers_blast import reverse_complement

    # Pass 1: Evaluate all sequences & register into fingerprint DB per paper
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
                    summary_zh = f"阴性对照 `{s.claimed_gene_raw or 'NC'}` 序列 `{s.sequence_dna}` 命中真实 {top.species} 基因 {', '.join(target_genes)} ({top.sseqid}, {top.pident:.1f}%, {top.length}/{top.qlen} nt)"
                else:
                    verdict = "VALID_NC"
                    confidence = 0.95
                    match_reason = "no_real_transcript_target"
            elif s.claimed_gene and s.claimed_gene.upper() in EXOGENOUS_TARGETS:
                verdict = "SKIPPED_EXOGENOUS"
                confidence = 0.90
                match_reason = "exogenous_target"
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

        # In-silico PCR pairs for this paper
        pairs = _run_insilico_pcr(pseqs, ver_by_id, human_hits_map, mouse_hits_map, gene_db)
        for pr in pairs:
            pr_dict = asdict(pr)
            pr_dict["pmcid"] = pmcid
            pr_dict["doi"] = p.get("doi")
            pr_dict["year"] = p.get("year")
            pr_dict["grants"] = p.get("nsfc_jieqing_grants", [])
            all_pair_checks.append(pr_dict)
            if pr.tier == "L1":
                pr_dict["paper_title"] = p.get("title")
                pr_dict["paper_ctx"] = paper_ctx_map.get(pmcid, {})
                candidate_l1_pairs.append(pr_dict)

    # Pass 2: Query cross-paper fingerprint matches now that ALL papers are registered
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
                    "doi": p.get("doi"),
                    "seq_id": ver.seq_id,
                    "sequence_dna": ver.sequence_dna,
                    "claimed_gene": ver.claimed_gene,
                    "verdict": ver.verdict,
                    "matched_papers": sig[:8],
                })

            vd = asdict(ver)
            vd["pmcid"] = pmcid
            vd["doi"] = p.get("doi")
            vd["year"] = p.get("year")
            vd["grants"] = p.get("nsfc_jieqing_grants", [])
            all_verifications.append(vd)

            if ver.tier == "L1":
                vd_rev = dict(vd)
                vd_rev["paper_title"] = p.get("title")
                vd_rev["journal"] = p.get("journal")
                vd_rev["corresponding_authors"] = p.get("corresponding_authors", [])
                vd_rev["affiliations"] = p.get("affiliations", [])
                vd_rev["paper_ctx"] = paper_ctx_map.get(pmcid, {})
                candidate_l1_seqs.append(vd_rev)

    fp_db.close()
    gene_db.close()

    # 5. Secondary full-genome GRCh38 BLAST check on all candidate L1 sequences!
    print(f"[sweep] Running secondary GRCh38 genomic DNA BLAST on {len(candidate_l1_seqs)} candidate L1 sequences...", flush=True)
    genome_query_map = {c["seq_id"]: c["sequence_dna"] for c in candidate_l1_seqs}
    genome_hits = check_sequences_against_hg38_genome(genome_query_map, threads=args.threads)
    for c in candidate_l1_seqs:
        c["hg38_genome_hit"] = genome_hits.get(c["seq_id"])

    # Aggregate raw stats
    verdict_counts = Counter(v["verdict"] for v in all_verifications)
    l1_cat_counts = Counter(c["category"] for c in candidate_l1_seqs)
    pair_verdict_counts = Counter(p["verdict"] for p in all_pair_checks)
    iclac_line_counts = Counter(h["canonical_name"] for h in all_iclac_hits)

    raw_summary = {
        "total_verified_jieqing_papers": len(papers),
        "papers_with_sequences": len(paper_seq_map),
        "supp_files_parsed": supp_files_parsed,
        "supp_seqs_extracted": supp_seqs_extracted,
        "total_sequences_extracted": len(all_extracted),
        "unique_sequences": len({s.sequence_dna for s in all_extracted}),
        "verdict_counts": dict(verdict_counts),
        "candidate_l1_seq_count": len(candidate_l1_seqs),
        "candidate_l1_categories": dict(l1_cat_counts),
        "total_primer_pairs": len(all_pair_checks),
        "pair_verdict_counts": dict(pair_verdict_counts),
        "candidate_l1_pair_count": len(candidate_l1_pairs),
        "cross_paper_l2_count": len(cross_paper_l2_hits),
        "raw_iclac_hit_count": len(all_iclac_hits),
        "raw_iclac_unique_papers": len({h["pmcid"] for h in all_iclac_hits}),
        "raw_iclac_line_counts": dict(iclac_line_counts),
        "timing": {
            "extract_sec": round(t_extract, 2),
            "human_blast_sec": round(t_human, 3),
            "mouse_blast_sec": round(t_mouse, 3),
            "total_blast_sec": round(t_human + t_mouse, 3),
            "total_sweep_sec": round(time.perf_counter() - t0, 2),
        },
    }

    with open(os.path.join(args.work_dir, "raw_sweep_summary.json"), "w", encoding="utf-8") as f:
        json.dump(raw_summary, f, indent=2, ensure_ascii=False)
    with open(os.path.join(args.work_dir, "candidate_l1_review.json"), "w", encoding="utf-8") as f:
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
    with open(os.path.join(args.work_dir, "candidate_iclac_review.json"), "w", encoding="utf-8") as f:
        json.dump(all_iclac_hits, f, indent=2, ensure_ascii=False)

    print("\n=== RAW WAVE-1 SWEEP SUMMARY ===", flush=True)
    print(json.dumps(raw_summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

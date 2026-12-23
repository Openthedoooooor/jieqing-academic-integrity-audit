#!/usr/bin/env python3
"""Multi-format Nucleotide Sequence & Context Extractor (Seek & Blastn Stage 1).

Extracts 15-70 nt DNA/RNA sequences (qPCR primers, siRNA, shRNA, sgRNA, probes)
together with claimed target gene, species, role (forward, reverse, sirna, shrna,
sgrna, probe, nc), primer pairing metadata, and source location from:
  - PDF (.pdf via PyMuPDF: both structured tables & raw page text)
  - Word (.docx via python-docx: both tables & paragraphs)
  - Excel / CSV / TSV (.xlsx, .xlsm, .csv, .tsv)
  - Plain text / Markdown (.txt, .md)

Handles 5'-3' / 3'-5' annotations, internal spaces/hyphens/line-wraps,
mixed case, and RNA U->T normalization.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import re
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from gene_alias_db import GeneAliasDB, NON_GENE_STOPWORDS, strip_reagent_affixes

MIN_SEQ_LEN = 15
MAX_SEQ_LEN = 70

# 5'/3' direction markers (handles ASCII apostrophe, curly quotes, prime symbols)
PRIME = r"['’′`]"

# Pattern matching an explicitly annotated 5'->3' or 3'->5' nucleotide stretch
ANNOTATED_SEQ_RE = re.compile(
    rf"(?P<start_dir>[53])\s*{PRIME}\s*[-–—:\s]*"
    rf"(?P<seq>[ACGTUacgtu](?:[\s\-]*[ACGTUacgtu]){{13,85}})"
    rf"(?:\s*[-–—:\s]*(?P<end_dir>[35])\s*{PRIME})?"
)

# Pattern matching a bare nucleotide sequence (allowing spaces/hyphens inside narrow table cells)
BARE_SEQ_RE = re.compile(
    r"(?<![A-Za-z0-9])"
    r"(?P<seq>[ACGTUacgtu]{15,70}|(?:[ACGTUacgtu]{3,25}[\s\-]){1,10}[ACGTUacgtu]{2,25})"
    r"(?![A-Za-z0-9])"
)

# Negative control / non-targeting markers
NC_STRONG_RE = re.compile(
    r"(?:\b(?:si[-_]?NC|sh[-_]?NC|sg[-_]?NC|miR[-_]?NC|NC[-_]?(?:siRNA|shRNA|mimic|inhibitor|control|ctrl|F|R|sense|antisense)?|"
    r"negative\s+control|non[-\s]?targeting(?:\s+control)?|non[-\s]?specific(?:\s+control)?|"
    r"scrambl(?:ed|e)(?:\s+(?:control|siRNA|shRNA|oligo|RNA|seq(?:uence)?))?|"
    r"si[-_]?ctrl|sh[-_]?ctrl|si[-_]?con|sh[-_]?con|si[-_]?scr(?:amble)?|sh[-_]?scr(?:amble)?|"
    r"control\s+(?:siRNA|shRNA|sgRNA|oligo)|mock\s+(?:siRNA|shRNA|control))\b)",
    re.I,
)

# Species detection regexes
HUMAN_CLUES_RE = re.compile(
    r"\b(?:human|homo\s+sapiens|hsa-|patients?|clinical\s+(?:samples?|tissues?|specimens?)|"
    r"HeLa|HEK293|293T|HepG2|Huh7|A549|MCF-?7|MDA-MB-231|HCT116|SW480|PC-?3|U87|U251|THP-?1|"
    r"Jurkat|K562|HL-?60|SKOV3|BGC-?823|SMMC-?7721|BEL-?7402|SGC-?7901|MGC-?803|L-?02|LO2)\b",
    re.I,
)

MOUSE_CLUES_RE = re.compile(
    r"\b(?:mouse|mice|murine|mus\s+musculus|mmu-|C57BL/?6|BALB/?c|FVB|CD-?1\s+mice|"
    r"RAW\s?264\.7|NIH/?3T3|3T3-?L1|B16F10|4T1|CT26|MC38|LLC|MEFs?|BMDMs?|Neuro-?2a|N2a|C2C12|AML12|Hepa1-6)\b",
    re.I,
)

# Role detection regexes
ROLE_FORWARD_RE = re.compile(r"\b(?:forward|fwd|sense|upstream|left|F\s*primer|primer\s*F|5['’′]\s*primer)\b|(?:^|[\s_\-(])F(?:1|2|P)?(?:\s*[:)\]]|$)", re.I)
ROLE_REVERSE_RE = re.compile(r"\b(?:reverse|rev|antisense|downstream|right|R\s*primer|primer\s*R|3['’′]\s*primer)\b|(?:^|[\s_\-(])R(?:1|2|P)?(?:\s*[:)\]]|$)", re.I)
ROLE_SIRNA_RE = re.compile(r"\b(?:siRNA|si[-_][A-Za-z0-9]+|small\s+interfering)\b", re.I)
ROLE_SHRNA_RE = re.compile(r"\b(?:shRNA|sh[-_][A-Za-z0-9]+|short\s+hairpin)\b", re.I)
ROLE_SGRNA_RE = re.compile(r"\b(?:sgRNA|gRNA|crRNA|CRISPR|sg[-_][A-Za-z0-9]+)\b", re.I)
ROLE_PROBE_RE = re.compile(r"\b(?:TaqMan|probe|FAM|VIC|HEX|TAMRA|BHQ|FISH\s+probe)\b", re.I)

# Genomic / ChIP / bisulfite / cloning-adapter context markers (reduces false alarms on non-exonic/cloning primers)
GENOMIC_CONTEXT_RE = re.compile(
    r"\b(?:ChIP(?:[- ]?q?PCR)?|promoter|enhancer|bisulfite|methylation|MSP|BSP|genomic\s+DNA|gDNA|"
    r"intron(?:ic)?|genotyping|knockout\s+verification|CRISPR\s+edit|"
    r"over-?expression\s+primer|cloning\s+primer|pGL3|pcDNA|pAdTrace|luciferase\s+reporter|"
    r"EX\d{1,2}\b|exon\s+\d+|Bam\s*HI|Hin\s*dIII|Eco\s*RI|Xho\s*I|Xba\s*I|Kpn\s*I|Not\s*I|Sal\s*I|Nhe\s*I|Spe\s*I)\b",
    re.I,
)

# Explicit 5' restriction-enzyme / pLKO.1-TRC shRNA cloning adapter patterns
CLONING_SITE_PREFIX_RE = re.compile(
    r"(?:\b[ACGT]{2,4}\s+(?:GGATCC|AAGCTT|GAATTC|CTCGAG|TCTAGA|GGTACC|GCGGCCGC|GTCGAC|GCTAGC|ACTAGT)\s+[ACGT]{10,}|"
    r"\b(?:CCGG|AATTCAAAAA)[ACGT\s]{15,}(?:CTCGAG|TTCAAGAGA)[ACGT\s]{10,})",
    re.I,
)

# Common full enzyme/protein names & special non-mRNA reference symbols found in real qPCR tables
COMMON_FULLNAME_GENE_ALIASES: Dict[str, str] = {
    "CITRATE SYNTHASE": "CS",
    "ACONITASE 2": "ACO2",
    "ACONITASE2": "ACO2",
    "FUMARATE HYDRATASE": "FH",
    "HEXOKINASE 1": "HK1",
    "HEXOKINASE 2": "HK2",
    "PYRUVATE KINASE": "PKM",
    "LACTATE DEHYDROGENASE A": "LDHA",
    "ISOCITRATE DEHYDROGENASE 1": "IDH1",
    "ISOCITRATE DEHYDROGENASE 2": "IDH2",
    "SUCCINATE DEHYDROGENASE": "SDHA",
    "MALATE DEHYDROGENASE": "MDH1",
    "MALATE DEHYDROGENASE 2": "MDH2",
    "GLYCERALDEHYDE-3-PHOSPHATE DEHYDROGENASE": "GAPDH",
    "BETA-ACTIN": "ACTB",
    "ALPHA-TUBULIN": "TUBA1A",
    "E-CADHERIN": "CDH1",
    "N-CADHERIN": "CDH2",
    "VIMENTIN": "VIM",
    "OCCLUDIN": "OCLN",
    "OCCL": "OCLN",
    "VRK": "VRK1",
    "SNRNA U6": "RNU6-1",
    "U6 SNRNA": "RNU6-1",
    "RNU6B": "RNU6-1",
    "RNU6": "RNU6-1",
    "U6": "RNU6-1",
    "ITS1": "ITS1",
    "ITS2": "ITS2",
    "18S RRNA": "18S",
    "28S RRNA": "28S",
}

# Pol-III snRNA / rRNA / ITS reference targets absent from mRNA-only RefSeq/Ensembl cDNA BLAST DBs
NON_MRNA_REFERENCE_TARGETS: Set[str] = {
    "U6", "RNU6", "RNU6-1", "RNU6B", "18S", "28S", "5S", "5.8S", "ITS1", "ITS2", "RRNA",
}

FUSION_GENE_RE = re.compile(r"\b([A-Za-z][A-Za-z0-9\-]{1,12})::([A-Za-z][A-Za-z0-9\-]{1,12})\b")

# Known viral/reporter/vector genes that legitimately have 0 hits in human/mouse transcriptomes
EXOGENOUS_TARGETS: Set[str] = {
    "GFP", "EGFP", "EYFP", "ECFP", "YFP", "CFP", "RFP", "MCHERRY", "DSRED", "TDTOMATO",
    "LUC", "LUCIFERASE", "FLUC", "RLUC", "RENILLA", "FIREFLY", "LACZ", "GAL4", "CRE",
    "CAS9", "SPCAS9", "DCAS9", "PURO", "PUROMYCIN", "NEO", "HYGRO", "BLAST", "AMP",
    "HBV", "HCV", "HIV", "SARS", "COV2", "COVID", "EBV", "HPV", "CMV", "SV40", "WPRE",
    "VSV", "LENTI", "AAV", "ADENO", "HSV", "IAV", "INFLUENZA", "16S", "ITS", "E_COLI",
}


@dataclass
class ExtractedSequence:
    seq_id: str
    raw_sequence: str
    sequence_dna: str          # Uppercase A/C/G/T only, oriented 5'->3'
    length: int
    is_rna: bool               # True if original contained 'U'/'u'
    was_reversed_3to5: bool    # True if explicitly labeled 3'-...-5' and reversed
    claimed_gene: Optional[str]
    claimed_gene_raw: Optional[str]
    claimed_species: Optional[str]    # "human" | "mouse" | None
    species_source: str               # "label" | "local_context" | "document_context" | "none"
    role: str                         # "forward" | "reverse" | "sirna" | "shrna" | "sgrna" | "probe" | "nc" | "unknown"
    is_negative_control: bool
    is_genomic_context: bool
    pair_group: Optional[str]         # Shared key linking Forward & Reverse primers
    source_file: str
    source_type: str                  # "pdf_table" | "pdf_text" | "docx_table" | "docx_text" | "excel" | "csv" | "text"
    location: Dict[str, Any] = field(default_factory=dict)
    context_snippet: str = ""


def _shannon_entropy(seq: str) -> float:
    n = len(seq)
    if n == 0:
        return 0.0
    counts: Dict[str, int] = {}
    for ch in seq:
        counts[ch] = counts.get(ch, 0) + 1
    ent = 0.0
    for c in counts.values():
        p = c / n
        ent -= p * math.log2(p)
    return ent


def clean_and_validate_seq(
    raw: str,
    start_dir: Optional[str] = None,
    end_dir: Optional[str] = None,
) -> Optional[Tuple[str, bool, bool]]:
    """Normalize a candidate nucleotide string into (dna_5to3, is_rna, was_reversed_3to5).

    Returns None if not a valid 15-70 nt biological oligonucleotide sequence.
    """
    letters = re.sub(r"[^A-Za-z]", "", raw).upper()
    if not letters:
        return None
    if not re.fullmatch(r"[ACGTU]+", letters):
        return None
    if len(letters) < MIN_SEQ_LEN or len(letters) > MAX_SEQ_LEN:
        return None

    is_rna = "U" in letters
    # Reject mixed T and U unless minor dTdT 3' overhang on siRNA (very common: e.g. ...GGACUdTdT or ...GGACUTT!)
    if is_rna and "T" in letters:
        # Allow if T only appears in the last 2-3 bases (classic siRNA TT overhang)
        if "T" in letters[:-3]:
            return None

    dna = letters.replace("U", "T")

    # Reject homopolymers / low-complexity noise (e.g. AAAAAAAAAAAAAAAAAA, ATATATATATATAT)
    distinct_bases = set(dna)
    if len(distinct_bases) < 3:
        # Allow rare 2-base GC-rich oligos only if entropy >= 0.85 and len >= 18? Safer to require >=3 bases
        return None
    if _shannon_entropy(dna) < 1.1:
        return None
    # Reject single base dominating > 75%
    if max(dna.count(b) for b in "ACGT") / len(dna) > 0.75:
        return None

    was_reversed = False
    if start_dir == "3" and (end_dir == "5" or end_dir is None):
        dna = dna[::-1]
        was_reversed = True

    return dna, is_rna, was_reversed


def detect_species_in_text(text: str) -> Tuple[Optional[str], int, int]:
    """Count human vs mouse clues in text and return (species_or_none, h_count, m_count)."""
    h_hits = len(HUMAN_CLUES_RE.findall(text))
    m_hits = len(MOUSE_CLUES_RE.findall(text))
    if h_hits > 0 and m_hits == 0:
        return "human", h_hits, m_hits
    if m_hits > 0 and h_hits == 0:
        return "mouse", h_hits, m_hits
    if h_hits >= 2 * m_hits and h_hits > 0:
        return "human", h_hits, m_hits
    if m_hits >= 2 * h_hits and m_hits > 0:
        return "mouse", h_hits, m_hits
    return None, h_hits, m_hits


def detect_role(label: str, context: str = "") -> Tuple[str, bool]:
    """Detect oligo role and whether it is claimed as a negative/non-targeting control."""
    combined = f"{label} {context}".strip()
    is_nc = bool(NC_STRONG_RE.search(label))
    if not is_nc and context:
        # Check narrow local context for NC marker
        if NC_STRONG_RE.search(context):
            # Only set NC from context if label doesn't explicitly name a real gene
            if not label or re.match(r"^(?:si|sh|sg)?[-_\s]*(?:NC|ctrl|control|scr|scramble|mock|negative)", label, re.I):
                is_nc = True

    if is_nc:
        if ROLE_SHRNA_RE.search(combined):
            return "nc", True
        if ROLE_SIRNA_RE.search(combined):
            return "nc", True
        return "nc", True

    if ROLE_SHRNA_RE.search(label):
        return "shrna", False
    if ROLE_SIRNA_RE.search(label):
        return "sirna", False
    if ROLE_SGRNA_RE.search(label):
        return "sgrna", False
    if ROLE_PROBE_RE.search(label):
        return "probe", False
    if ROLE_FORWARD_RE.search(label):
        return "forward", False
    if ROLE_REVERSE_RE.search(label):
        return "reverse", False

    # Fallback to narrow context
    if ROLE_SHRNA_RE.search(context):
        return "shrna", False
    if ROLE_SIRNA_RE.search(context):
        return "sirna", False
    if ROLE_SGRNA_RE.search(context):
        return "sgrna", False
    if ROLE_PROBE_RE.search(context):
        return "probe", False
    if ROLE_FORWARD_RE.search(context):
        return "forward", False
    if ROLE_REVERSE_RE.search(context):
        return "reverse", False

    return "unknown", False


def extract_sequences_from_cell(cell_text: str) -> List[Tuple[str, str, bool, bool]]:
    """Extract all valid nucleotide sequences from a single table cell string.

    Returns list of (raw_match, dna_5to3, is_rna, was_reversed_3to5).
    """
    if not cell_text:
        return []
    text = str(cell_text).strip()
    if len(text) < MIN_SEQ_LEN:
        return []

    found: List[Tuple[str, str, bool, bool]] = []
    used_spans: List[Tuple[int, int]] = []

    # 1. Explicitly 5'-3' / 3'-5' annotated sequences first
    for m in ANNOTATED_SEQ_RE.finditer(text):
        res = clean_and_validate_seq(m.group("seq"), m.group("start_dir"), m.group("end_dir"))
        if res:
            dna, is_rna, was_rev = res
            found.append((m.group(0).strip(), dna, is_rna, was_rev))
            used_spans.append(m.span())

    # 2. Bare sequences not overlapping annotated spans
    for m in BARE_SEQ_RE.finditer(text):
        s, e = m.span()
        if any(not (e <= us or s >= ue) for us, ue in used_spans):
            continue
        raw = m.group("seq").strip()
        # Avoid matching ordinary prose words separated by spaces (every chunk must look like bases)
        chunks = re.split(r"[\s\-]+", raw)
        if len(chunks) > 1 and any(len(c) < 2 for c in chunks):
            continue
        res = clean_and_validate_seq(raw)
        if res:
            dna, is_rna, was_rev = res
            found.append((raw, dna, is_rna, was_rev))
            used_spans.append((s, e))

    return found


def _match_fullname_alias(text: str) -> Optional[Tuple[str, str]]:
    """Match longest multi-word enzyme/special gene alias in text (scanning right-most first)."""
    if not text:
        return None
    up = text.upper()
    best_pos = -1
    best_pair: Optional[Tuple[str, str]] = None
    for alias, sym in COMMON_FULLNAME_GENE_ALIASES.items():
        # Word-boundary match
        for m in re.finditer(rf"(?<![A-Za-z0-9]){re.escape(alias)}(?![A-Za-z0-9])", up):
            if m.end() > best_pos or (m.end() == best_pos and best_pair and len(alias) > len(best_pair[1])):
                best_pos = m.end()
                best_pair = (sym, text[m.start():m.end()])
    return best_pair


def infer_gene_from_label(
    label: str,
    gene_db: Optional[GeneAliasDB] = None,
) -> Tuple[Optional[str], Optional[str], Optional[str], bool]:
    """Parse a table gene/primer label into (cleaned_gene, species_hint, role_hint, is_nc)."""
    if not label:
        return None, None, None, False
    raw = str(label).strip()
    if not raw:
        return None, None, None, False

    if NC_STRONG_RE.search(raw):
        # Still extract species hint if present (e.g. "Human si-NC")
        sp_hint, _, _ = detect_species_in_text(raw)
        return "NC", sp_hint, "nc", True

    # Check fusion notation (e.g. EWS::FLI1) and common enzyme/snRNA full names first
    mf = FUSION_GENE_RE.search(raw)
    if mf:
        sp_hint, _, _ = detect_species_in_text(raw)
        return f"{mf.group(1)}::{mf.group(2)}", sp_hint, None, False
    alias_hit = _match_fullname_alias(raw)
    if alias_hit:
        sp_hint, _, _ = detect_species_in_text(raw)
        _, _, role_hint = strip_reagent_affixes(raw)
        return alias_hit[0], sp_hint, role_hint, False

    # Check exact known gene symbol BEFORE stripping trailing F/R (prevents NGFR -> NGF!)
    if gene_db is not None and gene_db.is_known_gene_token(raw):
        res_exact = gene_db.resolve_gene(raw)
        return res_exact.cleaned, res_exact.species_hint, None, False

    cleaned, sp_hint, role_hint = strip_reagent_affixes(raw)
    if not cleaned:
        return None, sp_hint, role_hint, False

    if cleaned.upper() in NON_GENE_STOPWORDS:
        return None, sp_hint, role_hint, False

    if gene_db is not None:
        res = gene_db.resolve_gene(raw)
        if res.known:
            return res.cleaned, (res.species_hint or sp_hint), (res.role_hint or role_hint), False
        # Try scanning tokens inside a multi-word label like "Mouse Actb primer" or "Human GAPDH (qPCR)"
        tokens = re.findall(r"[A-Za-zα-ωΑ-Ω][A-Za-z0-9α-ωΑ-Ω\-]{1,20}", raw)
        for tok in tokens:
            if tok.upper() in NON_GENE_STOPWORDS:
                continue
            if gene_db.is_known_gene_token(tok):
                r2 = gene_db.resolve_gene(tok)
                if r2.known:
                    return r2.cleaned, (r2.species_hint or sp_hint), (r2.role_hint or role_hint), False

    # Return cleaned token even if not in DB (e.g. exogenous target GFP or novel lncRNA)
    return cleaned, sp_hint, role_hint, False


def infer_gene_from_prose(
    prefix_text: str,
    suffix_text: str,
    gene_db: Optional[GeneAliasDB] = None,
) -> Tuple[Optional[str], Optional[str], Optional[str], Optional[str], bool]:
    """Infer (claimed_gene, claimed_gene_raw, species_hint, role_hint, is_nc) from surrounding prose.

    v1.1 calibration: restricts lookback to the current line ('\\n') whenever the current line
    contains a table-row label (preventing cross-row bleeding from previous rows like GAPDH/OGDH),
    checks full enzyme/snRNA aliases (CITRATE SYNTHASE->CS, U6->RNU6-1) and fusion genes (EWS::FLI1),
    and checks exact HGNC/MGI tokens BEFORE stripping trailing F/R (preventing NGFR->NGF).
    """
    near_pre_full = prefix_text[-140:] if prefix_text else ""
    near_post = suffix_text[:60] if suffix_text else ""

    # Determine whether current line has its own row label (tabular line or standalone line)
    same_line_raw = prefix_text.rsplit("\n", 1)[-1] if prefix_text else ""
    same_line_no_seq = re.sub(r"[ACGTUacgtu]{15,}", " ", same_line_raw)
    same_line_stripped = re.sub(
        r"\b(?:forward|fwd|reverse|rev|sense|antisense|upstream|downstream|primer|sequence|seq|F|R)\b|[53]['’′]|[\s:;,\-–—()\[\]\t]+",
        " ",
        same_line_no_seq,
        flags=re.I,
    ).strip()

    # Restrict search scope to same line if it contains a substantive label or tab delimiter
    if ("\t" in same_line_raw and same_line_stripped) or len(same_line_stripped) >= 2:
        near_pre = same_line_raw[-140:]
        restricted_to_line = True
    else:
        near_pre = near_pre_full
        restricted_to_line = False

    # Check if this is clearly a Negative Control
    if NC_STRONG_RE.search(near_pre[-80:]):
        m_nc = list(NC_STRONG_RE.finditer(near_pre[-80:]))[-1]
        sp_hint, _, _ = detect_species_in_text(near_pre_full)
        return "NC", m_nc.group(0), sp_hint, "nc", True

    sp_hint, _, _ = detect_species_in_text(near_pre_full + " " + near_post)
    role_hint, is_nc = detect_role(near_pre[-45:], near_post[:30])
    if is_nc:
        return "NC", "NC", sp_hint, "nc", True

    # For tabular lines with multiple sequences (e.g. "HK1\tSEQ_F\tSEQ_R"), inspect the label
    # segment before any preceding sequence on the same line as well
    label_zone = same_line_no_seq if restricted_to_line else near_pre

    # 1. Check fusion gene notation (e.g., EWS::FLI1) in label_zone
    mf_list = list(FUSION_GENE_RE.finditer(label_zone))
    if mf_list:
        mf = mf_list[-1]
        return f"{mf.group(1)}::{mf.group(2)}", mf.group(0), sp_hint, role_hint, False

    # 2. Check multi-word enzyme / special aliases (CITRATE SYNTHASE->CS, ACONITASE2->ACO2, snRNA U6->RNU6-1, etc.)
    # Compare position against closest HGNC token so closer specific gene wins over earlier alias!
    alias_hit = _match_fullname_alias(label_zone)
    alias_end = -1
    if alias_hit:
        up_lz = label_zone.upper()
        for m_al in re.finditer(rf"(?<![A-Za-z0-9]){re.escape(alias_hit[1].upper())}(?![A-Za-z0-9])", up_lz):
            alias_end = m_al.end()

    # Trim trailing standalone direction / colon / punctuation (REQUIRE boundary before F/R so NGFR is NEVER truncated to NGF!)
    pre_trimmed = re.sub(
        r"(?:^|[\s:;,\-–—(\[_])(?:forward|fwd|reverse|rev|sense|antisense|upstream|downstream|primer|sequence|seq|F|R|5['’′]|3['’′])[\s:;,\-–—)\]]*$",
        " ",
        label_zone,
        flags=re.I,
    )

    candidates = list(re.finditer(r"(?<![A-Za-z0-9])(?:si|sh|sg)?[-_]?(?:[αβγδεκλμ]-)?[A-Za-z][A-Za-z0-9α-ωΑ-Ω\-]{1,18}(?![A-Za-z0-9])", pre_trimmed))

    # Scan from right to left (closest to sequence!)
    for m in reversed(candidates):
        if alias_hit and alias_end >= m.end():
            return alias_hit[0], alias_hit[1], sp_hint, role_hint, False
        tok = m.group(0).strip("-_")
        if not tok:
            continue
        # Reject pure ACGT sequences
        if len(tok) >= 10 and re.fullmatch(r"[ACGTUacgtu]+", tok):
            continue
        up_tok = tok.upper()
        if up_tok in NON_MRNA_REFERENCE_TARGETS:
            return up_tok, tok, sp_hint, role_hint, False
        if up_tok in EXOGENOUS_TARGETS:
            return up_tok, tok, sp_hint, role_hint, False
        # v1.1 CRITICAL FIX: Check exact known HGNC/MGI gene token BEFORE stripping trailing F/R
        # (prevents official symbols ending in R/F like NGFR, EGFR, FGFR, CSF1R from being truncated!)
        if gene_db is not None and up_tok not in NON_GENE_STOPWORDS and gene_db.is_known_gene_token(tok):
            res = gene_db.resolve_gene(tok)
            return res.cleaned, tok, (res.species_hint or sp_hint), (res.role_hint or role_hint), False
        cleaned, tok_sp, tok_role = strip_reagent_affixes(tok)
        if not cleaned or cleaned.upper() in NON_GENE_STOPWORDS:
            continue
        if cleaned.upper() in NON_MRNA_REFERENCE_TARGETS or cleaned.upper() in EXOGENOUS_TARGETS:
            return cleaned.upper(), tok, (tok_sp or sp_hint), (tok_role or role_hint), False
        if gene_db is not None and gene_db.is_known_gene_token(cleaned):
            return cleaned, tok, (tok_sp or sp_hint), (tok_role or role_hint), False

    if alias_hit:
        return alias_hit[0], alias_hit[1], sp_hint, role_hint, False

    # If restricted to a tabular line with an explicit unrecognized row label (e.g. AF113014, MyLncRNA),
    # return that row label rather than falling back to a completely different gene on a previous row!
    if restricted_to_line and "\t" in same_line_raw:
        first_col = same_line_raw.split("\t", 1)[0].strip()
        if first_col and len(first_col) <= 30 and not re.fullmatch(r"[ACGTUacgtu\s\-]{15,}", first_col):
            cleaned_fc, fc_sp, fc_role = strip_reagent_affixes(first_col)
            if cleaned_fc and cleaned_fc.upper() not in NON_GENE_STOPWORDS:
                return cleaned_fc, first_col, (fc_sp or sp_hint), (fc_role or role_hint), False

    # Fallback without gene_db: pick closest uppercase/mixed gene-like token (e.g. GAPDH, Tp53, Actb)
    if gene_db is None:
        for m in reversed(candidates):
            tok = m.group(0).strip("-_")
            cleaned, tok_sp, tok_role = strip_reagent_affixes(tok)
            if cleaned and cleaned.upper() not in NON_GENE_STOPWORDS and re.match(r"^[A-Z][A-Za-z0-9\-]{1,14}$", cleaned):
                return cleaned, tok, (tok_sp or sp_hint), (tok_role or role_hint), False

    return None, None, sp_hint, role_hint, False


def _classify_table_headers(headers: List[str]) -> Dict[str, Any]:
    """Identify column roles from a table header row."""
    info: Dict[str, Any] = {
        "gene_cols": [],
        "forward_cols": [],
        "reverse_cols": [],
        "seq_cols": [],
        "direction_cols": [],
        "species_cols": [],
        "type_cols": [],
    }
    for i, h in enumerate(headers):
        hs = (h or "").strip()
        hl = hs.lower()
        if not hl:
            continue
        if re.search(r"\b(forward|fwd|sense|upstream)\b", hl) or re.match(r"^f(\s*primer|\s*seq|\s*\(5|$)", hl):
            info["forward_cols"].append(i)
        elif re.search(r"\b(reverse|rev|antisense|downstream)\b", hl) or re.match(r"^r(\s*primer|\s*seq|\s*\(5|$)", hl):
            info["reverse_cols"].append(i)
        elif re.search(r"\b(sequence|seq|oligo|primer\s*seq|nucleotide|5['’′])\b", hl):
            info["seq_cols"].append(i)
        elif re.search(r"\b(direction|strand|orientation|f/r)\b", hl):
            info["direction_cols"].append(i)
        elif re.search(r"\b(species|organism)\b", hl):
            info["species_cols"].append(i)
        elif re.search(r"\b(type|category|reagent|application|assay)\b", hl):
            info["type_cols"].append(i)
        elif re.search(r"\b(gene|target|name|symbol|primer|id|sirna|shrna|sgrna|probe|oligo)\b", hl):
            info["gene_cols"].append(i)
    return info


def _extract_from_table_rows(
    rows: List[List[str]],
    source_file: str,
    source_type: str,
    base_location: Dict[str, Any],
    doc_species: Optional[str],
    gene_db: Optional[GeneAliasDB],
    seq_counter: List[int],
    table_context: str = "",
) -> List[ExtractedSequence]:
    """Extract sequences and paired F/R metadata from a 2D table (PDF/DOCX/Excel/CSV)."""
    if not rows:
        return []

    # Find header row within first 5 non-empty rows
    header_row_idx = -1
    col_info: Dict[str, Any] = {}
    for r_idx, row in enumerate(rows[:6]):
        joined = " ".join(str(c or "") for c in row)
        if re.search(r"\b(gene|primer|sequence|forward|reverse|target|sirna|shrna|oligo|sense)\b", joined, re.I):
            # Make sure this row isn't itself a data row with DNA sequences
            if not any(extract_sequences_from_cell(str(c or "")) for c in row):
                header_row_idx = r_idx
                col_info = _classify_table_headers([str(c or "") for c in row])
                break

    results: List[ExtractedSequence] = []
    last_gene: Optional[str] = None
    last_gene_raw: Optional[str] = None
    last_species: Optional[str] = None
    last_is_nc: bool = False
    table_sp, _, _ = detect_species_in_text(table_context)

    for r_idx, row in enumerate(rows):
        if r_idx == header_row_idx:
            continue
        cells = [str(c or "").strip() for c in row]
        if not any(cells):
            continue

        row_text = " | ".join(c for c in cells if c)
        # Find which cells actually contain sequences
        seq_cells: List[Tuple[int, List[Tuple[str, str, bool, bool]]]] = []
        for c_idx, cell in enumerate(cells):
            found = extract_sequences_from_cell(cell)
            if found:
                seq_cells.append((c_idx, found))

        if not seq_cells:
            # Might be a sub-header row naming species or gene section (e.g. "Mouse primers:")
            sub_sp, _, _ = detect_species_in_text(row_text)
            if sub_sp and len(row_text) < 80:
                table_sp = sub_sp
            continue

        # Determine gene label from gene columns or leftmost non-sequence column
        gene_label = ""
        if col_info.get("gene_cols"):
            for gc in col_info["gene_cols"]:
                if gc < len(cells) and cells[gc] and not any(gc == sc for sc, _ in seq_cells):
                    gene_label = cells[gc]
                    break
        if not gene_label:
            for c_idx, cell in enumerate(cells):
                if cell and not any(c_idx == sc for sc, _ in seq_cells):
                    # Skip pure numeric row indices like "1", "2"
                    if not re.fullmatch(r"\d+\.?", cell):
                        gene_label = cell
                        break

        # Species from explicit species column or row text
        row_species: Optional[str] = None
        species_src = "none"
        if col_info.get("species_cols"):
            for sc in col_info["species_cols"]:
                if sc < len(cells) and cells[sc]:
                    row_species, _, _ = detect_species_in_text(cells[sc])
                    if row_species:
                        species_src = "label"
                        break

        # Direction/type columns
        dir_text = " ".join(cells[dc] for dc in col_info.get("direction_cols", []) if dc < len(cells))
        type_text = " ".join(cells[tc] for tc in col_info.get("type_cols", []) if tc < len(cells))

        claimed_gene, label_sp, label_role, is_nc = infer_gene_from_label(gene_label, gene_db)
        claimed_gene_raw = gene_label or None

        # Handle merged/blank gene cells in two-row F/R tables (row 1: GAPDH | F | seq; row 2: "" | R | seq)
        if not claimed_gene and last_gene and (dir_text or ROLE_FORWARD_RE.search(row_text) or ROLE_REVERSE_RE.search(row_text)):
            claimed_gene = last_gene
            claimed_gene_raw = last_gene_raw
            is_nc = last_is_nc
            if not label_sp:
                label_sp = last_species
        else:
            if claimed_gene:
                last_gene = claimed_gene
                last_gene_raw = claimed_gene_raw
                last_species = row_species or label_sp
                last_is_nc = is_nc

        # Also check type_text or row_text for NC
        if not is_nc and (NC_STRONG_RE.search(type_text) or NC_STRONG_RE.search(gene_label)):
            is_nc = True
            claimed_gene = "NC"

        # Determine final species priority: explicit column/label > row_text > table context > document context
        if row_species is None and label_sp:
            row_species = label_sp
            species_src = "label"
        if row_species is None:
            sp_r, _, _ = detect_species_in_text(row_text)
            if sp_r:
                row_species = sp_r
                species_src = "local_context"
        if row_species is None and table_sp:
            row_species = table_sp
            species_src = "local_context"
        if row_species is None and doc_species:
            row_species = doc_species
            species_src = "document_context"

        is_genomic = bool(
            GENOMIC_CONTEXT_RE.search(row_text + " " + table_context)
            or CLONING_SITE_PREFIX_RE.search(row_text)
        )

        # Build a pairing group key for F/R primers of the same target in the same table
        table_tag = base_location.get("sheet") or f"tbl{base_location.get('table_index', 0)}"
        pair_key = f"{os.path.basename(source_file)}::{table_tag}::{(claimed_gene or f'row{r_idx}').upper()}::{row_species or 'any'}"

        for c_idx, found_list in seq_cells:
            for seq_sub_idx, (raw_seq, dna, is_rna, was_rev) in enumerate(found_list):
                seq_counter[0] += 1
                seq_id = f"SEQ_{seq_counter[0]:04d}"

                # Determine role for this specific cell
                if is_nc:
                    role = "nc"
                elif c_idx in col_info.get("forward_cols", []):
                    role = "forward"
                elif c_idx in col_info.get("reverse_cols", []):
                    role = "reverse"
                else:
                    # Check cell internal prefix like "F: 5'-..." or "R: 5'-..." when F & R share one cell!
                    cell_text = cells[c_idx]
                    pos = cell_text.find(raw_seq)
                    local_pre = cell_text[max(0, pos - 25):pos] if pos >= 0 else ""
                    role_cell, cell_nc = detect_role(
                        f"{local_pre} {dir_text} {type_text} {gene_label}",
                        row_text,
                    )
                    if cell_nc:
                        role = "nc"
                        is_nc = True
                    elif role_cell != "unknown":
                        role = role_cell
                    elif label_role:
                        role = label_role
                    elif len(seq_cells) == 2 and not col_info.get("forward_cols") and not col_info.get("reverse_cols"):
                        # Two sequence columns without recognized header -> conventionally col 1 = Forward, col 2 = Reverse
                        role = "forward" if c_idx == seq_cells[0][0] else "reverse"
                    elif len(found_list) == 2:
                        role = "forward" if seq_sub_idx == 0 else "reverse"
                    else:
                        role = "unknown"

                loc = dict(base_location)
                loc["row"] = r_idx + 1
                loc["col"] = c_idx + 1
                if base_location.get("sheet"):
                    # Excel A1 coordinate
                    col_letter = _col_idx_to_letter(c_idx)
                    loc["cell"] = f"{col_letter}{r_idx + 1}"

                results.append(
                    ExtractedSequence(
                        seq_id=seq_id,
                        raw_sequence=raw_seq,
                        sequence_dna=dna,
                        length=len(dna),
                        is_rna=is_rna,
                        was_reversed_3to5=was_rev,
                        claimed_gene=claimed_gene,
                        claimed_gene_raw=claimed_gene_raw,
                        claimed_species=row_species,
                        species_source=species_src,
                        role=role,
                        is_negative_control=is_nc,
                        is_genomic_context=is_genomic,
                        pair_group=pair_key if role in ("forward", "reverse") else None,
                        source_file=source_file,
                        source_type=source_type,
                        location=loc,
                        context_snippet=row_text[:280],
                    )
                )

    return results


def _col_idx_to_letter(idx: int) -> str:
    res = ""
    n = idx + 1
    while n > 0:
        n, rem = divmod(n - 1, 26)
        res = chr(65 + rem) + res
    return res


def _extract_from_free_text(
    text: str,
    source_file: str,
    source_type: str,
    base_location: Dict[str, Any],
    doc_species: Optional[str],
    gene_db: Optional[GeneAliasDB],
    seq_counter: List[int],
    already_seen_seqs: Set[Tuple[str, Optional[str]]],
) -> List[ExtractedSequence]:
    """Extract nucleotide sequences from unstructured prose/paragraphs/PDF pages."""
    if not text:
        return []

    # Collapse line-wrapped nucleotide lines like "5'-GGAGCGAGATC\nCCTCCAAAAT-3'"
    # ONLY join newline when preceded and followed by pure ACGTU chunks
    norm_text = re.sub(r"([ACGTUacgtu]{4,})\s*\n\s*([ACGTUacgtu]{4,})", r"\1\2", text)

    results: List[ExtractedSequence] = []
    used_spans: List[Tuple[int, int]] = []

    matches: List[Tuple[int, int, str, Optional[str], Optional[str]]] = []
    for m in ANNOTATED_SEQ_RE.finditer(norm_text):
        matches.append((m.start(), m.end(), m.group(0), m.group("start_dir"), m.group("end_dir")))
        used_spans.append((m.start(), m.end()))

    for m in BARE_SEQ_RE.finditer(norm_text):
        s, e = m.span()
        if any(not (e <= us or s >= ue) for us, ue in used_spans):
            continue
        raw = m.group("seq").strip()
        chunks = re.split(r"[\s\-]+", raw)
        if len(chunks) > 1 and any(len(c) < 3 for c in chunks):
            continue
        matches.append((s, e, raw, None, None))
        used_spans.append((s, e))

    matches.sort(key=lambda x: x[0])

    # Track last inferred gene on the same/previous line for F/R pairing in prose
    last_gene: Optional[str] = None
    last_gene_pos: int = -1000
    last_species: Optional[str] = None

    for s, e, raw_match, start_dir, end_dir in matches:
        # Strip 5'/3' annotations when validating
        inner = raw_match
        if start_dir or end_dir:
            m_inner = ANNOTATED_SEQ_RE.match(raw_match)
            if m_inner:
                inner = m_inner.group("seq")
        res = clean_and_validate_seq(inner, start_dir, end_dir)
        if not res:
            continue
        dna, is_rna, was_rev = res

        pre = norm_text[max(0, s - 220):s]
        post = norm_text[e:min(len(norm_text), e + 160)]
        snippet = norm_text[max(0, s - 100):min(len(norm_text), e + 80)].replace("\n", " ").strip()

        gene, gene_raw, local_sp, role, is_nc = infer_gene_from_prose(pre, post, gene_db)

        # If reverse primer follows right after forward primer (within 180 chars) without repeating gene name
        if gene is None and role == "reverse" and last_gene and (s - last_gene_pos) <= 220:
            gene = last_gene
            gene_raw = last_gene
            if local_sp is None:
                local_sp = last_species

        # Avoid duplicating sequences already extracted cleanly from tables on the same page/file
        dedup_key = (dna, (gene or "").upper() or None)
        if (dna, (gene or "").upper() or None) in already_seen_seqs or any(
            k[0] == dna for k in already_seen_seqs
        ):
            continue

        if gene and not is_nc:
            last_gene = gene
            last_gene_pos = e
            last_species = local_sp

        # Species resolution
        if local_sp:
            sp = local_sp
            sp_src = "local_context"
        elif doc_species:
            sp = doc_species
            sp_src = "document_context"
        else:
            sp = None
            sp_src = "none"

        is_genomic = bool(
            GENOMIC_CONTEXT_RE.search(pre[-180:] + " " + post[:80])
            or CLONING_SITE_PREFIX_RE.search(pre[-30:] + raw_match + post[:20])
        )
        seq_counter[0] += 1
        seq_id = f"SEQ_{seq_counter[0]:04d}"

        pair_key = None
        if role in ("forward", "reverse") and gene:
            pair_key = f"{os.path.basename(source_file)}::prose::{gene.upper()}::{sp or 'any'}"

        loc = dict(base_location)
        loc["char_offset"] = s

        results.append(
            ExtractedSequence(
                seq_id=seq_id,
                raw_sequence=raw_match.strip(),
                sequence_dna=dna,
                length=len(dna),
                is_rna=is_rna,
                was_reversed_3to5=was_rev,
                claimed_gene=gene,
                claimed_gene_raw=gene_raw,
                claimed_species=sp,
                species_source=sp_src,
                role=role or "unknown",
                is_negative_control=is_nc,
                is_genomic_context=is_genomic,
                pair_group=pair_key,
                source_file=source_file,
                source_type=source_type,
                location=loc,
                context_snippet=snippet[:280],
            )
        )
        already_seen_seqs.add(dedup_key)

    return results


def extract_from_pdf(
    pdf_path: str,
    gene_db: Optional[GeneAliasDB] = None,
    seq_counter: Optional[List[int]] = None,
) -> Tuple[List[ExtractedSequence], str]:
    """Extract sequences and full text from a PDF using PyMuPDF."""
    import fitz  # PyMuPDF

    if seq_counter is None:
        seq_counter = [0]

    doc = fitz.open(pdf_path)
    page_texts: List[str] = []
    for page in doc:
        page_texts.append(page.get_text("text") or "")
    full_text = "\n\n".join(page_texts)
    doc_species, _, _ = detect_species_in_text(full_text)

    extracted: List[ExtractedSequence] = []
    seen_seqs: Set[Tuple[str, Optional[str]]] = set()

    for page_idx, page in enumerate(doc):
        pnum = page_idx + 1
        ptext = page_texts[page_idx]
        # 1. Structured tables via PyMuPDF find_tables()
        try:
            tabs = page.find_tables()
            for t_idx, tab in enumerate(tabs.tables):
                rows = tab.extract() or []
                clean_rows = [[str(c or "").replace("\n", " ").strip() for c in r] for r in rows]
                tab_seqs = _extract_from_table_rows(
                    clean_rows,
                    source_file=pdf_path,
                    source_type="pdf_table",
                    base_location={"file": os.path.basename(pdf_path), "page": pnum, "table_index": t_idx + 1},
                    doc_species=doc_species,
                    gene_db=gene_db,
                    seq_counter=seq_counter,
                    table_context=ptext[:1200],
                )
                for s in tab_seqs:
                    extracted.append(s)
                    seen_seqs.add((s.sequence_dna, (s.claimed_gene or "").upper() or None))
        except Exception:
            pass

        # 2. Free text on page (catches non-bordered tables and inline Methods primers)
        text_seqs = _extract_from_free_text(
            ptext,
            source_file=pdf_path,
            source_type="pdf_text",
            base_location={"file": os.path.basename(pdf_path), "page": pnum},
            doc_species=doc_species,
            gene_db=gene_db,
            seq_counter=seq_counter,
            already_seen_seqs=seen_seqs,
        )
        extracted.extend(text_seqs)

    doc.close()
    return extracted, full_text


def extract_from_docx(
    docx_path: str,
    gene_db: Optional[GeneAliasDB] = None,
    seq_counter: Optional[List[int]] = None,
) -> Tuple[List[ExtractedSequence], str]:
    """Extract sequences and full text from a Word (.docx) document."""
    import docx

    if seq_counter is None:
        seq_counter = [0]

    d = docx.Document(docx_path)
    para_texts = [p.text for p in d.paragraphs if p.text and p.text.strip()]
    table_text_chunks: List[str] = []
    for t in d.tables:
        for row in t.rows:
            table_text_chunks.append(" | ".join(c.text.strip() for c in row.cells))
    full_text = "\n".join(para_texts + table_text_chunks)
    doc_species, _, _ = detect_species_in_text(full_text)

    extracted: List[ExtractedSequence] = []
    seen_seqs: Set[Tuple[str, Optional[str]]] = set()

    for t_idx, t in enumerate(d.tables):
        rows = [[c.text.replace("\n", " ").strip() for c in row.cells] for row in t.rows]
        tab_seqs = _extract_from_table_rows(
            rows,
            source_file=docx_path,
            source_type="docx_table",
            base_location={"file": os.path.basename(docx_path), "table_index": t_idx + 1},
            doc_species=doc_species,
            gene_db=gene_db,
            seq_counter=seq_counter,
            table_context=full_text[:1200],
        )
        for s in tab_seqs:
            extracted.append(s)
            seen_seqs.add((s.sequence_dna, (s.claimed_gene or "").upper() or None))

    para_joined = "\n".join(para_texts)
    text_seqs = _extract_from_free_text(
        para_joined,
        source_file=docx_path,
        source_type="docx_text",
        base_location={"file": os.path.basename(docx_path)},
        doc_species=doc_species,
        gene_db=gene_db,
        seq_counter=seq_counter,
        already_seen_seqs=seen_seqs,
    )
    extracted.extend(text_seqs)
    return extracted, full_text


def extract_from_excel(
    xlsx_path: str,
    gene_db: Optional[GeneAliasDB] = None,
    seq_counter: Optional[List[int]] = None,
) -> Tuple[List[ExtractedSequence], str]:
    """Extract sequences and text from an Excel (.xlsx/.xlsm) supplementary table."""
    import openpyxl

    if seq_counter is None:
        seq_counter = [0]

    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    all_text_parts: List[str] = []
    sheet_rows_map: List[Tuple[str, List[List[str]]]] = []
    for name in wb.sheetnames:
        ws = wb[name]
        rows: List[List[str]] = []
        for row in ws.iter_rows(values_only=True):
            str_row = [str(c).strip() if c is not None else "" for c in row]
            if any(str_row):
                rows.append(str_row)
                all_text_parts.append(" ".join(c for c in str_row if c))
        sheet_rows_map.append((name, rows))
    wb.close()

    full_text = "\n".join(all_text_parts)
    doc_species, _, _ = detect_species_in_text(full_text)

    extracted: List[ExtractedSequence] = []
    for s_idx, (name, rows) in enumerate(sheet_rows_map):
        tab_seqs = _extract_from_table_rows(
            rows,
            source_file=xlsx_path,
            source_type="excel",
            base_location={"file": os.path.basename(xlsx_path), "sheet": name, "table_index": s_idx + 1},
            doc_species=doc_species,
            gene_db=gene_db,
            seq_counter=seq_counter,
            table_context=f"{name} " + " ".join(" ".join(r) for r in rows[:4]),
        )
        extracted.extend(tab_seqs)

    return extracted, full_text


def extract_from_csv_tsv(
    path: str,
    gene_db: Optional[GeneAliasDB] = None,
    seq_counter: Optional[List[int]] = None,
) -> Tuple[List[ExtractedSequence], str]:
    if seq_counter is None:
        seq_counter = [0]
    delim = "\t" if path.lower().endswith(".tsv") else ","
    rows: List[List[str]] = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        reader = csv.reader(f, delimiter=delim)
        for r in reader:
            if any(c.strip() for c in r):
                rows.append([c.strip() for c in r])
    full_text = "\n".join(" ".join(r) for r in rows)
    doc_species, _, _ = detect_species_in_text(full_text)
    seqs = _extract_from_table_rows(
        rows,
        source_file=path,
        source_type="csv",
        base_location={"file": os.path.basename(path), "table_index": 1},
        doc_species=doc_species,
        gene_db=gene_db,
        seq_counter=seq_counter,
        table_context=full_text[:1000],
    )
    return seqs, full_text


def extract_from_text_file(
    path: str,
    gene_db: Optional[GeneAliasDB] = None,
    seq_counter: Optional[List[int]] = None,
) -> Tuple[List[ExtractedSequence], str]:
    if seq_counter is None:
        seq_counter = [0]
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        full_text = f.read()
    doc_species, _, _ = detect_species_in_text(full_text)
    seqs = _extract_from_free_text(
        full_text,
        source_file=path,
        source_type="text",
        base_location={"file": os.path.basename(path)},
        doc_species=doc_species,
        gene_db=gene_db,
        seq_counter=seq_counter,
        already_seen_seqs=set(),
    )
    return seqs, full_text


def extract_from_inputs(
    paths: Sequence[str],
    gene_db: Optional[GeneAliasDB] = None,
) -> Tuple[List[ExtractedSequence], Dict[str, str], Optional[str]]:
    """Extract all nucleotide sequences and text from one or more files or directories.

    Returns (sequences, file_texts_map, dominant_document_species).
    """
    expanded_files: List[str] = []
    supported = {".pdf", ".docx", ".xlsx", ".xlsm", ".csv", ".tsv", ".txt", ".md"}
    for p in paths:
        if os.path.isdir(p):
            for root, _, files in os.walk(p):
                for fn in sorted(files):
                    ext = os.path.splitext(fn)[1].lower()
                    if ext in supported:
                        expanded_files.append(os.path.join(root, fn))
        elif os.path.isfile(p):
            expanded_files.append(p)
        else:
            raise FileNotFoundError(f"Input path not found: {p}")

    all_seqs: List[ExtractedSequence] = []
    file_texts: Dict[str, str] = {}
    seq_counter = [0]

    for fp in expanded_files:
        ext = os.path.splitext(fp)[1].lower()
        if ext == ".pdf":
            seqs, txt = extract_from_pdf(fp, gene_db=gene_db, seq_counter=seq_counter)
        elif ext == ".docx":
            seqs, txt = extract_from_docx(fp, gene_db=gene_db, seq_counter=seq_counter)
        elif ext in (".xlsx", ".xlsm"):
            seqs, txt = extract_from_excel(fp, gene_db=gene_db, seq_counter=seq_counter)
        elif ext in (".csv", ".tsv"):
            seqs, txt = extract_from_csv_tsv(fp, gene_db=gene_db, seq_counter=seq_counter)
        else:
            seqs, txt = extract_from_text_file(fp, gene_db=gene_db, seq_counter=seq_counter)
        all_seqs.extend(seqs)
        file_texts[fp] = txt

    # Infer corpus-level species across all paper files (e.g. PDF methods informs Excel supp table!)
    combined_text = "\n".join(file_texts.values())
    corpus_species, _, _ = detect_species_in_text(combined_text)
    if corpus_species:
        for s in all_seqs:
            if s.claimed_species is None:
                s.claimed_species = corpus_species
                s.species_source = "document_context"

    return all_seqs, file_texts, corpus_species


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract 15-70 nt DNA/RNA sequences from PDF/DOCX/XLSX/TXT.")
    parser.add_argument("inputs", nargs="+", help="Input file(s) or directory.")
    parser.add_argument("--gene-db", default=None, help="Optional path to gene_aliases.sqlite.")
    parser.add_argument("--out", default=None, help="Output JSON path (stdout if omitted).")
    args = parser.parse_args()

    gene_db = GeneAliasDB(args.gene_db) if args.gene_db and os.path.isfile(args.gene_db) else None
    try:
        seqs, file_texts, corpus_species = extract_from_inputs(args.inputs, gene_db=gene_db)
        payload = {
            "files_scanned": list(file_texts.keys()),
            "corpus_species": corpus_species,
            "total_sequences": len(seqs),
            "sequences": [asdict(s) for s in seqs],
        }
        out_str = json.dumps(payload, indent=2, ensure_ascii=False)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(out_str)
            print(f"[extract_sequences] Extracted {len(seqs)} sequences -> {args.out}")
        else:
            print(out_str)
    finally:
        if gene_db is not None:
            gene_db.close()


if __name__ == "__main__":
    main()

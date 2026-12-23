#!/usr/bin/env python3
"""Local Seek & Blastn Verification Engine + In-Silico PCR + Cross-Paper Fingerprint DB.

Executes R1's /biotools/blast/bin/blastn (-task blastn-short) against local
human_transcripts (GRCh38) and mouse_transcripts (GRCm39) BLAST databases,
resolves hit transcripts through HGNC/MGI official nomenclature & aliases,
performs in-silico PCR amplicon pairing checks, tracks cross-paper sequence
reuse in SQLite, and classifies anomalies into L1 / L2 evidence tiers.
"""

from __future__ import annotations

import argparse
import os
import re
import sqlite3
import subprocess
import tempfile
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from extract_sequences import EXOGENOUS_TARGETS, NON_MRNA_REFERENCE_TARGETS, ExtractedSequence
from gene_alias_db import GeneAliasDB

DEFAULT_BLASTN = "/biotools/blast/bin/blastn"
DEFAULT_DB_DIR = "/home/auditor/data4/paper_audit/blast_db"

BLAST_OUTFMT = (
    "6 qseqid sseqid pident length mismatch gapopen qstart qend "
    "sstart send evalue bitscore qlen slen sstrand stitle"
)

TITLE_KV_RE = re.compile(r"(\w+)=([^\s]+)")
COMPLEMENT_TABLE = str.maketrans("ACGTacgt", "TGCAtgca")


def reverse_complement(seq: str) -> str:
    return seq.translate(COMPLEMENT_TABLE)[::-1]


@dataclass
class BlastHit:
    qseqid: str
    sseqid: str
    species: str           # "human" | "mouse"
    pident: float
    length: int
    mismatch: int
    gapopen: int
    qstart: int
    qend: int
    sstart: int
    send: int
    evalue: float
    bitscore: float
    qlen: int
    slen: int
    sstrand: str           # "plus" | "minus"
    gene_symbol: str
    ensg_id: str
    biotype: str
    tx_name: str
    qcov: float
    unaligned_5p: int
    unaligned_3p: int
    effective_mismatches: int
    hit_quality: str       # "perfect" | "near_perfect" | "overhang_match" | "stem_match" | "partial"


@dataclass
class SequenceVerification:
    seq_id: str
    sequence_dna: str
    length: int
    claimed_gene: Optional[str]
    claimed_gene_raw: Optional[str]
    claimed_species: Optional[str]
    role: str
    is_negative_control: bool
    is_genomic_context: bool
    pair_group: Optional[str]
    verdict: str               # VALID | VALID_NC | WRONG_GENE | SPECIES_MISMATCH | NC_TARGETS_REAL_GENE | NO_MATCH_NONSENSE | UNVERIFIED_GENOMIC | SKIPPED_EXOGENOUS | UNCLAIMED_VERIFIED
    tier: Optional[str]        # None | "L1" | "L2"
    category: Optional[str]    # finding_schema category
    confidence: float
    matched_claimed_gene: bool
    match_reason: str
    top_human_genes: List[str] = field(default_factory=list)
    top_mouse_genes: List[str] = field(default_factory=list)
    best_human_hit: Optional[Dict[str, Any]] = None
    best_mouse_hit: Optional[Dict[str, Any]] = None
    cross_paper_matches: List[Dict[str, Any]] = field(default_factory=list)
    summary_zh: str = ""
    location: Dict[str, Any] = field(default_factory=dict)
    source_file: str = ""
    context_snippet: str = ""


@dataclass
class PrimerPairVerification:
    pair_group: str
    claimed_gene: Optional[str]
    claimed_species: Optional[str]
    forward_seq_id: str
    reverse_seq_id: str
    forward_seq: str
    reverse_seq: str
    verdict: str               # VALID_AMPLICON | SWAPPED_FR_LABELS | SAME_STRAND_PAIR | INVALID_AMPLICON | NON_AMPLIFYING_PAIR | SKIPPED
    tier: Optional[str]
    category: Optional[str]
    confidence: float
    species_checked: Optional[str]
    amplicon_lengths: List[int] = field(default_factory=list)
    min_amplicon_bp: Optional[int] = None
    max_amplicon_bp: Optional[int] = None
    matched_transcripts: List[Dict[str, Any]] = field(default_factory=list)
    summary_zh: str = ""


def _parse_stitle(sseqid: str, stitle: str) -> Tuple[str, str, str, str]:
    """Extract (gene_symbol, ensg_id, biotype, tx_name) from normalized BLAST stitle."""
    kv = dict(TITLE_KV_RE.findall(stitle or ""))
    if "gene" in kv:
        return (
            kv.get("gene", ""),
            kv.get("ensg", ""),
            kv.get("biotype", "unknown"),
            kv.get("tx", sseqid),
        )
    # Fallback for raw GENCODE pipe-delimited headers
    if "|" in stitle:
        parts = stitle.split("|")
        if len(parts) >= 8:
            return parts[5], parts[1], parts[7], parts[4]
    # Fallback for Ensembl cdna headers ("gene_symbol:ACTB")
    m_gs = re.search(r"gene_symbol:([^\s]+)", stitle or "")
    m_ge = re.search(r"gene:([^\s]+)", stitle or "")
    m_bt = re.search(r"transcript_biotype:([^\s]+)", stitle or "")
    return (
        m_gs.group(1) if m_gs else sseqid,
        m_ge.group(1) if m_ge else "",
        m_bt.group(1) if m_bt else "unknown",
        sseqid,
    )


def _classify_hit_quality(
    qlen: int,
    length: int,
    mismatch: int,
    gapopen: int,
    qstart: int,
    qend: int,
    seq_dna: str,
    role: str,
) -> Tuple[int, str]:
    """Compute effective_mismatches and hit_quality label."""
    u5 = qstart - 1
    u3 = qlen - qend
    eff_mm = mismatch + gapopen + u5 + u3
    qcov = length / max(qlen, 1)

    if eff_mm == 0:
        return 0, "perfect"

    # siRNA 2-nt 3' dTdT / TT overhang (e.g. 21-mer ending in TT with 19/19 exact core match)
    if (
        u5 == 0
        and u3 == 2
        and mismatch == 0
        and gapopen == 0
        and length >= 19
        and seq_dna.endswith("TT")
    ):
        return 0, "perfect"

    # Near-perfect full-length hit
    if eff_mm <= 2 and qcov >= 0.85 and u3 <= 1:
        return eff_mm, "near_perfect"

    # 5' restriction-site / cloning overhang on longer cloning primers (qlen >= 24 nt, 3' end aligns perfectly >=18 nt)
    if qlen >= 24 and u5 <= 12 and u3 == 0 and mismatch == 0 and gapopen == 0 and length >= 18:
        return eff_mm, "overhang_match"

    # Longer oligos (shRNA hairpins, probes): 19+ nt exact stem match
    if (qlen >= 30 or role == "shrna") and length >= 19 and mismatch == 0 and gapopen == 0:
        return eff_mm, "stem_match"

    # Relaxed near-perfect for 3' TT overhang with 1 internal mismatch
    if (
        u5 == 0
        and u3 == 2
        and mismatch == 1
        and gapopen == 0
        and length >= 19
        and seq_dna.endswith("TT")
    ):
        return 1, "near_perfect"

    return eff_mm, "partial"


def run_batch_blastn(
    sequences: Sequence[ExtractedSequence],
    db_path: str,
    species: str,
    blastn_bin: str = DEFAULT_BLASTN,
    threads: int = 16,
    max_target_seqs: int = 500,
) -> Tuple[Dict[str, List[BlastHit]], float]:
    """Run batched blastn-short against a single local BLAST nucleotide database.

    Returns (hits_by_qseqid, elapsed_seconds).
    """
    hits_by_q: Dict[str, List[BlastHit]] = {s.seq_id: [] for s in sequences}
    if not sequences:
        return hits_by_q, 0.0

    # Deduplicate identical DNA strings before running BLAST, then fan results back out
    unique_dna: Dict[str, str] = {}
    dna_to_seqobjs: Dict[str, List[ExtractedSequence]] = {}
    for s in sequences:
        if s.sequence_dna not in unique_dna:
            unique_dna[s.sequence_dna] = f"U{len(unique_dna) + 1:05d}"
            dna_to_seqobjs[s.sequence_dna] = []
        dna_to_seqobjs[s.sequence_dna].append(s)

    uid_to_dna = {uid: dna for dna, uid in unique_dna.items()}

    t0 = time.perf_counter()
    with tempfile.NamedTemporaryFile("w", suffix=".fa", delete=False, encoding="utf-8") as fq:
        query_fa = fq.name
        for dna, uid in unique_dna.items():
            fq.write(f">{uid}\n{dna}\n")

    try:
        cmd = [
            blastn_bin,
            "-task", "blastn-short",
            "-word_size", "7",
            "-evalue", "1000",
            "-dust", "no",
            "-soft_masking", "false",
            "-max_target_seqs", str(max_target_seqs),
            "-num_threads", str(threads),
            "-db", db_path,
            "-query", query_fa,
            "-outfmt", BLAST_OUTFMT,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
        elapsed = time.perf_counter() - t0

        for line in proc.stdout.splitlines():
            if not line.strip():
                continue
            parts = line.split("\t")
            if len(parts) < 16:
                continue
            uid = parts[0]
            dna = uid_to_dna.get(uid)
            if not dna:
                continue
            sseqid = parts[1]
            pident = float(parts[2])
            length = int(parts[3])
            mismatch = int(parts[4])
            gapopen = int(parts[5])
            qstart = int(parts[6])
            qend = int(parts[7])
            sstart = int(parts[8])
            send = int(parts[9])
            evalue = float(parts[10])
            bitscore = float(parts[11])
            qlen = int(parts[12])
            slen = int(parts[13])
            sstrand = parts[14]
            stitle = parts[15]

            gene_sym, ensg, biotype, tx_name = _parse_stitle(sseqid, stitle)
            qcov = length / max(qlen, 1)
            u5 = qstart - 1
            u3 = qlen - qend

            for sobj in dna_to_seqobjs[dna]:
                eff_mm, qual = _classify_hit_quality(
                    qlen, length, mismatch, gapopen, qstart, qend, dna, sobj.role
                )
                hit = BlastHit(
                    qseqid=sobj.seq_id,
                    sseqid=sseqid,
                    species=species,
                    pident=pident,
                    length=length,
                    mismatch=mismatch,
                    gapopen=gapopen,
                    qstart=qstart,
                    qend=qend,
                    sstart=sstart,
                    send=send,
                    evalue=evalue,
                    bitscore=bitscore,
                    qlen=qlen,
                    slen=slen,
                    sstrand=sstrand,
                    gene_symbol=gene_sym,
                    ensg_id=ensg,
                    biotype=biotype,
                    tx_name=tx_name,
                    qcov=round(qcov, 4),
                    unaligned_5p=u5,
                    unaligned_3p=u3,
                    effective_mismatches=eff_mm,
                    hit_quality=qual,
                )
                hits_by_q[sobj.seq_id].append(hit)
    finally:
        if os.path.exists(query_fa):
            os.remove(query_fa)

    # Sort each query's hits: best quality first, fewest effective mismatches, protein_coding preferred, highest bitscore
    qual_rank = {"perfect": 0, "near_perfect": 1, "overhang_match": 2, "stem_match": 3, "partial": 4}
    for qid in hits_by_q:
        hits_by_q[qid].sort(
            key=lambda h: (
                qual_rank.get(h.hit_quality, 5),
                h.effective_mismatches,
                0 if h.biotype.startswith("protein_coding") else (1 if "lncRNA" in h.biotype else 2),
                -h.bitscore,
            )
        )

    return hits_by_q, elapsed


def _strong_hits(hits: List[BlastHit]) -> List[BlastHit]:
    return [h for h in hits if h.hit_quality in ("perfect", "near_perfect", "overhang_match", "stem_match")]


def _very_strong_hits(hits: List[BlastHit]) -> List[BlastHit]:
    """High-specificity hits used when asserting WRONG_GENE or SPECIES_MISMATCH or NC_TARGETS_REAL_GENE."""
    out = []
    for h in hits:
        if h.hit_quality == "perfect":
            out.append(h)
        elif h.hit_quality == "near_perfect" and h.effective_mismatches <= 1 and h.qcov >= 0.90:
            out.append(h)
        elif h.hit_quality in ("overhang_match", "stem_match") and h.length >= 19 and h.mismatch == 0:
            out.append(h)
    return out


def _unique_genes(hits: List[BlastHit], limit: int = 8) -> List[str]:
    seen: Set[str] = set()
    out: List[str] = []
    for h in hits:
        g = h.gene_symbol
        if g and g not in seen:
            seen.add(g)
            out.append(g)
            if len(out) >= limit:
                break
    return out


def _preferred_real_genes(hits: List[BlastHit]) -> List[BlastHit]:
    """Prioritize protein_coding and lncRNA hits over pseudogenes when naming the actual target gene."""
    primary = [
        h for h in hits
        if h.biotype.startswith("protein_coding") or h.biotype in ("lncRNA", "processed_transcript")
    ]
    return primary if primary else hits


def _hit_to_summary_dict(h: Optional[BlastHit]) -> Optional[Dict[str, Any]]:
    if h is None:
        return None
    return {
        "species": h.species,
        "transcript_id": h.sseqid,
        "gene_symbol": h.gene_symbol,
        "ensg_id": h.ensg_id,
        "biotype": h.biotype,
        "pident": h.pident,
        "align_len": h.length,
        "qlen": h.qlen,
        "qcov": h.qcov,
        "mismatch": h.mismatch,
        "gapopen": h.gapopen,
        "effective_mismatches": h.effective_mismatches,
        "sstrand": h.sstrand,
        "sstart": h.sstart,
        "send": h.send,
        "evalue": h.evalue,
        "bitscore": h.bitscore,
        "hit_quality": h.hit_quality,
    }


class PrimerFingerprintDB:
    """SQLite database indexing all scanned primer/oligo sequences across papers (L2 tracking)."""

    def __init__(self, sqlite_path: str):
        self.sqlite_path = sqlite_path
        os.makedirs(os.path.dirname(os.path.abspath(sqlite_path)), exist_ok=True)
        self._conn = sqlite3.connect(sqlite_path)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS fingerprints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                seq_dna TEXT NOT NULL,
                revcomp_dna TEXT NOT NULL,
                paper_id TEXT NOT NULL,
                doi TEXT,
                claimed_gene TEXT,
                claimed_species TEXT,
                role TEXT,
                verdict TEXT,
                is_anomalous INTEGER NOT NULL DEFAULT 0,
                source_file TEXT,
                scanned_at TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_fp_seq ON fingerprints(seq_dna);
            CREATE INDEX IF NOT EXISTS idx_fp_rc ON fingerprints(revcomp_dna);
            CREATE INDEX IF NOT EXISTS idx_fp_paper ON fingerprints(paper_id);
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def find_cross_paper_matches(self, seq_dna: str, current_paper_id: str) -> List[Dict[str, Any]]:
        rc = reverse_complement(seq_dna)
        rows = self._conn.execute(
            """
            SELECT DISTINCT paper_id, doi, claimed_gene, claimed_species, role, verdict, is_anomalous, scanned_at,
                   CASE WHEN seq_dna = ? THEN 'exact' ELSE 'reverse_complement' END AS match_type
            FROM fingerprints
            WHERE (seq_dna = ? OR seq_dna = ?)
              AND paper_id != ?
            ORDER BY scanned_at DESC
            LIMIT 25
            """,
            (seq_dna, seq_dna, rc, current_paper_id),
        ).fetchall()
        return [dict(r) for r in rows]

    def register_batch(self, paper_id: str, doi: Optional[str], verifications: Sequence[SequenceVerification]) -> None:
        now = datetime.now(timezone.utc).isoformat()
        # Replace previous scan entries for this same paper_id so re-audits stay idempotent
        self._conn.execute("DELETE FROM fingerprints WHERE paper_id = ?", (paper_id,))
        rows = []
        for v in verifications:
            is_anom = 1 if v.tier == "L1" else 0
            rows.append(
                (
                    v.sequence_dna,
                    reverse_complement(v.sequence_dna),
                    paper_id,
                    doi,
                    v.claimed_gene,
                    v.claimed_species,
                    v.role,
                    v.verdict,
                    is_anom,
                    os.path.basename(v.source_file) if v.source_file else "",
                    now,
                )
            )
        self._conn.executemany(
            """
            INSERT INTO fingerprints (
                seq_dna, revcomp_dna, paper_id, doi, claimed_gene, claimed_species,
                role, verdict, is_anomalous, source_file, scanned_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )
        self._conn.commit()


def verify_sequences(
    sequences: Sequence[ExtractedSequence],
    gene_db: GeneAliasDB,
    db_dir: str = DEFAULT_DB_DIR,
    blastn_bin: str = DEFAULT_BLASTN,
    threads: int = 16,
    paper_id: str = "UNKNOWN_PAPER",
    doi: Optional[str] = None,
    fingerprint_db_path: Optional[str] = None,
    register_fingerprints: bool = True,
) -> Tuple[List[SequenceVerification], List[PrimerPairVerification], Dict[str, Any]]:
    """Run full Seek & Blastn verification + in-silico PCR + cross-paper tracking."""
    human_db = os.path.join(db_dir, "human_transcripts")
    mouse_db = os.path.join(db_dir, "mouse_transcripts")

    human_hits_map, t_human = run_batch_blastn(
        sequences, human_db, species="human", blastn_bin=blastn_bin, threads=threads
    )
    mouse_hits_map, t_mouse = run_batch_blastn(
        sequences, mouse_db, species="mouse", blastn_bin=blastn_bin, threads=threads
    )

    fp_db: Optional[PrimerFingerprintDB] = None
    if fingerprint_db_path:
        fp_db = PrimerFingerprintDB(fingerprint_db_path)

    verifications: List[SequenceVerification] = []
    ver_by_id: Dict[str, SequenceVerification] = {}

    try:
        for s in sequences:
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
            tier: Optional[str] = None
            category: Optional[str] = None
            confidence = 0.0
            matched_claimed = False
            match_reason = "no_claimed_gene"
            summary_zh = ""

            # --- BRANCH 1: Negative Control / Scrambled / Non-Targeting Control ---
            if s.is_negative_control or s.role == "nc":
                # Check if NC actually perfectly/near-perfectly targets a real human or mouse transcript
                nc_targets_h = [
                    h for h in h_vstrong
                    if h.length >= 18 and h.effective_mismatches <= 1
                ]
                nc_targets_m = [
                    h for h in m_vstrong
                    if h.length >= 18 and h.effective_mismatches <= 1
                ]
                # Prefer claimed species if set, otherwise check both
                nc_hits = []
                if s.claimed_species == "mouse":
                    nc_hits = _preferred_real_genes(nc_targets_m) or _preferred_real_genes(nc_targets_h)
                else:
                    nc_hits = _preferred_real_genes(nc_targets_h) or _preferred_real_genes(nc_targets_m)

                if nc_hits:
                    top = nc_hits[0]
                    target_genes = _unique_genes(nc_hits, limit=5)
                    verdict = "NC_TARGETS_REAL_GENE"
                    tier = "L1"
                    category = "primer_nc_targets_real_gene"
                    confidence = 0.99 if top.effective_mismatches == 0 else 0.95
                    match_reason = f"nc_hits_{top.species}:{top.gene_symbol}"
                    sp_zh = "人源" if top.species == "human" else "鼠源"
                    summary_zh = (
                        f"声称为阴性对照/非靶向对照（{s.claimed_gene_raw or 'NC'}）的序列 "
                        f"`{s.sequence_dna}`（{s.length} nt），经本地 BLAST 比对发现其"
                        f"与{sp_zh}真实基因 {', '.join(target_genes)}（转录本 {top.sseqid}）存在高度精确匹配"
                        f"（一致性 {top.pident:.1f}%，比对长度 {top.length}/{top.qlen} nt，等效错配 {top.effective_mismatches}），"
                        f"不符合非靶向阴性对照序列的分子特性。"
                    )
                else:
                    verdict = "VALID_NC"
                    tier = None
                    confidence = 0.95
                    match_reason = "no_real_transcript_target"
                    summary_zh = f"阴性对照序列 `{s.sequence_dna}` 未在人/鼠转录组中发现精确靶点，符合非靶向对照特征。"

            # --- BRANCH 2: Exogenous / Viral / Reporter or Non-mRNA (snRNA U6 / rRNA / ITS) Reference Target ---
            elif s.claimed_gene and (
                s.claimed_gene.upper() in EXOGENOUS_TARGETS
                or s.claimed_gene.upper() in NON_MRNA_REFERENCE_TARGETS
            ):
                verdict = "SKIPPED_EXOGENOUS"
                tier = None
                confidence = 0.90
                match_reason = "exogenous_or_non_mrna_ref_target"
                summary_zh = f"声明靶标 `{s.claimed_gene}` 为外源/报告/病毒或非 mRNA（snRNA/rRNA/ITS）参考基因，跳过成熟 mRNA 转录组强制比对。"

            # --- BRANCH 3: Claimed Human/Mouse Target Gene ---
            elif s.claimed_gene:
                claimed_res = gene_db.resolve_gene(s.claimed_gene_raw or s.claimed_gene)
                fusion_parts: List[str] = []
                if "::" in s.claimed_gene:
                    for fp_part in s.claimed_gene.split("::"):
                        fp_clean = fp_part.strip()
                        if fp_clean:
                            fusion_parts.append(fp_clean)
                            if fp_clean.upper() == "EWS":
                                fusion_parts.append("EWSR1")

                def _matches_in(hit_list: List[BlastHit]) -> Tuple[List[BlastHit], str]:
                    matched_list: List[BlastHit] = []
                    reason = ""
                    if fusion_parts:
                        candidates_to_check = fusion_parts
                    else:
                        candidates_to_check = [c for c in (s.claimed_gene, s.claimed_gene_raw) if c]
                    for h in hit_list:
                        for cg in candidates_to_check:
                            ok, r = gene_db.is_same_gene(cg, h.gene_symbol, h.ensg_id, h.species)
                            if ok:
                                matched_list.append(h)
                                if not reason:
                                    reason = r
                                break
                    return matched_list, reason

                h_claimed_strong, h_reason = _matches_in(h_strong)
                m_claimed_strong, m_reason = _matches_in(m_strong)

                # Relaxed check (<=3 eff mismatches) to avoid false species mismatch on mildly polymorphic regions
                h_relaxed = [h for h in h_all if h.effective_mismatches <= 3 and h.qcov >= 0.80]
                m_relaxed = [h for h in m_all if h.effective_mismatches <= 3 and h.qcov >= 0.80]
                h_claimed_relaxed, _ = _matches_in(h_relaxed)
                m_claimed_relaxed, _ = _matches_in(m_relaxed)

                # Subcase 3.1: Valid match in claimed species (or either species when species unspecified)
                if s.claimed_species == "human" and h_claimed_strong:
                    best_h = _preferred_real_genes(h_claimed_strong)[0]
                    verdict = "VALID"
                    matched_claimed = True
                    match_reason = f"human:{h_reason}"
                    confidence = 0.99 if best_h.effective_mismatches == 0 else 0.92
                    summary_zh = (
                        f"序列 `{s.sequence_dna}` 正确匹配人源目标基因 `{best_h.gene_symbol}`"
                        f"（声明 `{s.claimed_gene}`，{best_h.sseqid}，一致性 {best_h.pident:.1f}%，{best_h.length}/{best_h.qlen} nt）。"
                    )
                elif s.claimed_species == "mouse" and m_claimed_strong:
                    best_m = _preferred_real_genes(m_claimed_strong)[0]
                    verdict = "VALID"
                    matched_claimed = True
                    match_reason = f"mouse:{m_reason}"
                    confidence = 0.99 if best_m.effective_mismatches == 0 else 0.92
                    summary_zh = (
                        f"序列 `{s.sequence_dna}` 正确匹配鼠源目标基因 `{best_m.gene_symbol}`"
                        f"（声明 `{s.claimed_gene}`，{best_m.sseqid}，一致性 {best_m.pident:.1f}%，{best_m.length}/{best_m.qlen} nt）。"
                    )
                elif s.claimed_species is None and (h_claimed_strong or m_claimed_strong):
                    if h_claimed_strong:
                        best_h = _preferred_real_genes(h_claimed_strong)[0]
                        match_reason = f"human:{h_reason}"
                        top = best_h
                    else:
                        best_m = _preferred_real_genes(m_claimed_strong)[0]
                        match_reason = f"mouse:{m_reason}"
                        top = best_m
                    verdict = "VALID"
                    matched_claimed = True
                    confidence = 0.98
                    summary_zh = (
                        f"序列 `{s.sequence_dna}` 正确匹配目标基因 `{top.gene_symbol}`"
                        f"（{top.species}，{top.sseqid}，一致性 {top.pident:.1f}%，{top.length}/{top.qlen} nt）。"
                    )

                # Subcase 3.2: SPECIES MISMATCH
                # Claimed Mouse, 0 strong/relaxed match to claimed gene in Mouse, but strong match to claimed gene in Human!
                elif (
                    s.claimed_species == "mouse"
                    and not m_claimed_strong
                    and not m_claimed_relaxed
                    and h_claimed_strong
                    and _very_strong_hits(h_claimed_strong)
                ):
                    top_h = _preferred_real_genes(_very_strong_hits(h_claimed_strong))[0]
                    best_h = top_h
                    verdict = "SPECIES_MISMATCH"
                    tier = "L1"
                    category = "primer_species_mismatch"
                    confidence = 0.98 if top_h.effective_mismatches == 0 else 0.93
                    match_reason = f"claimed_mouse_but_human_only:{top_h.gene_symbol}"
                    summary_zh = (
                        f"物种错配异常：该序列声称用于小鼠（Mouse）基因 `{s.claimed_gene}`（{s.claimed_gene_raw or s.claimed_gene}），"
                        f"但在小鼠参考转录组（GRCm39）中无有效匹配（0 个匹配），却与人源（GRCh38）直系同源基因 "
                        f"`{top_h.gene_symbol}`（{top_h.sseqid}）高度精确匹配"
                        f"（一致性 {top_h.pident:.1f}%，比对长度 {top_h.length}/{top_h.qlen} nt，等效错配 {top_h.effective_mismatches}）。"
                    )

                # Claimed Human, 0 match in Human, strong match to claimed gene in Mouse!
                elif (
                    s.claimed_species == "human"
                    and not h_claimed_strong
                    and not h_claimed_relaxed
                    and m_claimed_strong
                    and _very_strong_hits(m_claimed_strong)
                ):
                    top_m = _preferred_real_genes(_very_strong_hits(m_claimed_strong))[0]
                    best_m = top_m
                    verdict = "SPECIES_MISMATCH"
                    tier = "L1"
                    category = "primer_species_mismatch"
                    confidence = 0.98 if top_m.effective_mismatches == 0 else 0.93
                    match_reason = f"claimed_human_but_mouse_only:{top_m.gene_symbol}"
                    summary_zh = (
                        f"物种错配异常：该序列声称用于人源（Human）基因 `{s.claimed_gene}`，"
                        f"但在人源参考转录组（GRCh38）中无有效匹配，却与小鼠（GRCm39）同源基因 "
                        f"`{top_m.gene_symbol}`（{top_m.sseqid}）高度精确匹配"
                        f"（一致性 {top_m.pident:.1f}%，比对长度 {top_m.length}/{top_m.qlen} nt，等效错配 {top_m.effective_mismatches}）。"
                    )

                # Subcase 3.3: WRONG TARGET GENE
                # 0 hits to claimed gene (even relaxed), but high-confidence hit to a DIFFERENT real gene!
                elif (not h_claimed_relaxed and not m_claimed_relaxed) and (h_vstrong or m_vstrong):
                    if s.is_genomic_context:
                        verdict = "UNVERIFIED_GENOMIC"
                        tier = None
                        confidence = 0.50
                        match_reason = "genomic_chip_or_cloning_context_excluded_from_mrna_wrong_gene"
                        summary_zh = (
                            f"序列 `{s.sequence_dna}` 处于 ChIP/启动子/内含子/克隆酶切上下文中，跳过成熟 mRNA 靶标错误 L1 警报（需基因组级核验）。"
                        )
                    else:
                        if s.claimed_species == "mouse":
                            cand = _preferred_real_genes(m_vstrong) or _preferred_real_genes(h_vstrong)
                        else:
                            cand = _preferred_real_genes(h_vstrong) or _preferred_real_genes(m_vstrong)
                        top = cand[0]
                        actual_genes = _unique_genes(cand, limit=5)
                        verdict = "WRONG_GENE"
                        tier = "L1"
                        category = "primer_wrong_gene_target"
                        confidence = 0.99 if top.effective_mismatches == 0 else 0.94
                        match_reason = f"claimed_{s.claimed_gene}_actual_{top.species}:{top.gene_symbol}"
                        sp_zh = "人源" if top.species == "human" else "鼠源"
                        extra_sp = ""
                        if s.claimed_species and s.claimed_species != top.species:
                            extra_sp = f"（且同时存在物种不符：声称 {s.claimed_species}，实际命中 {top.species}）"
                        summary_zh = (
                            f"靶标基因错误：序列 `{s.sequence_dna}` 声称靶向 `{s.claimed_gene}`"
                            f"（含 HGNC/MGI 历史别名核验后在人/鼠转录组均无匹配），"
                            f"实际高度精确靶向无关{sp_zh}基因 `{', '.join(actual_genes)}`"
                            f"（转录本 {top.sseqid}，一致性 {top.pident:.1f}%，比对长度 {top.length}/{top.qlen} nt，"
                            f"等效错配 {top.effective_mismatches}）{extra_sp}。"
                        )

                # Subcase 3.4: COMPLETELY NON-MATCHING NONSENSE SEQUENCE
                elif not h_relaxed and not m_relaxed:
                    if s.is_genomic_context:
                        verdict = "UNVERIFIED_GENOMIC"
                        tier = None
                        confidence = 0.50
                        match_reason = "genomic_or_chip_context_not_in_transcriptome"
                        summary_zh = (
                            f"序列 `{s.sequence_dna}` 处于 ChIP/启动子/基因组上下文中，未命中成熟转录本库（需基因组级核验）。"
                        )
                    elif claimed_res.known:
                        verdict = "NO_MATCH_NONSENSE"
                        tier = "L1"
                        category = "primer_no_match_nonsense"
                        confidence = 0.92
                        match_reason = "no_match_in_human_or_mouse_transcriptome"
                        summary_zh = (
                            f"无效/无匹配序列异常：声称靶向已知基因 `{s.claimed_gene}` 的序列 `{s.sequence_dna}`"
                            f"（{s.length} nt），在人源（GRCh38）及鼠源（GRCm39）全转录组库中均无有效比对命中（≥80%覆盖、≤3错配数为 0）。"
                        )
                    else:
                        verdict = "UNVERIFIED_GENOMIC"
                        tier = None
                        confidence = 0.40
                        match_reason = "unknown_gene_no_transcript_hit"
                        summary_zh = f"序列 `{s.sequence_dna}` 声明基因 `{s.claimed_gene}` 未收录于标准人/鼠基因库且转录组无匹配。"

                # Subcase 3.5: Mild mismatch to claimed gene (2-3 mismatches, e.g. SNP or typo) -> do NOT false-alarm L1
                elif h_claimed_relaxed or m_claimed_relaxed:
                    top_r = (h_claimed_relaxed or m_claimed_relaxed)[0]
                    verdict = "VALID"
                    matched_claimed = True
                    match_reason = f"relaxed_match({top_r.effective_mismatches}mm)"
                    confidence = 0.80
                    summary_zh = (
                        f"序列 `{s.sequence_dna}` 与声明基因 `{top_r.gene_symbol}` 存在近似匹配"
                        f"（等效错配 {top_r.effective_mismatches}，可能含 SNP、酶切保护碱基或细微排版误差）。"
                    )
                else:
                    verdict = "UNVERIFIED_GENOMIC"
                    tier = None
                    confidence = 0.50
                    match_reason = "ambiguous_partial_hits"
                    summary_zh = f"序列 `{s.sequence_dna}` 仅存在部分低置信度比对命中，未达到 L1 异常阈值。"

            # --- BRANCH 4: No claimed gene extracted from prose ---
            else:
                if h_vstrong or m_vstrong:
                    top = (_preferred_real_genes(h_vstrong) or _preferred_real_genes(m_vstrong))[0]
                    verdict = "UNCLAIMED_VERIFIED"
                    match_reason = f"unclaimed_matches_{top.species}:{top.gene_symbol}"
                    confidence = 0.85
                    summary_zh = (
                        f"未提取到显式声明基因名；序列 `{s.sequence_dna}` 实际精确匹配 {top.species} 基因 `{top.gene_symbol}`（{top.sseqid}）。"
                    )
                else:
                    verdict = "UNCLAIMED_VERIFIED"
                    match_reason = "unclaimed_no_exact_hit"
                    confidence = 0.50
                    summary_zh = f"未提取到显式声明基因名，且在人/鼠转录组中无精确匹配。"

            # --- Cross-Paper Fingerprint Lookup (L2) ---
            cross_matches: List[Dict[str, Any]] = []
            if fp_db is not None:
                raw_cross = fp_db.find_cross_paper_matches(s.sequence_dna, paper_id)
                for cm in raw_cross:
                    is_hk = gene_db.is_housekeeping(s.claimed_gene or "") or gene_db.is_housekeeping(cm.get("claimed_gene") or "")
                    gene_conflict = False
                    if s.claimed_gene and cm.get("claimed_gene") and not s.is_negative_control:
                        same_g, _ = gene_db.is_same_gene(s.claimed_gene, cm["claimed_gene"])
                        gene_conflict = not same_g
                    cm["is_housekeeping"] = is_hk
                    cm["gene_conflict"] = gene_conflict
                    cm["either_anomalous"] = bool(tier == "L1" or cm.get("is_anomalous"))
                    cross_matches.append(cm)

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
                cross_paper_matches=cross_matches,
                summary_zh=summary_zh,
                location=s.location,
                source_file=s.source_file,
                context_snippet=s.context_snippet,
            )
            verifications.append(ver)
            ver_by_id[s.seq_id] = ver

        # --- In-Silico PCR Primer Pairing Check ---
        pair_results = _run_insilico_pcr(sequences, ver_by_id, human_hits_map, mouse_hits_map, gene_db)

        # Register into cross-paper fingerprint DB if requested
        if fp_db is not None and register_fingerprints:
            fp_db.register_batch(paper_id, doi, verifications)
    finally:
        if fp_db is not None:
            fp_db.close()

    timing = {
        "human_blast_sec": round(t_human, 3),
        "mouse_blast_sec": round(t_mouse, 3),
        "total_blast_sec": round(t_human + t_mouse, 3),
        "unique_sequences": len({s.sequence_dna for s in sequences}),
        "total_sequences": len(sequences),
        "threads": threads,
    }
    return verifications, pair_results, timing


def _run_insilico_pcr(
    sequences: Sequence[ExtractedSequence],
    ver_by_id: Dict[str, SequenceVerification],
    human_hits_map: Dict[str, List[BlastHit]],
    mouse_hits_map: Dict[str, List[BlastHit]],
    gene_db: Optional[GeneAliasDB] = None,
) -> List[PrimerPairVerification]:
    """Perform in-silico PCR check on paired Forward & Reverse primers."""
    groups: Dict[str, Dict[str, List[ExtractedSequence]]] = {}
    for s in sequences:
        if s.pair_group and s.role in ("forward", "reverse") and not s.is_negative_control:
            g = groups.setdefault(s.pair_group, {"forward": [], "reverse": []})
            g[s.role].append(s)

    results: List[PrimerPairVerification] = []
    for pg, roles in groups.items():
        if not roles["forward"] or not roles["reverse"]:
            continue
        f_seq = roles["forward"][0]
        r_seq = roles["reverse"][0]

        # Skip genomic/ChIP or exogenous pairs
        if f_seq.is_genomic_context or r_seq.is_genomic_context:
            continue
        if f_seq.claimed_gene and f_seq.claimed_gene.upper() in EXOGENOUS_TARGETS:
            continue

        # Decide which species DBs to test
        if f_seq.claimed_species == "mouse" or r_seq.claimed_species == "mouse":
            dbs_to_try = [("mouse", mouse_hits_map), ("human", human_hits_map)]
        else:
            dbs_to_try = [("human", human_hits_map), ("mouse", mouse_hits_map)]

        chosen_species: Optional[str] = None
        valid_amplicons: List[Dict[str, Any]] = []
        swapped_amplicons: List[Dict[str, Any]] = []
        same_strand_txs: List[Dict[str, Any]] = []
        bad_len_or_div_txs: List[Dict[str, Any]] = []

        for sp_name, hmap in dbs_to_try:
            f_hits = _strong_hits(hmap.get(f_seq.seq_id, []))
            r_hits = _strong_hits(hmap.get(r_seq.seq_id, []))
            if not f_hits or not r_hits:
                continue

            f_by_tx: Dict[str, List[BlastHit]] = {}
            for fh in f_hits:
                f_by_tx.setdefault(fh.sseqid, []).append(fh)
            r_by_tx: Dict[str, List[BlastHit]] = {}
            for rh in r_hits:
                r_by_tx.setdefault(rh.sseqid, []).append(rh)

            shared_txs = set(f_by_tx.keys()) & set(r_by_tx.keys())
            if not shared_txs:
                continue

            chosen_species = sp_name
            for tx in shared_txs:
                for fh in f_by_tx[tx]:
                    for rh in r_by_tx[tx]:
                        if fh.sstrand == rh.sstrand:
                            same_strand_txs.append(
                                {
                                    "transcript_id": tx,
                                    "gene_symbol": fh.gene_symbol,
                                    "biotype": fh.biotype,
                                    "f_strand": fh.sstrand,
                                    "r_strand": rh.sstrand,
                                }
                            )
                        elif fh.sstrand == "plus" and rh.sstrand == "minus":
                            f_5p = min(fh.sstart, fh.send)
                            r_5p = max(rh.sstart, rh.send)
                            amp_len = r_5p - f_5p + 1
                            entry = {
                                "transcript_id": tx,
                                "gene_symbol": fh.gene_symbol,
                                "biotype": fh.biotype,
                                "f_pos": [fh.sstart, fh.send],
                                "r_pos": [rh.sstart, rh.send],
                                "amplicon_bp": amp_len,
                                "orientation": "convergent" if f_5p < r_5p else "divergent",
                            }
                            if f_5p < r_5p and 50 <= amp_len <= 1500:
                                valid_amplicons.append(entry)
                            else:
                                bad_len_or_div_txs.append(entry)
                        elif fh.sstrand == "minus" and rh.sstrand == "plus":
                            r_5p = min(rh.sstart, rh.send)
                            f_5p = max(fh.sstart, fh.send)
                            amp_len = f_5p - r_5p + 1
                            entry = {
                                "transcript_id": tx,
                                "gene_symbol": fh.gene_symbol,
                                "biotype": fh.biotype,
                                "f_pos": [fh.sstart, fh.send],
                                "r_pos": [rh.sstart, rh.send],
                                "amplicon_bp": amp_len,
                                "orientation": "swapped_convergent" if r_5p < f_5p else "divergent",
                            }
                            if r_5p < f_5p and 50 <= amp_len <= 1500:
                                swapped_amplicons.append(entry)
                            else:
                                bad_len_or_div_txs.append(entry)

            # Stop searching second species if we already found hits in primary claimed species
            if chosen_species == (f_seq.claimed_species or r_seq.claimed_species):
                break
            if valid_amplicons:
                break

        # Evaluate pair outcome
        if valid_amplicons:
            valid_amplicons.sort(key=lambda x: (0 if x["biotype"].startswith("protein_coding") else 1, x["amplicon_bp"]))
            lens = sorted({x["amplicon_bp"] for x in valid_amplicons})
            top_tx = valid_amplicons[0]
            claimed_g = f_seq.claimed_gene or r_seq.claimed_gene
            claimed_sp = f_seq.claimed_species or r_seq.claimed_species

            # Verify whether the amplicon actually matches claimed gene and claimed species
            gene_ok = True
            if claimed_g and gene_db is not None:
                gene_ok = any(gene_db.is_same_gene(claimed_g, x["gene_symbol"])[0] for x in valid_amplicons)
            species_ok = (claimed_sp is None) or (chosen_species == claimed_sp)

            if not gene_ok:
                p_verdict = "WRONG_GENE_AMPLICON"
                p_summary = (
                    f"错靶扩增提示：正/反向引物虽可在 {chosen_species} 基因 `{top_tx['gene_symbol']}`"
                    f"（{top_tx['transcript_id']}）上形成 {min(lens)}–{max(lens)} bp 扩增产物，"
                    f"但该靶标与声明基因 `{claimed_g}` 不符（已在单条引物核验中标记为 L1 异常）。"
                )
            elif not species_ok:
                p_verdict = "SPECIES_MISMATCH_AMPLICON"
                p_summary = (
                    f"跨物种扩增提示：声称用于 `{claimed_sp}` 的引物对在 `{claimed_sp}` 转录组中无法扩增，"
                    f"仅在 `{chosen_species}` 基因 `{top_tx['gene_symbol']}`（{top_tx['transcript_id']}）上形成 "
                    f"{min(lens)}–{max(lens)} bp 扩增产物（已在单条引物核验中标记为 L1 物种错配）。"
                )
            else:
                p_verdict = "VALID_AMPLICON"
                p_summary = (
                    f"电子 PCR 验证通过：正/反向引物在 {chosen_species} 基因 `{top_tx['gene_symbol']}`"
                    f"（{top_tx['transcript_id']}）上呈异链相对扩增，预期扩增子长度 "
                    f"{min(lens)}–{max(lens)} bp（合法范围 50–1500 bp）。"
                )

            results.append(
                PrimerPairVerification(
                    pair_group=pg,
                    claimed_gene=claimed_g,
                    claimed_species=claimed_sp,
                    forward_seq_id=f_seq.seq_id,
                    reverse_seq_id=r_seq.seq_id,
                    forward_seq=f_seq.sequence_dna,
                    reverse_seq=r_seq.sequence_dna,
                    verdict=p_verdict,
                    tier=None,
                    category=None,
                    confidence=0.99,
                    species_checked=chosen_species,
                    amplicon_lengths=lens[:10],
                    min_amplicon_bp=min(lens),
                    max_amplicon_bp=max(lens),
                    matched_transcripts=valid_amplicons[:5],
                    summary_zh=p_summary,
                )
            )
        elif swapped_amplicons:
            swapped_amplicons.sort(key=lambda x: (0 if x["biotype"] == "protein_coding" else 1, x["amplicon_bp"]))
            lens = sorted({x["amplicon_bp"] for x in swapped_amplicons})
            top_tx = swapped_amplicons[0]
            results.append(
                PrimerPairVerification(
                    pair_group=pg,
                    claimed_gene=f_seq.claimed_gene or r_seq.claimed_gene,
                    claimed_species=f_seq.claimed_species or r_seq.claimed_species,
                    forward_seq_id=f_seq.seq_id,
                    reverse_seq_id=r_seq.seq_id,
                    forward_seq=f_seq.sequence_dna,
                    reverse_seq=r_seq.sequence_dna,
                    verdict="SWAPPED_FR_LABELS",
                    tier="L2",
                    category="primer_pair_swapped_labels",
                    confidence=0.88,
                    species_checked=chosen_species,
                    amplicon_lengths=lens[:10],
                    min_amplicon_bp=min(lens),
                    max_amplicon_bp=max(lens),
                    matched_transcripts=swapped_amplicons[:5],
                    summary_zh=(
                        f"正/反向引物标签互换提示：在 `{top_tx['gene_symbol']}`（{top_tx['transcript_id']}）上可形成 "
                        f"{min(lens)}–{max(lens)} bp 合法扩增子，但标注为 Forward 的引物位于负链、Reverse 位于正链（可能为表格 F/R 列标反）。"
                    ),
                )
            )
        elif same_strand_txs:
            top_tx = same_strand_txs[0]
            results.append(
                PrimerPairVerification(
                    pair_group=pg,
                    claimed_gene=f_seq.claimed_gene or r_seq.claimed_gene,
                    claimed_species=f_seq.claimed_species or r_seq.claimed_species,
                    forward_seq_id=f_seq.seq_id,
                    reverse_seq_id=r_seq.seq_id,
                    forward_seq=f_seq.sequence_dna,
                    reverse_seq=r_seq.sequence_dna,
                    verdict="SAME_STRAND_PAIR",
                    tier="L1",
                    category="primer_pair_same_strand",
                    confidence=0.98,
                    species_checked=chosen_species,
                    matched_transcripts=same_strand_txs[:5],
                    summary_zh=(
                        f"同链不可扩增引物对异常：声称靶向 `{f_seq.claimed_gene}` 的正/反向引物均结合于 "
                        f"`{top_tx['gene_symbol']}`（{top_tx['transcript_id']}）的同一条链（{top_tx['f_strand']}/{top_tx['r_strand']}），"
                        f"在 PCR 反应中物理上无法形成指数扩增产物。"
                    ),
                )
            )
        elif bad_len_or_div_txs:
            top_tx = bad_len_or_div_txs[0]
            lens = [x["amplicon_bp"] for x in bad_len_or_div_txs]
            results.append(
                PrimerPairVerification(
                    pair_group=pg,
                    claimed_gene=f_seq.claimed_gene or r_seq.claimed_gene,
                    claimed_species=f_seq.claimed_species or r_seq.claimed_species,
                    forward_seq_id=f_seq.seq_id,
                    reverse_seq_id=r_seq.seq_id,
                    forward_seq=f_seq.sequence_dna,
                    reverse_seq=r_seq.sequence_dna,
                    verdict="INVALID_AMPLICON",
                    tier="L1",
                    category="primer_pair_invalid_amplicon",
                    confidence=0.95,
                    species_checked=chosen_species,
                    amplicon_lengths=lens[:10],
                    min_amplicon_bp=min(lens) if lens else None,
                    max_amplicon_bp=max(lens) if lens else None,
                    matched_transcripts=bad_len_or_div_txs[:5],
                    summary_zh=(
                        f"扩增子方向/长度异常：正/反向引物在 `{top_tx['gene_symbol']}`（{top_tx['transcript_id']}）上"
                        f"呈 {top_tx['orientation']} 排布（计算长度 {top_tx['amplicon_bp']} bp，超出 qPCR 合理范围 50–1500 bp）。"
                    ),
                )
            )
        else:
            # No shared transcript in either DB
            fv = ver_by_id.get(f_seq.seq_id)
            rv = ver_by_id.get(r_seq.seq_id)
            f_genes = (fv.top_human_genes or fv.top_mouse_genes) if fv else []
            r_genes = (rv.top_human_genes or rv.top_mouse_genes) if rv else []
            results.append(
                PrimerPairVerification(
                    pair_group=pg,
                    claimed_gene=f_seq.claimed_gene or r_seq.claimed_gene,
                    claimed_species=f_seq.claimed_species or r_seq.claimed_species,
                    forward_seq_id=f_seq.seq_id,
                    reverse_seq_id=r_seq.seq_id,
                    forward_seq=f_seq.sequence_dna,
                    reverse_seq=r_seq.sequence_dna,
                    verdict="NON_AMPLIFYING_PAIR",
                    tier="L1",
                    category="primer_pair_non_amplifying",
                    confidence=0.94,
                    species_checked=f_seq.claimed_species or "human/mouse",
                    summary_zh=(
                        f"不可配对扩增异常：声称靶向 `{f_seq.claimed_gene}` 的正/反向引物在人/鼠参考转录组中无任何共同靶标转录本"
                        f"（Forward 命中：{', '.join(f_genes[:3]) or '无'}；Reverse 命中：{', '.join(r_genes[:3]) or '无'}），"
                        f"无法在 cDNA 上配对扩增。"
                    ),
                )
            )

    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Seek & Blastn verification on extracted sequences JSON.")
    parser.add_argument("extracted_json", help="JSON output from extract_sequences.py")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR)
    parser.add_argument("--blastn", default=DEFAULT_BLASTN)
    parser.add_argument("--threads", type=int, default=16)
    parser.add_argument("--paper-id", default="CLI_RUN")
    parser.add_argument("--doi", default=None)
    parser.add_argument("--fingerprint-db", default=None)
    parser.add_argument("--no-register", action="store_true")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    import json
    with open(args.extracted_json, "r", encoding="utf-8") as f:
        raw = json.load(f)
    seqs = [ExtractedSequence(**item) for item in raw.get("sequences", [])]
    gene_db = GeneAliasDB(os.path.join(args.db_dir, "gene_aliases.sqlite"))
    try:
        vers, pairs, timing = verify_sequences(
            seqs,
            gene_db=gene_db,
            db_dir=args.db_dir,
            blastn_bin=args.blastn,
            threads=args.threads,
            paper_id=args.paper_id,
            doi=args.doi,
            fingerprint_db_path=args.fingerprint_db,
            register_fingerprints=not args.no_register,
        )
        out = {
            "timing": timing,
            "verifications": [asdict(v) for v in vers],
            "primer_pairs": [asdict(p) for p in pairs],
        }
        s = json.dumps(out, indent=2, ensure_ascii=False)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(s)
        else:
            print(s)
    finally:
        gene_db.close()


if __name__ == "__main__":
    main()

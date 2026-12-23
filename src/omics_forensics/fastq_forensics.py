#!/usr/bin/env python3
"""FASTQ Forensics, Bandwidth-Smart SRA Sampling & sourmash MinHash Deduplication (R2 Module).

Provides three core forensic capabilities on R2:
  1. Bandwidth-smart SRA sampling: pulls only the first 50k-100k reads per SRR/ERR/DRR
     using R2's sratoolkit 3.2.1 (`fastq-dump -X N --stdout`, isolated VDB cache under 10T3)
     or ENA HTTPS partial gzip streaming (preserving original Illumina headers without full download).
  2. FASTQ Header Instrument Fingerprint Analyzer: parses Illumina Casava 1.8+/legacy/MGI/SRA
     headers across a cohort to flag:
       - Identical (instrument, run, flowcell, lane) across multi-year / multi-center / distinct-study cohorts
       - Stripped, rewritten, or synthetic uniform headers
       - Duplicate Read IDs or exact duplicate complex read sequences shared between distinct FASTQs (L1)
  3. sourmash MinHash Cross-Sample & Cross-Study Deduplication (k=31, scaled=1000):
     maintains a persistent signature catalog (`/home/auditor/10T3/paper_audit/omics_r2/sig_index/`)
     and computes all-vs-all Jaccard & Max Containment matrices to catch identical, subsampled,
     shuffled, or trimmed FASTQs (L1).
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
import zlib
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Optional, Set, Tuple

import requests

try:
    import sourmash
except ImportError:
    sourmash = None  # type: ignore

try:
    from . import ForensicFinding, sort_findings, utc_now_iso
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from __init__ import ForensicFinding, sort_findings, utc_now_iso  # type: ignore

DEFAULT_SRATOOLKIT_BIN = "/home/auditor/biotools/sratoolkit.3.2.1-alma_linux64/bin"
DEFAULT_SIG_INDEX_DIR = "/home/auditor/10T3/paper_audit/omics_r2/sig_index"
DEFAULT_TMP_DIR = "/home/auditor/10T3/paper_audit/omics_r2/tmp"
USER_AGENT = "PaperIntegrityAudit-OmicsForensics/1.0"

# Standard Illumina Casava 1.8+: @INSTRUMENT:RUN:FLOWCELL:LANE:TILE:X:Y [READ:FILTERED:CONTROL:INDEX]
ILLUMINA_18_RE = re.compile(
    r"^@([A-Za-z0-9_\-\.]+):(\d+):([A-Za-z0-9_\-]+):(\d+):(\d+):(-?\d+):(-?\d+)"
    r"(?:\s+([12]):([YN]):(\d+):([ACGTN\+\-0-9]*))?"
)
# Legacy Illumina Casava <=1.4: @INSTRUMENT:LANE:TILE:X:Y#INDEX/READ
ILLUMINA_LEGACY_RE = re.compile(
    r"^@([A-Za-z0-9_\-\.]+):(\d+):(\d+):(-?\d+):(-?\d+)(?:#([ACGTN0-9\+\-]*))?(?:/([12]))?"
)
# MGI / BGI DNBSEQ: @V300012345L1C001R00100000123/1 or @CL100012345L1C001R001_1
MGI_BGI_RE = re.compile(r"^@([A-Z]{1,3}\d{6,})L(\d)C(\d{3})R(\d{3})\d+(?:[/_\s]([12]))?")
# SRA rewritten: @SRR123456.1 ...
SRA_REWRITTEN_RE = re.compile(r"^@([SED]RR\d+)\.(\d+)(?:\.([12]))?(?:\s+(.*))?$")
# Generic stripped/synthetic: @read_1, @seq123, @1, @r0001
SYNTHETIC_STRIPPED_RE = re.compile(r"^@(?:read|seq|r|id|mol|frag)?[_\-\.]?\d+(?:[/\s][12])?$", re.I)

MATE_SUFFIX_RE = re.compile(r"(?:_R?[12]|\.[12])$", re.I)


def open_text_maybe_gz(path: Path):
    if str(path).endswith(".gz"):
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return open(path, "rt", encoding="utf-8", errors="replace")


def iter_fastq_records(path: Path, max_reads: Optional[int] = None) -> Iterator[Tuple[str, str, str]]:
    """Yield (header, sequence, quality) tuples from .fastq or .fastq.gz."""
    count = 0
    with open_text_maybe_gz(path) as fh:
        while True:
            header = fh.readline()
            if not header:
                break
            seq = fh.readline()
            plus = fh.readline()
            qual = fh.readline()
            if not qual:
                break
            yield header.rstrip("\r\n"), seq.rstrip("\r\n"), qual.rstrip("\r\n")
            count += 1
            if max_reads is not None and count >= max_reads:
                break


def _seq_shannon_entropy(seq: str) -> float:
    n = len(seq)
    if n == 0:
        return 0.0
    counts = Counter(seq)
    ent = 0.0
    for c in counts.values():
        p = c / n
        ent -= p * math.log2(p)
    return ent


def _ensure_isolated_vdb_config(tmp_root: Path) -> Path:
    """Create a VDB config directory under 10T3 so sratoolkit never caches into /home."""
    cfg_dir = tmp_root / "ncbi_vdb_cfg"
    cache_dir = tmp_root / "ncbi_cache"
    cfg_dir.mkdir(parents=True, exist_ok=True)
    cache_dir.mkdir(parents=True, exist_ok=True)
    mkfg = cfg_dir / "user-settings.mkfg"
    if not mkfg.exists():
        mkfg.write_text(
            '/config/default = "false"\n'
            '/repository/user/cache-disabled = "true"\n'
            f'/repository/user/default-path = "{cache_dir}"\n',
            encoding="utf-8",
        )
    return cfg_dir


def sample_sra_via_ena_stream(
    run_accession: str,
    out_dir: Path,
    max_reads: int = 50000,
    timeout: int = 30,
) -> Dict[str, Any]:
    """Stream only the first `max_reads` reads from ENA HTTPS gzipped FASTQ (preserves original headers)."""
    t0 = time.monotonic()
    acc = run_accession.strip().upper()
    out_dir.mkdir(parents=True, exist_ok=True)

    resp = requests.get(
        "https://www.ebi.ac.uk/ena/portal/api/filereport",
        params={
            "accession": acc,
            "result": "read_run",
            "fields": "run_accession,fastq_ftp,fastq_bytes,library_layout",
            "format": "json",
        },
        headers={"User-Agent": USER_AGENT},
        timeout=timeout,
    )
    resp.raise_for_status()
    rows = resp.json()
    if not rows or not rows[0].get("fastq_ftp"):
        raise RuntimeError(f"No ENA fastq_ftp URLs found for {acc}")

    ftp_urls = [u.strip() for u in rows[0]["fastq_ftp"].split(";") if u.strip()]
    # Prefer R1 / first FASTQ file for rapid triage
    target_url = "https://" + ftp_urls[0].lstrip("/")
    out_path = out_dir / f"{acc}_sample_{max_reads}.fastq.gz"

    lines_needed = max_reads * 4
    lines_written = 0
    bytes_downloaded = 0
    decompressor = zlib.decompressobj(16 + zlib.MAX_WBITS)
    leftover = b""

    with requests.get(target_url, stream=True, headers={"User-Agent": USER_AGENT}, timeout=timeout) as r:
        r.raise_for_status()
        with gzip.open(out_path, "wb", compresslevel=4) as out_gz:
            for chunk in r.iter_content(chunk_size=65536):
                if not chunk:
                    continue
                bytes_downloaded += len(chunk)
                data = leftover + decompressor.decompress(chunk)
                parts = data.split(b"\n")
                leftover = parts.pop()
                for line in parts:
                    out_gz.write(line + b"\n")
                    lines_written += 1
                    if lines_written >= lines_needed:
                        break
                if lines_written >= lines_needed:
                    break

    return {
        "accession": acc,
        "method": "ena_https_partial_stream",
        "source_url": target_url,
        "output_fastq": str(out_path),
        "reads_sampled": lines_written // 4,
        "bytes_downloaded": bytes_downloaded,
        "output_bytes": out_path.stat().st_size,
        "elapsed_sec": round(time.monotonic() - t0, 2),
    }


def sample_sra_via_sratoolkit(
    run_accession: str,
    out_dir: Path,
    max_reads: int = 50000,
    sratoolkit_bin: str = DEFAULT_SRATOOLKIT_BIN,
    tmp_dir: str = DEFAULT_TMP_DIR,
    preserve_origfmt: bool = True,
    timeout: int = 180,
) -> Dict[str, Any]:
    """Pull only the first `max_reads` reads via R2 sratoolkit `fastq-dump -X N --stdout`."""
    t0 = time.monotonic()
    acc = run_accession.strip().upper()
    fastq_dump = Path(sratoolkit_bin) / "fastq-dump"
    if not fastq_dump.exists():
        raise FileNotFoundError(f"fastq-dump not found at {fastq_dump}")

    out_dir.mkdir(parents=True, exist_ok=True)
    tmp_root = Path(tmp_dir)
    tmp_root.mkdir(parents=True, exist_ok=True)
    vdb_cfg = _ensure_isolated_vdb_config(tmp_root)

    env = os.environ.copy()
    env["TMPDIR"] = str(tmp_root)
    env["VDB_CONFIG"] = str(vdb_cfg)
    env["NCBI_SETTINGS"] = str(vdb_cfg / "user-settings.mkfg")

    out_path = out_dir / f"{acc}_sample_{max_reads}.fastq.gz"
    cmd = [str(fastq_dump), "-X", str(max_reads), "--stdout"]
    if preserve_origfmt:
        cmd.append("-F")
    cmd.append(acc)

    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    reads_written = 0
    lines_written = 0
    try:
        assert proc.stdout is not None
        with gzip.open(out_path, "wb", compresslevel=4) as out_gz:
            for line in proc.stdout:
                out_gz.write(line)
                lines_written += 1
        stderr_bytes = proc.stderr.read() if proc.stderr else b""
        ret = proc.wait(timeout=timeout)
    except Exception:
        proc.kill()
        raise

    reads_written = lines_written // 4
    if ret != 0 or reads_written == 0:
        if preserve_origfmt:
            # Retry without -F in case archive lacks original read names
            return sample_sra_via_sratoolkit(
                run_accession=acc,
                out_dir=out_dir,
                max_reads=max_reads,
                sratoolkit_bin=sratoolkit_bin,
                tmp_dir=tmp_dir,
                preserve_origfmt=False,
                timeout=timeout,
            )
        raise RuntimeError(
            f"fastq-dump failed for {acc} (rc={ret}, reads={reads_written}): "
            f"{stderr_bytes.decode('utf-8', errors='replace')[:400]}"
        )

    return {
        "accession": acc,
        "method": "sratoolkit_fastq_dump_origfmt" if preserve_origfmt else "sratoolkit_fastq_dump",
        "output_fastq": str(out_path),
        "reads_sampled": reads_written,
        "output_bytes": out_path.stat().st_size,
        "elapsed_sec": round(time.monotonic() - t0, 2),
    }


def sample_sra_run(
    run_accession: str,
    out_dir: Path,
    max_reads: int = 50000,
    method: str = "auto",
    sratoolkit_bin: str = DEFAULT_SRATOOLKIT_BIN,
    tmp_dir: str = DEFAULT_TMP_DIR,
) -> Dict[str, Any]:
    """Bandwidth-smart SRA run sampler (`auto`: tries ENA partial stream first for original headers, then sratoolkit)."""
    if method == "ena_stream":
        return sample_sra_via_ena_stream(run_accession, out_dir, max_reads=max_reads)
    if method == "sratoolkit":
        return sample_sra_via_sratoolkit(
            run_accession, out_dir, max_reads=max_reads, sratoolkit_bin=sratoolkit_bin, tmp_dir=tmp_dir
        )
    # auto: try ENA partial HTTPS stream (very fast & preserves Illumina headers), fall back to sratoolkit
    try:
        return sample_sra_via_ena_stream(run_accession, out_dir, max_reads=max_reads)
    except Exception as ena_err:
        res = sample_sra_via_sratoolkit(
            run_accession, out_dir, max_reads=max_reads, sratoolkit_bin=sratoolkit_bin, tmp_dir=tmp_dir
        )
        res["fallback_reason"] = str(ena_err)
        return res


def parse_fastq_header(header: str) -> Dict[str, Any]:
    """Parse a single FASTQ '@' header into structured instrument fingerprint fields."""
    m = ILLUMINA_18_RE.match(header)
    if m:
        inst, run_id, flowcell, lane, tile, x_pos, y_pos, read_num, is_filt, ctrl, index_seq = m.groups()
        return {
            "format": "illumina_casava18",
            "instrument": inst,
            "run_id": run_id,
            "flowcell": flowcell,
            "lane": lane,
            "tile": tile,
            "x": int(x_pos),
            "y": int(y_pos),
            "index": index_seq or "",
            "flowcell_lane_key": f"{inst}:{run_id}:{flowcell}:{lane}",
        }

    m_sra = SRA_REWRITTEN_RE.match(header)
    if m_sra:
        # Check if original Illumina header was preserved after space (e.g. `@SRR123.1 A00123:45:FLOW:1:...`)
        rest = (m_sra.group(4) or "").strip()
        if rest:
            embedded = ILLUMINA_18_RE.match("@" + rest)
            if embedded:
                inst, run_id, flowcell, lane, tile, x_pos, y_pos, _, _, _, index_seq = embedded.groups()
                return {
                    "format": "sra_with_embedded_illumina",
                    "instrument": inst,
                    "run_id": run_id,
                    "flowcell": flowcell,
                    "lane": lane,
                    "tile": tile,
                    "x": int(x_pos),
                    "y": int(y_pos),
                    "index": index_seq or "",
                    "flowcell_lane_key": f"{inst}:{run_id}:{flowcell}:{lane}",
                }
        return {"format": "sra_rewritten"}

    m_mgi = MGI_BGI_RE.match(header)
    if m_mgi:
        fc, lane, col, row, _ = m_mgi.groups()
        return {
            "format": "mgi_bgi",
            "instrument": "MGI_BGI",
            "run_id": "NA",
            "flowcell": fc,
            "lane": lane,
            "tile": f"C{col}R{row}",
            "x": int(col),
            "y": int(row),
            "index": "",
            "flowcell_lane_key": f"MGI:{fc}:L{lane}",
        }

    m_leg = ILLUMINA_LEGACY_RE.match(header)
    if m_leg:
        inst, lane, tile, x_pos, y_pos, index_seq, _ = m_leg.groups()
        return {
            "format": "illumina_legacy",
            "instrument": inst,
            "run_id": "NA",
            "flowcell": "LEGACY",
            "lane": lane,
            "tile": tile,
            "x": int(x_pos),
            "y": int(y_pos),
            "index": index_seq or "",
            "flowcell_lane_key": f"{inst}:LEGACY:{lane}",
        }

    if SYNTHETIC_STRIPPED_RE.match(header):
        return {"format": "synthetic_or_stripped"}

    return {"format": "other"}


def analyze_fastq_file(
    fastq_path: Path,
    sample_id: str,
    max_reads: int = 50000,
    ksize: int = 31,
    scaled: int = 1000,
    build_signature: bool = True,
) -> Tuple[Dict[str, Any], Set[str], Set[str], Optional[Any]]:
    """Single-pass FASTQ analyzer extracting header fingerprints, Read IDs, seq hashes, and sourmash signature."""
    fmt_counts: Counter[str] = Counter()
    flowcell_lanes: Counter[str] = Counter()
    indexes: Counter[str] = Counter()
    tiles: Set[str] = set()
    x_coords: Set[int] = set()
    y_coords: Set[int] = set()
    read_ids: Set[str] = set()
    complex_seq_hashes: Set[str] = set()

    mh = None
    if build_signature:
        if sourmash is None:
            raise ImportError("sourmash is required in R2 venv to build MinHash signatures")
        mh = sourmash.MinHash(n=0, ksize=ksize, scaled=scaled)

    total_reads = 0
    total_bases = 0
    min_len = None
    max_len = 0

    for header, seq, _qual in iter_fastq_records(fastq_path, max_reads=max_reads):
        total_reads += 1
        seq_u = seq.upper()
        slen = len(seq_u)
        total_bases += slen
        min_len = slen if min_len is None else min(min_len, slen)
        max_len = max(max_len, slen)

        # Read ID (first token without '@', stripping /1 or /2 mate suffix)
        rid = header[1:].split()[0] if header.startswith("@") else header.split()[0]
        if rid.endswith("/1") or rid.endswith("/2"):
            rid = rid[:-2]
        read_ids.add(rid)

        # Header fingerprint
        parsed = parse_fastq_header(header)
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

        # Complex read sequence digest (exclude low-complexity homopolymer/poly-N artifacts)
        if slen >= 30 and seq_u.count("N") <= slen * 0.1 and _seq_shannon_entropy(seq_u) >= 1.5:
            digest = hashlib.blake2b(seq_u.encode("ascii", errors="ignore"), digest_size=8).hexdigest()
            complex_seq_hashes.add(digest)

        # MinHash k-mers
        if mh is not None and slen >= ksize:
            mh.add_sequence(seq_u, force=True)

    sig = None
    num_hashes = 0
    if mh is not None:
        sig = sourmash.SourmashSignature(mh, name=sample_id, filename=str(fastq_path))
        num_hashes = len(mh)

    stripped_frac = (
        (fmt_counts["synthetic_or_stripped"] + fmt_counts["other"]) / total_reads if total_reads else 0.0
    )
    illumina_reads = (
        fmt_counts["illumina_casava18"]
        + fmt_counts["sra_with_embedded_illumina"]
        + fmt_counts["illumina_legacy"]
    )
    zero_coord_variance = (
        illumina_reads >= 100 and (len(x_coords) <= 2 or len(y_coords) <= 2)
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
        "unique_x_coords": len(x_coords),
        "unique_y_coords": len(y_coords),
        "stripped_or_other_fraction": round(stripped_frac, 4),
        "zero_coord_variance_flag": zero_coord_variance,
        "sourmash_ksize": ksize,
        "sourmash_scaled": scaled,
        "sourmash_num_hashes": num_hashes,
    }
    return profile, read_ids, complex_seq_hashes, sig


class SourmashCatalog:
    """Persistent sourmash MinHash signature index on R2 for cross-study deduplication."""

    def __init__(self, index_dir: Path) -> None:
        self.index_dir = Path(index_dir)
        self.sig_dir = self.index_dir / "signatures"
        self.manifest_path = self.index_dir / "catalog_manifest.json"
        self.sig_dir.mkdir(parents=True, exist_ok=True)
        self.manifest: Dict[str, Dict[str, Any]] = self._load_manifest()

    def _load_manifest(self) -> Dict[str, Dict[str, Any]]:
        if self.manifest_path.exists():
            try:
                return json.loads(self.manifest_path.read_text(encoding="utf-8"))
            except Exception:
                return {}
        return {}

    def _save_manifest(self) -> None:
        self.manifest_path.write_text(
            json.dumps(self.manifest, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def add_signature(
        self,
        sig: Any,
        sample_id: str,
        study_id: str = "default_study",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> str:
        if sourmash is None:
            raise ImportError("sourmash is required")
        safe_key = re.sub(r"[^A-Za-z0-9_\-\.]", "_", f"{study_id}__{sample_id}")
        sig_path = self.sig_dir / f"{safe_key}.sig"
        with open(sig_path, "wt", encoding="utf-8") as fh:
            sourmash.save_signatures([sig], fp=fh)
        self.manifest[safe_key] = {
            "catalog_key": safe_key,
            "sample_id": sample_id,
            "study_id": study_id,
            "sig_path": str(sig_path),
            "ksize": sig.minhash.ksize,
            "scaled": sig.minhash.scaled,
            "num_hashes": len(sig.minhash),
            "metadata": metadata or {},
            "indexed_at": utc_now_iso(),
        }
        self._save_manifest()
        return safe_key

    def query_cross_study(
        self,
        sig: Any,
        sample_id: str,
        study_id: str,
        min_containment: float = 0.40,
    ) -> List[Dict[str, Any]]:
        """Query a signature against all existing signatures from OTHER studies in the catalog."""
        if sourmash is None or len(sig.minhash) == 0:
            return []
        hits: List[Dict[str, Any]] = []
        for key, entry in self.manifest.items():
            if entry.get("study_id") == study_id and entry.get("sample_id") == sample_id:
                continue
            if entry.get("study_id") == study_id:
                continue
            sp = Path(entry["sig_path"])
            if not sp.exists():
                continue
            try:
                loaded = list(sourmash.load_file_as_signatures(str(sp)))
                if not loaded:
                    continue
                other = loaded[0]
                if other.minhash.ksize != sig.minhash.ksize:
                    continue
                c1 = sig.contained_by(other)
                c2 = other.contained_by(sig)
                max_c = max(c1, c2)
                jac = sig.jaccard(other)
                if max_c >= min_containment or jac >= min_containment:
                    hits.append(
                        {
                            "query_sample": sample_id,
                            "query_study": study_id,
                            "matched_sample": entry["sample_id"],
                            "matched_study": entry["study_id"],
                            "jaccard": round(float(jac), 5),
                            "containment_query_in_match": round(float(c1), 5),
                            "containment_match_in_query": round(float(c2), 5),
                            "max_containment": round(float(max_c), 5),
                        }
                    )
            except Exception:
                continue
        hits.sort(key=lambda h: h["max_containment"], reverse=True)
        return hits


def _is_paired_mate(sample_a: str, sample_b: str, meta_a: Dict[str, Any], meta_b: Dict[str, Any]) -> bool:
    """Detect whether two FASTQ entries are simply R1 and R2 mates of the same sample."""
    if meta_a.get("pair_group") and meta_a.get("pair_group") == meta_b.get("pair_group"):
        return True
    base_a = MATE_SUFFIX_RE.sub("", sample_a)
    base_b = MATE_SUFFIX_RE.sub("", sample_b)
    if base_a == base_b and sample_a != sample_b:
        return True
    return False


def audit_fastq_cohort(
    samples: List[Dict[str, Any]],
    study_id: str = "study_001",
    max_reads: int = 50000,
    ksize: int = 31,
    scaled: int = 1000,
    sig_index_dir: Optional[Path] = Path(DEFAULT_SIG_INDEX_DIR),
    update_catalog: bool = True,
    containment_l1: float = 0.80,
    containment_l2: float = 0.40,
    jaccard_l1: float = 0.70,
) -> Dict[str, Any]:
    """Run full FASTQ forensics (headers, Read IDs, seq hashes, sourmash all-vs-all & cross-study)."""
    profiles: Dict[str, Dict[str, Any]] = {}
    read_id_sets: Dict[str, Set[str]] = {}
    seq_hash_sets: Dict[str, Set[str]] = {}
    signatures: Dict[str, Any] = {}
    sample_meta: Dict[str, Dict[str, Any]] = {}
    findings: List[ForensicFinding] = []

    for item in samples:
        sid = str(item["sample_id"])
        fpath = Path(item["fastq_path"])
        sample_meta[sid] = item
        prof, rids, shashes, sig = analyze_fastq_file(
            fpath,
            sample_id=sid,
            max_reads=max_reads,
            ksize=ksize,
            scaled=scaled,
            build_signature=(sourmash is not None),
        )
        prof["metadata"] = {k: v for k, v in item.items() if k not in ("sample_id", "fastq_path")}
        profiles[sid] = prof
        read_id_sets[sid] = rids
        seq_hash_sets[sid] = shashes
        if sig is not None:
            signatures[sid] = sig

        # Per-sample synthetic/stripped header check
        if prof["reads_analyzed"] >= 50:
            if prof["stripped_or_other_fraction"] >= 0.80:
                findings.append(
                    ForensicFinding(
                        finding_id=f"FQ-HDR-{sid}",
                        module="fastq_forensics",
                        severity="L2",
                        code="STRIPPED_OR_SYNTHETIC_FASTQ_HEADERS",
                        title_zh=f"样本 {sid} FASTQ Read Header 被异常清洗或呈人工合成格式",
                        detail_zh=(
                            f"样本 {sid} 抽样 {prof['reads_analyzed']} 条 reads 中，"
                            f"{prof['stripped_or_other_fraction']:.1%} 为剥离仪器信息或人工顺序编号的 Header"
                            f"（格式分布：{prof['header_format_counts']}），无法验证原始测序仪与 Flowcell 来源。"
                        ),
                        evidence={
                            "sample_id": sid,
                            "stripped_or_other_fraction": prof["stripped_or_other_fraction"],
                            "header_format_counts": prof["header_format_counts"],
                        },
                    )
                )
            elif prof["zero_coord_variance_flag"]:
                findings.append(
                    ForensicFinding(
                        finding_id=f"FQ-XY-{sid}",
                        module="fastq_forensics",
                        severity="L2",
                        code="SYNTHETIC_UNIFORM_COORDINATES",
                        title_zh=f"样本 {sid} Illumina Header 簇坐标（X/Y）呈现异常零方差",
                        detail_zh=(
                            f"样本 {sid} 虽带有 Illumina 格式 Header，但唯一 X 坐标仅 {prof['unique_x_coords']} 个、"
                            f"唯一 Y 坐标仅 {prof['unique_y_coords']} 个，疑似人工伪造或脚本重写 Header。"
                        ),
                        evidence={
                            "sample_id": sid,
                            "unique_x_coords": prof["unique_x_coords"],
                            "unique_y_coords": prof["unique_y_coords"],
                        },
                    )
                )

    sample_ids = list(profiles.keys())

    # 1) Flowcell + Lane clustering across cohort
    flowcell_map: Dict[str, List[str]] = defaultdict(list)
    for sid, prof in profiles.items():
        for fc_key in prof["flowcell_lanes"].keys():
            flowcell_map[fc_key].append(sid)

    shared_flowcell_groups: List[Dict[str, Any]] = []
    for fc_key, sids in flowcell_map.items():
        if len(sids) < 2:
            continue
        # Remove trivial R1/R2 mate-only clusters
        distinct_bases = set()
        for s in sids:
            distinct_bases.add(sample_meta[s].get("pair_group") or MATE_SUFFIX_RE.sub("", s))
        if len(distinct_bases) < 2:
            continue

        years = {str(sample_meta[s].get("year")) for s in sids if sample_meta[s].get("year")}
        centers = {str(sample_meta[s].get("center")) for s in sids if sample_meta[s].get("center")}
        studies = {str(sample_meta[s].get("study_id")) for s in sids if sample_meta[s].get("study_id")}
        cohort_conflict = (len(years) > 1) or (len(centers) > 1) or (len(studies) > 1)

        # Check index barcode overlap
        top_idx_per_sample = {
            s: next(iter(profiles[s]["top_indexes"].keys()), "") for s in sids
        }
        nonempty_idx = [v for v in top_idx_per_sample.values() if v]
        duplicate_index = len(nonempty_idx) >= 2 and len(set(nonempty_idx)) < len(nonempty_idx)

        group_rec = {
            "flowcell_lane": fc_key,
            "samples": sids,
            "years": sorted(years),
            "centers": sorted(centers),
            "studies": sorted(studies),
            "top_indexes": top_idx_per_sample,
            "cohort_metadata_conflict": cohort_conflict,
            "duplicate_index_barcode": duplicate_index,
        }
        shared_flowcell_groups.append(group_rec)

        if cohort_conflict:
            findings.append(
                ForensicFinding(
                    finding_id=f"FQ-FC-{len(shared_flowcell_groups):03d}",
                    module="fastq_forensics",
                    severity="L1",
                    code="SHARED_FLOWCELL_CONFLICTING_COHORT",
                    title_zh=f"声称跨年份/跨中心/跨研究的独立样本共享完全相同的测序 Flowcell 与 Lane ({fc_key})",
                    detail_zh=(
                        f"样本 {', '.join(sids)} 的 FASTQ Header 暴露完全相同的测序指纹（{fc_key}），"
                        f"但元数据宣称来自不同年份（{sorted(years) or '未填'}）/中心（{sorted(centers) or '未填'}）"
                        f"/研究（{sorted(studies) or '未填'}），物理上不可能发生于独立上机批次。"
                    ),
                    evidence=group_rec,
                )
            )
        elif duplicate_index or not nonempty_idx:
            findings.append(
                ForensicFinding(
                    finding_id=f"FQ-FC-{len(shared_flowcell_groups):03d}",
                    module="fastq_forensics",
                    severity="L2",
                    code="SHARED_FLOWCELL_LANE_IDENTICAL_OR_NO_INDEX",
                    title_zh=f"多个样本共享相同测序 Flowcell/Lane ({fc_key}) 且缺乏可区分 Multiplex Index",
                    detail_zh=(
                        f"样本 {', '.join(sids)} 均来自同一测序仪 Run 与 Lane（{fc_key}），且未检测到不同的混池 Index 序列"
                        f"（Index：{top_idx_per_sample}），需核查是否为同一文库拆分或复用。"
                    ),
                    evidence=group_rec,
                )
            )

    # 2) All-vs-all pairwise Read ID overlap, exact sequence overlap, & sourmash MinHash matrix
    jaccard_matrix: Dict[str, Dict[str, float]] = {s: {} for s in sample_ids}
    containment_matrix: Dict[str, Dict[str, float]] = {s: {} for s in sample_ids}
    pairwise_details: List[Dict[str, Any]] = []

    for i, s1 in enumerate(sample_ids):
        jaccard_matrix[s1][s1] = 1.0
        containment_matrix[s1][s1] = 1.0
        for j in range(i + 1, len(sample_ids)):
            s2 = sample_ids[j]
            is_mate = _is_paired_mate(s1, s2, sample_meta[s1], sample_meta[s2])

            # Read ID overlap
            r1, r2 = read_id_sets[s1], read_id_sets[s2]
            shared_rids = len(r1 & r2)
            rid_containment = shared_rids / float(min(len(r1), len(r2))) if min(len(r1), len(r2)) else 0.0

            # Complex read sequence overlap
            h1, h2 = seq_hash_sets[s1], seq_hash_sets[s2]
            shared_seqs = len(h1 & h2)
            seq_containment = shared_seqs / float(min(len(h1), len(h2))) if min(len(h1), len(h2)) else 0.0

            # sourmash MinHash Jaccard & Max Containment
            jac = 0.0
            c12 = 0.0
            c21 = 0.0
            max_c = 0.0
            if s1 in signatures and s2 in signatures:
                sig1, sig2 = signatures[s1], signatures[s2]
                if len(sig1.minhash) > 0 and len(sig2.minhash) > 0:
                    jac = float(sig1.jaccard(sig2))
                    c12 = float(sig1.contained_by(sig2))
                    c21 = float(sig2.contained_by(sig1))
                    max_c = max(c12, c21)

            jaccard_matrix[s1][s2] = jaccard_matrix[s2][s1] = round(jac, 5)
            containment_matrix[s1][s2] = containment_matrix[s2][s1] = round(max_c, 5)

            pair_rec = {
                "sample_a": s1,
                "sample_b": s2,
                "is_mate_pair": is_mate,
                "shared_read_ids": shared_rids,
                "read_id_containment": round(rid_containment, 5),
                "shared_complex_sequences": shared_seqs,
                "seq_containment": round(seq_containment, 5),
                "sourmash_jaccard": round(jac, 5),
                "sourmash_containment_a_in_b": round(c12, 5),
                "sourmash_containment_b_in_a": round(c21, 5),
                "sourmash_max_containment": round(max_c, 5),
            }
            pairwise_details.append(pair_rec)

            if is_mate:
                continue

            # Flag shared Read IDs (L1)
            if shared_rids >= 20 or (shared_rids >= 5 and rid_containment >= 0.01):
                findings.append(
                    ForensicFinding(
                        finding_id=f"FQ-RID-{i:02d}-{j:02d}",
                        module="fastq_forensics",
                        severity="L1",
                        code="SHARED_READ_IDS_BETWEEN_SAMPLES",
                        title_zh=f"独立样本 {s1} 与 {s2} 共享 {shared_rids} 条完全相同的 Read ID",
                        detail_zh=(
                            f"两个不同 FASTQ 样本 {s1} 与 {s2} 之间出现 {shared_rids} 条完全相同的 Read ID"
                            f"（包含率 {rid_containment:.2%}），强烈提示原始 FASTQ 文件被直接复制或拆分复用。"
                        ),
                        evidence=pair_rec,
                    )
                )

            # Flag exact duplicate complex read sequences (L1)
            if shared_seqs >= 100 and seq_containment >= 0.25:
                findings.append(
                    ForensicFinding(
                        finding_id=f"FQ-SEQ-{i:02d}-{j:02d}",
                        module="fastq_forensics",
                        severity="L1",
                        code="DUPLICATE_READ_SEQUENCES_BETWEEN_SAMPLES",
                        title_zh=f"独立样本 {s1} 与 {s2} 存在大比例完全一致的原始读段序列",
                        detail_zh=(
                            f"剔除低复杂度序列后，{s1} 与 {s2} 共享 {shared_seqs} 条完全相同的读段序列"
                            f"（较小样本包含率 {seq_containment:.2%}），即使改写 Header 或打乱顺序仍可确证同源。"
                        ),
                        evidence=pair_rec,
                    )
                )

            # Flag sourmash MinHash similarity (catches shuffled, subsampled, & trimmed duplicates!)
            if max_c >= containment_l1 or jac >= jaccard_l1:
                findings.append(
                    ForensicFinding(
                        finding_id=f"FQ-SM-{i:02d}-{j:02d}",
                        module="fastq_forensics",
                        severity="L1",
                        code="FASTQ_MINHASH_DUPLICATE",
                        title_zh=f"sourmash k-mer 指纹检出样本 {s1} 与 {s2} 高度重复/重采样（Containment={max_c:.3f}）",
                        detail_zh=(
                            f"基于 sourmash MinHash（k={ksize}, scaled={scaled}）比对，{s1} 与 {s2} 的最大包含率达到 "
                            f"{max_c:.4f}（Jaccard={jac:.4f}），高度确证二者源自同一份测序原始数据（即使经过重采样、打乱、裁剪或重写 Header）。"
                        ),
                        evidence=pair_rec,
                    )
                )
            elif max_c >= containment_l2:
                findings.append(
                    ForensicFinding(
                        finding_id=f"FQ-SM-{i:02d}-{j:02d}",
                        module="fastq_forensics",
                        severity="L2",
                        code="FASTQ_MINHASH_HIGH_OVERLAP",
                        title_zh=f"sourmash k-mer 指纹提示样本 {s1} 与 {s2} 存在异常高重叠（Containment={max_c:.3f}）",
                        detail_zh=(
                            f"{s1} 与 {s2} 的 MinHash 最大包含率为 {max_c:.4f}（Jaccard={jac:.4f}），"
                            "显著高于常规独立样本背景，建议排查交叉污染、部分混样或同源文库复用。"
                        ),
                        evidence=pair_rec,
                    )
                )

    # 3) Persistent Cross-Study Catalog Query & Indexing
    cross_study_hits: List[Dict[str, Any]] = []
    catalog_summary: Dict[str, Any] = {"enabled": False}
    if sig_index_dir is not None and sourmash is not None:
        catalog = SourmashCatalog(Path(sig_index_dir))
        for sid, sig in signatures.items():
            hits = catalog.query_cross_study(
                sig, sample_id=sid, study_id=study_id, min_containment=containment_l2
            )
            for h in hits:
                cross_study_hits.append(h)
                sev = "L1" if h["max_containment"] >= containment_l1 else "L2"
                findings.append(
                    ForensicFinding(
                        finding_id=f"FQ-XSTUDY-{len(cross_study_hits):03d}",
                        module="fastq_forensics",
                        severity=sev,
                        code="CROSS_STUDY_FASTQ_REUSE",
                        title_zh=(
                            f"跨研究查重命中：{sid} 与历史库 {h['matched_study']}/{h['matched_sample']} "
                            f"MinHash 包含率达 {h['max_containment']:.3f}"
                        ),
                        detail_zh=(
                            f"当前研究（{study_id}）样本 {sid} 与持久化签名库中其他研究（{h['matched_study']}）的样本 "
                            f"{h['matched_sample']} 高度匹配（Containment={h['max_containment']:.4f}, Jaccard={h['jaccard']:.4f}），"
                            "提示存在跨论文原始测序数据复用风险。"
                        ),
                        evidence=h,
                    )
                )
            if update_catalog:
                catalog.add_signature(sig, sample_id=sid, study_id=study_id, metadata=sample_meta[sid])
        catalog_summary = {
            "enabled": True,
            "index_dir": str(sig_index_dir),
            "catalog_total_signatures": len(catalog.manifest),
            "cross_study_hits": len(cross_study_hits),
        }

    return {
        "module": "fastq_forensics",
        "generated_at": utc_now_iso(),
        "study_id": study_id,
        "parameters": {
            "max_reads": max_reads,
            "ksize": ksize,
            "scaled": scaled,
            "containment_l1": containment_l1,
            "containment_l2": containment_l2,
        },
        "sample_count": len(sample_ids),
        "sample_profiles": profiles,
        "shared_flowcell_groups": shared_flowcell_groups,
        "pairwise_comparisons": pairwise_details,
        "sourmash_jaccard_matrix": jaccard_matrix,
        "sourmash_containment_matrix": containment_matrix,
        "cross_study_hits": cross_study_hits,
        "catalog_summary": catalog_summary,
        "findings": sort_findings([f.to_dict() for f in findings]),
    }


def _discover_fastqs_in_dir(fastq_dir: Path) -> List[Dict[str, Any]]:
    files = sorted(
        p
        for p in fastq_dir.iterdir()
        if p.is_file() and (p.name.endswith(".fastq") or p.name.endswith(".fq") or p.name.endswith(".fastq.gz") or p.name.endswith(".fq.gz"))
    )
    samples = []
    for p in files:
        name = re.sub(r"\.(?:fastq|fq)(?:\.gz)?$", "", p.name)
        samples.append({"sample_id": name, "fastq_path": str(p)})
    return samples


def main() -> int:
    parser = argparse.ArgumentParser(
        description="FASTQ Header Fingerprinting, Bandwidth-Smart SRA Sampling & sourmash MinHash Forensics (R2)."
    )
    parser.add_argument("--fastq-dir", type=str, help="Directory containing FASTQ/FASTQ.GZ files.")
    parser.add_argument("--manifest", type=str, help="JSON manifest listing samples [{sample_id, fastq_path, year, center, study_id}].")
    parser.add_argument("--srr-list", nargs="*", default=[], help="SRR/ERR/DRR accessions to sample (first N reads) before auditing.")
    parser.add_argument("--sra-out-dir", type=str, default=f"{DEFAULT_TMP_DIR}/sra_samples", help="Directory for sampled SRA FASTQs.")
    parser.add_argument("--sra-method", choices=["auto", "ena_stream", "sratoolkit"], default="auto")
    parser.add_argument("--study-id", type=str, default="study_001")
    parser.add_argument("--max-reads", type=int, default=50000, help="Max reads per FASTQ to sample/analyze (default: 50000).")
    parser.add_argument("--ksize", type=int, default=31, help="sourmash k-mer size (default: 31).")
    parser.add_argument("--scaled", type=int, default=1000, help="sourmash scaled factor (default: 1000).")
    parser.add_argument("--sig-index-dir", type=str, default=DEFAULT_SIG_INDEX_DIR)
    parser.add_argument("--no-update-catalog", action="store_true", help="Do not write new signatures into persistent catalog.")
    parser.add_argument("--out-json", type=str, help="Output JSON report path.")
    args = parser.parse_args()

    samples: List[Dict[str, Any]] = []
    sra_sampling_logs: List[Dict[str, Any]] = []

    if args.manifest:
        samples.extend(json.loads(Path(args.manifest).read_text(encoding="utf-8")))
    if args.fastq_dir:
        samples.extend(_discover_fastqs_in_dir(Path(args.fastq_dir)))
    if args.srr_list:
        for srr in args.srr_list:
            rec = sample_sra_run(srr, Path(args.sra_out_dir), max_reads=args.max_reads, method=args.sra_method)
            sra_sampling_logs.append(rec)
            samples.append({"sample_id": rec["accession"], "fastq_path": rec["output_fastq"]})

    result = audit_fastq_cohort(
        samples=samples,
        study_id=args.study_id,
        max_reads=args.max_reads,
        ksize=args.ksize,
        scaled=args.scaled,
        sig_index_dir=Path(args.sig_index_dir) if args.sig_index_dir else None,
        update_catalog=not args.no_update_catalog,
    )
    if sra_sampling_logs:
        result["sra_sampling_logs"] = sra_sampling_logs

    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out_json:
        out_path = Path(args.out_json)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload, encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

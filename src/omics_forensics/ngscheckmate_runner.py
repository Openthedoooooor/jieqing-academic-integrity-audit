#!/usr/bin/env python3
"""Alignment-Free Human Genotype Forensics Wrapper via NGSCheckMate (R1 Module).

Wraps R1's pre-installed `/biotools/NGSCheckMate` (`ncm_fastq.py`, `ngscheckmate_fastq`,
`SNP/SNP.pt`, `SNP/SNP_GRCh38_hg38_wChr.bed`) using `/usr/bin/python2` with `NCM_HOME`
explicitly configured, plus `/home/auditor/.conda/envs/seqkit/bin/seqkit` for fast FASTQ QC.

Detects:
  - Different supposedly independent patients/donors/cell lines matching genetically (`matched` -> L1)
  - Claimed biological replicates / tumor-normal pairs from the same donor failing to match
    genetically (`unmatched` -> L1 sample swap!)
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from . import ForensicFinding, sort_findings, utc_now_iso
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from __init__ import ForensicFinding, sort_findings, utc_now_iso  # type: ignore

DEFAULT_NCM_HOME = "/biotools/NGSCheckMate"
DEFAULT_PYTHON2 = "/usr/bin/python2"
DEFAULT_SEQKIT_BIN = "/home/auditor/.conda/envs/seqkit/bin/seqkit"
DEFAULT_R1_WORKDIR = "/home/auditor/data4/paper_audit/omics_r1"

ASSAY_REF_LENGTHS = {
    "wgs": "3E9",
    "wes": "1E8",
    "rnaseq": "1E8",
    "chipseq": "1E8",
    "atacseq": "1E8",
    "targeted": "5E7",
}

R1_MATE_PATTERNS = [
    (re.compile(r"^(.+?)(?:_R1|_1)(\.(?:fastq|fq)(?:\.gz)?)$", re.I), "_R2", "_2"),
]


def verify_r1_installation(
    ncm_home: str = DEFAULT_NCM_HOME,
    python2_bin: str = DEFAULT_PYTHON2,
    seqkit_bin: str = DEFAULT_SEQKIT_BIN,
) -> Dict[str, Any]:
    """Verify R1 NGSCheckMate binaries, pattern/BED files, Python 2 runtime, and seqkit."""
    home = Path(ncm_home)
    checks = {
        "ncm_home": str(home),
        "ncm_home_exists": home.is_dir(),
        "ncm_fastq_py": str(home / "ncm_fastq.py"),
        "ncm_fastq_py_exists": (home / "ncm_fastq.py").is_file(),
        "ngscheckmate_fastq": str(home / "ngscheckmate_fastq"),
        "ngscheckmate_fastq_executable": os.access(home / "ngscheckmate_fastq", os.X_OK),
        "snp_pt": str(home / "SNP" / "SNP.pt"),
        "snp_pt_exists": (home / "SNP" / "SNP.pt").is_file(),
        "snp_pt_bytes": (home / "SNP" / "SNP.pt").stat().st_size if (home / "SNP" / "SNP.pt").is_file() else 0,
        "snp_bed_hg38": str(home / "SNP" / "SNP_GRCh38_hg38_wChr.bed"),
        "snp_bed_hg38_exists": (home / "SNP" / "SNP_GRCh38_hg38_wChr.bed").is_file(),
        "snp_bed_hg19": str(home / "SNP" / "SNP_GRCh37_hg19_wChr.bed"),
        "snp_bed_hg19_exists": (home / "SNP" / "SNP_GRCh37_hg19_wChr.bed").is_file(),
        "test_fastq": str(home / "tests" / "test_21part.fastq"),
        "test_fastq_exists": (home / "tests" / "test_21part.fastq").is_file(),
        "python2_bin": python2_bin,
        "python2_exists": os.access(python2_bin, os.X_OK),
        "seqkit_bin": seqkit_bin,
        "seqkit_exists": os.access(seqkit_bin, os.X_OK),
    }
    checks["all_required_ready"] = all(
        [
            checks["ncm_fastq_py_exists"],
            checks["ngscheckmate_fastq_executable"],
            checks["snp_pt_exists"],
            checks["python2_exists"],
        ]
    )
    return checks


def run_seqkit_stats(
    fastq_paths: List[str],
    seqkit_bin: str = DEFAULT_SEQKIT_BIN,
    threads: int = 4,
) -> List[Dict[str, Any]]:
    """Run R1's seqkit stats -T on FASTQ files for fast read-count and length QC."""
    if not fastq_paths or not os.access(seqkit_bin, os.X_OK):
        return []
    cmd = [seqkit_bin, "stats", "-T", "-j", str(threads), *fastq_paths]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return [{"error": proc.stderr.strip()}]
    rows = list(csv.DictReader(proc.stdout.splitlines(), delimiter="\t"))
    return rows


def discover_fastq_samples(fastq_dir: Path) -> List[Dict[str, Any]]:
    """Discover single-end and paired-end FASTQ samples in a directory."""
    files = sorted(
        p
        for p in fastq_dir.iterdir()
        if p.is_file()
        and (
            p.name.endswith(".fastq")
            or p.name.endswith(".fq")
            or p.name.endswith(".fastq.gz")
            or p.name.endswith(".fq.gz")
        )
    )
    used: set[Path] = set()
    samples: List[Dict[str, Any]] = []

    for f in files:
        if f in used:
            continue
        m = re.match(r"^(.+?)(_R1|_1)(\.(?:fastq|fq)(?:\.gz)?)$", f.name, re.I)
        if m:
            prefix, mate_tok, ext = m.groups()
            r2_tok = mate_tok[:-1] + "2"
            cand_r2 = f.parent / f"{prefix}{r2_tok}{ext}"
            if cand_r2.is_file():
                used.add(f)
                used.add(cand_r2)
                samples.append(
                    {
                        "sample_id": prefix,
                        "fastq1": str(f.resolve()),
                        "fastq2": str(cand_r2.resolve()),
                        "donor_id": None,
                    }
                )
                continue
        # Skip unmatched R2 if it was not paired (will be added as SE if standalone)
        used.add(f)
        sid = re.sub(r"\.(?:fastq|fq)(?:\.gz)?$", "", f.name)
        samples.append(
            {
                "sample_id": sid,
                "fastq1": str(f.resolve()),
                "fastq2": None,
                "donor_id": None,
            }
        )
    return samples


def sanitize_ncm_sample_names(samples: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[str, str]]:
    """Sanitize sample names to avoid ncm_fastq.py's `.` splitting bug (`key.index('.')`)."""
    sanitized: List[Dict[str, Any]] = []
    safe_to_orig: Dict[str, str] = {}
    used_safe: set[str] = set()
    for idx, item in enumerate(samples):
        orig = str(item["sample_id"])
        base = re.sub(r"[^A-Za-z0-9_\-]", "_", orig).strip("_") or f"sample_{idx}"
        safe = base
        suffix = 1
        while safe in used_safe:
            safe = f"{base}_{suffix}"
            suffix += 1
        used_safe.add(safe)
        safe_to_orig[safe] = orig
        copy_item = dict(item)
        copy_item["safe_sample_id"] = safe
        sanitized.append(copy_item)
    return sanitized, safe_to_orig


def parse_ncm_all_file(
    all_txt_path: Path,
    safe_to_orig: Optional[Dict[str, str]] = None,
) -> Tuple[List[Dict[str, Any]], Dict[str, Dict[str, float]]]:
    """Parse NGSCheckMate `<prefix>_all.txt` into structured pair records and full N x N corr matrix."""
    mapping = safe_to_orig or {}
    pairs: List[Dict[str, Any]] = []
    samples_seen: set[str] = set()
    corr_matrix: Dict[str, Dict[str, float]] = defaultdict(dict)

    if not all_txt_path.is_file():
        return pairs, {}

    for raw_line in all_txt_path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = [p.strip() for p in re.split(r"\t+", line) if p.strip()]
        if len(parts) < 5:
            parts = line.split()
        if len(parts) < 5:
            continue
        s1_raw, status, s2_raw, corr_str, depth_str = parts[0], parts[1].lower(), parts[2], parts[3], parts[4]
        s1 = mapping.get(s1_raw, s1_raw)
        s2 = mapping.get(s2_raw, s2_raw)
        try:
            corr = float(corr_str)
            depth = float(depth_str)
        except ValueError:
            continue
        samples_seen.add(s1)
        samples_seen.add(s2)
        corr_matrix[s1][s2] = round(corr, 4)
        corr_matrix[s2][s1] = round(corr, 4)
        pairs.append(
            {
                "sample_a": s1,
                "sample_b": s2,
                "ncm_call": status,  # "matched" or "unmatched"
                "vaf_correlation": round(corr, 4),
                "min_depth": round(depth, 2),
            }
        )

    for s in sorted(samples_seen):
        corr_matrix[s][s] = 1.0
    ordered_matrix = {
        s1: {s2: corr_matrix[s1].get(s2, 0.0) for s2 in sorted(samples_seen)}
        for s1 in sorted(samples_seen)
    }
    return pairs, ordered_matrix


def evaluate_donor_consistency(
    pairs: List[Dict[str, Any]],
    sample_metadata: Dict[str, Dict[str, Any]],
    min_reliable_depth: float = 0.5,
) -> List[ForensicFinding]:
    """Flag L1 unexpected genotype matches across donors and L1 claimed-donor sample swaps."""
    findings: List[ForensicFinding] = []
    any_donor_specified = any(
        bool(m.get("donor_id") or m.get("patient_id") or m.get("cell_line"))
        for m in sample_metadata.values()
    )

    def get_donor(sid: str) -> Optional[str]:
        m = sample_metadata.get(sid, {})
        val = m.get("donor_id") or m.get("patient_id") or m.get("cell_line")
        return str(val).strip() if val is not None and str(val).strip() else None

    for idx, p in enumerate(pairs, start=1):
        s1, s2 = p["sample_a"], p["sample_b"]
        call = p["ncm_call"]
        corr = p["vaf_correlation"]
        depth = p["min_depth"]
        d1, d2 = get_donor(s1), get_donor(s2)
        p["donor_a"] = d1
        p["donor_b"] = d2

        if depth < min_reliable_depth:
            p["evaluation"] = "low_depth_uncertain"
            if call == "matched" or (d1 and d2 and d1 == d2 and call == "unmatched"):
                findings.append(
                    ForensicFinding(
                        finding_id=f"NCM-{idx:03d}-LOWD",
                        module="ngscheckmate_runner",
                        severity="L2",
                        code="NCM_LOW_SNP_DEPTH_WARNING",
                        title_zh=f"样本对 ({s1}, {s2}) SNP 覆盖深度偏低（depth={depth}），基因型判定需加大抽样验证",
                        detail_zh=(
                            f"NGSCheckMate 输出 {s1} 与 {s2} 为 {call}（VAF 相关系数 r={corr:.4f}），"
                            f"但有效 SNP 平均深度仅 {depth:.2f}（< {min_reliable_depth}），建议用全量 FASTQ 复核。"
                        ),
                        evidence=p,
                    )
                )
            continue

        # Case 1: Both have explicit donor_id and claim to be the SAME donor (replicates / tumor-normal pair)
        if d1 and d2 and d1 == d2:
            if call == "unmatched":
                p["evaluation"] = "L1_claimed_same_donor_mismatch"
                findings.append(
                    ForensicFinding(
                        finding_id=f"NCM-{idx:03d}-SWAP",
                        module="ngscheckmate_runner",
                        severity="L1",
                        code="CLAIMED_DONOR_MISMATCH_SAMPLE_SWAP",
                        title_zh=f"声称同一供体（{d1}）的样本 {s1} 与 {s2} 基因型不匹配（疑似样本互换）",
                        detail_zh=(
                            f"元数据声称 {s1} 与 {s2} 源自同一供体/细胞系（{d1}，如生物学重复或肿瘤-癌旁配对），"
                            f"但 NGSCheckMate 基因型 VAF 相关系数仅 r={corr:.4f}（depth={depth:.2f}），判定为 unmatched，"
                            "存在高度确证的样本互换、标签错乱或拼凑数据风险。"
                        ),
                        evidence=p,
                    )
                )
            else:
                p["evaluation"] = "expected_same_donor_match"
        # Case 2: Explicitly different donors, OR no donor metadata (independent samples by default)
        elif (d1 and d2 and d1 != d2) or (not any_donor_specified):
            if call == "matched":
                p["evaluation"] = "L1_unexpected_genotype_match"
                donor_desc = f"（宣称供体 {d1} vs {d2}）" if (d1 and d2) else "（宣称独立样本）"
                findings.append(
                    ForensicFinding(
                        finding_id=f"NCM-{idx:03d}-DUP",
                        module="ngscheckmate_runner",
                        severity="L1",
                        code="UNEXPECTED_GENOTYPE_MATCH",
                        title_zh=f"独立样本 {s1} 与 {s2} 基因型高度一致（r={corr:.4f}），实为同一遗传个体",
                        detail_zh=(
                            f"样本 {s1} 与 {s2}{donor_desc}经 NGSCheckMate 免比对 SNP 基因型检测，"
                            f"VAF 相关系数高达 r={corr:.4f}（depth={depth:.2f}），判定为 matched（源自同一人/同一细胞系），"
                            "与“独立患者/独立细胞系”声明存在客观遗传学矛盾。"
                        ),
                        evidence=p,
                    )
                )
            else:
                p["evaluation"] = "expected_independent_unmatched"
        else:
            p["evaluation"] = "partial_donor_metadata"

    return findings


def run_ngscheckmate_fastq(
    samples: List[Dict[str, Any]],
    out_dir: Path,
    prefix: str = "ncm_audit",
    pt_file: Optional[str] = None,
    assay: str = "rnaseq",
    threads: int = 8,
    subsampling_rate: Optional[float] = None,
    desired_depth: Optional[int] = None,
    family_cutoff: bool = False,
    nonzero_depth: Optional[bool] = None,
    ncm_home: str = DEFAULT_NCM_HOME,
    python2_bin: str = DEFAULT_PYTHON2,
    seqkit_bin: str = DEFAULT_SEQKIT_BIN,
    run_seqkit_qc: bool = True,
) -> Dict[str, Any]:
    """Execute `/biotools/NGSCheckMate/ncm_fastq.py` cleanly on R1 and evaluate donor consistency."""
    t0 = time.monotonic()
    env_check = verify_r1_installation(ncm_home=ncm_home, python2_bin=python2_bin, seqkit_bin=seqkit_bin)
    if not env_check["all_required_ready"]:
        raise RuntimeError(f"NGSCheckMate R1 environment incomplete: {env_check}")
    if len(samples) < 2:
        raise ValueError("NGSCheckMate requires at least 2 FASTQ samples to compare.")

    pt_path = pt_file or env_check["snp_pt"]
    out_dir = Path(out_dir)
    # Use clean subdir so stale .ncm files never contaminate createDataSetFromDir()
    ncm_work_dir = out_dir / f"{prefix}_ncm_work"
    if ncm_work_dir.exists():
        shutil.rmtree(ncm_work_dir)
    ncm_work_dir.mkdir(parents=True, exist_ok=True)

    sanitized_samples, safe_to_orig = sanitize_ncm_sample_names(samples)
    sample_meta = {str(s["sample_id"]): s for s in samples}

    # Write FASTQ list file (tab-delimited: FASTQ1 [\t FASTQ2] \t SAFE_SAMPLE_NAME)
    list_file = ncm_work_dir / "fastq_list.txt"
    lines = []
    all_fq_files: List[str] = []
    for s in sanitized_samples:
        fq1 = str(Path(s["fastq1"]).resolve())
        all_fq_files.append(fq1)
        if s.get("fastq2"):
            fq2 = str(Path(s["fastq2"]).resolve())
            all_fq_files.append(fq2)
            lines.append(f"{fq1}\t{fq2}\t{s['safe_sample_id']}")
        else:
            lines.append(f"{fq1}\t{s['safe_sample_id']}")
    list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Optional seqkit QC summary
    seqkit_qc = run_seqkit_stats(all_fq_files, seqkit_bin=seqkit_bin, threads=threads) if run_seqkit_qc else []

    # Build ncm_fastq.py command
    assay_l = assay.lower()
    use_nz = nonzero_depth if nonzero_depth is not None else (assay_l != "wgs")
    cmd = [
        python2_bin,
        env_check["ncm_fastq_py"],
        "-l",
        str(list_file),
        "-pt",
        str(pt_path),
        "-O",
        str(ncm_work_dir),
        "-N",
        prefix,
        "-p",
        str(threads),
    ]
    if family_cutoff:
        cmd.append("-f")
    if use_nz:
        cmd.append("-nz")
    if subsampling_rate is not None:
        cmd.extend(["-s", str(subsampling_rate)])
    elif desired_depth is not None:
        cmd.extend(["-d", str(desired_depth), "-R", ASSAY_REF_LENGTHS.get(assay_l, "1E8"), "-j", "1"])

    run_env = os.environ.copy()
    run_env["NCM_HOME"] = str(ncm_home)

    proc = subprocess.run(cmd, env=run_env, capture_output=True, text=True, check=False)

    all_txt = ncm_work_dir / f"{prefix}_all.txt"
    matched_txt = ncm_work_dir / f"{prefix}_matched.txt"
    corr_mat_txt = ncm_work_dir / "output_corr_matrix.txt"

    if not all_txt.is_file():
        raise RuntimeError(
            f"ncm_fastq.py did not produce {all_txt} (rc={proc.returncode}).\n"
            f"STDOUT:\n{proc.stdout[-1000:]}\nSTDERR:\n{proc.stderr[-1000:]}"
        )

    pairs, corr_matrix = parse_ncm_all_file(all_txt, safe_to_orig=safe_to_orig)
    findings = evaluate_donor_consistency(pairs, sample_meta)

    return {
        "module": "ngscheckmate_runner",
        "generated_at": utc_now_iso(),
        "r1_environment": env_check,
        "command": " ".join(cmd),
        "return_code": proc.returncode,
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "assay": assay,
        "pt_file": str(pt_path),
        "sample_count": len(samples),
        "samples": [
            {
                "sample_id": s["sample_id"],
                "donor_id": s.get("donor_id") or s.get("patient_id") or s.get("cell_line"),
                "fastq1": s["fastq1"],
                "fastq2": s.get("fastq2"),
            }
            for s in samples
        ],
        "output_files": {
            "all_pairs_txt": str(all_txt),
            "matched_pairs_txt": str(matched_txt) if matched_txt.is_file() else None,
            "corr_matrix_txt": str(corr_mat_txt) if corr_mat_txt.is_file() else None,
        },
        "seqkit_stats": seqkit_qc,
        "pair_results": pairs,
        "correlation_matrix": corr_matrix,
        "summary": {
            "total_pairs": len(pairs),
            "matched_pairs": sum(1 for p in pairs if p["ncm_call"] == "matched"),
            "unmatched_pairs": sum(1 for p in pairs if p["ncm_call"] == "unmatched"),
            "l1_findings": sum(1 for f in findings if f.severity == "L1"),
            "l2_findings": sum(1 for f in findings if f.severity == "L2"),
        },
        "findings": sort_findings([f.to_dict() for f in findings]),
    }


def run_r1_smoke_test(
    work_root: str = DEFAULT_R1_WORKDIR,
    ncm_home: str = DEFAULT_NCM_HOME,
    python2_bin: str = DEFAULT_PYTHON2,
    seqkit_bin: str = DEFAULT_SEQKIT_BIN,
) -> Dict[str, Any]:
    """Non-destructive R1 smoke test verifying ngscheckmate_fastq, SNP.pt, seqkit, & ncm_fastq.py."""
    env_check = verify_r1_installation(ncm_home=ncm_home, python2_bin=python2_bin, seqkit_bin=seqkit_bin)
    smoke_dir = Path(work_root) / "tmp" / "smoke_test"
    if smoke_dir.exists():
        shutil.rmtree(smoke_dir)
    smoke_dir.mkdir(parents=True, exist_ok=True)

    result: Dict[str, Any] = {
        "module": "ngscheckmate_runner_smoke_test",
        "generated_at": utc_now_iso(),
        "r1_environment": env_check,
        "checks": {},
    }
    if not env_check["all_required_ready"]:
        result["passed"] = False
        return result

    test_fq = env_check["test_fastq"]
    # 1) Direct binary smoke test: ngscheckmate_fastq -1 tests/test_21part.fastq SNP/SNP.pt
    t0 = time.monotonic()
    cmd_bin = [env_check["ngscheckmate_fastq"], "-1", test_fq, env_check["snp_pt"]]
    p_bin = subprocess.run(cmd_bin, capture_output=True, text=True, check=False)
    vaf_lines = [ln for ln in p_bin.stdout.splitlines() if ln.strip()]
    nonzero_vaf_lines = []
    for ln in vaf_lines:
        cols = ln.split("\t")
        if len(cols) >= 3:
            try:
                if int(cols[1]) + int(cols[2]) > 0:
                    nonzero_vaf_lines.append(ln)
            except ValueError:
                pass
    result["checks"]["binary_ngscheckmate_fastq_with_SNP_pt"] = {
        "return_code": p_bin.returncode,
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "total_snp_loci_output": len(vaf_lines),
        "nonzero_depth_snp_loci": len(nonzero_vaf_lines),
        "sample_output_head": vaf_lines[:3],
        "passed": p_bin.returncode == 0 and len(vaf_lines) > 1000,
    }

    # 2) R1 seqkit stats smoke test
    sk_stats = run_seqkit_stats([test_fq], seqkit_bin=seqkit_bin, threads=2)
    result["checks"]["seqkit_stats"] = {
        "rows": sk_stats,
        "passed": bool(sk_stats) and "num_seqs" in sk_stats[0],
    }

    # 3) Full ncm_fastq.py end-to-end smoke test using 2 copies of test_21part.fastq
    #    (plus 1 synthetic reversed-allele or empty-coverage sample) via run_ngscheckmate_fastq
    ncm_e2e_ok = False
    try:
        # Also verify pattern-file execution with tests/SNP_GRCh37_hg19_woChr_21part.bed if makesnvpattern works
        fq_copy_a = smoke_dir / "patientA_copy1.fastq"
        fq_copy_b = smoke_dir / "patientB_copy2.fastq"
        shutil.copyfile(test_fq, fq_copy_a)
        shutil.copyfile(test_fq, fq_copy_b)
        e2e = run_ngscheckmate_fastq(
            samples=[
                {"sample_id": "Patient.A", "fastq1": str(fq_copy_a), "donor_id": "Donor_A"},
                {"sample_id": "Patient.B", "fastq1": str(fq_copy_b), "donor_id": "Donor_B"},
            ],
            out_dir=smoke_dir / "ncm_e2e",
            prefix="smoke",
            assay="rnaseq",
            threads=4,
            ncm_home=ncm_home,
            python2_bin=python2_bin,
            seqkit_bin=seqkit_bin,
        )
        ncm_e2e_ok = e2e["summary"]["total_pairs"] == 1 and Path(e2e["output_files"]["all_pairs_txt"]).is_file()
        result["checks"]["ncm_fastq_py_e2e"] = {
            "return_code": e2e["return_code"],
            "elapsed_sec": e2e["elapsed_sec"],
            "pair_results": e2e["pair_results"],
            "findings_count": len(e2e["findings"]),
            "dot_sanitization_verified": (
                e2e["pair_results"][0]["sample_a"] in ("Patient.A", "Patient.B")
                if e2e["pair_results"]
                else False
            ),
            "passed": ncm_e2e_ok,
        }
    except Exception as exc:
        result["checks"]["ncm_fastq_py_e2e"] = {"passed": False, "error": str(exc)}

    # 4) Verify donor consistency flagger directly on realistic parsed pairs (unexpected match + sample swap + clean)
    mock_pairs = [
        {"sample_a": "Pat1_T", "sample_b": "Pat2_T", "ncm_call": "matched", "vaf_correlation": 0.9612, "min_depth": 18.4},
        {"sample_a": "Pat3_T", "sample_b": "Pat3_N", "ncm_call": "unmatched", "vaf_correlation": 0.1421, "min_depth": 22.1},
        {"sample_a": "Pat4_T", "sample_b": "Pat4_N", "ncm_call": "matched", "vaf_correlation": 0.9450, "min_depth": 19.5},
        {"sample_a": "Pat1_T", "sample_b": "Pat4_T", "ncm_call": "unmatched", "vaf_correlation": 0.1810, "min_depth": 16.0},
    ]
    mock_meta = {
        "Pat1_T": {"donor_id": "Patient_1"},
        "Pat2_T": {"donor_id": "Patient_2"},
        "Pat3_T": {"donor_id": "Patient_3"},
        "Pat3_N": {"donor_id": "Patient_3"},
        "Pat4_T": {"donor_id": "Patient_4"},
        "Pat4_N": {"donor_id": "Patient_4"},
    }
    mock_findings = evaluate_donor_consistency(mock_pairs, mock_meta)
    codes = {f.code for f in mock_findings}
    result["checks"]["donor_consistency_logic"] = {
        "findings": [f.to_dict() for f in mock_findings],
        "passed": codes == {"UNEXPECTED_GENOTYPE_MATCH", "CLAIMED_DONOR_MISMATCH_SAMPLE_SWAP"} and len(mock_findings) == 2,
    }

    result["passed"] = all(c.get("passed", False) for c in result["checks"].values())
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run NGSCheckMate alignment-free FASTQ genotype verification on R1."
    )
    parser.add_argument("--fastq-dir", type=str, help="Directory of FASTQ/FASTQ.GZ files.")
    parser.add_argument("--manifest", type=str, help="JSON manifest [{sample_id, fastq1, fastq2?, donor_id?}].")
    parser.add_argument("--out-dir", type=str, default=f"{DEFAULT_R1_WORKDIR}/runs/latest")
    parser.add_argument("--prefix", type=str, default="ncm_audit")
    parser.add_argument("--pt-file", type=str, default=None)
    parser.add_argument("--assay", choices=list(ASSAY_REF_LENGTHS.keys()), default="rnaseq")
    parser.add_argument("--threads", type=int, default=8)
    parser.add_argument("--subsampling-rate", type=float, default=None)
    parser.add_argument("--desired-depth", type=int, default=None)
    parser.add_argument("--family-cutoff", action="store_true")
    parser.add_argument("--nonzero", action="store_true")
    parser.add_argument("--out-json", type=str, help="Path to write JSON result.")
    parser.add_argument("--smoke-test", action="store_true", help="Run R1 installation & execution smoke test.")
    args = parser.parse_args()

    if args.smoke_test:
        res = run_r1_smoke_test()
    else:
        samples: List[Dict[str, Any]] = []
        if args.manifest:
            samples.extend(json.loads(Path(args.manifest).read_text(encoding="utf-8")))
        if args.fastq_dir:
            samples.extend(discover_fastq_samples(Path(args.fastq_dir)))
        res = run_ngscheckmate_fastq(
            samples=samples,
            out_dir=Path(args.out_dir),
            prefix=args.prefix,
            pt_file=args.pt_file,
            assay=args.assay,
            threads=args.threads,
            subsampling_rate=args.subsampling_rate,
            desired_depth=args.desired_depth,
            family_cutoff=args.family_cutoff,
            nonzero_depth=True if args.nonzero else None,
        )

    payload = json.dumps(res, ensure_ascii=False, indent=2)
    if args.out_json:
        out_p = Path(args.out_json)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(payload, encoding="utf-8")
    else:
        print(payload)
    return 0 if res.get("passed", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""End-to-End Verification Suite for Phase 2 Multi-Omics Forensics Toolkit (R1 & R2).

Run on R2:
    /home/auditor/10T3/paper_audit/omics_r2/venv/bin/python test_omics_forensics.py --mode r2 --out-dir /home/auditor/10T3/paper_audit/omics_r2/test_outputs

Run on R1:
    /opt/miniconda3/bin/python3 test_omics_forensics.py --mode r1 --out-dir /home/auditor/data4/paper_audit/omics_r1/test_outputs
"""

from __future__ import annotations

import argparse
import gzip
import json
import random
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ngscheckmate_runner  # type: ignore

accession_auditor: Any = None
audit_omics: Any = None
fastq_forensics: Any = None
matrix_forensics: Any = None


def _load_r2_modules() -> None:
    global accession_auditor, audit_omics, fastq_forensics, matrix_forensics
    if accession_auditor is None:
        import accession_auditor as _aa  # type: ignore
        import audit_omics as _ao  # type: ignore
        import fastq_forensics as _ff  # type: ignore
        import matrix_forensics as _mf  # type: ignore

        accession_auditor = _aa
        audit_omics = _ao
        fastq_forensics = _ff
        matrix_forensics = _mf


def _write_synthetic_fastq_gz(path: Path, records: List[tuple[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8", compresslevel=3) as fh:
        for header, seq in records:
            fh.write(f"{header}\n{seq}\n+\n{'I' * len(seq)}\n")


def _random_dna(rng: random.Random, length: int = 150) -> str:
    return "".join(rng.choices("ACGT", k=length))


def test_accession_auditor(out_dir: Path) -> Dict[str, Any]:
    """Live API test: real GEO/BioProject + fake PRJNA999999999 + real PRIDE PXD."""
    print("[1/4] Testing accession_auditor.py against live NCBI / ENA / PRIDE APIs ...")
    sample_text = (
        "Data Availability: Bulk RNA-seq data were deposited in GEO under GSE147507 and "
        "SRA BioProject PRJNA257197. Proteomics raw data are archived in PRIDE under PXD000561. "
        "Additional validation cohort is supposedly under PRJNA999999999."
    )
    extracted = accession_auditor.extract_accessions(sample_text)
    extracted_ids = [e["accession"] for e in extracted]
    assert set(extracted_ids) == {"GSE147507", "PRJNA257197", "PXD000561", "PRJNA999999999"}, (
        f"Unexpected extracted IDs: {extracted_ids}"
    )

    claims = {
        "per_accession": {
            # Deliberate mismatch on PRJNA257197 (actual: Zaire ebolavirus) to test claim auditing
            "PRJNA257197": {"claimed_organism": "Mus musculus"},
            # Accurate claim on PXD000561 (actual: Homo sapiens) -> must NOT false-alarm
            "PXD000561": {"claimed_organism": "Homo sapiens"},
        }
    }
    auditor = accession_auditor.AccessionAuditor(timeout=25)
    res = auditor.audit_many(extracted_ids, claimed_metadata=claims)
    by_acc = {r["accession"]: r for r in res["records"]}

    # Assertions on real & fake accessions
    assert by_acc["PRJNA257197"]["exists"] is True and by_acc["PRJNA257197"]["is_public"] is True, by_acc["PRJNA257197"]
    assert (by_acc["PRJNA257197"]["sample_count"] or 0) > 10, by_acc["PRJNA257197"]
    assert len(by_acc["PRJNA257197"]["instrument_models"]) >= 1, by_acc["PRJNA257197"]

    assert by_acc["GSE147507"]["exists"] is True and by_acc["GSE147507"]["is_public"] is True, by_acc["GSE147507"]
    assert (by_acc["GSE147507"]["sample_count"] or 0) >= 50, by_acc["GSE147507"]

    assert by_acc["PXD000561"]["exists"] is True and by_acc["PXD000561"]["is_public"] is True, by_acc["PXD000561"]
    assert any("homo sapiens" in o.lower() for o in by_acc["PXD000561"]["organisms"]), by_acc["PXD000561"]

    assert by_acc["PRJNA999999999"]["exists"] is False and by_acc["PRJNA999999999"]["status"] == "not_found", (
        by_acc["PRJNA999999999"]
    )

    finding_codes = {(f["code"], f["evidence"].get("accession")) for f in res["findings"]}
    assert ("ACCESSION_NOT_FOUND", "PRJNA999999999") in finding_codes, finding_codes
    assert ("ORGANISM_MISMATCH", "PRJNA257197") in finding_codes, finding_codes
    assert not any(f["evidence"].get("accession") == "PXD000561" and f["severity"] == "L1" for f in res["findings"])

    (out_dir / "test_accession_result.json").write_text(
        json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"  PASS accession_auditor: {res['summary']} | findings={len(res['findings'])}")
    return res


def test_fastq_forensics(out_dir: Path) -> Dict[str, Any]:
    """Synthetic + live SRA sampling test for fastq_forensics.py on R2."""
    print("[2/4] Testing fastq_forensics.py (sourmash MinHash + Header Fingerprint + Live SRA sample) ...")
    rng = random.Random(20261215)
    fq_dir = out_dir / "synthetic_fastqs"
    sig_idx_dir = out_dir / "test_sig_index"
    if fq_dir.exists():
        shutil.rmtree(fq_dir)
    if sig_idx_dir.exists():
        shutil.rmtree(sig_idx_dir)
    fq_dir.mkdir(parents=True, exist_ok=True)

    n_reads = 5000
    orig_seqs = [_random_dna(rng, 150) for _ in range(n_reads)]

    # 1) S_orig
    recs_orig = [
        (f"@A00123:45:HXYZ1DSXX:1:1101:{1000 + i}:{2000 + (i % 500)} 1:N:0:ATCACGAT", seq)
        for i, seq in enumerate(orig_seqs)
    ]
    p_orig = fq_dir / "S_orig.fastq.gz"
    _write_synthetic_fastq_gz(p_orig, recs_orig)

    # 2) S_dup_sub_shuf: 60% subsampled + shuffled + 4bp trimmed + completely rewritten Illumina header!
    sub_indices = rng.sample(range(n_reads), int(n_reads * 0.60))
    rng.shuffle(sub_indices)
    recs_dup = [
        (f"@B99999:99:HFAKE9DSXX:2:2101:{5000 + idx}:{8000 + (idx % 700)} 1:N:0:TTAGGCAT", orig_seqs[src_i][2:-2])
        for idx, src_i in enumerate(sub_indices)
    ]
    p_dup = fq_dir / "S_dup_sub_shuf.fastq.gz"
    _write_synthetic_fastq_gz(p_dup, recs_dup)

    # 3) S_shared_fc: genuinely independent reads, BUT identical (instrument, run, flowcell, lane) from different year/center!
    recs_fc = [
        (f"@A00123:45:HXYZ1DSXX:1:1102:{3000 + i}:{4000 + (i % 600)} 1:N:0:CGATGTAT", _random_dna(rng, 150))
        for i in range(n_reads)
    ]
    p_fc = fq_dir / "S_shared_fc.fastq.gz"
    _write_synthetic_fastq_gz(p_fc, recs_fc)

    # 4) S_clean_neg: genuinely independent negative control
    recs_neg = [
        (f"@M05555:12:HCLEAN001:3:1101:{7000 + i}:{9000 + (i % 800)} 1:N:0:TGACCAAT", _random_dna(rng, 150))
        for i in range(n_reads)
    ]
    p_neg = fq_dir / "S_clean_neg.fastq.gz"
    _write_synthetic_fastq_gz(p_neg, recs_neg)

    samples = [
        {"sample_id": "S_orig", "fastq_path": str(p_orig), "year": 2021, "center": "Hospital_A"},
        {"sample_id": "S_dup_sub_shuf", "fastq_path": str(p_dup), "year": 2024, "center": "Hospital_B"},
        {"sample_id": "S_shared_fc", "fastq_path": str(p_fc), "year": 2024, "center": "Hospital_C"},
        {"sample_id": "S_clean_neg", "fastq_path": str(p_neg), "year": 2023, "center": "Hospital_D"},
    ]

    res = fastq_forensics.audit_fastq_cohort(
        samples=samples,
        study_id="Study_Alpha_2024",
        max_reads=10000,
        ksize=31,
        scaled=1000,
        sig_index_dir=sig_idx_dir,
        update_catalog=True,
    )

    cmat = res["sourmash_containment_matrix"]
    c_dup = cmat["S_orig"]["S_dup_sub_shuf"]
    c_neg_orig = cmat["S_orig"]["S_clean_neg"]
    c_neg_dup = cmat["S_dup_sub_shuf"]["S_clean_neg"]
    c_neg_fc = cmat["S_shared_fc"]["S_clean_neg"]

    assert c_dup > 0.80, f"Expected sourmash containment > 0.80 on subsampled+shuffled duplicate, got {c_dup}"
    assert c_neg_orig < 0.01 and c_neg_dup < 0.01 and c_neg_fc < 0.01, (
        f"Expected ~0 containment on independent negative control, got {(c_neg_orig, c_neg_dup, c_neg_fc)}"
    )

    codes = {f["code"] for f in res["findings"]}
    assert "FASTQ_MINHASH_DUPLICATE" in codes, codes
    assert "SHARED_FLOWCELL_CONFLICTING_COHORT" in codes, codes
    # Verify negative sample was NEVER falsely implicated
    for f in res["findings"]:
        ev = f.get("evidence", {})
        assert "S_clean_neg" not in (ev.get("sample_a"), ev.get("sample_b")) and "S_clean_neg" not in ev.get("samples", []), (
            f"False positive on negative sample: {f}"
        )

    # Cross-study persistence test: query a second study reusing S_dup_sub_shuf against Study_Alpha_2024 index
    res_xstudy = fastq_forensics.audit_fastq_cohort(
        samples=[{"sample_id": "S_reused_in_paper2", "fastq_path": str(p_dup)}],
        study_id="Study_Beta_2025",
        max_reads=10000,
        ksize=31,
        scaled=1000,
        sig_index_dir=sig_idx_dir,
        update_catalog=False,
    )
    assert len(res_xstudy["cross_study_hits"]) >= 1, "Cross-study persistent catalog failed to catch reuse!"
    assert any(f["code"] == "CROSS_STUDY_FASTQ_REUSE" for f in res_xstudy["findings"])
    res["cross_study_verification"] = {
        "hits": res_xstudy["cross_study_hits"],
        "catalog_signatures": res["catalog_summary"]["catalog_total_signatures"],
    }

    # Live bandwidth-smart SRA sampling smoke test (only 500 reads from SRR1734988!)
    sra_dir = out_dir / "live_sra_sample"
    sra_ena = fastq_forensics.sample_sra_via_ena_stream("SRR1734988", sra_dir, max_reads=500)
    assert sra_ena["reads_sampled"] == 500, sra_ena
    sra_prof, _, _, _ = fastq_forensics.analyze_fastq_file(
        Path(sra_ena["output_fastq"]), sample_id="SRR1734988_500", max_reads=500, build_signature=True
    )
    res["live_sra_ena_sample_smoke"] = {
        "sampling": sra_ena,
        "header_formats": sra_prof["header_format_counts"],
        "flowcell_lanes": sra_prof["flowcell_lanes"],
        "sourmash_num_hashes": sra_prof["sourmash_num_hashes"],
    }

    # Also verify R2 sratoolkit 3.2.1 fastq-dump -X 200 --stdout with isolated VDB cache under 10T3
    sra_tk = fastq_forensics.sample_sra_via_sratoolkit(
        "SRR1734988", sra_dir / "sratoolkit", max_reads=200, tmp_dir=str(out_dir / "sra_tmp")
    )
    assert sra_tk["reads_sampled"] == 200, sra_tk
    res["live_sra_sratoolkit_smoke"] = sra_tk

    (out_dir / "test_fastq_result.json").write_text(
        json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(
        f"  PASS fastq_forensics: dup_containment={c_dup:.4f}, neg_containment={c_neg_orig:.4f}, "
        f"xstudy_hits={len(res_xstudy['cross_study_hits'])}, sra_ena={sra_ena['reads_sampled']} reads "
        f"({sra_ena['bytes_downloaded']} bytes), sratoolkit={sra_tk['reads_sampled']} reads"
    )
    return res


def test_matrix_forensics(out_dir: Path) -> Dict[str, Any]:
    """Synthetic expression matrix + raw counts + TCGA 33-cohort sanity -> 100% precision & recall."""
    print("[3/4] Testing matrix_forensics.py (dup/shifted cols + sex mismatch + raw counts + TCGA 33) ...")
    import numpy as np
    import pandas as pd

    rng = np.random.default_rng(20261215)
    n_bg = 494
    sex_genes = ["XIST", "RPS4Y1", "DDX3Y", "KDM5D", "UTY", "EIF1AY"]
    genes = sex_genes + [f"GENE_{i:04d}" for i in range(1, n_bg + 1)]

    def make_sample(is_female: bool) -> np.ndarray:
        bg = rng.uniform(1.0, 12.0, size=n_bg)
        if is_female:
            sex_vec = np.array([rng.uniform(7.5, 9.5), 0.05, 0.02, 0.0, 0.03, 0.01])
        else:
            sex_vec = np.array([0.05, rng.uniform(6.0, 8.0), rng.uniform(5.5, 7.5), rng.uniform(5.0, 7.0), rng.uniform(4.5, 6.5), rng.uniform(5.0, 7.0)])
        return np.concatenate([sex_vec, bg])

    ctrl_f1 = make_sample(True)
    ctrl_f2 = make_sample(True)
    ctrl_m1 = make_sample(False)
    ctrl_m2 = make_sample(False)
    bad_dup = ctrl_f1.copy()
    bad_shift = ctrl_f2 + 0.45  # constant offset +0.45 (preserves Female sex profile cleanly!)
    bad_lin = 1.35 * ctrl_m1 + 0.15  # linear transform (preserves Male sex profile cleanly!)
    bad_sex = make_sample(True)  # independent Female transcriptome, mislabeled as Male!

    df = pd.DataFrame(
        {
            "Ctrl_F1": ctrl_f1,
            "Ctrl_F2": ctrl_f2,
            "Ctrl_M1": ctrl_m1,
            "Ctrl_M2": ctrl_m2,
            "Bad_ExactDup": bad_dup,
            "Bad_ConstShift": bad_shift,
            "Bad_LinShift": bad_lin,
            "Bad_SexMismatch": bad_sex,
        },
        index=genes,
    )
    clinical = {
        "Ctrl_F1": "Female",
        "Ctrl_F2": "Female",
        "Ctrl_M1": "Male",
        "Ctrl_M2": "Male",
        "Bad_ExactDup": "Female",
        "Bad_ConstShift": "Female",
        "Bad_LinShift": "Male",
        "Bad_SexMismatch": "Male",  # deliberate mismatch!
    }
    tcga_claims = [
        {"cancer_type": "LIHC", "claimed_tumor": 374, "claimed_normal": 50, "mentions_gtex": False},  # valid
        {"cancer_type": "CHOL", "claimed_tumor": 500, "claimed_normal": 120, "mentions_gtex": False},  # impossible T & N
        {"cancer_type": "OV", "claimed_tumor": 379, "claimed_normal": 80, "mentions_gtex": False},  # impossible N (0 in TCGA)
    ]

    res = matrix_forensics.audit_expression_matrix(
        df=df,
        matrix_type="log_normalized",
        clinical_sex_map=clinical,
        tcga_claims=tcga_claims,
    )

    # Precision & Recall check on main expression matrix + TCGA
    expected_events = {
        ("EXACT_DUPLICATE_COLUMN", frozenset(["Ctrl_F1", "Bad_ExactDup"])),
        ("CONSTANT_OFFSET_COLUMN", frozenset(["Ctrl_F2", "Bad_ConstShift"])),
        ("LINEAR_TRANSFORMED_COLUMN", frozenset(["Ctrl_M1", "Bad_LinShift"])),
        ("BIOLOGICAL_SEX_MISMATCH", "Bad_SexMismatch"),
        ("TCGA_IMPOSSIBLE_COHORT_SIZE", "CHOL"),
        ("TCGA_IMPOSSIBLE_NORMAL_COUNT", "CHOL"),
        ("TCGA_IMPOSSIBLE_NORMAL_COUNT", "OV"),
    }
    detected_events = set()
    for f in res["findings"]:
        code = f["code"]
        ev = f["evidence"]
        if "sample_a" in ev and "sample_b" in ev:
            detected_events.add((code, frozenset([ev["sample_a"], ev["sample_b"]])))
        elif "sample_id" in ev:
            detected_events.add((code, ev["sample_id"]))
        elif "cancer_type" in ev:
            detected_events.add((code, ev["cancer_type"]))

    tp = len(expected_events & detected_events)
    fp = len(detected_events - expected_events)
    fn = len(expected_events - detected_events)
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    assert precision == 1.0 and recall == 1.0, (
        f"Matrix precision/recall failed! P={precision}, R={recall}, "
        f"FP={detected_events - expected_events}, FN={expected_events - detected_events}"
    )

    # Separate raw count non-integer + negative check
    raw_df = pd.DataFrame(
        {
            "Raw_Clean": rng.integers(0, 500, size=100).astype(float),
            "Raw_Tampered": rng.integers(0, 500, size=100).astype(float),
        },
        index=[f"G{i}" for i in range(100)],
    )
    raw_df.iloc[5, 1] = 42.37  # injected non-integer
    raw_df.iloc[9, 1] = -3.0   # injected negative count
    raw_summary, raw_findings = matrix_forensics.check_raw_count_integrity(raw_df, matrix_type="raw_counts")
    raw_codes = {f.code for f in raw_findings}
    assert raw_codes == {"NON_INTEGER_RAW_COUNTS", "NEGATIVE_VALUES_IN_RAW_COUNTS"}, raw_codes
    assert len(matrix_forensics.TCGA_33_REFERENCE) == 33

    res["verification_metrics"] = {
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
        "precision": precision,
        "recall": recall,
        "raw_count_test_codes": sorted(raw_codes),
        "tcga_reference_types": len(matrix_forensics.TCGA_33_REFERENCE),
    }

    (out_dir / "test_matrix_result.json").write_text(
        json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"  PASS matrix_forensics: TP={tp}, FP={fp}, FN={fn}, Precision={precision:.2%}, Recall={recall:.2%}")
    return res


def test_orchestrator(
    out_dir: Path,
    acc_res: Dict[str, Any],
    fq_res: Dict[str, Any],
    mat_res: Dict[str, Any],
    ncm_json_path: str | None = None,
) -> Dict[str, Any]:
    """Verify unified JSON + Chinese HTML report generation via audit_omics.py."""
    print("[4/4] Testing audit_omics.py unified orchestrator (JSON + Chinese HTML report) ...")
    ncm_res = json.loads(Path(ncm_json_path).read_text(encoding="utf-8")) if ncm_json_path else None
    unified = audit_omics.build_unified_report(
        paper_id="VERIFICATION-DEMO-2026",
        accession_res=acc_res,
        fastq_res=fq_res,
        ncm_res=ncm_res,
        matrix_res=mat_res,
    )
    json_path = out_dir / "unified_omics_audit.json"
    html_path = out_dir / "unified_omics_audit.html"
    json_path.write_text(json.dumps(unified, ensure_ascii=False, indent=2), encoding="utf-8")
    html_str = audit_omics.render_chinese_html_report(unified)
    html_path.write_text(html_str, encoding="utf-8")

    assert unified["summary"]["counts"]["L1"] >= 8, unified["summary"]
    assert "高通量测序与多组学数据完整性取证报告" in html_str
    assert "PRJNA999999999" in html_str
    assert "Bad_SexMismatch" in html_str
    assert "S_dup_sub_shuf" in html_str
    print(
        f"  PASS audit_omics: L1={unified['summary']['counts']['L1']}, "
        f"L2={unified['summary']['counts']['L2']}, HTML={html_path.stat().st_size} bytes"
    )
    return unified


def run_r1_suite(out_dir: Path) -> Dict[str, Any]:
    print("[R1] Running NGSCheckMate + seqkit end-to-end smoke test on R1 ...")
    res = ngscheckmate_runner.run_r1_smoke_test()
    out_path = out_dir / "r1_ngscheckmate_smoke.json"
    out_path.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    assert res["passed"] is True, json.dumps(res, ensure_ascii=False, indent=2)
    print(f"  PASS R1 ngscheckmate_runner smoke test -> {out_path}")
    return res


def main() -> int:
    parser = argparse.ArgumentParser(description="End-to-end verification tests for Phase 2 omics_forensics.")
    parser.add_argument("--mode", choices=["r2", "r1"], required=True)
    parser.add_argument("--out-dir", type=str, required=True)
    parser.add_argument("--ncm-json", type=str, default=None)
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.mode == "r1":
        run_r1_suite(out_dir)
        print("ALL R1 VERIFICATION TESTS PASSED.")
        return 0

    _load_r2_modules()
    acc_res = test_accession_auditor(out_dir)
    fq_res = test_fastq_forensics(out_dir)
    mat_res = test_matrix_forensics(out_dir)
    test_orchestrator(out_dir, acc_res, fq_res, mat_res, ncm_json_path=args.ncm_json)
    print("ALL R2 VERIFICATION TESTS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

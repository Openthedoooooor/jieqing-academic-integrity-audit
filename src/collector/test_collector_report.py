#!/usr/bin/env python3
"""
End-to-End Verification Suite on R2 for Phase 2 Literature Collector,
Cohort Builder, Phase 3 Benchmark Curation, and Unified Report Generator.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from bs4 import BeautifulSoup

try:
    import pymupdf
except ImportError:
    import fitz as pymupdf  # type: ignore

import openpyxl

from paper_collector import PaperCollector, sha256_file, validate_pdf, validate_xlsx
from target_cohort_builder import TargetCohortBuilder
from unified_report import (
    SCHEMA_PATH,
    load_findings_from_paths,
    render_html_report,
    render_markdown_report,
    validate_finding,
)


def assert_true(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(f"VERIFICATION FAILED: {msg}")
    print(f"  [PASS] {msg}", flush=True)


def test_live_collector(work_root: Path) -> None:
    print("\n=== Test 1: Live Paper + Supplementary File Collector & Checkpoint Resume ===", flush=True)
    test_dir = work_root / "test_collector_live"
    # Nature Communications OA paper (verified PMC + PDF + ESM supp)
    test_doi = "10.1038/s41467-020-16358-7"
    with PaperCollector(out_dir=test_dir, max_supp_files=8, max_supp_mb=50) as col:
        res1 = col.collect_paper(doi=test_doi, force=True)
        assert_true(res1["status"] == "collected", f"Collected {test_doi} -> {res1['paper_id']}")
        pdir = test_dir / res1["paper_id"]
        assert_true((pdir / "metadata.json").is_file(), "metadata.json created")
        assert_true((pdir / "checksums.json").is_file(), "checksums.json created")

        pdf_val = validate_pdf(pdir / "paper.pdf")
        assert_true(pdf_val["valid"] and pdf_val["pages"] >= 5, f"paper.pdf valid ({pdf_val})")

        supp_files = [p for p in (pdir / "supp").glob("*") if p.is_file()]
        assert_true(len(supp_files) >= 1, f"Downloaded {len(supp_files)} supplementary file(s): {[p.name for p in supp_files[:5]]}")

        # Verify checkpoint resume
        res2 = col.collect_paper(doi=test_doi, force=False)
        assert_true(res2["status"] == "skipped_checkpoint", "Checkpoint resume skips already-completed paper")


def test_cohort_builder(work_root: Path) -> None:
    print("\n=== Test 2: Target Academic Cohort Builder (Disambiguation + Lab Grouping) ===", flush=True)
    seeds = [
        {
            "chinese_name": "",
            "english_name": "Elisabeth M. Bik",
            "institution": "Stanford University",
            "title_or_department": "Microbiology Research Integrity",
            "orcid": "0000-0001-5477-0324",
            "known_doi": "10.1128/mBio.00809-16",
        },
        {
            "chinese_name": "",
            "english_name": "Jennifer A. Byrne",
            "institution": "University of Sydney",
            "title_or_department": "Molecular Oncology",
            "known_doi": "10.1007/s11192-016-2209-6",
        },
    ]
    with TargetCohortBuilder() as builder:
        cohort = builder.build_cohort(seeds, max_works_per_author=10, only_oa=True)

    out_cohort = work_root / "test_cohort_manifest.json"
    out_cohort.write_text(json.dumps(cohort, ensure_ascii=False, indent=2), encoding="utf-8")

    assert_true(cohort["resolved_researchers"] == 2, f"Resolved {cohort['resolved_researchers']}/2 researchers")
    assert_true(cohort["total_unique_oa_papers"] >= 4, f"Collected {cohort['total_unique_oa_papers']} OA works across cohort")
    assert_true(cohort["total_lab_groups"] >= 2, f"Built {cohort['total_lab_groups']} corresponding-author lab groups")
    for r in cohort["researchers"]:
        assert_true(
            bool(r.get("author_id")) and r.get("disambiguation_confidence", 0) >= 0.85,
            f"Disambiguated {r['display_name']} -> {r['author_id']} (conf={r['disambiguation_confidence']}, ror={r.get('ror_id')})",
        )


def test_benchmark_integrity(manifest_path: Path) -> Dict[str, Any]:
    print("\n=== Test 3: Phase 3 Curated Benchmark Files & SHA-256 Integrity ===", flush=True)
    assert_true(manifest_path.is_file(), f"Benchmark manifest exists: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    papers = manifest.get("papers", [])
    assert_true(len(papers) >= 8, f"Manifest contains {len(papers)} verified real OA papers")

    xlsx_verified = 0
    pdf_verified = 0
    for p in papers:
        pdir = Path(p["r2_paper_dir"])
        assert_true(pdir.is_dir(), f"Paper dir exists: {pdir.name}")
        for f in p.get("files", []):
            fpath = pdir / f["rel_path"]
            assert_true(fpath.is_file() and fpath.stat().st_size > 0, f"Non-empty file: {pdir.name}/{f['rel_path']}")
            actual_hash = sha256_file(fpath)
            assert_true(actual_hash == f["sha256"], f"SHA-256 verified for {pdir.name}/{f['rel_path']}")
            if f["rel_path"] == "paper.pdf":
                v = validate_pdf(fpath)
                assert_true(v["valid"], f"Valid PDF: {pdir.name}/paper.pdf ({v.get('pages')} pages)")
                pdf_verified += 1
            elif f["rel_path"].lower().endswith(".xlsx"):
                vx = validate_xlsx(fpath)
                assert_true(vx["valid"] and len(vx.get("sheets", [])) >= 1, f"Valid XLSX: {pdir.name}/{f['rel_path']} sheets={len(vx.get('sheets', []))}")
                xlsx_verified += 1

    assert_true(xlsx_verified >= 1, f"Verified {xlsx_verified} real Source Data .xlsx workbook(s)")
    assert_true(pdf_verified >= 6, f"Verified {pdf_verified} real benchmark PDF(s)")
    cov = manifest.get("modality_coverage", {})
    for mod in ("image_forensics", "vector_spectra", "excel_stats", "seq_reagent", "omics_forensics", "text_citation"):
        assert_true(cov.get(mod, 0) >= 1, f"Modality {mod} covered ({cov.get(mod, 0)} paper(s))")
    return manifest


def test_unified_report(work_root: Path, manifest: Dict[str, Any]) -> None:
    print("\n=== Test 4: Unified Schema Validation & Interactive HTML/MD Report Rendering ===", flush=True)
    assert_true(SCHEMA_PATH.is_file(), f"finding_schema.json exists at {SCHEMA_PATH}")
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    assert_true("required" in schema and "repro_command" in schema["required"], "finding_schema.json defines required fields")

    # Verify invalid finding rejection
    _, errs = validate_finding({"paper_id": "X", "modality": "bad_mod", "tier": "L9"})
    assert_true(len(errs) >= 3, f"Invalid finding correctly rejected ({len(errs)} errors)")

    # Build realistic sample findings anchored to real curated papers across all 6 modalities
    papers = manifest.get("papers", [])
    by_group: Dict[str, List[Dict[str, Any]]] = {}
    for p in papers:
        by_group.setdefault(p["benchmark_group"], []).append(p)

    p_excel = (by_group.get("excel_source_data_positive") or papers)[0]
    p_img = (by_group.get("image_retracted_positive") or papers)[0]
    p_spec = (by_group.get("vector_spectra_retracted_positive") or papers)[0]
    p_seq = (by_group.get("seq_reagent_benchmark") or papers)[0]
    p_omics = (by_group.get("omics_geo_sra_benchmark") or papers)[0]
    p_clean = (by_group.get("clean_oa_negative_control") or papers)[0]

    sample_findings = [
        {
            "paper_id": p_excel["paper_id"],
            "doi": p_excel["doi"],
            "pmcid": p_excel.get("pmcid"),
            "paper_title": p_excel.get("title", ""),
            "journal": p_excel.get("journal", ""),
            "year": p_excel.get("year"),
            "modality": "excel_stats",
            "engine": "vector_excel.excel_diff_auditor:v1.0",
            "tier": "L1",
            "category": "excel_constant_offset_copy",
            "confidence": 0.985,
            "summary_zh": "Source Data Excel 工作表中检出连续浮点测量序列与另一实验组存在一阶差分完全一致的恒定偏移（示例集成测试项）。",
            "location": {"file": "supp/41586_2025_8835_MOESM5_ESM.xlsx", "sheet": "Fig1", "cells_or_bbox": "B4:B12 vs D4:D12"},
            "technical_evidence": {"matched_length": 9, "first_diff_max_abs_err": 1e-12, "constant_offset": 0.2},
            "artifact_paths": [f"{p_excel['r2_paper_dir']}/supp/41586_2025_8835_MOESM5_ESM.xlsx"],
            "repro_command": f"python src/vector_excel/excel_auditor.py --dir {p_excel['r2_paper_dir']}/supp",
        },
        {
            "paper_id": p_img["paper_id"],
            "doi": p_img["doi"],
            "pmcid": p_img.get("pmcid"),
            "paper_title": p_img.get("title", ""),
            "journal": p_img.get("journal", ""),
            "year": p_img.get("year"),
            "modality": "image_forensics",
            "engine": "image_gpu.dinov2_lightglue:v1.0",
            "tier": "L1",
            "category": "wb_flip_duplication",
            "confidence": 0.962,
            "summary_zh": "已撤稿阳性基准论文中不同实验组图版经几何精排检出高内点匹配区域（示例集成测试项）。",
            "location": {"file": "paper.pdf", "page": 4, "figure_or_table": "Fig. 3B vs Fig. 5A"},
            "technical_evidence": {"ransac_inliers": 64, "ncc_overlap": 0.974, "transform": "horizontal_flip"},
            "artifact_paths": [f"{p_img['r2_paper_dir']}/paper.pdf"],
            "repro_command": f"python src/image_gpu/image_auditor.py --pdf {p_img['r2_paper_dir']}/paper.pdf",
        },
        {
            "paper_id": p_spec["paper_id"],
            "doi": p_spec["doi"],
            "pmcid": p_spec.get("pmcid"),
            "paper_title": p_spec.get("title", ""),
            "journal": p_spec.get("journal", ""),
            "year": p_spec.get("year"),
            "modality": "vector_spectra",
            "engine": "vector_excel.pdf_vector_spectra:v1.0",
            "tier": "L1",
            "category": "vector_spectra_noise_correlation",
            "confidence": 0.941,
            "summary_zh": "PDF 矢量路径提取发现两条不同样品表征谱线的高频噪声残差相关系数显著异常（示例集成测试项）。",
            "location": {"file": "paper.pdf", "page": 3, "figure_or_table": "Fig. 2"},
            "technical_evidence": {"high_freq_pearson_r": 0.968, "vector_points_compared": 420},
            "artifact_paths": [f"{p_spec['r2_paper_dir']}/paper.pdf"],
            "repro_command": f"python src/vector_excel/vector_spectra.py --pdf {p_spec['r2_paper_dir']}/paper.pdf",
        },
        {
            "paper_id": p_seq["paper_id"],
            "doi": p_seq["doi"],
            "pmcid": p_seq.get("pmcid"),
            "paper_title": p_seq.get("title", ""),
            "journal": p_seq.get("journal", ""),
            "year": p_seq.get("year"),
            "modality": "seq_reagent",
            "engine": "seq_reagent.iclac_seek_blastn:v1.0",
            "tier": "L2",
            "category": "iclac_misidentified_cell_line",
            "confidence": 0.91,
            "summary_zh": "全文提及 ICLAC 登记的已知交叉污染/误认细胞系且包含待 BLAST 核验引物序列（示例集成测试项）。",
            "location": {"file": "paper.xml", "figure_or_table": "Materials & Methods"},
            "technical_evidence": {
                "iclac_lines": p_seq["content_verification"].get("mentioned_iclac_lines", []),
                "primer_candidates": p_seq["content_verification"].get("extracted_primer_candidates", 0),
            },
            "artifact_paths": [f"{p_seq['r2_paper_dir']}/metadata.json"],
            "repro_command": f"python src/seq_reagent/primer_blast.py --paper-dir {p_seq['r2_paper_dir']}",
        },
        {
            "paper_id": p_omics["paper_id"],
            "doi": p_omics["doi"],
            "pmcid": p_omics.get("pmcid"),
            "paper_title": p_omics.get("title", ""),
            "journal": p_omics.get("journal", ""),
            "year": p_omics.get("year"),
            "modality": "omics_forensics",
            "engine": "omics_forensics.geo_sra_auditor:v1.0",
            "tier": "L2",
            "category": "sra_accession_metadata_check",
            "confidence": 0.82,
            "summary_zh": "已抽取文中 GEO/SRA 原始测序登录号并入队进行 FASTQ 抽样 sourmash 与 Header 核验（示例集成测试项）。",
            "location": {"file": "paper.xml", "figure_or_table": "Data Availability"},
            "technical_evidence": {
                "accessions": p_omics["content_verification"].get("extracted_geo_sra_accessions", [])[:5],
            },
            "artifact_paths": [f"{p_omics['r2_paper_dir']}/metadata.json"],
            "repro_command": f"python src/omics_forensics/omics_auditor.py --paper-dir {p_omics['r2_paper_dir']}",
        },
        {
            "paper_id": p_img["paper_id"],
            "doi": p_img["doi"],
            "pmcid": p_img.get("pmcid"),
            "paper_title": p_img.get("title", ""),
            "journal": p_img.get("journal", ""),
            "year": p_img.get("year"),
            "modality": "text_citation",
            "engine": "text_citation.retraction_pps_auditor:v1.0",
            "tier": "L3",
            "category": "retracted_work_or_citation",
            "confidence": 1.0,
            "summary_zh": "OpenAlex 与 Crossref 确认该论文存在官方撤稿标记（is_retracted=true），作为基准阳性校验信号。",
            "location": {"file": "metadata.json"},
            "technical_evidence": {"is_retracted": True, "retraction_evidence": p_img.get("retraction_evidence")},
            "artifact_paths": [f"{p_img['r2_paper_dir']}/metadata.json"],
            "repro_command": f"python src/text_citation/citation_auditor.py --meta {p_img['r2_paper_dir']}/metadata.json",
        },
    ]

    findings_jsonl = work_root / "sample_findings.jsonl"
    findings_jsonl.write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in sample_findings) + "\n",
        encoding="utf-8",
    )

    loaded, warns = load_findings_from_paths([findings_jsonl], strict=True)
    assert_true(len(loaded) == 6 and not warns, f"Loaded & schema-validated {len(loaded)} findings across all 6 modalities")

    papers_meta = {
        p_clean["paper_id"]: {
            "doi": p_clean["doi"],
            "pmcid": p_clean.get("pmcid"),
            "title": p_clean.get("title", ""),
            "journal": p_clean.get("journal", ""),
            "year": p_clean.get("year"),
        }
    }
    html_str = render_html_report(loaded, report_title="Phase 2 端到端集成验证审查看板（示例）", papers_meta=papers_meta)
    md_str = render_markdown_report(loaded, report_title="Phase 2 端到端集成验证审查看板（示例）", papers_meta=papers_meta)

    out_html = work_root / "sample_unified_report.html"
    out_md = work_root / "sample_unified_report.md"
    out_html.write_text(html_str, encoding="utf-8")
    out_md.write_text(md_str, encoding="utf-8")

    # Verify HTML structural validity
    assert_true(html_str.startswith("<!DOCTYPE html>"), "HTML starts with valid DOCTYPE")
    soup = BeautifulSoup(html_str, "lxml")
    assert_true(soup.find("html") is not None and soup.find("body") is not None, "HTML parses cleanly via lxml")
    cards = soup.find_all("article", class_="finding-card")
    assert_true(len(cards) == 6, f"Rendered {len(cards)} finding cards in HTML dashboard")
    assert_true(soup.find("button", string=lambda s: s and "深色" in s) is not None, "Dark/light theme toggle present")
    assert_true(soup.find("button", string=lambda s: s and "导出" in s) is not None, "Dual-reviewer JSON export button present")
    assert_true("## 一、分模态统计总览" in md_str and "双人复核签核" in md_str, "Markdown summary rendered cleanly")
    print(f"  [OK] Sample HTML ({len(html_str)} bytes) -> {out_html}", flush=True)
    print(f"  [OK] Sample MD   ({len(md_str)} bytes) -> {out_md}", flush=True)


def main() -> int:
    work_root = Path("/home/auditor/10T3/paper_audit/collector/verify_out")
    work_root.mkdir(parents=True, exist_ok=True)
    manifest_path = Path("/home/auditor/10T3/paper_audit/benchmarks/benchmark_manifest.json")

    test_live_collector(work_root)
    test_cohort_builder(work_root)
    manifest = test_benchmark_integrity(manifest_path)
    test_unified_report(work_root, manifest)

    print("\nALL_E2E_TESTS_PASSED", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

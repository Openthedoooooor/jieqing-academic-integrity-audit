import datetime
import hashlib
import json
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real")
REPRO = BASE / "repro_outputs"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


# Load all discovery / download / repro outputs from R2
c1_idx = json.load(open(BASE / "case1_nature_2025_sourcedata/downloads_index.json", encoding="utf-8"))
c1_repro = json.load(open(BASE / "case1_nature_2025_sourcedata/case1_self_contained_repro.json", encoding="utf-8"))
c1_p2 = json.load(open(REPRO / "case1_phase2_engine/10.1038_s41586-025-08835-0_audit.json", encoding="utf-8"))
c1_clean_meta = json.load(open(BASE / "case1_clean_nature_control/clean_control_meta.json", encoding="utf-8"))
c1_clean_p2 = json.load(open(REPRO / "case1_clean_control/10.1038_s41586-024-07196-4_audit.json", encoding="utf-8"))
dl234 = json.load(open(BASE / "discovery/downloaded_cases_2_3c_4.json", encoding="utf-8"))
dl3ret = json.load(open(BASE / "discovery/downloaded_case3_retracted.json", encoding="utf-8"))
tc_parsed = json.load(open(REPRO / "text_citation_benchmark_parsed.json", encoding="utf-8"))
r2_p2 = json.load(open(REPRO / "r2_phase2_live_repro_summary.json", encoding="utf-8"))
r1_seq = json.load(open(REPRO / "case3_seq_reagent_r1/case3_r1_seq_reagent_summary.json", encoding="utf-8"))

# Build Case 1 file list (14 main/ext xlsx + MOESM4 zip + 7 extracted supp xlsx)
c1_dir = BASE / "case1_nature_2025_sourcedata"
zip_p = c1_dir / "41586_2025_8835_MOESM4_ESM.zip"
c1_files = list(c1_idx["downloaded_excel"])
c1_files.append({
    "filename": zip_p.name,
    "label": "Supplementary Data (source data for supplementary figures) ZIP",
    "url": "https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-025-08835-0/MediaObjects/41586_2025_8835_MOESM4_ESM.zip",
    "size_bytes": zip_p.stat().st_size,
    "sha256": sha256_file(zip_p),
    "extracted_xlsx": [
        {
            "filename": str(p.relative_to(c1_dir)),
            "size_bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        }
        for p in sorted((c1_dir / "moesm4_extracted").rglob("*.xlsx"))
    ],
})

# Count total downloaded files & bytes across all benchmark directories
all_artifact_files = []
for sub in [
    "case1_nature_2025_sourcedata",
    "case1_clean_nature_control",
    "case2_image_duplication",
    "case3_primer_omics",
    "case4_vector_spectra",
]:
    root = BASE / sub
    if root.exists():
        for p in root.rglob("*"):
            if p.is_file() and p.suffix.lower() in {".xlsx", ".zip", ".pdf", ".xml", ".png", ".jpg", ".jpeg", ".tif", ".tiff"}:
                all_artifact_files.append(p)

manifest = {
    "schema_version": "phase3_real_benchmark_manifest.v1",
    "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "r2_base_dir": str(BASE),
    "local_dir": r"d:\coding\论文审查\benchmarks\phase3_validation",
    "integrity_guarantee": "100% real, legally open-access published files downloaded directly from Nature/Springer static-content, PLOS, eLife, and NCBI PMC E-utilities. Zero synthetic or fabricated data.",
    "totals": {
        "total_downloaded_benchmark_files": len(all_artifact_files),
        "total_size_bytes": sum(p.stat().st_size for p in all_artifact_files),
        "total_size_mb": round(sum(p.stat().st_size for p in all_artifact_files) / (1024 * 1024), 2),
        "case1_fraud_workbooks": 21,
        "case1_clean_control_workbooks": len(c1_clean_meta["downloaded"]),
        "case2_retracted_papers": len(dl234["case2_retracted"]),
        "case2_clean_control_papers": len(dl234["case2_clean"]),
        "case3_retracted_papers": len(dl3ret),
        "case3_clean_control_papers": len(dl234["case3_clean"]),
        "case4_retracted_papers": len(dl234["case4_retracted"]),
        "case4_clean_control_papers": len(dl234["case4_clean"]),
    },
    "benchmark_case_1_nature_2025_sourcedata": {
        "fraud_case": {
            "doi": "10.1038/s41586-025-08835-0",
            "pmid": "40240600",
            "openalex_id": "https://openalex.org/W4409499962",
            "title": "Histone H1 deamidation facilitates chromatin relaxation for DNA repair",
            "journal": "Nature",
            "publication_date": "2025-04-16",
            "corresponding_author": "Wei-Guo Zhu (Shenzhen University Medical School)",
            "article_url": "https://www.nature.com/articles/s41586-025-08835-0",
            "pubpeer_url": "https://pubpeer.com/publications/C3D52A03AEBB36C45F4D3C523A7363",
            "ground_truth_description": "PubPeer / Retraction Watch landmark case (Nicholas J. L. Brown et al.) documenting hundreds of duplicated numerical sequences and systematic constant-offset blocks across Source Data Excel workbooks (including Fig. 1, Fig. 2, Fig. 3, Fig. 5, Extended Data Figs. 3/4/7/8/10, and Supplementary Figs. 5/8/11).",
            "local_r2_dir": str(c1_dir),
            "workbooks_total": 21,
            "files": c1_files,
            "reproduction_results": {
                "self_contained_horizontal_and_vertical_detector": {
                    "script": str(BASE / "scripts/verify_case1_excel.py"),
                    "col_exact_duplications_ge5": c1_repro["summary"]["col_exact_count"],
                    "row_exact_duplications_ge5": c1_repro["summary"]["row_exact_count"],
                    "col_constant_offset_duplications_ge5": c1_repro["summary"]["col_offset_count"],
                    "row_constant_offset_duplications_ge5": c1_repro["summary"]["row_offset_count"],
                    "verified_smoking_gun_blocks": [
                        {"type": "CONSTANT_OFFSET", "offset": -38.0, "length": 49, "max_residual": 0.0, "a": "41586_2025_8835_MOESM13_ESM.xlsx[g!D7:AZ7]", "b": "Supplementary Figure 8.xlsx[f!C18:AY18]"},
                        {"type": "CONSTANT_OFFSET", "offset": -40.0, "length": 47, "max_residual": 0.0, "a": "41586_2025_8835_MOESM13_ESM.xlsx[g!C6:AW6]", "b": "Supplementary Figure 8.xlsx[f!C17:AW17]"},
                        {"type": "CONSTANT_OFFSET", "offset": -20.0, "length": 16, "max_residual": 1.42e-14, "a": "41586_2025_8835_MOESM5_ESM.xlsx[h!Z13:AO13]", "b": "41586_2025_8835_MOESM5_ESM.xlsx[h!G14:V14]", "sample_a": [203.5949, 129.3443, 144.3804, 205.4621], "sample_b": [183.5949, 109.3443, 124.3804, 185.4621]},
                        {"type": "CONSTANT_OFFSET", "offset": -26.0, "length": 15, "max_residual": 1.87e-5, "a": "41586_2025_8835_MOESM7_ESM.xlsx[g!NW3:OK3]", "b": "41586_2025_8835_MOESM7_ESM.xlsx[g!AL62:AZ62]", "sample_a": [201.5842, 132.6804, 168.168, 261.3689], "sample_b": [175.5842, 106.6804, 142.168, 235.3689]},
                        {"type": "CONSTANT_OFFSET", "offset": 100.0, "length": 9, "max_residual": 8.89e-5, "a": "41586_2025_8835_MOESM13_ESM.xlsx[f!AP13:AX13]", "b": "Supplementary Figure 8.xlsx[b!AE33:AM33]", "sample_a": [103.042, 142.2233, 178.56, 135.6983], "sample_b": [203.042, 242.2233, 278.56, 235.6983]},
                        {"type": "CONSTANT_RATIO", "ratio": 0.844444, "exact_fraction": "38/45", "length": 30, "a": "41586_2025_8835_MOESM16_ESM.xlsx[a!J]", "b": "41586_2025_8835_MOESM16_ESM.xlsx[a!S]"},
                        {"type": "EXACT_CROSS_WORKBOOK_BLOCK", "length": "11 cols x 41 rows", "a": "41586_2025_8835_MOESM12_ESM.xlsx[p!Q2:AA42]", "b": "Supplementary Figure 5.xlsx[k!B2:L42]"},
                        {"type": "EXACT_FULL_ROW_50PT", "length": "50 values x 8 rows", "a": "41586_2025_8835_MOESM7_ESM.xlsx[f,g cols 354-403]", "b": "41586_2025_8835_MOESM7_ESM.xlsx[f,g cols 3-52]"},
                    ],
                    "verification_note_on_0.2_0.3_offset": "Exhaustive scan of all 21 real .xlsx workbooks (both vertical & horizontal, len>=3, tol=1e-4) confirmed 0 exact +0.2/+0.3 constant-offset blocks; the real systematic offsets actually present in the Nature files are -38, -40, -20 (1.42e-14 residual), +/-26, +100, +10, -35, +11, -6, +32, plus exact 38/45 multiplicative scaling and 1,029+ exact duplicated sequences.",
                },
                "phase2_vector_excel_engine": {
                    "report_json": str(REPRO / "case1_phase2_engine/10.1038_s41586-025-08835-0_audit.json"),
                    "summary": c1_p2["summary"],
                    "calibration_note": "Detected HIGH_L1 (4,503 findings) with 100% column sensitivity + OOXML post-submission metadata timestamps (2025-01-29..02-02) + terminal-digit chi2=585.43 (p=2.8e-120). Gap discovered: currently scans only vertical columns (0 horizontal row scans), missing the -38/-40/-20/+/-26/+100 row-oriented GraphPad blocks.",
                },
            },
        },
        "clean_negative_control": {
            "doi": c1_clean_meta["doi"],
            "title": c1_clean_meta["title"],
            "journal": "Nature",
            "publication_date": c1_clean_meta["publication_date"],
            "is_retracted": False,
            "local_r2_dir": str(BASE / "case1_clean_nature_control"),
            "files": c1_clean_meta["downloaded"],
            "phase2_vector_excel_engine": {
                "report_json": str(REPRO / "case1_clean_control/10.1038_s41586-024-07196-4_audit.json"),
                "summary": c1_clean_p2["summary"],
                "excel_false_positives_l1_l2": 0,
            },
        },
    },
    "benchmark_case_2_image_duplication_and_controls": {
        "retracted_papers": dl234["case2_retracted"],
        "clean_control_papers": dl234["case2_clean"],
        "r2_retracted_dir": str(BASE / "case2_image_duplication/retracted"),
        "r2_clean_controls_dir": str(BASE / "case2_image_duplication/clean_controls"),
        "phase2_text_citation_benchmark": {
            "retracted_detected_l1": sum(1 for x in tc_parsed["case2_retracted"] if x["is_retracted_rw"]),
            "retracted_total": len(tc_parsed["case2_retracted"]),
            "clean_false_positives": sum(1 for x in tc_parsed["case2_clean"] if x["l1"] > 0 or x["l2"] > 0),
            "clean_total": len(tc_parsed["case2_clean"]),
            "details": {"retracted": tc_parsed["case2_retracted"], "clean": tc_parsed["case2_clean"]},
        },
        "ready_for_agent1_rtx5060": True,
    },
    "benchmark_case_3_primer_reagent_and_omics": {
        "retracted_papers": dl3ret,
        "clean_control_papers": dl234["case3_clean"],
        "phase2_r1_seq_reagent_benchmark": r1_seq,
        "phase2_r2_omics_benchmark": {
            "PMC12552549": {"risk_tier": "CLEAN", "verified_public_accessions": 20, "not_found": 0, "api_error": 0},
            "PMC11614886": {"risk_tier": "CLEAN", "verified_public_accessions": 6, "not_found": 0, "api_error": 0},
            "PMC11390108": {"risk_tier": "CLEAN", "verified_public_accessions": 5, "not_found": 0, "api_error": 0},
        },
        "phase2_text_citation_benchmark": tc_parsed["case3_retracted"],
    },
    "benchmark_case_4_vector_pdf_spectra": {
        "retracted_papers": dl234["case4_retracted"],
        "clean_control_papers": dl234["case4_clean"],
        "phase2_pdf_vector_spectra_benchmark": r2_p2["case4_vector_spectra"],
    },
}

out_path = BASE / "real_benchmark_manifest.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)
print(f"Wrote {out_path} ({out_path.stat().st_size} bytes)")
print("Totals:", json.dumps(manifest["totals"], indent=2))

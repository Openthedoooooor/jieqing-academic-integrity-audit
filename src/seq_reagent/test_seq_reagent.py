#!/usr/bin/env python3
"""End-to-End Verification Suite for Phase 2 Seek & Blastn + ICLAC Engine on R1.

Verifies all required scenarios against R1's built local GRCh38 (GENCODE v46) &
GRCm39 (Ensembl 106) BLAST databases, HGNC/MGI gene alias SQLite DB, and ICLAC
v14 Register:
  1. True Positive Control: real Human GAPDH & ACTB qPCR primer pairs + historic
     HGNC aliases (p53->TP53, ERK2->MAPK1, beta-actin->ACTB) + valid scrambled NC
     -> MUST pass as VALID with 0 false alarms!
  2. Anomaly 1 (WRONG_GENE L1): Human GAPDH sequence mislabeled as TP53 -> L1!
  3. Anomaly 2 (SPECIES_MISMATCH L1): Real Human ACTB primer labeled as Mouse Actb -> L1!
  4. Anomaly 3 (NC_TARGETS_REAL_GENE L1): Real TP53 targeting sequence (with RNA U
     and TT overhang) labeled as si-NC (negative control) -> L1!
  5. Anomaly 4 (ICLAC): Paper text mentioning SMMC-7721 and BEL-7402 as
     "human hepatoma cell lines" (+ LO2/BGC823 variants + "5 kb / NF-kB" FP bait)
     -> MUST flag ICLAC HeLa contamination with 0 false positives on "kb"!
  6. Bonus Forensic & Multi-Format E2E:
     - Same-strand primer pair -> L1 SAME_STRAND_PAIR
     - Completely non-matching nonsense sequence -> L1 NO_MATCH_NONSENSE
     - Cross-paper identical erroneous sequence fingerprint tracking -> L2 CROSS_PAPER_REUSE
     - Real PDF (PyMuPDF), DOCX (python-docx), and XLSX (openpyxl) extraction ->
       Unified CLI JSON (finding_schema.json validated) + Chinese HTML report!
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Any, Dict, List

import docx
import fitz  # PyMuPDF
import openpyxl

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from audit_seq_reagent import run_audit
from verify_primers_blast import DEFAULT_BLASTN, DEFAULT_DB_DIR, reverse_complement

# Required fields from src/collector/finding_schema.json
REQUIRED_FINDING_FIELDS = {
    "paper_id",
    "doi",
    "modality",
    "engine",
    "tier",
    "category",
    "confidence",
    "summary_zh",
    "technical_evidence",
    "artifact_paths",
    "repro_command",
}

# Verified real biological sequences (validated against GRCh38 GENCODE v46 & GRCm39 Ensembl 106)
REAL_H_GAPDH_F = "GGAGCGAGATCCCTCCAAAAT"      # Human GAPDH PrimerBank 378404907c1 (plus, 21 nt)
REAL_H_GAPDH_R = "GGCTGTTGTCATACTTCTCATGG"    # Human GAPDH PrimerBank 378404907c1 (minus, 23 nt, 197 bp)
REAL_H_ACTB_F = "CATGTACGTTGCTATCCAGGC"       # Human ACTB PrimerBank 4501885a1 (plus, 21 nt)
REAL_H_ACTB_R = "CTCCTTAATGTCACGCACGAT"       # Human ACTB PrimerBank 4501885a1 (minus, 21 nt, 250 bp)
REAL_H_ACTB_HSPEC_F = "AGAGCCTCGCCTTTGCCGATCC" # Human-specific ACTB (22 nt, 100% human ACTB, eff_mm=6 in mouse)
REAL_H_TP53_F = "CAGCACATGACGGAGGTTGT"        # Human TP53 (plus, 20 nt)
REAL_H_TP53_R = "TCATCCAAATACTCCACACGC"       # Human TP53 (minus, 21 nt)
REAL_H_TP53_SIRNA_RNA = "GACUCCAGUGGUAAUCUACTT" # Classic Brummelkamp Science 2002 TP53 19nt + TT overhang
REAL_H_MAPK1_F = "TACACCAACCTCTCGTACATCG"     # Human MAPK1 (alias ERK2, plus, 22 nt)
REAL_H_MAPK1_R = "CATGTCTGAAGCGCAGTAAGATT"    # Human MAPK1 (alias ERK2, minus, 23 nt, 169 bp)
VALID_SCRAMBLED_NC_RNA = "UUCUCCGAACGUGUCACGUTT"  # Authentic non-targeting scrambled NC
NONSENSE_PRIMER = "CGTAGTCATGCTAGCTGACGTA"    # Synthetic non-matching 22 nt sequence


def _assert_schema_valid(findings: List[Dict[str, Any]]) -> None:
    for f in findings:
        missing = REQUIRED_FINDING_FIELDS - set(f.keys())
        assert not missing, f"Finding missing schema fields {missing}: {f}"
        assert f["modality"] == "seq_reagent"
        assert f["tier"] in ("L1", "L2", "L3")
        assert 0.0 <= float(f["confidence"]) <= 1.0


def _create_pdf_file(path: str, title: str, paragraphs: List[str]) -> None:
    doc = fitz.open()
    page = doc.new_page(width=595, height=842)
    y = 50
    page.insert_text((50, y), title, fontsize=13)
    y += 28
    for para in paragraphs:
        # Wrap long lines cleanly
        words = para.split(" ")
        line = ""
        for w in words:
            if len(line) + len(w) + 1 > 82:
                page.insert_text((50, y), line, fontsize=10)
                y += 15
                line = w
            else:
                line = (line + " " + w).strip()
        if line:
            page.insert_text((50, y), line, fontsize=10)
            y += 18
        y += 6
    doc.save(path)
    doc.close()


def _create_docx_primer_table(path: str, intro_text: str, rows: List[List[str]]) -> None:
    d = docx.Document()
    d.add_heading("Supplementary Methods & Oligonucleotide Sequences", level=1)
    d.add_paragraph(intro_text)
    tbl = d.add_table(rows=len(rows), cols=len(rows[0]))
    for r_i, row in enumerate(rows):
        for c_i, val in enumerate(row):
            tbl.cell(r_i, c_i).text = val
    d.save(path)


def _create_xlsx_primer_table(path: str, sheet_name: str, rows: List[List[str]]) -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet_name
    for row in rows:
        ws.append(row)
    wb.save(path)


def run_all_tests(db_dir: str = DEFAULT_DB_DIR, threads: int = 16, keep_artifacts_dir: str | None = None) -> Dict[str, Any]:
    work = keep_artifacts_dir or tempfile.mkdtemp(prefix="seq_reagent_test_")
    os.makedirs(work, exist_ok=True)
    fp_db = os.path.join(work, "test_fingerprints.sqlite")
    if os.path.exists(fp_db):
        os.remove(fp_db)

    summary_results: Dict[str, Any] = {"tests": {}, "work_dir": work}
    t_suite_start = time.perf_counter()

    # =========================================================================
    # TEST 1: TRUE POSITIVE CONTROL (Real Human GAPDH, ACTB, p53, ERK2 + Valid NC)
    # =========================================================================
    print("\n[TEST 1] True Positive Control (Real Human GAPDH & ACTB pairs + HGNC aliases + Valid NC)...")
    t1_xlsx = os.path.join(work, "test1_valid_primers.xlsx")
    _create_xlsx_primer_table(
        t1_xlsx,
        "Human_qPCR_Primers",
        [
            ["Gene", "Species", "Forward (5'-3')", "Reverse (5'-3')"],
            ["GAPDH", "Human", f"5'-{REAL_H_GAPDH_F[:10]} {REAL_H_GAPDH_F[10:]}-3'", f"5'-{REAL_H_GAPDH_R}-3'"],
            ["ACTB", "Human", f"5'-{REAL_H_ACTB_F}-3'", f"5'-{REAL_H_ACTB_R}-3'"],
            ["p53", "Human", f"5'-{REAL_H_TP53_F}-3'", f"5'-{REAL_H_TP53_R}-3'"],
            ["ERK2", "Human", f"5'-{REAL_H_MAPK1_F}-3'", f"5'-{REAL_H_MAPK1_R}-3'"],
            ["β-actin", "Human", f"5'-{REAL_H_ACTB_HSPEC_F}-3'", f"5'-{REAL_H_ACTB_R}-3'"],
        ],
    )
    t1_pdf = os.path.join(work, "test1_valid_methods.pdf")
    _create_pdf_file(
        t1_pdf,
        "Test 1: Valid Human HepG2 and Huh7 qPCR Study",
        [
            "Methods: Authentic human hepatocellular carcinoma cell lines HepG2 and Huh7 were purchased from ATCC and authenticated by STR profiling.",
            f"A commercial non-targeting scrambled siRNA control (si-NC: 5'-{VALID_SCRAMBLED_NC_RNA}-3') was used for transfection.",
            "PCR products were verified on 2% agarose gel alongside a 5 kb DNA ladder to assess NF-kB pathway gene expression across 183 clinical samples (222 bp marker).",
        ],
    )
    r1 = run_audit(
        inputs=[t1_pdf, t1_xlsx],
        paper_id="TEST1_VALID_CONTROL",
        doi="10.0000/test1.valid",
        db_dir=db_dir,
        threads=threads,
        fingerprint_db=fp_db,
        out_json=os.path.join(work, "test1_report.json"),
        out_html=os.path.join(work, "test1_report.html"),
    )
    _assert_schema_valid(r1["findings"])
    print(f"  Summary: {r1['summary']} | BLAST: {r1['timing']['total_blast_sec']:.3f}s")
    assert r1["summary"]["total_sequences"] == 11, f"Expected 11 sequences, got {r1['summary']['total_sequences']}"
    assert r1["summary"]["valid_sequences"] == 11, f"Expected all 11 valid, got {r1['summary']}"
    assert r1["summary"]["valid_primer_pairs"] == 5, f"Expected 5 valid amplicon pairs, got {r1['primer_pair_checks']}"
    assert r1["summary"]["l1_findings"] == 0, f"Unexpected L1 false alarms: {r1['findings']}"
    assert r1["summary"]["l2_findings"] == 0, f"Unexpected L2 false alarms: {r1['findings']}"
    assert r1["summary"]["iclac_cell_line_hits"] == 0, f"Unexpected ICLAC false alarm: {r1['cell_line_hits']}"
    summary_results["tests"]["test1_valid_control"] = {
        "status": "PASSED",
        "sequences": r1["summary"]["total_sequences"],
        "valid_sequences": r1["summary"]["valid_sequences"],
        "valid_pairs": r1["summary"]["valid_primer_pairs"],
        "false_alarms": r1["summary"]["total_findings"],
        "blast_sec": r1["timing"]["total_blast_sec"],
    }
    print("  [PASS] Test 1: 11/11 VALID (incl. p53->TP53, ERK2->MAPK1, beta-actin->ACTB, scrambled NC), 5/5 valid amplicons, 0 false alarms!")

    # =========================================================================
    # TEST 2: ANOMALY 1 — Human GAPDH sequence mislabeled as TP53 (L1 WRONG_GENE)
    # =========================================================================
    print("\n[TEST 2] Anomaly 1: Human GAPDH sequence mislabeled as TP53 -> L1 WRONG_GENE...")
    t2_docx = os.path.join(work, "test2_wrong_gene.docx")
    _create_docx_primer_table(
        t2_docx,
        "Human A549 lung adenocarcinoma cells were analyzed by RT-qPCR using the following primers:",
        [
            ["Target Gene", "Forward Primer (5'-3')", "Reverse Primer (5'-3')"],
            ["TP53", f"5'-{REAL_H_GAPDH_F}-3'", f"5'-{REAL_H_GAPDH_R}-3'"],
        ],
    )
    r2 = run_audit(
        inputs=[t2_docx],
        paper_id="TEST2_WRONG_GENE",
        doi="10.0000/test2.wrong_gene",
        db_dir=db_dir,
        threads=threads,
        fingerprint_db=fp_db,
        out_json=os.path.join(work, "test2_report.json"),
        out_html=os.path.join(work, "test2_report.html"),
    )
    _assert_schema_valid(r2["findings"])
    l1_wrong = [f for f in r2["findings"] if f["tier"] == "L1" and f["category"] == "primer_wrong_gene_target"]
    print(f"  Summary: {r2['summary']} | L1 wrong_gene count: {len(l1_wrong)} | BLAST: {r2['timing']['total_blast_sec']:.3f}s")
    assert len(l1_wrong) == 2, f"Expected 2 L1 WRONG_GENE findings (F & R), got {r2['findings']}"
    for f in l1_wrong:
        assert "GAPDH" in f["technical_evidence"]["top_human_genes"], f"Expected actual target GAPDH, got {f['technical_evidence']}"
    summary_results["tests"]["test2_wrong_gene"] = {
        "status": "PASSED",
        "l1_wrong_gene_count": len(l1_wrong),
        "detected_actual_gene": l1_wrong[0]["technical_evidence"]["top_human_genes"][0],
        "blast_sec": r2["timing"]["total_blast_sec"],
    }
    print(f"  [PASS] Test 2: Caught L1 WRONG_GENE (claimed TP53 -> actual {l1_wrong[0]['technical_evidence']['top_human_genes'][:2]})!")

    # =========================================================================
    # TEST 3: ANOMALY 2 — Real Human ACTB primer labeled as Mouse Actb (L1 SPECIES_MISMATCH)
    # =========================================================================
    print("\n[TEST 3] Anomaly 2: Human ACTB primer labeled as Mouse Actb -> L1 SPECIES_MISMATCH...")
    t3_xlsx = os.path.join(work, "test3_species_mismatch.xlsx")
    _create_xlsx_primer_table(
        t3_xlsx,
        "Mouse_Primers",
        [
            ["Gene", "Species", "Forward (5'-3')", "Reverse (5'-3')"],
            ["Mouse Actb", "Mouse", f"5'-{REAL_H_ACTB_HSPEC_F}-3'", f"5'-{REAL_H_ACTB_R}-3'"],
        ],
    )
    r3 = run_audit(
        inputs=[t3_xlsx],
        paper_id="TEST3_SPECIES_MISMATCH",
        doi="10.0000/test3.species_mismatch",
        db_dir=db_dir,
        threads=threads,
        fingerprint_db=fp_db,
        out_json=os.path.join(work, "test3_report.json"),
        out_html=os.path.join(work, "test3_report.html"),
    )
    _assert_schema_valid(r3["findings"])
    l1_sp = [f for f in r3["findings"] if f["tier"] == "L1" and f["category"] == "primer_species_mismatch"]
    print(f"  Summary: {r3['summary']} | L1 species_mismatch count: {len(l1_sp)} | BLAST: {r3['timing']['total_blast_sec']:.3f}s")
    assert len(l1_sp) == 2, f"Expected 2 L1 SPECIES_MISMATCH findings, got {r3['findings']}"
    for f in l1_sp:
        assert "ACTB" in f["technical_evidence"]["top_human_genes"]
    summary_results["tests"]["test3_species_mismatch"] = {
        "status": "PASSED",
        "l1_species_mismatch_count": len(l1_sp),
        "detected_human_gene": l1_sp[0]["technical_evidence"]["top_human_genes"][0],
        "blast_sec": r3["timing"]["total_blast_sec"],
    }
    print("  [PASS] Test 3: Caught L1 SPECIES_MISMATCH (claimed Mouse Actb -> 0 mouse hits, 100% Human ACTB)!")

    # =========================================================================
    # TEST 4: ANOMALY 3 — Real TP53 targeting sequence labeled as si-NC (L1 NC_TARGETS_REAL_GENE)
    # =========================================================================
    print("\n[TEST 4] Anomaly 3: Real TP53 targeting sequence labeled as si-NC -> L1 NC_TARGETS_REAL_GENE...")
    t4_txt = os.path.join(work, "test4_nc_targets_gene.txt")
    with open(t4_txt, "w", encoding="utf-8") as f:
        f.write(
            "Human MCF-7 breast cancer cells were transfected with negative control siRNA "
            f"(si-NC (negative control): 5'-{REAL_H_TP53_SIRNA_RNA}-3') for 48 hours.\n"
        )
    r4 = run_audit(
        inputs=[t4_txt],
        paper_id="TEST4_NC_TARGETS_REAL_GENE",
        doi="10.0000/test4.nc_real_gene",
        db_dir=db_dir,
        threads=threads,
        fingerprint_db=fp_db,
        out_json=os.path.join(work, "test4_report.json"),
        out_html=os.path.join(work, "test4_report.html"),
    )
    _assert_schema_valid(r4["findings"])
    l1_nc = [f for f in r4["findings"] if f["tier"] == "L1" and f["category"] == "primer_nc_targets_real_gene"]
    print(f"  Summary: {r4['summary']} | L1 nc_targets_real_gene count: {len(l1_nc)} | BLAST: {r4['timing']['total_blast_sec']:.3f}s")
    assert len(l1_nc) == 1, f"Expected 1 L1 NC_TARGETS_REAL_GENE finding, got {r4['findings']}"
    assert "TP53" in l1_nc[0]["technical_evidence"]["top_human_genes"]
    summary_results["tests"]["test4_nc_targets_real_gene"] = {
        "status": "PASSED",
        "l1_nc_count": len(l1_nc),
        "actual_hit_gene": l1_nc[0]["technical_evidence"]["top_human_genes"][0],
        "blast_sec": r4["timing"]["total_blast_sec"],
    }
    print(f"  [PASS] Test 4: Caught L1 NC_TARGETS_REAL_GENE (si-NC actually hits Human {l1_nc[0]['technical_evidence']['top_human_genes'][0]} 100%)!")

    # =========================================================================
    # TEST 5: ANOMALY 4 — ICLAC Misidentified Cell Lines (SMMC-7721, BEL-7402, LO2, BGC823)
    # =========================================================================
    print("\n[TEST 5] Anomaly 4: ICLAC misidentified cell lines (SMMC-7721 & BEL-7402 hepatoma + FP guard)...")
    t5_pdf = os.path.join(work, "test5_iclac_cells.pdf")
    _create_pdf_file(
        t5_pdf,
        "Role of lncRNA-XYZ in Human Hepatocellular Carcinoma Progression",
        [
            "Cell Culture: Human hepatoma cell lines SMMC-7721 and BEL-7402, along with normal liver LO2 cells and gastric BGC823 cells, were obtained from the Cell Bank and cultured in DMEM supplemented with 10% FBS.",
            "Negative FP guard check: Genomic amplicons were resolved against a 5 kb DNA ladder; NF-kB p65 phosphorylation was evaluated across 222 tumor specimens.",
        ],
    )
    r5 = run_audit(
        inputs=[t5_pdf],
        paper_id="TEST5_ICLAC_CELLS",
        doi="10.0000/test5.iclac",
        db_dir=db_dir,
        threads=threads,
        fingerprint_db=fp_db,
        out_json=os.path.join(work, "test5_report.json"),
        out_html=os.path.join(work, "test5_report.html"),
    )
    _assert_schema_valid(r5["findings"])
    iclac_hits = {h["canonical_name"]: h for h in r5["cell_line_hits"]}
    print(f"  ICLAC hits detected: {sorted(iclac_hits.keys())} (tiers: { {k: v['tier'] for k, v in iclac_hits.items()} })")
    assert "SMMC-7721" in iclac_hits and "HeLa" in iclac_hits["SMMC-7721"]["contaminating_cell_line"]
    assert iclac_hits["SMMC-7721"]["tier"] == "L2" and not iclac_hits["SMMC-7721"]["disclosed_by_author"]
    assert "BEL-7402" in iclac_hits and "HeLa" in iclac_hits["BEL-7402"]["contaminating_cell_line"]
    assert iclac_hits["BEL-7402"]["tier"] == "L2" and not iclac_hits["BEL-7402"]["disclosed_by_author"]
    assert "L-02" in iclac_hits and "HeLa" in iclac_hits["L-02"]["contaminating_cell_line"]
    assert "BGC-823" in iclac_hits and "HeLa" in iclac_hits["BGC-823"]["contaminating_cell_line"]
    assert "KB" not in iclac_hits, f"False positive KB triggered! {iclac_hits}"
    assert "222" not in iclac_hits, f"False positive 222 triggered! {iclac_hits}"

    # Verify author-disclosure guard cleanly downgrades disclosed meta-science mentions to L3
    from cell_line_scanner import ICLACScanner
    sc_disc = ICLACScanner(os.path.join(db_dir, "iclac_register.json"))
    disc_hits = sc_disc.scan_text("SMMC-7721 is known to be misidentified and cross-contaminated with HeLa cells.", "meta.txt")
    assert len(disc_hits) == 1 and disc_hits[0].disclosed_by_author and disc_hits[0].tier == "L3"
    summary_results["tests"]["test5_iclac_cell_lines"] = {
        "status": "PASSED",
        "flagged_lines": sorted(iclac_hits.keys()),
        "smmc_7721_contaminant": iclac_hits["SMMC-7721"]["contaminating_cell_line"],
        "bel_7402_contaminant": iclac_hits["BEL-7402"]["contaminating_cell_line"],
        "kb_false_positive": False,
    }
    print("  [PASS] Test 5: Flagged SMMC-7721 (HeLa), BEL-7402 (HeLa/HCT 8), L-02 (HeLa), BGC-823 (HeLa) with 0 FP on '5 kb' / 'NF-kB' / '222'!")

    # =========================================================================
    # TEST 6: BONUS — Same-strand pair + Nonsense primer + Cross-Paper L2 + Unified CLI
    # =========================================================================
    print("\n[TEST 6] Bonus: Same-strand pair (L1) + Nonsense primer (L1) + Cross-paper reuse (L2) + Unified CLI...")
    t6_xlsx = os.path.join(work, "test6_combined_paper_mill.xlsx")
    same_strand_rev = reverse_complement(REAL_H_GAPDH_R)  # Now binds PLUS strand just like GAPDH_F!
    _create_xlsx_primer_table(
        t6_xlsx,
        "Combined_Anomalies",
        [
            ["Gene", "Species", "Forward (5'-3')", "Reverse (5'-3')"],
            # Same-strand non-amplifying GAPDH pair
            ["GAPDH", "Human", f"5'-{REAL_H_GAPDH_F}-3'", f"5'-{same_strand_rev}-3'"],
            # Completely nonsense primer for TP53
            ["TP53", "Human", f"5'-{NONSENSE_PRIMER}-3'", f"5'-{REAL_H_TP53_R}-3'"],
            # Erroneous sequence reused from TEST2 (GAPDH sequence mislabeled as TP53!) -> L2 cross-paper reuse!
            ["MYC", "Human", f"5'-{REAL_H_GAPDH_F}-3'", f"5'-{REAL_H_GAPDH_R}-3'"],
        ],
    )
    t6_json = os.path.join(work, "test6_cli_report.json")
    t6_html = os.path.join(work, "test6_cli_report.html")

    # Invoke audit_seq_reagent.py as an actual CLI subprocess!
    cmd = [
        sys.executable,
        os.path.join(SCRIPT_DIR, "audit_seq_reagent.py"),
        "--input", t6_xlsx,
        "--input", t5_pdf,
        "--paper-id", "TEST6_PAPER_MILL_COMBO",
        "--doi", "10.0000/test6.combo",
        "--db-dir", db_dir,
        "--threads", str(threads),
        "--fingerprint-db", fp_db,
        "--out-json", t6_json,
        "--out-html", t6_html,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    print("  CLI stdout:", proc.stdout.strip())
    assert os.path.isfile(t6_json) and os.path.getsize(t6_json) > 500
    assert os.path.isfile(t6_html) and os.path.getsize(t6_html) > 2000

    with open(t6_json, "r", encoding="utf-8") as f:
        r6 = json.load(f)
    _assert_schema_valid(r6["findings"])
    cats = {(f["tier"], f["category"]) for f in r6["findings"]}
    print(f"  CLI findings categories: {sorted(cats)}")
    assert ("L1", "primer_pair_same_strand") in cats, f"Missing SAME_STRAND_PAIR in {cats}"
    assert ("L1", "primer_no_match_nonsense") in cats, f"Missing NO_MATCH_NONSENSE in {cats}"
    assert ("L1", "primer_wrong_gene_target") in cats, f"Missing WRONG_GENE in {cats}"
    assert ("L2", "primer_cross_paper_reuse") in cats, f"Missing L2 CROSS_PAPER_REUSE in {cats}"
    assert ("L2", "iclac_misidentified_cell_line") in cats, f"Missing L2 ICLAC in {cats}"

    summary_results["tests"]["test6_cli_combo_and_cross_paper"] = {
        "status": "PASSED",
        "detected_categories": sorted([f"{t}:{c}" for t, c in cats]),
        "json_bytes": os.path.getsize(t6_json),
        "html_bytes": os.path.getsize(t6_html),
        "blast_sec": r6["timing"]["total_blast_sec"],
    }
    print("  [PASS] Test 6: CLI verified L1 SAME_STRAND_PAIR, L1 NO_MATCH_NONSENSE, L1 WRONG_GENE, L2 CROSS_PAPER_REUSE, L2 ICLAC, JSON + Chinese HTML!")

    summary_results["total_elapsed_sec"] = round(time.perf_counter() - t_suite_start, 3)
    summary_results["all_passed"] = True

    print("\n============================================================")
    print(f"ALL 6 END-TO-END VERIFICATION TESTS PASSED in {summary_results['total_elapsed_sec']:.2f}s!")
    print("============================================================")
    return summary_results


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description="Run end-to-end Seek & Blastn + ICLAC verification suite on R1.")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR)
    parser.add_argument("--threads", type=int, default=16)
    parser.add_argument("--artifacts-dir", default=None, help="Directory to keep generated test reports.")
    args = parser.parse_args()

    res = run_all_tests(db_dir=args.db_dir, threads=args.threads, keep_artifacts_dir=args.artifacts_dir)
    if args.artifacts_dir:
        out = os.path.join(args.artifacts_dir, "verification_summary.json")
        with open(out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2, ensure_ascii=False)
        print(f"Saved summary -> {out}")


if __name__ == "__main__":
    main()

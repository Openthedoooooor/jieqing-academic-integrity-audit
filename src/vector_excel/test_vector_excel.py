"""
Comprehensive End-to-End Verification Suite for Phase 2 Vector/Excel/Stat Forensics.

Runs on R2 using the isolated venv and creates realistic synthetic fixtures verifying:
1. Source Data Excel (.xlsx):
   - (a) Exact 5-value duplicate block -> Tier 1 L1
   - (b) +0.25 constant-offset copied column (2025 Nature pattern) -> Tier 2 L1
   - (c) 1.5*x + 0.1 linear-transformed column -> Tier 3 L1
   - (d) Hidden sheet -> L2
   - (e) Benign time axes, geometric dose axis, integer counts, normalized 1.0 baseline,
         and independent controls -> STRICTLY 0 FALSE POSITIVES
   - Bonus structural check: formula cache tampering (L1), hardcoded override in formula
     column (L2), hidden row with data (L2), post-submission timestamp anomaly (L2).
2. PDF Vector Graphics Forensics (pure vector PDF generated via Matplotlib):
   - Page 1 (XRD-like spectra): Curve A & Curve B with shifted peaks but identical
     high-frequency Gaussian noise -> L1 + side-by-side PNG overlay generated;
     Curve C with identical peak positions to A but independent noise -> 0 FALSE POSITIVES!
   - Page 2: Mirrored noise (L1), dead-flat zero-noise segment (L1/L2), and vector
     scatter plot with translation-shifted point-cloud overlap (L1) + independent group (0 FP).
3. Statistical & Numerical Integrity Suite:
   - GRIM failure vs valid & non-testable controls
   - GRIMMER failure (Allard 2018) vs valid ddof=1 & ddof=0 controls
   - DEBIT failure vs valid binary control
   - statcheck gross decision error `t(28)=1.45, p=0.012` vs valid t/F/chi2/r controls
   - Carlisle-Stouffer-Fisher overly-balanced RCT Table 1 vs genuine randomized Table 1
   - Terminal-digit chi-square & constant-CV anomaly -> strictly L3 triage_only=True
4. Unified CLI (`audit_vector_excel.py`) subprocess execution producing standardized JSON
   and self-contained Chinese HTML forensic report with embedded base64 plots.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
import openpyxl

# Support both module execution and direct script execution
_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR.parent) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR.parent))

from vector_excel.excel_forensics import audit_excel_files
from vector_excel.pdf_vector_spectra import audit_pdf_vectors
from vector_excel.stat_forensics import (
    audit_statistics,
    carlisle_stouffer_fisher_test,
    constant_cv_anomaly_test,
    debit_test,
    grim_test,
    grimmer_test,
    run_statcheck,
    terminal_digit_uniformity_test,
)


def _create_primary_source_data_xlsx(out_path: Path) -> Path:
    rng = np.random.default_rng(20250401)
    wb = openpyxl.Workbook()
    wb.properties.creator = "Dr. Synthetic Author"
    wb.properties.lastModifiedBy = "Dr. Synthetic Author"
    wb.properties.created = datetime(2025, 1, 10, 9, 0, 0, tzinfo=timezone.utc)
    wb.properties.modified = datetime(2025, 1, 12, 14, 30, 0, tzinfo=timezone.utc)

    # Sheet 1: Fig2_Assay
    ws1 = wb.active
    ws1.title = "Fig2_Assay"
    headers1 = [
        "Time (h)",
        "Norm_Ctrl",
        "Cell_Count_Idx",
        "WT_Control",
        "Exact5_Dup",
        "Offset_025",
        "Linear_15x_01",
        "Benign_Independent",
    ]
    ws1.append(headers1)

    # Genuine non-monotonic measurements (10 rows, 4 decimals)
    wt = np.array([1.4281, 3.8914, 2.1745, 5.6302, 4.0829, 7.2156, 3.5518, 6.4903, 2.8471, 5.1264])
    exact5 = np.concatenate([wt[:5], np.round(rng.uniform(1.0, 8.0, size=5), 4)])
    offset_col = np.round(wt + 0.25, 6)  # Classic 2025 Nature +0.25 constant offset
    linear_col = np.round(1.5 * wt + 0.1, 6)  # Linear-scaled non-monotonic duplicate
    benign_indep = np.round(rng.uniform(10.0, 25.0, size=10), 4)
    time_axis = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
    norm_ctrl = [1.0] * 10
    int_counts = [0, 1, 2, 3, 2, 1, 0, 2, 3, 1]

    for i in range(10):
        ws1.append(
            [
                time_axis[i],
                norm_ctrl[i],
                int_counts[i],
                float(wt[i]),
                float(exact5[i]),
                float(offset_col[i]),
                float(linear_col[i]),
                float(benign_indep[i]),
            ]
        )

    # Sheet 2: Fig3_BenignControls (duplicates benign time axis & normalized 1.0 baseline!)
    ws2 = wb.create_sheet("Fig3_BenignControls")
    ws2.append(["Time (h)", "Norm_Baseline", "Dose_uM", "Benign_Sample_2"])
    doses = [0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0, 100000.0, 1000000.0]
    benign2 = np.round(rng.uniform(30.0, 60.0, size=10), 4)
    for i in range(10):
        ws2.append([time_axis[i], 1.0, doses[i], float(benign2[i])])

    # Hidden sheet: HiddenRawData
    ws_hid = wb.create_sheet("HiddenRawData")
    ws_hid.sheet_state = "hidden"
    ws_hid.append(["Note", "Unpublished_Repeat_Value"])
    ws_hid.append(["Original negative trial", 0.0412])
    ws_hid.append(["Original negative trial 2", 0.0398])
    ws_hid.append(["Original negative trial 3", 0.0445])

    wb.save(out_path)
    return out_path


def _create_formula_tamper_xlsx(out_path: Path) -> Path:
    """Create xlsx testing hardcoded override, hidden row, post-submission mod, and formula cache mismatch."""
    wb = openpyxl.Workbook()
    wb.properties.creator = "Lab Researcher"
    wb.properties.modified = datetime(2025, 3, 20, 10, 0, 0, tzinfo=timezone.utc)
    ws = wb.active
    ws.title = "CalcSheet"
    ws.append(["Raw_A", "Doubled_Formula", "Summary_Sum"])
    vals = [1.23, 2.45, 3.67, 4.89, 5.11, 6.33]
    for idx, v in enumerate(vals, start=2):
        ws.cell(row=idx, column=1, value=v)
        if idx == 5:
            # Hardcoded literal override inside formula column!
            ws.cell(row=idx, column=2, value=12.99)
        else:
            ws.cell(row=idx, column=2, value=f"=A{idx}*2")
    ws.cell(row=2, column=3, value="=SUM(A2:A7)")
    # Hidden row with residual data
    ws.cell(row=9, column=1, value=99.876)
    ws.row_dimensions[9].hidden = True
    wb.save(out_path)

    # Inject a tampered cached <v> value for C2 (=SUM(A2:A7), true sum = 23.68, fake cache = 31.50)
    tmp_zip = out_path.with_suffix(".tmp.xlsx")
    with zipfile.ZipFile(out_path, "r") as zin, zipfile.ZipFile(tmp_zip, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "xl/worksheets/sheet1.xml":
                xml_str = data.decode("utf-8")
                # Replace <f>SUM(A2:A7)</f> (no cached v) with tampered cached v=31.50
                xml_str = xml_str.replace(
                    "<f>SUM(A2:A7)</f>",
                    "<f>SUM(A2:A7)</f><v>31.50</v>",
                )
                # Populate cached values for valid B formulas so evaluator checks them too
                for idx, v in enumerate(vals, start=2):
                    if idx != 5:
                        xml_str = xml_str.replace(
                            f"<f>A{idx}*2</f>",
                            f"<f>A{idx}*2</f><v>{v*2:.4f}</v>",
                        )
                data = xml_str.encode("utf-8")
            zout.writestr(item, data)
    tmp_zip.replace(out_path)
    return out_path


def _lorentzian(x: np.ndarray, x0: float, gamma: float, amp: float) -> np.ndarray:
    return amp * (gamma**2) / ((x - x0) ** 2 + gamma**2)


def _create_synthetic_vector_pdf(out_path: Path) -> Path:
    rng = np.random.default_rng(20251215)
    with PdfPages(out_path) as pdf:
        # --------------------------------------------------------------
        # Page 1: XRD-like spectral curves
        #   - Sample A (blue): peaks at 25, 44, 64 + shared_noise
        #   - Sample B (red):  shifted peaks at 31, 53, 71 + vertical offset + SAME shared_noise
        #   - Sample C (green): SAME peak positions (25, 44, 64) as Sample A + INDEPENDENT noise!
        # --------------------------------------------------------------
        x = np.linspace(10.0, 80.0, 400)
        shared_noise = rng.normal(0.0, 0.045, size=len(x))
        indep_noise = rng.normal(0.0, 0.045, size=len(x))

        y_a = (
            0.2
            + _lorentzian(x, 25.0, 1.4, 1.4)
            + _lorentzian(x, 44.0, 1.6, 0.9)
            + _lorentzian(x, 64.0, 1.8, 0.6)
            + shared_noise
        )
        y_b = (
            2.1
            + _lorentzian(x, 31.0, 1.5, 1.2)
            + _lorentzian(x, 53.0, 1.7, 1.0)
            + _lorentzian(x, 71.0, 1.5, 0.7)
            + shared_noise
        )
        y_c = (
            4.0
            + _lorentzian(x, 25.0, 1.4, 1.4)
            + _lorentzian(x, 44.0, 1.6, 0.9)
            + _lorentzian(x, 64.0, 1.8, 0.6)
            + indep_noise
        )

        fig1, ax1 = plt.subplots(figsize=(8.0, 5.2))
        ax1.plot(x, y_a, color="#1f77b4", lw=1.0, label="Sample A (Ref)")
        ax1.plot(x, y_b, color="#d62728", lw=1.0, label="Sample B (Shifted Peaks, Shared Noise)")
        ax1.plot(x, y_c, color="#2ca02c", lw=1.0, label="Sample C (Independent Control)")
        ax1.set_title("Synthetic XRD Vector Spectra")
        ax1.set_xlabel("2-Theta (deg)")
        ax1.set_ylabel("Intensity (a.u.)")
        ax1.legend(loc="upper right")
        pdf.savefig(fig1)
        plt.close(fig1)

        # --------------------------------------------------------------
        # Page 2: Mirrored noise + Dead-flat zero-noise segment + Vector scatter overlap
        # --------------------------------------------------------------
        fig2, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(8.0, 8.2), gridspec_kw={"hspace": 0.35})

        x2 = np.linspace(400.0, 4000.0, 320)
        noise_d = rng.normal(0.0, 0.05, size=len(x2))
        y_d = 0.5 + _lorentzian(x2, 1600.0, 110.0, 1.3) + noise_d
        # Mirrored noise copy on distinct peak
        y_e = 2.6 + _lorentzian(x2, 2900.0, 130.0, 1.1) + noise_d[::-1]
        # Curve F: noisy spectrum with an artificial dead-flat straight-line segment (indices 110..175)
        noise_f = rng.normal(0.0, 0.055, size=len(x2))
        y_f = 4.6 + _lorentzian(x2, 1100.0, 95.0, 1.2) + noise_f
        y_f[110:175] = np.linspace(4.65, 4.65, 65)  # dead-flat zero-noise splice!

        ax_top.plot(x2, y_d, color="#1f77b4", lw=1.0, label="FTIR D")
        ax_top.plot(x2, y_e, color="#9467bd", lw=1.0, label="FTIR E (Mirrored Noise)")
        ax_top.plot(x2, y_f, color="#ff7f0e", lw=1.0, label="FTIR F (Dead-Flat Segment)")
        ax_top.set_title("Synthetic FTIR: Mirrored Noise & Artificial Flat Segment")
        ax_top.legend(loc="upper right", fontsize=8)

        # Vector scatter plot with 3 distinct color/shape groups:
        #   Group 1 (blue circles): 35 pts
        #   Group 2 (red squares): EXACT translation shift (+2.2, +1.5) of Group 1!
        #   Group 3 (green triangles): 35 genuinely independent points!
        pts1 = rng.normal(loc=[3.0, 3.0], scale=[1.2, 1.1], size=(35, 2))
        pts2 = pts1 + np.array([2.2, 1.5])
        pts3 = rng.normal(loc=[7.5, 2.0], scale=[1.1, 1.2], size=(35, 2))

        ax_bot.scatter(pts1[:, 0], pts1[:, 1], c="#1f77b4", marker="o", s=24, edgecolors="none", label="Group 1")
        ax_bot.scatter(pts2[:, 0], pts2[:, 1], c="#d62728", marker="s", s=24, edgecolors="none", label="Group 2 (Shifted Copy)")
        ax_bot.scatter(pts3[:, 0], pts3[:, 1], c="#2ca02c", marker="^", s=26, edgecolors="none", label="Group 3 (Independent)")
        ax_bot.set_title("Synthetic Vector Scatter Plot (Translation-Shifted Overlap)")
        ax_bot.legend(loc="upper left", fontsize=8)

        pdf.savefig(fig2)
        plt.close(fig2)

        # --------------------------------------------------------------
        # Page 3: Embedded paper statistical text (for unified CLI statcheck)
        # --------------------------------------------------------------
        fig3, ax3 = plt.subplots(figsize=(8.0, 4.0))
        ax3.axis("off")
        sample_text = (
            "Results Summary:\n"
            "1. Primary endpoint claimed significance: t(28) = 1.45, p = 0.012.\n"
            "2. Control cohort comparison: t(28) = 2.68, p = 0.012.\n"
            "3. One-way ANOVA across doses: F(2, 57) = 4.15, p = 0.021.\n"
            "4. Categorical responder rate: chi2(1) = 4.20, p = 0.040.\n"
            "5. Biomarker correlation: r(38) = 0.45, p = 0.004.\n"
        )
        ax3.text(0.05, 0.85, sample_text, va="top", ha="left", fontsize=11, family="monospace")
        pdf.savefig(fig3)
        plt.close(fig3)

    return out_path


def run_all_tests(work_dir: Path) -> Dict[str, Any]:
    if work_dir.exists():
        shutil.rmtree(work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    metrics: Dict[str, Any] = {}

    # ==================================================================
    # TEST 1: Source Data Excel Forensics
    # ==================================================================
    xlsx_primary = _create_primary_source_data_xlsx(work_dir / "synthetic_source_data.xlsx")
    ex_res = audit_excel_files([xlsx_primary])
    ex_findings = ex_res["findings"]

    t1_hits = [f for f in ex_findings if f["category"] == "excel_tier1_exact_duplicate"]
    t2_hits = [f for f in ex_findings if f["category"] == "excel_tier2_offset_duplicate"]
    t3_hits = [f for f in ex_findings if f["category"] == "excel_tier3_linear_duplicate"]
    hid_hits = [f for f in ex_findings if f["category"] == "excel_hidden_sheet"]

    # Check exact detection of all 4 injected anomalies
    assert any(
        {"WT_Control", "Exact5_Dup"} == {f["location"]["header_a"], f["location"]["header_b"]}
        and f["metrics"]["length"] == 5
        and f["tier"] == "L1"
        for f in t1_hits
    ), f"Failed to detect Tier 1 exact 5-value duplicate! Hits: {t1_hits}"

    assert any(
        {"WT_Control", "Offset_025"} == {f["location"]["header_a"], f["location"]["header_b"]}
        and abs(abs(f["metrics"]["constant_offset"]) - 0.25) < 1e-6
        and f["tier"] == "L1"
        for f in t2_hits
    ), f"Failed to detect Tier 2 +0.25 constant-offset duplicate! Hits: {t2_hits}"

    assert any(
        {"WT_Control", "Linear_15x_01"} == {f["location"]["header_a"], f["location"]["header_b"]}
        and abs(f["metrics"]["pearson_r"]) > 0.99999
        and (
            (abs(f["metrics"]["slope"] - 1.5) < 1e-4 and abs(f["metrics"]["intercept"] - 0.1) < 1e-4)
            or (abs(f["metrics"]["slope"] - (1.0 / 1.5)) < 1e-4)
        )
        and f["tier"] == "L1"
        for f in t3_hits
    ), f"Failed to detect Tier 3 1.5*x+0.1 linear duplicate! Hits: {t3_hits}"

    assert any(
        f["location"]["sheet"] == "HiddenRawData" and f["tier"] == "L2" for f in hid_hits
    ), f"Failed to detect HiddenRawData sheet! Hits: {hid_hits}"

    # Verify ZERO false positives on ALL benign columns!
    benign_headers = {
        "Time (h)",
        "Norm_Ctrl",
        "Norm_Baseline",
        "Cell_Count_Idx",
        "Dose_uM",
        "Benign_Independent",
        "Benign_Sample_2",
    }
    benign_fps = [
        f
        for f in ex_findings
        if f["location"].get("header_a") in benign_headers or f["location"].get("header_b") in benign_headers
    ]
    assert len(benign_fps) == 0, f"Unexpected false positives on benign columns: {benign_fps}"

    # Bonus structural Excel tamper test + CSV cross-workbook duplication test
    xlsx_tamper = _create_formula_tamper_xlsx(work_dir / "synthetic_formula_tamper.xlsx")
    ex_tamper = audit_excel_files([xlsx_tamper], submission_date="2025-02-01")
    tamper_cats = {f["category"] for f in ex_tamper["findings"]}
    assert "excel_formula_cache_mismatch" in tamper_cats, f"Missed formula cache mismatch: {tamper_cats}"
    assert "excel_hardcoded_override" in tamper_cats, f"Missed hardcoded override: {tamper_cats}"
    assert "excel_hidden_rows_with_data" in tamper_cats, f"Missed hidden row with data: {tamper_cats}"
    assert "excel_post_submission_modification" in tamper_cats, f"Missed post-submission edit: {tamper_cats}"

    # Cross-workbook CSV offset duplicate test (+0.30 offset vs primary xlsx WT_Control)
    csv_cross = work_dir / "supplement_table_s2.csv"
    wt_vals = [1.4281, 3.8914, 2.1745, 5.6302, 4.0829, 7.2156]
    csv_lines = ["Time (h),CrossWorkbook_Offset030"] + [
        f"{i*2},{v + 0.30:.4f}" for i, v in enumerate(wt_vals)
    ]
    csv_cross.write_text("\n".join(csv_lines) + "\n", encoding="utf-8")
    ex_cross = audit_excel_files([xlsx_primary, csv_cross])
    cross_wb_hits = [
        f
        for f in ex_cross["findings"]
        if f["category"] == "excel_tier2_offset_duplicate" and f["location"].get("cross_workbook") is True
    ]
    assert len(cross_wb_hits) >= 1, f"Missed cross-workbook XLSX<->CSV Tier 2 offset duplicate: {ex_cross['findings']}"

    metrics["excel_primary"] = {
        "tier1_hits": len(t1_hits),
        "tier2_hits": len(t2_hits),
        "tier3_hits": len(t3_hits),
        "hidden_sheet_hits": len(hid_hits),
        "benign_false_positives": len(benign_fps),
        "structural_tamper_detected": sorted(tamper_cats),
        "cross_workbook_csv_offset_hits": len(cross_wb_hits),
        "status": "PASS",
    }

    # ==================================================================
    # TEST 2: PDF Vector Graphics Forensics
    # ==================================================================
    pdf_path = _create_synthetic_vector_pdf(work_dir / "synthetic_vector_paper.pdf")
    plots_dir = work_dir / "vector_plots"
    vec_res = audit_pdf_vectors(pdf_path, plots_dir=plots_dir)
    vec_findings = vec_res["findings"]

    # Page 1 curves: blue=#1f77b4 (Sample A), red=#d62728 (Sample B), green=#2ca02c (Sample C independent)
    p1_shared = [
        f
        for f in vec_findings
        if f["category"] == "vector_shared_noise_fingerprint"
        and f["location"]["curve_a"]["page"] == 1
        and f["location"]["curve_b"]["page"] == 1
    ]
    assert len(p1_shared) == 1, f"Expected exactly 1 shared-noise pair on Page 1, got: {p1_shared}"
    p1_hit = p1_shared[0]
    p1_colors = {p1_hit["location"]["curve_a"]["color"], p1_hit["location"]["curve_b"]["color"]}
    assert p1_colors == {"#1f77b4", "#d62728"}, f"Wrong pair flagged on Page 1: {p1_colors}"
    assert p1_hit["tier"] == "L1", f"Expected L1 for shared noise, got {p1_hit['tier']}"
    assert p1_hit["metrics"]["pearson_r"] > 0.95, f"Expected r > 0.95, got {p1_hit['metrics']['pearson_r']}"
    assert p1_hit["evidence_plot"] and Path(p1_hit["evidence_plot"]).exists(), "Overlay PNG not created!"

    # Ensure independent control curve C (#2ca02c on Page 1) has ZERO false positives across entire PDF!
    p1_ctrl_fps = [
        f
        for f in vec_findings
        if (
            (f["location"].get("curve_a", {}).get("page") == 1 and f["location"].get("curve_a", {}).get("color") == "#2ca02c")
            or (f["location"].get("curve_b", {}).get("page") == 1 and f["location"].get("curve_b", {}).get("color") == "#2ca02c")
            or (f["location"].get("page") == 1 and f["location"].get("color") == "#2ca02c")
        )
    ]
    assert len(p1_ctrl_fps) == 0, f"False positive on independent XRD control curve C: {p1_ctrl_fps}"

    # Page 2: mirrored noise + flat segment + scatter point-cloud overlap
    mirror_hits = [f for f in vec_findings if f["category"] == "vector_mirrored_noise_duplicate"]
    flat_hits = [f for f in vec_findings if f["category"] == "vector_flat_zero_noise_segment"]
    scatter_hits = [f for f in vec_findings if f["category"] == "vector_scatter_point_cloud_overlap"]

    assert len(mirror_hits) >= 1 and mirror_hits[0]["tier"] == "L1", f"Missed mirrored noise L1: {mirror_hits}"
    assert len(flat_hits) >= 1, f"Missed dead-flat zero-noise segment: {flat_hits}"
    assert len(scatter_hits) == 1 and scatter_hits[0]["tier"] == "L1", f"Expected 1 scatter overlap L1, got: {scatter_hits}"
    assert scatter_hits[0]["metrics"]["matched_count"] >= 30, f"Low scatter match count: {scatter_hits[0]['metrics']}"
    assert Path(scatter_hits[0]["evidence_plot"]).exists(), "Scatter overlay PNG missing!"

    metrics["pdf_vector"] = {
        "curves_extracted": len(vec_res["curve_inventory"]),
        "scatter_groups_extracted": len(vec_res["scatter_inventory"]),
        "page1_shared_noise_r": p1_hit["metrics"]["pearson_r"],
        "page1_shared_noise_tier": p1_hit["tier"],
        "page1_control_false_positives": len(p1_ctrl_fps),
        "mirrored_noise_hits": len(mirror_hits),
        "flat_segment_hits": len(flat_hits),
        "scatter_overlap_hits": len(scatter_hits),
        "scatter_matched_points": scatter_hits[0]["metrics"]["matched_count"],
        "plots_generated": len(list(plots_dir.glob("*.png"))),
        "status": "PASS",
    }

    # ==================================================================
    # TEST 3: Statistical & Numerical Integrity Suite
    # ==================================================================
    # 3a. GRIM
    g_fail = grim_test("3.45", n=12)
    g_pass = grim_test("3.42", n=12)
    g_nontest = grim_test("3.45", n=150)
    assert g_fail["testable"] and not g_fail["consistent"], f"GRIM failed to catch impossible mean: {g_fail}"
    assert g_pass["testable"] and g_pass["consistent"], f"GRIM FP on valid mean: {g_pass}"
    assert not g_nontest["testable"] and g_nontest["consistent"], f"GRIM FP on non-testable n=150: {g_nontest}"

    # 3b. GRIMMER (Allard 2018 benchmark + ddof=1 & ddof=0 controls)
    gm_fail = grimmer_test("5.22", "1.15", n=18)
    gm_pass_s = grimmer_test("5.22", "1.17", n=18, ddof=1)
    gm_pass_p = grimmer_test("5.50", "2.87", n=10, ddof=0)  # [1..10] has mean=5.50, pop_sd=2.8723
    assert not gm_fail["consistent"], f"GRIMMER failed to catch impossible SD: {gm_fail}"
    assert gm_pass_s["consistent_sample_sd"], f"GRIMMER FP on valid sample SD: {gm_pass_s}"
    assert gm_pass_p["consistent_pop_sd"], f"GRIMMER FP on valid population SD: {gm_pass_p}"

    # 3c. DEBIT
    db_fail = debit_test("0.50", "0.25", n=40)
    db_pass = debit_test("0.50", "0.51", n=40)
    assert not db_fail["consistent"], f"DEBIT failed to catch impossible binary SD: {db_fail}"
    assert db_pass["consistent"], f"DEBIT FP on valid binary SD: {db_pass}"

    # 3d. statcheck (gross significance flip vs valid controls)
    sc_text = (
        "Primary outcome showed significance, t(28) = 1.45, p = 0.012. "
        "Valid controls: t(28) = 2.68, p = 0.012; F(2, 57) = 4.15, p = 0.021; "
        "chi2(1) = 4.20, p = 0.040; r(38) = 0.45, p = 0.004."
    )
    sc_res = run_statcheck(sc_text)
    assert len(sc_res) == 5, f"Expected 5 extracted stat expressions, got {len(sc_res)}: {sc_res}"
    inconsistent_sc = [r for r in sc_res if not r["consistent"]]
    assert len(inconsistent_sc) == 1, f"Expected exactly 1 statcheck inconsistency, got: {inconsistent_sc}"
    assert inconsistent_sc[0]["decision_error"] is True, f"Expected gross decision_error=True: {inconsistent_sc[0]}"
    assert abs(inconsistent_sc[0]["p_recomputed"] - 0.158176) < 1e-4

    # 3e. Carlisle-Stouffer-Fisher RCT Table 1
    # Fabricated overly-balanced Table 1 (12 variables with near-identical means across groups)
    fake_t1 = [
        {
            "name": f"BaselineVar_{k}",
            "groups": [
                {"mean": 50.0 + k * 2.0, "sd": 8.0, "n": 50},
                {"mean": 50.0 + k * 2.0 + 0.03, "sd": 8.0, "n": 50},
            ],
        }
        for k in range(12)
    ]
    csf_fake = carlisle_stouffer_fisher_test(fake_t1)
    assert csf_fake["anomalous"] and csf_fake["direction"] == "too_similar_overbalanced", f"CSF missed fake Table 1: {csf_fake}"

    # Genuine randomized Table 1
    rng_t1 = np.random.default_rng(42)
    real_t1 = []
    for k in range(12):
        g1 = rng_t1.normal(50.0 + k, 8.0, size=50)
        g2 = rng_t1.normal(50.0 + k, 8.0, size=50)
        real_t1.append(
            {
                "name": f"RealVar_{k}",
                "groups": [
                    {"mean": float(np.mean(g1)), "sd": float(np.std(g1, ddof=1)), "n": 50},
                    {"mean": float(np.mean(g2)), "sd": float(np.std(g2, ddof=1)), "n": 50},
                ],
            }
        )
    csf_real = carlisle_stouffer_fisher_test(real_t1)
    assert not csf_real["anomalous"], f"CSF FP on genuine randomized Table 1: {csf_real}"

    # 3f. Terminal-digit chi-square & Constant-CV (strictly L3 triage!)
    biased_nums = [f"{10 + i}.{i % 10}3" for i in range(45)] + [f"{20 + i}.17" for i in range(15)]
    uniform_nums = [f"{10 + i}.{i % 10}" for i in range(100)]
    td_bad = terminal_digit_uniformity_test(biased_nums)
    td_ok = terminal_digit_uniformity_test(uniform_nums)
    assert td_bad["flagged_l3"] and td_bad["triage_only"], f"Terminal digit missed biased digits: {td_bad}"
    assert not td_ok["flagged_l3"], f"Terminal digit FP on uniform digits: {td_ok}"

    const_cv_pairs = [(10.0 * k, 1.0 * k) for k in range(1, 11)]  # exact 10% CV
    normal_cv_pairs = [(10.0, 1.2), (22.0, 4.9), (15.0, 0.8), (40.0, 9.5), (18.0, 3.1), (35.0, 2.2), (12.0, 3.4)]
    cv_bad = constant_cv_anomaly_test(const_cv_pairs)
    cv_ok = constant_cv_anomaly_test(normal_cv_pairs)
    assert cv_bad["flagged_l3"] and cv_bad["triage_only"], f"Constant CV missed 10% CV: {cv_bad}"
    assert not cv_ok["flagged_l3"], f"Constant CV FP on normal pairs: {cv_ok}"

    # Combined orchestrator check verifying strict tiering
    stat_audit = audit_statistics(
        text=sc_text,
        grim_cases=[{"label": "BadMean", "mean": "3.45", "n": 12}, {"label": "GoodMean", "mean": "3.42", "n": 12}],
        grimmer_cases=[{"label": "BadSD", "mean": "5.22", "sd": "1.15", "n": 18}, {"label": "GoodSD", "mean": "5.22", "sd": "1.17", "n": 18}],
        debit_cases=[{"label": "BadBin", "mean": "0.50", "sd": "0.25", "n": 40}, {"label": "GoodBin", "mean": "0.50", "sd": "0.51", "n": 40}],
        table1_variables=fake_t1,
        raw_number_strings=biased_nums,
        mean_sd_pairs=const_cv_pairs,
    )
    stat_by_cat = {f["category"]: f for f in stat_audit["findings"]}
    assert stat_by_cat["stat_statcheck_decision_error"]["tier"] == "L1"
    assert stat_by_cat["stat_grim_inconsistency"]["tier"] == "L2"
    assert stat_by_cat["stat_grimmer_inconsistency"]["tier"] == "L2"
    assert stat_by_cat["stat_debit_inconsistency"]["tier"] == "L2"
    assert stat_by_cat["stat_terminal_digit_non_uniformity"]["tier"] == "L3"
    assert stat_by_cat["stat_terminal_digit_non_uniformity"]["triage_only"] is True
    assert stat_by_cat["stat_constant_cv_anomaly"]["tier"] == "L3"
    assert stat_by_cat["stat_constant_cv_anomaly"]["triage_only"] is True

    # Ensure zero false positives from valid controls
    flagged_labels = {f["location"].get("label") for f in stat_audit["findings"]}
    assert not ({"GoodMean", "GoodSD", "GoodBin"} & flagged_labels), f"Control stat wrongly flagged: {flagged_labels}"

    metrics["stat_forensics"] = {
        "grim_detected": True,
        "grimmer_detected": True,
        "debit_detected": True,
        "statcheck_extracted": len(sc_res),
        "statcheck_flagged": len(inconsistent_sc),
        "statcheck_recomputed_p": inconsistent_sc[0]["p_recomputed"],
        "csf_fake_p_similar": csf_fake["p_stouffer_too_similar"],
        "csf_real_anomalous": csf_real["anomalous"],
        "l3_triage_only_verified": True,
        "control_false_positives": 0,
        "status": "PASS",
    }

    # ==================================================================
    # TEST 4: Unified CLI (`audit_vector_excel.py`) End-to-End Subprocess
    # ==================================================================
    cli_out_dir = work_dir / "unified_cli_out"
    stat_cfg_path = work_dir / "stat_config.json"
    stat_cfg_path.write_text(
        json.dumps(
            {
                "grim_cases": [
                    {"label": "Table2_Score", "mean": "3.45", "n": 12},
                    {"label": "Table2_Valid", "mean": "3.42", "n": 12},
                ],
                "table1_variables": fake_t1,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    cmd = [
        sys.executable,
        str(_THIS_DIR / "audit_vector_excel.py"),
        "--paper-id",
        "SYNTH_E2E_2025",
        "--pdf",
        str(pdf_path),
        "--excel",
        str(xlsx_primary),
        "--out-dir",
        str(cli_out_dir),
        "--stat-config-json",
        str(stat_cfg_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    assert proc.returncode == 0, f"Unified CLI failed (rc={proc.returncode}):\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"

    json_report_path = cli_out_dir / "SYNTH_E2E_2025_audit.json"
    html_report_path = cli_out_dir / "SYNTH_E2E_2025_report.html"
    assert json_report_path.exists(), "Unified JSON report missing!"
    assert html_report_path.exists(), "Unified Chinese HTML report missing!"

    unified_data = json.loads(json_report_path.read_text(encoding="utf-8"))
    html_content = html_report_path.read_text(encoding="utf-8")
    assert unified_data["summary"]["overall_risk_level"] == "HIGH_L1"
    assert unified_data["summary"]["counts_by_tier"]["L1"] >= 6  # Excel T1/T2/T3 + PDF shared/mirrored/scatter + statcheck
    assert "data:image/png;base64," in html_content, "Base64 embedded PNG plots missing from HTML report!"
    assert "合规与复核声明" in html_content, "Chinese disclaimer missing from HTML report!"

    metrics["unified_cli"] = {
        "exit_code": proc.returncode,
        "overall_risk_level": unified_data["summary"]["overall_risk_level"],
        "counts_by_tier": unified_data["summary"]["counts_by_tier"],
        "counts_by_engine": unified_data["summary"]["counts_by_engine"],
        "json_bytes": json_report_path.stat().st_size,
        "html_bytes": html_report_path.stat().st_size,
        "embedded_png_count": html_content.count("data:image/png;base64,"),
        "status": "PASS",
    }

    return metrics


if __name__ == "__main__":
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp(prefix="ve_e2e_"))
    results = run_all_tests(out_dir)
    print(json.dumps(results, ensure_ascii=False, indent=2))
    print("\nALL_VECTOR_EXCEL_TESTS_PASSED")

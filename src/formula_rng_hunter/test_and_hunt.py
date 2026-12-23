#!/usr/bin/env python3
"""
test_and_hunt.py
----------------
1. Comprehensive synthetic self-test suite verifying EVERY detector in:
   - excel_formula_rng_hunter.py (F1, F2a, F2b, F2c, F2d, F3, F4a, F4b)
   - sequencing_rng_detector.py (S1a, S1b, S1c, S2a, S2b, S3a, S3b)
   PLUS realistic clean biological controls asserting ZERO false positives!
2. Live parallel forensic hunt across:
   - Existing real supplementary/Source Data files on R2 (read-only)
   - Freshly harvested PMC OA / GEO NSFC Jieqing supplementary tables on R2.

Author: Agent 11
"""

from __future__ import annotations

import concurrent.futures
import gzip
import json
import math
import os
import re
import sys
import tempfile
import time
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import openpyxl
from openpyxl.comments import Comment
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import excel_formula_rng_hunter as efh
import sequencing_rng_detector as srd


# ===========================================================================
# PART 1: SYNTHETIC SELF-TEST FIXTURE GENERATORS
# ===========================================================================

def _inject_cached_value_override(xlsx_path: str, sheet_xml_path: str, cell_ref: str, formula: str, fake_cached_val: str) -> None:
    """Rewrites a cell in sheet XML to contain both <f>formula</f> and a contradicting <v>fake_cached_val</v>."""
    tmp = xlsx_path + ".tmp.zip"
    with zipfile.ZipFile(xlsx_path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == sheet_xml_path:
                txt = data.decode("utf-8")
                # Replace existing cell element for cell_ref
                pat = re.compile(rf'<c r="{re.escape(cell_ref)}"[^>]*>.*?</c>', re.DOTALL)
                repl = f'<c r="{cell_ref}"><f>{formula}</f><v>{fake_cached_val}</v></c>'
                new_txt, n_sub = pat.subn(repl, txt, count=1)
                if n_sub == 0:
                    raise RuntimeError(f"Could not find cell {cell_ref} in {sheet_xml_path}")
                data = new_txt.encode("utf-8")
            zout.writestr(item, data)
    os.replace(tmp, xlsx_path)


def build_synthetic_fixtures(out_dir: Path) -> Dict[str, str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(20261215)
    paths: Dict[str, str] = {}

    # -----------------------------------------------------------------------
    # 1. POS_F1_F2_F3: Formula Leaks (RNG, Perturbation, Stat Tweak, Ext Link,
    #    Cached-Value Override, Hidden Sheet, Tampering Comment)
    # -----------------------------------------------------------------------
    p1 = str(out_dir / "pos_f1_f2_f3_formula_tamper.xlsx")
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Western_Quant"
    ws.append(["Sample", "Ctrl", "Treat_A", "Treat_B", "Summary"])
    base_vals = [10.42, 12.18, 9.87, 11.55, 13.04, 10.91]
    for idx, bv in enumerate(base_vals, start=2):
        ws[f"A{idx}"] = f"Mouse_{idx-1}"
        ws[f"B{idx}"] = bv
    # F1: Direct RNG & inverse distribution leaks
    ws["C2"] = "=RANDBETWEEN(10, 50)"
    ws["C3"] = "=B3*(1+0.05*RAND())"
    ws["C4"] = "=_xlfn.RANDARRAY(1,1)"
    ws["C5"] = "=NORM.INV(RAND(), 12.5, 0.8)"
    # F2a: Hardcoded cross-cell perturbations
    ws["D2"] = "=B2*1.04"
    ws["D3"] = "=B3+0.25"
    ws["D4"] = "=B4-0.13"
    ws["D5"] = "=B5*0.96"
    # F2b: Hardcoded tweaks to AVERAGE & STDEV
    ws["E2"] = "=AVERAGE(B2:B7)+0.35"
    ws["E3"] = "=STDEV(B2:B7)*0.5"
    # F2c: External workbook link
    ws["E4"] = "='[secret_draft.xlsx]RawData'!B2"
    # Placeholder for F2d cached-value override (AVERAGE(B2:B7) = 11.328333, fake cached = 25.0)
    ws["E5"] = "=AVERAGE(B2:B7)"
    # F3: Tampering comment
    ws["B4"].comment = Comment("Adjusted outlier replicate manually to make p < 0.05", "Author_X")

    # F3: veryHidden sheet with numeric payload
    ws_hid = wb.create_sheet("Raw_Unedited_Backup")
    ws_hid.sheet_state = "veryHidden"
    ws_hid.append(["ID", "Orig_Val1", "Orig_Val2"])
    for r in range(2, 12):
        ws_hid.append([f"M{r-1}", float(rng.normal(10, 2)), float(rng.normal(10.2, 2))])

    wb.save(p1)
    # Inject F2d cached-value mismatch directly into sheet1.xml
    _inject_cached_value_override(p1, "xl/worksheets/sheet1.xml", "E5", "AVERAGE(B2:B7)", "25.0000")
    paths["pos_f1_f2_f3"] = p1

    # -----------------------------------------------------------------------
    # 2. POS_F4: Post-Paste Jitter Clones (Multiplicative Uniform, Additive
    #    RANDBETWEEN Grid) + Constant-CV Fabricated Replicates
    # -----------------------------------------------------------------------
    p2 = str(out_dir / "pos_f4_post_paste_jitter_and_cv.xlsx")
    wb2 = openpyxl.Workbook()
    ws_j = wb2.active
    ws_j.title = "PostPaste_Jitter"
    ws_j.append(["Gene", "Ctrl_Raw", "Fake_Mult_Uniform", "Fake_Grid_RandBetween"])
    n_j = 30
    a_vals = rng.lognormal(mean=2.5, sigma=0.7, size=n_j)
    # B = A * (1 + U(-0.03, 0.03))
    b_vals = a_vals * (1.0 + rng.uniform(-0.03, 0.03, size=n_j))
    # C = A + RANDBETWEEN(-2, 2) (exact integer grid on 4-decimal floats!)
    grid_noise = rng.integers(-2, 3, size=n_j)
    # ensure non-zero
    grid_noise[grid_noise == 0] = 1
    c_vals = a_vals + grid_noise
    for i in range(n_j):
        ws_j.append([f"G{i+1}", round(float(a_vals[i]), 5), round(float(b_vals[i]), 5), round(float(c_vals[i]), 5)])

    # Constant-CV sheet: 15 groups x 3 replicates where every group is forced to CV = 5.0% +/- 0.2%
    ws_cv = wb2.create_sheet("Constant_CV_Replicates")
    ws_cv.append(["Group", "Rep1", "Rep2", "Rep3"])
    means_cv = rng.uniform(5.0, 80.0, size=15)
    for idx, mu in enumerate(means_cv, start=1):
        target_cv = 0.05 + rng.uniform(-0.002, 0.002)
        sd = mu * target_cv
        # 3 replicates with exact sample sd ≈ sd: [mu - sd, mu, mu + sd]
        ws_cv.append([f"Grp_{idx}", round(float(mu - sd), 4), round(float(mu), 4), round(float(mu + sd), 4)])
    # Horizontal GraphPad Prism row-offset block test (B = A - 38 across 12 columns!)
    ws_hr = wb2.create_sheet("Prism_Horizontal_RowOffset")
    ws_hr.append(["Group"] + [f"Rep_{k}" for k in range(1, 13)])
    row_base = np.array([62.4, 58.1, 71.9, 64.2, 55.8, 69.3, 61.7, 74.5, 59.0, 66.8, 63.1, 70.2])
    ws_hr.append(["Ctrl"] + [float(x) for x in row_base])
    ws_hr.append(["Fake_Offset_Minus38"] + [round(float(x - 38.0), 4) for x in row_base])

    # F5 (SEQ6 cyclic 6-digit keyboard runs) & F6 (Symmetric rounded triplicate offset Rep2=Rep1+d, Rep3=Rep1-d)
    ws_f56 = wb2.create_sheet("SEQ6_and_SymTriplicate")
    ws_f56.append(["Dose", "Rep1", "Rep2", "Rep3"])
    seq6_centers = [1.2345678, 2.8765432, 3.0123456, 4.5432109, 5.1987654, 6.4567890]
    delta = 0.0325
    for idx_d, cval in enumerate(seq6_centers, start=1):
        ws_f56.append([f"Dose_{idx_d}", round(cval, 7), round(cval + delta, 7), round(cval - delta, 7)])
    wb2.save(p2)
    paths["pos_f4"] = p2

    # -----------------------------------------------------------------------
    # 3. NEG_CLEAN_EXCEL: Realistic Clean Biological Source Data (0 FP target)
    # -----------------------------------------------------------------------
    p_neg_x = str(out_dir / "neg_clean_biological.xlsx")
    wb_c = openpyxl.Workbook()
    ws_c = wb_c.active
    ws_c.title = "qPCR_and_Assays"
    ws_c.append(["Time_hr", "Ct_Ref", "Ct_Target", "dCt", "FoldChange", "Unit_Conv_ms"])
    for i in range(1, 26):
        row = i + 1
        if i == 1:
            ws_c[f"A{row}"] = 0
        else:
            ws_c[f"A{row}"] = f"=A{row-1}+2"  # benign time axis sequence!
        ws_c[f"B{row}"] = round(float(rng.normal(18.5, 0.4)), 3)
        ws_c[f"C{row}"] = round(float(rng.normal(22.0, 1.5)), 3)
        ws_c[f"D{row}"] = f"=C{row}-B{row}"
        ws_c[f"E{row}"] = f"=2^-(D{row}-$D$2)"
        ws_c[f"F{row}"] = f"=A{row}*1000"
    ws_c["H1"] = "Stats"
    ws_c["H2"] = "=AVERAGE(B2:B26)"
    ws_c["H3"] = "=STDEV.S(B2:B26)"
    ws_c["H4"] = "=STDEV.S(B2:B26)/SQRT(COUNT(B2:B26))"
    ws_c["H5"] = "=T.INV.2T(0.05, COUNT(B2:B26)-1)*STDEV.S(B2:B26)/SQRT(COUNT(B2:B26))"
    ws_c["H6"] = "=LOG2(E2+1)"
    ws_c["H7"] = "=T.TEST(B2:B13, B14:B26, 2, 2)"

    # Sheet 2: Clean realistic Gaussian biological replicates (30 genes x 3 replicates, CV ~ 8% natural chi-distributed)
    ws_c2 = wb_c.create_sheet("Clean_Gaussian_Reps")
    ws_c2.append(["Protein", "WT_1", "WT_2", "WT_3"])
    base_p = rng.lognormal(mean=3.0, sigma=0.8, size=30)
    for i, bp in enumerate(base_p, start=1):
        # Genuine Gaussian biological noise (different natural CV per protein)
        true_cv = rng.uniform(0.04, 0.16)
        r1 = float(bp * rng.normal(1.0, true_cv))
        r2 = float(bp * rng.normal(1.0, true_cv))
        r3 = float(bp * rng.normal(1.0, true_cv))
        ws_c2.append([f"Prot_{i}", round(max(0.1, r1), 4), round(max(0.1, r2), 4), round(max(0.1, r3), 4)])
    # Sheet 3: Smooth diverging biological FRAP curves (MUST NOT false-positive as uniform jitter!)
    ws_frap = wb_c.create_sheet("Clean_Smooth_FRAP_Curves")
    ws_frap.append(["Time_s", "WT_FRAP", "Mutant_FRAP"])
    t_arr = np.linspace(0, 60, 60)
    frap_wt = 100.0 * (1.0 - 0.65 * np.exp(-t_arr / 15.0))
    frap_mut = 100.0 * (1.0 - 0.65 * np.exp(-t_arr / 16.2))
    for i in range(60):
        ws_frap.append([round(float(t_arr[i]), 3), round(float(frap_wt[i]), 5), round(float(frap_mut[i]), 5)])
    wb_c.save(p_neg_x)
    paths["neg_clean_excel"] = p_neg_x

    # -----------------------------------------------------------------------
    # 4. POS_SEQ_JITTER: RNA-seq NB Counts + Jitter-Cloned Sample + Exact Clone + Excel Dates
    # -----------------------------------------------------------------------
    p_seq_pos = str(out_dir / "pos_rnaseq_jitter_and_clone.tsv")
    n_g = 2000
    # Realistic Zipfian / log-normal base expression with zeros
    mu_g = np.zeros(n_g)
    expressed = rng.random(n_g) > 0.20
    mu_g[expressed] = np.exp(rng.normal(4.5, 2.2, size=np.sum(expressed)))
    mu_g = np.clip(mu_g, 0, 200000)

    def _nb_sample(mu_vec: np.ndarray, disp: float = 0.08) -> np.ndarray:
        out = np.zeros_like(mu_vec, dtype=int)
        pos = mu_vec > 0
        # Gamma-Poisson NB: shape = 1/disp, scale = mu * disp
        lam = rng.gamma(shape=1.0 / disp, scale=mu_vec[pos] * disp)
        out[pos] = rng.poisson(np.clip(lam, 0, 1e7))
        return out

    s1 = _nb_sample(mu_g)
    s2 = _nb_sample(mu_g)
    s3 = _nb_sample(mu_g)
    # Fabricated S4: multiplicative uniform jitter +/- 4% on S1 (violates BOTH uniform box & Poisson law!)
    s4_jitter = np.round(s1 * (1.0 + rng.uniform(-0.04, 0.04, size=n_g))).astype(int)
    # Fabricated S5: exact copy of S2
    s5_clone = s2.copy()

    genes = [f"GENE_{i:04d}" for i in range(n_g)]
    genes[10] = "1-Mar"
    genes[11] = "2-Sep"
    genes[12] = "4-Oct"
    df_pos = pd.DataFrame({
        "GeneSymbol": genes,
        "Ctrl_1": s1,
        "Ctrl_2": s2,
        "Ctrl_3": s3,
        "Treat_JitterClone": s4_jitter,
        "Treat_ExactClone": s5_clone,
    })
    df_pos.to_csv(p_seq_pos, sep="\t", index=False)
    paths["pos_seq_jitter"] = p_seq_pos

    # -----------------------------------------------------------------------
    # 5. POS_SEQ_SYNTH_DIST: Pure RANDBETWEEN Synthetic Count Table
    # -----------------------------------------------------------------------
    p_seq_synth = str(out_dir / "pos_rnaseq_synthetic_uniform.csv")
    df_syn = pd.DataFrame({
        "Gene": [f"G_{i}" for i in range(1000)],
        "S1": rng.integers(100, 900, size=1000),
        "S2": rng.integers(100, 900, size=1000),
        "S3": rng.integers(100, 900, size=1000),
        "S4": rng.integers(100, 900, size=1000),
    })
    df_syn.to_csv(p_seq_synth, index=False)
    paths["pos_seq_synth"] = p_seq_synth

    # -----------------------------------------------------------------------
    # 6. NEG_CLEAN_RNASEQ: Clean Realistic NB RNA-seq Matrix (0 FP target)
    # -----------------------------------------------------------------------
    p_seq_neg = str(out_dir / "neg_clean_rnaseq_counts.tsv")
    mu_treat = mu_g.copy()
    de_idx = rng.choice(np.where(expressed)[0], size=200, replace=False)
    mu_treat[de_idx[:100]] *= rng.uniform(2.0, 6.0, size=100)
    mu_treat[de_idx[100:]] *= rng.uniform(0.15, 0.5, size=100)
    df_clean = pd.DataFrame({
        "GeneSymbol": [f"ENSG{i:011d}" for i in range(n_g)],
        "WT_1": _nb_sample(mu_g),
        "WT_2": _nb_sample(mu_g),
        "WT_3": _nb_sample(mu_g),
        "KO_1": _nb_sample(mu_treat),
        "KO_2": _nb_sample(mu_treat),
        "KO_3": _nb_sample(mu_treat),
    })
    df_clean.to_csv(p_seq_neg, sep="\t", index=False)
    paths["neg_clean_rnaseq"] = p_seq_neg

    # -----------------------------------------------------------------------
    # 7. POS_FASTQ_SYNTH: Synthetic RNG FASTQ (Flat Q + Uniform 25% ACGT)
    # -----------------------------------------------------------------------
    p_fq_pos = str(out_dir / "pos_synthetic_rng.fastq.gz")
    bases = np.array(list("ACGT"))
    with gzip.open(p_fq_pos, "wt", encoding="ascii") as fh:
        for i in range(500):
            seq = "".join(rng.choice(bases, size=100))
            q_vals = rng.integers(25, 40, size=100)  # flat uniform across all cycles!
            qual = "".join(chr(int(q) + 33) for q in q_vals)
            fh.write(f"@SYNTH_READ_{i}\n{seq}\n+\n{qual}\n")
    paths["pos_fastq_synth"] = p_fq_pos

    # -----------------------------------------------------------------------
    # 8. NEG_FASTQ_CLEAN: Realistic Illumina RNA-seq FASTQ (0 FP target)
    # -----------------------------------------------------------------------
    p_fq_neg = str(out_dir / "neg_clean_illumina.fastq.gz")
    # Human-like GC ~ 42%, CpG depletion, 5' random-hexamer bias, 3' Phred decay
    with gzip.open(p_fq_neg, "wt", encoding="ascii") as fh:
        for i in range(500):
            seq_chars = []
            prev = ""
            for pos in range(100):
                # 5' hexamer bias in first 10 bases
                if pos < 10:
                    probs = [0.33, 0.17, 0.28, 0.22] if pos % 2 == 0 else [0.22, 0.28, 0.19, 0.31]
                elif prev == "C":
                    # CpG depletion!
                    probs = [0.32, 0.25, 0.07, 0.36]
                else:
                    probs = [0.29, 0.21, 0.21, 0.29]
                ch = str(rng.choice(bases, p=probs))
                seq_chars.append(ch)
                prev = ch
            # Phred profile: starts ~36, decays to ~26 at 3' end with right-skewed tail
            q_chars = []
            for pos in range(100):
                mean_q = 36.5 - 10.0 * (pos / 99.0) ** 2
                q = int(np.clip(round(mean_q - rng.exponential(1.8)), 2, 41))
                q_chars.append(chr(q + 33))
            fh.write(f"@ILLUMINA_READ_{i}\n{''.join(seq_chars)}\n+\n{''.join(q_chars)}\n")
    paths["neg_fastq_clean"] = p_fq_neg

    return paths


def run_selftest(real_sra_fastq: str = "") -> Dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="formula_rng_selftest_") as td:
        fixtures = build_synthetic_fixtures(Path(td))
        report: Dict[str, Any] = {"tests": [], "passed": 0, "failed": 0, "fp_count": 0}

        def _record(name: str, ok: bool, details: Dict[str, Any]) -> None:
            report["tests"].append({"test": name, "passed": ok, "details": details})
            if ok:
                report["passed"] += 1
            else:
                report["failed"] += 1

        # Test 1: POS F1 + F2 + F3
        r1 = efh.scan_file(fixtures["pos_f1_f2_f3"])
        dets1 = Counter(f["detector"] for f in r1["findings"])
        l1_dets1 = {f["detector"] for f in r1["findings"] if f["severity"] == "L1_SMOKING_GUN"}
        req1 = {"F1_RNG_FORMULA", "F2a_PERTURB_FORMULA", "F2b_STAT_TWEAK", "F2c_EXT_LINK", "F2d_CACHE_MISMATCH", "F3_HIDDEN_SHEET", "F3_COMMENT"}
        ok1 = req1.issubset(set(dets1.keys())) and {"F1_RNG_FORMULA", "F2a_PERTURB_FORMULA", "F2b_STAT_TWEAK", "F2d_CACHE_MISMATCH"}.issubset(l1_dets1)
        _record("POS_F1_F2_F3_Excel_Formulas_Hidden_Comments_Cache", ok1, {
            "detected_counts": dict(dets1),
            "l1_detectors": sorted(l1_dets1),
            "missing": sorted(req1 - set(dets1.keys())),
        })

        # Test 2: POS F4 Post-Paste Jitter + Grid + Constant-CV
        r2 = efh.scan_file(fixtures["pos_f4"])
        dets2 = Counter(f["detector"] for f in r2["findings"])
        l1_f4a = [f for f in r2["findings"] if f["detector"] == "F4a_JITTER_CLONE" and f["severity"] == "L1_SMOKING_GUN"]
        l1_f4b = [f for f in r2["findings"] if f["detector"] == "F4b_CONSTANT_CV" and f["severity"] == "L1_SMOKING_GUN"]
        l1_f4c = [f for f in r2["findings"] if f["detector"] == "F4c_CONST_OFFSET_CLONE" and f["severity"] == "L1_SMOKING_GUN"]
        l1_f5 = [f for f in r2["findings"] if f["detector"] == "F5_SEQ6_KEYBOARD_RUN" and f["severity"] == "L1_SMOKING_GUN"]
        l1_f6 = [f for f in r2["findings"] if f["detector"] == "F6_SYM_TRIPLICATE_OFFSET" and f["severity"] == "L1_SMOKING_GUN"]
        ok2 = len(l1_f4a) >= 2 and len(l1_f4b) >= 1 and len(l1_f4c) >= 1 and len(l1_f5) >= 1 and len(l1_f6) >= 1
        _record("POS_F4_F5_F6_Jitter_Grid_CV_RowOffset_SEQ6_SymTrip", ok2, {
            "detected_counts": dict(dets2),
            "l1_jitter_hits": len(l1_f4a),
            "l1_cv_hits": len(l1_f4b),
            "l1_const_offset_hits": len(l1_f4c),
            "l1_seq6_hits": len(l1_f5),
            "l1_sym_triplicate_hits": len(l1_f6),
            "summaries": [f["summary"] for f in r2["findings"]],
        })

        # Test 3: NEG Clean Biological Excel (MUST have 0 L1 & 0 L2)
        r3 = efh.scan_file(fixtures["neg_clean_excel"])
        fps3 = [f for f in r3["findings"] if f["severity"] in ("L1_SMOKING_GUN", "L2_NEEDS_INSPECTION")]
        ok3 = len(fps3) == 0 and r3["stats"]["benign_formulas"] >= 70
        report["fp_count"] += len(fps3)
        _record("NEG_Clean_Biological_Excel_Zero_FP", ok3, {
            "benign_formulas_whitelisted": r3["stats"]["benign_formulas"],
            "false_positives": fps3,
        })

        # Test 4: POS RNA-seq Jitter Clone + Exact Clone + Excel Date Genes (0 FP on clean pairs!)
        r4 = srd.scan_expression_file(fixtures["pos_seq_jitter"])
        dets4 = Counter(f["detector"] for f in r4["findings"])
        # Check no clean pair (Ctrl_1/Ctrl_2/Ctrl_3) was flagged!
        clean_pair_fps = [
            f for f in r4["findings"]
            if f["severity"] in ("L1_SMOKING_GUN", "L2_NEEDS_INSPECTION")
            and "Jitter" not in f["location"] and "Exact" not in f["location"]
        ]
        ok4 = (
            dets4["S1a_EXACT_CLONE"] >= 1
            and dets4["S1b_JITTER_CLONE"] >= 1
            and dets4["S1c_POISSON_VIOLATION"] >= 1
            and dets4["S2b_EXCEL_DATE_GENE"] >= 1
            and len(clean_pair_fps) == 0
        )
        report["fp_count"] += len(clean_pair_fps)
        _record("POS_RNAseq_JitterClone_ExactClone_Poisson_DateGenes", ok4, {
            "detected_counts": dict(dets4),
            "clean_pair_false_positives": clean_pair_fps,
            "summaries": [f["summary"] for f in r4["findings"]],
        })

        # Test 5: POS Synthetic Uniform Count Matrix
        r5 = srd.scan_expression_file(fixtures["pos_seq_synth"])
        dets5 = Counter(f["detector"] for f in r5["findings"])
        ok5 = dets5["S2a_SYNTHETIC_DIST"] >= 1
        _record("POS_RNAseq_Synthetic_Uniform_CountTable", ok5, {
            "detected_counts": dict(dets5),
            "summaries": [f["summary"] for f in r5["findings"]],
        })

        # Test 6: NEG Clean Realistic NB RNA-seq Matrix (0 FP)
        r6 = srd.scan_expression_file(fixtures["neg_clean_rnaseq"])
        fps6 = [f for f in r6["findings"] if f["severity"] in ("L1_SMOKING_GUN", "L2_NEEDS_INSPECTION")]
        ok6 = len(fps6) == 0
        report["fp_count"] += len(fps6)
        _record("NEG_Clean_RNAseq_NB_Matrix_Zero_FP", ok6, {
            "false_positives": fps6,
            "tables": r6["tables"],
        })

        # Test 7: POS Synthetic RNG FASTQ
        r7 = srd.scan_fastq_file(fixtures["pos_fastq_synth"])
        dets7 = Counter(f["detector"] for f in r7["findings"])
        ok7 = dets7["S3a_FLAT_PHRED"] >= 1 and dets7["S3b_UNIFORM_SEQ"] >= 1
        _record("POS_Synthetic_RNG_FASTQ", ok7, {
            "detected_counts": dict(dets7),
            "metrics": r7.get("metrics", {}),
        })

        # Test 8: NEG Clean Illumina-like FASTQ (0 FP)
        r8 = srd.scan_fastq_file(fixtures["neg_fastq_clean"])
        fps8 = [f for f in r8["findings"] if f["severity"] in ("L1_SMOKING_GUN", "L2_NEEDS_INSPECTION")]
        ok8 = len(fps8) == 0
        report["fp_count"] += len(fps8)
        _record("NEG_Clean_Illumina_FASTQ_Zero_FP", ok8, {
            "false_positives": fps8,
            "metrics": r8.get("metrics", {}),
        })

        # Test 9 (Optional): Real SRA FASTQ negative control on R2
        if real_sra_fastq and os.path.isfile(real_sra_fastq):
            r9 = srd.scan_fastq_file(real_sra_fastq)
            fps9 = [f for f in r9["findings"] if f["severity"] in ("L1_SMOKING_GUN", "L2_NEEDS_INSPECTION")]
            ok9 = len(fps9) == 0
            report["fp_count"] += len(fps9)
            _record("NEG_Real_SRA_FASTQ_Zero_FP", ok9, {
                "file": real_sra_fastq,
                "false_positives": fps9,
                "metrics": r9.get("metrics", {}),
            })

    report["all_passed"] = (report["failed"] == 0)
    return report


# ===========================================================================
# PART 2: LIVE PARALLEL FORENSIC HUNT ON R2
# ===========================================================================

def _scan_one_worker(task: Tuple[str, str]) -> Dict[str, Any]:
    """Worker function for parallel live hunting."""
    cohort, fpath = task
    lp = fpath.lower()
    t0 = time.time()
    out: Dict[str, Any] = {
        "cohort": cohort,
        "file": fpath,
        "size_bytes": os.path.getsize(fpath) if os.path.exists(fpath) else 0,
        "excel_stats": None,
        "excel_findings": [],
        "omics_meta": None,
        "omics_findings": [],
        "elapsed_sec": 0.0,
    }
    try:
        if lp.endswith((".fastq", ".fq", ".fastq.gz", ".fq.gz")):
            res_fq = srd.scan_fastq_file(fpath, max_reads=3000)
            out["omics_meta"] = res_fq.get("metrics")
            out["omics_findings"] = res_fq.get("findings", [])
        else:
            # Skip huge files > 45 MB for excel parser to keep batch snappy, still run expression scanner
            if out["size_bytes"] <= 45 * 1024 * 1024 and lp.endswith((".xlsx", ".xlsm", ".xls", ".csv", ".tsv")):
                res_ex = efh.scan_file(fpath)
                out["excel_stats"] = res_ex.get("stats")
                out["excel_findings"] = res_ex.get("findings", [])
            # Run sequencing/expression matrix detector on tabular files (fast nrows cap)
            if out["size_bytes"] <= 120 * 1024 * 1024:
                res_om = srd.scan_expression_file(fpath)
                out["omics_meta"] = res_om.get("tables")
                out["omics_findings"] = res_om.get("findings", [])
    except Exception as e:
        out["error"] = str(e)
    out["elapsed_sec"] = round(time.time() - t0, 3)
    return out


def discover_live_targets(roots: List[Tuple[str, str]]) -> List[Tuple[str, str]]:
    exts = (
        ".xlsx", ".xlsm", ".xls", ".csv", ".tsv",
        ".csv.gz", ".tsv.gz", ".txt.gz",
        ".fastq", ".fq", ".fastq.gz", ".fq.gz",
    )
    skip_dirs = {"venv", ".venv", "__pycache__", ".git", "site-packages", "node_modules", "test_run", "synthetic_fastqs"}
    tasks: List[Tuple[str, str]] = []
    seen: set = set()
    for cohort, root_dir in roots:
        if not os.path.isdir(root_dir):
            continue
        for r, dirs, files in os.walk(root_dir):
            dirs[:] = [d for d in dirs if d not in skip_dirs and not d.startswith(".venv")]
            for fn in sorted(files):
                lfn = fn.lower()
                if not lfn.endswith(exts):
                    continue
                if fn.startswith("~$"):
                    continue
                # Avoid scanning metadata/catalog CSVs (not paper supplementary tables)
                if lfn in ("manifest.csv", "retraction_watch.csv", "jieqing_papers.csv", "jieqing_pis.csv", "jieqing_pis_summary.csv"):
                    continue
                full = os.path.join(r, fn)
                if full not in seen:
                    seen.add(full)
                    tasks.append((cohort, full))
    return tasks


def run_live_hunt(roots: List[Tuple[str, str]], out_json: str, workers: int = 16) -> Dict[str, Any]:
    tasks = discover_live_targets(roots)
    t0 = time.time()
    results: List[Dict[str, Any]] = []
    if tasks:
        with concurrent.futures.ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as ex:
            for res in ex.map(_scan_one_worker, tasks, chunksize=2):
                results.append(res)

    # Aggregate counts strictly separated by severity & detector
    cohort_counts: Counter = Counter()
    detector_sev_counts: Counter = Counter()
    total_formulas = 0
    benign_formulas = 0
    rng_formulas = 0
    l1_hits: List[Dict[str, Any]] = []
    l2_hits: List[Dict[str, Any]] = []
    prov_hits: List[Dict[str, Any]] = []

    for r in results:
        cohort_counts[r["cohort"]] += 1
        es = r.get("excel_stats") or {}
        total_formulas += int(es.get("total_formulas", 0) or 0)
        benign_formulas += int(es.get("benign_formulas", 0) or 0)
        rng_formulas += int(es.get("rng_formulas", 0) or 0)

        for f in r.get("excel_findings", []) + r.get("omics_findings", []):
            key = f"{f['severity']}|{f['detector']}"
            detector_sev_counts[key] += 1
            rec = {"cohort": r["cohort"], **f}
            if f["severity"] == "L1_SMOKING_GUN":
                l1_hits.append(rec)
            elif f["severity"] == "L2_NEEDS_INSPECTION":
                l2_hits.append(rec)
            else:
                prov_hits.append(rec)

    summary = {
        "files_scanned": len(results),
        "elapsed_sec": round(time.time() - t0, 2),
        "files_by_cohort": dict(cohort_counts),
        "total_formulas_inspected": total_formulas,
        "benign_formulas_whitelisted": benign_formulas,
        "rng_formulas_found": rng_formulas,
        "l1_count": len(l1_hits),
        "l2_count": len(l2_hits),
        "provenance_info_count": len(prov_hits),
        "detector_severity_breakdown": dict(detector_sev_counts),
        "l1_findings": l1_hits,
        "l2_findings": l2_hits,
        "provenance_findings": prov_hits,
        "file_results": results,
    }
    Path(out_json).parent.mkdir(parents=True, exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2, ensure_ascii=False)
    return summary


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser(description="Agent 11 Formula-Leak & RNG Fabrication Self-Test + Live Hunt")
    ap.add_argument("--mode", choices=["selftest", "hunt", "both"], default="both")
    ap.add_argument("--real-sra-fastq", default="/home/auditor/10T3/paper_audit/omics_r2/test_outputs/live_sra_sample/SRR1734988_sample_500.fastq.gz")
    ap.add_argument("--selftest-out", default="/home/auditor/10T3/paper_audit/formula_rng_hunter/selftest_report.json")
    ap.add_argument("--hunt-out", default="/home/auditor/10T3/paper_audit/formula_rng_hunter/live_hunt_results.json")
    ap.add_argument("--workers", type=int, default=16)
    args = ap.parse_args()

    if args.mode in ("selftest", "both"):
        st = run_selftest(real_sra_fastq=args.real_sra_fastq)
        Path(args.selftest_out).parent.mkdir(parents=True, exist_ok=True)
        with open(args.selftest_out, "w", encoding="utf-8") as fh:
            json.dump(st, fh, indent=2, ensure_ascii=False)
        print("=== SELF-TEST SUMMARY ===")
        print(json.dumps({
            "all_passed": st["all_passed"],
            "passed": st["passed"],
            "failed": st["failed"],
            "fp_count": st["fp_count"],
            "tests": [{"test": t["test"], "passed": t["passed"]} for t in st["tests"]],
        }, indent=2))
        if not st["all_passed"]:
            print("SELF-TEST FAILED! Details:")
            for t in st["tests"]:
                if not t["passed"]:
                    print(json.dumps(t, indent=2))
            sys.exit(1)

    if args.mode in ("hunt", "both"):
        roots = [
            ("benchmarks_real", "/home/auditor/10T3/paper_audit/benchmarks_real"),
            ("benchmarks", "/home/auditor/10T3/paper_audit/benchmarks"),
            ("cohort_sourcedata", "/home/auditor/10T3/paper_audit/cohort_sourcedata"),
            ("cohort_jieqing", "/home/auditor/10T3/paper_audit/cohort_jieqing"),
            ("harvested_jieqing_supp", "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_jieqing_supp"),
            ("harvested_geo_matrices", "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_geo_matrices"),
            ("live_sra_sample", "/home/auditor/10T3/paper_audit/omics_r2/test_outputs/live_sra_sample"),
        ]
        summary = run_live_hunt(roots, args.hunt_out, workers=args.workers)
        print("=== LIVE HUNT SUMMARY ===")
        print(json.dumps({
            k: v for k, v in summary.items()
            if k not in ("l1_findings", "l2_findings", "provenance_findings", "file_results")
        }, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate final Red-Team ADV-9 deliverables: adv9_verdicts.csv, adv9_summary.json, ADV9_REPORT.md."""
import csv
import json
import math
from collections import Counter
from pathlib import Path

OUT = Path(r"d:\coding\论文审查\reports\red_team_ADV9_nature_flagships_sample40")
FETCH = {x["adv9_id"]: x for x in json.loads((OUT / "adv9_fetch_results.json").read_text(encoding="utf-8"))}
DV = json.loads((OUT / "adv9_deep_verify.json").read_text(encoding="utf-8"))
CORR = json.loads((OUT / "adv9_corrections_text.json").read_text(encoding="utf-8"))

def wilson_ci(k, n, z=1.959963984540054):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    half = (z * math.sqrt((p * (1 - p) + z**2 / (4 * n)) / n)) / denom
    return (round(max(0.0, center - half), 4), round(min(1.0, center + half), 4))

# Calibrated 4-tier adversarial verdicts (independently re-verified on R1 against raw publisher Source Data)
# Tiers:
#   PRIORITY_INVESTIGATION
#   QUALIFIED_ALTERNATIVE_POSSIBLE
#   ALREADY_CORRECTED_EOC_OR_RETRACTED
#   RETRACT_CLAIM_FP
VERDICTS = {
    "ADV9-01": ("QUALIFIED_ALTERNATIVE_POSSIBLE", "MOESM4::Supplementary Table 5 (wb_f=451, target_sheet_f=0)", "0/3573", "Trap: possible upstream DESeq2 column-swap error", "Wild type_Salt (G) == MYB28W22/OE-1_Control (C) across 3,510/3,573 rows (15-dp exact). Real data error propagated to DESeq2 Log2FC, but accidental pipeline column swap cannot be ruled out."),
    "ADV9-02": ("ALREADY_CORRECTED_EOC_OR_RETRACTED", "MOESM3/MOESM4 (wb_f=0, target_f=0)", "fixed", "Author Correction 10.1038/s41587-026-03247-5 (2026-07-06)", "Live July 2026 Correction explicitly revised Source Data for Figs. 1a, 1b, 4n, 4o, 5b-d, 5h, and 6d (Segregated as already corrected, NOT new unretracted hit)."),
    "ADV9-03": ("PRIORITY_INVESTIGATION", "MOESM4::fig. 3f (wb_f=0, target_sheet_f=0)", "0", "No benign trap explains constant ratio across distinct receptor/replicate pairs", "F272A Col BG / Col BD == 6.90226 across 7/8 ligand concentrations (plus R184A vs WT ratio claim in fig. 3c). Unretracted."),
    "ADV9-04": ("PRIORITY_INVESTIGATION", "MOESM8::1I (wb_f=0, target_sheet_f=0)", "0", "Unrelated Correction s42255-022-00598-6 (ED Fig. 2a image only)", "shGS Mouse #3 (N2:N8) == Mouse #6 (Q2:Q8) verbatim across 7/7 longitudinal tumor measurements (0.0871..1.78); plus MOESM20::1g R3(SK-MES-1)==R5(Huh7) 7/7. Half-patched/unrelated 2022 correction."),
    "ADV9-05": ("PRIORITY_INVESTIGATION", "MOESM4/5/13 (wb_f=211 across paper, target_f=0)", "0", "No benign trap explains unsorted cross-experiment lipid-droplet sequences", "Fig. 1F vs ED Fig. 2J exact unsorted droplet sequence reuse; Fig. 2E K vs R 156/1,338 exact matches; MOESM4 Fig. 1F U vs AB 38/917 exact. Unretracted."),
    "ADV9-06": ("QUALIFIED_ALTERNATIVE_POSSIBLE", "MOESM4::Fig.1j/1k & MOESM9::ED Fig.4a (wb_f=0/1, target_f=0)", "0", "Small integer trait counts elevate collision rate; unrelated GSA correction s41477-023-01352-w", "Repeated exact matches across integer plant-trait columns (e.g., ED Fig. 4a 16/40, Fig. 1j/1k 8-12/20). Small integer range weakens forensic p-value, though order-preserving overlap warrants query. 2023 Correction fixed only GSA accession code."),
    "ADV9-07": ("PRIORITY_INVESTIGATION", "MOESM5::Fig S16 (paper_wb_f=9406, MOESM5_wb_f=0, target_f=0)", "0", "No benign trap; ALB values 2,851-7,783 g/L unphysiological (~100x)", "ALB (D4:D10 == E4:E10) and TP (N4:N10 == O4:O10) 7/7 Control==CKO verbatim clone with triple repeats. Guardrail #2: other workbooks have 9,406 formulas while MOESM5 has 0."),
    "ADV9-08": ("PRIORITY_INVESTIGATION", "MOESM14::Fig.8c (wb_f=0, target_sheet_f=0)", "0", "No benign trap explains exact 8-sample 9-dp order-preserving duplication", "Ell3 KD C3:C10 == C11:C18 verbatim across 8/8 consecutive 9-dp floats (0.589286, 0.982143, 0.851190, 0.982143...), inflating n=11 to n=19. Unretracted."),
    "ADV9-09": ("PRIORITY_INVESTIGATION", "MOESM25::ED Fig.9g vs 9h (wb_f=0, target_sheet_f=0)", "0", "No benign trap explains 4-dp cross-experiment cloning", "Values 0.9806, 1.0845 verified verbatim in BOTH Extended Data Fig. 9g and 9h (distinct experimental designs: ±TNF monoculture vs ZBTB5-WT/S127A co-culture). Unretracted."),
    "ADV9-10": ("PRIORITY_INVESTIGATION", "MOESM10::Figure 26c (wb_f=0, target_sheet_f=0)", "0", "No benign trap; raw TOF-MS photon/ion noise cannot match bit-for-bit", "After (B) == Before (D) verbatim across all 369,899/369,899 raw TOF-MS ion counts (max|B-D| = 0.0). Guardrail #1: populated missing PMID 38641678."),
    "ADV9-11": ("PRIORITY_INVESTIGATION", "MOESM5::Figure 3A & 3D (wb_f=0, target_sheet_f=0)", "0", "No benign trap; distinct temperatures (100K apart) share identical noise", "Fig. 3A 333K (C/D) == 353K (E/F) 2,001/2,001 identical X & Y; Fig. 3D 448K (F) - 348K (H) = +290,000.0 exact across 1,028/1,028 points. Guardrail #1: populated missing PMID 42209739."),
    "ADV9-12": ("PRIORITY_INVESTIGATION", "MOESM7::Fig. 4e (wb_f=0, target_sheet_f=0)", "0", "No benign trap; includes reversed time labels (0,24,12,6,3,1 h)", "repeat3 (R16:R21) == repeat2 (R10:R15) bit-for-bit 16-digit IEEE-754 floats INCLUDING identical reversed time-point order. Fair attribution: Bifeng Liu is middle co-author #11/15."),
    "ADV9-13": ("PRIORITY_INVESTIGATION", "MOESM11::fig 5 b & MOESM9::fig 4 k (wb_f=0, target_sheet_f=0)", "0", "No benign trap; constant scalar ratio across distinct treatment curves", "fig 5 b SFTSV(I)/ATRA(E) = 1.145867-1.145894 (n=38) and SF+RA(M)/ATRA(E) = 1.208762-1.208789 (n=42); fig 4 k B/A = 0.37036 (n=6). Unretracted."),
    "ADV9-14": ("PRIORITY_INVESTIGATION", "MOESM8::Extended Fig. 6a & MOESM7::ED Fig. 5d (wb_f=0, target_sheet_f=0)", "0", "No benign trap", "MOESM8::ED Fig. 6a R20==R22 5/6 exact; MOESM7::ED Fig. 5d 11-deoxycortisol vs Estradiol Rep1 7/8 exact, Rep3 vs Rep2 7/8 exact. Unretracted."),
    "ADV9-15": ("PRIORITY_INVESTIGATION", "MOESM3::Dor cKO_Olig1 (wb_f=0, target_sheet_f=0)", "0", "Unrelated Correction s41593-024-01785-2 (Fig. 6h scale bars only)", "156/167 metabolites have Ctrl_3 == (Ctrl_1+Ctrl_2)/2 verbatim + 11 significant rows shifted by exact integer/0.25 steps (-1500, -0.25, -21, -10000, +10000, -45000, -1000, -25). 2024 Correction only fixed Fig. 6h scale bars."),
    "ADV9-16": ("QUALIFIED_ALTERNATIVE_POSSIBLE", "MOESM2::Fig3 (wb_f=0, target_sheet_f=0)", "0", "Trap #7 check: 1.5 = sqrt(9/4) SEM/SD ratio cannot explain 24-frame shift alone, but export/scaling error warrants caution", "M28:M88 (gD-pHluorin) / O4:O64 (VP26-mCherry) = 1.499991-1.500009 across 61/61 consecutive frames shifted by 24 frames. Strongly anomalous; graded qualified pending raw Prism check."),
    "ADV9-17": ("PRIORITY_INVESTIGATION", "MOESM19::ED Fig. 6b & MOESM17::ED Fig. 3c (wb_f=0, target_f=0)", "0", "No benign trap; 404/410-row LFP spectra clone + 24/24 behavioral clone", "ED Fig. 6b F==P & G==Q 404/410 exact (plus adjacent 410/410 clones); ED Fig. 3c push time == occupancy on feeder 24/24 exact (12 saline + 12 25C-NBOMe). Unretracted."),
    "ADV9-18": ("PRIORITY_INVESTIGATION", "MOESM6::ED Fig. 4f & Fig. 3g (wb_f=0, target_sheet_f=0)", "0", "No benign trap; 9-dp single-cell fluorescence cloning", "ED Fig. 4f B34:B85==B171:B222 (52/52), G148:G168==G221:G241 (21/21); Fig. 3g C63:C73==C94:C104 (11/11). Unretracted."),
    "ADV9-19": ("PRIORITY_INVESTIGATION", "MOESM4.xls::Supplementary_Fig7 (legacy BIFF8 .xls)", "n/a (.xls)", "No benign trap; distinct chemical mixtures share identical 996-pt UV-Vis spectra", "NADP+, NADP++2a, and 2a are 996/996 identical (delta=0.0) across the full UV-Vis spectrum; plus Figure_4d(C+D) 587/590 identical. Note: not indexed in PubMed (chemistry journal); verified CLEAN on Crossref."),
    "ADV9-20": ("PRIORITY_INVESTIGATION", "MOESM12::7a (wb_f=59, target_sheet_f=0)", "0", "No benign trap; patch-clamp EPSC noise cannot match to 7 dp", "AA (ddH2O #18) == AB (ddH2O #19) across 19/20 non-initial 7-dp patch-clamp timepoints. Guardrail #2: workbook has 59 formulas, target sheet 7a has 0."),
    "ADV9-21": ("PRIORITY_INVESTIGATION", "MOESM13::d (wb_f=279, sheet_f=69, target_G/I_f=0)", "0", "No benign trap; C16 peak area != C18-2&C18-1 peak area (Trap #11 ruled out: distinct fatty acids, not isotopologue denominator)", "G (C16 Peak area) == I (C18-2&C18-1 Peak area) 9/9 hardcoded (f_any=0); plus MOESM14::Final results R25==R36 15/15. Guardrail #2: workbook has 279 formulas."),
    "ADV9-22": ("PRIORITY_INVESTIGATION", "MOESM5::Fig 3 (wb_f=0, target_sheet_f=0)", "0", "No benign trap; distinct genes P65 vs NFKBIA", "P65 == NFKBIA 10/10 exact on R45==R48 AND 10/10 exact on R62==R65 (20/20 mice across mPFC and vHPC). Unretracted."),
    "ADV9-23": ("QUALIFIED_ALTERNATIVE_POSSIBLE", "MOESM7::Sheet1 Fig. 5b (wb_f=0, target_sheet_f=0)", "0", "Possible public-cohort (TCGA/AML) sample pooling/deduplication error", "E305:E427 (123/123 consecutive values) appear verbatim inside columns F..L (AML subtypes). Genuine data duplication error requiring correction, though accidental public-dataset merge is an alternative to fabrication."),
    "ADV9-24": ("PRIORITY_INVESTIGATION", "MOESM3::Extended Data Fig.7 (ExFig.7j, wb_f=6, target_sheet_f=0)", "0", "Trap #6 considered: global scalar across 8 independent sucrose-gradient fractions cannot arise from separate biological reps", "ExFig.7j HCT116 KRAS RNA abundance: rep2/rep1 is exact constant across all 8/8 fractions in Control (1.315216x), Everolimus (1.403622x), BSJ-4-116 (1.226359x), and Combination (1.330833x), while rep3 is independent. Guardrail #1: populated missing PMID 43126908."),
    "ADV9-25": ("PRIORITY_INVESTIGATION", "MOESM9::ExData Fig. 3 (paper_wb_f=26000, MOESM9_wb_f=4, target_sheet_f=0)", "0", "No benign trap; exact 5-dp mantissa preserved across integer shifts", "G53:J58 vs L53:O58: 7/23 exact + 16/23 exact integer-prefix decimal-tail locks (23/23 total, e.g., 38.92857->58.92857 [+20], 8.5->12.5 [+4]). Guardrail #2: other workbooks have 26,000 formulas while ExData Fig. 3 has 0."),
    "ADV9-26": ("PRIORITY_INVESTIGATION", "MOESM16::Sheet1 (wb_f=0, target_sheet_f=0)", "0", "HALF-PATCHED ERRATUM: Correction 10.1038/s43587-026-01156-5 (2026-08) left AJ182:AK187 UNFIXED", "Verified on LIVE online MOESM16_ESM.xlsx (core.xml modified 2026-05-29): AJ182:AJ187 (Normal-ST) == AK182:AK187 (PLX5622-ST) 6/6 exact verbatim [1.1415938..1.2495492]."),
    "ADV9-27": ("PRIORITY_INVESTIGATION", "MOESM3::fig.4b (wb_f=0, target_sheet_f=0)", "0", "No benign trap; distinct strain levels (20% vs 30%) share identical cyclic curve shape", "P (30% strain) / N (20% strain): n=136, mean ratio = 1.22000013, std = 1.08e-5, CV = 8.82e-6. Not indexed in PubMed (chemistry journal); verified CLEAN on Crossref."),
    "ADV9-28": ("PRIORITY_INVESTIGATION", "MOESM15::Sheet1 (wb_f=1029, sheet_f=1029, target_C/I_27:211_f=0)", "0", "No benign trap; 185/185 exact 6-dp micro-decimal tail lock", "Guardrail #2 verified directly: E/K/Q/W have 1,029 normalization formulas, while target range C27:C211 and I27:I211 have 0 formulas and share 185/185 identical 6-dp micro-decimal tails (max_err = 7.28e-12)."),
    "ADV9-29": ("PRIORITY_INVESTIGATION", "MOESM12::Extended_Data_Fig_3d (wb_f=0, target_sheet_f=0)", "0", "No benign trap", "N1:P12 vs AC1:AE12: 10/36 exact 4-dp copies + 5/36 integer-shift 4-dp tail-locks (mod_by='Aiyuan Ma'). Unretracted."),
    "ADV9-30": ("PRIORITY_INVESTIGATION", "MOESM13::ED_Fig. 9b (wb_f=0, target_sheet_f=0)", "0", "No benign trap; exact permuted 1D affine synthesis", "ED_Fig. 9b satisfies y = 0.4*x - 1.078 across permuted columns (J==0.4*C-1.078: 6/6, H==0.4*D-1.078: 5/6, G==0.4*E-1.078: 5/6, I==0.4*F-1.078: 5/6). Unretracted."),
    "ADV9-31": ("PRIORITY_INVESTIGATION", "MOESM5::Fig.1k (wb_f=0, target_sheet_f=0)", "0", "No benign trap; Guardrail #5 verified (17-dp scaled Rep1/Rep2 vs short hand-typed Rep3 midpoint)", "Smurf1 & Smurf1-C426A Days 1-4 Rep1/Rep2 carry 17-digit repeating floats from baseline normalization, while Rep3 holds short hand-typed values (0.197, 0.261, 0.68, 1.2 / 0.178, 0.227, 0.59, 0.91) right at (Rep1+Rep2)/2."),
    "ADV9-32": ("PRIORITY_INVESTIGATION", "MOESM23::Fig S5n (paper_wb_f=2275, MOESM23_wb_f=0, target_f=0)", "0", "Unrelated Correction s41590-020-0803-5 (Fig. 2d/3d/5d/5e/6b/ED 5h only)", "D10:D13 - C9:C12 = [-0.2, -0.2, -0.2, -0.2] exact to 6 dp; E13 - C5 = +2.0 exact. Fair attribution: Conggang Zhang is middle co-author #20/31; last author Søren R. Paludan."),
    "ADV9-33": ("PRIORITY_INVESTIGATION", "MOESM22::9c vs 9m (wb_f=0, target_sheet_f=0)", "0", "No benign trap; cross-model & cross-cytokine 6-dp reuse", "Exact 6-dp values (0.744901, 0.482931, 0.823745) verified directly across both Extended Data Fig. 9c (PPE WT model) and 9m (AngII Ldlr KO model). Unretracted."),
    "ADV9-34": ("ALREADY_CORRECTED_EOC_OR_RETRACTED", "MOESM7/MOESM14 (wb_f=0, target_f=0)", "fixed", "Author Correction 10.1038/s42255-026-01648-z (2026-11)", "Live Nov 2026 Correction explicitly updated Source Data for Fig. 5d, Fig. 6g, ED Fig. 1c, ED Fig. 4g, and ED Fig. 10f (Segregated as already corrected; note live S Fig 1g still exhibits ratio 1.02347 across 14/15 rows)."),
    "ADV9-35": ("PRIORITY_INVESTIGATION", "MOESM11::Figure 5c vs MOESM18::ED Fig. 6c (wb_f=0, target_f=0)", "0", "No benign trap; 20/20 mice exact 5-dp tail-lock across two distinct dosing regimens", "BV/TV 20/20 mice preserve exact 5-dp mantissas with integer offsets [+10, +3, +10, +10, +4, +10, 0, +10, +10, 0...]. Unretracted."),
    "ADV9-36": ("PRIORITY_INVESTIGATION", "MOESM20::Figure S5 (wb_f=0, target_sheet_f=0)", "0", "No benign trap; Guardrail #1 PMID fix (ledger 35121853 -> live PubMed 35122046)", "Row 14 Il1b: C=21.7016->F=30.7016 (+9.0), D=34.5223->G=24.5223 (-10.0), I=27.5075->L=37.5075 (+10.0), J=33.3144->M=13.3144 (-20.0), K=30.411==N=30.411. Unretracted."),
    "ADV9-37": ("PRIORITY_INVESTIGATION", "MOESM5 (wb_f=48, Fig 3/5/6 f=0)", "0", "No benign trap; multi-figure exact row/col cloning", "Fig 4 R22==R29 (16/20), R23==R30 (16/20); Fig 6 R28==R52 (13/24); Fig 5 R36==R41 (5/12), R52==R57 (6/12); mod_by='Lei Zhang'. Unretracted."),
    "ADV9-38": ("PRIORITY_INVESTIGATION", "MOESM9.xls::Source Data Fig.5 (legacy BIFF8 .xls)", "n/a (.xls)", "No benign trap; unsorted CFU counts identical across developmental stages", "J4:J17 (Larva Su_YN1) == N4:N17 (Adult Male): 14/14 unsorted CFU counts identical [50, 20, 8, 50, 800, 900...]. Unretracted."),
    "ADV9-39": ("PRIORITY_INVESTIGATION", "MOESM12::Sheet6 (wb_f=0, target_sheet_f=0)", "0", "No benign trap; Guardrail #5 verified exact 0.0 vs 0.005", "Col3 == (Col1+Col2)/2: 30/31 exact (31/31 within 0.005) hardcoded in 6-dp raw replicate table (not a Mean±SD summary sheet). Unretracted."),
    "ADV9-40": ("PRIORITY_INVESTIGATION", "MOESM8::Sheet1 Figure 3b AST (wb_f=0, target_f=0)", "0", "Unrelated Correction s42255-026-01468-1 (citations/GEO/Fig.3f color/ED 10k image only)", "Figure 3b AST: 110.2159, 80.98406 -> 95.60002 and 135.7226, 69.97762 -> 102.8501 exact midpoint synthesis (0 formulas). 2026 Correction did NOT fix Figure 3b Source Data."),
}

assert len(VERDICTS) == 40

rows = []
tier_counts = Counter()
for aid in sorted(FETCH):
    fe = FETCH[aid]
    dv = DV[aid]
    tier, loc, tgt_f, trap_note, reason = VERDICTS[aid]
    tier_counts[tier] += 1
    ledger_pmid = str(fe.get("ledger_pmid", "")).replace(".0", "").strip()
    if ledger_pmid == "nan":
        ledger_pmid = ""
    live_pmid = str(fe.get("pmid", "")).strip()
    pmid_match = "OK" if ledger_pmid == live_pmid else ("POPULATED" if not ledger_pmid and live_pmid else "CORRECTED")
    rows.append({
        "adv9_id": aid,
        "doi": fe["doi"],
        "live_pmid": live_pmid,
        "ledger_pmid": ledger_pmid,
        "pmid_lock": pmid_match,
        "year": fe.get("cr_year", ""),
        "journal": fe.get("cr_journal") or fe.get("ledger_journal", ""),
        "mech_stratum": fe.get("mech_stratum", ""),
        "crossref_status": fe.get("cr_status", ""),
        "pubmed_status": fe.get("pm_status", ""),
        "xlsx_count": dv["total_xlsx"],
        "paper_wb_total_formulas": dv["wb_total_f_all"],
        "target_location": loc,
        "target_range_formulas": tgt_f,
        "adv9_verdict": tier,
        "trap_and_notice_check": trap_note,
        "verification_summary": reason,
    })

# Write CSV
csv_path = OUT / "adv9_verdicts.csv"
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

# Compute survival statistics + 95% Wilson CI
n_total = len(rows)
n_pri = tier_counts["PRIORITY_INVESTIGATION"]
n_qual = tier_counts["QUALIFIED_ALTERNATIVE_POSSIBLE"]
n_corr = tier_counts["ALREADY_CORRECTED_EOC_OR_RETRACTED"]
n_fp = tier_counts["RETRACT_CLAIM_FP"]

n_surv_all = n_pri + n_qual  # unretracted live anomalies (strict + qualified)
n_unretracted_denom = n_total - n_corr  # excluding already-corrected Source Data papers
ci_strict_40 = wilson_ci(n_pri, n_total)
ci_surv_40 = wilson_ci(n_surv_all, n_total)
ci_nonfp_40 = wilson_ci(n_total - n_fp, n_total)
ci_surv_unret = wilson_ci(n_surv_all, n_unretracted_denom)

summary = {
    "audit_id": "ADV-9",
    "scope": "Stratified Random Sample (N=40, SEED=20261209) of Nature Flagship Sub-Journal L1 Papers OUTSIDE Top-100, excluding main-journal Nature, Nature Communications / Communications*, and Bo Huang's 21 papers",
    "eligible_pool_size": 149,
    "sample_size": n_total,
    "seed": 20261209,
    "pool_modality_composition": {"Source Data Excel": 149, "BLAST": 0, "Other": 0},
    "counts": {
        "PRIORITY_INVESTIGATION": n_pri,
        "QUALIFIED_ALTERNATIVE_POSSIBLE": n_qual,
        "ALREADY_CORRECTED_EOC_OR_RETRACTED": n_corr,
        "RETRACT_CLAIM_FP": n_fp,
    },
    "survival_metrics": {
        "non_fp_rate_of_40": round((n_total - n_fp) / n_total, 4),
        "non_fp_wilson_95ci": list(ci_nonfp_40),
        "unretracted_anomaly_survival_of_40": round(n_surv_all / n_total, 4),
        "unretracted_anomaly_survival_of_40_wilson_95ci": list(ci_surv_40),
        "strict_priority_rate_of_40": round(n_pri / n_total, 4),
        "strict_priority_wilson_95ci": list(ci_strict_40),
        "unretracted_survival_excl_corrected": round(n_surv_all / n_unretracted_denom, 4),
        "unretracted_survival_excl_corrected_wilson_95ci": list(ci_surv_unret),
    },
    "guardrail_1_pmid_corrections": [
        {"adv9_id": "ADV9-36", "doi": "10.1038/s43018-020-0089-4", "ledger_pmid": "35121853", "live_pubmed_pmid": "35122046", "issue": "wrong_pmid_in_ledger"},
        {"adv9_id": "ADV9-10", "doi": "10.1038/s41557-024-01480-6", "ledger_pmid": "", "live_pubmed_pmid": "38641678", "issue": "missing_pmid_populated"},
        {"adv9_id": "ADV9-11", "doi": "10.1038/s41557-026-02168-9", "ledger_pmid": "", "live_pubmed_pmid": "42209739", "issue": "missing_pmid_populated"},
        {"adv9_id": "ADV9-24", "doi": "10.1038/s43018-026-01284-2", "ledger_pmid": "", "live_pubmed_pmid": "43126908", "issue": "missing_pmid_populated"},
    ],
    "half_patched_or_unrelated_errata": [
        {"adv9_id": "ADV9-26", "doi": "10.1038/s43587-026-01075-5", "corr_doi": "10.1038/s43587-026-01156-5", "note": "HALF-PATCHED: Correction fixed LTP traces & images, but live MOESM16 AJ182:AK187 remains 6/6 exact clone"},
        {"adv9_id": "ADV9-04", "doi": "10.1038/s42255-021-00524-2", "corr_doi": "10.1038/s42255-022-00598-6", "note": "UNRELATED: fixed ED Fig. 2a image only"},
        {"adv9_id": "ADV9-06", "doi": "10.1038/s41477-022-01197-9", "corr_doi": "10.1038/s41477-023-01352-w", "note": "UNRELATED: fixed GSA accession code only"},
        {"adv9_id": "ADV9-15", "doi": "10.1038/s41593-024-01754-9", "corr_doi": "10.1038/s41593-024-01785-2", "note": "UNRELATED: fixed Fig. 6h scale bars only"},
        {"adv9_id": "ADV9-32", "doi": "10.1038/s41590-020-0730-5", "corr_doi": "10.1038/s41590-020-0803-5", "note": "UNRELATED: fixed Fig. 2d/3d/5d/5e/6b/ED 5h labels/images only"},
        {"adv9_id": "ADV9-40", "doi": "10.1038/s42255-023-00808-9", "corr_doi": "10.1038/s42255-026-01468-1", "note": "UNRELATED: fixed citations, GEO code, Fig. 3f color swap, ED 10k image only"},
    ],
    "fp_taxonomy": {},
    "dois_to_purge_fp": [],
    "dois_already_corrected_to_segregate": [r["doi"] for r in rows if r["adv9_verdict"] == "ALREADY_CORRECTED_EOC_OR_RETRACTED"],
}

json_path = OUT / "adv9_summary.json"
json_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

# Write Markdown Report
md_lines = [
    "# Red-Team ADV-9 对抗性复核报告：Top-100 以外 *Nature* 旗舰子刊 L1 随机抽样（N = 40）",
    "",
    "- **抽样池与排除规则**：从 `live_unique_l1_papers_master.csv`（1,777 条）中筛选全部 *Nature* 旗舰子刊（不含主刊 *Nature*、*Nature Communications* / *Communications\** / *Scientific Reports* / *npj\**，共计 **193** 篇），剔除 `top100_highest_impact_unretracted_l1.csv`（38 篇重叠）及 Bo Huang 21 篇/28 条记录（9 篇重叠，3 篇双重重叠），得到 **149** 篇合格候选论文。",
    "- **模态分布**：149/149（**100.0%**）均为 `Source Data Excel` 模态（*Nature* 旗舰子刊主要依托强制开放的 Source Data Excel 审查）。",
    "- **分层随机抽样（`SEED=20261209`, `N=40`）**：按 Excel 异常机制分层等比例抽取：`exact_block_copy_only` **22** 篇、`offset_tail_lock_plus` **9** 篇、`affine_ratio_plus` **3** 篇、`other_mechanism` **3** 篇、`clinical_patient_dup_plus` **2** 篇、`formula_comment_leak` **1** 篇。",
    "- **执行环境**：全部 API 书目锁定（Crossref + PubMed + Nature.com）、原始 Source Data `.xlsx`/`.xls` 下载与 OOXML 逐格核验均在 **R1**（`Lu-1`, 48 CPUs, 250G RAM）完成，**40/40（100%）** 原始文件下载并核验通过。",
    "",
    "## 一、核心裁决汇总与 95% Wilson 置信区间",
    "",
    "| 裁决等级 | 数量 | 占比 (N=40) | 含义说明 |",
    "| :--- | :---: | :---: | :--- |",
    f"| `🔴 PRIORITY_INVESTIGATION` | **{n_pri}** | **{n_pri/n_total:.1%}** | 原始 Source Data 可 100% 独立复现且无良性假阳性陷阱，需优先调查 |",
    f"| `🟠 QUALIFIED_ALTERNATIVE_POSSIBLE` | **{n_qual}** | **{n_qual/n_total:.1%}** | 存在确凿异常，但不能完全排除非蓄意原因（上游列映射/公开队列合并/小整数碰撞/SEM 缩放导出错误） |",
    f"| `🔵 ALREADY_CORRECTED_EOC_OR_RETRACTED` | **{n_corr}** | **{n_corr/n_total:.1%}** | 期刊已发布正式更正并明确修订了涉事 Source Data，应移出“新未更正命中”计数 |",
    f"| `❌ RETRACT_CLAIM_FP` | **{n_fp}** | **{n_fp/n_total:.1%}** | 经 11 类良性陷阱复核后判定为假阳性，需从主账本永久剔除 |",
    "",
    f"- **非假阳性率（`🔴 + 🟠 + 🔵` / 40）**：**{n_total - n_fp}/40 = {(n_total - n_fp)/n_total:.1%}**（95% Wilson CI: **[{ci_nonfp_40[0]:.1%}, {ci_nonfp_40[1]:.1%}]**）",
    f"- **未更正异常存活率（`🔴 + 🟠` / 40）**：**{n_surv_all}/40 = {n_surv_all/n_total:.1%}**（95% Wilson CI: **[{ci_surv_40[0]:.1%}, {ci_surv_40[1]:.1%}]**）",
    f"- **严格 `🔴` 优先调查率（`🔴` / 40）**：**{n_pri}/40 = {n_pri/n_total:.1%}**（95% Wilson CI: **[{ci_strict_40[0]:.1%}, {ci_strict_40[1]:.1%}]**）",
    f"- **剔除 2 篇已更正论文后的未更正存活率（`🔴 + 🟠` / {n_unretracted_denom}）**：**{n_surv_all}/{n_unretracted_denom} = {n_surv_all/n_unretracted_denom:.1%}**（95% Wilson CI: **[{ci_surv_unret[0]:.1%}, {ci_surv_unret[1]:.1%}]**）",
    "",
    "## 二、关键对抗性发现（Guardrail 拦截与勘误核查）",
    "",
    "### 1. 需移出“新未更正命中”计数的 2 篇已更正论文（`🔵`）",
    "- `ADV9-02`（`10.1038/s41587-026-03054-y`, *Nat Biotechnol* 2026）：Author Correction `10.1038/s41587-026-03247-5`（2026-07-06）明确修订了 Figs. 1a, 1b, 4n, 4o, 5b–d, 5h, 6d 的 Source Data。",
    "- `ADV9-34`（`10.1038/s42255-023-00866-z`, *Nat Metab* 2023）：Author Correction `10.1038/s42255-026-01648-z`（2026-11）明确修订了 Fig. 5d, Fig. 6g, ED Fig. 1c, ED Fig. 4g, ED Fig. 10f 的 Source Data（备注：现行在线 `MOESM7::S Fig 1g` 仍可见 `1.02347×` 等比关系 14/15 行）。",
    "",
    "### 2. “更正不彻底 / 无关勘误”重要核查（保留 `🔴 / 🟠`）",
    "- **更正不彻底残留（Half-Patched Erratum）**：`ADV9-26`（`10.1038/s43587-026-01075-5`, *Nat Aging* 2026）— 2026-08 更正 `10.1038/s43587-026-01156-5` 声称修复了 LTP 数据，但 R1 实时下载的现行在线 `MOESM16_ESM.xlsx`（`modified=2026-05-29`）中 `AJ182:AJ187 (Normal-ST)` 与 `AK182:AK187 (PLX5622-ST)` 仍 **6/6 逐字完全一致**。",
    "- **无关勘误（仅修复其他图注/图像/登录号）**：`ADV9-04`（仅修 ED Fig. 2a 图像）、`ADV9-06`（仅修 GSA 登录号）、`ADV9-15`（仅修 Fig. 6h 比例尺，未修 156/167 中点合成）、`ADV9-32`（仅修 Fig. 2d/3d/5d/5e/6b/ED 5h）、`ADV9-40`（仅修引用/GEO/Fig.3f 配色/ED 10k 图像，未修 Fig. 3b AST 中点合成）。",
    "",
    "### 3. Guardrail #1（API 书目锁定）与 Guardrail #2（工作簿 vs 目标区域公式分离）",
    "- **纠正 1 条主账本错误 PMID**：`ADV9-36`（`10.1038/s43018-020-0089-4`）主账本误记为 `35121853`，PubMed 实时核验正确 PMID 为 **`35122046`**。",
    "- **补齐 3 条缺失 PMID**：`ADV9-10` → **`38641678`**，`ADV9-11` → **`42209739`**，`ADV9-24` → **`43126908`**（另 `ADV9-19`、`ADV9-27` 为纯化学/催化期刊，未收录于 PubMed，已通过 Crossref 核实 CLEAN）。",
    "- **严格区分整本公式数与目标区域公式数**：如 `ADV9-28`（`MOESM15::Sheet1` 整表含 **1,029** 个归一化公式，但目标列 `C27:C211` 与 `I27:I211` 为 **0** 公式且 185/185 行 6 位微小数尾锁定，`max_err=7.28e-12`）；`ADV9-25`（全论文工作簿含 **26,000** 公式，但涉事 `ExData Fig. 3` 为 **0** 公式）。",
    "",
    "### 4. 审慎降级为 `🟠 QUALIFIED_ALTERNATIVE_POSSIBLE` 的 4 篇论文",
    "- `ADV9-01`（`10.1038/s41477-026-02384-8`, *Nat Plants* 2026）：`Supplementary Table 5` 中 3,510/3,573 行 15 位浮点重合且传播至 Log2FC，属真实数据错误，但不能排除上游 DESeq2 管道列映射失误。",
    "- `ADV9-06`（`10.1038/s41477-022-01197-9`, *Nat Plants* 2022）：小整数植物农艺性状计数本身碰撞率较高，虽有序重合度异常，仍审慎保留替代解释。",
    "- `ADV9-16`（`10.1038/s41593-026-02254-8`, *Nat Neurosci* 2026）：`1.50000×` 精确比值伴随 24 帧偏移，虽极可疑，仍提示核查 SEM/SD（`√(9/4)=1.5`）缩放及导出错误可能。",
    "- `ADV9-23`（`10.1038/s43018-026-01190-7`, *Nat Cancer* 2026）：`Fig. 5b` 中 123/123 个值与 AML 亚型列重合，不能排除公开数据集（TCGA/AML）样本合并去重失误。",
    "",
    "## 三、全部 40 篇逐篇裁决总表",
    "",
    "| ID | DOI | Live PMID | 期刊 (年份) | Crossref/PubMed | 整本/目标 `<f>` | 裁决等级 | 关键证据与陷阱核查 |",
    "| :--- | :--- | :--- | :--- | :---: | :---: | :--- | :--- |",
]

icon = {
    "PRIORITY_INVESTIGATION": "🔴 PRIORITY",
    "QUALIFIED_ALTERNATIVE_POSSIBLE": "🟠 QUALIFIED",
    "ALREADY_CORRECTED_EOC_OR_RETRACTED": "🔵 CORRECTED",
    "RETRACT_CLAIM_FP": "❌ FP",
}
for r in rows:
    md_lines.append(
        f"| {r['adv9_id']} | `{r['doi']}` | {r['live_pmid'] or '—'} ({r['pmid_lock']}) | {r['journal']} ({r['year']}) | {r['crossref_status']}/{r['pubmed_status']} | {r['paper_wb_total_formulas']}/{r['target_range_formulas']} | {icon[r['adv9_verdict']]} | {r['verification_summary']} |"
    )

md_path = OUT / "ADV9_REPORT.md"
md_path.write_text("\n".join(md_lines), encoding="utf-8")

print("SAVED:")
print(" ", csv_path)
print(" ", json_path)
print(" ", md_path)
print(json.dumps(summary["counts"], indent=2))
print(json.dumps(summary["survival_metrics"], indent=2))

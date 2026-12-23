import json
from collections import Counter

BASE = r"d:\coding\论文审查\reports\independent_redteam_audit\RT14_statvec_notices60"

# ==============================================================================
# PART A: 14 Statcheck + 2 PDF-Vector (N = 16)
# ==============================================================================
stat_vec_verdicts = [
    {
        "doi": "10.3389/fmed.2025.1600481", "pmcid": "PMC12263567", "pmid": "40672825",
        "journal": "Frontiers in Medicine", "pub_year": 2025, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Bonferroni/FDR/Holm/one-sided/robust-SE/Firth/rounding ALL ruled out (cannot break OR=exp(B))",
        "key_evidence": "Table 2 multivariable logistic regression: ALL 8/8 rows violate OR=exp(B), z=B/SE, and P-value (e.g. Albumin B=0.066, SE=0.331, OR=1.57 [exp=1.068], z=5.764 [B/SE=0.20], p=0.003; Prealbumin B=3.541, OR=4.36 [exp=34.50])."
    },
    {
        "doi": "10.1016/j.heliyon.2024.e31907", "pmcid": "PMC11214466", "pmid": "38947447",
        "journal": "Heliyon", "pub_year": 2024, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "All multiple-testing/SE/Firth/rounding traps ruled out",
        "key_evidence": "Table 9 binary logistic regression: Sex B=21.070/OR=14.141 [exp=1.41e9], Mode of admission B=19.462/OR=23.18 [exp=2.83e8], Vasoactive agents B=-20.037/OR=0.751 [exp=2.0e-9], PLT inverted CI (0.995-0.987), PCT Wald=9.742 [(B/SE)^2=0.74], OR=1.371 [exp=1.070], P<0.001."
    },
    {
        "doi": "10.3389/fmed.2026.1786209", "pmcid": "PMC13216482", "pmid": "42221116",
        "journal": "Frontiers in Medicine", "pub_year": 2026, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "All multiple-testing/SE/Firth/rounding traps ruled out",
        "key_evidence": "TABLE 4 multivariate logistic regression: Comorbid diabetes B=2.281, OR=3.784 [exp=9.787]; Serum beta-CTX B=4.405, OR=5.879 [exp=81.86, 13.9x]; Glucocorticoid>=6m Wald=2.652 yet P=0.013 [exact df=1 P=0.1034, crosses alpha=0.05]. Remaining 5/8 rows exact."
    },
    {
        "doi": "10.3389/fmed.2026.1950889", "pmcid": "PMC13638423", "pmid": "42840037",
        "journal": "Frontiers in Medicine", "pub_year": 2026, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "QUALIFIED_L1_ALT_POSSIBLE",
        "raw_evidence_verified": True,
        "fp_traps_checked": "5/7 rows satisfy OR=exp(B); PLT recovery time ln(3.872)=1.354 vs B=0.136 (10x decimal shift); PLT nadir B=-0.982 vs OR=2.945 (exp(+0.982)=2.67, sign flip + offset).",
        "key_evidence": "Table 4: 5/7 rows exact; 2 significant predictors fail (PLT recovery time B=0.136 vs OR=3.872 [1.765-8.483], p=0.001; PLT nadir B=-0.982 vs OR=2.945 [1.328-6.527], p=0.008). Possible selective edit or decimal/sign transcription error."
    },
    {
        "doi": "10.3389/fonc.2024.1433872", "pmcid": "PMC11552536", "pmid": "39529837",
        "journal": "Frontiers in Oncology", "pub_year": 2024, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "All multiple-testing/SE/Firth/rounding traps ruled out",
        "key_evidence": "Table 4 multivariate logistic regression: ALL 4/4 rows wildly fail OR=exp(B) (1.816->1.163 [exp=6.15], 0.938->1.391 [exp=2.56], 1.145->1.318 [exp=3.14], 1.754->1.173 [exp=5.78]); Table 3 Eratio 19.63±11.28 vs 15.49±11.04 reports P=0.99."
    },
    {
        "doi": "10.1097/md.0000000000044281", "pmcid": "PMC12688939", "pmid": "41366988",
        "journal": "Medicine", "pub_year": 2026, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Profile-likelihood asymmetric CIs cannot place point estimate outside CI",
        "key_evidence": "Table 2 logistic regression: Caffeine Small Model 4 OR=9.63 (0.41-2.98, strictly above CI); Caffeine Large Model 4 OR=1.25 (2.21-15.52*, strictly below CI); PA Large Model 3 OR=1.67 (1.66-3.86*)."
    },
    {
        "doi": "10.3389/fonc.2024.1490348", "pmcid": "PMC11688372", "pmid": "39744008",
        "journal": "Frontiers in Oncology", "pub_year": 2024, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Multiple independent OR!=exp(B) and point-outside-CI failures",
        "key_evidence": "Table 3: Female uni OR=0.93 (0.79-0.90, strictly above CI); multi Location Left B=1.22, OR=2.72 [exp=3.387]; multi KPS>=90 B=-1.87, OR=0.11 [exp=0.154]."
    },
    {
        "doi": "10.1038/s41598-026-52487-7", "pmcid": "PMC13396362", "pmid": "42162116",
        "journal": "Scientific Reports", "pub_year": 2026, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "QUALIFIED_L1_ALT_POSSIBLE",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Table 2 footnote declares 200 bootstrap resamples (percentile CI). Checked pos- vs neg-class F1 swap: 2*PPV*Sens/(PPV+Sens)=0.856 matches AdaBoost point estimate while CI (0.406-0.519) matches minority-class F1! Also MIMIC-IV and MIMIC-III F1 point estimates are identically copy-pasted across all 5 models (0.755, 0.715, 0.709, 0.777).",
        "key_evidence": "Table 2: 17 cells outside 95% CI (eICU-Valid F1 off by +0.37 to +0.45), consistent with positive-vs-negative class label mismatch in code + verbatim copy-paste of MIMIC-IV F1 into MIMIC-III column. Downgraded from ironclad fabrication to QUALIFIED_L1_ALT_POSSIBLE."
    },
    {
        "doi": "10.3389/fendo.2025.1473228", "pmcid": "PMC11965131", "pmid": "40182634",
        "journal": "Frontiers in Endocrinology", "pub_year": 2025, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Quasi-complete separation noted in Table 4 (CVD Yes n=32: 0.00 [0.00, 0.00]), unrelated to Table 6's systematic 9/9 point-below-CI violations",
        "key_evidence": "Table 6: ALL 9/9 non-reference/non-Q2 cells (AIP, Q3, Q4 across Models 1-3) sit 0.2-4.2 OR units strictly below their own 95% CIs (e.g. AIP Model 1-3: 16.14 [20.38-26.02], 16.37 [20.56-26.15], 15.60 [19.79-25.48])."
    },
    {
        "doi": "10.1186/s12885-022-10475-w", "pmcid": "PMC9817372", "pmid": "36609254",
        "journal": "BMC Cancer", "pub_year": 2023, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Checked 1/HR inversion hypothesis: 1/0.637=1.57 does not match geometric mean sqrt(0.663*1.807)=1.095. Ruled out.",
        "key_evidence": "Table 2 Cox regression: HR outside 95% CI across multiple rows (Gender 0.536 [0.642-1.669]; Tumor size uni 0.637 [0.663-1.807] p=0.019; TNM uni 1.408 [0.574-1.397] p=0.021) + p-values contradict CIs spanning 1.0."
    },
    {
        "doi": "10.3389/fmed.2025.1709669", "pmcid": "PMC12705608", "pmid": "41409362",
        "journal": "Frontiers in Medicine", "pub_year": 2025, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "QUALIFIED_L1_ALT_POSSIBLE",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Uniform downward shift across 11/12 cells (ROX/SOFA/Combined Sens, Spec, Acc, AUC all below lower CI) could arise from mismatched evaluation cutoff or train/val cohort between point-estimate and bootstrap CI script.",
        "key_evidence": "Table 5: 11/12 predictive performance cells strictly below their own 95% CIs (e.g. ROX Sens 0.37 [0.42-0.49], Spec 0.74 [0.80-0.85], Acc 0.68 [0.72-0.74], AUC 0.62 [0.63-0.64]). Genuine severe table defect; script mismatch plausible."
    },
    {
        "doi": "10.1186/s12885-025-13452-1", "pmcid": "PMC11708065", "pmid": "39773128",
        "journal": "BMC Cancer", "pub_year": 2025, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Within-Table Closed-Form Math (M8)",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "FDR-corrected P-value column is separate; does NOT explain OR!=exp(B) or verbatim 9-digit OR copy from Pancreas row.",
        "key_evidence": "Table 4 MR Liver outcomes: MR-Egger B=38.987 vs OR=4959.511 [exp=8.55e16]; Weighted median B=12.975 vs OR=435.582 [exp=431,490]; Weighted mode OR=559101.526 verbatim duplicated from Pancreas Weighted mode row right above."
    },
    {
        "doi": "10.1002/advs.202406766", "pmcid": "PMC11714174", "pmid": "39487959",
        "journal": "Advanced Science", "pub_year": 2025, "original_modality": "Biomedical Statcheck / Recomputed Stats; Source Data Excel",
        "true_modality": "Classic Statcheck (F/t/p) + separate Source Data Excel",
        "verdict": "DEMOTE_TO_L2",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Bonferroni noted once in methods, CANNOT explain t(15)=0.0215 yielding p=0.0215 (exact two-tailed p=0.98313, one-tailed p=0.49157) OR F(2,20)=16.67 yielding p=0.0026 > F(2,20)=8.319 p=0.0023 (non-monotonic!).",
        "key_evidence": "Raw XML legends reproduce both classic statcheck errors (t15=0.0215, p=0.0215; F(2,20)=16.67, p=0.0026 vs 5.49e-5). Per project Step 5 grading schema (SKILL.md line 78), statcheck decision errors without raw fabrication belong in L2 (separate Excel claim unaffected)."
    },
    {
        "doi": "10.1186/s12974-023-02756-3", "pmcid": "PMC10007818", "pmid": "36906561",
        "journal": "J Neuroinflammation", "pub_year": 2023, "original_modality": "Biomedical Statcheck / Recomputed Stats",
        "true_modality": "Classic Statcheck (ANOVA F/p)",
        "verdict": "DEMOTE_TO_L2",
        "raw_evidence_verified": True,
        "fp_traps_checked": "All 5 significance-boundary flips verified directly in live NCBI PMC10007818 XML. Multiple-comparison/one-sided adjustments cannot turn F(1,33)=1.981 into P<0.001 (exact 0.1686) or F(1,68)=3.991 into P=0.9504 (exact 0.0497).",
        "key_evidence": "5 gross ANOVA F-vs-P boundary flips (Figs 1G, 2C, 4A/B, 7D, 7E) + Fig 7F identical F(1,20)=0.2811 reporting P=0.6018 and P=0.5929. Per project Step 5 grading schema (SKILL.md line 78), statcheck decision errors without raw-data fabrication belong in L2."
    },
    # 2 PDF-Vector papers
    {
        "doi": "10.1038/s41467-026-78361-8", "pmcid": "PMC13731645", "pmid": "42977750",
        "journal": "Nature Communications", "pub_year": 2026, "original_modality": "PDF-Vector Curve Duplication",
        "true_modality": "PDF-Vector Curve Duplication",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "VISUALLY INSPECTED (p1_page4.png, p1_crop_top.png, p1_crop_bot.png) + raw PyMuPDF vector stream verified. Fig 2d is membrane potential (20 mV, XXM2.0, blue) while Fig 2k claims 'direct Ca2+ measurements' (200% ΔF/F0, R-GECO1, red). Physically impossible cross-modality vector duplication! Note: dual CN-DE corresponding authors (Shouguang Huang [SUAT/SIAT CAS] & Rainer Hedrich [Univ. of Würzburg]).",
        "key_evidence": "BOTH Puff 1 (n=55 vertices, max resid=0.001403 pt) and Puff 2 (n=115 vertices, max resid=0.001424 pt) in Fig. 2k red (Ca2+ ΔF/F0) are exact translations of Fig. 2d blue (membrane voltage mV) by dx=-0.152 pt, dy=+358.799 pt."
    },
    {
        "doi": "10.1038/s41467-022-34253-1", "pmcid": "", "pmid": "36323669",
        "journal": "Nature Communications", "pub_year": 2022, "original_modality": "PDF-Vector Curve Duplication",
        "true_modality": "Source Data Excel (MOESM6_ESM.xlsx) — MODALITY MISLABEL in master ledger!",
        "verdict": "CONFIRMED_PRIORITY_L1",
        "raw_evidence_verified": True,
        "fp_traps_checked": "Tested FP-2 (shared control between Fig 3i and Fig 5e): shGFP/Mll4KO-shGFP overlap ALONE could be shared-control reuse, BUT raw MOESM6_ESM.xlsx reveals (a) cross-gene shRNA cloning between Mll4KO Mda5-sh2 (Fig 3i) and Mll4KO Gsdmd-sh2 (Fig 5e) (Day 16: 219.9016, 171.2216; Day 18: 392.999, 279.0187; Day 20: 611.454; Day 24: 792.6544, 941.6287), (b) cross-gene Mda5-sh1 vs Gsdmd-sh1 cell clones (252.7803, 494.9233, 6.767192), AND (c) intra-cohort Day 12 mouse cloning in Fig 3i sgVector shGFP [252.6583, 109.2004, 205.5606, 109.2004, 205.5606]!",
        "key_evidence": "VERIFIED TRUE L1, BUT master ledger mislabeled modality as 'PDF-Vector Curve Duplication' when the verified primary evidence is inside Source Data Excel (41467_2022_34253_MOESM6_ESM.xlsx, 114 total workbook formulas)."
    },
]

# ==============================================================================
# PART B: ALL 60 Noticed Papers (journal_notice_status != CLEAN)
# ==============================================================================
notices_raw = json.load(open(f"{BASE}\\notices_60_fetched.json", encoding="utf-8"))

# Manual hostile adjudication of every single one of the 60 noticed papers
# based directly on the verbatim published notice text fetched in notices_60_fetched.json
# Categories:
#   HALF_PATCHED_ERRATUM       -> Notice explicitly fixed DIFFERENT panel/typo/author/affiliation/grant; flagged anomaly UNADDRESSED
#   ALREADY_CORRECTED_OR_EOC   -> Notice explicitly fixes/replaces/flags the exact flagged panel/Source Data/EOC
#   UNFETCHED_NOTICE_PENDING   -> Notice exists in Crossref/PubMed, full body blocked/unavailable; keep segregated as noticed
manual_map = {
    # --- Confirmed ALREADY_CORRECTED_OR_EOC (notice addresses flagged panel or active EOC covers paper) ---
    "10.1038/s41467-025-68119-z": ("ALREADY_CORRECTED_OR_EOC", "Author Correction 10.1038/s41467-026-75190-7 (PMID 42399246) EXPLICITLY replaces placeholder image & Source Data for Fig. 4c — exact flagged panel! Master ledger MISSED this!"),
    "10.1172/jci196094": ("ALREADY_CORRECTED_OR_EOC", "Official Editorial Expression of Concern 10.1172/jci214632 (PMID 43037063) issued for Source Data & Figures 2G, S3A, S5A, S5G after institutional post-pub audit!"),
    "10.1172/jci177924": ("ALREADY_CORRECTED_OR_EOC", "Official Editorial Expression of Concern 10.1172/jci213314 (PMID 42878090) confirmed in PubMed/Crossref (notice body unfetched)."),
    "10.1038/s41587-026-03054-y": ("ALREADY_CORRECTED_OR_EOC", "Author Correction 10.1038/s41587-026-03247-5 (2026-07-06) explicitly corrects multiple Source Data files (Fig 1a/b, 4n, 4o, 5b-d, h, 6d)."),
    "10.1038/s41467-025-56648-6": ("ALREADY_CORRECTED_OR_EOC", "Author Correction 10.1038/s41467-026-79734-9 (2026-11-30) addresses copy-paste & Source Data errors across multiple figures/SI."),
    "10.1038/s41467-025-65355-1": ("ALREADY_CORRECTED_OR_EOC", "Author Correction 10.1038/s41467-026-78523-8 (2026-10-02) explicitly updates Ct values & Source Data for Fig. 7h — likely exact flagged Ct anomaly (quarantine pending sheet-level recheck)."),
    "10.1038/s41556-025-01646-5": ("ALREADY_CORRECTED_OR_EOC", "Correction 10.1038/s41556-026-02023-6 explicitly corrects statistical Source Data for Fig 3a, 3m, 3o and Fig 7i/8g blot."),
    "10.1038/s42255-023-00866-z": ("ALREADY_CORRECTED_OR_EOC", "Author Correction 10.1038/s42255-026-01648-z (2026-10-06) explicitly replaces Source Data for ED Fig. 1c, Fig. 5d, 6g, ED Fig. 4g."),
    "10.1038/s41590-022-01269-0": ("ALREADY_CORRECTED_OR_EOC", "Author Correction 10.1038/s41590-026-02574-8 (2026-06-10) corrects Fig 3g, 6i, ED Fig 2j, and Fig 5k Source Data."),
    "10.1038/s41467-022-33891-9": ("ALREADY_CORRECTED_OR_EOC", "Author Correction 10.1038/s41467-024-48084-9 (2024-05-01) explicitly replaces Fig. 3b/3c Source Data & Supp Fig. 14."),
    "10.1038/s41556-019-0352-z": ("ALREADY_CORRECTED_OR_EOC", "Author Correction 10.1038/s41556-026-02185-3 (2026-12-03) corrects Supp Fig. 7f & data transfer errors (note: truncated body, verify Fig 7C)."),
    "10.1038/s41419-019-1437-0": ("ALREADY_CORRECTED_OR_EOC", "Correction 10.1038/s41419-019-2096-x (2019-11-12) replaces Fig. 4d image."),
    "10.1038/ncomms2282": ("ALREADY_CORRECTED_OR_EOC", "Editorial Expression of Concern 10.1038/s41467-025-62941-1 (2025-08-15) explicitly flags Fig. 1e/1f & 5a overlap."),
    "10.1126/sciadv.adg3365": ("ALREADY_CORRECTED_OR_EOC", "Official Science Advances Erratum 10.1126/sciadv.aem7165 (PMID 42962043, per ADV-16: fixes fig. S4B contact-angle Source Data). Notice body blocked by Cloudflare."),

    # --- CRITICAL AUDIT CATCH: Previously labeled ALREADY_CORRECTED_OR_EOC, ACTUALLY UNRELATED NOTICE (HALF_PATCHED_ERRATUM!) ---
    "10.1038/s41467-024-46357-x": ("HALF_PATCHED_ERRATUM", "REVERSE ERROR! Master ledger labeled ALREADY_CORRECTED_OR_EOC, but notice 10.1038/s41467-024-49969-5 ONLY changed author Wei Lu's affiliation from '2' to '3' — never touched Source Data!"),
    "10.1038/s41419-024-07157-9": ("HALF_PATCHED_ERRATUM", "REVERSE ERROR! Master ledger labeled ALREADY_CORRECTED_OR_EOC, but notice 10.1038/s41419-025-07705-x ONLY swapped author name 'Jitkaew Siriporn' -> 'Siriporn Jitkaew' — never touched primers!"),
    "10.1038/s41392-023-01560-y": ("HALF_PATCHED_ERRATUM", "REVERSE ERROR! Master ledger labeled ALREADY_CORRECTED_OR_EOC, but notice 10.1038/s41392-023-01599-x ONLY fixed a Sirius Red image in Fig. 2b — never touched ESM Vcam1->Col1a1 primer hijack!"),
    "10.1038/s41413-021-00148-y": ("HALF_PATCHED_ERRATUM", "REVERSE ERROR! Master ledger labeled ALREADY_CORRECTED_OR_EOC, but notice 10.1038/s41413-021-00160-2 ONLY fixed Fig. 3k title typo (Nsd1f/f;Col2-Cre) — never touched Setd2->Setd3 primer hijack!"),
    "10.1038/s41467-018-07895-3": ("HALF_PATCHED_ERRATUM", "REVERSE ERROR! Master ledger labeled ALREADY_CORRECTED_OR_EOC, but notice 10.1038/s41467-021-25986-6 ONLY replaced blots in Supp Fig. 1a — never touched primers!"),
    "10.1038/s41413-018-0041-8": ("HALF_PATCHED_ERRATUM", "REVERSE ERROR! Master ledger labeled ALREADY_CORRECTED_OR_EOC, but BOTH corrections (2019 & 2025) ONLY fixed images/legends in Fig 2b/5j/6b/6c/6f/6j/S3g — never touched human GAPDH / rabbit COL10A1 primer hijack!"),

    # --- Confirmed HALF_PATCHED_ERRATUM (notice text verified verbatim, did NOT address flagged panel) ---
    "10.1038/s41467-026-70966-3": ("HALF_PATCHED_ERRATUM", "Notice s41467-026-77176-x fixed Fig 5a/5b & S4f/S4g; MISSED Fig 4b vs Fig 4c cross-species qPCR."),
    "10.1038/s41586-025-09831-0": ("HALF_PATCHED_ERRATUM", "Notice s41586-026-10700-7 fixed ED Fig 5a/5i embryo images; MISSED ED Fig 2j ITGA5==TP63."),
    "10.1038/s41388-024-03213-y": ("HALF_PATCHED_ERRATUM", "Notice s41388-025-03422-z fixed Fig 3G 5th panel label; MISSED clinical cohort patient duplication."),
    "10.1038/s41467-025-66078-z": ("HALF_PATCHED_ERRATUM", "Notice s41467-026-78177-6 fixed Supp Data 4/5 motif/labels; MISSED Fig 1e/1b 39.2x scaling."),
    "10.1038/s41467-025-65527-z": ("HALF_PATCHED_ERRATUM", "Notice s41467-026-76123-0 fixed Supp Fig 40b & 42b; MISSED Fig 6f S. aureus midpoints."),
    "10.1038/s41467-025-65333-7": ("HALF_PATCHED_ERRATUM", "Notice s41467-026-78134-3 fixed text rounding for CS-Cu yield; MISSED Source Data Excel duplication."),
    "10.1038/s41467-025-64597-3": ("HALF_PATCHED_ERRATUM", "Notice s41467-026-80006-9 fixed sample sizes in Fig 8b/9d/S2a legends; MISSED 1.1x multi-lobe scaling."),
    "10.1038/s41467-025-62077-2": ("HALF_PATCHED_ERRATUM", "Notice s41467-026-70024-y fixed Fig 3H x-axis order/color ('source data unchanged'); MISSED 361/361 bit-identical XPS shift."),
    "10.1038/s41467-025-59599-0": ("HALF_PATCHED_ERRATUM", "Notice s41467-025-66665-0 fixed Fig 5a Peroxisome->Mitochondrion label; MISSED Fig 1d fatty-acid timecourse."),
    "10.1038/s41586-024-08329-5": ("HALF_PATCHED_ERRATUM", "Notice s41586-025-08693-w fixed ED Fig 3c/7j H&E image dup; MISSED Fig 3d male/female limb copying."),
    "10.1038/s41586-024-08307-x": ("HALF_PATCHED_ERRATUM", "Notice s41586-025-08714-8 fixed author name Zhao-Yang->Chao-Yang & Fig 1d/1m/4f labels; MISSED ED Fig 2c comet assay."),
    "10.1038/s41467-025-60080-1": ("HALF_PATCHED_ERRATUM", "Notice s41467-025-64121-7 fixed Fig 3j & S5c-f patch clamp; MISSED SF1!R18 vs SF6h!R98 23/24 cyclic mouse clone."),
    "10.1038/s42003-025-09067-8": ("HALF_PATCHED_ERRATUM", "Notice s42003-026-09544-8 fixed acronym FMN in Introduction; MISSED Fig 5B/5C/7F 7-digit affine law."),
    "10.1038/s41467-024-53528-3": ("HALF_PATCHED_ERRATUM", "Notice s41467-024-55702-z fixed Fig 2H bar graph ('Source Data remained accurate'); MISSED Fig 3K & S7B patient clones."),
    "10.1038/s41467-024-48282-5": ("HALF_PATCHED_ERRATUM", "Notice s41467-024-48984-w fixed co-first author footnote; MISSED Fig 2i 16-digit float column clone."),
    "10.1038/s41587-023-01796-7": ("HALF_PATCHED_ERRATUM", "Notice s41587-023-01884-8 fixed Fig 4c image dup & SI labels; MISSED 75/78 body-weight mosaic."),
    "10.1038/s41594-024-01387-3": ("HALF_PATCHED_ERRATUM", "Notice s41594-024-01410-7 fixed author name Jingjun->Jinjun Ding; MISSED Fig 5g NMDAR current shifts."),
    "10.1038/s41590-023-01662-3": ("HALF_PATCHED_ERRATUM", "Notice s41590-023-01699-4 fixed 'LK'->'LSK' label in Fig 1c/2d; MISSED MOESM2::supp table9."),
    "10.1038/s41467-023-43548-w": ("HALF_PATCHED_ERRATUM", "Notice s41467-026-69408-x fixed Fig 5p bioluminescence photo; MISSED Fig 5n tumor volumes & keyboard walks."),
    "10.1038/s41467-023-38605-3": ("HALF_PATCHED_ERRATUM", "Notice s41467-025-61049-w fixed Fig 6d, S6d, S10b; MISSED Supp Fig 7 hardcoded midpoints."),
    "10.1038/s41467-023-36409-z": ("HALF_PATCHED_ERRATUM", "Notice s41467-023-38092-6 added omitted NSFC grant numbers; MISSED Fig 8D NOTCH1 luciferase clones."),
    "10.1038/s42255-022-00643-4": ("HALF_PATCHED_ERRATUM", "Notice s42255-022-00682-x fixed Extended Fig 2 legend; MISSED MOESM15_ESM.xlsx."),
    "10.1038/s42255-022-00616-7": ("HALF_PATCHED_ERRATUM", "Notice s42255-022-00650-5 fixed 'RRN'/'TBH' typos in Fig 1b/7a; MISSED Fig 3H/4B/5B +0.200/+0.100 shifts."),
    "10.1038/s41467-022-28566-4": ("HALF_PATCHED_ERRATUM", "Notice s41467-022-30446-w fixed truncated Supp Data 3 (65,536->122,339 rows); MISSED MOESM13::Fig 1c clone."),
    "10.1038/s41589-022-01014-6": ("HALF_PATCHED_ERRATUM", "Notice s41589-022-01129-w fixed 'EcMET6'->'MET6' label; MISSED dual-metabolite replicate dup."),
    "10.1038/s41467-021-26302-y": ("HALF_PATCHED_ERRATUM", "Notice s41467-025-61622-3 fixed Fig 4f/7h image reuse; MISSED Fig 3g RT-PCR offsets."),
    "10.1038/s41467-021-23201-0": ("HALF_PATCHED_ERRATUM", "Notice s41467-022-33408-4 fixed Supp Fig 13b lung image; MISSED 96 midpoint triplets across Fig 1-5/S3-S10."),
    "10.1038/s41586-021-03239-2": ("HALF_PATCHED_ERRATUM", "Notice s41586-021-03384-8 fixed Fig 3c label & ED Fig 5i/5j legend; MISSED Fig 4c chemotaxis reuse."),
    "10.1038/s41590-021-00996-0": ("HALF_PATCHED_ERRATUM", "Two corrections (2021 & 2024) fixed ED Fig 10c y-axis label, beta-actin primer, and ED Fig 1a; MISSED 57/57 clinical Day 0===Day 30 copy-paste."),
    "10.1038/s42255-020-0267-9": ("HALF_PATCHED_ERRATUM", "Notice s42255-020-00308-0 fixed Fig 3a key swap & ED Fig 1c beta-gal image; MISSED ED Fig 4a/4d integer shifts."),
    "10.1038/s41556-017-0022-y": ("HALF_PATCHED_ERRATUM", "Notice s41556-024-01455-2 fixed Fig 1a/1c image dup; MISSED MOESM3_ESM.xlsx."),

    # --- Notice exists but full body text unfetched/blocked/stub (cannot verify coverage without publisher page) ---
    "10.1371/journal.pbio.3003698": ("UNFETCHED_NOTICE_PENDING", "PLOS Biology Correction 10.1371/journal.pbio.3003751 (PMID 41945513); PubMed abstract only says '[This corrects the article...]' — full body not fetched."),
    "10.1038/s41586-026-10361-6": ("UNFETCHED_NOTICE_PENDING", "Flagged CORRECTION in master ledger, Crossref/PubMed returned no body text (likely very recent/embargoed/unindexed notice)."),
    "10.1002/advs.202512494": ("UNFETCHED_NOTICE_PENDING", "Flagged CORRECTION in master ledger; Wiley OA notice body not retrievable without browser/API."),
    "10.1002/advs.202502929": ("UNFETCHED_NOTICE_PENDING", "Advanced Science Correction 10.1002/advs.202520638 (PMID 41190795); Wiley notice body not fetched."),
    "10.1038/s41467-024-54191-4": ("UNFETCHED_NOTICE_PENDING", "Flagged CORRECTION in master ledger; Crossref/PubMed returned no notice body text."),
    "10.1186/s13045-024-01643-5": ("UNFETCHED_NOTICE_PENDING", "J Hematol Oncol Correction 10.1186/s13045-025-01685-3; notice body not fetched."),
    "10.1016/j.apsb.2024.03.030": ("UNFETCHED_NOTICE_PENDING", "Elsevier Erratum 10.1016/j.apsb.2025.04.016 (PMID 40654370); abstract only says '[This corrects...]'."),
    "10.1016/j.iliver.2022.10.004": ("UNFETCHED_NOTICE_PENDING", "Elsevier multi-article Corrigendum 10.1016/j.iliver.2025.100157 (PMID 41623676); abstract only says '[This corrects...]'."),
    "10.1186/1476-4598-10-10": ("UNFETCHED_NOTICE_PENDING", "Molecular Cancer Correction 10.1186/s12943-026-02709-3 (PMID 42393733); notice body not fetched."),
}

noticed_60_verdicts = []
for r in notices_raw:
    doi = r["doi"].lower()
    st_new, note = manual_map.get(doi, ("UNFETCHED_NOTICE_PENDING", "Unmapped"))
    noticed_60_verdicts.append({
        "doi": r["doi"],
        "pmid": r["pmid"],
        "journal": r["journal"],
        "pub_year": r["pub_year"],
        "old_journal_notice_status": r["current_status"],
        "old_redteam_verdict": r["current_verdict"],
        "rt14_notice_verdict": st_new,
        "audit_note": note,
        "n_notices_returned": len(r["notices"]),
        "has_full_notice_text": any(len(n.get("text", "")) > 80 for n in r["notices"]),
    })

assert len(stat_vec_verdicts) == 16
assert len(noticed_60_verdicts) == 60

sv_counts = Counter(x["verdict"] for x in stat_vec_verdicts)
n60_counts = Counter(x["rt14_notice_verdict"] for x in noticed_60_verdicts)
n60_cross = Counter((x["old_journal_notice_status"], x["rt14_notice_verdict"]) for x in noticed_60_verdicts)

out_verdicts = {
    "agent": "RT-14",
    "part_A_stat14_plus_pdfvec2": stat_vec_verdicts,
    "part_B_noticed_60": noticed_60_verdicts,
}
summary = {
    "agent": "RT-14",
    "part_A_total": 16,
    "part_A_statcheck_14_counts": dict(Counter(x["verdict"] for x in stat_vec_verdicts[:14])),
    "part_A_pdfvec_2_counts": dict(Counter(x["verdict"] for x in stat_vec_verdicts[14:])),
    "part_A_combined_counts": dict(sv_counts),
    "part_A_false_positives_retracted": 0,
    "part_A_modality_mislabels_caught": {
        "m8_labeled_as_statcheck": 12,
        "excel_labeled_as_pdfvec": "10.1038/s41467-022-34253-1",
    },
    "part_B_total": 60,
    "part_B_verdict_counts": dict(n60_counts),
    "part_B_old_vs_new_crosstab": {f"{k[0]} -> {k[1]}": v for k, v in sorted(n60_cross.items())},
    "part_B_reverse_errors_caught_already_corrected_actually_unrelated": 6,
    "part_B_missed_corrections_reclassified_to_already_corrected": [
        "10.1038/s41467-025-68119-z",
        "10.1172/jci196094",
        "10.1172/jci177924",
        "10.1038/s41467-025-65355-1",
    ],
}

with open(f"{BASE}\\verdicts.json", "w", encoding="utf-8") as f:
    json.dump(out_verdicts, f, indent=2, ensure_ascii=False)
with open(f"{BASE}\\summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

print("SUMMARY:", json.dumps(summary, indent=2, ensure_ascii=False))

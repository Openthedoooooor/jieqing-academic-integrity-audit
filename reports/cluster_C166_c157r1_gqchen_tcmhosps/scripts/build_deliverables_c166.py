#!/usr/bin/env python3
"""
Build Cluster C166 final verified deliverables in:
  d:\\coding\\论文审查\\reports\\cluster_C166_c157r1_gqchen_tcmhosps\\
"""
import csv
import html
import json
from pathlib import Path

OUT_DIR = Path(r"d:\coding\论文审查\reports\cluster_C166_c157r1_gqchen_tcmhosps")
OUT_DIR.mkdir(parents=True, exist_ok=True)

PER_HUB = [
    {
        "hub_id": "C166_A1_HNMU_GuoQiangChen",
        "arm": "Arm 1 (Ring-1 Escalation)",
        "target": "Guo-Qiang Chen (HNMU / SJTU-SM; excl. Tsinghua)",
        "year_range": "2018-2026",
        "esearch_total": 55,
        "excluded_prior": 3,
        "rejected_homonym": 5,
        "papers_scanned": 46,
        "xml_ok": 46,
        "open_xlsx_papers": 12,
        "workbooks_scanned": 50,
        "archives_unpacked": 1,
        "nested_xlsx_rescued": 2,
        "auto_candidates": 8,
        "l1_hits": 0,
        "l2_hits": 2,
        "fp_rejected": 6,
        "clean_papers": 44,
        "clean_rate_pct": round(44 / 46 * 100, 1),
        "notes": "Tsinghua homonym (145 PubMed / 38 PMC, 2018-2026) 100% excluded (tsinghua_leak=0). 0 new Excel L1s; 2 ICLAC v14 L2s (senior_near_last).",
    },
    {
        "hub_id": "C166_A2_GZMU_KekeWu",
        "arm": "Arm 1 (Ring-1 Escalation)",
        "target": "Keke Wu (GZMU)",
        "year_range": "2018-2026",
        "esearch_total": 7,
        "excluded_prior": 1,
        "rejected_homonym": 0,
        "papers_scanned": 6,
        "xml_ok": 6,
        "open_xlsx_papers": 0,
        "workbooks_scanned": 0,
        "archives_unpacked": 0,
        "nested_xlsx_rescued": 0,
        "auto_candidates": 0,
        "l1_hits": 0,
        "l2_hits": 0,
        "fp_rejected": 0,
        "clean_papers": 6,
        "clean_rate_pct": 100.0,
        "notes": "All 6 non-seed PMC papers clean on XML/ICLAC; 0 additional OA Source Data workbooks available.",
    },
    {
        "hub_id": "C166_A3_ZMU_TingHuaWang",
        "arm": "Arm 1 (Ring-1 Escalation)",
        "target": "Ting-Hua Wang (ZMU / KMU / SCU West China)",
        "year_range": "2018-2026",
        "esearch_total": 95,
        "excluded_prior": 1,
        "rejected_homonym": 2,
        "papers_scanned": 50,
        "xml_ok": 50,
        "open_xlsx_papers": 8,
        "workbooks_scanned": 12,
        "archives_unpacked": 1,
        "nested_xlsx_rescued": 2,
        "auto_candidates": 9,
        "l1_hits": 0,
        "l2_hits": 1,
        "fp_rejected": 8,
        "clean_papers": 49,
        "clean_rate_pct": round(49 / 50 * 100, 1),
        "notes": "Top-50 prioritized from 85 non-seed PMC papers. 0 new Excel L1s; 1 Excel L2 (PMC13561736 Table S9 ddCt + drag-fill gene names).",
    },
    {
        "hub_id": "C166_B1_GDPHCM",
        "arm": "Arm 2 (Ring-3 TCM Hospital)",
        "target": "Guangdong Provincial Hospital of Chinese Medicine",
        "year_range": "2021-2026",
        "esearch_total": 169,
        "excluded_prior": 3,
        "rejected_homonym": 0,
        "papers_scanned": 20,
        "xml_ok": 20,
        "open_xlsx_papers": 6,
        "workbooks_scanned": 24,
        "archives_unpacked": 1,
        "nested_xlsx_rescued": 13,
        "auto_candidates": 6,
        "l1_hits": 0,
        "l2_hits": 1,
        "fp_rejected": 5,
        "clean_papers": 19,
        "clean_rate_pct": 95.0,
        "notes": "Strict 1 paper / distinct primary-last PI (n=20). 1 closed-form clinical XML L2 (PMC13041019 Table 1 column copy-paste/swap).",
    },
    {
        "hub_id": "C166_B2_JSPHCM",
        "arm": "Arm 2 (Ring-3 TCM Hospital)",
        "target": "Jiangsu Province Hospital of Chinese Medicine",
        "year_range": "2021-2026",
        "esearch_total": 172,
        "excluded_prior": 1,
        "rejected_homonym": 0,
        "papers_scanned": 20,
        "xml_ok": 20,
        "open_xlsx_papers": 6,
        "workbooks_scanned": 16,
        "archives_unpacked": 2,
        "nested_xlsx_rescued": 0,
        "auto_candidates": 5,
        "l1_hits": 1,
        "l2_hits": 1,
        "fp_rejected": 3,
        "clean_papers": 18,
        "clean_rate_pct": 90.0,
        "notes": "Strict 1 paper / distinct primary-last PI (n=20). 1 Source Data Excel L1 (PMC12901055 Commun Biol 2026) + 1 clinical XML L2 (PMC11700163).",
    },
]

HITS = [
    {
        "hit_id": "C166-L1-01",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C166_B2_JSPHCM",
        "pmid": "41520033",
        "pmcid": "PMC12901055",
        "doi": "10.1038/s42003-026-09513-1",
        "year": "2026",
        "journal": "Communications Biology",
        "status": "UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)",
        "pi_name": "Xiqiao Zhou*",
        "institution": "Jiangsu Province Hospital of Chinese Medicine (JSPHCM)",
        "author_role": "last (Ring-3 PI)",
        "workbook": "42003_2026_9513_MOESM3_ESM.xlsx (Fig. 1A & Fig. 1C)",
        "sheet_formula_count": "109",
        "core_xml_meta": "creator=Win; lastModifiedBy=smile1381408717; created=2023-05-12T11:15:00Z; modified=2025-12-19T00:30:21Z",
        "anomaly_type": "Undisclosed Live Midpoint Imputation Formulas (6/16 Mice Week 18) + Selective Duplicate Omission in ELISA Standard Curve (3/6 Rows)",
        "exact_cells": "Fig. 1A!K6:K10,K13 (=(J+L)/2); Fig. 1C!D4,D6,D7",
        "quantitative_proof": "Fig. 1A (Body weight g): 6/16 mice (5/8 HMGCS2 KO-4..KO-8 + WT-3) replace Week-18 measurements with live midpoint formula =(J+L)/2 averaging Week 16 and Week 20 (yielding 51.25, 53.85, 53.45 g hundredths-gram parity leaks vs 0.1 g precision elsewhere), with 0 mentions of imputation/interpolation/week 18 in full-text XML. Fig. 1C (Serum insulin standard curve): 3/6 rows (R3, R5, R8) average duplicates via =(B+C)/2, whereas R4 (0.704/0.613->0.613), R6 (2.35/2.06->2.35), and R7 (3.076/3.157->3.076) silently drop one duplicate and hardcode the other.",
        "summary_zh_or_en": "JSPHCM Commun Biol 2026 (Xiqiao Zhou*, last): Fig. 1A replaces 6/16 (5/8 KO + 1 WT) Week-18 mouse body weights with undisclosed live midpoint formula =(J+L)/2 (0 XML disclosure; .25/.85/.45 g leaks); Fig. 1C silently drops 1/2 ELISA standard-curve duplicates in 3/6 rows.",
    },
    {
        "hit_id": "C166-L2-01",
        "tier": "L2",
        "modality": "ICLAC v14",
        "hub": "C166_A1_HNMU_GuoQiangChen",
        "pmid": "35668069",
        "pmcid": "PMC9170693",
        "doi": "10.1038/s41419-022-04988-2",
        "year": "2022",
        "journal": "Cell Death & Disease",
        "status": "UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)",
        "pi_name": "Guo-Qiang Chen",
        "institution": "SJTU School of Medicine (HNMU / SJTU-SM hub)",
        "author_role": "senior_near_last",
        "workbook": "N/A (JATS XML full text)",
        "sheet_formula_count": "N/A",
        "core_xml_meta": "N/A",
        "anomaly_type": "ICLAC v14 Table-1 Misidentified HCC Cell Line (SMMC-7721)",
        "exact_cells": "Results Fig. 1A-C (35 mentions of SMMC-7721)",
        "quantitative_proof": "Uses HeLa-derivative misidentified HCC line SMMC-7721 (and SMMC-7721deltaPTEN xenografts) as primary experimental model for PTENalpha/beta cleavage (35 mentions). Harmonized strictly as L2.",
        "summary_zh_or_en": "SJTU-SM Cell Death Dis 2022 (Guo-Qiang Chen, senior_near_last): ICLAC v14 HeLa-derivative misidentified HCC line SMMC-7721 used as central model (35 mentions; harmonized as L2).",
    },
    {
        "hit_id": "C166-L2-02",
        "tier": "L2",
        "modality": "ICLAC v14",
        "hub": "C166_A1_HNMU_GuoQiangChen",
        "pmid": "31069394",
        "pmcid": "PMC6602569",
        "doi": "10.1093/nar/gkz350",
        "year": "2019",
        "journal": "Nucleic Acids Research",
        "status": "UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)",
        "pi_name": "Guo-Qiang Chen",
        "institution": "SJTU School of Medicine (HNMU / SJTU-SM hub)",
        "author_role": "senior_near_last",
        "workbook": "N/A (JATS XML full text)",
        "sheet_formula_count": "N/A",
        "core_xml_meta": "N/A",
        "anomaly_type": "ICLAC v14 Table-1 Misidentified NPC Cell Line (CNE2)",
        "exact_cells": "Fig. 2D & Supplementary Fig. S3 (CNE2 validation)",
        "quantitative_proof": "Uses HeLa-derivative misidentified NPC line CNE2 (with TU-177) to validate PTPRK-L1143F proliferation effects (3 mentions). Harmonized strictly as L2.",
        "summary_zh_or_en": "SJTU-SM Nucleic Acids Res 2019 (Guo-Qiang Chen, senior_near_last): ICLAC v14 HeLa-derivative misidentified NPC line CNE2 used for PTPRK-L1143F validation (harmonized as L2).",
    },
    {
        "hit_id": "C166-L2-03",
        "tier": "L2",
        "modality": "Source Data Excel",
        "hub": "C166_A3_ZMU_TingHuaWang",
        "pmid": "42729161",
        "pmcid": "PMC13561736",
        "doi": "10.21037/tau-2026-0289",
        "year": "2026",
        "journal": "Translational Andrology and Urology",
        "status": "UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)",
        "pi_name": "Ting-Hua Wang*",
        "institution": "Zunyi Medical University (ZMU) / KMU / SCU West China",
        "author_role": "last",
        "workbook": "tau-2026-0289-1.xlsx (Table S9)",
        "sheet_formula_count": "816",
        "core_xml_meta": "creator=Joanna Chen; lastModifiedBy=cy G; created=2026-01-19T02:13:45Z; modified=2026-08-05T07:20:27Z",
        "anomaly_type": "Invalid ddCt Reference-Mean Formula (Pools Treatment+NC) + Excel Drag-Fill Gene-Name Corruption",
        "exact_cells": "Table S9!E16,E48; G4:G15,G36:G47; A42:A47",
        "quantitative_proof": "R16 (=AVERAGE(E4:E15)=12.3104325557563) and R48 (=AVERAGE(E36:E47)=15.01173235033) average both knockdown (n=6) and NC (n=6) together and hardcode that pooled mean into every ddCt cell (=E-const). Additionally, R42:R47 show an Excel drag-fill artifact incrementing valid gene EPB41L4A-DT into non-existent human genes EPB41L5A-DT, EPB41L6A-DT, EPB41L7A-DT, EPB41L8A-DT, EPB41L9A-DT.",
        "summary_zh_or_en": "ZMU/KMU/SCU Transl Androl Urol 2026 (Ting-Hua Wang*, last): Table S9 ddCt pools KD+NC in AVERAGE(E4:E15)/(E36:E47) and drag-fills EPB41L4A-DT into non-existent EPB41L5A-DT..9A-DT (graded L2).",
    },
    {
        "hit_id": "C166-L2-04",
        "tier": "L2",
        "modality": "Closed-Form Clinical XML",
        "hub": "C166_B1_GDPHCM",
        "pmid": "41742089",
        "pmcid": "PMC13041019",
        "doi": "10.1186/s12885-026-15748-2",
        "year": "2026",
        "journal": "BMC Cancer",
        "status": "UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)",
        "pi_name": "Jing Xiao*",
        "institution": "Guangdong Provincial Hospital of Chinese Medicine (GDPHCM)",
        "author_role": "last (Ring-3 PI)",
        "workbook": "N/A (JATS XML Table 1)",
        "sheet_formula_count": "N/A",
        "core_xml_meta": "N/A",
        "anomaly_type": "Table 1 Column Copy-Paste / Group-Header Scramble (All Patients == SLND; Impossible Subgroup Sums)",
        "exact_cells": "Table 1 (All patients vs SLNB N=43 vs SLND N=107)",
        "quantitative_proof": "All patients column duplicates SLND verbatim (Age 51 (44,55.5); BMI 16.72+/-2.53; Pelvic surgery No 32 (74), Yes 11 (26); Hypertension No 32 (74), Yes 11 (26); Diabetes No 41 (95), Yes 2 (5)). Meanwhile SLND (N=107) sums to 32+11=43 (32/43=74%, printed as 74%), and SLNB (N=43) has 63+31=94 != 43. Also Preoperative Pathological Stage sums to 137 (43+94) instead of 150.",
        "summary_zh_or_en": "GDPHCM BMC Cancer 2026 (Jing Xiao*, last): Table 1 duplicates SLND into All patients, copies SLNB percentages onto SLND counts, and yields SLNB 63+31=94 (header N=43) & SLND 32+11=43 (header N=107) (graded L2).",
    },
    {
        "hit_id": "C166-L2-05",
        "tier": "L2",
        "modality": "Closed-Form Clinical XML",
        "hub": "C166_B2_JSPHCM",
        "pmid": "39755909",
        "pmcid": "PMC11700163",
        "doi": "10.1038/s41598-024-84796-0",
        "year": "2025",
        "journal": "Scientific Reports",
        "status": "UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)",
        "pi_name": "Qingling Ren*",
        "institution": "Jiangsu Province Hospital of Chinese Medicine (JSPHCM)",
        "author_role": "last (Ring-3 PI)",
        "workbook": "N/A (JATS XML Table 1)",
        "sheet_formula_count": "N/A",
        "core_xml_meta": "N/A",
        "anomaly_type": "Table 1 Clinical Percentage / Denominator Mismatch (LSIL N=52 vs Printed %)",
        "exact_cells": "Table 1 (LSIL N=52: H2O2, Sialidase, Leukocyte esterase)",
        "quantitative_proof": "LSIL column header is N=52 (matching single+dual+multiple infections: 34+14+4=52 and leucorrhea 25+16+11=52), yet H2O2 positive prints 50 (89.3%) [50/52=96.15%, 50/56=89.29%], Sialidase positive prints 14 (8.7%) [14/52=26.92% vs 8.7%, -18.2 pp error adjacent to P=0.028], and Leukocyte esterase prints 10 (17.9%) [10/52=19.23%, 10/56=17.86%].",
        "summary_zh_or_en": "JSPHCM Sci Rep 2025 (Qingling Ren*, last): Table 1 LSIL (N=52) has H2O2 50/52=96.2% printed as 89.3%, Sialidase 14/52=26.9% printed as 8.7% (-18.2 pp error next to P=0.028), and Leukocyte esterase 10/52=19.2% printed as 17.9% (graded L2).",
    },
]

FP_REJECTED = [
    ("PMC11618697", "Guo-Qiang Chen", "Nat Commun 2024", "decimal_tail_lock / frac_tail", "p-value & FDR columns; 0 real tail-locked pairs"),
    ("PMC8438024", "Guo-Qiang Chen", "Nat Commun 2021", "seeded_stream_affine", "FPKM vs genomic coordinate (associated_gene_end) of adjacent genes"),
    ("PMC9120038", "Guo-Qiang Chen", "Nat Commun 2022", "seeded_stream_affine", "Cytokine array normalized pair (Control + Ptenf/f = 2.000000)"),
    ("PMC9941488", "Guo-Qiang Chen", "Nat Commun 2023", "exact_block_clone", "Same spatial transcriptomics spots deconvolved in Fig 4ab & Fig 5cd"),
    ("PMC6312026", "Guo-Qiang Chen", "Haematologica 2019", "ICLAC (ACC-2)", "Ref #1 mentions enzyme ACC2 (acetyl-CoA carboxylase 2), not cell line"),
    ("PMC11862179", "Ting-Hua Wang", "Cell Death Dis 2025", "exact_block_clone / affine", "Bio-Rad CFX Maestro SD==Corrected SD + live qPCR dCt formulas"),
    ("PMC12717210", "Ting-Hua Wang", "Nat Commun 2025", "clone / midpoint / affine", "Virtual-KO Chi2/Z, CI midpoint, replotted Fig 1e==3b, Control+DS=100%"),
    ("PMC7098127", "Ting-Hua Wang", "Chinese Medicine 2020", "exact_block_clone", "log10(20,40,60) dose axis (1.30103, 1.60206, 1.778151)"),
    ("PMC9052469", "Ting-Hua Wang", "BMC Anesthesiol 2022", "fraction_pct_mismatch", "XML parser read col 2 n=552 instead of ALL n=640 (387/640=60.5% exact)"),
    ("PMC9125846", "Ting-Hua Wang", "BMC Anesthesiol 2022", "fraction_pct_mismatch", "XML parser column offset by 1 (236/406=58.13% vs 58.27%)"),
    ("PMC6862396", "Ting-Hua Wang", "Neural Regen Res 2020", "ICLAC (L-02)", "L02 is RNA-seq sample ID (L01-L04), not hepatocyte cell line"),
    ("PMC8213468", "Ting-Hua Wang", "Neural Plasticity 2021", "ICLAC (ECV-304)", "Citation only (Li et al. Pharmacology 2008) in Discussion"),
    ("PMC11143340", "GDPHCM", "Sci Rep 2024", "fraction_pct_mismatch", "NHANES survey-weighted percentages (n=31,881)"),
    ("PMC12141621", "JSPHCM", "Sci Rep 2025", "fraction_pct_mismatch", "NHANES survey-weighted percentages"),
    ("PMC12215063", "JSPHCM", "Sci Rep 2025", "fraction_pct_mismatch", "NHANES survey-weighted percentages"),
    ("PMC12783640", "GDPHCM", "Commun Biol 2025", "clone / midpoint / frac_tail", "WCG methylation ratios (0, 0.25, 0.5, 0.75, 1.0) & omics p-value distributions"),
    ("PMC10761717", "GDPHCM", "Sci Rep 2024", "fractional_tail_null_scored", "MR summary-statistic beta/p-value distributions"),
    ("PMC11807149", "GDPHCM", "Sci Rep 2025", "fractional_tail_null_scored", "Genomic epidemiology table (existing Erratum noted)"),
    ("PMC13672350", "GDPHCM", "Nat Commun 2026", "fractional_tail_null_scored", "Supplementary Data 1 omics distribution"),
    ("PMC13494044", "JSPHCM", "Sci Rep 2026", "fractional_tail_null_scored", "Metabolomics quantitative table distribution"),
]

# 1. per_hub_stats.csv
with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(PER_HUB[0].keys()))
    w.writeheader()
    w.writerows(PER_HUB)

# 2. verified_new_hits.csv
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(HITS[0].keys()))
    w.writeheader()
    w.writerows(HITS)

# 3. cluster_C166_summary.json
summary = {
    "cluster": "C166",
    "title": "Emergency High-Title Ring-1 Escalation of C157's 3 Explosive 2026 Nat Commun L1 Hubs + Top-2 National TCM Flagship Hospitals Ring-3 Baselines",
    "compute_host": "R2 (max 6 threads, ~/audit_C166/)",
    "date": "2026-12-20",
    "exclusions_loaded": {"dois": 8249, "pmids": 2313, "pmcids": 7706, "source_verified_csvs": 182},
    "zero_overlap_assertions": {
        "doi_overlap": 0,
        "pmid_overlap": 0,
        "pmc_overlap": 0,
        "tsinghua_leak_in_A1": 0,
    },
    "homonym_disambiguation_proof_gq_chen": {
        "tsinghua_pubmed_2018_2026_excluded": 145,
        "tsinghua_pmc_2018_2026_excluded": 38,
        "hnmu_pubmed_2018_2026": 20,
        "sjtusm_pubmed_2018_2026": 81,
        "rejected_non_med_aff_in_harvest": 5,
        "tsinghua_leak_in_cohort": 0,
    },
    "totals": {
        "papers_scanned": sum(x["papers_scanned"] for x in PER_HUB),
        "xml_ok": sum(x["xml_ok"] for x in PER_HUB),
        "open_xlsx_papers": sum(x["open_xlsx_papers"] for x in PER_HUB),
        "workbooks_scanned": sum(x["workbooks_scanned"] for x in PER_HUB),
        "archives_unpacked": sum(x["archives_unpacked"] for x in PER_HUB),
        "nested_xlsx_rescued": sum(x["nested_xlsx_rescued"] for x in PER_HUB),
        "auto_candidates": sum(x["auto_candidates"] for x in PER_HUB),
        "fp_rejected": sum(x["fp_rejected"] for x in PER_HUB),
        "verified_l1": sum(1 for h in HITS if h["tier"] == "L1"),
        "verified_l2": sum(1 for h in HITS if h["tier"] == "L2"),
        "verified_total": len(HITS),
        "clean_papers": sum(x["clean_papers"] for x in PER_HUB),
    },
    "per_hub": PER_HUB,
    "verified_hits": HITS,
}
(OUT_DIR / "cluster_C166_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

# 4. cluster_C166_report.md
md = [
    "# Cluster C166 Audit Report",
    "",
    "**Scope**: Emergency High-Title Ring-1 Escalation of C157's 3 Explosive 2026 *Nature Communications* L1 Hubs (**Academician Guo-Qiang Chen** [HNMU / SJTU-SM], **Keke Wu** [GZMU], **Ting-Hua Wang** [ZMU / KMU / SCU West China]) + **Top-2 National TCM Flagship Hospitals Ring-3 Baselines** (**Guangdong Provincial Hospital of Chinese Medicine [GDPHCM]** & **Jiangsu Province Hospital of Chinese Medicine [JSPHCM]**).",
    "",
    "- **Compute**: Remote server **R2** (`max 6 threads`, `~/audit_C166/`)",
    "- **Network Hygiene**: NCBI E-utilities (`esearch`/`efetch` `db=pmc`) + direct Springer-Nature / PMC OA downloads (zero EuropePMC 503s)",
    "- **Global Exclusion Set**: `8,249 DOIs`, `2,313 PMIDs`, `7,706 PMCIDs` (from C157 + `live_unique_l1_papers_master.csv` + `audit.science findings_all_dedup.csv` + 182 `verified*.csv` files)",
    "- **Zero-Overlap Assertions**: `doi_overlap == 0`, `pmid_overlap == 0`, `pmc_overlap == 0`, **`tsinghua_leak_in_A1 == 0`**",
    "",
    "## 1. Strict Homonym Disambiguation Proof — Academician `Guo-Qiang Chen` (陈国强)",
    "",
    "| Query Cohort (2018–2026) | PubMed Count | Disposition |",
    "|---|---:|---|",
    "| `Guo-Qiang Chen` AND `Tsinghua` (all PubMed) | **145** | **100% EXCLUDED** (PHB/PHA/synthetic biology homonym) |",
    "| `Guo-Qiang Chen` AND `Tsinghua` (PMC OA) | **38** | **100% EXCLUDED** |",
    "| `Guo-Qiang Chen` AND `Hainan Medical` (PubMed) | **20** | Included (non-seed OA harvested) |",
    "| `Guo-Qiang Chen` AND `SJTU School of Medicine` (PubMed) | **81** | Included (non-seed OA harvested) |",
    "| Harvested papers rejected for non-medical affiliation | **5** | Excluded (`REJECT_NON_MED_AFF`) |",
    "| **Tsinghua leaks inside `C166_A1_HNMU_GuoQiangChen`** | **0** | **ASSERTED** |",
    "",
    "## 2. Exact Clean Denominators by Hub",
    "",
    "| Hub ID | Arm | Scanned | XML OK | Open-XLSX Papers | WBs Scanned (Zip Rescued) | Auto Cands | Verified L1 | Verified L2 | FP Rejected | Clean (%) |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for p in PER_HUB:
    md.append(
        f"| `{p['hub_id']}` | {p['arm']} | {p['papers_scanned']} | {p['xml_ok']} | "
        f"{p['open_xlsx_papers']} | {p['workbooks_scanned']} ({p['nested_xlsx_rescued']}) | "
        f"{p['auto_candidates']} | **{p['l1_hits']}** | **{p['l2_hits']}** | {p['fp_rejected']} | "
        f"**{p['clean_papers']}/{p['papers_scanned']} ({p['clean_rate_pct']}%)** |"
    )

t = summary["totals"]
md.extend([
    f"| **TOTAL** | **All 5 Hubs** | **{t['papers_scanned']}** | **{t['xml_ok']}** | **{t['open_xlsx_papers']}** | **{t['workbooks_scanned']} ({t['nested_xlsx_rescued']})** | **{t['auto_candidates']}** | **{t['verified_l1']}** | **{t['verified_l2']}** | **{t['fp_rejected']}** | **{t['clean_papers']}/{t['papers_scanned']} ({round(t['clean_papers']/t['papers_scanned']*100,1)}%)** |",
    "",
    "## 3. Verified New Hits (100% Raw-Artifact Proven, 0% FP)",
    "",
    "| Hit ID | Tier | Hub | PMCID / PMID | Journal (Year) | PI (Role) | Modality | Summary |",
    "|---|---|---|---|---|---|---|---|",
])
for h in HITS:
    md.append(
        f"| `{h['hit_id']}` | **{h['tier']}** | `{h['hub']}` | {h['pmcid']} / {h['pmid']} | "
        f"*{h['journal']}* ({h['year']}) | {h['pi_name']} ({h['author_role']}) | {h['modality']} | {h['summary_zh_or_en']} |"
    )

md.extend([
    "",
    "### Detailed Smoking-Gun Evidence",
    "",
    "1. **`C166-L1-01` — `JSPHCM` (`PMC12901055`, *Communications Biology* 2026, `Xiqiao Zhou*` [last, Ring-3 PI])**:",
    "   - **Workbook**: `42003_2026_9513_MOESM3_ESM.xlsx` (`<f>=109`, `creator=Win; lastModifiedBy=smile1381408717`).",
    "   - **`Fig. 1A` (`Body weight (g)`, Week 18)**: `6/16` mice (`5/8` `HMGCS2 KO-4..KO-8` + `WT-3`) replace Week-18 measurements with the **live midpoint formula `=(J+L)/2`** (exact arithmetic average of Week 16 and Week 20), creating impossible hundredths-gram decimals (`51.25`, `53.85`, `53.45` g vs `0.1 g` precision elsewhere). Full-text XML has **0 mentions** of imputation, interpolation, or Week-18 missing weights.",
    "   - **`Fig. 1C` (`Serum insulin levels`, Standard Curve)**: 3/6 rows (`R3, R5, R8`) average duplicates via `=(B+C)/2`, while `R4` (`0.704/0.613 → 0.613`), `R6` (`2.35/2.06 → 2.35`), and `R7` (`3.076/3.157 → 3.076`) silently drop one duplicate reading.",
    "   - *Fair Disclosure*: Matches detected between `Fig. 2I`/`6D`, `Fig. 2J`/`6C`, and `Fig. 2K` reflect legitimate shared ELISA standard curves and derived `Aβ40` columns and are **excluded** from the violation count.",
    "",
    "2. **`C166-L2-01` — `Guo-Qiang Chen` (`PMC9170693`, *Cell Death & Disease* 2022, `senior_near_last`)**: ICLAC v14 Table-1 misidentified HCC line **`SMMC-7721`** (HeLa derivative; 35 mentions, primary xenograft & endogenous model). Harmonized strictly as `L2`.",
    "3. **`C166-L2-02` — `Guo-Qiang Chen` (`PMC6602569`, *Nucleic Acids Research* 2019, `senior_near_last`)**: ICLAC v14 Table-1 misidentified NPC line **`CNE2`** (HeLa derivative; Fig. 2D / Supp Fig. S3 proliferation validation). Harmonized strictly as `L2`.",
    "4. **`C166-L2-03` — `Ting-Hua Wang*` (`PMC13561736`, *Transl Androl Urol* 2026, `last`)**: `tau-2026-0289-1.xlsx :: Table S9` (`<f>=816`) pools knockdown + `NC` control together in `=AVERAGE(E4:E15)` (`12.3104325557563`) and `=AVERAGE(E36:E47)` (`15.01173235033`) for `ΔΔCt` normalization, **AND** Excel drag-fills `EPB41L4A-DT` into non-existent human genes `EPB41L5A-DT`–`EPB41L9A-DT` (`R42:R47`).",
    "5. **`C166-L2-04` — `GDPHCM` (`PMC13041019`, *BMC Cancer* 2026, `Jing Xiao*` [last, Ring-3 PI])**: `Table 1` duplicates `SLND (N=107)` verbatim into `All patients`, copies `SLNB` percentages onto `SLND` counts (`32/43=74%`), and shows impossible subgroup totals (`SLNB`: `63+31=94 ≠ 43`; `SLND`: `32+11=43 ≠ 107`).",
    "6. **`C166-L2-05` — `JSPHCM` (`PMC11700163`, *Scientific Reports* 2025, `Qingling Ren*` [last, Ring-3 PI])**: `Table 1` `LSIL (N=52)` reports `H2O2 50 (89.3%)` (`50/52=96.15%`, actually `50/56`), **`Sialidase 14 (8.7%)`** (`14/52=26.92%`, **−18.2 pp error** adjacent to `P=0.028`), and `Leukocyte esterase 10 (17.9%)` (`10/52=19.23%`, actually `10/56`).",
    "",
    "## 4. Rejected False Positives (Zero-FP Raw-Evidence Gate: 22/28 Rejected)",
    "",
    "Selected major rejections:",
    "",
    "| PMCID | Hub | Journal | Automated Trigger | Reason Rejected (Raw Evidence) |",
    "|---|---|---|---|---|",
])
for pmc, hub, j, trig, rsn in FP_REJECTED:
    md.append(f"| `{pmc}` | {hub} | *{j}* | `{trig}` | {rsn} |")

md.extend([
    "",
    "> **Key Takeaway**: Across C157's 3 explosive 2026 *Nat Commun* L1 hubs, **Ring-1 escalation found 0 additional unretracted L1 Source Data fabrications** in the scanned non-seed 2018–2026 OA portfolios (`Guo-Qiang Chen`: 0 L1, 2 ICLAC L2; `Keke Wu`: 0 L1/L2; `Ting-Hua Wang`: 0 L1, 1 Excel L2). Meanwhile, the **Top-2 National TCM Flagship Hospital Ring-3 baselines** yielded **`1 L1` (`JSPHCM` `PMC12901055`, *Commun Biol* 2026) + `2 L2` clinical Table-1 errors (`GDPHCM` `PMC13041019`, `JSPHCM` `PMC11700163`)** — `19/20 = 95.0%` clean at GDPHCM and `18/20 = 90.0%` clean at JSPHCM.",
])

(OUT_DIR / "cluster_C166_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

# 5. Standalone zero-CDN HTML report
def tr_hub(p):
    return (
        f"<tr><td><code>{html.escape(p['hub_id'])}</code></td>"
        f"<td>{html.escape(p['arm'])}</td>"
        f"<td class='num'>{p['papers_scanned']}</td>"
        f"<td class='num'>{p['open_xlsx_papers']}</td>"
        f"<td class='num'>{p['workbooks_scanned']} ({p['nested_xlsx_rescued']})</td>"
        f"<td class='num'>{p['auto_candidates']}</td>"
        f"<td class='num l1'>{p['l1_hits']}</td>"
        f"<td class='num l2'>{p['l2_hits']}</td>"
        f"<td class='num'>{p['fp_rejected']}</td>"
        f"<td class='num'><b>{p['clean_papers']}/{p['papers_scanned']} ({p['clean_rate_pct']}%)</b></td></tr>"
    )

def tr_hit(h):
    cls = "badge-l1" if h["tier"] == "L1" else "badge-l2"
    return (
        f"<tr><td><code>{html.escape(h['hit_id'])}</code></td>"
        f"<td><span class='{cls}'>{html.escape(h['tier'])}</span></td>"
        f"<td><code>{html.escape(h['hub'])}</code></td>"
        f"<td>{html.escape(h['pmcid'])}<br><small>PMID {html.escape(h['pmid'])}</small></td>"
        f"<td><i>{html.escape(h['journal'])}</i> ({html.escape(h['year'])})</td>"
        f"<td>{html.escape(h['pi_name'])}<br><small>{html.escape(h['author_role'])}</small></td>"
        f"<td>{html.escape(h['modality'])}</td>"
        f"<td>{html.escape(h['summary_zh_or_en'])}</td></tr>"
    )

def tr_fp(fp):
    return (
        f"<tr><td><code>{html.escape(fp[0])}</code></td>"
        f"<td>{html.escape(fp[1])}</td>"
        f"<td><i>{html.escape(fp[2])}</i></td>"
        f"<td><code>{html.escape(fp[3])}</code></td>"
        f"<td>{html.escape(fp[4])}</td></tr>"
    )

html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cluster C166 Forensic Audit Report</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 28px; color: #1f2937; background: #f9fafb; line-height: 1.5; }}
  .container {{ max-width: 1220px; margin: 0 auto; background: #fff; padding: 28px 32px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.06); }}
  h1 {{ margin-top: 0; color: #111827; font-size: 24px; border-bottom: 2px solid #e5e7eb; padding-bottom: 10px; }}
  h2 {{ color: #1e3a8a; font-size: 18px; margin-top: 26px; }}
  .kpis {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 12px; margin: 18px 0; }}
  .kpi {{ background: #f3f4f6; border-radius: 8px; padding: 12px 14px; border-left: 4px solid #2563eb; }}
  .kpi.red {{ border-left-color: #dc2626; }}
  .kpi.amber {{ border-left-color: #d97706; }}
  .kpi .val {{ font-size: 24px; font-weight: 700; color: #111827; }}
  .kpi .lbl {{ font-size: 12px; color: #4b5563; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13px; }}
  th, td {{ border: 1px solid #e5e7eb; padding: 8px 10px; text-align: left; vertical-align: top; }}
  th {{ background: #f3f4f6; font-weight: 600; color: #374151; }}
  td.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
  td.l1 {{ color: #b91c1c; font-weight: 700; }}
  td.l2 {{ color: #b45309; font-weight: 700; }}
  .badge-l1 {{ background: #fee2e2; color: #991b1b; padding: 2px 7px; border-radius: 4px; font-weight: 700; font-size: 12px; }}
  .badge-l2 {{ background: #fef3c7; color: #92400e; padding: 2px 7px; border-radius: 4px; font-weight: 700; font-size: 12px; }}
  .note {{ background: #eff6ff; border-left: 4px solid #2563eb; padding: 12px 14px; border-radius: 6px; margin-top: 16px; font-size: 13px; }}
  code {{ background: #f3f4f6; padding: 1px 4px; border-radius: 3px; font-size: 12px; }}
</style>
</head>
<body>
<div class="container">
  <h1>Cluster C166 Forensic Audit Report</h1>
  <p><b>Targets</b>: Arm 1 Ring-1 Escalation of C157's 3 2026 <i>Nat Commun</i> L1 Hubs (<b>Guo-Qiang Chen</b> [HNMU / SJTU-SM; Tsinghua strictly excluded], <b>Keke Wu</b> [GZMU], <b>Ting-Hua Wang</b> [ZMU / KMU / SCU West China]) + Arm 2 Top-2 National TCM Flagship Hospitals Ring-3 Baselines (<b>GDPHCM</b> &amp; <b>JSPHCM</b>).</p>
  <p><small>Compute: R2 (max 6 threads) | Date: 2026-12-20 | Global exclusions: 8,249 DOIs / 2,313 PMIDs / 7,706 PMCIDs | <code>doi_overlap=0</code>, <code>pmid_overlap=0</code>, <code>pmc_overlap=0</code>, <code>tsinghua_leak_in_A1=0</code>.</small></p>

  <div class="kpis">
    <div class="kpi"><div class="val">{t['papers_scanned']}</div><div class="lbl">Unique Papers Scanned (100% XML OK)</div></div>
    <div class="kpi"><div class="val">{t['workbooks_scanned']}</div><div class="lbl">Workbooks Scanned ({t['nested_xlsx_rescued']} zip-rescued)</div></div>
    <div class="kpi red"><div class="val">{t['verified_l1']}</div><div class="lbl">Verified L1 Hits (Unretracted)</div></div>
    <div class="kpi amber"><div class="val">{t['verified_l2']}</div><div class="lbl">Verified L2 Hits (Harmonized)</div></div>
    <div class="kpi"><div class="val">{t['fp_rejected']}/{t['auto_candidates']}</div><div class="lbl">Auto Alerts Rejected (0% FP Gate)</div></div>
  </div>

  <h2>1. Strict Homonym Disambiguation — Academician Guo-Qiang Chen</h2>
  <table>
    <tr><th>PubMed Query (2018–2026)</th><th>Count</th><th>Disposition</th></tr>
    <tr><td>Guo-Qiang Chen AND Tsinghua (all PubMed / PMC OA)</td><td class="num"><b>145 / 38</b></td><td>100% EXCLUDED (PHB/PHA polymer homonym)</td></tr>
    <tr><td>Guo-Qiang Chen AND Hainan Medical / SJTU School of Medicine</td><td class="num"><b>20 / 81</b></td><td>Included (non-seed OA harvested)</td></tr>
    <tr><td>Non-medical affiliation rejections in harvest</td><td class="num">5</td><td>Excluded (<code>REJECT_NON_MED_AFF</code>)</td></tr>
    <tr><td>Tsinghua leaks inside <code>C166_A1_HNMU_GuoQiangChen</code></td><td class="num"><b>0</b></td><td>Programmatically asserted</td></tr>
  </table>

  <h2>2. Exact Clean Denominators by Hub</h2>
  <table>
    <tr><th>Hub ID</th><th>Arm</th><th>Scanned</th><th>Open-XLSX</th><th>WBs (Zip)</th><th>Auto Cands</th><th>L1</th><th>L2</th><th>FP Rej</th><th>Clean (%)</th></tr>
    {''.join(tr_hub(p) for p in PER_HUB)}
  </table>

  <h2>3. Verified New Hits (6 Unique Unretracted Papers)</h2>
  <table>
    <tr><th>Hit ID</th><th>Tier</th><th>Hub</th><th>PMCID / PMID</th><th>Journal (Year)</th><th>PI (Role)</th><th>Modality</th><th>Verified Summary</th></tr>
    {''.join(tr_hit(h) for h in HITS)}
  </table>

  <h2>4. Selected False Positives Rejected at Raw-Evidence Gate</h2>
  <table>
    <tr><th>PMCID</th><th>Hub</th><th>Journal</th><th>Trigger</th><th>Raw-Evidence Rejection Reason</th></tr>
    {''.join(tr_fp(fp) for fp in FP_REJECTED)}
  </table>

  <div class="note">
    <b>Executive Takeaway</b>: Ring-1 escalation across all three C157 2026 <i>Nat Commun</i> L1 hubs uncovered <b>0 additional unretracted L1 Source Data fabrications</b> (Guo-Qiang Chen: 0 L1, 2 ICLAC v14 L2; Keke Wu: 0 L1/L2; Ting-Hua Wang: 0 L1, 1 Excel L2). Ring-3 baselines of the Top-2 National TCM Flagship Hospitals yielded <b>1 L1</b> (JSPHCM <code>PMC12901055</code>, <i>Commun Biol</i> 2026: undisclosed live midpoint formula imputation across 6/16 mice Week 18 + 3/6 dropped insulin standard-curve duplicates) and <b>2 L2</b> clinical Table-1 errors (GDPHCM <code>PMC13041019</code>, JSPHCM <code>PMC11700163</code>).
  </div>
</div>
</body>
</html>
"""
(OUT_DIR / "cluster_C166_report.html").write_text(html_doc, encoding="utf-8")
print("ALL 5 DELIVERABLES WRITTEN TO:", OUT_DIR)
for fn in ["cluster_C166_report.md", "cluster_C166_report.html", "verified_new_hits.csv", "per_hub_stats.csv", "cluster_C166_summary.json"]:
    p = OUT_DIR / fn
    print(f"  {fn}: {p.stat().st_size:,} bytes")

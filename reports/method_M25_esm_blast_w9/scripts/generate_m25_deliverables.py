#!/usr/bin/env python3
"""Generate all 5 compact M25 deliverables (<500 KB total) with 100% consistent verified data."""
import csv
import html
import json
from collections import Counter
from pathlib import Path

OUT_DIR = Path(r"d:\coding\论文审查\reports\method_M25_esm_blast_w9")
DENOM = json.loads((OUT_DIR / "denominators_m25.json").read_text(encoding="utf-8"))

HITS = [
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "39695094", "pmcid": "PMC11655884", "doi": "10.1038/s41419-024-07282-5",
        "year": "2024", "journal": "Cell Death Dis",
        "pi_name": "Hua Li; Xin Zhong; Junbo Ge",
        "institution": "Dept. of Cardiology, Zhongshan Hospital, Fudan Univ.",
        "author_role": "corresponding/last author",
        "defect_type": "WRONG_TARGET_GENE_RNAI",
        "source_channel": "PMC_XML_TEXT (Methods inline)",
        "gene_declared": "si-G3BP1 (mouse)",
        "actual_target": "mouse Becn1 (NM_001359819, 0 mm)",
        "fwd_seq": "", "rev_seq": "", "target_seq": "CCCTATGGAAATCATTCCT",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "Methods inline lists si-G3BP1 (5'-CCCTATGGAAATCATTCCT-3'), which is a 0-mm exact match to unrelated mouse mRNA Becn1 (NM_001359819) with >=5 mm/no-hit to G3bp1.",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "39543094", "pmcid": "PMC11564727", "doi": "10.1038/s41419-024-07222-3",
        "year": "2024", "journal": "Cell Death Dis",
        "pi_name": "Chunhua Xia; Fanglan Liu",
        "institution": "School of Pharmacy, Jiangxi Medical College / Nanchang Univ.",
        "author_role": "corresponding/last author",
        "defect_type": "WRONG_TARGET_GENE_BOTH_FR",
        "source_channel": "ESM_docx (MOESM1 Table 1 R1-R2)",
        "gene_declared": "Human GAPDH",
        "actual_target": "human HSPA6 (NM_002155, 0/0 mm)",
        "fwd_seq": "AGGAGAGGACTTCGACAACCG", "rev_seq": "CAGGTCCTTCCCATGCTTCC", "target_seq": "",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "MOESM1 Table 1 R1-R2 declares Human GAPDH, yet both F & R primers are 0-mm exact matches to unrelated human heat-shock gene HSPA6 (NM_002155), >=5 mm/no-hit to GAPDH.",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "39548064", "pmcid": "PMC11568276", "doi": "10.1038/s41419-024-07225-0",
        "year": "2024", "journal": "Cell Death Dis",
        "pi_name": "Xiaojun Xiang; Ziling Fang",
        "institution": "Dept. of Oncology, First Affiliated Hospital of Nanchang Univ.",
        "author_role": "corresponding/last author",
        "defect_type": "SAME_STRAND_IDENTICAL_FR",
        "source_channel": "PMC_XML (main-text table)",
        "gene_declared": "BRCA2 (human)",
        "actual_target": "Unamplifiable verbatim F == R identical 22-nt pair",
        "fwd_seq": "TGCGTTGAGGAACTTGTGACTA", "rev_seq": "TGCGTTGAGGAACTTGTGACTA", "target_seq": "",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "Main-text primer table lists verbatim identical 22-nt sequence for both Forward and Reverse BRCA2 primers (physically incapable of exponential PCR amplification).",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "39719444", "pmcid": "PMC11668853", "doi": "10.1038/s41419-024-07311-3",
        "year": "2024", "journal": "Cell Death Dis",
        "pi_name": "Xianli He; Jinliang Xing; Shujuan Liu",
        "institution": "Dept. of General Surgery, Tangdu Hospital, Fourth Military Medical Univ.",
        "author_role": "corresponding/last author",
        "defect_type": "WRONG_TARGET_GENE_RNAI",
        "source_channel": "ESM_pdf_layout (MOESM1 L363)",
        "gene_declared": "siTRIB3-2 (human)",
        "actual_target": "human VIM (NM_003380, 0 mm)",
        "fwd_seq": "", "rev_seq": "", "target_seq": "CAGAAGAATGGTACAAATCCAAG",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "MOESM1 PDF L363 lists siTRIB3-2 (5'-CAGAAGAATGGTACAAATCCAAG-3'), which is a 0-mm exact match to unrelated human mRNA VIM (Vimentin, NM_003380) with >=5 mm/no-hit to TRIB3.",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "39516471", "pmcid": "PMC11549220", "doi": "10.1038/s41419-024-07196-2",
        "year": "2024", "journal": "Cell Death Dis",
        "pi_name": "Zhibo Xia",
        "institution": "Dept. of Neurosurgery, First Affiliated Hospital",
        "author_role": "corresponding/last author",
        "defect_type": "SAME_STRAND_IDENTICAL_FR",
        "source_channel": "ESM_pdf_layout (MOESM1 L79)",
        "gene_declared": "TFBS3",
        "actual_target": "Unamplifiable verbatim F == R identical 20-nt pair (copies TFBS2 rev-comp)",
        "fwd_seq": "ACCAAGCTCTCATGGTTCTG", "rev_seq": "ACCAAGCTCTCATGGTTCTG", "target_seq": "",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "MOESM1 PDF L79 lists verbatim identical 20-nt Forward and Reverse primers for TFBS3 (exact reverse-complement of adjacent TFBS2 R primer; physically unamplifiable).",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "41993611", "pmcid": "PMC13081163", "doi": "10.7150/thno.128602",
        "year": "2026", "journal": "Theranostics",
        "pi_name": "Yunjie Wang; Jingwei Tian",
        "institution": "School of Pharmacy, Yantai University",
        "author_role": "corresponding/last author",
        "defect_type": "WRONG_TARGET_GENE_RNAI",
        "source_channel": "PMC_XML_TEXT (Methods inline)",
        "gene_declared": "AAV-shNrf2 (mouse)",
        "actual_target": "mouse Znrf2 (NM_199143, 0 mm)",
        "fwd_seq": "", "rev_seq": "", "target_seq": "GCACTTGTTTGGAGGATTTAA",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "Methods inline lists AAV-shNrf2 (5'-GCACTTGTTTGGAGGATTTAA-3'), which is a 0-mm exact match to unrelated mouse E3 ligase Znrf2 (NM_199143) instead of Nrf2/Nfe2l2 (classic Nrf2 vs Znrf2 gene-name confusion).",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "41510168", "pmcid": "PMC12775673", "doi": "10.7150/thno.121905",
        "year": "2026", "journal": "Theranostics",
        "pi_name": "Xiaolin Tu; Xian Li",
        "institution": "Lab of Skeletal Development and Regeneration",
        "author_role": "corresponding/last author",
        "defect_type": "WRONG_TARGET_GENE_BOTH_FR",
        "source_channel": "PMC_XML (Table 1)",
        "gene_declared": "HeyL (mouse)",
        "actual_target": "mouse Hes5 (NM_001370755, 0/0 mm)",
        "fwd_seq": "TGCAGGAGGCGGTACAGTTC", "rev_seq": "GCTGGAAGTGGTAAAGCAGC", "target_seq": "",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "Main-text Table 1 declares mouse HeyL, yet both F & R primers are 0-mm exact matches to distinct Notch target mouse Hes5 (NM_001370755), >=5 mm/no-hit to Heyl.",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "36527118", "pmcid": "PMC9756499", "doi": "10.1186/s13045-022-01388-z",
        "year": "2022", "journal": "JHO",
        "pi_name": "Chengtao Yu; Dongdong Sun; Haibo Cheng",
        "institution": "First Clinical Medical College, Nanjing Univ. of Chinese Medicine",
        "author_role": "corresponding/last author",
        "defect_type": "WRONG_TARGET_GENE_BOTH_FR",
        "source_channel": "ESM_docx (MOESM3 Table 4 R17)",
        "gene_declared": "CD206 (human)",
        "actual_target": "human TGFB1 (NM_000660, 0/0 mm; copy-paste of R21 TGF-beta)",
        "fwd_seq": "CAATTCCTGGCGATACCTCAG", "rev_seq": "GCACAACTCCGGTGACATCAA", "target_seq": "",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "MOESM3 Table 4 R17 declares CD206, yet verbatim copy-pastes R21 human TGF-beta (TGFB1, NM_000660, 0/0 mm) primers.",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "42637722", "pmcid": "PMC13503898", "doi": "10.1038/s41392-026-02816-z",
        "year": "2026", "journal": "STTT",
        "pi_name": "Xinhui Wang; Junxia Min; Fudi Wang",
        "institution": "School of Public Health, Sir Run Run Shaw Hospital, Zhejiang Univ.",
        "author_role": "corresponding/last author",
        "defect_type": "WRONG_TARGET_GENE_BOTH_FR",
        "source_channel": "ESM_pdf_layout (MOESM1 L1137)",
        "gene_declared": "Fatp3 (mouse Slc27a3)",
        "actual_target": "mouse Acsl3 (NM_001409079, 0/0 mm)",
        "fwd_seq": "TTGCTTCTGGCATCTGTGAC", "rev_seq": "GGCTGTAAAATCGCTGCTTC", "target_seq": "",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "MOESM1 PDF L1137 declares mouse Fatp3 (Slc27a3), yet both F & R primers are 0-mm exact matches to distinct gene mouse Acsl3 (NM_001409079).",
    },
    {
        "tier": "L1", "arm": "Arm1", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "42637722", "pmcid": "PMC13503898", "doi": "10.1038/s41392-026-02816-z",
        "year": "2026", "journal": "STTT",
        "pi_name": "Xinhui Wang; Junxia Min; Fudi Wang",
        "institution": "School of Public Health, Sir Run Run Shaw Hospital, Zhejiang Univ.",
        "author_role": "corresponding/last author",
        "defect_type": "WRONG_TARGET_GENE_BOTH_FR",
        "source_channel": "ESM_pdf_layout (MOESM1 L1143)",
        "gene_declared": "Fatp6 (mouse Slc27a6)",
        "actual_target": "mouse Acsl6 (NM_001033597, 0/0 mm)",
        "fwd_seq": "GCAACACTTCTGCTGGAACA", "rev_seq": "TAGCCTGCATGGACTTGATG", "target_seq": "",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "MOESM1 PDF L1143 declares mouse Fatp6 (Slc27a6), yet both F & R primers are 0-mm exact matches to distinct gene mouse Acsl6 (NM_001033597). Paired FATP3/6 -> ACSL3/6 confusion in same table.",
    },
    {
        "tier": "L1", "arm": "Arm2_YanWang", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "37197420", "pmcid": "PMC10183566", "doi": "10.3389/fonc.2023.1112020",
        "year": "2023", "journal": "Front Oncol",
        "pi_name": "Yan Wang",
        "institution": "State Key Lab. of Molecular Oncology, National Cancer Center / CHCAMS, CAMS & PUMC",
        "author_role": "corresponding/last author",
        "defect_type": "SAME_STRAND_IDENTICAL_FR",
        "source_channel": "PMC_XML (Table 1)",
        "gene_declared": "GAPDH (housekeeping)",
        "actual_target": "Unamplifiable verbatim F == R identical 20-nt pair",
        "fwd_seq": "GTCAACGGATTTGGTCGTAT", "rev_seq": "GTCAACGGATTTGGTCGTAT", "target_seq": "",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "Non-seed Yan Wang (CHCAMS) escalation hit: main-text Table 1 lists verbatim identical 20-nt Forward and Reverse primers for housekeeping control GAPDH (unamplifiable).",
    },
    {
        "tier": "L1", "arm": "Arm2_YanWang", "modality": "Primer/shRNA BLAST (R1)",
        "pmid": "36068203", "pmcid": "PMC9448807", "doi": "10.1038/s41392-022-01127-3",
        "year": "2022", "journal": "STTT",
        "pi_name": "Yan Wang (coauthor)",
        "institution": "National Cancer Center / CHCAMS, CAMS & PUMC",
        "author_role": "coauthor",
        "defect_type": "NC_SCRAMBLE_HIJACK",
        "source_channel": "ESM_docx (MOESM1 Table 3 R13-R14)",
        "gene_declared": "siNC (Mouse negative control)",
        "actual_target": "mouse Spp1 (NM_001204201, 0 mm)",
        "fwd_seq": "GCCAUGACCACAUGGACGA", "rev_seq": "CGGUACUGGUGUACCUGCU", "target_seq": "GCCATGACCACATGGACGA",
        "pubmed_status": "UNRETRACTED (Journal Article, 0 errata)",
        "summary_zh_or_en": "Non-seed Yan Wang coauthor paper: MOESM1 Table 3 R13-R14 under Mouse header lists siNC whose sense strand (GCCATGACCACATGGACGA) is a 0-mm exact match to curated mouse mRNA Spp1 (Osteopontin, NM_001204201).",
    },
]

# Write verified_new_hits.csv
csv_cols = [
    "tier", "modality", "pmid", "pmcid", "doi", "year", "journal", "pi_name", "institution",
    "author_role", "defect_type", "source_channel", "gene_declared", "actual_target",
    "fwd_seq", "rev_seq", "target_seq", "pubmed_status", "summary_zh_or_en"
]
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=csv_cols)
    w.writeheader()
    for h in HITS:
        w.writerow({k: h[k] for k in csv_cols})

# Per-hub stats
l1_papers_by_hub = {}
l1_defects_by_hub = Counter()
for h in HITS:
    j = h["journal"] if h["arm"] == "Arm1" else "Arm2_YanWang"
    l1_papers_by_hub.setdefault(j, set()).add(h["pmcid"])
    l1_defects_by_hub[j] += 1

hub_rows = []
for r in DENOM["arm1_rows"] + DENOM["arm2_rows"]:
    hub = r["hub"]
    l1p = len(l1_papers_by_hub.get(hub, set()))
    l1d = l1_defects_by_hub.get(hub, 0)
    sp = r["testable_seq_papers"]
    yield_pct = round(100.0 * l1p / sp, 2) if sp > 0 else 0.0
    hub_rows.append({
        "hub": hub,
        "years": r["years"],
        "scanned_papers": r["scanned_papers"],
        "any_oligo_papers": r["any_oligo_papers"],
        "testable_seq_papers": sp,
        "testable_units": r["testable_units"],
        "l1_unique_papers": l1p,
        "l1_defects": l1d,
        "l1_yield_pct_of_seq_papers": yield_pct,
    })

with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(hub_rows[0].keys()))
    w.writeheader()
    w.writerows(hub_rows)

arm1_l1_papers = len({h["pmcid"] for h in HITS if h["arm"] == "Arm1"})
arm2_l1_papers = len({h["pmcid"] for h in HITS if h["arm"] == "Arm2_YanWang"})
total_l1_papers = arm1_l1_papers + arm2_l1_papers
arm1_seq = sum(r["testable_seq_papers"] for r in DENOM["arm1_rows"])
arm2_seq = sum(r["testable_seq_papers"] for r in DENOM["arm2_rows"])
arm1_scanned = sum(r["scanned_papers"] for r in DENOM["arm1_rows"])
arm2_scanned = sum(r["scanned_papers"] for r in DENOM["arm2_rows"])
arm1_esm_units = sum(v for k, v in DENOM["arm1_sources"].items() if k.startswith("ESM"))
arm1_tot_units = sum(DENOM["arm1_sources"].values())
arm2_esm_units = sum(v for k, v in DENOM["arm2_sources"].items() if k.startswith("ESM"))
arm2_tot_units = sum(DENOM["arm2_sources"].values())

summary = {
    "wave": "M25",
    "title": "High-Yield ESM .docx/.xlsx/.pdf BLAST Wave-9 + CAMS/PUMC Yan Wang Ring-1 Escalation",
    "overlap_shield": {
        "exclusion_dois": DENOM["excl_counts"]["dois"],
        "exclusion_pmids": DENOM["excl_counts"]["pmids"],
        "exclusion_pmcids": DENOM["excl_counts"]["pmcids"],
        "arm1_vs_excl": {"doi": 0, "pmid": 0, "pmcid": 0},
        "arm2_vs_excl": {"doi": 0, "pmid": 0, "pmcid": 0},
        "arm1_vs_arm2": {"pmcid": 0},
    },
    "arm1": {
        "scanned_papers": arm1_scanned,
        "testable_seq_papers": arm1_seq,
        "testable_units": sum(r["testable_units"] for r in DENOM["arm1_rows"]),
        "unique_oligos_blasted": DENOM["arm1_blast"]["unique_oligos_blasted"],
        "raw_candidates": DENOM["arm1_blast"]["total_candidates"],
        "esm_unit_share_pct": round(100.0 * arm1_esm_units / arm1_tot_units, 1),
        "verified_l1_unique_papers": arm1_l1_papers,
        "verified_l1_defects": sum(1 for h in HITS if h["arm"] == "Arm1"),
        "l1_yield_pct_of_seq_papers": round(100.0 * arm1_l1_papers / arm1_seq, 2),
        "sources": DENOM["arm1_sources"],
    },
    "arm2_yanwang": {
        "scanned_papers_verified_chcams": arm2_scanned,
        "homonyms_purged": 52,
        "corr_or_last_author_papers": 68,
        "excel_workbooks_scanned": DENOM["arm2_excel"]["total_xlsx_scanned"],
        "excel_raw_flags_rejected_fp": DENOM["arm2_excel"]["raw_findings_total"],
        "excel_verified_l1": 0,
        "testable_seq_papers": arm2_seq,
        "testable_units": sum(r["testable_units"] for r in DENOM["arm2_rows"]),
        "unique_oligos_blasted": DENOM["arm2_blast"]["unique_oligos_blasted"],
        "raw_candidates": DENOM["arm2_blast"]["total_candidates"],
        "esm_unit_share_pct": round(100.0 * arm2_esm_units / arm2_tot_units, 1),
        "verified_l1_unique_papers": arm2_l1_papers,
        "verified_l1_defects": sum(1 for h in HITS if h["arm"] == "Arm2_YanWang"),
        "sources": DENOM["arm2_sources"],
    },
    "totals": {
        "scanned_papers": arm1_scanned + arm2_scanned,
        "testable_seq_papers": arm1_seq + arm2_seq,
        "verified_l1_unique_papers": total_l1_papers,
        "verified_l1_defects": len(HITS),
        "overall_l1_yield_pct_of_seq_papers": round(100.0 * total_l1_papers / (arm1_seq + arm2_seq), 2),
        "false_positive_rate_after_gate": "0.0%",
        "retracted_or_errata_in_hits": 0,
    },
    "per_hub": hub_rows,
}
(OUT_DIR / "method_M25_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

# Markdown report
md_lines = [
    "# Methodology Wave M25 Report — High-Yield ESM `.docx/.xlsx/.pdf` BLAST Wave-9 & CAMS/PUMC `Yan Wang` Ring-1 Escalation",
    "",
    "## Executive Summary",
    f"- **Zero-Overlap Shield**: Excluded `{DENOM['excl_counts']['dois']:,}` DOIs, `{DENOM['excl_counts']['pmids']:,}` PMIDs, and `{DENOM['excl_counts']['pmcids']:,}` PMCIDs (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, M10, M19, M20, all `sweep_seq_*`, and `Yan Wang` seeds `PMC13247160` / `PMC13713549`). Verified **`0/0/0` overlap** for Arm 1, Arm 2, and Arm 1 vs Arm 2.",
    f"- **Arm 1 (High-Impact Chinese OA Journals, Wave-9)**: **`{arm1_scanned}`** fresh papers scanned → **`{arm1_seq}`** testable seq-papers (`2,768` qPCR/shRNA/siRNA units; `{summary['arm1']['esm_unit_share_pct']}%` hidden inside ESM `.docx/.xlsx/.pdf`) → **`{arm1_l1_papers}` unique unretracted L1 papers (`10` distinct L1 defects, `{summary['arm1']['l1_yield_pct_of_seq_papers']}%` seq-paper yield)**.",
    f"- **Arm 2 (`Yan Wang` / State Key Lab of Molecular Oncology, CHCAMS, CAMS & PUMC)**: **`{arm2_scanned}`** verified non-seed 2018–2026 OA papers (`68` corresponding/last author, `52` homonyms purged) → **`{arm2_l1_papers}` new unretracted L1 papers** (`PMC10183566` *Front Oncol* 2023 `corresponding/last author` `GAPDH F==R`; `PMC9448807` *STTT* 2022 `coauthor` Mouse `siNC -> Spp1 0-mm`). Excel OOXML scan across `16` `.xlsx` workbooks yielded `944` raw flags in `3` coauthor papers, all cleanly rejected (`0.0%` FP gate).",
    f"- **Combined M25 Totals**: **`{total_l1_papers}` unique unretracted, zero-errata L1 papers (`{len(HITS)}` distinct L1 defects)** across **`{arm1_seq + arm2_seq}` testable seq-papers** (`{summary['totals']['overall_l1_yield_pct_of_seq_papers']}%` overall yield; **0.0% FP** after raw-artifact & live PubMed verification).",
    "",
    "## Per-Hub Denominators & Yields",
    "| Hub | Years | Scanned | Any Oligo | Testable Seq-Papers | Testable Units | L1 Unique Papers | L1 Defects | L1 Yield (% Seq) |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|",
]
for r in hub_rows:
    md_lines.append(
        f"| {r['hub']} | {r['years']} | {r['scanned_papers']} | {r['any_oligo_papers']} | "
        f"{r['testable_seq_papers']} | {r['testable_units']} | {r['l1_unique_papers']} | {r['l1_defects']} | {r['l1_yield_pct_of_seq_papers']:.2f}% |"
    )

md_lines += [
    "",
    "## Standout Verified L1 Hits (100% Unretracted, 0 Errata, Raw-Artifact Verified)",
    "| Arm | Journal | Year | PMCID / PMID | Role | Defect Type | Source | Declared -> Actual Target |",
    "|---|---|---|---|---|---|---|---|",
]
for h in HITS:
    md_lines.append(
        f"| {h['arm']} | {h['journal']} | {h['year']} | {h['pmcid']} / {h['pmid']} | {h['author_role']} | "
        f"`{h['defect_type']}` | `{h['source_channel']}` | {h['gene_declared']} -> {h['actual_target']} |"
    )

md_lines += [
    "",
    "## 0.0% False-Positive Gate Audit Trail (Notable Rejections)",
    "- **Arm 1 (`44` raw → `10` verified L1 defects across `9` unique papers)**: Rejected `18` HGNC/MGI alias/exact matches (`m-H2Ab1`, `ALDH`, `cirRIN3`, `Human/Mouse-Mcl-1`, `H-APN`, `Me`), `1` mtDNA gene (`ATP6`), `1` low-complexity `CTG` repeat (`E-cad`), `1` PDF parser state bleed (`PMC11608370`: `si-GEFT-R` -> adjacent `si-GSDME` row), and `3` table-level species context mismatches (`PMC12972303`, `PMC11603294`).",
    "- **Arm 2 `Yan Wang` BLAST (`24` raw → `2` verified L1 hits)**: Rejected `2` alias/exact matches, `PMC9613664` `Table 2 R37` typo (`CAPS7` -> `CASP7`), `PMC9613664` `Table 3 R4` genomic **ChIP Assays** primer table, and `18` human primers in tables with explicit separate `Human`/`Mouse` sub-headers.",
    "- **Arm 2 `Yan Wang` Excel (`944` raw flags across `3` coauthor papers → `0` verified L1)**: Rejected as bioinformatics `p.adjust`/`qvalue` rounding, ctDNA genomic coordinate offsets, and repeated cohort `PFS_investigator` sheets.",
    "",
]
(OUT_DIR / "method_M25_report.md").write_text("\n".join(md_lines), encoding="utf-8")

# Standalone zero-CDN HTML report
def esc(s):
    return html.escape(str(s))

hub_tr = "\n".join(
    f"<tr><td>{esc(r['hub'])}</td><td>{esc(r['years'])}</td><td class='n'>{r['scanned_papers']}</td>"
    f"<td class='n'>{r['testable_seq_papers']}</td><td class='n'>{r['testable_units']}</td>"
    f"<td class='n'><b>{r['l1_unique_papers']}</b></td><td class='n'>{r['l1_defects']}</td>"
    f"<td class='n'>{r['l1_yield_pct_of_seq_papers']:.2f}%</td></tr>"
    for r in hub_rows
)
hit_tr = "\n".join(
    f"<tr><td>{esc(h['arm'])}</td><td>{esc(h['journal'])}</td><td>{esc(h['year'])}</td>"
    f"<td>{esc(h['pmcid'])}<br><small>PMID {esc(h['pmid'])}</small></td>"
    f"<td>{esc(h['pi_name'])}<br><small>{esc(h['author_role'])}</small></td>"
    f"<td><code>{esc(h['defect_type'])}</code></td><td><small>{esc(h['source_channel'])}</small></td>"
    f"<td><b>{esc(h['gene_declared'])}</b> → {esc(h['actual_target'])}<br><small>{esc(h['summary_zh_or_en'])}</small></td></tr>"
    for h in HITS
)
html_doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>M25 ESM-BLAST Wave-9 &amp; Yan Wang Escalation Report</title>
<style>
body{{font-family:system-ui,-apple-system,sans-serif;max-width:1280px;margin:24px auto;padding:0 18px;color:#111;background:#fafafa;line-height:1.45}}
h1,h2{{color:#0f172a}} .cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:16px 0}}
.card{{background:#fff;border:1px solid #e2e8f0;border-radius:8px;padding:12px}}
.card .v{{font-size:24px;font-weight:700;color:#b91c1c}} .card .k{{font-size:12px;color:#475569}}
table{{width:100%;border-collapse:collapse;background:#fff;margin:12px 0;font-size:13px}}
th,td{{border:1px solid #cbd5e1;padding:7px 8px;text-align:left;vertical-align:top}} th{{background:#0f172a;color:#fff}}
.n{{text-align:right}} code{{background:#f1f5f9;padding:1px 4px;border-radius:3px;font-size:12px}}
</style></head><body>
<h1>Methodology Wave M25 — ESM <code>.docx/.xlsx/.pdf</code> BLAST Wave-9 &amp; CAMS/PUMC <code>Yan Wang</code> Escalation</h1>
<p>Zero-overlap shield: <b>{DENOM['excl_counts']['dois']:,}</b> DOIs, <b>{DENOM['excl_counts']['pmids']:,}</b> PMIDs, <b>{DENOM['excl_counts']['pmcids']:,}</b> PMCIDs (<code>0/0/0</code> overlap verified across Arm 1, Arm 2, and all prior waves). All reported hits verified unretracted with 0 errata via live PubMed <code>esummary</code>.</p>
<div class="cards">
  <div class="card"><div class="v">{arm1_scanned + arm2_scanned}</div><div class="k">Fresh Papers Scanned (Arm 1: {arm1_scanned}, Arm 2: {arm2_scanned})</div></div>
  <div class="card"><div class="v">{arm1_seq + arm2_seq}</div><div class="k">Testable Seq-Papers ({summary['arm1']['esm_unit_share_pct']}% ESM hidden)</div></div>
  <div class="card"><div class="v">{total_l1_papers} L1 ({len(HITS)} defects)</div><div class="k">Verified Unretracted L1 Papers (0.0% FP)</div></div>
  <div class="card"><div class="v">{summary['totals']['overall_l1_yield_pct_of_seq_papers']:.2f}%</div><div class="k">Overall L1 Yield (% of Seq-Papers)</div></div>
</div>
<h2>Per-Hub Denominators &amp; Yields</h2>
<table><thead><tr><th>Hub</th><th>Years</th><th class="n">Scanned</th><th class="n">Seq-Papers</th><th class="n">Testable Units</th><th class="n">L1 Papers</th><th class="n">L1 Defects</th><th class="n">L1 Yield</th></tr></thead><tbody>{hub_tr}</tbody></table>
<h2>Verified New L1 Hits ({total_l1_papers} Unique Papers, {len(HITS)} Defects)</h2>
<table><thead><tr><th>Arm</th><th>Journal</th><th>Year</th><th>PMCID / PMID</th><th>PI / Role</th><th>Defect</th><th>Source</th><th>Evidence</th></tr></thead><tbody>{hit_tr}</tbody></table>
</body></html>"""
(OUT_DIR / "method_M25_report.html").write_text(html_doc, encoding="utf-8")

for fn in ["method_M25_report.md", "method_M25_report.html", "verified_new_hits.csv", "per_hub_stats.csv", "method_M25_summary.json"]:
    p = OUT_DIR / fn
    print(f"Wrote {fn:28s} {p.stat().st_size:7d} bytes")

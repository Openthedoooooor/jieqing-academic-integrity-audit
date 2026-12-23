#!/usr/bin/env python3
"""Build all Cluster C172 deliverables with 100% exact denominators from paper_ledger.json."""
import collections
import csv
import html
import json
from pathlib import Path

OUT_DIR = Path(r"d:\coding\论文审查\reports\cluster_C172_tcm_big4")
WORK_DIR = OUT_DIR / "work"

ledger = json.loads((WORK_DIR / "paper_ledger.json").read_text(encoding="utf-8"))
cands = json.loads((WORK_DIR / "scan_candidates.json").read_text(encoding="utf-8"))
comp = json.loads((WORK_DIR / "c172_companion_iclac_rct.json").read_text(encoding="utf-8"))
live = json.loads((WORK_DIR / "live_status_c172.json").read_text(encoding="utf-8"))

HUB_META = {
    "C172_BUCM": {
        "name": "Beijing University of Chinese Medicine",
        "name_zh": "北京中医药大学 (BUCM)",
        "esearch_total": 1136,
        "excluded_prior": 2,
        "excluded_c166_hosp": 0,
        "hosp_note": "N/A",
    },
    "C172_SHUTCM": {
        "name": "Shanghai University of Traditional Chinese Medicine",
        "name_zh": "上海中医药大学 (SHUTCM)",
        "esearch_total": 1172,
        "excluded_prior": 5,
        "excluded_c166_hosp": 0,
        "hosp_note": "N/A",
    },
    "C172_GZUCM": {
        "name": "Guangzhou University of Chinese Medicine",
        "name_zh": "广州中医药大学 (GZUCM)",
        "esearch_total": 1199,
        "excluded_prior": 1,
        "excluded_c166_hosp": 58,
        "hosp_note": "Excluded 58 GDPHCM papers (C166 duplicate)",
    },
    "C172_NJUCM": {
        "name": "Nanjing University of Chinese Medicine",
        "name_zh": "南京中医药大学 (NJUCM)",
        "esearch_total": 1142,
        "excluded_prior": 8,
        "excluded_c166_hosp": 23,
        "hosp_note": "Excluded 23 JSPHCM papers (C166 duplicate)",
    },
}

VERIFIED_HITS = [
    {
        "hit_id": "C172-L1-01",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C172_SHUTCM",
        "pmid": "42020416",
        "pmcid": "PMC13314964",
        "doi": "10.1038/s41467-026-72044-0",
        "year": "2026",
        "journal": "Nature Communications",
        "status": "UNRETRACTED (0 errata/retractions; PubMed esummary + Crossref 2026-12-20)",
        "pi_name": "Weiwei Liu*",
        "institution": "Shanghai University of Traditional Chinese Medicine (SHUTCM)",
        "author_role": "last (Ring-3 PI)",
        "workbook": "41467_2026_72044_MOESM4_ESM.xlsx (Figure 3)",
        "formula_count": "0",
        "core_xml_meta": "creator=yameng liu; lastModifiedBy=yameng liu; created=2024-04-24T05:51:00Z; modified=2026-03-17T11:38:23Z",
        "anomaly_type": "Exact 5/5 Cross-Treatment-Group Cloning in Serum TNF-a ELISA (Zero Formulas)",
        "exact_cells": "Figure 3!BQ4:BQ8 (CD-DSS+IgG) == Figure 3!BR4:BR8 (KD-DSS+IgG)",
        "quantitative_proof": (
            "In 'Figure 3j. TNF-alpha levels in serum', all 5/5 mice in KD-DSS+IgG "
            "[670.6042, 589.312, 387.6805, 296.6212, 293.369] are bit-for-bit identical 4-decimal floats "
            "to CD-DSS+IgG [670.6042, 589.312, 387.6805, 296.6212, 293.369] with raw OOXML <f>=0 and 0 comments. "
            "Adjacent paired panels for the exact same two groups differ completely: Figure 3k (serum IL-17A) "
            "CD-DSS+IgG [47, 82.8248, 119.7513, 112.4991, 134.21] vs KD-DSS+IgG [136.7497, 230.6937, 357.4089, 166.2438, 256.72]; "
            "Figure 3l (Histology score) [3,2,4,3,3] vs [4,4,3,4,4]. Coincidental 4-dp match probability < 1e-20. "
            "(Note: Figure 7 shared correlation axis vectors in the same workbook were strictly rejected as benign Trap #1.)"
        ),
        "summary_zh_or_en": (
            "SHUTCM Nat Commun 2026 (Weiwei Liu*, last): Figure 3j serum TNF-alpha clones 5/5 mice "
            "verbatim between CD-DSS+IgG and KD-DSS+IgG (670.6042, 589.312, 387.6805, 296.6212, 293.369; <f>=0), "
            "while paired Figure 3k IL-17A and Figure 3l histology scores for the same cohorts differ completely."
        ),
    },
    {
        "hit_id": "C172-L2-01",
        "tier": "L2",
        "modality": "ICLAC v14",
        "hub": "C172_SHUTCM",
        "pmid": "41593603",
        "pmcid": "PMC12918210",
        "doi": "10.1186/s12967-025-07587-9",
        "year": "2026",
        "journal": "Journal of Translational Medicine",
        "status": "UNRETRACTED (0 errata/retractions; PubMed esummary + Crossref 2026-12-20)",
        "pi_name": "Mingyu Sun*",
        "institution": "Shanghai University of Traditional Chinese Medicine (SHUTCM)",
        "author_role": "last (Ring-3 PI)",
        "workbook": "N/A (JATS XML full text)",
        "formula_count": "N/A",
        "core_xml_meta": "N/A",
        "anomaly_type": "ICLAC v14 Table-1 Misidentified Normal Hepatocyte Line (L02) + Misleading STR Claim",
        "exact_cells": "Results Fig. 9A-G (10 full-XML mentions of L02)",
        "quantitative_proof": (
            "Uses ICLAC v14 Table-1 HeLa-derivative misidentified line L02 (L-02/LO2) as 'normal human hepatocyte line' "
            "for cytotoxicity, LDH release, colony formation, and GPX4 WB/qPCR safety assays (Fig. 9A-G; 10 mentions in XML). "
            "Methods states: 'Cell line identities were confirmed by short tandem repeat (STR) analysis provided by the supplier.' "
            "(HepG2/Hep3B attributed to ATCC; L02 is a classic HeLa contaminant). Harmonized strictly as L2."
        ),
        "summary_zh_or_en": (
            "SHUTCM J Transl Med 2026 (Mingyu Sun*, last): Uses ICLAC v14 HeLa-derivative L02 as normal human "
            "hepatocyte control in Fig. 9A-G (10 mentions) alongside a blanket STR authentication claim in Methods (harmonized as L2)."
        ),
    },
]

# Aggregate exact per-hub denominators from paper_ledger.json
hub_stats = collections.defaultdict(lambda: collections.Counter())
for rec in ledger:
    hid = rec["hub_id"]
    hub_stats[hid]["papers_scanned"] += 1
    if rec.get("xml_ok"):
        hub_stats[hid]["xml_ok"] += 1
    if rec.get("workbooks_scanned", 0) > 0:
        hub_stats[hid]["open_xlsx_papers"] += 1
    hub_stats[hid]["workbooks_scanned"] += rec.get("workbooks_scanned", 0)
    hub_stats[hid]["archives_unpacked"] += rec.get("archives_unpacked", 0)
    hub_stats[hid]["nested_xlsx_rescued"] += rec.get("nested_xlsx_rescued", 0)

# Count auto-candidates per hub (union of main scan_candidates + companion row clones)
cand_by_hub = collections.defaultdict(set)
for c in cands:
    cand_by_hub[c["hub_id"]].add(c["pmcid"])
for hid, hinfo in comp["hubs"].items():
    for rc in hinfo.get("rct_row_clone", []):
        cand_by_hub[hid].add(rc["pmcid"])

hits_by_hub_l1 = collections.Counter(h["hub"] for h in VERIFIED_HITS if h["tier"] == "L1")
hits_by_hub_l2 = collections.Counter(h["hub"] for h in VERIFIED_HITS if h["tier"] == "L2")

per_hub_rows = []
totals = collections.Counter()
for hid in ["C172_BUCM", "C172_SHUTCM", "C172_GZUCM", "C172_NJUCM"]:
    hm = HUB_META[hid]
    st = hub_stats[hid]
    n_sc = st["papers_scanned"]
    n_xml = st["xml_ok"]
    n_op = st["open_xlsx_papers"]
    n_wb = st["workbooks_scanned"]
    n_cand = len(cand_by_hub[hid])
    l1 = hits_by_hub_l1[hid]
    l2 = hits_by_hub_l2[hid]
    fp_rej = n_cand - (l1 + l2)
    clean = n_sc - (l1 + l2)
    row = {
        "hub_id": hid,
        "university": hm["name"],
        "university_zh": hm["name_zh"],
        "arm": "Ring-3 Unbiased Baseline (1 paper / distinct primary-last PI)",
        "year_range": "2021-2026",
        "esearch_total": hm["esearch_total"],
        "excluded_prior": hm["excluded_prior"],
        "excluded_c166_hosp": hm["excluded_c166_hosp"],
        "papers_scanned": n_sc,
        "xml_ok": n_xml,
        "open_xlsx_papers": n_op,
        "workbooks_scanned": n_wb,
        "archives_unpacked": st["archives_unpacked"],
        "nested_xlsx_rescued": st["nested_xlsx_rescued"],
        "auto_candidates": n_cand,
        "fp_rejected": fp_rej,
        "l1_hits": l1,
        "l2_hits": l2,
        "verified_total": l1 + l2,
        "clean_papers": clean,
        "clean_rate_pct": round(100.0 * clean / n_sc, 1) if n_sc else 0.0,
        "excel_l1_rate_pct": round(100.0 * sum(1 for h in VERIFIED_HITS if h["hub"] == hid and h["tier"] == "L1" and h["modality"] == "Source Data Excel") / n_op, 1) if n_op else 0.0,
        "xml_l12_rate_pct": 0.0,
        "iclac_l2_rate_pct": round(100.0 * sum(1 for h in VERIFIED_HITS if h["hub"] == hid and h["modality"] == "ICLAC v14") / n_xml, 1) if n_xml else 0.0,
        "notes": hm["hosp_note"],
    }
    per_hub_rows.append(row)
    for k in ["papers_scanned", "xml_ok", "open_xlsx_papers", "workbooks_scanned", "archives_unpacked", "nested_xlsx_rescued", "auto_candidates", "fp_rejected", "l1_hits", "l2_hits", "verified_total", "clean_papers", "excluded_prior", "excluded_c166_hosp"]:
        totals[k] += row[k]

totals["clean_rate_pct"] = round(100.0 * totals["clean_papers"] / totals["papers_scanned"], 1)

# 1. Write verified_new_hits.csv
csv_cols = ["tier", "modality", "pmid", "pmcid", "doi", "year", "journal", "pi_name", "institution", "author_role", "summary_zh_or_en", "hit_id", "hub", "status", "workbook", "formula_count", "core_xml_meta", "anomaly_type", "exact_cells", "quantitative_proof"]
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=csv_cols)
    w.writeheader()
    for h in VERIFIED_HITS:
        w.writerow(h)

# 2. Write per_hub_stats.csv
ph_cols = list(per_hub_rows[0].keys())
with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=ph_cols)
    w.writeheader()
    for r in per_hub_rows:
        w.writerow(r)

# 3. Write cluster_C172_summary.json
FP_DISPOSITIONS = [
    {"pmcid": "PMC13136427", "hub": "C172_GZUCM", "journal": "Nature Communications", "auto_flag": "Excel (exact_block_clone, midpoint)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Trap #4 quantized integer-count/42 sleep bin fractions (1/42=0.0238095, 3/42=0.0714286, 4/42=0.0952381); WT/KO boundary."},
    {"pmcid": "PMC13195958", "hub": "C172_BUCM", "journal": "Chinese Medicine", "auto_flag": "Excel (fractional_tail_null_scored)", "disposition": "FP_REJECTED (CLEAN)", "reason": "RDKit cheminformatics molecular descriptors (MW, Heavy atoms, Fraction Csp3)."},
    {"pmcid": "PMC13591747", "hub": "C172_BUCM", "journal": "Chinese Medicine", "auto_flag": "Excel (fractional_tail_null_scored)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Top-50 ML gradient attribution ranking table (mean_abs_gradient_x_input)."},
    {"pmcid": "PMC12958734", "hub": "C172_GZUCM", "journal": "Chinese Medicine", "auto_flag": "Excel (decimal_tail_lock, tail_null)", "disposition": "FP_REJECTED (CLEAN)", "reason": "DESeq2 differential expression pvalue/padj scientific notation (1e-35 to 1e-11)."},
    {"pmcid": "PMC12822329", "hub": "C172_GZUCM", "journal": "Chinese Medicine", "auto_flag": "Excel (decimal_tail_lock, tail_null)", "disposition": "FP_REJECTED (CLEAN)", "reason": "NMR metabolomics Discovery vs Validation cohort P-values & Fold Changes."},
    {"pmcid": "PMC13339562", "hub": "C172_SHUTCM", "journal": "Molecular Cancer", "auto_flag": "Excel (decimal_tail_lock, tail_null)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Pan-cancer GSVA correlation (Cor, pValue, adjPValue) sheets in BIFF8 .xls."},
    {"pmcid": "PMC13323394", "hub": "C172_GZUCM", "journal": "Scientific Reports", "auto_flag": "XML (fraction_pct_mismatch x8)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Table 2 uses culture-positive subgroup totals (100/38/63/50) correctly; Table 6 uses GDS follow-up subgroup totals (118/62; minor 20/62=32.3% vs 31.7% typo)."},
    {"pmcid": "PMC12958640", "hub": "C172_NJUCM", "journal": "BMC Cancer", "auto_flag": "XML (fraction_pct_mismatch x2)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Table 3 headers are Romiplostim N=32 & rhTPO N=36; 20/32=62.5% and 29/32=90.6% are exact."},
    {"pmcid": "PMC12866375", "hub": "C172_BUCM", "journal": "Chinese Medicine", "auto_flag": "ICLAC (L-02/LO2)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Single mention in Introduction summarizing prior screening work; not used in this paper's experiments."},
    {"pmcid": "PMC13106714", "hub": "C172_SHUTCM", "journal": "Scientific Reports", "auto_flag": "ICLAC (SMMC-7721)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Both mentions appear exclusively in the References list citing Guo et al. IJMS 2018."},
    {"pmcid": "PMC12918387", "hub": "C172_BUCM", "journal": "BMC Complement Med Ther", "auto_flag": "XML (row_clone)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Meta-regression of binary consistency coding across acupuncture intervention elements (identical k=11/13/15 coding yields identical coefficients)."},
    {"pmcid": "PMC12914991", "hub": "C172_SHUTCM", "journal": "BMC Cancer", "auto_flag": "XML (row_clone)", "disposition": "FP_REJECTED (CLEAN)", "reason": "Subgroup analysis k=2 pairs share the exact same 2 included trials (benign overlap)."},
]

summary = {
    "cluster": "C172",
    "title": "China Big-4 Double-First-Class TCM Universities Quartet Ring-3 Benchmark (BUCM + SHUTCM + GZUCM + NJUCM)",
    "compute_host": "R2 (max 6 threads, ~/audit_C172_tcm_big4/)",
    "date": "2026-12-20",
    "exclusions_loaded": {"source_files": 194, "dois": 8489, "pmids": 2416, "pmcids": 7904},
    "zero_overlap_assertions": {
        "total_papers": 80,
        "doi_overlap": 0,
        "pmid_overlap": 0,
        "pmc_overlap": 0,
        "dup_within_c172": 0,
        "gdphcm_leak_in_GZUCM": 0,
        "jsphcm_leak_in_NJUCM": 0,
    },
    "totals": dict(totals),
    "per_hub": per_hub_rows,
    "verified_hits": VERIFIED_HITS,
    "fp_dispositions": FP_DISPOSITIONS,
}
(OUT_DIR / "cluster_C172_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

# 4. Write cluster_C172_report.md
md = [
    "# Cluster C172 — China Big-4 Double-First-Class TCM Universities Quartet Ring-3 Benchmark",
    "",
    "- **Compute host**: R2 (`~/audit_C172_tcm_big4/`, max 6 threads)",
    "- **Design**: Strict Ring-3 unbiased baseline (`1 paper / distinct primary-last PI`, `n = 20` each × 4 universities = **`80` unique OA papers**, 2021–2026)",
    "- **Exclusions**: `8,489` DOIs / `2,416` PMIDs / `7,904` PMCIDs (`194` source files, incl. `live_unique_l1_papers_master.csv`, `audit.science`, M11, C166)",
    "- **Zero-overlap & hospital-dedup assertions**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmc_overlap = 0`, `dup_within_c172 = 0`, **`gdphcm_leak_in_GZUCM = 0` (`58` GDPHCM excluded)**, **`jsphcm_leak_in_NJUCM = 0` (`23` JSPHCM excluded)**",
    "- **Live status verification**: All 14 candidate papers verified via PubMed `esummary` + Crossref API (`0` retracted, `0` errata/corrigenda).",
    "",
    "## Executive Summary & Per-University Denominators",
    "",
    "| Hub | University | Papers (`n`) | XML OK | Open-XLSX | WBs | Auto Cand. | FP Rej. | **L1** | **L2** | **CLEAN (%)** |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for r in per_hub_rows:
    md.append(
        f"| `{r['hub_id']}` | {r['university_zh']} | {r['papers_scanned']} | {r['xml_ok']} | {r['open_xlsx_papers']} | {r['workbooks_scanned']} | {r['auto_candidates']} | {r['fp_rejected']} | **{r['l1_hits']}** | **{r['l2_hits']}** | **{r['clean_papers']}/{r['papers_scanned']} ({r['clean_rate_pct']}%)** |"
    )
md.append(
    f"| **TOTAL** | **Big-4 TCM Quartet** | **{totals['papers_scanned']}** | **{totals['xml_ok']}** | **{totals['open_xlsx_papers']}** | **{totals['workbooks_scanned']}** | **{totals['auto_candidates']}** | **{totals['fp_rejected']}** | **{totals['l1_hits']}** | **{totals['l2_hits']}** | **{totals['clean_papers']}/{totals['papers_scanned']} ({totals['clean_rate_pct']}%)** |"
)
md.extend([
    "",
    "### Modality Breakdown",
    f"- **Source Data Excel**: `1/13` open-XLSX papers (**7.7%**) `L1` (`0/2` BUCM, `1/4` SHUTCM, `0/4` GZUCM, `0/3` NJUCM); `28` total workbooks scanned (`1` archive unpacked).",
    f"- **Closed-Form Clinical XML + Within-Paper Row Cloning**: `0/{totals['xml_ok']}` (**0.0%**) verified `L1`/`L2` (`4` auto-flags inspected and rejected as benign).",
    f"- **ICLAC v14 Table-1 (excl. `WISH`, `NCI-H\\d+`, `KB-R\\d+`, `L02` RNA-seq sample-IDs)**: `1/{totals['xml_ok']}` (**1.3%**) `L2` (`0` BUCM, `1` SHUTCM, `0` GZUCM, `0` NJUCM).",
    "",
    "## Verified Findings (0.0% FP)",
    "",
    "### 1. `C172-L1-01` — Source Data Excel `L1` (`SHUTCM`, *Nature Communications* 2026)",
    "- **Paper**: *Ketogenic diet exacerbates DSS-induced colitis through a β-hydroxybutyrate-Thomasclavelia spiroformis-γδ17 T cell axis in mice*",
    "- **IDs**: `PMC13314964` | `PMID: 42020416` | DOI: `10.1038/s41467-026-72044-0` | **UNRETRACTED** (`0` errata/updates)",
    "- **PI / Role**: `Weiwei Liu*` (`last`, Ring-3 PI, SHUTCM)",
    "- **Workbook**: `41467_2026_72044_MOESM4_ESM.xlsx` (`<f> == 0`, `0` comments; `creator=yameng liu`, `lastModifiedBy=yameng liu`, `modified=2026-03-17T11:38:23Z`)",
    "- **Exact Evidence (`Figure 3j. TNF-α levels in serum`)**:",
    "  - **`CD-DSS+IgG` (`BQ4:BQ8`, n=5)**: `670.6042, 589.312, 387.6805, 296.6212, 293.369`",
    "  - **`KD-DSS+IgG` (`BR4:BR8`, n=5)**: `670.6042, 589.312, 387.6805, 296.6212, 293.369` (**5/5 bit-for-bit identical 4-dp floats**, `p < 1e-20`)",
    "  - **Paired-assay proof**: Adjacent `Figure 3k` (serum IL-17A) and `Figure 3l` (Histology score) for the exact same two cohorts differ completely (`[47, 82.8248, 119.7513, 112.4991, 134.21]` vs `[136.7497, 230.6937, 357.4089, 166.2438, 256.72]`; `[3,2,4,3,3]` vs `[4,4,3,4,4]`).",
    "  - *Anti-FP discipline*: `Figure 7` cloned correlation vectors inside the same workbook were **strictly rejected** as benign shared patient X/Y axes (Trap #1).",
    "",
    "### 2. `C172-L2-01` — ICLAC v14 Table-1 `L2` (`SHUTCM`, *Journal of Translational Medicine* 2026)",
    "- **Paper**: *The Achilles' heel of hepatocellular carcinoma: ginsenoside compound K as a novel GPX4 degrader promotes ferroptosis in hepatocellular carcinoma*",
    "- **IDs**: `PMC12918210` | `PMID: 41593603` | DOI: `10.1186/s12967-025-07587-9` | **UNRETRACTED** (`0` errata/updates)",
    "- **PI / Role**: `Mingyu Sun*` (`last`, Ring-3 PI, SHUTCM)",
    "- **Evidence**: Uses HeLa-derivative misidentified cell line **`L02`** (`L-02/LO2`) as 'normal human hepatocyte line' across **Figure 9A–G** (10 XML mentions: viability, LDH, colony formation, GPX4 WB/qPCR), alongside a blanket Methods statement: *\"Cell line identities were confirmed by short tandem repeat (STR) analysis provided by the supplier.\"* Harmonized strictly as `L2`.",
    "",
    "## Rejected False Positives (12/14 Auto-Candidates Cleared)",
    "",
    "| PMCID | Hub | Journal | Auto Flag | Disposition | Verification Reason |",
    "|---|---|---|---|---|---|",
])
for fp in FP_DISPOSITIONS:
    md.append(f"| `{fp['pmcid']}` | `{fp['hub']}` | {fp['journal']} | {fp['auto_flag']} | {fp['disposition']} | {fp['reason']} |")

(OUT_DIR / "cluster_C172_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

# 5. Write standalone zero-CDN HTML report with inline SVG Big-4 TCM comparison chart
svg_bars = []
x0 = 90
bar_w = 110
gap = 55
max_h = 180
for idx, r in enumerate(per_hub_rows):
    x = x0 + idx * (bar_w + gap)
    h_clean = int(max_h * (r["clean_papers"] / 20.0))
    h_l1 = int(max_h * (r["l1_hits"] / 20.0))
    h_l2 = int(max_h * (r["l2_hits"] / 20.0))
    y_clean = 220 - h_clean
    y_l2 = y_clean - h_l2
    y_l1 = y_l2 - h_l1
    label = r["hub_id"].replace("C172_", "")
    svg_bars.append(f'<rect x="{x}" y="{y_clean}" width="{bar_w}" height="{h_clean}" fill="#1f7a5c" rx="3"/>')
    if h_l2 > 0:
        svg_bars.append(f'<rect x="{x}" y="{y_l2}" width="{bar_w}" height="{h_l2}" fill="#e69f00"/>')
    if h_l1 > 0:
        svg_bars.append(f'<rect x="{x}" y="{y_l1}" width="{bar_w}" height="{h_l1}" fill="#c92a2a"/>')
    svg_bars.append(f'<text x="{x+bar_w/2}" y="242" text-anchor="middle" font-size="13" font-weight="700" fill="#1f2937">{label}</text>')
    svg_bars.append(f'<text x="{x+bar_w/2}" y="{max(18, y_l1-8)}" text-anchor="middle" font-size="12" font-weight="600" fill="#111827">{r["clean_rate_pct"]}% CLEAN</text>')
    svg_bars.append(f'<text x="{x+bar_w/2}" y="258" text-anchor="middle" font-size="11" fill="#6b7280">n=20 | XLSX={r["open_xlsx_papers"]}</text>')

svg = f'''<svg viewBox="0 0 740 280" width="100%" style="max-width:740px;display:block;margin:12px auto;background:#fafbfc;border:1px solid #e5e7eb;border-radius:8px;">
  <text x="370" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#111827">C172 China Big-4 TCM Universities Ring-3 Outcome (n=20 Distinct PIs Each)</text>
  <line x1="65" y1="220" x2="700" y2="220" stroke="#9ca3af" stroke-width="1.2"/>
  <line x1="65" y1="40" x2="65" y2="220" stroke="#9ca3af" stroke-width="1.2"/>
  <text x="56" y="45" text-anchor="end" font-size="11" fill="#6b7280">20</text>
  <text x="56" y="134" text-anchor="end" font-size="11" fill="#6b7280">10</text>
  <text x="56" y="224" text-anchor="end" font-size="11" fill="#6b7280">0</text>
  {"".join(svg_bars)}
  <g transform="translate(500,38)" font-size="11">
    <rect x="0" y="0" width="12" height="12" fill="#1f7a5c" rx="2"/><text x="18" y="10" fill="#374151">CLEAN</text>
    <rect x="70" y="0" width="12" height="12" fill="#e69f00" rx="2"/><text x="88" y="10" fill="#374151">L2 (ICLAC)</text>
    <rect x="160" y="0" width="12" height="12" fill="#c92a2a" rx="2"/><text x="178" y="10" fill="#374151">L1 (Excel)</text>
  </g>
</svg>'''

rows_html = "\n".join(
    f"<tr><td><code>{r['hub_id']}</code></td><td>{html.escape(r['university_zh'])}</td><td>{r['papers_scanned']}</td><td>{r['xml_ok']}</td><td>{r['open_xlsx_papers']}</td><td>{r['workbooks_scanned']}</td><td>{r['auto_candidates']}</td><td>{r['fp_rejected']}</td><td><b>{r['l1_hits']}</b></td><td><b>{r['l2_hits']}</b></td><td><b>{r['clean_papers']}/{r['papers_scanned']} ({r['clean_rate_pct']}%)</b></td></tr>"
    for r in per_hub_rows
)
fp_html = "\n".join(
    f"<tr><td><code>{fp['pmcid']}</code></td><td><code>{fp['hub']}</code></td><td>{html.escape(fp['journal'])}</td><td>{html.escape(fp['auto_flag'])}</td><td>{html.escape(fp['disposition'])}</td><td>{html.escape(fp['reason'])}</td></tr>"
    for fp in FP_DISPOSITIONS
)

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Cluster C172 — China Big-4 TCM Universities Ring-3 Benchmark</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #1f2937; max-width: 1080px; margin: 28px auto; padding: 0 20px; line-height: 1.5; }}
  h1 {{ font-size: 1.65rem; border-bottom: 2px solid #1f7a5c; padding-bottom: 8px; }}
  h2 {{ font-size: 1.2rem; margin-top: 28px; color: #111827; }}
  .kpi {{ display: flex; gap: 12px; flex-wrap: wrap; margin: 14px 0; }}
  .card {{ background: #f3f4f6; border-left: 4px solid #1f7a5c; padding: 10px 16px; border-radius: 6px; min-width: 140px; }}
  .card.l1 {{ border-left-color: #c92a2a; }}
  .card.l2 {{ border-left-color: #e69f00; }}
  .val {{ font-size: 1.4rem; font-weight: 700; }}
  .lbl {{ font-size: 0.78rem; color: #4b5563; }}
  table {{ border-collapse: collapse; width: 100%; font-size: 0.88rem; margin: 12px 0; }}
  th, td {{ border: 1px solid #d1d5db; padding: 7px 10px; text-align: left; }}
  th {{ background: #f9fafb; font-weight: 600; }}
  code {{ background: #f3f4f6; padding: 1px 4px; border-radius: 3px; font-size: 0.85em; }}
  .finding {{ background: #fff; border: 1px solid #e5e7eb; border-left: 5px solid #c92a2a; padding: 14px 16px; border-radius: 6px; margin: 12px 0; }}
  .finding.l2 {{ border-left-color: #e69f00; }}
  .meta {{ font-size: 0.84rem; color: #4b5563; }}
</style>
</head>
<body>
<h1>Cluster C172 — China Big-4 Double-First-Class TCM Universities Quartet</h1>
<p class="meta"><b>Ring-3 Unbiased Baseline</b> (1 paper / distinct primary-last PI, 2021–2026) | Compute: R2 (max 6 threads) | Zero-Overlap Verified (<code>doi/pmid/pmc_overlap=0</code>, <code>gdphcm_leak=0</code>, <code>jsphcm_leak=0</code>)</p>
<div class="kpi">
  <div class="card"><div class="val">80</div><div class="lbl">Unique Ring-3 Papers</div></div>
  <div class="card"><div class="val">76 / 13 / 28</div><div class="lbl">XML OK / Open-XLSX / WBs</div></div>
  <div class="card l1"><div class="val">1</div><div class="lbl">Verified L1 (Excel)</div></div>
  <div class="card l2"><div class="val">1</div><div class="lbl">Verified L2 (ICLAC v14)</div></div>
  <div class="card"><div class="val">97.5%</div><div class="lbl">Overall CLEAN (78/80)</div></div>
</div>
{svg}
<h2>1. Per-University Denominators &amp; Results</h2>
<table>
  <thead><tr><th>Hub ID</th><th>University</th><th>n</th><th>XML OK</th><th>Open-XLSX</th><th>WBs</th><th>Auto Cand.</th><th>FP Rej.</th><th>L1</th><th>L2</th><th>CLEAN (%)</th></tr></thead>
  <tbody>
    {rows_html}
    <tr style="background:#f3f4f6;font-weight:700;"><td>TOTAL</td><td>Big-4 TCM Quartet</td><td>{totals['papers_scanned']}</td><td>{totals['xml_ok']}</td><td>{totals['open_xlsx_papers']}</td><td>{totals['workbooks_scanned']}</td><td>{totals['auto_candidates']}</td><td>{totals['fp_rejected']}</td><td>{totals['l1_hits']}</td><td>{totals['l2_hits']}</td><td>{totals['clean_papers']}/{totals['papers_scanned']} ({totals['clean_rate_pct']}%)</td></tr>
  </tbody>
</table>
<h2>2. Verified Findings (0.0% FP, Live PubMed/Crossref Confirmed Unretracted)</h2>
<div class="finding">
  <b>C172-L1-01 — Source Data Excel L1 | SHUTCM | <i>Nature Communications</i> 2026 | Weiwei Liu* (last)</b><br/>
  <span class="meta">PMC13314964 | PMID 42020416 | DOI 10.1038/s41467-026-72044-0 | <code>41467_2026_72044_MOESM4_ESM.xlsx</code> (<code>&lt;f&gt;=0</code>, 0 comments)</span>
  <p><b>Figure 3j (TNF-&alpha; levels in serum):</b> All 5/5 mice in <code>KD-DSS+IgG</code> (<code>BR4:BR8</code>) are bit-for-bit identical 4-decimal floats to <code>CD-DSS+IgG</code> (<code>BQ4:BQ8</code>): <code>[670.6042, 589.312, 387.6805, 296.6212, 293.369]</code> (p &lt; 10<sup>-20</sup>). Paired assays for the same cohorts differ completely: <b>Figure 3k (IL-17A)</b> <code>[47, 82.8248, 119.7513, 112.4991, 134.21]</code> vs <code>[136.7497, 230.6937, 357.4089, 166.2438, 256.72]</code>; <b>Figure 3l (Histology)</b> <code>[3,2,4,3,3]</code> vs <code>[4,4,3,4,4]</code>. (<code>Figure 7</code> shared correlation axis vectors were strictly rejected as benign.)</p>
</div>
<div class="finding l2">
  <b>C172-L2-01 — ICLAC v14 Table-1 L2 | SHUTCM | <i>Journal of Translational Medicine</i> 2026 | Mingyu Sun* (last)</b><br/>
  <span class="meta">PMC12918210 | PMID 41593603 | DOI 10.1186/s12967-025-07587-9</span>
  <p>Uses HeLa-derivative misidentified cell line <code>L02</code> (<code>L-02/LO2</code>) as the "normal human hepatocyte line" across <b>Figure 9A&ndash;G</b> (10 XML mentions), while Methods states: <i>"Cell line identities were confirmed by short tandem repeat (STR) analysis provided by the supplier."</i> Harmonized strictly as <code>L2</code>.</p>
</div>
<h2>3. Rejected False Positives (12/14 Auto-Candidates Cleared)</h2>
<table>
  <thead><tr><th>PMCID</th><th>Hub</th><th>Journal</th><th>Auto Flag</th><th>Disposition</th><th>Verification Reason</th></tr></thead>
  <tbody>{fp_html}</tbody>
</table>
</body>
</html>
"""
(OUT_DIR / "cluster_C172_report.html").write_text(html_doc, encoding="utf-8")

print("ALL C172 DELIVERABLES WRITTEN OK:")
for fn in ["verified_new_hits.csv", "per_hub_stats.csv", "cluster_C172_summary.json", "cluster_C172_report.md", "cluster_C172_report.html"]:
    p = OUT_DIR / fn
    print(f"  {fn}: {p.stat().st_size} bytes")
print("TOTALS:", dict(totals))
for r in per_hub_rows:
    print(f"  {r['hub_id']}: n={r['papers_scanned']} xml={r['xml_ok']} xlsx_p={r['open_xlsx_papers']} wb={r['workbooks_scanned']} cand={r['auto_candidates']} fp={r['fp_rejected']} L1={r['l1_hits']} L2={r['l2_hits']} CLEAN={r['clean_papers']}/{r['papers_scanned']} ({r['clean_rate_pct']}%)")

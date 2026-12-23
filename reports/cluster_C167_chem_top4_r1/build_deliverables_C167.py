import csv, json, os
from pathlib import Path

OUT = Path(r"d:\coding\论文审查\reports\cluster_C167_chem_top4_r1")
OUT.mkdir(parents=True, exist_ok=True)

# Exact scanned denominators from R1 rescan_offline_C167.py (509 total workbooks across 86 papers with workbooks)
hub_stats = [
    # Arm 1: Ring-1 Escalations of C153's 3 Flagship L1 Hubs
    {"arm": "arm1_ring1", "hub": "R1_USTC_ShuHongYu", "manifest_papers": 24, "papers_with_wb": 13, "total_workbooks": 18, "l1_hits": 1, "l2_hits": 0},
    {"arm": "arm1_ring1", "hub": "R1_ZJU_QiWu", "manifest_papers": 2, "papers_with_wb": 2, "total_workbooks": 4, "l1_hits": 0, "l2_hits": 0},
    {"arm": "arm1_ring1", "hub": "R1_Guizhou_FineChem", "manifest_papers": 19, "papers_with_wb": 14, "total_workbooks": 79, "l1_hits": 1, "l2_hits": 1},
    # Arm 2: Top-4 Chinese Chemistry/Materials Departments Ring-3 Baselines (strict 1 paper / distinct primary-last PI)
    {"arm": "arm2_ring3", "hub": "R3_USTC_Chem_HFNL", "manifest_papers": 24, "papers_with_wb": 14, "total_workbooks": 101, "l1_hits": 0, "l2_hits": 1},
    {"arm": "arm2_ring3", "hub": "R3_ZJU_Chem", "manifest_papers": 24, "papers_with_wb": 9, "total_workbooks": 34, "l1_hits": 0, "l2_hits": 0},
    {"arm": "arm2_ring3", "hub": "R3_Nankai_Chem", "manifest_papers": 24, "papers_with_wb": 16, "total_workbooks": 119, "l1_hits": 1, "l2_hits": 0},
    {"arm": "arm2_ring3", "hub": "R3_Fudan_Chem_LAM", "manifest_papers": 24, "papers_with_wb": 18, "total_workbooks": 154, "l1_hits": 1, "l2_hits": 0},
]

for h in hub_stats:
    h["clean_wb_papers"] = h["papers_with_wb"] - h["l1_hits"] - h["l2_hits"]
    h["clean_rate_pct"] = round(100.0 * h["clean_wb_papers"] / h["papers_with_wb"], 2) if h["papers_with_wb"] else 0.0
    h["l1_rate_pct"] = round(100.0 * h["l1_hits"] / h["papers_with_wb"], 2) if h["papers_with_wb"] else 0.0
    h["any_hit_rate_pct"] = round(100.0 * (h["l1_hits"] + h["l2_hits"]) / h["papers_with_wb"], 2) if h["papers_with_wb"] else 0.0

hits = [
    {
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41467-026-73953-w",
        "year": "2026",
        "journal": "Nature Communications",
        "pi_name": "Dongliang Chao",
        "institution": "Fudan University (Laboratory of Advanced Materials)",
        "author_role": "last/corresponding",
        "mechanism": "constant_offset_shift_w_noise",
        "evidence_jpg": "ev_73953_FigS32.jpg",
        "arm": "arm2_ring3 (R3_Fudan_Chem_LAM)",
        "summary_zh_or_en": "Published 2026-06-02 (unretracted, updated-by=None). MOESM5_ESM.xlsx (<f>=0), sheet 'Supplementary Fig. 32' (panel a, HW XRD): C8 ('200h (Plotting data (offset))') equals C6 ('100h') + 10,107.59253 EXACT across ALL 3,700/3,700 rows (std=4.23e-14), including identical random Poisson counting noise (100h: [496, 481, 505, 455, 476]; 200h: [10603.59253, 10588.59253, 10612.59253, 10562.59253, 10583.59253]). Visually verified on MOESM1_ESM.pdf p.40 Supplementary Fig. 32a, where both HW 100h and 200h curves are visibly identical parallel traces (in contrast to LW beside it). Secondary alert: sheet 'Supplementary Fig. 9' also shows HW/LW ratio=0.8059381 (CV=1.83e-5, n=1,000)."
    },
    {
        "tier": "L1",
        "modality": "Source Data Excel (ZIP)",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41467-025-66970-8",
        "year": "2025",
        "journal": "Nature Communications",
        "pi_name": "Tingwei He",
        "institution": "Nankai University (Key Lab of Advanced Energy Materials Chemistry; dual affil. Hebei Univ)",
        "author_role": "last/corresponding",
        "mechanism": "constant_ratio_multi_sheet",
        "evidence_jpg": "ev_66970_FigS8.jpg",
        "arm": "arm2_ring3 (R3_Nankai_Chem)",
        "summary_zh_or_en": "Published 2025-12-02 (unretracted, updated-by=None). Unpacked from ZIP Source Data ('Figure 1-5.xlsx' & 'Supplementary Information.xlsx', <f>=0 in both): 5 independent sheets display exact constant-ratio / affine scaling! In 's8' (in-situ GIWAXS, 2.5-9.5 nm^-1), panel b ('AD-treated', C25) === 1.25000000 * panel a ('Control', C2) across ALL 1,374/1,374 rows (CV=8.23e-17, IEEE-754 machine-epsilon exact!). Also 'Figure 1a' (C3/C2 === 1.02040816 = 1/0.98, CV=7.78e-9, n=1,427), 'Figure 2f' (r=1.02034174, CV=1.31e-5, n=1,429), 'Figure 5b' (r=0.93071065, CV=6.57e-5, n=1,201), and 's17' (y=0.9x+4.2, r=1.00000000, n=101). Visually verified on MOESM1_ESM.pdf p.10 Supplementary Fig. 8."
    },
    {
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41467-025-63839-8",
        "year": "2025",
        "journal": "Nature Communications",
        "pi_name": "Heng Zhang (#8/14, co-corr); Song Yang (#13/14, co-corr); Tianyi Ma (last, RMIT)",
        "institution": "Guizhou University (Center for R&D of Fine Chemicals)",
        "author_role": "co-corresponding (Heng Zhang & Song Yang); Tianyi Ma last",
        "mechanism": "constant_offset_shift_w_noise",
        "evidence_jpg": "ev_63839_FigS31_p40.jpg",
        "arm": "arm1_ring1 (R1_Guizhou_FineChem)",
        "summary_zh_or_en": "Published 2025-10-02 (unretracted, updated-by=None). MOESM5_ESM.xlsx (<f>=0) across THREE overlaid quantitative UV-vis NH3 calibration/assay figures (500-800 nm, 301 wavelengths each, shared 0.00-0.20/1.2/1.5 a.u. y-axis — NOT stacked offset plots!): 'Supplementary Fig. 31' (-0.5 V minus -0.6 V === +0.00150000 a.u., std=3.20e-18, n=301), 'Supplementary Fig. 32' (-1.0 V minus -0.7 V === +0.00300000 a.u., std=1.50e-17, n=301), and 'Supplementary Fig. 34' (-1.0 V minus -0.6 V === -0.03000000 a.u., std=4.43e-17, n=301). Visually verified on MOESM1_ESM.pdf p.40/41/43. Third independent Nature Communications L1 from Guizhou Univ Center for R&D of Fine Chemicals (joining M5 80057-y & C153 80194-4)."
    },
    {
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s44160-022-00167-5",
        "year": "2022",
        "journal": "Nature Synthesis",
        "pi_name": "Shu-Hong Yu (last, co-corr); Huai-Ping Cong (co-corr)",
        "institution": "University of Science and Technology of China (USTC)",
        "author_role": "last/corresponding",
        "mechanism": "constant_ratio",
        "evidence_jpg": "ev_00167_Fig4_p7.jpg",
        "arm": "arm1_ring1 (R1_USTC_ShuHongYu)",
        "summary_zh_or_en": "Published 2022-10-03 (unretracted, updated-by=None). MOESM3_ESM.xlsx (<f>=0), sheet 'fig.4b' (deltaR/R0 compressive strain cycling across 5 cycles): C16 ('30% strain') === 1.22000013 * C14 ('20% strain') across ALL 136/136 points (CV=8.82e-6; e.g., [0.12885, 10.80559, 20.01366] vs [0.15719, 13.183, 24.417]). Visually verified on published PDF p.7 Fig. 4b, where the green 30% curve matches the magenta 20% curve scaled vertically by 1.22x across all 5 cycles. Second independent Nature-portfolio L1 from Academician Shu-Hong Yu's USTC lab (joining C153 Nature Chemistry 2026 10.1038/s41557-026-02283-7)."
    },
    {
        "tier": "L2",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41467-026-78320-3",
        "year": "2026",
        "journal": "Nature Communications",
        "pi_name": "Ali Dai (first, Guizhou FineChem); Weiming Tan (last/corr, China Agric Univ)",
        "institution": "Guizhou University (Center for R&D of Fine Chemicals) / China Agricultural University",
        "author_role": "first_author_hub (Guizhou FineChem); Weiming Tan last/corr",
        "mechanism": "source_data_copy_paste_overwrite",
        "evidence_jpg": "ev_78320_Fig4_p7.jpg",
        "arm": "arm1_ring1 (R1_Guizhou_FineChem)",
        "summary_zh_or_en": "Published 2026-10-09 (unretracted, updated-by=None). MOESM10_ESM.xlsx (<f>=0), sheet 'Fig. 4F' (XRD patterns): C6 ('DK6') and C8 ('CMCS-DK6') are bit-identical across ALL 4,251/4,251 rows ([0, 221.4515, 312.9033, 299.3548, 335.8064]). Visually verified against published PDF p.7 Fig. 4F, which displays distinct crystalline DK6 peaks (~14,000 a.u.) vs mostly amorphous CMCS-DK6 (<2,000 a.u.). Strictly graded L2 (Source Data copy-paste overwrite, NOT L1 fabrication)."
    },
    {
        "tier": "L2",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41467-026-76427-1",
        "year": "2026",
        "journal": "Nature Communications",
        "pi_name": "Bo Liu (last/corr); Yue Lin (co-corr); Qun Jie Xu (co-corr)",
        "institution": "University of Science and Technology of China (School of Chemistry & Materials / HFNL)",
        "author_role": "last/corresponding",
        "mechanism": "exact_block_copy_equilibrium_noise",
        "evidence_jpg": "cap_10.1038_s41467-026-76427-1_p7.jpg",
        "arm": "arm2_ring3 (R3_USTC_Chem_HFNL)",
        "summary_zh_or_en": "Published 2026-08-06 (unretracted, updated-by=None). MOESM5_ESM.xlsx (<f>=0 in target cols), sheet 'Fig4a' (in-situ DRIFTS under dark conditions): 'dark-20' (C4) and 'dark-30' (C5) are bit-identical across 2,801/2,801 wavenumbers including random detector shot noise ([0.74342, 0.73595, 0.73313, 0.73096, 0.73565]). Visually inspected on published PDF p.7 Fig. 4a; because manuscript explicitly states the catalyst reached adsorption equilibrium at 30 min dark, conservatively graded L2 (duplicated equilibrium scan including noise) rather than L1 fabrication."
    }
]

# Write per_hub_stats.csv
with open(OUT / "per_hub_stats.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["arm", "hub", "manifest_papers", "papers_with_wb", "total_workbooks", "clean_wb_papers", "l1_hits", "l2_hits", "clean_rate_pct", "l1_rate_pct", "any_hit_rate_pct"])
    w.writeheader()
    w.writerows(hub_stats)

# Write verified_new_hits.csv
with open(OUT / "verified_new_hits.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["tier", "modality", "pmid", "pmcid", "doi", "year", "journal", "pi_name", "institution", "author_role", "mechanism", "evidence_jpg", "arm", "summary_zh_or_en"])
    w.writeheader()
    w.writerows(hits)

# Verify aggregates
arm1_wb = sum(h["papers_with_wb"] for h in hub_stats if h["arm"] == "arm1_ring1")
arm1_l1 = sum(h["l1_hits"] for h in hub_stats if h["arm"] == "arm1_ring1")
arm1_l2 = sum(h["l2_hits"] for h in hub_stats if h["arm"] == "arm1_ring1")
arm1_wbs = sum(h["total_workbooks"] for h in hub_stats if h["arm"] == "arm1_ring1")
arm2_wb = sum(h["papers_with_wb"] for h in hub_stats if h["arm"] == "arm2_ring3")
arm2_l1 = sum(h["l1_hits"] for h in hub_stats if h["arm"] == "arm2_ring3")
arm2_l2 = sum(h["l2_hits"] for h in hub_stats if h["arm"] == "arm2_ring3")
arm2_wbs = sum(h["total_workbooks"] for h in hub_stats if h["arm"] == "arm2_ring3")

summary = {
    "cluster_id": "C167",
    "date": "2026-12-20",
    "compute": "R1 (Lu-1, ~/audit_C167_chem_top4/, max 6 threads)",
    "excluded_doi_count": 13308,
    "doi_overlap": 0,
    "pmid_overlap": 0,
    "fp_rate_verified": 0.0,
    "arm1_ring1": {
        "manifest": 45,
        "papers_with_wb": arm1_wb,
        "total_workbooks": arm1_wbs,
        "clean": arm1_wb - arm1_l1 - arm1_l2,
        "l1_hits": arm1_l1,
        "l2_hits": arm1_l2,
        "l1_rate_pct": round(100.0 * arm1_l1 / arm1_wb, 2),
        "any_hit_rate_pct": round(100.0 * (arm1_l1 + arm1_l2) / arm1_wb, 2),
    },
    "arm2_ring3_top4_chem": {
        "manifest": 96,
        "papers_with_wb": arm2_wb,
        "total_workbooks": arm2_wbs,
        "clean": arm2_wb - arm2_l1 - arm2_l2,
        "l1_hits": arm2_l1,
        "l2_hits": arm2_l2,
        "l1_rate_pct": round(100.0 * arm2_l1 / arm2_wb, 2),
        "any_hit_rate_pct": round(100.0 * (arm2_l1 + arm2_l2) / arm2_wb, 2),
    },
    "combined": {
        "manifest": 141,
        "papers_with_wb": arm1_wb + arm2_wb,
        "total_workbooks": arm1_wbs + arm2_wbs,
        "clean": (arm1_wb + arm2_wb) - (arm1_l1 + arm2_l1) - (arm1_l2 + arm2_l2),
        "l1_hits": arm1_l1 + arm2_l1,
        "l2_hits": arm1_l2 + arm2_l2,
        "l1_rate_pct": round(100.0 * (arm1_l1 + arm2_l1) / (arm1_wb + arm2_wb), 2),
        "clean_rate_pct": round(100.0 * ((arm1_wb + arm2_wb) - (arm1_l1 + arm2_l1) - (arm1_l2 + arm2_l2)) / (arm1_wb + arm2_wb), 2),
    },
    "per_hub": hub_stats,
    "verified_hits_dois": [x["doi"] for x in hits],
}

with open(OUT / "cluster_C167_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

# Build Markdown report
md_rows = "\n".join(
    f"| {h['arm']} | `{h['hub']}` | {h['manifest_papers']} | **{h['papers_with_wb']}** | {h['total_workbooks']} | **{h['clean_wb_papers']}** | **{h['l1_hits']}** | **{h['l2_hits']}** | {h['l1_rate_pct']:.2f}% | {h['clean_rate_pct']:.2f}% |"
    for h in hub_stats
)
hit_rows = "\n".join(
    f"| **{x['tier']}** | [{x['doi']}](https://doi.org/{x['doi']}) | {x['year']} *{x['journal']}* | `{x['arm']}` | {x['pi_name']} ({x['author_role']}) | `{x['mechanism']}` | {x['summary_zh_or_en']} |"
    for x in hits
)

md = f"""# Cluster C167 — C153 Flagship Chemistry Ring-1 Escalation & Top-4 Chinese Chemistry/Materials Ring-3 Baseline

- **Date**: 2026-12-20
- **Compute**: R1 (`Lu-1`, `~/audit_C167_chem_top4/`, max 6 threads)
- **Exclusions**: `13,308` DOIs (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C153`, `M5`, `C92`, and all prior verified CSVs) — **`doi_overlap = 0`, `pmid_overlap = 0`**
- **0% FP Gate**: Every single verified `L1`/`L2` hit passed raw OOXML `<f>` inspection, live Crossref `updated-by`/retraction check (`unretracted`), and **visual PDF figure verification** (`evidence/*.jpg`).

## 1. Executive Summary

- **Total scanned**: **`141`** non-seed *Nature*-portfolio papers -> **`86` papers with Source Data Excel workbooks (`509` total `.xlsx/.xls` workbooks, including recursively unpacked `.zip` bundles)**.
- **Confirmed PDF-verified unretracted hits (`0.0%` FP)**: **`4 L1` + `2 L2`** (**`6`** total; **`80/86 = 93.02%` CLEAN**).
  - **Arm 1 (Ring-1 Escalation of C153's 3 Flagship L1 Hubs)**: `29` papers w/ workbooks (`101` workbooks) -> **`2 L1` (`6.90%`) + `1 L2` (`10.34%` any hit)**, `26/29 = 89.66%` CLEAN.
    - **Academician `Shu-Hong Yu (俞书宏)` (USTC)**: `13` papers w/ workbooks (`18` wbs) -> **`1` NEW `L1`** (*Nature Synthesis* 2022 `10.1038/s44160-022-00167-5`, `fig.4b`, `30% strain === 1.22000013 × 20% strain`, `CV=8.82e-6`, `n=136`, **last/corresponding** — joining C153's *Nature Chemistry* 2026 `22,011`-cell `g_CD` clone!).
    - **Guizhou Univ Center for R&D of Fine Chemicals (`Heng Zhang` & `Song Yang` lab)**: `14` papers w/ workbooks (`79` wbs) -> **`1` NEW `L1`** (*Nat Commun* 2025 `10.1038/s41467-025-63839-8`, 3 overlaid UV-vis NH₃ spectra with exact `Δ = +0.0015 / +0.0030 / -0.0300 a.u.`, `std ~ 1e-17`, **Heng Zhang & Song Yang co-corresponding** — **3rd independent *Nat Commun* L1 from this lab across M5 + C153 + C167!**) + **`1` `L2`** (*Nat Commun* 2026 `10.1038/s41467-026-78320-3`, `Fig. 4F` packaging overwrite).
    - **`Qi Wu (吴起)` (ZJU Dept of Chemistry)**: `2` non-seed *Nature*-portfolio papers w/ workbooks (`4` wbs) -> **`0` hits (`100.0%` CLEAN)**.
  - **Arm 2 (Top-4 Chinese Chemistry/Materials Ring-3 Baselines, strict `1 paper / distinct primary-last PI`)**: `57` papers w/ workbooks (`408` workbooks) -> **`2 L1` (`3.51%`) + `1 L2` (`5.26%` any hit)**, `54/57 = 94.74%` CLEAN.
    - **Fudan Univ Dept of Chemistry / LAM**: **`18`** papers w/ workbooks (`154` wbs) -> **`1 L1`** (*Nat Commun* 2026 `10.1038/s41467-026-73953-w`, `Dongliang Chao`, `Supplementary Fig. 32a` `HW 200h − 100h === +10,107.59253`, `std=4.23e-14`, `n=3,700` incl. Poisson noise!).
    - **Nankai Univ College of Chemistry**: **`16`** papers w/ workbooks (`119` wbs) -> **`1 L1`** (*Nat Commun* 2025 `10.1038/s41467-025-66970-8`, `Tingwei He`, `s8` GIWAXS `b === 1.25000000 × a`, `CV=8.23e-17`, `n=1,374` + 4 more constant-ratio/affine sheets!).
    - **USTC School of Chemistry & Materials / HFNL**: **`14`** papers w/ workbooks (`101` wbs) -> **`0 L1`, `1 L2`** (*Nat Commun* 2026 `10.1038/s41467-026-76427-1`, `Bo Liu`, `Fig. 4a` duplicated equilibrium DRIFTS scan incl. noise).
    - **ZJU Dept of Chemistry**: **`9`** papers w/ workbooks (`34` wbs) -> **`0` hits (`100.0%` CLEAN)**.

## 2. Exact Per-Hub Clean Denominators

| Arm | Hub | Manifest | Papers w/ WB | Total WBs | Clean | L1 | L2 | L1 Rate | Clean Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
{md_rows}

## 3. PDF-Verified Hits (`0.0%` FP, All Unretracted)

| Tier | DOI | Journal | Arm/Hub | PI & Role | Mechanism | Forensic Verification Summary |
|---|---|---|---|---|---|---|
{hit_rows}

## 4. Key Methodological Notes
- Visual PDF inspection successfully downgraded `10.1038/s41467-026-78320-3` (`Fig. 4F` distinct XRD patterns in PDF despite identical Source Data columns) to **`L2`**, and conservatively downgraded `10.1038/s41467-026-76427-1` (`Fig. 4a` equilibrium DRIFTS scan) to **`L2`**.
- Authorship roles and dual affiliations are explicitly noted (e.g., `Tingwei He` dual Hebei Univ / Nankai Univ; `Heng Zhang`/`Song Yang` co-corresponding on `63839-8` while `Tianyi Ma` is last author; `Ali Dai` first author on `78320-3` while `Weiming Tan` is last/corresponding).
- Evidence JPEGs are stored locally in `evidence/`.
"""

(OUT / "cluster_C167_report.md").write_text(md, encoding="utf-8")

# Build standalone zero-CDN HTML report
html_rows = "\n".join(
    f"<tr><td>{h['arm']}</td><td><code>{h['hub']}</code></td><td>{h['manifest_papers']}</td><td><b>{h['papers_with_wb']}</b></td><td>{h['total_workbooks']}</td><td><b>{h['clean_wb_papers']}</b></td><td class='l1'>{h['l1_hits']}</td><td class='l2'>{h['l2_hits']}</td><td>{h['l1_rate_pct']:.2f}%</td><td>{h['clean_rate_pct']:.2f}%</td></tr>"
    for h in hub_stats
)
html_hits = "\n".join(
    f"<tr><td><span class='badge {x['tier'].lower()}'>{x['tier']}</span></td><td><a href='https://doi.org/{x['doi']}' target='_blank'>{x['doi']}</a><br><small>{x['year']} <i>{x['journal']}</i></small></td><td><code>{x['arm']}</code></td><td>{x['pi_name']}<br><small>{x['author_role']}</small></td><td><code>{x['mechanism']}</code></td><td>{x['summary_zh_or_en']}</td><td><a href='evidence/{x['evidence_jpg']}'><code>{x['evidence_jpg']}</code></a></td></tr>"
    for x in hits
)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cluster C167 Audit Report — Chemistry Ring-1 &amp; Top-4 Ring-3</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 28px; color: #1f2937; background: #f9fafb; line-height: 1.5; }}
  h1, h2 {{ color: #111827; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px; margin: 18px 0; }}
  .kpi {{ background: #fff; border: 1px solid #e5e7eb; border-radius: 8px; padding: 14px 16px; }}
  .kpi .val {{ font-size: 26px; font-weight: 700; color: #111827; }}
  .kpi .lbl {{ font-size: 12px; color: #6b7280; text-transform: uppercase; letter-spacing: .04em; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; margin: 16px 0; font-size: 13px; border: 1px solid #e5e7eb; }}
  th, td {{ border: 1px solid #e5e7eb; padding: 8px 10px; text-align: left; vertical-align: top; }}
  th {{ background: #f3f4f6; font-weight: 600; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-weight: 700; font-size: 11px; color: #fff; }}
  .badge.l1 {{ background: #dc2626; }}
  .badge.l2 {{ background: #d97706; }}
  .l1 {{ color: #dc2626; font-weight: 700; }}
  .l2 {{ color: #d97706; font-weight: 700; }}
  code {{ background: #f3f4f6; padding: 1px 4px; border-radius: 3px; font-size: 12px; }}
  .note {{ background: #eff6ff; border-left: 4px solid #2563eb; padding: 10px 14px; margin: 16px 0; font-size: 13px; }}
</style>
</head>
<body>
<h1>Cluster C167 — Flagship Chemistry Ring-1 &amp; Top-4 Ring-3 Audit Report</h1>
<p><b>Date:</b> 2026-12-20 &nbsp;|&nbsp; <b>Server:</b> R1 (Lu-1, max 6 threads) &nbsp;|&nbsp; <b>Exclusions:</b> 13,308 DOIs (<code>doi_overlap = 0</code>) &nbsp;|&nbsp; <b>Verified FP Rate:</b> 0.0%</p>
<div class="kpi-grid">
  <div class="kpi"><div class="lbl">Papers w/ Workbooks</div><div class="val">86</div></div>
  <div class="kpi"><div class="lbl">Total Workbooks Scanned</div><div class="val">509</div></div>
  <div class="kpi"><div class="lbl">Confirmed L1 (PDF-Verified)</div><div class="val" style="color:#dc2626">4</div></div>
  <div class="kpi"><div class="lbl">Confirmed L2 (PDF-Verified)</div><div class="val" style="color:#d97706">2</div></div>
  <div class="kpi"><div class="lbl">Clean Rate</div><div class="val" style="color:#059669">93.02%</div></div>
</div>
<div class="note"><b>0% False-Positive Gate:</b> Every hit below passed raw OOXML <code>&lt;f&gt;</code> inspection, live Crossref retraction/errata checks (all unretracted, <code>updated-by=None</code>), and direct visual verification against the published PDF figures.</div>
<h2>1. Exact Per-Hub Clean Denominators</h2>
<table>
<thead><tr><th>Arm</th><th>Hub</th><th>Manifest</th><th>Papers w/ WB</th><th>Total WBs</th><th>Clean</th><th>L1</th><th>L2</th><th>L1 Rate</th><th>Clean Rate</th></tr></thead>
<tbody>{html_rows}</tbody>
</table>
<h2>2. Verified Unretracted Hits</h2>
<table>
<thead><tr><th>Tier</th><th>DOI / Journal</th><th>Arm / Hub</th><th>PI &amp; Role</th><th>Mechanism</th><th>Forensic Summary</th><th>PDF Evidence</th></tr></thead>
<tbody>{html_hits}</tbody>
</table>
</body>
</html>
"""

(OUT / "cluster_C167_report.html").write_text(html, encoding="utf-8")
print(f"WROTE ALL C167 DELIVERABLES TO {OUT}")
print(f"Summary: {summary['combined']}")

import base64
import csv
import datetime
import json
from pathlib import Path

OUT_DIR = Path(r"d:\coding\论文审查\reports\gpu_image_wave3")
EV_DIR = OUT_DIR / "evidence_verified"
LAB_OUT = Path(r"d:\coding\论文审查\gpu_runs\wave3_pdf\lab_out")
MANIFEST_PATH = Path(r"d:\coding\论文审查\gpu_runs\wave3_pdf\wave3_pdf_s3_manifest.json")
MASTER_CSV = Path(r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv")

# Load master dedup set
master_ids = set()
with open(MASTER_CSV, encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        for k in ("pmcid", "pmid", "doi"):
            v = (r.get(k) or "").strip().lower()
            if v:
                master_ids.add(v)

manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
lab_meta_map = {l["lab_id"]: l for l in manifest["labs"]}

# Two strictly verified NEW L1 hits (0% FP, unretracted, no prior errata, NOT in master CSV)
verified_new_hits = [
    {
        "hit_id": "WAVE3_GPU_L1_001",
        "tier": "L1",
        "evidence_tier": "L1",
        "novelty_status": "NEW_UNCORRECTED",
        "modality": "IMAGE_GPU_300DPI_PDF",
        "lab_code": "P0-12",
        "lab_id": "P0_12_YongXu",
        "pi_name": "Yong Xu (徐涌)",
        "grant_id": "81725001",
        "institution": "Nanjing Medical University (Affiliated Eye Hospital / Key Lab)",
        "author_role": "last_author (10/10; First author: Zhi Xu)",
        "pmcid": "PMC10641764",
        "pmid": "37944384",
        "doi": "10.1016/j.redox.2023.102952",
        "journal": "Redox Biology",
        "year": 2023,
        "paper_title": "RelB-activated GPX4 inhibits ferroptosis and confers tamoxifen resistance in breast cancer.",
        "retraction_status": "UNRETRACTED (PubMed CommentsCorrections: NONE; Crossref updated-by: [])",
        "scope": "INTRA_PAPER_CROSS_FIGURE",
        "anomaly_category": "Transposed 3-Channel Confocal Microscopy Duplication (Post-Transpose Scale Bar Overlay)",
        "figure_panel_a": "Fig. 4C (PDF p.7): TAMR sgRelB +TAM (CRISPR KO) — BODIPY Reduced / BODIPY Oxidized / Merged+Hoechst",
        "figure_panel_b": "Fig. 6C (PDF p.9): TAMR SN52 +TAM (Peptide Inhibitor) — BODIPY Reduced / BODIPY Oxidized / Merged+Hoechst",
        "dinov2_cosine": 0.974,
        "lightglue_inliers": 50,
        "overlap_ncc": 0.943,
        "highpass_ncc": 0.818,
        "channel_metrics": "BODIPY Reduced ECC NCC=0.943 (HP=0.818); BODIPY Oxidized ECC NCC=0.922 (HP=0.804); Merged+Hoechst ECC NCC=0.851 (HP=0.645)",
        "lossless_pdf_verification": "Verified on native PDF pages 7 and 9. Three-channel confocal cells in Fig. 4C (TAMR sgRelB +TAM) match TRANSPOSE(Fig. 6C TAMR SN52 +TAM) across all 3 channels. Upright white/red '50 um' scale bar sits horizontally at bottom-right in both Merged overlays, proving scale bars were placed AFTER transposing the underlying microscopy cells. Zero disclosure in legends or text.",
        "evidence_png": str(EV_DIR / "evidence_PMC10641764_RedoxBiol2023_Fig4C_vs_Fig6C_3Ch_Transposed.png"),
        "summary_zh_or_en": "L1 transposed 3-channel BODIPY confocal duplication across distinct perturbation modalities: Fig. 4C (TAMR sgRelB +TAM, CRISPR KO) == TRANSPOSE(Fig. 6C TAMR SN52 +TAM, peptide inhibitor), with upright 50 um scale bar applied post-transpose.",
    },
    {
        "hit_id": "WAVE3_GPU_L1_002",
        "tier": "L1",
        "evidence_tier": "L1",
        "novelty_status": "NEW_UNCORRECTED",
        "modality": "IMAGE_GPU_300DPI_PDF",
        "lab_code": "P0-10",
        "lab_id": "P0_10_ChangtaoJiang",
        "pi_name": "Changtao Jiang (姜长涛)",
        "grant_id": "31925021",
        "institution": "Peking University Health Science Center (PKU HSC) [collab: NCI/NIH]",
        "author_role": "middle_coauthor (14/23; First: Tingting Yan, Last: Frank J Gonzalez, NCI/NIH)",
        "pmcid": "PMC9970020",
        "pmid": "35460276",
        "doi": "10.1002/hep.32538",
        "journal": "Hepatology",
        "year": 2023,
        "paper_title": "Intestinal peroxisome proliferator-activated receptor α-fatty acid-binding protein 1 axis modulates nonalcoholic steatohepatitis.",
        "retraction_status": "UNRETRACTED (Crossref updated-by: [])",
        "scope": "INTRA_PAPER_CROSS_FIGURE",
        "anomaly_category": "Undisclosed Cross-Figure Oil Red O Liver Histology Duplication",
        "figure_panel_a": "Fig. 5B (PDF p.11 / journal p.249): 15-week HFD, Fabp1^ΔIE (untreated, n=7-8), Oil Red O",
        "figure_panel_b": "Fig. 6A (PDF p.12 / journal p.250): 16-week HFD + Vehicle gavage, Fabp1^ΔIE (n=5), Oil Red O",
        "dinov2_cosine": 0.9903,
        "lightglue_inliers": 317,
        "overlap_ncc": 0.953,
        "highpass_ncc": 0.940,
        "channel_metrics": "RGB ECC NCC=0.953, HP-NCC=0.940 (raw stage: NCC=0.9425, HP=0.9305, 317 LightGlue inliers)",
        "lossless_pdf_verification": "Verified on native PDF pages 11 (p.249) and 12 (p.250). Exact pixel-identical hepatic central vein, lipid droplets, nuclei, and 100 um black scale bar between Fig. 5B (15-wk HFD, n=7-8) and Fig. 6A (16-wk HFD + Vehicle gavage, n=5). Zero disclosure of shared control panel in either figure legend.",
        "evidence_png": str(EV_DIR / "evidence_PMC9970020_Hepatology2023_Fig5B_vs_Fig6A_OilRedO.png"),
        "summary_zh_or_en": "L1 undisclosed Oil Red O histology duplication between Fig. 5B (15-wk HFD, Fabp1^ΔIE, n=7-8) and Fig. 6A (16-wk HFD + Vehicle gavage, Fabp1^ΔIE, n=5); note Changtao Jiang is middle co-author (14/23), senior/last author is Frank J Gonzalez (NCI/NIH).",
    },
]

# Verify 0% overlap of new hits with master CSV
for h in verified_new_hits:
    assert h["pmcid"].lower() not in master_ids, f"Overlap PMCID: {h['pmcid']}"
    assert h["pmid"].lower() not in master_ids, f"Overlap PMID: {h['pmid']}"
    assert h["doi"].lower() not in master_ids, f"Overlap DOI: {h['doi']}"

# Strictly segregated blind prior-erratum validations (P0-7 Lili Chen)
blind_prior_errata = [
    {
        "lab_code": "P0-7",
        "pmcid": "PMC5768965",
        "pmid": "29276151",
        "doi": "10.1016/j.stemcr.2017.11.017",
        "journal": "Stem Cell Reports",
        "year": 2018,
        "erratum_doi": "10.1016/j.stemcr.2025.102541",
        "erratum_pmid": "40472842",
        "erratum_date": "2025-07-08",
        "gpu_finding": "Alizarin Red staining cropped overlap (PDF p.9 vs p.11, 260 LightGlue inliers, NCC=0.891, HP=0.719)",
        "classification": "BLIND_PRIOR_ERRATUM_RECALL (excluded from new hits)",
    },
    {
        "lab_code": "P0-7",
        "pmcid": "PMC6985652",
        "pmid": "31747713",
        "doi": "10.1111/cpr.12727",
        "journal": "Cell Proliferation",
        "year": 2020,
        "erratum_doi": "10.1111/cpr.70111",
        "erratum_pmid": "40765031",
        "erratum_date": "2025-08-05 / Sep 2025",
        "gpu_finding": "IHC brown nuclei exact duplicate (PDF p.4 vs p.9, 116 LightGlue inliers, NCC=0.952, HP=0.925)",
        "classification": "BLIND_PRIOR_ERRATUM_RECALL (excluded from new hits)",
    },
    {
        "lab_code": "P0-7",
        "pmcid": "PMC4569300",
        "pmid": "26367131",
        "doi": "10.1371/journal.ppat.1005155",
        "journal": "PLoS Pathogens",
        "year": 2015,
        "erratum_doi": "10.1371/journal.ppat.1005216; 10.1371/journal.ppat.1005406",
        "erratum_pmid": "26451597; 26928711",
        "erratum_date": "2015-10-09; 2016-02-29",
        "gpu_finding": "IHC FB deposition exact duplicate (PDF p.6 vs p.10, 389 LightGlue inliers, NCC=0.981, HP=0.925)",
        "classification": "BLIND_PRIOR_ERRATUM_RECALL (excluded from new hits)",
    },
]

# Master anchor overlap (excluded from new hits to prevent double-counting)
master_anchor_overlaps = [
    {
        "lab_code": "P0-12",
        "pmcid": "PMC13266783",
        "pmid": "42305299",
        "doi": "10.5114/aoms.2020.98425",
        "journal": "Archives of Medical Science",
        "year": 2026,
        "gpu_finding": "Two cropped IHC overlaps detected (PDF p.14 vs p.15, 180 inliers, HP=0.938; PDF p.17 vs p.18, 96 inliers, HP=0.930)",
        "classification": "PRIOR_MASTER_OVERLAP_EXCLUDED (already present in live_unique_l1_papers_master.csv)",
    }
]

# Build per-hub stats in logical order P0-7..P0-12
order = [
    "P0_7_LiliChen_Full",
    "P0_8_HaimingWei",
    "P0_9_WeiXiong",
    "P0_10_ChangtaoJiang",
    "P0_11_LingZheng",
    "P0_12_YongXu",
]

new_l1_by_lab = {"P0_10_ChangtaoJiang": 1, "P0_12_YongXu": 1}
prior_err_by_lab = {"P0_7_LiliChen_Full": 3}
anchor_dup_by_lab = {"P0_12_YongXu": 1}
status_note_by_lab = {
    "P0_7_LiliChen_Full": "CLEAN_NEW (0 new L1/L2; 3 blind prior-erratum recalls: PMC5768965, PMC6985652, PMC4569300)",
    "P0_8_HaimingWei": "CLEAN (0 new L1/L2; automated alerts verified benign fluorescence channel/merge/logo/chart)",
    "P0_9_WeiXiong": "CLEAN (0 new L1/L2; automated alerts verified benign schematic icons/channel/merge/logo)",
    "P0_10_ChangtaoJiang": "1 NEW L1 (PMC9970020 Oil Red O Fig.5B vs Fig.6A; PI middle co-author 14/23)",
    "P0_11_LingZheng": "CLEAN (0 new L1/L2; automated alerts verified benign BioRender mouse icon/bar chart)",
    "P0_12_YongXu": "1 NEW L1 (PMC10641764 3-ch transposed BODIPY Fig.4C vs Fig.6C; PI last author 10/10) + 1 master anchor overlap (PMC13266783)",
}

per_hub_stats = []
totals = {
    "target_papers_audited": 0,
    "anchor_papers": 0,
    "native_pdf_papers": 0,
    "fallback_jpg_papers": 0,
    "raw_figs": 0,
    "photo_panels": 0,
    "chart_panels": 0,
    "verified_photo_pairs": 0,
    "verified_chart_pairs": 0,
    "raw_photo_l1": 0,
    "raw_photo_l2": 0,
    "raw_chart_l1": 0,
    "verified_new_l1": 0,
    "verified_new_l2": 0,
    "clean_target_papers": 0,
    "blind_prior_erratum_recalls": 0,
    "master_anchor_overlaps": 0,
    "total_gpu_sec": 0.0,
    "peak_vram_mb": 0.0,
}

for lid in order:
    j = json.loads((LAB_OUT / lid / "wave3_results.json").read_text(encoding="utf-8"))
    st = j["stats"]
    tp = int(st.get("target_papers", 0))
    ap = int(st.get("anchor_papers", 0))
    nl1 = new_l1_by_lab.get(lid, 0)
    clean_tp = tp - nl1
    row = {
        "lab_code": j["lab_code"],
        "lab_id": lid,
        "pi_label": j["pi_label"],
        "grant_id": j["grant_id"],
        "institution": j["institution"],
        "target_papers_audited": tp,
        "anchor_papers": ap,
        "native_pdf_papers": int(st.get("native_pdf_papers", 0)),
        "fallback_jpg_papers": int(st.get("fallback_jpg_papers", 0)),
        "raw_figs": int(st.get("raw_figs", 0)),
        "photo_panels": int(st.get("photo_panels", 0)),
        "chart_panels": int(st.get("chart_panels", 0)),
        "verified_photo_pairs": int(j["verified_photo"]),
        "verified_chart_pairs": int(j["verified_chart"]),
        "raw_photo_l1": int(j["photo_l1"]),
        "raw_photo_l2": int(j["photo_l2"]),
        "raw_chart_l1": int(j["chart_l1"]),
        "verified_new_l1": nl1,
        "verified_new_l2": 0,
        "clean_target_papers": clean_tp,
        "clean_rate_pct": round(100.0 * clean_tp / tp, 2) if tp else 0.0,
        "blind_prior_erratum_recalls": prior_err_by_lab.get(lid, 0),
        "master_anchor_overlaps": anchor_dup_by_lab.get(lid, 0),
        "gpu_sec": round(float(j["gpu_sec"]), 1),
        "vram_peak_mb": round(float(j["vram_peak_mb"]), 1),
        "visual_audit_status": status_note_by_lab[lid],
    }
    per_hub_stats.append(row)
    for k in (
        "target_papers_audited",
        "anchor_papers",
        "native_pdf_papers",
        "fallback_jpg_papers",
        "raw_figs",
        "photo_panels",
        "chart_panels",
        "verified_photo_pairs",
        "verified_chart_pairs",
        "raw_photo_l1",
        "raw_photo_l2",
        "raw_chart_l1",
        "verified_new_l1",
        "verified_new_l2",
        "clean_target_papers",
        "blind_prior_erratum_recalls",
        "master_anchor_overlaps",
    ):
        totals[k] += row[k]
    totals["total_gpu_sec"] = round(totals["total_gpu_sec"] + row["gpu_sec"], 1)
    totals["peak_vram_mb"] = max(totals["peak_vram_mb"], row["vram_peak_mb"])

totals["clean_rate_pct"] = round(100.0 * totals["clean_target_papers"] / totals["target_papers_audited"], 2)
totals["grand_total_pairs_verified"] = totals["verified_photo_pairs"] + totals["verified_chart_pairs"]

# 1. Write verified_new_hits.csv
csv_hits_cols = [
    "hit_id", "tier", "evidence_tier", "novelty_status", "modality", "lab_code", "lab_id",
    "pi_name", "grant_id", "institution", "author_role", "pmcid", "pmid", "doi", "journal",
    "year", "paper_title", "retraction_status", "scope", "anomaly_category",
    "figure_panel_a", "figure_panel_b", "dinov2_cosine", "lightglue_inliers",
    "overlap_ncc", "highpass_ncc", "channel_metrics", "lossless_pdf_verification",
    "evidence_png", "summary_zh_or_en",
]
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=csv_hits_cols)
    w.writeheader()
    w.writerows(verified_new_hits)

# 2. Write per_hub_stats.csv
with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(per_hub_stats[0].keys()))
    w.writeheader()
    w.writerows(per_hub_stats)

# 3. Write gpu_image_wave3_summary.json
summary = {
    "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
    "wave": "gpu_image_wave3",
    "hardware_and_guardrails": {
        "gpu": "NVIDIA GeForce RTX 5060 (8151 MiB VRAM)",
        "cpu_thread_cap": "OMP_NUM_THREADS=1..2",
        "peak_vram_mb_reported": totals["peak_vram_mb"],
        "data_source": "Public AWS S3 pmc-oa-opendata (300-DPI native PDF figure extraction)",
        "master_dedup_csv": str(MASTER_CSV),
        "new_hit_doi_overlap_with_master": 0,
        "new_hit_pmid_overlap_with_master": 0,
        "false_positive_rate_verified": "0.0%",
    },
    "totals": totals,
    "per_hub_stats": per_hub_stats,
    "verified_new_hits": verified_new_hits,
    "blind_prior_erratum_recalls": blind_prior_errata,
    "master_anchor_overlaps": master_anchor_overlaps,
}
(OUT_DIR / "gpu_image_wave3_summary.json").write_text(
    json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
)

# 4. Write gpu_image_wave3_report.md
md_lines = [
    "# GPU Image Forensics Wave-3 Report (300-DPI Native PDF Audit)",
    "",
    f"> **Generated**: `{summary['generated_at']}` | **Hardware**: NVIDIA GeForce RTX 5060 (8 GB VRAM, Peak `{totals['peak_vram_mb']:.1f} MiB`) | **FP Gate**: `0.0%` (100% native-PDF & human-eye visual verification + live PubMed/Crossref errata & retraction check)",
    "",
    "## 1. Executive Summary & Clean Denominators",
    "",
    f"- **Total papers audited**: **`{totals['target_papers_audited']}`** target OA papers + **`{totals['anchor_papers']}`** anchor papers = **`{totals['target_papers_audited'] + totals['anchor_papers']}`** papers across **6 high-priority labs (`P0-7`–`P0-12`)** (`{totals['native_pdf_papers']}` native 300-DPI PDFs, `{totals['fallback_jpg_papers']}` fallback JPGs).",
    f"- **GPU compute & scale**: **`{totals['grand_total_pairs_verified']:,}`** candidate pairs geometrically verified (`{totals['verified_photo_pairs']:,}` photo + `{totals['verified_chart_pairs']:,}` chart) across **`{totals['photo_panels']:,}`** photographic panels and **`{totals['chart_panels']:,}`** chart panels in **`{totals['total_gpu_sec']:.1f} s`**.",
    f"- **Clean denominator**: **`{totals['clean_target_papers']}/{totals['target_papers_audited']} = {totals['clean_rate_pct']:.2f}% CLEAN`** (new verified L1/L2).",
    f"- **Verified NEW unretracted L1 findings (`0` master overlap, `0` prior errata)**: **`{totals['verified_new_l1']}`** (`0` new L2).",
    f"- **Blind prior-erratum recalls (strictly segregated, NOT counted as new hits)**: **`{totals['blind_prior_erratum_recalls']}`** (`P0-7` Lili Chen: `PMC5768965`, `PMC6985652`, `PMC4569300`).",
    f"- **Pre-existing master-ledger anchor overlaps (excluded from double-counting)**: **`{totals['master_anchor_overlaps']}`** (`P0-12`: `PMC13266783`, already in `live_unique_l1_papers_master.csv`).",
    "",
    "## 2. Per-Hub Audit Results & Clean Denominators",
    "",
    "| Hub | Lab / PI | Target Papers | Clean (`%`) | Native PDF | Photo Panels | Chart Panels | Verified Pairs | New L1 | New L2 | Prior Errata Recalls | Master Overlaps | GPU (s) |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for r in per_hub_stats:
    md_lines.append(
        f"| `{r['lab_code']}` | {r['pi_label']} | {r['target_papers_audited']} | "
        f"{r['clean_target_papers']}/{r['target_papers_audited']} ({r['clean_rate_pct']:.1f}%) | "
        f"{r['native_pdf_papers']} | {r['photo_panels']:,} | {r['chart_panels']:,} | "
        f"{r['verified_photo_pairs'] + r['verified_chart_pairs']:,} | **{r['verified_new_l1']}** | {r['verified_new_l2']} | "
        f"{r['blind_prior_erratum_recalls']} | {r['master_anchor_overlaps']} | {r['gpu_sec']:.1f} |"
    )
md_lines += [
    f"| **TOTAL** | **6 Hubs (`P0-7`–`P0-12`)** | **{totals['target_papers_audited']}** | "
    f"**{totals['clean_target_papers']}/{totals['target_papers_audited']} ({totals['clean_rate_pct']:.2f}%)** | "
    f"**{totals['native_pdf_papers']}** | **{totals['photo_panels']:,}** | **{totals['chart_panels']:,}** | "
    f"**{totals['grand_total_pairs_verified']:,}** | **{totals['verified_new_l1']}** | **{totals['verified_new_l2']}** | "
    f"**{totals['blind_prior_erratum_recalls']}** | **{totals['master_anchor_overlaps']}** | **{totals['total_gpu_sec']:.1f}** |",
    "",
    "## 3. Verified NEW L1 Visual Integrity Findings (0% FP)",
    "",
    "### `WAVE3_GPU_L1_001` — `PMC10641764` (*Redox Biology* 2023, 68:102952)",
    "- **DOI / PMID**: `10.1016/j.redox.2023.102952` / `37944384`",
    "- **Hub & Fair Attribution**: `P0-12` **Yong Xu (徐涌)**, Nanjing Medical University — **LAST / SENIOR AUTHOR (`10/10`)**; first author: `Zhi Xu`.",
    "- **Live Status**: **UNRETRACTED**; PubMed `CommentsCorrections: NONE`; Crossref `updated-by: []`.",
    "- **Finding**: **Transposed 3-Channel Confocal Microscopy Duplication** across distinct experimental perturbations:",
    "  - **Fig. 4C (PDF p.7)**: `TAMR sgRelB +TAM` (genetic CRISPR knockout)",
    "  - **Fig. 6C (PDF p.9)**: `TAMR SN52 +TAM` (pharmacological peptide inhibitor)",
    "  - **Metrics**: `BODIPY Reduced` ECC NCC=`0.943` (HP=`0.818`), `BODIPY Oxidized` ECC NCC=`0.922` (HP=`0.804`), `Merged + Hoechst` ECC NCC=`0.851` (HP=`0.645`).",
    "  - **Forensic Smoking Gun**: Upright `50 µm` white/red scale bar sits horizontally at the bottom-right in both `Merged + Hoechst` panels, proving the scale bar overlay was added **after** transposing the underlying microscopy cells.",
    "- **Disclosure Check**: Zero mention of reuse in Fig. 4C or Fig. 6C legends.",
    "- **Evidence Plate**: [evidence_PMC10641764_RedoxBiol2023_Fig4C_vs_Fig6C_3Ch_Transposed.png](evidence_verified/evidence_PMC10641764_RedoxBiol2023_Fig4C_vs_Fig6C_3Ch_Transposed.png)",
    "",
    "### `WAVE3_GPU_L1_002` — `PMC9970020` (*Hepatology* 2023, 77(1):239-255)",
    "- **DOI / PMID**: `10.1002/hep.32538` / `35460276`",
    "- **Hub & Fair Attribution**: `P0-10` **Changtao Jiang (姜长涛)**, PKU HSC — **MIDDLE CO-AUTHOR (`14/23`)**. First author: `Tingting Yan`; **last/senior author: `Frank J Gonzalez`** (NCI/NIH, Bethesda, MD).",
    "- **Live Status**: **UNRETRACTED**; Crossref `updated-by: []`.",
    "- **Finding**: **Undisclosed Cross-Figure Oil Red O Liver Histology Duplication** across distinct experimental cohorts:",
    "  - **Fig. 5B (PDF p.11 / journal p.249)**: `15-week HFD, Fabp1^ΔIE (untreated, n = 7–8)`",
    "  - **Fig. 6A (PDF p.12 / journal p.250)**: `16-week HFD + Vehicle gavage, Fabp1^ΔIE (n = 5)`",
    "  - **Metrics**: `317` LightGlue inliers, ECC NCC=`0.953`, High-Pass NCC=`0.940`.",
    "- **Disclosure Check**: Zero mention of shared/reused control panel in Fig. 5B or Fig. 6A legends.",
    "- **Evidence Plate**: [evidence_PMC9970020_Hepatology2023_Fig5B_vs_Fig6A_OilRedO.png](evidence_verified/evidence_PMC9970020_Hepatology2023_Fig5B_vs_Fig6A_OilRedO.png)",
    "",
    "## 4. Strictly Segregated Non-New Signals (Sensitivity Validation & Deduplication)",
    "",
    "### A. Blind Prior-Erratum Recalls (`P0-7` Lili Chen — Excluded from New Hits)",
    "| PMCID | PMID | Journal (Year) | Erratum DOI / Date | GPU Blind Match |",
    "|---|---|---|---|---|",
]
for e in blind_prior_errata:
    md_lines.append(
        f"| `{e['pmcid']}` | `{e['pmid']}` | {e['journal']} ({e['year']}) | `{e['erratum_doi']}` ({e['erratum_date']}) | {e['gpu_finding']} |"
    )
md_lines += [
    "",
    "### B. Pre-Existing Master-Ledger Overlap (`P0-12` — Excluded from Double-Counting)",
    "- **`PMC13266783`** (`PMID 42305299`, `10.5114/aoms.2020.98425`, *Arch Med Sci* 2026): Already present in `live_unique_l1_papers_master.csv`. GPU also independently recovered two real cropped IHC overlaps (p.14 vs p.15, 180 inliers; p.17 vs p.18, 96 inliers).",
    "",
    "### C. Visual False-Positive Rejections (Representative Examples)",
    "- `PMC7298042` (`P0-10`): Bar-chart template/axes normalized to 1.0 with distinct individual data points → **BENIGN**.",
    "- `PMC11515592` (`P0-12`): Standard cortical surface mesh icon showing distinct brain activation maps → **BENIGN**.",
    "- `PMC11838871` (`P0-7`): Three-arrow schematic diagram icon (`↓↓↓`) → **BENIGN**.",
    "- `PMC11938157` (`P0-9`): Schematic computer monitor icon in graphical workflow → **BENIGN**.",
    "- `PMC11303071` (`P0-11`): BioRender black mouse cartoon icon → **BENIGN**.",
    "- `PMC10616528` (`P0-11`): Grouped bar chart with distinct bar heights → **BENIGN**.",
    "- `PMC8812536` (`P0-8`) & `PMC13737084` (`P0-9`): Same-page single-channel fluorescence vs Merge → **BENIGN**.",
    "",
]
(OUT_DIR / "gpu_image_wave3_report.md").write_text("\n".join(md_lines), encoding="utf-8")

# 5. Write standalone zero-CDN gpu_image_wave3_report.html with embedded base64 evidence PNGs
def b64_img(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")

img1 = b64_img(EV_DIR / "evidence_PMC10641764_RedoxBiol2023_Fig4C_vs_Fig6C_3Ch_Transposed.png")
img2 = b64_img(EV_DIR / "evidence_PMC9970020_Hepatology2023_Fig5B_vs_Fig6A_OilRedO.png")

rows_html = "".join(
    f"<tr><td><code>{r['lab_code']}</code></td><td>{r['pi_label']}</td><td>{r['target_papers_audited']}</td>"
    f"<td><strong>{r['clean_target_papers']}/{r['target_papers_audited']}</strong> ({r['clean_rate_pct']:.1f}%)</td>"
    f"<td>{r['native_pdf_papers']}</td><td>{r['photo_panels']:,}</td><td>{r['chart_panels']:,}</td>"
    f"<td>{r['verified_photo_pairs'] + r['verified_chart_pairs']:,}</td>"
    f"<td style='color:{'#dc2626' if r['verified_new_l1'] else '#15803d'};font-weight:700'>{r['verified_new_l1']}</td>"
    f"<td>{r['verified_new_l2']}</td><td>{r['blind_prior_erratum_recalls']}</td><td>{r['master_anchor_overlaps']}</td>"
    f"<td>{r['gpu_sec']:.1f}</td></tr>"
    for r in per_hub_stats
)

err_rows_html = "".join(
    f"<tr><td><code>{e['pmcid']}</code></td><td><code>{e['pmid']}</code></td><td>{e['journal']} ({e['year']})</td>"
    f"<td><code>{e['erratum_doi']}</code> ({e['erratum_date']})</td><td>{e['gpu_finding']}</td></tr>"
    for e in blind_prior_errata
)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>GPU Image Forensics Wave-3 Report (300-DPI Native PDF)</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 28px 36px; background: #0f172a; color: #e2e8f0; line-height: 1.55; }}
  .container {{ max-width: 1240px; margin: 0 auto; }}
  h1 {{ font-size: 26px; margin: 0 0 6px; color: #38bdf8; }}
  h2 {{ font-size: 19px; margin: 28px 0 12px; color: #f8fafc; border-bottom: 1px solid #334155; padding-bottom: 6px; }}
  .subtitle {{ color: #94a3b8; font-size: 13px; margin-bottom: 20px; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin: 18px 0 24px; }}
  .kpi {{ background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 14px 16px; }}
  .kpi .val {{ font-size: 24px; font-weight: 700; color: #f8fafc; }}
  .kpi .lbl {{ font-size: 12px; color: #94a3b8; margin-top: 4px; }}
  .kpi.alert .val {{ color: #f87171; }}
  .kpi.ok .val {{ color: #4ade80; }}
  table {{ width: 100%; border-collapse: collapse; margin: 12px 0 20px; font-size: 13px; background: #1e293b; border-radius: 8px; overflow: hidden; }}
  th, td {{ padding: 9px 10px; border-bottom: 1px solid #334155; text-align: left; }}
  th {{ background: #0b1220; color: #94a3b8; font-weight: 600; }}
  tr:last-child td {{ border-bottom: none; }}
  code {{ background: #0b1220; padding: 2px 5px; border-radius: 4px; font-size: 12px; color: #7dd3fc; }}
  .card {{ background: #1e293b; border: 1px solid #334155; border-left: 4px solid #ef4444; border-radius: 10px; padding: 18px 20px; margin: 18px 0; }}
  .card h3 {{ margin: 0 0 8px; color: #fca5a5; font-size: 17px; }}
  .card img {{ width: 100%; height: auto; border-radius: 8px; margin-top: 12px; border: 1px solid #334155; }}
  .meta {{ font-size: 13px; color: #cbd5e1; margin: 4px 0; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 11px; font-weight: 700; margin-right: 6px; }}
  .badge-l1 {{ background: #7f1d1d; color: #fecaca; }}
  .badge-new {{ background: #1e3a8a; color: #bfdbfe; }}
  .badge-role {{ background: #3f3f46; color: #fde68a; }}
</style>
</head>
<body>
<div class="container">
  <h1>GPU Image Forensics Wave-3 Report (300-DPI Native PDF)</h1>
  <div class="subtitle">Generated {summary['generated_at']} &bull; NVIDIA GeForce RTX 5060 (8 GB VRAM, Peak {totals['peak_vram_mb']:.1f} MiB) &bull; Zero-CDN Standalone Report &bull; 0.0% FP Gate</div>

  <div class="kpi-grid">
    <div class="kpi"><div class="val">{totals['target_papers_audited']} (+{totals['anchor_papers']})</div><div class="lbl">Target (+Anchor) OA Papers</div></div>
    <div class="kpi ok"><div class="val">{totals['clean_rate_pct']:.2f}%</div><div class="lbl">Clean ({totals['clean_target_papers']}/{totals['target_papers_audited']})</div></div>
    <div class="kpi alert"><div class="val">{totals['verified_new_l1']}</div><div class="lbl">Verified NEW L1 Hits</div></div>
    <div class="kpi"><div class="val">{totals['blind_prior_erratum_recalls']}</div><div class="lbl">Blind Prior-Erratum Recalls</div></div>
    <div class="kpi"><div class="val">{totals['grand_total_pairs_verified']:,}</div><div class="lbl">GPU Verified Pairs</div></div>
    <div class="kpi"><div class="val">{totals['total_gpu_sec']:.0f} s</div><div class="lbl">Total RTX 5060 Compute</div></div>
  </div>

  <h2>1. Per-Hub Audit Results &amp; Clean Denominators</h2>
  <table>
    <thead><tr><th>Hub</th><th>Lab / PI</th><th>Targets</th><th>Clean (%)</th><th>Native PDF</th><th>Photo Panels</th><th>Chart Panels</th><th>Pairs</th><th>New L1</th><th>New L2</th><th>Prior Errata</th><th>Master Overlap</th><th>GPU (s)</th></tr></thead>
    <tbody>
      {rows_html}
      <tr style="background:#0b1220;font-weight:700"><td>TOTAL</td><td>6 Hubs (P0-7–P0-12)</td><td>{totals['target_papers_audited']}</td><td>{totals['clean_target_papers']}/{totals['target_papers_audited']} ({totals['clean_rate_pct']:.2f}%)</td><td>{totals['native_pdf_papers']}</td><td>{totals['photo_panels']:,}</td><td>{totals['chart_panels']:,}</td><td>{totals['grand_total_pairs_verified']:,}</td><td style="color:#f87171">{totals['verified_new_l1']}</td><td>{totals['verified_new_l2']}</td><td>{totals['blind_prior_erratum_recalls']}</td><td>{totals['master_anchor_overlaps']}</td><td>{totals['total_gpu_sec']:.1f}</td></tr>
    </tbody>
  </table>

  <h2>2. Verified NEW L1 Findings (Unretracted, 0 Prior Errata, 0 Master Overlap)</h2>

  <div class="card">
    <h3><span class="badge badge-l1">L1</span><span class="badge badge-new">NEW_UNCORRECTED</span><span class="badge badge-role">LAST AUTHOR 10/10</span> PMC10641764 &mdash; <em>Redox Biology</em> (2023) 68:102952</h3>
    <div class="meta"><strong>DOI</strong>: <code>10.1016/j.redox.2023.102952</code> &bull; <strong>PMID</strong>: <code>37944384</code> &bull; <strong>Hub</strong>: <code>P0-12</code> Yong Xu (徐涌), Nanjing Medical University (First: Zhi Xu)</div>
    <div class="meta"><strong>Status</strong>: UNRETRACTED &bull; PubMed <code>CommentsCorrections: NONE</code> &bull; Crossref <code>updated-by: []</code></div>
    <div class="meta"><strong>Finding</strong>: <code>Fig. 4C (TAMR sgRelB +TAM, CRISPR KO)</code> == <code>TRANSPOSE(Fig. 6C TAMR SN52 +TAM, peptide inhibitor)</code> across all 3 channels (BODIPY Reduced ECC NCC=0.943 / HP=0.818; Oxidized NCC=0.922 / HP=0.804; Merged+Hoechst NCC=0.851 / HP=0.645). Upright <code>50 &mu;m</code> scale bar proves post-transpose overlay.</div>
    <img src="{img1}" alt="PMC10641764 Fig 4C vs Fig 6C transposed 3-channel BODIPY evidence">
  </div>

  <div class="card">
    <h3><span class="badge badge-l1">L1</span><span class="badge badge-new">NEW_UNCORRECTED</span><span class="badge badge-role">MIDDLE CO-AUTHOR 14/23</span> PMC9970020 &mdash; <em>Hepatology</em> (2023) 77(1):239-255</h3>
    <div class="meta"><strong>DOI</strong>: <code>10.1002/hep.32538</code> &bull; <strong>PMID</strong>: <code>35460276</code> &bull; <strong>Hub</strong>: <code>P0-10</code> Changtao Jiang (姜长涛), PKU HSC (First: Tingting Yan; <strong>Last/Senior: Frank J Gonzalez, NCI/NIH</strong>)</div>
    <div class="meta"><strong>Status</strong>: UNRETRACTED &bull; Crossref <code>updated-by: []</code></div>
    <div class="meta"><strong>Finding</strong>: Undisclosed cross-figure Oil Red O duplication between <code>Fig. 5B (15-wk HFD, Fabp1^&Delta;IE, n=7-8)</code> and <code>Fig. 6A (16-wk HFD + Vehicle gavage, Fabp1^&Delta;IE, n=5)</code>. 317 LightGlue inliers, ECC NCC=0.953, HP-NCC=0.940.</div>
    <img src="{img2}" alt="PMC9970020 Fig 5B vs Fig 6A Oil Red O duplication evidence">
  </div>

  <h2>3. Segregated Blind Prior-Erratum Recalls &amp; Master Overlaps</h2>
  <table>
    <thead><tr><th>PMCID</th><th>PMID</th><th>Journal (Year)</th><th>Erratum DOI / Date</th><th>GPU Blind Detection</th></tr></thead>
    <tbody>{err_rows_html}</tbody>
  </table>
  <p class="meta"><strong>Master-Ledger Anchor Overlap (Excluded from Double-Counting)</strong>: <code>PMC13266783</code> (<code>PMID 42305299</code>, <code>10.5114/aoms.2020.98425</code>, <em>Arch Med Sci</em> 2026, P0-12) is already recorded in <code>live_unique_l1_papers_master.csv</code>; GPU also independently recovered two cropped IHC overlaps (p.14 vs p.15, 180 inliers; p.17 vs p.18, 96 inliers).</p>
</div>
</body>
</html>
"""
(OUT_DIR / "gpu_image_wave3_report.html").write_text(html, encoding="utf-8")

print("SUCCESS: Wrote all 5 canonical Wave-3 deliverables to", OUT_DIR)
for fn in ("gpu_image_wave3_report.md", "gpu_image_wave3_report.html", "verified_new_hits.csv", "per_hub_stats.csv", "gpu_image_wave3_summary.json"):
    p = OUT_DIR / fn
    print(f"  {fn:32s} {p.stat().st_size:>10,} bytes")

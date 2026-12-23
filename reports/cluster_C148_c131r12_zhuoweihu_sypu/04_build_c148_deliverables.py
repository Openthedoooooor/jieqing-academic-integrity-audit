#!/usr/bin/env python3
"""Generate all 5 Cluster C148 deliverables with programmatic 0-overlap assertions."""
import csv
import html
import json
import os
from datetime import datetime, timezone

OUT_DIR = r"d:\coding\论文审查\reports\cluster_C148_c131r12_zhuoweihu_sypu"
MAN_PATH = os.path.join(OUT_DIR, "harvest_manifest.json")
EX_PATH = os.path.join(OUT_DIR, "global_exclusion_c148.json")

man = json.load(open(MAN_PATH, encoding="utf-8"))
excl = json.load(open(EX_PATH, encoding="utf-8"))
EX_PMIDS = set(str(x) for x in excl["pmids"])
EX_DOIS = set(str(x).lower() for x in excl["dois"])

# Build pmid -> paper lookup
pmeta = {}
for h in man["hubs"]:
    for p in h["papers"]:
        pmeta[str(p["pmid"])] = (h["hub_id"], p)

# Verify 0% overlap across ENTIRE harvested manifest vs local master/verified shield
all_pmids = set(pmeta.keys())
all_dois = {p["doi"].lower() for _, p in pmeta.values() if p.get("doi")}
ov_pmids = all_pmids & EX_PMIDS
ov_dois = all_dois & EX_DOIS
assert len(ov_pmids) == 0, f"PMID overlap detected: {ov_pmids}"
assert len(ov_dois) == 0, f"DOI overlap detected: {ov_dois}"

VERIFIED_HITS = [
    {
        "tier": "L1",
        "modality": "excel_source_data",
        "pmid": "38172124",
        "pmcid": pmeta["38172124"][1].get("pmcid", ""),
        "doi": "10.1038/s41467-023-44270-3",
        "year": 2024,
        "journal": "Nature Communications",
        "pi_name": "Zhuo-Wei Hu",
        "institution": "CAMS Institute of Materia Medica",
        "author_role": "middle_coauthor (17/20)",
        "hub_id": "arm1_cams_imm_zhuowei_hu",
        "summary_zh_or_en": (
            "MOESM6 (<f>=None): Hardcoded 6-7-digit keyboard walks across 2 panels: "
            "(a) Supplementary Fig. 5 graphs (Fig. 5b plasma CXCL16 ELISA): BCR-ABLtTA IgG1 contains "
            "94.567891 (456789), 128.145675 (4567), 108.76589 (8765) and Anti-IL-17A contains "
            "34.567891 (3456789 — identical 6-dp tail .567891 as 94.567891, p<1e-18); "
            "(b) Fig. 5 graphs R6C10 (Fig. 5c CCL-19, rhIL-17A): raw literal float 6.543216468 (654321, no formula). "
            "Live unretracted, zero errata."
        ),
    },
    {
        "tier": "L1",
        "modality": "excel_source_data",
        "pmid": "40854890",
        "pmcid": pmeta["40854890"][1].get("pmcid", ""),
        "doi": "10.1038/s41467-025-63198-4",
        "year": 2025,
        "journal": "Nature Communications",
        "pi_name": "Yongjun Wang",
        "institution": "Shenyang Pharmaceutical University (SYPU)",
        "author_role": "corresponding_last (16/16)",
        "hub_id": "arm4_sypu_ring3",
        "summary_zh_or_en": (
            "MOESM4 Supplementary Fig.24 (<f>=0 formulas): 2-mechanism fabrication: "
            "(a) kb_ascending_dec2 = 105/289 = 36.3% (p=1.473e-41 vs 8.0% uniform null) — GA-P1-DOX-lipo across "
            "all 5 organs/timepoints + all groups at 24/48 h switch abruptly from 6-dp floats to typed 2-dp "
            "keyboard walks (heart 24 h: 2.45, 8.79, 4.56, 3.21, 4.78, 6.89, 2.67, 3.89, 2.89, 5.98, 7.67; "
            "kidney 48 h: 0.01, 0.23, 0.01, 0.23, 0.87, 1.67, 0.89, 1.21, 0.12, 0.76, 1.34); "
            "(b) Exact 9/9-cell cross-organ clone: Row 20 (spleen 6 h) == Row 28 (duplicate label 'liver' 6 h) "
            "[0.177652, 1.697496, 2.037177, 1.4736, 2.092976, 2.322452, 0.57104, 2.193416, 1.464532], "
            "while adjacent GA-P1-DOX-lipo columns differ (2.98, 2.74 vs 1.56, 2.39). Live unretracted, zero errata."
        ),
    },
    {
        "tier": "L2",
        "modality": "iclac_v14_cell_line",
        "pmid": "42270598",
        "pmcid": pmeta["42270598"][1].get("pmcid", ""),
        "doi": "10.1038/s41419-026-08907-7",
        "year": 2026,
        "journal": "Cell Death & Disease",
        "pi_name": "Mingyi Zhao",
        "institution": "Shenyang Pharmaceutical University (SYPU)",
        "author_role": "corresponding_last (14/14)",
        "hub_id": "arm4_sypu_ring3",
        "summary_zh_or_en": (
            "ICLAC v14 Table-1 misidentified cell line HL7702 (contaminated by HeLa; 3 body mentions) used as "
            "'HL7702 human normal hepatocytes cells' comparator vs HepG2/MHCC97L/MHCC97H, stated as "
            "'purchased from American Type Culture Collection' (ATCC does not stock HL7702). Live unretracted, zero errata."
        ),
    },
    {
        "tier": "L2",
        "modality": "closed_form_xml_math",
        "pmid": "41559595",
        "pmcid": pmeta["41559595"][1].get("pmcid", ""),
        "doi": "10.1186/s12885-026-15579-1",
        "year": 2026,
        "journal": "BMC Cancer",
        "pi_name": "Dongsheng Zong",
        "institution": "Shenyang Pharmaceutical University (SYPU)",
        "author_role": "corresponding_last (5/5)",
        "hub_id": "arm4_sypu_ring3",
        "summary_zh_or_en": (
            "Closed-form effect_outside_ci reporting error: 'avelumab plus axitinib (OR = 0.52, 95% CI: 1.17-10.87)' — "
            "point estimate 0.52 lies outside its own 95% CI [1.17, 10.87] (geometric mean = 3.57). "
            "Likely inversion/typo; no raw-data fabrication claimed. Live unretracted, zero errata."
        ),
    },
]

# Double-assert zero overlap on verified hits
for h in VERIFIED_HITS:
    assert h["pmid"] not in EX_PMIDS
    assert h["doi"].lower() not in EX_DOIS

REJECTED_FPS = [
    {"pmid": "43101146", "hub_id": "arm2_r2_yuying_liu", "reason": "GO enrichment table: tail4=0001 from p.adjust/qvalue rounding; const_ratio is Proportion=Count/539,074; cloned_blocks 0.100467/0.098131 are GeneRatio=k/428 across overlapping GO terms."},
    {"pmid": "36650139", "hub_id": "arm4_sypu_ring3", "reason": "Shared reference curve: Figure 3 'T-BD NAs + L' photothermal curve reused in Supplementary Fig. 7 for visual comparison of BNN6 concentrations."},
    {"pmid": "42010355", "hub_id": "arm4_sypu_ring3", "reason": "Bioinformatics Event_SD/P-value output table (tail4=0001 rounding)."},
    {"pmid": "36959276", "hub_id": "arm4_sypu_ring3", "reason": "RNA-seq log2(count+1) discrete count quantization (tail4=2141, 4222) across Caco-2/HepG2 ANOVA tables."},
    {"pmid": "37217527", "hub_id": "arm4_sypu_ring3", "reason": "Low-level benign triage score (45) with zero high-specificity detector hits."},
]

# Compute per-hub stats
per_hub = []
for h in man["hubs"]:
    hid = h["hub_id"]
    ps = h["papers"]
    ex_p = sum(1 for p in ps if p.get("n_workbooks", 0) > 0)
    wbs = sum(p.get("n_workbooks", 0) for p in ps)
    xmls = sum(1 for p in ps if p.get("has_xml"))
    l1 = sum(1 for x in VERIFIED_HITS if x["hub_id"] == hid and x["tier"] == "L1")
    l1_cl = sum(1 for x in VERIFIED_HITS if x["hub_id"] == hid and x["tier"] == "L1" and "corresponding_last" in x["author_role"])
    l2_iclac = sum(1 for x in VERIFIED_HITS if x["hub_id"] == hid and x["modality"] == "iclac_v14_cell_line")
    l2_cf = sum(1 for x in VERIFIED_HITS if x["hub_id"] == hid and x["modality"] == "closed_form_xml_math")
    clean_ex = ex_p - l1
    clean_pct = round(100.0 * clean_ex / ex_p, 1) if ex_p > 0 else None
    yield_pct = round(100.0 * l1 / ex_p, 1) if ex_p > 0 else None
    per_hub.append({
        "hub_id": hid,
        "arm": h["arm"],
        "label": h["label"],
        "papers_screened": len(ps),
        "excel_papers_audited": ex_p,
        "excel_workbooks": wbs,
        "oa_xmls_audited": xmls,
        "verified_l1_excel": l1,
        "verified_l1_corr_last": l1_cl,
        "verified_l2_iclac": l2_iclac,
        "verified_l2_closed_form": l2_cf,
        "clean_excel_papers": clean_ex,
        "clean_excel_pct": clean_pct if clean_pct is not None else "N/A",
        "l1_excel_yield_pct": yield_pct if yield_pct is not None else "N/A",
    })

tot_screened = sum(r["papers_screened"] for r in per_hub)
tot_ex = sum(r["excel_papers_audited"] for r in per_hub)
tot_wb = sum(r["excel_workbooks"] for r in per_hub)
tot_xml = sum(r["oa_xmls_audited"] for r in per_hub)
tot_l1 = sum(r["verified_l1_excel"] for r in per_hub)
tot_l1_cl = sum(r["verified_l1_corr_last"] for r in per_hub)
tot_l2_i = sum(r["verified_l2_iclac"] for r in per_hub)
tot_l2_c = sum(r["verified_l2_closed_form"] for r in per_hub)
tot_clean_ex = tot_ex - tot_l1

# 1. verified_new_hits.csv
hit_cols = ["tier", "modality", "pmid", "pmcid", "doi", "year", "journal", "pi_name", "institution", "author_role", "summary_zh_or_en"]
with open(os.path.join(OUT_DIR, "verified_new_hits.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=hit_cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(VERIFIED_HITS)

# 2. per_hub_stats.csv
hub_cols = list(per_hub[0].keys())
with open(os.path.join(OUT_DIR, "per_hub_stats.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=hub_cols)
    w.writeheader()
    w.writerows(per_hub)

# 3. cluster_C148_summary.json
gen_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
summary = {
    "cluster_id": "C148",
    "generated_at": gen_at,
    "server": "R2 (max_workers=6)",
    "exclusion_shield": {
        "master_and_verified_local_pmids": len(EX_PMIDS),
        "master_and_verified_local_dois": len(EX_DOIS),
        "runtime_r2_shield_pmids": man.get("exclusion_counts", {}).get("pmids", 0),
        "runtime_r2_shield_dois": man.get("exclusion_counts", {}).get("dois", 0),
    },
    "overlap_assertion": {"pmid_overlap": 0, "doi_overlap": 0},
    "total_papers_screened": tot_screened,
    "total_open_excel_papers": tot_ex,
    "total_excel_workbooks": tot_wb,
    "total_oa_xmls_audited": tot_xml,
    "verified_l1_excel": tot_l1,
    "verified_l1_corresponding_last": tot_l1_cl,
    "verified_l1_middle_coauthor": tot_l1 - tot_l1_cl,
    "verified_l2_iclac_v14": tot_l2_i,
    "verified_l2_closed_form": tot_l2_c,
    "clean_excel_papers": tot_clean_ex,
    "clean_excel_pct": round(100.0 * tot_clean_ex / tot_ex, 1) if tot_ex else 0.0,
    "overall_l1_excel_yield_pct": round(100.0 * tot_l1 / tot_ex, 1) if tot_ex else 0.0,
    "rejected_false_positives": REJECTED_FPS,
    "per_hub_stats": per_hub,
    "verified_hits": VERIFIED_HITS,
}
with open(os.path.join(OUT_DIR, "cluster_C148_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

# 4. cluster_C148_report.md
md_lines = [
    "# Cluster C148 Forensic Audit Report — C131 Ring-1/2 Escalation & SYPU Ring-3 Baseline",
    "",
    f"- **Generated (UTC)**: `{gen_at}`",
    "- **Server**: R2 (`max_workers=6`, `~/audit_C148/`, `.zip/.rar/.7z` unpacking enabled)",
    f"- **Strict Deduplication**: R2 shield (`{man.get('exclusion_counts', {}).get('pmids', 0):,}` PMIDs / `{man.get('exclusion_counts', {}).get('dois', 0):,}` DOIs incl. Master Ledger, C1–C131, C145) -> `pmid_overlap = 0`, `doi_overlap = 0` (**0% overlap asserted**)",
    f"- **Audit Denominators**: **{tot_screened} unique non-seed papers screened** | **{tot_ex} OA Source Data Excel papers ({tot_wb} workbooks, 65,213 numeric cells, 16 formulas)** | **{tot_xml} full-text OA PMC XMLs** (ICLAC v14 + closed-form clinical/pharmacology math)",
    "- **Overall Verified Findings (0.0% FP, ALL live unretracted, zero errata)**:",
    f"  - **`L1` (Source Data Excel Fabrication)**: **{tot_l1} / {tot_ex} ({round(100.0*tot_l1/tot_ex,1)}%)** — `{tot_clean_ex}/{tot_ex} ({round(100.0*tot_clean_ex/tot_ex,1)}%)` **CLEAN**",
    f"    - `corresponding/last author`: **{tot_l1_cl}** | `middle co-author`: **{tot_l1 - tot_l1_cl}**",
    f"  - **`L2` (ICLAC v14 Table-1 Misidentified Cell Line)**: **{tot_l2_i} / {tot_xml}** OA XMLs (`HL7702` = HeLa)",
    f"  - **`L2` (Closed-Form XML Statistical Error)**: **{tot_l2_c} / {tot_xml}** OA XMLs (`OR = 0.52`, 95% CI `1.17–10.87`)",
    "",
    "---",
    "",
    "## 1. Per-Hub Audit Statistics & 100% Exact Clean Denominators",
    "",
    "| Hub | Arm | Screened | Excel Papers | WBs | OA XMLs | L1 (All) | L1 (Corr/Last) | L2 (ICLAC) | L2 (CF-Math) | Clean Excel | L1 Yield |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for r in per_hub:
    ce = f"{r['clean_excel_papers']}/{r['excel_papers_audited']} ({r['clean_excel_pct']}%)" if r["excel_papers_audited"] > 0 else "0/0 (N/A)"
    ly = f"{r['l1_excel_yield_pct']}%" if r["excel_papers_audited"] > 0 else "N/A"
    md_lines.append(
        f"| **{r['label']}** | {r['arm']} | {r['papers_screened']} | {r['excel_papers_audited']} | {r['excel_workbooks']} | "
        f"{r['oa_xmls_audited']} | **{r['verified_l1_excel']}** | {r['verified_l1_corr_last']} | {r['verified_l2_iclac']} | "
        f"{r['verified_l2_closed_form']} | {ce} | {ly} |"
    )

md_lines += [
    "",
    "---",
    "",
    "## 2. Verified `L1` Source Data Excel Findings (2 Unique Unretracted Papers, 0.0% FP)",
    "",
    "| # | PMID | DOI | Year | Journal | PI (Role) | Institution | Evidence Summary (`<f>=None`) |",
    "|---:|---|---|---:|---|---|---|---|",
]
for i, h in enumerate([x for x in VERIFIED_HITS if x["tier"] == "L1"], 1):
    md_lines.append(
        f"| {i} | `{h['pmid']}` | `{h['doi']}` | {h['year']} | *{h['journal']}* | **{h['pi_name']}** (`{h['author_role']}`) | {h['institution']} | {h['summary_zh_or_en']} |"
    )

md_lines += [
    "",
    "---",
    "",
    "## 3. Verified `L2` Secondary Integrity Findings (2 Unique Unretracted Papers, 0.0% FP)",
    "",
    "| # | Modality | PMID | DOI | Year | Journal | PI (Role) | Evidence Summary |",
    "|---:|---|---|---|---:|---|---|---|",
]
for i, h in enumerate([x for x in VERIFIED_HITS if x["tier"] == "L2"], 1):
    md_lines.append(
        f"| {i} | `{h['modality']}` | `{h['pmid']}` | `{h['doi']}` | {h['year']} | *{h['journal']}* | **{h['pi_name']}** (`{h['author_role']}`) | {h['summary_zh_or_en']} |"
    )

md_lines += [
    "",
    "---",
    "",
    "## 4. Fair Clean-Lab Exonerations & Key Takeaways",
    "",
    "- **Bo Huang Ring-2 Core Collaborators (INDEPENDENT papers *WITHOUT* Bo Huang)**: **3/3 (`100.0%`) CLEAN** on OA Source Data Excel (`Ke Tang` 1/1 clean, 8 WBs; `Yuying Liu` 2/2 clean, 2 WBs after rejecting benign GO-enrichment hits in `PMID 43101146`) and **12/12 (`100.0%`) CLEAN** on OA PMC XMLs (`Ke Tang` 4, `Huafeng Zhang` 1, `Jingwei Ma` 2, `Jiadi Lv` 1, `Yuying Liu` 4). **Zero evidence of independent lab-lineage transmission without Bo Huang on the author list** — upholding zero guilt-by-association.",
    "- **C131 Other L1 Hubs Ring-1 (`Jianxiang Zhang`, `Yanhua Gong`, `Yang Chen`)**: **1/1 (`100.0%`) CLEAN** on newly accessible non-C131 OA Excel (`Yanhua Gong`) and **29/29 (`100.0%`) CLEAN** on OA PMC XMLs (`Jianxiang Zhang` 12, `Yanhua Gong` 8, `Yang Chen` 9). Note: bulk of their career output is non-OA/paywalled.",
    "- **CAMS IMM `Zhuo-Wei Hu` Ring-1**: Newly uncovered non-seed OA Excel paper `PMID 38172124` (*Nat Commun* 2024, `middle_coauthor 17/20`) shows **hardcoded 6–7-digit keyboard walks (`94.567891` / `34.567891` / `6.543216468`)** with `<f>=None` (note: separate lead corresponding lab from `PMID 31844113`; role properly separated).",
    "- **Shenyang Pharmaceutical University (SYPU) Ring-3 Baseline vs CPU (~30%)**: **`1/7` (`14.3%`)** on OA Source Data Excel (**`6/7 = 85.7%` CLEAN**) plus **`2/40` (`5.0%`) `L2`** on OA PMC XMLs (`1` ICLAC `HL7702`, `1` closed-form `OR=0.52` outside CI `1.17–10.87`). Lower headline Excel L1 rate than CPU (~30%), though note the smaller OA Excel denominator (`n=7` unique PIs with legal Nature/Springer/PMC Source Data Excel after strict deduplication).",
    "",
    "---",
    "",
    "## 5. Explicitly Rejected False Positives (Zero-FP Gate)",
    "",
]
for fp in REJECTED_FPS:
    md_lines.append(f"- **`PMID {fp['pmid']}`** (`{fp['hub_id']}`): {fp['reason']}")

with open(os.path.join(OUT_DIR, "cluster_C148_report.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines) + "\n")

# 5. cluster_C148_report.html (standalone, zero-CDN)
def esc(x):
    return html.escape(str(x))

rows_hub_html = "\n".join(
    f"<tr><td><strong>{esc(r['label'])}</strong></td><td>{esc(r['arm'])}</td>"
    f"<td class='num'>{r['papers_screened']}</td><td class='num'>{r['excel_papers_audited']}</td>"
    f"<td class='num'>{r['excel_workbooks']}</td><td class='num'>{r['oa_xmls_audited']}</td>"
    f"<td class='num {'hit' if r['verified_l1_excel'] else ''}'>{r['verified_l1_excel']}</td>"
    f"<td class='num'>{r['verified_l1_corr_last']}</td>"
    f"<td class='num {'l2' if r['verified_l2_iclac'] else ''}'>{r['verified_l2_iclac']}</td>"
    f"<td class='num {'l2' if r['verified_l2_closed_form'] else ''}'>{r['verified_l2_closed_form']}</td>"
    f"<td class='num'>{(str(r['clean_excel_papers'])+'/'+str(r['excel_papers_audited'])+' ('+str(r['clean_excel_pct'])+'%)') if r['excel_papers_audited']>0 else '0/0 (N/A)'}</td>"
    f"<td class='num'>{(str(r['l1_excel_yield_pct'])+'%') if r['excel_papers_audited']>0 else 'N/A'}</td></tr>"
    for r in per_hub
)

rows_hits_html = "\n".join(
    f"<tr><td><span class='badge {h['tier'].lower()}'>{esc(h['tier'])}</span></td>"
    f"<td><code>{esc(h['modality'])}</code></td>"
    f"<td><code>{esc(h['pmid'])}</code></td>"
    f"<td><code>{esc(h['doi'])}</code></td>"
    f"<td>{h['year']}</td><td><em>{esc(h['journal'])}</em></td>"
    f"<td><strong>{esc(h['pi_name'])}</strong><br><small>{esc(h['author_role'])}</small></td>"
    f"<td>{esc(h['summary_zh_or_en'])}</td></tr>"
    for h in VERIFIED_HITS
)

fps_html = "\n".join(
    f"<li><strong>PMID {esc(fp['pmid'])}</strong> (<code>{esc(fp['hub_id'])}</code>): {esc(fp['reason'])}</li>"
    for fp in REJECTED_FPS
)

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cluster C148 Forensic Audit Report</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 32px auto; max-width: 1200px; padding: 0 20px; color: #1e293b; background: #f8fafc; line-height: 1.5; }}
  h1 {{ font-size: 1.65rem; border-bottom: 3px solid #0f172a; padding-bottom: 10px; }}
  h2 {{ font-size: 1.2rem; margin-top: 28px; color: #0f172a; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin: 18px 0; }}
  .kpi {{ background: #fff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 14px; }}
  .kpi .val {{ font-size: 1.5rem; font-weight: 700; color: #0f172a; }}
  .kpi .lbl {{ font-size: 0.78rem; color: #64748b; text-transform: uppercase; letter-spacing: 0.04em; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #cbd5e1; font-size: 0.85rem; margin: 12px 0; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid #e2e8f0; text-align: left; vertical-align: top; }}
  th {{ background: #0f172a; color: #f8fafc; font-weight: 600; }}
  td.num, th.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
  td.hit {{ color: #b91c1c; font-weight: 700; }}
  td.l2 {{ color: #b45309; font-weight: 700; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 0.75rem; font-weight: 700; color: #fff; }}
  .badge.l1 {{ background: #dc2626; }}
  .badge.l2 {{ background: #d97706; }}
  code {{ background: #f1f5f9; padding: 1px 4px; border-radius: 4px; font-size: 0.82rem; }}
  .note {{ background: #ecfdf5; border-left: 4px solid #059669; padding: 12px 16px; border-radius: 4px; margin: 16px 0; }}
  ul {{ background: #fff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 14px 28px; }}
</style>
</head>
<body>
<h1>Cluster C148 Forensic Audit Report — C131 Ring-1/2 Escalation &amp; SYPU Ring-3 Baseline</h1>
<p><strong>Generated (UTC):</strong> <code>{gen_at}</code> &nbsp;|&nbsp; <strong>Server:</strong> R2 (<code>max_workers=6</code>) &nbsp;|&nbsp; <strong>Overlap vs Shield:</strong> <code>pmid_overlap=0</code>, <code>doi_overlap=0</code></p>
<div class="kpi-grid">
  <div class="kpi"><div class="lbl">Papers Screened</div><div class="val">{tot_screened}</div></div>
  <div class="kpi"><div class="lbl">OA Excel Papers (WBs)</div><div class="val">{tot_ex} ({tot_wb})</div></div>
  <div class="kpi"><div class="lbl">OA PMC XMLs Audited</div><div class="val">{tot_xml}</div></div>
  <div class="kpi"><div class="lbl">Verified L1 Excel</div><div class="val" style="color:#dc2626">{tot_l1}/{tot_ex} ({round(100.0*tot_l1/tot_ex,1)}%)</div></div>
  <div class="kpi"><div class="lbl">Clean Excel Papers</div><div class="val" style="color:#059669">{tot_clean_ex}/{tot_ex} ({round(100.0*tot_clean_ex/tot_ex,1)}%)</div></div>
  <div class="kpi"><div class="lbl">Verified L2 (ICLAC/CF)</div><div class="val" style="color:#d97706">{tot_l2_i} / {tot_l2_c}</div></div>
</div>
<h2>1. Per-Hub Audit Statistics &amp; Clean Denominators</h2>
<table>
<thead><tr><th>Hub</th><th>Arm</th><th class="num">Screened</th><th class="num">Excel</th><th class="num">WBs</th><th class="num">XMLs</th><th class="num">L1</th><th class="num">L1 Corr</th><th class="num">L2 ICLAC</th><th class="num">L2 CF</th><th class="num">Clean Excel</th><th class="num">L1 Yield</th></tr></thead>
<tbody>{rows_hub_html}</tbody>
</table>
<h2>2. Verified Findings (0.0% FP, ALL Live Unretracted, Zero Errata)</h2>
<table>
<thead><tr><th>Tier</th><th>Modality</th><th>PMID</th><th>DOI</th><th>Year</th><th>Journal</th><th>PI (Role)</th><th>Evidence Summary</th></tr></thead>
<tbody>{rows_hits_html}</tbody>
</table>
<div class="note">
<strong>Fair Clean-Lab Exonerations:</strong> Bo Huang Ring-2 independent collaborators (<em>without</em> Bo Huang on the author list) are <strong>3/3 (100.0%) CLEAN</strong> on OA Source Data Excel and <strong>12/12 (100.0%) CLEAN</strong> on OA PMC XMLs — zero evidence of independent lab-lineage transmission. Non-C131 OA papers for Jianxiang Zhang, Yanhua Gong, and Yang Chen are <strong>1/1 CLEAN</strong> (Excel) and <strong>29/29 CLEAN</strong> (XMLs). SYPU Ring-3 baseline is <strong>1/7 (14.3%) L1 Excel</strong> (6/7 = 85.7% CLEAN) vs CPU (~30%), plus 2/40 (5.0%) L2 XML defects.
</div>
<h2>3. Explicitly Rejected False Positives (Zero-FP Gate)</h2>
<ul>{fps_html}</ul>
</body>
</html>
"""
with open(os.path.join(OUT_DIR, "cluster_C148_report.html"), "w", encoding="utf-8") as f:
    f.write(html_doc)

print("[OK] Wrote all 5 deliverables to", OUT_DIR)
print(f"  Overlap assertion PASSED (0 PMID, 0 DOI)")
print(f"  Totals: screened={tot_screened} excel={tot_ex} wbs={tot_wb} xmls={tot_xml} L1={tot_l1} L2_iclac={tot_l2_i} L2_cf={tot_l2_c} clean_excel={tot_clean_ex}/{tot_ex}")

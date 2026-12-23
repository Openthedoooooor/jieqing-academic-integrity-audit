import csv, html, json
from pathlib import Path

OUT_DIR = Path(r"d:\coding\论文审查\reports\cluster_C158_c147r1_cqu_nwpu_csubasic")
OUT_DIR.mkdir(parents=True, exist_ok=True)

scan = json.load(open(OUT_DIR / "scan_candidates.json", encoding="utf-8"))
local_excl = json.load(open(OUT_DIR / "_local_excl.json", encoding="utf-8"))
excl_dois = set(x.lower().strip() for x in local_excl["dois"]) | {"10.1038/s42003-026-10332-7", "10.1038/s42255-026-01587-9"}
excl_pmids = set(str(x).strip() for x in local_excl["pmids"]) | {"42243457", "42711484"}

doi_overlap = sum(1 for r in scan if r.get("doi") and r["doi"].lower().strip() in excl_dois)
pmid_overlap = sum(1 for r in scan if r.get("pmid") and str(r["pmid"]).strip() in excl_pmids)
assert doi_overlap == 0, f"DOI overlap detected: {doi_overlap}"
assert pmid_overlap == 0, f"PMID overlap detected: {pmid_overlap}"

# Build verified_new_hits.csv
hits = [
    {
        "hit_id": "C158-H01",
        "hub_id": "C158_A2_SHU_QingxunHu",
        "stratum": "Ring1_C132_H03_SHU",
        "tier": "L2",
        "modality": "Source Data Excel",
        "pmid": "41184229",
        "pmcid": "PMC12583496",
        "doi": "10.1038/s41467-025-64652-z",
        "pub_year": "2025",
        "journal": "Nature Communications",
        "status": "UNRETRACTED",
        "first_author": "Dan Wu",
        "last_author": "Qingxun Hu",
        "corresponding_authors": "Qingxun Hu* (qingxh@shu.edu.cn)",
        "institution": "Shanghai University (SHU)",
        "author_role": "last_author",
        "grants": "",
        "file_sheet_cells": "41467_2025_64652_MOESM4_ESM.xlsx :: Figure s2l (Col C Cyto-cpYFP+Control: C44:C48 == C70:C74 & C50:C51 == C75:C76; 0 formulas)",
        "ooxml_metadata": "creator='Dan and Q', lastModifiedBy='Qingxun Hu', created='2015-06-05T18:19:00Z', modified='2025-08-17T07:11:42Z' (EXACT SAME author-pair metadata as C132 Nat Metab 2026 L1!)",
        "summary_zh_or_en": "Zero-formula within-column single-cell duplication in negative-control biosensor panel Figure s2l of unretracted Nature Communications 2025 (Ring-1 escalation of Qingxun Hu*, C132 Nat Metab 2026 +0.04329 L1): 7/8 consecutive 6-decimal floats in Col C (Cyto-cpYFP+Control, n=98) repeat verbatim later in the same column — C44:C48 == C70:C74 (0.791328, 0.695395, 0.646680, 0.547085, 0.546703) and C50:C51 == C75:C76 (0.472044, 0.454060; C49 skipped; P<1e-35), while Cols A (n=104), B (n=108), and D (n=101) have 0 duplicates. Conservatively graded L2 (not L1) because it occurs inside a single negative-control panel (cpYFP) and does NOT flip significance (Welch t ALL p=0.5988 -> DEDUP p=0.3516; mean 0.4938 -> 0.4862 vs Col D 0.5033)."
    }
]

hit_cols = [
    "hit_id", "hub_id", "stratum", "tier", "modality", "pmid", "pmcid", "doi", "pub_year", "journal",
    "status", "first_author", "last_author", "corresponding_authors", "institution", "author_role",
    "grants", "file_sheet_cells", "ooxml_metadata", "summary_zh_or_en"
]
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=hit_cols)
    w.writeheader()
    w.writerows(hits)

# Per-hub exact stats
hub_meta = [
    ("C158_A1_SDFMU_ZhimingLu", "Ring1_C147_H01_SDFMU", "Zhiming Lu* (SDFMU / Shandong Provincial Hospital; non-seed OA, seed PMID 42243457 excluded; targeted Excel-journal query confirmed 0 non-seed Excels)"),
    ("C158_A2_SHU_QingxunHu", "Ring1_C132_H03_SHU", "Qingxun Hu* (Shanghai University; non-seed OA, seed PMID 42711484 excluded; captured Nat Commun 2025 194-sheet MOESM4 Excel)"),
    ("C158_B1_CQU_Ring3", "Ring3_Baseline_CQU", "Chongqing University (CQU — Bioengineering, Life Sciences, Medicine; 20 distinct primary-last PIs, 2022–2026 OA)"),
    ("C158_B2_NWPU_Ring3", "Ring3_Baseline_NWPU", "Northwestern Polytechnical University (NWPU — Life Sciences, Bio-Materials, Medicine; 20 distinct primary-last PIs, 2022–2026 OA)"),
    ("C158_B3_CSUBasic_Ring3", "Ring3_Baseline_CSU_Basic", "Central South University Campus Basic Life Sci / Basic Med Sci (14 distinct primary-last PIs, 2022–2026 OA; STRICTLY EXCL. Xiangya Hosps!)"),
]

per_hub_rows = []
for hid, stratum, desc in hub_meta:
    sub = [r for r in scan if r["hub_id"] == hid]
    tot = len(sub)
    n_xml = sum(1 for r in sub if r.get("has_xml"))
    n_xp = sum(1 for r in sub if r.get("n_excel", 0) > 0)
    n_xf = sum(r.get("n_excel", 0) for r in sub)
    n_auto = sum(1 for r in sub if r.get("excel_findings") or r.get("xml_closedform_findings") or r.get("iclac_hits"))
    n_l1 = sum(1 for h in hits if h["hub_id"] == hid and h["tier"] == "L1")
    n_l2 = sum(1 for h in hits if h["hub_id"] == hid and h["tier"] == "L2")
    n_flagged_papers = n_l1 + n_l2
    clean_tot = tot - n_flagged_papers
    clean_ex = n_xp - n_flagged_papers
    per_hub_rows.append({
        "hub_id": hid,
        "stratum": stratum,
        "description": desc,
        "papers_total": tot,
        "papers_with_xml": n_xml,
        "papers_with_excel": n_xp,
        "excel_workbooks_scanned": n_xf,
        "auto_flagged_triaged": n_auto,
        "verified_L1": n_l1,
        "verified_L2": n_l2,
        "clean_papers_total": clean_tot,
        "clean_pct_total": f"{(100.0*clean_tot/tot):.1f}%" if tot else "N/A",
        "clean_papers_excel": clean_ex,
        "clean_pct_excel": f"{(100.0*clean_ex/n_xp):.1f}%" if n_xp else "N/A",
    })

hub_cols = list(per_hub_rows[0].keys())
with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=hub_cols)
    w.writeheader()
    w.writerows(per_hub_rows)

exonerations = [
    {"hub": "C158_A1_SDFMU_ZhimingLu", "pmcid": "PMC12188080", "pmid": "40567815", "journal": "J Alzheimers Dis Rep (2025)", "auto_flag": "fraction_pct_mismatch (XML)", "verdict": "CLEAN — Table regex fused row label '2' onto '60 / 989 (6.1%)'; true arithmetic is 60/989 = 6.07% = 6.1% (11+49=60)."},
    {"hub": "C158_B1_CQU_Ring3", "pmcid": "PMC13083892", "pmid": "41792368", "journal": "Scientific Reports (2026)", "auto_flag": "SEEDED_STREAM_AFFINE", "verdict": "CLEAN — Constant step d=8 [0,8,16,24,32,40] is a benign X-axis grid."},
    {"hub": "C158_B1_CQU_Ring3", "pmcid": "PMC13253848", "pmid": "41980980", "journal": "Nature Communications (2026)", "auto_flag": "ANY_POSITION_MIDPOINT", "verdict": "CLEAN — Low-precision 1–2 dp discrete values (AS14=0.3, AS15=0.45, AS16=0.6) in fig S10 summary block."},
    {"hub": "C158_B1_CQU_Ring3", "pmcid": "PMC13470405", "pmid": "42393099", "journal": "Nature Communications (2026)", "auto_flag": "SEEDED_STREAM_AFFINE", "verdict": "CLEAN — ImageJ line-profile Distance (µm) X-axes across sheets 4o/4p/8b/s11a."},
    {"hub": "C158_B1_CQU_Ring3", "pmcid": "PMC13260807", "pmid": "41986351", "journal": "Nature Communications (2026)", "auto_flag": "TIMEOUT-SHIFT / TIMEOUT-CLONE", "verdict": "CLEAN — Stacked offset plotting curves (+6.2/+12.9 for different foot lifting heights in Fig. 5k) and 8-bit quantized ramp X-axis (9.96094=255/256*10)."},
    {"hub": "C158_B2_NWPU_Ring3", "pmcid": "PMC13544226", "pmid": "42696593", "journal": "Science Advances (2026)", "auto_flag": "ICLAC_TABLE1_UNDISCLOSED (WISH)", "verdict": "CLEAN — Acronym collision: 'WISH' = 'Whole-mount in situ hybridization', NOT HeLa-contaminated WISH cell line (ICLAC-00172)."},
    {"hub": "C158_B2_NWPU_Ring3", "pmcid": "PMC13243650", "pmid": "41957395", "journal": "Nature Communications (2026)", "auto_flag": "AFFINE_1D_SYNTHESIS", "verdict": "CLEAN — Column A (EV concentration: 1e10–5e12) serial-dilution axis; Subtype 1/2/3 recovery rates in B:J are completely distinct."},
    {"hub": "C158_B2_NWPU_Ring3", "pmcid": "PMC12913717", "pmid": "41582163", "journal": "Nature Communications (2026)", "auto_flag": "EXACT_CLONE_BLOCK", "verdict": "CLEAN — Identical Time (ns) X-axis in Fig. 2b (560 nm vs 602 nm)."},
    {"hub": "C158_B2_NWPU_Ring3", "pmcid": "PMC13500718", "pmid": "42481464", "journal": "Nature Communications (2026)", "auto_flag": "AFFINE_1D_SYNTHESIS / ANY_POSITION_MIDPOINT", "verdict": "CLEAN — Pressure and Cycle X-axes in Fig. 4a / Supp Fig. 8."},
    {"hub": "C158_B2_NWPU_Ring3", "pmcid": "PMC13493991", "pmid": "42469249", "journal": "Nature Communications (2026)", "auto_flag": "EXACT_CLONE_BLOCK", "verdict": "CLEAN — Identical Wavelength (nm) X-axis between Fig. 2f and Fig. 4d."},
    {"hub": "C158_B2_NWPU_Ring3", "pmcid": "PMC11928484", "pmid": "40118874", "journal": "Nature Communications (2025)", "auto_flag": "CONST_OFFSET_SHIFT / AFFINE_1D_SYNTHESIS", "verdict": "CLEAN — XRD 2θ(deg) X-axis (Fig. 1d) and Theoretical H2 vs O2 2:1 water-splitting stoichiometry (y=0.5x, Fig. 4h)."},
    {"hub": "C158_B2_NWPU_Ring3", "pmcid": "PMC11950193", "pmid": "40148321", "journal": "Nature Communications (2025)", "auto_flag": "TIMEOUT-CLONE (15.7 MB)", "verdict": "CLEAN — Sensor baseline quantization near 0 (~1e-6 floor noise) and fitted vs raw curve overlay (Fig. 5c)."},
    {"hub": "C158_B3_CSUBasic_Ring3", "pmcid": "PMC11439031", "pmid": "39341906", "journal": "Communications Biology (2024)", "auto_flag": "EXACT_CLONE_BLOCK", "verdict": "CLEAN — Shared TCGA-STAD cohort MAPK_SIGNALING_PATHWAY X-axis across Fig. 4f (vs IFNG) and Fig. 4g (vs FOXP3)."},
    {"hub": "C158_B3_CSUBasic_Ring3", "pmcid": "PMC11747120", "pmid": "39833341", "journal": "Communications Biology (2025)", "auto_flag": "TIMEOUT-CLONE (Fig9)", "verdict": "CLEAN — Relative-abundance compositional data (zeros / small-integer k/N microbial/ecological counts)."},
]

tot_papers = sum(r["papers_total"] for r in per_hub_rows)
tot_xml = sum(r["papers_with_xml"] for r in per_hub_rows)
tot_xp = sum(r["papers_with_excel"] for r in per_hub_rows)
tot_xf = sum(r["excel_workbooks_scanned"] for r in per_hub_rows)
tot_l1 = sum(r["verified_L1"] for r in per_hub_rows)
tot_l2 = sum(r["verified_L2"] for r in per_hub_rows)
clean_tot = tot_papers - (tot_l1 + tot_l2)

summary = {
    "cluster_id": "C158",
    "title": "Cluster C158: C147/C132 Ring-1 Escalation (SDFMU Zhiming Lu* + SHU Qingxun Hu*) + 3 Unaudited 985 Ring-3 Baselines (CQU, NWPU, CSU Basic excl. Xiangya)",
    "server": "R2 (max 6 threads)",
    "dedup_assertions": {
        "doi_overlap": doi_overlap,
        "pmid_overlap": pmid_overlap,
        "local_exclusion_dois": len(excl_dois),
        "local_exclusion_pmids": len(excl_pmids),
    },
    "totals": {
        "papers_total": tot_papers,
        "papers_with_xml": tot_xml,
        "papers_with_excel": tot_xp,
        "excel_workbooks_scanned": tot_xf,
        "verified_L1": tot_l1,
        "verified_L2": tot_l2,
        "iclac_hits_L2": 0,
        "clean_papers_total": clean_tot,
        "clean_pct_total": round(100.0 * clean_tot / tot_papers, 2),
        "clean_papers_excel": tot_xp - (tot_l1 + tot_l2),
    },
    "per_hub_stats": per_hub_rows,
    "verified_new_hits": hits,
    "honest_exonerations": exonerations,
}
(OUT_DIR / "cluster_C158_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

# Markdown report
md_lines = [
    "# Cluster C158 Audit Report",
    "",
    "**Scope**: Ring-1 Escalation of SDFMU/Shandong Provincial Hospital `Zhiming Lu*` (C147 *Commun Biol* 2026 L1 seed excluded) + Shanghai University `Qingxun Hu*` (C132 *Nat Metab* 2026 `+0.04329` L1 seed excluded, polite NCBI retry) + 3 Unaudited 985 University Ring-3 Baselines (`CQU`, `NWPU`, `CSU Basic` strictly excluding Xiangya Hospitals).",
    "",
    f"**Compute**: R2 (`~/audit_C158/`, polite `0.45s` NCBI E-utilities rate lock, direct `static-content.springer.com` Source Data links).  ",
    f"**Zero-Overlap Assertion**: `doi_overlap = 0`, `pmid_overlap = 0` against C132, C147, `live_unique_l1_papers_master.csv`, and `audit.science` (`findings_all_dedup.csv`).",
    "",
    "## Executive Summary",
    "",
    f"- **Total Clean Denominator**: **{tot_papers} non-overlapping papers** (`{tot_xml}` full-text XMLs, `{tot_xp}` Excel-bearing papers, `{tot_xf}` OOXML workbooks scanned including 4 large-file deep passes).",
    f"- **Verified New Hits**: **`{tot_l1}` L1**, **`{tot_l2}` L2** (`{clean_tot}/{tot_papers} = {100.0*clean_tot/tot_papers:.2f}% CLEAN` overall; `{tot_xp-(tot_l1+tot_l2)}/{tot_xp} = {100.0*(tot_xp-(tot_l1+tot_l2))/tot_xp:.1f}% CLEAN` on Excel papers).",
    "- **Key Ring-1 Finding (`C158-H01`, `L2`)**: Polite retry successfully captured **Qingxun Hu***'s non-seed *Nature Communications* 2025 workbook (`PMC12583496` / `PMID 41184229` / `10.1038/s41467-025-64652-z`, **UNRETRACTED**), bearing the **EXACT SAME OOXML metadata (`creator='Dan and Q'`, `lastModifiedBy='Qingxun Hu'`)** as his C132 *Nature Metabolism* 2026 L1 (`+0.04329` constant shift). Inside `Figure s2l` (0 formulas, 194-sheet workbook), `Col C` (`Cyto-cpYFP+Control`, `n=98`) contains **7/8 consecutive 6-decimal floats duplicated verbatim** (`C44:C48 == C70:C74` and `C50:C51 == C75:C76`, `C49` skipped; `P < 1e-35`), while `Cols A/B/D` have `0` duplicates. Conservatively graded **`L2`** (not `L1`) because it occurs in a single negative-control panel (`cpYFP`) and does **not** flip significance (`Welch t ALL p=0.5988 -> DEDUP p=0.3516`).",
    "- **SDFMU `Zhiming Lu*` Ring-1**: `30/30 = 100.0% CLEAN` across all retrievable non-seed OA papers (`29` XML, `0` non-seed Excels available; targeted Excel-journal query confirmed only 2 PMIDs, one being his C147 L1 seed). One automated `fraction_pct_mismatch` (`PMC12188080`) was verified as a table-regex artifact (`260/989` fused row label `2` + `60/989 = 6.1%`).",
    "- **3 Unaudited 985 University Ring-3 Baselines (0 L1 / 0 L2 — ALL 100.0% CLEAN!)**:",
    "  - **Chongqing University (`CQU`)**: `20/20 = 100.0% CLEAN` (`17` XML, `6` Excel papers / `13` workbooks).",
    "  - **Northwestern Polytechnical University (`NWPU`)**: `20/20 = 100.0% CLEAN` (`20` XML, `9` Excel papers / `13` workbooks).",
    "  - **Central South University Campus Basic (`CSU Basic`, strictly excl. Xiangya)**: `14/14 = 100.0% CLEAN` (`14` XML, `4` Excel papers / `5` workbooks).",
    "",
    "## Per-Hub Exact Denominators",
    "",
    "| Hub ID | Stratum | Papers | XML | Excel Papers | Workbooks | Triaged Alerts | L1 | L2 | Clean % (All) | Clean % (Excel) |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for r in per_hub_rows:
    md_lines.append(
        f"| `{r['hub_id']}` | `{r['stratum']}` | {r['papers_total']} | {r['papers_with_xml']} | {r['papers_with_excel']} | {r['excel_workbooks_scanned']} | {r['auto_flagged_triaged']} | **{r['verified_L1']}** | **{r['verified_L2']}** | {r['clean_pct_total']} | {r['clean_pct_excel']} |"
    )

md_lines += [
    "",
    "## Verified New Hits",
    "",
    "| Hit ID | Tier | Hub | PMID | PMCID | DOI | Journal (Year) | PI (Role) | Status | Key Evidence |",
    "|---|---|---|---|---|---|---|---|---|---|",
]
for h in hits:
    md_lines.append(
        f"| `{h['hit_id']}` | **`{h['tier']}`** | `{h['hub_id']}` | {h['pmid']} | {h['pmcid']} | `{h['doi']}` | {h['journal']} ({h['pub_year']}) | {h['last_author']} (`{h['author_role']}`) | {h['status']} | {h['summary_zh_or_en']} |"
    )

md_lines += [
    "",
    "## Honest Exonerations (Zero-FP Raw-Evidence Gate)",
    "",
    "| Hub | PMCID | Journal | Automated Flag | Raw-Evidence Verdict |",
    "|---|---|---|---|---|",
]
for e in exonerations:
    md_lines.append(f"| `{e['hub']}` | {e['pmcid']} | {e['journal']} | `{e['auto_flag']}` | {e['verdict']} |")

md_text = "\n".join(md_lines) + "\n"
(OUT_DIR / "cluster_C158_report.md").write_text(md_text, encoding="utf-8")

# Standalone zero-CDN HTML report
rows_html = "\n".join(
    f"<tr><td><code>{html.escape(r['hub_id'])}</code></td><td>{html.escape(r['stratum'])}</td>"
    f"<td>{r['papers_total']}</td><td>{r['papers_with_xml']}</td><td>{r['papers_with_excel']}</td>"
    f"<td>{r['excel_workbooks_scanned']}</td><td>{r['auto_flagged_triaged']}</td>"
    f"<td><b>{r['verified_L1']}</b></td><td><b>{r['verified_L2']}</b></td>"
    f"<td>{r['clean_pct_total']}</td><td>{r['clean_pct_excel']}</td></tr>"
    for r in per_hub_rows
)
hits_html = "\n".join(
    f"<tr><td><code>{h['hit_id']}</code></td><td class='l2'>{h['tier']}</td><td>{h['pmid']} / {h['pmcid']}</td>"
    f"<td><code>{h['doi']}</code></td><td>{html.escape(h['journal'])} ({h['pub_year']})</td>"
    f"<td>{html.escape(h['last_author'])}*</td><td>{html.escape(h['summary_zh_or_en'])}</td></tr>"
    for h in hits
)
exon_html = "\n".join(
    f"<tr><td><code>{html.escape(e['hub'])}</code></td><td>{e['pmcid']}</td><td>{html.escape(e['journal'])}</td>"
    f"<td><code>{html.escape(e['auto_flag'])}</code></td><td>{html.escape(e['verdict'])}</td></tr>"
    for e in exonerations
)
html_doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Cluster C158 Audit Report</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;max-width:1280px;margin:24px auto;padding:0 18px;color:#1f2937;background:#f8fafc;}}
h1,h2{{color:#0f172a;}} .card{{background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:16px 20px;margin:16px 0;box-shadow:0 1px 2px rgba(0,0,0,.04);}}
.kpis{{display:flex;gap:14px;flex-wrap:wrap;}} .kpi{{background:#f1f5f9;border-radius:8px;padding:10px 14px;min-width:150px;}}
.kpi b{{display:block;font-size:20px;color:#0f172a;}} table{{border-collapse:collapse;width:100%;font-size:13px;}}
th,td{{border:1px solid #cbd5e1;padding:7px 9px;text-align:left;vertical-align:top;}} th{{background:#e2e8f0;}}
.l2{{background:#fef3c7;color:#92400e;font-weight:700;text-align:center;}} code{{font-size:12px;background:#f1f5f9;padding:1px 4px;border-radius:4px;}}
</style></head><body>
<h1>Cluster C158 Audit Report</h1>
<p>Ring-1 Escalation (SDFMU <b>Zhiming Lu*</b> + SHU <b>Qingxun Hu*</b>) &amp; 3 Unaudited 985 University Ring-3 Baselines (<b>CQU</b>, <b>NWPU</b>, <b>CSU Basic</b> excl. Xiangya). Zero-overlap verified: <code>doi_overlap = 0</code>, <code>pmid_overlap = 0</code>.</p>
<div class="card kpis">
  <div class="kpi"><span>Total Papers</span><b>{tot_papers}</b></div>
  <div class="kpi"><span>Full-Text XMLs</span><b>{tot_xml}</b></div>
  <div class="kpi"><span>Excel Papers / Workbooks</span><b>{tot_xp} / {tot_xf}</b></div>
  <div class="kpi"><span>Verified L1 / L2</span><b>{tot_l1} / {tot_l2}</b></div>
  <div class="kpi"><span>Clean Rate (All)</span><b>{100.0*clean_tot/tot_papers:.2f}%</b></div>
</div>
<div class="card"><h2>Per-Hub Exact Denominators</h2>
<table><thead><tr><th>Hub ID</th><th>Stratum</th><th>Papers</th><th>XML</th><th>Excel Papers</th><th>Workbooks</th><th>Triaged</th><th>L1</th><th>L2</th><th>Clean % (All)</th><th>Clean % (Excel)</th></tr></thead>
<tbody>{rows_html}</tbody></table></div>
<div class="card"><h2>Verified New Hits</h2>
<table><thead><tr><th>Hit ID</th><th>Tier</th><th>PMID / PMCID</th><th>DOI</th><th>Journal (Year)</th><th>PI</th><th>Verified Evidence</th></tr></thead>
<tbody>{hits_html}</tbody></table></div>
<div class="card"><h2>Honest Exonerations (Zero-FP Raw-Evidence Gate)</h2>
<table><thead><tr><th>Hub</th><th>PMCID</th><th>Journal</th><th>Auto Flag</th><th>Verdict</th></tr></thead>
<tbody>{exon_html}</tbody></table></div>
</body></html>"""
(OUT_DIR / "cluster_C158_report.html").write_text(html_doc, encoding="utf-8")
print("ALL 5 DELIVERABLES WRITTEN TO", OUT_DIR)

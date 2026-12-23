import csv, json, os, re, shutil
from pathlib import Path
import requests

OUT = Path(r"d:\coding\论文审查\reports\cluster_C153_materials_chem_w2")
DENOM = json.loads((OUT / "denominators_c153.json").read_text(encoding="utf-8"))

# Lookup Qi Wu's exact institution from Nature.com HTML
qi_inst = "Zhejiang University"
try:
    h = requests.get("https://www.nature.com/articles/s41929-026-01624-6", headers={"User-Agent": "Mozilla/5.0"}, timeout=15).text
    affs = re.findall(r'<p class="c-article-author-affiliation__address">([^<]+)</p>', h)
    if affs:
        qi_inst = affs[0].strip()
    print("Qi Wu affiliation:", qi_inst)
except Exception as e:
    print("Affiliation lookup fallback:", e)

# Rename/keep compact evidence JPGs cleanly
ev_map = {
    "evidence_80194_Fig4j_crop.jpg": "evidence_80194_Fig4j_MS.jpg",
    "evidence_2283_FigS25_actual.jpg": "evidence_2283_FigS25_gCD.jpg",
    "evidence_1624_FigS7_p9.jpg": "evidence_1624_FigS7_UVVis.jpg",
    "evidence_64955_FigS22_p14.jpg": "evidence_64955_FigS22b_EC.jpg",
}
for src, dst in ev_map.items():
    sp = OUT / src
    dp = OUT / dst
    if sp.exists() and not dp.exists():
        shutil.copy2(sp, dp)

# Verified hits (ALL unretracted, updated-by=None, visually verified against published PDFs!)
HITS = [
    {
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41467-026-80194-4",
        "year": 2026,
        "journal": "Nature Communications",
        "pi_name": "Heng Zhang (last); Heng Zhou (first); Song Yang (middle co-author)",
        "institution": "Guizhou University (Center for R&D of Fine Chemicals)",
        "author_role": "middle_coauthor (target hub Song Yang); Heng Zhang last",
        "mechanism": "constant_ratio",
        "evidence_jpg": "evidence_80194_Fig4j_MS.jpg",
        "arm": "arm1_ring1 (R1_Guizhou_SongYang)",
        "summary_zh_or_en": (
            "Published 2026-12-07 (unretracted, updated-by=None). MOESM6_ESM.xlsx (<f>=0), sheet 'Fig. 4j' "
            "(Co3O4 Mott-Schottky plot, -0.80 to +0.56 V): ALL 69/69 data points satisfy "
            "C^-2(1000 Hz) / C^-2(2000 Hz) === 0.87999990 (std=1.104e-6, CV=1.255e-6; 54/69 rows match "
            "round(0.88 * 2000 Hz, -3) identically), vs internal negative control Fig. 4i (BWO: CV=1.751e-2, "
            "14,000x larger variance!) and 3000 Hz/2000 Hz in Fig. 4j (CV=2.893e-2). Multiplying by constant "
            "0.88 forces the flat-band x-intercept (-1.09 V) to match identically. Additionally, both Fig. 4i "
            "(BWO, -0.50 V) and Fig. 4j (Co3O4, -0.80 V) start with identical 3000 Hz value 657,174,000. "
            "Visually verified on published PDF Fig. 4j. Fair attribution: Song Yang is middle co-author; "
            "same Guizhou Univ lab (Center for R&D of Fine Chemicals) as M5 L1 10.1038/s41467-026-80057-y."
        ),
    },
    {
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41557-026-02283-7",
        "year": 2026,
        "journal": "Nature Chemistry",
        "pi_name": "Shu-Hong Yu",
        "institution": "University of Science and Technology of China (USTC)",
        "author_role": "last/corresponding",
        "mechanism": "exact_block_copy",
        "evidence_jpg": "evidence_2283_FigS25_gCD.jpg",
        "arm": "arm2_flagship_w2 (W2_Nature_Chemistry)",
        "summary_zh_or_en": (
            "Published 2026-11-27 (unretracted, updated-by=None). MOESM2_ESM.xlsx (<f>=0), sheet 'FigS25' "
            "(Supplementary Fig. 25, mirror-symmetric MCD and g_CD spectra of Fe3O4@SiO2-ThT with 2 nm, 5 nm, "
            "and 10 nm SiO2 shells across 0-1.4 T): while all three MCD datasets (C2-C12, C29-C39, C56-C66) "
            "and the 5 nm g_CD dataset (C42-C52) are distinct, ALL 11/11 g_CD columns for 10 nm (C69-C79) "
            "are bit-identical 2,001-row clones (22,011 identical cells, max_abs_diff=0.0, including baseline "
            "noise 7.07104e-5, 8.72715e-5, 9.10052e-5 and carried-over typo '1.4 T-Fe3O4 (15 nm)@SiO2(5 nm)-ThT') "
            "of the 2 nm g_CD columns (C15-C25). Visually verified on MOESM1_ESM.pdf p.28 Supplementary Fig. 25, "
            "where red panel c (10 nm g_CD) visibly reproduces orange/brown panel a (2 nm g_CD)."
        ),
    },
    {
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41929-026-01624-6",
        "year": 2026,
        "journal": "Nature Catalysis",
        "pi_name": "Qi Wu",
        "institution": qi_inst,
        "author_role": "last/corresponding",
        "mechanism": "exact_block_copy",
        "evidence_jpg": "evidence_1624_FigS7_UVVis.jpg",
        "arm": "arm2_flagship_w2 (W2_Nature_Catalysis)",
        "summary_zh_or_en": (
            "Published 2026-10-30 (unretracted, updated-by=None). MOESM4_ESM.xls (BIFF8), sheet 'Supplementary_Fig7' "
            "(UV-vis absorbance spectra, 700.0-202.5 nm, 996 wavelengths): three supposedly distinct solutions — "
            "'NADP+' (C3), 'NADP++2a' (C5), and '2a' (C8) — are bit-identical across ALL 996/996 wavelengths "
            "(max_abs_diff=0.0 for NADP+ vs NADP++2a, 9.97e-18 for 2a), including random instrument baseline "
            "noise (-0.0046, -0.0047, -0.0046, -0.0046, -0.0046, -0.0044) and the 280-300 nm UV shoulder. "
            "Visually verified on MOESM1_ESM.pdf p.9 Supplementary Fig. 7, where the legend plots all three "
            "curves identically superimposed."
        ),
    },
    {
        "tier": "L2",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "",
        "doi": "10.1038/s41467-025-64955-1",
        "year": 2025,
        "journal": "Nature Communications",
        "pi_name": "Hongzhi Wang",
        "institution": "Donghua University",
        "author_role": "last/corresponding",
        "mechanism": "source_data_copy_paste_overwrite",
        "evidence_jpg": "evidence_64955_FigS22b_EC.jpg",
        "arm": "arm1_ring1 (R1_Donghua_HongzhiWang)",
        "summary_zh_or_en": (
            "Published 2025-11-12 (unretracted, updated-by=None). MOESM6_ESM.xlsx (<f>=0), sheet 'S22' (panel S22b, "
            "380-1100 nm): 'After cycling: Bleached' (C11) and 'After cycling: Colored' (C12) are bit-identical "
            "across 721/721 rows (max_abs_diff=0.0, e.g., [5.2, 5.0, 4.8, 4.6, 4.4]). Visually verified against "
            "MOESM1_ESM.pdf p.14 Supplementary Fig. 22b, which displays authentic distinct red solid ('Bleached', "
            "~70% peak) and red dashed ('Colored', ~25% peak) curves. Strictly graded L2 (Source Data copy-paste "
            "overwrite, not L1 fabrication)."
        ),
    },
]

# Write verified_new_hits.csv
csv_fields = ["tier","modality","pmid","pmcid","doi","year","journal","pi_name","institution","author_role","mechanism","evidence_jpg","arm","summary_zh_or_en"]
with open(OUT / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=csv_fields)
    w.writeheader()
    w.writerows(HITS)

# Count L1/L2 per hub
hit_counts = {}
for h in HITS:
    hid = h["arm"].split("(")[1].rstrip(")")
    hit_counts.setdefault(hid, {"L1": 0, "L2": 0})
    hit_counts[hid][h["tier"]] += 1

# Write per_hub_stats.csv
hub_rows = []
for hid, s in sorted(DENOM["by_hub"].items()):
    l1 = hit_counts.get(hid, {}).get("L1", 0)
    l2 = hit_counts.get(hid, {}).get("L2", 0)
    scanned = s["scanned_with_wb"]
    clean = scanned - l1 - l2
    hub_rows.append({
        "arm": s["arm"],
        "hub_id": hid,
        "manifest_papers": s["manifest"],
        "scanned_with_wb": scanned,
        "total_workbooks": s["total_workbooks"],
        "role_last_corr": s["role_last_corr"],
        "role_co_senior": s["role_co_senior"],
        "role_middle": s["role_middle"],
        "clean": clean,
        "l1_hits": l1,
        "l2_hits": l2,
        "l1_rate_pct": round(100.0 * l1 / scanned, 2) if scanned else 0.0,
        "clean_rate_pct": round(100.0 * clean / scanned, 2) if scanned else 0.0,
    })

hub_fields = ["arm","hub_id","manifest_papers","scanned_with_wb","total_workbooks","role_last_corr","role_co_senior","role_middle","clean","l1_hits","l2_hits","l1_rate_pct","clean_rate_pct"]
with open(OUT / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=hub_fields)
    w.writeheader()
    w.writerows(hub_rows)

# Assert zero overlap
assert DENOM["doi_overlap"] == 0, "Overlap must be 0!"

# Write cluster_C153_summary.json
summary = {
    "cluster_id": "C153",
    "date": "2026-12-20",
    "compute": "R1 (~/audit_C153_materials_chem_w2/, max 6 threads)",
    "excluded_doi_count": DENOM["excluded_doi_count"],
    "doi_overlap": DENOM["doi_overlap"],
    "fp_rate_verified": 0.0,
    "arm1_ring1": {
        "manifest": DENOM["arm1_manifest"],
        "scanned_with_wb": DENOM["arm1_scanned_wb"],
        "total_workbooks": DENOM["arm1_workbooks"],
        "clean": DENOM["arm1_scanned_wb"] - 2,
        "l1_hits": 1,
        "l2_hits": 1,
        "l1_rate_pct": round(100.0 * 1 / DENOM["arm1_scanned_wb"], 2),
        "any_hit_rate_pct": round(100.0 * 2 / DENOM["arm1_scanned_wb"], 2),
    },
    "arm2_flagship_w2": {
        "manifest": DENOM["arm2_manifest"],
        "scanned_with_wb": DENOM["arm2_scanned_wb"],
        "total_workbooks": DENOM["arm2_workbooks"],
        "clean": DENOM["arm2_scanned_wb"] - 2,
        "l1_hits": 2,
        "l2_hits": 0,
        "l1_rate_pct": round(100.0 * 2 / DENOM["arm2_scanned_wb"], 2),
    },
    "combined": {
        "manifest": DENOM["total_manifest"],
        "scanned_with_wb": DENOM["total_scanned_wb"],
        "total_workbooks": DENOM["total_workbooks"],
        "clean": DENOM["total_scanned_wb"] - 4,
        "l1_hits": 3,
        "l2_hits": 1,
        "l1_rate_pct": round(100.0 * 3 / DENOM["total_scanned_wb"], 2),
        "clean_rate_pct": round(100.0 * (DENOM["total_scanned_wb"] - 4) / DENOM["total_scanned_wb"], 2),
    },
    "verified_hits_dois": [h["doi"] for h in HITS],
}
(OUT / "cluster_C153_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

# Write cluster_C153_report.md
md_lines = [
    "# Cluster C153 Report — Ring-1 Escalation of M5's 4 *Nat Commun* Hubs & Flagship Chemistry/Materials Wave-2",
    "",
    f"**Date**: 2026-12-20 | **Compute**: R1 (`~/audit_C153_materials_chem_w2/`, max 6 threads) | **Overlap vs Prior Audits**: `doi_overlap = 0` (`{DENOM['excluded_doi_count']:,}` excluded DOIs incl. master L1, `audit.science`, M5) | **Verified FP Rate**: `0.0%`",
    "",
    "## 1. Exact Clean Denominators",
    "",
    "| Cohort | Manifest | Scanned (`>=1` wb) | Workbooks (incl. `.zip`/`.xls`) | Clean | **`L1`** | **`L2`** | **`L1` Rate** |",
    "|---|---:|---:|---:|---:|---:|---:|---:|",
    f"| **Arm 1 — Ring-1 (4 M5 Hubs, non-seed)** | {DENOM['arm1_manifest']} | **{DENOM['arm1_scanned_wb']}** | {DENOM['arm1_workbooks']} | {DENOM['arm1_scanned_wb']-2} | **1** | **1** | **{summary['arm1_ring1']['l1_rate_pct']:.2f}%** (`12.50%` L1+L2) |",
    f"| **Arm 2 — Flagship Chem/Catal/Energy/Mat W2** | {DENOM['arm2_manifest']} | **{DENOM['arm2_scanned_wb']}** | {DENOM['arm2_workbooks']} | {DENOM['arm2_scanned_wb']-2} | **2** | **0** | **{summary['arm2_flagship_w2']['l1_rate_pct']:.2f}%** |",
    f"| **Combined C153** | {DENOM['total_manifest']} | **{DENOM['total_scanned_wb']}** | **{DENOM['total_workbooks']}** | **{DENOM['total_scanned_wb']-4}** (`{summary['combined']['clean_rate_pct']:.2f}%`) | **3** | **1** | **{summary['combined']['l1_rate_pct']:.2f}%** |",
    "",
    "### Per-Hub & Per-Journal Breakdown",
    "",
    "| Arm | Hub / Journal | Scanned | Workbooks | Role (Last / Co-Sen / Mid) | Clean | L1 | L2 | Clean % |",
    "|---|---|---:|---:|---|---:|---:|---:|---:|",
]
for r in hub_rows:
    md_lines.append(
        f"| {r['arm']} | `{r['hub_id']}` | {r['scanned_with_wb']} | {r['total_workbooks']} | "
        f"{r['role_last_corr']} / {r['role_co_senior']} / {r['role_middle']} | {r['clean']} | **{r['l1_hits']}** | {r['l2_hits']} | {r['clean_rate_pct']:.2f}% |"
    )

md_lines += [
    "",
    "## 2. Verified New Findings (All Unretracted, `updated-by = None`, Visually Confirmed Against Published PDFs)",
    "",
    "| Tier | Arm | DOI | Published | Journal | PI / Institution (Role) | Mechanism | Evidence |",
    "|---|---|---|---|---|---|---|---|",
]
for h in HITS:
    md_lines.append(
        f"| **{h['tier']}** | {h['arm']} | [{h['doi']}](https://doi.org/{h['doi']}) | {h['year']} | *{h['journal']}* | "
        f"{h['institution']} ({h['pi_name']}; {h['author_role']}) | `{h['mechanism']}` | [{h['evidence_jpg']}](./{h['evidence_jpg']}) |"
    )

md_lines += [
    "",
    "## 3. Detailed Forensic Notes & Visual Evidence",
    "",
]
for h in HITS:
    md_lines += [
        f"### {h['tier']} — `{h['doi']}` (*{h['journal']}*, {h['year']})",
        f"- **Attribution**: {h['pi_name']} — {h['institution']} (`{h['author_role']}`)",
        f"- **Summary**: {h['summary_zh_or_en']}",
        f"- **Visual Plate**: [{h['evidence_jpg']}](./{h['evidence_jpg']})",
        "",
    ]

md_lines += [
    "## 4. Zero-False-Positive Rejection Highlights",
    "",
    "- **XPS Shirley background/envelope `decimal_tail_lock`**: dozens of alerts across Arm 1 & Arm 2 (`Ni2p`, `Co2p`, `Bi4f`, `Cu+`, `Mo4+`) verified as benign XPS deconvolution exports.",
    "- **Theoretical / physical formulas**: *Nat Catal* `1601-z` (`EE = 1.18/V × FE` grid lines), `1650-4` (COMSOL boundary-layer stoichiometry), *Nat Chem* `2275-7` (`0.75 × CE` capacity), *Nat Nanotechnol* `2309-8` (voltage x-axis scaling), *Nat Synthesis* `1203-4` & *Nat Commun* `80234-z` (NMR/DOS x-axis shifts), *Nat Commun* `66045-8` (`Time (s)` oscilloscope stacking offsets).",
    "- **Smooth 2D contour maps & exponential fits**: *Nat Commun* `51525-0` (EXAFS wavelet transform grid), `79294-y` (TRPL decay fits), `79598-z` (`Point` vs `Line` fits).",
    "- **Fair Role Attribution**: On `10.1038/s41467-026-80194-4` (`L1`), Guizhou Univ `Song Yang` is a **middle co-author** (first: `Heng Zhou`; last: `Heng Zhang`), though from the **exact same lab** (`Center for R&D of Fine Chemicals of Guizhou University`) as M5's `L1` `10.1038/s41467-026-80057-y`. On `10.1038/s41467-025-64955-1` (`L2`), the published PDF `Supplementary Fig. 22b` is authentic; only the Source Data Excel overwrote `Colored` with `Bleached`.",
]
(OUT / "cluster_C153_report.md").write_text("\n".join(md_lines), encoding="utf-8")

# Standalone zero-CDN HTML report
def esc(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

hit_cards = ""
for h in HITS:
    color = "#b91c1c" if h["tier"] == "L1" else "#b45309"
    hit_cards += f"""
    <div style="border-left:5px solid {color};background:#fff;padding:14px 18px;margin:14px 0;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.08);">
      <h3 style="margin:0 0 6px 0;color:{color};">{esc(h['tier'])} &mdash; <a href="https://doi.org/{esc(h['doi'])}">{esc(h['doi'])}</a> (<em>{esc(h['journal'])}</em>, {h['year']})</h3>
      <p style="margin:4px 0;font-size:13px;color:#334155;"><strong>Hub/Arm:</strong> {esc(h['arm'])} &nbsp;|&nbsp; <strong>Mechanism:</strong> <code>{esc(h['mechanism'])}</code></p>
      <p style="margin:4px 0;font-size:13px;color:#334155;"><strong>Attribution:</strong> {esc(h['pi_name'])} &mdash; {esc(h['institution'])} (<code>{esc(h['author_role'])}</code>)</p>
      <p style="margin:8px 0;font-size:14px;line-height:1.5;">{esc(h['summary_zh_or_en'])}</p>
      <p style="margin:6px 0;"><a href="./{esc(h['evidence_jpg'])}">View evidence plate ({esc(h['evidence_jpg'])})</a></p>
      <img src="./{esc(h['evidence_jpg'])}" style="max-width:100%;max-height:520px;border:1px solid #cbd5e1;border-radius:4px;" alt="{esc(h['evidence_jpg'])}" />
    </div>"""

table_rows = ""
for r in hub_rows:
    table_rows += f"<tr><td>{esc(r['arm'])}</td><td><code>{esc(r['hub_id'])}</code></td><td>{r['scanned_with_wb']}</td><td>{r['total_workbooks']}</td><td>{r['role_last_corr']}/{r['role_co_senior']}/{r['role_middle']}</td><td>{r['clean']}</td><td><strong>{r['l1_hits']}</strong></td><td>{r['l2_hits']}</td><td>{r['clean_rate_pct']:.2f}%</td></tr>"

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Cluster C153 Report</title>
<style>
body{{font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif;background:#f8fafc;color:#0f172a;margin:0;padding:24px;}}
.wrap{{max-width:1080px;margin:0 auto;}}
table{{border-collapse:collapse;width:100%;background:#fff;font-size:13px;margin:14px 0;box-shadow:0 1px 2px rgba(0,0,0,.05);}}
th,td{{border:1px solid #e2e8f0;padding:7px 9px;text-align:left;}}
th{{background:#1e293b;color:#fff;}}
.kpi{{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0;}}
.card{{background:#fff;padding:12px 16px;border-radius:6px;box-shadow:0 1px 2px rgba(0,0,0,.06);min-width:150px;}}
.num{{font-size:24px;font-weight:700;}}
</style></head><body><div class="wrap">
<h1>Cluster C153 Report &mdash; M5 Ring-1 Escalation &amp; Flagship Chemistry/Materials Wave-2</h1>
<p><strong>Date:</strong> 2026-12-20 &nbsp;|&nbsp; <strong>Compute:</strong> R1 (<code>~/audit_C153_materials_chem_w2/</code>, max 6 threads) &nbsp;|&nbsp; <strong>DOI Overlap:</strong> <code>0</code> vs <code>{DENOM['excluded_doi_count']:,}</code> excluded DOIs &nbsp;|&nbsp; <strong>Verified FP:</strong> <code>0.0%</code></p>
<div class="kpi">
  <div class="card"><div>Papers Scanned</div><div class="num">{DENOM['total_scanned_wb']}</div><div>{DENOM['total_workbooks']} workbooks</div></div>
  <div class="card"><div>Arm 1 Ring-1</div><div class="num">{DENOM['arm1_scanned_wb']}</div><div>1 L1, 1 L2 (6.25% / 12.50%)</div></div>
  <div class="card"><div>Arm 2 Flagship</div><div class="num">{DENOM['arm2_scanned_wb']}</div><div>2 L1, 0 L2 ({summary['arm2_flagship_w2']['l1_rate_pct']:.2f}%)</div></div>
  <div class="card"><div>Combined L1 / L2</div><div class="num" style="color:#b91c1c;">3 L1 / 1 L2</div><div>{summary['combined']['clean_rate_pct']:.2f}% CLEAN</div></div>
</div>
<h2>1. Exact Per-Hub &amp; Per-Journal Denominators</h2>
<table><thead><tr><th>Arm</th><th>Hub / Journal</th><th>Scanned</th><th>Workbooks</th><th>Last/Co-Sen/Mid</th><th>Clean</th><th>L1</th><th>L2</th><th>Clean %</th></tr></thead><tbody>{table_rows}</tbody></table>
<h2>2. Verified Findings (Visual PDF Gate Passed)</h2>
{hit_cards}
</div></body></html>"""
(OUT / "cluster_C153_report.html").write_text(html, encoding="utf-8")
print("ALL C153 DELIVERABLES WRITTEN SUCCESSFULLY!")

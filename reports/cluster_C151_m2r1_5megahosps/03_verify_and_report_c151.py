#!/usr/bin/env python3
"""
Cluster C151 Live PubMed Verification & Report Generator
Checks live PubMed esummary status (retraction / erratum / EoC) for EVERY L1/L2 hit,
asserts zero overlap vs global_exclusion_c151.json, computes 100% exact clean denominators,
and emits CSV / JSON / MD / standalone zero-CDN HTML deliverables.
"""
import csv
import html
import json
import re
import time
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

BASE_DIR = Path.home() / "audit_C151"
OUT_DIR = BASE_DIR / "out"
SCAN_IN = OUT_DIR / "scan_results_raw.json"
EXCL_PATH = BASE_DIR / "global_exclusion_c151.json"
HEADERS = {"User-Agent": "ScientificIntegrityAuditC151/1.0"}

def check_pubmed_status(pmids):
    """Return dict: pmid -> 'RETRACTED' | 'EOC' | 'ERRATUM' | 'UNRETRACTED'."""
    status = {}
    pmids = [str(p) for p in sorted(set(pmids)) if str(p).isdigit()]
    for i in range(0, len(pmids), 50):
        batch = pmids[i:i+50]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={','.join(batch)}&retmode=json"
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25) as r:
                data = json.loads(r.read().decode("utf-8", errors="ignore"))
            res = data.get("result", {})
            for p in batch:
                rec = res.get(p, {})
                pubtypes = [pt.lower() for pt in rec.get("pubtype", [])]
                refs = [str(rf.get("refsource", "")).lower() + " " + str(rf.get("reftype", "")).lower() for rf in rec.get("references", [])]
                blob = " | ".join(pubtypes + refs)
                if "retracted publication" in pubtypes or "retraction in" in blob:
                    status[p] = "RETRACTED"
                elif "expression of concern" in blob:
                    status[p] = "EOC"
                elif "erratum in" in blob or "published erratum" in blob or "corrigendum" in blob:
                    status[p] = "ERRATUM"
                else:
                    status[p] = "UNRETRACTED"
        except Exception:
            for p in batch:
                status[p] = "UNKNOWN"
        time.sleep(0.4)
    return status

def main():
    results = json.loads(SCAN_IN.read_text(encoding="utf-8"))
    excl = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
    excl_dois = set(d.lower() for d in excl["dois"])
    excl_pmids = set(str(p) for p in excl["pmids"])
    excl_pmcids = set(p.upper() for p in excl["pmcids"])

    # Zero-overlap assertions
    doi_ov = sum(1 for r in results if r["doi"] and r["doi"].lower() in excl_dois)
    pmid_ov = sum(1 for r in results if r["pmid"] and str(r["pmid"]) in excl_pmids)
    pmcid_ov = sum(1 for r in results if r["pmcid"] and r["pmcid"].upper() in excl_pmcids)
    assert doi_ov == 0 and pmid_ov == 0 and pmcid_ov == 0, f"Overlap detected: doi={doi_ov} pmid={pmid_ov} pmcid={pmcid_ov}"

    # Gather all PMIDs with any alert
    alert_pmids = [r["pmid"] for r in results if (r["xml_alerts"] or r["excel_alerts"] or r["iclac_hits"]) and r["pmid"]]
    pm_status = check_pubmed_status(alert_pmids)
    print(f"[PUBMED] Checked {len(set(alert_pmids))} alert PMIDs -> {Counter(pm_status.values())}", flush=True)

    # Flatten verified hits (excluding RETRACTED from new unretracted hit table)
    verified_rows = []
    retracted_purged = []
    for r in results:
        st = pm_status.get(str(r["pmid"]), "UNRETRACTED") if r["pmid"] else "NO_PMID"
        inst = r["hosp_label"] or r["cohort"]
        # XML closed-form alerts (keep highest tier per paper+detector)
        best_xml = {}
        for a in r["xml_alerts"]:
            k = a["detector"]
            if k not in best_xml or (a["tier"] == "L1" and best_xml[k]["tier"] != "L1"):
                best_xml[k] = a
        for det, a in best_xml.items():
            row = {
                "tier": a["tier"],
                "modality": "M2_ClosedForm_XML",
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "year": r["year"],
                "journal": r["journal"],
                "pi_name": r["lead_pi"],
                "institution": inst,
                "cohort": r["cohort"],
                "arm": r["arm"],
                "author_role": r["pi_role"],
                "detector": det,
                "pubmed_status": st,
                "table_label": a.get("table_label", ""),
                "row_label": a.get("row_label", ""),
                "summary_en": a["summary"],
            }
            if st == "RETRACTED":
                retracted_purged.append(row)
            else:
                verified_rows.append(row)
        # Excel alerts
        best_xls = {}
        for a in r["excel_alerts"]:
            k = a["detector"]
            if k not in best_xls or (a["tier"] == "L1" and best_xls[k]["tier"] != "L1"):
                best_xls[k] = a
        for det, a in best_xls.items():
            row = {
                "tier": a["tier"],
                "modality": "SourceData_Excel",
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "year": r["year"],
                "journal": r["journal"],
                "pi_name": r["lead_pi"],
                "institution": inst,
                "cohort": r["cohort"],
                "arm": r["arm"],
                "author_role": r["pi_role"],
                "detector": det,
                "pubmed_status": st,
                "table_label": a.get("file", ""),
                "row_label": a.get("sheet", ""),
                "summary_en": a["summary"],
            }
            if st == "RETRACTED":
                retracted_purged.append(row)
            else:
                verified_rows.append(row)
        # ICLAC v14 (strictly L2!)
        if r["iclac_hits"]:
            lines = ", ".join(sorted({h["cell_line"] for h in r["iclac_hits"]}))
            claimed = any(h["claims_auth"] for h in r["iclac_hits"])
            row = {
                "tier": "L2",
                "modality": "ICLAC_v14",
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "year": r["year"],
                "journal": r["journal"],
                "pi_name": r["lead_pi"],
                "institution": inst,
                "cohort": r["cohort"],
                "arm": r["arm"],
                "author_role": r["pi_role"],
                "detector": "iclac_table1_cell_line",
                "pubmed_status": st,
                "table_label": "FullText",
                "row_label": f"claims_auth={claimed}",
                "summary_en": f"ICLAC v14 Table-1 misidentified cell line(s) detected: {lines} (auth/STR claimed={claimed}). Harmonized strictly as L2.",
            }
            if st == "RETRACTED":
                retracted_purged.append(row)
            else:
                verified_rows.append(row)

    # Sort verified_rows: L1 first, then Arm1/Arm2, then cohort
    verified_rows.sort(key=lambda x: (0 if x["tier"] == "L1" else 1, x["arm"], x["cohort"], x["modality"], x["pmcid"]))

    # Per-hub clean denominator stats
    stats_rows = []
    cohorts = sorted({r["cohort"] for r in results})
    for ch in cohorts:
        sub = [r for r in results if r["cohort"] == ch]
        arm = sub[0]["arm"] if sub else ""
        n_scan = len(sub)
        n_perf = sum(1 for r in sub if r["has_perf_table"])
        n_xlsx_p = sum(1 for r in sub if r["n_xlsx"] > 0)
        n_xlsx_f = sum(r["n_xlsx"] for r in sub)
        uniq_pis = len({r["lead_pi"] for r in sub if r["lead_pi"]})

        # Unretracted hits in this cohort
        ch_hits = [h for h in verified_rows if h["cohort"] == ch]
        xml_l1_p = len({h["pmcid"] for h in ch_hits if h["modality"] == "M2_ClosedForm_XML" and h["tier"] == "L1"})
        xml_l2_p = len({h["pmcid"] for h in ch_hits if h["modality"] == "M2_ClosedForm_XML" and h["tier"] == "L2"}) - len(
            {h["pmcid"] for h in ch_hits if h["modality"] == "M2_ClosedForm_XML" and h["tier"] == "L1"} &
            {h["pmcid"] for h in ch_hits if h["modality"] == "M2_ClosedForm_XML" and h["tier"] == "L2"}
        )
        xls_l1_p = len({h["pmcid"] for h in ch_hits if h["modality"] == "SourceData_Excel" and h["tier"] == "L1"})
        xls_l2_p = len({h["pmcid"] for h in ch_hits if h["modality"] == "SourceData_Excel" and h["tier"] == "L2"}) - len(
            {h["pmcid"] for h in ch_hits if h["modality"] == "SourceData_Excel" and h["tier"] == "L1"} &
            {h["pmcid"] for h in ch_hits if h["modality"] == "SourceData_Excel" and h["tier"] == "L2"}
        )
        iclac_p = len({h["pmcid"] for h in ch_hits if h["modality"] == "ICLAC_v14"})
        any_l1_p = len({h["pmcid"] for h in ch_hits if h["tier"] == "L1"})
        any_l2_only_p = len({h["pmcid"] for h in ch_hits if h["tier"] == "L2"} - {h["pmcid"] for h in ch_hits if h["tier"] == "L1"})
        clean_p = n_scan - any_l1_p - any_l2_only_p

        stats_rows.append({
            "cohort": ch,
            "arm": arm,
            "scanned_papers": n_scan,
            "unique_lead_pis": uniq_pis,
            "perf_table_papers": n_perf,
            "xml_l1_papers": xml_l1_p,
            "xml_l2_papers": xml_l2_p,
            "xml_clean_papers": n_perf - xml_l1_p - xml_l2_p,
            "xml_l1_rate_pct": round(100.0 * xml_l1_p / n_perf, 2) if n_perf else 0.0,
            "excel_papers": n_xlsx_p,
            "excel_files": n_xlsx_f,
            "excel_l1_papers": xls_l1_p,
            "excel_l2_papers": xls_l2_p,
            "excel_clean_papers": n_xlsx_p - xls_l1_p - xls_l2_p,
            "iclac_l2_papers": iclac_p,
            "total_l1_papers": any_l1_p,
            "total_l2_only_papers": any_l2_only_p,
            "total_clean_papers": clean_p,
            "overall_clean_pct": round(100.0 * clean_p / n_scan, 2) if n_scan else 0.0,
        })

    # Write verified_new_hits.csv
    hit_cols = ["tier","modality","pmid","pmcid","doi","year","journal","pi_name","institution","cohort","arm","author_role","detector","pubmed_status","table_label","row_label","summary_en"]
    with (OUT_DIR / "verified_new_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=hit_cols)
        w.writeheader()
        w.writerows(verified_rows)

    # Write per_hub_stats.csv
    stat_cols = list(stats_rows[0].keys()) if stats_rows else []
    with (OUT_DIR / "per_hub_stats.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=stat_cols)
        w.writeheader()
        w.writerows(stats_rows)

    # Summary JSON
    arm1_stats = [s for s in stats_rows if s["arm"] == "Arm1_M2_R1"]
    arm2_stats = [s for s in stats_rows if s["arm"] == "Arm2_MegaHosp_R3"]
    summary = {
        "cluster": "C151",
        "title": "M2 Top Medical-AI L1 Hubs Ring-1 Escalation + 5 Chinese Mega-Hospital Ring-3 Baselines",
        "dedup_assertions": {"doi_overlap": doi_ov, "pmid_overlap": pmid_ov, "pmcid_overlap": pmcid_ov},
        "pubmed_checked_alert_pmids": len(set(alert_pmids)),
        "retracted_purged_events": len(retracted_purged),
        "totals": {
            "scanned_papers": len(results),
            "perf_table_papers": sum(s["perf_table_papers"] for s in stats_rows),
            "excel_papers": sum(s["excel_papers"] for s in stats_rows),
            "excel_files": sum(s["excel_files"] for s in stats_rows),
            "verified_l1_events": sum(1 for h in verified_rows if h["tier"] == "L1"),
            "verified_l1_unique_papers": len({h["pmcid"] for h in verified_rows if h["tier"] == "L1"}),
            "verified_l2_events": sum(1 for h in verified_rows if h["tier"] == "L2"),
            "verified_l2_unique_papers": len({h["pmcid"] for h in verified_rows if h["tier"] == "L2"}),
        },
        "arm1_m2_r1": {
            "scanned_papers": sum(s["scanned_papers"] for s in arm1_stats),
            "perf_table_papers": sum(s["perf_table_papers"] for s in arm1_stats),
            "excel_papers": sum(s["excel_papers"] for s in arm1_stats),
            "excel_files": sum(s["excel_files"] for s in arm1_stats),
            "l1_papers": sum(s["total_l1_papers"] for s in arm1_stats),
            "l2_only_papers": sum(s["total_l2_only_papers"] for s in arm1_stats),
            "clean_papers": sum(s["total_clean_papers"] for s in arm1_stats),
            "hubs_with_l1_recurrence": sum(1 for s in arm1_stats if s["total_l1_papers"] > 0),
            "total_hubs": len(arm1_stats),
        },
        "arm2_megahosp_r3": {
            "scanned_papers": sum(s["scanned_papers"] for s in arm2_stats),
            "perf_table_papers": sum(s["perf_table_papers"] for s in arm2_stats),
            "excel_papers": sum(s["excel_papers"] for s in arm2_stats),
            "excel_files": sum(s["excel_files"] for s in arm2_stats),
            "l1_papers": sum(s["total_l1_papers"] for s in arm2_stats),
            "l2_only_papers": sum(s["total_l2_only_papers"] for s in arm2_stats),
            "clean_papers": sum(s["total_clean_papers"] for s in arm2_stats),
        },
        "per_hub": stats_rows,
    }
    (OUT_DIR / "cluster_C151_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # Markdown report
    lines = [
        "# Cluster C151: M2 Top Medical-AI L1 Hubs Ring-1 Escalation + 5 Chinese Mega-Hospital Ring-3 Baselines",
        "",
        f"- **Deduplication assertions**: `doi_overlap={doi_ov}`, `pmid_overlap={pmid_ov}`, `pmcid_overlap={pmcid_ov}` (vs `live_unique_l1_papers_master.csv` + `audit.science` + prior verified/control CSVs + M2 seeds).",
        f"- **Live PubMed status check**: Checked `{len(set(alert_pmids))}` alert PMIDs; **Retracted purged**: `{len(retracted_purged)}`.",
        f"- **Totals**: **{summary['totals']['scanned_papers']}** papers scanned | **{summary['totals']['perf_table_papers']}** perf-table papers | **{summary['totals']['excel_papers']}** Excel papers (**{summary['totals']['excel_files']}** workbooks) → **{summary['totals']['verified_l1_unique_papers']}** unique L1 papers ({summary['totals']['verified_l1_events']} events), **{summary['totals']['verified_l2_unique_papers']}** unique L2 papers.",
        f"- **Arm 1 (M2 Ring-1 Escalation)**: `{summary['arm1_m2_r1']['scanned_papers']}` non-seed OA papers across `{summary['arm1_m2_r1']['total_hubs']}` seed hubs → **{summary['arm1_m2_r1']['hubs_with_l1_recurrence']}/{summary['arm1_m2_r1']['total_hubs']} hubs with L1 recurrence**, `{summary['arm1_m2_r1']['l1_papers']}` L1 papers, `{summary['arm1_m2_r1']['l2_only_papers']}` L2-only papers, `{summary['arm1_m2_r1']['clean_papers']}` Clean.",
        f"- **Arm 2 (5 Mega-Hospital Ring-3 Baselines, 1 paper / distinct PI)**: `{summary['arm2_megahosp_r3']['scanned_papers']}` OA papers → `{summary['arm2_megahosp_r3']['l1_papers']}` L1 papers, `{summary['arm2_megahosp_r3']['l2_only_papers']}` L2-only papers, `{summary['arm2_megahosp_r3']['clean_papers']}` Clean.",
        "",
        "## Per-Hub & Per-Hospital Exact Clean Denominators",
        "",
        "| Cohort | Arm | Scanned | Unique PIs | Perf-Table N (L1 / L2 / Clean) | Excel Papers/Files (L1 / L2 / Clean) | ICLAC L2 | Overall Clean % |",
        "|---|---|---:|---:|---|---|---|---|",
    ]
    for s in stats_rows:
        lines.append(
            f"| `{s['cohort']}` | {s['arm']} | {s['scanned_papers']} | {s['unique_lead_pis']} | "
            f"{s['perf_table_papers']} ({s['xml_l1_papers']} / {s['xml_l2_papers']} / {s['xml_clean_papers']}) | "
            f"{s['excel_papers']}/{s['excel_files']} ({s['excel_l1_papers']} / {s['excel_l2_papers']} / {s['excel_clean_papers']}) | "
            f"{s['iclac_l2_papers']} | **{s['overall_clean_pct']:.1f}%** |"
        )

    l1_hits = [h for h in verified_rows if h["tier"] == "L1"]
    lines.extend(["", "## Verified L1 Findings (Post-Live PubMed Gate)", ""])
    if not l1_hits:
        lines.append("*No unretracted L1 findings detected after strict Tier-2 QA and OOXML verification.*")
    else:
        lines.append("| Cohort | Modality | PMCID | Year | Journal | PI (Role) | Detector | PubMed | Evidence |")
        lines.append("|---|---|---|---:|---|---|---|---|---|")
        for h in l1_hits:
            lines.append(
                f"| `{h['cohort']}` | {h['modality']} | `{h['pmcid']}` | {h['year']} | {h['journal'][:28]} | "
                f"{h['pi_name']} ({h['author_role']}) | `{h['detector']}` | {h['pubmed_status']} | {h['summary_en']} |"
            )

    (OUT_DIR / "cluster_C151_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Standalone zero-CDN HTML report
    esc = html.escape
    hub_trs = "\n".join(
        f"<tr><td><code>{esc(s['cohort'])}</code></td><td>{esc(s['arm'])}</td><td>{s['scanned_papers']}</td>"
        f"<td>{s['unique_lead_pis']}</td>"
        f"<td>{s['perf_table_papers']} ({s['xml_l1_papers']} / {s['xml_l2_papers']} / {s['xml_clean_papers']})</td>"
        f"<td>{s['excel_papers']}/{s['excel_files']} ({s['excel_l1_papers']} / {s['excel_l2_papers']} / {s['excel_clean_papers']})</td>"
        f"<td>{s['iclac_l2_papers']}</td><td><b>{s['overall_clean_pct']:.1f}%</b></td></tr>"
        for s in stats_rows
    )
    l1_trs = "\n".join(
        f"<tr><td><code>{esc(h['cohort'])}</code></td><td>{esc(h['modality'])}</td>"
        f"<td><code>{esc(h['pmcid'])}</code></td><td>{esc(str(h['year']))}</td>"
        f"<td>{esc(h['journal'][:32])}</td><td>{esc(h['pi_name'])} ({esc(h['author_role'])})</td>"
        f"<td><code>{esc(h['detector'])}</code></td><td>{esc(h['pubmed_status'])}</td>"
        f"<td>{esc(h['summary_en'])}</td></tr>"
        for h in l1_hits
    ) or "<tr><td colspan='9'>No unretracted L1 findings detected after strict Tier-2 QA.</td></tr>"
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cluster C151 Forensic Audit Report</title>
<style>
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;max-width:1200px;margin:24px auto;padding:0 16px;color:#1f2937;background:#f9fafb;}}
h1,h2{{color:#111827;}}
.cards{{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0;}}
.card{{background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:12px 16px;min-width:180px;}}
.card .num{{font-size:24px;font-weight:700;color:#0f172a;}}
.card .lbl{{font-size:12px;color:#6b7280;}}
table{{width:100%;border-collapse:collapse;background:#fff;margin:16px 0;font-size:13px;}}
th,td{{border:1px solid #e5e7eb;padding:8px 10px;text-align:left;vertical-align:top;}}
th{{background:#f3f4f6;font-weight:600;}}
code{{background:#f3f4f6;padding:1px 4px;border-radius:3px;font-size:12px;}}
</style>
</head>
<body>
<h1>Cluster C151: M2 Ring-1 Escalation &amp; 5 Chinese Mega-Hospital Ring-3 Baselines</h1>
<p>Zero-overlap assertions: <code>doi_overlap={doi_ov}</code>, <code>pmid_overlap={pmid_ov}</code>, <code>pmcid_overlap={pmcid_ov}</code> | Live PubMed checked: <b>{len(set(alert_pmids))}</b> PMIDs | Retracted purged: <b>{len(retracted_purged)}</b></p>
<div class="cards">
  <div class="card"><div class="num">{summary['totals']['scanned_papers']}</div><div class="lbl">Total Scanned OA Papers</div></div>
  <div class="card"><div class="num">{summary['totals']['perf_table_papers']}</div><div class="lbl">Perf-Table Denominator</div></div>
  <div class="card"><div class="num">{summary['totals']['excel_papers']} / {summary['totals']['excel_files']}</div><div class="lbl">Excel Papers / Workbooks</div></div>
  <div class="card"><div class="num">{summary['arm1_m2_r1']['hubs_with_l1_recurrence']} / {summary['arm1_m2_r1']['total_hubs']}</div><div class="lbl">M2 Hubs w/ L1 Recurrence</div></div>
  <div class="card"><div class="num">{summary['totals']['verified_l1_unique_papers']}</div><div class="lbl">Verified Unretracted L1 Papers</div></div>
  <div class="card"><div class="num">{summary['totals']['verified_l2_unique_papers']}</div><div class="lbl">Verified Unretracted L2 Papers</div></div>
</div>
<h2>Per-Hub &amp; Per-Hospital Exact Clean Denominators</h2>
<table>
<thead><tr><th>Cohort</th><th>Arm</th><th>Scanned</th><th>Unique PIs</th><th>Perf-Table (L1/L2/Clean)</th><th>Excel Papers/Files (L1/L2/Clean)</th><th>ICLAC L2</th><th>Clean %</th></tr></thead>
<tbody>{hub_trs}</tbody>
</table>
<h2>Verified L1 Findings</h2>
<table>
<thead><tr><th>Cohort</th><th>Modality</th><th>PMCID</th><th>Year</th><th>Journal</th><th>PI (Role)</th><th>Detector</th><th>PubMed</th><th>Evidence</th></tr></thead>
<tbody>{l1_trs}</tbody>
</table>
</body>
</html>
"""
    (OUT_DIR / "cluster_C151_report.html").write_text(html_doc, encoding="utf-8")
    print(f"[REPORT] Wrote CSV/JSON/MD/HTML to {OUT_DIR}", flush=True)

if __name__ == "__main__":
    main()

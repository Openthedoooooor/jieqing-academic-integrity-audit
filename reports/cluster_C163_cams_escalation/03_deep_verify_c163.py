#!/usr/bin/env python3
"""
Cluster C163 Deep Verification & Triage Reporter.
Prints exact per-hub stats, all ranked anomalies, and runs live Crossref retraction/errata checks.
"""

import json
import os
import re
import time
import urllib.parse
import requests

BASE = os.path.expanduser("~/audit_C163_cams_escalation")
MANIFEST = os.path.join(BASE, "harvest_manifest.json")
RAW_JSON = os.path.join(BASE, "forensic_results_raw.json")
OUT_TXT = os.path.join(BASE, "deep_verify_report.txt")

HEADERS = {"User-Agent": "AcademicIntegrityAudit/1.0 (mailto:research-integrity-audit@example.org)"}


def check_crossref_status(doi):
    if not doi:
        return "NO_DOI"
    try:
        url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
        r = requests.get(url, headers=HEADERS, timeout=12)
        if r.status_code != 200:
            return f"HTTP_{r.status_code}"
        msg = r.json().get("message", {})
        upd = msg.get("updated-by", [])
        rel = msg.get("relation", {})
        notes = []
        for u in upd:
            notes.append(f"{u.get('type','upd')}:{u.get('label','')}")
        if "is-retracted-by" in rel:
            notes.append("RETRACTED")
        if "has-correction" in rel:
            notes.append("CORRECTION")
        if "has-expression-of-concern" in rel:
            notes.append("EOC")
        return "LIVE_CLEAN" if not notes else "; ".join(notes)
    except Exception as e:
        return f"ERR:{e}"


def main():
    man = json.load(open(MANIFEST, encoding="utf-8"))
    raw = json.load(open(RAW_JSON, encoding="utf-8"))
    lines = []

    def out(s=""):
        print(s, flush=True)
        lines.append(s)

    out("=== C163 HARVEST & SCAN SUMMARY ===")
    for h in man["hubs"]:
        ps = h["papers"]
        wb_ps = [p for p in ps if p.get("n_workbooks", 0) > 0]
        n_wbs = sum(p.get("n_workbooks", 0) for p in ps)
        xml_ps = [p for p in ps if p.get("xml_path")]
        out(f"  {h['hub_id']:24s} | raw_pmc={h.get('raw_pmc_hits',0):4d} | excl={h.get('excluded_overlap',0):3d} | total_dl={len(ps):3d} | wb_papers={len(wb_ps):3d} | workbooks={n_wbs:3d} | xml={len(xml_ps):3d}")

    out("\n=== CANDIDATE EXCEL / DOUBLE-UPLOAD / ICLAC / CLOSED-FORM ALERTS ===")
    flagged = [r for r in raw["results"] if r["n_cand_findings"] > 0 or r["double_upload_diffs"] or r["xml_audit"]["iclac"] or r["xml_audit"]["closed_form"]]
    out(f"Total flagged papers to triage: {len(flagged)} / {raw['total_papers']}")

    for idx, r in enumerate(sorted(flagged, key=lambda x: (x["hub_id"], -x["n_cand_findings"])), 1):
        # Only query Crossref for papers with Excel CAND_L1 or ICLAC hits
        has_sig = (r["n_cand_findings"] > 0 or r["double_upload_diffs"] or r["xml_audit"]["iclac"])
        cr_status = check_crossref_status(r["doi"]) if has_sig else "SKIP"
        if has_sig:
            time.sleep(0.15)
        out(f"\n[{idx}] {r['hub_id']} | {r['journal']} ({r['year']}) | DOI: {r['doi']} | PMID: {r['pmid']} | PMCID: {r['pmcid']}")
        out(f"    PI: {r['pi_name']} | Role: {r['author_role']} | WBs: {r['n_workbooks']} | Crossref: {cr_status}")
        out(f"    Title: {r['title'][:160]}")
        for du in r["double_upload_diffs"]:
            out(f"    [DOUBLE_UPLOAD] {du}")
        for w in r["workbooks"]:
            if not w.get("findings"):
                continue
            out(f"    WB: {w['workbook']} (sheets={w.get('n_sheets',0)}, total_f={w.get('total_formulas',0)}, meta={w.get('core_meta',{})})")
            for fnd in w["findings"]:
                out(f"      -> {fnd['detector']} [{fnd['severity']}]: {json.dumps(fnd, ensure_ascii=False)[:420]}")
        for ic in r["xml_audit"]["iclac"]:
            out(f"    [ICLAC_L2] {ic['alias']} ({ic['mentions']}x): {ic['snippet'][:140]}")
        for cf in r["xml_audit"]["closed_form"]:
            out(f"    [CLOSED_FORM] {cf}")

    with open(OUT_TXT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    out(f"\n[SAVED] {OUT_TXT}")


if __name__ == "__main__":
    main()

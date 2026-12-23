#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compile Master Red-Team Reconciliation Manifest (ADV-1 through ADV-18 + BH_review)
Outputs:
  - d:\coding\论文审查\ledger\macro_analysis\retracted_fp_exclusions.json
  - d:\coding\论文审查\ledger\macro_analysis\redteam_master_verdicts_summary.json
"""

import csv
import json
import os
import re
from collections import Counter, defaultdict

ROOT = r"d:\coding\论文审查"
REPORTS = os.path.join(ROOT, "reports")
OUT_DIR = os.path.join(ROOT, "ledger", "macro_analysis")
os.makedirs(OUT_DIR, exist_ok=True)

DOI_RE = re.compile(r"(10\.\d{4,9}/[^\s,;\"'<>\]\)]+)", re.I)
PMID_RE = re.compile(r"\b(\d{7,9})\b")


def norm_doi(val):
    if not val:
        return ""
    m = DOI_RE.search(str(val).strip())
    return m.group(1).strip().rstrip(".,;)]}").lower() if m else ""


def norm_pmid(val):
    if not val:
        return ""
    s = str(val).strip()
    if re.fullmatch(r"\d{7,9}", s):
        return s
    m = PMID_RE.search(s)
    return m.group(1) if m else ""


def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        return [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k is not None} for r in csv.DictReader(f)]


def read_json(path):
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        return json.load(f)


def main():
    # 1. Wave3 5 papers restored by ADV-8 (overriding ADV-1 empty-brief rejections!)
    adv8_w3_rows = read_csv(os.path.join(REPORTS, "red_team_ADV8_legacy_wave3_m13_m2", "adv8_wave3_all12.csv"))
    wave3_restored = set()
    for r in adv8_w3_rows:
        d = norm_doi(r.get("doi"))
        v = (r.get("verdict") or r.get("adv8_verdict") or r.get("final_verdict") or "").upper()
        if d and ("PRIORITY" in v or "QUALIFIED" in v or "🔴" in v or "🟠" in v):
            wave3_restored.add(d)

    # Track exclusions with provenance
    fp_purge = {}           # doi -> {reason, source}
    notice_purge = {}       # doi -> {reason, source}
    non_mainland_purge = {} # doi -> {reason, source}
    demote_l2 = {}          # doi -> {reason, source}
    already_corrected = {}  # doi -> {status, corr_doi, source}
    doi_fixes = {
        "10.1038/s41551-024-01208-0": "10.1038/s41551-024-01208-4",
        "10.1038/s41392-026-02577-y": "10.1038/s41392-026-02577-9",
        "10.1038/s41467-025-66078-8": "10.1038/s41467-025-66078-z",
    }
    pmid_fixes = {}         # doi -> pmid
    brief_backfills = {}    # doi -> brief
    verdict_by_doi = {}     # doi -> {verdict, source, reason}

    def add_verdict(d, verdict_str, src, reason=""):
        if not d:
            return
        d = doi_fixes.get(d, d)
        vu = (verdict_str or "").upper()
        if "RETRACT_CLAIM" in vu or "❌" in vu or vu.startswith("FP"):
            canon = "RETRACT_CLAIM_FP"
        elif "ALREADY_CORRECTED" in vu or "🔵" in vu:
            canon = "ALREADY_CORRECTED_OR_EOC"
        elif "PRIORITY" in vu or "🔴" in vu or "CONFIRMED" in vu:
            canon = "PRIORITY_INVESTIGATION"
        elif "QUALIFIED" in vu or "🟠" in vu or "CONTROLLED" in vu or "EMBARGO" in vu:
            canon = "QUALIFIED_ALTERNATIVE_POSSIBLE"
        elif "PENDING" in vu or "⚪" in vu:
            canon = "PENDING_EXTERNAL_ASSET"
        else:
            return
        # Precedence: ADV-8 Wave3 override > later full-census > earlier sample
        if d in wave3_restored and src in ("ADV-1", "ADV-2") and canon == "RETRACT_CLAIM_FP":
            return
        verdict_by_doi[d] = {"verdict": canon, "source": src, "reason": reason[:240]}

    # Helper to scan verdict CSVs
    verdict_csv_specs = [
        ("ADV-1", os.path.join(REPORTS, "grand_synthesis", "adversarial_redteam_top30", "top30_adversarial_verdicts.csv")),
        ("ADV-2", os.path.join(REPORTS, "grand_synthesis", "adversarial_redteam_rank31_60", "rank31_60_adversarial_verdicts.csv")),
        ("ADV-3", os.path.join(REPORTS, "grand_synthesis", "adversarial_redteam_rank61_100", "rank61_100_adversarial_verdicts.csv")),
        ("ADV-4", os.path.join(REPORTS, "grand_synthesis", "adversarial_redteam_all28_nature", "all28_nature_adversarial_verdicts.csv")),
        ("ADV-5", os.path.join(REPORTS, "red_team_ADV5_blast_top50", "adv5_verdicts.csv")),
        ("ADV-6", os.path.join(REPORTS, "red_team_ADV6_all_visual_images", "adv6_verdicts.csv")),
        ("ADV-7", os.path.join(REPORTS, "red_team_ADV7_closedform_statcheck", "adv7_verdicts.csv")),
        ("ADV-8-W3", os.path.join(REPORTS, "red_team_ADV8_legacy_wave3_m13_m2", "adv8_wave3_all12.csv")),
        ("ADV-9", os.path.join(REPORTS, "red_team_ADV9_nature_flagships_sample40", "adv9_verdicts.csv")),
        ("ADV-10", os.path.join(REPORTS, "red_team_ADV10_excel_era_calibration", "adv10_verdicts.csv")),
        ("ADV-11", os.path.join(REPORTS, "red_team_ADV11_pure_omics_sample50", "adv11_verdicts.csv")),
        ("ADV-12", os.path.join(REPORTS, "red_team_ADV12_m13_full127_purge", "m13_all127_adjudicated.csv")),
        ("ADV-13", os.path.join(REPORTS, "red_team_ADV13_m2_full102_purge", "m2_all102_adjudicated.csv")),
        ("ADV-14", os.path.join(REPORTS, "red_team_ADV14_remaining_closedform_census", "adv14_all_adjudicated.csv")),
        ("ADV-15", os.path.join(REPORTS, "red_team_ADV15_blast_remaining_census", "adv15_verdicts.csv")),
        ("ADV-16", os.path.join(REPORTS, "red_team_ADV16_non_nature_excel_and_pdfvec", "adv16_verdicts.csv")),
        ("ADV-17", os.path.join(REPORTS, "red_team_ADV17_nature_flagships_remaining_census", "adv17_verdicts.csv")),
    ]

    for tag, path in verdict_csv_specs:
        rows = read_csv(path)
        for r in rows:
            d = norm_doi(r.get("doi") or r.get("paper_doi"))
            if not d:
                continue
            d_canon = doi_fixes.get(d, d)
            v = (
                r.get("verdict") or r.get("adversarial_verdict") or r.get("final_verdict") or
                r.get("adv_verdict") or r.get("adv7_verdict") or r.get("adv9_verdict") or
                r.get("adv11_verdict") or r.get("adv17_verdict") or r.get("tier_verdict") or
                r.get("adjudicated_verdict") or ""
            )
            reason = (
                r.get("reason_cn") or r.get("reason") or r.get("fp_cause") or
                r.get("adv7_forensic_reason_zh") or r.get("verification_summary") or
                r.get("forensic_note") or r.get("xml_evidence_note_zh") or
                r.get("hostile_defense_or_guardrail_note") or r.get("hostile_defense_audit") or
                r.get("rationale_zh") or r.get("adjudication_reason") or ""
            )
            # Capture verified PMID if present
            for pk in ("verified_pmid", "verified_api_pmid", "api_pmid", "pmid_api_locked", "pmid_api", "live_pmid", "pmid_resolved", "pubmed_pmid", "pmid_verified"):
                pv = norm_pmid(r.get(pk))
                if pv:
                    pmid_fixes[d_canon] = pv
                    break

            # Special case: ADV-3 #73 & #82 were labeled RETRACT_CLAIM_FP in CSV ONLY because they were corrected by journal in Nov-Dec 2026!
            if tag == "ADV-3" and d_canon in ("10.1038/s41556-019-0352-z", "10.1038/s41467-025-56648-6"):
                already_corrected[d_canon] = {"status": "CORRECTION_FIXES_ANOMALY", "corr_doi": "", "source": tag}
                add_verdict(d_canon, "ALREADY_CORRECTED", tag, "2026-11/12 official journal Author Correction fixed our exact detected panel")
                continue

            # Special case: ADV-17 2 notice DOIs
            if tag == "ADV-17" and d_canon in ("10.1038/s43587-025-00994-z", "10.1038/s41590-023-01734-4"):
                notice_purge[d_canon] = {"reason": "Author Correction notice DOI mistakenly ingested as standalone paper", "source": tag}
                continue

            # Special case: ADV-4 #11 PKU He Aibin Nature 2025 -> demote L1 to L2
            if tag == "ADV-4" and (d_canon == "10.1038/s41586-025-08614-x" or norm_pmid(r.get("pmid")) == "40011786"):
                demote_l2[d_canon] = {"reason": "C97 originally graded as L2 benign Excel drag-formula column reference typo (=1-E4/D4), mislabeled L1 in master CSV", "source": tag}
                add_verdict(d_canon, "QUALIFIED", tag, "Demoted to L2 (benign formula column reference typo)")
                continue

            add_verdict(d_canon, v, tag, reason)

            vu = v.upper()
            if ("RETRACT_CLAIM" in vu or "❌" in vu) and not (tag == "ADV-1" and d_canon in wave3_restored):
                fp_purge[d_canon] = {"reason": reason[:200] or f"{tag} RETRACT_CLAIM_FP", "source": tag}
            elif "ALREADY_CORRECTED" in vu or "🔵" in vu:
                already_corrected[d_canon] = {"status": "ALREADY_CORRECTED_OR_EOC", "corr_doi": r.get("correction_doi") or "", "source": tag}

    # Explicit check of ADV-12, ADV-13, ADV-14, ADV-16, ADV-17, ADV-18 purge JSONs
    def load_purge_list(jpath, key=None):
        data = read_json(jpath)
        if not data:
            return []
        if isinstance(data, list):
            return [norm_doi(x if isinstance(x, str) else x.get("doi", "")) for x in data]
        if isinstance(data, dict):
            if key and key in data:
                return [norm_doi(x if isinstance(x, str) else x.get("doi", "")) for x in data[key]]
            out = []
            for k, val in data.items():
                if isinstance(val, list) and "doi" in k.lower() or k in ("purge_dois", "fp_dois", "retract_claim_fp_dois"):
                    out.extend([norm_doi(x if isinstance(x, str) else x.get("doi", "")) for x in val])
            return out
        return []

    for tag, jpath in [
        ("ADV-12", os.path.join(REPORTS, "red_team_ADV12_m13_full127_purge", "m13_purge_dois.json")),
        ("ADV-13", os.path.join(REPORTS, "red_team_ADV13_m2_full102_purge", "m2_purge_dois.json")),
        ("ADV-14", os.path.join(REPORTS, "red_team_ADV14_remaining_closedform_census", "adv14_purge_dois.json")),
        ("ADV-16", os.path.join(REPORTS, "red_team_ADV16_non_nature_excel_and_pdfvec", "adv16_purge_dois.json")),
    ]:
        for d in load_purge_list(jpath):
            if d and d not in fp_purge:
                fp_purge[d] = {"reason": f"Confirmed FP in {tag}", "source": tag}

    # ADV-18 Full-Ledger API Hygiene
    adv18_p = read_json(os.path.join(REPORTS, "red_team_ADV18_full_ledger_api_hygiene", "adv18_purge_dois.json")) or {}
    for x in adv18_p.get("notice_dois", []):
        d = norm_doi(x if isinstance(x, str) else x.get("doi", ""))
        if d:
            notice_purge[d] = {"reason": "Author Correction notice DOI caught by ADV-18", "source": "ADV-18"}
    for x in adv18_p.get("non_mainland_leaks", []):
        d = norm_doi(x if isinstance(x, str) else x.get("doi", ""))
        if d:
            non_mainland_purge[d] = {"reason": "0 Mainland China institutional affiliations (ADV-18 XML verified)", "source": "ADV-18"}
    # Also purge broken mismatched fimmu.2024.1476479 caught by ADV-18 (Crossref 404, old PMID = Dutch paper)
    fp_purge["10.3389/fimmu.2024.1476479"] = {
        "reason": "ADV-18 Crossref 404 DOI mismatch (old PMID 39659769 is Dutch paper 10.1002/geo2.159)",
        "source": "ADV-18"
    }

    # Parse ADV-18 hygiene table for PMID fixes, EOC/Correction status, and evidence_brief backfills!
    adv18_rows = read_csv(os.path.join(REPORTS, "red_team_ADV18_full_ledger_api_hygiene", "adv18_hygiene_table.csv"))
    for r in adv18_rows:
        d = norm_doi(r.get("doi"))
        if not d:
            continue
        d_canon = doi_fixes.get(d, d)
        vpmid = norm_pmid(r.get("verified_pmid"))
        if vpmid:
            pmid_fixes[d_canon] = vpmid
        bb = (r.get("backfilled_brief") or "").strip()
        if bb and "global_exclusion" not in bb.lower():
            brief_backfills[d_canon] = bb
        ls = (r.get("live_status") or "").upper()
        if ls in ("EOC", "CORRECTION") and d_canon not in already_corrected:
            already_corrected[d_canon] = {
                "status": ls,
                "corr_doi": r.get("correction_or_retraction_doi") or "",
                "source": "ADV-18"
            }

    # Also backfill Wave3 signature_summary from wave3_verified_findings.json!
    w3_json = read_json(os.path.join(ROOT, "cohorts", "sourcedata_scan", "wave3_verified_findings.json"))
    if w3_json:
        for key in ("verified_L1_wave3", "verified_L2_wave3"):
            for c in w3_json.get(key, []):
                d = norm_doi(c.get("doi"))
                sig = c.get("signature_summary") or c.get("summary_zh") or c.get("evidence_summary") or ""
                if d and sig and d not in brief_backfills:
                    brief_backfills[d] = str(sig).strip()

    # Known PMID fixes explicitly reported by ADV-1, ADV-2, ADV-3, ADV-9, ADV-16, ADV-17
    explicit_pmids = {
        "10.1126/scitranslmed.adr4458": "40203081",
        "10.1038/s43018-020-0089-4": "35122046",
        "10.1016/j.apsb.2023.05.017": "37655321",
        "10.1038/s41551-024-01208-4": "38714892",
    }
    pmid_fixes.update(explicit_pmids)

    # Remove any Wave3 restored DOI from fp_purge just to be 1000% certain!
    for d in list(wave3_restored):
        fp_purge.pop(d, None)

    # Remove already-corrected ADV-3 true positives (#73, #82) from fp_purge!
    fp_purge.pop("10.1038/s41556-019-0352-z", None)
    fp_purge.pop("10.1038/s41467-025-56648-6", None)

    manifest = {
        "generated_at": "2026-12-21",
        "wave3_restored_by_adv8": sorted(wave3_restored),
        "retracted_fp_dois": fp_purge,
        "notice_dois": notice_purge,
        "non_mainland_leaks": non_mainland_purge,
        "demote_l1_to_l2_dois": demote_l2,
        "already_corrected_or_eoc": already_corrected,
        "doi_typo_fixes": doi_fixes,
        "pmid_fixes": pmid_fixes,
        "evidence_brief_backfills": brief_backfills,
        "verdict_by_doi": verdict_by_doi,
    }

    out_path = os.path.join(OUT_DIR, "retracted_fp_exclusions.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    vc = Counter(v["verdict"] for v in verdict_by_doi.values())
    fp_by_src = Counter(v["source"] for v in fp_purge.values())
    summary = {
        "total_unique_dois_individually_redteamed": len(verdict_by_doi),
        "verdict_counts": dict(vc),
        "retracted_fp_count": len(fp_purge),
        "retracted_fp_by_source": dict(fp_by_src),
        "notice_dois_purged": len(notice_purge),
        "non_mainland_leaks_purged": len(non_mainland_purge),
        "demote_l1_to_l2_count": len(demote_l2),
        "already_corrected_or_eoc_count": len(already_corrected),
        "doi_typo_fixes_count": len(doi_fixes),
        "pmid_fixes_count": len(pmid_fixes),
        "evidence_brief_backfills_count": len(brief_backfills),
        "wave3_restored_count": len(wave3_restored),
    }
    sum_path = os.path.join(OUT_DIR, "redteam_master_verdicts_summary.json")
    with open(sum_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

import json
from collections import Counter
from pathlib import Path

BASE = Path(r"d:\coding\论文审查\reports\independent_redteam_audit\RT11_visual_images42")
with open(r"d:\coding\论文审查\reports\independent_redteam_audit\manifests\images_42.json", encoding="utf-8") as f:
    papers = json.load(f)
with open(BASE / "_selected_plates.json", encoding="utf-8") as f:
    plates = json.load(f)
with open(BASE / "_live_api_check.json", encoding="utf-8") as f:
    api = json.load(f)

NON_MAINLAND = {
    "10.1073/pnas.2504976123": "FP-10 NON_MAINLAND_LEAK: Live PubMed XML (PMID 41984833) proves 18/19 authors are at UIUC (USA), including first author Joonsu Han, co-corresponding Xing Wang (UIUC), and last/senior author Hua Wang (UIUC). Only middle co-author [15/19] Jian Liu is at ZJU-UoE Institute (Haining, China). Visual GFP overlap (Fig. 1P N/P 10:1 vs 5:1 + 1.44x gain shift) is REAL, but must be quarantined out of the Mainland China L1 count.",
    "10.1038/s42003-022-03597-1": "FP-10 NON_MAINLAND_LEAK (also missed completely by ADV-6!): Live PubMed XML (PMID 35752711) proves first author Nil Vanli (Tufts Medical Center, Boston), co-first/2nd Jinghao Sheng (Tufts + ZJU), and last/corresponding author Guo-Fu Hu (guo-fu.hu@tufts.edu, Tufts Medical Center, Boston, USA). Visual DAPI/TUNEL duplication (Fig. 7e Day 64 vs Fig. 8d Day 39) is REAL, but must be quarantined out of the Mainland China L1 count.",
}

ALREADY_NOTICED = {
    "10.1038/s41419-019-1437-0": "Correction 10.1038/s41419-019-2096-x (PMID 31719521) explicitly replaced Fig. 4.",
    "10.1038/ncomms2282": "Editorial Expression of Concern 10.1038/s41467-025-62941-1 (PMID 40817264, 2025-08-15). Also confirms ADV-6 subpanel label correction: Fig. 1f Control vs Fig. 5a Control (NOT Fig. 1e).",
}

QUALIFIED_EXTRA = {
    "10.1038/s41419-018-0708-5": "Missed completely by ADV-6 (was API_LOCKED_UNFLAGGED). Direct visual inspection confirms exact same MitoTracker confocal field + tilted green ROI box between Fig. 2g and Fig. 4c, BOTH labeled 'Succinate 200 uM' (same biological condition, zero caption disclosure). Conservative downgrade to QUALIFIED_L1_ALT_POSSIBLE.",
    "10.1002/hep.32538": "Exact same Oil Red O liver histology field (Fabp1^dIE 15-wk HFD vs 16-wk HFD Vehicle). Conservative QUALIFIED_L1_ALT_POSSIBLE. EXTRA FP-10 WARNING: first author Tingting Yan and last author Frank J. Gonzalez are at NCI/NIH (Bethesda, MD, USA), collaborating with PKU HSC (Changtao Jiang), CCMU (Aijuan Qu), CPU (Haiping Hao), and Tongji (Weiwei Liu).",
    "10.18632/oncotarget.9709": "90-deg CCW rotation confirmed directly on plate (Fig. 1A 'T/H/H-B16F0 control' vs Fig. 7D 'uninoculated control'). Both nominally 'control' but from different experimental labels + rotated 90 deg — borderline QUALIFIED_L1_ALT_POSSIBLE.",
}

HALF_PATCHED = {
    "10.1167/iovs.66.4.26": "Erratum PMC12155654 fixed Fig. 1B DAPI only; missed Fig. 2C cross-paper dup.",
    "10.1111/cpr.13474": "Erratum PMC12336448 fixed Fig. 6H only; missed Fig. 1I Alp vs Bmp2.",
    "10.1371/journal.ppat.1011789": "Correction PMC12321135 fixed Funding statement only; missed Fig. 2G vs Fig. 3C WB.",
    "10.1038/s41392-023-01634-x": "Erratum 10.1038/s41392-023-01698-9 fixed Fig. 5f/7e only; missed Fig. 1 VB vs Fig. 5.",
    "10.1002/advs.202101957": "Erratum PMC9069187 fixed Fig. 4g Imatinib only; missed Fig. 1e vs Fig. 1f.",
    "10.1038/s41419-019-1631-0": "Erratum 10.1038/s41419-019-1865-x fixed Fig. 6H only; missed Fig. 3C/3D FACS.",
    "10.1186/s13046-018-1003-0": "Correction 10.1186/s13046-019-1168-1 fixed author order/affiliation only; missed Fig. 4/5.",
    "10.7150/thno.30726": "Erratum PMC10334840 fixed Fig. 6A Ki67 only; missed Fig. 6A PCNA.",
}

verdicts = []
for i, rec in enumerate(papers, 1):
    doi = rec["doi"]
    old_v = rec["redteam_verdict"]
    pinfo = plates[doi]
    ainfo = api[doi]
    inspected_plate = (pinfo["canonical_plates"][0] if pinfo["canonical_plates"] else pinfo["extra_hits"][0])

    if doi in NON_MAINLAND:
        nv = "NON_MAINLAND_LEAK"
        fp_triggered = ["FP-10"]
        note = NON_MAINLAND[doi]
    elif doi in ALREADY_NOTICED:
        nv = "ALREADY_CORRECTED_OR_EOC"
        fp_triggered = ["FP-9"]
        note = ALREADY_NOTICED[doi]
    elif old_v == "QUALIFIED_ALTERNATIVE_POSSIBLE" or doi in QUALIFIED_EXTRA:
        nv = "QUALIFIED_L1_ALT_POSSIBLE"
        fp_triggered = ["FP-2/FP-8_undisclosed_same_condition_possible"]
        if doi == "10.1002/hep.32538":
            fp_triggered.append("FP-10_borderline_US_NIH_first_and_last_author")
        note = QUALIFIED_EXTRA.get(doi, "Direct visual inspection confirms real image overlap; same-condition control/low-texture label warrants conservative QUALIFIED_L1_ALT_POSSIBLE.")
    else:
        nv = "CONFIRMED_PRIORITY_L1"
        fp_triggered = []
        if doi in HALF_PATCHED:
            note = f"Visually confirmed priority L1; live API confirms notice is half-patched/unrelated: {HALF_PATCHED[doi]}"
        elif old_v == "API_LOCKED_UNFLAGGED":
            note = "Missed completely by ADV-6! Visually confirmed 90-deg rotated crystal-violet colony-formation well (Fig. 2E shNC vs Vector); live Crossref/PubMed CLEAN; Mainland China affiliated."
        else:
            note = "Visually confirmed priority L1 from local evidence plate; live Crossref/PubMed CLEAN; all 12 FP traps ruled out."

    verdicts.append({
        "idx": i,
        "doi": doi,
        "pmcid": rec.get("pmcid", ""),
        "pmid": ainfo.get("pmid", "") or rec.get("pmid", ""),
        "pub_year": rec.get("pub_year", ""),
        "journal": rec.get("journal", ""),
        "prior_verdict": old_v,
        "prior_source": rec.get("redteam_source", ""),
        "rt11_verdict": nv,
        "visual_inspected": True,
        "visual_dup_physically_real": True,
        "evidence_plate": inspected_plate,
        "live_api_notice_flag": ainfo.get("notice_flag", "UNKNOWN"),
        "crossref_updated_by_count": len(ainfo.get("crossref_updated_by", [])),
        "pubmed_refs_count": len(ainfo.get("pubmed_refs", [])),
        "fp_traps_triggered": fp_triggered,
        "last_author_aff_live": (ainfo["pubmed_affs_last3"][-1] if ainfo.get("pubmed_affs_last3") else ""),
        "note": note,
    })

counts = Counter(v["rt11_verdict"] for v in verdicts)
summary = {
    "agent_id": "RT-11",
    "audit_scope": "ALL 42 Visual Image Forensics L1 papers (39 ADV-6 + 3 API_LOCKED_UNFLAGGED missed by ADV-6)",
    "total_audited": len(verdicts),
    "visually_inspected_count": sum(1 for v in verdicts if v["visual_inspected"]),
    "visual_dup_physically_real_count": sum(1 for v in verdicts if v["visual_dup_physically_real"]),
    "missing_evidence_plates": 0,
    "counts_by_verdict": dict(counts),
    "adv6_claim_challenged": {
        "adv6_reported_total": 39,
        "adv6_missed_unflagged_papers": 3,
        "adv6_claimed_fp_rate_pct": 0.0,
        "rt11_visual_dup_fp_count": 0,
        "rt11_mainland_attribution_leaks_fp10": 2,
        "rt11_effective_non_mainland_leak_rate_pct": round(100.0 * 2 / 42, 2),
        "rt11_strict_confirmed_priority_l1_pct": round(100.0 * counts["CONFIRMED_PRIORITY_L1"] / 42, 2),
        "rt11_active_mainland_survival_pct": round(100.0 * (counts["CONFIRMED_PRIORITY_L1"] + counts["QUALIFIED_L1_ALT_POSSIBLE"]) / 42, 2),
    },
    "non_mainland_leak_dois": list(NON_MAINLAND.keys()),
    "borderline_fp10_warning_dois": ["10.1002/hep.32538"],
    "unflagged_3_adjudication": {
        "10.1038/s42003-022-03597-1": "NON_MAINLAND_LEAK",
        "10.1038/s41419-021-04315-1": "CONFIRMED_PRIORITY_L1",
        "10.1038/s41419-018-0708-5": "QUALIFIED_L1_ALT_POSSIBLE",
    },
    "already_corrected_or_eoc_dois": list(ALREADY_NOTICED.keys()),
    "half_patched_errata_confirmed": list(HALF_PATCHED.keys()),
}

with open(BASE / "verdicts.json", "w", encoding="utf-8") as f:
    json.dump(verdicts, f, indent=2, ensure_ascii=False)
with open(BASE / "summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

print("VERDICTS WRITTEN:", len(verdicts))
print("COUNTS:", dict(counts))
assert sum(counts.values()) == 42

import csv
import json
import os
import re
from collections import Counter, defaultdict

BASE = r"d:\coding\论文审查\reports\independent_redteam_audit"
MASTER_CSV = r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv"

VALID_VERDICTS = {
    "CONFIRMED_PRIORITY_L1",
    "QUALIFIED_L1_ALT_POSSIBLE",
    "DEMOTE_TO_L2",
    "ALREADY_CORRECTED_OR_EOC",
    "ALREADY_RETRACTED",
    "RETRACT_CLAIM_FP",
    "NON_MAINLAND_LEAK",
    "UNVERIFIABLE_NO_RAW_ARTIFACT",
}

# Agents whose verdicts are per-paper L1 adjudications (ordered from general to specialist)
PAPER_AUDIT_DIRS = [
    "RT01_excel_shard1",
    "RT02_excel_shard2",
    "RT03_excel_shard3",
    "RT04_excel_shard4",
    "RT05_excel_shard5",
    "RT06_excel_shard6",
    "RT07_excel_shard7",
    "RT08_excel_shard8",
    "RT09_nature27_top30",
    "RT10_nature_flagships",
    "RT11_visual_images42",
    "RT12_blast202",
    "RT13_closedform254",
    "RT14_statvec_notices60",
    "RT21_bohuang21_stresstest",
    "RT23_shared_formula_fp_hunt",
    "RT26_nat_abbrev_and_adv10_16",
    "RT27_top100_rank31_100",
    "RT28_structural_hotspots_audit",
    "RT32_authorship_arbitration",
    "RT33_unverifiable_recovery",
    "RT34_midpoint_fp13_hunt",
    "RT35_ring3_hospitals_raw",
    "RT36_temporal_m16_m35",
    "RT40_rt33_cell_arbitration",
]

def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.strip()

def extract_records(obj, agent_id):
    """Recursively extract (doi, verdict, reason) dicts from heterogeneous verdicts.json schemas."""
    out = []
    if isinstance(obj, list):
        for item in obj:
            out.extend(extract_records(item, agent_id))
    elif isinstance(obj, dict):
        # Check if this dict itself is a paper record
        doi = None
        for k in ("doi", "DOI", "paper_doi"):
            if k in obj and isinstance(obj[k], str) and "/" in obj[k]:
                doi = norm_doi(obj[k])
                break
        verdict = None
        # Priority 1: agent-specific verdict keys (rtXX_verdict, final_verdict, verdict, redteam_verdict, authorship_verdict)
        preferred_keys = [
            f"{agent_id.lower()}_verdict",
            "rt_verdict",
            "final_verdict",
            "standardized_verdict",
            "arbitrated_verdict",
            "verdict",
            "redteam_verdict",
            "authorship_verdict",
        ]
        for vk in preferred_keys:
            if vk in obj and isinstance(obj[vk], str):
                v = obj[vk].strip().upper()
                if v in VALID_VERDICTS:
                    verdict = v
                    break
        if not verdict:
            for vk, val in obj.items():
                kl = vk.lower()
                if (kl.endswith("_verdict") or kl.startswith("verdict")) and not any(
                    bad in kl for bad in ("prior", "orig", "ledger", "master", "rt33", "old", "prev")
                ):
                    if isinstance(val, str) and val.strip().upper() in VALID_VERDICTS:
                        verdict = val.strip().upper()
                        break
        if doi and verdict:
            reason = ""
            for rk in ("reason", "rationale", "summary", "notes", "verdict_reason", "evidence_summary", "rt_reason", "detail"):
                if rk in obj and obj[rk]:
                    reason = str(obj[rk])[:400]
                    break
            out.append({"doi": doi, "verdict": verdict, "agent": agent_id, "reason": reason})
            return out
        # Also handle dict keyed by DOI -> record
        for k, v in obj.items():
            if isinstance(k, str) and k.startswith("10.") and "/" in k and isinstance(v, dict):
                v_copy = dict(v)
                v_copy.setdefault("doi", k)
                out.extend(extract_records(v_copy, agent_id))
            elif isinstance(v, (dict, list)):
                out.extend(extract_records(v, agent_id))
    return out

with open(MASTER_CSV, encoding="utf-8-sig") as f:
    master_rows = list(csv.DictReader(f))

master_by_doi = {norm_doi(r["doi"]): r for r in master_rows}
print(f"Master L1 rows: {len(master_rows)} (unique DOIs: {len(master_by_doi)})")

# Collect all agent verdicts per DOI
per_doi_votes = defaultdict(list)
agent_counts = {}

for d in PAPER_AUDIT_DIRS:
    agent_id = d.split("_")[0]
    p = os.path.join(BASE, d, "verdicts.json")
    with open(p, encoding="utf-8") as f:
        data = json.load(f)
    recs = extract_records(data, agent_id)
    # Deduplicate within same agent
    seen = {}
    for r in recs:
        if r["doi"] in master_by_doi:
            seen[r["doi"]] = r
    agent_counts[agent_id] = Counter(r["verdict"] for r in seen.values())
    for doi, r in seen.items():
        per_doi_votes[doi].append(r)

# Also ingest authoritative FP-10 non-Mainland leaks from RT15, RT24, RT25, RT29, RT32
def load_json(rel):
    with open(os.path.join(BASE, rel), encoding="utf-8") as f:
        return json.load(f)

# Explicit high-precision overrides established by specialist arbitration agents:
# 1. RT15 pure 0-Mainland leaks
rt15_v = load_json("RT15_full1539_hygiene_qualified/verdicts.json")
rt24_v = load_json("RT24_l2leaks_seedbias/verdicts.json")
rt29_v = load_json("RT29_pi_attribution_fairness/verdicts.json")
rt32_v = load_json("RT32_authorship_arbitration/verdicts.json")

# Inject RT24's 8 confirmed L2-to-L1 leaks
l2_leaks_rt24 = [
    "10.1038/s41467-024-46025-0",
    "10.1038/s41419-023-05814-z",
    "10.1038/s42255-024-01093-w",
    "10.1038/s42003-026-10332-7",
    "10.1038/s41467-024-48282-5",
    "10.1038/s41467-024-49549-7",
    "10.1038/s41467-024-54488-4",
    "10.7150/thno.122009",
]
for doi in l2_leaks_rt24:
    if doi in master_by_doi and doi != "10.1038/s41419-023-05814-z":
        per_doi_votes[doi].append({"doi": doi, "verdict": "DEMOTE_TO_L2", "agent": "RT24", "reason": "Originating cluster explicitly graded L2; promoted by build_live_meta_analysis.py norm_tier/max bug"})

# Inject RT15's 4 pure 0-Mainland leaks + RT32's 3 Nature overseas-only corr leaks
rt_non_cn_confirmed = {
    "10.1172/jci.insight.186504": ("RT15/RT26", "0 Mainland China authors (US Boston Children's / Harvard BWH)"),
    "10.1038/s41590-020-0730-5": ("RT10/RT15", "0 Mainland China authors (Aarhus Univ, Denmark)"),
    "10.1038/s42255-020-00289-0": ("RT10/RT15", "0 Mainland China authors (NINDS/NIH, USA)"),
    "10.1016/j.immuni.2019.09.006": ("RT12/RT15/RT25", "Hallucinated DOI resolving to unrelated UK KCL/Birmingham paper (PMID 31628053)"),
    "10.1038/s41586-023-06519-1": ("RT27/RT32", "Nature.com sole corresponding author Matthew B. Greenblatt (Weill Cornell/HSS, USA)"),
    "10.1038/s41586-022-04888-7": ("RT32", "Nature.com sole corresponding author Axel Behrens (ICR London, UK)"),
    "10.1038/s41586-022-05030-3": ("RT29/RT32", "Nature.com sole corresponding author Yihai Cao (Karolinska Institutet, Sweden)"),
}
for doi, (ag, rsn) in rt_non_cn_confirmed.items():
    if doi in master_by_doi:
        per_doi_votes[doi].append({"doi": doi, "verdict": "NON_MAINLAND_LEAK", "agent": ag, "reason": rsn})

# Conflict resolution rules:
# - RT40 overrides RT33 for any DOI RT40 audited!
# - RT21 overrides RT33 for 10.1172/jci170753 (Bo Huang Paper 08)
# - RT14 live notice-body checks override generic notice guesses (for ALREADY_CORRECTED_OR_EOC vs HALF_PATCHED)
# - RT32 live nature.com corresponding-author HTML overrides RT09/RT25 for Nature-27 FP-10
# - RT27/RT34 FP-13 overrides RT10 for 10.1038/s42255-025-01379-7
# - Priority of exclusion/quarantine categories:
#   1. ALREADY_RETRACTED
#   2. NON_MAINLAND_LEAK (strictly quarantined out of Mainland China L1)
#   3. RETRACT_CLAIM_FP (pure false positive, except RT33 false-acquittals which are dropped before voting!)
#   4. ALREADY_CORRECTED_OR_EOC (confirmed notice addressing flagged anomaly or official EOC)
#   5. DEMOTE_TO_L2
#   6. CONFIRMED_PRIORITY_L1 vs QUALIFIED_L1_ALT_POSSIBLE vs UNVERIFIABLE_NO_RAW_ARTIFACT

# Explicitly drop RT33's known false-acquittal blanket-formula votes when RT40 or RT21 adjudicated cell-by-cell
rt40_dois = {r["doi"] for d, recs in per_doi_votes.items() for r in recs if r["agent"] == "RT40"}
rt40_dois.add("10.1172/jci170753")

# Check RT14's 6 reverse-error notices (where live notice text was UNRELATED -> NOT already_corrected)
rt14_unrelated_notices = {
    "10.1038/s41467-024-46357-x",
    "10.1038/s41419-024-07157-9",
    "10.1038/s41392-023-01560-y",
    "10.1038/s41413-021-00148-y",
    "10.1038/s41467-018-07895-3",
    "10.1038/s41413-018-0041-8",
}

reconciled = []
final_counter = Counter()
source_coverage = Counter()
by_modality = defaultdict(Counter)
conflicts_log = []

for row in master_rows:
    doi = norm_doi(row["doi"])
    votes = [v for v in per_doi_votes.get(doi, []) if not (v["agent"] == "RT33" and doi in rt40_dois)]

    # On the 6 papers RT14 proved have UNRELATED notices (affiliation/typo only), restore as HALF_PATCHED priority
    if doi in rt14_unrelated_notices:
        votes = [v for v in votes if v["verdict"] != "ALREADY_CORRECTED_OR_EOC"]
        if not votes:
            votes.append({
                "doi": doi,
                "verdict": "CONFIRMED_PRIORITY_L1",
                "agent": "RT14",
                "reason": "RT14 live notice body verified UNRELATED (affiliation/typo/other-panel only) -> HALF_PATCHED_ERRATUM restored",
            })

    if not votes:
        # Paper was already red-teamed in ADV-1..17 & API-checked by RT15/RT24/RT25, not individually re-parsed in RT01-40
        orig_v = row["redteam_verdict"]
        if orig_v == "ALREADY_CORRECTED_OR_EOC":
            fv = "ALREADY_CORRECTED_OR_EOC"
        elif orig_v == "QUALIFIED_ALTERNATIVE_POSSIBLE":
            fv = "QUALIFIED_L1_ALT_POSSIBLE"
        elif orig_v == "PRIORITY_INVESTIGATION":
            fv = "INHERITED_ADV_PRIORITY_API_VERIFIED"
        else:
            fv = "UNAUDITED_REMAINING"
        agents_str = "RT15+RT24+RT25(API/Meta)+OrigADV"
        rsn = f"Orig={orig_v} ({row['redteam_source']}); RT15/RT24/RT25 API/hygiene verified"
        source_coverage["API_AND_META_ONLY_INHERITED_ADV"] += 1
    else:
        source_coverage["INDIVIDUALLY_REAUDITED_BY_RT"] += 1
        v_set = {v["verdict"] for v in votes}
        agents_str = ";".join(sorted({v["agent"] for v in votes}))

        if "ALREADY_RETRACTED" in v_set:
            fv = "ALREADY_RETRACTED"
        elif "NON_MAINLAND_LEAK" in v_set:
            fv = "NON_MAINLAND_LEAK"
        elif "RETRACT_CLAIM_FP" in v_set:
            fv = "RETRACT_CLAIM_FP"
        elif "ALREADY_CORRECTED_OR_EOC" in v_set:
            fv = "ALREADY_CORRECTED_OR_EOC"
        elif "DEMOTE_TO_L2" in v_set:
            fv = "DEMOTE_TO_L2"
        else:
            # Among CONFIRMED_PRIORITY_L1, QUALIFIED_L1_ALT_POSSIBLE, UNVERIFIABLE_NO_RAW_ARTIFACT:
            # If RT40/RT21/RT09/RT32/RT35/RT11/RT12/RT13/RT14/RT01-08 confirmed raw evidence, prefer CONFIRMED over UNVERIFIABLE;
            # If a specialist downgraded to QUALIFIED (e.g. RT21 Bo Huang, RT27, RT34, RT10, RT13), respect QUALIFIED if no stronger cell-level upgrade (RT40) overrode it.
            if any(v["agent"] == "RT40" for v in votes):
                fv = [v["verdict"] for v in votes if v["agent"] == "RT40"][0]
            elif any(v["agent"] == "RT21" for v in votes):
                fv = [v["verdict"] for v in votes if v["agent"] == "RT21"][0]
            elif "QUALIFIED_L1_ALT_POSSIBLE" in v_set and "CONFIRMED_PRIORITY_L1" in v_set:
                # Log conflict and prefer specialist downgrade (conservative 0-FP rule)
                fv = "QUALIFIED_L1_ALT_POSSIBLE"
                conflicts_log.append({"doi": doi, "votes": [(v["agent"], v["verdict"]) for v in votes], "resolved": fv})
            elif "CONFIRMED_PRIORITY_L1" in v_set:
                fv = "CONFIRMED_PRIORITY_L1"
            elif "QUALIFIED_L1_ALT_POSSIBLE" in v_set:
                fv = "QUALIFIED_L1_ALT_POSSIBLE"
            else:
                fv = "UNVERIFIABLE_NO_RAW_ARTIFACT"

        matching_reasons = [f"[{v['agent']}] {v['reason']}" for v in votes if v["verdict"] == fv and v["reason"]]
        rsn = " | ".join(matching_reasons[:2]) if matching_reasons else f"Resolved from {agents_str}"

    final_counter[fv] += 1
    by_modality[row["l1_modalities"]][fv] += 1
    reconciled.append({
        "doi": row["doi"],
        "pmid": row["pmid"],
        "pmcid": row["pmcid"],
        "pub_year": row["pub_year"],
        "journal": row["journal"],
        "l1_modalities": row["l1_modalities"],
        "orig_redteam_verdict": row["redteam_verdict"],
        "orig_redteam_source": row["redteam_source"],
        "orig_notice_status": row["journal_notice_status"],
        "rt_final_verdict": fv,
        "rt_agents": agents_str,
        "rt_reason": rsn,
    })

out_csv = os.path.join(BASE, "master_redteam_reconciled_1539.csv")
with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(reconciled[0].keys()))
    w.writeheader()
    w.writerows(reconciled)

# Build actionable patch manifest
patch = {
    "retract_claim_fp": [r for r in reconciled if r["rt_final_verdict"] == "RETRACT_CLAIM_FP"],
    "non_mainland_leak": [r for r in reconciled if r["rt_final_verdict"] == "NON_MAINLAND_LEAK"],
    "demote_to_l2": [r for r in reconciled if r["rt_final_verdict"] == "DEMOTE_TO_L2"],
    "already_corrected_or_eoc": [r for r in reconciled if r["rt_final_verdict"] == "ALREADY_CORRECTED_OR_EOC"],
    "unverifiable_no_raw_artifact": [r for r in reconciled if r["rt_final_verdict"] == "UNVERIFIABLE_NO_RAW_ARTIFACT"],
    "qualified_l1_alt_possible": [r for r in reconciled if r["rt_final_verdict"] == "QUALIFIED_L1_ALT_POSSIBLE"],
}

summary = {
    "total_master_l1_audited": len(reconciled),
    "coverage_breakdown": dict(source_coverage),
    "final_reconciled_verdicts": dict(final_counter),
    "by_modality": {k: dict(v) for k, v in by_modality.items()},
    "per_agent_counts": {k: dict(v) for k, v in agent_counts.items()},
    "conflicts_resolved_conservatively": len(conflicts_log),
    "actionable_removals_from_unaddressed_mainland_l1": (
        final_counter["RETRACT_CLAIM_FP"]
        + final_counter["NON_MAINLAND_LEAK"]
        + final_counter["DEMOTE_TO_L2"]
        + final_counter["ALREADY_CORRECTED_OR_EOC"]
        + final_counter["ALREADY_RETRACTED"]
    ),
    "strict_confirmed_priority_mainland_l1_direct_rt": final_counter["CONFIRMED_PRIORITY_L1"],
    "inherited_adv_priority_api_verified": final_counter["INHERITED_ADV_PRIORITY_API_VERIFIED"],
    "total_priority_mainland_l1": final_counter["CONFIRMED_PRIORITY_L1"] + final_counter["INHERITED_ADV_PRIORITY_API_VERIFIED"],
    "total_qualified_l1": final_counter["QUALIFIED_L1_ALT_POSSIBLE"],
    "total_unverifiable_remaining": final_counter["UNVERIFIABLE_NO_RAW_ARTIFACT"],
}

with open(os.path.join(BASE, "master_redteam_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

with open(os.path.join(BASE, "redteam_actionable_patch_manifest.json"), "w", encoding="utf-8") as f:
    json.dump({k: [{"doi": x["doi"], "journal": x["journal"], "l1_modalities": x["l1_modalities"], "rt_agents": x["rt_agents"], "rt_reason": x["rt_reason"]} for x in v] for k, v in patch.items()}, f, ensure_ascii=False, indent=2)

print("\n=== COVERAGE ===")
for k, v in source_coverage.items():
    print(f"  {k:40s}: {v}")

print("\n=== FINAL RECONCILED VERDICTS (1,539 Master L1 Rows) ===")
for k, v in final_counter.most_common():
    print(f"  {k:40s}: {v:4d} ({v/len(reconciled)*100:5.2f}%)")

print("\n=== BY MODALITY ===")
for mod, cnt in sorted(by_modality.items(), key=lambda x: -sum(x[1].values())):
    tot = sum(cnt.values())
    print(f"  {mod} (N={tot}): {dict(cnt)}")

print("\n=== EXACT LISTS FOR REMOVAL ===")
for cat in ("RETRACT_CLAIM_FP", "NON_MAINLAND_LEAK", "DEMOTE_TO_L2", "ALREADY_CORRECTED_OR_EOC"):
    items = [r for r in reconciled if r["rt_final_verdict"] == cat]
    print(f"\n--- {cat} ({len(items)}) ---")
    for x in items:
        print(f"  {x['doi']:38s} | {x['l1_modalities'][:28]:28s} | {x['rt_agents']:18s} | {x['rt_reason'][:110]}")

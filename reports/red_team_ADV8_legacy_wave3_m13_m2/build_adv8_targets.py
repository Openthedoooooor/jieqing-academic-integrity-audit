import json
import os
import random
from collections import Counter, defaultdict
import pandas as pd

SEED = 20261208
OUT_DIR = r"d:\coding\论文审查\reports\red_team_ADV8_legacy_wave3_m13_m2"
os.makedirs(OUT_DIR, exist_ok=True)

master = pd.read_csv(r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv")

# ---------------------------------------------------------
# 1. Wave3_NaturePortfolio_SourceData (ALL 12 papers)
# ---------------------------------------------------------
w3_master = master[master["source_streams"].fillna("").str.contains("Wave3_NaturePortfolio_SourceData", regex=False)].copy()
with open(r"d:\coding\论文审查\cohorts\sourcedata_scan\wave3_verified_findings.json", "r", encoding="utf-8") as f:
    w3j = json.load(f)
w3_map = {str(x.get("doi", "")).lower(): x for x in w3j.get("verified_L1_wave3", [])}

# Cross-check with ADV-1 top30 verdicts
adv1_map = {}
adv1_path = r"d:\coding\论文审查\reports\grand_synthesis\adversarial_redteam_top30\top30_adversarial_verdicts.csv"
if os.path.exists(adv1_path):
    adv1_df = pd.read_csv(adv1_path)
    for _, r in adv1_df.iterrows():
        adv1_map[str(r.get("doi", "")).lower()] = dict(r)

wave3_targets = []
for _, r in w3_master.iterrows():
    doi = str(r["doi"]).strip()
    orig = w3_map.get(doi.lower(), {})
    adv1 = adv1_map.get(doi.lower())
    wave3_targets.append({
        "paper_uid": str(r["paper_uid"]),
        "doi": doi,
        "journal": str(r["journal"]),
        "pub_year": int(r["pub_year"]) if pd.notna(r["pub_year"]) else None,
        "title": str(r.get("title", "")),
        "institution": str(r.get("institution", "")),
        "pi_or_corresponding": str(r.get("pi_or_corresponding", "")),
        "original_claim": orig,
        "adv1_verdict": str(adv1.get("verdict", "")) if adv1 else "",
        "adv1_reason": str(adv1.get("reason", "")) if adv1 else "",
        "adv1_pmid": str(adv1.get("api_pmid", "")) if adv1 else "",
    })

# ---------------------------------------------------------
# Helper: Stratified sampling with fixed SEED
# ---------------------------------------------------------
def stratified_sample(items, stratum_fn, n_total, seed):
    rng = random.Random(seed)
    groups = defaultdict(list)
    for it in items:
        groups[stratum_fn(it)].append(it)
    # Sort keys and items deterministically
    keys = sorted(groups.keys())
    for k in keys:
        groups[k].sort(key=lambda x: x["pmcid"])
        rng.shuffle(groups[k])
    total = len(items)
    # Proportional allocation with largest remainder, ensuring at least 1 per non-empty stratum if len(keys) <= n_total
    exact = {k: len(groups[k]) * n_total / total for k in keys}
    alloc = {k: int(exact[k]) for k in keys}
    for k in keys:
        if alloc[k] == 0 and len(groups[k]) > 0 and sum(alloc.values()) < n_total:
            alloc[k] = 1
    rem = n_total - sum(alloc.values())
    if rem > 0:
        order = sorted(keys, key=lambda k: (-(exact[k] - alloc[k]), k))
        for k in order:
            if rem <= 0:
                break
            if alloc[k] < len(groups[k]):
                alloc[k] += 1
                rem -= 1
    elif rem < 0:
        order = sorted(keys, key=lambda k: (exact[k] - alloc[k], k))
        for k in order:
            if rem >= 0:
                break
            if alloc[k] > 1:
                alloc[k] -= 1
                rem += 1
    chosen = []
    for k in keys:
        for it in groups[k][:alloc[k]]:
            it["stratum"] = k
            chosen.append(it)
    return chosen, {k: (alloc[k], len(groups[k])) for k in keys}

# ---------------------------------------------------------
# 2. method_M13_regression_closure (N=30 from 127 master)
# ---------------------------------------------------------
m13_master = master[master["source_streams"].fillna("").str.contains("method_M13_regression_closure", regex=False)].copy()
m13_hits = pd.read_csv(r"d:\coding\论文审查\reports\method_M13_regression_closure\verified_new_hits.csv")
m13_hits_map = {str(r["pmcid"]).strip(): r.to_dict() for _, r in m13_hits[m13_hits["tier"] == "L1"].iterrows()}

# Load detailed broken row evidence from m13_verified_audit_v2.json
m13_detail_map = {}
m13_v2_path = r"d:\coding\论文审查\reports\method_M13_regression_closure\m13_verified_audit_v2.json"
if os.path.exists(m13_v2_path):
    with open(m13_v2_path, "r", encoding="utf-8") as f:
        m13_v2 = json.load(f)
    if isinstance(m13_v2, dict):
        for k, v in m13_v2.items():
            if isinstance(v, list):
                for row in v:
                    if isinstance(row, dict) and row.get("pmcid"):
                        m13_detail_map[str(row["pmcid"]).strip()] = row
    elif isinstance(m13_v2, list):
        for row in m13_v2:
            if isinstance(row, dict) and row.get("pmcid"):
                m13_detail_map[str(row["pmcid"]).strip()] = row

m13_pool = []
for _, r in m13_master.iterrows():
    pmcid = str(r["pmcid"]).strip()
    hit = m13_hits_map.get(pmcid, {})
    det = m13_detail_map.get(pmcid, {})
    checks_str = str(hit.get("checks", ""))
    primary_check = checks_str.split(",")[0].split(";")[0].strip() if checks_str and checks_str != "nan" else "UNKNOWN"
    m13_pool.append({
        "paper_uid": str(r["paper_uid"]),
        "doi": str(r["doi"]),
        "pmcid": pmcid,
        "pmid": str(int(r["pmid"])) if pd.notna(r["pmid"]) else "",
        "journal": str(r["journal"]),
        "pub_year": int(r["pub_year"]) if pd.notna(r["pub_year"]) else None,
        "title": str(r.get("title", "")),
        "n_broken_rows": int(hit["n_broken_rows"]) if pd.notna(hit.get("n_broken_rows")) else None,
        "max_ratio": float(hit["max_ratio"]) if pd.notna(hit.get("max_ratio")) else None,
        "checks": checks_str,
        "primary_check": primary_check,
        "reason": str(hit.get("reason", "")),
        "live_status": str(hit.get("live_status", "")),
        "summary_zh_or_en": str(hit.get("summary_zh_or_en", "")),
        "detail_checks": det.get("findings") or det.get("broken_rows") or det.get("checks") or [],
    })

def m13_stratum(it):
    c = it["checks"]
    if "C1" in c:
        return "C1_OR_expB"
    if "C2" in c:
        return "C2_Wald_B_SE"
    if "C3" in c:
        return "C3_OR_CI_Pgt1"
    if "C4" in c:
        return "C4_P_flip_CI"
    return "OTHER"

m13_sample, m13_alloc = stratified_sample(m13_pool, m13_stratum, 30, SEED)

# ---------------------------------------------------------
# 3. method_M2_aimed_f1_youden_audit (N=30 from 102 master)
# ---------------------------------------------------------
m2_master = master[master["source_streams"].fillna("").str.contains("method_M2_aimed_f1_youden_audit", regex=False)].copy()
m2_hits = pd.read_csv(r"d:\coding\论文审查\reports\method_M2_aimed_f1_youden_audit\verified_new_hits.csv")
m2_hits_map = {str(r["pmcid"]).strip(): r.to_dict() for _, r in m2_hits[m2_hits["tier"] == "L1"].iterrows()}

m2_pool = []
for _, r in m2_master.iterrows():
    pmcid = str(r["pmcid"]).strip()
    hit = m2_hits_map.get(pmcid, {})
    m2_pool.append({
        "paper_uid": str(r["paper_uid"]),
        "doi": str(r["doi"]),
        "pmcid": pmcid,
        "pmid": str(int(r["pmid"])) if pd.notna(r["pmid"]) else "",
        "journal": str(r["journal"]),
        "pub_year": int(r["pub_year"]) if pd.notna(r["pub_year"]) else None,
        "title": str(hit.get("title") or r.get("title", "")),
        "top_detector": str(hit.get("top_detector", "UNKNOWN")),
        "detectors": str(hit.get("detectors", "")),
        "n_events": int(hit["n_events"]) if pd.notna(hit.get("n_events")) else None,
        "table_label": str(hit.get("table_label", "")),
        "row_label": str(hit.get("row_label", "")),
        "observed": str(hit.get("observed", "")),
        "expected": str(hit.get("expected", "")),
        "diff": str(hit.get("diff", "")),
        "pubmed_status": str(hit.get("pubmed_status", "")),
        "summary_en": str(hit.get("summary_en", "")),
    })

m2_sample, m2_alloc = stratified_sample(m2_pool, lambda it: it["top_detector"], 30, SEED)

out = {
    "seed": SEED,
    "wave3_count": len(wave3_targets),
    "m13_pool_count": len(m13_pool),
    "m13_sample_count": len(m13_sample),
    "m13_alloc": m13_alloc,
    "m2_pool_count": len(m2_pool),
    "m2_sample_count": len(m2_sample),
    "m2_alloc": m2_alloc,
    "wave3": wave3_targets,
    "m13_sample": m13_sample,
    "m2_sample": m2_sample,
}
out_path = os.path.join(OUT_DIR, "adv8_targets_input.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print(f"Saved {out_path}")
print(f"Wave3: {len(wave3_targets)} (ADV-1 already audited: {sum(1 for x in wave3_targets if x['adv1_verdict'])})")
for x in wave3_targets:
    oc = x["original_claim"]
    print(f"  {x['doi']} | {x['journal']} ({x['pub_year']}) | adv1={x['adv1_verdict'] or 'NEW'} | keys={list(oc.keys())[:6]}")
print(f"\nM13 alloc (sample/pool): {m13_alloc}")
print(f"M2 alloc (sample/pool): {m2_alloc}")

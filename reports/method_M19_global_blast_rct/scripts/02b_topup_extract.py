#!/usr/bin/env python3
"""
Method Wave M19 - Step 2b:
Top up cohort_manifest_m19.json and results/extracted_oligos_m19.jsonl
using topup_pool_m19.json so M19 reaches EXACT final quotas:
  CHINA = 250, US_EU = 250, ROW = 100
Updates extraction_stats_m19.json with exact combined denominators.
Removes stale BLAST outputs so Step 3 reruns cleanly on the complete N=600 cohort.
"""
import concurrent.futures
import importlib.util
import json
import random
import time
from pathlib import Path

BASE = Path.home() / "audit_M19_global_blast_rct"
RES_DIR = BASE / "results"
COHORT_PATH = BASE / "cohort_manifest_m19.json"
OLIGOS_PATH = RES_DIR / "extracted_oligos_m19.jsonl"
STATS_PATH = RES_DIR / "extraction_stats_m19.json"
TOPUP_PATH = BASE / "topup_pool_m19.json"

spec = importlib.util.spec_from_file_location("ext", str(BASE / "02_extract_oligos_m19.py"))
ext = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ext)

FINAL_TARGETS = {"CHINA": 250, "US_EU": 250, "ROW": 100}
TESTABLE_ASSAYS = {"qPCR", "shRNA", "siRNA"}


def main():
    cohort = json.load(open(COHORT_PATH, encoding="utf-8"))
    oligos = [json.loads(l) for l in open(OLIGOS_PATH, encoding="utf-8")]
    stats = json.load(open(STATS_PATH, encoding="utf-8"))
    topup = json.load(open(TOPUP_PATH, encoding="utf-8"))

    seen_pmcids = {c["pmcid"] for c in cohort}
    cur_counts = {r: sum(1 for c in cohort if c["region"] == r) for r in ("CHINA", "US_EU", "ROW")}
    print(f"Current cohort counts: {cur_counts}", flush=True)

    rng = random.Random(20261230)
    t0 = time.time()
    changed = False

    for reg in ("US_EU", "ROW"):
        need = FINAL_TARGETS[reg] - cur_counts[reg]
        if need <= 0:
            print(f"[{reg}] already at {cur_counts[reg]}/{FINAL_TARGETS[reg]} — skip top-up.", flush=True)
            continue
        cands = [p for p in topup.get(reg, []) if p["pmcid"] not in seen_pmcids]
        rng.shuffle(cands)
        rs = stats["region_stats"].setdefault(reg, {"target": FINAL_TARGETS[reg], "accepted": cur_counts[reg], "scanned": 0, "esm_dl": 0, "esm_ok": 0, "units_by_channel": {}, "units_by_assay": {}})
        added = 0
        idx = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            while added < need and idx < len(cands):
                chunk = cands[idx:idx + 36]
                idx += 36
                futs = [ex.submit(ext.process_one, p) for p in chunk]
                for fut in concurrent.futures.as_completed(futs):
                    paper, recs, st = fut.result()
                    rs["scanned"] += 1
                    rs["esm_dl"] += st["esm_dl"]
                    rs["esm_ok"] += st["esm_ok"]
                    testable = [r for r in recs if r["assay_type"] in TESTABLE_ASSAYS]
                    n_oligos = sum((1 if r["fwd_seq"] else 0) + (1 if r["rev_seq"] else 0) + (1 if r["target_seq"] else 0) for r in testable)
                    if n_oligos >= 2 and added < need:
                        added += 1
                        cur_counts[reg] += 1
                        changed = True
                        p_copy = dict(paper)
                        p_copy["paper_species"] = st.get("paper_species", "unknown")
                        p_copy["n_units_extracted"] = len(recs)
                        p_copy["n_testable_units"] = len(testable)
                        p_copy["n_testable_oligos"] = n_oligos
                        cohort.append(p_copy)
                        seen_pmcids.add(p_copy["pmcid"])
                        oligos.extend(recs)
                        for r in recs:
                            ch = r["source_channel"]
                            ay = r["assay_type"]
                            rs["units_by_channel"][ch] = rs["units_by_channel"].get(ch, 0) + 1
                            rs["units_by_assay"][ay] = rs["units_by_assay"].get(ay, 0) + 1
                print(f"  [TOPUP {reg}] {cur_counts[reg]}/{FINAL_TARGETS[reg]} (added={added}/{need}, scanned_total={rs['scanned']}, {time.time()-t0:.1f}s)", flush=True)
        rs["accepted"] = cur_counts[reg]
        rs["hit_rate_pct"] = round(100.0 * rs["accepted"] / max(rs["scanned"], 1), 2)

    if changed:
        COHORT_PATH.write_text(json.dumps(cohort, indent=1), encoding="utf-8")
        with open(OLIGOS_PATH, "w", encoding="utf-8") as f:
            for r in oligos:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        stats["total_cohort_papers"] = len(cohort)
        stats["total_units"] = len(oligos)
        STATS_PATH.write_text(json.dumps(stats, indent=2), encoding="utf-8")
        # Remove old blast tsv if present so step 3 runs fresh on exact N=600
        old_blast = RES_DIR / "blast_hm_refseq_m19.tsv"
        if old_blast.exists():
            old_blast.unlink()
    print(f"FINAL COHORT COUNTS: {cur_counts} (total={len(cohort)}, units={len(oligos)})", flush=True)


if __name__ == "__main__":
    main()

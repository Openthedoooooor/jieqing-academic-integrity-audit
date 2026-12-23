#!/usr/bin/env python3
"""
Method Wave M19 - Step 1b (Top-up):
Since random US/EU PMC OA papers carry ~24.7% extractable >=2-oligo tables
(vs ~43.4% for Mainland China), fetch an additional strictly random,
zero-overlap pool of pure US_EU (500 XMLs) and ROW (200 XMLs) papers
so M19 hits EXACT final quotas: CHINA=250, US_EU=250, ROW=100.
"""
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path.home() / "audit_M19_global_blast_rct"))
import importlib.util
spec = importlib.util.spec_from_file_location("disc", str(Path.home() / "audit_M19_global_blast_rct" / "01_discover_and_classify.py"))
disc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(disc)

BASE = Path.home() / "audit_M19_global_blast_rct"
EXCL_PATH = BASE / "global_exclusion_m19.json"
POOL_PATH = BASE / "candidate_pool_m19.json"
TOPUP_OUT = BASE / "topup_pool_m19.json"
DL_DIR = BASE / "downloads"

TOPUP_TARGETS = {"US_EU": 550, "ROW": 200}
YEARS = [2023, 2024, 2025, 2026]
SEED = 20261229


def main():
    rng = random.Random(SEED)
    excl = json.load(open(EXCL_PATH, encoding="utf-8"))
    ex_dois = set(excl["dois"])
    ex_pmids = set(excl["pmids"])
    ex_pmcids = set(excl["pmcids"])

    old_pool = json.load(open(POOL_PATH, encoding="utf-8"))
    seen_pmcids = set()
    for reg, items in old_pool.items():
        for rec in items:
            seen_pmcids.add(rec["pmcid"])
            if rec.get("doi"):
                ex_dois.add(rec["doi"])
            if rec.get("pmid"):
                ex_pmids.add(rec["pmid"])

    pool = {"US_EU": [], "ROW": []}
    if TOPUP_OUT.exists():
        old_t = json.load(open(TOPUP_OUT, encoding="utf-8"))
        for r in ("US_EU", "ROW"):
            pool[r] = old_t.get(r, [])
            for rec in pool[r]:
                seen_pmcids.add(rec["pmcid"])

    region_queries = {
        "US_EU": '"United States"[Affiliation] OR "USA"[Affiliation] OR "United Kingdom"[Affiliation] OR "Germany"[Affiliation] OR "France"[Affiliation] OR "Netherlands"[Affiliation] OR "Switzerland"[Affiliation] OR "Sweden"[Affiliation] OR "Italy"[Affiliation] OR "Spain"[Affiliation] OR "Belgium"[Affiliation] OR "Denmark"[Affiliation]',
        "ROW": '"Japan"[Affiliation] OR "Korea"[Affiliation] OR "Australia"[Affiliation] OR "Canada"[Affiliation] OR "India"[Affiliation] OR "Brazil"[Affiliation] OR "Singapore"[Affiliation] OR "Israel"[Affiliation] OR "Taiwan"[Affiliation] OR "Turkey"[Affiliation] OR "Iran"[Affiliation] OR "Egypt"[Affiliation]',
    }

    for reg, rq in region_queries.items():
        if len(pool[reg]) >= TOPUP_TARGETS[reg]:
            continue
        ids_all = []
        for yr in YEARS:
            try:
                off = rng.randint(500, 12000)
                ids, cnt = disc.esearch_year_region(yr, rq, retmax=2000, retstart=off)
                ids = [x for x in dict.fromkeys(ids) if f"PMC{x}" not in ex_pmcids and f"PMC{x}" not in seen_pmcids]
                rng.shuffle(ids)
                ids_all.extend(ids[:400])
                print(f"topup esearch {reg} {yr} off={off}: total={cnt}, clean={len(ids[:400])}", flush=True)
                time.sleep(0.5)
            except Exception as e:
                print(f"WARN topup esearch {reg} {yr}: {e}", flush=True)
        rng.shuffle(ids_all)

        idx = 0
        batches = 0
        while len(pool[reg]) < TOPUP_TARGETS[reg] and idx < len(ids_all):
            batch = ids_all[idx:idx + 20]
            idx += 20
            try:
                xml_map = disc.fetch_xml_batch(batch)
                batches += 1
            except Exception as e:
                print(f"WARN fetch {reg}: {e}", flush=True)
                time.sleep(2)
                continue
            for pmcid, xb in xml_map.items():
                if pmcid in ex_pmcids or pmcid in seen_pmcids:
                    continue
                rec = disc.parse_pmc_meta_and_region(xb)
                if not rec or rec["region"] != reg:
                    continue
                if rec["doi"] and rec["doi"] in ex_dois:
                    continue
                if rec["pmid"] and rec["pmid"] in ex_pmids:
                    continue
                xp = DL_DIR / f"{pmcid}.xml"
                xp.write_bytes(xb)
                rec["xml_path"] = str(xp)
                pool[reg].append(rec)
                seen_pmcids.add(pmcid)
                if len(pool[reg]) >= TOPUP_TARGETS[reg]:
                    break
            if batches % 5 == 0:
                print(f"TOPUP PROGRESS: US_EU={len(pool['US_EU'])}/{TOPUP_TARGETS['US_EU']} ROW={len(pool['ROW'])}/{TOPUP_TARGETS['ROW']}", flush=True)
                TOPUP_OUT.write_text(json.dumps(pool), encoding="utf-8")
            time.sleep(0.5)

    TOPUP_OUT.write_text(json.dumps(pool), encoding="utf-8")
    print(f"TOPUP DONE: US_EU={len(pool['US_EU'])} ROW={len(pool['ROW'])}", flush=True)


if __name__ == "__main__":
    main()

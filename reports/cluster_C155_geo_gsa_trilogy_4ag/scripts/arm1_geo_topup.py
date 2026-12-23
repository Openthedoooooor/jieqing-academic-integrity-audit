#!/usr/bin/env python3
"""Top up arm1_geo_rct.json from 86 CN / 94 US-EU to exact 100 CN / 100 US-EU."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "audit_C155"))
import arm1_geo_fast as g

OUT_PATH = Path.home() / "audit_C155" / "arm1_geo_rct.json"
d = json.loads(OUT_PATH.read_text(encoding="utf-8"))

for key, reg, target in [("china", "CHINA", 100), ("useu", "USEU", 100)]:
    cur = d[key]["papers"]
    have_pmids = {p["pmid"] for p in cur}
    need = target - len(cur)
    if need <= 0:
        print(f"[{reg}] already {len(cur)}/{target}")
        continue
    print(f"[{reg}] need {need} more to reach {target}", flush=True)
    # Grab 2025-first/balanced candidates from EuropePMC skipping existing PMIDs
    aff = '(AFF:"China" OR AFF:"Chinese")' if reg == "CHINA" else (
        '(AFF:"USA" OR AFF:"United States" OR AFF:"United Kingdom" OR AFF:"Germany" '
        'OR AFF:"France" OR AFF:"Switzerland" OR AFF:"Netherlands" OR AFF:"Sweden") '
        'NOT (AFF:"China" OR AFF:"Chinese")'
    )
    added = 0
    for yr in ["2025", "2024", "2023"]:
        if len(cur) >= target:
            break
        q = (
            f'{aff} AND PUB_YEAR:{yr} AND OPEN_ACCESS:y AND IN_PMC:y '
            f'AND "Data Availability" AND "GSE" AND ("deposited" OR "submitted") '
            f'AND ("Gene Expression Omnibus" OR "GEO")'
        )
        r = g.req_get(
            "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
            params={"query": q, "format": "json", "pageSize": 100, "resultType": "core", "cursorMark": "*"},
            delay=0.2,
        )
        if not r or r.status_code != 200:
            continue
        for rec in r.json().get("resultList", {}).get("result", []):
            if len(cur) >= target:
                break
            pmid = str(rec.get("pmid") or "").strip()
            pmcid = str(rec.get("pmcid") or "").strip().upper()
            doi = g.norm_doi(rec.get("doi") or "")
            pub_date = str(rec.get("firstPublicationDate") or f"{yr}-06-01")
            if yr == "2025" and pub_date > g.CUTOFF_DATE:
                continue
            if not pmid or not pmcid or not doi or pmid in have_pmids or pmid in g.EXCL_PMIDS or pmcid in g.EXCL_PMCIDS or doi in g.EXCL_DOIS:
                continue
            if "retract" in str(rec.get("pubTypeList", "")).lower() or "retracted" in (rec.get("title") or "").lower():
                continue
            authors = rec.get("authorList", {}).get("author", [])
            if not authors:
                continue
            last = authors[-1]
            affs = [a["affiliation"] for a in last.get("authorAffiliationDetailsList", {}).get("authorAffiliation", []) if isinstance(a, dict) and a.get("affiliation")]
            if last.get("affiliation"):
                affs.append(last["affiliation"])
            aff_str = " ".join(affs).lower()
            if reg == "CHINA":
                if not any(k in aff_str for k in ["china", "beijing", "shanghai", "guangzhou", "wuhan", "nanjing", "hangzhou", "chengdu", "shenzhen", "tianjin", "xian", "xi'an"]):
                    continue
            else:
                if any(k in aff_str for k in ["china", "beijing", "shanghai", "guangzhou", "hong kong", "taiwan"]):
                    continue
                if not any(k in aff_str for k in ["usa", "united states", "uk", "united kingdom", "germany", "france", "switzerland", "netherlands", "sweden", "massachusetts", "california", "new york", "london", "oxford"]):
                    continue
            cand = {
                "region": reg, "pmid": pmid, "pmcid": pmcid, "doi": doi, "year": yr,
                "pub_date": pub_date, "journal": rec.get("journalTitle") or "",
                "title": rec.get("title") or "",
                "pi_name": last.get("fullName") or "", "last_aff": aff_str[:220],
            }
            res = g.process_one(cand)
            if res is None:
                continue
            cur.append(res)
            have_pmids.add(pmid)
            added += 1
            print(f"  [+{reg}] {len(cur)}/{target} PMID={pmid} status={res['paper_status']}", flush=True)
    # Recompute stats
    acc_all = [a for x in cur for a in x["acc_results"]]
    d[key]["papers"] = cur
    d[key]["stats"] = {
        "region": reg, "n_papers": len(cur),
        "public_papers": sum(1 for x in cur if x["paper_status"] == "PUBLIC"),
        "private_embargoed_papers": sum(1 for x in cur if x["paper_status"] == "PRIVATE_EMBARGOED"),
        "not_found_typo_papers": sum(1 for x in cur if x["paper_status"] == "NOT_FOUND_OR_TYPO"),
        "other_papers": sum(1 for x in cur if x["paper_status"] not in ("PUBLIC", "PRIVATE_EMBARGOED", "NOT_FOUND_OR_TYPO")),
        "acc_total": len(acc_all),
        "acc_public": sum(1 for a in acc_all if a["status"] == "PUBLIC"),
        "acc_private_embargoed": sum(1 for a in acc_all if a["status"] == "PRIVATE_EMBARGOED"),
        "acc_not_found_typo": sum(1 for a in acc_all if a["status"] == "NOT_FOUND_OR_TYPO"),
    }
    print(f"[TOPUP DONE {reg}] added={added} stats={d[key]['stats']}", flush=True)

OUT_PATH.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
print("Saved topped-up arm1_geo_rct.json")

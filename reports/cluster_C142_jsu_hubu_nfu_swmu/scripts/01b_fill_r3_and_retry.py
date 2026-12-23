import json
import os
import re
import time
import requests

WORK_DIR = os.path.expanduser("~/audit_C142")
with open(os.path.join(WORK_DIR, "excluded_ids.json"), "r", encoding="utf-8") as f:
    EXCL = json.load(f)
with open(os.path.join(WORK_DIR, "01_manifest.json"), "r", encoding="utf-8") as f:
    MANIFEST = json.load(f)

EXCL_DOIS = set(d.lower() for d in EXCL["excluded_dois"])
EXCL_PMIDS = set(EXCL["excluded_pmids"])
EXCL_PMCIDS = set(c.upper() for c in EXCL["excluded_pmcids"])

SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "ScientificIntegrityAudit/C142 (academic research)"})
EPMC_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"


def norm_doi(d):
    if not d:
        return ""
    d = d.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.strip().rstrip(".,;")


def epmc_search(query, max_results=400, sort="P_PDATE_D desc"):
    results = []
    cursor = "*"
    retries = 0
    while len(results) < max_results:
        params = {
            "query": query,
            "format": "json",
            "pageSize": min(100, max_results - len(results)),
            "cursorMark": cursor,
            "resultType": "core",
            "sort": sort,
        }
        try:
            r = SESSION.get(EPMC_URL, params=params, timeout=45)
            if r.status_code != 200:
                print(f"  WARN HTTP {r.status_code} for {query[:70]}", flush=True)
                retries += 1
                if retries >= 3:
                    break
                time.sleep(2)
                continue
            retries = 0
            data = r.json()
            hits = data.get("resultList", {}).get("result", [])
            if not hits:
                break
            results.extend(hits)
            nc = data.get("nextCursorMark")
            if not nc or nc == cursor:
                break
            cursor = nc
            time.sleep(0.25)
        except Exception as e:
            print(f"  ERR {e}", flush=True)
            retries += 1
            if retries >= 3:
                break
            time.sleep(2)
    return results


def get_authors(rec):
    return rec.get("authorList", {}).get("author", []) or []


def get_aff_str(author):
    affs = []
    if author.get("affiliation"):
        affs.append(str(author["affiliation"]))
    aid = author.get("authorAffiliationDetailsList", {}) or {}
    for item in aid.get("authorAffiliation", []) or []:
        if item.get("affiliation"):
            affs.append(str(item["affiliation"]))
    return " | ".join(affs)


def is_retracted(rec):
    title = (rec.get("title") or "").lower()
    if title.startswith("retracted:") or title.startswith("retraction:") or "retraction note" in title:
        return True
    pubtypes = [str(p).lower() for p in (rec.get("pubTypeList", {}).get("pubType", []) or [])]
    return any("retracted publication" in p or "retraction of publication" in p for p in pubtypes)


def is_excluded(rec):
    doi = norm_doi(rec.get("doi"))
    pmid = str(rec.get("pmid") or "").strip()
    pmcid = str(rec.get("pmcid") or "").strip().upper()
    return (doi and doi in EXCL_DOIS) or (pmid and pmid in EXCL_PMIDS) or (pmcid and pmcid in EXCL_PMCIDS)


def is_exact_author(rec, first_name_pat, last_name, aff_pat):
    for a in get_authors(rec):
        ln = (a.get("lastName") or "").strip().lower()
        fn = (a.get("firstName") or "").strip().lower()
        aff = get_aff_str(a)
        if ln == last_name.lower() and re.match(first_name_pat, fn, re.I):
            if re.search(aff_pat, aff, re.I):
                return True, f"{a.get('firstName', '')} {a.get('lastName', '')}".strip(), aff
    return False, "", ""


def is_last_author_exact_inst(rec, inst_pat, exclude_pat=None):
    authors = get_authors(rec)
    if not authors:
        return None
    la = authors[-1]
    aff_list = []
    aid = la.get("authorAffiliationDetailsList", {}) or {}
    for item in aid.get("authorAffiliation", []) or []:
        if item.get("affiliation"):
            aff_list.append(str(item["affiliation"]))
    if not aff_list and la.get("affiliation"):
        aff_list.append(str(la["affiliation"]))
    if not aff_list:
        return None
    primary_aff = aff_list[0]
    if not re.search(inst_pat, primary_aff, re.I):
        return None
    if exclude_pat and re.search(exclude_pat, primary_aff, re.I):
        return None
    pi_name = f"{la.get('firstName', '')} {la.get('lastName', '')}".strip()
    if not pi_name:
        pi_name = (la.get("fullName") or "").strip()
    return {"pi_name": pi_name, "primary_aff": primary_aff}


def summarize_rec(rec, cohort, extra=None):
    d = {
        "cohort": cohort,
        "doi": norm_doi(rec.get("doi")),
        "pmid": str(rec.get("pmid") or "").strip(),
        "pmcid": str(rec.get("pmcid") or "").strip().upper(),
        "year": str(rec.get("pubYear") or ""),
        "journal": rec.get("journalTitle") or "",
        "title": (rec.get("title") or "").strip()[:220],
        "hasSuppl": rec.get("hasSuppl") or "",
        "isOpenAccess": rec.get("isOpenAccess") or "",
        "inPMC": rec.get("inPMC") or "",
    }
    if extra:
        d.update(extra)
    return d


def journal_priority(j):
    jl = (j or "").lower()
    if "nat commun" in jl or "nature communications" in jl:
        return 0
    if "commun biol" in jl or "communications biology" in jl:
        return 1
    if jl == "nature" or jl.startswith("nat ") or "nature " in jl:
        return 2
    if "sci adv" in jl or "science advances" in jl or "elife" in jl or "plos biol" in jl:
        return 3
    if "commun " in jl or "cell rep" in jl or "j clin invest" in jl or "signal transduct" in jl or "cell discov" in jl:
        return 4
    if "sci rep" in jl or "scientific reports" in jl:
        return 5
    return 6


# 1. Retry Yan Yan JSU
print("=== Retry Yan Yan (JSU Chemistry) ===", flush=True)
existing_hy = {r["pmcid"] for r in MANIFEST["JSU_Pengwei_Huo_Yan_Yan"]}
q_yy = 'AUTH:"Yan Yan" AND AFF:"Jiangsu University" AND OPEN_ACCESS:Y AND IN_PMC:Y'
hits_yy = epmc_search(q_yy, max_results=150)
print(f"Yan Yan raw hits: {len(hits_yy)}", flush=True)
added = 0
for rec in hits_yy:
    if is_retracted(rec) or is_excluded(rec):
        continue
    ok2, _, aaff2 = is_exact_author(rec, r"^yan$", "yan", r"jiangsu\s+university.*chem|chem.*jiangsu\s+university")
    if not ok2:
        continue
    pmcid = (rec.get("pmcid") or "").upper()
    if not pmcid or pmcid in existing_hy:
        continue
    existing_hy.add(pmcid)
    MANIFEST["JSU_Pengwei_Huo_Yan_Yan"].append(
        summarize_rec(rec, "JSU_Pengwei_Huo_Yan_Yan", {"pi_name": "Yan Yan", "author_role": "corr_or_coauthor", "aff": aaff2[:220]})
    )
    added += 1
print(f"Added {added} Yan Yan papers -> total Huo/Yan: {len(MANIFEST['JSU_Pengwei_Huo_Yan_Yan'])}", flush=True)

# 2. Ring-3 using exact mandatory-Excel Nature Portfolio / SciAdv / eLife / PLOS Biol / Commun ISSNs!
# Nat Commun: 2041-1723, Commun Biol: 2399-3642, Nat Metab: 2522-5812, Nat Aging: 2662-8465,
# Nat Cancer: 2662-1347, Nat Chem Biol: 1552-4450, Nat Plants: 2055-0278, Nat Microbiol: 2058-5276,
# Nat Chem: 1755-4330, Nat Catal: 2520-1158, Nat Mater: 1476-1122, Nat Sustain: 2398-9629,
# Sci Adv: 2375-2548, Commun Chem: 2399-3669, Commun Mater: 2662-4443, eLife: 2050-084X,
# PLOS Biol: 1545-7885, Nature: 0028-0836, Cell Discov: 2056-5968, STTT: 2059-3635
ISSN_Q = (
    '(ISSN:"2041-1723" OR ISSN:"2399-3642" OR ISSN:"2399-3669" OR ISSN:"2662-4443" OR '
    'ISSN:"2375-2548" OR ISSN:"2050-084X" OR ISSN:"1545-7885" OR ISSN:"0028-0836" OR '
    'ISSN:"2056-5968" OR ISSN:"2059-3635" OR ISSN:"2055-0278" OR ISSN:"2058-5276" OR '
    'ISSN:"2522-5812" OR ISSN:"2662-8465" OR ISSN:"2662-1347" OR ISSN:"2520-1158")'
)


def build_r3(name, aff_query, inst_pat, exclude_pat=None, target_pool=55):
    print(f"=== Ring-3 {name} ===", flush=True)
    q = f'AFF:"{aff_query}" AND {ISSN_Q} AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:Y AND IN_PMC:Y'
    hits = epmc_search(q, max_results=350)
    print(f"ISSN-filtered raw hits: {len(hits)}", flush=True)
    seen_pis = set()
    seen_pmc = set()
    picked = []
    hits_sorted = sorted(hits, key=lambda r: (journal_priority(r.get("journalTitle")), -int(r.get("pubYear") or 0)))
    for rec in hits_sorted:
        if len(picked) >= target_pool:
            break
        if is_retracted(rec) or is_excluded(rec):
            continue
        pmcid = (rec.get("pmcid") or "").upper()
        if not pmcid or pmcid in seen_pmc:
            continue
        info = is_last_author_exact_inst(rec, inst_pat, exclude_pat)
        if not info:
            continue
        pi_key = re.sub(r"\s+", " ", info["pi_name"].lower()).strip()
        if not pi_key or pi_key in seen_pis:
            continue
        seen_pis.add(pi_key)
        seen_pmc.add(pmcid)
        picked.append(
            summarize_rec(
                rec,
                name,
                {
                    "pi_name": info["pi_name"],
                    "author_role": "sole_or_last_corr",
                    "primary_aff": info["primary_aff"][:220],
                },
            )
        )
    print(f"Selected {len(picked)} distinct PIs for {name}", flush=True)
    return picked


MANIFEST["HUBU_R3"] = build_r3(
    "HUBU_R3",
    "Hubei University",
    r"\bhubei\s+university\b(?!\s+of\s+(medicine|technology|chinese|education|economics|automotive|police|arts|science))",
    exclude_pat=r"hubei\s+university\s+of|wuhan\s+university|huazhong\s+university",
    target_pool=55,
)
MANIFEST["NFU_R3"] = build_r3(
    "NFU_R3",
    "Nanjing Forestry University",
    r"\bnanjing\s+forestry\s+university\b",
    target_pool=55,
)
MANIFEST["SWMU_R3"] = build_r3(
    "SWMU_R3",
    "Southwest Medical University",
    r"\bsouthwest\s+medical\s+university\b",
    target_pool=55,
)

out_path = os.path.join(WORK_DIR, "01_manifest.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(MANIFEST, f, indent=2)

print("=== FINAL MANIFEST COUNTS ===", flush=True)
for k, v in MANIFEST.items():
    if isinstance(v, list):
        print(f"  {k:26s}: {len(v)}", flush=True)

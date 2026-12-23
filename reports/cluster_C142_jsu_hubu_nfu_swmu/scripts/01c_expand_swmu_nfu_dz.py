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
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", d.strip().lower()).strip().rstrip(".,;")


def epmc_search(query, max_results=300):
    results = []
    cursor = "*"
    while len(results) < max_results:
        params = {
            "query": query,
            "format": "json",
            "pageSize": min(100, max_results - len(results)),
            "cursorMark": cursor,
            "resultType": "core",
            "sort": "P_PDATE_D desc",
        }
        try:
            r = SESSION.get(EPMC_URL, params=params, timeout=40)
            if r.status_code != 200:
                break
            data = r.json()
            hits = data.get("resultList", {}).get("result", [])
            if not hits:
                break
            results.extend(hits)
            nc = data.get("nextCursorMark")
            if not nc or nc == cursor:
                break
            cursor = nc
            time.sleep(0.2)
        except Exception:
            break
    return results


def is_retracted(rec):
    title = (rec.get("title") or "").lower()
    if title.startswith(("retracted:", "retraction:")) or "retraction note" in title:
        return True
    pubtypes = [str(p).lower() for p in (rec.get("pubTypeList", {}).get("pubType", []) or [])]
    return any("retracted publication" in p or "retraction of publication" in p for p in pubtypes)


def is_excluded(rec):
    doi = norm_doi(rec.get("doi"))
    pmid = str(rec.get("pmid") or "").strip()
    pmcid = str(rec.get("pmcid") or "").strip().upper()
    return (doi and doi in EXCL_DOIS) or (pmid and pmid in EXCL_PMIDS) or (pmcid and pmcid in EXCL_PMCIDS)


def is_last_author_exact_inst(rec, inst_pat):
    authors = rec.get("authorList", {}).get("author", []) or []
    if not authors:
        return None
    la = authors[-1]
    aff_list = []
    for item in ((la.get("authorAffiliationDetailsList") or {}).get("authorAffiliation") or []):
        if item.get("affiliation"):
            aff_list.append(str(item["affiliation"]))
    if not aff_list and la.get("affiliation"):
        aff_list.append(str(la["affiliation"]))
    if not aff_list:
        return None
    if not re.search(inst_pat, aff_list[0], re.I):
        return None
    pi_name = f"{la.get('firstName', '')} {la.get('lastName', '')}".strip() or (la.get("fullName") or "").strip()
    return {"pi_name": pi_name, "primary_aff": aff_list[0]}


def add_more_r3(name, aff_query, inst_pat, extra_issn, target_total=32):
    existing = MANIFEST[name]
    seen_pis = {re.sub(r"\s+", " ", r["pi_name"].lower()).strip() for r in existing}
    seen_pmc = {r["pmcid"] for r in existing}
    q = f'AFF:"{aff_query}" AND {extra_issn} AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:Y AND IN_PMC:Y AND HAS_SUPP:Y'
    hits = epmc_search(q, max_results=300)
    added = 0
    for rec in hits:
        if len(existing) >= target_total:
            break
        if is_retracted(rec) or is_excluded(rec):
            continue
        pmcid = (rec.get("pmcid") or "").upper()
        if not pmcid or pmcid in seen_pmc:
            continue
        info = is_last_author_exact_inst(rec, inst_pat)
        if not info:
            continue
        pk = re.sub(r"\s+", " ", info["pi_name"].lower()).strip()
        if not pk or pk in seen_pis:
            continue
        seen_pis.add(pk)
        seen_pmc.add(pmcid)
        existing.append({
            "cohort": name,
            "doi": norm_doi(rec.get("doi")),
            "pmid": str(rec.get("pmid") or "").strip(),
            "pmcid": pmcid,
            "year": str(rec.get("pubYear") or ""),
            "journal": rec.get("journalTitle") or "",
            "title": (rec.get("title") or "").strip()[:220],
            "hasSuppl": rec.get("hasSuppl") or "",
            "isOpenAccess": rec.get("isOpenAccess") or "",
            "inPMC": rec.get("inPMC") or "",
            "pi_name": info["pi_name"],
            "author_role": "sole_or_last_corr",
            "primary_aff": info["primary_aff"][:220],
        })
        added += 1
    print(f"{name}: added {added} -> total {len(existing)} distinct PIs (raw={len(hits)})", flush=True)


EXTRA_ISSN = (
    '(ISSN:"2045-2322" OR ISSN:"2211-1247" OR ISSN:"0021-9738" OR ISSN:"2379-3708" OR '
    'ISSN:"1474-760X" OR ISSN:"1741-7007" OR ISSN:"2730-664X" OR ISSN:"2666-3791" OR '
    'ISSN:"2041-1723" OR ISSN:"2399-3642" OR ISSN:"2375-2548" OR ISSN:"2050-084X" OR '
    'ISSN:"1471-2164" OR ISSN:"1471-2407" OR ISSN:"1743-422X" OR ISSN:"1479-5876")'
)

add_more_r3("SWMU_R3", "Southwest Medical University", r"\bsouthwest\s+medical\s+university\b", EXTRA_ISSN, target_total=35)
add_more_r3("NFU_R3", "Nanjing Forestry University", r"\bnanjing\s+forestry\s+university\b", EXTRA_ISSN, target_total=35)
add_more_r3("HUBU_R3", "Hubei University", r"\bhubei\s+university\b(?!\s+of\s+(medicine|technology|chinese|education|economics|automotive|police|arts|science))", EXTRA_ISSN, target_total=35)

# Also check if any additional Defu Zeng US_ONLY papers appear without strict full-name filter
CHINA_KW = re.compile(r"\b(china|p\.?\s*r\.?\s*china|prc|beijing|shanghai|nanjing|wuhan|guangzhou|shenzhen|chengdu|luzhou|zhenjiang|hangzhou|xi.?an|tianjin|chongqing|suzhou|fuzhou|nanchang|shantou|hefei|changsha|zhengzhou|jinan|jiangsu|hubei|sichuan|guangdong|zhejiang|shandong|henan|hunan|fujian|hong kong|macau)\b", re.I)
existing_dz = {r["pmcid"] for r in MANIFEST["Defu_Zeng_US_ONLY"]} | {r["pmcid"] for r in MANIFEST["Defu_Zeng_CHINA_COAUTH"]}
q_dz = 'AUTH:"Zeng D" AND AFF:"City of Hope" AND PUB_YEAR:[2014 TO 2026] AND OPEN_ACCESS:Y AND IN_PMC:Y'
hits_dz = epmc_search(q_dz, max_results=200)
add_us, add_cn = 0, 0
for rec in hits_dz:
    if is_retracted(rec) or is_excluded(rec):
        continue
    pmcid = (rec.get("pmcid") or "").upper()
    if not pmcid or pmcid in existing_dz:
        continue
    authors = rec.get("authorList", {}).get("author", []) or []
    matched = False
    aff_hit = ""
    for a in authors:
        if (a.get("lastName") or "").lower() == "zeng" and re.match(r"^de\s*-?\s*fu$", (a.get("firstName") or ""), re.I):
            affs = " | ".join(str(x.get("affiliation") or "") for x in ((a.get("authorAffiliationDetailsList") or {}).get("authorAffiliation") or []))
            if not affs:
                affs = str(a.get("affiliation") or "")
            if re.search(r"city\s+of\s+hope|beckman\s+research", affs, re.I):
                matched = True
                aff_hit = affs
                break
    if not matched:
        continue
    existing_dz.add(pmcid)
    has_cn = False
    for a in authors:
        affs = " | ".join(str(x.get("affiliation") or "") for x in ((a.get("authorAffiliationDetailsList") or {}).get("authorAffiliation") or []))
        if CHINA_KW.search(affs) or CHINA_KW.search(str(a.get("affiliation") or "")):
            has_cn = True
            break
    is_last = bool(authors and (authors[-1].get("lastName") or "").lower() == "zeng" and re.match(r"^de\s*-?\s*fu$", (authors[-1].get("firstName") or ""), re.I))
    bucket = "Defu_Zeng_CHINA_COAUTH" if has_cn else "Defu_Zeng_US_ONLY"
    MANIFEST[bucket].append({
        "cohort": bucket,
        "doi": norm_doi(rec.get("doi")),
        "pmid": str(rec.get("pmid") or "").strip(),
        "pmcid": pmcid,
        "year": str(rec.get("pubYear") or ""),
        "journal": rec.get("journalTitle") or "",
        "title": (rec.get("title") or "").strip()[:220],
        "hasSuppl": rec.get("hasSuppl") or "",
        "isOpenAccess": rec.get("isOpenAccess") or "",
        "inPMC": rec.get("inPMC") or "",
        "pi_name": "Defu Zeng",
        "author_role": "last_or_senior" if is_last else "coauthor",
        "has_china_coauthor": has_cn,
        "aff": aff_hit[:220],
    })
    if has_cn:
        add_cn += 1
    else:
        add_us += 1
print(f"Defu Zeng extra: +{add_us} US_ONLY -> {len(MANIFEST['Defu_Zeng_US_ONLY'])}, +{add_cn} CHINA_COAUTH -> {len(MANIFEST['Defu_Zeng_CHINA_COAUTH'])}", flush=True)

with open(os.path.join(WORK_DIR, "01_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(MANIFEST, f, indent=2)
print("=== UPDATED MANIFEST ===", flush=True)
for k, v in MANIFEST.items():
    if isinstance(v, list):
        print(f"  {k:26s}: {len(v)}", flush=True)

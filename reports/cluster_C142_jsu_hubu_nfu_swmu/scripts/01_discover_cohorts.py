import json
import os
import re
import time
from collections import defaultdict
import requests

WORK_DIR = os.path.expanduser("~/audit_C142")
with open(os.path.join(WORK_DIR, "excluded_ids.json"), "r", encoding="utf-8") as f:
    EXCL = json.load(f)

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


def epmc_search(query, max_results=300, sort="P_PDATE_D desc"):
    results = []
    cursor = "*"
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
            r = SESSION.get(EPMC_URL, params=params, timeout=30)
            if r.status_code != 200:
                print(f"  WARN HTTP {r.status_code} for {query[:70]}")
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
        except Exception as e:
            print(f"  ERR {e}")
            break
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
    if any("retracted publication" in p or "retraction of publication" in p for p in pubtypes):
        return True
    return False


def is_excluded(rec):
    doi = norm_doi(rec.get("doi"))
    pmid = str(rec.get("pmid") or "").strip()
    pmcid = str(rec.get("pmcid") or "").strip().upper()
    if doi and doi in EXCL_DOIS:
        return "doi"
    if pmid and pmid in EXCL_PMIDS:
        return "pmid"
    if pmcid and pmcid in EXCL_PMCIDS:
        return "pmcid"
    return None


CHINA_KW = re.compile(
    r"\b(china|p\.?\s*r\.?\s*china|prc|beijing|shanghai|nanjing|wuhan|guangzhou|shenzhen|"
    r"chengdu|luzhou|zhenjiang|hangzhou|xi.?an|tianjin|chongqing|suzhou|fuzhou|nanchang|"
    r"shantou|hefei|changsha|zhengzhou|jinan|harbin|shenyang|dalian|xiamen|qingdao|kunming|"
    r"changchun|lanzhou|taiyuan|nanning|guiyang|foshan|ningbo|wuxi|dongguan|jiangsu|hubei|"
    r"sichuan|guangdong|zhejiang|shandong|henan|hunan|fujian|anhui|shaanxi|liaoning|jilin|"
    r"heilongjiang|jiangxi|yunnan|guangxi|shanxi|gansu|guizhou|hebei|hong kong|macau|macao)\b",
    re.I,
)


def has_china_aff(rec):
    for a in get_authors(rec):
        if CHINA_KW.search(get_aff_str(a)):
            return True
    if CHINA_KW.search(str(rec.get("affiliation") or "")):
        return True
    return False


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
    full_aff = " | ".join(aff_list)
    if not re.search(inst_pat, primary_aff, re.I):
        return None
    if exclude_pat and re.search(exclude_pat, primary_aff, re.I):
        return None
    pi_name = f"{la.get('firstName', '')} {la.get('lastName', '')}".strip()
    if not pi_name:
        pi_name = (la.get("fullName") or "").strip()
    return {"pi_name": pi_name, "primary_aff": primary_aff, "full_aff": full_aff}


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
    if "nature communications" in jl or jl == "nat commun":
        return 0
    if "communications biology" in jl or jl == "commun biol":
        return 1
    if "nature " in jl or jl == "nature" or "nat " in jl:
        return 2
    if "science advances" in jl or "sci adv" in jl or "elife" in jl or "plos biol" in jl:
        return 3
    if "communications " in jl or "cell rep" in jl or "j clin invest" in jl or "signal transduct" in jl:
        return 4
    if "scientific reports" in jl or "sci rep" in jl:
        return 5
    return 6


manifest = {
    "JSU_Zhongqun_Wang": [],
    "JSU_Xiaolan_Zhu": [],
    "JSU_Pengwei_Huo_Yan_Yan": [],
    "Defu_Zeng_US_ONLY": [],
    "Defu_Zeng_CHINA_COAUTH": [],
    "HUBU_R3": [],
    "NFU_R3": [],
    "SWMU_R3": [],
    "skipped_stats": defaultdict(int),
}

# 1. Ring-1 JSU: Zhongqun Wang
print("=== 1. JSU Zhongqun Wang ===", flush=True)
q1 = 'AUTH:"Zhongqun Wang" AND AFF:"Jiangsu University" AND OPEN_ACCESS:Y AND IN_PMC:Y'
hits1 = epmc_search(q1, max_results=200)
print(f"Raw hits: {len(hits1)}", flush=True)
seen = set()
for rec in hits1:
    if is_retracted(rec):
        manifest["skipped_stats"]["JSU_ZW_retracted"] += 1
        continue
    ex = is_excluded(rec)
    if ex:
        manifest["skipped_stats"][f"JSU_ZW_excl_{ex}"] += 1
        continue
    ok, aname, aaff = is_exact_author(rec, r"^zhong\s*-?\s*qun$", "wang", r"jiangsu\s+university")
    if not ok:
        continue
    pmcid = (rec.get("pmcid") or "").upper()
    if not pmcid or pmcid in seen:
        continue
    seen.add(pmcid)
    authors = get_authors(rec)
    is_last = bool(
        authors
        and (authors[-1].get("lastName") or "").lower() == "wang"
        and re.match(r"^zhong\s*-?\s*qun$", (authors[-1].get("firstName") or ""), re.I)
    )
    role = "last_or_senior" if is_last else "coauthor"
    manifest["JSU_Zhongqun_Wang"].append(
        summarize_rec(rec, "JSU_Zhongqun_Wang", {"pi_name": "Zhongqun Wang", "author_role": role, "aff": aaff[:220]})
    )
print(f"Filtered JSU Zhongqun Wang: {len(manifest['JSU_Zhongqun_Wang'])}", flush=True)

# 2. Ring-1 JSU: Xiaolan Zhu
print("=== 2. JSU Xiaolan Zhu ===", flush=True)
q2 = 'AUTH:"Xiaolan Zhu" AND AFF:"Jiangsu University" AND OPEN_ACCESS:Y AND IN_PMC:Y'
hits2 = epmc_search(q2, max_results=200)
print(f"Raw hits: {len(hits2)}", flush=True)
seen = set()
for rec in hits2:
    if is_retracted(rec):
        manifest["skipped_stats"]["JSU_XZ_retracted"] += 1
        continue
    ex = is_excluded(rec)
    if ex:
        manifest["skipped_stats"][f"JSU_XZ_excl_{ex}"] += 1
        continue
    ok, aname, aaff = is_exact_author(rec, r"^xiao\s*-?\s*lan$", "zhu", r"jiangsu\s+university")
    if not ok:
        continue
    pmcid = (rec.get("pmcid") or "").upper()
    if not pmcid or pmcid in seen:
        continue
    seen.add(pmcid)
    authors = get_authors(rec)
    is_last = bool(
        authors
        and (authors[-1].get("lastName") or "").lower() == "zhu"
        and re.match(r"^xiao\s*-?\s*lan$", (authors[-1].get("firstName") or ""), re.I)
    )
    role = "last_or_senior" if is_last else "coauthor"
    manifest["JSU_Xiaolan_Zhu"].append(
        summarize_rec(rec, "JSU_Xiaolan_Zhu", {"pi_name": "Xiaolan Zhu", "author_role": role, "aff": aaff[:220]})
    )
print(f"Filtered JSU Xiaolan Zhu: {len(manifest['JSU_Xiaolan_Zhu'])}", flush=True)

# 3. Ring-1 JSU: Pengwei Huo / Yan Yan
print("=== 3. JSU Pengwei Huo / Yan Yan ===", flush=True)
q3a = 'AUTH:"Pengwei Huo" AND AFF:"Jiangsu University" AND OPEN_ACCESS:Y AND IN_PMC:Y'
q3b = 'AUTH:"Yan Yan" AND AFF:"Jiangsu University" AND AFF:"Chemistry" AND OPEN_ACCESS:Y AND IN_PMC:Y'
hits3 = epmc_search(q3a, max_results=150) + epmc_search(q3b, max_results=150)
print(f"Raw hits combined: {len(hits3)}", flush=True)
seen = set()
for rec in hits3:
    if is_retracted(rec):
        manifest["skipped_stats"]["JSU_HY_retracted"] += 1
        continue
    ex = is_excluded(rec)
    if ex:
        manifest["skipped_stats"][f"JSU_HY_excl_{ex}"] += 1
        continue
    ok1, _, aaff1 = is_exact_author(rec, r"^peng\s*-?\s*wei$", "huo", r"jiangsu\s+university")
    ok2, _, aaff2 = is_exact_author(rec, r"^yan$", "yan", r"jiangsu\s+university.*chem|chem.*jiangsu\s+university")
    if not (ok1 or ok2):
        continue
    pmcid = (rec.get("pmcid") or "").upper()
    if not pmcid or pmcid in seen:
        continue
    seen.add(pmcid)
    pi = "Pengwei Huo" if ok1 and not ok2 else ("Yan Yan" if ok2 and not ok1 else "Pengwei Huo / Yan Yan")
    manifest["JSU_Pengwei_Huo_Yan_Yan"].append(
        summarize_rec(rec, "JSU_Pengwei_Huo_Yan_Yan", {"pi_name": pi, "author_role": "corr_or_coauthor", "aff": (aaff1 or aaff2)[:220]})
    )
print(f"Filtered JSU Huo/Yan: {len(manifest['JSU_Pengwei_Huo_Yan_Yan'])}", flush=True)

# 4. Defu Zeng (City of Hope, US) — STRICT STRATIFICATION
print("=== 4. Defu Zeng (City of Hope, US) Stratified ===", flush=True)
q4 = 'AUTH:"Defu Zeng" AND (AFF:"City of Hope" OR AFF:"Beckman Research Institute") AND OPEN_ACCESS:Y AND IN_PMC:Y'
hits4 = epmc_search(q4, max_results=200)
print(f"Raw hits: {len(hits4)}", flush=True)
seen = set()
for rec in hits4:
    if is_retracted(rec):
        manifest["skipped_stats"]["DZ_retracted"] += 1
        continue
    ex = is_excluded(rec)
    if ex:
        manifest["skipped_stats"][f"DZ_excl_{ex}"] += 1
        continue
    ok, aname, aaff = is_exact_author(rec, r"^de\s*-?\s*fu$", "zeng", r"city\s+of\s+hope|beckman\s+research")
    if not ok:
        continue
    pmcid = (rec.get("pmcid") or "").upper()
    if not pmcid or pmcid in seen:
        continue
    seen.add(pmcid)
    authors = get_authors(rec)
    is_last = bool(
        authors
        and (authors[-1].get("lastName") or "").lower() == "zeng"
        and re.match(r"^de\s*-?\s*fu$", (authors[-1].get("firstName") or ""), re.I)
    )
    role = "last_or_senior" if is_last else "coauthor"
    has_cn = has_china_aff(rec)
    bucket = "Defu_Zeng_CHINA_COAUTH" if has_cn else "Defu_Zeng_US_ONLY"
    manifest[bucket].append(
        summarize_rec(rec, bucket, {"pi_name": "Defu Zeng", "author_role": role, "has_china_coauthor": has_cn, "aff": aaff[:220]})
    )
print(
    f"Defu Zeng US_ONLY: {len(manifest['Defu_Zeng_US_ONLY'])} | CHINA_COAUTH: {len(manifest['Defu_Zeng_CHINA_COAUTH'])}",
    flush=True,
)


def build_r3(name, query, inst_pat, exclude_pat=None, target_pool=65):
    print(f"=== Ring-3 {name} ===", flush=True)
    hits = epmc_search(query, max_results=400)
    print(f"Raw hits: {len(hits)}", flush=True)
    seen_pis = set()
    seen_pmc = set()
    picked = []
    hits_sorted = sorted(hits, key=lambda r: (journal_priority(r.get("journalTitle")), -int(r.get("pubYear") or 0)))
    for rec in hits_sorted:
        if len(picked) >= target_pool:
            break
        if is_retracted(rec):
            continue
        if is_excluded(rec):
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
    print(f"Candidate pool (1 PI/paper): {len(picked)} distinct PIs", flush=True)
    return picked


base_j = (
    '(JOURNAL:"Nature Communications" OR JOURNAL:"Communications Biology" OR JOURNAL:"Science Advances" OR '
    'JOURNAL:"Nature" OR JOURNAL:"Nature Microbiology" OR JOURNAL:"Nature Plants" OR JOURNAL:"Nature Chemistry" OR '
    'JOURNAL:"Nature Catalysis" OR JOURNAL:"Nature Chemical Biology" OR JOURNAL:"Nature Genetics" OR '
    'JOURNAL:"Nature Medicine" OR JOURNAL:"Nature Aging" OR JOURNAL:"Nature Metabolism" OR JOURNAL:"Nature Cancer" OR '
    'JOURNAL:"Nature Immunology" OR JOURNAL:"Nature Cell Biology" OR JOURNAL:"Nature Materials" OR '
    'JOURNAL:"Nature Sustainability" OR JOURNAL:"Communications Chemistry" OR JOURNAL:"Communications Materials" OR '
    'JOURNAL:"eLife" OR JOURNAL:"PLoS Biology" OR JOURNAL:"Journal of Clinical Investigation" OR '
    'JOURNAL:"Cell Reports" OR JOURNAL:"Signal Transduction and Targeted Therapy" OR JOURNAL:"Cell Discovery")'
)

manifest["HUBU_R3"] = build_r3(
    "HUBU_R3",
    f'AFF:"Hubei University" AND {base_j} AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:Y AND IN_PMC:Y AND HAS_SUPP:Y',
    r"\bhubei\s+university\b(?!\s+of\s+(medicine|technology|chinese|education|economics|automotive|police|arts|science))",
    exclude_pat=r"hubei\s+university\s+of|wuhan\s+university|huazhong\s+university",
    target_pool=65,
)
manifest["NFU_R3"] = build_r3(
    "NFU_R3",
    f'AFF:"Nanjing Forestry University" AND {base_j} AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:Y AND IN_PMC:Y AND HAS_SUPP:Y',
    r"\bnanjing\s+forestry\s+university\b",
    target_pool=65,
)
manifest["SWMU_R3"] = build_r3(
    "SWMU_R3",
    f'AFF:"Southwest Medical University" AND {base_j} AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:Y AND IN_PMC:Y AND HAS_SUPP:Y',
    r"\bsouthwest\s+medical\s+university\b",
    target_pool=65,
)

manifest["skipped_stats"] = dict(manifest["skipped_stats"])
out_path = os.path.join(WORK_DIR, "01_manifest.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2)
print(f"SAVED {out_path}", flush=True)
for k, v in manifest.items():
    if isinstance(v, list):
        print(f"  {k}: {len(v)}", flush=True)
print(f"  skipped: {manifest['skipped_stats']}", flush=True)

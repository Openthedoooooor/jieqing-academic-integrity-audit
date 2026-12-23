#!/usr/bin/env python3
"""
Cluster C177 Manifest Builder:
- Arm 1: Ring-1 Escalations (Dongliang Chao / Fudan, Tingwei He / Nankai-HBU, Shu-Hong Yu Deep / USTC)
         2018-2026, Nature-portfolio + Sci Adv + Adv Sci OA
- Arm 2: Top-4 Chinese Chemistry Departments Wave-2 Ring-3 (PKU Chem, THU Chem, NJU Chem, XMU Chem)
         2023-2026, 1 paper / distinct primary-last PI, Nature-portfolio OA
Strict Zero-Overlap Shield enforced against exclusions_C177.json + prior R1 manifests.
"""
import json, os, re, sys, time
from pathlib import Path
from collections import defaultdict
import requests

BASE = Path.home() / "audit_C177_chem_wave2"
BASE.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-audit@example.org)"}

NATURE_ISSNS = [
    "2041-1723",  # Nature Communications
    "1755-4349",  # Nature Chemistry
    "2520-1158",  # Nature Catalysis
    "1476-4660",  # Nature Materials
    "1748-3395",  # Nature Nanotechnology
    "2058-7546",  # Nature Energy
    "2731-0582",  # Nature Synthesis
    "2398-9629",  # Nature Sustainability
    "1476-4687",  # Nature
    "2399-3669",  # Communications Chemistry
    "2662-4443",  # Communications Materials
    "2055-6756",  # Nature Plants (rarely)
    "2058-8437",  # npj Computational Materials
    "2399-3642",  # Communications Biology
    "2522-5839",  # Nature Electronics
    "2731-6092",  # Nature Chemical Engineering
    "2731-3395",  # Nature Water
]
NATURE_ISSN_FILTER = "|".join(NATURE_ISSNS)

NON_NATURE_OA_ISSNS = [
    "2375-2548",  # Science Advances
    "2198-3844",  # Advanced Science
    "2045-2322",  # Scientific Reports (frequently has Excel Source Data!)
    "2374-7943",  # ACS Central Science
    "2050-7488",  # Journal of Materials Chemistry A (OA subset)
]
ARM1_ISSN_FILTER = "|".join(NATURE_ISSNS + NON_NATURE_OA_ISSNS)

def norm_doi(d):
    d = str(d or "").strip().lower()
    for p in ("https://doi.org/", "http://doi.org/", "doi:"):
        if d.startswith(p):
            d = d[len(p):].strip()
    return d.rstrip(".,;:)'\"]}")

def load_exclusions():
    dois, pmids, pmcids = set(), set(), set()
    p = BASE / "exclusions_C177.json"
    if p.exists():
        data = json.load(open(p, encoding="utf-8"))
        dois.update(norm_doi(x) for x in data.get("dois", []))
        pmids.update(str(x) for x in data.get("pmids", []))
        pmcids.update(str(x).upper() for x in data.get("pmcids", []))
    # Merge all prior R1 manifests directly
    for extra in [
        Path.home() / "audit_C167_chem_top4" / "manifest_C167.json",
        Path.home() / "audit_C167_chem_top4" / "scan_results_C167.json",
        Path.home() / "audit_C153_materials_chem_w2" / "manifest_C153.json",
        Path.home() / "audit_M5_vector_materials" / "manifest.json",
    ]:
        if extra.exists():
            try:
                txt = extra.read_text(encoding="utf-8", errors="ignore")
                for m in re.findall(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", txt):
                    dois.add(norm_doi(m))
            except Exception:
                pass
    # Hardcode seed/prior DOIs
    for d in [
        "10.1038/s41467-026-73953-w",
        "10.1038/s41467-025-66970-8",
        "10.1038/s41557-026-02283-7",
        "10.1038/s44160-022-00167-5",
        "10.1038/s41467-025-63839-8",
        "10.1038/s41467-026-78320-3",
        "10.1038/s41467-026-76427-1",
    ]:
        dois.add(norm_doi(d))
    return dois, pmids, pmcids

EXCL_DOIS, EXCL_PMIDS, EXCL_PMCIDS = load_exclusions()
print(f"[INFO] Loaded {len(EXCL_DOIS)} excluded DOIs, {len(EXCL_PMIDS)} PMIDs, {len(EXCL_PMCIDS)} PMCIDs", flush=True)

def openalex_get(url, params=None):
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(2 * (attempt + 1))
                continue
            print(f"[WARN] HTTP {r.status_code} for {url}", flush=True)
            return {}
        except Exception as e:
            print(f"[WARN] err {e} attempt {attempt+1}", flush=True)
            time.sleep(2 * (attempt + 1))
    return {}

def resolve_inst_id(name_query, country_code="CN"):
    data = openalex_get("https://api.openalex.org/institutions", params={"search": name_query, "per-page": 5})
    for r in data.get("results") or []:
        if r.get("country_code") == country_code and name_query.lower() in (r.get("display_name") or "").lower():
            return r["id"].split("/")[-1], r["display_name"]
    for r in data.get("results") or []:
        if r.get("country_code") == country_code:
            return r["id"].split("/")[-1], r["display_name"]
    return "", ""

def get_seed_author_id(doi, target_name_sub):
    data = openalex_get(f"https://api.openalex.org/works/https://doi.org/{doi}")
    for a in data.get("authorships", []):
        name = (a.get("author", {}) or {}).get("display_name", "")
        if target_name_sub.lower() in name.lower():
            return (a.get("author", {}) or {}).get("id", ""), name, a.get("raw_affiliation_strings", [])
    return "", "", []

def find_author_ids(search_name, inst_hint=None):
    data = openalex_get("https://api.openalex.org/authors", params={"search": search_name, "per-page": 10})
    ids = []
    for a in data.get("results") or []:
        aid = a.get("id", "")
        aname = a.get("display_name", "")
        affs = " | ".join(
            (i.get("display_name") or "")
            for inst in (a.get("last_known_institutions") or [])
            for i in [inst]
        )
        if inst_hint and inst_hint.lower() not in affs.lower():
            continue
        ids.append((aid, aname, affs, a.get("works_count", 0)))
    return ids

def extract_paper(work, hub, arm, target_author_id=None, target_name_check=None, nature_only=True):
    doi = norm_doi(work.get("doi"))
    if not doi or not doi.startswith("10."):
        return None
    if nature_only and not doi.startswith("10.1038/"):
        return None
    if doi in EXCL_DOIS:
        return None
    wtype = work.get("type", "")
    if wtype and wtype not in ("article",):
        return None
    title = work.get("title") or ""
    if re.search(r"^(author correction|publisher correction|retraction note|erratum|corrigendum|matters arising|comment|editorial|news|research highlight|behind the paper)", title.strip(), re.I):
        return None
    # Check ids for PMID/PMCID overlap
    ids = work.get("ids") or {}
    pmid_raw = re.sub(r"\D+", "", str(ids.get("pmid") or ""))
    pmcid_raw = str(ids.get("pmcid") or "").upper()
    if pmcid_raw:
        m = re.search(r"PMC\d+", pmcid_raw)
        pmcid_raw = m.group(0) if m else ""
    if (pmid_raw and pmid_raw in EXCL_PMIDS) or (pmcid_raw and pmcid_raw in EXCL_PMCIDS):
        return None
    oa = work.get("open_access") or {}
    if not oa.get("is_oa"):
        return None
    auths = work.get("authorships") or []
    if not auths:
        return None
    last_a = auths[-1]
    last_name = (last_a.get("author") or {}).get("display_name", "")
    last_id = (last_a.get("author") or {}).get("id", "")
    last_affs = " | ".join(last_a.get("raw_affiliation_strings") or [])
    last_insts = " | ".join((i.get("display_name") or "") for i in (last_a.get("institutions") or []))
    src = ((work.get("primary_location") or {}).get("source") or {}).get("display_name", "")
    role = "last/corresponding"
    matched_author = last_name
    matched_aff = last_affs
    if target_author_id or target_name_check:
        found = False
        for idx, a in enumerate(auths):
            aid = (a.get("author") or {}).get("id", "")
            aname = (a.get("author") or {}).get("display_name", "")
            aaffs = " | ".join(a.get("raw_affiliation_strings") or [])
            if (target_author_id and aid == target_author_id) or (target_name_check and target_name_check(aname, aaffs)):
                found = True
                matched_author = aname
                matched_aff = aaffs
                if idx == len(auths) - 1 or a.get("is_corresponding"):
                    role = "last/corresponding"
                elif idx == 0:
                    role = "first"
                else:
                    role = "middle_coauthor"
                break
        if not found:
            return None
    landing_url = ((work.get("primary_location") or {}).get("landing_page_url") or "")
    return {
        "doi": doi,
        "pmid": pmid_raw,
        "pmcid": pmcid_raw,
        "year": work.get("publication_year"),
        "date": work.get("publication_date"),
        "journal": src,
        "title": title[:220],
        "hub": hub,
        "arm": arm,
        "pi_name": last_name,
        "pi_id": last_id,
        "last_aff": last_affs[:300],
        "last_inst": last_insts[:200],
        "target_author": matched_author,
        "target_aff": matched_aff[:300],
        "author_role": role,
        "landing_url": landing_url,
    }

def fetch_author_works(author_ids, hub, arm, issn_filter, year_min=2018, max_pages=8, name_check=None, nature_only=False):
    seen = set()
    papers = []
    for aid in author_ids:
        if not aid:
            continue
        short_id = aid.split("/")[-1]
        for page in range(1, max_pages + 1):
            params = {
                "filter": f"author.id:{short_id},primary_location.source.issn:{issn_filter},publication_year:{year_min}-2026,open_access.is_oa:true",
                "per-page": 50,
                "page": page,
                "sort": "publication_date:desc",
            }
            data = openalex_get("https://api.openalex.org/works", params=params)
            results = data.get("results") or []
            if not results:
                break
            for w in results:
                p = extract_paper(w, hub, arm, target_author_id=aid, target_name_check=name_check, nature_only=nature_only)
                if p and p["doi"] not in seen:
                    seen.add(p["doi"])
                    papers.append(p)
            if len(results) < 50:
                break
            time.sleep(0.2)
    return papers

def fetch_author_search_fallback(query, hub, arm, issn_filter, year_min=2018, max_pages=4, name_check=None, nature_only=False):
    seen = set()
    papers = []
    for page in range(1, max_pages + 1):
        params = {
            "search": query,
            "filter": f"primary_location.source.issn:{issn_filter},publication_year:{year_min}-2026,open_access.is_oa:true",
            "per-page": 50,
            "page": page,
            "sort": "publication_date:desc",
        }
        data = openalex_get("https://api.openalex.org/works", params=params)
        results = data.get("results") or []
        if not results:
            break
        for w in results:
            p = extract_paper(w, hub, arm, target_name_check=name_check, nature_only=nature_only)
            if p and p["doi"] not in seen:
                seen.add(p["doi"])
                papers.append(p)
        if len(results) < 50:
            break
        time.sleep(0.2)
    return papers

def fetch_dept_ring3(inst_openalex_id, dept_keywords, hub, exclude_pi_names, target_pis=36, year_min=2023, max_pages=12):
    """Strict 1 paper / distinct primary-last PI, filtering strictly to Chemistry department affiliation."""
    papers = []
    seen_dois = set()
    seen_pis = set()
    excl_lower = [x.lower() for x in exclude_pi_names]
    dept_re = re.compile("|".join(dept_keywords), re.I)

    for page in range(1, max_pages + 1):
        params = {
            "filter": f"institutions.id:{inst_openalex_id},primary_location.source.issn:{NATURE_ISSN_FILTER},publication_year:{year_min}-2026,open_access.is_oa:true,type:article",
            "per-page": 50,
            "page": page,
            "sort": "publication_date:desc",
        }
        data = openalex_get("https://api.openalex.org/works", params=params)
        results = data.get("results") or []
        if not results:
            break
        for w in results:
            auths = w.get("authorships") or []
            if not auths:
                continue
            last_a = auths[-1]
            last_insts = [((i.get("id") or "").split("/")[-1], (i.get("display_name") or "")) for i in (last_a.get("institutions") or [])]
            last_aff_str = " | ".join(last_a.get("raw_affiliation_strings") or [])
            if not any(iid == inst_openalex_id for iid, _ in last_insts):
                continue
            if not dept_re.search(last_aff_str):
                continue
            last_name = (last_a.get("author") or {}).get("display_name", "").strip()
            last_id = (last_a.get("author") or {}).get("id", "")
            if not last_name:
                continue
            if any(ex in last_name.lower() for ex in excl_lower):
                continue
            pi_key = last_id or last_name.lower()
            if pi_key in seen_pis:
                continue
            p = extract_paper(w, hub, "arm2_ring3", nature_only=True)
            if not p or p["doi"] in seen_dois:
                continue
            seen_dois.add(p["doi"])
            seen_pis.add(pi_key)
            papers.append(p)
            if len(papers) >= target_pis:
                return papers
        if len(results) < 50:
            break
        time.sleep(0.2)
    return papers

def main():
    manifest = {"arm1_ring1": {}, "arm2_ring3": {}, "meta": {}}
    global_seen = set()

    def dedup_add(items):
        out = []
        for p in items:
            if p["doi"] not in global_seen and p["doi"] not in EXCL_DOIS:
                global_seen.add(p["doi"])
                out.append(p)
        return out

    # ===================== ARM 1: RING-1 ESCALATIONS =====================
    print("\n[STEP 1] Arm 1: Resolving Ring-1 Seed OpenAlex Author IDs...", flush=True)

    # 1a. Dongliang Chao (Fudan Univ LAM / Chemistry)
    chao_id, chao_name, chao_aff = get_seed_author_id("10.1038/s41467-026-73953-w", "Chao")
    chao_ids = [chao_id] if chao_id else []
    for aid, aname, affs, wc in find_author_ids("Dongliang Chao", "Fudan"):
        if aid not in chao_ids:
            chao_ids.append(aid)
    print(f"  Dongliang Chao IDs: {chao_ids} ({chao_name})", flush=True)
    chao_check = lambda n, a: ("dongliang" in n.lower() and "chao" in n.lower()) or ("d. chao" in n.lower() and "fudan" in a.lower())
    chao_papers = fetch_author_works(chao_ids, "R1_Fudan_DongliangChao", "arm1_ring1", ARM1_ISSN_FILTER, year_min=2018, max_pages=6, name_check=chao_check, nature_only=False)
    chao_papers = dedup_add(chao_papers)
    manifest["arm1_ring1"]["R1_Fudan_DongliangChao"] = chao_papers
    print(f"  -> R1_Fudan_DongliangChao: {len(chao_papers)} fresh non-seed papers", flush=True)

    # 1b. Tingwei He (Nankai Univ / Hebei Univ Chemistry)
    he_id, he_name, he_aff = get_seed_author_id("10.1038/s41467-025-66970-8", "He")
    he_ids = [he_id] if he_id else []
    for aid, aname, affs, wc in find_author_ids("Tingwei He"):
        if ("nankai" in affs.lower() or "hebei" in affs.lower()) and aid not in he_ids:
            he_ids.append(aid)
    print(f"  Tingwei He IDs: {he_ids} ({he_name})", flush=True)
    he_check = lambda n, a: ("tingwei" in n.lower() and "he" in n.lower()) or ("ting-wei" in n.lower() and "he" in n.lower())
    he_papers = fetch_author_works(he_ids, "R1_Nankai_HBU_TingweiHe", "arm1_ring1", ARM1_ISSN_FILTER, year_min=2018, max_pages=6, name_check=he_check, nature_only=False)
    he_papers = dedup_add(he_papers)
    manifest["arm1_ring1"]["R1_Nankai_HBU_TingweiHe"] = he_papers
    print(f"  -> R1_Nankai_HBU_TingweiHe: {len(he_papers)} fresh non-seed papers", flush=True)

    # 1c. Shu-Hong Yu Deep (USTC) - ALL remaining 2018-2026 Nature-portfolio + non-Nature OA
    yu_id1, yu_name1, _ = get_seed_author_id("10.1038/s41557-026-02283-7", "Yu")
    yu_id2, yu_name2, _ = get_seed_author_id("10.1038/s44160-022-00167-5", "Yu")
    yu_ids = []
    for yid in (yu_id1, yu_id2):
        if yid and yid not in yu_ids:
            yu_ids.append(yid)
    for aid, aname, affs, wc in find_author_ids("Shu-Hong Yu", "University of Science and Technology of China"):
        if aid not in yu_ids:
            yu_ids.append(aid)
    print(f"  Shu-Hong Yu IDs: {yu_ids} ({yu_name1} / {yu_name2})", flush=True)
    yu_check = lambda n, a: ("shu-hong" in n.lower() or "shuhong" in n.lower() or "s.-h." in n.lower()) and "yu" in n.lower()
    yu_papers = fetch_author_works(yu_ids, "R1_USTC_ShuHongYu_Deep", "arm1_ring1", ARM1_ISSN_FILTER, year_min=2018, max_pages=10, name_check=yu_check, nature_only=False)
    # Prioritize Nature-portfolio first, then Sci Adv / Adv Sci / Sci Rep / ACS Cent Sci
    yu_papers.sort(key=lambda x: (0 if x["doi"].startswith("10.1038/") and "scientific reports" not in x["journal"].lower() else 1, -(x["year"] or 0)))
    # Cap at 55 freshest so download stays fast while still beating 15-25 fresh papers w/ WB
    yu_papers = dedup_add(yu_papers)[:55]
    manifest["arm1_ring1"]["R1_USTC_ShuHongYu_Deep"] = yu_papers
    print(f"  -> R1_USTC_ShuHongYu_Deep: {len(yu_papers)} fresh non-seed papers", flush=True)

    # ===================== ARM 2: TOP-4 CHEM WAVE-2 RING-3 =====================
    print("\n[STEP 2] Arm 2: Resolving Top-4 Chinese Chemistry Institution IDs...", flush=True)
    hubs_cfg = [
        ("R3_PKU_Chem", "Peking University", [
            r"college of chemistry", r"molecular engineering", r"dept\.? of chemistry",
            r"department of chemistry", r"school of chemistry", r"bnlms",
            r"beijing national laboratory for molecular sciences",
        ], []),
        ("R3_THU_Chem", "Tsinghua University", [
            r"department of chemistry", r"dept\.? of chemistry", r"school of chemistry",
            r"college of chemistry", r"organic optoelectronics", r"bioorganic phosphorus",
        ], []),
        ("R3_NJU_Chem", "Nanjing University", [
            r"school of chemistry and chemical engineering", r"department of chemistry",
            r"dept\.? of chemistry", r"college of chemistry", r"coordination chemistry",
            r"analytical chemistry for life science",
        ], []),
        ("R3_XMU_Chem", "Xiamen University", [
            r"college of chemistry and chemical engineering", r"department of chemistry",
            r"dept\.? of chemistry", r"school of chemistry", r"physical chemistry of solid surfaces",
            r"pcoss",
        ], []),
    ]

    for hub_name, inst_query, dept_kws, excl_pis in hubs_cfg:
        iid, iname = resolve_inst_id(inst_query, "CN")
        print(f"  {hub_name}: {iid} ({iname})", flush=True)
        if not iid:
            manifest["arm2_ring3"][hub_name] = []
            continue
        papers = fetch_dept_ring3(iid, dept_kws, hub_name, excl_pis, target_pis=38, year_min=2023, max_pages=15)
        papers = dedup_add(papers)
        manifest["arm2_ring3"][hub_name] = papers
        distinct_pis = len(set(p["pi_id"] or p["pi_name"].lower() for p in papers))
        print(f"  -> {hub_name}: {len(papers)} papers ({distinct_pis} distinct primary-last PIs)", flush=True)

    # Assert strict zero overlap against EXCL_DOIS
    all_dois = []
    for arm in ("arm1_ring1", "arm2_ring3"):
        for hub, plist in manifest[arm].items():
            for p in plist:
                all_dois.append(p["doi"])
    overlap = set(all_dois) & EXCL_DOIS
    assert len(overlap) == 0, f"FATAL DOI OVERLAP: {overlap}"
    assert len(all_dois) == len(set(all_dois)), "FATAL INTRA-MANIFEST DUPLICATE DOI"

    manifest["meta"] = {
        "excluded_doi_count": len(EXCL_DOIS),
        "excluded_pmid_count": len(EXCL_PMIDS),
        "excluded_pmcid_count": len(EXCL_PMCIDS),
        "total_manifest_papers": len(all_dois),
        "doi_overlap": 0,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }

    out_path = BASE / "manifest_C177.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"\n[DONE] Wrote {out_path}: {len(all_dois)} unique fresh papers, doi_overlap=0", flush=True)

if __name__ == "__main__":
    main()

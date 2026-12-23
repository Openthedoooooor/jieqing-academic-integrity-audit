#!/usr/bin/env python3
"""
Patch & supplement C167 manifest:
1. Correctly resolve Shu-Hong Yu (NOT Yuzhuo Zhang!) & remove is_oa restriction for Arm 1 Ring-1
   (since Springer Nature Source Data Excel MOESM files are freely accessible on hybrid articles too!).
2. Expand Qi Wu (ZJU Dept of Chemistry) removing is_oa restriction & checking exact author ID / name.
3. Top up R3_ZJU_Chem to 24 distinct primary-last PIs using raw_affiliation_strings.search.
"""
import json, re, time
from pathlib import Path
from collections import defaultdict
import requests

BASE = Path.home() / "audit_C167_chem_top4"
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-audit@example.org)"}

TARGET_ISSNS = [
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
]
ISSN_FILTER = "|".join(TARGET_ISSNS)

def norm_doi(d):
    d = str(d or "").strip().lower()
    for p in ("https://doi.org/", "http://doi.org/", "doi:"):
        if d.startswith(p):
            d = d[len(p):].strip()
    return d

def openalex_get(url, params=None):
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(2 * (attempt + 1))
                continue
            return {}
        except Exception:
            time.sleep(2 * (attempt + 1))
    return {}

def load_excl():
    dois = set()
    p = BASE / "exclusions_C167.json"
    if p.exists():
        data = json.load(open(p, encoding="utf-8"))
        dois.update(norm_doi(x) for x in data.get("dois", []))
    for d in [
        "10.1038/s41557-026-02283-7",
        "10.1038/s41929-026-01624-6",
        "10.1038/s41467-026-80194-4",
        "10.1038/s41467-026-80057-y",
        "10.1038/s41467-026-79914-7",
        "10.1038/s41467-026-80250-z",
        "10.1038/s41467-026-80107-5",
        "10.1038/s41467-026-81157-5",
        "10.1038/s41467-025-64955-1",
    ]:
        dois.add(norm_doi(d))
    return dois

EXCL_DOIS = load_excl()

def extract_paper(work, hub, arm, target_author_id=None, target_name_sub=None):
    doi = norm_doi(work.get("doi"))
    if not doi or not doi.startswith("10.1038/") or doi in EXCL_DOIS:
        return None
    if work.get("type") not in ("article", None, ""):
        return None
    title = work.get("title") or ""
    if re.search(r"^(author correction|publisher correction|retraction note|erratum|corrigendum|matters arising|comment|editorial|news|research highlight|in this issue)", title.strip(), re.I):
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
    if target_author_id or target_name_sub:
        found = False
        for idx, a in enumerate(auths):
            aid = (a.get("author") or {}).get("id", "")
            aname = (a.get("author") or {}).get("display_name", "")
            aaffs = " | ".join(a.get("raw_affiliation_strings") or [])
            ok = False
            if target_author_id and aid == target_author_id:
                ok = True
            elif target_name_sub and target_name_sub.lower() in aname.lower().replace("-", "").replace(" ", ""):
                ok = True
            if ok:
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

    return {
        "doi": doi,
        "year": work.get("publication_year"),
        "date": work.get("publication_date"),
        "journal": src,
        "title": title[:200],
        "hub": hub,
        "arm": arm,
        "pi_name": last_name,
        "pi_id": last_id,
        "last_aff": last_affs[:300],
        "last_inst": last_insts[:200],
        "target_author": matched_author,
        "target_aff": matched_aff[:300],
        "author_role": role,
    }

def main():
    mpath = BASE / "manifest_C167.json"
    manifest = json.load(open(mpath, encoding="utf-8"))
    papers = manifest["papers"]
    existing_dois = {norm_doi(p["doi"]) for p in papers}

    def add(p):
        if p and p["doi"] not in existing_dois and p["doi"] not in EXCL_DOIS:
            existing_dois.add(p["doi"])
            papers.append(p)
            return True
        return False

    # 1. Resolve EXACT Shu-Hong Yu from seed Nature Chemistry 2026
    seed = openalex_get("https://api.openalex.org/works/https://doi.org/10.1038/s41557-026-02283-7")
    yu_id = ""
    for a in seed.get("authorships", []):
        nm = (a.get("author") or {}).get("display_name", "")
        if "shu-hong" in nm.lower() or "shuhong" in nm.lower():
            yu_id = (a.get("author") or {}).get("id", "")
            print(f"[RESOLVED] Shu-Hong Yu: {yu_id} | {nm}")
            break
    if not yu_id:
        # Fallback: search author
        ad = openalex_get("https://api.openalex.org/authors", params={"search": "Shu-Hong Yu"})
        for res in (ad.get("results") or []):
            insts = " ".join((i.get("display_name") or "") for i in (res.get("last_known_institutions") or []))
            if "science and technology of china" in insts.lower() or "ustc" in insts.lower():
                yu_id = res.get("id", "")
                print(f"[RESOLVED fallback] Shu-Hong Yu: {yu_id} | {res.get('display_name')} | works={res.get('works_count')}")
                break

    if yu_id:
        short_id = yu_id.split("/")[-1]
        added_yu = 0
        for page in range(1, 5):
            data = openalex_get("https://api.openalex.org/works", params={
                "filter": f"author.id:{short_id},primary_location.source.issn:{ISSN_FILTER},publication_year:2020-2026,type:article",
                "per-page": 50,
                "page": page,
                "sort": "publication_date:desc",
            })
            results = data.get("results") or []
            if not results:
                break
            for w in results:
                p = extract_paper(w, "R1_USTC_ShuHongYu", "arm1_ring1", target_author_id=yu_id, target_name_sub="shuhongyu")
                if add(p):
                    added_yu += 1
                    if added_yu >= 35:
                        break
            if added_yu >= 35 or len(results) < 50:
                break
            time.sleep(0.2)
        print(f"  [HUB] R1_USTC_ShuHongYu: added {added_yu} papers (incl. hybrid Nature Portfolio)")

    # 2. Qi Wu (ZJU Dept Chem) — ALL Nature Portfolio 2020-2026 (incl. hybrid)
    wu_seed = openalex_get("https://api.openalex.org/works/https://doi.org/10.1038/s41929-026-01624-6")
    wu_id = ""
    for a in wu_seed.get("authorships", []):
        nm = (a.get("author") or {}).get("display_name", "")
        if nm.strip().lower() == "qi wu":
            wu_id = (a.get("author") or {}).get("id", "")
            print(f"[RESOLVED] Qi Wu: {wu_id} | {nm}")
            break
    if wu_id:
        short_id = wu_id.split("/")[-1]
        added_wu = 0
        for page in range(1, 4):
            data = openalex_get("https://api.openalex.org/works", params={
                "filter": f"author.id:{short_id},primary_location.source.issn:{ISSN_FILTER},publication_year:2020-2026,type:article",
                "per-page": 50,
                "page": page,
                "sort": "publication_date:desc",
            })
            results = data.get("results") or []
            if not results:
                break
            for w in results:
                p = extract_paper(w, "R1_ZJU_QiWu", "arm1_ring1", target_author_id=wu_id)
                if p and ("zhejiang" in (p["target_aff"] + p["last_aff"]).lower() or "hangzhou" in (p["target_aff"] + p["last_aff"]).lower()):
                    if add(p):
                        added_wu += 1
            if len(results) < 50:
                break
            time.sleep(0.2)
        print(f"  [HUB] R1_ZJU_QiWu: added {added_wu} extra papers (incl. hybrid)")

    # 3. Top up R3_ZJU_Chem to 24 distinct primary-last PIs
    zju_existing_pis = {p["pi_id"] or p["pi_name"].lower() for p in papers if p["hub"] == "R3_ZJU_Chem"}
    zju_count = sum(1 for p in papers if p["hub"] == "R3_ZJU_Chem")
    need = 24 - zju_count
    added_zju = 0
    if need > 0:
        for page in range(1, 6):
            data = openalex_get("https://api.openalex.org/works", params={
                "filter": f"institutions.id:I76130692,raw_affiliation_strings.search:\"Department of Chemistry\",primary_location.source.issn:{ISSN_FILTER},publication_year:2022-2026,open_access.is_oa:true,type:article",
                "per-page": 50,
                "page": page,
                "sort": "publication_date:desc",
            })
            results = data.get("results") or []
            if not results:
                break
            for w in results:
                auths = w.get("authorships") or []
                if not auths:
                    continue
                last_a = auths[-1]
                last_insts = [((i.get("id") or "").split("/")[-1]) for i in (last_a.get("institutions") or [])]
                last_aff_str = " | ".join(last_a.get("raw_affiliation_strings") or [])
                if "I76130692" not in last_insts:
                    continue
                if not re.search(r"department of chemistry|school of chemistry", last_aff_str, re.I):
                    continue
                last_name = (last_a.get("author") or {}).get("display_name", "").strip()
                last_id = (last_a.get("author") or {}).get("id", "")
                if not last_name or "qi wu" in last_name.lower():
                    continue
                pk = last_id or last_name.lower()
                if pk in zju_existing_pis:
                    continue
                p = extract_paper(w, "R3_ZJU_Chem", "arm2_ring3")
                if add(p):
                    zju_existing_pis.add(pk)
                    added_zju += 1
                    if added_zju >= need:
                        break
            if added_zju >= need or len(results) < 50:
                break
            time.sleep(0.2)
    print(f"  [HUB] R3_ZJU_Chem: topped up +{added_zju} (total {zju_count + added_zju})")

    # Recompute stats & assert zero overlap
    overlap = sorted(existing_dois & EXCL_DOIS)
    assert len(overlap) == 0, f"Overlap: {overlap}"
    by_hub = defaultdict(int)
    for p in papers:
        by_hub[p["hub"]] += 1

    manifest["doi_overlap"] = 0
    manifest["total_manifest"] = len(papers)
    manifest["by_hub"] = dict(by_hub)
    manifest["papers"] = papers
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"\n[DONE] Updated manifest_C167.json: {len(papers)} total papers, doi_overlap=0")
    for k, v in sorted(by_hub.items()):
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()

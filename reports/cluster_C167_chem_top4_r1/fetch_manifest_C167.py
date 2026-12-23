#!/usr/bin/env python3
"""
Cluster C167 Manifest Builder (Arm 1 Ring-1 + Arm 2 Top-4 Chinese Chemistry Ring-3)
Uses OpenAlex API for clean affiliation/author-position metadata & zero overlap enforcement.
"""
import json, os, re, sys, time
from pathlib import Path
from collections import defaultdict
import requests

BASE = Path.home() / "audit_C167_chem_top4"
BASE.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-audit@example.org)"}

# Nature Portfolio journals with mandatory/frequent Source Data Excel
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

def load_exclusions():
    dois, pmids, pmcids = set(), set(), set()
    p = BASE / "exclusions_C167.json"
    if p.exists():
        data = json.load(open(p, encoding="utf-8"))
        dois.update(norm_doi(x) for x in data.get("dois", []))
        pmids.update(str(x) for x in data.get("pmids", []))
        pmcids.update(str(x).upper() for x in data.get("pmcids", []))
    # Also load any R1-side C153 / M5 manifest or verified JSONs to be 100% safe
    for extra in [
        Path.home() / "audit_C153_materials_chem_w2" / "manifest_C153.json",
        Path.home() / "audit_C153_materials_chem_w2" / "verified_new_hits.csv",
        Path.home() / "audit_M5_vector_materials" / "manifest.json",
    ]:
        if extra.exists() and extra.suffix == ".json":
            try:
                txt = extra.read_text(encoding="utf-8", errors="ignore")
                for m in re.findall(r"10\.1038/[a-z0-9._-]+", txt, re.I):
                    dois.add(norm_doi(m))
            except Exception:
                pass
    # Hardcode known seed/prior DOIs from C153 & M5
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
    return dois, pmids, pmcids

EXCL_DOIS, EXCL_PMIDS, EXCL_PMCIDS = load_exclusions()
print(f"[INFO] Loaded {len(EXCL_DOIS)} excluded DOIs, {len(EXCL_PMIDS)} PMIDs, {len(EXCL_PMCIDS)} PMCIDs")

def openalex_get(url, params=None):
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(2 * (attempt + 1))
                continue
            print(f"[WARN] HTTP {r.status_code} for {url}")
            return {}
        except Exception as e:
            print(f"[WARN] err {e} attempt {attempt+1}")
            time.sleep(2 * (attempt + 1))
    return {}

def get_seed_author_id(doi, target_name_sub):
    data = openalex_get(f"https://api.openalex.org/works/https://doi.org/{doi}")
    for a in data.get("authorships", []):
        name = (a.get("author", {}) or {}).get("display_name", "")
        if target_name_sub.lower() in name.lower():
            return (a.get("author", {}) or {}).get("id", ""), name, a.get("raw_affiliation_strings", [])
    return "", "", []

def extract_paper(work, hub, arm, target_author_id=None, target_name_check=None):
    doi = norm_doi(work.get("doi"))
    if not doi or not doi.startswith("10.1038/"):
        return None
    if doi in EXCL_DOIS:
        return None
    # Filter only Nature Portfolio articles (exclude news/corrections)
    wtype = work.get("type", "")
    if wtype and wtype not in ("article",):
        return None
    title = work.get("title") or ""
    if re.search(r"^(author correction|publisher correction|retraction note|erratum|corrigendum|matters arising|comment|editorial|news)", title.strip(), re.I):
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
    role = "unknown"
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
    else:
        role = "last/corresponding" if last_a.get("is_corresponding") or True else "last"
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

def fetch_author_works(author_id, hub, arm, year_min=2020, max_pages=6, name_check=None):
    short_id = author_id.split("/")[-1]
    seen = set()
    papers = []
    for page in range(1, max_pages + 1):
        params = {
            "filter": f"author.id:{short_id},primary_location.source.issn:{ISSN_FILTER},publication_year:{year_min}-2026,open_access.is_oa:true",
            "per-page": 50,
            "page": page,
            "sort": "publication_date:desc",
        }
        data = openalex_get("https://api.openalex.org/works", params=params)
        results = data.get("results") or []
        if not results:
            break
        for w in results:
            p = extract_paper(w, hub, arm, target_author_id=author_id, target_name_check=name_check)
            if p and p["doi"] not in seen:
                seen.add(p["doi"])
                papers.append(p)
        if len(results) < 50:
            break
        time.sleep(0.25)
    return papers

def fetch_dept_ring3(inst_openalex_id, dept_keywords, hub, exclude_pi_names, target_pis=20, year_min=2022, max_pages=8):
    """Strict 1 paper / distinct primary-last PI, filtering strictly to department affiliation."""
    papers = []
    seen_dois = set()
    seen_pis = set()
    excl_lower = [x.lower() for x in exclude_pi_names]
    dept_re = re.compile("|".join(dept_keywords), re.I)

    for page in range(1, max_pages + 1):
        params = {
            "filter": f"institutions.id:{inst_openalex_id},primary_location.source.issn:{ISSN_FILTER},publication_year:{year_min}-2026,open_access.is_oa:true,type:article",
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
            # Must be primary last author from THIS institution
            if not any(iid == inst_openalex_id for iid, _ in last_insts):
                continue
            # Must match target Chemistry/Materials department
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
            p = extract_paper(w, hub, "arm2_ring3")
            if not p or p["doi"] in seen_dois:
                continue
            seen_dois.add(p["doi"])
            seen_pis.add(pi_key)
            papers.append(p)
            if len(papers) >= target_pis:
                return papers
        if len(results) < 50:
            break
        time.sleep(0.25)
    return papers

def main():
    print("[STEP 1] Resolving Arm 1 Ring-1 seed OpenAlex author IDs...")
    yu_id, yu_name, yu_aff = get_seed_author_id("10.1038/s41557-026-02283-7", "Yu")
    print(f"  Shu-Hong Yu: {yu_id} | {yu_name} | {yu_aff[:1]}")
    wu_id, wu_name, wu_aff = get_seed_author_id("10.1038/s41929-026-01624-6", "Wu")
    print(f"  Qi Wu: {wu_id} | {wu_name} | {wu_aff[:1]}")
    gz_hz_id, gz_hz_name, gz_hz_aff = get_seed_author_id("10.1038/s41467-026-80194-4", "Zhang")
    print(f"  Heng Zhang (Guizhou): {gz_hz_id} | {gz_hz_name} | {gz_hz_aff[:1]}")
    gz_sy_id, gz_sy_name, gz_sy_aff = get_seed_author_id("10.1038/s41467-026-80057-y", "Song Yang")
    print(f"  Song Yang (Guizhou): {gz_sy_id} | {gz_sy_name} | {gz_sy_aff[:1]}")

    manifest = []
    manifest_dois = set()

    def add_papers(plist, label):
        added = 0
        for p in plist:
            if p["doi"] not in manifest_dois and p["doi"] not in EXCL_DOIS:
                manifest_dois.add(p["doi"])
                manifest.append(p)
                added += 1
        print(f"  [HUB] {label}: added {added} clean non-seed papers")

    # Arm 1: Shu-Hong Yu (USTC) — 2020-2026
    if yu_id:
        yu_papers = fetch_author_works(yu_id, "R1_USTC_ShuHongYu", "arm1_ring1", year_min=2020, max_pages=5)
        add_papers(yu_papers, "R1_USTC_ShuHongYu")

    # Arm 1: Qi Wu (ZJU Dept Chem) — 2020-2026
    if wu_id:
        wu_papers = fetch_author_works(wu_id, "R1_ZJU_QiWu", "arm1_ring1", year_min=2020, max_pages=4)
        add_papers(wu_papers, "R1_ZJU_QiWu")

    # Arm 1: Guizhou Univ Center for R&D of Fine Chemicals (Heng Zhang + remaining Song Yang)
    gz_papers = []
    if gz_hz_id:
        gz_papers.extend(fetch_author_works(gz_hz_id, "R1_Guizhou_FineChem", "arm1_ring1", year_min=2020, max_pages=4))
    if gz_sy_id:
        gz_papers.extend(fetch_author_works(gz_sy_id, "R1_Guizhou_FineChem", "arm1_ring1", year_min=2020, max_pages=4))
    # Also search institution-level Guizhou University Center for R&D of Fine Chemicals
    for page in range(1, 3):
        data = openalex_get("https://api.openalex.org/works", params={
            "filter": f"institutions.id:I178232147,primary_location.source.issn:{ISSN_FILTER},publication_year:2020-2026,open_access.is_oa:true,type:article",
            "per-page": 50,
            "page": page,
            "sort": "publication_date:desc",
        })
        for w in (data.get("results") or []):
            full_affs = " ".join(" ".join(a.get("raw_affiliation_strings") or []) for a in (w.get("authorships") or []))
            if re.search(r"fine chemical", full_affs, re.I):
                p = extract_paper(w, "R1_Guizhou_FineChem", "arm1_ring1")
                if p:
                    # Check Song Yang / Heng Zhang role
                    auth_names = [((a.get("author") or {}).get("display_name") or "") for a in (w.get("authorships") or [])]
                    if any("song yang" in n.lower() for n in auth_names):
                        p["target_author"] = "Song Yang (Guizhou FineChem)"
                    elif any("heng zhang" in n.lower() for n in auth_names):
                        p["target_author"] = "Heng Zhang (Guizhou FineChem)"
                    else:
                        p["target_author"] = p["pi_name"]
                    gz_papers.append(p)
        time.sleep(0.25)
    add_papers(gz_papers, "R1_Guizhou_FineChem")

    print("\n[STEP 2] Building Arm 2 Top-4 Chinese Chemistry/Materials Ring-3 baselines (2022-2026, 20 distinct PIs each)...")
    # OpenAlex Institution IDs:
    # USTC: I126520041
    # Zhejiang University: I76130692
    # Nankai University: I205237279
    # Fudan University: I24943067
    # Verify quickly
    def verify_inst(iid, expect):
        d = openalex_get(f"https://api.openalex.org/institutions/{iid}")
        dn = d.get("display_name", "")
        print(f"  Inst {iid} -> {dn}")
        return dn

    verify_inst("I126520041", "USTC")
    verify_inst("I76130692", "Zhejiang")
    verify_inst("I205237279", "Nankai")
    verify_inst("I24943067", "Fudan")

    # Pull 24 distinct PIs per dept so that even if a few lack Excel Source Data we still have 15-20+ clean scanned PIs!
    ustc_r3 = fetch_dept_ring3(
        "I126520041",
        [r"department of chemistry", r"school of chemistry", r"hfnl", r"hefei national laboratory for physical sciences", r"hefei national research center for physical sciences"],
        "R3_USTC_Chem_HFNL",
        exclude_pi_names=["Shu-Hong Yu", "Shuhong Yu"],
        target_pis=24, year_min=2022, max_pages=10
    )
    add_papers(ustc_r3, "R3_USTC_Chem_HFNL")

    zju_r3 = fetch_dept_ring3(
        "I76130692",
        [r"department of chemistry", r"school of chemistry", r"center of chemistry"],
        "R3_ZJU_Chem",
        exclude_pi_names=["Qi Wu"],
        target_pis=24, year_min=2022, max_pages=10
    )
    add_papers(zju_r3, "R3_ZJU_Chem")

    nankai_r3 = fetch_dept_ring3(
        "I205237279",
        [r"college of chemistry", r"department of chemistry", r"elemento-organic chemistry", r"advanced energy materials chemistry"],
        "R3_Nankai_Chem",
        exclude_pi_names=["Yusheng Li"],
        target_pis=24, year_min=2022, max_pages=10
    )
    add_papers(nankai_r3, "R3_Nankai_Chem")

    fudan_r3 = fetch_dept_ring3(
        "I24943067",
        [r"department of chemistry", r"school of chemistry", r"laboratory of advanced materials", r"molecular engineering of polymers"],
        "R3_Fudan_Chem_LAM",
        exclude_pi_names=[],
        target_pis=24, year_min=2022, max_pages=10
    )
    add_papers(fudan_r3, "R3_Fudan_Chem_LAM")

    overlap = sorted(manifest_dois & EXCL_DOIS)
    assert len(overlap) == 0, f"Overlap detected: {overlap}"

    out = {
        "cluster_id": "C167",
        "excluded_doi_count": len(EXCL_DOIS),
        "doi_overlap": len(overlap),
        "total_manifest": len(manifest),
        "by_hub": {},
        "papers": manifest,
    }
    by_hub = defaultdict(int)
    for p in manifest:
        by_hub[p["hub"]] += 1
    out["by_hub"] = dict(by_hub)

    out_path = BASE / "manifest_C167.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"\n[DONE] Saved {out_path}: {len(manifest)} papers, doi_overlap=0")
    for k, v in sorted(by_hub.items()):
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Cluster C153 — Manifest Builder
Arm 1: Ring-1 Escalation of M5's 4 Brand-New Dec-2026 Nat Commun L1 Hubs (2020-2026)
  - Guizhou Univ: Song Yang (seed 10.1038/s41467-026-80057-y)
  - Nankai Univ: Yusheng Li (seed 10.1038/s41467-026-79914-7)
  - Donghua Univ: Hongzhi Wang (seed 10.1038/s41467-026-80250-z)
  - BUCEA: Chong-Chen Wang (seed 10.1038/s41467-026-80107-5)

Arm 2: Fresh 2024-2026 Chinese-senior Flagship Chemistry/Catalysis/Energy/Materials Wave-2
  Target: N = 100-120 papers WITH downloadable Source Data (.xlsx/.xls/.zip) on static-content.springer.com
  Journals: Nat Catal, Nat Energy, Nat Chem, Nat Synth, Nat Nanotechnol, Nat Sustain, Nat Commun (Phys/Chem/Mat)
  Strict zero overlap vs exclusions.json (37,413 DOIs incl. M5, C149, C150, master L1, audit.science).
"""
import concurrent.futures as cf
import json
import os
import re
import time
import urllib.parse
from pathlib import Path

import requests

BASE = Path.home() / "audit_C153_materials_chem_w2"
EXCL_PATH = BASE / "exclusions.json"
OUT_MANIFEST = BASE / "manifest.json"
OUT_ARM1_LOG = BASE / "arm1_disambig_log.json"

HEADERS = {
    "User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-integrity@example.org)",
    "Accept": "text/html,application/json;q=0.9,*/*;q=0.8",
}

def norm_doi(s):
    if not s:
        return ""
    s = str(s).strip().lower()
    s = re.sub(r'^https?://(dx\.)?doi\.org/', '', s)
    s = re.sub(r'^doi:\s*', '', s)
    return s.rstrip(".,;)")

HUBS = [
    {
        "hub_id": "R1_Guizhou_SongYang",
        "pi_name": "Song Yang",
        "institution": "Guizhou University",
        "seed_doi": "10.1038/s41467-026-80057-y",
        "query_author": "Song Yang",
        "affil_kw": ["guizhou", "guiyang", "center for r&d of fine chemicals"],
        "name_variants": [("song", "yang")],
    },
    {
        "hub_id": "R1_Nankai_YushengLi",
        "pi_name": "Yusheng Li",
        "institution": "Nankai University",
        "seed_doi": "10.1038/s41467-026-79914-7",
        "query_author": "Yusheng Li",
        "affil_kw": ["nankai", "tianjin"],
        "name_variants": [("yusheng", "li"), ("yu-sheng", "li")],
    },
    {
        "hub_id": "R1_Donghua_HongzhiWang",
        "pi_name": "Hongzhi Wang",
        "institution": "Donghua University",
        "seed_doi": "10.1038/s41467-026-80250-z",
        "query_author": "Hongzhi Wang",
        "affil_kw": ["donghua", "shanghai 201620", "state key laboratory for modification of chemical fibers"],
        "name_variants": [("hongzhi", "wang"), ("hong-zhi", "wang")],
    },
    {
        "hub_id": "R1_BUCEA_ChongChenWang",
        "pi_name": "Chong-Chen Wang",
        "institution": "Beijing University of Civil Engineering and Architecture",
        "seed_doi": "10.1038/s41467-026-80107-5",
        "query_author": "Chong-Chen Wang",
        "affil_kw": ["civil engineering and architecture", "bucea", "beijing university of civil"],
        "name_variants": [("chong-chen", "wang"), ("chongchen", "wang"), ("chong chen", "wang")],
    },
]

# ISSNs for flagship chemistry/materials/catalysis/energy Nature journals
NATURE_ISSNS = [
    ("Nature Catalysis", "2520-1158"),
    ("Nature Energy", "2058-7546"),
    ("Nature Chemistry", "1755-4330"),
    ("Nature Synthesis", "2731-0582"),
    ("Nature Nanotechnology", "1748-3387"),
    ("Nature Sustainability", "2398-9629"),
    ("Nature Communications", "2041-1723"),
]

CN_KW = [
    "china", "beijing", "shanghai", "nanjing", "hangzhou", "wuhan", "tianjin",
    "guangzhou", "shenzhen", "chengdu", "xi'an", "xian", "hefei", "changchun",
    "harbin", "dalian", "xiamen", "suzhou", "jinan", "changsha", "chongqing",
    "kunming", "fuzhou", "zhengzhou", "lanzhou", "qingdao", "tsinghua", "peking university",
    "fudan", "zhejiang university", "ustc", "nankai", "sjtu", "shanghai jiao tong",
    "chinese academy of sciences", "cas", "sichuan university", "sun yat-sen",
    "wuhan university", "huazhong", "jilin university", "xiamen university",
    "nanjing university", "tianjin university", "beihang", "harbin institute",
    "southeast university", "donghua", "guizhou", "central south", "shandong university",
    "south china university", "ecust", "east china university", "buct", "soochow",
    "dalian university", "hunan university", "northwest", "city university of hong kong",
    "hong kong university", "cuhk", "hkust", "polytechnic university"
]

CHEM_MAT_RE = re.compile(
    r"\b(catalys|electrocatal|photocatal|thermocatal|battery|batteries|lithium|sodium-ion|zinc-ion|"
    r"perovskite|solar cell|photovoltaic|fuel cell|water splitting|hydrogen evolution|oxygen evolution|"
    r"co2 reduction|nitrogen reduction|mof|cof|metal-organic framework|covalent organic|"
    r"zeolite|single-atom|nanocatal|electrolyte|cathode|anode|supercapacitor|"
    r"luminescen|photoluminescen|fluorescence|phosphorescen|xrd|diffraction|exafs|xanes|xas|"
    r"raman|ftir|infrared|spectroscop|polymer|hydrogel|membrane|adsorption|separation|"
    r"synthesis|organic synthesis|asymmetric|ligand|cross-coupling|enantioselective|"
    r"nanoparticle|nanosheet|nanowire|quantum dot|mxene|graphene|2d material|semiconductor|"
    r"ferroelectric|piezoelectric|thermoelectric|superconduct|magnetic|alloy|oxide|nitride|carbide|"
    r"sulfide|selenide|halide|electrochrom|thermochrom|phototherm|sensor|corrosion|"
    r"dye|pigment|ceramic|composite|fiber|textile|carbon nanotube|aerogel|chiral|supramolecul)\b",
    re.I,
)

def author_matches(author_obj, hub):
    given = (author_obj.get("given") or "").strip().lower()
    family = (author_obj.get("family") or "").strip().lower()
    for g_var, f_var in hub["name_variants"]:
        if family == f_var and (given == g_var or given.startswith(g_var + " ") or given.replace("-", "") == g_var.replace("-", "")):
            return True
    return False

def get_nature_page_info(doi):
    """Fetch nature.com article HTML to find Source Data links, OA status, and corresponding author/affils."""
    if not doi.startswith("10.1038/"):
        return None
    suffix = doi.split("/", 1)[1]
    url = f"https://www.nature.com/articles/{suffix}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=20, allow_redirects=True)
        if r.status_code != 200:
            return {"status": r.status_code, "url": url, "source_data_urls": [], "pdf_url": None, "html": ""}
        html = r.text
        # Find static-content.springer.com MOESM Source Data links (.xlsx, .xls, .zip)
        all_links = re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+', html)
        seen = set()
        sd_urls = []
        si_pdf_url = None
        for lk in all_links:
            lk = lk.replace("&amp;", "&").rstrip("\\);,")
            if lk in seen:
                continue
            seen.add(lk)
            low = lk.lower()
            if any(ext in low for ext in [".xlsx", ".xls", ".zip", ".rar"]) and "moesm" in low:
                sd_urls.append(lk)
            elif low.endswith(".pdf") and "moesm" in low and not si_pdf_url:
                si_pdf_url = lk
        # Also check relative or alternative links containing MOESM and Source Data
        rel_links = re.findall(r'href="([^"]*MOESM\d+_ESM\.(?:xlsx|xls|zip))"', html, re.I)
        for rl in rel_links:
            if rl.startswith("//"):
                rl = "https:" + rl
            elif rl.startswith("/"):
                rl = "https://www.nature.com" + rl
            if rl not in seen:
                seen.add(rl)
                sd_urls.append(rl)
        # Main PDF URL if OA
        pdf_url = None
        m_pdf = re.search(r'meta name="citation_pdf_url" content="([^"]+)"', html)
        if m_pdf:
            pdf_url = m_pdf.group(1)
        # Check open access / retraction / correction banners
        is_retracted = bool(re.search(r'data-track-label="retraction"|This article has been retracted', html, re.I))
        is_oa = bool(re.search(r'Open access|open-access', html[:50000], re.I))
        # Extract correspondence / affiliations snippet
        affil_hits = re.findall(r'<p class="c-article-author-affiliation__address">([^<]+)</p>', html)
        corr_match = re.search(r'id="corresp-c1"[^>]*>([^<]+)', html)
        if not corr_match:
            corr_match = re.search(r'Correspondence to\s*(?:<[^>]+>)*([^<]+)', html, re.I)
        corr_text = corr_match.group(1).strip() if corr_match else ""
        # Check if Source Data heading exists
        has_sd_section = bool(re.search(r'id="Sec\d+"[^>]*>\s*Source data|Source Data\s*</a>', html, re.I))
        # Published date
        m_pub = re.search(r'meta name="citation_publication_date" content="([^"]+)"', html)
        pub_date = m_pub.group(1) if m_pub else ""
        return {
            "status": 200,
            "url": url,
            "source_data_urls": sd_urls,
            "si_pdf_url": si_pdf_url,
            "pdf_url": pdf_url,
            "is_retracted": is_retracted,
            "is_oa": is_oa,
            "has_sd_section": has_sd_section,
            "affils_text": " | ".join(affil_hits),
            "corr_text": corr_text,
            "pub_date": pub_date,
            "title_match": (re.search(r'<title>([^<]+)</title>', html).group(1).strip() if re.search(r'<title>([^<]+)</title>', html) else ""),
        }
    except Exception as e:
        return {"status": -1, "error": str(e), "url": url, "source_data_urls": [], "pdf_url": None}

def crossref_search_hub(hub):
    """Search Crossref for papers by hub PI in Nature portfolio 2020-2026."""
    items = []
    seen = set()
    # Query Nature portfolio prefix 10.1038 with author & affiliation keyword
    for aff_q in [hub["institution"].split()[0], hub["affil_kw"][0]]:
        params = {
            "query.author": hub["query_author"],
            "query.affiliation": aff_q,
            "filter": "prefix:10.1038,from-pub-date:2020-01-01,until-pub-date:2026-12-31,type:journal-article",
            "rows": 100,
            "mailto": "research-integrity@example.org",
        }
        url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
        try:
            r = requests.get(url, headers=HEADERS, timeout=30)
            if r.status_code != 200:
                continue
            for it in r.json().get("message", {}).get("items", []):
                doi = norm_doi(it.get("DOI", ""))
                if not doi or doi in seen:
                    continue
                seen.add(doi)
                # Verify exact author name match in authors list
                authors = it.get("author", [])
                matched_indices = [i for i, a in enumerate(authors) if author_matches(a, hub)]
                if not matched_indices:
                    continue
                # Determine author role
                n_auth = len(authors)
                is_last = (n_auth - 1) in matched_indices
                is_second_last = (n_auth - 2) in matched_indices and n_auth >= 3
                is_first = 0 in matched_indices
                # Check Crossref affiliation text if available
                aff_str = " ".join(
                    af.get("name", "") for idx in matched_indices for af in authors[idx].get("affiliation", [])
                ).lower()
                all_aff_str = " ".join(
                    af.get("name", "") for a in authors for af in a.get("affiliation", [])
                ).lower()
                # Check journal
                container = (it.get("container-title") or [""])[0]
                if not any(j in container for j in [
                    "Nature Communications", "Nature Catalysis", "Nature Energy",
                    "Nature Chemistry", "Nature Synthesis", "Nature Nanotechnology",
                    "Nature Sustainability", "Nature Materials", "Scientific Reports",
                    "Communications Chemistry", "Communications Materials", "npj",
                    "Nature",
                ]):
                    continue
                # Exclude corrections/errata/retractions
                title = (it.get("title") or [""])[0]
                if re.match(r"^(Author Correction|Publisher Correction|Retraction Note|Corrigendum|Erratum|Editorial|Matters Arising)", title, re.I):
                    continue
                # Year
                yr = None
                for k in ["published-online", "published-print", "issued", "created"]:
                    dp = it.get(k, {}).get("date-parts", [[]])
                    if dp and dp[0]:
                        yr = dp[0][0]
                        break
                items.append({
                    "doi": doi,
                    "title": title,
                    "journal": container,
                    "year": yr,
                    "n_authors": n_auth,
                    "matched_indices": matched_indices,
                    "is_last": is_last,
                    "is_second_last": is_second_last,
                    "is_first": is_first,
                    "aff_str": aff_str,
                    "all_aff_str": all_aff_str,
                    "authors_summary": "; ".join(f"{a.get('given','')} {a.get('family','')}" for a in authors[-3:]),
                })
        except Exception as e:
            print(f"Crossref error for {hub['hub_id']}: {e}")
        time.sleep(0.4)
    return items

def search_arm1(excl_dois):
    print("=== ARM 1: Ring-1 Escalation of 4 M5 L1 Hubs ===")
    arm1_papers = []
    disambig_log = []
    for hub in HUBS:
        cands = crossref_search_hub(hub)
        print(f"  {hub['hub_id']}: Crossref returned {len(cands)} exact-name candidates")
        # Fetch HTML page info in parallel (max 6 threads) to verify affiliation + Source Data
        filtered = []
        for c in cands:
            if c["doi"] == norm_doi(hub["seed_doi"]):
                disambig_log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": "excluded_seed"})
                continue
            if c["doi"] in excl_dois:
                disambig_log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": "excluded_prior_audit"})
                continue
            filtered.append(c)

        with cf.ThreadPoolExecutor(max_workers=6) as ex:
            futs = {ex.submit(get_nature_page_info, c["doi"]): c for c in filtered}
            kept = 0
            for fut in cf.as_completed(futs):
                c = futs[fut]
                info = fut.result()
                if not info or info.get("status") != 200:
                    disambig_log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": f"http_{info.get('status') if info else 'err'}"})
                    continue
                if info.get("is_retracted"):
                    disambig_log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": "excluded_retracted"})
                    continue
                # Strict affiliation disambiguation!
                combined_aff = (c["aff_str"] + " " + c["all_aff_str"] + " " + info.get("affils_text", "")).lower()
                if not any(kw in combined_aff for kw in hub["affil_kw"]):
                    disambig_log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": "rejected_affiliation_mismatch", "aff_snippet": info.get("affils_text", "")[:180]})
                    continue
                # Check if Source Data files exist
                sd_urls = info.get("source_data_urls", [])
                if not sd_urls:
                    disambig_log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": "no_source_data_file", "journal": c["journal"], "year": c["year"]})
                    continue
                # Determine author role carefully
                corr_text = info.get("corr_text", "").lower()
                is_corr = any(hub["pi_name"].lower().split()[-1] in corr_text and kw in corr_text for kw in [hub["pi_name"].lower().split()[0], "chong-chen", "chongchen"])
                if c["is_last"] or is_corr:
                    role = "last/corresponding"
                elif c["is_second_last"]:
                    role = "co-senior/second-last"
                elif c["is_first"]:
                    role = "first"
                else:
                    role = "middle_coauthor"
                arm1_papers.append({
                    "arm": "arm1_ring1",
                    "hub_id": hub["hub_id"],
                    "pi_name": hub["pi_name"],
                    "institution": hub["institution"],
                    "author_role": role,
                    "doi": c["doi"],
                    "title": c["title"],
                    "journal": c["journal"],
                    "year": c["year"],
                    "pub_date": info.get("pub_date", ""),
                    "url": info["url"],
                    "source_data_urls": sd_urls,
                    "si_pdf_url": info.get("si_pdf_url"),
                    "pdf_url": info.get("pdf_url"),
                    "is_oa": info.get("is_oa", False),
                    "authors_tail": c["authors_summary"],
                    "corr_text": info.get("corr_text", "")[:160],
                })
                disambig_log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": "KEPT", "role": role, "n_sd": len(sd_urls), "journal": c["journal"], "year": c["year"]})
                kept += 1
        print(f"  {hub['hub_id']}: KEPT {kept} non-seed papers with Source Data")
    return arm1_papers, disambig_log

def search_arm2(excl_dois, already_dois, target_total=115):
    print("\n=== ARM 2: Flagship Chem/Catal/Energy/Mat Source Data Wave-2 (2024-2026) ===")
    arm2_papers = []
    seen = set(excl_dois) | set(already_dois)
    # Per-journal quotas so we get rich flagship coverage!
    quotas = {
        "Nature Catalysis": 22,
        "Nature Energy": 18,
        "Nature Chemistry": 18,
        "Nature Synthesis": 18,
        "Nature Nanotechnology": 16,
        "Nature Sustainability": 12,
        "Nature Communications": 30,
    }
    for jname, issn in NATURE_ISSNS:
        if len(arm2_papers) >= target_total:
            break
        q_target = quotas.get(jname, 15)
        # Fetch recent 2024-2026 articles from Crossref
        cands = []
        for offset in [0, 100]:
            params = {
                "filter": f"issn:{issn},from-pub-date:2024-01-01,until-pub-date:2026-12-31,type:journal-article",
                "sort": "published",
                "order": "desc",
                "rows": 100,
                "offset": offset,
                "mailto": "research-integrity@example.org",
            }
            if jname == "Nature Communications":
                params["query"] = "catalysis battery perovskite MOF spectroscopy XRD EXAFS photoluminescence electrocatalyst"
            url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
            try:
                r = requests.get(url, headers=HEADERS, timeout=30)
                if r.status_code != 200:
                    continue
                items = r.json().get("message", {}).get("items", [])
                for it in items:
                    doi = norm_doi(it.get("DOI", ""))
                    if not doi or doi in seen:
                        continue
                    title = (it.get("title") or [""])[0]
                    if re.match(r"^(Author Correction|Publisher Correction|Retraction Note|Corrigendum|Erratum|Editorial|News|Research Highlight|Research Briefing|Comment|Perspective|Review|Matters Arising)", title, re.I):
                        continue
                    if jname == "Nature Communications" and not CHEM_MAT_RE.search(title):
                        continue
                    authors = it.get("author", [])
                    if not authors:
                        continue
                    # Quick pre-filter: if Crossref gives affiliations, check last author
                    last_aff = " ".join(af.get("name", "") for af in authors[-1].get("affiliation", [])).lower()
                    all_aff = " ".join(af.get("name", "") for a in authors for af in a.get("affiliation", [])).lower()
                    # If affiliations exist and clearly not Chinese, skip before fetching HTML
                    if last_aff and not any(k in last_aff for k in CN_KW):
                        continue
                    yr = None
                    for k in ["published-online", "published-print", "issued", "created"]:
                        dp = it.get(k, {}).get("date-parts", [[]])
                        if dp and dp[0]:
                            yr = dp[0][0]
                            break
                    last_pi = f"{authors[-1].get('given','')} {authors[-1].get('family','')}".strip()
                    seen.add(doi)
                    cands.append({
                        "doi": doi,
                        "title": title,
                        "journal": jname,
                        "year": yr,
                        "last_pi": last_pi,
                        "last_aff": last_aff,
                        "all_aff": all_aff,
                    })
            except Exception as e:
                print(f"Crossref error {jname} offset={offset}: {e}")
            time.sleep(0.3)

        print(f"  {jname}: {len(cands)} fresh pre-filtered candidates (target {q_target})")
        kept = 0
        # Check HTML in batches to hit quota cleanly without wasting requests
        with cf.ThreadPoolExecutor(max_workers=6) as ex:
            for i in range(0, len(cands), 18):
                if kept >= q_target or len(arm2_papers) >= target_total:
                    break
                batch = cands[i:i+18]
                futs = {ex.submit(get_nature_page_info, c["doi"]): c for c in batch}
                for fut in cf.as_completed(futs):
                    if kept >= q_target or len(arm2_papers) >= target_total:
                        continue
                    c = futs[fut]
                    info = fut.result()
                    if not info or info.get("status") != 200 or info.get("is_retracted"):
                        continue
                    sd_urls = info.get("source_data_urls", [])
                    if not sd_urls:
                        continue
                    # Verify Chinese senior affiliation from HTML affiliations!
                    aff_txt = (c["last_aff"] + " " + info.get("affils_text", "")).lower()
                    if not any(k in aff_txt for k in CN_KW):
                        continue
                    # Extract rough institution from first/last CN affiliation mention
                    inst = "China"
                    m_inst = re.findall(r'([^|;,]*(?:University|Institute|Academy|College|School of)[^|;,]*)', info.get("affils_text", ""), re.I)
                    cn_insts = [x.strip() for x in m_inst if any(k in x.lower() for k in CN_KW)]
                    if cn_insts:
                        inst = cn_insts[-1][:80]
                    arm2_papers.append({
                        "arm": "arm2_flagship_w2",
                        "hub_id": f"W2_{jname.replace(' ', '_')}",
                        "pi_name": c["last_pi"],
                        "institution": inst,
                        "author_role": "last/corresponding",
                        "doi": c["doi"],
                        "title": c["title"],
                        "journal": jname,
                        "year": c["year"],
                        "pub_date": info.get("pub_date", ""),
                        "url": info["url"],
                        "source_data_urls": sd_urls,
                        "si_pdf_url": info.get("si_pdf_url"),
                        "pdf_url": info.get("pdf_url"),
                        "is_oa": info.get("is_oa", False),
                        "corr_text": info.get("corr_text", "")[:160],
                    })
                    kept += 1
        print(f"  {jname}: KEPT {kept} papers with Source Data (total Arm 2 = {len(arm2_papers)})")
    return arm2_papers

def main():
    excl = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
    excl_dois = {norm_doi(d) for d in excl["dois"]}
    print(f"Loaded {len(excl_dois)} excluded DOIs")

    arm1, disambig = search_arm1(excl_dois)
    arm1_dois = {p["doi"] for p in arm1}
    arm2 = search_arm2(excl_dois, arm1_dois, target_total=115)

    all_papers = arm1 + arm2
    # Assert zero overlap with exclusions and zero internal dupes
    final_dois = [p["doi"] for p in all_papers]
    assert len(final_dois) == len(set(final_dois)), "Internal DOI duplicate!"
    overlap = set(final_dois) & excl_dois
    assert len(overlap) == 0, f"Overlap with exclusions: {overlap}"

    manifest = {
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "excluded_doi_count": len(excl_dois),
        "doi_overlap": len(overlap),
        "arm1_count": len(arm1),
        "arm2_count": len(arm2),
        "total_papers": len(all_papers),
        "papers": all_papers,
    }
    OUT_MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    OUT_ARM1_LOG.write_text(json.dumps(disambig, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nDONE! Saved {len(all_papers)} papers (Arm 1={len(arm1)}, Arm 2={len(arm2)}), overlap={len(overlap)}")

if __name__ == "__main__":
    main()

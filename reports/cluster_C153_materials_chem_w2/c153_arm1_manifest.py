#!/usr/bin/env python3
"""
Cluster C153 — Arm 1 Ring-1 Manifest Builder (Fixed: uses Crossref query.author + OpenAlex + nature.com search)
Finds ALL non-seed 2020-2026 Nature-portfolio papers with Source Data for M5's 4 L1 hubs:
  1. Guizhou Univ: Song Yang (seed 10.1038/s41467-026-80057-y)
  2. Nankai Univ: Yusheng Li (seed 10.1038/s41467-026-79914-7)
  3. Donghua Univ: Hongzhi Wang (seed 10.1038/s41467-026-80250-z)
  4. BUCEA: Chong-Chen Wang (seed 10.1038/s41467-026-80107-5)
"""
import concurrent.futures as cf
import json
import re
import time
import urllib.parse
from pathlib import Path

import requests

BASE = Path.home() / "audit_C153_materials_chem_w2"
EXCL_PATH = BASE / "exclusions.json"
OUT_ARM1 = BASE / "manifest_arm1.json"
OUT_LOG = BASE / "arm1_disambig_log.json"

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
        "query_terms": ["Song Yang Guizhou", "Song Yang Guiyang"],
        "affil_kw": ["guizhou", "guiyang", "center for r&d of fine chemicals"],
        "name_variants": [("song", "yang")],
    },
    {
        "hub_id": "R1_Nankai_YushengLi",
        "pi_name": "Yusheng Li",
        "institution": "Nankai University",
        "seed_doi": "10.1038/s41467-026-79914-7",
        "query_terms": ["Yusheng Li Nankai", "Yusheng Li Tianjin"],
        "affil_kw": ["nankai", "tianjin 300071", "tianjin 300350"],
        "name_variants": [("yusheng", "li"), ("yu-sheng", "li")],
    },
    {
        "hub_id": "R1_Donghua_HongzhiWang",
        "pi_name": "Hongzhi Wang",
        "institution": "Donghua University",
        "seed_doi": "10.1038/s41467-026-80250-z",
        "query_terms": ["Hongzhi Wang Donghua"],
        "affil_kw": ["donghua", "shanghai 201620", "chemical fibers"],
        "name_variants": [("hongzhi", "wang"), ("hong-zhi", "wang")],
    },
    {
        "hub_id": "R1_BUCEA_ChongChenWang",
        "pi_name": "Chong-Chen Wang",
        "institution": "Beijing University of Civil Engineering and Architecture",
        "seed_doi": "10.1038/s41467-026-80107-5",
        "query_terms": ["Chong-Chen Wang", "Chongchen Wang"],
        "affil_kw": ["civil engineering and architecture", "bucea", "beijing university of civil"],
        "name_variants": [("chong-chen", "wang"), ("chongchen", "wang"), ("chong chen", "wang")],
    },
]

def author_matches(given, family, hub):
    g = (given or "").strip().lower()
    f = (family or "").strip().lower()
    for gv, fv in hub["name_variants"]:
        if f == fv and (g == gv or g.startswith(gv + " ") or g.replace("-", "") == gv.replace("-", "")):
            return True
    return False

def search_hub_candidates(hub):
    cands = {}
    # 1) Crossref query.author (NO query.affiliation!) across Nature Communications & Nature portfolio
    for term in hub["query_terms"]:
        params = {
            "query": term,
            "filter": "prefix:10.1038,from-pub-date:2020-01-01,until-pub-date:2026-12-31,type:journal-article",
            "rows": 100,
            "mailto": "research-integrity@example.org",
        }
        url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
        try:
            r = requests.get(url, headers=HEADERS, timeout=25)
            if r.status_code == 200:
                for it in r.json().get("message", {}).get("items", []):
                    doi = norm_doi(it.get("DOI", ""))
                    if not doi or doi in cands:
                        continue
                    title = (it.get("title") or [""])[0]
                    if re.match(r"^(Author Correction|Publisher Correction|Retraction Note|Corrigendum|Erratum|Editorial|Matters Arising)", title, re.I):
                        continue
                    authors = it.get("author", [])
                    matched = [i for i, a in enumerate(authors) if author_matches(a.get("given"), a.get("family"), hub)]
                    if not matched:
                        continue
                    yr = None
                    for k in ["published-online", "published-print", "issued", "created"]:
                        dp = it.get(k, {}).get("date-parts", [[]])
                        if dp and dp[0]:
                            yr = dp[0][0]
                            break
                    container = (it.get("container-title") or [""])[0]
                    n_auth = len(authors)
                    cands[doi] = {
                        "doi": doi,
                        "title": title,
                        "journal": container,
                        "year": yr,
                        "source": "crossref",
                        "is_last": (n_auth - 1) in matched,
                        "is_second_last": (n_auth - 2) in matched and n_auth >= 3,
                        "is_first": 0 in matched,
                        "n_authors": n_auth,
                        "matched_indices": matched,
                        "aff_str": " ".join(af.get("name", "") for idx in matched for af in authors[idx].get("affiliation", [])).lower(),
                        "all_aff_str": " ".join(af.get("name", "") for a in authors for af in a.get("affiliation", [])).lower(),
                        "authors_tail": "; ".join(f"{a.get('given','')} {a.get('family','')}" for a in authors[-3:]),
                    }
        except Exception as e:
            print(f"  Crossref err ({hub['hub_id']} / {term}): {e}")
        time.sleep(0.3)

    # 2) Nature.com site search directly (catches brand-new Dec-2026 articles in press too!)
    for q in hub["query_terms"]:
        for page in [1, 2]:
            nurl = f"https://www.nature.com/search?q={urllib.parse.quote(q)}&article_type=research&date_range=2020-2026&page={page}"
            try:
                r = requests.get(nurl, headers=HEADERS, timeout=20)
                if r.status_code != 200:
                    continue
                dois_found = re.findall(r'href="/articles/(s\d+-\d+-\d+-[a-z0-9]+)"', r.text)
                for suf in set(dois_found):
                    doi = "10.1038/" + suf.lower()
                    if doi not in cands:
                        cands[doi] = {
                            "doi": doi,
                            "title": "",
                            "journal": "",
                            "year": None,
                            "source": "nature_search",
                            "is_last": False,
                            "is_second_last": False,
                            "is_first": False,
                            "n_authors": 0,
                            "matched_indices": [],
                            "aff_str": "",
                            "all_aff_str": "",
                            "authors_tail": "",
                        }
            except Exception as e:
                print(f"  Nature search err ({hub['hub_id']}): {e}")
            time.sleep(0.3)

    # 3) EuropePMC API (author search + affiliation!)
    fam = hub["pi_name"].split()[-1]
    giv = hub["pi_name"].split()[0].replace("-", " ")
    inst_tok = hub["affil_kw"][0]
    epmc_q = f'(AUTH:"{giv} {fam}" OR AUTH:"{fam} {giv[0]}") AND AFF:"{inst_tok}" AND PUB_YEAR:[2020 TO 2026]'
    epmc_url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({"query": epmc_q, "format": "json", "pageSize": 100})
    try:
        r = requests.get(epmc_url, headers=HEADERS, timeout=25)
        if r.status_code == 200:
            for it in r.json().get("resultList", {}).get("result", []):
                doi = norm_doi(it.get("doi", ""))
                if not doi or not doi.startswith("10.1038/"):
                    continue
                if doi not in cands:
                    cands[doi] = {
                        "doi": doi,
                        "title": it.get("title", ""),
                        "journal": it.get("journalTitle", ""),
                        "year": int(it["pubYear"]) if it.get("pubYear") else None,
                        "source": "europepmc",
                        "is_last": False,
                        "is_second_last": False,
                        "is_first": False,
                        "n_authors": 0,
                        "matched_indices": [],
                        "aff_str": "",
                        "all_aff_str": (it.get("authorString") or "").lower(),
                        "authors_tail": (it.get("authorString") or "")[-120:],
                    }
    except Exception as e:
        print(f"  EuropePMC err ({hub['hub_id']}): {e}")

    return list(cands.values())

def verify_nature_html(doi, hub):
    suffix = doi.split("/", 1)[1]
    url = f"https://www.nature.com/articles/{suffix}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=20, allow_redirects=True)
        if r.status_code != 200:
            return {"status": r.status_code}
        html = r.text
        if re.search(r'data-track-label="retraction"|This article has been retracted', html, re.I):
            return {"status": "retracted"}
        # Extract metadata
        m_j = re.search(r'meta name="citation_journal_title" content="([^"]+)"', html)
        journal = m_j.group(1) if m_j else ""
        m_t = re.search(r'meta name="citation_title" content="([^"]+)"', html)
        title = m_t.group(1) if m_t else ""
        if re.match(r"^(Author Correction|Publisher Correction|Retraction Note|Corrigendum|Erratum|Editorial|Matters Arising)", title, re.I):
            return {"status": "correction_or_editorial"}
        m_pub = re.search(r'meta name="citation_publication_date" content="([^"]+)"', html)
        pub_date = m_pub.group(1) if m_pub else ""
        yr = int(pub_date[:4]) if pub_date and pub_date[:4].isdigit() else None
        # Authors list from meta tags!
        auths = re.findall(r'meta name="citation_author" content="([^"]+)"', html)
        # Check exact PI name in citation_author
        pi_match_idxs = []
        for idx, a_str in enumerate(auths):
            parts = a_str.split(",")
            if len(parts) >= 2:
                fam, giv = parts[0].strip(), parts[1].strip()
            else:
                toks = a_str.strip().split()
                giv, fam = (" ".join(toks[:-1]), toks[-1]) if len(toks) >= 2 else ("", a_str)
            if author_matches(giv, fam, hub):
                pi_match_idxs.append(idx)
        if not pi_match_idxs:
            return {"status": "author_name_mismatch", "authors_tail": "; ".join(auths[-3:])}
        # Affiliation verification!
        affil_hits = re.findall(r'<p class="c-article-author-affiliation__address">([^<]+)</p>', html)
        affils_text = " | ".join(affil_hits)
        if not any(kw in affils_text.lower() for kw in hub["affil_kw"]):
            return {"status": "affil_mismatch", "aff_snippet": affils_text[:180]}
        # Correspondence check
        corr_blocks = re.findall(r'Correspondence to\s*(?:<[^>]+>)*([^<]+)', html, re.I)
        corr_text = " ; ".join(c.strip() for c in corr_blocks[:5])
        is_corr = any(hub["pi_name"].lower().split()[-1] in corr_text.lower() and g in corr_text.lower() for g in [hub["pi_name"].lower().split()[0], "chong-chen", "chongchen"])
        n_auth = len(auths)
        if (n_auth - 1) in pi_match_idxs or is_corr:
            role = "last/corresponding"
        elif (n_auth - 2) in pi_match_idxs and n_auth >= 3:
            role = "co-senior/second-last"
        elif 0 in pi_match_idxs:
            role = "first"
        else:
            role = "middle_coauthor"
        # Source Data links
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
        m_pdf = re.search(r'meta name="citation_pdf_url" content="([^"]+)"', html)
        pdf_url = m_pdf.group(1) if m_pdf else None
        is_oa = bool(re.search(r'Open access|open-access', html[:50000], re.I))
        return {
            "status": 200,
            "doi": doi,
            "title": title,
            "journal": journal,
            "year": yr,
            "pub_date": pub_date,
            "url": url,
            "author_role": role,
            "authors_tail": "; ".join(auths[-4:]),
            "corr_text": corr_text[:160],
            "affils_snippet": affils_text[:250],
            "source_data_urls": sd_urls,
            "si_pdf_url": si_pdf_url,
            "pdf_url": pdf_url,
            "is_oa": is_oa,
        }
    except Exception as e:
        return {"status": "err", "error": str(e)[:120]}

def main():
    excl = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
    excl_dois = {norm_doi(d) for d in excl["dois"]}
    arm1 = []
    log = []
    for hub in HUBS:
        cands = search_hub_candidates(hub)
        print(f"{hub['hub_id']}: {len(cands)} raw Nature-10.1038 candidates")
        to_check = []
        for c in cands:
            d = c["doi"]
            if d == norm_doi(hub["seed_doi"]):
                log.append({"hub": hub["hub_id"], "doi": d, "status": "excluded_seed"})
                continue
            if d in excl_dois:
                log.append({"hub": hub["hub_id"], "doi": d, "status": "excluded_prior_audit"})
                continue
            to_check.append(c)

        kept = 0
        with cf.ThreadPoolExecutor(max_workers=6) as ex:
            futs = {ex.submit(verify_nature_html, c["doi"], hub): c for c in to_check}
            for fut in cf.as_completed(futs):
                c = futs[fut]
                info = fut.result()
                if info.get("status") != 200:
                    log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": info.get("status"), "detail": info.get("aff_snippet", info.get("authors_tail", ""))})
                    continue
                if not info["source_data_urls"]:
                    log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": "no_source_data", "journal": info["journal"], "year": info["year"], "role": info["author_role"]})
                    continue
                arm1.append({
                    "arm": "arm1_ring1",
                    "hub_id": hub["hub_id"],
                    "pi_name": hub["pi_name"],
                    "institution": hub["institution"],
                    "author_role": info["author_role"],
                    "doi": info["doi"],
                    "title": info["title"],
                    "journal": info["journal"],
                    "year": info["year"],
                    "pub_date": info["pub_date"],
                    "url": info["url"],
                    "source_data_urls": info["source_data_urls"],
                    "si_pdf_url": info["si_pdf_url"],
                    "pdf_url": info["pdf_url"],
                    "is_oa": info["is_oa"],
                    "authors_tail": info["authors_tail"],
                    "corr_text": info["corr_text"],
                })
                log.append({"hub": hub["hub_id"], "doi": c["doi"], "status": "KEPT", "journal": info["journal"], "year": info["year"], "role": info["author_role"], "n_sd": len(info["source_data_urls"])})
                kept += 1
        print(f"  -> {hub['hub_id']}: KEPT {kept} non-seed papers with Source Data")

    OUT_ARM1.write_text(json.dumps({"arm1_count": len(arm1), "papers": arm1}, indent=2, ensure_ascii=False), encoding="utf-8")
    OUT_LOG.write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"DONE Arm 1: {len(arm1)} total kept non-seed papers with Source Data.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""RT-29: Named PI Serial-Lab Attribution, Chinese Homonym Collision & Middle-Author Fairness Audit.
Runs on R1 (max 6 threads) using official NCBI E-utilities (PubMed XML) + OpenAlex API.
"""
import json, os, re, time, urllib.request, urllib.parse, urllib.error
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict, Counter

WORKDIR = os.path.expanduser("~/rt_work/rt29")
INPUT_PATH = os.path.join(WORKDIR, "query_input.json")
OUT_PUBMED = os.path.join(WORKDIR, "pubmed_cache.json")
OUT_OPENALEX = os.path.join(WORKDIR, "openalex_cache.json")
OUT_AUDIT = os.path.join(WORKDIR, "rt29_r1_audit_results.json")

HEADERS = {"User-Agent": "RT29-IntegrityAudit/1.0 (mailto:rt29-audit@example.org)"}

def http_get(url, timeout=25, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return None
        except Exception:
            time.sleep(1.2 * (attempt + 1))
    return None

def parse_pubmed_xml(xml_bytes):
    res = {}
    if not xml_bytes:
        return res
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return res
    for art in root.findall(".//PubmedArticle"):
        pmid_el = art.find(".//MedlineCitation/PMID")
        if pmid_el is None or not pmid_el.text:
            continue
        pmid = pmid_el.text.strip()
        doi = ""
        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "doi" and aid.text:
                doi = aid.text.strip().lower()
                break
        title_el = art.find(".//Article/ArticleTitle")
        title = "".join(title_el.itertext()).strip() if title_el is not None else ""
        journal_el = art.find(".//Article/Journal/Title")
        journal = journal_el.text.strip() if journal_el is not None and journal_el.text else ""
        pub_types = [pt.text.strip() for pt in art.findall(".//Article/PublicationTypeList/PublicationType") if pt.text]
        notices = []
        for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            rt = cc.attrib.get("RefType", "")
            if rt in ("RetractionIn", "ErratumIn", "ExpressionOfConcernIn", "UpdateIn", "RepublishedIn"):
                ref_pmid = cc.findtext("PMID") or ""
                ref_src = cc.findtext("RefSource") or ""
                notices.append({"type": rt, "pmid": ref_pmid.strip(), "source": ref_src.strip()})
        authors = []
        alist = art.findall(".//Article/AuthorList/Author")
        total = len(alist)
        for idx, au in enumerate(alist, 1):
            fore = (au.findtext("ForeName") or "").strip()
            last = (au.findtext("LastName") or "").strip()
            coll = (au.findtext("CollectiveName") or "").strip()
            if coll and not last:
                full = coll
            else:
                full = f"{fore} {last}".strip()
            orcid = ""
            for iden in au.findall("Identifier"):
                if iden.attrib.get("Source", "").upper() == "ORCID" and iden.text:
                    orcid = iden.text.strip()
            affs = [a.text.strip() for a in au.findall("AffiliationInfo/Affiliation") if a.text]
            emails = []
            for a in affs:
                emails.extend(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", a))
            authors.append({
                "pos": idx,
                "total": total,
                "name": full,
                "fore": fore,
                "last": last,
                "orcid": orcid,
                "affs": affs,
                "emails": sorted(set(emails)),
            })
        res[pmid] = {
            "pmid": pmid,
            "doi": doi,
            "title": title,
            "journal": journal,
            "pub_types": pub_types,
            "notices": notices,
            "authors": authors,
        }
    return res

def fetch_all_pubmed(pmids):
    if os.path.exists(OUT_PUBMED):
        cache = json.load(open(OUT_PUBMED, encoding="utf-8"))
    else:
        cache = {}
    todo = [p for p in pmids if p and p.isdigit() and p not in cache]
    print(f"[PubMed] cached={len(cache)}, todo={len(todo)}", flush=True)
    for i in range(0, len(todo), 40):
        batch = todo[i:i+40]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(batch)}&retmode=xml"
        data = http_get(url, timeout=40)
        parsed = parse_pubmed_xml(data)
        cache.update(parsed)
        print(f"[PubMed] batch {i//40+1}: got {len(parsed)}/{len(batch)}", flush=True)
        time.sleep(0.45)
    with open(OUT_PUBMED, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False)
    return cache

def fetch_one_openalex(doi):
    doi_enc = urllib.parse.quote(doi.strip().lower(), safe="")
    url = f"https://api.openalex.org/works/https://doi.org/{doi_enc}?mailto=rt29-audit@example.org"
    data = http_get(url, timeout=25)
    if not data:
        return doi, None
    try:
        j = json.loads(data.decode("utf-8"))
    except Exception:
        return doi, None
    auths = []
    alist = j.get("authorships") or []
    total = len(alist)
    for idx, au in enumerate(alist, 1):
        aobj = au.get("author") or {}
        insts = [ins.get("display_name", "") for ins in (au.get("institutions") or []) if ins.get("display_name")]
        countries = sorted(set(ins.get("country_code", "") for ins in (au.get("institutions") or []) if ins.get("country_code")))
        auths.append({
            "pos": idx,
            "total": total,
            "author_position": au.get("author_position", ""),
            "is_corresponding": bool(au.get("is_corresponding", False)),
            "oa_id": (aobj.get("id") or "").replace("https://openalex.org/", ""),
            "orcid": (aobj.get("orcid") or "").replace("https://orcid.org/", ""),
            "name": aobj.get("display_name") or "",
            "raw_name": au.get("raw_author_name") or "",
            "institutions": insts,
            "countries": countries,
            "raw_affs": au.get("raw_affiliation_strings") or [],
        })
    return doi, {
        "doi": doi,
        "oa_work_id": (j.get("id") or "").replace("https://openalex.org/", ""),
        "pmid": (j.get("ids") or {}).get("pmid", "").replace("https://pubmed.ncbi.nlm.nih.gov/", ""),
        "title": j.get("title") or "",
        "is_retracted": bool(j.get("is_retracted", False)),
        "publication_year": j.get("publication_year"),
        "corresponding_institution_ids": j.get("corresponding_institution_ids") or [],
        "authors": auths,
    }

def fetch_all_openalex(dois):
    if os.path.exists(OUT_OPENALEX):
        cache = json.load(open(OUT_OPENALEX, encoding="utf-8"))
    else:
        cache = {}
    todo = [d.strip().lower() for d in dois if d and d.strip().lower() not in cache]
    print(f"[OpenAlex] cached={len(cache)}, todo={len(todo)}", flush=True)
    if todo:
        done = 0
        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = {ex.submit(fetch_one_openalex, d): d for d in todo}
            for fut in as_completed(futs):
                d, val = fut.result()
                if val is not None:
                    cache[d] = val
                done += 1
                if done % 30 == 0 or done == len(todo):
                    print(f"[OpenAlex] {done}/{len(todo)} (hits={len(cache)})", flush=True)
    with open(OUT_OPENALEX, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False)
    return cache

def norm_name(s):
    s = (s or "").lower()
    s = re.sub(r"[^a-z\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def name_tokens(s):
    # Remove hyphens and split
    s = s.replace("-", " ")
    return norm_name(s).split()

def match_author(target_name, authors):
    """Find best matching author entry for target_name (handling hyphenation & reversed order)."""
    t_clean = norm_name(target_name.replace("-", ""))
    t_toks = name_tokens(target_name)
    if len(t_toks) < 2:
        return None
    t_first, t_last = t_toks[0], t_toks[-1]
    t_first_joined = "".join(t_toks[:-1])
    candidates = []
    for a in authors:
        an = a.get("name") or ""
        a_clean = norm_name(an.replace("-", ""))
        a_toks = name_tokens(an)
        if not a_toks:
            continue
        if a_clean == t_clean:
            return a
        a_first, a_last = a_toks[0], a_toks[-1]
        a_first_joined = "".join(a_toks[:-1])
        # Exact match on joined given name + surname
        if a_last == t_last and (a_first_joined == t_first_joined or (len(t_first_joined) >= 3 and a_first_joined.startswith(t_first_joined))):
            candidates.append((2, a))
        # Exact match on surname + first initial + middle initial if hyphenated
        elif len(t_toks) >= 3 and a_last == t_last and a_first == t_first:
            candidates.append((1, a))
    if candidates:
        candidates.sort(key=lambda x: -x[0])
        return candidates[0][1]
    return None

def inst_fingerprint(raw_affs, insts=None):
    txt = " | ".join((insts or []) + (raw_affs or [])).lower()
    # Extract canonical institution hints
    keys = [
        ("tsinghua", "Tsinghua"), ("peking university", "PKU"), ("pku", "PKU"),
        ("zhejiang university", "ZJU"), ("fudan", "Fudan"), ("shanghai jiao tong", "SJTU"),
        ("ustc", "USTC"), ("science and technology of china", "USTC"),
        ("wuhan university", "WHU"), ("renmin hospital of wuhan", "WHU-Renmin"),
        ("zhongnan hospital", "WHU-Zhongnan"), ("huazhong university", "HUST"),
        ("tongji", "HUST-Tongji"), ("union hospital", "HUST-Union"),
        ("sun yat-sen", "SYSU"), ("xiamen university", "XMU"),
        ("nanjing university", "NJU"), ("drum tower", "NJU-DrumTower"),
        ("nanjing medical", "NMU"), ("shandong university", "SDU"), ("qilu", "SDU-Qilu"),
        ("reproductive", "SDU-Repro"), ("xi'an jiaotong", "XJTU"), ("xian jiaotong", "XJTU"),
        ("southern medical", "SMU"), ("nanfang", "SMU-Nanfang"),
        ("zhengzhou university", "ZZU"), ("central south", "CSU"), ("xiangya", "CSU-Xiangya"),
        ("sichuan university", "SCU"), ("west china", "SCU-WCH"),
        ("tianjin medical", "TMU"), ("genetics and developmental", "CAS-IGDB"),
        ("biophysics", "CAS-IBP"), ("zoology", "CAS-IOZ"),
        ("biochemistry and cell biology", "CAS-CEMCS"), ("molecular cell science", "CAS-CEMCS"),
        ("dalian institute of chemical physics", "CAS-DICP"),
        ("guangzhou women and children", "GWCMC"), ("guangzhou medical", "GZMU"),
        ("fujian agriculture", "FAFU"), ("china agricultural", "CAU"),
        ("nankai", "Nankai"), ("harbin medical", "HMU"), ("china medical university", "CMU"),
        ("capital medical", "CCMU"), ("peking union", "PUMCH"),
        ("fourth military", "FMMU"), ("air force medical", "AFMU"),
        ("army medical", "AMU"), ("naval medical", "SMMU"),
        ("sustech", "SUSTech"), ("southern university of science", "SUSTech"),
        ("westlake", "Westlake"), ("shenzhen", "Shenzhen"),
        ("jinan university", "JNU"), ("soochow", "Soochow"), ("suzhou", "Suzhou"),
        ("wenzhou medical", "WMU"), ("jilin university", "JLU"),
        ("nantong", "Nantong"), ("anhui medical", "AHMU"),
        ("shandong first medical", "SDFMU"), ("chongqing medical", "CQMU"),
        ("dalian medical", "DMU"), ("nanchang university", "NCU"),
        ("guizhou", "GZU"), ("yunnan", "YNU"), ("lanzhou", "LZU"),
        ("beijing normal", "BNU"), ("east china normal", "ECNU"),
        ("beijing university of chinese medicine", "BUCM"),
        ("chinese academy of medical sciences", "CAMS"),
        ("chinese academy of agricultural", "CAAS"),
        ("national institute of biological sciences", "NIBS"),
        ("beijing institute of genomics", "CAS-BIG"),
        ("shenzhen bay", "SZBL"), ("guangzhou laboratory", "GZLab"),
        ("second affiliated hospital of zhejiang", "ZJU-2AH"),
        ("first affiliated hospital of zhejiang", "ZJU-1AH"),
        ("children's hospital", "ChildHosp"), ("cancer center", "CancerCtr"),
        ("cancer hospital", "CancerHosp"), ("shenzhen institute of advanced", "SIAT"),
    ]
    found = []
    for kw, label in keys:
        if kw in txt and label not in found:
            found.append(label)
    if not found and txt:
        # fallback to first 60 chars
        return [txt[:60].strip()]
    return found[:3]

def analyze_paper_pi(pi_name, paper_meta, pm_cache, oa_cache):
    pmid = str(paper_meta.get("pmid") or "").strip()
    doi = str(paper_meta.get("doi") or "").strip().lower()
    pm = pm_cache.get(pmid)
    oa = oa_cache.get(doi)
    # Match in OpenAlex first, then PubMed
    oa_au = match_author(pi_name, oa["authors"]) if oa else None
    pm_au = match_author(pi_name, pm["authors"]) if pm else None
    # Also find all emails in PubMed affs for cross-checking corresponding
    total_authors = (oa["authors"][0]["total"] if oa and oa["authors"] else (pm["authors"][0]["total"] if pm and pm["authors"] else 0))
    pos = None
    is_corr = False
    author_pos_label = "NOT_FOUND"
    oa_id = ""
    orcid = ""
    insts = []
    raw_affs = []
    emails = []
    countries = []
    if oa_au:
        pos = oa_au["pos"]
        total_authors = oa_au["total"]
        is_corr = oa_au["is_corresponding"]
        author_pos_label = oa_au["author_position"]
        oa_id = oa_au["oa_id"]
        orcid = oa_au["orcid"]
        insts = oa_au["institutions"]
        raw_affs = oa_au["raw_affs"]
        countries = oa_au["countries"]
    if pm_au:
        if pos is None:
            pos = pm_au["pos"]
            total_authors = pm_au["total"]
            if pos == 1:
                author_pos_label = "first"
            elif pos == total_authors:
                author_pos_label = "last"
            else:
                author_pos_label = "middle"
        if not orcid and pm_au["orcid"]:
            orcid = pm_au["orcid"]
        if not raw_affs and pm_au["affs"]:
            raw_affs = pm_au["affs"]
        emails = pm_au["emails"]
        if emails:
            is_corr = True
    # Check if corresponding by position heuristic (last or last-1 or last-2 with email)
    is_middle = (pos is not None and author_pos_label == "middle" and not is_corr and (total_authors - pos >= 2))
    is_co_senior = (pos is not None and total_authors > 0 and (total_authors - pos <= 1 or author_pos_label == "last"))
    # Retraction / notice status
    retracted = False
    notices = []
    if oa and oa.get("is_retracted"):
        retracted = True
    if pm:
        if any("retracted" in pt.lower() for pt in pm.get("pub_types", [])):
            retracted = True
        notices = pm.get("notices", [])
        if any(n["type"] == "RetractionIn" for n in notices):
            retracted = True
    # Check countries of LAST / corresponding authors
    last_countries = []
    if oa and oa["authors"]:
        for au in oa["authors"]:
            if au["is_corresponding"] or au["author_position"] == "last":
                last_countries.extend(au.get("countries") or [])
        last_countries = sorted(set(last_countries))
    # Main China check
    cn_only = bool(last_countries) and last_countries == ["CN"]
    non_cn_corr = bool(last_countries) and "CN" not in last_countries
    return {
        "doi": doi,
        "pmid": pmid,
        "found_in_oa": oa is not None,
        "found_in_pm": pm is not None,
        "author_matched": (oa_au is not None or pm_au is not None),
        "pos": pos,
        "total_authors": total_authors,
        "author_position": author_pos_label,
        "is_corresponding": is_corr,
        "is_co_senior": is_co_senior,
        "is_middle_non_corr": is_middle,
        "oa_id": oa_id,
        "orcid": orcid,
        "institutions": insts,
        "inst_fp": inst_fingerprint(raw_affs, insts),
        "raw_aff_sample": (raw_affs[0][:180] if raw_affs else ""),
        "emails": emails,
        "author_countries": countries,
        "last_or_corr_countries": last_countries,
        "non_cn_corr": non_cn_corr,
        "retracted": retracted,
        "notices": notices,
        "title": (oa["title"] if oa and oa.get("title") else (pm["title"] if pm else paper_meta.get("title", ""))),
        "journal": (pm["journal"] if pm and pm.get("journal") else paper_meta.get("journal", "")),
        "year": (oa["publication_year"] if oa and oa.get("publication_year") else paper_meta.get("year", "")),
    }

def main():
    inp = json.load(open(INPUT_PATH, encoding="utf-8"))
    pm_cache = fetch_all_pubmed(inp["all_pmids"])
    oa_cache = fetch_all_openalex(inp["all_dois"])

    # 1. Audit top100_p0_serial_labs.csv
    top100_results = []
    for row in inp["top100"]:
        raw_pi = (row.get("authors_or_pi") or "").strip()
        # Extract candidate English names
        clean_pi = re.sub(r"Hub\s+C\d+-[A-Za-z0-9]+:\s*", "", raw_pi)
        clean_pi = re.sub(r"\([^)]*\)", "", clean_pi).strip()
        cand_names = [n.strip(" .") for n in re.split(r"[;/]", clean_pi) if n.strip() and "..." not in n]
        if not cand_names:
            top100_results.append({"rank": row["rank"], "doi": row["doi"], "pmid": row["pmid"], "raw_pi": raw_pi, "status": "NO_PI_NAME"})
            continue
        per_cand = []
        for cn in cand_names[:4]:
            info = analyze_paper_pi(cn, row, pm_cache, oa_cache)
            info["queried_name"] = cn
            per_cand.append(info)
        top100_results.append({
            "rank": row["rank"],
            "doi": row["doi"],
            "pmid": row["pmid"],
            "year": row["pub_year"],
            "journal": row["journal"],
            "cluster_count": row["cluster_count"],
            "clusters": row["clusters"],
            "raw_pi": raw_pi,
            "title": row["title"],
            "matches": per_cand,
        })

    # 2. Audit master L1 multi-hit PIs
    master_pi_audit = {}
    for pi_name, papers in sorted(inp["master_pi_papers"].items(), key=lambda x: -len(x[1])):
        entries = []
        oa_ids = set()
        orcids = set()
        inst_fps = []
        emails_all = set()
        middle_count = 0
        not_found_count = 0
        retracted_count = 0
        corr_notice_count = 0
        non_cn_count = 0
        for p in papers:
            info = analyze_paper_pi(pi_name, p, pm_cache, oa_cache)
            info["modality"] = p["modality"]
            info["clusters"] = p["clusters"]
            info["master_notice"] = p["notice"]
            info["master_verdict"] = p["verdict"]
            info["master_pi_raw"] = p["pi_raw"]
            entries.append(info)
            if info["oa_id"]:
                oa_ids.add(info["oa_id"])
            if info["orcid"]:
                orcids.add(info["orcid"])
            if info["inst_fp"]:
                inst_fps.append(tuple(info["inst_fp"]))
            for e in info["emails"]:
                emails_all.add(e.lower())
            if info["is_middle_non_corr"]:
                middle_count += 1
            if not info["author_matched"]:
                not_found_count += 1
            if info["retracted"]:
                retracted_count += 1
            if any(n["type"] in ("ErratumIn", "ExpressionOfConcernIn") for n in info["notices"]):
                corr_notice_count += 1
            if info["non_cn_corr"]:
                non_cn_count += 1
        # Detect homonym risk: multiple distinct ORCIDs OR multiple non-overlapping inst_fps OR >1 OA author IDs
        uniq_inst_sets = set()
        for fp in inst_fps:
            uniq_inst_sets.add(fp[0] if fp else "")
        homonym_flag = (len(orcids) >= 2) or (len(oa_ids) >= 2 and len(uniq_inst_sets) >= 2) or (len(uniq_inst_sets) >= 2 and len(emails_all) >= 2)
        master_pi_audit[pi_name] = {
            "paper_count": len(papers),
            "distinct_oa_ids": sorted(oa_ids),
            "distinct_orcids": sorted(orcids),
            "distinct_primary_insts": sorted(uniq_inst_sets),
            "emails": sorted(emails_all),
            "middle_non_corr_count": middle_count,
            "not_found_count": not_found_count,
            "retracted_count": retracted_count,
            "erratum_eoc_count": corr_notice_count,
            "non_cn_corr_count": non_cn_count,
            "homonym_collision_suspected": homonym_flag,
            "papers": entries,
        }

    out = {
        "pubmed_fetched": len(pm_cache),
        "openalex_fetched": len(oa_cache),
        "top100_audit": top100_results,
        "master_pi_audit": master_pi_audit,
    }
    with open(OUT_AUDIT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"[DONE] Wrote {OUT_AUDIT} (size={os.path.getsize(OUT_AUDIT)} bytes)", flush=True)

if __name__ == "__main__":
    main()

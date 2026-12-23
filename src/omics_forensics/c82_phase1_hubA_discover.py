#!/usr/bin/env python3
"""
Cluster C82 Phase 1A (R2): Discover & strictly disambiguate Hub C82-A portfolios:
  1. Hub_A1_LingqiangZhang (张令强, Beijing Institute of Lifeomics, 2016-2026, excl C27 39039255 & C1-C81)
  2. Hub_A2_Lifeomics_Ring3_Baseline (15-25 independent Beijing Institute of Lifeomics / NCPSB PIs, 2022-2026 open-SD flagship journals, excl Lingqiang Zhang, Haitao Wu & C1-C81)
  3. Hub_A3_YongfengJin (金勇丰, College of Life Sciences, Zhejiang Univ, 2016-2026, excl C27 37410725 & C1-C81)
  4. Institutional Macro Telemetry (2018-2026 PubMed retractions/errata + Retraction Watch SQLite for Lifeomics, Lingqiang Zhang, Yongfeng Jin)
"""
import json, os, re, sqlite3, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

BASE = "/home/auditor/10T3/paper_audit/cluster_C82_lifeomics_zju_omics_w2"
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
REG = json.load(open(f"{BASE}/c82_exclusion_registry.json"))
EXCL_PMIDS = set(REG["excluded_pmids"])
EXCL_DOIS = set(REG["excluded_dois"])

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "PaperAuditC82/1.0 (mailto:audit@research.local)"}


def http_get(url, retries=7, timeout=30):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < retries - 1:
                time.sleep(2.5 * (i + 1))
                continue
            raise
        except Exception:
            if i == retries - 1:
                raise
            time.sleep(2.0 * (i + 1))


def esearch(term, retmax=500):
    q = urllib.parse.urlencode({
        "db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"
    })
    data = json.loads(http_get(f"{EUTILS}/esearch.fcgi?{q}"))
    time.sleep(0.4)
    res = data.get("esearchresult", {})
    return int(res.get("count", 0)), res.get("idlist", [])


def efetch_pubmed(pmids):
    articles = []
    for i in range(0, len(pmids), 100):
        batch = pmids[i:i+100]
        url = f"{EUTILS}/efetch.fcgi?db=pubmed&id={','.join(batch)}&retmode=xml"
        xml_txt = http_get(url, timeout=40)
        time.sleep(0.45)
        root = ET.fromstring(xml_txt)
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/Title") or "").strip()
            iso = (art.findtext(".//Journal/ISOAbbreviation") or "").strip()
            yr = art.findtext(".//JournalIssue/PubDate/Year")
            if not yr:
                md = art.findtext(".//JournalIssue/PubDate/MedlineDate") or ""
                m = re.search(r"(19|20)\d{2}", md)
                yr = m.group(0) if m else ""
            pub_year = int(yr) if yr and yr.isdigit() else 0
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi" and aid.text:
                    doi = aid.text.strip().lower()
                elif t == "pmc" and aid.text:
                    pmcid = aid.text.strip().upper()
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            is_ret = any("Retracted Publication" in pt or "Retraction of Publication" in pt for pt in pub_types)
            is_err = any("Published Erratum" in pt for pt in pub_types)
            # CommentsCorrections for erratum/retraction links
            has_err_link = False
            has_ret_link = False
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if rt == "ErratumIn":
                    has_err_link = True
                if rt == "RetractionIn":
                    has_ret_link = True
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                affs = [a.text.strip() for a in au.findall("AffiliationInfo/Affiliation") if a.text]
                aff_str = " | ".join(affs)
                emails = re.findall(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", aff_str)
                authors.append({
                    "name": f"{fn} {ln}".strip(),
                    "last": ln,
                    "fore": fn,
                    "aff": aff_str,
                    "emails": [e.lower() for e in emails],
                })
            abstract = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
            articles.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "pub_year": pub_year,
                "journal": journal,
                "iso": iso,
                "title": title,
                "pub_types": pub_types,
                "is_retracted_pubmed": is_ret or has_ret_link,
                "is_erratum_pubmed": is_err or has_err_link,
                "authors": authors,
                "abstract": abstract[:1500],
            })
    return articles


LIFEOMICS_PURE_KW = [
    "beijing institute of lifeomics",
    "beijing proteome research center",
    "national center for protein sciences (beijing)",
    "national center for protein sciences, beijing",
    "national center for protein sciences beijing",
    "national center for protein sciences-beijing",
    "ncpsb",
]
LIFEOMICS_BROAD_KW = LIFEOMICS_PURE_KW + [
    "state key laboratory of proteomics",
    "state key laboratory of medical proteomics",
    "beijing institute of radiation medicine",
]
OTHER_INST_REJECT = [
    "dalian institute of chemical physics",
    "westlake university",
    "southern university of science and technology",
    "sustech",
    "fudan university",
    "shanghai institute",
    "zhangjiang",
]

def is_lifeomics_aff(aff_str, pure=False):
    s = (aff_str or "").lower()
    if pure:
        # Reject if primarily affiliated with Fudan/Westlake/SUSTech/DICP/Shanghai
        if any(bad in s for bad in OTHER_INST_REJECT):
            return False
        if any(k in s for k in LIFEOMICS_PURE_KW):
            return True
        if ("state key laboratory of proteomics" in s or "state key laboratory of medical proteomics" in s) and "beijing" in s:
            return True
        return False
    return any(k in s for k in LIFEOMICS_BROAD_KW)

def is_excluded(art):
    if art["pmid"] in EXCL_PMIDS:
        return True
    if art["doi"] and art["doi"].lower() in EXCL_DOIS:
        return True
    return False

def filter_research_article(art):
    pts = set(art["pub_types"])
    bad = {"Review", "Editorial", "Comment", "Letter", "News", "Published Erratum", "Retraction of Publication", "Preprint", "Biography"}
    if pts & bad:
        return False
    return True


def query_rw_sqlite():
    if not os.path.exists(RW_DB):
        return {"error": "RW_DB not found"}
    conn = sqlite3.connect(RW_DB)
    cur = conn.cursor()
    tname = "retractions"
    cols = [r[1] for r in cur.execute(f"PRAGMA table_info({tname})").fetchall()]
    out = {"table": tname, "cols": cols, "queries": {}}
    queries = {
        "lifeomics_inst": (
            "institution LIKE '%Lifeomics%' OR institution LIKE '%Proteome Research Center%' "
            "OR institution LIKE '%National Center for Protein Sciences%Beijing%' "
            "OR institution LIKE '%State Key Laboratory of Proteomics%' "
            "OR institution LIKE '%State Key Laboratory of Medical Proteomics%' "
            "OR institution LIKE '%Beijing Institute of Radiation Medicine%'",
            (),
        ),
        "lingqiang_zhang": (
            "author LIKE '%Lingqiang Zhang%' OR author LIKE '%Zhang, Lingqiang%' OR author LIKE '%Ling-Qiang Zhang%'",
            (),
        ),
        "yongfeng_jin": (
            "author LIKE '%Yongfeng Jin%' OR author LIKE '%Jin, Yongfeng%' OR author LIKE '%Yong-Feng Jin%'",
            (),
        ),
    }
    for qname, (where, params) in queries.items():
        rows = cur.execute(f"SELECT * FROM {tname} WHERE {where} LIMIT 50", params).fetchall()
        out["queries"][qname] = [dict(zip(cols, r)) for r in rows]
    conn.close()
    return out


def main():
    t0 = time.time()
    print("=== 1. Discovering Hub_A1: Lingqiang Zhang (Beijing Institute of Lifeomics, 2016-2026) ===")
    lq_term = '(("Zhang Lingqiang"[Author] OR "Zhang LQ"[Author]) AND ("Lifeomics"[Affiliation] OR "Proteomics"[Affiliation] OR "Radiation Medicine"[Affiliation] OR "Protein Sciences"[Affiliation] OR "zhanglq@nic.bmi.ac.cn"[Affiliation] OR "zhanglq@bmi.ac.cn"[Affiliation] OR "zhanglq@ncpsb"[Affiliation])) AND 2016:2026[DP]'
    lq_cnt, lq_ids = esearch(lq_term, retmax=400)
    print(f"  Lingqiang Zhang candidate PMIDs: count={lq_cnt}, fetched={len(lq_ids)}")
    lq_arts = efetch_pubmed(lq_ids)
    lq_ring1, lq_excl, lq_nonring1 = [], [], []
    lq_pub_ret, lq_pub_err = 0, 0
    for a in lq_arts:
        if not filter_research_article(a):
            continue
        aus = a["authors"]
        if not aus:
            continue
        # Check if Lingqiang Zhang is in last 3 authors or has zhanglq@ email
        matched = False
        role = ""
        n_au = len(aus)
        for idx, au in enumerate(aus):
            nm = au["name"].lower()
            is_lq = ("lingqiang" in nm and "zhang" in nm) or any("zhanglq@" in e for e in au["emails"])
            if is_lq and (idx >= max(0, n_au - 3) or any("zhanglq@" in e for e in au["emails"])):
                if is_lifeomics_aff(au["aff"]) or any("zhanglq@" in e for e in au["emails"]) or "beijing" in au["aff"].lower():
                    matched = True
                    role = f"pos {idx+1}/{n_au}" + (f" ({','.join(au['emails'])})" if au["emails"] else "")
                    break
        if not matched:
            lq_nonring1.append(a["pmid"])
            continue
        if a["is_retracted_pubmed"]:
            lq_pub_ret += 1
        if a["is_erratum_pubmed"]:
            lq_pub_err += 1
        if is_excluded(a):
            lq_excl.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["pub_year"], "journal": a["journal"]})
            continue
        a["hub"] = "Hub_A1_LingqiangZhang"
        a["pi_name"] = "Lingqiang Zhang (张令强)"
        a["pi_role"] = role
        lq_ring1.append(a)
    print(f"  Lingqiang Zhang Ring-1: new={len(lq_ring1)}, excluded_overlap={len(lq_excl)}, non_ring1={len(lq_nonring1)}, ret={lq_pub_ret}, err={lq_pub_err}")

    print("\n=== 2. Discovering Hub_A3: Yongfeng Jin (College of Life Sciences, ZJU, 2016-2026) ===")
    yj_term = '(("Jin Yongfeng"[Author] OR "Jin YF"[Author] OR "jinyf@zju.edu.cn"[Affiliation]) AND ("Zhejiang University"[Affiliation] OR "jinyf@zju.edu.cn"[Affiliation] OR "Dscam"[Title/Abstract] OR "splicing"[Title/Abstract])) AND 2016:2026[DP]'
    yj_cnt, yj_ids = esearch(yj_term, retmax=300)
    print(f"  Yongfeng Jin candidate PMIDs: count={yj_cnt}, fetched={len(yj_ids)}")
    yj_arts = efetch_pubmed(yj_ids)
    yj_ring1, yj_excl, yj_nonring1 = [], [], []
    yj_pub_ret, yj_pub_err = 0, 0
    for a in yj_arts:
        if not filter_research_article(a):
            continue
        aus = a["authors"]
        if not aus:
            continue
        matched = False
        role = ""
        n_au = len(aus)
        for idx, au in enumerate(aus):
            nm = au["name"].lower()
            aff_l = au["aff"].lower()
            is_yj = ("yongfeng" in nm and "jin" in nm) or any("jinyf@zju" in e for e in au["emails"])
            if is_yj and (idx >= max(0, n_au - 3) or any("jinyf@zju" in e for e in au["emails"])):
                if "zhejiang university" in aff_l or any("jinyf@zju" in e for e in au["emails"]):
                    matched = True
                    role = f"pos {idx+1}/{n_au}" + (f" ({','.join(au['emails'])})" if au["emails"] else "")
                    break
        if not matched:
            yj_nonring1.append(a["pmid"])
            continue
        if a["is_retracted_pubmed"]:
            yj_pub_ret += 1
        if a["is_erratum_pubmed"]:
            yj_pub_err += 1
        if is_excluded(a):
            yj_excl.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["pub_year"], "journal": a["journal"]})
            continue
        a["hub"] = "Hub_A3_YongfengJin"
        a["pi_name"] = "Yongfeng Jin (金勇丰)"
        a["pi_role"] = role
        yj_ring1.append(a)
    print(f"  Yongfeng Jin Ring-1: new={len(yj_ring1)}, excluded_overlap={len(yj_excl)}, non_ring1={len(yj_nonring1)}, ret={yj_pub_ret}, err={yj_pub_err}")

    print("\n=== 3. Discovering Hub_A2: Beijing Institute of Lifeomics Independent Ring-3 Baseline (2022-2026) ===")
    flagship_j = (
        '("Nature"[Journal] OR "Nature communications"[Journal] OR "Nature medicine"[Journal] '
        'OR "Nature cell biology"[Journal] OR "Nature metabolism"[Journal] OR "Nature immunology"[Journal] '
        'OR "Nature chemical biology"[Journal] OR "Nature microbiology"[Journal] OR "Nature genetics"[Journal] '
        'OR "Nature structural & molecular biology"[Journal] OR "Nature cancer"[Journal] OR "Nature aging"[Journal] '
        'OR "Nature methods"[Journal] OR "Molecular cell"[Journal] OR "The EMBO journal"[Journal] '
        'OR "EMBO reports"[Journal] OR "Cell research"[Journal] OR "Cell discovery"[Journal] '
        'OR "Signal transduction and targeted therapy"[Journal] OR "Science advances"[Journal] '
        'OR "Advanced science (Weinheim, Baden-Wurttemberg, Germany)"[Journal] OR "PLoS biology"[Journal] '
        'OR "Proceedings of the National Academy of Sciences of the United States of America"[Journal] '
        'OR "Nucleic acids research"[Journal] OR "Cell reports"[Journal] OR "eLife"[Journal])'
    )
    inst_q = '("Beijing Institute of Lifeomics"[Affiliation] OR "Beijing Proteome Research Center"[Affiliation] OR "National Center for Protein Sciences (Beijing)"[Affiliation] OR "National Center for Protein Sciences, Beijing"[Affiliation] OR ("State Key Laboratory of Proteomics"[Affiliation] AND "Beijing"[Affiliation]) OR ("State Key Laboratory of Medical Proteomics"[Affiliation] AND "Beijing"[Affiliation]))'
    r3_term = f"{inst_q} AND {flagship_j} AND 2022:2026[DP]"
    r3_cnt, r3_ids = esearch(r3_term, retmax=500)
    print(f"  Lifeomics 2022-2026 flagship candidate PMIDs: count={r3_cnt}, fetched={len(r3_ids)}")
    r3_arts = efetch_pubmed(r3_ids)

    # Strict PURE Beijing Institute of Lifeomics senior-author filter, excluding Lingqiang Zhang, Haitao Wu, and C1-C81 overlaps
    EXCL_PIS = {"lingqiang zhang", "haitao wu", "hai-tao wu", "ling-qiang zhang", "chun-ping cui", "chunping cui"}
    r3_by_pi = defaultdict(list)
    r3_excl_overlap = 0
    r3_excl_non_senior_inst = 0
    for a in r3_arts:
        if not filter_research_article(a):
            continue
        if is_excluded(a):
            r3_excl_overlap += 1
            continue
        aus = a["authors"]
        if not aus:
            continue
        # Require LAST author to be PURELY affiliated with Beijing Institute of Lifeomics / BPRC / NCPSB (Beijing)
        last_au = aus[-1]
        if not is_lifeomics_aff(last_au["aff"], pure=True):
            r3_excl_non_senior_inst += 1
            continue
        last3_names = {x["name"].lower() for x in aus[-3:]}
        if last3_names & EXCL_PIS:
            continue
        pi_key = last_au["name"]
        a["hub"] = "Hub_A2_Lifeomics_Ring3_Baseline"
        a["pi_name"] = pi_key
        a["pi_role"] = f"Last Author ({len(aus)}/{len(aus)})" + (f" ({','.join(last_au['emails'])})" if last_au["emails"] else "")
        r3_by_pi[pi_key].append(a)

    # Sort PIs by # papers desc, pick up to 25 distinct PIs (max 4 papers per PI, prioritizing 10.1038 / EMBO / Nat Commun / PLOS Biol / PNAS / Adv Sci)
    def j_priority(a):
        d = a["doi"]
        if d.startswith("10.1038/"): return 0
        if "embo" in a["journal"].lower() or "plos biology" in a["journal"].lower(): return 1
        if "molecular cell" in a["journal"].lower() or "science advances" in a["journal"].lower() or "pnas" in a["doi"]: return 2
        return 3

    selected_r3 = []
    selected_r3_pis = {}
    for pi_key, plist in sorted(r3_by_pi.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        plist_sorted = sorted(plist, key=lambda x: (j_priority(x), -x["pub_year"]))
        take = plist_sorted[:4]
        selected_r3.extend(take)
        selected_r3_pis[pi_key] = len(take)
        if len(selected_r3_pis) >= 25:
            break

    print(f"  Lifeomics Ring-3 Baseline: total distinct Lifeomics senior PIs={len(r3_by_pi)}, selected PIs={len(selected_r3_pis)}, selected papers={len(selected_r3)} (excl_overlap={r3_excl_overlap}, excl_non_last_inst={r3_excl_non_senior_inst})")
    for k, v in list(selected_r3_pis.items())[:25]:
        print(f"    PI: {k:24s} -> {v} papers")

    print("\n=== 4. Beijing Institute of Lifeomics 2018-2026 Macro PubMed Telemetry & RW SQLite ===")
    tot_18_26, _ = esearch(f"{inst_q} AND 2018:2026[DP]", retmax=1)
    ret_18_26, ret_ids = esearch(f'{inst_q} AND 2018:2026[DP] AND ("Retracted Publication"[PT] OR "Retraction of Publication"[PT])', retmax=100)
    err_18_26, err_ids = esearch(f'{inst_q} AND 2018:2026[DP] AND "Published Erratum"[PT]', retmax=100)
    ret_details = efetch_pubmed(ret_ids) if ret_ids else []
    print(f"  Lifeomics 2018-2026 PubMed: total={tot_18_26}, retractions={ret_18_26}, errata={err_18_26}")
    for rd in ret_details:
        print(f"    RETRACTED: PMID={rd['pmid']} ({rd['pub_year']}) {rd['journal']} | {rd['title'][:90]}")

    rw_res = query_rw_sqlite()
    for qk, qv in rw_res.get("queries", {}).items():
        print(f"  RW SQLite [{qk}]: {len(qv)} rows")
        for row in qv[:6]:
            print(f"    RW: ID={row.get('record_id')} | {row.get('journal')} | {row.get('original_date_iso')} -> {row.get('retraction_date_iso')} | {str(row.get('author',''))[:70]} | {str(row.get('reason',''))[:90]}")

    # Zero-overlap assertion!
    all_hubA = lq_ring1 + selected_r3 + yj_ring1
    # Deduplicate across hubs if any co-authorship between Lingqiang Zhang & Yongfeng Jin (should be 0)
    seen = set()
    dedup_hubA = []
    for a in all_hubA:
        if a["pmid"] not in seen:
            seen.add(a["pmid"])
            dedup_hubA.append(a)
    ov_p = sum(1 for a in dedup_hubA if a["pmid"] in EXCL_PMIDS)
    ov_d = sum(1 for a in dedup_hubA if a["doi"] and a["doi"].lower() in EXCL_DOIS)
    assert ov_p == 0 and ov_d == 0, f"Overlap violation: p={ov_p}, d={ov_d}"

    out = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 2),
        "zero_overlap_check": {"pmid_overlap": ov_p, "doi_overlap": ov_d},
        "hub_counts": {
            "Hub_A1_LingqiangZhang": len(lq_ring1),
            "Hub_A2_Lifeomics_Ring3_Baseline": len(selected_r3),
            "Hub_A2_Lifeomics_distinct_PIs": len(selected_r3_pis),
            "Hub_A2_Lifeomics_total_distinct_PIs_found": len(r3_by_pi),
            "Hub_A3_YongfengJin": len(yj_ring1),
            "total_hubA_papers": len(dedup_hubA),
        },
        "excluded_overlaps": {
            "LingqiangZhang": lq_excl,
            "YongfengJin": yj_excl,
            "Lifeomics_Ring3_overlap_count": r3_excl_overlap,
        },
        "lifeomics_macro_telemetry_2018_2026": {
            "pubmed_total_2018_2026": tot_18_26,
            "pubmed_retractions_2018_2026": ret_18_26,
            "pubmed_errata_2018_2026": err_18_26,
            "pubmed_retraction_details": [
                {"pmid": x["pmid"], "doi": x["doi"], "year": x["pub_year"], "journal": x["journal"], "title": x["title"], "last_author": x["authors"][-1]["name"] if x["authors"] else ""}
                for x in ret_details
            ],
            "lingqiang_zhang_pubmed_retractions": lq_pub_ret,
            "lingqiang_zhang_pubmed_errata": lq_pub_err,
            "yongfeng_jin_pubmed_retractions": yj_pub_ret,
            "yongfeng_jin_pubmed_errata": yj_pub_err,
        },
        "retraction_watch_sqlite": rw_res,
        "selected_r3_pis": selected_r3_pis,
        "papers": dedup_hubA,
    }
    with open(f"{BASE}/c82_phase1_hubA_portfolio.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\nSAVED c82_phase1_hubA_portfolio.json: {len(dedup_hubA)} total Hub A papers (0 overlap) in {out['elapsed_sec']}s")


if __name__ == "__main__":
    main()

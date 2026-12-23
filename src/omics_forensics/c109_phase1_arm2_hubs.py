#!/usr/bin/env python3
"""
Cluster C109 Phase 1B (R2): Arm 2 — Six-Hub Ring-1 Escalations (Strict Zero Overlap with C1-C108!).
  1. Hub_R1_Lifeomics_HeJiang: Fuchu He (贺福初) & Ying Jiang (姜颖) (Beijing Institute of Lifeomics / NCPSB)
  2. Hub_R1_Lifeomics_YinYang: Rong-Hua Yin (尹荣华) & Xiao-Ming Yang (杨晓明) (Beijing Institute of Lifeomics / BPRC)
  3. Hub_R1_ZJU_HaifengWang:   Hai-Feng Wang (王海峰) (College of Animal Science, Zhejiang Univ)
  4. Hub_R1_NMU_WeifenXie:     Weifen Xie (谢渭芬) & Xin Zhang (张新) (Changzheng Hosp / Naval Medical Univ)
  5. Hub_R1_Fudan_PingyuLiu:   Pingyu Liu (刘平羽) (Shanghai Pudong Hosp / IMIB, Fudan Univ)
  6. Hub_R1_Henan_ZhixiangXu:  Zhi-Xiang Xu (徐志祥) (School of Life Sciences, Henan Univ / Jilin Univ)
Also queries Retraction Watch SQLite for all 6 hubs!
"""
import json, os, re, sqlite3, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

BASE = "/home/auditor/10T3/paper_audit/cluster_C109_metabolights_w3_rct_lifeomics_r1"
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
REG = json.load(open(f"{BASE}/c109_exclusion_registry.json"))
EXCL_PMIDS = set(REG["excluded_pmids"])
EXCL_DOIS = set(REG["excluded_dois"])

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "PaperAuditC109Arm2/1.0 (mailto:audit@research.local)"}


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


def esearch(term, retmax=300):
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"})
    data = json.loads(http_get(f"{EUTILS}/esearch.fcgi?{q}"))
    time.sleep(0.45)
    res = data.get("esearchresult", {})
    return int(res.get("count", 0)), res.get("idlist", [])


def efetch_pubmed(pmids):
    articles = []
    for i in range(0, len(pmids), 100):
        batch = pmids[i:i+100]
        url = f"{EUTILS}/efetch.fcgi?db=pubmed&id={','.join(batch)}&retmode=xml"
        xml_txt = http_get(url, timeout=45)
        time.sleep(0.45)
        root = ET.fromstring(xml_txt)
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/Title") or "").strip()
            yr = art.findtext(".//JournalIssue/PubDate/Year")
            if not yr:
                md = art.findtext(".//JournalIssue/PubDate/MedlineDate") or ""
                m = re.search(r"(19|20)\d{2}", md)
                yr = m.group(0) if m else ""
            pub_year = int(yr) if yr and yr.isdigit() else 0
            doi, pmcid = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi" and aid.text: doi = aid.text.strip().lower()
                elif t == "pmc" and aid.text: pmcid = aid.text.strip().upper()
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            is_ret = any("Retracted Publication" in pt or "Retraction of Publication" in pt for pt in pub_types)
            is_err = any("Published Erratum" in pt for pt in pub_types)
            has_err_link, has_ret_link = False, False
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if rt == "ErratumIn": has_err_link = True
                if rt == "RetractionIn": has_ret_link = True
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                affs = [a.text.strip() for a in au.findall("AffiliationInfo/Affiliation") if a.text]
                aff_str = " | ".join(affs)
                emails = [e.lower() for e in re.findall(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", aff_str)]
                authors.append({"name": f"{fn} {ln}".strip(), "last": ln, "fore": fn, "aff": aff_str, "emails": emails})
            articles.append({
                "pmid": pmid, "pmcid": pmcid, "doi": doi, "pub_year": pub_year,
                "journal": journal, "title": title, "pub_types": pub_types,
                "is_retracted_pubmed": is_ret or has_ret_link,
                "is_erratum_pubmed": is_err or has_err_link,
                "authors": authors,
            })
    return articles


def is_research(a):
    bad = {"Review", "Editorial", "Comment", "Letter", "News", "Published Erratum", "Retraction of Publication", "Preprint", "Biography"}
    return not bool(set(a["pub_types"]) & bad)


HUB_SPECS = [
    {
        "hub": "Hub_R1_Lifeomics_HeJiang",
        "pi_label": "Fuchu He (贺福初) / Ying Jiang (姜颖)",
        "query": '(("He Fuchu"[Author] OR "He FC"[Author] OR "Jiang Ying"[Author]) AND ("Lifeomics"[Affiliation] OR "Proteome Research Center"[Affiliation] OR "Protein Sciences"[Affiliation] OR "Proteomics"[Affiliation] OR "hefc@bmi.ac.cn"[Affiliation] OR "jiangying@ncpsb"[Affiliation])) AND 2018:2026[DP]',
        "name_pats": [
            (r"fuchu\s+he|fu-?chu\s+he", r"hefc@"),
            (r"ying\s+jiang", r"jiangying@"),
        ],
        "aff_kws": ["lifeomics", "proteome research center", "protein sciences", "proteomics", "ncpsb", "bmi.ac.cn", "beijing"],
        "max_keep": 55,
    },
    {
        "hub": "Hub_R1_Lifeomics_YinYang",
        "pi_label": "Rong-Hua Yin (尹荣华) / Xiao-Ming Yang (杨晓明)",
        "query": '(("Yin Ronghua"[Author] OR "Yin Rong-Hua"[Author] OR "Yang Xiaoming"[Author] OR "Yang Xiao-Ming"[Author]) AND ("Lifeomics"[Affiliation] OR "Proteome Research Center"[Affiliation] OR "Radiation Medicine"[Affiliation] OR "Protein Sciences"[Affiliation] OR "xiaomingyang@sina.com"[Affiliation] OR "yrh1980110@126.com"[Affiliation])) AND 2018:2026[DP]',
        "name_pats": [
            (r"rong-?hua\s+yin", r"yrh1980"),
            (r"xiao-?ming\s+yang", r"xiaomingyang@"),
        ],
        "aff_kws": ["lifeomics", "proteome", "radiation medicine", "protein sciences", "beijing", "military medical"],
        "max_keep": 45,
    },
    {
        "hub": "Hub_R1_ZJU_HaifengWang",
        "pi_label": "Hai-Feng Wang (王海峰)",
        "query": '(("Wang Haifeng"[Author] OR "Wang Hai-Feng"[Author] OR "haifengwang@zju.edu.cn"[Affiliation]) AND ("Zhejiang University"[Affiliation] OR "haifengwang@zju.edu.cn"[Affiliation])) AND 2018:2026[DP]',
        "name_pats": [(r"hai-?feng\s+wang", r"haifengwang@zju")],
        "aff_kws": ["zhejiang university", "animal science", "hangzhou"],
        "max_keep": 45,
    },
    {
        "hub": "Hub_R1_NMU_WeifenXie",
        "pi_label": "Weifen Xie (谢渭芬) / Xin Zhang (张新)",
        "query": '(("Xie Weifen"[Author] OR "Xie Wei-Fen"[Author] OR "weifenxie@medmail.com.cn"[Affiliation]) AND ("Changzheng"[Affiliation] OR "Naval Medical"[Affiliation] OR "Second Military Medical"[Affiliation] OR "Shanghai"[Affiliation] OR "weifenxie@"[Affiliation])) AND 2018:2026[DP]',
        "name_pats": [
            (r"wei-?fen\s+xie", r"weifenxie@"),
        ],
        "aff_kws": ["changzheng", "naval medical", "second military", "shanghai", "gastroenterology", "east hospital"],
        "max_keep": 45,
    },
    {
        "hub": "Hub_R1_Fudan_PingyuLiu",
        "pi_label": "Pingyu Liu (刘平羽)",
        "query": '(("Liu Pingyu"[Author] OR "Liu Ping-Yu"[Author] OR "pingyu_liu@fudan.edu.cn"[Affiliation]) AND ("Fudan"[Affiliation] OR "Pudong"[Affiliation] OR "Shanghai"[Affiliation] OR "Wistar"[Affiliation] OR "pingyu_liu@"[Affiliation])) AND 2018:2026[DP]',
        "name_pats": [(r"ping-?yu\s+liu", r"pingyu_liu@")],
        "aff_kws": ["fudan", "pudong", "shanghai", "metabolism", "wistar", "china"],
        "max_keep": 40,
    },
    {
        "hub": "Hub_R1_Henan_ZhixiangXu",
        "pi_label": "Zhi-Xiang Xu (徐志祥)",
        "query": '(("Xu Zhixiang"[Author] OR "Xu Zhi-Xiang"[Author] OR "zhixiangxu08@gmail.com"[Affiliation]) AND ("Henan University"[Affiliation] OR "Jilin University"[Affiliation] OR "Kaifeng"[Affiliation] OR "zhixiangxu"[Affiliation])) AND 2018:2026[DP]',
        "name_pats": [(r"zhi-?xiang\s+xu", r"zhixiangxu")],
        "aff_kws": ["henan university", "jilin university", "kaifeng", "china"],
        "max_keep": 45,
    },
]


def query_rw_sqlite():
    if not os.path.exists(RW_DB):
        return {}
    conn = sqlite3.connect(RW_DB)
    cur = conn.cursor()
    cols = [r[1] for r in cur.execute("PRAGMA table_info(retractions)").fetchall()]
    out = {}
    checks = {
        "Fuchu_He_Ying_Jiang": "author LIKE '%Fuchu He%' OR author LIKE '%He, Fuchu%' OR author LIKE '%Ying Jiang%' OR author LIKE '%Jiang, Ying%'",
        "RongHua_Yin_XiaoMing_Yang": "author LIKE '%Ronghua Yin%' OR author LIKE '%Rong-Hua Yin%' OR author LIKE '%Xiaoming Yang%' OR author LIKE '%Xiao-Ming Yang%'",
        "Haifeng_Wang_ZJU": "(author LIKE '%Haifeng Wang%' OR author LIKE '%Hai-Feng Wang%') AND institution LIKE '%Zhejiang%'",
        "Weifen_Xie": "author LIKE '%Weifen Xie%' OR author LIKE '%Wei-Fen Xie%' OR author LIKE '%Xie, Weifen%'",
        "Pingyu_Liu": "author LIKE '%Pingyu Liu%' OR author LIKE '%Ping-Yu Liu%' OR author LIKE '%Liu, Pingyu%'",
        "Zhixiang_Xu": "author LIKE '%Zhixiang Xu%' OR author LIKE '%Zhi-Xiang Xu%' OR author LIKE '%Xu, Zhixiang%'",
    }
    for k, where in checks.items():
        rows = cur.execute(f"SELECT * FROM retractions WHERE {where} LIMIT 30").fetchall()
        out[k] = [dict(zip(cols, r)) for r in rows]
    conn.close()
    return out


def open_excel_priority(a):
    """Prioritize flagship journals with open Source Data Excel + OA PMCID + newer year."""
    j = a["journal"].lower()
    d = a["doi"]
    has_pmc = 0 if a["pmcid"] else 1
    if d.startswith("10.1038/") or "science advances" in j or "advanced science" in j or "plos biology" in j or "elife" in j:
        jp = 0
    elif "pnas" in d or "embo" in j or "cell reports" in j or "molecular cell" in j or "nucleic acids" in j or "cell discovery" in j or "signal transduction" in j:
        jp = 1
    else:
        jp = 2
    return (has_pmc, jp, -a["pub_year"])


def main():
    t0 = time.time()
    all_papers = []
    seen_pmids = set()
    seen_dois = set()
    hub_summaries = {}

    for spec in HUB_SPECS:
        hub = spec["hub"]
        print(f"\n=== Discovering {hub}: {spec['pi_label']} ===")
        cnt, ids = esearch(spec["query"], retmax=300)
        arts = efetch_pubmed(ids)
        kept, excl_ov, non_r1 = [], 0, 0
        n_ret, n_err = 0, 0
        for a in arts:
            if not is_research(a):
                continue
            aus = a["authors"]
            if not aus:
                continue
            n_au = len(aus)
            matched = False
            role = ""
            for idx, au in enumerate(aus):
                nm = au["name"].lower()
                em_str = " ".join(au["emails"])
                aff_l = au["aff"].lower()
                for npat, epat in spec["name_pats"]:
                    if re.search(npat, nm) or (epat and re.search(epat, em_str)):
                        if idx >= max(0, n_au - 3) or (epat and re.search(epat, em_str)):
                            if any(k in aff_l for k in spec["aff_kws"]) or (epat and re.search(epat, em_str)):
                                matched = True
                                role = f"pos {idx+1}/{n_au}" + (f" ({','.join(au['emails'])})" if au["emails"] else "")
                                break
                if matched:
                    break
            if not matched:
                non_r1 += 1
                continue
            if a["is_retracted_pubmed"]: n_ret += 1
            if a["is_erratum_pubmed"]: n_err += 1
            if a["pmid"] in EXCL_PMIDS or (a["doi"] and a["doi"] in EXCL_DOIS):
                excl_ov += 1
                continue
            if a["pmid"] in seen_pmids or (a["doi"] and a["doi"] in seen_dois):
                continue
            seen_pmids.add(a["pmid"])
            if a["doi"]: seen_dois.add(a["doi"])
            a["hub"] = hub
            a["pi_name"] = spec["pi_label"]
            a["pi_role"] = role
            kept.append(a)

        kept.sort(key=open_excel_priority)
        full_new = len(kept)
        if len(kept) > spec["max_keep"]:
            kept = kept[:spec["max_keep"]]
        all_papers.extend(kept)
        hub_summaries[hub] = {
            "pi_label": spec["pi_label"],
            "pubmed_raw_hits": cnt,
            "ring1_total_new_found": full_new,
            "ring1_selected_for_audit": len(kept),
            "ring1_with_pmcid": sum(1 for x in kept if x["pmcid"]),
            "excluded_c1_c108_overlap": excl_ov,
            "non_ring1_skipped": non_r1,
            "pubmed_retractions_in_ring1": n_ret,
            "pubmed_errata_in_ring1": n_err,
        }
        print(f"  {hub}: raw={cnt}, new_r1={full_new}, selected={len(kept)} (pmcid={hub_summaries[hub]['ring1_with_pmcid']}), excl_ov={excl_ov}, ret={n_ret}, err={n_err}")

    rw_hits = query_rw_sqlite()
    print("\n=== Retraction Watch SQLite check ===")
    for k, v in rw_hits.items():
        print(f"  RW[{k}]: {len(v)} rows")

    # Zero-overlap assertion
    assert len({p["pmid"] for p in all_papers} & EXCL_PMIDS) == 0
    assert len({p["doi"] for p in all_papers if p["doi"]} & EXCL_DOIS) == 0

    out = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_arm2_papers": len(all_papers),
        "hub_summaries": hub_summaries,
        "rw_sqlite_hits": rw_hits,
        "papers": all_papers,
    }
    out_path = f"{BASE}/c109_phase1_arm2_hubs.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\nSAVED {out_path}: total_arm2_papers={len(all_papers)} in {out['elapsed_sec']}s")

if __name__ == "__main__":
    main()

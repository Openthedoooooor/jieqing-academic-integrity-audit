#!/usr/bin/env python3
"""
Step 1 for BH-2: Mine Bo Huang's disambiguated PubMed corpus (2003-2026),
extract all >=3 shared-paper co-authors by institution cluster
(HUST Tongji, CAMS/PUMC, US Mount Sinai/Houston Methodist, Other CN),
and merge global exclusion sets.
"""
import json, os, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

WORK = os.path.expanduser("~/audit_BH2_mentors_tongji")
os.makedirs(WORK, exist_ok=True)
HEADERS = {"User-Agent": "ScientificIntegrityAudit-BH2/1.0 (mailto:audit@example.org)"}

def fetch(url, timeout=30, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception as e:
            if i == retries - 1:
                raise
            time.sleep(1.5 * (i + 1))

def esearch_all(term, retmax=500):
    q = urllib.parse.quote(term)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retmax={retmax}&retmode=json"
    data = json.loads(fetch(url))
    return data.get("esearchresult", {}).get("idlist", []), int(data.get("esearchresult", {}).get("count", 0))

def efetch_xml(pmids, batch=100):
    articles = []
    for i in range(0, len(pmids), batch):
        chunk = ",".join(pmids[i:i+batch])
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={chunk}&retmode=xml"
        xml_txt = fetch(url, timeout=45)
        root = ET.fromstring(xml_txt)
        for art in root.findall(".//PubmedArticle"):
            articles.append(parse_article(art))
        time.sleep(0.35)
    return articles

def parse_article(art):
    pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
    title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
    journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
    year = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or "")
    if not year:
        md = art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or ""
        m = re.search(r"(19|20)\d{2}", md)
        year = m.group(0) if m else ""
    doi = ""
    pmcid = ""
    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
        idt = aid.attrib.get("IdType", "")
        val = (aid.text or "").strip()
        if idt == "doi":
            doi = val.lower()
        elif idt == "pmc":
            pmcid = val.upper()
    pubtypes = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
    comments = []
    for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
        rt = cc.attrib.get("RefType", "")
        if rt in ("ErratumIn", "ErratumFor", "RetractionIn", "RetractionOf", "ExpressionOfConcernIn", "UpdateIn"):
            ref_pmid = (cc.findtext("PMID") or "").strip()
            ref_src = (cc.findtext("RefSource") or "").strip()
            comments.append({"type": rt, "ref_pmid": ref_pmid, "ref_src": ref_src})
    authors = []
    for au in art.findall(".//AuthorList/Author"):
        ln = (au.findtext("LastName") or "").strip()
        fn = (au.findtext("ForeName") or "").strip()
        ini = (au.findtext("Initials") or "").strip()
        affs = [(a.text or "").strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
        authors.append({"last": ln, "fore": fn, "init": ini, "affs": affs})
    return {
        "pmid": pmid, "pmcid": pmcid, "doi": doi,
        "year": year, "journal": journal, "title": title,
        "pubtypes": pubtypes, "comments": comments,
        "authors": authors
    }

def is_true_bo_huang(art):
    aff_blob = " ; ".join(a for au in art["authors"] for a in au["affs"]).lower()
    for au in art["authors"]:
        if au["last"].lower() == "huang" and au["fore"].lower() in ("bo", "b"):
            au_aff = " ; ".join(au["affs"]).lower()
            target = au_aff if au_aff else aff_blob
            # Require Bo (multi-char) OR explicit lab anchor
            has_bo_full = (au["fore"].lower() == "bo")
            anchor_tongji = any(k in target for k in ("tongji", "huazhong university of science and technology", "hust"))
            anchor_cams = any(k in target for k in ("chinese academy of medical sciences", "peking union medical college", "cams", "pumc", "institute of basic medical sciences"))
            anchor_sinai = any(k in target for k in ("mount sinai", "houston methodist", "ruttenberg", "shu-hsia chen"))
            if anchor_tongji or anchor_cams or anchor_sinai:
                if has_bo_full or anchor_sinai:
                    return True
            # Secondary check: co-author anchor with Zuo-Hua Feng, Gui-Mei Zhang, Shu-Hsia Chen, Ke Tang, Yuying Liu
            co_names = {(x["last"].lower(), x["fore"].lower()) for x in art["authors"]}
            if any(p in co_names for p in [
                ("feng", "zuo-hua"), ("feng", "zuohua"), ("feng", "z"),
                ("zhang", "gui-mei"), ("zhang", "guimei"),
                ("chen", "shu-hsia"), ("chen", "s h"),
                ("tang", "ke"), ("liu", "yuying"), ("liu", "yu-ying"),
                ("hu", "zhuo-wei"), ("hu", "zhuowei"),
            ]) and has_bo_full:
                return True
    return False

def classify_inst(affs):
    s = " ".join(affs).lower()
    if any(k in s for k in ("tongji", "huazhong university of science")):
        return "HUST_Tongji"
    if any(k in s for k in ("mount sinai", "houston methodist", "cornell", "new york", "texas", "usa", "united states")) and "china" not in s:
        return "US"
    if any(k in s for k in ("chinese academy of medical sciences", "peking union medical college", "institute of basic medical sciences", "materia medica")):
        return "CAMS_PUMC"
    if "china" in s:
        return "Other_CN"
    return "Unknown"

def main():
    # 1. Merge global exclusions
    excl_pmids, excl_dois, excl_pmcids = set(), set(), set()
    for p in [
        os.path.join(WORK, "excl_local_bh2.json"),
        os.path.expanduser("~/audit_C148/global_exclusion_c148.json"),
        os.path.expanduser("~/audit_C163_cams_escalation/global_exclusion_c163.json"),
    ]:
        if os.path.exists(p):
            try:
                d = json.load(open(p, "r", encoding="utf-8"))
                for x in d.get("pmids", []): excl_pmids.add(str(x).strip())
                for x in d.get("dois", []): excl_dois.add(str(x).strip().lower())
                for x in d.get("pmcids", []): excl_pmcids.add(str(x).strip().upper())
                print(f"Loaded exclusion {p}: cumulative pmids={len(excl_pmids)}, dois={len(excl_dois)}, pmcids={len(excl_pmcids)}")
            except Exception as e:
                print(f"WARN loading {p}: {e}")
    with open(os.path.join(WORK, "global_exclusion_bh2.json"), "w") as f:
        json.dump({"pmids": sorted(excl_pmids), "dois": sorted(excl_dois), "pmcids": sorted(excl_pmcids)}, f)

    # 2. Query PubMed for Bo Huang
    queries = [
        '("Huang B"[Author] OR "Huang, Bo"[Full Author Name]) AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]) AND 2003:2026[DP]',
        '("Huang B"[Author] OR "Huang, Bo"[Full Author Name]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union Medical College"[Affiliation]) AND 2003:2026[DP]',
        '("Huang B"[Author] OR "Huang, Bo"[Full Author Name]) AND ("Mount Sinai"[Affiliation] OR "Chen, Shu-Hsia"[Author]) AND 2000:2015[DP]',
        '("Huang, Bo"[Full Author Name]) AND ("Feng, Zuo-Hua"[Author] OR "Zhang, Gui-Mei"[Author] OR "Feng Z"[Author] AND "Zhang G"[Author])',
    ]
    all_pmids = set()
    for q in queries:
        ids, cnt = esearch_all(q, retmax=500)
        print(f"Query count={cnt}, fetched={len(ids)} :: {q[:80]}...")
        all_pmids.update(ids)
        time.sleep(0.4)
    all_pmids = sorted(all_pmids)
    print(f"Total unique candidate PMIDs for Bo Huang: {len(all_pmids)}")

    articles = efetch_xml(all_pmids, batch=100)
    bh_articles = [a for a in articles if is_true_bo_huang(a)]
    print(f"Verified true Bo Huang articles: {len(bh_articles)} / {len(articles)}")

    # Check errata / retractions among Bo Huang's own corpus
    bh_errata = [a for a in bh_articles if a["comments"] or any("errat" in p.lower() or "retract" in p.lower() for p in a["pubtypes"])]
    print(f"Bo Huang articles with errata/retraction/update flags: {len(bh_errata)}")

    # Count co-authors
    co_cnt = Counter()
    co_inst = defaultdict(Counter)
    co_pmids = defaultdict(list)
    co_display = {}
    for a in bh_articles:
        if not a["authors"]:
            continue
        last_au = a["authors"][-1]
        for idx, au in enumerate(a["authors"]):
            ln, fn = au["last"].strip(), au["fore"].strip()
            if not ln or not fn:
                continue
            if ln.lower() == "huang" and fn.lower() == "bo":
                continue
            # Normalize hyphenated Chinese forenames e.g. Zuo-Hua -> zuohua
            key = (ln.lower(), re.sub(r"[\s\-]+", "", fn.lower()))
            co_cnt[key] += 1
            if key not in co_display or len(fn) > len(co_display[key].split(", ")[1]):
                co_display[key] = f"{ln}, {fn}"
            inst = classify_inst(au["affs"]) if au["affs"] else classify_inst(last_au["affs"])
            co_inst[key][inst] += 1
            co_pmids[key].append(a["pmid"])

    top_co = []
    for key, cnt in co_cnt.most_common(60):
        if cnt < 3:
            break
        top_co.append({
            "key": list(key),
            "name": co_display[key],
            "shared_papers": cnt,
            "inst_counts": dict(co_inst[key]),
            "top_inst": co_inst[key].most_common(1)[0][0] if co_inst[key] else "Unknown",
            "pmids": co_pmids[key][:20],
        })

    out = {
        "bh_total_articles": len(bh_articles),
        "bh_pmids": [a["pmid"] for a in bh_articles],
        "bh_errata_count": len(bh_errata),
        "bh_errata": [{"pmid": a["pmid"], "year": a["year"], "journal": a["journal"], "pubtypes": a["pubtypes"], "comments": a["comments"], "title": a["title"][:120]} for a in bh_errata],
        "top_coauthors_ge3": top_co,
    }
    with open(os.path.join(WORK, "bh_network.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)

    print("\n=== TOP 35 CO-AUTHORS OF BO HUANG (shared >= 3) ===")
    for row in top_co[:35]:
        print(f"  {row['shared_papers']:3d}x  {row['name']:<26s}  {row['top_inst']:<12s}  {row['inst_counts']}")

if __name__ == "__main__":
    main()

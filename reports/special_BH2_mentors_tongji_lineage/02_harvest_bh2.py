#!/usr/bin/env python3
"""
Step 2 for BH-2: Harvest ALL accessible OA Source Data Excel (.xlsx/.xls/.zip)
and PMC JATS XMLs (2005-2026) for:
  Arm 1 (HUST Tongji Mentors & Originating Lab):
    - zuo_hua_feng (Zuo-Hua Feng, PhD mentor)
    - gui_mei_zhang (Gui-Mei Zhang, Tongji lab co-leader)
    - lei_jin (Lei Jin, 47x shared HUST Tongji)
    - xiu_nie (Xiu Nie, 24x shared HUST Tongji)
    - jun_fan (Jun Fan, 22x shared HUST Tongji)
    - ke_tang_r (Ke Tang, 70x shared, non-C148)
    - hua_feng_zhang_r (Hua-Feng Zhang, 71x shared, non-C148)
    - jingwei_ma_r (Jingwei Ma, 62x shared, non-C148)
  Arm 2 (US Postdoc Mentor — STRICTLY QUARANTINED if pure-US without Bo Huang):
    - shu_hsia_chen (Shu-Hsia Chen, Mount Sinai / Houston Methodist)
  Arm 3 (Frequent Senior Co-Authors at CAMS/PUMC/Other CN, >=3 shared papers):
    - xuetao_cao (Xuetao Cao, 18x shared CAMS/PUMC/Nankai/SMMU)
    - zhuo_wei_hu_r (Zhuo-Wei Hu, 19x shared CAMS IMM, non-C131/non-C148)
    - yu_ying_liu_r (Yu-Ying Liu, 40x shared CAMS IBMS, non-C148)
    - ning_wang_tongji (Ning Wang, 12x shared HUST Tongji)

Enforces:
  - Strict zero-overlap vs global_exclusion_bh2.json (33,361+ PMIDs / 33,514+ DOIs)
  - Multi-char ForeName + institutional disambiguation
  - Exact with_bo_huang (True/False) and is_pure_us (True/False) tagging
  - Live PubMed errata/retraction history check per hub
"""
import concurrent.futures, json, os, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict

WORK = os.path.expanduser("~/audit_BH2_mentors_tongji")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit-BH2/1.0)"}

HUBS = [
    # Arm 1: HUST Tongji Mentors & Originating Lab
    {
        "id": "zuo_hua_feng",
        "label": "Zuo-Hua Feng (冯作化)",
        "arm": "Arm1_HUST_Tongji_Mentors",
        "inst": "HUST Tongji Medical College",
        "last": "feng", "fore_pats": ["zuo-hua", "zuohua", "z-h", "zh"],
        "query": '("Feng, Zuo-Hua"[Full Author Name] OR "Feng, Zuohua"[Full Author Name] OR "Feng ZH"[Author]) AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Huang, Bo"[Full Author Name] OR "Zhang, Gui-Mei"[Full Author Name]) AND 2000:2026[DP]',
        "max_pmids": 200, "max_xml": 45, "max_xlsx_papers": 45,
        "quarantine_pure_us": False,
    },
    {
        "id": "gui_mei_zhang",
        "label": "Gui-Mei Zhang (张桂梅)",
        "arm": "Arm1_HUST_Tongji_Mentors",
        "inst": "HUST Tongji Medical College",
        "last": "zhang", "fore_pats": ["gui-mei", "guimei", "g-m", "gm"],
        "query": '("Zhang, Gui-Mei"[Full Author Name] OR "Zhang, Guimei"[Full Author Name] OR "Zhang GM"[Author]) AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Huang, Bo"[Full Author Name] OR "Feng, Zuo-Hua"[Full Author Name]) AND 2000:2026[DP]',
        "max_pmids": 200, "max_xml": 45, "max_xlsx_papers": 45,
        "quarantine_pure_us": False,
    },
    {
        "id": "lei_jin",
        "label": "Lei Jin (HUST Tongji, 47x shared)",
        "arm": "Arm1_HUST_Tongji_Mentors",
        "inst": "HUST Tongji Medical College",
        "last": "jin", "fore_pats": ["lei"],
        "query": '"Jin, Lei"[Author] AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]) AND (tumor OR immune OR cancer OR macrophage OR Huang[Author]) AND 2008:2026[DP]',
        "max_pmids": 150, "max_xml": 35, "max_xlsx_papers": 35,
        "quarantine_pure_us": False,
    },
    {
        "id": "xiu_nie",
        "label": "Xiu Nie (HUST Tongji, 24x shared)",
        "arm": "Arm1_HUST_Tongji_Mentors",
        "inst": "HUST Tongji Union Hospital",
        "last": "nie", "fore_pats": ["xiu"],
        "query": '"Nie, Xiu"[Author] AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]) AND 2010:2026[DP]',
        "max_pmids": 120, "max_xml": 30, "max_xlsx_papers": 30,
        "quarantine_pure_us": False,
    },
    {
        "id": "jun_fan",
        "label": "Jun Fan (HUST Tongji, 22x shared)",
        "arm": "Arm1_HUST_Tongji_Mentors",
        "inst": "HUST Tongji Union Hospital",
        "last": "fan", "fore_pats": ["jun"],
        "query": '"Fan, Jun"[Author] AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]) AND (pathology OR cancer OR tumor OR immune OR Huang[Author]) AND 2010:2026[DP]',
        "max_pmids": 120, "max_xml": 30, "max_xlsx_papers": 30,
        "quarantine_pure_us": False,
    },
    {
        "id": "ke_tang_r",
        "label": "Ke Tang (HUST Tongji, 70x shared, non-C148)",
        "arm": "Arm1_HUST_Tongji_Mentors",
        "inst": "HUST Tongji Medical College",
        "last": "tang", "fore_pats": ["ke"],
        "query": '"Tang, Ke"[Author] AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]) AND 2008:2026[DP]',
        "max_pmids": 150, "max_xml": 35, "max_xlsx_papers": 35,
        "quarantine_pure_us": False,
    },
    {
        "id": "hua_feng_zhang_r",
        "label": "Hua-Feng Zhang (HUST Tongji, 71x shared, non-C148)",
        "arm": "Arm1_HUST_Tongji_Mentors",
        "inst": "HUST Tongji Medical College",
        "last": "zhang", "fore_pats": ["hua-feng", "huafeng"],
        "query": '("Zhang, Hua-Feng"[Author] OR "Zhang, Huafeng"[Author]) AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation]) AND 2008:2026[DP]',
        "max_pmids": 150, "max_xml": 35, "max_xlsx_papers": 35,
        "quarantine_pure_us": False,
    },
    {
        "id": "jingwei_ma_r",
        "label": "Jingwei Ma (HUST Tongji, 62x shared, non-C148)",
        "arm": "Arm1_HUST_Tongji_Mentors",
        "inst": "HUST Tongji Medical College",
        "last": "ma", "fore_pats": ["jingwei", "jing-wei"],
        "query": '("Ma, Jingwei"[Author] OR "Ma, Jing-Wei"[Author]) AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]) AND 2008:2026[DP]',
        "max_pmids": 120, "max_xml": 30, "max_xlsx_papers": 30,
        "quarantine_pure_us": False,
    },
    # Arm 2: US Postdoc Mentor (STRICTLY QUARANTINED if pure-US)
    {
        "id": "shu_hsia_chen",
        "label": "Shu-Hsia Chen (Mount Sinai / Houston Methodist)",
        "arm": "Arm2_US_Postdoc_Mentor_QUARANTINED",
        "inst": "Mount Sinai / Houston Methodist (US)",
        "last": "chen", "fore_pats": ["shu-hsia", "shuhsia"],
        "query": '("Chen, Shu-Hsia"[Author] OR "Chen SH"[Author]) AND ("Mount Sinai"[Affiliation] OR "Houston Methodist"[Affiliation] OR "Icahn School"[Affiliation]) AND 2003:2026[DP]',
        "max_pmids": 200, "max_xml": 45, "max_xlsx_papers": 45,
        "quarantine_pure_us": True,
    },
    # Arm 3: Frequent Senior Co-Authors at CAMS / PUMC / Other CN
    {
        "id": "xuetao_cao",
        "label": "Xuetao Cao (CAMS/PUMC/Nankai/SMMU, 18x shared)",
        "arm": "Arm3_Senior_Coauthors_CN",
        "inst": "CAMS / PUMC / Nankai / SMMU",
        "last": "cao", "fore_pats": ["xuetao", "xue-tao"],
        "query": '("Cao, Xuetao"[Author] OR "Cao, Xue-Tao"[Author]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation] OR "Nankai"[Affiliation] OR "Second Military"[Affiliation]) AND 2010:2026[DP]',
        "max_pmids": 200, "max_xml": 40, "max_xlsx_papers": 40,
        "quarantine_pure_us": False,
    },
    {
        "id": "zhuo_wei_hu_r",
        "label": "Zhuo-Wei Hu (CAMS IMM, 19x shared, non-C131/C148)",
        "arm": "Arm3_Senior_Coauthors_CN",
        "inst": "CAMS Institute of Materia Medica",
        "last": "hu", "fore_pats": ["zhuo-wei", "zhuowei"],
        "query": '("Hu, Zhuo-Wei"[Author] OR "Hu, Zhuowei"[Author]) AND ("Materia Medica"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) AND 2008:2026[DP]',
        "max_pmids": 160, "max_xml": 35, "max_xlsx_papers": 35,
        "quarantine_pure_us": False,
    },
    {
        "id": "yu_ying_liu_r",
        "label": "Yu-Ying Liu (CAMS IBMS, 40x shared, non-C148)",
        "arm": "Arm3_Senior_Coauthors_CN",
        "inst": "CAMS IBMS / PUMC",
        "last": "liu", "fore_pats": ["yu-ying", "yuying"],
        "query": '("Liu, Yu-Ying"[Author] OR "Liu, Yuying"[Author]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) AND 2010:2026[DP]',
        "max_pmids": 120, "max_xml": 30, "max_xlsx_papers": 30,
        "quarantine_pure_us": False,
    },
    {
        "id": "ning_wang_tongji",
        "label": "Ning Wang (HUST Tongji, 12x shared)",
        "arm": "Arm3_Senior_Coauthors_CN",
        "inst": "HUST Tongji Medical College",
        "last": "wang", "fore_pats": ["ning"],
        "query": '"Wang, Ning"[Author] AND (Tongji[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]) AND (tumor OR cancer OR immune OR macrophage OR T cell OR Huang[Author]) AND 2008:2026[DP]',
        "max_pmids": 120, "max_xml": 25, "max_xlsx_papers": 25,
        "quarantine_pure_us": False,
    },
]

def fetch_bytes(url, timeout=15, retries=2):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if i == retries - 1:
                return None
            time.sleep(1.2 * (i + 1))
    return None

def esearch_pmids(term, retmax=200):
    q = urllib.parse.quote(term)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retmax={retmax}&sort=pub_date&retmode=json"
    b = fetch_bytes(url, timeout=30)
    if not b:
        return [], 0
    d = json.loads(b.decode("utf-8", errors="replace"))
    er = d.get("esearchresult", {})
    return er.get("idlist", []), int(er.get("count", 0))

def efetch_meta(pmids, batch=100):
    arts = []
    for i in range(0, len(pmids), batch):
        chunk = ",".join(pmids[i:i+batch])
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={chunk}&retmode=xml"
        b = fetch_bytes(url, timeout=45)
        if not b:
            continue
        root = ET.fromstring(b.decode("utf-8", errors="replace"))
        for art in root.findall(".//PubmedArticle"):
            arts.append(parse_pubmed(art))
        time.sleep(0.3)
    return arts

def parse_pubmed(art):
    pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
    title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
    journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
    year = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or "")
    if not year:
        md = art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or ""
        m = re.search(r"(19|20)\d{2}", md)
        year = m.group(0) if m else ""
    doi, pmcid = "", ""
    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
        idt = aid.attrib.get("IdType", "")
        val = (aid.text or "").strip()
        if idt == "doi": doi = val.lower()
        elif idt == "pmc": pmcid = val.upper()
    pubtypes = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
    comments = []
    for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
        rt = cc.attrib.get("RefType", "")
        if rt in ("ErratumIn", "ErratumFor", "RetractionIn", "RetractionOf", "ExpressionOfConcernIn"):
            comments.append({"type": rt, "ref_pmid": (cc.findtext("PMID") or "").strip(), "ref_src": (cc.findtext("RefSource") or "").strip()})
    authors = []
    for au in art.findall(".//AuthorList/Author"):
        ln = (au.findtext("LastName") or "").strip()
        fn = (au.findtext("ForeName") or "").strip()
        affs = [(a.text or "").strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
        authors.append({"last": ln, "fore": fn, "affs": affs})
    return {
        "pmid": pmid, "pmcid": pmcid, "doi": doi,
        "year": year, "journal": journal, "title": title,
        "pubtypes": pubtypes, "comments": comments, "authors": authors,
    }

def has_bo_huang(art):
    for au in art["authors"]:
        if au["last"].lower() == "huang" and au["fore"].lower() in ("bo", "b"):
            return True
    return False

def is_pure_us_paper(art):
    affs = " ; ".join(a for au in art["authors"] for a in au["affs"]).lower()
    if not affs:
        return False
    has_cn = any(k in affs for k in ("china", "beijing", "wuhan", "shanghai", "nanjing", "guangzhou", "tongji", "huazhong", "cams", "pumc", "peking union", "chinese academy", "tianjin", "chengdu", "hangzhou", "xian", "xi'an"))
    has_us = any(k in affs for k in ("usa", "united states", "mount sinai", "houston methodist", "new york", "texas", "california", "boston", "maryland", "chicago", "icahn"))
    return has_us and not has_cn

def author_role_in_paper(art, last, fore_pats):
    n = len(art["authors"])
    for idx, au in enumerate(art["authors"]):
        fn_norm = re.sub(r"[\s\-\.]+", "", au["fore"].lower())
        if au["last"].lower() == last and any(fn_norm == re.sub(r"[\s\-\.]+", "", p) for p in fore_pats):
            if idx == n - 1:
                return f"last_author ({idx+1}/{n})"
            elif idx == 0:
                return f"first_author (1/{n})"
            else:
                return f"middle_coauthor ({idx+1}/{n})"
    return "unknown"

def try_download_excel_from_doi(doi, out_dir):
    """Legally fetch OA Source Data Excel links from Nature/Springer/BMC/PLOS/eLife/PMC HTML pages."""
    downloaded = []
    if not doi:
        return downloaded
    # Nature Portfolio direct HTML scan
    is_nature = any(doi.startswith(p) for p in ("10.1038/", "10.1007/", "10.1186/", "10.1038/s"))
    if is_nature:
        url = f"https://doi.org/{doi}"
        b = fetch_bytes(url, timeout=25)
        if b:
            html = b.decode("utf-8", errors="replace")
            links = set()
            # Nature MOESM links
            for m in re.findall(r'https?://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|zip)', html, re.I):
                links.add(m)
            for m in re.findall(r'href="(/articles/[^"]+/MOESM\d+_ESM\.(?:xlsx|xls|zip))"', html, re.I):
                links.add("https://www.nature.com" + m)
            for m in re.findall(r'(https?://media\.springernature\.com/[^\s"\'<>]+\.(?:xlsx|xls|zip))', html, re.I):
                links.add(m)
            for lk in sorted(links):
                # Focus on Source Data or Excel/Zip files
                fn = os.path.basename(lk.split("?")[0])
                os.makedirs(out_dir, exist_ok=True)
                dest = os.path.join(out_dir, fn)
                if not os.path.exists(dest):
                    data = fetch_bytes(lk, timeout=30)
                    if data and (data[:4] == b"PK\x03\x04" or data[:4] == b"\xD0\xCF\x11\xE0"):
                        with open(dest, "wb") as f:
                            f.write(data)
                        downloaded.append(dest)
                else:
                    downloaded.append(dest)
    return downloaded

def try_download_pmc_supp_and_xml(pmcid, xml_dest, xlsx_dir):
    """Fetch EuropePMC JATS XML and scan XML for supplementary Excel/Zip filenames."""
    has_xml = False
    dl_files = []
    if not pmcid:
        return has_xml, dl_files
    xml_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    b = fetch_bytes(xml_url, timeout=30)
    if b and b"<article" in b[:2000]:
        os.makedirs(os.path.dirname(xml_dest), exist_ok=True)
        with open(xml_dest, "wb") as f:
            f.write(b)
        has_xml = True
        xml_txt = b.decode("utf-8", errors="replace")
        # Scan for supplementary Excel/zip links in EuropePMC
        supp_names = set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', xml_txt, re.I))
        for sn in sorted(supp_names):
            if sn.startswith("http"):
                url = sn
            else:
                url = f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{sn}"
            fn = os.path.basename(sn.split("?")[0])
            os.makedirs(xlsx_dir, exist_ok=True)
            dest = os.path.join(xlsx_dir, fn)
            if not os.path.exists(dest):
                data = fetch_bytes(url, timeout=25)
                if data and (data[:4] == b"PK\x03\x04" or data[:4] == b"\xD0\xCF\x11\xE0"):
                    with open(dest, "wb") as f:
                        f.write(data)
                    dl_files.append(dest)
            else:
                dl_files.append(dest)
    return has_xml, dl_files

def main():
    excl = json.load(open(os.path.join(WORK, "global_exclusion_bh2.json")))
    excl_pmids = set(excl["pmids"])
    excl_dois = set(excl["dois"])
    excl_pmcids = set(excl["pmcids"])
    print(f"Exclusion shield active: pmids={len(excl_pmids)}, dois={len(excl_dois)}, pmcids={len(excl_pmcids)}")

    manifest = {
        "exclusion_counts": {"pmids": len(excl_pmids), "dois": len(excl_dois), "pmcids": len(excl_pmcids)},
        "hubs": {},
        "papers": [],
    }
    seen_pmids_this_run = set()

    for hub in HUBS:
        hid = hub["id"]
        print(f"\n=== HUB: {hub['label']} ({hub['arm']}) ===")
        pmids, total_cnt = esearch_pmids(hub["query"], retmax=hub["max_pmids"])
        print(f"  PubMed total={total_cnt}, fetched={len(pmids)}")
        arts = efetch_meta(pmids, batch=100)

        # Errata / retraction history across ENTIRE hub (STRICT fore_matches first!)
        matched_arts = []
        homonym_dropped = 0
        for a in arts:
            role = author_role_in_paper(a, hub["last"], hub["fore_pats"])
            if role == "unknown":
                homonym_dropped += 1
                continue
            matched_arts.append(a)
        hub_errata = []
        new_arts = []
        excl_skipped = 0
        for a in matched_arts:
            if a["comments"] or any("errat" in p.lower() or "retract" in p.lower() for p in a["pubtypes"]):
                hub_errata.append({
                    "pmid": a["pmid"], "year": a["year"], "journal": a["journal"],
                    "with_bo_huang": has_bo_huang(a),
                    "pubtypes": a["pubtypes"], "comments": a["comments"],
                })
            # Check strict exclusion
            if (a["pmid"] in excl_pmids) or (a["doi"] and a["doi"] in excl_dois) or (a["pmcid"] and a["pmcid"] in excl_pmcids):
                excl_skipped += 1
                continue
            if a["pmid"] in seen_pmids_this_run:
                continue
            seen_pmids_this_run.add(a["pmid"])
            new_arts.append(a)

        print(f"  Verified_fore_match={len(matched_arts)} (homonyms_dropped={homonym_dropped}); errata={len(hub_errata)}; excluded_prior={excl_skipped}; new_unique={len(new_arts)}")

        # Prioritize Nature/Springer/OA PMC papers first for Excel yield
        def priority_key(a):
            d = a["doi"]
            is_nat = 0 if d.startswith("10.1038/") else (1 if d.startswith("10.1186/") or d.startswith("10.1007/") else 2)
            has_pmc = 0 if a["pmcid"] else 1
            try: yr = -int(a["year"])
            except: yr = 0
            return (is_nat, has_pmc, yr)
        new_arts.sort(key=priority_key)

        xml_count = 0
        excel_papers = 0
        wb_count = 0
        with_bh_cnt = 0
        without_bh_cnt = 0

        def process_one(a):
            pmid = a["pmid"]
            pmcid = a["pmcid"]
            doi = a["doi"]
            wbh = has_bo_huang(a)
            pure_us = is_pure_us_paper(a)
            role = author_role_in_paper(a, hub["last"], hub["fore_pats"])
            xml_dest = os.path.join(WORK, "xml", hid, f"{pmcid}.xml")
            xlsx_dir = os.path.join(WORK, "xlsx", hid, pmid)
            dl_wbs = []
            got_xml = False
            # 1. Try Nature/Springer DOI Excel harvest
            if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
                dl_wbs.extend(try_download_excel_from_doi(doi, xlsx_dir))
            # 2. Try EuropePMC XML + supp Excel
            if pmcid:
                got_xml, pmc_wbs = try_download_pmc_supp_and_xml(pmcid, xml_dest, xlsx_dir)
                dl_wbs.extend(pmc_wbs)
            dl_wbs = sorted(set(dl_wbs))
            return {
                "hub_id": hid, "hub_label": hub["label"], "arm": hub["arm"], "inst": hub["inst"],
                "quarantine_pure_us": hub["quarantine_pure_us"] and pure_us,
                "pmid": pmid, "pmcid": pmcid, "doi": doi,
                "year": a["year"], "journal": a["journal"], "title": a["title"][:160],
                "with_bo_huang": wbh, "is_pure_us": pure_us,
                "author_role": role,
                "pubtypes": a["pubtypes"], "comments": a["comments"],
                "has_xml": got_xml, "excel_files": dl_wbs,
                "n_excel_files": len(dl_wbs),
            }

        # Run up to max_xml/max_xlsx_papers candidates in parallel (6 threads)
        candidates = new_arts[:max(hub["max_xml"], hub["max_xlsx_papers"], 35)]
        hub_papers = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            for rec in ex.map(process_one, candidates):
                hub_papers.append(rec)
                if rec["has_xml"]: xml_count += 1
                if rec["n_excel_files"] > 0:
                    excel_papers += 1
                    wb_count += rec["n_excel_files"]
                if rec["with_bo_huang"]: with_bh_cnt += 1
                else: without_bh_cnt += 1

        manifest["hubs"][hid] = {
            "label": hub["label"], "arm": hub["arm"], "inst": hub["inst"],
            "pubmed_total": total_cnt, "pubmed_fetched": len(arts),
            "excl_skipped": excl_skipped, "new_unique_screened": len(hub_papers),
            "with_bo_huang": with_bh_cnt, "without_bo_huang": without_bh_cnt,
            "xml_count": xml_count, "excel_papers": excel_papers, "wb_count": wb_count,
            "hub_errata_count": len(hub_errata), "hub_errata": hub_errata,
        }
        manifest["papers"].extend(hub_papers)
        print(f"  DONE {hid}: screened={len(hub_papers)} (WITH_BH={with_bh_cnt}, NO_BH={without_bh_cnt}), XML={xml_count}, Excel_papers={excel_papers}, WBs={wb_count}")

    out_path = os.path.join(WORK, "harvest_manifest_bh2.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"\nALL DONE -> {out_path}")

if __name__ == "__main__":
    main()

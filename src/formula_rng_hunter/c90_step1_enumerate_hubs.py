#!/usr/bin/env python3
"""
Cluster C90 Step 1: Collect ALL prior C1-C89 exclusions (local + ALL 88 R2 cluster dirs)
and strictly disambiguate all 5 C90 hubs:
  Hub C90-A (Ring-1 Escalation of C73 newly surfaced senior labs, 2016-2026):
    - C90_A1a_USTC_LiBai
    - C90_A1b_AHMU_HuaWang
    - C90_A2a_HUST_RongyingZhang
    - C90_A2b_HUST_ChenhuiWang
    - C90_A3_PKU_LiangyiChen (strictly stratified: WITH vs WITHOUT Tao Xu/Huisheng Liu)
  Hub C90-B (Dual Independent Ring-3 Baselines, 2021-2026, <=3 papers per last author):
    - C90_B1_CAS_ION_CEBSIT_Ring3 (Shanghai, excl. Hui Yang & C1-C89)
    - C90_B2_AHMU_Hefei_Ring3 (Anhui Medical Univ & 1st Affil Hosp, excl. Hua Wang & C1-C89)
Cross-checks ALL enumerated papers against retraction_watch.sqlite (read-only) & PubMed Errata/Retractions.
"""
import json
import re
import sqlite3
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit")
OUT_DIR = BASE / "cluster_C90_libai_cas_ion_ahmu"
OUT_DIR.mkdir(parents=True, exist_ok=True)
LOCAL_PRIOR_FILE = OUT_DIR / "c90_local_prior_ids.json"
RW_DB = BASE / "text_citation" / "data" / "retraction_watch.sqlite"


def collect_all_prior_exclusions():
    pmids, dois = set(), set()
    if LOCAL_PRIOR_FILE.exists():
        loc = json.loads(LOCAL_PRIOR_FILE.read_text(encoding="utf-8"))
        pmids.update(str(x) for x in loc.get("pmids", []))
        dois.update(str(x).strip().lower() for x in loc.get("dois", []))
    r2_files = 0
    for cdir in sorted(BASE.glob("cluster_*")):
        if not cdir.is_dir() or "cluster_C90" in cdir.name:
            continue
        for p in cdir.glob("*"):
            if not p.is_file():
                continue
            nl = p.name.lower()
            if "need_institutional" in nl or p.stat().st_size > 20_000_000:
                continue
            if p.suffix.lower() not in (".json", ".csv"):
                continue
            if not any(k in nl for k in ("summary", "verified", "hits", "sweep", "manifest", "audit", "per_lab", "per_hub", "stats", "enumerated")):
                continue
            r2_files += 1
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.findall(r'(?:"pmid"\s*:\s*"?|PMID[\s:=#]*)(\d{7,8})\b', txt, re.I):
                pmids.add(m)
            for m in re.findall(r"10\.\d{4,9}/[^\s\"\'<>,;\]\)]+", txt):
                d = m.rstrip(".,;:)`'\"").lower()
                if len(d) > 8:
                    dois.add(d)
        hdir = cdir / "harvested_xlsx"
        if hdir.exists():
            for sub in hdir.rglob("*"):
                if sub.is_dir():
                    m_pm = re.match(r"^(\d{7,8})(?:_|$)", sub.name)
                    if m_pm:
                        pmids.add(m_pm.group(1))

    # Force-exclude all C73/C59 triggers
    for pm in ("31974378", "34081703", "32312989", "38278946", "36806755", "37485370", "40054457", "37081014", "39068220", "39737995"):
        pmids.add(pm)
    for d in (
        "10.1038/s41467-020-14332-x", "10.1371/journal.pgen.1009607", "10.1038/s41467-020-15564-7",
        "10.1038/s42255-023-00962-0", "10.1038/s43856-023-00258-0", "10.1016/j.isci.2023.107159",
        "10.1016/j.xcrm.2025.101997",
    ):
        dois.add(d)

    print(f"Merged C1-C89 exclusion pool (+{r2_files} R2 cluster files): {len(pmids)} unique PMIDs, {len(dois)} unique DOIs.")
    return pmids, dois


def esearch(term, retmax=500):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        + urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"})
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "PaperAuditC90/1.0"}), timeout=30) as r:
                d = json.loads(r.read().decode("utf-8"))
                return int(d["esearchresult"]["count"]), d["esearchresult"]["idlist"]
        except Exception as e:
            time.sleep(1.5 * (attempt + 1))
            if attempt == 3:
                print(f"  [esearch ERR] {term[:65]}: {e}")
                return 0, []
    return 0, []


def efetch_pubmed(pmids):
    out = {}
    pmids = list(pmids)
    for i in range(0, len(pmids), 180):
        batch = pmids[i : i + 180]
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        data = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(batch), "retmode": "xml"}).encode("utf-8")
        for attempt in range(4):
            try:
                req = urllib.request.Request(url, data=data, headers={"User-Agent": "PaperAuditC90/1.0"})
                with urllib.request.urlopen(req, timeout=45) as r:
                    xml_bytes = r.read()
                root = ET.fromstring(xml_bytes)
                for art in root.findall(".//PubmedArticle"):
                    pm = art.findtext(".//MedlineCitation/PMID")
                    if not pm:
                        continue
                    title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
                    j_iso = art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or ""
                    yr = art.findtext(".//Journal/JournalIssue/PubDate/Year") or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or ""
                    yr_m = re.search(r"(19|20)\d{2}", yr)
                    yr = yr_m.group(0) if yr_m else ""
                    doi, pmcid = "", ""
                    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                        t = aid.attrib.get("IdType", "")
                        if t == "doi" and aid.text:
                            doi = aid.text.strip().lower()
                        elif t == "pmc" and aid.text:
                            pmcid = aid.text.strip()
                    ptypes = [pt.text or "" for pt in art.findall(".//PublicationTypeList/PublicationType")]
                    is_review = any(x.lower() in ("review", "systematic review", "meta-analysis") for x in ptypes)
                    is_notice = any(
                        x.lower() in ("published erratum", "retracted publication", "retraction of publication", "expression of concern", "comment", "editorial", "letter")
                        for x in ptypes
                    )
                    errata_in, retraction_in = [], []
                    for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                        rt = cc.attrib.get("RefType", "")
                        ref_pm = cc.findtext("PMID") or ""
                        if rt == "ErratumIn":
                            errata_in.append(ref_pm)
                        elif rt in ("RetractionIn", "ExpressionOfConcernIn"):
                            retraction_in.append(f"{rt}:{ref_pm}")
                    authors = []
                    for au in art.findall(".//AuthorList/Author"):
                        ln = au.findtext("LastName") or ""
                        fn = au.findtext("ForeName") or ""
                        if not ln:
                            continue
                        affs = ["".join(a.itertext()).strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text or list(a)]
                        authors.append({"last": ln, "fore": fn, "full_name": f"{fn} {ln}".strip(), "affs": affs})
                    grants = sorted(set(g.text.strip() for g in art.findall(".//GrantList/Grant/GrantID") if g.text and g.text.strip()))
                    abs_txt = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
                    geo_sra = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|SRP\d{5,8}|CRA\d{5,7}|PXD\d{5,7})\b", abs_txt)))
                    out[pm] = {
                        "pmid": pm, "doi": doi, "pmcid": pmcid, "year": yr,
                        "journal_iso": j_iso, "title": title,
                        "is_review": is_review, "is_notice": is_notice, "ptypes": ptypes,
                        "errata_in": errata_in, "retraction_in": retraction_in,
                        "authors": authors, "grants": grants, "geo_sra": geo_sra,
                    }
                break
            except Exception as e:
                time.sleep(2 * (attempt + 1))
                if attempt == 3:
                    print(f"  [efetch ERR batch {i}]: {e}")
        time.sleep(0.35)
    return out


def check_rw(all_kept):
    rw_hits, macro = {}, {}
    if not RW_DB.exists():
        return rw_hits, macro
    con = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    cur = con.cursor()
    pm_list = list(all_kept.keys())
    doi_map = {p["doi"].lower(): pm for pm, p in all_kept.items() if p.get("doi")}
    for i in range(0, len(pm_list), 300):
        chunk = pm_list[i : i + 300]
        q = f"SELECT original_pmid, original_doi_norm, title, reason, retraction_date_iso, journal FROM retractions WHERE original_pmid IN ({','.join('?'*len(chunk))})"
        for row in cur.execute(q, chunk):
            rw_hits[str(row[0])] = {"pmid": row[0], "doi": row[1], "title": row[2], "reason": row[3], "date": row[4], "journal": row[5]}
    doi_list = list(doi_map.keys())
    for i in range(0, len(doi_list), 300):
        chunk = doi_list[i : i + 300]
        q = f"SELECT original_pmid, original_doi_norm, title, reason, retraction_date_iso, journal FROM retractions WHERE lower(original_doi_norm) IN ({','.join('?'*len(chunk))})"
        for row in cur.execute(q, chunk):
            pm = doi_map.get(str(row[1]).lower())
            if pm:
                rw_hits[pm] = {"pmid": row[0], "doi": row[1], "title": row[2], "reason": row[3], "date": row[4], "journal": row[5]}

    for label, sql in [
        ("cas_ion_cebsit_total_rw", "SELECT COUNT(*) FROM retractions WHERE (lower(institution) LIKE '%institute of neuroscience%' OR lower(institution) LIKE '%center for excellence in brain science%') AND lower(institution) LIKE '%chinese academy of sciences%'"),
        ("ahmu_total_rw", "SELECT COUNT(*) FROM retractions WHERE lower(institution) LIKE '%anhui medical university%'"),
        ("ahmu_first_hosp_rw", "SELECT COUNT(*) FROM retractions WHERE lower(institution) LIKE '%first affiliated hospital of anhui medical university%'"),
        ("ustc_total_rw", "SELECT COUNT(*) FROM retractions WHERE lower(institution) LIKE '%university of science and technology of china%'"),
        ("pku_imm_cft_rw", "SELECT COUNT(*) FROM retractions WHERE lower(institution) LIKE '%peking university%' AND (lower(institution) LIKE '%molecular medicine%' OR lower(institution) LIKE '%future technology%')"),
    ]:
        macro[label] = cur.execute(sql).fetchone()[0]
    con.close()
    return rw_hits, macro


def main():
    excl_pmids, excl_dois = collect_all_prior_exclusions()

    # ---------------- HUB C90-A: Ring-1 Senior Labs ----------------
    _, ids_a1a = esearch('("Bai, Li"[au] OR "baili@ustc.edu.cn"[ad]) AND ("University of Science and Technology of China"[ad] OR "baili@ustc.edu.cn"[ad]) AND 2016:2026[dp]', 300)
    _, ids_a1b = esearch('("Wang, Hua"[au] OR "wanghua@ahmu.edu.cn"[ad]) AND "Anhui Medical University"[ad] AND 2016:2026[dp]', 400)
    _, ids_a2a = esearch('("Zhang, Rongying"[au] OR "Zhang, Rong-Ying"[au] OR "ryzhang@mail.hust.edu.cn"[ad]) AND ("Huazhong University of Science and Technology"[ad] OR "ryzhang@mail.hust.edu.cn"[ad]) AND 2016:2026[dp]', 200)
    _, ids_a2b = esearch('("Wang, Chenhui"[au] OR "Wang, Chen-Hui"[au] OR "chenhuiwang@hust.edu.cn"[ad]) AND ("Huazhong University of Science and Technology"[ad] OR "chenhuiwang@hust.edu.cn"[ad]) AND 2016:2026[dp]', 200)
    _, ids_a3 = esearch('("Chen, Liangyi"[au] OR "Chen, Liang-Yi"[au] OR "lychen@pku.edu.cn"[ad]) AND ("Peking University"[ad] OR "Institute of Molecular Medicine"[ad] OR "College of Future Technology"[ad] OR "lychen@pku.edu.cn"[ad]) AND 2016:2026[dp]', 350)

    # ---------------- HUB C90-B1: CAS ION / CEBSIT Shanghai Ring-3 Baseline ----------------
    j_open_ion = (
        '("Nature"[ta] OR "Nat Neurosci"[ta] OR "Nat Commun"[ta] OR "Nat Methods"[ta] OR "Nat Biomed Eng"[ta] '
        'OR "Nat Cell Biol"[ta] OR "Nat Aging"[ta] OR "Nat Metab"[ta] OR "Nat Biotechnol"[ta] OR "Nat Genet"[ta] '
        'OR "Nat Struct Mol Biol"[ta] OR "Nat Immunol"[ta] OR "Cell Res"[ta] OR "Cell Discov"[ta] '
        'OR "Mol Psychiatry"[ta] OR "Commun Biol"[ta] OR "NPJ"[ta] OR "Elife"[ta] OR "PLoS Biol"[ta] '
        'OR "Sci Adv"[ta] OR "Signal Transduct Target Ther"[ta] OR "Transl Psychiatry"[ta] OR "BMC Biol"[ta] '
        'OR "Cell Death Dis"[ta] OR "Cell Death Differ"[ta] OR "Mol Neurodegener"[ta])'
    )
    q_b1 = (
        '("Center for Excellence in Brain Science and Intelligence Technology"[ad] '
        'OR ("Institute of Neuroscience"[ad] AND "Chinese Academy of Sciences"[ad] AND "Shanghai"[ad])) '
        f'AND 2021:2026[dp] AND {j_open_ion} NOT Review[pt] NOT "Published Erratum"[pt]'
    )
    tot_b1_avail, ids_b1 = esearch(q_b1, 450)

    # ---------------- HUB C90-B2: Anhui Medical University & 1st Affil Hosp Ring-3 Baseline ----------------
    j_open_ahmu = (
        '("Nature"[ta] OR "Nat Commun"[ta] OR "Nat Med"[ta] OR "Nat Genet"[ta] OR "Nat Immunol"[ta] '
        'OR "Nat Metab"[ta] OR "Nat Aging"[ta] OR "Nat Cell Biol"[ta] OR "Nat Biomed Eng"[ta] '
        'OR "Cell Res"[ta] OR "Cell Discov"[ta] OR "Signal Transduct Target Ther"[ta] '
        'OR "Commun Biol"[ta] OR "Commun Med"[ta] OR "Cell Death Dis"[ta] OR "Cell Death Differ"[ta] '
        'OR "Mol Psychiatry"[ta] OR "Transl Psychiatry"[ta] OR "Oncogene"[ta] OR "Leukemia"[ta] '
        'OR "NPJ"[ta] OR "Sci Rep"[ta] OR "Mol Cancer"[ta] OR "J Hematol Oncol"[ta] '
        'OR "J Exp Clin Cancer Res"[ta] OR "BMC Med"[ta] OR "BMC Biol"[ta] OR "Genome Med"[ta] '
        'OR "J Nanobiotechnology"[ta] OR "Cell Commun Signal"[ta] OR "J Transl Med"[ta] '
        'OR "Mil Med Res"[ta] OR "Mol Neurodegener"[ta] OR "Elife"[ta] OR "PLoS Biol"[ta] '
        'OR "PLoS Genet"[ta] OR "PLoS Pathog"[ta] OR "Cell Biosci"[ta] OR "Cell Mol Biol Lett"[ta])'
    )
    q_b2 = (
        '"Anhui Medical University"[ad] AND 2021:2026[dp] '
        f'AND {j_open_ahmu} NOT Review[pt] NOT "Published Erratum"[pt]'
    )
    tot_b2_avail, ids_b2 = esearch(q_b2, 500)

    print(
        f"Raw PubMed counts: A1a(LiBai)={len(ids_a1a)}, A1b(HuaWang)={len(ids_a1b)}, "
        f"A2a(RongyingZhang)={len(ids_a2a)}, A2b(ChenhuiWang)={len(ids_a2b)}, A3(LiangyiChen)={len(ids_a3)} | "
        f"B1(ION/CEBSIT)={len(ids_b1)}/{tot_b1_avail}, B2(AHMU)={len(ids_b2)}/{tot_b2_avail}"
    )

    # Fetch metadata for ALL Hub A + top 180 of B1 and top 220 of B2 (plenty to select ~65 diverse candidates each!)
    all_raw = sorted(set(ids_a1a) | set(ids_a1b) | set(ids_a2a) | set(ids_a2b) | set(ids_a3) | set(ids_b1[:180]) | set(ids_b2[:220]))
    print(f"Fetching PubMed XML for {len(all_raw)} unique raw candidate PMIDs...")
    recs = efetch_pubmed(all_raw)
    print(f"Fetched {len(recs)} PubMed records.")

    hub_papers = {
        "C90_A1a_USTC_LiBai": [],
        "C90_A1b_AHMU_HuaWang": [],
        "C90_A2a_HUST_RongyingZhang": [],
        "C90_A2b_HUST_ChenhuiWang": [],
        "C90_A3_PKU_LiangyiChen": [],
        "C90_B1_CAS_ION_CEBSIT_Ring3": [],
        "C90_B2_AHMU_Hefei_Ring3": [],
    }
    used_pmids = set(excl_pmids)
    used_dois = set(excl_dois)
    skipped_prior = Counter()

    def is_prior(r):
        if r["pmid"] in used_pmids:
            return True
        if r.get("doi") and r["doi"].lower() in used_dois:
            return True
        return False

    def mark_used(r):
        used_pmids.add(r["pmid"])
        if r.get("doi"):
            used_dois.add(r["doi"].lower())

    # 1. C90_A1a_USTC_LiBai (strictly USTC life sciences / immunology!)
    for pm in ids_a1a:
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        if is_prior(r):
            skipped_prior["C90_A1a_USTC_LiBai"] += 1
            continue
        ok = False
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").strip()
            aff = " ".join(au["affs"]).lower()
            if nm == "li bai" and any(k in aff for k in ("university of science and technology of china", "baili@ustc")):
                if any(k in aff for k in ("life science", "immunol", "medicine", "hospital", "biomed", "baili@", "innate immunity", "cell", "cancer", "hefei national")) or not any(k in aff for k in ("chemistry", "physics", "computer", "materials", "geophys", "earth")):
                    ok = True
                    break
        if ok:
            rc = dict(r)
            rc["hub"] = "C90_A1a_USTC_LiBai"
            rc["sublab"] = "Li Bai (USTC)"
            rc["matched_pi"] = ["Li Bai"]
            hub_papers[rc["hub"]].append(rc)
            mark_used(r)

    # 2. C90_A1b_AHMU_HuaWang (strictly AHMU — First Affil Hosp / Oncology / Liver Diseases / Clinical Medicine!)
    # Note: AHMU has Prof. Hua Wang (First Affiliated Hospital of AHMU, Dept of Oncology / Institute for Liver Diseases)
    # AND another Hua Wang in School of Public Health / Toxicology! Let's tag sub-department cleanly AND strictly verify!
    hw_depts = Counter()
    for pm in ids_a1b:
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        if is_prior(r):
            skipped_prior["C90_A1b_AHMU_HuaWang"] += 1
            continue
        ok_hosp = False
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").strip()
            aff = " ".join(au["affs"]).lower()
            if nm == "hua wang" and "anhui medical university" in aff:
                if any(k in aff for k in ("first affiliated hospital", "oncology", "liver", "inflammation and immune", "wanghua@ahmu", "hepat", "gastro")):
                    ok_hosp = True
                    hw_depts["FirstAffilHosp_Oncology_Liver"] += 1
                    break
                elif "public health" in aff or "toxicology" in aff or "maternal" in aff:
                    hw_depts["EXCLUDED_PublicHealth_Toxicology_Homonym"] += 1
                else:
                    # Check if co-authored with Li Bai / Bin Gao / liver / inflammation / oncology keywords in title
                    tl = r["title"].lower()
                    if any(k in tl for k in ("liver", "hepat", "steato", "nafld", "mash", "alcohol", "nkt", "tumor", "cancer", "carcinoma", "macrophage", "neutrophil", "fibrosis")):
                        ok_hosp = True
                        hw_depts["AHMU_LiverOncology_Inferred"] += 1
                        break
                    else:
                        hw_depts["EXCLUDED_Other_AHMU_HuaWang"] += 1
        if ok_hosp:
            rc = dict(r)
            rc["hub"] = "C90_A1b_AHMU_HuaWang"
            rc["sublab"] = "Hua Wang (AHMU 1st Affil Hosp)"
            rc["matched_pi"] = ["Hua Wang"]
            hub_papers[rc["hub"]].append(rc)
            mark_used(r)
    print("  AHMU Hua Wang disambiguation breakdown:", dict(hw_depts))

    # 3. C90_A2a_HUST_RongyingZhang
    for pm in ids_a2a:
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        if is_prior(r):
            skipped_prior["C90_A2a_HUST_RongyingZhang"] += 1
            continue
        ok = False
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").strip()
            aff = " ".join(au["affs"]).lower()
            if nm in ("rongying zhang", "rong ying zhang") and any(k in aff for k in ("huazhong", "ryzhang@")):
                ok = True
                break
        if ok:
            rc = dict(r)
            rc["hub"] = "C90_A2a_HUST_RongyingZhang"
            rc["sublab"] = "Rongying Zhang (HUST CLST)"
            rc["matched_pi"] = ["Rongying Zhang"]
            hub_papers[rc["hub"]].append(rc)
            mark_used(r)

    # 4. C90_A2b_HUST_ChenhuiWang
    for pm in ids_a2b:
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        if is_prior(r):
            skipped_prior["C90_A2b_HUST_ChenhuiWang"] += 1
            continue
        ok = False
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").strip()
            aff = " ".join(au["affs"]).lower()
            if nm in ("chenhui wang", "chen hui wang") and any(k in aff for k in ("huazhong", "chenhuiwang@")):
                ok = True
                break
        if ok:
            rc = dict(r)
            rc["hub"] = "C90_A2b_HUST_ChenhuiWang"
            rc["sublab"] = "Chenhui Wang (HUST CLST)"
            rc["matched_pi"] = ["Chenhui Wang"]
            hub_papers[rc["hub"]].append(rc)
            mark_used(r)

    # 5. C90_A3_PKU_LiangyiChen — STRICTLY STRATIFIED WITH vs WITHOUT Tao Xu / Huisheng Liu!
    for pm in ids_a3:
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        if is_prior(r):
            skipped_prior["C90_A3_PKU_LiangyiChen"] += 1
            continue
        ok = False
        has_tx_hl = False
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").strip()
            aff = " ".join(au["affs"]).lower()
            if nm in ("liangyi chen", "liang yi chen") and any(k in aff for k in ("peking university", "lychen@pku", "molecular medicine", "future technology")):
                ok = True
            if nm in ("tao xu", "huisheng liu", "hui sheng liu"):
                has_tx_hl = True
        if ok:
            rc = dict(r)
            rc["hub"] = "C90_A3_PKU_LiangyiChen"
            rc["sublab"] = "WITH_TaoXu_HuishengLiu" if has_tx_hl else "WITHOUT_TaoXu_HuishengLiu"
            rc["matched_pi"] = ["Liangyi Chen"]
            hub_papers[rc["hub"]].append(rc)
            mark_used(r)

    # 6. C90_B1_CAS_ION_CEBSIT_Ring3 (2021-2026, <= 3 per last author, excl. Hui Yang!)
    # Prioritize Nature Portfolio (10.1038/) first for highest open Source Data yield, then BMC/Springer/eLife/PLOS/SciAdv
    b1_recs = [recs[pm] for pm in ids_b1[:180] if pm in recs]
    b1_recs.sort(key=lambda r: (0 if r["doi"].startswith("10.1038/") else (1 if r["doi"].startswith(("10.7554/", "10.1186/", "10.1371/")) else 2), -(int(r["year"]) if r["year"].isdigit() else 0)))
    seen_pi_b1 = Counter()
    for r in b1_recs:
        if r["is_notice"] or r["is_review"] or not r["authors"]:
            continue
        if is_prior(r):
            skipped_prior["C90_B1_CAS_ION_CEBSIT_Ring3"] += 1
            continue
        au_names = {a["full_name"].lower().replace("-", " ").strip() for a in r["authors"]}
        if "hui yang" in au_names or "yang hui" in au_names:
            skipped_prior["C90_B1_Excl_HuiYang"] += 1
            continue
        last_au = r["authors"][-1]
        la_aff = " ".join(last_au["affs"]).lower()
        if not (
            "center for excellence in brain science and intelligence technology" in la_aff
            or ("institute of neuroscience" in la_aff and "chinese academy of sciences" in la_aff and "shanghai" in la_aff)
        ):
            continue
        la_key = last_au["full_name"].lower().strip()
        if seen_pi_b1[la_key] >= 3:
            continue
        seen_pi_b1[la_key] += 1
        rc = dict(r)
        rc["hub"] = "C90_B1_CAS_ION_CEBSIT_Ring3"
        rc["sublab"] = last_au["full_name"]
        rc["matched_pi"] = [last_au["full_name"]]
        hub_papers[rc["hub"]].append(rc)
        mark_used(r)
        if len(hub_papers[rc["hub"]]) >= 65:
            break

    # 7. C90_B2_AHMU_Hefei_Ring3 (2021-2026, <= 3 per last author, strictly excl. Hua Wang!)
    b2_recs = [recs[pm] for pm in ids_b2[:220] if pm in recs]
    # Prioritize non-SciRep Nature/BMC/eLife/PLOS (which reliably carry Source Data xlsx) first!
    def b2_prio(r):
        d = r["doi"].lower()
        j = r["journal_iso"].lower()
        if d.startswith("10.1038/") and "sci rep" not in j:
            return 0
        if d.startswith(("10.1186/", "10.7554/", "10.1371/")):
            return 1
        if d.startswith("10.1038/"):
            return 2
        return 3
    b2_recs.sort(key=lambda r: (b2_prio(r), -(int(r["year"]) if r["year"].isdigit() else 0)))
    seen_pi_b2 = Counter()
    for r in b2_recs:
        if r["is_notice"] or r["is_review"] or not r["authors"]:
            continue
        if is_prior(r):
            skipped_prior["C90_B2_AHMU_Hefei_Ring3"] += 1
            continue
        au_names = {a["full_name"].lower().replace("-", " ").strip() for a in r["authors"]}
        if "hua wang" in au_names:
            skipped_prior["C90_B2_Excl_HuaWang"] += 1
            continue
        last_au = r["authors"][-1]
        la_aff = " ".join(last_au["affs"]).lower()
        if "anhui medical university" not in la_aff:
            continue
        la_key = last_au["full_name"].lower().strip()
        if seen_pi_b2[la_key] >= 3:
            continue
        seen_pi_b2[la_key] += 1
        rc = dict(r)
        rc["hub"] = "C90_B2_AHMU_Hefei_Ring3"
        rc["sublab"] = last_au["full_name"]
        rc["matched_pi"] = [last_au["full_name"]]
        hub_papers[rc["hub"]].append(rc)
        mark_used(r)
        if len(hub_papers[rc["hub"]]) >= 80:
            break

    all_kept = {p["pmid"]: p for plist in hub_papers.values() for p in plist}
    rw_hits, rw_macro = check_rw(all_kept)
    for pm, p in all_kept.items():
        if pm in rw_hits:
            p["rw_hit"] = rw_hits[pm]

    print(f"\nSkipped due to C1-C89 zero-overlap & exclusions: {dict(skipped_prior)}")
    print("=== CLUSTER C90 STRICT ZERO-OVERLAP ENUMERATION SUMMARY ===")
    hub_summary = {}
    for hk, plist in hub_papers.items():
        non_rev = [p for p in plist if not p["is_review"]]
        nat_spr = [p for p in non_rev if p["doi"].lower().startswith(("10.1038/", "10.1007/", "10.1186/", "10.7554/", "10.1371/"))]
        pmc_c = [p for p in non_rev if p["pmcid"]]
        errata = [p for p in plist if p["errata_in"]]
        retr = [p for p in plist if p["retraction_in"] or p["pmid"] in rw_hits]
        sub_c = Counter(p["sublab"] for p in non_rev)
        extra = f" | distinct_PIs={len(sub_c)}" if hk.startswith("C90_B") else (f" | strata={dict(sub_c)}" if hk == "C90_A3_PKU_LiangyiChen" else "")
        print(f"  {hk:32s}: total={len(plist):3d} | non_rev={len(non_rev):3d} | Nat/BMC/eL/PLOS={len(nat_spr):2d} | PMC={len(pmc_c):3d} | Err={len(errata):2d} | Retr={len(retr):2d}{extra}")
        for rp in retr:
            print(f"      RETRACTION: PMID={rp['pmid']} ({rp['year']} {rp['journal_iso']}) -> {rp['retraction_in']} / RW={rw_hits.get(rp['pmid'])}")
        hub_summary[hk] = {
            "total_new_enumerated": len(plist),
            "non_review_new": len(non_rev),
            "open_target_journals_new": len(nat_spr),
            "with_pmcid_new": len(pmc_c),
            "distinct_sublabs": len(sub_c),
            "errata_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "sublab": p["sublab"], "errata_in": p["errata_in"]} for p in errata],
            "retraction_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "sublab": p["sublab"], "retraction_in": p["retraction_in"], "rw": rw_hits.get(p["pmid"])} for p in retr],
        }
    print("  RW institutional macro:", rw_macro)

    (OUT_DIR / "prior_excluded_c1_c89.json").write_text(
        json.dumps({"pmids": sorted(excl_pmids), "dois": sorted(excl_dois)}, indent=2),
        encoding="utf-8",
    )
    out = {
        "excluded_prior_pmids_count": len(excl_pmids),
        "excluded_prior_dois_count": len(excl_dois),
        "skipped_prior_overlap_counts": dict(skipped_prior),
        "rw_institutional_macro": rw_macro,
        "hub_summary": hub_summary,
        "hub_papers": hub_papers,
    }
    (OUT_DIR / "step1_c90_enumerated.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nDONE! Saved step1_c90_enumerated.json")


if __name__ == "__main__":
    main()

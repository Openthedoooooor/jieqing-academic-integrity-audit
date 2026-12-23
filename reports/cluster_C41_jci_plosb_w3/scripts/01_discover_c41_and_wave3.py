#!/usr/bin/env python3
"""Step 1: Discover and strictly disambiguate:
  - Part 1: Cluster C41 (4 Wave-2 seed labs, 2016-2026, strictly excluding the 5 seed papers)
  - Part 2: JCI & PLOS Biology Wave-3 Chinese-affiliated research articles (2020-2026,
            strictly disjoint from all 18,822 prior audited PMCIDs & Part 1 & RW-flagged)
Also runs Retraction Watch SQLite + PubMed Errata/Retraction audit across all discovered papers.
"""

import json
import re
import sqlite3
import subprocess
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
GLOBAL_EXCL = json.loads((BASE / "metadata/global_prior_pmcids.json").read_text(encoding="utf-8"))
PRIOR_PMCIDS = set(GLOBAL_EXCL["pmcids"])

SEED_PMIDS = {"36928253", "40587559", "37788092", "37843276", "38198526"}
SEED_PMCIDS = {"PMC10019680", "PMC12233908", "PMC10688989", "PMC10575737", "PMC10801921"}

def curl_get(url: str, timeout: int = 30, retries: int = 3) -> str:
    for attempt in range(retries):
        res = subprocess.run(
            ["curl", "-sS", "-L", "--max-time", str(timeout), url],
            capture_output=True, text=True, check=False
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"curl failed for {url[:120]}: rc={res.returncode} err={res.stderr[:200]}")

def esearch_pmids(term: str, retmax: int = 2000) -> list[str]:
    q = urllib.parse.quote(term)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retmax={retmax}&retmode=json"
    data = json.loads(curl_get(url))
    time.sleep(0.5)
    return data.get("esearchresult", {}).get("idlist", [])

def efetch_pubmed_batch(pmids: list[str]) -> list[dict]:
    records = []
    batch_size = 150
    for i in range(0, len(pmids), batch_size):
        chunk = pmids[i:i + batch_size]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(chunk)}&retmode=xml"
        xml_txt = curl_get(url, timeout=45)
        root = ET.fromstring(xml_txt)
        for art in root.findall(".//PubmedArticle"):
            pmid = art.findtext(".//MedlineCitation/PMID") or ""
            pmcid = ""
            doi = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "pmc" and aid.text:
                    pmcid = aid.text.strip().upper()
                    if not pmcid.startswith("PMC"):
                        pmcid = "PMC" + pmcid
                elif t == "doi" and aid.text:
                    doi = aid.text.strip().lower()
            title_el = art.find(".//ArticleTitle")
            title = "".join(title_el.itertext()).strip() if title_el is not None else ""
            journal = art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//MedlineJournalInfo/MedlineTA") or art.findtext(".//Journal/Title") or ""
            medline_ta = art.findtext(".//MedlineJournalInfo/MedlineTA") or ""
            year = art.findtext(".//Journal/JournalIssue/PubDate/Year") or ""
            if not year:
                med_date = art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or ""
                m = re.search(r"(20\d{2}|19\d{2})", med_date)
                year = m.group(1) if m else ""
            if not year:
                year = art.findtext(".//ArticleDate/Year") or ""
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            grants = []
            for g in art.findall(".//GrantList/Grant"):
                gid = g.findtext("GrantID")
                if gid:
                    grants.append(gid.strip())
            # CommentsCorrections (Erratum, Retraction, Expression of Concern)
            cc_list = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if any(k in rt for k in ["Retract", "Erratum", "Concern", "Corrigendum", "Republish", "Update"]):
                    cc_list.append({
                        "type": rt,
                        "ref_source": cc.findtext("RefSource") or "",
                        "ref_pmid": cc.findtext("PMID") or "",
                    })
            authors = []
            for idx, au in enumerate(art.findall(".//AuthorList/Author")):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                ini = (au.findtext("Initials") or "").strip()
                affs = ["".join(a.itertext()).strip() for a in au.findall(".//Affiliation")]
                ids = [f"{id_el.attrib.get('Source','')}:{id_el.text.strip()}" for id_el in au.findall("Identifier") if id_el.text]
                authors.append({"idx": idx, "last": ln, "fore": fn, "init": ini, "affs": affs, "ids": ids})
            abs_txt = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
            records.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "journal": journal,
                "medline_ta": medline_ta,
                "year": year,
                "title": title,
                "pub_types": pub_types,
                "grants": grants,
                "comments_corrections": cc_list,
                "authors": authors,
                "abstract_snippet": abs_txt[:400],
            })
        time.sleep(0.55)
    return records

def load_rw_lookup():
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    cur = conn.cursor()
    by_doi = {}
    by_pmid = {}
    for row in cur.execute(
        "SELECT original_doi_norm, original_pmid, retraction_nature, reason, retraction_date_iso, title FROM retractions"
    ):
        d_norm, pmid, nature, reason, rdate, rtitle = row
        rec = {"nature": nature, "reason": reason, "date": rdate, "title": rtitle}
        if d_norm:
            by_doi[str(d_norm).strip().lower()] = rec
        if pmid and str(pmid).strip() not in {"0", ""}:
            by_pmid[str(pmid).strip()] = rec
    conn.close()
    return by_doi, by_pmid

def check_rw(rec: dict, rw_doi: dict, rw_pmid: dict):
    d = (rec.get("doi") or "").strip().lower()
    p = (rec.get("pmid") or "").strip()
    if d and d in rw_doi:
        return rw_doi[d]
    if p and p in rw_pmid:
        return rw_pmid[p]
    return None

def is_research_article(rec: dict) -> bool:
    pts = set(rec.get("pub_types", []))
    bad = {
        "Published Erratum", "Retraction of Publication", "Retracted Publication",
        "Editorial", "Comment", "Letter", "News", "Review", "Systematic Review",
        "Expression of Concern", "Corrigendum", "Interview", "Biography", "Autobiography",
        "Portrait", "Historical Article", "Consensus Development Conference", "Guideline",
        "Practice Guideline", "Book Chapter", "Preprint",
    }
    if pts & bad:
        return False
    # Also exclude titles starting with "Author Correction:", "Correction:", "Erratum", "Retraction"
    t_low = (rec.get("title") or "").lower().strip()
    if t_low.startswith(("correction:", "author correction:", "publisher correction:", "erratum", "retraction", "corrigendum", "expression of concern")):
        return False
    return True

# ============================================================
# PART 1: STRICT DISAMBIGUATION FOR THE 4 CLUSTER C41 LABS
# ============================================================
def match_jie_zhang(rec: dict):
    """Strict disambiguation for Jie Zhang (张杰), ORCID 0000-0003-1040-5848,
    Institute of Neuroscience, School/College of Medicine, Xiamen University, Grant 81925010."""
    authors = rec["authors"]
    n_au = len(authors)
    has_grant = any("81925010" in g for g in rec["grants"])
    # Known close neuroscience co-authors at XMU Inst of Neuroscience
    coauthor_names = {f"{a['last'].lower()}_{a['init'].lower()}" for a in authors}
    xmu_neuro_coauthors = {"leng_l", "xu_h", "zhang_yw", "zhang_y", "wang_x", "zhuang_k", "chen_z", "yuan_t", "li_h"}
    for a in authors:
        if a["last"].lower() != "zhang":
            continue
        fore_low = a["fore"].lower().replace("-", " ").strip()
        if fore_low not in {"jie", "j"} and not fore_low.startswith("jie "):
            continue
        aff_all = " | ".join(a["affs"]).lower()
        has_orcid = any("0000-0003-1040-5848" in i for i in a["ids"])
        has_email = "jiezhang@xmu.edu.cn" in aff_all
        has_xmu = ("xiamen university" in aff_all) or ("xiamen univ" in aff_all)
        has_fmu = "fujian medical university" in aff_all
        has_neuro_key = any(k in aff_all for k in [
            "institute of neuroscience", "neurodegenerative disease and aging",
            "neural and vascular biology"
        ])
        has_med_school = ("school of medicine" in aff_all) or ("college of medicine" in aff_all) or ("medical college" in aff_all)
        # Reject clearly unrelated departments at XMU (chemistry, physics, ocean, chemistry, ophthalmology, public health, etc.)
        unrelated_dept = any(k in aff_all for k in [
            "chemistry", "chemical engineering", "physics", "oceanography", "marine",
            "materials", "information science", "computer", "economics", "management",
            "energy", "aerospace", "electronic", "mathematics", "stomatology", "dental",
            "eye institute", "ophthalmology", "school of public health", "public health",
            "school of life sciences", "pharmaceutical sciences"
        ])
        # Topic match in title/abstract for med-school disambiguation
        txt = (rec["title"] + " " + rec["abstract_snippet"]).lower()
        neuro_topic = any(k in txt for k in [
            "alzheimer", "neurodegenerat", "microgli", "astrocyte", "menin", "men1", "gnb5",
            "tau", "amyloid", "synap", "hippocamp", "depress", "neuroinflam", "brain",
            "neuron", "cognit", "parkinson", "cortex", "cortical", "myelin", "oligodendro",
            "axon", "memory", "glioma", "stroke", "ischemi", "autism", "seizure", "epilep",
            "schizophren", "neuropath", "retinal ganglion", "spinal cord", "pain", "anxiety",
            "sleep", "circadian", "hypothalam", "dopamin", "serotonin", "gaba", "glutamat",
            "cns", "blood-brain", "neurogenesis", "aging", "senescence"
        ])

        matched_by = None
        if has_orcid:
            matched_by = "ORCID"
        elif has_email:
            matched_by = "EMAIL"
        elif has_grant and (has_xmu or has_neuro_key or has_fmu):
            matched_by = "GRANT_81925010"
        elif has_neuro_key and (has_xmu or has_fmu):
            matched_by = "XMU_INST_NEUROSCIENCE"
        elif has_xmu and has_med_school and not unrelated_dept and neuro_topic:
            matched_by = "XMU_MED_NEURO_TOPIC"

        if matched_by:
            is_last = (a["idx"] >= n_au - 2)
            return {
                "matched_by": matched_by,
                "author_idx": a["idx"],
                "n_authors": n_au,
                "is_senior_pos": is_last,
                "pi_name_xml": f"{a['fore']} {a['last']}",
                "pi_aff": aff_all[:240],
                "pi_ids": a["ids"],
            }
    return None

def match_qiang_zou(rec: dict):
    """Strict disambiguation for Qiang Zou (邹强), Shanghai Institute of Immunology,
    SJTU School of Medicine, Grant 82225020."""
    authors = rec["authors"]
    n_au = len(authors)
    has_grant = any("82225020" in g for g in rec["grants"])
    for a in authors:
        if a["last"].lower() != "zou":
            continue
        fore_low = a["fore"].lower().replace("-", " ").strip()
        if fore_low not in {"qiang", "q"} and not fore_low.startswith("qiang "):
            continue
        aff_all = " | ".join(a["affs"]).lower()
        has_sii = "shanghai institute of immunology" in aff_all
        has_sjtu = ("shanghai jiao tong university" in aff_all) or ("shanghai jiaotong university" in aff_all) or ("sjtu" in aff_all)
        has_imm = ("immunology" in aff_all) or ("systems medicine for cancer" in aff_all) or ("school of medicine" in aff_all) or ("ruijin" in aff_all)
        unrelated = any(k in aff_all for k in [
            "mechanical", "computer", "electronic", "civil engineering", "materials",
            "naval", "ocean", "physics", "chemistry", "aerospace", "agriculture", "environmental"
        ])
        matched_by = None
        if has_grant:
            matched_by = "GRANT_82225020"
        elif has_sii:
            matched_by = "SHANGHAI_INST_IMMUNOLOGY"
        elif has_sjtu and has_imm and not unrelated:
            matched_by = "SJTU_MED_IMMUNOLOGY"
        if matched_by:
            return {
                "matched_by": matched_by,
                "author_idx": a["idx"],
                "n_authors": n_au,
                "is_senior_pos": (a["idx"] >= n_au - 2),
                "pi_name_xml": f"{a['fore']} {a['last']}",
                "pi_aff": aff_all[:240],
                "pi_ids": a["ids"],
            }
    return None

def match_dawang_zhou(rec: dict):
    """Strict disambiguation for Dawang Zhou (周大旺), State Key Laboratory of Cellular Stress Biology,
    School of Life Sciences, Xiamen University, Grant 81925016."""
    authors = rec["authors"]
    n_au = len(authors)
    has_grant = any("81925016" in g for g in rec["grants"])
    for a in authors:
        if a["last"].lower() != "zhou":
            continue
        fore_low = a["fore"].lower().replace("-", "").replace(" ", "").strip()
        if fore_low not in {"dawang", "d"}:
            continue
        aff_all = " | ".join(a["affs"]).lower()
        has_xmu = ("xiamen university" in aff_all) or ("xiamen univ" in aff_all)
        has_sklcsb = ("cellular stress biology" in aff_all) or ("cell signaling network" in aff_all) or ("school of life sciences" in aff_all)
        matched_by = None
        if has_grant:
            matched_by = "GRANT_81925016"
        elif fore_low == "dawang" and (has_xmu or has_sklcsb or "a*star" in aff_all or "astar" in aff_all or "xiang'an" in aff_all):
            matched_by = "DAWANG_ZHOU_XMU"
        elif fore_low == "d" and has_xmu and has_sklcsb:
            matched_by = "D_ZHOU_XMU_SKLCSB"
        if matched_by:
            return {
                "matched_by": matched_by,
                "author_idx": a["idx"],
                "n_authors": n_au,
                "is_senior_pos": (a["idx"] >= n_au - 2),
                "pi_name_xml": f"{a['fore']} {a['last']}",
                "pi_aff": aff_all[:240],
                "pi_ids": a["ids"],
            }
    return None

def match_jiawei_wang(rec: dict):
    """Strict disambiguation for Jia-Wei Wang (王佳伟), CAS CEMPS / SIPPE / National Key Lab of Plant Molecular Genetics,
    Grant 32025020."""
    authors = rec["authors"]
    n_au = len(authors)
    has_grant = any("32025020" in g for g in rec["grants"])
    for a in authors:
        if a["last"].lower() != "wang":
            continue
        fore_low = a["fore"].lower().replace("-", "").replace(" ", "").strip()
        if fore_low not in {"jiawei", "jw"}:
            continue
        aff_all = " | ".join(a["affs"]).lower()
        has_cemps = any(k in aff_all for k in [
            "molecular plant sciences", "plant physiology and ecology",
            "plant molecular genetics", "plant carbon capture",
            "new cornerstone", "shanghaitech"
        ])
        matched_by = None
        if has_grant:
            matched_by = "GRANT_32025020"
        elif fore_low == "jiawei" and has_cemps:
            matched_by = "JIAWEI_WANG_CEMPS"
        elif fore_low == "jw" and any(k in aff_all for k in ["molecular plant sciences", "plant physiology and ecology", "plant molecular genetics"]):
            matched_by = "JW_WANG_CEMPS"
        if matched_by:
            return {
                "matched_by": matched_by,
                "author_idx": a["idx"],
                "n_authors": n_au,
                "is_senior_pos": (a["idx"] >= n_au - 2),
                "pi_name_xml": f"{a['fore']} {a['last']}",
                "pi_aff": aff_all[:240],
                "pi_ids": a["ids"],
            }
    return None

LAB_CONFIGS = [
    {
        "lab_id": "C41_L1_JieZhang_XMU",
        "pi_name": "Jie Zhang (张杰)",
        "grant": "81925010",
        "affiliation": "Institute of Neuroscience, School of Medicine, Xiamen University",
        "seed_pmcids": ["PMC10019680", "PMC12233908"],
        "queries": [
            '0000-0003-1040-5848[auid] AND 2016:2026[dp]',
            '81925010[gr] AND 2016:2026[dp]',
            '("Zhang J"[au] OR "Zhang Jie"[au]) AND ("Institute of Neuroscience"[ad] OR "Neurodegenerative Disease"[ad]) AND ("Xiamen University"[ad] OR "Xiamen Univ"[ad] OR "Fujian Medical University"[ad]) AND 2016:2026[dp]',
            '("Zhang J"[au] OR "Zhang Jie"[au]) AND ("School of Medicine"[ad] OR "College of Medicine"[ad]) AND ("Xiamen University"[ad] OR "Xiamen Univ"[ad]) AND (Alzheimer*[tiab] OR neuro*[tiab] OR brain[tiab] OR microgli*[tiab] OR menin[tiab] OR Men1[tiab] OR Gnb5[tiab] OR tau[tiab] OR depress*[tiab] OR synap*[tiab] OR astrocyte*[tiab]) AND 2016:2026[dp]',
        ],
        "matcher": match_jie_zhang,
    },
    {
        "lab_id": "C41_L2_QiangZou_SJTU",
        "pi_name": "Qiang Zou (邹强)",
        "grant": "82225020",
        "affiliation": "Shanghai Institute of Immunology, SJTU School of Medicine",
        "seed_pmcids": ["PMC10688989"],
        "queries": [
            '82225020[gr] AND 2016:2026[dp]',
            '("Zou Q"[au] OR "Zou Qiang"[au]) AND ("Shanghai Institute of Immunology"[ad] OR "Shanghai Jiao Tong University"[ad] OR "Shanghai Jiaotong University"[ad]) AND 2016:2026[dp]',
        ],
        "matcher": match_qiang_zou,
    },
    {
        "lab_id": "C41_L3_DawangZhou_XMU",
        "pi_name": "Dawang Zhou (周大旺)",
        "grant": "81925016",
        "affiliation": "School of Life Sciences, Xiamen University",
        "seed_pmcids": ["PMC10575737"],
        "queries": [
            '81925016[gr] AND 2016:2026[dp]',
            '("Zhou D"[au] OR "Zhou Dawang"[au]) AND ("Xiamen University"[ad] OR "Xiamen Univ"[ad] OR "Cellular Stress Biology"[ad]) AND 2016:2026[dp]',
        ],
        "matcher": match_dawang_zhou,
    },
    {
        "lab_id": "C41_L4_JiaWeiWang_CEMPS",
        "pi_name": "Jia-Wei Wang (王佳伟)",
        "grant": "32025020",
        "affiliation": "CAS Center for Excellence in Molecular Plant Sciences (CEMPS)",
        "seed_pmcids": ["PMC10801921"],
        "queries": [
            '32025020[gr] AND 2016:2026[dp]',
            '("Wang JW"[au] OR "Wang Jia-Wei"[au] OR "Wang Jiawei"[au]) AND ("Molecular Plant Sciences"[ad] OR "Plant Physiology and Ecology"[ad] OR "Plant Molecular Genetics"[ad] OR "ShanghaiTech"[ad] OR "New Cornerstone"[ad]) AND 2016:2026[dp]',
        ],
        "matcher": match_jiawei_wang,
    },
]

def run_part1(rw_doi, rw_pmid):
    print("\n================ PART 1: CLUSTER C41 DISCOVERY ================")
    part1_out = {}
    all_part1_pmcids = set()
    all_part1_pmids = set()

    for cfg in LAB_CONFIGS:
        cand_pmids = set()
        for q in cfg["queries"]:
            ids = esearch_pmids(q, retmax=1000)
            print(f"  [{cfg['lab_id']}] query -> {len(ids)} hits | {q[:75]}")
            cand_pmids.update(ids)
        recs = efetch_pubmed_batch(sorted(cand_pmids))
        confirmed = []
        excluded_seeds = []
        rejected_nonmatch = 0
        rejected_nonresearch = 0
        rw_hits = []
        errata_hits = []

        for r in recs:
            m = cfg["matcher"](r)
            if not m:
                rejected_nonmatch += 1
                continue
            rw = check_rw(r, rw_doi, rw_pmid)
            r["pi_match"] = m
            r["rw_hit"] = rw
            r["is_research"] = is_research_article(r)
            r["lab_id"] = cfg["lab_id"]

            if r["pmid"] in SEED_PMIDS or r["pmcid"] in SEED_PMCIDS:
                excluded_seeds.append({
                    "pmid": r["pmid"], "pmcid": r["pmcid"], "journal": r["medline_ta"], "year": r["year"], "title": r["title"]
                })
                continue

            # Track RW & errata across ALL matched lab papers (including corrections/errata!)
            if rw:
                rw_hits.append({"pmid": r["pmid"], "pmcid": r["pmcid"], "doi": r["doi"], "journal": r["medline_ta"], "year": r["year"], "title": r["title"], "rw": rw})
            if r["comments_corrections"] or "Published Erratum" in r["pub_types"] or "Retracted Publication" in r["pub_types"]:
                errata_hits.append({
                    "pmid": r["pmid"], "pmcid": r["pmcid"], "doi": r["doi"], "journal": r["medline_ta"],
                    "year": r["year"], "pub_types": r["pub_types"], "cc": r["comments_corrections"], "title": r["title"]
                })

            if not r["is_research"]:
                rejected_nonresearch += 1
                continue

            # Strip full author list to keep metadata compact (keep count + last 3)
            r_compact = {k: v for k, v in r.items() if k != "authors"}
            r_compact["n_authors"] = len(r["authors"])
            r_compact["last_authors"] = [f"{a['fore']} {a['last']}" for a in r["authors"][-3:]]
            confirmed.append(r_compact)
            if r["pmcid"]:
                all_part1_pmcids.add(r["pmcid"])
            all_part1_pmids.add(r["pmid"])

        with_pmcid = sum(1 for x in confirmed if x["pmcid"])
        senior_cnt = sum(1 for x in confirmed if x["pi_match"]["is_senior_pos"])
        print(f"  => [{cfg['lab_id']}] raw={len(recs)} | disambiguated_research={len(confirmed)} (senior_pos={senior_cnt}, with_PMCID={with_pmcid}) | excluded_seeds={len(excluded_seeds)} | nonmatch={rejected_nonmatch} | nonresearch={rejected_nonresearch} | RW={len(rw_hits)} | Errata/CC={len(errata_hits)}")
        part1_out[cfg["lab_id"]] = {
            "meta": {k: v for k, v in cfg.items() if k != "matcher"},
            "total_disambiguated_research": len(confirmed),
            "senior_pos_count": senior_cnt,
            "with_pmcid_count": with_pmcid,
            "excluded_seeds": excluded_seeds,
            "rw_hits": rw_hits,
            "errata_hits": errata_hits,
            "papers": sorted(confirmed, key=lambda x: (x["year"], x["pmid"]), reverse=True),
        }

    (BASE / "metadata/part1_c41_papers.json").write_text(
        json.dumps(part1_out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return part1_out, all_part1_pmcids

# ============================================================
# PART 2: JCI & PLOS BIOLOGY WAVE-3 CHINESE SWEEP (2020-2026)
# ============================================================
def run_part2(rw_doi, rw_pmid, part1_pmcids):
    print("\n================ PART 2: JCI & PLOS BIOLOGY WAVE-3 DISCOVERY ================")
    part2_out = {}
    for jkey, query in [
        ("JCI", '"J Clin Invest"[ta] AND China[ad] AND 2020:2026[dp]'),
        ("PLOS_Biology", '"PLoS Biol"[ta] AND China[ad] AND 2020:2026[dp]'),
    ]:
        pmids = esearch_pmids(query, retmax=2000)
        print(f"  [{jkey}] PubMed hits (2020-2026, China[ad]): {len(pmids)}")
        recs = efetch_pubmed_batch(pmids)

        kept = []
        stats = Counter()
        for r in recs:
            stats["total_raw"] += 1
            if not is_research_article(r):
                stats["non_research"] += 1
                continue
            pmcid = r["pmcid"]
            if not pmcid:
                stats["no_pmcid"] += 1
                continue
            if pmcid in PRIOR_PMCIDS or pmcid in SEED_PMCIDS:
                stats["excluded_prior_sweep"] += 1
                continue
            if pmcid in part1_pmcids:
                stats["excluded_in_part1"] += 1
                continue
            rw = check_rw(r, rw_doi, rw_pmid)
            if rw:
                stats["excluded_rw_flagged"] += 1
                continue
            # Also skip if PubMed CommentsCorrections says RetractionIn or ExpressionOfConcernIn
            if any(c["type"] in {"RetractionIn", "ExpressionOfConcernIn"} for c in r["comments_corrections"]):
                stats["excluded_pubmed_retracted"] += 1
                continue

            # Confirm at least one senior/corresponding/first author has China affiliation
            aff_texts = [" ".join(a["affs"]).lower() for a in r["authors"]]
            china_last = any("china" in t for t in aff_texts[-2:]) if aff_texts else False
            china_first = any("china" in t for t in aff_texts[:2]) if aff_texts else False
            if not (china_last or china_first):
                stats["excluded_minor_china_coauthor"] += 1
                continue

            # Detect NSFC Jieqing grant if present in PubMed grants
            jq_grants = [g for g in r["grants"] if re.match(r"^[38](1[5-9]|2[0-6])25\d{3}$", g.strip())]
            r_compact = {k: v for k, v in r.items() if k != "authors"}
            r_compact["n_authors"] = len(r["authors"])
            r_compact["last_authors"] = [f"{a['fore']} {a['last']}" for a in r["authors"][-3:]]
            r_compact["last_aff"] = " | ".join(r["authors"][-1]["affs"])[:220] if r["authors"] else ""
            r_compact["china_last"] = china_last
            r_compact["jieqing_grants"] = jq_grants
            kept.append(r_compact)
            stats["eligible_untouched_unflagged"] += 1

        print(f"  => [{jkey}] stats: {dict(stats)}")
        part2_out[jkey] = {
            "stats": dict(stats),
            "papers": sorted(kept, key=lambda x: (1 if x["china_last"] else 0, x["year"], x["pmid"]), reverse=True),
        }

    (BASE / "metadata/part2_jci_plosb_candidates.json").write_text(
        json.dumps(part2_out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return part2_out

if __name__ == "__main__":
    rw_doi, rw_pmid = load_rw_lookup()
    print(f"Loaded RW SQLite: {len(rw_doi)} DOIs, {len(rw_pmid)} PMIDs | Prior exclusions: {len(PRIOR_PMCIDS)} PMCIDs")
    p1, p1_pmcids = run_part1(rw_doi, rw_pmid)
    p2 = run_part2(rw_doi, rw_pmid, p1_pmcids)
    print("\nDONE Step 1!")

#!/usr/bin/env python3
"""
Cluster C166 Cohort Harvester (NCBI E-utilities, polite 0.4s backoff, zero EuropePMC 503s).

Arm 1 (Ring-1 Escalation of C157's 3 Explosive 2026 Nat Commun L1 Hubs, 2018-2026):
  - C166_A1_HNMU_GuoQiangChen: Guo-Qiang Chen (HNMU / SJTU School of Medicine / Ruijin Hematology)
    STRICT HOMONYM DISAMBIGUATION: HARD EXCLUDE Tsinghua University PHB/PHA/synthetic biology lab!
  - C166_A2_GZMU_KekeWu: Keke Wu (GZMU / Guangzhou Medical University)
  - C166_A3_ZMU_TingHuaWang: Ting-Hua Wang (ZMU / Kunming Medical University / SCU West China)

Arm 2 (Top-2 National TCM Flagship Hospitals Ring-3 Baselines, 2021-2026, 1 paper / distinct primary-last PI, target 20 each):
  - C166_B1_GDPHCM: Guangdong Provincial Hospital of Chinese Medicine (广东省中医院)
  - C166_B2_JSPHCM: Jiangsu Province Hospital of Chinese Medicine (江苏省中医院)

Zero overlap programmatically enforced against exclusion_set_C166.json
(all C157 hits + live_unique_l1_papers_master.csv + audit.science findings_all_dedup.csv + 182 verified CSVs).
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(os.path.expanduser("~/audit_C166"))
BASE.mkdir(parents=True, exist_ok=True)
EXCLUSION_PATH = BASE / "exclusion_set_C166.json"
OUT_COHORTS = BASE / "cohorts_C166.json"

UA = "ScientificIntegrityAudit/C166 (contact: research-audit@example.org)"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

# Explicit seed DOIs/PMIDs/PMCIDs from C157 to guarantee exclusion
HARD_SEEDS_DOI = {
    "10.1038/s41467-026-73951-y",
    "10.1038/s41467-026-72468-8",
    "10.1038/s41467-026-69636-1",
    "10.1038/s41388-026-03714-y",
    "10.1038/s41388-026-03983-7",
    "10.1038/s41598-026-49634-5",
    "10.1038/s41598-026-55196-3",
    "10.1038/s42003-026-09960-w",
}
HARD_SEEDS_PMID = {"42270615", "42045197", "41813659", "41832266", "42839019", "42045304", "42230926", "41933055"}
HARD_SEEDS_PMC = {"PMC13402708", "PMC13332157", "PMC13111594", "PMC13033448", "PMC13731137", "PMC13287578", "PMC13470208", "PMC13096404"}

# Journals known to host rich OA Source Data .xlsx/.zip on Springer-Nature/PLOS/eLife/BMC
HIGH_EXCEL_JOURNALS = [
    "Nature Communications", "Communications Biology", "Communications Medicine",
    "Communications Chemistry", "Communications Materials", "Scientific Reports",
    "Oncogene", "Cell Death & Disease", "Cell Death and Differentiation",
    "Signal Transduction and Targeted Therapy", "Molecular Cancer", "Cell Discovery",
    "Bone Research", "Experimental & Molecular Medicine", "Leukemia", "Blood Cancer Journal",
    "Nature Cancer", "Nature Medicine", "Nature Cell Biology", "Nature Immunology",
    "Nature Neuroscience", "Nature Aging", "Nature Metabolism", "Nature Biomedical Engineering",
    "Nature Structural & Molecular Biology", "Nature Chemical Biology", "Nature Genetics",
    "Nature Microbiology", "Nature", "PLoS Biology", "eLife",
    "Journal of Experimental & Clinical Cancer Research", "Journal of Hematology & Oncology",
    "Journal of Translational Medicine", "Chinese Medicine", "Phytomedicine",
    "BMC Medicine", "BMC Biology", "BMC Cancer", "Molecular Neurodegeneration",
    "NPJ Precision Oncology", "NPJ Aging", "NPJ Digital Medicine", "Cell Reports",
    "Cell Research", "Clinical and Translational Medicine", "Theranostics",
    "Acta Pharmaceutica Sinica B", "Redox Biology", "Advanced Science",
    "Molecular Psychiatry", "Translational Psychiatry", "Brain, Behavior, and Immunity",
    "Neural Regeneration Research", "Cell Proliferation", "Journal of Nanobiotechnology",
    "International Journal of Biological Sciences", "Cell & Bioscience",
    "Molecular Therapy", "Cancer Communications", "Hepatology Communications",
]

HIGH_EXCEL_FILTER = (
    '("Nature Communications"[Journal] OR "Communications Biology"[Journal] '
    'OR "Communications Medicine"[Journal] OR "Scientific Reports"[Journal] '
    'OR "Oncogene"[Journal] OR "Cell Death & Disease"[Journal] '
    'OR "Cell Death and Differentiation"[Journal] '
    'OR "Signal Transduction and Targeted Therapy"[Journal] '
    'OR "Molecular Cancer"[Journal] OR "Cell Discovery"[Journal] '
    'OR "Bone Research"[Journal] OR "Leukemia"[Journal] '
    'OR "Blood Cancer Journal"[Journal] OR "Nature Medicine"[Journal] '
    'OR "Nature Cancer"[Journal] OR "Nature Cell Biology"[Journal] '
    'OR "Nature Immunology"[Journal] OR "Nature Neuroscience"[Journal] '
    'OR "Nature Metabolism"[Journal] OR "Nature Aging"[Journal] '
    'OR "Nature Biomedical Engineering"[Journal] OR "Nature Chemical Biology"[Journal] '
    'OR "PLoS Biology"[Journal] OR "eLife"[Journal] '
    'OR "Journal of Experimental & Clinical Cancer Research"[Journal] '
    'OR "Journal of Hematology & Oncology"[Journal] '
    'OR "Journal of Translational Medicine"[Journal] '
    'OR "Chinese Medicine"[Journal] OR "BMC Medicine"[Journal] '
    'OR "BMC Biology"[Journal] OR "BMC Cancer"[Journal] '
    'OR "Experimental & Molecular Medicine"[Journal] '
    'OR "Molecular Neurodegeneration"[Journal] OR "Cell & Bioscience"[Journal] '
    'OR "Journal of Nanobiotechnology"[Journal] OR "npj"[Journal] '
    'OR "Cell Research"[Journal] OR "Nature"[Journal] '
    'OR "Molecular Psychiatry"[Journal] OR "Translational Psychiatry"[Journal] '
    'OR "Communications Chemistry"[Journal] OR "Communications Materials"[Journal])'
)

def load_exclusions():
    dois, pmids, pmcs = set(HARD_SEEDS_DOI), set(HARD_SEEDS_PMID), set(HARD_SEEDS_PMC)
    if EXCLUSION_PATH.exists():
        d = json.loads(EXCLUSION_PATH.read_text(encoding="utf-8"))
        dois.update(x.lower().strip() for x in d.get("dois", []))
        pmids.update(str(x).strip() for x in d.get("pmids", []))
        pmcs.update(str(x).upper().strip() for x in d.get("pmcids", []))
    return dois, pmids, pmcs

def http_get(url, retries=4):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except Exception as e:
            if i == retries - 1:
                raise
            time.sleep(1.5 * (i + 1))

def esearch_pubmed(term, retmax=300):
    params = urllib.parse.urlencode({
        "db": "pubmed",
        "term": term,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub+date",
    })
    url = f"{EUTILS}/esearch.fcgi?{params}"
    time.sleep(0.45)
    data = json.loads(http_get(url).decode("utf-8", "ignore"))
    res = data.get("esearchresult", {})
    return res.get("idlist", []), int(res.get("count", 0))

def efetch_pubmed_xml(pmids, batch=80):
    records = []
    for i in range(0, len(pmids), batch):
        chunk = pmids[i:i+batch]
        params = urllib.parse.urlencode({
            "db": "pubmed",
            "id": ",".join(chunk),
            "retmode": "xml",
        })
        url = f"{EUTILS}/efetch.fcgi?{params}"
        time.sleep(0.45)
        raw = http_get(url)
        root = ET.fromstring(raw)
        for art in root.findall(".//PubmedArticle"):
            rec = parse_pubmed_article(art)
            if rec:
                records.append(rec)
    return records

def text_of(el):
    return "".join(el.itertext()).strip() if el is not None else ""

def parse_pubmed_article(art):
    pmid = text_of(art.find(".//MedlineCitation/PMID"))
    if not pmid:
        return None
    title = text_of(art.find(".//Article/ArticleTitle"))
    journal = text_of(art.find(".//Journal/Title")) or text_of(art.find(".//Journal/ISOAbbreviation"))
    year = (
        text_of(art.find(".//Journal/JournalIssue/PubDate/Year"))
        or text_of(art.find(".//ArticleDate/Year"))
        or text_of(art.find(".//Journal/JournalIssue/PubDate/MedlineDate"))[:4]
    )
    abstract = " ".join(text_of(a) for a in art.findall(".//Abstract/AbstractText"))
    doi = ""
    pmcid = ""
    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
        t = aid.attrib.get("IdType", "").lower()
        val = text_of(aid)
        if t == "doi":
            doi = val.lower().strip()
        elif t == "pmc":
            pmcid = val.upper().strip()
            if pmcid and not pmcid.startswith("PMC"):
                pmcid = "PMC" + pmcid

    # Publication types (exclude retracted / erratum / comment / editorial)
    pub_types = [text_of(pt).lower() for pt in art.findall(".//PublicationTypeList/PublicationType")]
    if any(x in " ".join(pub_types) for x in ["retracted publication", "retraction of publication", "published erratum", "expression of concern"]):
        return None

    authors = []
    for a in art.findall(".//AuthorList/Author"):
        last = text_of(a.find("LastName"))
        fore = text_of(a.find("ForeName"))
        init = text_of(a.find("Initials"))
        affs = [text_of(af) for af in a.findall("AffiliationInfo/Affiliation")]
        if last:
            authors.append({
                "last": last,
                "fore": fore,
                "initials": init,
                "full": f"{fore} {last}".strip(),
                "affs": affs,
                "aff_text": " | ".join(affs),
            })

    return {
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "year": year,
        "journal": journal,
        "title": title,
        "abstract": abstract[:1500],
        "authors": authors,
        "pub_types": pub_types,
    }

def norm_name(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())

def match_guoqiang_chen_medical(rec):
    """
    STRICT homonym disambiguation for Academician Guo-Qiang Chen (HNMU / SJTU School of Medicine / Ruijin).
    Returns (is_match, role, matched_aff, reject_reason)
    """
    # Check ALL authors for Tsinghua / PHA / PHB / Halomonas hard-reject signals
    all_affs = " ".join(a["aff_text"] for a in rec["authors"]).lower()
    title_abs = (rec["title"] + " " + rec["abstract"]).lower()

    # Check if Guo-Qiang Chen is an author
    matched_idx = None
    matched_auth = None
    for idx, a in enumerate(rec["authors"]):
        ln = norm_name(a["last"])
        fn = norm_name(a["fore"])
        if ln == "chen" and fn in ("guoqiang", "guoq"):
            matched_idx = idx
            matched_auth = a
            break
    if matched_auth is None:
        return False, "", "", "author_not_found"

    a_aff = matched_auth["aff_text"].lower()
    # HARD REJECT Tsinghua polymer/synthetic biology homonym!
    tsinghua_kws = ["tsinghua", "polyhydroxyalkanoate", "polyhydroxybutyrate", "halomonas", "pha ", "phb ", "synthetic biology and biotechnology", "school of life sciences, tsinghua", "center for synthetic and systems biology"]
    if any(k in a_aff for k in ["tsinghua", "beijing"]):
        return False, "", a_aff[:120], "REJECT_TSINGHUA_BEIJING_HOMONYM"
    if "tsinghua" in all_affs and any(k in title_abs for k in ["polyhydroxy", "halomonas", "pha", "phb", "biopolymer", "bioplastic", "fermentation"]):
        return False, "", a_aff[:120], "REJECT_TSINGHUA_POLYMER_HOMONYM"
    if any(k in title_abs for k in ["polyhydroxyalkanoate", "polyhydroxybutyrate", "halomonas bluephagenesis", "halomonas td", "bioplastic"]):
        return False, "", a_aff[:120], "REJECT_PHA_PHB_TOPIC"

    # REQUIRE explicit HNMU / SJTU-SM / Ruijin / Hainan Medical / Shanghai Hematology affiliation on Guo-Qiang Chen himself!
    med_kws = [
        "shanghai jiao tong university school of medicine",
        "shanghai jiaotong university school of medicine",
        "hainan medical university",
        "hainan academy of medical sciences",
        "ruijin hospital",
        "key laboratory of cell differentiation and apoptosis",
        "pathophysiology",
        "state key laboratory of systems medicine for cancer",
        "shanghai institute of hematology",
        "shanghai general hospital",
        "renji hospital",
        "xinhua hospital",
        "ninth people's hospital",
        "shanghai children's medical center",
        "tongji university school of medicine",
        "chinese academy of sciences" if "shanghai" in a_aff and "leukemia" in title_abs else "___nomatch___",
    ]
    if not any(k in a_aff for k in med_kws):
        return False, "", a_aff[:120], "REJECT_NON_MED_AFF"

    n = len(rec["authors"])
    if matched_idx == n - 1:
        role = "last"
    elif matched_idx >= max(0, n - 3):
        role = "senior_near_last"
    elif matched_idx == 0:
        role = "first"
    else:
        role = "middle"
    return True, role, matched_auth["aff_text"][:200], ""

def match_keke_wu_gzmu(rec):
    matched_idx = None
    matched_auth = None
    for idx, a in enumerate(rec["authors"]):
        if norm_name(a["last"]) == "wu" and norm_name(a["fore"]) in ("keke", "kk"):
            matched_idx = idx
            matched_auth = a
            break
    if matched_auth is None:
        return False, "", "", "author_not_found"
    a_aff = matched_auth["aff_text"].lower()
    if not any(k in a_aff for k in ["guangzhou medical", "gzmu", "affiliated hospital of guangzhou medical"]):
        # Also allow if all_affs has guangzhou medical and Keke Wu has no conflicting aff
        if a_aff.strip():
            return False, "", a_aff[:120], "REJECT_NON_GZMU_AFF"
        if "guangzhou medical" not in " ".join(a["aff_text"].lower() for a in rec["authors"]):
            return False, "", "", "REJECT_NON_GZMU_AFF"
    n = len(rec["authors"])
    role = "last" if matched_idx == n - 1 else ("senior_near_last" if matched_idx >= max(0, n - 3) else ("first" if matched_idx == 0 else "middle"))
    return True, role, matched_auth["aff_text"][:200], ""

def match_tinghua_wang(rec):
    matched_idx = None
    matched_auth = None
    for idx, a in enumerate(rec["authors"]):
        if norm_name(a["last"]) == "wang" and norm_name(a["fore"]) in ("tinghua", "tingh"):
            matched_idx = idx
            matched_auth = a
            break
    if matched_auth is None:
        return False, "", "", "author_not_found"
    a_aff = matched_auth["aff_text"].lower()
    ok_affs = ["zunyi medical", "kunming medical", "west china", "sichuan university", "institute of neuroscience"]
    if not any(k in a_aff for k in ok_affs):
        return False, "", a_aff[:120], "REJECT_NON_ZMU_KMU_SCU_AFF"
    n = len(rec["authors"])
    role = "last" if matched_idx == n - 1 else ("senior_near_last" if matched_idx >= max(0, n - 3) else ("first" if matched_idx == 0 else "middle"))
    return True, role, matched_auth["aff_text"][:200], ""

def is_springer_or_high_excel(rec):
    j = rec["journal"].lower()
    doi = rec["doi"].lower()
    if doi.startswith("10.1038/") or doi.startswith("10.1186/") or doi.startswith("10.1371/journal.pbio") or doi.startswith("10.7554/elife"):
        return True
    return any(hj.lower() in j for hj in HIGH_EXCEL_JOURNALS)

def priority_score(rec):
    doi = rec["doi"].lower()
    j = rec["journal"].lower()
    yr = int(rec["year"]) if rec["year"].isdigit() else 2020
    s = 0
    if "nature communications" in j or "10.1038/s41467" in doi: s += 100
    elif "communications biology" in j or "10.1038/s42003" in doi: s += 95
    elif "communications medicine" in j or "10.1038/s43856" in doi: s += 95
    elif "10.1038/" in doi and "s41598" not in doi: s += 90
    elif "s41598" in doi: s += 70
    elif "10.1186/" in doi: s += 65
    elif "10.7554/elife" in doi or "10.1371/journal.pbio" in doi: s += 80
    elif is_springer_or_high_excel(rec): s += 50
    s += (yr - 2017) * 2
    if rec.get("author_role") == "last": s += 10
    return s

def main():
    ex_dois, ex_pmids, ex_pmcs = load_exclusions()
    print(f"Loaded exclusions: {len(ex_dois)} DOIs, {len(ex_pmids)} PMIDs, {len(ex_pmcs)} PMCIDs")

    def is_excluded(rec):
        if rec["pmid"] in ex_pmids: return True
        if rec["pmcid"] and rec["pmcid"].upper() in ex_pmcs: return True
        if rec["doi"] and rec["doi"].lower() in ex_dois: return True
        return False

    out = {"meta": {"exclusions_loaded": {"dois": len(ex_dois), "pmids": len(ex_pmids), "pmcids": len(ex_pmcs)}}, "hubs": {}}

    # ============================================================
    # ARM 1: RING-1 ESCALATION OF C157'S 3 NEW 2026 NAT COMMUN HUBS
    # ============================================================
    # 1A: Guo-Qiang Chen (HNMU / SJTU-SM)
    q_gq = (
        '("Guo-Qiang Chen"[Author] OR "Guoqiang Chen"[Author] OR "Chen, Guo-Qiang"[FAU] OR "Chen, Guoqiang"[FAU]) '
        'AND ("Shanghai Jiao Tong University School of Medicine"[Affiliation] OR "Hainan Medical University"[Affiliation] '
        'OR "Hainan Academy of Medical Sciences"[Affiliation] OR "Ruijin Hospital"[Affiliation] '
        'OR "Cell Differentiation and Apoptosis"[Affiliation] OR "Shanghai Institute of Hematology"[Affiliation]) '
        'AND "pubmed pmc"[Filter] AND ("2018/01/01"[PDAT] : "2026/12/31"[PDAT])'
    )
    pmids_gq, cnt_gq = esearch_pubmed(q_gq, retmax=300)
    print(f"[A1 Guo-Qiang Chen] esearch total={cnt_gq}, fetched={len(pmids_gq)}")
    # Also run a Tsinghua count query for transparent disambiguation documentation!
    q_gq_tsinghua = (
        '("Guo-Qiang Chen"[Author] OR "Guoqiang Chen"[Author]) AND "Tsinghua"[Affiliation] '
        'AND "pubmed pmc"[Filter] AND ("2018/01/01"[PDAT] : "2026/12/31"[PDAT])'
    )
    _, cnt_tsinghua = esearch_pubmed(q_gq_tsinghua, retmax=5)
    print(f"[A1 Homonym check] Tsinghua Guo-Qiang Chen total in PMC 2018-2026 = {cnt_tsinghua} (EXCLUDED!)")

    recs_gq = efetch_pubmed_xml(pmids_gq)
    gq_kept, gq_rejected, gq_excluded = [], [], 0
    for r in recs_gq:
        if not r["pmcid"]:
            continue
        ok, role, aff, reason = match_guoqiang_chen_medical(r)
        if not ok:
            gq_rejected.append({"pmid": r["pmid"], "doi": r["doi"], "reason": reason, "aff": aff})
            continue
        if is_excluded(r):
            gq_excluded += 1
            continue
        r["author_role"] = role
        r["matched_aff"] = aff
        r["pi_name"] = "Guo-Qiang Chen"
        r["institution"] = "HNMU / SJTU School of Medicine"
        r["hub"] = "C166_A1_HNMU_GuoQiangChen"
        r["priority"] = priority_score(r)
        gq_kept.append(r)

    gq_kept.sort(key=lambda x: (-x["priority"], x["pmid"]))
    # Prefer high-Excel/Springer Nature journals for deep Source Data scanning (cap 50)
    gq_selected = gq_kept[:50]
    print(f"  -> A1 kept={len(gq_kept)} (excluded_prior={gq_excluded}, rejected_homonym={len(gq_rejected)}), selected={len(gq_selected)}")
    # Breakdown by rejection reason
    rej_reasons = {}
    for x in gq_rejected:
        rej_reasons[x["reason"]] = rej_reasons.get(x["reason"], 0) + 1
    out["hubs"]["C166_A1_HNMU_GuoQiangChen"] = {
        "arm": "Arm 1 (Ring-1)",
        "pi_name": "Guo-Qiang Chen",
        "institution": "Hainan Medical University (HNMU) / SJTU School of Medicine",
        "esearch_total": cnt_gq,
        "tsinghua_homonym_pmc_2018_2026": cnt_tsinghua,
        "rejected_reasons": rej_reasons,
        "excluded_prior": gq_excluded,
        "total_clean_verified_candidates": len(gq_kept),
        "papers": gq_selected,
    }

    # 1B: Keke Wu (GZMU)
    q_kw = (
        '("Keke Wu"[Author] OR "Wu, Keke"[FAU]) '
        'AND ("Guangzhou Medical University"[Affiliation] OR "GZMU"[Affiliation]) '
        'AND "pubmed pmc"[Filter] AND ("2018/01/01"[PDAT] : "2026/12/31"[PDAT])'
    )
    pmids_kw, cnt_kw = esearch_pubmed(q_kw, retmax=200)
    print(f"[A2 Keke Wu] esearch total={cnt_kw}, fetched={len(pmids_kw)}")
    recs_kw = efetch_pubmed_xml(pmids_kw)
    kw_kept, kw_rejected, kw_excluded = [], [], 0
    for r in recs_kw:
        if not r["pmcid"]:
            continue
        ok, role, aff, reason = match_keke_wu_gzmu(r)
        if not ok:
            kw_rejected.append({"pmid": r["pmid"], "reason": reason})
            continue
        if is_excluded(r):
            kw_excluded += 1
            continue
        r["author_role"] = role
        r["matched_aff"] = aff
        r["pi_name"] = "Keke Wu"
        r["institution"] = "Guangzhou Medical University (GZMU)"
        r["hub"] = "C166_A2_GZMU_KekeWu"
        r["priority"] = priority_score(r)
        kw_kept.append(r)
    kw_kept.sort(key=lambda x: (-x["priority"], x["pmid"]))
    kw_selected = kw_kept[:50]
    print(f"  -> A2 kept={len(kw_kept)} (excluded_prior={kw_excluded}, rejected={len(kw_rejected)}), selected={len(kw_selected)}")
    out["hubs"]["C166_A2_GZMU_KekeWu"] = {
        "arm": "Arm 1 (Ring-1)",
        "pi_name": "Keke Wu",
        "institution": "Guangzhou Medical University (GZMU)",
        "esearch_total": cnt_kw,
        "excluded_prior": kw_excluded,
        "total_clean_verified_candidates": len(kw_kept),
        "papers": kw_selected,
    }

    # 1C: Ting-Hua Wang (ZMU / Kunming Medical University / SCU West China)
    q_tw = (
        '("Ting-Hua Wang"[Author] OR "Tinghua Wang"[Author] OR "Wang, Ting-Hua"[FAU] OR "Wang, Tinghua"[FAU]) '
        'AND ("Zunyi Medical University"[Affiliation] OR "Kunming Medical University"[Affiliation] '
        'OR "West China Hospital"[Affiliation] OR "Sichuan University"[Affiliation]) '
        'AND "pubmed pmc"[Filter] AND ("2018/01/01"[PDAT] : "2026/12/31"[PDAT])'
    )
    pmids_tw, cnt_tw = esearch_pubmed(q_tw, retmax=300)
    print(f"[A3 Ting-Hua Wang] esearch total={cnt_tw}, fetched={len(pmids_tw)}")
    recs_tw = efetch_pubmed_xml(pmids_tw)
    tw_kept, tw_rejected, tw_excluded = [], [], 0
    for r in recs_tw:
        if not r["pmcid"]:
            continue
        ok, role, aff, reason = match_tinghua_wang(r)
        if not ok:
            tw_rejected.append({"pmid": r["pmid"], "reason": reason})
            continue
        if is_excluded(r):
            tw_excluded += 1
            continue
        r["author_role"] = role
        r["matched_aff"] = aff
        r["pi_name"] = "Ting-Hua Wang"
        r["institution"] = "Zunyi Medical University (ZMU) / KMU / SCU West China"
        r["hub"] = "C166_A3_ZMU_TingHuaWang"
        r["priority"] = priority_score(r)
        tw_kept.append(r)
    tw_kept.sort(key=lambda x: (-x["priority"], x["pmid"]))
    tw_selected = tw_kept[:50]
    print(f"  -> A3 kept={len(tw_kept)} (excluded_prior={tw_excluded}, rejected={len(tw_rejected)}), selected={len(tw_selected)}")
    out["hubs"]["C166_A3_ZMU_TingHuaWang"] = {
        "arm": "Arm 1 (Ring-1)",
        "pi_name": "Ting-Hua Wang",
        "institution": "Zunyi Medical University (ZMU) / KMU / SCU West China",
        "esearch_total": cnt_tw,
        "excluded_prior": tw_excluded,
        "total_clean_verified_candidates": len(tw_kept),
        "papers": tw_selected,
    }

    # ============================================================
    # ARM 2: TOP-2 NATIONAL TCM FLAGSHIP HOSPITALS (RING-3, 1 PAPER / DISTINCT LAST PI)
    # ============================================================
    tcm_configs = [
        (
            "C166_B1_GDPHCM",
            "Guangdong Provincial Hospital of Chinese Medicine",
            '("Guangdong Provincial Hospital of Chinese Medicine"[Affiliation] OR "Guangdong Provincial Hospital of Traditional Chinese Medicine"[Affiliation] OR "Second Affiliated Hospital of Guangzhou University of Chinese Medicine"[Affiliation])',
            ["guangdong provincial hospital of chinese medicine", "guangdong provincial hospital of traditional chinese medicine", "second affiliated hospital of guangzhou university of chinese medicine"],
        ),
        (
            "C166_B2_JSPHCM",
            "Jiangsu Province Hospital of Chinese Medicine",
            '("Jiangsu Province Hospital of Chinese Medicine"[Affiliation] OR "Jiangsu Provincial Hospital of Chinese Medicine"[Affiliation] OR "Affiliated Hospital of Nanjing University of Chinese Medicine"[Affiliation])',
            ["jiangsu province hospital of chinese medicine", "jiangsu provincial hospital of chinese medicine", "affiliated hospital of nanjing university of chinese medicine"],
        ),
    ]

    for hub_id, inst_name, aff_q, match_kws in tcm_configs:
        q = (
            f"{aff_q} AND {HIGH_EXCEL_FILTER} "
            f'AND "pubmed pmc"[Filter] AND ("2021/01/01"[PDAT] : "2026/12/31"[PDAT])'
        )
        pmids, cnt = esearch_pubmed(q, retmax=300)
        print(f"[{hub_id}] esearch high-excel total={cnt}, fetched={len(pmids)}")
        recs = efetch_pubmed_xml(pmids)
        # Filter strictly: last author's PRIMARY affiliation matches the TCM hospital!
        candidates = []
        excl_cnt = 0
        for r in recs:
            if not r["pmcid"] or not r["authors"]:
                continue
            if is_excluded(r):
                excl_cnt += 1
                continue
            last_a = r["authors"][-1]
            if not last_a["affs"]:
                continue
            first_aff = last_a["affs"][0].lower()
            if not any(k in first_aff for k in match_kws):
                continue
            # Also skip "First Affiliated" mismatch for Second Affiliated
            if "second affiliated" in first_aff and "first affiliated" in match_kws[0]:
                continue
            r["author_role"] = "last (Ring-3 PI)"
            r["matched_aff"] = last_a["affs"][0][:200]
            r["pi_name"] = last_a["full"]
            r["pi_key"] = f"{norm_name(last_a['fore'])}_{norm_name(last_a['last'])}"
            r["institution"] = inst_name
            r["hub"] = hub_id
            r["priority"] = priority_score(r)
            candidates.append(r)
        candidates.sort(key=lambda x: (-x["priority"], x["pmid"]))
        # Enforce strict 1 paper / distinct primary-last PI, cap at 20!
        seen_pis = set()
        selected = []
        for r in candidates:
            if r["pi_key"] in seen_pis:
                continue
            seen_pis.add(r["pi_key"])
            selected.append(r)
            if len(selected) >= 20:
                break
        print(f"  -> {hub_id}: primary-last candidates={len(candidates)}, excl_prior={excl_cnt}, distinct-PI selected={len(selected)}")
        out["hubs"][hub_id] = {
            "arm": "Arm 2 (Ring-3 TCM Hospital)",
            "institution": inst_name,
            "esearch_total": cnt,
            "excluded_prior": excl_cnt,
            "primary_last_candidates": len(candidates),
            "distinct_pi_selected": len(selected),
            "papers": selected,
        }

    OUT_COHORTS.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {OUT_COHORTS}")
    total_papers = sum(len(v["papers"]) for v in out["hubs"].values())
    print(f"TOTAL SELECTED PAPERS ACROSS ALL 5 HUBS: {total_papers}")

if __name__ == "__main__":
    main()

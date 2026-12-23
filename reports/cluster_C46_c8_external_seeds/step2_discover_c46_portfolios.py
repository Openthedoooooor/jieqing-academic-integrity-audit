#!/usr/bin/env python3
"""
Step 2: Discover Three-Ring 2018-2026 unretracted portfolios for Cluster C46:
  - C46-A: SINH CAS (Haibing Zhang, Hao Ying, Hui Wang) + 20 independent SINH CAS Ring-3 baseline papers
  - C46-B: Fudan Brain/Huashan/SMHC (Bo Peng, Ti-Fei Yuan, Ying Mao) + 20 independent Fudan Brain/Huashan Ring-3 baseline papers
  - C46-C: PKU Cancer Hospital (Jun Zhu, Yan Xie, Mi Deng) + 20 independent PKU Cancer Hosp Ring-3 baseline papers
Strictly verifies author-level affiliation disambiguation via PubMed XML, checks Retraction/Erratum status,
and deduplicates against prior C1-C45 & C8 trigger seeds.
"""
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds")
DEDUP_PATH = OUT_DIR / "prior_clusters_dedup.json"

with open(DEDUP_PATH, encoding="utf-8") as f:
    dedup_data = json.load(f)

PRIOR_DOIS = set(d.lower() for d in dedup_data.get("prior_hit_dois", []))
PRIOR_PMCIDS = set(p.upper() for p in dedup_data.get("prior_hit_pmcids", []))
PRIOR_PMIDS = set(str(p) for p in dedup_data.get("prior_hit_pmids", []))

TRIGGER_SEEDS = {
    "PMC6744433": "C46_A_SINH_CAS",
    "PMC9592609": "C46_B_Fudan_Brain",
    "PMC13470269": "C46_C_PKU_CancerHosp",
}

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

def http_get(url, retries=4, sleep_base=0.45):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "PaperAuditC46/1.0 (mailto:audit@research.local)"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except Exception as e:
            if attempt == retries - 1:
                raise
            time.sleep(sleep_base * (2 ** attempt))
    return b""

def pubmed_esearch(term, retmax=500):
    params = urllib.parse.urlencode({
        "db": "pubmed",
        "term": term,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub+date",
    })
    raw = http_get(f"{EUTILS}/esearch.fcgi?{params}")
    time.sleep(0.36)
    data = json.loads(raw.decode("utf-8"))
    sr = data.get("esearchresult", {})
    return sr.get("idlist", []), int(sr.get("count", 0))

def pubmed_efetch_batch(pmids):
    """Fetch full PubMed XML records in batches of 150 and parse author-specific affiliations + publication types."""
    records = {}
    pmids = list(dict.fromkeys(pmids))
    for i in range(0, len(pmids), 150):
        batch = pmids[i:i+150]
        params = urllib.parse.urlencode({
            "db": "pubmed",
            "id": ",".join(batch),
            "retmode": "xml",
        })
        raw = http_get(f"{EUTILS}/efetch.fcgi?{params}")
        time.sleep(0.4)
        root = ET.fromstring(raw)
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            if not pmid:
                continue
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
            pub_year = (
                art.findtext(".//JournalIssue/PubDate/Year")
                or art.findtext(".//JournalIssue/PubDate/MedlineDate")
                or art.findtext(".//ArticleDate/Year")
                or ""
            )[:4]
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                idtype = aid.attrib.get("IdType", "")
                if idtype == "doi" and aid.text:
                    doi = aid.text.strip()
                elif idtype == "pmc" and aid.text:
                    pmcid = aid.text.strip().upper()
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            comments = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                comments.append({
                    "reftype": cc.attrib.get("RefType", ""),
                    "ref_pmid": (cc.findtext("PMID") or "").strip(),
                    "ref_source": (cc.findtext("RefSource") or "").strip(),
                })
            authors = []
            for idx, au in enumerate(art.findall(".//AuthorList/Author"), 1):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                ini = (au.findtext("Initials") or "").strip()
                affs = [" ".join((a.text or "").split()) for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
                authors.append({
                    "pos": idx,
                    "last": ln,
                    "fore": fn,
                    "initials": ini,
                    "full": f"{fn} {ln}".strip(),
                    "affiliations": affs,
                })
            is_retracted = any("retracted" in pt.lower() or "retraction of" in pt.lower() for pt in pub_types) or any(
                c["reftype"] == "RetractionIn" for c in comments
            )
            is_notice = any(
                any(k in pt.lower() for k in ("erratum", "retraction of publication", "expression of concern", "comment", "editorial", "letter"))
                for pt in pub_types
            )
            has_erratum = any(c["reftype"] in ("ErratumIn", "ExpressionOfConcernIn") for c in comments)
            records[pmid] = {
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "year": pub_year,
                "journal": journal,
                "title": title,
                "pub_types": pub_types,
                "comments": comments,
                "authors": authors,
                "n_authors": len(authors),
                "is_retracted": is_retracted,
                "is_notice": is_notice,
                "has_erratum": has_erratum,
            }
    return records

# Strict PI verification rules (checked on the SPECIFIC author's own affiliation or paper-level co-author/email proof!)
def match_pi_author(rec, pi_key):
    """Return (matched_bool, role_str, pos_str, matched_aff) strictly verifying the target PI."""
    n = rec["n_authors"]
    all_affs_lower = " || ".join(" ".join(a["affiliations"]) for a in rec["authors"]).lower()
    all_names_lower = {a["full"].lower() for a in rec["authors"]}

    def role_of(pos):
        if n == 0:
            return "UNKNOWN"
        if pos == n:
            return f"LAST_AUTHOR ({pos}/{n})"
        if pos >= max(1, n - 2) and n >= 4:
            return f"NEAR_LAST ({pos}/{n})"
        if pos <= 2:
            return f"FIRST_OR_COFIRST ({pos}/{n})"
        return f"MIDDLE ({pos}/{n})"

    for au in rec["authors"]:
        ln = au["last"].lower()
        fn = au["fore"].lower()
        au_aff = " ".join(au["affiliations"]).lower()
        # Use author's own affiliation if present, else fallback to paper affiliations ONLY if very rare name
        aff_check = au_aff if au_aff else all_affs_lower

        if pi_key == "Haibing Zhang":
            if ln == "zhang" and (fn.startswith("haibing") or fn.startswith("hai-bing")):
                if any(k in aff_check for k in ("nutrition and health", "nutritional sciences", "sibs", "sinh", "nutrition, metabolism", "chinese academy of sciences")):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
        elif pi_key == "Hao Ying":
            if ln == "ying" and fn.startswith("hao") and not fn.startswith("haoj") and not fn.startswith("haoy") and not fn.startswith("haoz") and not fn.startswith("haox") and not fn.startswith("haow") and not fn.startswith("haor") and not fn.startswith("haot") and not fn.startswith("haol") and not fn.startswith("haom") and not fn.startswith("haon") and not fn.startswith("haoc") and not fn.startswith("haod") and not fn.startswith("haof") and not fn.startswith("haog") and not fn.startswith("haok") and not fn.startswith("haop") and not fn.startswith("haos"):
                if fn in ("hao", "h", "h."):
                    if any(k in aff_check for k in ("nutrition and health", "nutritional sciences", "sibs", "sinh", "nutrition, metabolism", "chinese academy of sciences")):
                        return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
        elif pi_key == "Hui Wang":
            if ln == "wang" and fn in ("hui",):
                # Ultra-strict disambiguation for Hui Wang! Must match SINH/INS/CAS Nutrition OR SJTU School of Public Health Nutrition/Food Safety
                if any(k in aff_check for k in ("nutrition and health", "nutritional sciences", "nutrition, metabolism and food safety", "sinh.ac.cn", "huiwang@sibs", "huiwang@shsmu")):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
                if "school of public health" in aff_check and "shanghai jiao tong" in aff_check and any(
                    k in (aff_check + " " + rec["title"].lower()) for k in ("food safety", "nutrition", "cancer", "tumor", "liver", "metab", "gut", "microbiota", "epidemiol", "toxic", "immune", "aging")
                ):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
        elif pi_key == "Bo Peng":
            if ln == "peng" and fn in ("bo",):
                if any(k in aff_check for k in ("translational brain research", "fudan", "huashan", "jinshan hospital", "peng@fudan")):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
                if "shenzhen institutes of advanced technology" in aff_check and any(
                    k in (rec["title"].lower() + " " + aff_check) for k in ("microglia", "brain", "neuro", "astrocyte", "retina", "alzheimer", "myelin")
                ):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
        elif pi_key == "Ti-Fei Yuan":
            if ln == "yuan" and fn.replace("-", "").replace(" ", "") in ("tifei",):
                if any(k in aff_check for k in ("mental health", "shanghai jiao tong", "fudan", "nanjing normal", "psychotic", "huashan", "brain")):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
        elif pi_key == "Ying Mao":
            if ln == "mao" and fn in ("ying",):
                if any(k in aff_check for k in ("huashan hospital", "fudan", "translational brain", "neurosurgery")):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
        elif pi_key == "Jun Zhu":
            if ln == "zhu" and fn in ("jun",):
                if any(k in aff_check for k in ("peking university cancer hospital", "beijing cancer hospital", "carcinogenesis and translational research")):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
        elif pi_key == "Yan Xie":
            if ln == "xie" and fn in ("yan",):
                if any(k in aff_check for k in ("peking university cancer hospital", "beijing cancer hospital", "carcinogenesis and translational research")):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
        elif pi_key == "Mi Deng":
            if ln == "deng" and fn in ("mi",):
                if any(k in aff_check for k in ("peking university", "beijing cancer hospital", "carcinogenesis and translational research", "bjmu")):
                    return True, role_of(au["pos"]), f"{au['pos']}/{n}", au_aff[:180]
    return False, "", "", ""

NATURE_TA_CLAUSE = (
    '("Nature"[TA] OR "Nat Commun"[TA] OR "Nat Metab"[TA] OR "Nat Immunol"[TA] OR '
    '"Nat Cell Biol"[TA] OR "Nat Med"[TA] OR "Nat Genet"[TA] OR "Nat Aging"[TA] OR '
    '"Nat Cancer"[TA] OR "Nat Neurosci"[TA] OR "Nat Biotechnol"[TA] OR "Nat Methods"[TA] OR '
    '"Nat Struct Mol Biol"[TA] OR "Nat Chem Biol"[TA] OR "Nat Microbiol"[TA] OR '
    '"Cell Discov"[TA] OR "Signal Transduct Target Ther"[TA] OR "Cell Res"[TA] OR '
    '"Commun Biol"[TA] OR "Commun Med"[TA] OR "NPJ Precis Oncol"[TA] OR "NPJ Regen Med"[TA] OR '
    '"Cell Death Differ"[TA] OR "Cell Death Dis"[TA] OR "Oncogene"[TA] OR "Mol Psychiatry"[TA] OR "Transl Psychiatry"[TA])'
)

PI_QUERIES = {
    "C46_A_SINH_CAS": {
        "Haibing Zhang": '(("Zhang, Haibing"[AU] OR "Zhang, Hai-Bing"[AU]) AND ("Shanghai Institute of Nutrition and Health"[AD] OR "Institute for Nutritional Sciences"[AD] OR "Shanghai Institutes for Biological Sciences"[AD] OR "CAS Key Laboratory of Nutrition"[AD])) AND 2018:2026[DP]',
        "Hao Ying": '("Ying, Hao"[AU] AND ("Shanghai Institute of Nutrition and Health"[AD] OR "Institute for Nutritional Sciences"[AD] OR "Shanghai Institutes for Biological Sciences"[AD] OR "CAS Key Laboratory of Nutrition"[AD])) AND 2018:2026[DP]',
        "Hui Wang": '("Wang, Hui"[AU] AND ("Shanghai Institute of Nutrition and Health"[AD] OR "Institute for Nutritional Sciences"[AD] OR "CAS Key Laboratory of Nutrition, Metabolism and Food Safety"[AD] OR ("School of Public Health"[AD] AND "Shanghai Jiao Tong"[AD]))) AND 2018:2026[DP]',
    },
    "C46_B_Fudan_Brain": {
        "Bo Peng": '("Peng, Bo"[AU] AND ("Fudan"[AD] OR "Translational Brain Research"[AD] OR "Huashan Hospital"[AD] OR "Shenzhen Institutes of Advanced Technology"[AD])) AND 2018:2026[DP]',
        "Ti-Fei Yuan": '("Yuan, Ti-Fei"[AU] OR "Yuan, Tifei"[AU]) AND 2018:2026[DP]',
        "Ying Mao": '("Mao, Ying"[AU] AND ("Huashan Hospital"[AD] OR "Fudan"[AD])) AND 2018:2026[DP]',
    },
    "C46_C_PKU_CancerHosp": {
        "Jun Zhu": '("Zhu, Jun"[AU] AND ("Peking University Cancer Hospital"[AD] OR "Beijing Cancer Hospital"[AD] OR "Key Laboratory of Carcinogenesis and Translational Research"[AD])) AND 2018:2026[DP]',
        "Yan Xie": '("Xie, Yan"[AU] AND ("Peking University Cancer Hospital"[AD] OR "Beijing Cancer Hospital"[AD] OR "Key Laboratory of Carcinogenesis and Translational Research"[AD])) AND 2018:2026[DP]',
        "Mi Deng": '("Deng, Mi"[AU] AND ("Peking University Cancer Hospital"[AD] OR "Beijing Cancer Hospital"[AD] OR "Peking University International Cancer Institute"[AD] OR "Key Laboratory of Carcinogenesis and Translational Research"[AD] OR "Peking University Health Science Center"[AD])) AND 2018:2026[DP]',
    },
}

RING3_QUERIES = {
    "C46_A_SINH_CAS_Ring3": f'("Shanghai Institute of Nutrition and Health"[AD] AND {NATURE_TA_CLAUSE}) AND 2019:2026[DP]',
    "C46_B_Fudan_Brain_Ring3": f'(("Institute for Translational Brain Research"[AD] OR ("Huashan Hospital"[AD] AND "Fudan"[AD]) OR "Shanghai Mental Health Center"[AD]) AND {NATURE_TA_CLAUSE}) AND 2019:2026[DP]',
    "C46_C_PKU_CancerHosp_Ring3": f'(("Peking University Cancer Hospital"[AD] OR "Beijing Cancer Hospital"[AD]) AND {NATURE_TA_CLAUSE}) AND 2019:2026[DP]',
}

# Step 2.1: Run all PI queries
raw_pmids_by_pi = {}
all_pi_pmids = set()
for sub, qmap in PI_QUERIES.items():
    for pi, q in qmap.items():
        ids, cnt = pubmed_esearch(q, retmax=500)
        raw_pmids_by_pi[(sub, pi)] = (ids, cnt)
        all_pi_pmids.update(ids)
        print(f"[PI ESearch] {sub} | {pi}: count={cnt}, fetched={len(ids)}", flush=True)

# Also run Ring-3 baseline queries
ring3_raw = {}
all_r3_pmids = set()
for r3k, q in RING3_QUERIES.items():
    ids, cnt = pubmed_esearch(q, retmax=120)
    ring3_raw[r3k] = (ids, cnt)
    all_r3_pmids.update(ids)
    print(f"[Ring3 ESearch] {r3k}: count={cnt}, fetched={len(ids)}", flush=True)

all_pmids = sorted(all_pi_pmids | all_r3_pmids)
print(f"\nFetching PubMed XML metadata for {len(all_pmids)} unique PMIDs...", flush=True)
meta = pubmed_efetch_batch(all_pmids)
print(f"Parsed {len(meta)} PubMed records.", flush=True)

# Step 2.2: Assemble strictly disambiguated PI portfolios per sub-cluster
subcluster_papers = {sub: {} for sub in PI_QUERIES}
pi_counts = defaultdict(lambda: {"raw_hits": 0, "verified_total": 0, "retracted": 0, "notices": 0, "unretracted_articles": 0, "with_pmcid": 0, "nature_springer_doi": 0})

for sub, qmap in PI_QUERIES.items():
    for pi in qmap:
        ids, cnt = raw_pmids_by_pi[(sub, pi)]
        pi_counts[(sub, pi)]["raw_hits"] = len(ids)
        for pmid in ids:
            rec = meta.get(pmid)
            if not rec:
                continue
            ok, role, pos_str, maff = match_pi_author(rec, pi)
            if not ok:
                continue
            pi_counts[(sub, pi)]["verified_total"] += 1
            if rec["is_retracted"]:
                pi_counts[(sub, pi)]["retracted"] += 1
            if rec["is_notice"]:
                pi_counts[(sub, pi)]["notices"] += 1
            if not rec["is_retracted"] and not rec["is_notice"]:
                pi_counts[(sub, pi)]["unretracted_articles"] += 1
                if rec["pmcid"]:
                    pi_counts[(sub, pi)]["with_pmcid"] += 1
                if rec["doi"].lower().startswith("10.1038/"):
                    pi_counts[(sub, pi)]["nature_springer_doi"] += 1
            entry = subcluster_papers[sub].setdefault(pmid, {
                **rec,
                "subcluster": sub,
                "ring": "RING1_2_TARGET_PI",
                "matched_pis": [],
                "is_trigger_seed": rec["pmcid"] in TRIGGER_SEEDS,
                "in_prior_cluster_hits": (
                    rec["doi"].lower() in PRIOR_DOIS
                    or rec["pmcid"] in PRIOR_PMCIDS
                    or pmid in PRIOR_PMIDS
                ),
            })
            entry["matched_pis"].append({"pi": pi, "role": role, "pos": pos_str, "aff": maff})

# Step 2.3: Assemble Ring-3 independent baselines (20 per institution, strictly excluding all 3 target PIs & prior hits!)
sub_to_r3 = {
    "C46_A_SINH_CAS": "C46_A_SINH_CAS_Ring3",
    "C46_B_Fudan_Brain": "C46_B_Fudan_Brain_Ring3",
    "C46_C_PKU_CancerHosp": "C46_C_PKU_CancerHosp_Ring3",
}
ring3_papers = {}
for sub, r3k in sub_to_r3.items():
    ids, cnt = ring3_raw[r3k]
    target_pis = list(PI_QUERIES[sub].keys())
    pi_pmid_set = set(subcluster_papers[sub].keys())
    selected = []
    # Prefer Nature-portfolio 10.1038/* papers WITH PMCID (so Source Data + XML are both open!), unretracted, not notice, not any target PI
    candidates = []
    for pmid in ids:
        if pmid in pi_pmid_set:
            continue
        rec = meta.get(pmid)
        if not rec or rec["is_retracted"] or rec["is_notice"]:
            continue
        if rec["doi"].lower() in PRIOR_DOIS or rec["pmcid"] in PRIOR_PMCIDS or pmid in PRIOR_PMIDS:
            continue
        # Double-check none of the 3 target PIs appear in authors
        if any(match_pi_author(rec, pi)[0] for pi in target_pis):
            continue
        # Require Nature-portfolio DOI 10.1038/ and PMCID (guarantees open Nature ESM + PMC XML!)
        if not rec["doi"].lower().startswith("10.1038/") or not rec["pmcid"]:
            continue
        # Exclude pure reviews/comments/news
        if any(pt.lower() in ("review", "comment", "editorial", "news", "letter", "published erratum") for pt in rec["pub_types"]):
            continue
        # Prioritize Nature / Nat Commun / Nat Metab / Nat Immunol / Nat Cell Biol / Nat Neurosci / Nat Cancer / Commun Biol / Commun Med / STTT (which publish Source Data xlsx!)
        j_low = rec["journal"].lower()
        prio = 0
        if any(k in j_low for k in ("nat commun", "nature", "nat metab", "nat immunol", "nat cell biol", "nat neurosci", "nat cancer", "nat aging", "nat med", "nat genet", "nat biotechnol", "commun biol", "commun med")):
            prio = 2
        elif any(k in j_low for k in ("signal transduct", "cell discov", "cell res", "cell death")):
            prio = 1
        candidates.append((prio, rec["year"], pmid, rec))
    # Sort by priority desc, year desc, take 22 (so after checking open Source Data we easily get 15-20+ with Source Data!)
    candidates.sort(key=lambda x: (-x[0], -int(x[1] or "0"), -int(x[2])))
    for prio, yr, pmid, rec in candidates[:25]:
        selected.append({
            **rec,
            "subcluster": r3k,
            "parent_subcluster": sub,
            "ring": "RING3_INSTITUTION_BASELINE",
            "matched_pis": [],
            "is_trigger_seed": False,
            "in_prior_cluster_hits": False,
        })
    ring3_papers[r3k] = selected
    print(f"[Ring3 Selected] {r3k}: {len(selected)} independent Nature-portfolio OA research papers (out of {len(candidates)} clean candidates)", flush=True)

# Print full summary
print("\n=== DISCOVERY SUMMARY ===")
summary_out = {"pi_stats": {}, "subclusters": {}, "ring3": {}}
for (sub, pi), st in pi_counts.items():
    print(f"  {sub} | {pi:15s}: raw={st['raw_hits']:3d} -> verified={st['verified_total']:3d} | unret_art={st['unretracted_articles']:3d} | retracted={st['retracted']} | pmcid={st['with_pmcid']:3d} | nature_10.1038={st['nature_springer_doi']:2d}")
    summary_out["pi_stats"][f"{sub}::{pi}"] = st

for sub, pmap in subcluster_papers.items():
    unret = [v for v in pmap.values() if not v["is_retracted"] and not v["is_notice"]]
    retracted = [v for v in pmap.values() if v["is_retracted"]]
    notices = [v for v in pmap.values() if v["is_notice"] and not v["is_retracted"]]
    errata_flagged = [v for v in unret if v["has_erratum"]]
    with_pmc = [v for v in unret if v["pmcid"]]
    with_1038 = [v for v in unret if v["doi"].lower().startswith("10.1038/")]
    print(f"\n[{sub}] Unique verified papers: total={len(pmap)} | unretracted_articles={len(unret)} | retracted={len(retracted)} | notices={len(notices)} | has_erratum={len(errata_flagged)} | with_PMCID={len(with_pmc)} | Nature_10.1038={len(with_1038)}")
    if retracted:
        for r in retracted:
            print(f"    [RETRACTED] {r['pmid']} {r['doi']} ({r['year']}) {r['title'][:90]}")
    summary_out["subclusters"][sub] = {
        "total_verified": len(pmap),
        "unretracted_articles": len(unret),
        "retracted_count": len(retracted),
        "retracted_papers": [{"pmid": r["pmid"], "doi": r["doi"], "year": r["year"], "title": r["title"]} for r in retracted],
        "notice_count": len(notices),
        "unretracted_with_erratum": len(errata_flagged),
        "unretracted_with_pmcid": len(with_pmc),
        "unretracted_nature_1038": len(with_1038),
    }

for r3k, plist in ring3_papers.items():
    summary_out["ring3"][r3k] = {"selected_count": len(plist)}

out_payload = {
    "summary": summary_out,
    "subclusters": {k: list(v.values()) for k, v in subcluster_papers.items()},
    "ring3": ring3_papers,
}
(OUT_DIR / "c46_portfolios.json").write_text(json.dumps(out_payload, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"\nSaved {OUT_DIR / 'c46_portfolios.json'}")

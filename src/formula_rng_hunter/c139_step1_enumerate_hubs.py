#!/usr/bin/env python3
"""
Cluster C139 Step 1:
  - Merge ALL R2 + Local C1-C138 exclusions -> prior_excluded_c1_c138.json
  - Query Retraction Watch SQLite + PubMed 2016-2026 Errata macro profiles for
    Beijing Chaoyang Hospital, Beijing Tongren Hospital, First Affiliated Hospital of Nanchang University
    (plus C78 CCMU 4-hospital & Beijing comparator RW checks)
  - Enumerate all 7 C139 hubs via PubMed E-utilities with strict disambiguation & 0% overlap:
      ARM 1 (4 tracks):
        C139_Arm1_ZZU_Qin_CEMPS_JiangGu   [P0 Clinical]
        C139_Arm1_CEMCS_Wang_ST_Cheng
        C139_Arm1_CPU_XiaojunXu
        C139_Arm1_ST_GeLiShui_WIV_HuChen
      ARM 2 (Capital Medical Univ 6-Hosp Expansion, n=15 + n=15 distinct last-author clinical PIs):
        C139_Arm2_BeijingChaoyang
        C139_Arm2_BeijingTongren
      ARM 3 (Jiangxi Hospital-vs-Univ Pairing, n=15 distinct last-author clinical PIs):
        C139_Arm3_NCU_1stAffilHosp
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

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT_DIR = ROOT / "cluster_C139_c114r1_chaoyang_tongren_ncu1"
OUT_DIR.mkdir(parents=True, exist_ok=True)

LOCAL_EXCL = OUT_DIR / "c139_local_exclusions.json"
RW_DB_CANDIDATES = [
    ROOT / "text_citation" / "data" / "retraction_watch.sqlite",
    ROOT / "retraction_watch" / "retraction_watch.sqlite",
    ROOT / "retraction_watch.sqlite",
]
UA = "AntigravityForensicAudit/C139 (mailto:audit@example.org)"

# ------------------------------------------------------------------------------
# 1. BUILD COMPLETE C1-C138 EXCLUSION POOL (LOCAL + ALL R2 CLUSTERS)
# ------------------------------------------------------------------------------
def build_exclusion_pool():
    cache_p = OUT_DIR / "prior_excluded_c1_c138.json"
    if cache_p.exists() and cache_p.stat().st_size > 10000:
        pool = json.loads(cache_p.read_text(encoding="utf-8"))
        print(f"[EXCL] Loaded cached C1-C138 pool: {len(pool['pmids'])} PMIDs, {len(pool['dois'])} DOIs.")
        return set(pool["pmids"]), set(pool["dois"])

    pmids, dois = set(), set()
    if LOCAL_EXCL.exists():
        d = json.loads(LOCAL_EXCL.read_text(encoding="utf-8"))
        pmids.update(d.get("pmids", []))
        dois.update(x.lower().strip() for x in d.get("dois", []) if x)

    pmid_re = re.compile(r"\b(?:PMID[:\s]*|\"pmid\":\s*\"?)(\d{7,8})\b", re.I)
    csv_pmid_re = re.compile(r"(?:^|,)(\d{8})(?:,|$)", re.M)
    doi_re = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>),;\]}]+)", re.I)
    r2_files = 0
    for fp in ROOT.rglob("*"):
        if not fp.is_file():
            continue
        sp = str(fp)
        if "cluster_C139" in sp or "/venv/" in sp or "/harvested_" in sp or "/pmc_xml" in sp or "/xlsx/" in sp:
            continue
        if fp.suffix.lower() not in (".json", ".csv", ".md", ".tsv"):
            continue
        if fp.stat().st_size > 30 * 1024 * 1024:
            continue
        name_l = fp.name.lower()
        if not any(k in name_l for k in ("summary", "hits", "enumerat", "manifest", "excluded", "need_inst", "report", "stats", "cohort", "paper", "audit", "denominat")):
            continue
        r2_files += 1
        try:
            txt = fp.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for m in pmid_re.findall(txt):
            pmids.add(m)
        if fp.suffix.lower() == ".csv":
            for m in csv_pmid_re.findall(txt):
                pmids.add(m)
        for d in doi_re.findall(txt):
            dois.add(d.rstrip(".,;:").lower())

    # Explicitly enforce C114 & C99 seed PMIDs
    for seed_pm in ("37157031", "34887590", "38342927", "31534518",
                    "42248902", "41730905", "42115176", "43079083", "39122688",
                    "38071238", "37903783", "36050503", "42230551", "38319415"):
        pmids.add(seed_pm)

    pool = {"r2_files_scanned": r2_files, "pmids": sorted(pmids), "dois": sorted(dois)}
    cache_p.write_text(json.dumps(pool), encoding="utf-8")
    print(f"[EXCL] Scanned {r2_files} R2 files + local -> {len(pmids)} unique prior PMIDs, {len(dois)} unique prior DOIs.")
    return pmids, dois

# ------------------------------------------------------------------------------
# 2. RETRACTION WATCH MACRO PROFILES + C122 REFERENCE CHECK ON R2
# ------------------------------------------------------------------------------
def query_rw_macro():
    db = next((p for p in RW_DB_CANDIDATES if p.exists()), None)
    if not db:
        cands = list(ROOT.rglob("*retraction_watch*.sqlite"))
        db = cands[0] if cands else None
    if not db:
        return {"error": "retraction_watch.sqlite not found"}
    con = sqlite3.connect(str(db))
    cur = con.cursor()
    tbls = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    tbl = next((t for t in tbls if "retract" in t.lower()), tbls[0])
    cols = [r[1] for r in cur.execute(f"PRAGMA table_info({tbl})").fetchall()]
    inst_col = next((c for c in cols if "inst" in c.lower()), cols[0])
    nat_col = next((c for c in cols if "nature" in c.lower()), None)
    reas_col = next((c for c in cols if "reason" in c.lower()), None)
    pmid_col = next((c for c in cols if "pmid" in c.lower() or "pubmed" in c.lower()), None)

    def inst_stats(like_clauses, exclude_clauses=()):
        where = "(" + " OR ".join([f"LOWER({inst_col}) LIKE ?" for _ in like_clauses]) + ")"
        params = list(like_clauses)
        if exclude_clauses:
            where += " AND NOT (" + " OR ".join([f"LOWER({inst_col}) LIKE ?" for _ in exclude_clauses]) + ")"
            params.extend(exclude_clauses)
        sel = ", ".join([c if c else "''" for c in (pmid_col, nat_col, reas_col)])
        rows = cur.execute(f"SELECT {sel} FROM {tbl} WHERE {where}", params).fetchall()
        retr = [r for r in rows if not nat_col or (r[1] and "retraction" in str(r[1]).lower())]
        return {
            "total_rw_records": len(rows),
            "retraction_records": len(retr),
            "top_reasons": Counter(x.strip() for r in rows for x in str(r[2] or "").split(";") if x.strip()).most_common(6),
            "pmids": sorted({str(r[0]).strip() for r in rows if r[0] and str(r[0]).strip().isdigit()}),
        }

    out = {
        "db_path": str(db),
        "beijing_chaoyang": inst_stats(["%beijing chaoyang hospital%", "%beijing chao-yang hospital%", "%chaoyang hospital, capital medical%", "%chao-yang hospital, capital medical%"]),
        "beijing_tongren": inst_stats(["%beijing tongren hospital%", "%beijing tong ren hospital%", "%tongren hospital, capital medical%"]),
        "ncu_1st_affil_hosp": inst_stats(["%first affiliated hospital of nanchang university%", "%1st affiliated hospital of nanchang university%", "%first affiliated hospital, nanchang university%"]),
        "ncu_all_ref": inst_stats(["%nanchang university%"]),
        "tiantan_ref": inst_stats(["%beijing tiantan hospital%"]),
        "xuanwu_ref": inst_stats(["%xuanwu hospital%"]),
        "friendship_ref": inst_stats(["%beijing friendship hospital%"]),
        "anzhen_ref": inst_stats(["%beijing anzhen hospital%"]),
    }
    con.close()
    print("[RW MACRO] Chaoyang:", out["beijing_chaoyang"]["total_rw_records"],
          "| Tongren:", out["beijing_tongren"]["total_rw_records"],
          "| NCU 1st Hosp:", out["ncu_1st_affil_hosp"]["total_rw_records"],
          "| NCU All:", out["ncu_all_ref"]["total_rw_records"])
    return out

def inspect_c122_ref():
    # Check if C122 summary exists on R2 so we have exact Beijing hospital numbers
    found = {}
    for p in ROOT.glob("*C122*/*summary*.json"):
        try:
            found[str(p)] = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            pass
    if found:
        print("[REF] Found C122 summary on R2:", list(found.keys()))
    return list(found.keys())

# ------------------------------------------------------------------------------
# 3. PUBMED E-UTILITIES HELPERS
# ------------------------------------------------------------------------------
def esearch(term, retmax=500):
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode({
        "db": "pubmed", "term": term, "retmax": retmax, "retmode": "json", "sort": "pub+date"
    })
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data["esearchresult"]["idlist"], int(data["esearchresult"]["count"])
        except Exception:
            time.sleep(1.5)
    return [], 0

def efetch_batch(pmids):
    papers = []
    for i in range(0, len(pmids), 120):
        chunk = pmids[i:i+120]
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        body = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}).encode()
        xml_bytes = None
        for _ in range(3):
            try:
                req = urllib.request.Request(url, data=body, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    xml_bytes = resp.read()
                    break
            except Exception:
                time.sleep(1.5)
        if not xml_bytes:
            continue
        root = ET.fromstring(xml_bytes)
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
            yr = (art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4]
            doi, pmcid = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi":
                    doi = (aid.text or "").strip()
                elif t == "pmc":
                    pmcid = (aid.text or "").strip()
            ptypes = [pt.text or "" for pt in art.findall(".//PublicationTypeList/PublicationType")]
            is_rev = any(x in ptypes for x in ("Review", "Systematic Review", "Meta-Analysis", "Editorial", "Comment", "Letter", "News", "Published Erratum", "Retraction of Publication", "Retracted Publication"))
            is_not = any(x in ptypes for x in ("Published Erratum", "Retraction of Publication", "Expression of Concern"))
            err_in, ret_in = [], []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                ref_pm = (cc.findtext("PMID") or "").strip()
                if rt == "ErratumIn" and ref_pm:
                    err_in.append(ref_pm)
                elif rt == "RetractionIn" and ref_pm:
                    ret_in.append(ref_pm)
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                if not ln:
                    continue
                affs = ["".join(af.itertext()).strip() for af in au.findall(".//AffiliationInfo/Affiliation")]
                authors.append({"full_name": f"{fn} {ln}".strip(), "last_name": ln, "fore_name": fn, "affiliations": affs})
            abs_txt = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
            geo_sra = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{6}|PRJCA\d{6}|CRA\d{6})\b", abs_txt)))
            papers.append({
                "pmid": pmid, "doi": doi, "pmcid": pmcid, "year": yr, "journal_iso": journal,
                "title": title, "is_review": is_rev, "is_notice": is_not, "ptypes": ptypes,
                "errata_in": err_in, "retraction_in": ret_in, "authors": authors, "geo_sra": geo_sra,
            })
        time.sleep(0.35)
    return papers

# Open-Source-Data clinical + biomedical journal pool (Nature Portfolio, Springer Nature / BMC, eLife, PLOS)
CLINICAL_OA_JOURNALS = (
    '("Nature"[ta] OR "Nat Med"[ta] OR "Nat Commun"[ta] OR "Nat Genet"[ta] OR "Nat Immunol"[ta] '
    'OR "Nat Metab"[ta] OR "Nat Neurosci"[ta] OR "Nat Cancer"[ta] OR "Nat Aging"[ta] OR "Nat Microbiol"[ta] '
    'OR "Nat Cell Biol"[ta] OR "Nat Methods"[ta] OR "Nat Biotechnol"[ta] OR "Nat Struct Mol Biol"[ta] '
    'OR "Nat Cardiovasc Res"[ta] OR "Nat Chem Biol"[ta] OR "Nat Mental Health"[ta] OR "Nat Rev*"[ta] '
    'OR "Commun Biol"[ta] OR "Commun Med"[ta] OR "NPJ Precis Oncol"[ta] OR "NPJ Digit Med"[ta] '
    'OR "NPJ Genom Med"[ta] OR "NPJ Biofilms Microbiomes"[ta] OR "NPJ Regen Med"[ta] OR "NPJ Vaccines"[ta] '
    'OR "Signal Transduct Target Ther"[ta] OR "Cell Res"[ta] OR "Cell Discov"[ta] OR "Cell Death Dis"[ta] '
    'OR "Cell Death Differ"[ta] OR "Cell Mol Immunol"[ta] OR "Cell Commun Signal"[ta] OR "Mol Cancer"[ta] '
    'OR "J Hematol Oncol"[ta] OR "Exp Hematol Oncol"[ta] OR "Mil Med Res"[ta] OR "J Transl Med"[ta] '
    'OR "Crit Care"[ta] OR "Respir Res"[ta] OR "BMC Med"[ta] OR "BMC Biol"[ta] OR "BMC Cancer"[ta] '
    'OR "BMC Genomics"[ta] OR "BMC Pulm Med"[ta] OR "BMC Ophthalmol"[ta] OR "Genome Biol"[ta] '
    'OR "Genome Med"[ta] OR "Mol Psychiatry"[ta] OR "Transl Psychiatry"[ta] OR "J Neuroinflammation"[ta] '
    'OR "Sci Rep"[ta] OR "Eye (Lond)"[ta] OR "Elife"[ta] OR "PLoS Biol"[ta] OR "PLoS Med"[ta] '
    'OR "PLoS Genet"[ta] OR "PLoS Pathog"[ta] OR "PLoS One"[ta] OR "Cardiovasc Diabetol"[ta] '
    'OR "Cancer Gene Ther"[ta] OR "Oncogene"[ta] OR "Leukemia"[ta] OR "Br J Cancer"[ta])'
)

def norm_pi(name):
    return re.sub(r"[^a-z]", "", name.lower())

def last_au_matches(paper, kws, excl_kws=()):
    if not paper.get("authors"):
        return False
    la = paper["authors"][-1]
    aff = " ".join(la.get("affiliations", [])).lower()
    if excl_kws and any(ek in aff for ek in excl_kws):
        return False
    return any(k in aff for k in kws)

def any_au_matches(paper, pi_surname, pi_given_prefix, aff_kws, excl_kws=()):
    for a in paper.get("authors", []):
        ln = a["last_name"].lower()
        fn = a["fore_name"].lower().replace("-", " ")
        if ln == pi_surname and fn.startswith(pi_given_prefix):
            aff = " ".join(a.get("affiliations", [])).lower()
            if excl_kws and any(ek in aff for ek in excl_kws):
                return False
            if any(k in aff for k in aff_kws):
                return True
    all_aff = " ".join(af for a in paper.get("authors", []) for af in a.get("affiliations", [])).lower()
    if excl_kws and any(ek in all_aff for ek in excl_kws):
        return False
    has_name = any(a["last_name"].lower() == pi_surname and a["fore_name"].lower().replace("-", " ").startswith(pi_given_prefix) for a in paper.get("authors", []))
    return has_name and any(k in all_aff for k in aff_kws)

def main():
    prior_pmids, prior_dois = build_exclusion_pool()
    rw_macro = query_rw_macro()
    c122_paths = inspect_c122_ref()

    # Macro PubMed errata counts (2016-2026)
    macro_queries = {
        "chaoyang_pubmed_2016_2026": '("Beijing Chaoyang Hospital"[ad] OR "Beijing Chao-Yang Hospital"[ad]) AND 2016:2026[dp]',
        "chaoyang_errata_2016_2026": '("Beijing Chaoyang Hospital"[ad] OR "Beijing Chao-Yang Hospital"[ad]) AND "Published Erratum"[pt] AND 2016:2026[dp]',
        "tongren_pubmed_2016_2026": '("Beijing Tongren Hospital"[ad] OR "Beijing Tong Ren Hospital"[ad]) AND 2016:2026[dp]',
        "tongren_errata_2016_2026": '("Beijing Tongren Hospital"[ad] OR "Beijing Tong Ren Hospital"[ad]) AND "Published Erratum"[pt] AND 2016:2026[dp]',
        "ncu1_pubmed_2016_2026": '("First Affiliated Hospital of Nanchang University"[ad] OR "1st Affiliated Hospital of Nanchang University"[ad] OR "First Affiliated Hospital, Nanchang University"[ad]) AND 2016:2026[dp]',
        "ncu1_errata_2016_2026": '("First Affiliated Hospital of Nanchang University"[ad] OR "1st Affiliated Hospital of Nanchang University"[ad] OR "First Affiliated Hospital, Nanchang University"[ad]) AND "Published Erratum"[pt] AND 2016:2026[dp]',
    }
    pubmed_inst_macro = {}
    for k, q in macro_queries.items():
        _, cnt = esearch(q, retmax=1)
        pubmed_inst_macro[k] = cnt
        time.sleep(0.25)
    print("[PUBMED MACRO]", pubmed_inst_macro)

    HUB_SPECS = [
        # --- ARM 1: FOUR-TRACK C114 RING-1 CAREER ESCALATIONS (2016-2026) ---
        ("C139_Arm1_ZZU_Qin_CEMPS_JiangGu",
         '((("Qin Guijun"[au] OR "Qin Gui-Jun"[au]) AND ("Zhengzhou"[ad] OR "Henan"[ad])) '
         'OR (("Jiang Weihong"[au] OR "Jiang Wei-Hong"[au]) AND ("Plant Physiology"[ad] OR "Molecular Plant"[ad] OR "Synthetic Biology"[ad] OR "Chinese Academy of Sciences"[ad])) '
         'OR ("Gu Yang"[au] AND ("Plant Physiology"[ad] OR "Molecular Plant"[ad] OR "CEMPS"[ad] OR "Synthetic Biology"[ad]) AND "Shanghai"[ad])) '
         'AND 2016:2026[dp]',
         350, "a1_zzu_cemps"),

        ("C139_Arm1_CEMCS_Wang_ST_Cheng",
         '(("Wang Sheng"[au] AND ("Biochemistry and Cell Biology"[ad] OR "Molecular Cell Science"[ad] OR "CEMCS"[ad] OR "SIBCB"[ad])) '
         'OR ("Cheng Jianjun"[au] AND ("ShanghaiTech"[ad] OR "iHuman"[ad]))) '
         'AND 2016:2026[dp]',
         250, "a1_cemcs_st"),

        ("C139_Arm1_CPU_XiaojunXu",
         '("Xu Xiaojun"[au] OR "Xu Xiao-Jun"[au]) AND "China Pharmaceutical University"[ad] AND 2016:2026[dp]',
         250, "a1_cpu_xu"),

        ("C139_Arm1_ST_GeLiShui_WIV_HuChen",
         '(("Ge Jingpeng"[au] AND ("ShanghaiTech"[ad] OR "iHuman"[ad])) '
         'OR ("Li Jian"[au] AND "ShanghaiTech"[ad]) '
         'OR ("Shui Wenqing"[au] AND ("ShanghaiTech"[ad] OR "iHuman"[ad])) '
         'OR ("Hu Yangbo"[au] AND "Wuhan Institute of Virology"[ad]) '
         'OR ("Chen Shiyun"[au] AND "Wuhan Institute of Virology"[ad])) '
         'AND 2016:2026[dp]',
         350, "a1_st_wiv"),

        # --- ARM 2: CAPITAL MEDICAL UNIV 6-HOSPITAL EXPANSION (n=15 + n=15 DISTINCT CLINICAL PIs) ---
        ("C139_Arm2_BeijingChaoyang",
         f'("Beijing Chaoyang Hospital"[ad] OR "Beijing Chao-Yang Hospital"[ad] OR "Chaoyang Hospital, Capital Medical University"[ad] OR "Chao-Yang Hospital, Capital Medical University"[ad]) '
         f'AND 2019:2026[dp] AND {CLINICAL_OA_JOURNALS} NOT "Review"[pt]',
         420, "arm2_chaoyang"),

        ("C139_Arm2_BeijingTongren",
         f'("Beijing Tongren Hospital"[ad] OR "Beijing Tong Ren Hospital"[ad] OR "Tongren Hospital, Capital Medical University"[ad]) '
         f'AND 2019:2026[dp] AND {CLINICAL_OA_JOURNALS} NOT "Review"[pt]',
         420, "arm2_tongren"),

        # --- ARM 3: JIANGXI HOSPITAL-VS-UNIV PAIRING (n=15 DISTINCT CLINICAL PIs) ---
        ("C139_Arm3_NCU_1stAffilHosp",
         f'("First Affiliated Hospital of Nanchang University"[ad] OR "1st Affiliated Hospital of Nanchang University"[ad] OR "First Affiliated Hospital, Nanchang University"[ad]) '
         f'AND 2019:2026[dp] AND {CLINICAL_OA_JOURNALS} NOT "Review"[pt]',
         420, "arm3_ncu1"),
    ]

    hub_papers = {}
    hub_summary = {}
    skipped_overlap = Counter()
    purged_homonym_or_noninternal = Counter()
    seen_c139_pmids = set()
    seen_c139_dois = set()

    for hub, query, rmax, mode in HUB_SPECS:
        ids, tot_cnt = esearch(query, retmax=rmax)
        raw = efetch_batch(ids)
        kept = []
        for p in raw:
            pm = p["pmid"]
            doi_l = p["doi"].lower().strip()
            if pm in prior_pmids or (doi_l and doi_l in prior_dois):
                skipped_overlap[hub] += 1
                continue
            if pm in seen_c139_pmids or (doi_l and doi_l in seen_c139_dois):
                skipped_overlap[f"{hub}_cross_c139"] += 1
                continue
            if p["is_notice"]:
                continue

            ok = True
            if mode == "a1_zzu_cemps":
                ok = (any_au_matches(p, "qin", "guijun", ("zhengzhou", "henan")) or
                      any_au_matches(p, "qin", "gui-jun", ("zhengzhou", "henan")) or
                      any_au_matches(p, "jiang", "weihong", ("plant physiology", "molecular plant", "synthetic biology", "cemps")) or
                      any_au_matches(p, "jiang", "wei-hong", ("plant physiology", "molecular plant", "synthetic biology", "cemps")) or
                      any_au_matches(p, "gu", "yang", ("plant physiology", "molecular plant", "synthetic biology", "cemps")))
            elif mode == "a1_cemcs_st":
                ok = (any_au_matches(p, "wang", "sheng", ("biochemistry and cell biology", "molecular cell science", "cemcs", "sibcb")) or
                      any_au_matches(p, "cheng", "jianjun", ("shanghaitech", "ihuman")))
            elif mode == "a1_cpu_xu":
                ok = (any_au_matches(p, "xu", "xiaojun", ("china pharmaceutical",)) or
                      any_au_matches(p, "xu", "xiao-jun", ("china pharmaceutical",)))
            elif mode == "a1_st_wiv":
                ok = (any_au_matches(p, "ge", "jingpeng", ("shanghaitech", "ihuman")) or
                      any_au_matches(p, "li", "jian", ("shanghaitech",)) or
                      any_au_matches(p, "shui", "wenqing", ("shanghaitech", "ihuman")) or
                      any_au_matches(p, "hu", "yangbo", ("wuhan institute of virology",)) or
                      any_au_matches(p, "chen", "shiyun", ("wuhan institute of virology",)))
            elif mode == "arm2_chaoyang":
                if p["is_review"] or not last_au_matches(p, ("chaoyang hospital", "chao-yang hospital"), excl_kws=("tiantan", "xuanwu", "friendship hospital", "anzhen")):
                    ok = False
                else:
                    # Ensure Beijing / Capital Medical Univ (not Chaoyang Hospital in Liaoning!)
                    la_aff = " ".join(p["authors"][-1].get("affiliations", [])).lower()
                    if "beijing" not in la_aff and "capital medical" not in la_aff:
                        ok = False
                    else:
                        p["senior_pi_key"] = norm_pi(p["authors"][-1]["full_name"])
            elif mode == "arm2_tongren":
                if p["is_review"] or not last_au_matches(p, ("tongren hospital", "tong ren hospital"), excl_kws=("tiantan", "xuanwu", "friendship hospital", "anzhen", "shanghai tongren")):
                    ok = False
                else:
                    la_aff = " ".join(p["authors"][-1].get("affiliations", [])).lower()
                    if "beijing" not in la_aff and "capital medical" not in la_aff:
                        ok = False
                    else:
                        p["senior_pi_key"] = norm_pi(p["authors"][-1]["full_name"])
            elif mode == "arm3_ncu1":
                if p["is_review"]:
                    ok = False
                else:
                    la_aff = " ".join(p["authors"][-1].get("affiliations", [])).lower()
                    has_first = ("first affiliated hospital" in la_aff or "1st affiliated hospital" in la_aff)
                    has_ncu = ("nanchang university" in la_aff)
                    has_second = ("second affiliated hospital" in la_aff or "2nd affiliated hospital" in la_aff)
                    if not (has_first and has_ncu) or has_second:
                        ok = False
                    else:
                        p["senior_pi_key"] = norm_pi(p["authors"][-1]["full_name"])

            if not ok:
                purged_homonym_or_noninternal[hub] += 1
                continue

            p["hub"] = hub
            kept.append(p)
            seen_c139_pmids.add(pm)
            if doi_l:
                seen_c139_dois.add(doi_l)

        hub_papers[hub] = kept
        non_rev = sum(1 for x in kept if not x["is_review"])
        uniq_pis = len({x.get("senior_pi_key", "") for x in kept if x.get("senior_pi_key")})
        err_cnt = sum(1 for x in kept if x.get("errata_in"))
        ret_cnt = sum(1 for x in kept if x.get("retraction_in"))
        hub_summary[hub] = {
            "pubmed_total_hits": tot_cnt,
            "fetched": len(raw),
            "kept_unique_0_overlap": len(kept),
            "non_review": non_rev,
            "distinct_senior_pis_in_pool": uniq_pis,
            "errata_in_kept": err_cnt,
            "retractions_in_kept": ret_cnt,
        }
        print(f"  [{hub:32s}] pubmed={tot_cnt:4d} fetched={len(raw):3d} -> kept={len(kept):3d} (non_rev={non_rev:3d}, uniq_PIs={uniq_pis:3d}, err={err_cnt}, ret={ret_cnt}) | skip_ov={skipped_overlap[hub]} purged={purged_homonym_or_noninternal[hub]}")

    out = {
        "excluded_prior_pmids_count": len(prior_pmids),
        "excluded_prior_dois_count": len(prior_dois),
        "skipped_prior_overlap_counts": dict(skipped_overlap),
        "purged_homonym_or_noninternal": dict(purged_homonym_or_noninternal),
        "rw_institutional_macro": rw_macro,
        "pubmed_institutional_macro": pubmed_inst_macro,
        "c122_ref_paths": c122_paths,
        "hub_summary": hub_summary,
        "hub_papers": hub_papers,
    }
    (OUT_DIR / "step1_c139_enumerated.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("=== C139 STEP 1 COMPLETE! Saved step1_c139_enumerated.json ===")

if __name__ == "__main__":
    main()

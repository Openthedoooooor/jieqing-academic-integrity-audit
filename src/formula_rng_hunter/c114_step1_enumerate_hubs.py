#!/usr/bin/env python3
"""
Cluster C114 Step 1: Merge ALL R2 + Local C1-C113 Exclusions, Query Retraction Watch SQLite
for ShanghaiTech & WIV CAS Macro Profiles, and Enumerate All 10 C114 Sub-Hubs via PubMed E-utilities
with Strict Disambiguation, Pure-Internal Senior-PI Filtering (Arm 1), and 0% Overlap!
"""
import json
import re
import sqlite3
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT_DIR = ROOT / "cluster_C114_shanghaitech_wiv_cas_ion_r1"
OUT_DIR.mkdir(parents=True, exist_ok=True)

LOCAL_EXCL = OUT_DIR / "c114_local_exclusions.json"
RW_DB_CANDIDATES = [
    ROOT / "retraction_watch" / "retraction_watch.sqlite",
    ROOT / "retraction_watch.sqlite",
]
UA = "AntigravityForensicAudit/C114 (mailto:audit@example.org)"

# ------------------------------------------------------------------------------
# 1. BUILD COMPLETE C1-C113 EXCLUSION POOL (LOCAL + ALL R2 CLUSTERS)
# ------------------------------------------------------------------------------
def build_exclusion_pool():
    cache_p = OUT_DIR / "prior_excluded_c1_c113.json"
    if cache_p.exists() and cache_p.stat().st_size > 10000:
        pool = json.loads(cache_p.read_text(encoding="utf-8"))
        print(f"[EXCL] Loaded cached C1-C113 pool: {len(pool['pmids'])} PMIDs, {len(pool['dois'])} DOIs.")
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
        if "cluster_C114" in str(fp) or "/venv/" in str(fp) or "/harvested_" in str(fp) or "/pmc_xml" in str(fp):
            continue
        if fp.suffix.lower() not in (".json", ".csv", ".md", ".tsv"):
            continue
        if fp.stat().st_size > 25 * 1024 * 1024:
            continue
        # Only scan cluster/cohort summary/manifest/hits/enumerated/report files
        name_l = fp.name.lower()
        if not any(k in name_l for k in ("summary", "hits", "enumerat", "manifest", "excluded", "need_inst", "report", "stats", "cohort", "paper", "audit")):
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

    # Explicitly enforce C73/C90 seed PMIDs just in case
    for seed_pm in ("38693121", "38514666", "41339550", "40664653", "39779911", "37679556", "42271086",
                    "41981336", "40045031", "40595466", "42711296", "41436871", "31974378", "38332012"):
        pmids.add(seed_pm)

    pool = {"r2_files_scanned": r2_files, "pmids": sorted(pmids), "dois": sorted(dois)}
    (OUT_DIR / "prior_excluded_c1_c113.json").write_text(json.dumps(pool), encoding="utf-8")
    print(f"[EXCL] Scanned {r2_files} R2 files + local -> {len(pmids)} unique prior PMIDs, {len(dois)} unique prior DOIs.")
    return pmids, dois

# ------------------------------------------------------------------------------
# 2. RETRACTION WATCH MACRO PROFILE FOR SHANGHAITECH & WIV CAS
# ------------------------------------------------------------------------------
def query_rw_macro():
    db = next((p for p in RW_DB_CANDIDATES if p.exists()), None)
    if not db:
        # fallback glob
        cands = list(ROOT.rglob("*retraction_watch*.sqlite"))
        db = cands[0] if cands else None
    if not db:
        return {"error": "retraction_watch.sqlite not found"}
    con = sqlite3.connect(str(db))
    cur = con.cursor()
    tbls = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    tbl = next((t for t in tbls if "retract" in t.lower()), tbls[0])
    cols = [r[1] for r in cur.execute(f"PRAGMA table_info({tbl})").fetchall()]
    print(f"[RW SCHEMA] table={tbl} cols={cols}")
    inst_col = next((c for c in cols if "inst" in c.lower()), cols[0])
    nat_col = next((c for c in cols if "nature" in c.lower()), None)
    reas_col = next((c for c in cols if "reason" in c.lower()), None)
    yr_col = next((c for c in cols if "retraction" in c.lower() and "date" in c.lower()), None)
    pmid_col = next((c for c in cols if "pmid" in c.lower() or "pubmed" in c.lower()), None)

    def inst_stats(like_clauses):
        where = " OR ".join([f"LOWER({inst_col}) LIKE ?" for _ in like_clauses])
        sel = ", ".join([c if c else "''" for c in (pmid_col, nat_col, yr_col, reas_col, inst_col)])
        rows = cur.execute(f"SELECT {sel} FROM {tbl} WHERE {where}", like_clauses).fetchall()
        retr = [r for r in rows if not nat_col or (r[1] and "retraction" in str(r[1]).lower())]
        return {
            "total_rw_records": len(rows),
            "retraction_records": len(retr),
            "sample_reasons": Counter(x.strip() for r in rows for x in str(r[3] or "").split(";") if x.strip()).most_common(6),
            "pmids": sorted({str(r[0]).strip() for r in rows if r[0] and str(r[0]).strip().isdigit()}),
        }

    out = {
        "db_path": str(db),
        "shanghaitech": inst_stats(["%shanghaitech%", "%shanghai tech university%"]),
        "wiv_cas": inst_stats(["%wuhan institute of virology%"]),
        "sustech_ref": inst_stats(["%southern university of science and technology%", "%sustech%"]),
        "westlake_ref": inst_stats(["%westlake university%"]),
        "nibs_ref": inst_stats(["%national institute of biological sciences, beijing%", "%national institute of biological sciences%beijing%"]),
        "cas_ion_ref": inst_stats(["%institute of neuroscience%shanghai%", "%center for excellence in brain science%"]),
    }
    con.close()
    print("[RW MACRO] ShanghaiTech:", out["shanghaitech"]["total_rw_records"],
          "| WIV CAS:", out["wiv_cas"]["total_rw_records"],
          "| SUSTech:", out["sustech_ref"]["total_rw_records"],
          "| Westlake:", out["westlake_ref"]["total_rw_records"],
          "| NIBS:", out["nibs_ref"]["total_rw_records"])
    return out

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
        except Exception as e:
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

# Open-Source-Data journal filter for Arm 1 Ring-3 baselines (Nature/Springer/BMC/eLife/PLOS)
OA_SOURCE_JOURNALS = (
    '("Nature"[ta] OR "Nat Commun"[ta] OR "Nat Methods"[ta] OR "Nat Neurosci"[ta] OR "Nat Biotechnol"[ta] '
    'OR "Nat Cell Biol"[ta] OR "Nat Med"[ta] OR "Nat Struct Mol Biol"[ta] OR "Nat Immunol"[ta] OR "Nat Metab"[ta] '
    'OR "Nat Genet"[ta] OR "Nat Microbiol"[ta] OR "Nat Chem Biol"[ta] OR "Nat Aging"[ta] OR "Nat Cancer"[ta] '
    'OR "Nat Plants"[ta] OR "Nat Mach Intell"[ta] OR "Nat Chem"[ta] OR "Nat Protoc"[ta] OR "Nat Cardiovasc Res"[ta] '
    'OR "Commun Biol"[ta] OR "Cell Res"[ta] OR "Cell Discov"[ta] OR "Signal Transduct Target Ther"[ta] '
    'OR "Cell Death Dis"[ta] OR "Cell Death Differ"[ta] OR "BMC Biol"[ta] OR "Genome Biol"[ta] '
    'OR "Elife"[ta] OR "PLoS Biol"[ta] OR "PLoS Pathog"[ta] OR "PLoS Genet"[ta] '
    'OR "Emerg Microbes Infect"[ta] OR "J Virol"[ta] OR "Cell Mol Immunol"[ta] OR "Mol Psychiatry"[ta])'
)

def norm_pi(name):
    return re.sub(r"[^a-z]", "", name.lower())

def last_au_matches(paper, kws):
    if not paper.get("authors"):
        return False
    la = paper["authors"][-1]
    aff = " ".join(la.get("affiliations", [])).lower()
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
    # Also check all affiliations if specific author lacked <Affiliation> tag
    all_aff = " ".join(af for a in paper.get("authors", []) for af in a.get("affiliations", [])).lower()
    if excl_kws and any(ek in all_aff for ek in excl_kws):
        return False
    has_name = any(a["last_name"].lower() == pi_surname and a["fore_name"].lower().replace("-", " ").startswith(pi_given_prefix) for a in paper.get("authors", []))
    return has_name and any(k in all_aff for k in aff_kws)

def main():
    prior_pmids, prior_dois = build_exclusion_pool()
    rw_macro = query_rw_macro()

    # Macro PubMed errata counts for ShanghaiTech & WIV CAS (2016-2026)
    _, st_total_pm = esearch('("ShanghaiTech University"[ad] OR "Shanghai Tech University"[ad]) AND 2016:2026[dp]', retmax=1)
    _, st_err_pm = esearch('("ShanghaiTech University"[ad] OR "Shanghai Tech University"[ad]) AND "Published Erratum"[pt] AND 2016:2026[dp]', retmax=1)
    _, wiv_total_pm = esearch('"Wuhan Institute of Virology"[ad] AND 2016:2026[dp]', retmax=1)
    _, wiv_err_pm = esearch('"Wuhan Institute of Virology"[ad] AND "Published Erratum"[pt] AND 2016:2026[dp]', retmax=1)
    pubmed_inst_macro = {
        "shanghaitech_pubmed_2016_2026": st_total_pm,
        "shanghaitech_errata_2016_2026": st_err_pm,
        "wiv_cas_pubmed_2016_2026": wiv_total_pm,
        "wiv_cas_errata_2016_2026": wiv_err_pm,
    }
    print("[PUBMED MACRO]", pubmed_inst_macro)

    HUB_SPECS = [
        # --- ARM 1: PURE INTERNAL DISTINCT SENIOR-PI RING-3 BASELINES (1 PAPER / SENIOR PI!) ---
        ("C114_Arm1_ShanghaiTech",
         f'("ShanghaiTech University"[ad] OR "Shanghai Tech University"[ad]) AND 2021:2026[dp] AND {OA_SOURCE_JOURNALS} NOT "Review"[pt]',
         320, "arm1_st"),
        ("C114_Arm1_WIV_CAS",
         f'"Wuhan Institute of Virology"[ad] AND 2021:2026[dp] AND {OA_SOURCE_JOURNALS} NOT "Review"[pt]',
         320, "arm1_wiv"),
        # --- ARM 2: C90 FIVE-HUB RING-1 CAREER ESCALATIONS (2016-2026) ---
        ("C114_Arm2_CAMS_PingpingLi",
         '"Li Pingping"[au] AND ("Materia Medica"[ad] OR "Peking Union"[ad] OR "Chinese Academy of Medical Sciences"[ad] OR "Bioactive Substance"[ad]) AND 2016:2026[dp]',
         250, "a2_ppli"),
        ("C114_Arm2_ION_ZhenLiu_QiangSun",
         '(("Liu Zhen"[au] OR "Sun Qiang"[au]) AND ("Institute of Neuroscience"[ad] OR "Brain Science and Intelligence Technology"[ad] OR "CEBSIT"[ad])) AND 2016:2026[dp]',
         250, "a2_zliu"),
        ("C114_Arm2_ION_HaiboZhou",
         '"Zhou Haibo"[au] AND ("Institute of Neuroscience"[ad] OR "Brain Science and Intelligence Technology"[ad] OR "CEBSIT"[ad]) AND 2016:2026[dp]',
         200, "a2_hzhou"),
        ("C114_Arm2_WIV_MinHuaLuo",
         '("Luo Min-Hua"[au] OR "Luo Minhua"[au]) AND ("Wuhan Institute of Virology"[ad] OR "Brain Science and Intelligence Technology"[ad] OR "Virology"[ad]) AND 2016:2026[dp]',
         200, "a2_mhluo"),
        ("C114_Arm2_Fudan_DuojiaoWu_YanLu",
         '(("Wu Duojiao"[au] AND ("Fudan"[ad] OR "Zhongshan"[ad])) OR ("Lu Yan"[au] AND ("Zhongshan Hospital"[ad] OR "Fudan University"[ad]) AND ("Metabolism"[ad] OR "Endocrinology"[ad] OR "Liver"[ad] OR "Immunology"[ad] OR "Biomedical Sciences"[ad]))) AND 2016:2026[dp]',
         250, "a2_fudan"),
        ("C114_Arm2_AHMU_GangqiaoZhou",
         '"Zhou Gangqiao"[au] AND ("Anhui Medical"[ad] OR "Radiation Medicine"[ad] OR "Academy of Military Medical"[ad] OR "State Key Laboratory of Proteomics"[ad]) AND 2016:2026[dp]',
         200, "a2_gzhou"),
        ("C114_Arm2_AHMU_ZongweiLi",
         '"Li Zongwei"[au] AND "Anhui Medical"[ad] AND 2016:2026[dp]',
         200, "a2_zwli"),
        ("C114_Arm2_AHMU_JiajieTu",
         '"Tu Jiajie"[au] AND "Anhui Medical"[ad] AND 2016:2026[dp]',
         200, "a2_jjtu"),
    ]

    hub_papers = {}
    hub_summary = {}
    skipped_overlap = Counter()
    purged_homonym_or_noninternal = Counter()
    seen_in_c114_pmids = set()
    seen_in_c114_dois = set()

    # Run Arm 2 FIRST so Arm 2 career labs claim their own papers before Arm 1 institutional pools!
    # Wait: reorder execution Arm 2 first, then Arm 1, so Min-Hua Luo / Zhen Liu / etc. never leak into Arm 1!
    EXEC_ORDER = HUB_SPECS[2:] + HUB_SPECS[:2]

    for hub, query, rmax, mode in EXEC_ORDER:
        ids, tot_cnt = esearch(query, retmax=rmax)
        raw = efetch_batch(ids)
        kept = []
        arm1_pi_seen = set()
        for p in raw:
            pm = p["pmid"]
            doi_l = p["doi"].lower().strip()
            if pm in prior_pmids or (doi_l and doi_l in prior_dois):
                skipped_overlap[hub] += 1
                continue
            if pm in seen_in_c114_pmids or (doi_l and doi_l in seen_in_c114_dois):
                skipped_overlap[f"{hub}_cross_c114"] += 1
                continue
            if p["is_notice"]:
                continue

            # Strict disambiguation / pure-internal senior-PI gate
            ok = True
            if mode == "arm1_st":
                # Pure internal senior PI: LAST author MUST be ShanghaiTech University!
                if p["is_review"] or not last_au_matches(p, ("shanghaitech", "shanghai tech university")):
                    ok = False
                else:
                    # Keep up to 3 candidate papers per senior PI in Step 1 so Step 2 can pick 1 verified open-Excel paper per distinct senior PI!
                    pi_key = norm_pi(p["authors"][-1]["full_name"])
                    # Track PI multiplicity later in Step 2 harvest (strict 1 paper / distinct PI!)
                    p["senior_pi_key"] = pi_key
            elif mode == "arm1_wiv":
                # Pure internal senior PI: LAST author MUST be Wuhan Institute of Virology, excl. Min-Hua Luo!
                if p["is_review"] or not last_au_matches(p, ("wuhan institute of virology",)):
                    ok = False
                else:
                    pi_key = norm_pi(p["authors"][-1]["full_name"])
                    if "minhualuo" in pi_key or "luominhua" in pi_key:
                        ok = False
                    else:
                        p["senior_pi_key"] = pi_key
            elif mode == "a2_ppli":
                ok = any_au_matches(p, "li", "ping", ("materia medica", "peking union", "chinese academy of medical sciences", "bioactive substance"))
            elif mode == "a2_zliu":
                ok = (any_au_matches(p, "liu", "zhen", ("institute of neuroscience", "brain science and intelligence technology", "cebsit")) or
                      any_au_matches(p, "sun", "qiang", ("institute of neuroscience", "brain science and intelligence technology", "cebsit")))
            elif mode == "a2_hzhou":
                ok = any_au_matches(p, "zhou", "haibo", ("institute of neuroscience", "brain science and intelligence technology", "cebsit"))
            elif mode == "a2_mhluo":
                ok = any_au_matches(p, "luo", "min", ("wuhan institute of virology", "brain science and intelligence technology", "virology"))
            elif mode == "a2_fudan":
                ok = (any_au_matches(p, "wu", "duojiao", ("fudan", "zhongshan")) or
                      any_au_matches(p, "lu", "yan", ("fudan", "zhongshan")))
            elif mode == "a2_gzhou":
                ok = any_au_matches(p, "zhou", "gangqiao", ("anhui medical", "radiation medicine", "military medical", "proteomics"))
            elif mode == "a2_zwli":
                ok = any_au_matches(p, "li", "zongwei", ("anhui medical",))
            elif mode == "a2_jjtu":
                ok = any_au_matches(p, "tu", "jiajie", ("anhui medical",))

            if not ok:
                purged_homonym_or_noninternal[hub] += 1
                continue

            p["hub"] = hub
            kept.append(p)
            seen_in_c114_pmids.add(pm)
            if doi_l:
                seen_in_c114_dois.add(doi_l)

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
        "hub_summary": hub_summary,
        "hub_papers": hub_papers,
    }
    (OUT_DIR / "step1_c114_enumerated.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("=== STEP 1 COMPLETE! Saved step1_c114_enumerated.json ===")

if __name__ == "__main__":
    main()

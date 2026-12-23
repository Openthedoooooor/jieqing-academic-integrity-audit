#!/usr/bin/env python3
"""
Cluster C106 — Step 2:
1. Build strict global deduplication index across ALL prior clusters on R2 (C1-C105, esp. C78, C87, C89, C102, Iter 20).
2. Discover & strictly disambiguate ARM 2 (5 C87 Ring-1 Escalations, 2015-2026):
   - Yaou Liu (Beijing Tiantan Hosp CMU)
   - Yulin Li / Jie Du (Beijing Anzhen Hosp CMU)
   - Ya-Yun Wang (FMMU Mitochondrial Plasticity Lab)
   - Lina Niu (FMMU School of Stomatology)
   - Min Zhao (Shanghai Mental Health Center Director)
3. Discover ARM 3 (Dual Western/Northwest China Independent Ring-3 Baselines, 1 paper per unique senior PI!):
   - Lanzhou University (LZU: SLS / Basic Med / 1st & 2nd Hospitals) — target >=15 open-Excel primary-led papers
   - Second Affiliated Hospital of Xi'an Jiaotong University (XJTU 2nd Hosp) — target >=15 open-Excel papers
4. Compute Macro Retraction Watch (74,615 SQLite) + PubMed Retraction/Errata profiles for BOTH LZU & XJTU 2nd Hosp,
   plus Retraction Watch & PubMed Retraction/Errata check on all Arm 2 hubs!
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
OUT = ROOT / "cluster_C106_global_xml_comments_tiantan_lzu_xjtu2"
OUT.mkdir(parents=True, exist_ok=True)
RW_DB = ROOT / "text_citation" / "data" / "retraction_watch.sqlite"

SOURCE_DATA_JOURNALS = (
    '("Nat Commun"[TA] OR "Commun Biol"[TA] OR "Commun Med"[TA] OR "Nat Metab"[TA] OR "Nat Aging"[TA] '
    'OR "Nat Med"[TA] OR "Nat Neurosci"[TA] OR "Nat Cell Biol"[TA] OR "Nat Immunol"[TA] OR "Nat Chem Biol"[TA] '
    'OR "Nat Microbiol"[TA] OR "Nat Struct Mol Biol"[TA] OR "Nat Biomed Eng"[TA] OR "Nat Cancer"[TA] '
    'OR "Nat Cardiovasc Res"[TA] OR "Nat Plants"[TA] OR "Nat Food"[TA] OR "Nat Mental Health"[TA] '
    'OR "Nat Ment Health"[TA] OR "Nat Mater"[TA] OR "Nat Nanotechnol"[TA] OR "Nature"[TA] '
    'OR "Exp Mol Med"[TA] OR "Bone Res"[TA] OR "Cell Discov"[TA] OR "Signal Transduct Target Ther"[TA] '
    'OR "Cell Death Differ"[TA] OR "EMBO J"[TA] OR "EMBO Mol Med"[TA] OR "EMBO Rep"[TA] '
    'OR "J Clin Invest"[TA] OR "Elife"[TA] OR "PLoS Biol"[TA] OR "Transl Psychiatry"[TA] OR "Mol Psychiatry"[TA])'
)

def safe_get(url, timeout=25):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "C106Audit/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            time.sleep(1.0 + attempt)
    return b""

def esearch_pmids(query, retmax=500):
    u = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax={retmax}&retmode=json&term=" + urllib.parse.quote(query)
    data = safe_get(u)
    if not data:
        return [], 0
    j = json.loads(data.decode("utf-8", "ignore"))
    res = j.get("esearchresult", {})
    return res.get("idlist", []), int(res.get("count", 0))

def efetch_articles(pmids):
    articles = []
    for i in range(0, len(pmids), 60):
        chunk = pmids[i:i+60]
        u = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id={','.join(chunk)}"
        raw = safe_get(u, timeout=30)
        if not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
            year = (art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4]
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi": doi = (aid.text or "").strip().lower()
                elif t == "pmc": pmcid = (aid.text or "").strip().upper()
            ptypes = [pt.text or "" for pt in art.findall(".//PublicationTypeList/PublicationType")]
            aus = []
            for au in art.findall(".//AuthorList/Author"):
                fn = (au.findtext("ForeName") or "").strip()
                ln = (au.findtext("LastName") or "").strip()
                affs = [(af.text or "").strip() for af in au.findall(".//AffiliationInfo/Affiliation")]
                aus.append({"fn": fn, "ln": ln, "name": f"{fn} {ln}".strip(), "affs": affs})
            articles.append({
                "pmid": pmid, "pmcid": pmcid, "doi": doi, "year": year,
                "journal": journal, "title": title, "ptypes": ptypes, "authors": aus,
                "last_author": aus[-1]["name"] if aus else "",
                "last_aff": " ; ".join(aus[-1]["affs"]) if aus else "",
            })
        time.sleep(0.35)
    return articles

def build_strict_global_dedup():
    """Collect genuinely audited DOIs/PMCs/PMIDs across ALL prior clusters (C1-C105, cohort_jieqing, etc.)."""
    dois, pmcs, pmids = set(), set(), set()
    # Explicit mandatory exclusions
    pmcs.update(["PMC10950862", "PMC13845060", "PMC8185077", "PMC11929859", "PMC13737150", "PMC12804980", "PMC12102147"])
    n_clusters = 0
    for d in sorted(ROOT.glob("cluster_C*")):
        if d.name.startswith("cluster_C106"):
            continue
        n_clusters += 1
        # 1. Hit CSVs, summary JSONs, harvest_manifest.json, audit_results raw JSONs
        for pat in ("*hit*.csv", "*summary*.json", "harvest_manifest.json", "audit_results/*raw*.json", "*verified*.csv"):
            for fp in d.glob(pat):
                if not fp.is_file() or fp.stat().st_size > 40_000_000:
                    continue
                txt = fp.read_text(encoding="utf-8", errors="ignore")
                for m in re.findall(r"10\.\d{4,9}/[^\s,;\"'<>}\]]+", txt):
                    dois.add(m.lower().rstrip(".)]"))
                for m in re.findall(r"PMC\d{5,}", txt, re.I):
                    pmcs.add(m.upper())
                for m in re.findall(r"PMID[_:\"]?\s*(\d{7,9})", txt, re.I):
                    pmids.add(m)
        # 2. Physical downloaded paper dirs/files
        for sub in ("harvest", "papers", "downloads", "xlsx", "source_data"):
            sd = d / sub
            if not sd.exists():
                continue
            for p in sd.rglob("*"):
                nm = p.name
                m = re.search(r"(PMC\d{5,})", nm, re.I)
                if m: pmcs.add(m.group(1).upper())
                m2 = re.search(r"PMID[_-]?(\d{7,9})", nm, re.I)
                if m2: pmids.add(m2.group(1))
    print(f"[DEDUP] Scanned {n_clusters} prior cluster dirs -> {len(dois)} DOIs, {len(pmcs)} PMCs, {len(pmids)} PMIDs", flush=True)
    return dois, pmcs, pmids

def load_rw_index():
    conn = sqlite3.connect(str(RW_DB))
    cur = conn.cursor()
    by_doi = {}
    by_pmid = {}
    inst_counts = Counter()
    for row in cur.execute("SELECT original_doi_norm, original_pmid, institution, retraction_nature, retraction_date_iso, reason, title FROM retractions"):
        doi_n, pmid_n, inst, nat, dt, rsn, ttl = row
        info = {"nature": nat, "date": dt, "reason": rsn, "title": ttl, "institution": inst}
        if doi_n: by_doi[doi_n.lower().strip()] = info
        if pmid_n and str(pmid_n).isdigit(): by_pmid[str(pmid_n)] = info
        il = (inst or "").lower()
        if "lanzhou university" in il:
            inst_counts["Lanzhou University"] += 1
        if ("second affiliated hospital" in il or "second hospital" in il or "2nd affiliated hospital" in il) and ("xi'an jiaotong" in il or "xian jiaotong" in il):
            inst_counts["XJTU_2nd_Hospital"] += 1
        if ("first affiliated hospital" in il or "first hospital" in il) and ("xi'an jiaotong" in il or "xian jiaotong" in il):
            inst_counts["XJTU_1st_Hospital"] += 1
        if "xi'an jiaotong university" in il or "xian jiaotong university" in il:
            inst_counts["XJTU_All"] += 1
    conn.close()
    return by_doi, by_pmid, dict(inst_counts)

def is_retracted_or_erratum(ptypes):
    low = " ".join(ptypes).lower()
    is_ret = "retracted publication" in low or "retraction of publication" in low
    is_err = "published erratum" in low or "corrigendum" in low
    return is_ret, is_err

def filter_hub(articles, match_fn, sd_dois, sd_pmcs, sd_pmids, rw_doi, rw_pmid, hub_name):
    kept, retrs, errs, skipped = [], [], [], 0
    for a in articles:
        if not match_fn(a):
            continue
        is_ret, is_err = is_retracted_or_erratum(a["ptypes"])
        rw_hit = rw_doi.get(a["doi"]) or rw_pmid.get(a["pmid"])
        if is_ret or rw_hit:
            retrs.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["year"], "journal": a["journal"], "title": a["title"][:140], "rw": rw_hit})
            continue
        if is_err:
            errs.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["year"], "journal": a["journal"], "title": a["title"][:140]})
            continue
        if (a["doi"] and a["doi"] in sd_dois) or (a["pmcid"] and a["pmcid"] in sd_pmcs) or (a["pmid"] in sd_pmids):
            skipped += 1
            continue
        rec = {
            "hub": hub_name,
            "key": a["pmcid"] if a["pmcid"] else f"PMID_{a['pmid']}",
            "pmid": a["pmid"], "pmcid": a["pmcid"], "doi": a["doi"],
            "year": a["year"], "journal": a["journal"], "title": a["title"],
            "last_author": a["last_author"], "last_aff": a["last_aff"][:180],
        }
        kept.append(rec)
    print(f"  [{hub_name:24s}] kept={len(kept):3d} | skipped_prior={skipped:3d} | retractions={len(retrs):2d} | errata={len(errs):2d} | nat1038={sum(1 for r in kept if r['doi'].startswith('10.1038/')):2d} | pmc={sum(1 for r in kept if r['pmcid']):3d}", flush=True)
    return kept, retrs, errs, skipped

def main():
    t0 = time.time()
    sd_dois, sd_pmcs, sd_pmids = build_strict_global_dedup()
    rw_doi, rw_pmid, rw_inst = load_rw_index()
    print(f"[RW] Retraction Watch institutional counts: {rw_inst}", flush=True)

    portfolios = {"meta": {"generated_at": time.strftime("%Y-%m-%d %H:%M:%S"), "rw_inst_counts": rw_inst}, "hubs": {}, "context": {}}

    # ==================== ARM 2: 5 C87 RING-1 ESCALATIONS ====================
    print("\n=== ARM 2: DISCOVERING 5 RING-1 ESCALATIONS (STRICT DISAMBIGUATION) ===", flush=True)

    # 2.1 Yaou Liu (Beijing Tiantan Hospital CMU)
    pmids_liu, _ = esearch_pmids('("Liu Yaou"[Author] OR ("Liu Y"[Author] AND ("Tiantan"[Affiliation] OR "Xuanwu"[Affiliation]))) AND 2015:2026[DP]', retmax=400)
    arts_liu = efetch_articles(pmids_liu)
    def m_yaou(a):
        for au in a["authors"]:
            if au["ln"].lower() == "liu" and au["fn"].replace("-", "").replace(" ", "").lower() in ("yaou", "yaoou"):
                af = " ".join(au["affs"]).lower()
                if any(k in af for k in ("tiantan", "capital medical", "xuanwu", "beijing")):
                    return True
        return False
    k_liu, r_liu, e_liu, sk_liu = filter_hub(arts_liu, m_yaou, sd_dois, sd_pmcs, sd_pmids, rw_doi, rw_pmid, "C106_A2_Yaou_Liu")
    portfolios["hubs"]["C106_A2_Yaou_Liu"] = k_liu
    portfolios["context"]["C106_A2_Yaou_Liu"] = {"retractions": r_liu, "errata": e_liu, "skipped_prior": sk_liu}

    # 2.2 Yulin Li / Jie Du (Beijing Anzhen Hospital CMU)
    pmids_anz, _ = esearch_pmids('(("Li Yulin"[Author] OR "Li Yu-Lin"[Author] OR "Du Jie"[Author]) AND ("Anzhen"[Affiliation] OR "Heart Lung and Blood Vessel"[Affiliation] OR "Capital Medical"[Affiliation])) AND 2015:2026[DP]', retmax=450)
    arts_anz = efetch_articles(pmids_anz)
    def m_anzhen(a):
        for au in a["authors"]:
            ln = au["ln"].lower()
            fn = au["fn"].replace("-", "").replace(" ", "").lower()
            af = " ".join(au["affs"]).lower()
            if ((ln == "li" and fn == "yulin") or (ln == "du" and fn == "jie")) and any(k in af for k in ("anzhen", "heart lung", "capital medical")):
                return True
        return False
    k_anz, r_anz, e_anz, sk_anz = filter_hub(arts_anz, m_anzhen, sd_dois, sd_pmcs, sd_pmids, rw_doi, rw_pmid, "C106_A2_YulinLi_JieDu")
    portfolios["hubs"]["C106_A2_YulinLi_JieDu"] = k_anz
    portfolios["context"]["C106_A2_YulinLi_JieDu"] = {"retractions": r_anz, "errata": e_anz, "skipped_prior": sk_anz}

    # 2.3 Ya-Yun Wang (FMMU Mitochondrial Plasticity Lab)
    pmids_yyw, _ = esearch_pmids('("Wang Ya-Yun"[Author] OR "Wang Yayun"[Author] OR ("Wang Y"[Author] AND "Mitochondrial Plasticity"[Affiliation])) AND 2015:2026[DP]', retmax=300)
    arts_yyw = efetch_articles(pmids_yyw)
    def m_yyw(a):
        for au in a["authors"]:
            if au["ln"].lower() == "wang" and au["fn"].replace("-", "").replace(" ", "").lower() == "yayun":
                af = " ".join(au["affs"]).lower()
                if any(k in af for k in ("fourth military", "air force", "airforce", "xijing", "xi-jing", "tangdu", "fmmu", "xi'an", "xian", "mitochondrial plasticity")):
                    return True
        return False
    k_yyw, r_yyw, e_yyw, sk_yyw = filter_hub(arts_yyw, m_yyw, sd_dois, sd_pmcs, sd_pmids, rw_doi, rw_pmid, "C106_A2_Yayun_Wang")
    portfolios["hubs"]["C106_A2_Yayun_Wang"] = k_yyw
    portfolios["context"]["C106_A2_Yayun_Wang"] = {"retractions": r_yyw, "errata": e_yyw, "skipped_prior": sk_yyw}

    # 2.4 Lina Niu (FMMU School of Stomatology)
    pmids_niu, _ = esearch_pmids('("Niu Lina"[Author] OR "Niu Li-Na"[Author]) AND 2015:2026[DP]', retmax=300)
    arts_niu = efetch_articles(pmids_niu)
    def m_niu(a):
        for au in a["authors"]:
            if au["ln"].lower() == "niu" and au["fn"].replace("-", "").replace(" ", "").lower() == "lina":
                af = " ".join(au["affs"]).lower()
                if any(k in af for k in ("fourth military", "air force", "airforce", "stomatolog", "oral", "fmmu", "xi'an", "xian")):
                    return True
        return False
    k_niu, r_niu, e_niu, sk_niu = filter_hub(arts_niu, m_niu, sd_dois, sd_pmcs, sd_pmids, rw_doi, rw_pmid, "C106_A2_Lina_Niu")
    portfolios["hubs"]["C106_A2_Lina_Niu"] = k_niu
    portfolios["context"]["C106_A2_Lina_Niu"] = {"retractions": r_niu, "errata": e_niu, "skipped_prior": sk_niu}

    # 2.5 Min Zhao (Shanghai Mental Health Center Director)
    pmids_mz, _ = esearch_pmids('("Zhao Min"[Author] AND ("Shanghai Mental Health"[Affiliation] OR "Psychotic Disorders"[Affiliation] OR "Shanghai Jiao Tong"[Affiliation])) AND 2015:2026[DP]', retmax=450)
    arts_mz = efetch_articles(pmids_mz)
    def m_mz(a):
        for au in a["authors"]:
            if au["ln"].lower() == "zhao" and au["fn"].replace("-", "").replace(" ", "").lower() == "min":
                af = " ".join(au["affs"]).lower()
                if any(k in af for k in ("mental health", "psychotic", "psychiatr", "smhc")):
                    return True
        return False
    k_mz, r_mz, e_mz, sk_mz = filter_hub(arts_mz, m_mz, sd_dois, sd_pmcs, sd_pmids, rw_doi, rw_pmid, "C106_A2_Min_Zhao")
    portfolios["hubs"]["C106_A2_Min_Zhao"] = k_mz
    portfolios["context"]["C106_A2_Min_Zhao"] = {"retractions": r_mz, "errata": e_mz, "skipped_prior": sk_mz}

    # ==================== ARM 3: DUAL WESTERN/NORTHWEST CHINA INDEPENDENT RING-3 BASELINES ====================
    print("\n=== ARM 3: DISCOVERING LZU & XJTU 2ND HOSPITAL RING-3 BASELINES (1 PAPER PER SENIOR PI!) ===", flush=True)

    # Macro PubMed profiles (2015-2026)
    macro = {}
    for label, aff_q in [
        ("Lanzhou_University", '("Lanzhou University"[Affiliation] OR "First Hospital of Lanzhou University"[Affiliation] OR "Second Hospital of Lanzhou University"[Affiliation])'),
        ("XJTU_2nd_Hospital", '("Second Affiliated Hospital of Xi\'an Jiaotong University"[Affiliation] OR "Second Affiliated Hospital, Xi\'an Jiaotong University"[Affiliation] OR "Second Hospital of Xi\'an Jiaotong University"[Affiliation] OR "2nd Affiliated Hospital of Xi\'an Jiaotong University"[Affiliation])'),
    ]:
        _, tot_15_26 = esearch_pmids(f"{aff_q} AND 2015:2026[DP]", retmax=1)
        _, ret_15_26 = esearch_pmids(f'{aff_q} AND 2015:2026[DP] AND ("Retracted Publication"[PT] OR "Retraction of Publication"[PT])', retmax=1)
        _, err_15_26 = esearch_pmids(f'{aff_q} AND 2015:2026[DP] AND "Published Erratum"[PT]', retmax=1)
        macro[label] = {
            "pubmed_2015_2026_total": tot_15_26,
            "pubmed_2015_2026_retractions": ret_15_26,
            "pubmed_2015_2026_errata": err_15_26,
            "rw_sqlite_count": rw_inst.get("Lanzhou University" if label == "Lanzhou_University" else "XJTU_2nd_Hospital", 0),
        }
        print(f"  [MACRO {label:20s}] PubMed 2015-2026={tot_15_26} | PM_Retr={ret_15_26} | PM_Errata={err_15_26} | RW_SQLite={macro[label]['rw_sqlite_count']}", flush=True)
    portfolios["meta"]["arm3_macro_profiles"] = macro

    # 3.1 Lanzhou University (LZU) — Strictly LZU Primary-Led (last author at LZU), 1 paper per unique last author!
    q_lzu = f'("Lanzhou University"[Affiliation] OR "First Hospital of Lanzhou University"[Affiliation] OR "Second Hospital of Lanzhou University"[Affiliation]) AND {SOURCE_DATA_JOURNALS} AND 2021:2026[DP]'
    pmids_lzu, cnt_lzu = esearch_pmids(q_lzu, retmax=300)
    print(f"  [LZU raw Source-Data journal hits 2021-2026]: {cnt_lzu} (fetched {len(pmids_lzu)})", flush=True)
    arts_lzu = efetch_articles(pmids_lzu)
    lzu_primary = []
    seen_lzu_pi = set()
    for a in arts_lzu:
        is_ret, is_err = is_retracted_or_erratum(a["ptypes"])
        if is_ret or is_err or a["doi"] in rw_doi or a["pmid"] in rw_pmid:
            continue
        if (a["doi"] and a["doi"] in sd_dois) or (a["pmcid"] and a["pmcid"] in sd_pmcs) or (a["pmid"] in sd_pmids):
            continue
        la_aff = a["last_aff"].lower()
        if "lanzhou university" not in la_aff:
            continue
        # Only biomedical/life/medical/chem-bio/hospital papers (skip pure astrophysics/high-energy physics if any)
        pi_key = a["last_author"].lower().strip()
        if not pi_key or pi_key in seen_lzu_pi:
            continue
        seen_lzu_pi.add(pi_key)
        # Classify LZU sub-unit
        su = "LZU_Hosp_1st_or_2nd" if ("hospital" in la_aff) else ("LZU_SLS_or_Med" if any(k in la_aff for k in ("life science", "medicine", "medical", "pharm", "stomatol", "public health", "ecology")) else "LZU_Chem_Other")
        lzu_primary.append({
            "hub": "C106_A3_LZU_Ring3", "stratum": "LZU_Primary_Led", "sub_unit": su,
            "key": a["pmcid"] if a["pmcid"] else f"PMID_{a['pmid']}",
            "pmid": a["pmid"], "pmcid": a["pmcid"], "doi": a["doi"],
            "year": a["year"], "journal": a["journal"], "title": a["title"],
            "last_author": a["last_author"], "last_aff": a["last_aff"][:180],
        })
    # Prioritize bio/med/hospital papers (top 45 distinct PIs to guarantee >=20 open-Excel -> clean n=15+!)
    lzu_primary.sort(key=lambda x: (0 if x["sub_unit"] in ("LZU_Hosp_1st_or_2nd", "LZU_SLS_or_Med") else 1, -int(x["year"] or 0)))
    lzu_selected = lzu_primary[:45]
    print(f"  [C106_A3_LZU_Ring3] Total unique-PI LZU Primary candidates={len(lzu_primary)} -> selected {len(lzu_selected)} (subunits={Counter(x['sub_unit'] for x in lzu_selected)})", flush=True)
    portfolios["hubs"]["C106_A3_LZU_Ring3"] = lzu_selected

    # 3.2 Second Affiliated Hospital of Xi'an Jiaotong University (XJTU 2nd Hosp) — 1 paper per unique senior PI!
    q_xjtu2 = f'("Second Affiliated Hospital of Xi\'an Jiaotong University"[Affiliation] OR "Second Affiliated Hospital, Xi\'an Jiaotong University"[Affiliation] OR "Second Hospital of Xi\'an Jiaotong University"[Affiliation] OR "2nd Affiliated Hospital of Xi\'an Jiaotong University"[Affiliation] OR "The Second Affiliated Hospital of Xi\'an Jiaotong"[Affiliation]) AND {SOURCE_DATA_JOURNALS} AND 2019:2026[DP]'
    pmids_x2, cnt_x2 = esearch_pmids(q_xjtu2, retmax=300)
    print(f"  [XJTU2 raw Source-Data journal hits 2019-2026]: {cnt_x2} (fetched {len(pmids_x2)})", flush=True)
    arts_x2 = efetch_articles(pmids_x2)
    x2_prim, x2_ext = [], []
    seen_x2_pi = set()
    for a in arts_x2:
        is_ret, is_err = is_retracted_or_erratum(a["ptypes"])
        if is_ret or is_err or a["doi"] in rw_doi or a["pmid"] in rw_pmid:
            continue
        if (a["doi"] and a["doi"] in sd_dois) or (a["pmcid"] and a["pmcid"] in sd_pmcs) or (a["pmid"] in sd_pmids):
            continue
        pi_key = a["last_author"].lower().strip()
        if not pi_key or pi_key in seen_x2_pi:
            continue
        seen_x2_pi.add(pi_key)
        la_aff = a["last_aff"].lower()
        is_prim = ("second affiliated hospital" in la_aff or "second hospital" in la_aff or "2nd affiliated hospital" in la_aff) and ("jiaotong" in la_aff or "xi'an" in la_aff or "xian" in la_aff)
        rec = {
            "hub": "C106_A3_XJTU2_Ring3",
            "stratum": "XJTU2_Primary_Led" if is_prim else "External_Led_CoAuthor",
            "sub_unit": "XJTU_2nd_Hospital" if is_prim else "Ext_with_XJTU2",
            "key": a["pmcid"] if a["pmcid"] else f"PMID_{a['pmid']}",
            "pmid": a["pmid"], "pmcid": a["pmcid"], "doi": a["doi"],
            "year": a["year"], "journal": a["journal"], "title": a["title"],
            "last_author": a["last_author"], "last_aff": a["last_aff"][:180],
        }
        if is_prim: x2_prim.append(rec)
        else: x2_ext.append(rec)
    x2_selected = x2_prim[:40] + x2_ext[:20]
    print(f"  [C106_A3_XJTU2_Ring3] Primary unique-PI={len(x2_prim)}, External unique-PI={len(x2_ext)} -> selected {len(x2_selected)}", flush=True)
    portfolios["hubs"]["C106_A3_XJTU2_Ring3"] = x2_selected

    (OUT / "c106_portfolios.json").write_text(json.dumps(portfolios, indent=2, ensure_ascii=False), encoding="utf-8")
    tot = sum(len(v) for v in portfolios["hubs"].values())
    print(f"\n=== STEP 2 C106 DISCOVERY COMPLETE in {time.time()-t0:.1f}s | total candidates={tot} ===", flush=True)

if __name__ == "__main__":
    main()

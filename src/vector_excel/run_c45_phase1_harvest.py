#!/usr/bin/env python3
"""Cluster C45 Phase 1 Harvester on R2:
- Pool C45-A1: IBP CAS Independent Ring-3 Baseline (2021-2026 Nature-portfolio, IBP-led, strictly excl Zusen Fan / Nian Liu)
- Pool C45-A2: PKU Chengqi Yi (2018-2026, separating independent vs Zusen Fan collabs)
- Pool C45-B1..B4: Ping Liang (PLAGH), Yi Lin (SJTU), Shaobo Xiao (HZAU), Hui Yang (CAS ION/CEBSIT) via OpenAlex ID + PubMed
Strictly excludes all DOIs/PMIDs already audited in C1-C25!"""
import csv
import json
import re
import socket
import sqlite3
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

_orig = socket.getaddrinfo
socket.getaddrinfo = lambda h, p, f=0, t=0, pr=0, fl=0: _orig(h, p, socket.AF_INET, t, pr, fl)

AUDIT_ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = AUDIT_ROOT / "cluster_C45_ibp_pku_tierA"
BASE.mkdir(parents=True, exist_ok=True)
RW_DB = AUDIT_ROOT / "text_citation/data/retraction_watch.sqlite"

UA = {"User-Agent": "AcademicIntegrityAudit/1.0 (mailto:audit@example.org)"}


def fetch_json(url, timeout=20, retries=2):
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8", errors="replace"))
        except Exception as e:
            if i == retries:
                return None
            time.sleep(0.8 * (i + 1))


def fetch_text(url, timeout=25, retries=2):
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception:
            if i == retries:
                return ""
            time.sleep(0.8 * (i + 1))


def load_c1_to_c25_exclusions():
    """Scan cluster_C1..C25 JSON/CSV files to build exact already-audited PMID & DOI sets."""
    excl_pmids = set()
    excl_dois = set()
    c_dirs = sorted(AUDIT_ROOT.glob("cluster_C*"))
    for d in c_dirs:
        m = re.match(r"cluster_C(\d+)_", d.name)
        if not m:
            continue
        cnum = int(m.group(1))
        if cnum > 25:
            continue
        for fp in list(d.glob("*.json")) + list(d.glob("*.csv")):
            if fp.stat().st_size > 25 * 1024 * 1024:
                continue
            try:
                txt = fp.read_text(encoding="utf-8", errors="ignore")
                # Only extract DOIs & PMIDs from audit summaries / verified hits / phase2 audited lists
                if any(k in fp.name.lower() for k in ("summary", "verified", "hits", "audited", "phase2", "complete", "report")):
                    for pm in re.findall(r'"pmid"\s*:\s*"?(\d{7,9})"?', txt):
                        excl_pmids.add(pm)
                    for dm in re.findall(r'10\.\d{4,9}/[^\s"\'<>,;\]\)]+', txt):
                        excl_dois.add(dm.rstrip(".").lower())
            except Exception:
                pass
    # Explicitly ensure C25 audited xlsx papers (incl. extra24 & C7 bridge & C11 seeds) are excluded!
    for sub in ("cluster_C25_ibp_sysucc_zzu/downloads/xlsx", "cluster_C25_ibp_sysucc_zzu/downloads/xlsx_extra24", "cluster_C11_zzu_pnas"):
        p = AUDIT_ROOT / sub
        if p.exists():
            for child in p.rglob("*"):
                if child.is_dir() and re.fullmatch(r"\d{7,9}", child.name):
                    excl_pmids.add(child.name)
    print(f"Loaded C1-C25 exclusion sets: {len(excl_pmids)} PMIDs, {len(excl_dois)} DOIs", flush=True)
    return excl_pmids, excl_dois


def esearch_pmids(term, retmax=500):
    q = urllib.parse.quote(term)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retmax={retmax}&retmode=json"
    js = fetch_json(url)
    if not js:
        return []
    return js.get("esearchresult", {}).get("idlist", [])


def openalex_author_works(oa_author_id, min_year=2018, max_year=2026):
    """Fetch all works (DOIs & PMIDs) for a disambiguated OpenAlex Author ID."""
    works = []
    cursor = "*"
    while cursor:
        url = (
            f"https://api.openalex.org/works?filter=author.id:{oa_author_id},"
            f"publication_year:{min_year}-{max_year}&per-page=200&cursor={urllib.parse.quote(cursor)}"
            f"&select=id,doi,ids,title,publication_year,is_retracted,type,primary_location,authorships"
        )
        js = fetch_json(url)
        if not js:
            break
        res = js.get("results", [])
        if not res:
            break
        works.extend(res)
        cursor = js.get("meta", {}).get("next_cursor")
        if len(works) >= 600:
            break
        time.sleep(0.15)
    pmids = []
    dois = []
    for w in works:
        if w.get("type") in ("paratext", "erratum", "retraction", "editorial"):
            continue
        ids = w.get("ids") or {}
        pm = ids.get("pmid", "")
        if pm:
            m = re.search(r"(\d+)$", pm)
            if m:
                pmids.append(m.group(1))
        d = (w.get("doi") or "").replace("https://doi.org/", "").strip().lower()
        if d:
            dois.append(d)
    return list(dict.fromkeys(pmids)), list(dict.fromkeys(dois)), len(works)


def efetch_pubmed_batch(pmids):
    """Fetch structured PubMed XML records in batches of 100."""
    records = []
    for i in range(0, len(pmids), 100):
        batch = pmids[i:i + 100]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(batch)}&retmode=xml"
        xml_txt = fetch_text(url, timeout=30)
        if not xml_txt:
            continue
        try:
            root = ET.fromstring(xml_txt)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
            yr = (
                art.findtext(".//Journal/JournalIssue/PubDate/Year")
                or (art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
                or ""
            ).strip()
            pub_year = int(yr) if yr.isdigit() else 0
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi" and not doi:
                    doi = (aid.text or "").strip().lower()
                elif t == "pmc" and not pmcid:
                    pmcid = (aid.text or "").strip()
            ptypes = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            is_ret = any("Retracted Publication" in p for p in ptypes)
            is_notice = any(p in ("Retraction of Publication", "Published Erratum", "Expression of Concern") for p in ptypes)
            has_err = any(
                c.attrib.get("RefType") in ("ErratumIn", "UpdateIn", "CorrectedandRepublishedIn")
                for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections")
            )
            has_ret_in = any(
                c.attrib.get("RefType") in ("RetractionIn", "ExpressionOfConcernIn")
                for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections")
            )
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                fn = (au.findtext("ForeName") or "").strip()
                ln = (au.findtext("LastName") or "").strip()
                nm = f"{fn} {ln}".strip() or (au.findtext("CollectiveName") or "").strip()
                affs = ["".join(af.itertext()).strip() for af in au.findall(".//AffiliationInfo/Affiliation")]
                authors.append({"name": nm, "affiliations": affs})
            records.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "pub_year": pub_year,
                "iso_journal": journal,
                "title": title,
                "authors": authors,
                "first_author": authors[0]["name"] if authors else "",
                "last_author": authors[-1]["name"] if authors else "",
                "pub_types": ptypes,
                "is_retracted": bool(is_ret or has_ret_in),
                "is_notice": bool(is_notice),
                "has_erratum": bool(has_err),
            })
        time.sleep(0.35)
    return records


def query_rw_by_dois_and_names(all_dois, name_queries):
    """Query local retraction_watch.sqlite read-only for DOI matches & author histories."""
    out = {"doi_hits": {}, "author_histories": {}}
    if not RW_DB.exists():
        return out
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tbl = cur.fetchone()[0]
    cur.execute(f"PRAGMA table_info({tbl})")
    cols = [r[1] for r in cur.fetchall()]
    doi_col = next((c for c in cols if "originalpaperdoi" in c.lower() or c.lower() == "doi"), None)
    auth_col = next((c for c in cols if "author" in c.lower()), None)
    title_col = next((c for c in cols if "title" in c.lower()), None)
    journ_col = next((c for c in cols if "journal" in c.lower()), None)
    inst_col = next((c for c in cols if "institution" in c.lower()), None)
    nature_col = next((c for c in cols if "retractionnature" in c.lower()), None)
    reason_col = next((c for c in cols if "reason" in c.lower()), None)
    date_col = next((c for c in cols if "retractiondate" in c.lower()), None)

    if doi_col and all_dois:
        doi_list = list(all_dois)
        for i in range(0, len(doi_list), 200):
            chunk = doi_list[i:i + 200]
            ph = ",".join("?" * len(chunk))
            sql = f"SELECT LOWER({doi_col}), {title_col}, {journ_col}, {auth_col}, {nature_col}, {reason_col}, {date_col} FROM {tbl} WHERE LOWER({doi_col}) IN ({ph})"
            for row in cur.execute(sql, chunk):
                out["doi_hits"][row[0]] = {
                    "title": row[1], "journal": row[2], "authors": row[3],
                    "nature": row[4], "reason": row[5], "date": row[6],
                }
    if auth_col:
        for label, pat in name_queries.items():
            sql = f"SELECT {doi_col}, {title_col}, {journ_col}, {auth_col}, {inst_col}, {nature_col}, {reason_col}, {date_col} FROM {tbl} WHERE {auth_col} LIKE ? LIMIT 40"
            rows = []
            for row in cur.execute(sql, (f"%{pat}%",)):
                rows.append({
                    "doi": row[0], "title": row[1], "journal": row[2], "authors": row[3],
                    "institution": row[4], "nature": row[5], "reason": row[6], "date": row[7],
                })
            out["author_histories"][label] = rows
    conn.close()
    return out


def has_author(rec, substr_list):
    for au in rec.get("authors", []):
        nm = au["name"].lower()
        for s in substr_list:
            if s.lower() in nm:
                return True
    return False


def main():
    t0 = time.time()
    excl_pmids, excl_dois = load_c1_to_c25_exclusions()

    # -------------------------------------------------------------------------
    # 1. Pool C45A1: IBP CAS Independent Ring-3 Baseline (2021-2026 Nature-portfolio, IBP-led, NO Zusen Fan!)
    # -------------------------------------------------------------------------
    print("\n=== Harvesting C45A1: IBP CAS Ring-3 Independent Baseline (2021-2026) ===", flush=True)
    ibp_q = (
        '("Institute of Biophysics"[Affiliation] AND "Chinese Academy of Sciences"[Affiliation]) '
        'AND ("Nature"[Journal] OR "Nat Commun"[Journal] OR "Nat Immunol"[Journal] OR "Nat Cell Biol"[Journal] '
        'OR "Nat Struct Mol Biol"[Journal] OR "Nat Metab"[Journal] OR "Nat Chem Biol"[Journal] '
        'OR "Nat Methods"[Journal] OR "Nat Microbiol"[Journal] OR "Nat Neurosci"[Journal] '
        'OR "Nat Genet"[Journal] OR "Nat Biotechnol"[Journal] OR "Nat Med"[Journal] '
        'OR "Signal Transduct Target Ther"[Journal] OR "Cell Discov"[Journal]) '
        'AND 2021:2026[DP] NOT ("Zusen Fan"[Author] OR "Nian Liu"[Author])'
    )
    ibp_raw_pmids = esearch_pmids(ibp_q, retmax=300)
    print(f"  IBP CAS raw PubMed Nature-portfolio hits (2021-2026): {len(ibp_raw_pmids)}", flush=True)
    ibp_recs = efetch_pubmed_batch(ibp_raw_pmids[:180])
    ibp_pure = []
    ibp_excl_c125, ibp_excl_fan, ibp_excl_nonlead = 0, 0, 0
    for r in ibp_recs:
        if r["is_notice"] or r["is_retracted"] or r["pub_year"] < 2021:
            continue
        if has_author(r, ["zusen fan", "fan zusen", "nian liu", "liu nian"]):
            ibp_excl_fan += 1
            continue
        if r["pmid"] in excl_pmids or (r["doi"] and r["doi"] in excl_dois):
            ibp_excl_c125 += 1
            continue
        # Verify genuinely IBP CAS-led (last OR penultimate author affiliated with Institute of Biophysics, CAS!)
        tail_affs = " | ".join(
            af for au in r["authors"][-3:] for af in au.get("affiliations", [])
        ).lower()
        if "institute of biophysics" not in tail_affs:
            ibp_excl_nonlead += 1
            continue
        if not r["doi"].startswith("10.1038/"):
            continue
        ibp_pure.append(r)
    # Sort so diverse senior PIs & OA PMCIDs come first (giving 30-55 diverse independent IBP labs to audit!)
    seen_pi_cnt = {}
    ibp_diverse = []
    # Prioritize PMCIDs & cap at 3 papers per senior PI so baseline truly reflects diverse IBP CAS labs!
    ibp_pure.sort(key=lambda x: (0 if x["pmcid"] else 1, -x["pub_year"], x["pmid"]))
    for r in ibp_pure:
        la = r["last_author"].lower()
        if seen_pi_cnt.get(la, 0) >= 3:
            continue
        seen_pi_cnt[la] = seen_pi_cnt.get(la, 0) + 1
        ibp_diverse.append(r)
        if len(ibp_diverse) >= 55:
            break
    print(f"  IBP CAS pure IBP-led 2021-2026 Nature papers: {len(ibp_pure)} (selected diverse pool={len(ibp_diverse)} across {len(seen_pi_cnt)} distinct senior PIs; excl_fan={ibp_excl_fan}, excl_c1_25={ibp_excl_c125}, excl_nonlead={ibp_excl_nonlead})", flush=True)

    # -------------------------------------------------------------------------
    # 2. Pool C45A2: PKU Chengqi Yi (2018-2026)
    # -------------------------------------------------------------------------
    print("\n=== Harvesting C45A2: PKU Chengqi Yi (2018-2026) ===", flush=True)
    # Find Chengqi Yi's exact OpenAlex Author ID first!
    yi_oa = fetch_json("https://api.openalex.org/authors?search=Chengqi+Yi&filter=affiliations.institution.id:I20231570&per-page=5")
    yi_oa_ids = [a["id"].split("/")[-1] for a in (yi_oa or {}).get("results", []) if "yi" in a.get("display_name", "").lower()][:2]
    print(f"  Chengqi Yi OpenAlex IDs: {yi_oa_ids}", flush=True)
    yi_pmids = set(esearch_pmids('("Chengqi Yi"[Author] OR "Yi C"[Author]) AND ("Peking University"[Affiliation] OR "Peking-Tsinghua"[Affiliation]) AND 2018:2026[DP]', retmax=250))
    for oid in yi_oa_ids:
        oa_p, _, n_w = openalex_author_works(oid, 2018, 2026)
        print(f"    OpenAlex {oid}: {n_w} works, {len(oa_p)} PMIDs", flush=True)
        yi_pmids.update(oa_p)
    yi_recs = efetch_pubmed_batch(sorted(yi_pmids))
    yi_pure, yi_excl_c125, yi_homonym = [], 0, 0
    for r in yi_recs:
        if r["is_notice"] or r["pub_year"] < 2018:
            continue
        if not has_author(r, ["chengqi yi", "yi chengqi"]):
            yi_homonym += 1
            continue
        all_affs = " | ".join(af for au in r["authors"] for af in au.get("affiliations", [])).lower()
        if "peking" not in all_affs and "beijing" not in all_affs and "changping" not in all_affs:
            yi_homonym += 1
            continue
        r["with_zusen_fan"] = has_author(r, ["zusen fan", "fan zusen"])
        if r["pmid"] in excl_pmids or (r["doi"] and r["doi"] in excl_dois):
            yi_excl_c125 += 1
            continue
        yi_pure.append(r)
    print(f"  Chengqi Yi pure non-C1-C25 papers (2018-2026): {len(yi_pure)} (with_ZusenFan={sum(1 for x in yi_pure if x['with_zusen_fan'])}, independent={sum(1 for x in yi_pure if not x['with_zusen_fan'])}, excl_c1_25={yi_excl_c125}, homonym={yi_homonym})", flush=True)

    # -------------------------------------------------------------------------
    # 3. Pool C45-B: 4 Untouched Top-32 Tier-A/B Labs (using exact OpenAlex IDs + PubMed!)
    # -------------------------------------------------------------------------
    tier_specs = [
        ("C45B1_PingLiang_PLAGH", "Ping Liang", "A5006460108",
         '("Ping Liang"[Author] OR "Liang P"[Author]) AND ("PLA General Hospital"[Affiliation] OR "People\'s Liberation Army General Hospital"[Affiliation] OR "301 Hospital"[Affiliation]) AND 2018:2026[DP]',
         ["ping liang", "liang ping"], ["pla", "301", "chinese people", "liberation army", "interventional ultrasound"]),
        ("C45B2_YiLin_SJTU", "Yi Lin", "A5090942414",
         '("Yi Lin"[Author] OR "Lin Y"[Author]) AND ("Shanghai Jiao Tong"[Affiliation] OR "International Peace Maternity"[Affiliation] OR "Sixth People\'s Hospital"[Affiliation] OR "Renji"[Affiliation]) AND 2018:2026[DP]',
         ["yi lin", "lin yi"], ["jiao tong", "jiaotong", "maternity", "sixth people", "renji", "shanghai"]),
        ("C45B3_ShaoboXiao_HZAU", "Shaobo Xiao", "A5066099820",
         '("Shaobo Xiao"[Author] OR "Xiao S"[Author]) AND "Huazhong Agricultural University"[Affiliation] AND 2018:2026[DP]',
         ["shaobo xiao", "xiao shaobo"], ["huazhong agricultural", "wuhan", "agricultural microbiology"]),
        ("C45B4_HuiYang_ION_CEBSIT", "Hui Yang", "A5080035671",
         '("Hui Yang"[Author] OR "Yang H"[Author]) AND ("Institute of Neuroscience"[Affiliation] OR "Center for Excellence in Brain Science"[Affiliation] OR "CEBSIT"[Affiliation] OR "HuidaGene"[Affiliation]) AND 2018:2026[DP]',
         ["hui yang", "yang hui"], ["institute of neuroscience", "brain science", "cebsit", "huidagene", "lingang"]),
    ]

    portfolios = {
        "C45A1_IBP_CAS_Ring3_Baseline": ibp_diverse,
        "C45A2_ChengqiYi_PKU": yi_pure,
    }
    stats = {
        "C45A1_IBP_CAS_Ring3_Baseline": {"raw_candidates": len(ibp_recs), "excl_c1_25": ibp_excl_c125, "excl_zusen_fan": ibp_excl_fan, "excl_nonlead": ibp_excl_nonlead, "distinct_senior_pis": len(seen_pi_cnt)},
        "C45A2_ChengqiYi_PKU": {"raw_candidates": len(yi_recs), "excl_c1_25": yi_excl_c125, "homonyms_excl": yi_homonym, "with_zusen_fan_remaining": sum(1 for x in yi_pure if x["with_zusen_fan"])},
    }

    for lab_id, pi_name, oa_id, pm_q, name_pats, aff_pats in tier_specs:
        print(f"\n=== Harvesting {lab_id} ({pi_name}, OpenAlex {oa_id}) ===", flush=True)
        oa_pmids, _, n_oa = openalex_author_works(oa_id, 2018, 2026)
        pm_pmids = esearch_pmids(pm_q, retmax=300)
        # For Yi Lin & Hui Yang (high-homonym Chinese names!), trust OpenAlex disambiguated ID + strict affiliation filter!
        comb = sorted(set(oa_pmids) | set(pm_pmids))
        oa_set = set(oa_pmids)
        print(f"  OpenAlex {oa_id}: {n_oa} works ({len(oa_pmids)} PMIDs) | PubMed strict: {len(pm_pmids)} | Union: {len(comb)}", flush=True)
        recs = efetch_pubmed_batch(comb)
        pure, excl_c, hom_c = [], 0, 0
        for r in recs:
            if r["is_notice"] or r["pub_year"] < 2018:
                continue
            if not has_author(r, name_pats):
                hom_c += 1
                continue
            all_affs = " | ".join(af for au in r["authors"] for af in au.get("affiliations", [])).lower()
            # Must match affiliation keyword OR be in OpenAlex disambiguated set AND match institution city/keyword
            aff_ok = any(k in all_affs for k in aff_pats)
            if not aff_ok:
                hom_c += 1
                continue
            # Extra strict check for Yi Lin (distinguish Reproductive Immunology / OB-GYN / Sixth People's / IPMCH Yi Lin from other SJTU Yi Lin homonyms!)
            if lab_id == "C45B2_YiLin_SJTU":
                if r["pmid"] not in oa_set and not any(k in all_affs for k in ("maternity", "sixth people", "obstetrics", "gynecology", "reproductive")):
                    hom_c += 1
                    continue
            if r["pmid"] in excl_pmids or (r["doi"] and r["doi"] in excl_dois):
                excl_c += 1
                continue
            pure.append(r)
        portfolios[lab_id] = pure
        stats[lab_id] = {
            "openalex_id": oa_id, "oa_works_total": n_oa, "union_pmids": len(comb),
            "pure_non_c1_25": len(pure), "excl_c1_25": excl_c, "homonyms_excl": hom_c,
            "pmcid_count": sum(1 for x in pure if x["pmcid"]),
            "nature_count": sum(1 for x in pure if x["doi"].startswith("10.1038/")),
            "retracted_in_window": sum(1 for x in pure if x["is_retracted"]),
            "errata_in_window": sum(1 for x in pure if x["has_erratum"]),
        }
        print(f"  -> {lab_id}: pure={len(pure)}, PMCID={stats[lab_id]['pmcid_count']}, Nature={stats[lab_id]['nature_count']}, Ret={stats[lab_id]['retracted_in_window']}, Err={stats[lab_id]['errata_in_window']}, excl_c1_25={excl_c}, hom={hom_c}", flush=True)

    # Query Retraction Watch DB!
    all_dois = {r["doi"] for rows in portfolios.values() for r in rows if r["doi"]}
    rw = query_rw_by_dois_and_names(all_dois, {
        "Chengqi Yi": "Chengqi Yi",
        "Ping Liang": "Ping Liang",
        "Yi Lin": "Yi Lin",
        "Shaobo Xiao": "Shaobo Xiao",
        "Hui Yang": "Hui Yang",
    })
    print(f"\nRW DOI matches in C45 portfolios: {len(rw['doi_hits'])}", flush=True)
    for k, v in rw["author_histories"].items():
        print(f"  RW raw author rows for {k}: {len(v)}", flush=True)

    out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "c1_c25_excluded_pmids_count": len(excl_pmids),
        "c1_c25_excluded_dois_count": len(excl_dois),
        "lab_stats": stats,
        "retraction_watch": rw,
        "lab_portfolios": portfolios,
    }
    out_fp = BASE / "c45_phase1_portfolio.json"
    out_fp.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nDONE Phase 1 in {out['elapsed_sec']}s -> {out_fp} (total papers={sum(len(v) for v in portfolios.values())})", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Team C37 Step 1 + Step 2:
  1. Enumerate & STRICTLY DISAMBIGUATE 2016-2026 PubMed portfolios of 4 disjoint HUST labs:
       - Lab 1 [P0 Clinical]: Qiubai Li & Anbin Huang (Union Hospital, Tongji Medical College, HUST)
       - Lab 2: Ping Liu (pingl@hust.edu.cn, Dept. of Pathophysiology, School of Basic Medicine, Tongji Medical College, HUST)
       - Lab 3: Ning Wu (Dept. of Immunology, School of Basic Medicine, Tongji Medical College, HUST)
       - Lab 4: Bi-Feng Liu / Peng Chen (HUST CLST) & Yu Xue (HUST CLST, NSFC Jieqing)
     STRICTLY EXCLUDE all 55 PMIDs already audited in Cluster C13 from new-audit denominators!
  2. Cross-check ALL enumerated papers against retraction_watch.sqlite + PubMed Errata/Retractions + GEO/SRA accessions.
  3. BONUS P0 CLINICAL AUDIT of ALL remaining tables in Seed PMID 42722888 (Nat Med 2026):
     reconcile MOESM4 (ST2 PK, ST3 Steroid, ST4 CBC, ST5 Ig, ST6 SLEDAI, ST12 Autoantibodies, ST13 Kidney)
     against MOESM5, MOESM6, MOESM8, MOESM10 to see if ANY other Figure besides Fig. 4f contradicts ST*!
"""
import json
import re
import sqlite3
import time
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl
import requests

C13_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
OUT_DIR.mkdir(parents=True, exist_ok=True)
(OUT_DIR / "scripts").mkdir(exist_ok=True)

RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
C13_SUMMARY = json.loads((C13_DIR / "cluster_C13_summary.json").read_text(encoding="utf-8"))
C13_AUDITED_PMIDS = {str(r["pmid"]) for r in C13_SUMMARY["complete_audited_roster"]}

SESS = requests.Session()
SESS.headers.update({"User-Agent": "PaperAudit-C37/1.0 (mailto:audit@hust-check.local)"})


def esearch(term: str, retmax: int = 500):
    for attempt in range(1, 7):
        time.sleep(0.45)
        try:
            r = SESS.get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                params={"db": "pubmed", "term": term, "retmode": "json", "retmax": retmax},
                timeout=40,
            )
            if r.status_code == 200:
                js = r.json()["esearchresult"]
                return int(js.get("count", 0)), js.get("idlist", [])
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * attempt)
        except Exception:
            time.sleep(2.0 * attempt)
    return 0, []


def efetch_pubmed(pmids: list) -> dict:
    out = {}
    pmids = sorted(set(str(x) for x in pmids))
    for i in range(0, len(pmids), 100):
        chunk = pmids[i:i + 100]
        for attempt in range(1, 7):
            time.sleep(0.5)
            try:
                r = SESS.post(
                    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                    data={"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"},
                    timeout=60,
                )
                if r.status_code == 200 and "<PubmedArticleSet" in r.text:
                    root = ET.fromstring(r.text)
                    for art in root.findall(".//PubmedArticle"):
                        rec = parse_pubmed_article(art)
                        if rec:
                            out[rec["pmid"]] = rec
                    break
                time.sleep(1.5 * attempt)
            except Exception:
                time.sleep(2.0 * attempt)
    return out


def parse_pubmed_article(art) -> dict:
    pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
    if not pmid:
        return None
    title_el = art.find(".//Article/ArticleTitle")
    title = "".join(title_el.itertext()).strip() if title_el is not None else ""
    journal_iso = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
    year = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
    doi = ""
    pmcid = ""
    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
        t = aid.attrib.get("IdType", "")
        if t == "doi":
            doi = (aid.text or "").strip()
        elif t == "pmc":
            pmcid = (aid.text or "").strip()

    pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
    is_review = any(pt.lower() in ("review", "systematic review", "editorial", "comment", "published erratum", "letter", "news") for pt in pub_types)
    is_erratum_or_retraction_notice = any(pt.lower() in ("published erratum", "retraction of publication", "expression of concern") for pt in pub_types)

    authors = []
    for au in art.findall(".//AuthorList/Author"):
        ln = (au.findtext("LastName") or "").strip()
        fn = (au.findtext("ForeName") or "").strip()
        full = f"{fn} {ln}".strip() if fn else ln
        affs = ["".join(af.itertext()).strip() for af in au.findall(".//AffiliationInfo/Affiliation")]
        authors.append({"last": ln, "fore": fn, "full_name": full, "affs": affs})

    grants = sorted({(g.findtext("GrantID") or "").strip() for g in art.findall(".//GrantList/Grant") if g.findtext("GrantID")})
    abstract = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))

    # Errata / Retractions linked to THIS article
    errata_in = []
    retraction_in = []
    eoc_in = []
    for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
        rt = cc.attrib.get("RefType", "")
        ref_pmid = (cc.findtext("PMID") or "").strip()
        ref_src = (cc.findtext("RefSource") or "").strip()
        if rt == "ErratumIn":
            errata_in.append({"pmid": ref_pmid, "source": ref_src})
        elif rt == "RetractionIn":
            retraction_in.append({"pmid": ref_pmid, "source": ref_src})
        elif rt == "ExpressionOfConcernIn":
            eoc_in.append({"pmid": ref_pmid, "source": ref_src})

    # GEO / SRA / ArrayExpress / BioProject / PRIDE accessions in abstract or DataBankList
    acc_blob = abstract + " " + " ".join((x.text or "") for x in art.findall(".//DataBankList//AccessionNumber"))
    geo_sra = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|SRP\d{5,8}|CRA\d{5,7}|PXD\d{5,7})\b", acc_blob)))

    return {
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "year": year,
        "journal_iso": journal_iso,
        "title": title,
        "pub_types": pub_types,
        "is_review": is_review,
        "is_notice": is_erratum_or_retraction_notice,
        "authors": authors,
        "grants": grants,
        "abstract": abstract[:1500],
        "errata_in": errata_in,
        "retraction_in": retraction_in,
        "eoc_in": eoc_in,
        "geo_sra": geo_sra,
    }


def check_retraction_watch(records: dict):
    """Cross-check PMIDs and DOIs against retraction_watch.sqlite (read-only)."""
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    rw_by_pmid = {}
    rw_by_doi = {}
    for row in cur.execute("SELECT original_pmid, original_doi_norm, title, reason, author, institution, retraction_date_iso, journal FROM retractions"):
        p_id = str(row["original_pmid"] or "").strip()
        d_id = str(row["original_doi_norm"] or "").strip().lower()
        item = {
            "pmid": p_id, "doi": d_id, "title": row["title"], "reason": row["reason"],
            "authors": row["author"], "institution": row["institution"],
            "retraction_date": row["retraction_date_iso"], "journal": row["journal"],
        }
        if p_id and p_id != "0":
            rw_by_pmid[p_id] = item
        if d_id:
            rw_by_doi[d_id] = item

    hust_rw_rows = cur.execute(
        "SELECT original_pmid, original_doi_norm, title, reason, author, institution, retraction_date_iso, journal "
        "FROM retractions WHERE lower(institution) LIKE '%huazhong%' OR lower(institution) LIKE '%tongji medical%' OR lower(institution) LIKE '%union hospital%tongji%'"
    ).fetchall()
    conn.close()

    pi_rw_hits = defaultdict(list)
    pi_patterns = {
        "Lab1_QiubaiLi_AnbinHuang": ["qiubai li", "qiu-bai li", "anbin huang", "an-bin huang"],
        "Lab2_PingLiu": ["ping liu"],
        "Lab3_NingWu": ["ning wu"],
        "Lab4_BiFengLiu_PengChen_YuXue": ["bi-feng liu", "bifeng liu", "peng chen", "yu xue"],
    }
    for row in hust_rw_rows:
        au_low = str(row["author"] or "").lower()
        for lk, pats in pi_patterns.items():
            if any(pat in au_low for pat in pats):
                pi_rw_hits[lk].append({
                    "pmid": row["original_pmid"], "doi": row["original_doi_norm"], "title": row["title"],
                    "reason": row["reason"], "authors": row["author"], "institution": row["institution"],
                    "retraction_date": row["retraction_date_iso"], "journal": row["journal"],
                })

    matched_in_portfolio = {}
    for pm, rec in records.items():
        hit = rw_by_pmid.get(pm) or (rw_by_doi.get(rec["doi"].lower()) if rec["doi"] else None)
        if hit:
            matched_in_portfolio[pm] = hit

    return matched_in_portfolio, dict(pi_rw_hits)


def author_match(au: dict, target_names: tuple, required_aff_any: tuple, forbidden_aff_any: tuple = ()) -> bool:
    fn_low = au["full_name"].lower().replace("-", " ").strip()
    if fn_low not in target_names:
        return False
    aff_blob = " ".join(au["affs"]).lower()
    if forbidden_aff_any and any(fb in aff_blob for fb in forbidden_aff_any):
        return False
    if required_aff_any and not any(req in aff_blob for req in required_aff_any):
        return False
    return True


def audit_seed_42722888_all_tables():
    """Deep P0 clinical reconciliation of ALL tables in Seed PMID 42722888 (MOESM4 vs MOESM5, 6, 8, 10)."""
    print("\n=== BONUS P0 CLINICAL DEEP AUDIT: SEED PMID 42722888 (ALL TABLES MOESM4 vs MOESM5/6/8/10) ===")
    d427 = C13_DIR / "ring3_xlsx/42722888_10.1038_s41591-026-04572-7"
    wb4 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM4_ESM.xlsx", data_only=True, read_only=True)
    wb6 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM6_ESM.xlsx", data_only=True, read_only=True)
    wb8 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM8_ESM.xlsx", data_only=True, read_only=True)
    wb10 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM10_ESM.xlsx", data_only=True, read_only=True)

    checks = {}

    # 1. SLEDAI-2K: MOESM4 ST6-SLEDAI Score vs MOESM6 a SLEDAI-2K
    print("  [1] Checking ST6-SLEDAI Score vs MOESM6::a SLEDAI-2K...")
    st6 = [list(r) for r in wb4["ST6-SLEDAI Score"].iter_rows(min_row=1, max_row=30, max_col=18, values_only=True)]
    m6a = [list(r) for r in wb6["a SLEDAI-2K"].iter_rows(min_row=1, max_row=30, max_col=18, values_only=True)]
    print("    ST6 first 4 rows:", [[x for x in r if x is not None][:10] for r in st6[:4]])
    print("    MOESM6::a SLEDAI-2K first 6 rows:", [[x for x in r if x is not None][:14] for r in m6a[:6]])

    # 2. Steroid: MOESM4 ST3-Steroid Usage vs MOESM6 b Steroid
    st3 = [list(r) for r in wb4["ST3-Steroid Usage"].iter_rows(min_row=1, max_row=25, max_col=18, values_only=True)]
    m6b = [list(r) for r in wb6["b Steroid"].iter_rows(min_row=1, max_row=25, max_col=18, values_only=True)]
    print("  [2] ST3-Steroid first 4 rows:", [[x for x in r if x is not None][:12] for r in st3[:4]])
    print("      MOESM6::b Steroid first 6 rows:", [[x for x in r if x is not None][:14] for r in m6b[:6]])

    # 3. Anti-dsDNA & Complement: MOESM4 ST12-Autoantibodies vs MOESM6 d Anti-dsDNA
    st12 = [list(r) for r in wb4["ST12-Autoantibodies"].iter_rows(min_row=1, max_row=25, max_col=18, values_only=True)]
    print("  [3] ST12-Autoantibodies first 8 rows:", [[x for x in r if x is not None][:12] for r in st12[:8]])

    # 4. MOESM10 (a Immunoglobulins, b CBC) vs MOESM4 (ST5-Ig, ST4-CBC)
    m10a = [list(r) for r in wb10["a Immunoglobulins"].iter_rows(min_row=1, max_row=25, max_col=15, values_only=True)]
    st5 = [list(r) for r in wb4["ST5-Ig"].iter_rows(min_row=1, max_row=20, max_col=15, values_only=True)]
    print("  [4] ST5-Ig first 5 rows:", [[x for x in r if x is not None][:12] for r in st5[:5]])
    print("      MOESM10::a Ig first 8 rows:", [[x for x in r if x is not None][:14] for r in m10a[:8]])

    m10b = [list(r) for r in wb10["b CBC"].iter_rows(min_row=1, max_row=25, max_col=15, values_only=True)]
    print("  [5] MOESM10::b CBC first 12 rows:", [[x for x in r if x is not None][:14] for r in m10b[:12]])

    # 5. MOESM8::a PK vs MOESM4::ST2-PK
    st2 = [list(r) for r in wb4["ST2-PK"].iter_rows(min_row=1, max_row=15, max_col=15, values_only=True)]
    m8a = [list(r) for r in wb8["a PK"].iter_rows(min_row=1, max_row=15, max_col=15, values_only=True)]
    print("  [6] ST2-PK first 5 rows:", [[x for x in r if x is not None][:12] for r in st2[:5]])
    print("      MOESM8::a PK first 8 rows:", [[x for x in r if x is not None][:14] for r in m8a[:8]])

    # 6. Check MOESM6::g-i Kidney biopsy
    m6g = [list(r) for r in wb6["g-i Kidney biopsy"].iter_rows(min_row=1, max_row=25, max_col=15, values_only=True)]
    print("  [7] MOESM6::g-i Kidney biopsy:", [[x for x in r if x is not None][:12] for r in m6g if any(x is not None for x in r)][:10])

    wb4.close(); wb6.close(); wb8.close(); wb10.close()
    return checks


def main():
    print(f"Loaded {len(C13_AUDITED_PMIDS)} already-audited C13 PMIDs for strict non-overlap exclusion.")

    # Define PubMed queries for each of the 4 labs (2016-2026)
    lab_queries = {
        "Lab1_QiubaiLi_AnbinHuang": [
            '("Li, Qiubai"[au] OR "Li, Qiu-Bai"[au]) AND ("Huazhong University"[ad] OR "Tongji Medical College"[ad] OR "Union Hospital"[ad]) AND 2016:2026[dp]',
            '("Huang, Anbin"[au] OR "Huang, An-Bin"[au]) AND ("Huazhong University"[ad] OR "Tongji Medical College"[ad] OR "Union Hospital"[ad]) AND 2016:2026[dp]',
        ],
        "Lab2_PingLiu": [
            '("Liu, Ping"[au]) AND ("Huazhong University of Science and Technology"[ad] OR "Tongji Medical College"[ad]) AND ("Pathophysiology"[ad] OR "Neurological Disorders"[ad] OR "pingl@hust.edu.cn"[ad] OR "Brain"[ad] OR "elegans"[tiab] OR "Caenorhabditis"[tiab]) AND 2016:2026[dp]',
            '"pingl@hust.edu.cn"[ad] AND 2016:2026[dp]',
        ],
        "Lab3_NingWu": [
            '("Wu, Ning"[au]) AND ("Huazhong University of Science and Technology"[ad] OR "Tongji Medical College"[ad]) AND 2016:2026[dp]',
        ],
        "Lab4_BiFengLiu_PengChen_YuXue": [
            '("Liu, Bi-Feng"[au] OR "Liu, Bifeng"[au]) AND ("Huazhong University"[ad] OR "Wuhan"[ad]) AND 2016:2026[dp]',
            '("Chen, Peng"[au]) AND ("Huazhong University of Science and Technology"[ad]) AND ("Life Science and Technology"[ad] OR "Molecular Biophysics"[ad]) AND 2016:2026[dp]',
            '("Xue, Yu"[au]) AND ("Huazhong University of Science and Technology"[ad] OR "Life Science and Technology"[ad]) AND 2016:2026[dp]',
        ],
    }

    raw_pmids_by_lab = defaultdict(set)
    for lab, qs in lab_queries.items():
        for q in qs:
            cnt, ids = esearch(q, retmax=500)
            print(f"  Query [{lab}]: count={cnt}, returned={len(ids)} | {q[:85]}...")
            raw_pmids_by_lab[lab].update(ids)

    all_pmids = sorted(set().union(*raw_pmids_by_lab.values()))
    print(f"\nFetching PubMed XML for {len(all_pmids)} unique candidate PMIDs across 4 labs...")
    records = efetch_pubmed(all_pmids)
    print(f"Fetched {len(records)} PubMed article records.")

    # Strict affiliation + domain disambiguation per lab
    lab_papers = {k: [] for k in lab_queries}
    excluded_homonyms = {k: [] for k in lab_queries}
    excluded_c13_overlap = {k: [] for k in lab_queries}

    hust_any = ("huazhong", "tongji medical", "union hospital", "hust.edu.cn", "tjmu.edu.cn")

    for lab, pmids in raw_pmids_by_lab.items():
        for pm in sorted(pmids):
            rec = records.get(pm)
            if not rec or rec["is_notice"]:
                continue

            # Strict per-lab author affiliation check
            matched = False
            matched_pi = []
            if lab == "Lab1_QiubaiLi_AnbinHuang":
                for au in rec["authors"]:
                    if author_match(au, ("qiubai li", "qiu bai li"), hust_any):
                        matched = True; matched_pi.append("Qiubai Li")
                    if author_match(au, ("anbin huang", "an bin huang"), hust_any):
                        matched = True; matched_pi.append("Anbin Huang")
                # Fallback if paper-level affiliation is only on first/last author
                if not matched:
                    all_affs = " ".join(" ".join(a["affs"]) for a in rec["authors"]).lower()
                    aus_low = [a["full_name"].lower().replace("-", " ") for a in rec["authors"]]
                    if any(x in all_affs for x in ("union hospital", "tongji medical college", "huazhong university")):
                        if any(n in aus_low for n in ("qiubai li", "qiu bai li")):
                            matched = True; matched_pi.append("Qiubai Li")
                        if any(n in aus_low for n in ("anbin huang", "an bin huang")):
                            matched = True; matched_pi.append("Anbin Huang")

            elif lab == "Lab2_PingLiu":
                ti_ab = (rec["title"] + " " + rec["abstract"]).lower()
                for au in rec["authors"]:
                    fn_low = au["full_name"].lower().replace("-", " ").strip()
                    if fn_low == "ping liu":
                        aff = " ".join(au["affs"]).lower()
                        if ("pathophysiology" in aff or "pingl@hust.edu.cn" in aff or "neurological disorders" in aff) and any(h in aff for h in hust_any):
                            matched = True; matched_pi.append("Ping Liu")
                        elif any(h in aff for h in hust_any) and ("elegans" in ti_ab or "caenorhabditis" in ti_ab) and "hospital" not in aff:
                            matched = True; matched_pi.append("Ping Liu")

            elif lab == "Lab3_NingWu":
                for au in rec["authors"]:
                    fn_low = au["full_name"].lower().replace("-", " ").strip()
                    if fn_low == "ning wu":
                        aff = " ".join(au["affs"]).lower()
                        if ("immunology" in aff or "basic medicine" in aff) and any(h in aff for h in hust_any) and "hospital" not in aff:
                            matched = True; matched_pi.append("Ning Wu")

            elif lab == "Lab4_BiFengLiu_PengChen_YuXue":
                for au in rec["authors"]:
                    fn_low = au["full_name"].lower().replace("-", " ").strip()
                    aff = " ".join(au["affs"]).lower()
                    if fn_low in ("bi feng liu", "bifeng liu") and (any(h in aff for h in hust_any) or "wuhan" in aff):
                        matched = True; matched_pi.append("Bi-Feng Liu")
                    elif fn_low == "peng chen" and ("life science and technology" in aff or "molecular biophysics" in aff) and "huazhong" in aff:
                        matched = True; matched_pi.append("Peng Chen")
                    elif fn_low == "yu xue" and ("life science and technology" in aff or "molecular biophysics" in aff or "artificial intelligence biology" in aff or "xueyu@hust.edu.cn" in aff):
                        matched = True; matched_pi.append("Yu Xue")

            if not matched:
                excluded_homonyms[lab].append(pm)
                continue

            rec_copy = dict(rec)
            rec_copy["lab"] = lab
            rec_copy["matched_pi"] = sorted(set(matched_pi))

            if pm in C13_AUDITED_PMIDS:
                excluded_c13_overlap[lab].append(rec_copy)
                continue

            lab_papers[lab].append(rec_copy)

    # Check Retraction Watch across all kept papers + HUST PI names
    kept_records = {p["pmid"]: p for plist in lab_papers.values() for p in plist}
    rw_portfolio_hits, rw_pi_name_hits = check_retraction_watch(kept_records)

    print("\n=== STRICT DISAMBIGUATION & NON-OVERLAP SUMMARY (2016–2026) ===")
    lab_summary = {}
    for lab in lab_queries:
        plist = lab_papers[lab]
        non_rev = [p for p in plist if not p["is_review"]]
        with_doi = [p for p in non_rev if p["doi"]]
        nat_spr = [p for p in non_rev if p["doi"].lower().startswith(("10.1038/", "10.1007/", "10.1186/"))]
        with_pmc = [p for p in non_rev if p["pmcid"]]
        errata_list = [p for p in plist if p["errata_in"]]
        retr_list = [p for p in plist if p["retraction_in"] or p["pmid"] in rw_portfolio_hits]
        geo_list = [p for p in plist if p["geo_sra"]]
        print(
            f"  {lab:32s}: total_new={len(plist):3d} (non_rev={len(non_rev):3d}, Nat/Spr/BMC={len(nat_spr):2d}, PMC={len(with_pmc):3d}, GEO/SRA={len(geo_list):2d}) | "
            f"C13_excluded={len(excluded_c13_overlap[lab]):2d} | homonyms_filtered={len(excluded_homonyms[lab]):2d} | "
            f"Errata={len(errata_list):2d} | Retractions={len(retr_list):2d}"
        )
        for ep in errata_list:
            print(f"      ERRATUM: PMID={ep['pmid']} ({ep['year']} {ep['journal_iso']}) {ep['matched_pi']} -> {ep['errata_in']}")
        for rp in retr_list:
            print(f"      RETRACTION: PMID={rp['pmid']} ({rp['year']} {rp['journal_iso']}) {rp['matched_pi']} -> {rp['retraction_in']} / RW={rw_portfolio_hits.get(rp['pmid'])}")
        lab_summary[lab] = {
            "total_new_enumerated": len(plist),
            "non_review_new": len(non_rev),
            "nature_springer_bmc_new": len(nat_spr),
            "with_pmcid_new": len(with_pmc),
            "with_geo_sra": len(geo_list),
            "c13_overlap_excluded_pmids": [x["pmid"] for x in excluded_c13_overlap[lab]],
            "homonyms_filtered_count": len(excluded_homonyms[lab]),
            "errata_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "matched_pi": p["matched_pi"], "errata_in": p["errata_in"]} for p in errata_list],
            "retraction_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "matched_pi": p["matched_pi"], "retraction_in": p["retraction_in"], "rw": rw_portfolio_hits.get(p["pmid"])} for p in retr_list],
            "rw_hust_name_matches": rw_pi_name_hits.get(lab, []),
        }

    # Check if any Lab 4 sub-PI counts should be broken down
    l4_pis = Counter()
    for p in lab_papers["Lab4_BiFengLiu_PengChen_YuXue"]:
        for pi in p["matched_pi"]:
            l4_pis[pi] += 1
    print("  Lab 4 breakdown by PI:", dict(l4_pis))
    l1_pis = Counter()
    for p in lab_papers["Lab1_QiubaiLi_AnbinHuang"]:
        for pi in p["matched_pi"]:
            l1_pis[pi] += 1
    print("  Lab 1 breakdown by PI:", dict(l1_pis))

    print("\n=== RW HUST NAME MATCHES (TO INSPECT FOR HOMONYMS) ===")
    for lk, rows in rw_pi_name_hits.items():
        if rows:
            print(f"  {lk}: {len(rows)} rows")
            for r in rows[:5]:
                print(f"    PMID={r['pmid']} | {r['authors'][:80]} | {r['institution'][:80]}")

    # Run bonus P0 full check on Seed 42722888 remaining tables
    audit_seed_42722888_all_tables()

    out = {
        "c13_excluded_pmids_count": len(C13_AUDITED_PMIDS),
        "lab_summary": lab_summary,
        "lab_papers": lab_papers,
    }
    (OUT_DIR / "step1_4labs_enumerated.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nDONE! Saved step1_4labs_enumerated.json")


if __name__ == "__main__":
    main()

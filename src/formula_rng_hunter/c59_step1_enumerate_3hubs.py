#!/usr/bin/env python3
"""
Team C59 Step 1: Enumerate & STRICTLY DISAMBIGUATE 3 Disjoint HUST Hubs (0% Overlap with C13's 55 + C37's 26 = 81 Papers!):
  - Hub C59-A: Zheng Liu (刘争, Dept. of Otolaryngology-Head and Neck Surgery, Tongji Hospital, Tongji Medical College, HUST; zhengliuent@hotmail.com), 2016-2026
  - Hub C59-B: HUST CLST Cong Ma (马聪, cong.ma@hust.edu.cn) & Kang Ning (宁康, ningkang@hust.edu.cn) / Xin Liu (刘欣, xliu@mail.hust.edu.cn), 2016-2026
  - Hub C59-C: HUST College of Life Science & Technology (CLST, Main Campus) Independent Ring-3 Baseline (2021-2026 Nature Portfolio, target 35-45 candidates -> 20-25+ with open .xlsx, strictly excluding Cong Ma, Kang Ning, Xin Liu, Bi-Feng Liu, Peng Chen, Yu Xue, and all C13/C37 papers!)
Also cross-checks ALL hubs against retraction_watch.sqlite (read-only) & PubMed Errata/Retractions + HUST CLST vs Tongji Medical RW baseline!
"""
import json
import re
import sqlite3
import time
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import requests

C13_SUMMARY = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017/cluster_C13_summary.json")
C37_SUMMARY = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation/cluster_C37_summary.json")
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
OUT_DIR.mkdir(parents=True, exist_ok=True)
(OUT_DIR / "scripts").mkdir(exist_ok=True)

EXCLUDED_PMIDS = set()
for p in (C13_SUMMARY, C37_SUMMARY):
    js = json.loads(p.read_text(encoding="utf-8"))
    for r in js.get("complete_audited_roster", []):
        EXCLUDED_PMIDS.add(str(r["pmid"]))

SESS = requests.Session()
SESS.headers.update({"User-Agent": "PaperAudit-C59/1.0 (mailto:audit@hust-c59.local)"})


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
                        rec = parse_article(art)
                        if rec:
                            out[rec["pmid"]] = rec
                    break
                time.sleep(1.5 * attempt)
            except Exception:
                time.sleep(2.0 * attempt)
    return out


def parse_article(art) -> dict:
    pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
    if not pmid:
        return None
    title_el = art.find(".//Article/ArticleTitle")
    title = "".join(title_el.itertext()).strip() if title_el is not None else ""
    journal_iso = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
    year = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
    doi, pmcid = "", ""
    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
        t = aid.attrib.get("IdType", "")
        if t == "doi":
            doi = (aid.text or "").strip()
        elif t == "pmc":
            pmcid = (aid.text or "").strip()

    pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
    is_review = any(pt.lower() in ("review", "systematic review", "editorial", "comment", "published erratum", "letter", "news") for pt in pub_types)
    is_notice = any(pt.lower() in ("published erratum", "retraction of publication", "expression of concern") for pt in pub_types)

    authors = []
    for au in art.findall(".//AuthorList/Author"):
        ln = (au.findtext("LastName") or "").strip()
        fn = (au.findtext("ForeName") or "").strip()
        full = f"{fn} {ln}".strip() if fn else ln
        affs = ["".join(af.itertext()).strip() for af in au.findall(".//AffiliationInfo/Affiliation")]
        authors.append({"last": ln, "fore": fn, "full_name": full, "affs": affs})

    grants = sorted({(g.findtext("GrantID") or "").strip() for g in art.findall(".//GrantList/Grant") if g.findtext("GrantID")})
    abstract = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))

    errata_in, retr_in, eoc_in = [], [], []
    for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
        rt = cc.attrib.get("RefType", "")
        item = {"pmid": (cc.findtext("PMID") or "").strip(), "source": (cc.findtext("RefSource") or "").strip()}
        if rt == "ErratumIn":
            errata_in.append(item)
        elif rt == "RetractionIn":
            retr_in.append(item)
        elif rt == "ExpressionOfConcernIn":
            eoc_in.append(item)

    acc_blob = abstract + " " + " ".join((x.text or "") for x in art.findall(".//DataBankList//AccessionNumber"))
    geo_sra = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|SRP\d{5,8}|CRA\d{5,7}|PXD\d{5,7})\b", acc_blob)))

    return {
        "pmid": pmid, "pmcid": pmcid, "doi": doi, "year": year, "journal_iso": journal_iso,
        "title": title, "pub_types": pub_types, "is_review": is_review, "is_notice": is_notice,
        "authors": authors, "grants": grants, "abstract": abstract[:1500],
        "errata_in": errata_in, "retraction_in": retr_in, "eoc_in": eoc_in, "geo_sra": geo_sra,
    }


def check_rw(records: dict):
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    rw_by_pmid, rw_by_doi = {}, {}
    for row in cur.execute("SELECT original_pmid, original_doi_norm, title, reason, author, institution, retraction_date_iso, journal, subject FROM retractions"):
        p_id = str(row["original_pmid"] or "").strip()
        d_id = str(row["original_doi_norm"] or "").strip().lower()
        it = dict(row)
        if p_id and p_id != "0":
            rw_by_pmid[p_id] = it
        if d_id:
            rw_by_doi[d_id] = it

    # Compare HUST CLST vs HUST Tongji Medical in Retraction Watch!
    hust_all = [dict(r) for r in cur.execute(
        "SELECT original_pmid, original_doi_norm, title, reason, author, institution, retraction_date_iso, journal, subject "
        "FROM retractions WHERE lower(institution) LIKE '%huazhong university of science%' OR lower(institution) LIKE '%tongji medical college%'"
    )]
    conn.close()

    clst_rw = [r for r in hust_all if "life science and technology" in (r["institution"] or "").lower() or "molecular biophysics" in (r["institution"] or "").lower()]
    tongji_rw = [r for r in hust_all if any(k in (r["institution"] or "").lower() for k in ("tongji medical", "tongji hospital", "union hospital", "school of basic medicine"))]
    rw_hub_hits = {}
    for pm, rec in records.items():
        h = rw_by_pmid.get(pm) or (rw_by_doi.get(rec["doi"].lower()) if rec["doi"] else None)
        if h:
            rw_hub_hits[pm] = h

    return rw_hub_hits, {
        "hust_total_rw": len(hust_all),
        "hust_clst_rw": len(clst_rw),
        "hust_tongji_med_rw": len(tongji_rw),
        "clst_rw_sample": [{"pmid": r["original_pmid"], "journal": r["journal"], "date": r["retraction_date_iso"], "authors": r["author"][:100], "title": r["title"][:100]} for r in clst_rw[:10]],
    }


def main():
    print(f"Loaded {len(EXCLUDED_PMIDS)} strictly excluded PMIDs from C13 (55) + C37 (26).")

    # 1. Hub C59-A: Zheng Liu (Tongji Hospital Otolaryngology, HUST)
    _, ids_zl1 = esearch('("Liu, Zheng"[au]) AND ("Tongji Hospital"[ad] OR "Tongji Medical College"[ad]) AND ("Otolaryngology"[ad] OR "zhengliuent"[ad] OR "rhinosinusitis"[tiab] OR "nasal"[tiab] OR "allergic"[tiab] OR "sinus"[tiab] OR "asthma"[tiab]) AND 2016:2026[dp]', 500)
    _, ids_zl2 = esearch('"zhengliuent@hotmail.com"[ad] AND 2016:2026[dp]', 500)
    ids_a = sorted(set(ids_zl1) | set(ids_zl2))
    print(f"  Hub C59-A (Zheng Liu, Tongji Hosp): raw candidates = {len(ids_a)}")

    # 2. Hub C59-B: Cong Ma & Kang Ning & Xin Liu (HUST CLST)
    _, ids_cm = esearch('("Ma, Cong"[au]) AND ("Huazhong University of Science and Technology"[ad] OR "cong.ma@hust.edu.cn"[ad]) AND 2016:2026[dp]', 200)
    _, ids_kn = esearch('("Ning, Kang"[au]) AND ("Huazhong University of Science and Technology"[ad] OR "ningkang@hust.edu.cn"[ad]) AND 2016:2026[dp]', 300)
    _, ids_xl = esearch('("Liu, Xin"[au]) AND ("College of Life Science and Technology"[ad] OR "xliu@mail.hust.edu.cn"[ad]) AND "Huazhong University of Science and Technology"[ad] AND 2016:2026[dp]', 200)
    ids_b = sorted(set(ids_cm) | set(ids_kn) | set(ids_xl))
    print(f"  Hub C59-B (Cong Ma={len(ids_cm)}, Kang Ning={len(ids_kn)}, Xin Liu={len(ids_xl)}): raw unique = {len(ids_b)}")

    # 3. Hub C59-C: HUST Main Campus CLST Independent Ring-3 Baseline (2021-2026 Nature Portfolio)
    q_c = (
        '"College of Life Science and Technology"[ad] AND "Huazhong University of Science and Technology"[ad] '
        'AND 2021:2026[dp] AND ("Nat Commun"[ta] OR "Nature"[ta] OR "Nat Chem"[ta] OR "Nat Chem Biol"[ta] '
        'OR "Nat Microbiol"[ta] OR "Nat Metab"[ta] OR "Nat Biomed Eng"[ta] OR "Nat Neurosci"[ta] '
        'OR "Nat Struct Mol Biol"[ta] OR "Nat Cell Biol"[ta] OR "Nat Immunol"[ta] OR "Nat Aging"[ta] '
        'OR "Nat Biotechnol"[ta] OR "Nat Methods"[ta] OR "Nat Plants"[ta] OR "Nat Mater"[ta] '
        'OR "Nat Nanotechnol"[ta] OR "Nat Photonics"[ta] OR "Nat Protoc"[ta] OR "Nat Med"[ta] '
        'OR "Cell Discov"[ta] OR "Signal Transduct Target Ther"[ta]) NOT Review[pt] NOT "Published Erratum"[pt]'
    )
    cnt_c, ids_c = esearch(q_c, 250)
    print(f"  Hub C59-C (HUST CLST Main Campus Nature Portfolio 2021-2026): total={cnt_c}, returned={len(ids_c)}")

    all_ids = sorted(set(ids_a) | set(ids_b) | set(ids_c))
    print(f"\nFetching PubMed XML for {len(all_ids)} unique candidate PMIDs...")
    recs = efetch_pubmed(all_ids)
    print(f"Fetched {len(recs)} PubMed records.")

    hub_papers = {"HubA_ZhengLiu_TongjiHosp": [], "HubB_CongMa_KangNing_XinLiu_CLST": [], "HubC_HUST_CLST_Ring3_Baseline": []}
    used_pmids = set(EXCLUDED_PMIDS)

    # Disambiguate Hub A: Zheng Liu @ Tongji Hospital HUST
    for pm in ids_a:
        r = recs.get(pm)
        if not r or r["is_notice"] or pm in used_pmids:
            continue
        matched = False
        for au in r["authors"]:
            if au["full_name"].lower().replace("-", " ") == "zheng liu":
                aff = " ".join(au["affs"]).lower()
                if ("zhengliuent" in aff) or (("otolaryngology" in aff or "tongji hospital" in aff) and ("tongji" in aff or "huazhong" in aff)):
                    matched = True
                    break
        if matched:
            rc = dict(r); rc["hub"] = "HubA_ZhengLiu_TongjiHosp"; rc["sublab"] = "Zheng Liu"
            hub_papers["HubA_ZhengLiu_TongjiHosp"].append(rc)
            used_pmids.add(pm)

    # Disambiguate Hub B: Cong Ma, Kang Ning, Xin Liu @ HUST CLST
    for pm in ids_b:
        r = recs.get(pm)
        if not r or r["is_notice"] or pm in used_pmids:
            continue
        sublabs = []
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").strip()
            aff = " ".join(au["affs"]).lower()
            if nm == "cong ma" and ("cong.ma@hust.edu.cn" in aff or ("life science and technology" in aff and "huazhong" in aff) or ("molecular biophysics" in aff and "huazhong" in aff)):
                sublabs.append("Cong Ma")
            elif nm == "kang ning" and ("ningkang@hust.edu.cn" in aff or ("huazhong" in aff and ("life science" in aff or "bioinformatics" in aff or "molecular biophysics" in aff))):
                sublabs.append("Kang Ning")
            elif nm == "xin liu" and ("xliu@mail.hust.edu.cn" in aff or (("life science and technology" in aff or "molecular biophysics" in aff) and "huazhong" in aff and "tongji" not in aff and "hospital" not in aff)):
                sublabs.append("Xin Liu")
        if sublabs:
            sublabs = sorted(set(sublabs))
            rc = dict(r); rc["hub"] = "HubB_CongMa_KangNing_XinLiu_CLST"
            rc["sublab"] = "Cong Ma" if "Cong Ma" in sublabs and "Kang Ning" not in sublabs else ("Kang Ning / Xin Liu" if any(x in sublabs for x in ("Kang Ning", "Xin Liu")) else sublabs[0])
            rc["matched_pi"] = sublabs
            hub_papers["HubB_CongMa_KangNing_XinLiu_CLST"].append(rc)
            used_pmids.add(pm)

    # Disambiguate Hub C: Independent HUST Main Campus CLST Ring-3 Baseline (2021-2026 Nature Portfolio)
    # Strictly exclude Cong Ma, Kang Ning, Xin Liu, Bi-Feng Liu, Peng Chen, Yu Xue, AND require last author strictly at HUST CLST (NOT Tongji Medical College/Hospital!)
    EXCLUDED_CLST_PIS = {"cong ma", "kang ning", "xin liu", "bi-feng liu", "bifeng liu", "bi feng liu", "peng chen", "yu xue", "youming lu", "ling-qiang zhu", "zheng liu"}
    seen_pi_cnt = Counter()
    for pm in ids_c:
        r = recs.get(pm)
        if not r or r["is_notice"] or r["is_review"] or pm in used_pmids:
            continue
        if not r["doi"].lower().startswith("10.1038/"):
            continue
        au_names = {a["full_name"].lower().replace("-", " ").strip() for a in r["authors"]}
        if au_names & EXCLUDED_CLST_PIS:
            continue
        if not r["authors"]:
            continue
        last_au = r["authors"][-1]
        la_aff = " ".join(last_au["affs"]).lower()
        # MUST be led by HUST Main Campus CLST (NOT Tongji Medical College / Tongji Hospital / Union Hospital!)
        if "life science and technology" not in la_aff or "huazhong university of science" not in la_aff:
            continue
        if any(med in la_aff for med in ("tongji medical", "tongji hospital", "union hospital")):
            continue
        la_key = last_au["full_name"].lower().strip()
        if seen_pi_cnt[la_key] >= 2:
            continue
        seen_pi_cnt[la_key] += 1
        rc = dict(r); rc["hub"] = "HubC_HUST_CLST_Ring3_Baseline"; rc["sublab"] = last_au["full_name"]
        rc["matched_pi"] = [last_au["full_name"]]
        hub_papers["HubC_HUST_CLST_Ring3_Baseline"].append(rc)
        used_pmids.add(pm)
        if len(hub_papers["HubC_HUST_CLST_Ring3_Baseline"]) >= 45:
            break

    all_kept = {p["pmid"]: p for plist in hub_papers.values() for p in plist}
    rw_hub_hits, rw_clst_vs_tongji = check_rw(all_kept)

    print("\n=== CLUSTER C59 STRICT ZERO-OVERLAP ENUMERATION SUMMARY ===")
    hub_summary = {}
    for hk, plist in hub_papers.items():
        non_rev = [p for p in plist if not p["is_review"]]
        nat_spr = [p for p in non_rev if p["doi"].lower().startswith(("10.1038/", "10.1007/", "10.1186/"))]
        pmc_c = [p for p in non_rev if p["pmcid"]]
        errata = [p for p in plist if p["errata_in"]]
        retr = [p for p in plist if p["retraction_in"] or p["pmid"] in rw_hub_hits]
        print(f"  {hk:36s}: total={len(plist):3d} | non_rev={len(non_rev):3d} | Nat/Spr/BMC={len(nat_spr):2d} | PMC={len(pmc_c):3d} | Errata={len(errata):2d} | Retr={len(retr):2d}")
        for ep in errata[:10]:
            print(f"      ERRATUM: PMID={ep['pmid']} ({ep['year']} {ep['journal_iso']}) [{ep['sublab']}] -> {ep['errata_in']}")
        for rp in retr:
            print(f"      RETRACTION: PMID={rp['pmid']} ({rp['year']} {rp['journal_iso']}) [{rp['sublab']}] -> {rp['retraction_in']} / RW={rw_hub_hits.get(rp['pmid'])}")
        hub_summary[hk] = {
            "total_new_enumerated": len(plist),
            "non_review_new": len(non_rev),
            "nature_springer_bmc_new": len(nat_spr),
            "with_pmcid_new": len(pmc_c),
            "errata_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "sublab": p["sublab"], "errata_in": p["errata_in"]} for p in errata],
            "retraction_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "sublab": p["sublab"], "retraction_in": p["retraction_in"], "rw": rw_hub_hits.get(p["pmid"])} for p in retr],
        }

    # Sublab breakdown for Hub B and distinct PI count for Hub C
    print("  Hub B sublabs:", dict(Counter(p["sublab"] for p in hub_papers["HubB_CongMa_KangNing_XinLiu_CLST"])))
    print(f"  Hub C distinct OTHER CLST PIs: {len(seen_pi_cnt)}")
    print("  RW HUST CLST vs Tongji Medical:", {k: v for k, v in rw_clst_vs_tongji.items() if k != "clst_rw_sample"})
    if rw_clst_vs_tongji["clst_rw_sample"]:
        print("  HUST CLST RW records:")
        for x in rw_clst_vs_tongji["clst_rw_sample"]:
            print("   ", x)

    out = {
        "excluded_c13_c37_pmids_count": len(EXCLUDED_PMIDS),
        "rw_hust_clst_vs_tongji": rw_clst_vs_tongji,
        "hub_summary": hub_summary,
        "hub_papers": hub_papers,
    }
    (OUT_DIR / "step1_c59_enumerated.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nDONE! Saved step1_c59_enumerated.json")


if __name__ == "__main__":
    main()

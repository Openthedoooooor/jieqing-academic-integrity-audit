#!/usr/bin/env python3
"""
Cluster C73 Step 1: Collect ALL prior C1-C72 exclusions (local + R2) and strictly disambiguate
3 newly exposed senior hubs from C59 (2016-2026):
  - Hub C73-A: HUST CLST Qing K. Wang / Chengqi Xu / Yufeng Yao (excl. 37081014)
  - Hub C73-B: Academician Tao Xu (IBP CAS / GZLab) & Huisheng Liu (GZLab / GMU / IBP) (excl. 39068220)
  - Hub C73-C: HUST School of Chemistry & Chemical Engineering Jintao Zhu & Caili Huang (excl. 39737995)
Also cross-checks ALL enumerated papers against retraction_watch.sqlite (read-only) & PubMed Errata/Retractions.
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
OUT_DIR = BASE / "cluster_C73_hust_qkwang_chem_gzlab_taoxu"
OUT_DIR.mkdir(parents=True, exist_ok=True)
LOCAL_PRIOR_FILE = OUT_DIR / "c73_local_prior_ids.json"
RW_DB = BASE / "text_citation" / "data" / "retraction_watch.sqlite"


def collect_all_prior_exclusions():
    pmids, dois = set(), set()
    if LOCAL_PRIOR_FILE.exists():
        loc = json.loads(LOCAL_PRIOR_FILE.read_text(encoding="utf-8"))
        pmids.update(str(x) for x in loc.get("pmids", []))
        dois.update(str(x).strip().lower() for x in loc.get("dois", []))
    # Also scan ALL remote cluster_C* folders (excl. C73) for audited PMIDs/DOIs
    r2_files = 0
    for cdir in sorted(BASE.glob("cluster_*")):
        if not cdir.is_dir() or "cluster_C73" in cdir.name:
            continue
        for p in cdir.glob("*"):
            if not p.is_file():
                continue
            nl = p.name.lower()
            if "need_institutional" in nl or p.stat().st_size > 15_000_000:
                continue
            if p.suffix.lower() not in (".json", ".csv"):
                continue
            if not any(k in nl for k in ("summary", "verified", "hits", "sweep", "manifest", "audit", "per_lab", "stats")):
                continue
            r2_files += 1
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.findall(r'(?:"pmid"\s*:\s*"?|PMID[\s:=#]*)(\d{7,8})\b', txt, re.I):
                pmids.add(m)
            for m in re.findall(r"10\.\d{4,9}/[^\s\"\'<>,;\]\)]+", txt):
                d = m.rstrip(".,;:)`'\"").lower()
                if len(d) > 8:
                    dois.add(d)
        # Also include folder names under harvested_xlsx/*/<pmid>
        hdir = cdir / "harvested_xlsx"
        if hdir.exists():
            for sub in hdir.rglob("*"):
                if sub.is_dir() and sub.name.isdigit() and 7 <= len(sub.name) <= 8:
                    pmids.add(sub.name)

    # Explicitly guarantee all 3 C59 triggers are in exclusion set
    for pm in ("37081014", "39068220", "39737995"):
        pmids.add(pm)
    for d in ("10.1038/s41467-023-37809-x", "10.1038/s41467-024-50611-7", "10.1038/s41467-024-55099-9"):
        dois.add(d)

    print(f"Merged C1-C72 exclusion pool (+{r2_files} R2 cluster files): {len(pmids)} unique PMIDs, {len(dois)} unique DOIs.")
    return pmids, dois


def esearch(term, retmax=500):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        + urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"})
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "PaperAuditC73/1.0"}), timeout=30) as r:
                d = json.loads(r.read().decode("utf-8"))
                return int(d["esearchresult"]["count"]), d["esearchresult"]["idlist"]
        except Exception as e:
            time.sleep(1.5 * (attempt + 1))
            if attempt == 3:
                print(f"  [esearch ERR] {term[:60]}: {e}")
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
                req = urllib.request.Request(url, data=data, headers={"User-Agent": "PaperAuditC73/1.0"})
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
    rw_hits = {}
    if not RW_DB.exists():
        return rw_hits, {}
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

    # Also check RW macro counts for our 3 target institutions/labs
    macro = {}
    for label, sql in [
        ("ibp_cas_total_rw", "SELECT COUNT(*) FROM retractions WHERE lower(institution) LIKE '%institute of biophysics%' AND lower(institution) LIKE '%chinese academy of sciences%'"),
        ("gzlab_total_rw", "SELECT COUNT(*) FROM retractions WHERE lower(institution) LIKE '%guangzhou national laboratory%' OR lower(institution) LIKE '%bioland laboratory%'"),
        ("hust_chem_total_rw", "SELECT COUNT(*) FROM retractions WHERE lower(institution) LIKE '%huazhong university of science%' AND lower(institution) LIKE '%chemistry and chemical engineering%'"),
        ("hust_clst_total_rw", "SELECT COUNT(*) FROM retractions WHERE lower(institution) LIKE '%huazhong university of science%' AND lower(institution) LIKE '%life science and technology%'"),
    ]:
        macro[label] = cur.execute(sql).fetchone()[0]
    con.close()
    return rw_hits, macro


def main():
    excl_pmids, excl_dois = collect_all_prior_exclusions()

    # Hub C73-A: HUST CLST Qing K. Wang / Chengqi Xu / Yufeng Yao
    _, ids_a1 = esearch('("Wang, Qing K"[au] OR "Wang, Qing Kenneth"[au] OR "wangqing118@hust.edu.cn"[ad] OR "qkwang@hust.edu.cn"[ad]) AND 2016:2026[dp]', 500)
    _, ids_a2 = esearch('("Wang, Qing"[au] AND "Center for Human Genome Research"[ad] AND "Huazhong University"[ad]) AND 2016:2026[dp]', 300)
    _, ids_a3 = esearch('("Xu, Chengqi"[au] OR "Xu, Cheng-Qi"[au] OR "cqxu@hust.edu.cn"[ad]) AND ("Huazhong University of Science and Technology"[ad] OR "Center for Human Genome Research"[ad]) AND 2016:2026[dp]', 300)
    _, ids_a4 = esearch('("Yao, Yufeng"[au] OR "yaoyfeng@hust.edu.cn"[ad]) AND ("Huazhong University of Science and Technology"[ad] OR "Center for Human Genome Research"[ad] OR "College of Life Science and Technology"[ad]) AND 2016:2026[dp]', 300)
    ids_a = sorted(set(ids_a1) | set(ids_a2) | set(ids_a3) | set(ids_a4))
    print(f"  Hub C73-A (Qing K. Wang={len(set(ids_a1)|set(ids_a2))}, Chengqi Xu={len(ids_a3)}, Yufeng Yao={len(ids_a4)}): raw unique = {len(ids_a)}")

    # Hub C73-B: Academician Tao Xu (IBP CAS / GZLab) & Huisheng Liu (GZLab / GMU / IBP / HUST)
    _, ids_b1 = esearch('("Xu, Tao"[au]) AND ("Institute of Biophysics"[ad] OR "Guangzhou National Laboratory"[ad] OR "Bioland Laboratory"[ad] OR "xutao@ibp.ac.cn"[ad] OR "xutao@gzlab.ac.cn"[ad] OR ("National Laboratory of Biomacromolecules"[ad] AND "Chinese Academy of Sciences"[ad])) AND 2016:2026[dp]', 500)
    _, ids_b2 = esearch('("Liu, Huisheng"[au] OR "Liu, Hui-Sheng"[au]) AND ("Guangzhou National Laboratory"[ad] OR "Bioland Laboratory"[ad] OR "Guangzhou Medical University"[ad] OR "Institute of Biophysics"[ad] OR "Huazhong University of Science and Technology"[ad] OR "Liu_huisheng@gzlab.ac.cn"[ad]) AND 2016:2026[dp]', 300)
    ids_b = sorted(set(ids_b1) | set(ids_b2))
    print(f"  Hub C73-B (Tao Xu={len(ids_b1)}, Huisheng Liu={len(ids_b2)}): raw unique = {len(ids_b)}")

    # Hub C73-C: HUST School of Chemistry & Chemical Engineering Jintao Zhu & Caili Huang
    _, ids_c1 = esearch('("Zhu, Jintao"[au] OR "Zhu, Jin-Tao"[au] OR "jtzhu@mail.hust.edu.cn"[ad]) AND ("Huazhong University of Science and Technology"[ad] OR "jtzhu@mail.hust.edu.cn"[ad]) AND 2016:2026[dp]', 500)
    _, ids_c2 = esearch('("Huang, Caili"[au] OR "Huang, Cai-Li"[au] OR "cailihuang@hust.edu.cn"[ad]) AND ("Huazhong University of Science and Technology"[ad] OR "cailihuang@hust.edu.cn"[ad]) AND 2016:2026[dp]', 300)
    ids_c = sorted(set(ids_c1) | set(ids_c2))
    print(f"  Hub C73-C (Jintao Zhu={len(ids_c1)}, Caili Huang={len(ids_c2)}): raw unique = {len(ids_c)}")

    all_ids = sorted(set(ids_a) | set(ids_b) | set(ids_c))
    print(f"\nFetching PubMed XML for {len(all_ids)} unique raw candidate PMIDs...")
    recs = efetch_pubmed(all_ids)
    print(f"Fetched {len(recs)} PubMed records.")

    hub_papers = {
        "HubA_QingKWang_ChengqiXu_YufengYao_HUST": [],
        "HubB_TaoXu_HuishengLiu_IBP_GZLab": [],
        "HubC_JintaoZhu_CailiHuang_HUSTChem": [],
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

    # Disambiguate Hub A
    for pm in ids_a:
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        if is_prior(r):
            skipped_prior["HubA"] += 1
            continue
        matched = []
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").replace(".", "").strip()
            aff = " ".join(au["affs"]).lower()
            if nm in ("qing k wang", "qing kenneth wang") or (
                nm == "qing wang" and any(k in aff for k in ("human genome research", "wangqing118", "qkwang", "life science and technology", "cleveland clinic", "lerner research"))
            ):
                if any(k in aff for k in ("huazhong", "human genome research", "wangqing118", "qkwang", "cleveland clinic", "lerner research", "case western")):
                    matched.append("Qing K. Wang")
            elif nm in ("chengqi xu", "cheng qi xu") and any(k in aff for k in ("huazhong", "human genome research", "cqxu@")):
                matched.append("Chengqi Xu")
            elif nm in ("yufeng yao", "yu feng yao") and any(k in aff for k in ("huazhong", "human genome research", "life science and technology", "yaoyfeng@")):
                matched.append("Yufeng Yao")
        if matched:
            rc = dict(r)
            rc["hub"] = "HubA_QingKWang_ChengqiXu_YufengYao_HUST"
            rc["matched_pi"] = sorted(set(matched))
            rc["sublab"] = " / ".join(rc["matched_pi"])
            hub_papers[rc["hub"]].append(rc)
            used_pmids.add(pm)
            if r.get("doi"):
                used_dois.add(r["doi"].lower())

    # Disambiguate Hub B
    for pm in ids_b:
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        if is_prior(r):
            skipped_prior["HubB"] += 1
            continue
        matched = []
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").strip()
            aff = " ".join(au["affs"]).lower()
            if nm == "tao xu" and any(k in aff for k in ("institute of biophysics", "biomacromolecules", "guangzhou national laboratory", "bioland laboratory", "xutao@ibp", "xutao@gzlab")):
                matched.append("Tao Xu")
            elif nm in ("huisheng liu", "hui sheng liu") and any(k in aff for k in ("guangzhou national laboratory", "bioland laboratory", "guangzhou medical", "institute of biophysics", "huazhong university", "liu_huisheng@gzlab")):
                matched.append("Huisheng Liu")
        if matched:
            rc = dict(r)
            rc["hub"] = "HubB_TaoXu_HuishengLiu_IBP_GZLab"
            rc["matched_pi"] = sorted(set(matched))
            rc["sublab"] = " / ".join(rc["matched_pi"])
            hub_papers[rc["hub"]].append(rc)
            used_pmids.add(pm)
            if r.get("doi"):
                used_dois.add(r["doi"].lower())

    # Disambiguate Hub C
    for pm in ids_c:
        r = recs.get(pm)
        if not r or r["is_notice"]:
            continue
        if is_prior(r):
            skipped_prior["HubC"] += 1
            continue
        matched = []
        for au in r["authors"]:
            nm = au["full_name"].lower().replace("-", " ").strip()
            aff = " ".join(au["affs"]).lower()
            if nm in ("jintao zhu", "jin tao zhu") and any(k in aff for k in ("huazhong university", "chemistry and chemical engineering", "jtzhu@")):
                matched.append("Jintao Zhu")
            elif nm in ("caili huang", "cai li huang") and any(k in aff for k in ("huazhong university", "chemistry and chemical engineering", "cailihuang@")):
                matched.append("Caili Huang")
        if matched:
            rc = dict(r)
            rc["hub"] = "HubC_JintaoZhu_CailiHuang_HUSTChem"
            rc["matched_pi"] = sorted(set(matched))
            rc["sublab"] = " / ".join(rc["matched_pi"])
            hub_papers[rc["hub"]].append(rc)
            used_pmids.add(pm)
            if r.get("doi"):
                used_dois.add(r["doi"].lower())

    all_kept = {p["pmid"]: p for plist in hub_papers.values() for p in plist}
    rw_hits, rw_macro = check_rw(all_kept)
    for pm, p in all_kept.items():
        if pm in rw_hits:
            p["rw_hit"] = rw_hits[pm]

    print(f"\nSkipped due to C1-C72 zero-overlap guard: {dict(skipped_prior)}")
    print("=== CLUSTER C73 STRICT ZERO-OVERLAP ENUMERATION SUMMARY ===")
    hub_summary = {}
    for hk, plist in hub_papers.items():
        non_rev = [p for p in plist if not p["is_review"]]
        nat_spr = [p for p in non_rev if p["doi"].lower().startswith(("10.1038/", "10.1007/", "10.1186/"))]
        pmc_c = [p for p in non_rev if p["pmcid"]]
        errata = [p for p in plist if p["errata_in"]]
        retr = [p for p in plist if p["retraction_in"] or p["pmid"] in rw_hits]
        print(f"  {hk:42s}: total={len(plist):3d} | non_rev={len(non_rev):3d} | Nat/Spr/BMC={len(nat_spr):2d} | PMC={len(pmc_c):3d} | Errata={len(errata):2d} | Retr={len(retr):2d}")
        for ep in errata[:8]:
            print(f"      ERRATUM: PMID={ep['pmid']} ({ep['year']} {ep['journal_iso']}) [{ep['sublab']}] -> {ep['errata_in']}")
        for rp in retr:
            print(f"      RETRACTION: PMID={rp['pmid']} ({rp['year']} {rp['journal_iso']}) [{rp['sublab']}] -> {rp['retraction_in']} / RW={rw_hits.get(rp['pmid'])}")
        hub_summary[hk] = {
            "total_new_enumerated": len(plist),
            "non_review_new": len(non_rev),
            "nature_springer_bmc_new": len(nat_spr),
            "with_pmcid_new": len(pmc_c),
            "errata_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "sublab": p["sublab"], "errata_in": p["errata_in"]} for p in errata],
            "retraction_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "sublab": p["sublab"], "retraction_in": p["retraction_in"], "rw": rw_hits.get(p["pmid"])} for p in retr],
        }

    print("  RW institutional macro:", rw_macro)

    # Save exclusion pool snapshot for final zero-overlap assertion in Step 5
    (OUT_DIR / "prior_excluded_c1_c72.json").write_text(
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
    (OUT_DIR / "step1_c73_enumerated.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nDONE! Saved step1_c73_enumerated.json")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Cluster C25 Phase 1 Harvest (R2):
Three targeted flagship escalation sub-clusters (2016-2026, strictly excluding C11-audited papers):
  - C25-A: Zusen Fan (IBP CAS) & Nian Liu (IBP CAS / ZZU)
  - C25-B: Jian Zheng & Dongxin Lin (SYSUCC / CAMS)
  - C25-C1: Jian-Jun Yang (Dept of Anesthesiology, FAH-ZZU)
  - C25-C2: Ting Sun (Dept of Clinical Laboratory, FAH-ZZU)
  - C25-C3: Lie Yu / Chenxi Gu / Jianxiang Shi (FAH-ZZU Neurology/Ortho/Pharmacy & Henan Inst Med Pharm Sci)
Also queries local Retraction Watch SQLite (READ-ONLY) for every target PI.
"""

from __future__ import annotations

import json
import re
import socket
import sqlite3
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Set

# Force IPv4 on CentOS 8 R2 (IPv6 TLS hangs)
_ORIG_GAI = socket.getaddrinfo


def _ipv4_gai(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GAI(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_gai

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu")
C11_AUDIT = Path("/home/auditor/10T3/paper_audit/cluster_C11_zzu_pnas/c11_phase2_audit_complete.json")
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"


def _http_get(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "PaperIntegrityAudit/C25 (academic research)"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception:
            if attempt == 2:
                raise
            time.sleep(1.2 * (attempt + 1))
    return b""


def esearch_pubmed(term: str, retmax: int = 500) -> List[str]:
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": str(retmax), "retmode": "json"})
    raw = _http_get(f"{EUTILS}/esearch.fcgi?{q}")
    time.sleep(0.4)
    data = json.loads(raw.decode("utf-8", errors="replace"))
    return [str(x) for x in data.get("esearchresult", {}).get("idlist", [])]


def efetch_pubmed_batch(pmids: List[str]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for i in range(0, len(pmids), 100):
        chunk = pmids[i : i + 100]
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"})
        raw = _http_get(f"{EUTILS}/efetch.fcgi?{q}", timeout=40)
        time.sleep(0.45)
        root = ET.fromstring(raw)
        for art in root.findall(".//PubmedArticle"):
            pmid_el = art.find(".//MedlineCitation/PMID")
            if pmid_el is None or not pmid_el.text:
                continue
            pmid = pmid_el.text.strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/Title") or "").strip()
            iso_journal = (art.findtext(".//Journal/ISOAbbreviation") or journal).strip()
            year = (
                art.findtext(".//Journal/JournalIssue/PubDate/Year")
                or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate")
                or art.findtext(".//ArticleDate/Year")
                or ""
            ).strip()
            m_y = re.search(r"(20\d{2}|19\d{2})", year)
            pub_year = m_y.group(1) if m_y else ""

            pmcid = ""
            doi = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                idtype = aid.attrib.get("IdType", "")
                if idtype == "pmc" and aid.text:
                    pmcid = aid.text.strip()
                elif idtype == "doi" and aid.text:
                    doi = aid.text.strip()

            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            cc_list = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                cc_list.append(
                    {
                        "ref_type": cc.attrib.get("RefType", ""),
                        "pmid": (cc.findtext("PMID") or "").strip(),
                        "source": (cc.findtext("RefSource") or "").strip(),
                    }
                )
            pt_low = " ".join(pub_types).lower()
            cc_types = {c["ref_type"] for c in cc_list}
            is_ret = ("retracted publication" in pt_low) or ("retraction of publication" in pt_low) or ("RetractionIn" in cc_types)
            is_err = ("published erratum" in pt_low) or ("ErratumIn" in cc_types)
            is_eoc = ("expression of concern" in pt_low) or ("ExpressionOfConcernIn" in cc_types)

            authors = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                ini = (au.findtext("Initials") or "").strip()
                affs = ["".join(af.itertext()).strip() for af in au.findall(".//AffiliationInfo/Affiliation") if "".join(af.itertext()).strip()]
                if ln:
                    authors.append({"name": f"{fn} {ln}".strip(), "last": ln, "fore": fn, "initials": ini, "affs": affs})

            abstract = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
            grants = [g.text.strip() for g in art.findall(".//GrantList/Grant/GrantID") if g.text]
            out.append(
                {
                    "pmid": pmid,
                    "pmcid": pmcid,
                    "doi": doi,
                    "title": title,
                    "journal": journal,
                    "iso_journal": iso_journal,
                    "pub_year": pub_year,
                    "pub_types": pub_types,
                    "comments_corrections": cc_list,
                    "is_retracted_pubmed": is_ret,
                    "is_erratum_pubmed": is_err,
                    "is_eoc_pubmed": is_eoc,
                    "authors": authors,
                    "last_author": authors[-1]["name"] if authors else "",
                    "first_author": authors[0]["name"] if authors else "",
                    "abstract": abstract[:1500],
                    "grants": grants,
                }
            )
    return out


def _norm_tok(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower())


def verify_lab_match(lab_id: str, rec: Dict[str, Any]) -> List[str]:
    """Strict author forename + affiliation disambiguation per sub-cluster lab."""
    matched = []
    all_aff = " ".join(" ".join(a["affs"]) for a in rec["authors"]).lower()
    auths = rec["authors"]

    if lab_id == "C25A_ZusenFan_IBP":
        for a in auths:
            ln, fn = _norm_tok(a["last"]), _norm_tok(a["fore"])
            af = " ".join(a["affs"]).lower()
            if ln == "fan" and fn in ("zusen", "zs") and any(k in (af or all_aff) for k in ("biophysics", "ibp", "fanz@", "chinese academy of sciences", "tianjian")):
                matched.append(f"Zusen Fan ({a['name']})")
            elif ln == "liu" and fn == "nian" and any(k in (af or all_aff) for k in ("biophysics", "ibp", "tianjian", "zhengzhou")):
                # Only include Nian Liu if co-authored with Zusen Fan / Pingping Zhu / Xinjuan Fan / Yunlong Wang / IBP
                if any(k in all_aff for k in ("biophysics", "tianjian")) or any(_norm_tok(x["last"]) == "fan" and _norm_tok(x["fore"]) in ("zusen", "xinjuan") for x in auths):
                    matched.append(f"Nian Liu ({a['name']})")

    elif lab_id == "C25B_JianZheng_DongxinLin_SYSUCC":
        for a in auths:
            ln, fn = _norm_tok(a["last"]), _norm_tok(a["fore"])
            af = " ".join(a["affs"]).lower()
            ctx = af or all_aff
            if ln == "zheng" and fn == "jian" and any(k in ctx for k in ("sun yat-sen university cancer center", "sysucc", "oncology in south china", "cancer hospital", "chinese academy of medical sciences")):
                matched.append(f"Jian Zheng ({a['name']})")
            elif ln == "lin" and fn in ("dongxin", "dx") and any(k in ctx for k in ("sun yat-sen", "oncology in south china", "chinese academy of medical sciences", "peking union", "cancer hospital")):
                matched.append(f"Dongxin Lin ({a['name']})")

    elif lab_id == "C25C1_JianJunYang_ZZU_Anesth":
        for a in auths:
            ln, fn = _norm_tok(a["last"]), _norm_tok(a["fore"])
            af = " ".join(a["affs"]).lower()
            ctx = af or all_aff
            if ln == "yang" and fn in ("jianjun", "jj") and ("zhengzhou" in ctx) and any(k in ctx for k in ("first affiliated hospital", "anesthesiology", "perioperative", "pain")):
                matched.append(f"Jian-Jun Yang ({a['name']})")

    elif lab_id == "C25C2_TingSun_ZZU_ClinLab":
        for a in auths:
            ln, fn = _norm_tok(a["last"]), _norm_tok(a["fore"])
            af = " ".join(a["affs"]).lower()
            ctx = af or all_aff
            if ln == "sun" and fn == "ting" and ("first affiliated hospital of zhengzhou university" in ctx or ("zhengzhou university" in ctx and "first affiliated" in ctx)):
                # Strictly require Clinical Laboratory / Laboratory Medicine OR co-authorship with Qian Jiang / Jiao Zhao / Liang Ming
                co_names = {(_norm_tok(x["last"]), _norm_tok(x["fore"])) for x in auths}
                if any(k in ctx for k in ("clinical laboratory", "laboratory medicine")) or bool(co_names & {("jiang", "qian"), ("zhao", "jiao"), ("ming", "liang"), ("peng", "chen")}):
                    matched.append(f"Ting Sun ({a['name']})")

    elif lab_id == "C25C3_LieYu_ChenxiGu_JianxiangShi_ZZU":
        for a in auths:
            ln, fn = _norm_tok(a["last"]), _norm_tok(a["fore"])
            af = " ".join(a["affs"]).lower()
            ctx = af or all_aff
            if ln == "yu" and fn == "lie" and ("zhengzhou" in ctx) and any(k in ctx for k in ("first affiliated", "neurology")):
                matched.append(f"Lie Yu ({a['name']})")
            elif ln == "gu" and fn == "chenxi" and ("zhengzhou" in ctx) and ("first affiliated" in ctx):
                matched.append(f"Chenxi Gu ({a['name']})")
            elif ln == "shi" and fn == "jianxiang" and ("zhengzhou" in ctx) and any(k in ctx for k in ("medical and pharmaceutical", "first affiliated", "zhengzhou university")):
                matched.append(f"Jianxiang Shi ({a['name']})")

    return list(dict.fromkeys(matched))


def query_retraction_watch() -> Dict[str, List[Dict[str, Any]]]:
    """Query local Retraction Watch SQLite (READ-ONLY) for each C25 target PI."""
    res: Dict[str, List[Dict[str, Any]]] = {}
    if not RW_DB.exists():
        return res
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    # Inspect column names dynamically
    cols = [r[1] for r in cur.execute("PRAGMA table_info(retractions)").fetchall()]
    author_col = next((c for c in cols if "author" in c.lower()), "Author")
    inst_col = next((c for c in cols if "inst" in c.lower()), "Institution")
    title_col = next((c for c in cols if "title" in c.lower()), "Title")
    jour_col = next((c for c in cols if "journal" in c.lower()), "Journal")
    doi_col = next((c for c in cols if "originalpaperdoi" in c.lower() or c.lower() == "doi"), "OriginalPaperDOI")
    date_col = next((c for c in cols if "retractiondate" in c.lower()), "RetractionDate")
    reason_col = next((c for c in cols if "reason" in c.lower()), "Reason")

    queries = [
        ("C25A_ZusenFan_IBP", ["%Zusen Fan%", "%Fan, Zusen%"], ["biophysics", "chinese academy of sciences"]),
        ("C25A_NianLiu", ["%Nian Liu%", "%Liu, Nian%"], ["biophysics", "zhengzhou"]),
        ("C25B_JianZheng_SYSUCC", ["%Jian Zheng%", "%Zheng, Jian%"], ["sun yat-sen", "chinese academy of medical sciences"]),
        ("C25B_DongxinLin_SYSUCC", ["%Dongxin Lin%", "%Lin, Dongxin%"], ["sun yat-sen", "chinese academy of medical sciences", "peking union"]),
        ("C25C1_JianJunYang_ZZU", ["%Jian-Jun Yang%", "%Jianjun Yang%", "%Yang, Jian-Jun%", "%Yang, Jianjun%"], ["zhengzhou", "jinling", "zhongda", "anesthesiology"]),
        ("C25C2_TingSun_ZZU", ["%Ting Sun%", "%Sun, Ting%"], ["zhengzhou"]),
        ("C25C3_LieYu_ChenxiGu_JianxiangShi_ZZU", ["%Lie Yu%", "%Chenxi Gu%", "%Jianxiang Shi%"], ["zhengzhou"]),
    ]
    for key, name_pats, inst_kws in queries:
        hits = []
        seen_ids = set()
        for pat in name_pats:
            rows = cur.execute(
                f"SELECT * FROM retractions WHERE {author_col} LIKE ?",
                (pat,),
            ).fetchall()
            for r in rows:
                d = dict(r)
                inst = str(d.get(inst_col, "")).lower()
                if any(k in inst for k in inst_kws):
                    uid = str(d.get(doi_col) or d.get(title_col))
                    if uid not in seen_ids:
                        seen_ids.add(uid)
                        hits.append(
                            {
                                "title": d.get(title_col),
                                "journal": d.get(jour_col),
                                "doi": d.get(doi_col),
                                "authors": d.get(author_col),
                                "institution": d.get(inst_col),
                                "retraction_date": d.get(date_col),
                                "reason": d.get(reason_col),
                            }
                        )
        res[key] = hits
    conn.close()
    return res


def main() -> None:
    t0 = time.monotonic()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Load ALL C11 audited PMIDs so we strictly exclude them from C25 non-overlapping denominators!
    c11_data = json.loads(C11_AUDIT.read_text(encoding="utf-8"))
    c11_audited_pmids: Set[str] = {str(pr["pmid"]) for pr in c11_data["paper_results"] if pr.get("xlsx_audited")}
    print(f"[C25 Phase1] Loaded {len(c11_audited_pmids)} C11-audited PMIDs to exclude from non-overlapping C25 denominators.", flush=True)

    lab_queries = {
        "C25A_ZusenFan_IBP": [
            '("Fan Z"[Author] OR "Fan Zusen"[Author]) AND ("Institute of Biophysics"[Affiliation] OR "fanz@moon.ibp.ac.cn"[Affiliation]) AND 2016:2026[dp]',
            '("Liu N"[Author] OR "Liu Nian"[Author]) AND ("Institute of Biophysics"[Affiliation] OR "Tianjian Laboratory"[Affiliation]) AND 2018:2026[dp]',
        ],
        "C25B_JianZheng_DongxinLin_SYSUCC": [
            '("Zheng J"[Author] OR "Zheng Jian"[Author]) AND ("Sun Yat-sen University Cancer Center"[Affiliation] OR "State Key Laboratory of Oncology in South China"[Affiliation]) AND 2016:2026[dp]',
            '("Lin D"[Author] OR "Lin Dongxin"[Author]) AND ("Sun Yat-sen University Cancer Center"[Affiliation] OR "State Key Laboratory of Oncology in South China"[Affiliation] OR "Cancer Hospital, Chinese Academy of Medical Sciences"[Affiliation]) AND 2016:2026[dp]',
        ],
        "C25C1_JianJunYang_ZZU_Anesth": [
            '("Yang JJ"[Author] OR "Yang Jian-Jun"[Author] OR "Yang Jianjun"[Author]) AND "First Affiliated Hospital of Zhengzhou University"[Affiliation] AND 2018:2026[dp]',
            '("Yang JJ"[Author] OR "Yang Jian-Jun"[Author]) AND "Zhengzhou University"[Affiliation] AND "Anesthesiology"[Affiliation] AND 2018:2026[dp]',
        ],
        "C25C2_TingSun_ZZU_ClinLab": [
            '("Sun T"[Author] OR "Sun Ting"[Author]) AND "First Affiliated Hospital of Zhengzhou University"[Affiliation] AND ("Clinical Laboratory"[Affiliation] OR "Laboratory Medicine"[Affiliation]) AND 2018:2026[dp]',
            '"Sun Ting"[Author] AND "First Affiliated Hospital of Zhengzhou University"[Affiliation] AND 2018:2026[dp]',
        ],
        "C25C3_LieYu_ChenxiGu_JianxiangShi_ZZU": [
            '("Yu L"[Author] OR "Yu Lie"[Author]) AND "First Affiliated Hospital of Zhengzhou University"[Affiliation] AND "Neurology"[Affiliation] AND 2018:2026[dp]',
            '("Gu C"[Author] OR "Gu Chenxi"[Author]) AND "First Affiliated Hospital of Zhengzhou University"[Affiliation] AND 2018:2026[dp]',
            '("Shi J"[Author] OR "Shi Jianxiang"[Author]) AND "Zhengzhou University"[Affiliation] AND ("Medical and Pharmaceutical Sciences"[Affiliation] OR "First Affiliated Hospital"[Affiliation]) AND 2018:2026[dp]',
        ],
    }

    lab_portfolios: Dict[str, List[Dict[str, Any]]] = {}
    lab_counts: Dict[str, Dict[str, Any]] = {}
    global_seen: Set[str] = set()

    for lab_id, qlist in lab_queries.items():
        raw_pmids: Set[str] = set()
        for q in qlist:
            ids = esearch_pubmed(q, retmax=500)
            raw_pmids.update(ids)
            print(f"  [{lab_id}] query returned {len(ids)} PMIDs (union={len(raw_pmids)})", flush=True)

        recs = efetch_pubmed_batch(sorted(raw_pmids))
        pure: List[Dict[str, Any]] = []
        excluded_c11: List[str] = []
        excluded_homonym = 0
        excluded_erratum_entry = 0

        for r in recs:
            pid = r["pmid"]
            # Skip standalone Erratum/Correction PubMed records as primary papers (keep their parent paper's cc_list)
            pt_low = " ".join(r["pub_types"]).lower()
            if "published erratum" in pt_low or "retraction of publication" in pt_low:
                excluded_erratum_entry += 1
                continue
            m_auth = verify_lab_match(lab_id, r)
            if not m_auth:
                excluded_homonym += 1
                continue
            if pid in c11_audited_pmids:
                excluded_c11.append(pid)
                continue
            if pid in global_seen:
                continue
            global_seen.add(pid)
            r["lab_id"] = lab_id
            r["matched_pi_authors"] = m_auth
            pure.append(r)

        pure.sort(key=lambda x: (x.get("pub_year") or "0000", x["pmid"]), reverse=True)
        lab_portfolios[lab_id] = pure
        n_pmc = sum(1 for x in pure if x["pmcid"])
        n_nat = sum(1 for x in pure if x["doi"].startswith("10.1038/"))
        n_ret = sum(1 for x in pure if x["is_retracted_pubmed"])
        n_err = sum(1 for x in pure if x["is_erratum_pubmed"])
        lab_counts[lab_id] = {
            "raw_pubmed_hits": len(raw_pmids),
            "homonyms_filtered": excluded_homonym,
            "standalone_errata_filtered": excluded_erratum_entry,
            "c11_overlap_excluded": sorted(excluded_c11),
            "pure_non_overlapping_papers": len(pure),
            "with_pmcid": n_pmc,
            "nature_portfolio_10_1038": n_nat,
            "pubmed_retracted_count": n_ret,
            "pubmed_errata_linked_count": n_err,
            "errata_or_retracted_pmids": [
                {"pmid": x["pmid"], "year": x["pub_year"], "journal": x["iso_journal"], "retracted": x["is_retracted_pubmed"], "erratum": x["is_erratum_pubmed"], "cc": x["comments_corrections"]}
                for x in pure
                if x["is_retracted_pubmed"] or x["is_erratum_pubmed"] or x["is_eoc_pubmed"]
            ],
        }
        print(
            f"  ==> [{lab_id}] PURE NON-OVERLAP={len(pure)} (PMCID={n_pmc}, Nature10.1038={n_nat}, Ret={n_ret}, Err={n_err}, C11_excl={excluded_c11}, Homonyms={excluded_homonym})",
            flush=True,
        )

    rw_summary = query_retraction_watch()
    print("\n=== RETRACTION WATCH SQLITE CHECK ===", flush=True)
    for k, v in rw_summary.items():
        print(f"  {k}: {len(v)} RW records", flush=True)
        for item in v[:5]:
            print(f"    - {item['retraction_date']} | {item['journal']} | {item['doi']} | {str(item['title'])[:75]}", flush=True)

    payload = {
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "c11_excluded_pmids_count": len(c11_audited_pmids),
        "lab_counts": lab_counts,
        "retraction_watch_summary": rw_summary,
        "lab_portfolios": lab_portfolios,
    }
    out_fp = OUT_DIR / "c25_phase1_portfolio.json"
    out_fp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[C25 Phase1 DONE] Saved {out_fp} in {payload['elapsed_sec']}s", flush=True)


if __name__ == "__main__":
    main()

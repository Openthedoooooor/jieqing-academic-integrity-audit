#!/usr/bin/env python3
"""Step 1b: Robustly finish Part 2 (JCI & PLOS Biology Wave-3) discovery with XML/429 retry,
and print a concise sanity check of Part 1 (Cluster C41) disambiguation + Errata/CC details."""

import json
import re
import sqlite3
import subprocess
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")
GLOBAL_EXCL = json.loads((BASE / "metadata/global_prior_pmcids.json").read_text(encoding="utf-8"))
PRIOR_PMCIDS = set(GLOBAL_EXCL["pmcids"])
SEED_PMCIDS = {"PMC10019680", "PMC12233908", "PMC10688989", "PMC10575737", "PMC10801921"}

def curl_get_xml(url: str, timeout: int = 45, retries: int = 5) -> ET.Element:
    for attempt in range(retries):
        res = subprocess.run(
            ["curl", "-sS", "-L", "--max-time", str(timeout), url],
            capture_output=True, text=True, check=False
        )
        txt = res.stdout.strip()
        if res.returncode == 0 and txt.startswith("<") and "<ERROR>" not in txt[:300]:
            try:
                return ET.fromstring(txt)
            except ET.ParseError:
                pass
        wait = 2.0 * (attempt + 1)
        print(f"    [retry {attempt+1}] sleep {wait}s (prefix={txt[:80]!r})")
        time.sleep(wait)
    raise RuntimeError(f"Failed XML fetch after {retries} attempts: {url[:120]}")

def curl_get_json(url: str, timeout: int = 30, retries: int = 5) -> dict:
    for attempt in range(retries):
        res = subprocess.run(
            ["curl", "-sS", "-L", "--max-time", str(timeout), url],
            capture_output=True, text=True, check=False
        )
        txt = res.stdout.strip()
        if res.returncode == 0 and txt.startswith("{"):
            try:
                return json.loads(txt)
            except json.JSONDecodeError:
                pass
        time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"Failed JSON fetch: {url[:120]}")

def esearch_pmids(term: str, retmax: int = 2000) -> list[str]:
    q = urllib.parse.quote(term)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retmax={retmax}&retmode=json"
    data = curl_get_json(url)
    time.sleep(0.7)
    return data.get("esearchresult", {}).get("idlist", [])

def efetch_pubmed_batch(pmids: list[str]) -> list[dict]:
    records = []
    batch_size = 100
    for i in range(0, len(pmids), batch_size):
        chunk = pmids[i:i + batch_size]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(chunk)}&retmode=xml"
        root = curl_get_xml(url, timeout=45)
        for art in root.findall(".//PubmedArticle"):
            pmid = art.findtext(".//MedlineCitation/PMID") or ""
            pmcid = ""
            doi = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "pmc" and aid.text:
                    pmcid = aid.text.strip().upper()
                    if not pmcid.startswith("PMC"):
                        pmcid = "PMC" + pmcid
                elif t == "doi" and aid.text:
                    doi = aid.text.strip().lower()
            title_el = art.find(".//ArticleTitle")
            title = "".join(title_el.itertext()).strip() if title_el is not None else ""
            journal = art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//MedlineJournalInfo/MedlineTA") or ""
            medline_ta = art.findtext(".//MedlineJournalInfo/MedlineTA") or ""
            year = art.findtext(".//Journal/JournalIssue/PubDate/Year") or ""
            if not year:
                med_date = art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or ""
                m = re.search(r"(20\d{2}|19\d{2})", med_date)
                year = m.group(1) if m else ""
            if not year:
                year = art.findtext(".//ArticleDate/Year") or ""
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            grants = [g.findtext("GrantID").strip() for g in art.findall(".//GrantList/Grant") if g.findtext("GrantID")]
            cc_list = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if any(k in rt for k in ["Retract", "Erratum", "Concern", "Corrigendum", "Republish", "Update"]):
                    cc_list.append({
                        "type": rt,
                        "ref_source": cc.findtext("RefSource") or "",
                        "ref_pmid": cc.findtext("PMID") or "",
                    })
            authors = []
            for idx, au in enumerate(art.findall(".//AuthorList/Author")):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                ini = (au.findtext("Initials") or "").strip()
                affs = ["".join(a.itertext()).strip() for a in au.findall(".//Affiliation")]
                authors.append({"idx": idx, "last": ln, "fore": fn, "init": ini, "affs": affs})
            records.append({
                "pmid": pmid, "pmcid": pmcid, "doi": doi,
                "journal": journal, "medline_ta": medline_ta, "year": year,
                "title": title, "pub_types": pub_types, "grants": grants,
                "comments_corrections": cc_list, "authors": authors,
            })
        time.sleep(0.85)
    return records

def load_rw_lookup():
    conn = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    cur = conn.cursor()
    by_doi, by_pmid = {}, {}
    for d_norm, pmid, nature, reason, rdate, rtitle in cur.execute(
        "SELECT original_doi_norm, original_pmid, retraction_nature, reason, retraction_date_iso, title FROM retractions"
    ):
        rec = {"nature": nature, "reason": reason, "date": rdate, "title": rtitle}
        if d_norm:
            by_doi[str(d_norm).strip().lower()] = rec
        if pmid and str(pmid).strip() not in {"0", ""}:
            by_pmid[str(pmid).strip()] = rec
    conn.close()
    return by_doi, by_pmid

def is_research_article(rec: dict) -> bool:
    pts = set(rec.get("pub_types", []))
    bad = {
        "Published Erratum", "Retraction of Publication", "Retracted Publication",
        "Editorial", "Comment", "Letter", "News", "Review", "Systematic Review",
        "Expression of Concern", "Corrigendum", "Interview", "Biography", "Autobiography",
        "Portrait", "Historical Article", "Consensus Development Conference", "Guideline",
        "Practice Guideline", "Book Chapter", "Preprint",
    }
    if pts & bad:
        return False
    t_low = (rec.get("title") or "").lower().strip()
    if t_low.startswith(("correction:", "author correction:", "publisher correction:", "erratum", "retraction", "corrigendum", "expression of concern")):
        return False
    return True

def main():
    p1 = json.loads((BASE / "metadata/part1_c41_papers.json").read_text(encoding="utf-8"))
    p1_pmcids = set()
    print("=== PART 1 SANITY CHECK ===")
    for lid, d in p1.items():
        papers = d["papers"]
        j_cnt = Counter(x["medline_ta"] for x in papers)
        mb_cnt = Counter(x["pi_match"]["matched_by"] for x in papers)
        for x in papers:
            if x["pmcid"]:
                p1_pmcids.add(x["pmcid"])
        print(f"\n[{lid}] N={len(papers)} (with_PMCID={d['with_pmcid_count']}, senior={d['senior_pos_count']})")
        print(f"  matched_by: {dict(mb_cnt)}")
        print(f"  top journals: {j_cnt.most_common(8)}")
        if d["errata_hits"]:
            print(f"  Errata/CC ({len(d['errata_hits'])}):")
            for e in d["errata_hits"]:
                print(f"    PMID={e['pmid']} ({e['year']} {e['journal']}) pts={e['pub_types']} cc={e['cc']} | {e['title'][:75]}")
        # Spot-check 5 sample affiliations for Jie Zhang / Dawang Zhou to ensure zero homonym leakage
        if lid in {"C41_L1_JieZhang_XMU", "C41_L3_DawangZhou_XMU"}:
            print("  Sample non-ORCID/non-grant papers:")
            shown = 0
            for x in papers:
                if x["pi_match"]["matched_by"] not in {"ORCID", "GRANT_81925010", "GRANT_81925016"}:
                    print(f"    PMID={x['pmid']} {x['year']} {x['medline_ta']} [{x['pi_match']['matched_by']}] {x['pi_match']['pi_name_xml']} | {x['pi_match']['pi_aff'][:110]}")
                    shown += 1
                    if shown >= 8:
                        break

    print("\n=== PART 2: JCI & PLOS BIOLOGY WAVE-3 DISCOVERY ===")
    rw_doi, rw_pmid = load_rw_lookup()
    part2_out = {}
    for jkey, query in [
        ("JCI", '"J Clin Invest"[ta] AND China[ad] AND 2020:2026[dp]'),
        ("PLOS_Biology", '"PLoS Biol"[ta] AND China[ad] AND 2020:2026[dp]'),
    ]:
        pmids = esearch_pmids(query, retmax=2000)
        print(f"  [{jkey}] PubMed hits: {len(pmids)}")
        recs = efetch_pubmed_batch(pmids)
        kept = []
        stats = Counter()
        for r in recs:
            stats["total_raw"] += 1
            if not is_research_article(r):
                stats["non_research"] += 1
                continue
            pmcid = r["pmcid"]
            if not pmcid:
                stats["no_pmcid"] += 1
                continue
            if pmcid in PRIOR_PMCIDS or pmcid in SEED_PMCIDS:
                stats["excluded_prior_sweep"] += 1
                continue
            if pmcid in p1_pmcids:
                stats["excluded_in_part1"] += 1
                continue
            d_norm = (r.get("doi") or "").strip().lower()
            if (d_norm and d_norm in rw_doi) or (r["pmid"] in rw_pmid):
                stats["excluded_rw_flagged"] += 1
                continue
            if any(c["type"] in {"RetractionIn", "ExpressionOfConcernIn"} for c in r["comments_corrections"]):
                stats["excluded_pubmed_retracted"] += 1
                continue
            aff_texts = [" ".join(a["affs"]).lower() for a in r["authors"]]
            china_last = any("china" in t for t in aff_texts[-2:]) if aff_texts else False
            china_first = any("china" in t for t in aff_texts[:2]) if aff_texts else False
            if not (china_last or china_first):
                stats["excluded_minor_china_coauthor"] += 1
                continue
            jq_grants = [g for g in r["grants"] if re.match(r"^[38](1[5-9]|2[0-6])25\d{3}$", g.strip())]
            r_compact = {k: v for k, v in r.items() if k != "authors"}
            r_compact["n_authors"] = len(r["authors"])
            r_compact["last_authors"] = [f"{a['fore']} {a['last']}" for a in r["authors"][-3:]]
            r_compact["last_aff"] = " | ".join(r["authors"][-1]["affs"])[:220] if r["authors"] else ""
            r_compact["china_last"] = china_last
            r_compact["jieqing_grants"] = jq_grants
            kept.append(r_compact)
            stats["eligible_untouched_unflagged"] += 1
        print(f"  => [{jkey}] stats: {dict(stats)}")
        part2_out[jkey] = {
            "stats": dict(stats),
            "papers": sorted(kept, key=lambda x: (1 if x["china_last"] else 0, x["year"], x["pmid"]), reverse=True),
        }

    (BASE / "metadata/part2_jci_plosb_candidates.json").write_text(
        json.dumps(part2_out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("\nDONE Step 1b!")

if __name__ == "__main__":
    main()

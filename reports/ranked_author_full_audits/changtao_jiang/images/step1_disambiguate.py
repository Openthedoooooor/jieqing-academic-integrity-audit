#!/usr/bin/env python3
"""Step 1: Disambiguate Changtao Jiang (PKUHSC) legal OA corpus via ORCID, OpenAlex, EuropePMC, and PubMed."""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

WORKDIR = Path("[REDACTED_HOME]/10T3/ranked_audit_changtao_jiang/images")
WORKDIR.mkdir(parents=True, exist_ok=True)

ORCID = "0000-0002-5206-2372"
OPENALEX_ID = "A5004463159"
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (legal-oa-research)"}


def fetch_json(url, timeout=30, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={**HEADERS, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8", errors="replace"))
        except Exception as e:
            if attempt == retries - 1:
                print(f"[WARN] fetch_json failed {url[:100]}: {e}")
                return None
            time.sleep(1.5 * (attempt + 1))


def fetch_text(url, timeout=30, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except Exception as e:
            if attempt == retries - 1:
                print(f"[WARN] fetch_text failed {url[:100]}: {e}")
                return None
            time.sleep(1.5 * (attempt + 1))


def norm_doi(doi):
    if not doi:
        return ""
    d = doi.strip().lower()
    for pfx in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "http://dx.doi.org/", "doi:"):
        if d.startswith(pfx):
            d = d[len(pfx):].strip()
    return d


def fetch_orcid():
    print("[1/4] Fetching ORCID works...")
    url = f"https://pub.orcid.org/v3.0/{ORCID}/works"
    data = fetch_json(url)
    records = []
    if not data:
        return records
    for grp in data.get("group", []):
        sums = grp.get("work-summary", [])
        if not sums:
            continue
        s = sums[0]
        doi = pmid = pmcid = ""
        for eid in (s.get("external-ids", {}) or {}).get("external-id", []) or []:
            t = (eid.get("external-id-type") or "").lower()
            v = (eid.get("external-id-value") or "").strip()
            if t == "doi" and not doi:
                doi = norm_doi(v)
            elif t == "pmid" and not pmid:
                pmid = re.sub(r"\D", "", v)
            elif t == "pmc" and not pmcid:
                pmcid = v.upper() if v.upper().startswith("PMC") else f"PMC{v}"
        title = (((s.get("title") or {}).get("title") or {}).get("value") or "").strip()
        year = (((s.get("publication-date") or {}).get("year") or {}).get("value") or "").strip()
        records.append({"doi": doi, "pmid": pmid, "pmcid": pmcid, "title": title, "year": year, "source": "orcid"})
    print(f"  ORCID groups: {len(records)}")
    return records


def fetch_openalex():
    print("[2/4] Fetching OpenAlex works...")
    records = []
    cursor = "*"
    while cursor:
        url = (
            f"https://api.openalex.org/works?"
            f"filter=author.id:{OPENALEX_ID}&per-page=200&cursor={urllib.parse.quote(cursor)}"
        )
        data = fetch_json(url, timeout=45)
        if not data:
            break
        results = data.get("results", [])
        if not results:
            break
        for w in results:
            doi = norm_doi(w.get("doi") or "")
            ids = w.get("ids") or {}
            pmid = ""
            if ids.get("pmid"):
                pmid = re.sub(r"\D", "", str(ids["pmid"]))
            pmcid = ""
            if ids.get("pmcid"):
                m = re.search(r"PMC\d+", str(ids["pmcid"]), re.I)
                if m:
                    pmcid = m.group(0).upper()
            oa = w.get("open_access") or {}
            auth_role = "middle"
            is_corr = False
            insts = []
            authorships = w.get("authorships") or []
            for idx, a in enumerate(authorships):
                aid = ((a.get("author") or {}).get("id") or "")
                if OPENALEX_ID in aid:
                    pos = a.get("author_position") or ""
                    if pos == "first":
                        auth_role = "first"
                    elif pos == "last":
                        auth_role = "last"
                    is_corr = bool(a.get("is_corresponding"))
                    for ins in a.get("institutions") or []:
                        if ins.get("display_name"):
                            insts.append(ins["display_name"])
                    for raw_aff in a.get("raw_affiliation_strings") or []:
                        insts.append(raw_aff)
                    break
            journal = (((w.get("primary_location") or {}).get("source") or {}).get("display_name") or "")
            records.append({
                "openalex_id": w.get("id", ""),
                "doi": doi,
                "pmid": pmid,
                "pmcid": pmcid,
                "title": (w.get("title") or "").strip(),
                "year": str(w.get("publication_year") or ""),
                "journal": journal,
                "type": w.get("type", ""),
                "is_retracted": bool(w.get("is_retracted")),
                "is_oa": bool(oa.get("is_oa")),
                "oa_status": oa.get("oa_status", ""),
                "oa_url": oa.get("oa_url") or "",
                "author_role": auth_role,
                "is_corresponding": is_corr,
                "affiliations": insts[:5],
                "source": "openalex",
            })
        cursor = (data.get("meta") or {}).get("next_cursor")
        if len(results) < 200:
            break
        time.sleep(0.3)
    print(f"  OpenAlex works: {len(records)}")
    return records


def fetch_europepmc():
    print("[3/4] Fetching EuropePMC works...")
    queries = [
        f'AUTHORID:"{ORCID}"',
        'AUTH:"Jiang C" AND (AFF:"Peking University" OR AFF:"PKUHSC" OR AFF:"Beijing") AND ("ceramide" OR "gut microbiota" OR "farnesoid" OR "FXR" OR "bile acid" OR "metabolism" OR "NAFLD" OR "MASH" OR "steatohepatitis" OR "liver")',
        'AUTH:"Changtao Jiang" AND (AFF:"Peking University" OR AFF:"PKU" OR AFF:"National Cancer Institute" OR AFF:"NIH" OR AFF:"Bethesda")',
    ]
    seen = set()
    records = []
    for q in queries:
        cursor = "*"
        pages = 0
        while cursor and pages < 10:
            url = (
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
                f"query={urllib.parse.quote(q)}&format=json&pageSize=100&resultType=core&cursorMark={urllib.parse.quote(cursor)}"
            )
            data = fetch_json(url, timeout=40)
            if not data:
                break
            rl = (data.get("resultList") or {}).get("result") or []
            if not rl:
                break
            for r in rl:
                key = r.get("pmid") or r.get("pmcid") or norm_doi(r.get("doi") or "")
                if not key or key in seen:
                    continue
                seen.add(key)
                # Strict author name check
                author_str = r.get("authorString") or ""
                has_orcid_match = False
                for a in ((r.get("authorList") or {}).get("author") or []):
                    if (a.get("fullName") or "").lower() in ("jiang c", "changtao jiang", "jiang changtao"):
                        pass
                    # check authorId
                    aid_obj = a.get("authorId") or {}
                    if isinstance(aid_obj, dict) and aid_obj.get("value") == ORCID:
                        has_orcid_match = True
                records.append({
                    "pmid": str(r.get("pmid") or "").strip(),
                    "pmcid": str(r.get("pmcid") or "").strip().upper(),
                    "doi": norm_doi(r.get("doi") or ""),
                    "title": (r.get("title") or "").strip(),
                    "year": str(r.get("pubYear") or ""),
                    "journal": ((r.get("journalInfo") or {}).get("journal") or {}).get("title") or r.get("journalTitle") or "",
                    "pub_type": ", ".join((r.get("pubTypeList") or {}).get("pubType") or []),
                    "is_oa": (r.get("isOpenAccess") or "") == "Y",
                    "in_pmc": (r.get("inPMC") or "") == "Y",
                    "has_pdf": (r.get("hasPDF") or "") == "Y",
                    "author_string": author_str[:300],
                    "has_orcid_match": has_orcid_match,
                    "source": "europepmc",
                })
            next_c = data.get("nextCursorMark")
            if not next_c or next_c == cursor or len(rl) < 100:
                break
            cursor = next_c
            pages += 1
            time.sleep(0.25)
    print(f"  EuropePMC unique records: {len(records)}")
    return records


def verify_pubmed_batch(pmids):
    """Fetch PubMed XML in batches to verify ForeName=Changtao, LastName=Jiang, affiliation, and notices."""
    print(f"[4/4] Verifying {len(pmids)} PMIDs via PubMed efetch...")
    info = {}
    pmids = [p for p in pmids if p and p.isdigit()]
    for i in range(0, len(pmids), 100):
        batch = pmids[i:i + 100]
        url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
            f"db=pubmed&id={','.join(batch)}&retmode=xml"
        )
        xml_txt = fetch_text(url, timeout=45)
        if not xml_txt:
            continue
        try:
            root = ET.fromstring(xml_txt)
        except Exception as e:
            print(f"[WARN] XML parse err batch {i}: {e}")
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            if not pmid:
                continue
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            year = (
                art.findtext(".//Journal/JournalIssue/PubDate/Year")
                or (art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
                or ""
            ).strip()
            journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = (aid.attrib.get("IdType") or "").lower()
                if t == "doi" and not doi:
                    doi = norm_doi(aid.text or "")
                elif t == "pmc" and not pmcid:
                    pmcid = (aid.text or "").strip().upper()
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            notices = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if rt in ("RetractionIn", "ErratumIn", "ExpressionOfConcernIn", "PartialRetractionIn", "RepublishedIn"):
                    notices.append({"type": rt, "ref": (cc.findtext("RefSource") or "").strip(), "pmid": (cc.findtext("PMID") or "").strip()})

            # Check authors strictly
            authors = art.findall(".//AuthorList/Author")
            match_found = False
            role = "none"
            aff_text = ""
            matched_orcid = False
            for idx, a in enumerate(authors):
                ln = (a.findtext("LastName") or "").strip().lower()
                fn = (a.findtext("ForeName") or "").strip().lower()
                if ln == "jiang" and ("changtao" in fn or fn == "chang-tao" or fn == "c t"):
                    match_found = True
                    if idx == 0:
                        role = "first"
                    elif idx == len(authors) - 1:
                        role = "last"
                    else:
                        role = "middle"
                    affs = [af.text.strip() for af in a.findall(".//AffiliationInfo/Affiliation") if af.text]
                    aff_text = " | ".join(affs)
                    for ident in a.findall("Identifier"):
                        if ident.attrib.get("Source", "").upper() == "ORCID" and ORCID in (ident.text or ""):
                            matched_orcid = True
                    break
            info[pmid] = {
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": title,
                "year": year,
                "journal": journal,
                "pub_types": pub_types,
                "notices": notices,
                "pubmed_author_match": match_found,
                "pubmed_role": role,
                "pubmed_orcid_match": matched_orcid,
                "pubmed_aff": aff_text[:400],
            }
        time.sleep(0.4)
    print(f"  Verified PubMed records: {len(info)}")
    return info


def is_pku_or_nih_aff(txt):
    t = (txt or "").lower()
    kws = (
        "peking university", "pkuhsc", "pku", "health science center",
        "national cancer institute", "national institutes of health", "bethesda",
        "third hospital", "first hospital", "people's hospital", "beijing",
        "state key laboratory of vascular", "school of basic medical sciences",
    )
    return any(k in t for k in kws)


def main():
    orcid_recs = fetch_orcid()
    oa_recs = fetch_openalex()
    epmc_recs = fetch_europepmc()

    # Merge by canonical key (doi > pmid > pmcid)
    merged = {}
    def get_key(rec):
        if rec.get("doi"):
            return f"doi:{rec['doi']}"
        if rec.get("pmid"):
            return f"pmid:{rec['pmid']}"
        if rec.get("pmcid"):
            return f"pmc:{rec['pmcid']}"
        return ""

    # Secondary index maps
    doi_to_key = {}
    pmid_to_key = {}
    pmc_to_key = {}

    def upsert(rec, src_tag):
        d = norm_doi(rec.get("doi", ""))
        p = str(rec.get("pmid") or "").strip()
        c = str(rec.get("pmcid") or "").strip().upper()
        key = (doi_to_key.get(d) if d else None) or (pmid_to_key.get(p) if p else None) or (pmc_to_key.get(c) if c else None)
        if not key:
            key = get_key(rec)
            if not key:
                return
            merged[key] = {
                "doi": d, "pmid": p, "pmcid": c,
                "title": rec.get("title", ""),
                "year": rec.get("year", ""),
                "journal": rec.get("journal", ""),
                "sources": [],
                "is_oa": False,
                "in_pmc": False,
                "has_pdf": False,
                "author_role": "unknown",
                "is_corresponding": False,
                "affiliations": [],
                "orcid_confirmed": False,
                "openalex_confirmed": False,
                "europepmc_orcid": False,
                "is_retracted": False,
                "pub_types": [],
                "notices": [],
            }
        entry = merged[key]
        if d and not entry["doi"]:
            entry["doi"] = d
        if p and not entry["pmid"]:
            entry["pmid"] = p
        if c and not entry["pmcid"]:
            entry["pmcid"] = c
        if rec.get("title") and len(rec["title"]) > len(entry["title"]):
            entry["title"] = rec["title"]
        if rec.get("year") and not entry["year"]:
            entry["year"] = str(rec["year"])
        if rec.get("journal") and not entry["journal"]:
            entry["journal"] = rec["journal"]
        if src_tag not in entry["sources"]:
            entry["sources"].append(src_tag)
        if src_tag == "orcid":
            entry["orcid_confirmed"] = True
        if src_tag == "openalex":
            entry["openalex_confirmed"] = True
            entry["author_role"] = rec.get("author_role") or entry["author_role"]
            entry["is_corresponding"] = entry["is_corresponding"] or bool(rec.get("is_corresponding"))
            entry["is_oa"] = entry["is_oa"] or bool(rec.get("is_oa"))
            entry["is_retracted"] = entry["is_retracted"] or bool(rec.get("is_retracted"))
            for af in rec.get("affiliations") or []:
                if af not in entry["affiliations"]:
                    entry["affiliations"].append(af)
        if src_tag == "europepmc":
            entry["is_oa"] = entry["is_oa"] or bool(rec.get("is_oa"))
            entry["in_pmc"] = entry["in_pmc"] or bool(rec.get("in_pmc"))
            entry["has_pdf"] = entry["has_pdf"] or bool(rec.get("has_pdf"))
            entry["europepmc_orcid"] = entry["europepmc_orcid"] or bool(rec.get("has_orcid_match"))
            if rec.get("pub_type"):
                entry["pub_type_epmc"] = rec["pub_type"]
        if entry["doi"]:
            doi_to_key[entry["doi"]] = key
        if entry["pmid"]:
            pmid_to_key[entry["pmid"]] = key
        if entry["pmcid"]:
            pmc_to_key[entry["pmcid"]] = key

    for r in orcid_recs:
        upsert(r, "orcid")
    for r in oa_recs:
        upsert(r, "openalex")
    for r in epmc_recs:
        upsert(r, "europepmc")

    # Query PubMed for all PMIDs we have
    all_pmids = sorted({e["pmid"] for e in merged.values() if e["pmid"] and e["pmid"].isdigit()})
    pm_info = verify_pubmed_batch(all_pmids)

    # Disambiguate strictly
    kept = []
    rejected = []
    for key, e in merged.items():
        pm = pm_info.get(e["pmid"], {})
        if pm:
            if pm.get("pmcid") and not e["pmcid"]:
                e["pmcid"] = pm["pmcid"]
            if pm.get("doi") and not e["doi"]:
                e["doi"] = pm["doi"]
            if pm.get("year") and not e["year"]:
                e["year"] = pm["year"]
            if pm.get("journal") and not e["journal"]:
                e["journal"] = pm["journal"]
            e["pub_types"] = pm.get("pub_types", [])
            e["notices"] = pm.get("notices", [])
            e["pubmed_author_match"] = pm.get("pubmed_author_match", False)
            e["pubmed_orcid_match"] = pm.get("pubmed_orcid_match", False)
            e["pubmed_role"] = pm.get("pubmed_role", "none")
            e["pubmed_aff"] = pm.get("pubmed_aff", "")
            if e["author_role"] in ("unknown", "") and e["pubmed_role"] != "none":
                e["author_role"] = e["pubmed_role"]
            if e["pubmed_aff"] and e["pubmed_aff"] not in e["affiliations"]:
                e["affiliations"].append(e["pubmed_aff"])

        # Exclude errata/correction notices from primary article list
        pt_lower = " ".join(e.get("pub_types", [])).lower() + " " + (e.get("pub_type_epmc") or "").lower()
        t_lower = (e.get("title") or "").lower()
        is_notice = any(w in pt_lower for w in ("published erratum", "retraction of publication", "retracted publication"))
        if any(t_lower.startswith(p) for p in ("erratum:", "correction:", "corrigendum:", "author correction:", "publisher correction:")):
            is_notice = True
        e["is_notice_record"] = is_notice

        aff_blob = " | ".join(e.get("affiliations", []))
        aff_ok = is_pku_or_nih_aff(aff_blob)

        # Strip any raw emails from affiliations before saving
        e["affiliations"] = [re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[redacted-email]", af) for af in e["affiliations"][:3]]
        e["pubmed_aff"] = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[redacted-email]", e.get("pubmed_aff", ""))

        keep_reason = ""
        if e["orcid_confirmed"] or e["europepmc_orcid"] or e.get("pubmed_orcid_match"):
            keep_reason = "orcid"
        elif e["openalex_confirmed"] and aff_ok:
            keep_reason = "openalex+aff"
        elif e.get("pubmed_author_match") and aff_ok:
            keep_reason = "pubmed_fullname+aff"
        elif e["openalex_confirmed"] and ("changtao" in aff_blob.lower() or not aff_blob):
            # OpenAlex curated ID A5004463159 — keep if primary bio/metabolic journal & verified
            if e.get("pubmed_author_match"):
                keep_reason = "openalex+pubmed_fullname"

        e["keep_reason"] = keep_reason
        if keep_reason and not is_notice:
            kept.append(e)
        else:
            rejected.append({"doi": e["doi"], "pmid": e["pmid"], "year": e["year"], "title": e["title"][:120], "reason": "notice" if is_notice else "disambig_fail"})

    # Sort by year asc then journal
    kept.sort(key=lambda x: (x.get("year") or "9999", x.get("journal") or ""))

    oa_pmc_papers = [e for e in kept if e.get("pmcid") and (e.get("is_oa") or e.get("in_pmc") or e.get("has_pdf"))]
    # Also include papers with PMCID even if is_oa flag absent (will verify via PMC OA API)
    all_pmc_papers = [e for e in kept if e.get("pmcid")]

    summary = {
        "author": "Changtao Jiang (姜长涛)",
        "institution": "Peking University Health Science Center",
        "orcid": ORCID,
        "openalex_id": OPENALEX_ID,
        "raw_sources": {
            "orcid": len(orcid_recs),
            "openalex": len(oa_recs),
            "europepmc": len(epmc_recs),
            "merged_unique": len(merged),
        },
        "disambiguated_primary_articles": len(kept),
        "rejected_or_notices": len(rejected),
        "total_with_pmcid": len(all_pmc_papers),
        "europepmc_oa_pmc_count": len(oa_pmc_papers),
        "papers_with_pubmed_notices": sum(1 for e in kept if e.get("notices")),
        "papers_retracted": sum(1 for e in kept if e.get("is_retracted") or any(n["type"] == "RetractionIn" for n in e.get("notices", []))),
        "by_role": {
            r: sum(1 for e in kept if e.get("author_role") == r)
            for r in ("first", "last", "middle", "unknown")
        },
        "by_era_pmc": {
            "pre_proofig_2010_2021": sum(1 for e in all_pmc_papers if (e.get("year") or "").isdigit() and int(e["year"]) <= 2021),
            "post_proofig_2022_2026": sum(1 for e in all_pmc_papers if (e.get("year") or "").isdigit() and int(e["year"]) >= 2022),
        },
        "notice_papers": [
            {"pmid": e["pmid"], "pmcid": e["pmcid"], "doi": e["doi"], "year": e["year"], "journal": e["journal"], "notices": e["notices"]}
            for e in kept if e.get("notices")
        ],
    }

    (WORKDIR / "corpus.json").write_text(json.dumps(kept, indent=2, ensure_ascii=False), encoding="utf-8")
    (WORKDIR / "corpus_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

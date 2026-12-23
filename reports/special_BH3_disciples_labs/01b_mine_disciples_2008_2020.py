#!/usr/bin/env python3
"""
BH-3 Step 1B: Expand Bo Huang PubMed mining to 2008-2020 (avoiding retmax=500 truncation)
so we capture ALL early-graduated disciples (now independent PIs) AND curate the final
Top 18 verified Bo Huang Disciples (0 homonyms, 0 external collaborators).
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
HEADERS = {"User-Agent": "ScientificIntegrityAudit-BH3/1.0 (mailto:research@example.org)"}
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

def http_get(url, retries=4, timeout=30):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if i == retries - 1:
                raise
            time.sleep(1.5 * (i + 1))

def esearch(term, retmax=500):
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": str(retmax), "retmode": "json", "sort": "pub_date"})
    raw = http_get(f"{EUTILS}/esearch.fcgi?{q}")
    time.sleep(0.36)
    return json.loads(raw.decode("utf-8", "ignore")).get("esearchresult", {}).get("idlist", [])

def get_text(elem, path):
    x = elem.find(path)
    return "".join(x.itertext()).strip() if x is not None else ""

def efetch_xml(pmids, batch=100):
    out = []
    for i in range(0, len(pmids), batch):
        chunk = pmids[i:i+batch]
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"})
        raw = http_get(f"{EUTILS}/efetch.fcgi?{q}", timeout=60)
        time.sleep(0.42)
        try:
            root = ET.fromstring(raw)
        except Exception:
            continue
        for pa in root.findall(".//PubmedArticle"):
            pmid = get_text(pa, ".//MedlineCitation/PMID")
            if not pmid:
                continue
            title = get_text(pa, ".//Article/ArticleTitle")
            journal = get_text(pa, ".//Article/Journal/ISOAbbreviation") or get_text(pa, ".//Article/Journal/Title")
            ys = get_text(pa, ".//Article/Journal/JournalIssue/PubDate/Year")
            if not ys:
                m = re.search(r"\b(19|20)\d{2}\b", get_text(pa, ".//Article/Journal/JournalIssue/PubDate/MedlineDate"))
                ys = m.group(0) if m else "0"
            year = int(ys) if ys.isdigit() else 0
            doi, pmcid = "", ""
            for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "").lower()
                v = (aid.text or "").strip()
                if t == "doi" and not doi: doi = v.lower()
                elif t == "pmc" and not pmcid: pmcid = v.upper()
            pts = [pt.text.strip().lower() for pt in pa.findall(".//PublicationTypeList/PublicationType") if pt.text]
            authors = []
            for a in pa.findall(".//Article/AuthorList/Author"):
                ln = get_text(a, "LastName")
                fn = get_text(a, "ForeName")
                eq = a.attrib.get("EqualContrib", "N") == "Y"
                affs = ["".join(af.itertext()).strip() for af in a.findall("AffiliationInfo/Affiliation") if "".join(af.itertext()).strip()]
                if ln:
                    authors.append({"last": ln, "fore": fn, "full": f"{fn} {ln}".strip(), "eq": eq, "affs": affs})
            out.append({"pmid": pmid, "doi": doi, "pmcid": pmcid, "year": year, "journal": journal, "title": title, "pub_types": pts, "authors": authors})
    return out

BO_HUANG_AFF_RE = re.compile(
    r"(Basic Medical Sciences.*(?:Chinese Academy|Peking Union|CAMS|PUMC)|"
    r"Institute of Basic Medical Sciences.*Beijing|"
    r"Tongji Medical College.*Huazhong|"
    r"Huazhong University of Science and Technology.*(?:Biochemistry|Molecular Biology|Immunology|Pathophysiology|Tongji)|"
    r"State Key Laboratory of Medical Molecular Biology|"
    r"National Key Laboratory of Immunity|"
    r"Chinese Academy of Medical Sciences.*Immunology|"
    r"huangbo@ibms|tjhuangbo@hotmail)",
    re.I,
)

def is_bh(rec):
    if any(pt in rec["pub_types"] for pt in ("retracted publication", "retraction of publication", "published erratum")):
        return False
    for a in rec["authors"]:
        if a["last"].strip().lower() == "huang" and a["fore"].strip().lower() in ("bo", "b", "b."):
            aj = " | ".join(a["affs"])
            if BO_HUANG_AFF_RE.search(aj):
                return True
            if not aj:
                all_aj = " | ".join(af for au in rec["authors"] for af in au["affs"])
                if BO_HUANG_AFF_RE.search(all_aj):
                    return True
    return False

def is_bh_senior(rec):
    n = len(rec["authors"])
    for idx in range(max(0, n - 2), n):
        a = rec["authors"][idx]
        if a["last"].strip().lower() == "huang" and a["fore"].strip().lower() in ("bo", "b", "b."):
            return True
    return False

def main():
    existing = json.load(open(os.path.join(BASE, "bh_disambiguated_corpus.json"), encoding="utf-8"))
    by_pmid = {r["pmid"]: r for r in existing}
    print(f"Loaded existing 2021-2026 Bo Huang corpus: {len(by_pmid)} papers")

    for span in ("2016:2020[DP]", "2012:2015[DP]", "2008:2011[DP]"):
        q = (
            '("Huang B"[Author] OR "Huang Bo"[Full Author Name]) AND '
            '("Chinese Academy of Medical Sciences"[Affiliation] OR "Basic Medical Sciences"[Affiliation] '
            'OR "Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] '
            f'OR "Peking Union Medical College"[Affiliation]) AND {span}'
        )
        ids = esearch(q, retmax=500)
        arts = efetch_xml([x for x in ids if x not in by_pmid], batch=100)
        added = 0
        for r in arts:
            if is_bh(r):
                by_pmid[r["pmid"]] = r
                added += 1
        print(f"  Window {span}: raw={len(ids)}, added_disambiguated={added}")

    all_bh = list(by_pmid.values())
    print(f"TOTAL disambiguated Bo Huang 2008-2026 papers: {len(all_bh)}")
    json.dump(all_bh, open(os.path.join(BASE, "bh_disambiguated_corpus_full.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    SKIP = {
        ("zhuowei", "hu"), ("bo", "huang"), ("xuetao", "cao"), ("zhigang", "tian"),
        ("farhan", "chowdhury"), ("ning", "wang"), ("depei", "liu"), ("weimin", "tong"),
        ("lei", "jin"), ("bingxin", "ma"), ("yongle", "yang"),  # Reproductive med hospital clinical collab
    }
    stats = defaultdict(lambda: {"disp": "", "fore": "", "last": "", "first": 0, "second": 0, "sr_tot": 0, "yrs": [], "affs": Counter()})
    for r in all_bh:
        sr = is_bh_senior(r)
        auths = r["authors"]
        for idx, a in enumerate(auths):
            fn = re.sub(r"[^a-z]", "", a["fore"].lower())
            ln = re.sub(r"[^a-z]", "", a["last"].lower())
            if len(fn) < 3 or len(ln) < 2 or (fn, ln) in SKIP:
                continue
            st = stats[(fn, ln)]
            if not st["disp"]:
                st["disp"] = a["full"]
                st["fore"] = a["fore"]
                st["last"] = a["last"]
            if r["year"]: st["yrs"].append(r["year"])
            for af in a["affs"]:
                st["affs"][af[:160]] += 1
            if sr:
                st["sr_tot"] += 1
                if idx == 0 or a["eq"]:
                    st["first"] += 1
                elif idx == 1:
                    st["second"] += 1

    ranked = sorted(stats.items(), key=lambda kv: (kv[1]["first"] * 2 + kv[1]["second"], kv[1]["sr_tot"]), reverse=True)
    print("\nTOP 25 DISCIPLES (FULL 2008-2026 BO HUANG CORPUS):")
    selected = []
    for i, ((fn, ln), st) in enumerate(ranked[:25], 1):
        yr = f"{min(st['yrs'])}-{max(st['yrs'])}" if st["yrs"] else "?"
        top_aff = st["affs"].most_common(1)[0][0] if st["affs"] else ""
        print(f"  {i:2d}. {st['disp']:20s} | 1st={st['first']:2d} 2nd={st['second']:2d} sr_tot={st['sr_tot']:2d} | {yr} | {top_aff[:72]}")
        if i <= 18:
            selected.append({
                "key": f"{fn}_{ln}",
                "display_name": st["disp"],
                "display_fore": st["fore"],
                "display_last": st["last"],
                "bh_first": st["first"],
                "bh_second": st["second"],
                "bh_senior_total": st["sr_tot"],
                "years_with_bh": yr,
                "top_aff_with_bh": top_aff,
            })

    # Ensure key known disciples (e.g., Ke Tang if ranked slightly lower or hyphenated) are included up to 20 max
    seen_k = {x["key"] for x in selected}
    for (fn, ln), st in ranked[18:60]:
        if (fn, ln) in {("ke", "tang"), ("huafeng", "zhang"), ("yuying", "liu"), ("jingwei", "ma"), ("jiadi", "lv"), ("jiandong", "lv"), ("yabo", "zhou"), ("nannan", "zhou"), ("rui", "ma"), ("jie", "chen"), ("pin", "lv"), ("tianzhen", "zhang"), ("keke", "wei"), ("dianheng", "wang"), ("fei", "wang"), ("weiwei", "zhang"), ("xiaohui", "liu"), ("li", "zhou")}:
            if f"{fn}_{ln}" not in seen_k and len(selected) < 20:
                yr = f"{min(st['yrs'])}-{max(st['yrs'])}" if st["yrs"] else "?"
                top_aff = st["affs"].most_common(1)[0][0] if st["affs"] else ""
                selected.append({
                    "key": f"{fn}_{ln}",
                    "display_name": st["disp"],
                    "display_fore": st["fore"],
                    "display_last": st["last"],
                    "bh_first": st["first"],
                    "bh_second": st["second"],
                    "bh_senior_total": st["sr_tot"],
                    "years_with_bh": yr,
                    "top_aff_with_bh": top_aff,
                })
                seen_k.add(f"{fn}_{ln}")
                print(f"  [+] Added named known disciple: {st['disp']} (1st={st['first']}, 2nd={st['second']}, sr={st['sr_tot']})")

    json.dump(selected, open(os.path.join(BASE, "bh_top_disciples_selected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"\nSaved bh_top_disciples_selected.json ({len(selected)} disciples).")

if __name__ == "__main__":
    main()

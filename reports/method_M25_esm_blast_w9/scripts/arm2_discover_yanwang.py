#!/usr/bin/env python3
"""
M25 Arm 2: Ring-1 Escalation of M20 Repeat Senior PI Yan Wang
(State Key Laboratory of Molecular Oncology, National Cancer Center / CHCAMS, CAMS & PUMC).
Strictly excludes seeds PMC13247160 (Cell Death Differ 2025 L1) and PMC13713549 (Oncogene 2026 L2),
plus ALL IDs in global_exclusion_m25.json.
Strictly disambiguates to Yan Wang at CAMS/PUMC Cancer Hospital / State Key Lab of Molecular Oncology
(wangyan@cicams.ac.cn or verified CHCAMS/Molecular Oncology affiliation) — purges ALL homonyms!
"""
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path.home() / "audit_M25_esm_blast_w9"
ARM2_DIR = BASE / "arm2_yanwang"
XML_DIR = ARM2_DIR / "xml"
XML_DIR.mkdir(parents=True, exist_ok=True)
EXCL_PATH = BASE / "global_exclusion_m25.json"
MANIFEST_OUT = ARM2_DIR / "manifest_yanwang.json"

HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}

# Strict disambiguation patterns for Yan Wang (CHCAMS / State Key Lab of Molecular Oncology)
AFF_STRICT = re.compile(
    r"(State Key Laboratory of Molecular Oncology|Key Laboratory of Molecular Oncology|"
    r"National Cancer Center.{0,60}Chinese Academy of Medical Sciences|"
    r"Cancer Hospital.{0,40}Chinese Academy of Medical Sciences|"
    r"Cancer Institute.{0,40}Chinese Academy of Medical Sciences|"
    r"CHCAMS|CICAMS|wangyan@cicams\.ac\.cn)",
    re.I,
)


def fetch_url(url, retries=5, timeout=50):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as e:
            wait = min(2 ** attempt * 1.5, 20)
            print(f"  [retry {attempt+1}/{retries}] {e} (sleep {wait:.1f}s)", flush=True)
            time.sleep(wait)
    return None


def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;)]}")


def load_exclusion():
    data = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
    return (
        {norm_doi(x) for x in data.get("dois", []) if x},
        {str(x).strip() for x in data.get("pmids", []) if x},
        {str(x).strip().upper() for x in data.get("pmcids", []) if x},
    )


def esearch_pmc(query, retmax=500):
    params = urllib.parse.urlencode({
        "db": "pmc",
        "term": query,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    })
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?{params}"
    raw = fetch_url(url)
    if not raw:
        return []
    j = json.loads(raw.decode("utf-8", errors="ignore"))
    return [f"PMC{x}" if not str(x).startswith("PMC") else str(x) for x in j["esearchresult"].get("idlist", [])]


def is_verified_yan_wang(art_elem):
    """Return (verified_bool, role, email_hit, aff_snippet, all_meta)."""
    full_xml_text = ET.tostring(art_elem, encoding="unicode")
    email_hit = "wangyan@cicams.ac.cn" in full_xml_text.lower()

    am = art_elem.find(".//front/article-meta")
    if am is None:
        return False, "", email_hit, "", {}

    aff_map = {}
    all_affs = []
    for aff in am.findall(".//aff"):
        aid = aff.attrib.get("id", "")
        txt = " ".join("".join(aff.itertext()).split())
        if txt:
            aff_map[aid] = txt
            all_affs.append(txt)

    # Check author list for Yan Wang specifically
    contribs = am.findall(".//contrib-group/contrib[@contrib-type='author']")
    yw_found = False
    yw_role = "coauthor"
    yw_affs = []
    yw_is_corr = False
    yw_is_last = False

    for idx, c in enumerate(contribs):
        sn = (c.findtext(".//name/surname") or "").strip().lower()
        gn = (c.findtext(".//name/given-names") or "").strip().lower()
        if sn == "wang" and re.fullmatch(r"yan|y\.?", gn):
            yw_found = True
            if idx == len(contribs) - 1:
                yw_is_last = True
            if c.attrib.get("corresp") == "yes" or c.find("xref[@ref-type='corresp']") is not None:
                yw_is_corr = True
            for xr in c.findall("xref[@ref-type='aff']"):
                rid = xr.attrib.get("rid", "")
                if rid in aff_map:
                    yw_affs.append(aff_map[rid])
            # Also check inline aff or email inside contrib
            for em in c.findall(".//email"):
                if em.text and "wangyan@cicams.ac.cn" in em.text.lower():
                    email_hit = True

    if not yw_found:
        return False, "", email_hit, "", {}

    if yw_is_corr and yw_is_last:
        yw_role = "corresponding/last author"
    elif yw_is_corr:
        yw_role = "corresponding author"
    elif yw_is_last:
        yw_role = "last author"
    else:
        yw_role = "coauthor"

    # Must match email OR strict affiliation on Yan Wang's own affiliation (or paper's Molecular Oncology / CHCAMS aff if email matches)
    aff_match_yw = [a for a in yw_affs if AFF_STRICT.search(a)]
    aff_match_any = [a for a in all_affs if AFF_STRICT.search(a)]

    # Guard against homonym in multi-center papers: require either email_hit OR yw's own aff matches AFF_STRICT
    verified = email_hit or bool(aff_match_yw)
    # Also guard: for strict PI escalation, prioritize corresponding/last author OR email_hit
    if not verified:
        return False, yw_role, email_hit, (yw_affs[0] if yw_affs else ""), {}

    # Parse metadata
    meta = {
        "pmcid": "", "pmid": "", "doi": "", "title": "", "journal": "",
        "year": "", "pub_date": "", "author_role": yw_role,
        "corresponding_author": "Yan Wang" if yw_is_corr else "",
        "last_author": "Yan Wang" if yw_is_last else "",
        "email_hit": email_hit,
        "institution": (aff_match_yw[0] if aff_match_yw else (aff_match_any[0] if aff_match_any else "")),
        "journal_key": "Arm2_YanWang",
        "supp_files": [],
    }
    jm = art_elem.find(".//front/journal-meta")
    if jm is not None:
        jt = jm.find(".//journal-title")
        if jt is not None and jt.text:
            meta["journal"] = " ".join(jt.text.split())
    for aid in am.findall("article-id"):
        t = aid.attrib.get("pub-id-type", "")
        val = (aid.text or "").strip()
        if t in ("pmcid", "pmc") and val:
            meta["pmcid"] = (val if val.upper().startswith("PMC") else f"PMC{val}").upper()
        elif t == "pmid" and val:
            meta["pmid"] = val
        elif t == "doi" and val:
            meta["doi"] = norm_doi(val)
    tt = am.find(".//title-group/article-title")
    if tt is not None:
        meta["title"] = " ".join("".join(tt.itertext()).split())
    for pd in am.findall("pub-date"):
        y = pd.findtext("year", "").strip()
        m = pd.findtext("month", "").strip()
        d = pd.findtext("day", "").strip()
        if y and not meta["year"]:
            meta["year"] = y
            meta["pub_date"] = f"{y}-{m.zfill(2) if m.isdigit() else '01'}-{d.zfill(2) if d.isdigit() else '01'}"
    for sm in art_elem.findall(".//supplementary-material"):
        for k, v in sm.attrib.items():
            if k.endswith("href") and v:
                meta["supp_files"].append(v)
        for m in sm.findall(".//media"):
            for k, v in m.attrib.items():
                if k.endswith("href") and v:
                    meta["supp_files"].append(v)
    meta["supp_files"] = list(dict.fromkeys(meta["supp_files"]))
    # Clean institution
    meta["institution"] = re.sub(r"^\s*\d+\s+(?:[0-9a-f]+\s+)*", "", meta["institution"]).strip()
    return True, yw_role, email_hit, meta["institution"], meta


def main():
    excl_dois, excl_pmids, excl_pmcids = load_exclusion()
    queries = [
        '"wangyan@cicams.ac.cn"[All Fields] AND ("2018"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        '"Wang Yan"[Author] AND ("State Key Laboratory of Molecular Oncology"[Affiliation] OR "National Cancer Center"[Affiliation]) AND "Chinese Academy of Medical Sciences"[Affiliation] AND ("2018"[PDAT] : "2026"[PDAT]) AND open access[filter]',
    ]
    raw_ids = []
    for q in queries:
        ids = esearch_pmc(q, retmax=500)
        print(f"Query returned {len(ids)} PMC IDs: {q[:80]}...", flush=True)
        raw_ids.extend(ids)
        time.sleep(0.4)
    raw_ids = list(dict.fromkeys(raw_ids))
    # Explicit seed removal
    seeds = {"PMC13247160", "PMC13713549"}
    candidates = [c for c in raw_ids if c.upper() not in seeds and c.upper() not in excl_pmcids]
    print(f"Unique raw: {len(raw_ids)}, after seed+excl PMCID filter: {len(candidates)}", flush=True)

    manifest = []
    purged_homonyms = 0
    excluded_overlap = 0
    seen_doi, seen_pmid = set(), set()

    for i in range(0, len(candidates), 20):
        batch = candidates[i : i + 20]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={','.join(batch)}&retmode=xml"
        raw = fetch_url(url, retries=4, timeout=60)
        time.sleep(0.55)
        if not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except Exception as e:
            print(f"  XML parse err batch {i}: {e}", flush=True)
            continue
        articles = root.findall(".//article")
        if not articles and root.tag == "article":
            articles = [root]
        for art in articles:
            ok, role, email_hit, aff, meta = is_verified_yan_wang(art)
            if not ok:
                purged_homonyms += 1
                continue
            pmcid = meta["pmcid"]
            doi = meta["doi"]
            pmid = meta["pmid"]
            if pmcid in excl_pmcids or pmcid in seeds:
                excluded_overlap += 1
                continue
            if doi and (doi in excl_dois or doi in seen_doi):
                excluded_overlap += 1
                continue
            if pmid and (pmid in excl_pmids or pmid in seen_pmid):
                excluded_overlap += 1
                continue
            if meta["year"] and not (2018 <= int(meta["year"]) <= 2026):
                continue
            xml_path = XML_DIR / f"{pmcid}.xml"
            xml_bytes = ET.tostring(art, encoding="utf-8", xml_declaration=True)
            xml_path.write_bytes(xml_bytes)
            meta["xml_path"] = str(xml_path)
            meta["xml_bytes"] = len(xml_bytes)
            manifest.append(meta)
            if doi:
                seen_doi.add(doi)
            if pmid:
                seen_pmid.add(pmid)

    MANIFEST_OUT.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    n_corr = sum(1 for m in manifest if "corresponding" in m["author_role"] or "last" in m["author_role"])
    n_email = sum(1 for m in manifest if m["email_hit"])
    print(
        f"DONE! Yan Wang CHCAMS verified OA papers (2018-2026): {len(manifest)} "
        f"(corr/last={n_corr}, email_verified={n_email}, homonyms_purged={purged_homonyms}, excl_overlap={excluded_overlap})",
        flush=True,
    )


if __name__ == "__main__":
    main()

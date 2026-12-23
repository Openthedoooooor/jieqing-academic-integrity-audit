#!/usr/bin/env python3
"""
Method Wave M6 Harvester:
Unbiased PMC OA JATS XML cohort (2022-2026) of:
  - Mendelian Randomization (MR)
  - Meta-Analyses (Meta)
  - Clinical Epidemiology (NHANES / SEER / UK Biobank)
Arm A (China): target N = 1,200 (400 per subtype)
Arm B (US/EU External Control): target N = 300 (100 per subtype)
Strict deduplication against master_dedup.csv and strict affiliation verification.
"""
import csv
import json
import os
import random
import re
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

BASE_DIR = Path.home() / "audit_M6_meta_mr_epi"
DEDUP_CSV = BASE_DIR / "master_dedup.csv"
XML_ARMA = BASE_DIR / "xml" / "armA"
XML_ARMB = BASE_DIR / "xml" / "armB"
MANIFEST_CSV = BASE_DIR / "manifest_m6.csv"
STATS_JSON = BASE_DIR / "harvest_stats.json"

EUTILS_SEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
EUTILS_FETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
TOOL_PARAMS = {"tool": "m6_integrity_audit", "email": "audit_m6@research.local"}

CHINA_RE = re.compile(
    r"\b(China|P\.?\s*R\.?\s*China|People'?s Republic of China|Beijing|Shanghai|"
    r"Guangzhou|Shenzhen|Wuhan|Chengdu|Hangzhou|Nanjing|Xi'?an|Tianjin|Chongqing|"
    r"Harbin|Changsha|Shenyang|Jinan|Qingdao|Zhengzhou|Suzhou|Xiamen|Fuzhou|"
    r"Kunming|Hefei|Nanchang|Dalian|Wuxi|Nanning|Taiyuan|Changchun|Lanzhou|"
    r"Shijiazhuang|Guiyang|Urumqi|Hohhot|Haikou|Ningbo|Wenzhou|Shandong|Jiangsu|"
    r"Zhejiang|Guangdong|Sichuan|Hubei|Hunan|Henan|Hebei|Fujian|Anhui|Liaoning|"
    r"Shaanxi|Jiangxi|Yunnan|Guangxi|Shanxi|Jilin|Heilongjiang|Guizhou|Gansu|"
    r"Hainan|Qinghai|Xinjiang|Inner Mongolia)\b",
    re.I,
)
HK_TW_RE = re.compile(r"\b(Hong Kong|Macau|Macao|Taiwan)\b", re.I)

USEU_RE = re.compile(
    r"\b(United States|USA|U\.S\.A\.|U\.S\.|United Kingdom|UK|England|Scotland|Wales|"
    r"Germany|Deutschland|France|Netherlands|The Netherlands|Sweden|Switzerland|"
    r"Denmark|Norway|Finland|Italy|Spain|Belgium|Austria|Ireland|Portugal|Poland)\b",
    re.I,
)

EXCL_CLAUSE = (
    'NOT ("Retracted Publication"[Publication Type] OR "Erratum"[Title] '
    'OR "Corrigendum"[Title] OR "Correction"[Title] OR "Retraction"[Title] '
    'OR "Retracted"[Title] OR "Expression of Concern"[Title])'
)

STRATA = [
    ("ArmA", "MR", 400, 1800,
     f'"open access"[filter] AND ("2022/01/01"[PDAT] : "2026/12/31"[PDAT]) AND "mendelian randomization"[Title] AND "China"[Affiliation] {EXCL_CLAUSE}'),
    ("ArmA", "Meta", 400, 1800,
     f'"open access"[filter] AND ("2022/01/01"[PDAT] : "2026/12/31"[PDAT]) AND "meta-analysis"[Title] AND "China"[Affiliation] {EXCL_CLAUSE}'),
    ("ArmA", "NHANES_SEER_UKB", 400, 1800,
     f'"open access"[filter] AND ("2022/01/01"[PDAT] : "2026/12/31"[PDAT]) AND (NHANES[Title] OR SEER[Title] OR "UK Biobank"[Title]) AND "China"[Affiliation] {EXCL_CLAUSE}'),
    ("ArmB", "MR", 100, 800,
     f'"open access"[filter] AND ("2022/01/01"[PDAT] : "2026/12/31"[PDAT]) AND "mendelian randomization"[Title] AND ("United States"[Affiliation] OR "United Kingdom"[Affiliation] OR "Germany"[Affiliation] OR "France"[Affiliation] OR "Netherlands"[Affiliation] OR "Sweden"[Affiliation] OR "Switzerland"[Affiliation] OR "Denmark"[Affiliation] OR "Italy"[Affiliation] OR "Spain"[Affiliation]) NOT "China"[Affiliation] {EXCL_CLAUSE}'),
    ("ArmB", "Meta", 100, 800,
     f'"open access"[filter] AND ("2022/01/01"[PDAT] : "2026/12/31"[PDAT]) AND "meta-analysis"[Title] AND ("United States"[Affiliation] OR "United Kingdom"[Affiliation] OR "Germany"[Affiliation] OR "France"[Affiliation] OR "Netherlands"[Affiliation] OR "Sweden"[Affiliation] OR "Switzerland"[Affiliation] OR "Denmark"[Affiliation] OR "Italy"[Affiliation] OR "Spain"[Affiliation]) NOT "China"[Affiliation] {EXCL_CLAUSE}'),
    ("ArmB", "NHANES_SEER_UKB", 100, 800,
     f'"open access"[filter] AND ("2022/01/01"[PDAT] : "2026/12/31"[PDAT]) AND (NHANES[Title] OR SEER[Title] OR "UK Biobank"[Title]) AND ("United States"[Affiliation] OR "United Kingdom"[Affiliation] OR "Germany"[Affiliation] OR "France"[Affiliation] OR "Netherlands"[Affiliation] OR "Sweden"[Affiliation] OR "Switzerland"[Affiliation] OR "Denmark"[Affiliation] OR "Italy"[Affiliation] OR "Spain"[Affiliation]) NOT "China"[Affiliation] {EXCL_CLAUSE}'),
]


def load_dedup():
    dois, pmcids, pmids = set(), set(), set()
    if DEDUP_CSV.exists():
        with DEDUP_CSV.open("r", encoding="utf-8-sig", errors="replace") as f:
            r = csv.DictReader(f)
            for row in r:
                d = (row.get("doi") or "").strip().lower()
                p = (row.get("pmcid") or "").strip().upper()
                m = (row.get("pmid") or "").strip()
                if d:
                    dois.add(d)
                if p:
                    pmcids.add(p if p.startswith("PMC") else f"PMC{p}")
                if m:
                    pmids.add(m)
    return dois, pmcids, pmids


def text_of(el):
    if el is None:
        return ""
    return " ".join("".join(el.itertext()).split())


def http_get(session, url, params, retries=4, timeout=45):
    for attempt in range(retries):
        try:
            resp = session.get(url, params=params, timeout=timeout)
            if resp.status_code == 200:
                return resp.text
            if resp.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            time.sleep(1.0)
        except Exception as e:
            if attempt == retries - 1:
                print(f"HTTP error: {e}", file=sys.stderr, flush=True)
            time.sleep(2.0 * (attempt + 1))
    return None


def esearch_ids(session, term, retmax=1800):
    ids = []
    for retstart in range(0, retmax, 500):
        chunk = min(500, retmax - retstart)
        params = {
            **TOOL_PARAMS,
            "db": "pmc",
            "retmode": "json",
            "retmax": chunk,
            "retstart": retstart,
            "term": term,
        }
        txt = http_get(session, EUTILS_SEARCH, params, timeout=30)
        if not txt:
            break
        try:
            data = json.loads(txt)
            batch = data.get("esearchresult", {}).get("idlist", [])
            ids.extend(batch)
            total = int(data.get("esearchresult", {}).get("count", 0))
            if retstart + chunk >= total or not batch:
                break
        except Exception:
            break
        time.sleep(0.4)
    # Deduplicate preserving order
    seen = set()
    out = []
    for i in ids:
        if i not in seen:
            seen.add(i)
            out.append(i)
    return out


def extract_meta(art):
    meta = {
        "pmcid": "",
        "pmid": "",
        "doi": "",
        "year": "",
        "journal": "",
        "title": "",
        "primary_institution": "",
        "corresp_author": "",
        "all_affs": [],
        "primary_affs": [],
        "n_tables": 0,
        "article_type": art.attrib.get("article-type", ""),
    }
    am = art.find(".//article-meta")
    if am is not None:
        for aid in am.findall("./article-id"):
            t = aid.attrib.get("pub-id-type", "")
            val = text_of(aid)
            if t == "pmcid" or t == "pmc":
                meta["pmcid"] = val if val.startswith("PMC") else f"PMC{val}"
            elif t == "pmid":
                meta["pmid"] = val
            elif t == "doi":
                meta["doi"] = val.lower()

        title_el = am.find(".//article-title")
        meta["title"] = text_of(title_el)[:300]

        # Year
        for ptype in ("epub", "ppub", "collection", "pmc-release", ""):
            pdate = am.find(f'./pub-date[@pub-type="{ptype}"]') if ptype else am.find("./pub-date")
            if pdate is not None:
                y = pdate.find("year")
                if y is not None and text_of(y).isdigit():
                    meta["year"] = text_of(y)
                    break

        # Affiliations map
        aff_map = {}
        all_affs = []
        for aff in am.findall(".//aff"):
            aid = aff.attrib.get("id", "")
            atxt = text_of(aff)
            if atxt:
                all_affs.append(atxt)
                if aid:
                    aff_map[aid] = atxt
        meta["all_affs"] = all_affs

        # Contributors: prioritize corresponding authors, then last, then first
        contribs = am.findall('./contrib-group/contrib[@contrib-type="author"]')
        corresp_names = []
        corresp_affs = []
        for c in contribs:
            surname = text_of(c.find(".//surname"))
            given = text_of(c.find(".//given-names"))
            cname = f"{given} {surname}".strip()
            is_corresp = c.attrib.get("corresp") == "yes"
            if not is_corresp:
                for xr in c.findall('./xref[@ref-type="corresp"]'):
                    is_corresp = True
                    break
            if is_corresp:
                if cname:
                    corresp_names.append(cname)
                for xr in c.findall('./xref[@ref-type="aff"]'):
                    rid = xr.attrib.get("rid", "")
                    if rid in aff_map:
                        corresp_affs.append(aff_map[rid])
                for aff in c.findall("./aff"):
                    corresp_affs.append(text_of(aff))

        if not corresp_affs and contribs:
            for c in (contribs[-1], contribs[0]):
                for xr in c.findall('./xref[@ref-type="aff"]'):
                    rid = xr.attrib.get("rid", "")
                    if rid in aff_map:
                        corresp_affs.append(aff_map[rid])
                for aff in c.findall("./aff"):
                    corresp_affs.append(text_of(aff))
                if corresp_affs:
                    break

        if not corresp_affs and all_affs:
            corresp_affs = all_affs[:2]

        meta["primary_affs"] = corresp_affs
        meta["corresp_author"] = "; ".join(corresp_names[:3])
        if corresp_affs:
            meta["primary_institution"] = corresp_affs[0][:250]
        elif all_affs:
            meta["primary_institution"] = all_affs[0][:250]

    jm = art.find(".//journal-meta/journal-title-group/journal-title")
    if jm is None:
        jm = art.find(".//journal-meta/journal-id[@journal-id-type='nlm-ta']")
    meta["journal"] = text_of(jm)[:120]

    # Count real data tables inside body or floats-group
    tables = art.findall(".//table-wrap")
    meta["n_tables"] = len([tw for tw in tables if tw.find(".//table") is not None])
    return meta


def classify_institution_country(primary_affs, all_affs, target_arm):
    prim_txt = " | ".join(primary_affs)
    all_txt = " | ".join(all_affs)
    if target_arm == "ArmA":
        if CHINA_RE.search(prim_txt) and not HK_TW_RE.search(prim_txt):
            return True, "China"
        if CHINA_RE.search(prim_txt):
            return True, "China_HK_TW"
        return False, "NonChina_Primary"
    else:
        # Strict US/EU control: NO China/HK/TW anywhere in affiliations, primary MUST match US/EU
        if CHINA_RE.search(all_txt):
            return False, "HasChinaAff"
        if USEU_RE.search(prim_txt):
            return True, "US_EU"
        return False, "NotUSEU_Primary"


def main():
    XML_ARMA.mkdir(parents=True, exist_ok=True)
    XML_ARMB.mkdir(parents=True, exist_ok=True)
    dedup_dois, dedup_pmcids, dedup_pmids = load_dedup()
    print(f"Loaded dedup: {len(dedup_dois)} DOIs, {len(dedup_pmcids)} PMCIDs, {len(dedup_pmids)} PMIDs", flush=True)

    # Load existing manifest if resuming
    seen_pmcids = set()
    rows = []
    counts = {}
    if MANIFEST_CSV.exists():
        with MANIFEST_CSV.open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                rows.append(row)
                seen_pmcids.add(row["pmcid"])
                key = (row["arm"], row["subtype"])
                counts[key] = counts.get(key, 0) + 1
        print(f"Resuming with {len(rows)} existing manifest rows: {counts}", flush=True)

    rng = random.Random(20261220)
    session = requests.Session()
    session.headers.update({"User-Agent": "M6ScientificIntegrityAudit/1.0"})

    funnel = {}
    fieldnames = [
        "arm", "subtype", "pmcid", "pmid", "doi", "year", "journal",
        "title", "corresp_author", "primary_institution", "country",
        "n_tables", "xml_path",
    ]

    with MANIFEST_CSV.open("a" if rows else "w", encoding="utf-8", newline="") as mf:
        writer = csv.DictWriter(mf, fieldnames=fieldnames)
        if not rows:
            writer.writeheader()

        for arm, subtype, target_n, search_max, query in STRATA:
            key = (arm, subtype)
            have = counts.get(key, 0)
            fkey = f"{arm}_{subtype}"
            funnel[fkey] = {
                "target": target_n,
                "searched": 0,
                "fetched": 0,
                "excl_dedup": 0,
                "excl_duplicate_cohort": 0,
                "excl_retracted_or_nonresearch": 0,
                "excl_year": 0,
                "excl_no_table": 0,
                "excl_aff": 0,
                "included": have,
            }
            if have >= target_n:
                print(f"[{fkey}] Already met target {have}/{target_n}", flush=True)
                continue

            print(f"[{fkey}] Searching PMC OA (retmax={search_max})...", flush=True)
            id_list = esearch_ids(session, query, retmax=search_max)
            funnel[fkey]["searched"] = len(id_list)
            rng.shuffle(id_list)
            print(f"[{fkey}] Found {len(id_list)} candidate IDs; need {target_n - have} more.", flush=True)

            out_dir = XML_ARMA if arm == "ArmA" else XML_ARMB
            batch_size = 25
            for i in range(0, len(id_list), batch_size):
                if funnel[fkey]["included"] >= target_n:
                    break
                batch = [x for x in id_list[i:i + batch_size] if f"PMC{x}" not in seen_pmcids and f"PMC{x}" not in dedup_pmcids]
                if not batch:
                    continue
                params = {
                    **TOOL_PARAMS,
                    "db": "pmc",
                    "retmode": "xml",
                    "id": ",".join(batch),
                }
                xml_txt = http_get(session, EUTILS_FETCH, params, timeout=60)
                if not xml_txt:
                    continue
                try:
                    root = ET.fromstring(xml_txt)
                except ET.ParseError:
                    continue

                for art in root.findall(".//article"):
                    if funnel[fkey]["included"] >= target_n:
                        break
                    funnel[fkey]["fetched"] += 1
                    meta = extract_meta(art)
                    pmcid = meta["pmcid"]
                    if not pmcid:
                        continue
                    if pmcid in dedup_pmcids or (meta["pmid"] and meta["pmid"] in dedup_pmids) or (meta["doi"] and meta["doi"] in dedup_dois):
                        funnel[fkey]["excl_dedup"] += 1
                        continue
                    if pmcid in seen_pmcids:
                        funnel[fkey]["excl_duplicate_cohort"] += 1
                        continue
                    if meta["article_type"] in ("retraction", "correction", "erratum", "editorial", "letter", "commentary"):
                        funnel[fkey]["excl_retracted_or_nonresearch"] += 1
                        continue
                    if meta["year"] and not (2022 <= int(meta["year"]) <= 2026):
                        funnel[fkey]["excl_year"] += 1
                        continue
                    if meta["n_tables"] < 1:
                        funnel[fkey]["excl_no_table"] += 1
                        continue
                    ok_aff, country = classify_institution_country(meta["primary_affs"], meta["all_affs"], arm)
                    if not ok_aff:
                        funnel[fkey]["excl_aff"] += 1
                        continue

                    xml_path = out_dir / f"{pmcid}.xml"
                    art_bytes = ET.tostring(art, encoding="utf-8", xml_declaration=True)
                    xml_path.write_bytes(art_bytes)

                    seen_pmcids.add(pmcid)
                    funnel[fkey]["included"] += 1
                    row = {
                        "arm": arm,
                        "subtype": subtype,
                        "pmcid": pmcid,
                        "pmid": meta["pmid"],
                        "doi": meta["doi"],
                        "year": meta["year"],
                        "journal": meta["journal"],
                        "title": meta["title"],
                        "corresp_author": meta["corresp_author"],
                        "primary_institution": meta["primary_institution"],
                        "country": country,
                        "n_tables": meta["n_tables"],
                        "xml_path": str(xml_path),
                    }
                    writer.writerow(row)
                mf.flush()
                if (i // batch_size) % 5 == 0:
                    print(f"[{fkey}] progress: included={funnel[fkey]['included']}/{target_n}, fetched={funnel[fkey]['fetched']}", flush=True)
                time.sleep(0.45)

            print(f"[{fkey}] DONE: {funnel[fkey]}", flush=True)

    with STATS_JSON.open("w", encoding="utf-8") as sf:
        json.dump(funnel, sf, indent=2)
    print(f"All strata complete. Saved {MANIFEST_CSV} and {STATS_JSON}", flush=True)


if __name__ == "__main__":
    main()

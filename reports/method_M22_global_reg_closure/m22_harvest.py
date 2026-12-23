#!/usr/bin/env python3
"""
Method Wave M22 Harvester:
6-Country ZERO-PRE-SUBTRACTION International Clinical/Regression Benchmark (2022-2026 PMC OA)
Target: N = 1,800 total (300 each: US, UK, DE, JP, KR, AU)
Seed: 20261220
Rules:
  - STRICT ZERO PRE-SUBTRACTION: Does NOT exclude master or audit.science before sampling.
  - Pure international single-country first/corresponding-author affiliation.
  - ZERO China / PRC / Hong Kong / Macau / Taiwan co-affiliation ANYWHERE in the article's <aff> list.
  - Balanced year-stratified random pool (2022-2026) shuffled with seed=20261220.
  - Exact M13 table-wrap regression pre-filter.
"""
import json
import random
import re
import time
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
import requests

WORK_DIR = Path.home() / "audit_M22_global_reg_closure"
XML_DIR = WORK_DIR / "xmls"
XML_DIR.mkdir(parents=True, exist_ok=True)
MANIFEST_PATH = WORK_DIR / "cohort_manifest.json"
HARVEST_LOG_PATH = WORK_DIR / "harvest_stats.json"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "ScientificIntegrityAuditM22/1.0 (mailto:integrity-audit-m22@example.org)"}

SEED = 20261220
PER_COUNTRY_TARGET = 300
YEARS = [2022, 2023, 2024, 2025, 2026]
RETEST_PER_YEAR = 450  # 5 * 450 = 2,250 candidate pool per country before shuffling

COUNTRIES = [
    ("US", '("United States"[Affiliation] OR "USA"[Affiliation])'),
    ("UK", '("United Kingdom"[Affiliation] OR "England"[Affiliation] OR "Scotland"[Affiliation] OR "Wales"[Affiliation])'),
    ("DE", '("Germany"[Affiliation] OR "Deutschland"[Affiliation])'),
    ("JP", '("Japan"[Affiliation])'),
    ("KR", '("Korea"[Affiliation] OR "South Korea"[Affiliation] OR "Republic of Korea"[Affiliation])'),
    ("AU", '("Australia"[Affiliation])'),
]

# STRICT China/HK/Macau/Taiwan rejection anywhere in article affiliations
CHINA_ANY_RE = re.compile(
    r"\b(china|p\.?\s*r\.?\s*c\.?|people'?s\s+republic\s+of\s+china|mainland\s+china|"
    r"beijing|shanghai|guangzhou|guangdong|chengdu|sichuan|nanjing|jiangsu|hangzhou|zhejiang|"
    r"wuhan|hubei|tianjin|chongqing|xi'?an|shaanxi|jinan|shandong|changsha|hunan|zhengzhou|henan|"
    r"hefei|anhui|fuzhou|fujian|shenyang|liaoning|harbin|heilongjiang|changchun|jilin|nanchang|"
    r"jiangxi|kunming|yunnan|nanning|guangxi|guiyang|guizhou|lanzhou|gansu|taiyuan|shanxi|"
    r"shijiazhuang|hebei|hohhot|inner\s+mongolia|urumqi|xinjiang|yinchuan|ningxia|xining|qinghai|"
    r"haikou|hainan|shenzhen|suzhou|qingdao|dalian|xiamen|ningbo|wuxi|dongguan|foshan|"
    r"hong\s+kong|macau|macao|taiwan|taipei|kaohsiung|taichung)\b",
    re.I,
)

COUNTRY_RES = {
    "US": re.compile(
        r"\b(united\s+states|u\.s\.a\.?|usa|alabama|alaska|arizona|arkansas|california|colorado|"
        r"connecticut|delaware|florida|georgia|hawaii|idaho|illinois|indiana|iowa|kansas|kentucky|"
        r"louisiana|maine|maryland|massachusetts|michigan|minnesota|mississippi|missouri|montana|"
        r"nebraska|nevada|new\s+hampshire|new\s+jersey|new\s+mexico|new\s+york|north\s+carolina|"
        r"north\s+dakota|ohio|oklahoma|oregon|pennsylvania|rhode\s+island|south\s+carolina|"
        r"south\s+dakota|tennessee|texas|utah|vermont|virginia|washington|west\s+virginia|"
        r"wisconsin|wyoming|boston|baltimore|bethesda|stanford|harvard|yale|mayo\s+clinic|"
        r"johns\s+hopkins|cleveland\s+clinic|ucsf|ucla|nih)\b",
        re.I,
    ),
    "UK": re.compile(
        r"\b(united\s+kingdom|u\.k\.?|england|scotland|wales|northern\s+ireland|"
        r"london|oxford|cambridge|manchester|birmingham|edinburgh|glasgow|bristol|"
        r"liverpool|leeds|sheffield|nottingham|newcastle|southampton|cardiff|belfast|nhs)\b",
        re.I,
    ),
    "DE": re.compile(
        r"\b(germany|deutschland|berlin|munich|m[uü]nchen|heidelberg|hamburg|frankfurt|"
        r"cologne|k[oö]ln|stuttgart|d[uü]sseldorf|leipzig|dresden|hannover|hanover|"
        r"bonn|freiburg|t[uü]bingen|w[uü]rzburg|g[oö]ttingen|erlangen|mainz|m[uü]nster|"
        r"essen|bochum|regensburg|ulm|kiel|rostock|jena|charit[eé]|max\s+planck)\b",
        re.I,
    ),
    "JP": re.compile(
        r"\b(japan|tokyo|osaka|kyoto|nagoya|fukuoka|sapporo|sendai|hiroshima|kobe|"
        r"yokohama|chiba|kanazawa|tsukuba|okayama|kumamoto|nagasaki|niigata|shizuoka|"
        r"saitama|kanagawa|hyogo|aichi|hokkaido|miyagi|tohoku|kyushu|keio|waseda|juntendo)\b",
        re.I,
    ),
    "KR": re.compile(
        r"\b(korea|south\s+korea|republic\s+of\s+korea|seoul|busan|incheon|daegu|daejeon|"
        r"gwangju|suwon|ulsan|gyeonggi|yongin|seongnam|goyang|jeonju|cheonan|chuncheon|"
        r"cheongju|pohang|jeju|yonsei|kaist|asan\s+medical|samsung\s+medical)\b",
        re.I,
    ),
    "AU": re.compile(
        r"\b(australia|sydney|melbourne|brisbane|perth|adelaide|canberra|hobart|darwin|"
        r"new\s+south\s+wales|nsw|victoria|queensland|western\s+australia|south\s+australia|"
        r"tasmania|act|monash|unsw|uq|deakin|flinders|curtin|macquarie)\b",
        re.I,
    ),
}

# Exact M13 regression table quick pre-filter on XML text
REG_KW_RE = re.compile(
    r"(odds ratio|hazard ratio|\bOR\b|\bHR\b|\baOR\b|\baHR\b|\bExp\s*\(\s*B\s*\)|\bexp\s*\(\s*[βb]\s*\))",
    re.I,
)
STAT_COL_RE = re.compile(
    r"(\bwald\b|\bS\.?E\.?\b|standard\s+error|\bz[\s\-]?(value|score|stat)\b|\b95%?\s*CI\b|confidence\s+interval|\bbeta\b|[βΒ]|\bB\b)",
    re.I,
)

# Exclude clearly non-clinical/protocol/review/erratum article types
EXCLUDE_TITLE_RE = re.compile(
    r"\b(erratum|corrigendum|retraction|retracted|expression\s+of\s+concern|study\s+protocol|"
    r"protocol\s+for|systematic\s+review|meta-analysis|umbrella\s+review|scoping\s+review|"
    r"commentary|editorial|reply\s+to|letter\s+to\s+the\s+editor)\b",
    re.I,
)

# Broad clinical/regression PMC OA query (EXACT M13 syntax using [All Fields] for db=pmc!)
REG_QUERY_BASE = (
    '("multivariable"[All Fields] OR "multivariate"[All Fields]) '
    'AND ("logistic regression"[All Fields] OR "Cox regression"[All Fields] OR "Cox proportional"[All Fields]) '
    'AND ("Wald"[All Fields] OR "standard error"[All Fields] OR "Exp(B)"[All Fields] OR "odds ratio"[All Fields] OR "hazard ratio"[All Fields]) '
    'AND ("95% CI"[All Fields] OR "confidence interval"[All Fields]) '
    'AND "open access"[Filter]'
)

def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    d = re.sub(r"^doi:\s*", "", d)
    return d.strip()

def elem_text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""

def http_get_retry(url, params, timeout=60, retries=5):
    for attempt in range(retries):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                wait = min(30, 2 ** (attempt + 1))
                print(f"[WARN] HTTP {r.status_code} retry {attempt+1}/{retries} after {wait}s", flush=True)
                time.sleep(wait)
                continue
            print(f"[WARN] HTTP {r.status_code} non-retryable", flush=True)
            return None
        except Exception as e:
            wait = min(30, 2 ** (attempt + 1))
            print(f"[WARN] Req err ({e}) retry {attempt+1}/{retries} after {wait}s", flush=True)
            time.sleep(wait)
    return None

def esearch_pmc_ids(query, retmax=500):
    params = {
        "db": "pmc",
        "term": query,
        "retmax": retmax,
        "retmode": "json",
        "sort": "relevance",
    }
    r = http_get_retry(f"{EUTILS}/esearch.fcgi", params, timeout=40)
    time.sleep(0.38)
    if not r:
        return []
    try:
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []

def extract_year(article_el):
    for ptype in ("epub", "ppub", "collection", "pmc-release"):
        pd = article_el.find(f".//front//article-meta//pub-date[@pub-type='{ptype}']/year")
        if pd is not None and pd.text and pd.text.strip().isdigit():
            y = int(pd.text.strip())
            if 2020 <= y <= 2027:
                return y
    for pd in article_el.findall(".//front//article-meta//pub-date/year"):
        if pd.text and pd.text.strip().isdigit():
            y = int(pd.text.strip())
            if 2020 <= y <= 2027:
                return y
    return 0

def extract_ids(article_el):
    pmcid = ""
    pmid = ""
    doi = ""
    for aid in article_el.findall(".//front//article-meta//article-id"):
        t = aid.attrib.get("pub-id-type", "").lower()
        val = (aid.text or "").strip()
        if t in ("pmc", "pmcid") and val:
            pmcid = val.upper() if val.upper().startswith("PMC") else f"PMC{val}"
        elif t == "pmid" and re.fullmatch(r"\d+", val):
            pmid = val
        elif t == "doi" and val:
            doi = norm_doi(val)
    return pmcid, pmid, doi

def extract_affs_and_check_purity(article_el, target_country):
    """
    Enforce STRICT single-country purity:
      1. ZERO China/PRC/HK/Macau/Taiwan anywhere in ALL <aff> elements.
      2. First author's affiliation(s) match target_country AND do NOT match any OTHER of the 6 target countries.
      3. If <corresp> exists with text, verify it does not match China and (if it names a country from COUNTRY_RES) matches target_country.
    """
    aff_map = {}
    all_aff_texts = []
    for aff in article_el.findall(".//front//article-meta//aff"):
        txt = elem_text(aff)
        if not txt:
            continue
        all_aff_texts.append(txt)
        aid = aff.attrib.get("id", "")
        if aid:
            aff_map[aid] = txt

    if not all_aff_texts:
        return False, "", "no_aff"

    # Rule 1: ZERO China/HK/Macau/Taiwan ANYWHERE in article affiliations
    for txt in all_aff_texts:
        if CHINA_ANY_RE.search(txt):
            return False, "", "china_coaff"

    # Extract first author affiliation text
    first_aff_texts = []
    contribs = article_el.findall(".//front//article-meta//contrib-group/contrib[@contrib-type='author']")
    if contribs:
        fa = contribs[0]
        for xref in fa.findall(".//xref[@ref-type='aff']"):
            rid = xref.attrib.get("rid", "")
            for r_one in rid.split():
                if r_one in aff_map:
                    first_aff_texts.append(aff_map[r_one])
        # inline aff inside contrib
        for ia in fa.findall(".//aff"):
            t = elem_text(ia)
            if t:
                first_aff_texts.append(t)

    if not first_aff_texts:
        first_aff_texts = [all_aff_texts[0]]

    fa_joined = " | ".join(first_aff_texts)
    target_re = COUNTRY_RES[target_country]
    if not target_re.search(fa_joined):
        return False, "", "first_author_not_target"

    # Rule 2: First author must NOT carry affiliation in another of the 6 benchmark countries
    for other_c, other_re in COUNTRY_RES.items():
        if other_c == target_country:
            continue
        if other_re.search(fa_joined):
            return False, "", f"first_author_cross_{other_c}"

    # Rule 3: Check <corresp> author notes
    corresp_els = article_el.findall(".//front//article-meta//author-notes/corresp")
    for ce in corresp_els:
        ct = elem_text(ce)
        if CHINA_ANY_RE.search(ct):
            return False, "", "corresp_china"
        for other_c, other_re in COUNTRY_RES.items():
            if other_c != target_country and other_re.search(ct):
                # Allow if target country isn't overridden (some emails/names overlap? keep strict!)
                return False, "", f"corresp_cross_{other_c}"

    # Also check last/corresponding author via @corresp="yes"
    for c in contribs:
        if c.attrib.get("corresp", "").lower() == "yes":
            ca_texts = []
            for xref in c.findall(".//xref[@ref-type='aff']"):
                for r_one in xref.attrib.get("rid", "").split():
                    if r_one in aff_map:
                        ca_texts.append(aff_map[r_one])
            if ca_texts:
                ca_j = " | ".join(ca_texts)
                if not target_re.search(ca_j):
                    return False, "", "corresp_author_not_target"
                for other_c, other_re in COUNTRY_RES.items():
                    if other_c != target_country and other_re.search(ca_j):
                        return False, "", f"corresp_author_cross_{other_c}"

    # Guard against Georgia (US state) vs Georgia (country)
    if target_country == "US" and re.search(r"\bgeorgia\b", fa_joined, re.I):
        if not re.search(r"\b(united\s+states|u\.s\.a\.?|usa|atlanta|augusta|athens|savannah|emory|ga\s+\d{5})\b", fa_joined, re.I):
            return False, "", "georgia_ambiguous"

    # Guard against "London, Ontario" (Canada) vs UK
    if target_country == "UK" and re.search(r"\bontario\b|\bcanada\b|\bnew\s+england\b|\bnew\s+south\s+wales\b", fa_joined, re.I):
        if not re.search(r"\b(united\s+kingdom|u\.k\.?|england|scotland|wales)\b", fa_joined, re.I):
            return False, "", "uk_ambiguous"

    # Guard against "Victoria" (Canada/etc.) or "NSW" false matches for AU
    if target_country == "AU" and not re.search(r"\baustralia\b", fa_joined, re.I):
        return False, "", "au_no_country_word"

    return True, first_aff_texts[0][:180], "ok"

def has_reg_table(article_el):
    tables = article_el.findall(".//table-wrap")
    if not tables:
        return False
    for tw in tables:
        txt = elem_text(tw)
        if len(txt) < 80:
            continue
        if REG_KW_RE.search(txt) and STAT_COL_RE.search(txt):
            rows = tw.findall(".//tbody/tr")
            if len(rows) >= 3:
                return True
    return False

def split_articles(xml_bytes):
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return []
    tag = root.tag.split("}")[-1]
    if tag == "article":
        return [root]
    return [el for el in root if el.tag.split("}")[-1] == "article"]

def harvest_country(country_code, country_query, rng, seen_pmcids, seen_dois, stats):
    print(f"\n[HARVEST] === Country {country_code} (target={PER_COUNTRY_TARGET}) ===", flush=True)
    # Build year-stratified candidate pool
    pool = []
    pool_seen = set()
    for yr in YEARS:
        q = (
            f'{REG_QUERY_BASE} AND {country_query} '
            f'NOT China[Affiliation] NOT "Hong Kong"[Affiliation] NOT Taiwan[Affiliation] NOT Macau[Affiliation] '
            f'AND "{yr}"[PDAT]'
        )
        ids = esearch_pmc_ids(q, retmax=RETEST_PER_YEAR)
        print(f"  [{country_code} {yr}] esearch returned {len(ids)} IDs", flush=True)
        for i in ids:
            if i not in pool_seen:
                pool_seen.add(i)
                pool.append(i)

    # Strictly random shuffle with seed=20261220 RNG
    rng.shuffle(pool)
    print(f"  [{country_code}] Shuffled unique pool = {len(pool)} IDs", flush=True)

    accepted = []
    rej = Counter()
    batch_size = 40

    for idx in range(0, len(pool), batch_size):
        if len(accepted) >= PER_COUNTRY_TARGET:
            break
        batch = pool[idx : idx + batch_size]
        params = {
            "db": "pmc",
            "id": ",".join(batch),
            "retmode": "xml",
        }
        r = http_get_retry(f"{EUTILS}/efetch.fcgi", params, timeout=90)
        time.sleep(0.45)
        if not r or not r.content:
            rej["fetch_err"] += len(batch)
            continue
        articles = split_articles(r.content)
        if not articles:
            rej["xml_parse_err"] += len(batch)
            continue

        for art in articles:
            if len(accepted) >= PER_COUNTRY_TARGET:
                break
            art_type = art.attrib.get("article-type", "").lower()
            if art_type and art_type not in ("research-article", "original-article", "article", "clinical-trial", "brief-report", "rapid-communication", ""):
                rej[f"type_{art_type}"] += 1
                continue

            pmcid, pmid, doi = extract_ids(art)
            if not pmcid:
                rej["no_pmcid"] += 1
                continue
            if pmcid in seen_pmcids or (doi and doi in seen_dois):
                rej["dup_cross_country"] += 1
                continue

            yr = extract_year(art)
            if yr not in YEARS:
                rej["year_oob"] += 1
                continue

            title_el = art.find(".//front//article-meta//title-group/article-title")
            title = elem_text(title_el)
            if EXCLUDE_TITLE_RE.search(title):
                rej["excluded_title"] += 1
                continue

            j_el = art.find(".//front//journal-meta//journal-title-group/journal-title")
            journal_display = elem_text(j_el) or "Unknown"

            ok_aff, first_aff, aff_reason = extract_affs_and_check_purity(art, country_code)
            if not ok_aff:
                rej[f"aff_{aff_reason}"] += 1
                continue

            if not has_reg_table(art):
                rej["no_reg_table"] += 1
                continue

            # Save XML
            xml_bytes = ET.tostring(art, encoding="utf-8", xml_declaration=True)
            xml_file = f"{pmcid}.xml"
            (XML_DIR / xml_file).write_bytes(xml_bytes)

            seen_pmcids.add(pmcid)
            if doi:
                seen_dois.add(doi)

            accepted.append({
                "pmcid": pmcid,
                "pmid": pmid,
                "doi": doi,
                "arm": f"Country_{country_code}",
                "country": country_code,
                "year": yr,
                "journal_key": re.sub(r"[^A-Za-z0-9]+", "_", journal_display).strip("_")[:40],
                "journal_display": journal_display,
                "institution": first_aff,
                "title": title[:260],
                "xml_file": xml_file,
            })

        if (idx // batch_size + 1) % 5 == 0 or len(accepted) >= PER_COUNTRY_TARGET:
            print(f"  [{country_code}] fetched={min(idx+batch_size, len(pool))}/{len(pool)} | accepted={len(accepted)}/{PER_COUNTRY_TARGET} | top_rej={rej.most_common(4)}", flush=True)

    stats[country_code] = {
        "pool_size": len(pool),
        "accepted": len(accepted),
        "rejections": dict(rej),
        "year_dist": dict(sorted(Counter(a["year"] for a in accepted).items())),
    }
    print(f"[DONE {country_code}] accepted={len(accepted)} | years={stats[country_code]['year_dist']}", flush=True)
    return accepted

def main():
    rng = random.Random(SEED)
    seen_pmcids = set()
    seen_dois = set()
    all_records = []
    stats = {}

    for code, q in COUNTRIES:
        recs = harvest_country(code, q, rng, seen_pmcids, seen_dois, stats)
        all_records.extend(recs)
        # Incremental checkpoint
        MANIFEST_PATH.write_text(json.dumps({
            "wave": "M22_6country_zero_presub_reg_closure",
            "seed": SEED,
            "zero_presubtraction": True,
            "total_records": len(all_records),
            "records": all_records,
        }, ensure_ascii=False, indent=1), encoding="utf-8")
        HARVEST_LOG_PATH.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\n[COMPLETE] Total harvested: {len(all_records)} across {len(COUNTRIES)} countries", flush=True)
    for code, st in stats.items():
        print(f"  {code}: {st['accepted']}/{PER_COUNTRY_TARGET} (pool={st['pool_size']})", flush=True)

if __name__ == "__main__":
    main()

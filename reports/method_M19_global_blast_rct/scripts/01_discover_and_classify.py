#!/usr/bin/env python3
"""
Method Wave M19 - Step 1:
Strictly random, stratified (2023-2026) NCBI E-utilities db=pmc discovery
of Open Access papers containing qPCR/shRNA/siRNA sequence keywords.
NO institution, NO PI, NO journal filter.
Excludes all DOIs/PMIDs/PMCIDs in global_exclusion_m19.json.
Fetches PMC JATS XML and classifies PURE senior/corresponding region:
  - CHINA: Mainland China only (no Hong Kong/Macau/Taiwan mixed, no foreign co-corr)
  - US_EU: US, UK, EU-27, CH, NO, IS (no China, no RoW co-corr)
  - ROW:   JP, KR, AU, CA, IN, BR, SG, IL, TW, TR, IR, EG, MX, ZA, NZ, TH, etc. (no China, no US/EU co-corr)
Checkpoints incrementally so it is 100% resumable.
"""
import json
import os
import random
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE = Path.home() / "audit_M19_global_blast_rct"
EXCL_PATH = BASE / "global_exclusion_m19.json"
DL_DIR = BASE / "downloads"
OUT_POOL = BASE / "candidate_pool_m19.json"
OUT_STATS = BASE / "discovery_stats_m19.json"
DL_DIR.mkdir(parents=True, exist_ok=True)

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "ScientificIntegrityAuditM19/1.0 (mailto:research-audit@example.org)"}

# Target pool sizes (~2.5x final target of 250 / 250 / 100 to guarantee >=2 oligo coverage)
TARGETS = {
    "CHINA": 650,
    "US_EU": 650,
    "ROW": 300,
}
YEARS = [2023, 2024, 2025, 2026]
SEED = 20261220

# Country classification regexes (applied to affiliation strings of senior/corresponding authors)
CHINA_RE = re.compile(
    r"\b(?:people'?s\s+republic\s+of\s+china|p\.?\s*r\.?\s*china|pr\s+china|mainland\s+china|china)\b",
    re.I,
)
HK_MO_TW_RE = re.compile(r"\b(?:hong\s+kong|macau|macao|taiwan|roc|republic\s+of\s+china)\b", re.I)

US_EU_PATTERNS = {
    "US": r"\b(?:united\s+states(?:\s+of\s+america)?|u\.?\s*s\.?\s*a\.?|usa)\b|,\s*(?:AL|AK|AZ|AR|CA|CO|CT|DE|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY|DC)\s+\d{5}",
    "UK": r"\b(?:united\s+kingdom|u\.?\s*k\.?|england|scotland|wales|northern\s+ireland|london|oxford|cambridge)\b",
    "DE": r"\b(?:germany|deutschland)\b",
    "FR": r"\b(?:france)\b",
    "NL": r"\b(?:netherlands|the\s+netherlands)\b",
    "CH": r"\b(?:switzerland|schweiz|suisse)\b",
    "SE": r"\b(?:sweden)\b",
    "IT": r"\b(?:italy|italia)\b",
    "ES": r"\b(?:spain|espa[nñ]a)\b",
    "BE": r"\b(?:belgium)\b",
    "DK": r"\b(?:denmark)\b",
    "AT": r"\b(?:austria)\b",
    "NO": r"\b(?:norway)\b",
    "FI": r"\b(?:finland)\b",
    "IE": r"\b(?:ireland)\b",
    "PT": r"\b(?:portugal)\b",
    "PL": r"\b(?:poland)\b",
    "CZ": r"\b(?:czech\s+republic|czechia)\b",
    "HU": r"\b(?:hungary)\b",
    "GR": r"\b(?:greece)\b",
    "RO": r"\b(?:romania)\b",
    "HR": r"\b(?:croatia)\b",
    "SK": r"\b(?:slovakia)\b",
    "SI": r"\b(?:slovenia)\b",
    "EE": r"\b(?:estonia)\b",
    "LV": r"\b(?:latvia)\b",
    "LT": r"\b(?:lithuania)\b",
    "LU": r"\b(?:luxembourg)\b",
    "BG": r"\b(?:bulgaria)\b",
    "IS": r"\b(?:iceland)\b",
}
US_EU_RE = re.compile("|".join(f"(?:{p})" for p in US_EU_PATTERNS.values()), re.I)

ROW_PATTERNS = {
    "JP": r"\b(?:japan)\b",
    "KR": r"\b(?:south\s+korea|republic\s+of\s+korea|korea)\b",
    "AU": r"\b(?:australia)\b",
    "CA": r"\b(?:canada)\b",
    "IN": r"\b(?:india)\b",
    "BR": r"\b(?:brazil|brasil)\b",
    "SG": r"\b(?:singapore)\b",
    "IL": r"\b(?:israel)\b",
    "TW": r"\b(?:taiwan)\b",
    "HK": r"\b(?:hong\s+kong)\b",
    "TR": r"\b(?:turkey|t[uü]rkiye)\b",
    "IR": r"\b(?:iran)\b",
    "EG": r"\b(?:egypt)\b",
    "SA": r"\b(?:saudi\s+arabia)\b",
    "MX": r"\b(?:mexico|m[eé]xico)\b",
    "AR": r"\b(?:argentina)\b",
    "CL": r"\b(?:chile)\b",
    "ZA": r"\b(?:south\s+africa)\b",
    "NZ": r"\b(?:new\s+zealand)\b",
    "TH": r"\b(?:thailand)\b",
    "MY": r"\b(?:malaysia)\b",
    "ID": r"\b(?:indonesia)\b",
    "VN": r"\b(?:viet\s*nam|vietnam)\b",
    "PK": r"\b(?:pakistan)\b",
    "RU": r"\b(?:russia|russian\s+federation)\b",
    "UA": r"\b(?:ukraine)\b",
    "CO": r"\b(?:colombia)\b",
    "NG": r"\b(?:nigeria)\b",
    "AE": r"\b(?:united\s+arab\s+emirates|uae)\b",
    "QA": r"\b(?:qatar)\b",
}
ROW_RE = re.compile("|".join(f"(?:{p})" for p in ROW_PATTERNS.values()), re.I)
# Protect US state/city false matches with China/India/etc.
IN_US_GUARD = re.compile(r"\bIndiana\b|\bIndia\s+St\b|\bNew\s+Mexico\b|\bNew\s+England\b", re.I)


def http_get(url, retries=3, timeout=30):
    last_err = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as e:
            last_err = e
            time.sleep(1.5 * (i + 1))
    raise last_err


def classify_aff_region(aff_text):
    """Classify a single affiliation string -> set of macro-regions."""
    t = re.sub(r"\s+", " ", aff_text or "").strip()
    if not t:
        return set(), ""
    t_clean = IN_US_GUARD.sub("USSTATE", t)
    # Remove email addresses that might contain .cn / .de etc. misleadingly? Keep them only as fallback
    t_noemail = re.sub(r"\S+@\S+", "", t_clean)
    # Handle Hong Kong / Macau / Taiwan carefully: they are NOT Mainland China in this design
    regs = set()
    country_hint = ""
    if HK_MO_TW_RE.search(t_noemail):
        regs.add("ROW")
        m = HK_MO_TW_RE.search(t_noemail)
        country_hint = m.group(0).strip()
        # Strip "Hong Kong, China" / "Taiwan, China" so it doesn't double-tag Mainland China
        t_noemail = re.sub(r"(?:hong\s+kong|macau|macao|taiwan)[^.;]{0,25}china", "", t_noemail, flags=re.I)
    if CHINA_RE.search(t_noemail):
        regs.add("CHINA")
        country_hint = country_hint or "China"
    if US_EU_RE.search(t_noemail):
        regs.add("US_EU")
        for code, pat in US_EU_PATTERNS.items():
            if re.search(pat, t_noemail, re.I):
                country_hint = country_hint or code
                break
    if ROW_RE.search(t_noemail):
        regs.add("ROW")
        for code, pat in ROW_PATTERNS.items():
            if re.search(pat, t_noemail, re.I):
                country_hint = country_hint or code
                break
    # Also check New Mexico -> US
    if re.search(r"\bNew\s+Mexico\b|\bIndiana\b|\bNew\s+England\b", t, re.I):
        regs.add("US_EU")
        country_hint = country_hint or "US"
    # Fallback on country keyword at end of email/string
    if not regs:
        if re.search(r"\.edu\.cn\b|\.ac\.cn\b|\.gov\.cn\b", t, re.I):
            regs.add("CHINA"); country_hint = "China"
        elif re.search(r"\.ac\.uk\b|\.edu\b", t, re.I):
            pass
    return regs, country_hint


def parse_pmc_meta_and_region(xml_bytes):
    """Extract metadata and strictly classify pure senior/corresponding region."""
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return None
    article_meta = root.find(".//front/article-meta")
    if article_meta is None:
        return None
    # IDs
    pmcid, pmid, doi = "", "", ""
    for aid in article_meta.findall("article-id"):
        t = aid.attrib.get("pub-id-type", "")
        v = (aid.text or "").strip()
        if t in ("pmc", "pmcid") and v:
            pmcid = v.upper() if v.upper().startswith("PMC") else f"PMC{v}"
        elif t == "pmid" and v:
            pmid = v
        elif t == "doi" and v:
            doi = v.lower()
    if not pmcid:
        return None

    # Exclude retractions / errata / corrections / editorials / reviews
    art_type = (root.attrib.get("article-type") or "").lower()
    if art_type in ("retraction", "retracted-article", "correction", "erratum", "editorial", "letter", "review-article", "commentary"):
        return None
    title_el = article_meta.find(".//article-title")
    title = re.sub(r"\s+", " ", "".join(title_el.itertext())).strip() if title_el is not None else ""
    if re.search(r"^(?:retracted|retraction|erratum|corrigendum|correction|author correction|publisher correction)\s*[:.]", title, re.I):
        return None

    # Journal
    jt = root.find(".//front/journal-meta//journal-title")
    journal = re.sub(r"\s+", " ", "".join(jt.itertext())).strip() if jt is not None else ""

    # Year
    year = 0
    for pdate in article_meta.findall("pub-date"):
        y = pdate.findtext("year")
        if y and y.strip().isdigit():
            yv = int(y.strip())
            if 2020 <= yv <= 2027:
                year = yv
                break
    if year not in YEARS:
        return None

    # Build affiliation map
    aff_map = {}
    for aff in root.findall(".//front/article-meta//aff"):
        aid = aff.attrib.get("id", "")
        txt = re.sub(r"\s+", " ", "".join(aff.itertext())).strip()
        if aid:
            aff_map[aid] = txt
    # Also handle affs directly under contrib-group or aff-alternatives
    if not aff_map:
        for i, aff in enumerate(root.findall(".//aff")):
            aid = aff.attrib.get("id", f"auto_{i}")
            aff_map[aid] = re.sub(r"\s+", " ", "".join(aff.itertext())).strip()

    # Senior/corresponding authors
    authors = article_meta.findall(".//contrib-group/contrib[@contrib-type='author']")
    if not authors:
        return None
    corr_authors = [a for a in authors if a.attrib.get("corresp") == "yes"]
    if not corr_authors:
        # Check xref ref-type="corresp"
        corr_authors = [a for a in authors if a.find(".//xref[@ref-type='corresp']") is not None]
    last_author = authors[-1]
    senior_set = list(corr_authors)
    if last_author not in senior_set:
        senior_set.append(last_author)

    senior_regs = set()
    senior_affs = []
    countries = set()
    for a in senior_set:
        xrefs = a.findall(".//xref[@ref-type='aff']")
        a_affs = [aff_map.get(x.attrib.get("rid", ""), "") for x in xrefs]
        a_affs = [x for x in a_affs if x]
        if not a_affs and len(aff_map) == 1:
            a_affs = list(aff_map.values())
        if not a_affs:
            return None  # Unknown affiliation -> skip to keep strict purity
        for af in a_affs:
            senior_affs.append(af[:200])
            regs, ch = classify_aff_region(af)
            senior_regs |= regs
            if ch:
                countries.add(ch)

    # STRICT PURE REGION: must map to EXACTLY 1 macro-region
    if len(senior_regs) != 1:
        return None
    region = next(iter(senior_regs))

    # Extract last author name
    sn = last_author.findtext(".//name/surname") or ""
    gn = last_author.findtext(".//name/given-names") or ""
    last_name = f"{gn} {sn}".strip()

    # Must have table-wrap OR supplementary-material OR inline 5'-...[ACGT]{16,}-3' primer sequence
    body = root.find(".//body")
    if body is None:
        return None
    body_text = "".join(body.itertext())
    has_seq_signal = bool(
        re.search(r"primer|primers|shRNA|siRNA|oligonucleotide|sequence", body_text, re.I)
        and (
            len(root.findall(".//supplementary-material")) > 0
            or len(root.findall(".//table-wrap")) > 0
            or re.search(r"[ACGTU]{18,28}", body_text)
        )
    )
    if not has_seq_signal:
        return None

    return {
        "pmcid": pmcid,
        "pmid": pmid,
        "doi": doi,
        "year": year,
        "journal": journal,
        "title": title[:300],
        "region": region,
        "country": sorted(countries)[0] if countries else region,
        "countries_all": sorted(countries),
        "last_author": last_name,
        "senior_aff_sample": senior_affs[0] if senior_affs else "",
        "n_supp": len(root.findall(".//supplementary-material")),
        "n_tables": len(root.findall(".//table-wrap")),
        "has_inline_dna": bool(re.search(r"\b[ACGT]{18,26}\b", body_text)),
    }


def esearch_year_region(year, region_query, retmax=4000, retstart=0):
    base_q = (
        '("RT-qPCR"[All Fields] OR "qRT-PCR"[All Fields] OR "qPCR"[All Fields] '
        'OR "shRNA"[All Fields] OR "siRNA"[All Fields]) '
        'AND ("primer"[All Fields] OR "primers"[All Fields] OR "oligonucleotide"[All Fields]) '
        'AND open access[filter] '
        f'AND ("{year}/01/01"[PDAT] : "{year}/12/31"[PDAT]) '
        f'AND ({region_query})'
    )
    params = {
        "db": "pmc",
        "term": base_q,
        "retmax": str(retmax),
        "retstart": str(retstart),
        "retmode": "json",
        "sort": "relevance",
    }
    url = f"{EUTILS}/esearch.fcgi?{urllib.parse.urlencode(params)}"
    raw = http_get(url, timeout=30)
    data = json.loads(raw.decode("utf-8"))
    res = data.get("esearchresult", {})
    return res.get("idlist", []), int(res.get("count", "0") or 0)


def fetch_xml_batch(pmc_num_ids):
    """Fetch PMC JATS XML batch (returns dict pmcid -> raw xml bytes)."""
    out = {}
    url = f"{EUTILS}/efetch.fcgi?db=pmc&id={','.join(pmc_num_ids)}&retmode=xml"
    raw = http_get(url, retries=3, timeout=90)
    try:
        root = ET.fromstring(raw)
    except Exception:
        return out
    articles = root.findall("article") if root.tag == "pmc-articleset" else ([root] if root.tag == "article" else [])
    for art in articles:
        pmcid = ""
        for aid in art.findall(".//front/article-meta/article-id"):
            if aid.attrib.get("pub-id-type") in ("pmc", "pmcid") and aid.text:
                v = aid.text.strip()
                pmcid = v.upper() if v.upper().startswith("PMC") else f"PMC{v}"
                break
        if pmcid:
            out[pmcid] = ET.tostring(art, encoding="utf-8")
    return out


def main():
    rng = random.Random(SEED)
    excl = json.load(open(EXCL_PATH, encoding="utf-8"))
    ex_dois = set(excl["dois"])
    ex_pmids = set(excl["pmids"])
    ex_pmcids = set(excl["pmcids"])
    print(f"Loaded exclusions: DOIs={len(ex_dois)} PMIDs={len(ex_pmids)} PMCIDs={len(ex_pmcids)}", flush=True)

    # Load checkpoint if exists
    pool = {"CHINA": [], "US_EU": [], "ROW": []}
    seen_pmcids = set()
    if OUT_POOL.exists():
        old = json.load(open(OUT_POOL, encoding="utf-8"))
        for r in ("CHINA", "US_EU", "ROW"):
            pool[r] = old.get(r, [])
            for rec in pool[r]:
                seen_pmcids.add(rec["pmcid"])
        print(f"Resumed pool: CHINA={len(pool['CHINA'])} US_EU={len(pool['US_EU'])} ROW={len(pool['ROW'])}", flush=True)

    # Broad unbiased geographic query terms (strictly NO institution/journal/PI filter)
    region_queries = {
        "CHINA": '"China"[Affiliation]',
        "US_EU": '"United States"[Affiliation] OR "USA"[Affiliation] OR "United Kingdom"[Affiliation] OR "Germany"[Affiliation] OR "France"[Affiliation] OR "Netherlands"[Affiliation] OR "Switzerland"[Affiliation] OR "Sweden"[Affiliation] OR "Italy"[Affiliation] OR "Spain"[Affiliation] OR "Belgium"[Affiliation] OR "Denmark"[Affiliation]',
        "ROW": '"Japan"[Affiliation] OR "Korea"[Affiliation] OR "Australia"[Affiliation] OR "Canada"[Affiliation] OR "India"[Affiliation] OR "Brazil"[Affiliation] OR "Singapore"[Affiliation] OR "Israel"[Affiliation] OR "Taiwan"[Affiliation] OR "Turkey"[Affiliation] OR "Iran"[Affiliation] OR "Egypt"[Affiliation]',
    }

    # Build shuffled ID lists per region across 2023-2026
    id_queues = {"CHINA": [], "US_EU": [], "ROW": []}
    search_totals = {}
    for reg, rq in region_queries.items():
        if len(pool[reg]) >= TARGETS[reg]:
            continue
        all_ids = []
        for yr in YEARS:
            try:
                ids, cnt = esearch_year_region(yr, rq, retmax=3000, retstart=0)
                search_totals[f"{reg}_{yr}"] = cnt
                # Also sample a deeper offset if available to avoid recency/ranking bias!
                if cnt > 6000:
                    off = rng.randint(1500, min(cnt - 2000, 15000))
                    ids2, _ = esearch_year_region(yr, rq, retmax=1500, retstart=off)
                    ids.extend(ids2)
                ids = list(dict.fromkeys(ids))
                rng.shuffle(ids)
                # Filter out excluded & already seen PMCIDs
                ids = [x for x in ids if f"PMC{x}" not in ex_pmcids and f"PMC{x}" not in seen_pmcids]
                all_ids.extend([(yr, x) for x in ids[:600]])
                print(f"esearch {reg} {yr}: total={cnt}, sampled_clean={len(ids[:600])}", flush=True)
                time.sleep(0.4)
            except Exception as e:
                print(f"WARN esearch {reg} {yr}: {e}", flush=True)
        rng.shuffle(all_ids)
        id_queues[reg] = [x for _, x in all_ids]

    stats = {"search_totals": search_totals, "batches_fetched": 0, "xml_parsed": 0, "rejected_purity_or_excl": 0}

    for reg in ("CHINA", "US_EU", "ROW"):
        q = id_queues[reg]
        batch_size = 20
        idx = 0
        while len(pool[reg]) < TARGETS[reg] and idx < len(q):
            batch = q[idx:idx + batch_size]
            idx += batch_size
            try:
                xml_map = fetch_xml_batch(batch)
                stats["batches_fetched"] += 1
            except Exception as e:
                print(f"WARN fetch batch {reg} idx={idx}: {e}", flush=True)
                time.sleep(2)
                continue
            for pmcid, xb in xml_map.items():
                if pmcid in ex_pmcids or pmcid in seen_pmcids:
                    stats["rejected_purity_or_excl"] += 1
                    continue
                rec = parse_pmc_meta_and_region(xb)
                stats["xml_parsed"] += 1
                if not rec:
                    stats["rejected_purity_or_excl"] += 1
                    continue
                if rec["doi"] and rec["doi"] in ex_dois:
                    stats["rejected_purity_or_excl"] += 1
                    continue
                if rec["pmid"] and rec["pmid"] in ex_pmids:
                    stats["rejected_purity_or_excl"] += 1
                    continue
                # Must match target region (pure single-region senior authorship)
                if rec["region"] != reg:
                    # Could opportunistically add to its true region if still below target!
                    treg = rec["region"]
                    if len(pool[treg]) >= TARGETS[treg]:
                        continue
                else:
                    treg = reg
                xp = DL_DIR / f"{pmcid}.xml"
                xp.write_bytes(xb)
                rec["xml_path"] = str(xp)
                pool[treg].append(rec)
                seen_pmcids.add(pmcid)
                if len(pool[treg]) >= TARGETS[treg] and treg == reg:
                    break
            if stats["batches_fetched"] % 5 == 0:
                print(f"PROGRESS: CHINA={len(pool['CHINA'])}/{TARGETS['CHINA']} US_EU={len(pool['US_EU'])}/{TARGETS['US_EU']} ROW={len(pool['ROW'])}/{TARGETS['ROW']} (parsed={stats['xml_parsed']})", flush=True)
                OUT_POOL.write_text(json.dumps(pool), encoding="utf-8")
            time.sleep(0.45)

    OUT_POOL.write_text(json.dumps(pool), encoding="utf-8")
    stats["final_pool_counts"] = {k: len(v) for k, v in pool.items()}
    OUT_STATS.write_text(json.dumps(stats, indent=2), encoding="utf-8")
    print(f"DONE Pool: {stats['final_pool_counts']}", flush=True)


if __name__ == "__main__":
    main()

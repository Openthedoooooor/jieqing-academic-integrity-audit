#!/usr/bin/env python3
"""
Method Wave M13 Harvester: 4-Way Multivariable Regression Closure Mega-Audit
Uses batched NCBI E-utilities (esearch + efetch db=pmc) with polite rate-limit backoff.
Targets:
  - Arm A (China Institutions & Hospitals): N = 2,200 fresh 2024-2026 PMC OA multivariable regression papers
  - Arm B (US/EU Pure External Control):  N = 500 matched fresh 2024-2026 PMC OA multivariable regression papers
Enforces 0 overlap with exclusions_full_m13.json and cross_arm_overlap == 0.
"""
import json
import re
import time
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
import requests

WORK_DIR = Path.home() / "audit_M13_regression_closure"
XML_DIR = WORK_DIR / "xmls"
XML_DIR.mkdir(parents=True, exist_ok=True)
EXCLUSIONS_PATH = WORK_DIR / "exclusions_full_m13.json"
MANIFEST_PATH = WORK_DIR / "cohort_manifest.json"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "ScientificIntegrityAuditM13/1.0 (mailto:integrity-audit-m13@example.org)"}

ARM_A_TARGET = 2200
ARM_B_TARGET = 500

# Target journals (normalized key, PubMed/PMC journal query, display name, per-journal Arm A cap, Arm B cap)
JOURNALS = [
    ("Front_Med", '"Front Med (Lausanne)"[Journal]', "Frontiers in Medicine", 180, 45),
    ("Front_Oncol", '"Front Oncol"[Journal]', "Frontiers in Oncology", 180, 45),
    ("Front_Cardiovasc", '"Front Cardiovasc Med"[Journal]', "Frontiers in Cardiovascular Medicine", 160, 40),
    ("Front_Neurol", '"Front Neurol"[Journal]', "Frontiers in Neurology", 160, 40),
    ("Front_Endocrinol", '"Front Endocrinol (Lausanne)"[Journal]', "Frontiers in Endocrinology", 160, 40),
    ("Front_Surg", '"Front Surg"[Journal]', "Frontiers in Surgery", 100, 25),
    ("BMC_Cancer", '"BMC Cancer"[Journal]', "BMC Cancer", 150, 40),
    ("BMC_Med", '"BMC Med"[Journal]', "BMC Medicine", 120, 35),
    ("BMC_Cardiovasc", '"BMC Cardiovasc Disord"[Journal]', "BMC Cardiovascular Disorders", 120, 30),
    ("BMC_Geriatr", '"BMC Geriatr"[Journal]', "BMC Geriatrics", 120, 30),
    ("BMC_Pulm", '"BMC Pulm Med"[Journal]', "BMC Pulmonary Medicine", 120, 30),
    ("Sci_Rep", '"Sci Rep"[Journal]', "Scientific Reports", 180, 45),
    ("Medicine", '"Medicine (Baltimore)"[Journal]', "Medicine (Baltimore)", 180, 40),
    ("WJCC", '"World J Clin Cases"[Journal]', "World Journal of Clinical Cases", 80, 15),
    ("WJG", '"World J Gastroenterol"[Journal]', "World Journal of Gastroenterology", 80, 15),
    ("JIR", '"J Inflamm Res"[Journal]', "Journal of Inflammation Research", 120, 20),
    ("IJGM", '"Int J Gen Med"[Journal]', "International Journal of General Medicine", 140, 20),
    ("RMHP", '"Risk Manag Healthc Policy"[Journal]', "Risk Management and Healthcare Policy", 120, 20),
    ("EJMR", '"Eur J Med Res"[Journal]', "European Journal of Medical Research", 140, 35),
]

CHINA_AFF_RE = re.compile(
    r"\b(china|p\.?\s*r\.?\s*c\.?|people'?s republic of china|beijing|shanghai|guangzhou|guangdong|"
    r"chengdu|sichuan|nanjing|jiangsu|hangzhou|zhejiang|wuhan|hubei|tianjin|chongqing|xi'?an|xian|"
    r"shaanxi|jinan|shandong|changsha|hunan|zhengzhou|henan|hefei|anhui|fuzhou|fujian|shenyang|"
    r"liaoning|harbin|heilongjiang|changchun|jilin|nanchang|jiangxi|kunming|yunnan|nanning|guangxi|"
    r"guiyang|guizhou|lanzhou|gansu|taiyuan|shanxi|shijiazhuang|hebei|hohhot|inner mongolia|"
    r"urumqi|xinjiang|yinchuan|ningxia|xining|qinghai|haikou|hainan|shenzhen|suzhou|qingdao|"
    r"dalian|xiamen|ningbo|wuxi|dongguan|foshan|hong kong|macau|macao|taiwan|chinese)\b",
    re.I,
)

# Strictly exclude Hong Kong/Macau/Taiwan from mainland China Arm A if desired? Wait: keep mainland CN clean
CN_MAINLAND_RE = re.compile(
    r"\b(china|p\.?\s*r\.?\s*c\.?|people'?s republic of china|beijing|shanghai|guangzhou|guangdong|"
    r"chengdu|sichuan|nanjing|jiangsu|hangzhou|zhejiang|wuhan|hubei|tianjin|chongqing|xi'?an|xian|"
    r"shaanxi|jinan|shandong|changsha|hunan|zhengzhou|henan|hefei|anhui|fuzhou|fujian|shenyang|"
    r"liaoning|harbin|heilongjiang|changchun|jilin|nanchang|jiangxi|kunming|yunnan|nanning|guangxi|"
    r"guiyang|guizhou|lanzhou|gansu|taiyuan|shanxi|shijiazhuang|hebei|hohhot|inner mongolia|"
    r"urumqi|xinjiang|yinchuan|ningxia|xining|qinghai|haikou|hainan|shenzhen|suzhou|qingdao|"
    r"dalian|xiamen|ningbo|wuxi|dongguan|foshan)\b",
    re.I,
)

USEU_AFF_RE = re.compile(
    r"\b(united states|u\.s\.a\.|usa|california|massachusetts|new york|texas|maryland|pennsylvania|"
    r"illinois|michigan|north carolina|washington|florida|ohio|georgia|stanford|harvard|yale|"
    r"johns hopkins|mayo clinic|united kingdom|england|scotland|wales|london|oxford|cambridge|"
    r"germany|deutschland|berlin|munich|heidelberg|france|paris|lyon|italy|milan|rome|bologna|"
    r"spain|madrid|barcelona|netherlands|amsterdam|rotterdam|utrecht|sweden|stockholm|karolinska|"
    r"switzerland|zurich|geneva|basel|belgium|denmark|copenhagen|norway|oslo|finland|helsinki|"
    r"austria|vienna|portugal|ireland|dublin|poland|czech republic|greece|hungary)\b",
    re.I,
)

CN_QUERY_COUNTRY = '(China[Affiliation] OR "Beijing"[Affiliation] OR "Shanghai"[Affiliation] OR "Guangzhou"[Affiliation] OR "Chengdu"[Affiliation] OR "Wuhan"[Affiliation] OR "Nanjing"[Affiliation] OR "Hangzhou"[Affiliation] OR "Tianjin"[Affiliation] OR "Chongqing"[Affiliation])'
USEU_QUERY_COUNTRY = '("United States"[Affiliation] OR "USA"[Affiliation] OR "United Kingdom"[Affiliation] OR "Germany"[Affiliation] OR "France"[Affiliation] OR "Italy"[Affiliation] OR "Spain"[Affiliation] OR "Netherlands"[Affiliation] OR "Sweden"[Affiliation] OR "Switzerland"[Affiliation] OR "Denmark"[Affiliation] OR "Norway"[Affiliation]) NOT China[Affiliation]'

# Regression table quick pre-filter on XML text
REG_KW_RE = re.compile(
    r"(odds ratio|hazard ratio|\bOR\b|\bHR\b|\baOR\b|\baHR\b|\bExp\s*\(\s*B\s*\)|\bexp\s*\(\s*[βb]\s*\))",
    re.I,
)
STAT_COL_RE = re.compile(
    r"(\bwald\b|\bS\.?E\.?\b|standard\s+error|\bz[\s\-]?(value|score|stat)\b|\b95%?\s*CI\b|confidence\s+interval|\bbeta\b|[βΒ]|\bB\b)",
    re.I,
)

def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    d = re.sub(r"^doi:\s*", "", d)
    return d.strip()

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
    r = http_get_retry(f"{EUTILS}/esearch.fcgi", params, timeout=35)
    time.sleep(0.38)
    if not r:
        return []
    try:
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []

def elem_text(el):
    return "".join(el.itertext()).strip() if el is not None else ""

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

def extract_meta(article_el):
    pmid, pmcid, doi = "", "", ""
    for aid in article_el.findall(".//front//article-meta//article-id"):
        t = aid.attrib.get("pub-id-type", "").lower()
        val = (aid.text or "").strip()
        if t == "pmid" and re.fullmatch(r"\d+", val):
            pmid = val
        elif t in ("pmc", "pmcid") and val:
            pmcid = val.upper() if val.upper().startswith("PMC") else f"PMC{val}"
        elif t == "doi" and val:
            doi = norm_doi(val)
    title = re.sub(r"\s+", " ", elem_text(article_el.find(".//front//article-meta//article-title")))[:300]
    journal = re.sub(r"\s+", " ", elem_text(article_el.find(".//front//journal-meta//journal-title")))
    year = extract_year(article_el)

    affs = []
    for aff in article_el.findall(".//front//article-meta//aff"):
        affs.append(re.sub(r"\s+", " ", elem_text(aff)))
    aff_text = " | ".join(affs)

    # First/primary affiliation & corresponding author affiliation
    corr_aff = affs[-1] if affs else ""
    authors = []
    for contrib in article_el.findall(".//front//article-meta//contrib[@contrib-type='author']"):
        sn = elem_text(contrib.find(".//name/surname"))
        gn = elem_text(contrib.find(".//name/given-names"))
        if sn:
            authors.append(f"{gn} {sn}".strip())
    last_author = authors[-1] if authors else ""

    # Institution extraction (first recognizable hospital/university from aff_text)
    inst = extract_institution(aff_text)
    return {
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "title": title,
        "journal_xml": journal,
        "year": year,
        "aff_text": aff_text[:1200],
        "institution": inst,
        "last_author": last_author,
    }

INST_RE = re.compile(
    r"([A-Z][A-Za-z0-9\-\s&']{2,75}?(?:University|Hospital|Medical Center|College of Medicine|"
    r"Medical College|School of Medicine|Institute|Clinic|Academy))",
)

def extract_institution(aff_text):
    if not aff_text:
        return "Unknown"
    # split by | and inspect first part
    parts = aff_text.split("|")
    for p in parts:
        p = re.sub(r"^\s*\d+\s*", "", p).strip()
        m = INST_RE.search(p)
        if m:
            s = re.sub(r"\s+", " ", m.group(1)).strip(" ,;.")
            if len(s) >= 8:
                return s[:90]
    return re.sub(r"\s+", " ", parts[0])[:60].strip()

def has_regression_table(article_el):
    tables = article_el.findall(".//table-wrap")
    if not tables:
        return False, 0
    reg_tabs = 0
    for tw in tables:
        txt = elem_text(tw)
        if len(txt) < 80:
            continue
        if REG_KW_RE.search(txt) and STAT_COL_RE.search(txt):
            # Also require at least 3 table rows
            rows = tw.findall(".//tbody/tr")
            if len(rows) >= 3:
                reg_tabs += 1
    return (reg_tabs > 0), reg_tabs

def split_articles(xml_bytes):
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return []
    tag = root.tag.split("}")[-1]
    if tag == "article":
        return [root]
    return [el for el in root if el.tag.split("}")[-1] == "article"]

def main():
    excl = json.loads(EXCLUSIONS_PATH.read_text(encoding="utf-8"))
    ex_pmids = set(excl.get("pmids", []))
    ex_pmcids = set(excl.get("pmcids", []))
    ex_dois = set(excl.get("dois", []))
    print(f"[INIT] Loaded exclusions: pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}", flush=True)

    # Resume support
    records = {}
    if MANIFEST_PATH.exists():
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        for rec in data.get("records", []):
            records[rec["pmcid"]] = rec
        print(f"[RESUME] Loaded {len(records)} existing records", flush=True)

    seen_pmcids = set(records.keys())
    seen_pmids = {r["pmid"] for r in records.values() if r.get("pmid")}
    seen_dois = {r["doi"] for r in records.values() if r.get("doi")}

    def count_arm(arm):
        return sum(1 for r in records.values() if r["arm"] == arm)

    def count_arm_journal(arm, jkey):
        return sum(1 for r in records.values() if r["arm"] == arm and r["journal_key"] == jkey)

    def save_manifest():
        arm_counts = Counter(r["arm"] for r in records.values())
        yr_counts = Counter((r["arm"], r["year"]) for r in records.values())
        j_counts = Counter((r["arm"], r["journal_key"]) for r in records.values())
        out = {
            "total": len(records),
            "arm_counts": dict(arm_counts),
            "year_counts": {f"{k[0]}_{k[1]}": v for k, v in sorted(yr_counts.items())},
            "journal_counts": {f"{k[0]}_{k[1]}": v for k, v in sorted(j_counts.items())},
            "records": list(records.values()),
        }
        MANIFEST_PATH.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    REG_TERM = (
        '("multivariable"[All Fields] OR "multivariate"[All Fields]) '
        'AND ("logistic regression"[All Fields] OR "Cox regression"[All Fields] OR "Cox proportional"[All Fields]) '
        'AND ("Wald"[All Fields] OR "standard error"[All Fields] OR "Exp(B)"[All Fields] OR "odds ratio"[All Fields] OR "hazard ratio"[All Fields]) '
        'AND ("95% CI"[All Fields] OR "confidence interval"[All Fields]) '
        'AND ("2024"[PDAT] : "2026"[PDAT]) '
        'AND "open access"[Filter]'
    )

    # Phase 1: Harvest Arm A (China) & Arm B (US/EU) journal by journal
    # Prioritize papers that mention Wald / S.E. / Exp(B) first for max 4-way closure coverage!
    STRICT_B_TERM = 'AND ("Wald"[All Fields] OR "standard error"[All Fields] OR "Exp(B)"[All Fields] OR "B value"[All Fields] OR "regression coefficient"[All Fields])'

    for arm_name, target_total, country_q in [
        ("ArmA_China", ARM_A_TARGET, CN_QUERY_COUNTRY),
        ("ArmB_USEU", ARM_B_TARGET, USEU_QUERY_COUNTRY),
    ]:
        print(f"\n=== HARVESTING {arm_name} (target={target_total}, current={count_arm(arm_name)}) ===", flush=True)
        for pass_idx, extra in enumerate([STRICT_B_TERM, ""]):
            if count_arm(arm_name) >= target_total:
                break
            for jkey, jquery, jdisplay, cap_a, cap_b in JOURNALS:
                if count_arm(arm_name) >= target_total:
                    break
                jcap = cap_a if arm_name == "ArmA_China" else cap_b
                if count_arm_journal(arm_name, jkey) >= jcap:
                    continue

                q = f"{jquery} AND {country_q} AND {REG_TERM} {extra}".strip()
                ids = esearch_pmc_ids(q, retmax=max(120, jcap * 3))
                # Filter out already excluded/seen numeric PMC IDs
                cand = []
                for nid in ids:
                    pmcid = f"PMC{nid}" if not str(nid).upper().startswith("PMC") else str(nid).upper()
                    if pmcid in ex_pmcids or pmcid in seen_pmcids:
                        continue
                    cand.append(nid)
                if not cand:
                    continue

                print(f"[{arm_name}][p{pass_idx}][{jkey}] need={jcap-count_arm_journal(arm_name,jkey)} cand={len(cand)} total_arm={count_arm(arm_name)}", flush=True)

                batch_size = 20
                batches_done = 0
                for i in range(0, len(cand), batch_size):
                    if count_arm_journal(arm_name, jkey) >= jcap or count_arm(arm_name) >= target_total:
                        break
                    chunk = cand[i:i + batch_size]
                    r = http_get_retry(
                        f"{EUTILS}/efetch.fcgi",
                        {"db": "pmc", "id": ",".join(chunk), "retmode": "xml"},
                        timeout=75,
                    )
                    time.sleep(0.40)
                    if not r or not r.content:
                        continue
                    articles = split_articles(r.content)
                    added = 0
                    for art in articles:
                        if count_arm_journal(arm_name, jkey) >= jcap or count_arm(arm_name) >= target_total:
                            break
                        meta = extract_meta(art)
                        pmcid = meta["pmcid"]
                        if not pmcid or pmcid in ex_pmcids or pmcid in seen_pmcids:
                            continue
                        if meta["pmid"] and (meta["pmid"] in ex_pmids or meta["pmid"] in seen_pmids):
                            continue
                        if meta["doi"] and (meta["doi"] in ex_dois or meta["doi"] in seen_dois):
                            continue
                        if meta["year"] < 2024 or meta["year"] > 2026:
                            continue

                        # Verify country arm cleanly
                        aff_l = meta["aff_text"]
                        if arm_name == "ArmA_China":
                            if not CN_MAINLAND_RE.search(aff_l):
                                continue
                        else:
                            if CHINA_AFF_RE.search(aff_l) or not USEU_AFF_RE.search(aff_l):
                                continue

                        # Verify regression table presence
                        has_reg, n_reg_tabs = has_regression_table(art)
                        if not has_reg:
                            continue

                        # Write individual XML
                        xml_bytes = ET.tostring(art, encoding="utf-8")
                        xml_path = XML_DIR / f"{pmcid}.xml"
                        xml_path.write_bytes(xml_bytes)

                        rec = {
                            **meta,
                            "arm": arm_name,
                            "journal_key": jkey,
                            "journal_display": jdisplay,
                            "n_reg_tables": n_reg_tabs,
                            "xml_file": xml_path.name,
                        }
                        records[pmcid] = rec
                        seen_pmcids.add(pmcid)
                        if meta["pmid"]: seen_pmids.add(meta["pmid"])
                        if meta["doi"]: seen_dois.add(meta["doi"])
                        added += 1

                    batches_done += 1
                    if batches_done % 5 == 0 or added > 0:
                        print(f"  -> {jkey} batch {batches_done}: +{added} (j={count_arm_journal(arm_name,jkey)}/{jcap}, arm={count_arm(arm_name)}/{target_total})", flush=True)
                    if batches_done % 5 == 0:
                        save_manifest()
                save_manifest()

    save_manifest()
    print(f"\n[DONE] Total harvested: {len(records)} | ArmA_China={count_arm('ArmA_China')} | ArmB_USEU={count_arm('ArmB_USEU')}", flush=True)

if __name__ == "__main__":
    main()

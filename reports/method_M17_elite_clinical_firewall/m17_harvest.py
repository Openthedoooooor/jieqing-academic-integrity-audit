#!/usr/bin/env python3
"""
Method Wave M17 Harvester: Top-Tier Clinical Journal Statistical-Review Firewall Test
Targets:
  - Arm A (China Institutions & Hospitals): N = 600 fresh 2021-2026 PMC OA regression papers
  - Arm B (US/EU Pure External Control):  N = 600 matched fresh 2021-2026 PMC OA regression papers
Across Elite Clinical Venues (explicitly tagging BMJ vs BMJ Open separately!).
Enforces 0 overlap with exclusions_full_m17.json and cross_arm_overlap == 0.
"""
import json
import re
import time
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
import requests

WORK_DIR = Path.home() / "audit_M17_elite_clinical_firewall"
XML_DIR = WORK_DIR / "xmls"
XML_DIR.mkdir(parents=True, exist_ok=True)
EXCLUSIONS_PATH = WORK_DIR / "exclusions_full_m17.json"
MANIFEST_PATH = WORK_DIR / "cohort_manifest.json"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "ScientificIntegrityAuditM17/1.0 (mailto:integrity-audit-m17@example.org)"}

ARM_A_TARGET = 600
ARM_B_TARGET = 600

# (journal_key, pubmed_query, display_name, venue_tier, cap_a, cap_b)
# Note: BMJ and BMJ_Open are strictly separated and tagged!
JOURNALS = [
    ("JAMA_Netw_Open", '"JAMA Netw Open"[Journal]', "JAMA Network Open", "Elite_IF10_90", 90, 90),
    ("eClinicalMedicine", '"EClinicalMedicine"[Journal]', "eClinicalMedicine", "Elite_IF10_90", 85, 85),
    ("BMC_Med", '"BMC Med"[Journal]', "BMC Medicine", "Elite_IF10_90", 85, 85),
    ("PLOS_Med", '"PLoS Med"[Journal]', "PLOS Medicine", "Elite_IF10_90", 50, 50),
    ("BMJ", '"BMJ"[Journal]', "The BMJ", "Elite_IF10_90", 30, 30),
    ("Nat_Med", '"Nat Med"[Journal]', "Nature Medicine", "Elite_IF10_90", 25, 25),
    ("Lancet_Reg_Health", '("Lancet Reg Health West Pac"[Journal] OR "Lancet Reg Health Eur"[Journal] OR "Lancet Reg Health Am"[Journal] OR "Lancet Reg Health Southeast Asia"[Journal])', "Lancet Regional Health", "Elite_IF10_90", 70, 70),
    ("Lancet_Spec_OA", '("Lancet Oncol"[Journal] OR "Lancet Infect Dis"[Journal] OR "Lancet Public Health"[Journal] OR "Lancet Digit Health"[Journal] OR "Lancet Respir Med"[Journal] OR "Lancet Healthy Longev"[Journal] OR "Lancet"[Journal])', "Lancet Specialty/Flagship OA", "Elite_IF10_90", 40, 40),
    ("JCI", '"J Clin Invest"[Journal]', "Journal of Clinical Investigation", "Elite_IF10_90", 20, 20),
    ("Diabetologia", '"Diabetologia"[Journal]', "Diabetologia", "Elite_IF10_90", 35, 35),
    ("EHJ", '"Eur Heart J"[Journal]', "European Heart Journal", "Elite_IF10_90", 30, 30),
    ("BMJ_Open", '"BMJ Open"[Journal]', "BMJ Open", "BMJ_Open_Control", 80, 80),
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

REG_KW_RE = re.compile(
    r"(odds ratio|hazard ratio|rate ratio|incidence rate ratio|relative risk|prevalence ratio|"
    r"\bOR\b|\bHR\b|\baOR\b|\baHR\b|\bIRR\b|\baIRR\b|\bRR\b|\baRR\b|\bPR\b|\bExp\s*\(\s*B\s*\)|\bexp\s*\(\s*[βb]\s*\))",
    re.I,
)
STAT_COL_RE = re.compile(
    r"(\bwald\b|\bS\.?E\.?\b|standard\s+error|\bz[\s\-]?(value|score|stat)\b|\b95%?\s*CI\b|confidence\s+interval|\bbeta\b|[βΒ]|\bB\b)",
    re.I,
)

INST_RE = re.compile(
    r"([A-Z][A-Za-z0-9\-\s&']{2,75}?(?:University|Hospital|Medical Center|College of Medicine|"
    r"Medical College|School of Medicine|Institute|Clinic|Academy))",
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
    time.sleep(0.36)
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

def extract_institution(aff_text):
    if not aff_text:
        return "Unknown"
    parts = aff_text.split("|")
    for p in parts:
        p = re.sub(r"^\s*\d+\s*", "", p).strip()
        m = INST_RE.search(p)
        if m:
            s = re.sub(r"\s+", " ", m.group(1)).strip(" ,;.")
            if len(s) >= 8:
                return s[:90]
    return re.sub(r"\s+", " ", parts[0])[:60].strip()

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

    authors = []
    for contrib in article_el.findall(".//front//article-meta//contrib[@contrib-type='author']"):
        sn = elem_text(contrib.find(".//name/surname"))
        gn = elem_text(contrib.find(".//name/given-names"))
        if sn:
            authors.append(f"{gn} {sn}".strip())
    last_author = authors[-1] if authors else ""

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
        t_counts = Counter((r["arm"], r["venue_tier"]) for r in records.values())
        out = {
            "total": len(records),
            "arm_counts": dict(arm_counts),
            "tier_counts": {f"{k[0]}_{k[1]}": v for k, v in sorted(t_counts.items())},
            "year_counts": {f"{k[0]}_{k[1]}": v for k, v in sorted(yr_counts.items())},
            "journal_counts": {f"{k[0]}_{k[1]}": v for k, v in sorted(j_counts.items())},
            "records": list(records.values()),
        }
        MANIFEST_PATH.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    REG_TERM = (
        '("multivariable"[All Fields] OR "multivariate"[All Fields]) '
        'AND ("logistic regression"[All Fields] OR "Cox regression"[All Fields] OR "Cox proportional"[All Fields] OR "Poisson regression"[All Fields]) '
        'AND ("odds ratio"[All Fields] OR "hazard ratio"[All Fields] OR "rate ratio"[All Fields] OR "relative risk"[All Fields] OR "Exp(B)"[All Fields] OR "Wald"[All Fields] OR "standard error"[All Fields]) '
        'AND ("95% CI"[All Fields] OR "confidence interval"[All Fields]) '
        'AND ("2021"[PDAT] : "2026"[PDAT]) '
        'AND "open access"[Filter]'
    )
    STRICT_B_TERM = 'AND ("Wald"[All Fields] OR "standard error"[All Fields] OR "Exp(B)"[All Fields] OR "B value"[All Fields] OR "regression coefficient"[All Fields] OR "beta"[All Fields])'

    # Run two passes: pass 0 prioritizes tables with B/SE/Wald, pass 1 fills any remaining journal caps
    for arm_name, target_total, country_q in [
        ("ArmA_China", ARM_A_TARGET, CN_QUERY_COUNTRY),
        ("ArmB_USEU", ARM_B_TARGET, USEU_QUERY_COUNTRY),
    ]:
        print(f"\n=== HARVESTING {arm_name} (target={target_total}, current={count_arm(arm_name)}) ===", flush=True)
        for pass_idx, extra in enumerate([STRICT_B_TERM, ""]):
            if count_arm(arm_name) >= target_total:
                break
            for jkey, jquery, jdisplay, vtier, cap_a, cap_b in JOURNALS:
                if count_arm(arm_name) >= target_total:
                    break
                jcap = cap_a if arm_name == "ArmA_China" else cap_b
                if count_arm_journal(arm_name, jkey) >= jcap:
                    continue

                q = f"{jquery} AND {country_q} AND {REG_TERM} {extra}".strip()
                ids = esearch_pmc_ids(q, retmax=max(160, jcap * 4))
                cand = []
                for nid in ids:
                    pmcid = f"PMC{nid}" if not str(nid).upper().startswith("PMC") else str(nid).upper()
                    if pmcid in ex_pmcids or pmcid in seen_pmcids:
                        continue
                    cand.append(nid)
                if not cand:
                    print(f"[{arm_name}][p{pass_idx}][{jkey}] 0 candidates", flush=True)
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
                    time.sleep(0.38)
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
                        if meta["year"] < 2021 or meta["year"] > 2026:
                            continue

                        # Double-check BMJ vs BMJ Open strict separation by XML journal-title
                        jx = meta["journal_xml"].lower()
                        actual_jkey, actual_jdisplay, actual_vtier = jkey, jdisplay, vtier
                        if jkey == "BMJ" and "open" in jx:
                            actual_jkey, actual_jdisplay, actual_vtier = "BMJ_Open", "BMJ Open", "BMJ_Open_Control"
                            if count_arm_journal(arm_name, "BMJ_Open") >= (80 if arm_name == "ArmA_China" else 80):
                                continue

                        # Verify country arm cleanly
                        aff_l = meta["aff_text"]
                        if arm_name == "ArmA_China":
                            if not CN_MAINLAND_RE.search(aff_l):
                                continue
                        else:
                            if CHINA_AFF_RE.search(aff_l) or not USEU_AFF_RE.search(aff_l):
                                continue

                        has_reg, n_reg_tabs = has_regression_table(art)
                        if not has_reg:
                            continue

                        xml_bytes = ET.tostring(art, encoding="utf-8")
                        xml_path = XML_DIR / f"{pmcid}.xml"
                        xml_path.write_bytes(xml_bytes)

                        rec = {
                            **meta,
                            "arm": arm_name,
                            "journal_key": actual_jkey,
                            "journal_display": actual_jdisplay,
                            "venue_tier": actual_vtier,
                            "n_reg_tables": n_reg_tabs,
                            "xml_file": xml_path.name,
                        }
                        records[pmcid] = rec
                        seen_pmcids.add(pmcid)
                        if meta["pmid"]: seen_pmids.add(meta["pmid"])
                        if meta["doi"]: seen_dois.add(meta["doi"])
                        added += 1

                    batches_done += 1
                    if batches_done % 4 == 0 or added > 0:
                        print(f"  -> {jkey} b{batches_done}: +{added} (j={count_arm_journal(arm_name,jkey)}/{jcap}, arm={count_arm(arm_name)}/{target_total})", flush=True)
                    if batches_done % 4 == 0:
                        save_manifest()
                save_manifest()

        # Pass 2 fallback if still below target_total (allow higher caps on rich elite journals)
        if count_arm(arm_name) < target_total:
            print(f"[FALLBACK] {arm_name} at {count_arm(arm_name)}/{target_total}, expanding caps on rich elite venues...", flush=True)
            for jkey, jquery, jdisplay, vtier, cap_a, cap_b in [
                ("JAMA_Netw_Open", '"JAMA Netw Open"[Journal]', "JAMA Network Open", "Elite_IF10_90", 140, 140),
                ("eClinicalMedicine", '"EClinicalMedicine"[Journal]', "eClinicalMedicine", "Elite_IF10_90", 140, 140),
                ("BMC_Med", '"BMC Med"[Journal]', "BMC Medicine", "Elite_IF10_90", 140, 140),
                ("PLOS_Med", '"PLoS Med"[Journal]', "PLOS Medicine", "Elite_IF10_90", 90, 90),
                ("Lancet_Reg_Health", '("Lancet Reg Health West Pac"[Journal] OR "Lancet Reg Health Eur"[Journal] OR "Lancet Reg Health Am"[Journal] OR "Lancet Reg Health Southeast Asia"[Journal])', "Lancet Regional Health", "Elite_IF10_90", 120, 120),
                ("BMJ_Open", '"BMJ Open"[Journal]', "BMJ Open", "BMJ_Open_Control", 120, 120),
            ]:
                if count_arm(arm_name) >= target_total:
                    break
                jcap = cap_a if arm_name == "ArmA_China" else cap_b
                if count_arm_journal(arm_name, jkey) >= jcap:
                    continue
                q = f"{jquery} AND {country_q} AND {REG_TERM}".strip()
                ids = esearch_pmc_ids(q, retmax=500)
                cand = [nid for nid in ids if (f"PMC{nid}" if not str(nid).upper().startswith("PMC") else str(nid).upper()) not in (ex_pmcids | seen_pmcids)]
                print(f"[{arm_name}][fallback][{jkey}] need={jcap-count_arm_journal(arm_name,jkey)} cand={len(cand)} total_arm={count_arm(arm_name)}", flush=True)
                for i in range(0, len(cand), 20):
                    if count_arm_journal(arm_name, jkey) >= jcap or count_arm(arm_name) >= target_total:
                        break
                    r = http_get_retry(f"{EUTILS}/efetch.fcgi", {"db": "pmc", "id": ",".join(cand[i:i+20]), "retmode": "xml"}, timeout=75)
                    time.sleep(0.38)
                    if not r or not r.content:
                        continue
                    for art in split_articles(r.content):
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
                        if meta["year"] < 2021 or meta["year"] > 2026:
                            continue
                        aff_l = meta["aff_text"]
                        if arm_name == "ArmA_China":
                            if not CN_MAINLAND_RE.search(aff_l): continue
                        else:
                            if CHINA_AFF_RE.search(aff_l) or not USEU_AFF_RE.search(aff_l): continue
                        has_reg, n_reg_tabs = has_regression_table(art)
                        if not has_reg: continue
                        xml_path = XML_DIR / f"{pmcid}.xml"
                        xml_path.write_bytes(ET.tostring(art, encoding="utf-8"))
                        records[pmcid] = {
                            **meta, "arm": arm_name, "journal_key": jkey,
                            "journal_display": jdisplay, "venue_tier": vtier,
                            "n_reg_tables": n_reg_tabs, "xml_file": xml_path.name,
                        }
                        seen_pmcids.add(pmcid)
                        if meta["pmid"]: seen_pmids.add(meta["pmid"])
                        if meta["doi"]: seen_dois.add(meta["doi"])
                save_manifest()

    save_manifest()
    print(f"\n[DONE] Total harvested: {len(records)} | ArmA_China={count_arm('ArmA_China')} | ArmB_USEU={count_arm('ArmB_USEU')}", flush=True)

if __name__ == "__main__":
    main()

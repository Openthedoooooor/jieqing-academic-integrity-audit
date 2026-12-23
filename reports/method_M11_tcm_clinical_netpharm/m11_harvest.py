#!/usr/bin/env python3
"""
Method Wave M11 Harvester (TCM Clinical Trials & Network Pharmacology + Wet-Lab)
Uses batched NCBI E-utilities (esearch + efetch db=pmc) with polite rate-limit backoff.
Targets N=600 Arm A (TCM_Clinical_Trials) + N=600 Arm B (TCM_Network_Pharm_WetLab) = 1,200 papers (2020-2026).
Enforces 0 overlap with exclusions_full_m11.json and cross_arm_overlap == 0.
"""
import json
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path
import requests

WORK_DIR = Path.home() / "audit_M11_tcm_clinical_netpharm"
XML_DIR = WORK_DIR / "xmls"
XML_DIR.mkdir(parents=True, exist_ok=True)
EXCLUSIONS_PATH = WORK_DIR / "exclusions_full_m11.json"
MANIFEST_PATH = WORK_DIR / "cohort_manifest.json"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "ScientificIntegrityAuditM11/1.0 (mailto:tcm-audit-research@example.org)"}

ARM_A_TARGET = 600
ARM_B_TARGET = 600
YEAR_TARGETS = {
    2020: 80,
    2021: 85,
    2022: 90,
    2023: 95,
    2024: 95,
    2025: 95,
    2026: 60,
}

CHINA_AFF_RE = re.compile(
    r"\b(china|p\.?\s*r\.?\s*c\.?|beijing|shanghai|guangzhou|guangdong|chengdu|sichuan|"
    r"nanjing|jiangsu|hangzhou|zhejiang|wuhan|hubei|tianjin|chongqing|xi'an|xian|shaanxi|"
    r"jinan|shandong|changsha|hunan|zhengzhou|henan|hefei|anhui|fuzhou|fujian|shenyang|"
    r"liaoning|harbin|heilongjiang|changchun|jilin|nanchang|jiangxi|kunming|yunnan|"
    r"nanning|guangxi|guiyang|guizhou|lanzhou|gansu|taiyuan|shanxi|shijiazhuang|hebei|"
    r"hohhot|inner mongolia|urumqi|xinjiang|yinchuan|ningxia|xining|qinghai|haikou|hainan|"
    r"shenzhen|suzhou|qingdao|dalian|xiamen|ningbo|wuxi|dongguan|foshan|traditional chinese medicine)\b",
    re.I,
)

# Institutional classifier for clean denominators
TCM_HUB_PATTERNS = [
    ("Beijing_Univ_CM_BUCM", r"beijing university of chinese medicine|dongzhimen hospital|dongfang hospital.*beijing|third affiliated hospital.*beijing university of chinese medicine"),
    ("Shanghai_Univ_TCM_SHUTCM", r"shanghai university of traditional chinese medicine|shuguang hospital|longhua hospital|yueyang hospital"),
    ("Guangzhou_Univ_CM_GZUCM", r"guangzhou university of chinese medicine|guangdong provincial hospital of chinese medicine|first affiliated hospital.*guangzhou university of chinese medicine"),
    ("Nanjing_Univ_CM_NJUCM", r"nanjing university of chinese medicine|jiangsu province hospital of chinese medicine"),
    ("Chengdu_Univ_TCM_CDUTCM", r"chengdu university of traditional chinese medicine|hospital of chengdu university of traditional chinese medicine"),
    ("Tianjin_Univ_TCM_TUTCM", r"tianjin university of traditional chinese medicine"),
    ("Zhejiang_CM_Univ_ZCMU", r"zhejiang chinese medical university|zhejiang provincial hospital of chinese medicine"),
    ("CACMS_China_Acad_CM", r"china academy of chinese medical sciences|xiyuan hospital|guang'anmen hospital|guanganmen hospital|wangjing hospital"),
    ("Hubei_Univ_CM", r"hubei university of chinese medicine|hubei provincial hospital of traditional chinese medicine"),
    ("Shandong_Univ_TCM", r"shandong university of traditional chinese medicine"),
    ("Hunan_Univ_CM", r"hunan university of chinese medicine"),
    ("Henan_Univ_CM", r"henan university of chinese medicine"),
    ("Fujian_Univ_TCM", r"fujian university of traditional chinese medicine"),
    ("Anhui_Univ_CM", r"anhui university of chinese medicine"),
    ("Heilongjiang_Univ_CM", r"heilongjiang university of chinese medicine"),
    ("Liaoning_Univ_TCM", r"liaoning university of traditional chinese medicine"),
    ("Changchun_Univ_CM", r"changchun university of chinese medicine"),
    ("Shaanxi_Univ_CM", r"shaanxi university of chinese medicine"),
    ("Jiangxi_Univ_CM", r"jiangxi university of chinese medicine"),
    ("Southern_Med_Univ", r"southern medical university"),
    ("Comprehensive_Med_Univ_Other", r"medical university|hospital of|university of"),
]

def classify_institution(aff_text):
    low = aff_text.lower()
    for name, pat in TCM_HUB_PATTERNS:
        if re.search(pat, low):
            return name
    return "Other_CN_Institution"

def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    d = re.sub(r"^doi:\s*", "", d)
    return d.strip()

def http_get_retry(url, params, timeout=45, retries=5):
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
            print(f"[WARN] HTTP {r.status_code} non-retryable for {params.get('id','')[:40]}", flush=True)
            return None
        except Exception as e:
            wait = min(30, 2 ** (attempt + 1))
            print(f"[WARN] Req err ({e}) retry {attempt+1}/{retries} after {wait}s", flush=True)
            time.sleep(wait)
    return None

def esearch_pmc_ids(query, retmax=300):
    params = {
        "db": "pmc",
        "term": query,
        "retmax": retmax,
        "retmode": "json",
        "sort": "relevance",
    }
    r = http_get_retry(f"{EUTILS}/esearch.fcgi", params, timeout=30)
    time.sleep(0.45)
    if not r:
        return []
    try:
        data = r.json()
        return data.get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []

def elem_text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""

def extract_meta_from_article(art_el):
    pmcid = ""
    pmid = ""
    doi = ""
    for aid in art_el.findall(".//front/article-meta/article-id"):
        t = (aid.attrib.get("pub-id-type") or "").lower()
        val = (aid.text or "").strip()
        if t == "pmc" and val:
            pmcid = val if val.upper().startswith("PMC") else f"PMC{val}"
        elif t == "pmcid" and val:
            pmcid = val if val.upper().startswith("PMC") else f"PMC{val}"
        elif t == "pmid" and val:
            pmid = val
        elif t == "doi" and val:
            doi = norm_doi(val)
    pmcid = pmcid.upper()

    title_el = art_el.find(".//front/article-meta/title-group/article-title")
    title = elem_text(title_el)

    journal_el = art_el.find(".//front/journal-meta/journal-title-group/journal-title")
    journal = elem_text(journal_el)

    year = ""
    for pd in art_el.findall(".//front/article-meta/pub-date"):
        y_el = pd.find("year")
        if y_el is not None and y_el.text and re.fullmatch(r"20\d{2}", y_el.text.strip()):
            year = y_el.text.strip()
            break

    affs = [elem_text(a) for a in art_el.findall(".//front/article-meta//aff")]
    aff_joined = " ; ".join(a for a in affs if a)

    # First & last author affiliation check (prefer China affiliation on corresponding/last or first)
    n_tables = len(art_el.findall(".//body//table-wrap"))
    has_body = art_el.find(".//body") is not None

    return {
        "pmcid": pmcid,
        "pmid": pmid,
        "doi": doi,
        "title": title,
        "journal": journal,
        "year": year,
        "aff_text": aff_joined[:1200],
        "institution": classify_institution(aff_joined),
        "n_tables": n_tables,
        "has_body": has_body,
    }

def build_query(arm, year):
    dr = f'("{year}/01/01"[PDAT] : "{year}/12/31"[PDAT])'
    if arm == "ArmA_TCM_Clinical":
        return (
            '("Traditional Chinese Medicine"[Title/Abstract] OR "Chinese herbal medicine"[Title/Abstract] '
            'OR "decoction"[Title/Abstract] OR "acupuncture"[Title/Abstract] OR "electroacupuncture"[Title/Abstract]) '
            'AND ("randomized controlled trial"[Title/Abstract] OR "randomised controlled trial"[Title/Abstract] '
            'OR "cohort study"[Title/Abstract] OR "clinical trial"[Title/Abstract] OR "retrospective study"[Title/Abstract]) '
            'AND ("China"[Affiliation] OR "Chinese Medicine"[Affiliation] OR "TCM"[Affiliation]) '
            f'AND {dr} AND open access[filter]'
        )
    else:
        return (
            '("network pharmacology"[Title/Abstract]) '
            'AND ("Traditional Chinese Medicine"[Title/Abstract] OR "Chinese herbal"[Title/Abstract] '
            'OR "decoction"[Title/Abstract] OR "formula"[Title/Abstract] OR "granule"[Title/Abstract] '
            'OR "capsule"[Title/Abstract] OR "tang"[Title/Abstract] OR "wan"[Title/Abstract]) '
            'AND ("validation"[Title/Abstract] OR "in vitro"[Title/Abstract] OR "in vivo"[Title/Abstract] '
            'OR "Western blot"[Title/Abstract] OR "CCK-8"[Title/Abstract] OR "apoptosis"[Title/Abstract]) '
            'AND ("China"[Affiliation] OR "Chinese Medicine"[Affiliation]) '
            f'AND {dr} AND open access[filter]'
        )

def is_protocol_or_review(title):
    t = title.lower()
    bad = [
        "study protocol", "protocol for a", "a protocol", "systematic review",
        "meta-analysis", "meta analysis", "scoping review", "narrative review",
        "case report", "bibliometric", "erratum", "corrigendum", "retraction",
        "editorial", "commentary", "letter to the editor",
    ]
    return any(b in t for b in bad)

def fetch_batch_and_save(arm, pmc_num_ids, ex_pmids, ex_pmcids, ex_dois, seen_pmcids, seen_pmids, seen_dois, need_count, require_tables=True):
    kept = []
    batch_size = 15
    for i in range(0, len(pmc_num_ids), batch_size):
        if len(kept) >= need_count:
            break
        chunk = [x for x in pmc_num_ids[i:i+batch_size] if f"PMC{x}" not in ex_pmcids and f"PMC{x}" not in seen_pmcids]
        if not chunk:
            continue
        r = http_get_retry(f"{EUTILS}/efetch.fcgi", {"db": "pmc", "id": ",".join(chunk), "retmode": "xml"}, timeout=60)
        time.sleep(0.55)
        if not r or not r.content:
            continue
        try:
            root = ET.fromstring(r.content)
        except ET.ParseError:
            print(f"[WARN] XML parse error for chunk {chunk[:3]}", flush=True)
            continue

        articles = root.findall(".//article")
        for art in articles:
            if len(kept) >= need_count:
                break
            meta = extract_meta_from_article(art)
            pmcid = meta["pmcid"]
            pmid = meta["pmid"]
            doi = meta["doi"]
            if not pmcid or not meta["has_body"]:
                continue
            if pmcid in ex_pmcids or pmcid in seen_pmcids:
                continue
            if pmid and (pmid in ex_pmids or pmid in seen_pmids):
                continue
            if doi and (doi in ex_dois or doi in seen_dois):
                continue
            if not meta["year"] or not (2020 <= int(meta["year"]) <= 2026):
                continue
            if is_protocol_or_review(meta["title"]):
                continue
            if not CHINA_AFF_RE.search(meta["aff_text"]):
                continue
            if require_tables and meta["n_tables"] < 1:
                continue

            # Save individual XML
            xml_bytes = ET.tostring(art, encoding="utf-8", xml_declaration=True)
            (XML_DIR / f"{pmcid}.xml").write_bytes(xml_bytes)

            meta["arm"] = arm
            kept.append(meta)
            seen_pmcids.add(pmcid)
            if pmid: seen_pmids.add(pmid)
            if doi: seen_dois.add(doi)
    return kept

def main():
    t0 = time.time()
    ex = json.loads(EXCLUSIONS_PATH.read_text(encoding="utf-8"))
    ex_pmids = set(ex["pmids"])
    ex_pmcids = set(ex["pmcids"])
    ex_dois = set(ex["dois"])
    print(f"Loaded exclusions: pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}", flush=True)

    seen_pmcids, seen_pmids, seen_dois = set(), set(), set()
    records = []

    for arm, target, req_tables in [
        ("ArmA_TCM_Clinical", ARM_A_TARGET, True),
        ("ArmB_TCM_NetPharm_WetLab", ARM_B_TARGET, False),
    ]:
        arm_kept = []
        print(f"\n=== Harvesting {arm} (target={target}, require_tables={req_tables}) ===", flush=True)
        # Pass 1: stratified by year
        for yr, ytarget in sorted(YEAR_TARGETS.items()):
            if len(arm_kept) >= target:
                break
            q = build_query(arm, yr)
            ids = esearch_pmc_ids(q, retmax=ytarget * 4)
            print(f"[{arm}] {yr}: esearch returned {len(ids)} IDs (want {ytarget})", flush=True)
            kept = fetch_batch_and_save(
                arm, ids, ex_pmids, ex_pmcids, ex_dois,
                seen_pmcids, seen_pmids, seen_dois,
                need_count=ytarget, require_tables=req_tables,
            )
            arm_kept.extend(kept)
            print(f"[{arm}] {yr}: kept {len(kept)} (arm total={len(arm_kept)})", flush=True)

        # Pass 2: top up from 2022-2025 if short
        if len(arm_kept) < target:
            for yr in [2024, 2023, 2025, 2022, 2021, 2020, 2026]:
                if len(arm_kept) >= target:
                    break
                need = target - len(arm_kept)
                q = build_query(arm, yr)
                ids = esearch_pmc_ids(q, retmax=600)
                kept = fetch_batch_and_save(
                    arm, ids, ex_pmids, ex_pmcids, ex_dois,
                    seen_pmcids, seen_pmids, seen_dois,
                    need_count=need, require_tables=req_tables,
                )
                arm_kept.extend(kept)
                print(f"[{arm}] topup {yr}: kept {len(kept)} (arm total={len(arm_kept)})", flush=True)

        records.extend(arm_kept)
        print(f"=== {arm} DONE: {len(arm_kept)} papers ===", flush=True)

    # Assert zero overlap
    assert len({r["pmcid"] for r in records}) == len(records), "Duplicate PMCID in manifest!"
    assert not any(r["pmcid"] in ex_pmcids for r in records), "PMCID leaked from exclusions!"
    assert not any(r["pmid"] in ex_pmids for r in records if r["pmid"]), "PMID leaked from exclusions!"
    assert not any(r["doi"] in ex_dois for r in records if r["doi"]), "DOI leaked from exclusions!"

    arm_a_n = sum(1 for r in records if r["arm"] == "ArmA_TCM_Clinical")
    arm_b_n = sum(1 for r in records if r["arm"] == "ArmB_TCM_NetPharm_WetLab")
    arm_b_tbl = sum(1 for r in records if r["arm"] == "ArmB_TCM_NetPharm_WetLab" and r["n_tables"] > 0)

    out = {
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "arm_a_count": arm_a_n,
        "arm_b_count": arm_b_n,
        "arm_b_with_tables": arm_b_tbl,
        "total_count": len(records),
        "records": records,
    }
    MANIFEST_PATH.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nALL DONE in {out['elapsed_sec']}s: total={len(records)} (ArmA={arm_a_n}, ArmB={arm_b_n}, ArmB_tables={arm_b_tbl})", flush=True)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Step 1 (C137): Discover 100% disjoint, purity-verified cohorts on R2:
- Arm 1A: Science Advances China-senior (2022-2026) -> target >= 60 open-Excel papers
- Arm 1B: Rockefeller Univ Press JCB + JEM China-senior (2021-2026) -> target >= 40 open-Excel papers
- Arm 1C: US/EU Top-6 Control (10 eLife + 10 EMBO + 10 Sci Adv, ZERO China authors!) -> target = 30
- Arm 2:  6 C110-exposed Ring-1 hubs (Rongwen Xi, Luoying Zhang, Chen Zhang, Qintong Li, Xiao Liang, Junyu Shi)
          -> full PubMed career metadata, senior/middle classification, PMCID mapping, RW status, and S3 Excel check!
All strictly filtered against global_exclusions.json (merged with C110 excl_pmcids/pmids/dois).
"""
import os, re, sys, json, time, sqlite3, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C137_sciadv_rup_w5_c110r1"
META = BASE / "metadata"
RW_DB = ROOT / "text_citation" / "data" / "retraction_watch.sqlite"

# 1. Load & merge C137 + C110 global exclusions
g_excl = json.load(open(META / "global_exclusions.json"))
excl_pmc = {str(x).upper() for x in g_excl.get("pmcids", [])}
excl_pmid = {str(x) for x in g_excl.get("pmids", [])}
excl_doi = {str(x).lower().strip().rstrip(".") for x in g_excl.get("dois", [])}

c110_path = ROOT / "cluster_C110_elife_embo_w4_ge_yang" / "metadata" / "global_exclusions.json"
if c110_path.exists():
    c110 = json.load(open(c110_path))
    excl_pmc.update(str(x).upper() for x in c110.get("excl_pmcids", []))
    excl_pmid.update(str(x) for x in c110.get("excl_pmids", []))
    excl_doi.update(str(x).lower().strip().rstrip(".") for x in c110.get("excl_dois", []))

# Explicitly add all C110 seeds & hits as ironclad safety belt
c110_seeds = ["PMC12726828", "PMC13649261", "PMC13485305", "PMC13219678", "PMC13778252", "PMC11735098",
              "PMC13707378", "PMC13167112", "PMC13412320", "PMC12638048", "PMC13784772", "PMC12623739", "PMC11222154"]
excl_pmc.update(c110_seeds)
# Save merged master exclusions back
g_excl.update({"n_pmcids": len(excl_pmc), "n_pmids": len(excl_pmid), "n_dois": len(excl_doi),
               "pmcids": sorted(excl_pmc), "pmids": sorted(excl_pmid), "dois": sorted(excl_doi)})
json.dump(g_excl, open(META / "global_exclusions.json", "w"), indent=1)
print(f"[EXCL] Master exclusions merged: {len(excl_pmc)} PMCIDs, {len(excl_pmid)} PMIDs, {len(excl_doi)} DOIs", flush=True)

# RW lookup
rw_conn = sqlite3.connect(str(RW_DB))
rw_dois = {r[0].lower().strip() for r in rw_conn.execute("SELECT original_doi FROM retractions WHERE original_doi IS NOT NULL AND original_doi != ''").fetchall()}
rw_pmids = {str(r[0]) for r in rw_conn.execute("SELECT original_pmid FROM retractions WHERE original_pmid IS NOT NULL AND original_pmid != ''").fetchall()}
rw_conn.close()

def is_excluded(pmcid, pmid, doi):
    if pmcid and pmcid.upper() in excl_pmc: return True
    if pmid and str(pmid) in excl_pmid: return True
    if doi and doi.lower().strip().rstrip(".") in excl_doi: return True
    return False

def is_retracted(pmid, doi):
    if pmid and str(pmid) in rw_pmids: return True
    if doi and doi.lower().strip() in rw_dois: return True
    return False

def http_get(url, retries=3, timeout=25):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "C137AuditBot/1.0 (academic-integrity)"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except Exception as e:
            if attempt == retries - 1:
                return None
            time.sleep(1.0 * (attempt + 1))

def esearch_pubmed(term, retmax=500):
    q = urllib.parse.quote(term)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retmax={retmax}&sort=pub+date&retmode=json"
    txt = http_get(url)
    time.sleep(0.42)
    if not txt: return 0, []
    d = json.loads(txt)
    return int(d["esearchresult"]["count"]), d["esearchresult"]["idlist"]

def efetch_pubmed_batch(pmids):
    """Fetch rich PubMed metadata (title, journal, year, doi, pmcid, authors, affiliations) in batches of 150."""
    records = []
    for i in range(0, len(pmids), 150):
        chunk = pmids[i:i+150]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(chunk)}&retmode=xml"
        txt = http_get(url, timeout=40)
        time.sleep(0.45)
        if not txt: continue
        try:
            root = ET.fromstring(txt)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title_el = art.find(".//Article/ArticleTitle")
            title = " ".join("".join(title_el.itertext()).split()) if title_el is not None else ""
            journal = (art.findtext(".//Article/Journal/ISOAbbreviation") or art.findtext(".//Article/Journal/Title") or "").strip()
            year = (art.findtext(".//Article/Journal/JournalIssue/PubDate/Year")
                    or (art.findtext(".//Article/Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
                    or art.findtext(".//Article/ArticleDate/Year") or "").strip()
            doi, pmcid = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                tp = aid.attrib.get("IdType", "")
                if tp == "doi": doi = (aid.text or "").strip()
                elif tp == "pmc": pmcid = (aid.text or "").strip().upper()
            authors = []
            for au in art.findall(".//Article/AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                if not ln and not fn: continue
                affs = [af.text.strip() for af in au.findall("AffiliationInfo/Affiliation") if af.text]
                authors.append({"last": ln, "fore": fn, "name": f"{fn} {ln}".strip(), "affs": affs})
            pub_types = [pt.text.strip() for pt in art.findall(".//Article/PublicationTypeList/PublicationType") if pt.text]
            records.append({
                "pmid": pmid, "pmcid": pmcid, "doi": doi, "title": title,
                "journal": journal, "year": year, "authors": authors, "pub_types": pub_types,
            })
    return records

CN_MAINLAND_RE = re.compile(
    r"\b(china|p\.?\s*r\.?\s*china|beijing|shanghai|guangzhou|wuhan|nanjing|hangzhou|chengdu|shenzhen|"
    r"xi'?an|changsha|tianjin|chongqing|hefei|qingdao|suzhou|harbin|jinan|xiamen|fuzhou|kunming|"
    r"dalian|shenyang|zhengzhou|changchun|lanzhou|nanchang|guiyang|nanning|ningbo|wuxi|yangzhou|"
    r"chinese academy of sciences|tsinghua|peking university|fudan|zhejiang university|sichuan university)\b", re.I
)
NON_MAINLAND_CN_RE = re.compile(r"\b(taiwan|taipei|kaohsiung|tainan|hsinchu|taichung|hong kong|macau|macao)\b", re.I)
TOP6_RE = re.compile(r"\b(harvard|massachusetts institute of technology|\bmit\b|broad institute|stanford|university of oxford|oxford university|university of cambridge|cambridge university|max planck|max-planck)\b", re.I)
ANY_CN_RE = re.compile(r"\b(china|chinese|beijing|shanghai|guangzhou|wuhan|nanjing|hangzhou|chengdu|shenzhen|hong kong|taiwan|tsinghua|peking|fudan|zhejiang|sichuan|cas\b)\b", re.I)

def is_pure_china_senior(rec):
    if not rec["authors"]: return False
    # Check last author (and second-to-last if last has empty aff)
    last_aff = " | ".join(rec["authors"][-1]["affs"])
    if not last_aff and len(rec["authors"]) >= 2:
        last_aff = " | ".join(rec["authors"][-2]["affs"])
    if not last_aff: return False
    if NON_MAINLAND_CN_RE.search(last_aff) and not re.search(r"\b(beijing|shanghai|guangzhou|wuhan|nanjing|hangzhou|chengdu|shenzhen|mainland)\b", last_aff, re.I):
        return False
    return bool(CN_MAINLAND_RE.search(last_aff))

def is_pure_top6_zero_china(rec):
    if not rec["authors"]: return False
    # Last author MUST be Top-6 US/EU
    last_aff = " | ".join(rec["authors"][-1]["affs"])
    if not TOP6_RE.search(last_aff):
        return False
    # ZERO China affiliations across ALL authors!
    for au in rec["authors"]:
        af = " | ".join(au["affs"])
        if ANY_CN_RE.search(af):
            return False
    return True

def is_research_article(rec):
    bad_types = {"Retracted Publication", "Retraction of Publication", "Published Erratum", "Editorial", "Comment", "Letter", "News", "Review"}
    if any(pt in bad_types for pt in rec["pub_types"]):
        return False
    tl = rec["title"].lower()
    if any(tl.startswith(p) for p in ["correction:", "erratum:", "author correction", "publisher correction", "retraction", "comment on", "editorial"]):
        return False
    return True

def probe_s3_keys(pmcid):
    """Fast zero-rate-limit AWS S3 listing for a PMCID."""
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}."
    txt = http_get(url, retries=2, timeout=15)
    if not txt: return []
    keys = re.findall(r"<Key>([^<]+)</Key>", txt)
    # Filter for xlsx, xls, or data/source/table zip/rar/7z (skip pure code_s1.zip or image/video zips)
    cand = []
    for k in keys:
        kl = k.lower()
        if kl.endswith(".xlsx") or kl.endswith(".xls"):
            cand.append(k)
        elif kl.endswith(".zip") or kl.endswith(".rar") or kl.endswith(".7z"):
            bn = os.path.basename(kl)
            if any(skip in bn for skip in ["code", "script", "movie", "video", "image", "blot", "gel", "fig_source_image", "raw_image"]):
                continue
            cand.append(k)
    return cand

def discover_arm1_bucket(bucket_name, pubmed_query, purity_fn, target_n, retmax=450, extra_filter=None):
    print(f"\n[ARM1] Discovering {bucket_name} (target={target_n})...", flush=True)
    total_cnt, pmids = esearch_pubmed(pubmed_query, retmax=retmax)
    print(f"  PubMed esearch count={total_cnt}, fetched {len(pmids)} PMIDs", flush=True)
    recs = efetch_pubmed_batch(pmids)
    # Filter: has PMCID, research article, not excluded, not retracted, passes purity
    eligible = []
    seen_local = set()
    for r in recs:
        if not r["pmcid"] or r["pmcid"] in seen_local: continue
        if not is_research_article(r): continue
        if is_excluded(r["pmcid"], r["pmid"], r["doi"]): continue
        if is_retracted(r["pmid"], r["doi"]): continue
        if not purity_fn(r): continue
        if extra_filter and not extra_filter(r): continue
        seen_local.add(r["pmcid"])
        eligible.append(r)
    print(f"  Eligible pure disjoint PMC papers: {len(eligible)} -> probing AWS S3 concurrently...", flush=True)

    # Probe S3 concurrently (12 workers) until we have target_n + buffer (e.g. target_n + 25 for zip-without-xlsx cushion!)
    selected = []
    need_buffer = target_n + (25 if "sciadv" in bucket_name.lower() else 12)
    with ThreadPoolExecutor(max_workers=12) as ex:
        # Process in chunks of 40 so we stop as soon as we have enough!
        for i in range(0, len(eligible), 40):
            if len(selected) >= need_buffer:
                break
            chunk = eligible[i:i+40]
            futs = {ex.submit(probe_s3_keys, r["pmcid"]): r for r in chunk}
            for fut in as_completed(futs):
                r = futs[fut]
                keys = fut.result()
                if keys:
                    r["s3_keys"] = keys
                    r["bucket"] = bucket_name
                    selected.append(r)
    # Keep deterministic pub-date / PMCID order
    selected.sort(key=lambda x: x["pmcid"], reverse=True)
    print(f"  -> {bucket_name}: {len(selected)} papers with S3 xlsx/zip candidates (target={target_n})", flush=True)
    return selected

# ==============================================================================
# ARM 1 DISCOVERY
# ==============================================================================
arm1_out = {}

# Arm 1A: Science Advances China (2022-2026), target = 60 (+25 buffer for zip-no-xlsx)
arm1_out["Arm1A_SciAdv_China"] = discover_arm1_bucket(
    "Arm1A_SciAdv_China",
    '"Sci Adv"[ta] AND China[ad] AND 2022:2026[dp] AND "pubmed pmc"[sb]',
    is_pure_china_senior, target_n=60, retmax=400
)

# Arm 1B: RUP JCB + JEM China (2021-2026), target = 40 (split ~20 JCB + ~20 JEM, pull ALL available!)
jcb_cn = discover_arm1_bucket(
    "Arm1B_RUP_JCB_China",
    '"J Cell Biol"[ta] AND China[ad] AND 2021:2026[dp] AND "pubmed pmc"[sb]',
    is_pure_china_senior, target_n=30, retmax=250
)
jem_cn = discover_arm1_bucket(
    "Arm1B_RUP_JEM_China",
    '"J Exp Med"[ta] AND China[ad] AND 2021:2026[dp] AND "pubmed pmc"[sb]',
    is_pure_china_senior, target_n=30, retmax=250
)
arm1_out["Arm1B_RUP_JCB_China"] = jcb_cn
arm1_out["Arm1B_RUP_JEM_China"] = jem_cn

# Arm 1C: US/EU Top-6 External Control (+30: 10 eLife + 10 EMBO + 10 Sci Adv, ZERO China authors!)
top6_q = '(Harvard[ad] OR "Massachusetts Institute of Technology"[ad] OR Stanford[ad] OR "University of Oxford"[ad] OR "University of Cambridge"[ad] OR "Max Planck"[ad]) NOT China[ad]'
arm1_out["Arm1C_IntlCtrl_eLife"] = discover_arm1_bucket(
    "Arm1C_IntlCtrl_eLife",
    f'"Elife"[ta] AND {top6_q} AND 2022:2026[dp] AND "pubmed pmc"[sb]',
    is_pure_top6_zero_china, target_n=10, retmax=120
)
arm1_out["Arm1C_IntlCtrl_EMBO"] = discover_arm1_bucket(
    "Arm1C_IntlCtrl_EMBO",
    f'("EMBO J"[ta] OR "EMBO Rep"[ta] OR "EMBO Mol Med"[ta]) AND {top6_q} AND 2022:2026[dp] AND "pubmed pmc"[sb]',
    is_pure_top6_zero_china, target_n=10, retmax=150
)
arm1_out["Arm1C_IntlCtrl_SciAdv"] = discover_arm1_bucket(
    "Arm1C_IntlCtrl_SciAdv",
    f'"Sci Adv"[ta] AND {top6_q} AND 2022:2026[dp] AND "pubmed pmc"[sb]',
    is_pure_top6_zero_china, target_n=10, retmax=200
)

json.dump(arm1_out, open(META / "arm1_candidates.json", "w"), indent=2, ensure_ascii=False)

# ==============================================================================
# ARM 2 DISCOVERY: 6 C110-EXPOSED RING-1 HUBS
# ==============================================================================
HUBS = [
    {
        "hub_id": "C137_H1_RongwenXi_NIBS",
        "pi_zh": "袭荣文 (NIBS北京生科所)",
        "query": '("Xi Rongwen"[au] OR ("Xi R"[au] AND ("National Institute of Biological Sciences"[ad] OR "Tsinghua"[ad]))) AND 2016:2026[dp]',
        "match_fn": lambda a: a["last"].lower() == "xi" and (a["fore"].lower().startswith("rongwen") or a["fore"].lower() in ("r", "r.")),
        "aff_re": re.compile(r"national institute of biological sciences|nibs|tsinghua", re.I),
    },
    {
        "hub_id": "C137_H2_LuoyingZhang_HUST",
        "pi_zh": "张珞颖 (华中科技大学)",
        "query": '("Zhang Luoying"[au] OR ("Zhang L"[au] AND "Huazhong University of Science and Technology"[ad] AND (sleep[tiab] OR circadian[tiab] OR clock[tiab] OR Drosophila[tiab]))) AND 2016:2026[dp]',
        "match_fn": lambda a: a["last"].lower() == "zhang" and a["fore"].lower().startswith("luoying"),
        "aff_re": re.compile(r"huazhong|hust|wuhan", re.I),
    },
    {
        "hub_id": "C137_H3_ChenZhang_CCMU_PKU",
        "pi_zh": "张晨 (首都医科大学/北大)",
        "query": '"Zhang Chen"[au] AND ("Capital Medical University"[ad] OR "Peking University"[ad]) AND (synap*[tiab] OR AMPA*[tiab] OR neuron*[tiab] OR neuro*[tiab] OR brain[tiab] OR ABHD6[tiab] OR autism[tiab] OR Alzheimer*[tiab] OR hippocampal[tiab] OR cortex[tiab] OR memory[tiab] OR glia*[tiab] OR receptor[tiab]) AND 2016:2026[dp]',
        "match_fn": lambda a: a["last"].lower() == "zhang" and a["fore"].lower() == "chen",
        "aff_re": re.compile(r"capital medical|peking university|neuro|brain|life sci", re.I),
    },
    {
        "hub_id": "C137_H4_QintongLi_SCU",
        "pi_zh": "李沁桐 (四川大学华西二院)",
        "query": '("Li Qintong"[au] OR ("Li Q"[au] AND "West China Second"[ad])) AND 2016:2026[dp]',
        "match_fn": lambda a: a["last"].lower() == "li" and a["fore"].lower().startswith("qintong"),
        "aff_re": re.compile(r"sichuan|west china|chengdu", re.I),
    },
    {
        "hub_id": "C137_H5_XiaoLiang_RenjiSJTU",
        "pi_zh": "梁晓 (上海仁济医院消化科)",
        "query": '"Liang Xiao"[au] AND ("Renji"[ad] OR "Ren Ji"[ad] OR "Shanghai Jiao Tong"[ad] OR "Shanghai Jiaotong"[ad]) AND (pylori[tiab] OR gastric[tiab] OR stomach[tiab] OR gastro*[tiab] OR gut[tiab] OR intestin*[tiab] OR digestive[tiab] OR ferroptosis[tiab] OR ulcer[tiab] OR colitis[tiab]) AND 2016:2026[dp]',
        "match_fn": lambda a: a["last"].lower() == "liang" and a["fore"].lower() == "xiao",
        "aff_re": re.compile(r"renji|ren ji|gastroenterol|digestive|shanghai jiao", re.I),
    },
    {
        "hub_id": "C137_H6_JunyuShi_NinthSJTU",
        "pi_zh": "史俊宇 (上海九院口腔种植科)",
        "query": '"Shi Junyu"[au] AND ("Ninth People"[ad] OR "9th People"[ad] OR "Shanghai Jiao Tong"[ad] OR "Shanghai Jiaotong"[ad]) AND 2016:2026[dp]',
        "match_fn": lambda a: a["last"].lower() == "shi" and a["fore"].lower().startswith("junyu"),
        "aff_re": re.compile(r"ninth people|9th people|implant|stomatol|oral|shanghai jiao", re.I),
    },
]

arm2_out = {}
print("\n[ARM2] Discovering 6 C110 Ring-1 Hubs...", flush=True)
for h in HUBS:
    hid = h["hub_id"]
    cnt, pmids = esearch_pubmed(h["query"], retmax=300)
    recs = efetch_pubmed_batch(pmids)
    kept = []
    excluded_cnt = 0
    for r in recs:
        if not is_research_article(r): continue
        # Disambiguate target PI in author list
        idx = None
        for i, au in enumerate(r["authors"]):
            if h["match_fn"](au):
                af_all = " ".join(au["affs"])
                if not af_all or h["aff_re"].search(af_all) or any(h["aff_re"].search(" ".join(x["affs"])) for x in r["authors"]):
                    idx = i
                    break
        if idx is None:
            continue
        if is_excluded(r["pmcid"], r["pmid"], r["doi"]):
            excluded_cnt += 1
            continue
        n_au = len(r["authors"])
        role = "senior" if idx >= max(0, n_au - 2) else ("first" if idx == 0 else "middle")
        r["pi_idx"] = idx + 1
        r["n_authors"] = n_au
        r["pi_role"] = role
        r["rw_flagged"] = is_retracted(r["pmid"], r["doi"])
        r["hub_id"] = hid
        kept.append(r)

    # Probe AWS S3 for all PMC papers of this hub
    pmc_recs = [r for r in kept if r["pmcid"]]
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(probe_s3_keys, r["pmcid"]): r for r in pmc_recs}
        for fut in as_completed(futs):
            r = futs[fut]
            r["s3_keys"] = fut.result()
    for r in kept:
        r.setdefault("s3_keys", [])

    n_sen = sum(1 for r in kept if r["pi_role"] == "senior")
    n_pmc = sum(1 for r in kept if r["pmcid"])
    n_s3 = sum(1 for r in kept if r["s3_keys"])
    n_rw = sum(1 for r in kept if r["rw_flagged"])
    print(f"  {hid:32s}: raw={cnt} | kept_disjoint={len(kept)} (excl={excluded_cnt}) | senior={n_sen} | PMC={n_pmc} | S3_xlsx/zip={n_s3} | RW={n_rw}", flush=True)
    arm2_out[hid] = kept

json.dump(arm2_out, open(META / "arm2_candidates.json", "w"), indent=2, ensure_ascii=False)

print("\n=== STEP 1 DISCOVERY SUMMARY ===")
for k, v in arm1_out.items():
    print(f"  {k:28s}: {len(v)} S3-candidate papers")
for k, v in arm2_out.items():
    print(f"  {k:32s}: {len(v)} career papers ({sum(1 for x in v if x['s3_keys'])} S3 xlsx/zip, {sum(1 for x in v if x['pmcid'])} PMC, {sum(1 for x in v if not x['pmcid'])} non-PMC/paywalled)")

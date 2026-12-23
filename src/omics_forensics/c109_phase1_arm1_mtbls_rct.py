#!/usr/bin/env python3
"""
Cluster C109 Phase 1A (R2): Arm 1 — Wave-3 Dedicated MetaboLights (MTBLS)
Locked-401 vs Matched Public-200 Controlled Cross-Modal Trial (2021-2025, >=12m post-pub).
- Single polite NCBI PMC esearch (`("MetaboLights"[All Fields] OR "MTBLS*"[All Fields]) AND "China"[Affiliation] AND 2021/01/01:2025/12/15[DP]`, retmax=1600)
  -> fetches ALL ~1,250+ China-affiliated 2021-2025 OA PMC candidates in 1 HTTP call!
- Filters out all C1-C108 overlaps (64,362 PMIDs / 63,637 DOIs) and selects 340+ flagship/high-impact OA
  papers (Nature portfolio, Nat Commun, Adv Sci, Sci Adv, eLife, Cell Rep, PLOS Biol, Commun Biol,
  Microbiome, Cell Death Dis, STTT, Cell Discov, NPJ, Genome Biol/Med, BMC Med, iScience, etc.).
- Batch-fetches JATS XML (20/call, polite 1.0s delay), verifies China-senior & author-generated MTBLS.
- Verifies EVERY unique MTBLS accession LIVE against ebi.ac.uk/metabolights/ws/studies/{acc}.
- Selects ALL >=12m HTTP-401/403 Locked-MTBLS papers + journal/year-matched PUBLIC-200 control arm
  (target n>=40 open-Excel locked AND n>=35 open-Excel matched public controls!).
"""
import concurrent.futures
import json
import os
import random
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone

BASE = "/home/auditor/10T3/paper_audit/cluster_C109_metabolights_w3_rct_lifeomics_r1"
XML_DIR = f"{BASE}/arm1_xml"
os.makedirs(XML_DIR, exist_ok=True)

REG = json.load(open(f"{BASE}/c109_exclusion_registry.json"))
EXCL_PMIDS = set(REG["excluded_pmids"])
EXCL_DOIS = set(REG["excluded_dois"])

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "PaperAuditC109MtblsRCT/2.0 (mailto:audit@research.local)"}
AUDIT_DATE = datetime(2026, 12, 16, tzinfo=timezone.utc)

# Tier-1 core flagship OA journals (exact prompt list) + Tier-2 high-impact Nature/Springer/Cell/BMC OA journals
TIER1_JOURNALS = {
    "nature", "nature medicine", "nature cell biology", "nature metabolism",
    "nature immunology", "nature cancer", "nature aging", "nature microbiology",
    "nature chemical biology", "nature genetics", "nature structural & molecular biology",
    "nature biotechnology", "nature biomedical engineering", "nature plants", "nature food",
    "nature sustainability", "nature communications", "advanced science",
    "advanced science (weinheim, baden-wurttemberg, germany)", "science advances",
    "elife", "cell reports", "plos biology",
}
TIER2_SUBSTRS = (
    "nature ", "nat ", "communications biology", "communications medicine",
    "cell discovery", "cell death & disease", "cell death and disease",
    "cell death & differentiation", "signal transduction and targeted therapy",
    "microbiome", "genome biology", "genome medicine", "bmc medicine", "bmc biology",
    "molecular cancer", "molecular cell", "cell metabolism", "cell host & microbe",
    "immunity", "cell reports medicine", "iscience", "npj ", "embo ",
    "journal of advanced research", "protein & cell", "cell research",
    "plant biotechnology journal", "gut microbes", "journal of hematology & oncology",
    "journal of experimental & clinical cancer research", "theranostics",
    "molecular neurodegeneration", "science translational medicine", "plos pathogens",
    "plos genetics", "nucleic acids research", "journal of clinical investigation",
    "proceedings of the national academy of sciences",
)

RE_MTBLS = re.compile(r"\b(MTBLS\d{2,6})\b")
RE_MIRROR = re.compile(r"\b(ST\d{6}|MSV\d{9}|OEP\d{6}|OMIX\d{6}|10\.6084/m9\.figshare\.\d+|10\.17632/[a-z0-9.]+|zenodo\.\d+)\b", re.I)

POS_DEPOSIT_RE = re.compile(
    r"(?:deposited|submitted|uploaded|archived|stored|available\s+(?:in|at|via|under)|accessible\s+(?:in|at|via)|"
    r"generated\s+in\s+this\s+study|raw\s+(?:data|mass\s+spectrometry|metabolomics|lipidomics|LC-MS|GC-MS|MS)|"
    r"data\s+availability|accession\s+(?:code|number|id)|under\s+(?:the\s+)?(?:accession|identifier)|"
    r"identifier\s+MTBLS|metabolights)",
    re.I,
)
NEG_THIRDPARTY_RE = re.compile(
    r"(?:previously\s+published|published\s+(?:study|studies|data|dataset|cohort)|"
    r"downloaded\s+from|obtained\s+from|retrieved\s+from|acquired\s+from|re-?analy[sz]ed|"
    r"publicly\s+available\s+(?:dataset|cohort|data)\s+from|"
    r"external\s+validation|validation\s+cohort|et\s+al\.?\s*\(\d{4}\)|"
    r"from\s+ref\.|reported\s+by|prior\s+study|previous\s+work|collected\s+from)",
    re.I,
)


def http_get_raw(url, timeout=25, retries=7):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < retries - 1:
                time.sleep(2.5 * (i + 1))
                continue
            body = ""
            try:
                body = e.read().decode("utf-8", errors="replace")[:500]
            except Exception:
                pass
            return e.code, body
        except Exception as e:
            if i == retries - 1:
                return -1, str(e)[:200]
            time.sleep(1.8 * (i + 1))


def pmc_esearch(term, retmax=1600):
    q = urllib.parse.urlencode({"db": "pmc", "term": term, "retmax": retmax, "retmode": "json"})
    st, txt = http_get_raw(f"{EUTILS}/esearch.fcgi?{q}", timeout=30)
    time.sleep(1.1)
    if st != 200:
        return 0, []
    res = json.loads(txt).get("esearchresult", {})
    return int(res.get("count", 0)), res.get("idlist", [])


def pmc_esummary(pmc_ids):
    rows = []
    for i in range(0, len(pmc_ids), 200):
        batch = pmc_ids[i:i+200]
        q = urllib.parse.urlencode({"db": "pmc", "id": ",".join(batch), "retmode": "json"})
        st, txt = http_get_raw(f"{EUTILS}/esummary.fcgi?{q}", timeout=35)
        time.sleep(1.1)
        if st != 200:
            print(f"    esummary batch {i} HTTP {st}")
            continue
        res = json.loads(txt).get("result", {})
        for pid in batch:
            item = res.get(str(pid))
            if not isinstance(item, dict):
                continue
            aids = {x.get("idtype"): x.get("value") for x in item.get("articleids", [])}
            pmid = str(aids.get("pmid") or "").strip()
            doi = str(aids.get("doi") or "").strip().lower()
            pmcid = str(aids.get("pmcid") or f"PMC{pid}").strip().upper()
            if not pmcid.startswith("PMC"):
                pmcid = "PMC" + pmcid
            pdate = (item.get("epubdate") or item.get("pubdate") or "").strip()
            dt = None
            for fmt in ("%Y %b %d", "%Y %b", "%Y-%m-%d", "%Y"):
                try:
                    dt = datetime.strptime(pdate[:11].strip(), fmt).replace(tzinfo=timezone.utc)
                    break
                except Exception:
                    pass
            if not dt:
                m = re.search(r"(202[1-5])\s+([A-Za-z]{3})\s+(\d{1,2})", pdate)
                if m:
                    try:
                        dt = datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%Y %b %d").replace(tzinfo=timezone.utc)
                    except Exception:
                        pass
            if not dt:
                continue
            months_old = (AUDIT_DATE - dt).days / 30.4375
            jname = item.get("fulljournalname") or item.get("source") or ""
            rows.append({
                "pmc_num": str(pid),
                "pmcid": pmcid,
                "pmid": pmid,
                "doi": doi,
                "journal": jname,
                "pub_date_raw": pdate,
                "first_pub_date": dt.strftime("%Y-%m-%d"),
                "pub_year": dt.year,
                "months_since_pub": round(months_old, 1),
                "title": item.get("title", ""),
            })
    return rows


def journal_tier_and_group(jname, doi=""):
    jl = (jname or "").lower().strip()
    dl = (doi or "").lower()
    if jl in TIER1_JOURNALS or dl.startswith("10.1038/s41467-") or dl.startswith("10.1002/advs.") or dl.startswith("10.1126/sciadv.") or dl.startswith("10.7554/elife.") or dl.startswith("10.1371/journal.pbio."):
        tier = 1
    elif any(s in jl for s in TIER2_SUBSTRS) or dl.startswith("10.1038/") or dl.startswith("10.1186/"):
        tier = 2
    else:
        tier = 3

    if "nature communications" in jl or dl.startswith("10.1038/s41467-"):
        grp = "Nat_Commun"
    elif "advanced science" in jl or dl.startswith("10.1002/advs."):
        grp = "Adv_Sci"
    elif "science advances" in jl or dl.startswith("10.1126/sciadv."):
        grp = "Sci_Adv"
    elif "communications biology" in jl or dl.startswith("10.1038/s42003-"):
        grp = "Commun_Biol"
    elif "cell death" in jl or dl.startswith("10.1038/s41419-"):
        grp = "Cell_Death_Dis"
    elif "microbiome" in jl or dl.startswith("10.1186/s40168-"):
        grp = "Microbiome"
    elif "elife" in jl or dl.startswith("10.7554/elife."):
        grp = "eLife"
    elif "cell reports" in jl:
        grp = "Cell_Rep"
    elif "plos biology" in jl:
        grp = "PLOS_Biol"
    elif "nature" in jl or dl.startswith("10.1038/"):
        grp = "Nature_Portfolio_Other"
    elif dl.startswith("10.1186/"):
        grp = "BMC_Springer_OA"
    elif "iscience" in jl:
        grp = "iScience"
    else:
        grp = "Other_Flagship_OA"
    return tier, grp


def fetch_pmc_xml_batch(papers):
    by_num = {p["pmc_num"]: p for p in papers}
    need = []
    for p in papers:
        out_xml = f"{XML_DIR}/{p['pmid']}_{p['pmcid']}.xml"
        if not (os.path.exists(out_xml) and os.path.getsize(out_xml) > 500):
            need.append(p["pmc_num"])
    print(f"  Fetching {len(need)} XMLs from NCBI PMC in batches of 20...")
    for i in range(0, len(need), 20):
        batch = need[i:i+20]
        url = f"{EUTILS}/efetch.fcgi?db=pmc&id={','.join(batch)}&retmode=xml"
        st, txt = http_get_raw(url, timeout=50, retries=5)
        time.sleep(1.0)
        if st != 200 or "<article" not in txt:
            print(f"    efetch batch {i} HTTP {st}")
            continue
        for m in re.finditer(r"<article\b[^>]*>.*?</article>", txt, re.S):
            art_xml = m.group(0)
            m_pmc = re.search(r'<article-id[^>]*pub-id-type=["\'](?:pmcid|pmc|pmcaid)["\'][^>]*>(?:PMC)?(\d+)</article-id>', art_xml)
            if not m_pmc:
                continue
            num = m_pmc.group(1)
            p = by_num.get(num)
            if p:
                out_xml = f"{XML_DIR}/{p['pmid']}_{p['pmcid']}.xml"
                with open(out_xml, "w", encoding="utf-8") as f:
                    f.write(art_xml)


def parse_xml_for_paper(paper):
    out_xml = f"{XML_DIR}/{paper['pmid']}_{paper['pmcid']}.xml"
    if not os.path.exists(out_xml) or os.path.getsize(out_xml) < 500:
        return {**paper, "xml_ok": False, "china_senior_verified": False, "author_mtbls": []}
    xml_txt = open(out_xml, encoding="utf-8", errors="ignore").read()

    m_type = re.search(r'<article[^>]*article-type=["\']([^"\']+)["\']', xml_txt)
    art_type = m_type.group(1).lower() if m_type else ""
    if any(b in art_type for b in ("review", "correction", "erratum", "retraction", "editorial", "letter")):
        return {**paper, "xml_ok": True, "article_type": art_type, "china_senior_verified": False, "author_mtbls": []}

    aff_texts = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip() for m in re.finditer(r"<aff\b[^>]*>.*?</aff>", xml_txt, re.S)]
    corresp_texts = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip() for m in re.finditer(r"<corresp\b[^>]*>.*?</corresp>", xml_txt, re.S)]
    emails = sorted(set(re.findall(r"<email[^>]*>(.*?)</email>", xml_txt)))
    contribs = re.findall(r'<contrib[^>]*contrib-type=["\']author["\'][^>]*>.*?</contrib>', xml_txt, re.S)
    last_author = ""
    if contribs:
        lc = contribs[-1]
        sn = re.search(r"<surname>([^<]+)</surname>", lc)
        gn = re.search(r"<given-names>([^<]+)</given-names>", lc)
        last_author = f"{gn.group(1) if gn else ''} {sn.group(1) if sn else ''}".strip()

    cn_blob = " ".join(corresp_texts + aff_texts[-3:] + emails).lower()
    china_ok = any(k in cn_blob for k in (
        "china", ".cn", "beijing", "shanghai", "guangzhou", "wuhan", "hangzhou", "nanjing",
        "chengdu", "shenzhen", "hefei", "xian", "xi'an", "jinan", "changsha", "harbin",
        "tianjin", "chongqing", "fuzhou", "xiamen", "kunming", "suzhou", "shenyang",
        "zhengzhou", "qingdao", "dalian", "lanzhou", "changchun", "nanchang", "taiyuan",
    ))

    da_blocks = []
    for pat in [
        r"<notes[^>]*>.*?</notes>",
        r'<sec[^>]*sec-type=["\']data-availability["\'][^>]*>.*?</sec>',
        r"<sec[^>]*>\s*<title[^>]*>[^<]*(?:Data\s+availab|Accession|Data\s+deposit|Resource\s+availab)[^<]*</title>.*?</sec>",
    ]:
        for m in re.finditer(pat, xml_txt, re.S | re.I):
            da_blocks.append(m.group(0))

    da_clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", " ".join(da_blocks)))
    ref_idx = xml_txt.lower().find("<ref-list")
    body_xml = xml_txt[:ref_idx] if ref_idx > 0 else xml_txt
    body_clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_xml))

    acc_info = {}
    for src_name, text_blk in [("data_availability", da_clean), ("body_text", body_clean)]:
        for m in RE_MTBLS.finditer(text_blk):
            acc = m.group(1)
            s0 = max(0, m.start() - 220)
            s1 = min(len(text_blk), m.end() + 220)
            sent_l = text_blk.rfind(".", max(0, m.start() - 350), m.start())
            sent_r = text_blk.find(".", m.end(), min(len(text_blk), m.end() + 350))
            sent = text_blk[(sent_l + 1 if sent_l >= 0 else s0):(sent_r + 1 if sent_r >= 0 else s1)].strip()
            neg = bool(NEG_THIRDPARTY_RE.search(sent))
            pos = bool(POS_DEPOSIT_RE.search(sent)) or (src_name == "data_availability")
            if acc not in acc_info or (src_name == "data_availability" and acc_info[acc]["source_section"] != "data_availability"):
                acc_info[acc] = {
                    "accession": acc,
                    "source_section": src_name,
                    "pos_deposit": pos,
                    "neg_thirdparty": neg,
                    "sentence": sent[:360],
                }

    author_mtbls = [v for v in acc_info.values() if v["pos_deposit"] and not v["neg_thirdparty"]]
    has_excel_hint = bool(re.search(r"(\.xlsx|\.xls|\.zip|\.rar|Source\s+Data|MOESM\d+_ESM|sd\d+\.xlsx|data_s\d+)", xml_txt, re.I))
    mirrors = sorted(set(RE_MIRROR.findall(da_clean or body_clean)))

    return {
        **paper,
        "xml_ok": True,
        "xml_path": out_xml,
        "article_type": art_type,
        "last_author": last_author,
        "emails": emails[:4],
        "senior_aff": aff_texts[-1][:180] if aff_texts else "",
        "corresp": " | ".join(corresp_texts)[:260],
        "china_senior_verified": china_ok,
        "author_mtbls": author_mtbls,
        "has_excel_hint": has_excel_hint,
        "mirror_ids": mirrors[:10],
    }


def check_mtbls_live(acc):
    checked = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    st, body = http_get_raw(f"https://www.ebi.ac.uk/metabolights/ws/studies/{acc}", timeout=20, retries=5)
    if st in (401, 403):
        return {"accession": acc, "repo": "METABOLIGHTS", "status": "LOCKED_PRIVATE", "http": st, "detail": f"HTTP {st} private/locked", "checked": checked}
    elif st == 404:
        return {"accession": acc, "repo": "METABOLIGHTS", "status": "NOT_FOUND_404", "http": st, "detail": "HTTP 404 not found", "checked": checked}
    elif st == 200:
        if '"status":"Private"' in body or '"status": "Private"' in body or '"status":"In Curation"' in body or '"status":"Submitted"' in body:
            return {"accession": acc, "repo": "METABOLIGHTS", "status": "LOCKED_PRIVATE", "http": st, "detail": "JSON status=Private/Submitted", "checked": checked}
        return {"accession": acc, "repo": "METABOLIGHTS", "status": "PUBLIC", "http": st, "detail": "HTTP 200 public", "checked": checked}
    return {"accession": acc, "repo": "METABOLIGHTS", "status": "API_ERROR", "http": st, "detail": body[:120], "checked": checked}


def main():
    t0 = time.time()
    print("=== Arm 1 v2: Broad China 2021-2025 MetaboLights Single-Query Discovery ===")
    term = '("MetaboLights"[All Fields] OR "MTBLS*"[All Fields]) AND "China"[Affiliation] AND 2021/01/01:2025/12/15[DP]'
    cnt, idlist = pmc_esearch(term, retmax=1600)
    print(f"  Single PMC esearch total count={cnt}, fetched_ids={len(idlist)}")

    summaries = pmc_esummary(idlist)
    print(f"  esummary parsed: {len(summaries)} papers")

    # Filter out C1-C108 overlaps and <12m papers, classify by journal tier
    t1_list, t2_list, t3_list = [], [], []
    seen_p, seen_d = set(), set()
    n_excl_ov = 0
    for row in summaries:
        pmid, doi = row["pmid"], row["doi"]
        if not pmid or not doi or row["months_since_pub"] < 12.0:
            continue
        if pmid in EXCL_PMIDS or doi in EXCL_DOIS:
            n_excl_ov += 1
            continue
        if pmid in seen_p or doi in seen_d:
            continue
        seen_p.add(pmid); seen_d.add(doi)
        jtier, jgrp = journal_tier_and_group(row["journal"], doi)
        row["journal_tier"] = jtier
        row["journal_group"] = jgrp
        if jtier == 1: t1_list.append(row)
        elif jtier == 2: t2_list.append(row)
        else: t3_list.append(row)

    print(f"  Non-overlapping >=12m pool: Tier1={len(t1_list)}, Tier2={len(t2_list)}, Tier3={len(t3_list)} (excluded_overlap={n_excl_ov})")
    print("  Tier1+Tier2 journal_group breakdown:", Counter(r["journal_group"] for r in t1_list + t2_list))

    # Take ALL Tier1 + ALL Tier2 (up to 380 total, prioritizing Tier1 first, then Tier2 balanced by year!)
    rng = random.Random(109)
    rng.shuffle(t2_list)
    candidates = t1_list + t2_list
    if len(candidates) > 380:
        candidates = t1_list + t2_list[:max(0, 380 - len(t1_list))]
    # If Tier1+Tier2 < 320, top up with Tier3 Springer/Wiley/PLOS/MDPI? No, prefer high-impact biomedical OA from Tier3 only if needed!
    if len(candidates) < 320:
        t3_oa = [r for r in t3_list if r["doi"].startswith(("10.1038/", "10.1186/", "10.1002/", "10.1016/", "10.1093/", "10.1371/", "10.1073/"))]
        rng.shuffle(t3_oa)
        candidates.extend(t3_oa[:max(0, 340 - len(candidates))])
    print(f"  Selected {len(candidates)} flagship/high-impact OA papers for XML + Live MetaboLights audit")

    fetch_pmc_xml_batch(candidates)

    parsed = [parse_xml_for_paper(p) for p in candidates]
    verified = [p for p in parsed if p.get("xml_ok") and p.get("china_senior_verified") and p.get("author_mtbls")]
    print(f"  XML ok: {sum(1 for p in parsed if p.get('xml_ok'))}/{len(parsed)}")
    print(f"  Verified China-senior with author-generated MTBLS: {len(verified)}")

    unique_mtbls = sorted(set(a["accession"] for p in verified for a in p["author_mtbls"]))
    print(f"  Unique author-generated MTBLS accessions to verify LIVE: {len(unique_mtbls)}")

    acc_results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(check_mtbls_live, acc): acc for acc in unique_mtbls}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            acc_results[res["accession"]] = res
            done += 1
            if done % 80 == 0 or done == len(unique_mtbls):
                print(f"    Live MTBLS API progress: {done}/{len(unique_mtbls)}")

    locked_papers, public_papers, uncertain_papers = [], [], []
    status_counts = Counter(v["status"] for v in acc_results.values())
    year_stats = defaultdict(lambda: Counter())
    jgrp_stats = defaultdict(lambda: Counter())

    for p in verified:
        asts = [acc_results.get(a["accession"], {"status": "API_ERROR"}) for a in p["author_mtbls"]]
        p["mtbls_live_results"] = asts
        locked_accs = [x["accession"] for x in asts if x["status"] in ("LOCKED_PRIVATE", "NOT_FOUND_404")]
        pub_accs = [x["accession"] for x in asts if x["status"] == "PUBLIC"]
        p["locked_mtbls_accs"] = locked_accs
        p["public_mtbls_accs"] = pub_accs
        if locked_accs:
            p["mtbls_arm"] = "LOCKED_401"
            locked_papers.append(p)
            year_stats[p["pub_year"]]["LOCKED"] += 1
            jgrp_stats[p["journal_group"]]["LOCKED"] += 1
        elif pub_accs:
            p["mtbls_arm"] = "PUBLIC_200"
            public_papers.append(p)
            year_stats[p["pub_year"]]["PUBLIC"] += 1
            jgrp_stats[p["journal_group"]]["PUBLIC"] += 1
        else:
            p["mtbls_arm"] = "API_ERROR"
            uncertain_papers.append(p)

    # Stratified random matching (seed=109) of PUBLIC_200 control arm to LOCKED_401's (journal_group, pub_year)!
    locked_excel_hint = [p for p in locked_papers if p.get("has_excel_hint")]
    pub_by_cell = defaultdict(list)
    pub_by_jgrp = defaultdict(list)
    pub_all_excel = []
    for p in public_papers:
        if p.get("has_excel_hint"):
            pub_by_cell[(p["journal_group"], p["pub_year"])].append(p)
            pub_by_jgrp[p["journal_group"]].append(p)
            pub_all_excel.append(p)
    for lst in pub_by_cell.values(): rng.shuffle(lst)
    for lst in pub_by_jgrp.values(): rng.shuffle(lst)
    rng.shuffle(pub_all_excel)

    locked_cell_counts = Counter((p["journal_group"], p["pub_year"]) for p in locked_excel_hint)
    target_ctrl = max(55, min(70, len(locked_excel_hint)))
    matched_controls = []
    used_ctrl_pmids = set()

    for cell, cnt_c in sorted(locked_cell_counts.items()):
        want = max(1, round(cnt_c * target_ctrl / max(1, len(locked_excel_hint))))
        taken = 0
        for p in pub_by_cell.get(cell, []):
            if p["pmid"] not in used_ctrl_pmids:
                p["match_level"] = "exact_journal_year"
                matched_controls.append(p)
                used_ctrl_pmids.add(p["pmid"])
                taken += 1
                if taken >= want: break
        if taken < want:
            for p in pub_by_jgrp.get(cell[0], []):
                if p["pmid"] not in used_ctrl_pmids:
                    p["match_level"] = "same_journal_adj_year"
                    matched_controls.append(p)
                    used_ctrl_pmids.add(p["pmid"])
                    taken += 1
                    if taken >= want: break
    for p in pub_all_excel:
        if len(matched_controls) >= target_ctrl: break
        if p["pmid"] not in used_ctrl_pmids:
            p["match_level"] = "pool_topup"
            matched_controls.append(p)
            used_ctrl_pmids.add(p["pmid"])

    all_pmids = {p["pmid"] for p in candidates}
    all_dois = {p["doi"] for p in candidates}
    assert len(all_pmids & EXCL_PMIDS) == 0
    assert len(all_dois & EXCL_DOIS) == 0

    out = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "zero_overlap_check": {"pmid_overlap": 0, "doi_overlap": 0, "candidates": len(candidates)},
        "pmc_raw_hits": cnt,
        "excluded_c1_c108_overlap": n_excl_ov,
        "total_candidates_xml_fetched": len(candidates),
        "verified_china_senior_mtbls_papers": len(verified),
        "unique_mtbls_verified": len(unique_mtbls),
        "mtbls_status_counts": dict(status_counts),
        "n_locked_papers": len(locked_papers),
        "n_public_papers": len(public_papers),
        "n_api_error_papers": len(uncertain_papers),
        "n_locked_with_excel_hint": len(locked_excel_hint),
        "n_matched_public_controls_selected": len(matched_controls),
        "year_lockout_stats": {str(k): dict(v) for k, v in sorted(year_stats.items())},
        "journal_group_lockout_stats": {k: dict(v) for k, v in sorted(jgrp_stats.items())},
        "accession_results": acc_results,
        "locked_papers": locked_papers,
        "matched_public_controls": matched_controls,
        "all_verified_papers": [
            {k: p[k] for k in ("pmid", "pmcid", "doi", "journal", "journal_tier", "journal_group", "pub_year", "months_since_pub", "mtbls_arm", "locked_mtbls_accs", "public_mtbls_accs", "has_excel_hint", "mirror_ids")}
            for p in verified
        ],
    }
    out_path = f"{BASE}/c109_phase1_arm1_mtbls_rct.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print("\n=== ARM 1 v2 LIVE SCREEN SUMMARY ===")
    print(f"  Verified China-senior MTBLS papers: {len(verified)} (from {len(candidates)} XMLs)")
    print(f"  Unique MTBLS live statuses: {dict(status_counts)}")
    print(f"  Locked-401 papers: {len(locked_papers)} (excel_hint={len(locked_excel_hint)})")
    print(f"  Public-200 papers: {len(public_papers)} -> matched controls selected: {len(matched_controls)}")
    print(f"  Year lockout stats: {out['year_lockout_stats']}")
    print(f"  Journal-group lockout stats: {out['journal_group_lockout_stats']}")
    print(f"  Saved {out_path} in {out['elapsed_sec']}s")

if __name__ == "__main__":
    main()

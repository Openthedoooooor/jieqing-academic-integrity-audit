#!/usr/bin/env python3
"""
Cluster C82 Phase 1B (R2): Live Omics Repository Lockout Sweep Wave-2 (2024-2025 High-Impact Chinese OA Papers).
Uses blazing-fast NCBI PMC E-utilities (db=pmc esearch + batched efetch JATS XML) directly on R2!
- Samples 250-300 strictly non-overlapping 2024-2025 (>=12 months post-publication as of 2026-12-15)
  Chinese-affiliated flagship OA papers (Nature, Nat Med, Nat Cell Biol, Nat Metab, Nat Immunol, Nat Commun, Adv Sci)
  stratified across omics repositories (MetaboLights MTBLS, ProteomeXchange/PRIDE PXD, GEO GSE, SRA PRJNA, GSA CRA/HRA).
- Extracts Data-Availability / author-generated accessions (strictly excluding third-party cited public cohorts).
- Runs LIVE official API verification (MetaboLights REST, PRIDE v2 + ProteomeXchange Central, NCBI GEO acc.cgi,
  NCBI E-utilities BioProject/SRA + ENA Portal, CNCB GSA/GSA-Human) to identify TRUE >12-month hard lockouts.
"""
import concurrent.futures
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone

BASE = "/home/auditor/10T3/paper_audit/cluster_C82_lifeomics_zju_omics_w2"
XML_DIR = f"{BASE}/hubB_xml"
os.makedirs(XML_DIR, exist_ok=True)

REG = json.load(open(f"{BASE}/c82_exclusion_registry.json"))
EXCL_PMIDS = set(REG["excluded_pmids"])
EXCL_DOIS = set(REG["excluded_dois"])

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "PaperAuditC82OmicsW2/1.0 (mailto:audit@research.local)"}
AUDIT_DATE = datetime(2026, 12, 15, tzinfo=timezone.utc)

JOURNALS_PMC = (
    '("Nature"[Journal] OR "Nat Med"[Journal] OR "Nat Cell Biol"[Journal] '
    'OR "Nat Metab"[Journal] OR "Nat Immunol"[Journal] '
    'OR "Nat Commun"[Journal] OR "Adv Sci (Weinh)"[Journal])'
)

# Stratified PMC full-text queries across the 5 omics repository ecosystems
STRATA = [
    ("MTBLS", '("MetaboLights"[Text Word] OR "MTBLS"[Text Word])', 70),
    ("PXD",   '("ProteomeXchange"[Text Word] OR "PRIDE"[Text Word])', 60),
    ("GSE",   '"Gene Expression Omnibus"[Text Word]', 60),
    ("PRJNA", '("Sequence Read Archive"[Text Word] OR "BioProject"[Text Word])', 55),
    ("CRA",   '("Genome Sequence Archive"[Text Word] OR "CNCB-NGDC"[Text Word])', 45),
]

RE_ACC = re.compile(r"\b(MTBLS\d{3,6}|PXD\d{6}|GSE\d{5,7}|PRJNA\d{5,8}|CRA\d{6}|HRA\d{6})\b")

POS_DEPOSIT_RE = re.compile(
    r"(?:deposited|submitted|uploaded|archived|stored|available\s+(?:in|at|via|under)|accessible\s+(?:in|at|via)|"
    r"generated\s+in\s+this\s+study|raw\s+(?:sequencing|data|reads|mass\s+spectrometry|metabolomics|RNA-seq)|"
    r"data\s+availability|accession\s+(?:code|number|id)|under\s+(?:the\s+)?accession|"
    r"project\s+(?:accession|number|id)|proteomexchange|metabolights|ncbi\s+geo|gene\s+expression\s+omnibus|"
    r"sequence\s+read\s+archive|genome\s+sequence\s+archive|iprox)",
    re.I,
)
NEG_THIRDPARTY_RE = re.compile(
    r"(?:previously\s+published|published\s+(?:study|studies|data|dataset|cohort)|"
    r"downloaded\s+from|obtained\s+from|retrieved\s+from|acquired\s+from|re-?analy[sz]ed|"
    r"publicly\s+available\s+(?:dataset|cohort|scRNA|RNA-seq|data)\s+from|"
    r"external\s+validation|validation\s+cohort|TCGA|GTEx|et\s+al\.?\s*\(\d{4}\)|"
    r"from\s+ref\.|reported\s+by|prior\s+study|previous\s+work|collected\s+from)",
    re.I,
)


def http_get_raw(url, timeout=22, retries=6):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < retries - 1:
                time.sleep(2.2 * (i + 1))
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
            time.sleep(1.5 * (i + 1))


def pmc_esearch(term, retmax=220):
    q = urllib.parse.urlencode({"db": "pmc", "term": term, "retmax": retmax, "retmode": "json"})
    st, txt = http_get_raw(f"{EUTILS}/esearch.fcgi?{q}", timeout=25)
    time.sleep(0.85)
    if st != 200:
        return 0, []
    res = json.loads(txt).get("esearchresult", {})
    return int(res.get("count", 0)), res.get("idlist", [])


def pmc_esummary(pmc_ids):
    rows = []
    for i in range(0, len(pmc_ids), 100):
        batch = pmc_ids[i:i+100]
        q = urllib.parse.urlencode({"db": "pmc", "id": ",".join(batch), "retmode": "json"})
        st, txt = http_get_raw(f"{EUTILS}/esummary.fcgi?{q}", timeout=30)
        time.sleep(0.4)
        if st != 200:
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
            # Parse epubdate or pubdate
            pdate = (item.get("epubdate") or item.get("pubdate") or "").strip()
            dt = None
            for fmt in ("%Y %b %d", "%Y %b", "%Y-%m-%d", "%Y"):
                try:
                    dt = datetime.strptime(pdate[:11].strip(), fmt).replace(tzinfo=timezone.utc)
                    break
                except Exception:
                    pass
            if not dt:
                m = re.search(r"(202[45])\s+([A-Za-z]{3})\s+(\d{1,2})", pdate)
                if m:
                    try:
                        dt = datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%Y %b %d").replace(tzinfo=timezone.utc)
                    except Exception:
                        pass
            if not dt:
                continue
            months_old = (AUDIT_DATE - dt).days / 30.4375
            rows.append({
                "pmc_num": str(pid),
                "pmcid": pmcid,
                "pmid": pmid,
                "doi": doi,
                "journal": item.get("fulljournalname") or item.get("source") or "",
                "pub_date_raw": pdate,
                "first_pub_date": dt.strftime("%Y-%m-%d"),
                "pub_year": dt.year,
                "months_since_pub": round(months_old, 1),
                "title": item.get("title", ""),
            })
    return rows


def fetch_pmc_xml_batch(papers):
    """Batch-fetch JATS XML directly from NCBI PMC (15 articles per HTTP call -> blazing fast!)."""
    by_num = {p["pmc_num"]: p for p in papers}
    # Check already cached XMLs
    need = []
    for p in papers:
        out_xml = f"{XML_DIR}/{p['pmid']}_{p['pmcid']}.xml"
        if not (os.path.exists(out_xml) and os.path.getsize(out_xml) > 500):
            need.append(p["pmc_num"])
    print(f"  Fetching {len(need)} XMLs from NCBI PMC in batches of 15...")
    for i in range(0, len(need), 15):
        batch = need[i:i+15]
        url = f"{EUTILS}/efetch.fcgi?db=pmc&id={','.join(batch)}&retmode=xml"
        st, txt = http_get_raw(url, timeout=45, retries=3)
        time.sleep(0.45)
        if st != 200 or "<article" not in txt:
            continue
        # Split into individual <article ...>...</article> blocks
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
        return {**paper, "xml_ok": False, "china_senior_verified": False, "author_accessions": []}
    xml_txt = open(out_xml, encoding="utf-8", errors="ignore").read()

    # Check article type (exclude reviews/corrections)
    m_type = re.search(r'<article[^>]*article-type=["\']([^"\']+)["\']', xml_txt)
    art_type = m_type.group(1).lower() if m_type else ""
    if any(b in art_type for b in ("review", "correction", "erratum", "retraction", "editorial", "letter")):
        return {**paper, "xml_ok": True, "article_type": art_type, "china_senior_verified": False, "author_accessions": []}

    # Verify Chinese affiliation & extract last author name
    aff_texts = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip() for m in re.finditer(r"<aff\b[^>]*>.*?</aff>", xml_txt, re.S)]
    corresp_texts = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip() for m in re.finditer(r"<corresp\b[^>]*>.*?</corresp>", xml_txt, re.S)]
    contribs = re.findall(r'<contrib[^>]*contrib-type=["\']author["\'][^>]*>.*?</contrib>', xml_txt, re.S)
    last_author = ""
    if contribs:
        lc = contribs[-1]
        sn = re.search(r"<surname>([^<]+)</surname>", lc)
        gn = re.search(r"<given-names>([^<]+)</given-names>", lc)
        last_author = f"{gn.group(1) if gn else ''} {sn.group(1) if sn else ''}".strip()

    # Verify China affiliation in corresp or last affs
    cn_blob = " ".join(corresp_texts + aff_texts[-3:]).lower()
    china_ok = any(k in cn_blob for k in ("china", ".cn", "beijing", "shanghai", "guangzhou", "wuhan", "hangzhou", "nanjing", "chengdu", "shenzhen", "hefei", "xian", "xi'an", "jinan", "changsha", "harbin", "tianjin", "chongqing", "fuzhou", "xiamen", "kunming", "suzhou", "shenyang"))

    # Extract Data Availability blocks first
    da_blocks = []
    for pat in [
        r"<notes[^>]*>.*?</notes>",
        r'<sec[^>]*sec-type=["\']data-availability["\'][^>]*>.*?</sec>',
        r"<sec[^>]*>\s*<title[^>]*>[^<]*(?:Data\s+availab|Accession|Data\s+deposit|Reporting\s+summary)[^<]*</title>.*?</sec>",
    ]:
        for m in re.finditer(pat, xml_txt, re.S | re.I):
            da_blocks.append(m.group(0))

    da_clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", " ".join(da_blocks)))
    ref_idx = xml_txt.lower().find("<ref-list")
    body_xml = xml_txt[:ref_idx] if ref_idx > 0 else xml_txt
    body_clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_xml))

    acc_info = {}
    for src_name, text_blk in [("data_availability", da_clean), ("body_text", body_clean)]:
        for m in RE_ACC.finditer(text_blk):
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

    author_accs = [v for v in acc_info.values() if v["pos_deposit"] and not v["neg_thirdparty"]]
    if len(author_accs) > 8:
        author_accs = [v for v in author_accs if v["source_section"] == "data_availability"][:8]

    return {
        **paper,
        "xml_ok": True,
        "xml_path": out_xml,
        "article_type": art_type,
        "last_author": last_author,
        "corresp": " | ".join(corresp_texts)[:260],
        "china_senior_verified": china_ok,
        "author_accessions": author_accs,
        "all_accessions_count": len(acc_info),
    }


def check_accession_live(acc):
    checked = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if acc.startswith("MTBLS"):
        st, body = http_get_raw(f"https://www.ebi.ac.uk/metabolights/ws/studies/{acc}", timeout=18)
        if st in (401, 403):
            return {"accession": acc, "repo": "METABOLIGHTS", "status": "LOCKED_PRIVATE", "http": st, "detail": f"HTTP {st} private/locked", "checked": checked}
        elif st == 404:
            return {"accession": acc, "repo": "METABOLIGHTS", "status": "NOT_FOUND_404", "http": st, "detail": "HTTP 404 not found", "checked": checked}
        elif st == 200:
            if '"status":"Private"' in body or '"status": "Private"' in body:
                return {"accession": acc, "repo": "METABOLIGHTS", "status": "LOCKED_PRIVATE", "http": st, "detail": "JSON status=Private", "checked": checked}
            return {"accession": acc, "repo": "METABOLIGHTS", "status": "PUBLIC", "http": st, "detail": "HTTP 200 public", "checked": checked}
        return {"accession": acc, "repo": "METABOLIGHTS", "status": "API_ERROR", "http": st, "detail": body[:120], "checked": checked}

    if acc.startswith("PXD"):
        # Check BOTH ProteomeXchange Central (covers PRIDE, iProX, MassIVE, jPOST!) AND PRIDE v2!
        st2, b2 = http_get_raw(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=JSON", timeout=18)
        if st2 == 200 and ('"identifiers"' in b2 or '"title"' in b2) and "not yet" not in b2.lower() and "does not exist" not in b2.lower():
            return {"accession": acc, "repo": "PROTEOMEXCHANGE", "status": "PUBLIC", "http": 200, "detail": "ProteomeXchange Central public", "checked": checked}
        st1, b1 = http_get_raw(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}", timeout=18)
        if st1 == 200 and acc in b1:
            return {"accession": acc, "repo": "PRIDE", "status": "PUBLIC", "http": 200, "detail": "PRIDE v2 HTTP 200 public", "checked": checked}
        if st1 == 404 and (st2 in (404, 400, 200) and ("does not exist" in b2.lower() or "not yet" in b2.lower() or "unable to" in b2.lower() or "error" in b2[:200].lower() or len(b2) < 120)):
            return {"accession": acc, "repo": "PRIDE_PX", "status": "UNRELEASED_404", "http": st1, "detail": f"PX={st2} ({b2[:80]}); PRIDE={st1}", "checked": checked}
        return {"accession": acc, "repo": "PRIDE_PX", "status": "API_UNCERTAIN", "http": st2, "detail": f"PX={st2} ({b2[:80]}); PRIDE={st1}", "checked": checked}

    if acc.startswith("GSE"):
        st, body = http_get_raw(f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&form=text&view=quick", timeout=18)
        if st == 200:
            if "Could not find a public or private accession" in body:
                return {"accession": acc, "repo": "GEO", "status": "NOT_FOUND_404", "http": 200, "detail": "GEO accession does not exist", "checked": checked}
            m_priv = re.search(r"!Series_status\s*=\s*(Private[^\r\n]*)", body, re.I)
            if m_priv or ("is currently private" in body.lower()):
                det = m_priv.group(1).strip() if m_priv else "Currently private"
                return {"accession": acc, "repo": "GEO", "status": "LOCKED_PRIVATE", "http": 200, "detail": det[:120], "checked": checked}
            if "!Series_status = Public" in body or "!Series_title" in body:
                return {"accession": acc, "repo": "GEO", "status": "PUBLIC", "http": 200, "detail": "GEO public", "checked": checked}
        return {"accession": acc, "repo": "GEO", "status": "API_ERROR", "http": st, "detail": body[:120], "checked": checked}

    if acc.startswith("PRJNA"):
        st1, b1 = http_get_raw(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term={acc}[PRJA]&retmode=json", timeout=18)
        bp_cnt = -1
        if st1 == 200:
            try:
                bp_cnt = int(json.loads(b1).get("esearchresult", {}).get("count", 0))
            except Exception:
                bp_cnt = -1
        if bp_cnt == 0:
            # Double check ENA just in case
            st2, b2 = http_get_raw(f"https://www.ebi.ac.uk/ena/portal/api/filereport?accession={acc}&result=read_run&fields=run_accession&limit=5", timeout=15)
            ena_runs = [ln for ln in b2.splitlines()[1:] if ln.strip()] if st2 == 200 else []
            if ena_runs:
                return {"accession": acc, "repo": "NCBI_SRA", "status": "PUBLIC", "http": 200, "detail": f"ENA public ({len(ena_runs)}+ runs)", "checked": checked}
            return {"accession": acc, "repo": "NCBI_SRA", "status": "UNRELEASED_404", "http": st1, "detail": "NCBI BioProject count=0 & ENA=0 runs", "checked": checked}
        if bp_cnt > 0:
            st_sra, b_sra = http_get_raw(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term={acc}[BioProject]&retmode=json", timeout=18)
            sra_cnt = 0
            if st_sra == 200:
                try:
                    sra_cnt = int(json.loads(b_sra).get("esearchresult", {}).get("count", 0))
                except Exception:
                    pass
            if sra_cnt > 0:
                return {"accession": acc, "repo": "NCBI_SRA", "status": "PUBLIC", "http": 200, "detail": f"NCBI SRA public ({sra_cnt} runs)", "checked": checked}
            return {"accession": acc, "repo": "NCBI_SRA", "status": "EMPTY_SHELL_OR_ASSEMBLY", "http": 200, "detail": f"BioProject exists (cnt={bp_cnt}) but 0 SRA runs", "checked": checked}
        return {"accession": acc, "repo": "NCBI_SRA", "status": "API_ERROR", "http": st1, "detail": b1[:120], "checked": checked}

    if acc.startswith("CRA"):
        st, body = http_get_raw(f"https://ngdc.cncb.ac.cn/gsa/browse/{acc}", timeout=18)
        if st == 200:
            bl = body.lower()
            if "not been released" in bl or "not released" in bl or "is private" in bl or "does not exist" in bl or "no data found" in bl:
                return {"accession": acc, "repo": "GSA", "status": "LOCKED_PRIVATE", "http": 200, "detail": "GSA page indicates private/unreleased", "checked": checked}
            if "crr" in bl or "crx" in bl or "bioproject" in bl:
                return {"accession": acc, "repo": "GSA", "status": "PUBLIC", "http": 200, "detail": "GSA browse public", "checked": checked}
            return {"accession": acc, "repo": "GSA", "status": "API_UNCERTAIN", "http": 200, "detail": body[:120], "checked": checked}
        elif st in (401, 403, 404):
            return {"accession": acc, "repo": "GSA", "status": "UNRELEASED_404", "http": st, "detail": f"GSA HTTP {st}", "checked": checked}
        return {"accession": acc, "repo": "GSA", "status": "API_ERROR", "http": st, "detail": body[:120], "checked": checked}

    if acc.startswith("HRA"):
        st, body = http_get_raw(f"https://ngdc.cncb.ac.cn/gsa-human/browse/{acc}", timeout=18)
        if st == 200:
            bl = body.lower()
            if "does not exist" in bl or "no study" in bl or "not found" in bl:
                return {"accession": acc, "repo": "GSA_HUMAN", "status": "NOT_FOUND_404", "http": 200, "detail": "GSA-Human accession does not exist", "checked": checked}
            if "not released" in bl or "unreleased" in bl:
                return {"accession": acc, "repo": "GSA_HUMAN", "status": "LOCKED_PRIVATE", "http": 200, "detail": "GSA-Human study unreleased", "checked": checked}
            return {"accession": acc, "repo": "GSA_HUMAN", "status": "CONTROLLED_ACCESS_EXISTS", "http": 200, "detail": "GSA-Human controlled-access exists (normal)", "checked": checked}
        return {"accession": acc, "repo": "GSA_HUMAN", "status": "API_ERROR", "http": st, "detail": body[:120], "checked": checked}

    return {"accession": acc, "repo": "OTHER", "status": "SKIPPED", "http": 0, "detail": "", "checked": checked}


def main():
    t0 = time.time()
    print("=== Hub C82-B: Sampling ~280 non-overlapping 2024-2025 (>=12m) Chinese flagship OA papers via NCBI PMC ===")
    seen_pmids, seen_dois, seen_pmcs = set(), set(), set()
    selected = []

    for sname, sq, target_n in STRATA:
        term = f'{JOURNALS_PMC} AND "China"[Affiliation] AND 2024/01/01:2025/12/15[PDAT] AND {sq}'
        tot_cnt, pmc_ids = pmc_esearch(term, retmax=220)
        # Filter out already-seen PMCs before esummary
        fresh_ids = [x for x in pmc_ids if x not in seen_pmcs]
        summaries = pmc_esummary(fresh_ids[:180])
        picked = []
        for s in summaries:
            if not s["pmid"] or not s["doi"]:
                continue
            if s["months_since_pub"] < 12.0:
                continue
            if s["pmid"] in EXCL_PMIDS or s["doi"] in EXCL_DOIS:
                continue
            if s["pmid"] in seen_pmids or s["doi"] in seen_dois:
                continue
            seen_pmids.add(s["pmid"])
            seen_dois.add(s["doi"])
            seen_pmcs.add(s["pmc_num"])
            s["stratum"] = sname
            picked.append(s)
            if len(picked) >= target_n:
                break
        selected.extend(picked)
        print(f"  Stratum {sname:6s}: PMC hits={tot_cnt:5d}, esummarized={len(summaries):3d}, picked_new_>=12m={len(picked):3d}")

    print(f"Total selected non-overlapping >=12m candidate papers: {len(selected)}")
    ov_p = sum(1 for p in selected if p["pmid"] in EXCL_PMIDS)
    ov_d = sum(1 for p in selected if p["doi"] in EXCL_DOIS)
    assert ov_p == 0 and ov_d == 0, f"Overlap violation: p={ov_p}, d={ov_d}"

    print("\n=== Batch-fetching OA JATS XMLs directly from NCBI PMC ===")
    fetch_pmc_xml_batch(selected)

    print("=== Parsing XMLs for Chinese senior affiliation & author-generated accessions ===")
    parsed = [parse_xml_for_paper(p) for p in selected]
    valid_cn = [p for p in parsed if p["xml_ok"] and p["china_senior_verified"] and p["author_accessions"]]
    unique_accs = sorted({a["accession"] for p in valid_cn for a in p["author_accessions"]})
    print(f"XML ok={sum(1 for p in parsed if p['xml_ok'])}/{len(selected)} | Verified China-senior + author-generated accs={len(valid_cn)} | Unique accessions={len(unique_accs)}")

    print("\n=== Running LIVE official API verification on all unique author-generated accessions ===")
    acc_cache = {}
    def verify_one(acc):
        res = check_accession_live(acc)
        time.sleep(0.2)
        return acc, res

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for acc, res in ex.map(verify_one, unique_accs):
            acc_cache[acc] = res

    status_counts = Counter(v["status"] for v in acc_cache.values())
    repo_status = Counter((v["repo"], v["status"]) for v in acc_cache.values())
    print("Live accession verification summary:", dict(status_counts))
    for (rep, st), cnt in sorted(repo_status.items()):
        print(f"  {rep:16s} | {st:26s} : {cnt}")

    HARD_LOCKOUT = {"LOCKED_PRIVATE", "NOT_FOUND_404", "UNRELEASED_404"}
    lockout_candidates = []
    for p in valid_cn:
        p["live_checks"] = []
        p_locked = []
        for a in p["author_accessions"]:
            chk = acc_cache.get(a["accession"], {})
            merged = {**a, **chk}
            p["live_checks"].append(merged)
            if chk.get("status") in HARD_LOCKOUT:
                p_locked.append(merged)
        p["n_hard_lockouts"] = len(p_locked)
        if p_locked:
            lockout_candidates.append(p)

    print(f"\n=== CANDIDATE >=12m HARD LOCKOUT PAPERS: {len(lockout_candidates)} / {len(valid_cn)} ===")
    for p in sorted(lockout_candidates, key=lambda x: -x["months_since_pub"]):
        locks = [(x["accession"], x["repo"], x["status"], x["detail"]) for x in p["live_checks"] if x["status"] in HARD_LOCKOUT]
        print(f"  PMID={p['pmid']} | {p['first_pub_date']} ({p['months_since_pub']}m) | {p['journal']} | {p['last_author']} | {locks}")

    out = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 2),
        "zero_overlap_check": {"pmid_overlap": ov_p, "doi_overlap": ov_d},
        "total_sampled_papers": len(selected),
        "xml_downloaded": sum(1 for p in parsed if p["xml_ok"]),
        "papers_china_senior_with_author_accessions": len(valid_cn),
        "unique_accessions_verified": len(unique_accs),
        "status_counts": dict(status_counts),
        "repo_status_counts": {f"{k[0]}::{k[1]}": v for k, v in sorted(repo_status.items())},
        "n_hard_lockout_candidate_papers": len(lockout_candidates),
        "accession_results": acc_cache,
        "papers": parsed,
        "lockout_candidate_pmids": [p["pmid"] for p in lockout_candidates],
    }
    with open(f"{BASE}/c82_phase1_hubB_omics_w2.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\nSAVED c82_phase1_hubB_omics_w2.json in {out['elapsed_sec']}s")


if __name__ == "__main__":
    main()

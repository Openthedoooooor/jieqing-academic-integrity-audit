#!/usr/bin/env python3
"""
01_discover_c110_cohorts.py
Discovers & strictly deduplicates:
- Arm 1A: Wave-4 eLife (2022-2026, Mainland China senior author)
- Arm 1B: Wave-4 EMBO Press (EMBO J / EMBO Rep / EMBO Mol Med, 2022-2026, Mainland China senior author)
- Arm 1C: US/EU Top-6 External Non-Nature Control (JCI, PLOS Biol, eLife/EMBO; Harvard/MIT/Stanford/Oxford/Cambridge/Max Planck; ZERO China senior)
- Arm 2:  4 Ring-1 Hubs (Baoxue Ge, Qifeng Yang, Daifeng Cheng/Yongyue Lu, Bin Li [strict SJTU Immunology disambiguation])
Checks Retraction Watch SQLite & PubMed Errata/Retraction/EoC records + strict 0% overlap against 32,054 global exclusions.
"""
import os, re, json, time, sqlite3
import urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C110_elife_embo_w4_ge_yang"
META = BASE / "metadata"

excl_data = json.loads((META / "global_exclusions.json").read_text(encoding="utf-8"))
EXCL_PMC = set(excl_data["excl_pmcids"])
EXCL_PMID = set(excl_data["excl_pmids"])
EXCL_DOI = set(excl_data["excl_dois"])
print(f"Loaded exclusions: PMC={len(EXCL_PMC)}, PMID={len(EXCL_PMID)}, DOI={len(EXCL_DOI)}", flush=True)

# Locate retraction_watch.sqlite anywhere under ROOT
rw_paths = list(ROOT.rglob("retraction_watch*.sqlite*")) + list(ROOT.rglob("*retraction*.db"))
RW_PMIDS = set()
RW_DOIS = set()
RW_MAP = {}
if rw_paths:
    rw_db = rw_paths[0]
    print(f"Found RW DB: {rw_db}", flush=True)
    con = sqlite3.connect(f"file:{rw_db}?mode=ro", uri=True)
    cur = con.cursor()
    tbl = cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchone()[0]
    cols = [r[1] for r in cur.execute(f"PRAGMA table_info({tbl})").fetchall()]
    print(f"RW table={tbl}, cols={cols}", flush=True)
    pmid_col = next((c for c in cols if ("pmid" in c.lower() or "pubmed" in c.lower()) and "orig" in c.lower()), None) or next((c for c in cols if "pmid" in c.lower() or "pubmed" in c.lower()), None)
    doi_col = next((c for c in cols if "doi" in c.lower() and "orig" in c.lower()), None) or next((c for c in cols if "doi" in c.lower()), None)
    nat_col = next((c for c in cols if "nature" in c.lower() or "type" in c.lower()), cols[0])
    reas_col = next((c for c in cols if "reason" in c.lower()), cols[0])
    sel_pmid = f'"{pmid_col}"' if pmid_col else "NULL"
    sel_doi = f'"{doi_col}"' if doi_col else "NULL"
    sel_nat = f'"{nat_col}"' if nat_col else "NULL"
    sel_reas = f'"{reas_col}"' if reas_col else "NULL"
    for row in cur.execute(f'SELECT {sel_pmid}, {sel_doi}, {sel_nat}, {sel_reas} FROM "{tbl}"').fetchall():
        p, d, nat, reas = row
        if p:
            ps = str(p).strip().split(".")[0]
            if ps.isdigit() and ps != "0":
                RW_PMIDS.add(ps)
                RW_MAP[ps] = {"nature": nat, "reason": reas}
        if d:
            ds = str(d).strip().lower()
            if ds and ds != "unavailable":
                RW_DOIS.add(ds)
                RW_MAP[ds] = {"nature": nat, "reason": reas}
    con.close()
    print(f"Loaded RW index: PMIDs={len(RW_PMIDS)}, DOIs={len(RW_DOIS)}", flush=True)
else:
    print("WARNING: No retraction_watch sqlite found under ROOT!", flush=True)

def http_get(url, retries=4, sleep_s=0.65):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "AcademicAuditC110/1.0"})
            with urllib.request.urlopen(req, timeout=35) as resp:
                txt = resp.read().decode("utf-8", errors="replace")
            time.sleep(sleep_s)
            if txt and "<ERROR>" not in txt[:300]:
                return txt
        except Exception as e:
            time.sleep(1.5 * (attempt + 1))
    return ""

def esearch_pubmed(term, retmax=800):
    q = urllib.parse.quote(term)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retmax={retmax}&sort=pub+date&retmode=json"
    txt = http_get(url)
    if not txt:
        return [], 0
    try:
        j = json.loads(txt)
        return j["esearchresult"].get("idlist", []), int(j["esearchresult"].get("count", 0))
    except Exception:
        return [], 0

def efetch_pubmed_batch(pmids, batch_size=120):
    records = []
    for i in range(0, len(pmids), batch_size):
        chunk = pmids[i:i+batch_size]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(chunk)}&retmode=xml"
        xml_txt = http_get(url, sleep_s=0.7)
        if not xml_txt or "<PubmedArticle" not in xml_txt:
            # Retry smaller chunks
            for sub in range(0, len(chunk), 30):
                sc = chunk[sub:sub+30]
                xml_txt = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(sc)}&retmode=xml", sleep_s=0.8)
                if xml_txt and "<PubmedArticle" in xml_txt:
                    records.extend(parse_pubmed_xml(xml_txt))
            continue
        records.extend(parse_pubmed_xml(xml_txt))
    return records

def parse_pubmed_xml(xml_txt):
    out = []
    try:
        root = ET.fromstring(xml_txt)
    except Exception:
        return out
    for art in root.findall(".//PubmedArticle"):
        pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
        if not pmid:
            continue
        ptypes = [(pt.text or "").strip().lower() for pt in art.findall(".//PublicationTypeList/PublicationType")]
        # Skip pure Erratum/Correction/Comment/Editorial/News/Letter/Review articles when indexing research articles
        skip_types = {"published erratum", "retraction of publication", "retracted publication",
                      "comment", "editorial", "news", "letter", "review", "preprint"}
        is_non_research = any(t in skip_types for t in ptypes)
        title = " ".join("".join(art.find(".//ArticleTitle").itertext()).split()) if art.find(".//ArticleTitle") is not None else ""
        if title.lower().startswith(("author correction:", "publisher correction:", "corrigendum:", "erratum:", "retraction note:")):
            is_non_research = True
        journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
        yr = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
        year = int(yr) if yr.isdigit() else 0
        doi = ""; pmcid = ""
        for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "doi":
                doi = (aid.text or "").strip()
            elif aid.attrib.get("IdType") == "pmc":
                pmcid = (aid.text or "").strip()
        authors = []
        for au in art.findall(".//AuthorList/Author"):
            ln = (au.findtext("LastName") or "").strip()
            fn = (au.findtext("ForeName") or "").strip()
            name = f"{fn} {ln}".strip()
            affs = [" ".join("".join(a.itertext()).split()) for a in au.findall("AffiliationInfo/Affiliation")]
            if name:
                authors.append({"name": name, "affs": affs})
        grants = [(g.findtext("GrantID") or "").strip() for g in art.findall(".//GrantList/Grant") if g.findtext("GrantID")]
        cc = []
        for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            rt = c.attrib.get("RefType", "")
            if any(k in rt.lower() for k in ["errat", "retract", "concern", "corrig", "update"]):
                cc.append({"type": rt, "pmid": (c.findtext("PMID") or "").strip(), "source": (c.findtext("RefSource") or "").strip()})
        in_rw = (pmid in RW_PMIDS) or (doi.lower() in RW_DOIS if doi else False)
        rw_detail = RW_MAP.get(pmid) or (RW_MAP.get(doi.lower()) if doi else None)
        out.append({
            "pmid": pmid, "pmcid": pmcid, "doi": doi, "journal": journal, "year": year,
            "title": title, "authors": authors, "grants": grants,
            "ptypes": ptypes, "is_non_research": is_non_research,
            "errata": cc, "in_rw": in_rw, "rw_detail": rw_detail,
        })
    return out

def is_excluded(rec):
    if rec["pmid"] in EXCL_PMID: return True
    if rec["pmcid"] and rec["pmcid"] in EXCL_PMC: return True
    if rec["doi"] and rec["doi"].lower() in EXCL_DOI: return True
    return False

HK_TW_MO = ["hong kong", "taiwan", "taipei", "macau", "macao", "kaohsiung", "taichung", "tainan"]
MAINLAND_CN_HINTS = ["china", "beijing", "shanghai", "guangzhou", "shenzhen", "wuhan", "hangzhou",
                     "nanjing", "chengdu", "xian", "xi'an", "jinan", "hefei", "changsha", "tianjin",
                     "chongqing", "harbin", "kunming", "xiamen", "fuzhou", "suzhou", "dalian",
                     "shenyang", "changchun", "lanzhou", "zhengzhou", "nanchang", "qingdao", "ningbo"]

def is_mainland_china_aff(aff_str):
    s = aff_str.lower()
    if not s: return False
    if any(k in s for k in HK_TW_MO):
        # Only reject if it's purely HK/TW/MO and not also mainland
        if not any(city in s for city in MAINLAND_CN_HINTS[1:]):
            return False
    return any(k in s for k in MAINLAND_CN_HINTS)

def is_mainland_china_senior(rec):
    aus = rec["authors"]
    if not aus: return False
    last_affs = " | ".join(aus[-1]["affs"])
    if not last_affs and len(aus) >= 2:
        last_affs = " | ".join(aus[-2]["affs"])
    return is_mainland_china_aff(last_affs)

TOP6_INTL = ["harvard", "massachusetts institute of technology", "broad institute", "mit,", "mit ",
             "stanford", "university of oxford", "oxford,", "university of cambridge", "cambridge, uk",
             "cambridge, united kingdom", "max planck", "max-planck"]

def is_top6_intl_strict(rec):
    aus = rec["authors"]
    if not aus: return False
    # ZERO mainland China in last 3 authors AND prefer zero China in entire paper
    all_affs = " | ".join(a for au in aus for a in au["affs"]).lower()
    last_affs = " | ".join(aus[-1]["affs"]).lower()
    if any(k in last_affs for k in MAINLAND_CN_HINTS):
        return False
    if "china" in all_affs:
        return False
    return any(k in last_affs for k in TOP6_INTL)

# =========================================================
# ARM 1A: Wave-4 eLife (2022-2026, China-senior, strictly disjoint)
# =========================================================
print("\n=== ARM 1A: Discovering Wave-4 eLife (2022-2026, China-senior) ===", flush=True)
ids_elife, cnt_elife = esearch_pubmed('"Elife"[ta] AND China[ad] AND 2022:2026[dp] AND pmc[sb]', retmax=700)
print(f"  PubMed raw hits={cnt_elife}, fetched IDs={len(ids_elife)}", flush=True)
recs_elife = efetch_pubmed_batch(ids_elife[:500])
arm1_elife = []
for r in recs_elife:
    if r["is_non_research"] or r["in_rw"] or is_excluded(r): continue
    if not r["pmcid"]: continue
    if not is_mainland_china_senior(r): continue
    arm1_elife.append(r)
print(f"  Arm 1A eLife strictly disjoint Mainland-China-senior OA candidates: {len(arm1_elife)}", flush=True)

# =========================================================
# ARM 1B: Wave-4 EMBO Press (2022-2026, China-senior, strictly disjoint)
# =========================================================
print("\n=== ARM 1B: Discovering Wave-4 EMBO Press (2022-2026, China-senior) ===", flush=True)
ids_embo, cnt_embo = esearch_pubmed('("EMBO J"[ta] OR "EMBO Rep"[ta] OR "EMBO Mol Med"[ta]) AND China[ad] AND 2022:2026[dp]', retmax=700)
print(f"  PubMed raw hits={cnt_embo}, fetched IDs={len(ids_embo)}", flush=True)
recs_embo = efetch_pubmed_batch(ids_embo[:600])
arm1_embo = []
for r in recs_embo:
    if r["is_non_research"] or r["in_rw"] or is_excluded(r): continue
    if not is_mainland_china_senior(r): continue
    # Must have either PMCID or Springer Nature 2024+ EMBO DOI (10.1038/s44318|s44319|s44321)
    if not r["pmcid"] and not (r["doi"] and r["doi"].startswith("10.1038/s443")):
        continue
    arm1_embo.append(r)
print(f"  Arm 1B EMBO Press strictly disjoint Mainland-China-senior candidates: {len(arm1_embo)} (with PMCID: {sum(1 for x in arm1_embo if x['pmcid'])})", flush=True)

# =========================================================
# ARM 1C: US/EU Top-6 Non-Nature External Control (10 JCI + 10 PLOS Biol + 10 eLife/EMBO)
# =========================================================
print("\n=== ARM 1C: Discovering US/EU Top-6 External Non-Nature Controls ===", flush=True)
top6_q = '(Harvard[ad] OR "Massachusetts Institute of Technology"[ad] OR Stanford[ad] OR "University of Oxford"[ad] OR "University of Cambridge"[ad] OR "Max Planck"[ad]) NOT China[ad]'
arm1_ctrl = {"JCI": [], "PLOS_Biology": [], "eLife_EMBO": []}
ctrl_queries = [
    ("JCI", f'"J Clin Invest"[ta] AND {top6_q} AND 2022:2026[dp] AND pmc[sb]'),
    ("PLOS_Biology", f'"PLoS Biol"[ta] AND {top6_q} AND 2022:2026[dp] AND pmc[sb]'),
    ("eLife_EMBO", f'("Elife"[ta] OR "EMBO J"[ta] OR "EMBO Rep"[ta] OR "EMBO Mol Med"[ta]) AND {top6_q} AND 2022:2026[dp] AND pmc[sb]'),
]
for grp, q in ctrl_queries:
    ids_c, cnt_c = esearch_pubmed(q, retmax=160)
    print(f"  Ctrl {grp}: raw={cnt_c}, fetched={len(ids_c)}", flush=True)
    recs_c = efetch_pubmed_batch(ids_c[:120])
    for r in recs_c:
        if r["is_non_research"] or r["in_rw"] or is_excluded(r): continue
        if not r["pmcid"]: continue
        if not is_top6_intl_strict(r): continue
        arm1_ctrl[grp].append(r)
    print(f"  Ctrl {grp} strict Top-6 (ZERO China) candidates: {len(arm1_ctrl[grp])}", flush=True)

# =========================================================
# ARM 2: Four-Hub Ring-1 Escalations (Full Career / 2014-2026, Strict Disambiguation!)
# =========================================================
print("\n=== ARM 2: Discovering 4 Ring-1 Hub Bibliographies (Strict Disambiguation & Zero Overlap) ===", flush=True)

def match_hub_author(rec, target_last, target_first_prefix, aff_keywords):
    """Returns (matched_bool, is_senior_pos_bool, author_pos_str)."""
    aus = rec["authors"]
    n = len(aus)
    for idx, au in enumerate(aus):
        nl = au["name"].lower()
        parts = nl.split()
        if not parts: continue
        ln = parts[-1]
        fn = " ".join(parts[:-1])
        if ln == target_last.lower() and (fn.startswith(target_first_prefix.lower()) or fn.replace("-", "").replace(" ", "").startswith(target_first_prefix.lower().replace("-", "").replace(" ", ""))):
            aff_txt = " | ".join(au["affs"]).lower()
            # If author-specific aff missing, check paper-level affs cautiously
            if not aff_txt:
                aff_txt = " | ".join(a for a2 in aus for a in a2["affs"]).lower()
            if any(k in aff_txt for k in aff_keywords):
                is_sen = (idx >= n - 2) if n >= 3 else True
                return True, is_sen, f"{idx+1}/{n}"
    return False, False, ""

hub_defs = [
    ("C110_H1_BaoxueGe_Tongji",
     '"Ge, Baoxue"[au] OR ("Ge B"[au] AND ("Tongji"[ad] OR "Pulmonary"[ad] OR "Shanghai Institutes for Biological"[ad]))',
     [("ge", "baoxue", ["tongji", "pulmonary", "tuberculosis", "shanghai institutes for biological", "shanghai"]),
      ("ge", "b", ["tongji", "pulmonary", "tuberculosis", "shanghai institutes for biological"])]),
    ("C110_H2_QifengYang_QiluSDU",
     '"Yang, Qifeng"[au] OR ("Yang Q"[au] AND "Qilu"[ad] AND ("Shandong"[ad] OR "breast"[tiab]))',
     [("yang", "qifeng", ["qilu", "shandong", "breast"]),
      ("yang", "q", ["qilu", "breast surgery"])]),
    ("C110_H3_DaifengCheng_YongyueLu_SCAU",
     '("Cheng, Daifeng"[au] OR "Lu, Yongyue"[au]) AND ("South China Agricultural"[ad] OR "Bactrocera"[tiab] OR "Guangzhou"[ad])',
     [("cheng", "daifeng", ["south china agricultural", "entomology", "guangzhou"]),
      ("lu", "yongyue", ["south china agricultural", "entomology", "guangzhou"])]),
    ("C110_H4_BinLi_SJTU_Immuno",
     '"Li, Bin"[au] AND ("Shanghai Institute of Immunology"[ad] OR "Institut Pasteur of Shanghai"[ad] OR ("Shanghai Jiao Tong"[ad] AND ("FOXP3"[tiab] OR "Treg"[tiab] OR "regulatory T"[tiab] OR "Immunology"[ad])))',
     [("li", "bin", ["shanghai institute of immunology", "institut pasteur of shanghai", "key laboratory of molecular virology and immunology", "shanghai jiao tong university school of medicine"])]),
]

arm2_hubs = {}
for hub_id, query, matchers in hub_defs:
    ids_h, cnt_h = esearch_pubmed(query, retmax=500)
    print(f"  Hub {hub_id}: raw={cnt_h}, fetched={len(ids_h)}", flush=True)
    recs_h = efetch_pubmed_batch(ids_h[:400])
    kept = []
    skipped_excl = 0
    for r in recs_h:
        if r["is_non_research"]: continue
        if r["year"] < 2012: continue  # Focus on modern Source Data era (2012-2026)
        matched = False; is_sen = False; pos_str = ""
        for tl, tf, akws in matchers:
            m, s, p = match_hub_author(r, tl, tf, akws)
            if m:
                matched = True; is_sen = is_sen or s; pos_str = p
                break
        if not matched:
            continue
        if is_excluded(r):
            skipped_excl += 1
            continue
        r["hub_id"] = hub_id
        r["is_senior_pos"] = is_sen
        r["target_author_pos"] = pos_str
        kept.append(r)
    n_sen = sum(1 for x in kept if x["is_senior_pos"])
    n_pmc = sum(1 for x in kept if x["pmcid"])
    n_nat = sum(1 for x in kept if x["doi"] and x["doi"].startswith("10.1038/"))
    n_rw = sum(1 for x in kept if x["in_rw"])
    n_err = sum(len(x["errata"]) for x in kept)
    print(f"  -> {hub_id}: kept={len(kept)} (excluded_prior={skipped_excl}), senior={n_sen}, PMCID={n_pmc}, NatureDOI={n_nat}, RW={n_rw}, Errata={n_err}", flush=True)
    arm2_hubs[hub_id] = {
        "total_kept": len(kept), "excluded_prior": skipped_excl,
        "senior": n_sen, "pmcid": n_pmc, "nature_doi": n_nat, "rw": n_rw, "errata_records": n_err,
        "papers": kept
    }

# Deduplicate cross-arm (make sure Arm 1 and Arm 2 have ZERO overlap with each other!)
arm2_pmids = {p["pmid"] for h in arm2_hubs.values() for p in h["papers"]}
arm2_pmcids = {p["pmcid"] for h in arm2_hubs.values() for p in h["papers"] if p["pmcid"]}
arm1_elife = [r for r in arm1_elife if r["pmid"] not in arm2_pmids and r["pmcid"] not in arm2_pmcids]
arm1_embo = [r for r in arm1_embo if r["pmid"] not in arm2_pmids and r["pmcid"] not in arm2_pmcids]

# Save all discovered metadata cleanly
(META / "arm1_elife_candidates.json").write_text(json.dumps(arm1_elife, ensure_ascii=False), encoding="utf-8")
(META / "arm1_embo_candidates.json").write_text(json.dumps(arm1_embo, ensure_ascii=False), encoding="utf-8")
(META / "arm1_intl_ctrl_candidates.json").write_text(json.dumps(arm1_ctrl, ensure_ascii=False), encoding="utf-8")
(META / "arm2_hubs_papers.json").write_text(json.dumps(arm2_hubs, ensure_ascii=False), encoding="utf-8")
print("\nDONE 01_discover_c110_cohorts.py!", flush=True)

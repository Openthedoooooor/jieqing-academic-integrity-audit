#!/usr/bin/env python3
"""
01b_finish_arm1a_arm1c_and_rw.py
Fixes the two tiny Step-1 issues without redoing Arm 1B or Arm 2:
1) Properly loads Retraction Watch data table (skipping 'metadata' table) and stamps RW flags onto ALL Arm 1 & Arm 2 JSONs.
2) Discovers Arm 1A (eLife 2022-2026 China-senior, without invalid 'pmc[sb]') and Arm 1C (US/EU Top-6 External Non-Nature Control: JCI, PLOS Biology, eLife/EMBO).
"""
import json, time, sqlite3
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

# 1) Load REAL Retraction Watch table (skip 'metadata')
rw_db = ROOT / "text_citation" / "data" / "retraction_watch.sqlite"
RW_PMIDS = set()
RW_DOIS = set()
RW_MAP = {}
con = sqlite3.connect(f"file:{rw_db}?mode=ro", uri=True)
cur = con.cursor()
tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
print(f"RW tables: {tables}", flush=True)
data_tbl = next((t for t in tables if t.lower() != "metadata"), tables[0])
cols = [r[1] for r in cur.execute(f'PRAGMA table_info("{data_tbl}")').fetchall()]
print(f"Using RW table '{data_tbl}' cols={cols}", flush=True)
pmid_col = next((c for c in cols if ("pmid" in c.lower() or "pubmed" in c.lower()) and "orig" in c.lower()), None) or next((c for c in cols if "pmid" in c.lower() or "pubmed" in c.lower()), None)
doi_col = next((c for c in cols if "doi" in c.lower() and "orig" in c.lower()), None) or next((c for c in cols if "doi" in c.lower()), None)
nat_col = next((c for c in cols if "nature" in c.lower() or "type" in c.lower()), cols[0])
reas_col = next((c for c in cols if "reason" in c.lower()), cols[0])
sel = [f'"{c}"' if c else "NULL" for c in (pmid_col, doi_col, nat_col, reas_col)]
for p, d, nat, reas in cur.execute(f'SELECT {", ".join(sel)} FROM "{data_tbl}"').fetchall():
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
print(f"REAL RW index loaded: PMIDs={len(RW_PMIDS)}, DOIs={len(RW_DOIS)}", flush=True)

# Retroactively stamp RW onto Arm 1B and Arm 2!
arm2 = json.loads((META / "arm2_hubs_papers.json").read_text(encoding="utf-8"))
for hid, hobj in arm2.items():
    rw_cnt = 0
    for p in hobj["papers"]:
        in_rw = (p["pmid"] in RW_PMIDS) or (p["doi"].lower() in RW_DOIS if p.get("doi") else False)
        p["in_rw"] = in_rw
        if in_rw:
            p["rw_detail"] = RW_MAP.get(p["pmid"]) or RW_MAP.get(p["doi"].lower())
            rw_cnt += 1
            print(f"  [ARM2 RW HIT] {hid} PMID={p['pmid']} ({p['journal']} {p['year']}): {p['rw_detail']}", flush=True)
    hobj["rw"] = rw_cnt
(META / "arm2_hubs_papers.json").write_text(json.dumps(arm2, ensure_ascii=False), encoding="utf-8")

arm1_embo = json.loads((META / "arm1_embo_candidates.json").read_text(encoding="utf-8"))
arm1_embo_clean = []
for p in arm1_embo:
    in_rw = (p["pmid"] in RW_PMIDS) or (p["doi"].lower() in RW_DOIS if p.get("doi") else False)
    if not in_rw:
        arm1_embo_clean.append(p)
print(f"Arm 1B EMBO after real RW filter: {len(arm1_embo_clean)}/{len(arm1_embo)}", flush=True)
(META / "arm1_embo_candidates.json").write_text(json.dumps(arm1_embo_clean, ensure_ascii=False), encoding="utf-8")

arm2_pmids = {p["pmid"] for h in arm2.values() for p in h["papers"]}
arm2_pmcids = {p["pmcid"] for h in arm2.values() for p in h["papers"] if p.get("pmcid")}

def http_get(url, retries=4, sleep_s=0.65):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "AcademicAuditC110/1.0"})
            with urllib.request.urlopen(req, timeout=35) as resp:
                txt = resp.read().decode("utf-8", errors="replace")
            time.sleep(sleep_s)
            if txt and "<ERROR>" not in txt[:300]:
                return txt
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return ""

def esearch_pubmed(term, retmax=700):
    q = urllib.parse.quote(term)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={q}&retmax={retmax}&sort=pub+date&retmode=json"
    txt = http_get(url)
    if not txt: return [], 0
    j = json.loads(txt)
    return j["esearchresult"].get("idlist", []), int(j["esearchresult"].get("count", 0))

def parse_pubmed_xml(xml_txt):
    out = []
    try:
        root = ET.fromstring(xml_txt)
    except Exception:
        return out
    skip_types = {"published erratum", "retraction of publication", "retracted publication",
                  "comment", "editorial", "news", "letter", "review", "preprint"}
    for art in root.findall(".//PubmedArticle"):
        pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
        if not pmid: continue
        ptypes = [(pt.text or "").strip().lower() for pt in art.findall(".//PublicationTypeList/PublicationType")]
        is_nr = any(t in skip_types for t in ptypes)
        title = " ".join("".join(art.find(".//ArticleTitle").itertext()).split()) if art.find(".//ArticleTitle") is not None else ""
        if title.lower().startswith(("author correction:", "publisher correction:", "corrigendum:", "erratum:", "retraction note:")):
            is_nr = True
        journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
        yr = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
        year = int(yr) if yr.isdigit() else 0
        doi = ""; pmcid = ""
        for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "doi": doi = (aid.text or "").strip()
            elif aid.attrib.get("IdType") == "pmc": pmcid = (aid.text or "").strip()
        authors = []
        for au in art.findall(".//AuthorList/Author"):
            ln = (au.findtext("LastName") or "").strip()
            fn = (au.findtext("ForeName") or "").strip()
            name = f"{fn} {ln}".strip()
            affs = [" ".join("".join(a.itertext()).split()) for a in au.findall("AffiliationInfo/Affiliation")]
            if name: authors.append({"name": name, "affs": affs})
        grants = [(g.findtext("GrantID") or "").strip() for g in art.findall(".//GrantList/Grant") if g.findtext("GrantID")]
        cc = []
        for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            rt = c.attrib.get("RefType", "")
            if any(k in rt.lower() for k in ["errat", "retract", "concern", "corrig"]):
                cc.append({"type": rt, "pmid": (c.findtext("PMID") or "").strip(), "source": (c.findtext("RefSource") or "").strip()})
        in_rw = (pmid in RW_PMIDS) or (doi.lower() in RW_DOIS if doi else False)
        out.append({"pmid": pmid, "pmcid": pmcid, "doi": doi, "journal": journal, "year": year,
                    "title": title, "authors": authors, "grants": grants, "ptypes": ptypes,
                    "is_non_research": is_nr, "errata": cc, "in_rw": in_rw})
    return out

def efetch_batch(pmids, batch_size=120):
    recs = []
    for i in range(0, len(pmids), batch_size):
        chunk = pmids[i:i+batch_size]
        xml_txt = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(chunk)}&retmode=xml", sleep_s=0.65)
        if xml_txt and "<PubmedArticle" in xml_txt:
            recs.extend(parse_pubmed_xml(xml_txt))
    return recs

def is_excl(r):
    return (r["pmid"] in EXCL_PMID) or (r["pmcid"] and r["pmcid"] in EXCL_PMC) or (r["doi"] and r["doi"].lower() in EXCL_DOI) or (r["pmid"] in arm2_pmids) or (r["pmcid"] in arm2_pmcids)

HK_TW_MO = ["hong kong", "taiwan", "taipei", "macau", "macao", "kaohsiung", "taichung", "tainan"]
MAINLAND_CN = ["china", "beijing", "shanghai", "guangzhou", "shenzhen", "wuhan", "hangzhou",
               "nanjing", "chengdu", "xian", "xi'an", "jinan", "hefei", "changsha", "tianjin",
               "chongqing", "harbin", "kunming", "xiamen", "fuzhou", "suzhou", "dalian",
               "shenyang", "changchun", "lanzhou", "zhengzhou", "nanchang", "qingdao", "ningbo"]

def is_cn_senior(r):
    aus = r["authors"]
    if not aus: return False
    s = " | ".join(aus[-1]["affs"]).lower()
    if not s and len(aus) >= 2: s = " | ".join(aus[-2]["affs"]).lower()
    if any(k in s for k in HK_TW_MO) and not any(c in s for c in MAINLAND_CN[1:]):
        return False
    return any(k in s for k in MAINLAND_CN)

TOP6_INTL = ["harvard", "massachusetts institute of technology", "broad institute", "mit,", "mit ",
             "stanford", "university of oxford", "oxford,", "university of cambridge", "cambridge, uk",
             "cambridge, united kingdom", "max planck", "max-planck"]

def is_top6_strict(r):
    aus = r["authors"]
    if not aus: return False
    all_affs = " | ".join(a for au in aus for a in au["affs"]).lower()
    last_affs = " | ".join(aus[-1]["affs"]).lower()
    if any(k in last_affs for k in MAINLAND_CN) or "china" in all_affs:
        return False
    return any(k in last_affs for k in TOP6_INTL)

# ARM 1A: eLife (2022-2026 China-senior)
print("\n=== ARM 1A: Wave-4 eLife (2022-2026 China-senior) ===", flush=True)
ids_e, cnt_e = esearch_pubmed('"Elife"[ta] AND China[ad] AND 2022:2026[dp]', retmax=700)
print(f"  PubMed raw={cnt_e}, fetched={len(ids_e)}", flush=True)
recs_e = efetch_batch(ids_e[:550])
arm1_elife = [r for r in recs_e if not r["is_non_research"] and not r["in_rw"] and not is_excl(r) and r["pmcid"] and is_cn_senior(r)]
print(f"  Arm 1A eLife strict Mainland-China-senior OA candidates: {len(arm1_elife)}", flush=True)
(META / "arm1_elife_candidates.json").write_text(json.dumps(arm1_elife, ensure_ascii=False), encoding="utf-8")

# ARM 1C: US/EU Top-6 External Non-Nature Control
print("\n=== ARM 1C: US/EU Top-6 External Non-Nature Controls ===", flush=True)
top6_q = '(Harvard[ad] OR "Massachusetts Institute of Technology"[ad] OR Stanford[ad] OR "University of Oxford"[ad] OR "University of Cambridge"[ad] OR "Max Planck"[ad]) NOT China[ad]'
arm1_ctrl = {"JCI": [], "PLOS_Biology": [], "eLife_EMBO": []}
for grp, q in [
    ("JCI", f'"J Clin Invest"[ta] AND {top6_q} AND 2022:2026[dp]'),
    ("PLOS_Biology", f'"PLoS Biol"[ta] AND {top6_q} AND 2022:2026[dp]'),
    ("eLife_EMBO", f'("Elife"[ta] OR "EMBO J"[ta] OR "EMBO Rep"[ta] OR "EMBO Mol Med"[ta]) AND {top6_q} AND 2022:2026[dp]'),
]:
    ids_c, cnt_c = esearch_pubmed(q, retmax=160)
    print(f"  Ctrl {grp}: raw={cnt_c}, fetched={len(ids_c)}", flush=True)
    recs_c = efetch_batch(ids_c[:130])
    arm1_ctrl[grp] = [r for r in recs_c if not r["is_non_research"] and not r["in_rw"] and not is_excl(r) and r["pmcid"] and is_top6_strict(r)]
    print(f"  -> Ctrl {grp} strict Top-6 (ZERO China) OA candidates: {len(arm1_ctrl[grp])}", flush=True)

(META / "arm1_intl_ctrl_candidates.json").write_text(json.dumps(arm1_ctrl, ensure_ascii=False), encoding="utf-8")
print("DONE 01b!", flush=True)

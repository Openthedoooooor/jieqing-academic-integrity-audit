#!/usr/bin/env python3
"""
Step 1 (Cluster C87):
  1. Build complete C1..C86 global deduplication index across ALL 85 prior cluster directories on R2
     (indexing every hit CSV + every audited portfolio/manifest JSON so C87 has STRICTLY 0% overlap!).
  2. Discover & strictly disambiguate all Cluster C87 cohorts via PubMed E-utilities:
     - C87_A1_Yuan_NonC46    : Ti-Fei Yuan (2014-2017 + any non-C1..C86 2018-2026 papers)
     - C87_A1_SMHC_Control   : Independent SMHC Ring-2 colleagues WITHOUT Ti-Fei Yuan (2018-2026)
     - C87_A2_Feifan_Guo     : NSFC Jieqing Feifan Guo & Fei Xiao (2015-2026, excl. C46 seed PMC13243562 & C1..C86)
     - C87_A3_Dahai_Hu       : Xijing Hosp FMMU Dahai Hu & Hao Guan (2015-2026, excl. C46 seed PMC13009470 & C1..C86)
     - C87_A3_Hao_Ying_Resid : Hao Ying (SINH CAS, 2014-2017 + any non-C1..C86 residual)
     - C87_B_FMMU_Ring3      : Unbiased prospective FMMU Xijing & Tangdu Hospitals Ring-3 baseline (2021-2026,
                               <= 3 papers/last author, excl. Dahai Hu / Hao Guan & ALL C1..C86 audited papers!)
  3. Cross-check ALL discovered papers against Retraction Watch SQLite (74,615 records) & PubMed Retraction/Erratum tags.
"""
import csv
import json
import random
import re
import sqlite3
import time
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
import requests

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C87_yuan_guo_fmmu"
OUT.mkdir(parents=True, exist_ok=True)
RW_DB = ROOT / "text_citation" / "data" / "retraction_watch.sqlite"

SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "C87ForensicAudit/1.0 (academic-integrity-audit)"})

# ==============================================================================
# PART 1: BUILD COMPLETE GLOBAL DEDUP INDEX ACROSS ALL 85 PRIOR CLUSTERS (C1-C86)
# ==============================================================================
def norm_doi(s):
    if not s:
        return ""
    s = str(s).strip().lower()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s)
    return s.strip()

def norm_pmc(s):
    if not s:
        return ""
    s = str(s).strip().upper()
    if s.isdigit():
        return "PMC" + s
    return s if s.startswith("PMC") else ""

def norm_pmid(s):
    if not s:
        return ""
    m = re.search(r"\b(\d{6,9})\b", str(s))
    return m.group(1) if m else ""

def build_global_dedup():
    hit_dois, hit_pmcs, hit_pmids = set(), set(), set()
    aud_dois, aud_pmcs, aud_pmids = set(), set(), set()
    c8_c46_dois, c8_c46_pmcs, c8_c46_pmids = set(), set(), set()
    clusters_scanned = 0
    files_scanned = 0

    def ingest_id(val, is_hit, is_c8_c46, kind):
        if kind == "doi":
            d = norm_doi(val)
            if d and "/" in d:
                aud_dois.add(d)
                if is_hit: hit_dois.add(d)
                if is_c8_c46: c8_c46_dois.add(d)
        elif kind == "pmc":
            p = norm_pmc(val)
            if p:
                aud_pmcs.add(p)
                if is_hit: hit_pmcs.add(p)
                if is_c8_c46: c8_c46_pmcs.add(p)
        elif kind == "pmid":
            p = norm_pmid(val)
            if p:
                aud_pmids.add(p)
                if is_hit: hit_pmids.add(p)
                if is_c8_c46: c8_c46_pmids.add(p)

    def walk_json(obj, is_hit, is_c8_c46):
        if isinstance(obj, dict):
            for k, v in obj.items():
                kl = k.lower()
                if isinstance(v, (str, int)):
                    if "doi" in kl:
                        ingest_id(v, is_hit, is_c8_c46, "doi")
                    elif kl in ("pmcid", "pmc", "pmc_id"):
                        ingest_id(v, is_hit, is_c8_c46, "pmc")
                    elif kl in ("pmid", "pubmed_id"):
                        ingest_id(v, is_hit, is_c8_c46, "pmid")
                    elif kl == "key" and isinstance(v, str):
                        if v.upper().startswith("PMC"):
                            ingest_id(v, is_hit, is_c8_c46, "pmc")
                        elif v.upper().startswith("PMID_"):
                            ingest_id(v, is_hit, is_c8_c46, "pmid")
                elif isinstance(v, (dict, list)):
                    walk_json(v, is_hit, is_c8_c46)
        elif isinstance(obj, list):
            for it in obj:
                if isinstance(it, (dict, list)):
                    walk_json(it, is_hit, is_c8_c46)

    for cdir in sorted(ROOT.glob("cluster_C*")):
        if not cdir.is_dir() or cdir.name == OUT.name:
            continue
        clusters_scanned += 1
        is_c8_c46 = cdir.name.startswith(("cluster_C8_", "cluster_C46_"))
        # Scan top-level and 1-level-deep CSVs & JSONs (skip huge raw_forensics > 25MB unless needed, manifests/portfolios are small)
        for p in list(cdir.glob("*.csv")) + list(cdir.glob("*.json")) + list(cdir.glob("audit_results/*.json")):
            if not p.is_file() or p.stat().st_size > 25_000_000:
                continue
            low = p.name.lower()
            if "need_institutional" in low or "dedup" in low or "iclac" in low:
                continue
            is_hit = ("hit" in low)
            files_scanned += 1
            try:
                if p.suffix.lower() == ".csv":
                    with p.open("r", encoding="utf-8-sig", errors="ignore") as f:
                        for row in csv.DictReader(f):
                            for k, v in row.items():
                                if not k or not v:
                                    continue
                                kl = k.lower()
                                if "doi" in kl:
                                    ingest_id(v, is_hit, is_c8_c46, "doi")
                                elif "pmc" in kl:
                                    ingest_id(v, is_hit, is_c8_c46, "pmc")
                                elif "pmid" in kl:
                                    ingest_id(v, is_hit, is_c8_c46, "pmid")
                elif p.suffix.lower() == ".json":
                    # Only index manifests, portfolios, summaries, raw_forensics
                    if any(tok in low for tok in ("manifest", "portfolio", "summary", "hits", "papers", "cohort", "audited")):
                        obj = json.loads(p.read_text(encoding="utf-8", errors="ignore"))
                        walk_json(obj, is_hit, is_c8_c46)
            except Exception:
                pass
        # Also index every harvested directory name inside harvest/ (PMC... or PMID_...)!
        hdir = cdir / "harvest"
        if hdir.exists():
            for sub in hdir.iterdir():
                if not sub.is_dir():
                    continue
                if sub.name.upper().startswith("PMC"):
                    ingest_id(sub.name, False, is_c8_c46, "pmc")
                elif sub.name.upper().startswith("PMID_"):
                    ingest_id(sub.name, False, is_c8_c46, "pmid")
                else:
                    for pdir in sub.iterdir():
                        if pdir.is_dir():
                            if pdir.name.upper().startswith("PMC"):
                                ingest_id(pdir.name, False, is_c8_c46, "pmc")
                            elif pdir.name.upper().startswith("PMID_"):
                                ingest_id(pdir.name, False, is_c8_c46, "pmid")

    # Explicitly guarantee C46 trigger seeds + C46 new hits are in dedup
    for sd in [
        "10.1038/s41467-019-11839-w", "10.1038/s41467-022-33932-3", "10.1038/s43856-026-01598-3",
        "10.1038/s41467-026-71581-y", "10.1038/s41467-026-69388-y", "10.1038/s41467-022-34258-w",
    ]:
        hit_dois.add(sd); aud_dois.add(sd); c8_c46_dois.add(sd)
    for sp in ["PMC6744433", "PMC9592609", "PMC13470269", "PMC13243562", "PMC13009470", "PMC9613917"]:
        hit_pmcs.add(sp); aud_pmcs.add(sp); c8_c46_pmcs.add(sp)

    dedup = {
        "clusters_scanned": clusters_scanned,
        "files_scanned": files_scanned,
        "hit_dois": sorted(hit_dois),
        "hit_pmcids": sorted(hit_pmcs),
        "hit_pmids": sorted(hit_pmids),
        "audited_dois": sorted(aud_dois),
        "audited_pmcids": sorted(aud_pmcs),
        "audited_pmids": sorted(aud_pmids),
        "c8_c46_dois": sorted(c8_c46_dois),
        "c8_c46_pmcids": sorted(c8_c46_pmcs),
        "c8_c46_pmids": sorted(c8_c46_pmids),
    }
    (OUT / "global_dedup_c1_c86.json").write_text(json.dumps(dedup, indent=2), encoding="utf-8")
    print(f"[DEDUP] Scanned {clusters_scanned} clusters ({files_scanned} files): "
          f"audited={len(aud_dois)} DOIs / {len(aud_pmcs)} PMCs / {len(aud_pmids)} PMIDs; "
          f"hits={len(hit_dois)} DOIs; C8+C46={len(c8_c46_dois)} DOIs", flush=True)
    return (aud_dois, aud_pmcs, aud_pmids), (hit_dois, hit_pmcs, hit_pmids), (c8_c46_dois, c8_c46_pmcs, c8_c46_pmids)

# ==============================================================================
# PART 2: RETRACTION WATCH SQLITE LOOKUP
# ==============================================================================
def load_rw_index():
    rw_by_doi = {}
    rw_by_pmid = {}
    if not RW_DB.exists():
        print("[WARN] Retraction Watch DB not found!", flush=True)
        return rw_by_doi, rw_by_pmid
    conn = sqlite3.connect(str(RW_DB))
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [r[0] for r in cur.fetchall()]
    for tbl in tables:
        cur.execute(f"PRAGMA table_info({tbl})")
        cols = [r[1] for r in cur.fetchall()]
        clow = {c.lower(): c for c in cols}
        doi_col = next((clow[k] for k in clow if "originalpaperdoi" in k or k == "doi"), None)
        pmid_col = next((clow[k] for k in clow if "originalpaperpubmedid" in k or k == "pmid"), None)
        reason_col = next((clow[k] for k in clow if "reason" in k), None)
        nature_col = next((clow[k] for k in clow if "retractionnature" in k or "nature" in k), None)
        date_col = next((clow[k] for k in clow if "retractiondate" in k), None)
        if doi_col or pmid_col:
            sel = [c for c in (doi_col, pmid_col, reason_col, nature_col, date_col) if c]
            cur.execute(f"SELECT {', '.join(sel)} FROM {tbl}")
            for row in cur.fetchall():
                d_map = dict(zip(sel, row))
                d = norm_doi(d_map.get(doi_col, ""))
                p = norm_pmid(d_map.get(pmid_col, ""))
                rec = {
                    "reason": str(d_map.get(reason_col, "") or ""),
                    "nature": str(d_map.get(nature_col, "") or ""),
                    "date": str(d_map.get(date_col, "") or ""),
                }
                if d: rw_by_doi[d] = rec
                if p: rw_by_pmid[p] = rec
            break
    conn.close()
    print(f"[RW] Loaded {len(rw_by_doi)} DOIs / {len(rw_by_pmid)} PMIDs from Retraction Watch SQLite", flush=True)
    return rw_by_doi, rw_by_pmid

# ==============================================================================
# PART 3: PUBMED E-UTILITIES SEARCH & XML PARSER
# ==============================================================================
def esearch(term, retmax=500):
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    for attempt in range(4):
        try:
            r = SESSION.get(url, params={"db": "pubmed", "term": term, "retmode": "json", "retmax": retmax, "sort": "pub date"}, timeout=25)
            if r.status_code == 200:
                j = r.json()
                ids = j.get("esearchresult", {}).get("idlist", [])
                cnt = int(j.get("esearchresult", {}).get("count", 0))
                time.sleep(0.38)
                return ids, cnt
        except Exception as e:
            print(f"  [esearch retry {attempt}] {e}", flush=True)
        time.sleep(1.2 * (attempt + 1))
    return [], 0

def efetch_batch(pmids):
    articles = []
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    for i in range(0, len(pmids), 150):
        chunk = pmids[i:i+150]
        xml_bytes = None
        for attempt in range(4):
            try:
                r = SESSION.post(url, data={"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}, timeout=35)
                if r.status_code == 200 and b"<PubmedArticleSet" in r.content:
                    xml_bytes = r.content
                    break
            except Exception as e:
                print(f"  [efetch retry {attempt}] {e}", flush=True)
            time.sleep(1.2 * (attempt + 1))
        time.sleep(0.4)
        if not xml_bytes:
            continue
        try:
            root = ET.fromstring(xml_bytes)
        except Exception:
            continue
        for pa in root.findall(".//PubmedArticle"):
            pmid = (pa.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(pa.find(".//ArticleTitle").itertext()).strip() if pa.find(".//ArticleTitle") is not None else ""
            journal = (pa.findtext(".//Journal/ISOAbbreviation") or pa.findtext(".//Journal/Title") or "").strip()
            year = (pa.findtext(".//JournalIssue/PubDate/Year") or pa.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4]
            try:
                year_int = int(re.search(r"\d{4}", year).group(0)) if re.search(r"\d{4}", year) else 0
            except Exception:
                year_int = 0
            doi, pmcid = "", ""
            for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
                it = aid.attrib.get("IdType", "")
                if it == "doi":
                    doi = norm_doi(aid.text or "")
                elif it == "pmc":
                    pmcid = norm_pmc(aid.text or "")
            ptypes = [pt.text or "" for pt in pa.findall(".//PublicationTypeList/PublicationType")]
            is_retracted_pt = any("Retracted Publication" in pt for pt in ptypes)
            is_notice = any(x in pt for pt in ptypes for x in ("Published Erratum", "Retraction of Publication", "Expression of Concern", "Comment"))
            errata = []
            retract_notices = []
            for cc in pa.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if "Errat" in rt:
                    errata.append({"reftype": rt, "pmid": cc.findtext("PMID") or "", "ref": cc.findtext("RefSource") or ""})
                if "Retract" in rt:
                    retract_notices.append({"reftype": rt, "pmid": cc.findtext("PMID") or "", "ref": cc.findtext("RefSource") or ""})

            authors = []
            for au in pa.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                ini = (au.findtext("Initials") or "").strip()
                affs = ["".join(af.itertext()).strip() for af in au.findall("AffiliationInfo/Affiliation")]
                authors.append({"last": ln, "fore": fn, "initials": ini, "full": f"{fn} {ln}".strip(), "affs": affs})
            articles.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "key": pmcid if pmcid else f"PMID_{pmid}",
                "title": title,
                "journal": journal,
                "year": year_int,
                "pub_types": ptypes,
                "is_retracted_pubmed": is_retracted_pt or bool(retract_notices),
                "is_notice": is_notice,
                "has_erratum": bool(errata),
                "errata": errata,
                "retract_notices": retract_notices,
                "authors": authors,
            })
    return articles

def match_author_name(au, target_last, target_fore_patterns):
    if au["last"].lower() != target_last.lower():
        return False
    f = re.sub(r"[^a-z]", "", au["fore"].lower())
    return any(f == p or f.startswith(p) for p in target_fore_patterns)

def role_label(idx, n):
    if n <= 0:
        return "UNKNOWN"
    pos = idx + 1
    if pos == n:
        return f"LAST_AUTHOR ({pos}/{n})"
    if pos >= max(2, n - 2) and n >= 3:
        return f"NEAR_LAST ({pos}/{n})"
    if pos == 1:
        return f"FIRST_AUTHOR ({pos}/{n})"
    return f"MIDDLE ({pos}/{n})"

def paper_all_affs(art):
    return " | ".join(af for au in art["authors"] for af in au["affs"])

def is_in_set(art, id_sets):
    dois, pmcs, pmids = id_sets
    if art["doi"] and art["doi"] in dois:
        return True
    if art["pmcid"] and art["pmcid"] in pmcs:
        return True
    if art["pmid"] and art["pmid"] in pmids:
        return True
    return False

def attach_rw(art, rw_doi, rw_pmid):
    rw = rw_doi.get(art["doi"]) or rw_pmid.get(art["pmid"])
    art["in_retraction_watch"] = bool(rw)
    art["rw_record"] = rw or None
    art["is_retracted"] = bool(art["is_retracted_pubmed"] or art["in_retraction_watch"])
    return art

# ==============================================================================
# MAIN DISCOVERY
# ==============================================================================
aud_sets, hit_sets, c8_c46_sets = build_global_dedup()
rw_doi, rw_pmid = load_rw_index()

NATURE_EXCEL_JOURNALS = (
    '("Nature Communications"[Journal] OR "Nature"[Journal] OR "Nature Medicine"[Journal] OR '
    '"Nature Metabolism"[Journal] OR "Nature Cell Biology"[Journal] OR "Nature Immunology"[Journal] OR '
    '"Nature Neuroscience"[Journal] OR "Nature Biomedical Engineering"[Journal] OR "Nature Genetics"[Journal] OR '
    '"Nature Structural & Molecular Biology"[Journal] OR "Nature Aging"[Journal] OR "Nature Cancer"[Journal] OR '
    '"Nature Cardiovascular Research"[Journal] OR "Nature Chemical Biology"[Journal] OR "Nature Microbiology"[Journal] OR '
    '"Nature Materials"[Journal] OR "Nature Nanotechnology"[Journal] OR "Nature Mental Health"[Journal] OR '
    '"Communications Biology"[Journal] OR "Communications Medicine"[Journal] OR "Molecular Psychiatry"[Journal] OR '
    '"Translational Psychiatry"[Journal] OR "Neuropsychopharmacology"[Journal] OR '
    '"Signal Transduction and Targeted Therapy"[Journal] OR "Cell Discovery"[Journal] OR '
    '"Cellular & Molecular Immunology"[Journal] OR "Bone Research"[Journal] OR '
    '"Experimental & Molecular Medicine"[Journal] OR "Cell Death & Differentiation"[Journal] OR '
    '"EMBO Journal"[Journal] OR "EMBO Molecular Medicine"[Journal] OR "EMBO Reports"[Journal] OR '
    '"eLife"[Journal] OR "PLoS Biology"[Journal] OR "J Clin Invest"[Journal])'
)

# --- 1. C87_A1_Yuan_NonC46: Ti-Fei Yuan 2014-2026 strictly excluding ALL C1-C86 audited papers ---
print("\n[1] Discovering C87_A1_Yuan_NonC46 (Ti-Fei Yuan 2014-2026 non-C1..C86)...", flush=True)
q_yuan = (
    '("Yuan TF"[Author] OR "Ti-Fei Yuan"[Author] OR "Tifei Yuan"[Author]) AND '
    '("Shanghai Mental Health Center"[Affiliation] OR "Shanghai Jiao Tong University"[Affiliation] OR '
    '"Nanjing Normal University"[Affiliation] OR "Fudan"[Affiliation] OR "Brain Health Institute"[Affiliation] OR '
    '"National Center for Mental Disorders"[Affiliation] OR "Nanjing Medical University"[Affiliation]) AND 2014:2026[dp]'
)
ids_yuan, cnt_yuan = esearch(q_yuan, retmax=500)
print(f"  PubMed raw hits for Ti-Fei Yuan (2014-2026): {cnt_yuan} (fetched {len(ids_yuan)})", flush=True)
arts_yuan = [attach_rw(a, rw_doi, rw_pmid) for a in efetch_batch(ids_yuan)]
yuan_non_c46 = []
yuan_skipped_prior = 0
yuan_retractions = []
for a in arts_yuan:
    if a["is_notice"]:
        continue
    # Confirm exact Ti-Fei Yuan author match
    matched = []
    n = len(a["authors"])
    for idx, au in enumerate(a["authors"]):
        if match_author_name(au, "Yuan", ["tifei", "tf"]):
            matched.append({"pi": "Ti-Fei Yuan", "role": role_label(idx, n), "idx": idx, "n": n})
    if not matched:
        continue
    a["matched_pis"] = matched
    if a["is_retracted"]:
        yuan_retractions.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["year"], "journal": a["journal"], "title": a["title"], "rw": a["rw_record"]})
        continue
    if is_in_set(a, aud_sets):
        yuan_skipped_prior += 1
        continue
    yuan_non_c46.append(a)
print(f"  Ti-Fei Yuan kept (non-C1..C86, unretracted): {len(yuan_non_c46)} | skipped_prior={yuan_skipped_prior} | retractions={len(yuan_retractions)}", flush=True)

# --- 2. C87_A1_SMHC_Control: Independent SMHC Ring-2 colleagues WITHOUT Ti-Fei Yuan (2018-2026) ---
print("\n[2] Discovering C87_A1_SMHC_Control (SMHC colleagues WITHOUT Ti-Fei Yuan, 2018-2026)...", flush=True)
q_smhc = (
    '"Shanghai Mental Health Center"[Affiliation] AND 2018:2026[dp] AND '
    + NATURE_EXCEL_JOURNALS + ' NOT ("Yuan TF"[Author] OR "Ti-Fei Yuan"[Author] OR "Tifei Yuan"[Author])'
)
ids_smhc, cnt_smhc = esearch(q_smhc, retmax=300)
print(f"  PubMed raw hits for SMHC Nature/Excel journals (no Yuan): {cnt_smhc} (fetched {len(ids_smhc)})", flush=True)
arts_smhc = [attach_rw(a, rw_doi, rw_pmid) for a in efetch_batch(ids_smhc)]
smhc_control = []
smhc_last_cnt = Counter()
for a in arts_smhc:
    if a["is_notice"] or a["is_retracted"]:
        continue
    if is_in_set(a, aud_sets):
        continue
    # Double-check NO Ti-Fei Yuan anywhere in author list!
    if any(match_author_name(au, "Yuan", ["tifei", "tf"]) for au in a["authors"]):
        continue
    # Must have an SMHC author; track if SMHC is last/senior vs co-author
    last_au = a["authors"][-1] if a["authors"] else {"full": "", "affs": []}
    last_aff = " ".join(last_au["affs"]).lower()
    is_smhc_last = ("shanghai mental health" in last_aff) or any("shanghai mental health" in " ".join(au["affs"]).lower() for au in a["authors"][-2:])
    last_key = last_au["full"].lower()
    if smhc_last_cnt[last_key] >= 3:
        continue
    smhc_last_cnt[last_key] += 1
    a["matched_pis"] = [{"pi": f"SMHC_Colleague ({last_au['full']})", "role": "SMHC_PRIMARY_LED" if is_smhc_last else "SMHC_COAUTHOR"}]
    a["is_primary_led"] = is_smhc_last
    smhc_control.append(a)
# Prefer SMHC_PRIMARY_LED first, keep up to 65 candidates so we get >= 25 open-Excel papers!
smhc_control.sort(key=lambda x: (not x["is_primary_led"], -(x["year"] or 0)))
smhc_control = smhc_control[:65]
print(f"  SMHC Control selected (non-C1..C86, <=3/last author): {len(smhc_control)} (primary_led={sum(x['is_primary_led'] for x in smhc_control)})", flush=True)

# --- 3. C87_A2_Feifan_Guo: NSFC Jieqing Feifan Guo & Fei Xiao (2015-2026) ---
print("\n[3] Discovering C87_A2_Feifan_Guo (Feifan Guo & Fei Xiao, 2015-2026)...", flush=True)
q_guo = (
    '(("Guo F"[Author] OR "Feifan Guo"[Author]) AND '
    '("Shanghai Institute of Nutrition and Health"[Affiliation] OR "Institute for Nutritional Sciences"[Affiliation] OR '
    '"Institute for Translational Brain Research"[Affiliation] OR "Zhongshan Hospital"[Affiliation] OR '
    '"Shanghai Institutes for Biological Sciences"[Affiliation] OR "Fudan University"[Affiliation])) OR '
    '(("Xiao F"[Author] OR "Fei Xiao"[Author]) AND '
    '("Shanghai Institute of Nutrition and Health"[Affiliation] OR "Institute for Nutritional Sciences"[Affiliation] OR '
    '"Institute for Translational Brain Research"[Affiliation] OR "Zhongshan Hospital"[Affiliation] OR '
    '"Shanghai Institutes for Biological Sciences"[Affiliation]))'
) + " AND 2015:2026[dp]"
ids_guo, cnt_guo = esearch(q_guo, retmax=500)
print(f"  PubMed raw hits for Feifan Guo / Fei Xiao (2015-2026): {cnt_guo} (fetched {len(ids_guo)})", flush=True)
arts_guo = [attach_rw(a, rw_doi, rw_pmid) for a in efetch_batch(ids_guo)]
guo_papers = []
guo_skipped_prior = 0
guo_retractions = []
for a in arts_guo:
    if a["is_notice"]:
        continue
    matched = []
    n = len(a["authors"])
    all_aff_l = paper_all_affs(a).lower()
    for idx, au in enumerate(a["authors"]):
        au_aff_l = " ".join(au["affs"]).lower()
        # Strict disambiguation: Feifan Guo (NOT Feng Guo, Fang Guo, Fan Guo!)
        if match_author_name(au, "Guo", ["feifan"]):
            matched.append({"pi": "Feifan Guo", "role": role_label(idx, n), "idx": idx, "n": n})
        elif match_author_name(au, "Xiao", ["fei"]):
            # Confirm SINH/INS/ITBR/Zhongshan affiliation for Fei Xiao
            if any(k in (au_aff_l or all_aff_l) for k in ("nutrition and health", "nutritional sciences", "translational brain", "zhongshan hospital", "biological sciences")):
                matched.append({"pi": "Fei Xiao", "role": role_label(idx, n), "idx": idx, "n": n})
    if not matched:
        continue
    a["matched_pis"] = matched
    if a["is_retracted"]:
        guo_retractions.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["year"], "journal": a["journal"], "title": a["title"], "rw": a["rw_record"]})
        continue
    if is_in_set(a, aud_sets):
        guo_skipped_prior += 1
        continue
    guo_papers.append(a)
print(f"  Feifan Guo / Fei Xiao kept (non-C1..C86, unretracted): {len(guo_papers)} | skipped_prior={guo_skipped_prior} | retractions={len(guo_retractions)}", flush=True)

# --- 4. C87_A3_Dahai_Hu: Xijing Hosp FMMU Dahai Hu & Hao Guan (2015-2026) ---
print("\n[4] Discovering C87_A3_Dahai_Hu (Dahai Hu & Hao Guan, Xijing Hospital FMMU, 2015-2026)...", flush=True)
q_hu = (
    '(("Hu D"[Author] OR "Dahai Hu"[Author] OR "Hu DH"[Author] OR "Guan H"[Author] OR "Hao Guan"[Author]) AND '
    '("Xijing Hospital"[Affiliation] OR "Fourth Military Medical University"[Affiliation] OR "Air Force Medical University"[Affiliation])) '
    'AND 2015:2026[dp]'
)
ids_hu, cnt_hu = esearch(q_hu, retmax=500)
print(f"  PubMed raw hits for Dahai Hu / Hao Guan (2015-2026): {cnt_hu} (fetched {len(ids_hu)})", flush=True)
arts_hu = [attach_rw(a, rw_doi, rw_pmid) for a in efetch_batch(ids_hu)]
hu_papers = []
hu_skipped_prior = 0
hu_retractions = []
for a in arts_hu:
    if a["is_notice"]:
        continue
    matched = []
    n = len(a["authors"])
    all_aff_l = paper_all_affs(a).lower()
    for idx, au in enumerate(a["authors"]):
        au_aff_l = " ".join(au["affs"]).lower()
        if match_author_name(au, "Hu", ["dahai", "dh"]):
            matched.append({"pi": "Dahai Hu", "role": role_label(idx, n), "idx": idx, "n": n})
        elif match_author_name(au, "Guan", ["hao"]):
            # Confirm Xijing / Burns / FMMU affiliation for Hao Guan
            if any(k in (au_aff_l or all_aff_l) for k in ("xijing", "burns", "cutaneous", "fourth military", "air force medical")):
                matched.append({"pi": "Hao Guan", "role": role_label(idx, n), "idx": idx, "n": n})
    if not matched:
        continue
    a["matched_pis"] = matched
    if a["is_retracted"]:
        hu_retractions.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["year"], "journal": a["journal"], "title": a["title"], "rw": a["rw_record"]})
        continue
    if is_in_set(a, aud_sets):
        hu_skipped_prior += 1
        continue
    hu_papers.append(a)
print(f"  Dahai Hu / Hao Guan kept (non-C1..C86, unretracted): {len(hu_papers)} | skipped_prior={hu_skipped_prior} | retractions={len(hu_retractions)}", flush=True)

# --- 5. C87_A3_Hao_Ying_Resid: Hao Ying (SINH CAS) pre-2018 (2014-2017) + any non-C1..C86 residual ---
print("\n[5] Discovering C87_A3_Hao_Ying_Resid (Hao Ying 2014-2026 non-C1..C86 residual)...", flush=True)
q_ying = (
    '("Ying H"[Author] OR "Hao Ying"[Author]) AND '
    '("Shanghai Institute of Nutrition and Health"[Affiliation] OR "Institute for Nutritional Sciences"[Affiliation] OR '
    '"Shanghai Institutes for Biological Sciences"[Affiliation] OR "Chinese Academy of Sciences"[Affiliation]) AND 2014:2026[dp]'
)
ids_ying, cnt_ying = esearch(q_ying, retmax=300)
print(f"  PubMed raw hits for Hao Ying (2014-2026): {cnt_ying} (fetched {len(ids_ying)})", flush=True)
arts_ying = [attach_rw(a, rw_doi, rw_pmid) for a in efetch_batch(ids_ying)]
ying_resid = []
ying_skipped_prior = 0
ying_retractions = []
for a in arts_ying:
    if a["is_notice"]:
        continue
    matched = []
    n = len(a["authors"])
    for idx, au in enumerate(a["authors"]):
        if match_author_name(au, "Ying", ["hao"]):
            matched.append({"pi": "Hao Ying", "role": role_label(idx, n), "idx": idx, "n": n})
    if not matched:
        continue
    a["matched_pis"] = matched
    if a["is_retracted"]:
        ying_retractions.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["year"], "journal": a["journal"], "title": a["title"], "rw": a["rw_record"]})
        continue
    if is_in_set(a, aud_sets):
        ying_skipped_prior += 1
        continue
    ying_resid.append(a)
print(f"  Hao Ying residual kept (non-C1..C86, unretracted): {len(ying_resid)} | skipped_prior={ying_skipped_prior} | retractions={len(ying_retractions)}", flush=True)

# --- 6. C87_B_FMMU_Ring3: Unbiased Prospective FMMU Xijing & Tangdu Hospitals Baseline (2021-2026) ---
print("\n[6] Discovering C87_B_FMMU_Ring3 (FMMU Xijing & Tangdu Hospitals, 2021-2026, unbiased prospective)...", flush=True)
q_fmmu_nat = (
    '("Xijing Hospital"[Affiliation] OR "Tangdu Hospital"[Affiliation] OR '
    '"Fourth Military Medical University"[Affiliation] OR "Air Force Medical University"[Affiliation]) '
    'AND 2021:2026[dp] AND ' + NATURE_EXCEL_JOURNALS
)
ids_fmmu, cnt_fmmu = esearch(q_fmmu_nat, retmax=500)
print(f"  PubMed raw hits for FMMU Xijing/Tangdu Nature/Excel journals (2021-2026): {cnt_fmmu} (fetched {len(ids_fmmu)})", flush=True)
arts_fmmu = [attach_rw(a, rw_doi, rw_pmid) for a in efetch_batch(ids_fmmu)]

FMMU_RE = re.compile(r"xijing\s+hospital|tangdu\s+hospital|fourth\s+military\s+medical|air\s+force\s+medical", re.I)
fmmu_pool_primary = []
fmmu_pool_external = []
fmmu_skipped_prior = 0
fmmu_skipped_hu = 0
fmmu_retractions = []

# Also track already-selected keys in Hub A so ZERO overlap between Hub A and Hub B!
hub_a_keys = {a["key"] for lst in (yuan_non_c46, smhc_control, guo_papers, hu_papers, ying_resid) for a in lst}

for a in arts_fmmu:
    if a["is_notice"]:
        continue
    if a["is_retracted"]:
        fmmu_retractions.append({"pmid": a["pmid"], "doi": a["doi"], "year": a["year"], "journal": a["journal"], "title": a["title"], "rw": a["rw_record"]})
        continue
    if is_in_set(a, aud_sets) or a["key"] in hub_a_keys:
        fmmu_skipped_prior += 1
        continue
    # Strictly exclude Dahai Hu / Hao Guan!
    if any(match_author_name(au, "Hu", ["dahai", "dh"]) or match_author_name(au, "Guan", ["hao"]) for au in a["authors"]):
        fmmu_skipped_hu += 1
        continue
    if not a["authors"]:
        continue
    # Must genuinely carry an FMMU/Xijing/Tangdu affiliation
    all_aff = paper_all_affs(a)
    if not FMMU_RE.search(all_aff):
        continue
    # Classify Primary Last/Corr-Author vs External-Led Co-Author
    last_au = a["authors"][-1]
    last_aff = " ".join(last_au["affs"])
    # Check last author (or last 2 authors if co-corresponding — strictly check last author first, and tag last_author_fmmu clearly!)
    last_is_fmmu = bool(FMMU_RE.search(last_aff))
    # Hospital sub-tag
    all_aff_l = all_aff.lower()
    last_aff_l = last_aff.lower()
    if "xijing hospital" in last_aff_l:
        hosp_tag = "Xijing_Hospital"
    elif "tangdu hospital" in last_aff_l:
        hosp_tag = "Tangdu_Hospital"
    elif "xijing hospital" in all_aff_l:
        hosp_tag = "Xijing_Hospital"
    elif "tangdu hospital" in all_aff_l:
        hosp_tag = "Tangdu_Hospital"
    else:
        hosp_tag = "FMMU_Other_Depts"

    a["fmmu_led_stratum"] = "FMMU_Primary_Led" if last_is_fmmu else "External_Led_CoAuthor"
    a["fmmu_hospital_tag"] = hosp_tag
    a["last_author_name"] = last_au["full"]
    a["matched_pis"] = [{"pi": f"FMMU_R3 ({last_au['full']})", "role": a["fmmu_led_stratum"]}]
    if last_is_fmmu:
        fmmu_pool_primary.append(a)
    else:
        fmmu_pool_external.append(a)

print(f"  FMMU clean pool (non-C1..C86, no Hu/Guan): primary_led={len(fmmu_pool_primary)}, external_led={len(fmmu_pool_external)} "
      f"(skipped_prior={fmmu_skipped_prior}, skipped_hu={fmmu_skipped_hu}, retractions={len(fmmu_retractions)})", flush=True)

# Unbiased deterministic random sampling (seed=87) enforcing <= 3 papers per single last author!
# Prioritize ~65 FMMU_Primary_Led + ~25 External_Led_CoAuthor (total ~90 candidates -> guarantees 45-55 open-Excel papers!)
rng = random.Random(87)
rng.shuffle(fmmu_pool_primary)
rng.shuffle(fmmu_pool_external)

fmmu_selected = []
last_author_counts = Counter()
for pool, cap in [(fmmu_pool_primary, 70), (fmmu_pool_external, 25)]:
    taken = 0
    for a in pool:
        lk = a["last_author_name"].lower().strip()
        if last_author_counts[lk] >= 3:
            continue
        last_author_counts[lk] += 1
        fmmu_selected.append(a)
        taken += 1
        if taken >= cap:
            break

hosp_dist = Counter(a["fmmu_hospital_tag"] for a in fmmu_selected)
strat_dist = Counter(a["fmmu_led_stratum"] for a in fmmu_selected)
print(f"  FMMU Ring-3 prospective sample selected: {len(fmmu_selected)} | strata={dict(strat_dist)} | hospitals={dict(hosp_dist)}", flush=True)

# Check if any C46 harvest dirs for Ti-Fei Yuan or Hao Ying had .rar files!
c46_rar_files = []
c46_h = ROOT / "cluster_C46_c8_external_seeds" / "harvest"
if c46_h.exists():
    for rp in c46_h.rglob("*.rar"):
        c46_rar_files.append(str(rp))
print(f"  Check C46 residual .rar files on disk: {len(c46_rar_files)}", flush=True)

portfolios = {
    "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    "hubs": {
        "C87_A1_Yuan_NonC46": yuan_non_c46,
        "C87_A1_SMHC_Control": smhc_control,
        "C87_A2_Feifan_Guo": guo_papers,
        "C87_A3_Dahai_Hu": hu_papers,
        "C87_A3_Hao_Ying_Resid": ying_resid,
        "C87_B_FMMU_Ring3": fmmu_selected,
    },
    "retractions_detected": {
        "Ti-Fei Yuan": yuan_retractions,
        "Feifan Guo / Fei Xiao": guo_retractions,
        "Dahai Hu / Hao Guan": hu_retractions,
        "Hao Ying": ying_retractions,
        "FMMU_Ring3_Pool": fmmu_retractions,
    },
    "c46_residual_rar_files": c46_rar_files,
}

(OUT / "c87_portfolios.json").write_text(json.dumps(portfolios, indent=2, ensure_ascii=False), encoding="utf-8")
print("\n=== STEP 1 COMPLETE! SUMMARY ===")
tot_p = 0
for hk, plist in portfolios["hubs"].items():
    n_pmc = sum(1 for p in plist if p.get("pmcid"))
    n_nat = sum(1 for p in plist if (p.get("doi") or "").startswith("10.1038/"))
    n_err = sum(1 for p in plist if p.get("has_erratum"))
    tot_p += len(plist)
    print(f"  {hk:25s}: {len(plist):3d} papers | PMCID={n_pmc:3d} | Nature(10.1038)={n_nat:3d} | has_erratum={n_err:2d}")
print(f"  GRAND TOTAL C87 CANDIDATE PAPERS: {tot_p}")

#!/usr/bin/env python3
"""Stage 1: Harvest 200-350 Brand-New Strictly UNFLAGGED Non-Nature-Main Source Data Excel (.xlsx/.xls)
Files across 80-150 Untouched Flagship NSFC Jieqing Papers (PNAS, Science Advances, eLife,
Cell Reports, Cell Discovery, EMBO, PLOS Biology, JCI, NAR, Cell Death & Disease, Oncogene,
Molecular Cancer, Advanced Science, Genome Biology, Protein & Cell, JCB, JEM, Plant Cell, etc.).

Strict Deduplication & Cleanliness:
  - Excludes ALL Retraction Watch DOIs/PMIDs + PubMed Retracted/Erratum/EOC papers.
  - Excludes ALL Nature-main / Nature Communications / Nature * sub-journals.
  - Excludes ALL PMCIDs already audited in sweep_stat_vector_jieqing/, hunt_unflagged_oa_supp/,
    s3_fast_feeder/, s3_fast_feeder_wave2/, and cohort_sourcedata/.
  - Uses zero-rate-limit AWS S3 (`pmc-oa-opendata`) with 16 parallel workers + publisher direct OA fallback!
"""

from __future__ import annotations

import json
import re
import sqlite3
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
from xml.etree import ElementTree as ET

import requests

ROOT = Path("/home/auditor/10T3/paper_audit")
WORK = ROOT / "sweep_nonnature_excel_wave2"
XLSX_DIR = WORK / "xlsx"
RES_DIR = WORK / "results"
XLSX_DIR.mkdir(parents=True, exist_ok=True)
RES_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "NonNatureWave2Audit/1.0 (scientific-integrity-research)"}
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
S3_BASE = "https://pmc-oa-opendata.s3.amazonaws.com"

MAX_XLSX_BYTES = 25 * 1024 * 1024  # 25 MB per file cap
MIN_XLSX_BYTES = 2048
TARGET_FILES_MIN = 260
TARGET_FILES_MAX = 360
TARGET_PAPERS_MAX = 150
MAX_FILES_PER_PAPER = 5  # Spread across 80-150 distinct flagship papers!

# Exact 8-digit NSFC LifeSci (31025*-32525*) & Medicine (81025*-82525*) Jieqing grants (2010-2025)
JIEQING_GRANT_RE = re.compile(r"^(3(?:1\d|2[0-5])25\d{3}|8(?:1\d|2[0-5])25\d{3})$")
PMC_RE = re.compile(r"\bPMC\d+\b")

# Exclude Nature-main and Nature-branded sub-journals (keeping Cell Death & Disease, Oncogene, Cell Discovery, Molecular Cancer!)
NATURE_MAIN_EXCL_RE = re.compile(
    r"^(?:nature(?:\s|$|:|-)|nat\s+(?:commun|med|genet|cell|immunol|neurosci|biotechnol|chem|struct|methods|microbiol|plants|cancer|cardiovasc|aging|metab|rev|prot|ec|hum|astron|phys|mater|photon|nanotechnol|energy|catal|electron|mach|comput|food|sustain|water|cities|health|ment|synth|chem\s+biol|biomed)|communications\s+biology|scientific\s+reports)",
    re.I,
)

# Priority flagship tiers (lower tier = higher priority)
TIER1_FLAGSHIP_RE = re.compile(
    r"(?:proceedings of the national academy of sciences|\bpnas\b|science advances|\bsci adv\b|"
    r"\belife\b|cell reports|\bcell rep\b|cell discovery|\bcell discov\b|"
    r"embo journal|embo reports|embo molecular medicine|\bembo j\b|\bembo rep\b|\bembo mol med\b|"
    r"plos biology|\bplos biol\b|journal of clinical investigation|\bj clin invest\b|"
    r"nucleic acids research|\bnucleic acids res\b|"
    r"cell death\s*(?:&|and)\s*disease|\bcell death dis\b|\boncogene\b|"
    r"molecular cancer|\bmol cancer\b)",
    re.I,
)
TIER2_FLAGSHIP_RE = re.compile(
    r"(?:advanced science|\badv sci\b|genome biology|\bgenome biol\b|protein\s*(?:&|and)\s*cell|\bprotein cell\b|"
    r"journal of cell biology|\bj cell biol\b|journal of experimental medicine|\bj exp med\b|"
    r"cancer research|\bcancer res\b|plant cell|plant physiology|\bplant physiol\b|"
    r"bmc biology|\bbmc biol\b|current biology|\bcurr biol\b|developmental cell|molecular cell|"
    r"cell stem cell|cell metabolism|immunity|neuron|plos genetics|plos pathogens|genome research|"
    r"new phytologist|molecular plant|science signaling|science translational medicine|"
    r"national science review|cancer cell|blood|circulation|hepatology|gastroenterology|autophagy|"
    r"aging cell|cell proliferation|clinical and translational medicine|journal of nanobiotechnology|"
    r"cell\s*(?:&|and)\s*bioscience|journal of biomedical science|journal of molecular cell biology)",
    re.I,
)

PUBMED_FLAGSHIP_JOURNALS = [
    '"Proc Natl Acad Sci U S A"[ta]',
    '"Sci Adv"[ta]',
    '"Elife"[ta]',
    '"Cell Rep"[ta]',
    '"Cell Discov"[ta]',
    '"EMBO J"[ta]',
    '"EMBO Rep"[ta]',
    '"EMBO Mol Med"[ta]',
    '"PLoS Biol"[ta]',
    '"J Clin Invest"[ta]',
    '"Nucleic Acids Res"[ta]',
    '"Cell Death Dis"[ta]',
    '"Oncogene"[ta]',
    '"Mol Cancer"[ta]',
    '"Adv Sci"[ta]',
    '"Genome Biol"[ta]',
    '"Protein Cell"[ta]',
    '"J Cell Biol"[ta]',
    '"J Exp Med"[ta]',
    '"Plant Cell"[ta]',
    '"Cancer Res"[ta]',
    '"BMC Biol"[ta]',
]

SESS = requests.Session()
SESS.headers.update(HEADERS)


def http_req(method: str, url: str, params=None, data=None, timeout=45, retries=6) -> requests.Response:
    global SESS
    for att in range(retries):
        time.sleep(0.55 if att == 0 else min(5.0, 1.0 + att))
        try:
            r = SESS.post(url, params=params, data=data, timeout=timeout) if method == "POST" else SESS.get(url, params=params, timeout=timeout)
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(2.0 * (att + 1))
                continue
            r.raise_for_status()
            return r
        except Exception:
            SESS = requests.Session()
            SESS.headers.update(HEADERS)
            if att == retries - 1:
                raise
    raise RuntimeError(f"Failed {url}")


def load_retraction_watch() -> Tuple[Set[str], Set[str]]:
    dois, pmids = set(), set()
    db = ROOT / "text_citation/data/retraction_watch.sqlite"
    if not db.exists():
        return dois, pmids
    con = sqlite3.connect(str(db))
    cur = con.cursor()
    cur.execute("PRAGMA table_info(retractions)")
    cols = [r[1] for r in cur.fetchall()]
    doi_cols = [c for c in cols if "doi" in c.lower()]
    pmid_cols = [c for c in cols if "pmid" in c.lower() or "pubmed" in c.lower()]
    if doi_cols or pmid_cols:
        sel = ", ".join(doi_cols + pmid_cols)
        for row in cur.execute(f"SELECT {sel} FROM retractions"):
            for i, v in enumerate(row):
                if not v:
                    continue
                s = str(v).strip().lower()
                if i < len(doi_cols):
                    dois.add(s)
                else:
                    num = re.sub(r"\D", "", s)
                    if num:
                        pmids.add(num)
    con.close()
    return dois, pmids


def load_already_audited_pmcids() -> Tuple[Set[str], Dict[str, int]]:
    counts: Dict[str, int] = {}
    all_seen: Set[str] = set()
    for dname in [
        "sweep_stat_vector_jieqing",
        "hunt_unflagged_oa_supp",
        "s3_fast_feeder",
        "s3_fast_feeder_wave2",
        "cohort_sourcedata",
    ]:
        d = ROOT / dname
        s: Set[str] = set()
        if d.exists():
            for p in d.rglob("*"):
                s.update(PMC_RE.findall(p.name))
                if p.is_file() and p.name in (
                    "harvest_manifest.json",
                    "s3_xlsx_audit_report.json",
                    "s3_wave2_download_manifest.json",
                    "s3_wave2_audit_report.json",
                    "stage2_excel_raw.json",
                    "unflagged_supp_audit_summary.json",
                ):
                    try:
                        s.update(PMC_RE.findall(p.read_text(encoding="utf-8", errors="ignore")))
                    except Exception:
                        pass
        counts[dname] = len(s)
        all_seen.update(s)
    return all_seen, counts


def _text(el: Optional[ET.Element]) -> str:
    if el is None:
        return ""
    return " ".join("".join(el.itertext()).split())


def discover_pubmed_expanded_nonnature_flagships(
    existing_pmcids: Set[str],
    rw_dois: Set[str],
    rw_pmids: Set[str],
) -> List[Dict[str, Any]]:
    """Query PubMed for 2010-2025 LifeSci (31025*-32525*) & Medicine (81025*-82525*) Jieqing papers
    in target Non-Nature Flagship journals with PMC full-text, capturing 2010-2018 grants missed in jsonl."""
    print("[1b] Querying PubMed for expanded 2010-2025 Jieqing Non-Nature Flagship OA papers...", flush=True)
    # Two grant batches (2010-2018 LifeSci+Med & 2019-2025) intersected with our 22 flagship journals + pmc[sb]
    prefixes_old = [f"3{yy}25*[gr]" for yy in range(10, 15)] + [f"8{yy}25*[gr]" for yy in range(10, 19)]
    prefixes_new = [f"3{yy}25*[gr]" for yy in range(15, 26)] + [f"8{yy}25*[gr]" for yy in range(19, 26)]
    j_clause = "(" + " OR ".join(PUBMED_FLAGSHIP_JOURNALS) + ")"

    pmids_found: Set[str] = set()
    for label, plist in [("2010-2018 older grants", prefixes_old), ("2015-2025 recent grants", prefixes_new)]:
        g_clause = "(" + " OR ".join(plist) + ")"
        term = f"{g_clause} AND {j_clause} AND pmc[sb]"
        r = http_req("POST", f"{EUTILS}/esearch.fcgi", data={"db": "pubmed", "term": term, "retmode": "json", "retmax": "5000"})
        ids = r.json().get("esearchresult", {}).get("idlist", [])
        print(f"  -> PubMed {label}: {len(ids)} flagship PMC hits", flush=True)
        pmids_found.update(ids)

    pmids_list = sorted(pmids_found)
    print(f"  -> Fetching PubMed XML for {len(pmids_list)} flagship PMIDs...", flush=True)
    papers: List[Dict[str, Any]] = []
    batch_size = 180
    for i in range(0, len(pmids_list), batch_size):
        batch = pmids_list[i : i + batch_size]
        r = http_req("POST", f"{EUTILS}/efetch.fcgi", data={"db": "pubmed", "id": ",".join(batch), "retmode": "xml"}, timeout=60)
        root = ET.fromstring(r.content)
        for art in root.findall(".//PubmedArticle"):
            pmid = _text(art.find(".//MedlineCitation/PMID"))
            if not pmid or pmid in rw_pmids:
                continue
            # Check PubTypes & CommentsCorrections for retraction/erratum/EOC!
            ptypes = [_text(pt).lower() for pt in art.findall(".//PublicationTypeList/PublicationType")]
            if any(("retract" in pt or "erratum" in pt or "expression of concern" in pt) for pt in ptypes):
                continue
            ccs = [cc.attrib.get("RefType", "").lower() for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections")]
            if any(("retract" in c or "erratum" in c or "expressionofconcern" in c) for c in ccs):
                continue

            pmcid, doi = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                it = aid.attrib.get("IdType", "")
                if it == "pmc":
                    pmcid = _text(aid).strip()
                elif it == "doi":
                    doi = _text(aid).strip().lower()
            if not pmcid.startswith("PMC") or pmcid in existing_pmcids or doi in rw_dois:
                continue

            # Exact 8-digit Jieqing grants
            grants: List[str] = []
            for g in art.findall(".//GrantList/Grant/GrantID"):
                gclean = re.sub(r"[\s\-]", "", _text(g))
                for tok in re.findall(r"\d{8}", gclean):
                    if JIEQING_GRANT_RE.match(tok) and tok not in grants:
                        grants.append(tok)
            if not grants:
                continue

            journal = _text(art.find(".//Article/Journal/Title")) or _text(art.find(".//Article/Journal/ISOAbbreviation"))
            if NATURE_MAIN_EXCL_RE.match(journal):
                continue
            pub_year = (
                _text(art.find(".//Article/Journal/JournalIssue/PubDate/Year"))
                or _text(art.find(".//Article/Journal/JournalIssue/PubDate/MedlineDate"))[:4]
            )
            title = _text(art.find(".//Article/ArticleTitle"))
            authors = []
            affs = []
            for au in art.findall(".//Article/AuthorList/Author"):
                ln = _text(au.find("LastName"))
                fn = _text(au.find("ForeName")) or _text(au.find("Initials"))
                if ln:
                    authors.append(f"{fn} {ln}".strip())
                for af in au.findall("AffiliationInfo/Affiliation"):
                    at = _text(af)
                    if at and len(affs) < 3 and at not in affs:
                        affs.append(at)
            papers.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": title,
                "journal": journal,
                "pub_year": int(pub_year) if pub_year.isdigit() else 0,
                "nsfc_jieqing_grants": grants,
                "last_author": authors[-1] if authors else "",
                "affiliations": affs,
                "source_pool": "pubmed_2010_2025_flagship_expansion",
            })
    print(f"  -> Strict unflagged untouched expanded flagship papers found: {len(papers)}", flush=True)
    return papers


def probe_s3_excel_for_pmcid(paper: Dict[str, Any]) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """Zero-rate-limit AWS S3 prefix listing for {PMCID}. returning all .xlsx/.xls objects."""
    pmcid = paper["pmcid"]
    url = f"{S3_BASE}/?list-type=2&prefix={pmcid}."
    excels: List[Dict[str, Any]] = []
    for att in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=15)
            if r.status_code != 200:
                time.sleep(0.5)
                continue
            root = ET.fromstring(r.content)
            for c in root.iter():
                if c.tag.endswith("Contents"):
                    key, sz = "", 0
                    for ch in c:
                        if ch.tag.endswith("Key"):
                            key = ch.text or ""
                        elif ch.tag.endswith("Size"):
                            sz = int(ch.text or "0")
                    low = key.lower()
                    if low.endswith((".xlsx", ".xls", ".xlsm")) and MIN_XLSX_BYTES <= sz <= MAX_XLSX_BYTES:
                        fname = key.split("/")[-1]
                        excels.append({
                            "pmcid": pmcid,
                            "key": key,
                            "filename": fname,
                            "size_bytes": sz,
                            "url": f"{S3_BASE}/{key}",
                            "source": "aws_s3_pmc_oa",
                            "ext": ".xls" if low.endswith(".xls") else ".xlsx",
                        })
            break
        except Exception:
            time.sleep(0.5 * (att + 1))
    return paper, excels


def download_one_excel(item: Dict[str, Any]) -> Dict[str, Any]:
    pmcid = item["pmcid"]
    safe_fn = re.sub(r"[^A-Za-z0-9._\-]", "_", item["filename"])
    pdir = XLSX_DIR / pmcid
    pdir.mkdir(parents=True, exist_ok=True)
    dest = pdir / safe_fn
    if dest.exists() and dest.stat().st_size >= MIN_XLSX_BYTES:
        return {**item, "local_path": str(dest), "download_status": "CACHED"}
    for att in range(2):
        t_start = time.monotonic()
        try:
            r = requests.get(item["url"], headers=HEADERS, timeout=(10, 15), stream=True)
            if r.status_code != 200:
                time.sleep(0.5)
                continue
            nbytes = 0
            with open(dest, "wb") as fh:
                for ch in r.iter_content(chunk_size=131072):
                    if time.monotonic() - t_start > 25.0:
                        r.close()
                        dest.unlink(missing_ok=True)
                        return {**item, "local_path": "", "download_status": "SLOW_GT25S"}
                    if not ch:
                        continue
                    nbytes += len(ch)
                    if nbytes > MAX_XLSX_BYTES:
                        r.close()
                        dest.unlink(missing_ok=True)
                        return {**item, "local_path": "", "download_status": "TOO_LARGE"}
                    fh.write(ch)
            if nbytes < MIN_XLSX_BYTES:
                dest.unlink(missing_ok=True)
                return {**item, "local_path": "", "download_status": "TOO_SMALL"}
            # Quick magic-bytes sanity check (PK zip for xlsx/xlsm, D0CF11E0 for legacy xls)
            with open(dest, "rb") as fh:
                magic = fh.read(8)
            if not (magic[:2] == b"PK" or magic[:4] == b"\xd0\xcf\x11\xe0"):
                dest.unlink(missing_ok=True)
                return {**item, "local_path": "", "download_status": "INVALID_MAGIC"}
            return {**item, "local_path": str(dest), "size_bytes": nbytes, "download_status": "OK"}
        except Exception as exc:
            dest.unlink(missing_ok=True)
            if att == 2:
                return {**item, "local_path": "", "download_status": f"ERR:{str(exc)[:80]}"}
            time.sleep(1.0)
    return {**item, "local_path": "", "download_status": "FAILED"}


def tier_of_journal(journal: str) -> int:
    if TIER1_FLAGSHIP_RE.search(journal):
        return 1
    if TIER2_FLAGSHIP_RE.search(journal):
        return 2
    return 3


def main() -> None:
    t0 = time.time()
    rw_dois, rw_pmids = load_retraction_watch()
    already_audited, audited_counts = load_already_audited_pmcids()
    print(f"[1/4] Loaded Retraction Watch ({len(rw_dois)} DOIs, {len(rw_pmids)} PMIDs) & Excluded {len(already_audited)} already-audited PMCIDs: {audited_counts}", flush=True)

    # Pool 1: Untouched unflagged non-Nature-main papers from jieqing_papers.jsonl
    candidates_by_pmc: Dict[str, Dict[str, Any]] = {}
    with open(ROOT / "cohort_jieqing/jieqing_papers.jsonl", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            p = json.loads(line)
            pmcid = (p.get("pmcid") or "").strip()
            if not pmcid.startswith("PMC") or pmcid in already_audited:
                continue
            doi = (p.get("doi") or "").strip().lower()
            pmid = str(p.get("pmid") or "").strip()
            if p.get("is_retracted") or p.get("is_erratum") or p.get("is_eoc"):
                continue
            if doi in rw_dois or pmid in rw_pmids:
                continue
            j = (p.get("journal") or "").strip()
            if NATURE_MAIN_EXCL_RE.match(j):
                continue
            candidates_by_pmc[pmcid] = {
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": p.get("title", ""),
                "journal": j,
                "pub_year": int(p.get("pub_year") or 0),
                "nsfc_jieqing_grants": p.get("nsfc_jieqing_grants", []),
                "last_author": p.get("last_author", ""),
                "affiliations": p.get("affiliations", [])[:3],
                "source_pool": "jieqing_papers_jsonl_untouched",
            }
    print(f"  -> Pool 1 (untouched jsonl non-Nature-main): {len(candidates_by_pmc)} papers", flush=True)

    # Pool 2: Expanded 2010-2025 PubMed Non-Nature Flagship OA papers
    expanded = discover_pubmed_expanded_nonnature_flagships(
        existing_pmcids=already_audited | set(candidates_by_pmc.keys()),
        rw_dois=rw_dois,
        rw_pmids=rw_pmids,
    )
    for p in expanded:
        candidates_by_pmc[p["pmcid"]] = p

    # Rank candidates: Tier 1 (PNAS/SciAdv/eLife/CellRep/CellDiscov/EMBO/PLOSBiol/JCI/NAR/CellDeathDis/Oncogene/MolCancer) -> Tier 2 -> Tier 3, newest first (2026..2018)
    ranked = list(candidates_by_pmc.values())
    for p in ranked:
        p["journal_tier"] = tier_of_journal(p["journal"])
    ranked.sort(key=lambda p: (p["journal_tier"], -(p.get("pub_year") or 0), p["pmcid"]))

    tier_cnts = Counter(p["journal_tier"] for p in ranked)
    print(f"[2/4] Total untouched unflagged non-Nature candidates: {len(ranked)} (Tier1={tier_cnts[1]}, Tier2={tier_cnts[2]}, Tier3={tier_cnts[3]})", flush=True)

    # Probe AWS S3 in parallel (16 workers — blazingly fast, zero rate limit!)
    # Probe ALL Tier 1 + Tier 2 + up to 300 Tier 3 if needed (up to 1,100 total PMCIDs -> takes ~15s!)
    probe_list = [p for p in ranked if p["journal_tier"] <= 2] + [p for p in ranked if p["journal_tier"] == 3][:400]
    print(f"[3/4] Probing AWS S3 (pmc-oa-opendata) for {len(probe_list)} untouched PMCIDs (16 threads)...", flush=True)

    papers_with_s3_excel: List[Tuple[Dict[str, Any], List[Dict[str, Any]]]] = []
    probed = 0
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = [ex.submit(probe_s3_excel_for_pmcid, p) for p in probe_list]
        for fut in as_completed(futs):
            probed += 1
            p, xls_list = fut.result()
            if xls_list:
                papers_with_s3_excel.append((p, xls_list))
            if probed % 200 == 0 or probed == len(probe_list):
                tot_f = sum(len(x[1]) for x in papers_with_s3_excel)
                print(f"  -> Probed {probed}/{len(probe_list)} PMCIDs | papers w/ Excel: {len(papers_with_s3_excel)} | total Excel files found: {tot_f}", flush=True)

    # Sort discovered papers by Tier 1 -> Tier 2 -> Tier 3, prefer Source Data / Dataset naming!
    papers_with_s3_excel.sort(key=lambda pair: (pair[0]["journal_tier"], -(pair[0].get("pub_year") or 0), pair[0]["pmcid"]))

    def _file_prio(f: Dict[str, Any]) -> Tuple[int, int]:
        low = f["filename"].lower()
        is_sd = 0 if any(k in low for k in ("source", "sd", "data_s", "dataset", "fig", "table_s", "s1", "s2", "supp")) else 1
        is_xlsx = 0 if f["ext"] == ".xlsx" else 1
        return (is_sd, is_xlsx)

    selected_papers: Dict[str, Dict[str, Any]] = {}
    download_queue: List[Dict[str, Any]] = []
    journal_selected_cnt = Counter()

    for p, xls_list in papers_with_s3_excel:
        if len(selected_papers) >= TARGET_PAPERS_MAX or len(download_queue) >= TARGET_FILES_MAX:
            break
        xls_sorted = sorted(xls_list, key=_file_prio)
        picked = xls_sorted[:MAX_FILES_PER_PAPER]
        if len(download_queue) + len(picked) > TARGET_FILES_MAX:
            picked = picked[: max(1, TARGET_FILES_MAX - len(download_queue))]
        selected_papers[p["pmcid"]] = {**p, "selected_excel_count": len(picked), "total_s3_excel_count": len(xls_list)}
        journal_selected_cnt[p["journal"]] += 1
        download_queue.extend(picked)

    print(f"\n[4/4] Downloading {len(download_queue)} brand-new unflagged Excel files across {len(selected_papers)} untouched non-Nature flagship papers (12 threads)...", flush=True)
    downloaded: List[Dict[str, Any]] = []
    status_cnt = Counter()
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(download_one_excel, item) for item in download_queue]
        for fut in as_completed(futs):
            res = fut.result()
            status_cnt[res["download_status"]] += 1
            if res["download_status"] in ("OK", "CACHED"):
                downloaded.append(res)

    ok_pmcids = sorted({d["pmcid"] for d in downloaded})
    ext_cnt = Counter(d["ext"] for d in downloaded)
    tier_ok_cnt = Counter(selected_papers[pc]["journal_tier"] for pc in ok_pmcids)
    j_ok_cnt = Counter(selected_papers[pc]["journal"] for pc in ok_pmcids)

    manifest = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "excluded_already_audited_union": len(already_audited),
        "excluded_by_dir": audited_counts,
        "candidates_probed_on_s3": len(probe_list),
        "papers_found_with_s3_excel": len(papers_with_s3_excel),
        "total_s3_excel_objects_discovered": sum(len(x[1]) for x in papers_with_s3_excel),
        "papers_downloaded": len(ok_pmcids),
        "files_downloaded": len(downloaded),
        "download_status_counts": dict(status_cnt),
        "files_by_ext": dict(ext_cnt),
        "papers_by_tier": dict(tier_ok_cnt),
        "papers_by_journal_top30": dict(j_ok_cnt.most_common(30)),
        "papers": {pc: selected_papers[pc] for pc in ok_pmcids},
        "files": downloaded,
    }
    out_manifest = RES_DIR / "harvest_manifest.json"
    out_manifest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\n=== HARVEST SUMMARY ===", flush=True)
    print(json.dumps({k: v for k, v in manifest.items() if k not in ("papers", "files")}, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

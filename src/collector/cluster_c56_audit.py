#!/usr/bin/env python3
"""
Cluster C56 — 4-Hub Full Portfolio Harvest & 9-Layer Per-Workbook Zero-Timeout Forensic Audit on R2:
  - Hub C56-A: Sheng-Cai Lin (林圣彩院士) & Chen-Song Zhang (张宸崧) — XMU School of Life Sciences (2016-2026)
  - Hub C56-B: Qiao Wu (吴乔) — XMU School of Life Sciences (2016-2026)
  - Hub C56-C: Guohui Wan (万国辉) — SYSU School of Pharmaceutical Sciences (2018-2026)
  - Hub C56-D: Dongfang Zhou (周东方) — Southern Medical University (2018-2026)

Zero-overlap strictly enforced against c56_global_exclusions.json (C10, C26, C39, C5, C18, C23, C16, and all verified*.csv).
Includes .xlsx/.xls AND .zip (auto-extracting .xlsx/.xls), round-10 tail-preservation detector,
PMC XML statcheck + live NCBI E-utils GEO/PRJNA + ProteomeXchange Central verification, and RW/Errata baseline.
"""
from __future__ import annotations

import concurrent.futures
import csv
import datetime as dt
import io
import json
import math
import re
import sqlite3
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import httpx
import openpyxl

C26_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C26_xmu_you_baseline")
sys.path.insert(0, str(C26_DIR))
import cluster_c26_xmu_audit as c26

OUT_ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C56_xmu_lin_wu_wan_zhou")
EXCL_JSON = OUT_ROOT / "c56_global_exclusions.json"
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")

HUB_SPECS = [
    {
        "hub_id": "C56_A_ShengCai_Lin_ChenSong_Zhang",
        "label": "Sheng-Cai Lin & Chen-Song Zhang (XMU LifeSci)",
        "query": '("Lin, Sheng-Cai"[Author] OR "Lin SC"[Author] OR "Zhang, Chen-Song"[Author] OR "Zhang CS"[Author]) AND ("Xiamen University"[Affiliation] OR "Cellular Stress Biology"[Affiliation]) AND 2016:2026[dp]',
        "year_min": 2016,
        "rw_author_likes": ["%sheng-cai lin%", "%shengcai lin%", "%chen-song zhang%", "%chensong zhang%"],
        "rw_inst_like": "%xiamen%",
    },
    {
        "hub_id": "C56_B_Qiao_Wu",
        "label": "Qiao Wu (XMU LifeSci)",
        "query": '("Wu, Qiao"[Author] OR "Wu Q"[Author]) AND ("Xiamen University"[Affiliation] OR "Cellular Stress Biology"[Affiliation]) AND 2016:2026[dp]',
        "year_min": 2016,
        "rw_author_likes": ["%qiao wu%"],
        "rw_inst_like": "%xiamen%",
    },
    {
        "hub_id": "C56_C_Guohui_Wan",
        "label": "Guohui Wan (SYSU PharmSci)",
        "query": '("Wan, Guohui"[Author] OR "Wan, Guo-Hui"[Author] OR "Wan G"[Author]) AND ("Sun Yat-sen University"[Affiliation] OR "Zhongshan"[Affiliation]) AND 2018:2026[dp]',
        "year_min": 2018,
        "rw_author_likes": ["%guohui wan%", "%guo-hui wan%"],
        "rw_inst_like": "%sun yat%",
    },
    {
        "hub_id": "C56_D_Dongfang_Zhou",
        "label": "Dongfang Zhou (Southern Medical Univ)",
        "query": '("Zhou, Dongfang"[Author] OR "Zhou, Dong-Fang"[Author] OR "Zhou D"[Author]) AND ("Southern Medical University"[Affiliation] OR "Guangzhou"[Affiliation]) AND 2018:2026[dp]',
        "year_min": 2018,
        "rw_author_likes": ["%dongfang zhou%", "%dong-fang zhou%"],
        "rw_inst_like": "%southern medical%",
    },
]


def disambiguate_hub_author(hub_id: str, alist: List[ET.Element]) -> Tuple[bool, str, str]:
    """Verify exact target PI in PubMed XML AuthorList + Affiliation. Picks senior-most role if multiple match."""
    n = len(alist)
    if n == 0:
        return False, "", ""
    all_art_affs = " ; ".join(
        (af.text or "") for a in alist for af in a.findall(".//AffiliationInfo/Affiliation")
    ).lower()
    role_rank = {"LAST": 4, "CO-LAST": 3, "FIRST": 2, "MID": 1}
    matches: List[Tuple[int, str, str]] = []
    for idx, a in enumerate(alist, 1):
        ln = (a.findtext("LastName") or "").strip()
        fn = (a.findtext("ForeName") or "").strip()
        ln_l = ln.lower()
        fn_l = fn.lower()
        affs = " ; ".join((af.text or "") for af in a.findall(".//AffiliationInfo/Affiliation")).lower()
        eff_affs = affs if affs else all_art_affs
        role = "LAST" if idx == n else ("CO-LAST" if idx >= max(2, n - 2) else ("FIRST" if idx == 1 else "MID"))

        if hub_id == "C56_A_ShengCai_Lin_ChenSong_Zhang":
            is_lin = (ln_l == "lin" and ("sheng-cai" in fn_l or "shengcai" in fn_l or fn_l == "sheng cai"))
            is_zcs = (ln_l == "zhang" and ("chen-song" in fn_l or "chensong" in fn_l or fn_l == "chen song"))
            if (is_lin or is_zcs) and ("xiamen" in eff_affs or "cellular stress" in eff_affs):
                matches.append((role_rank[role], role, f"{fn} {ln}"))
        elif hub_id == "C56_B_Qiao_Wu":
            is_wu = (ln_l == "wu" and fn_l == "qiao")
            if is_wu and ("xiamen" in eff_affs or "cellular stress" in eff_affs):
                if not any(bad in eff_affs for bad in ("ocean", "marine", "economics", "law", "architecture", "physics")):
                    matches.append((role_rank[role], role, f"{fn} {ln}"))
        elif hub_id == "C56_C_Guohui_Wan":
            is_wan = (ln_l == "wan" and fn_l in ("guohui", "guo-hui", "guo hui"))
            if is_wan and ("sun yat" in eff_affs or "zhongshan" in eff_affs or "guangzhou" in eff_affs or "pharmaceut" in eff_affs):
                matches.append((role_rank[role], role, f"{fn} {ln}"))
        elif hub_id == "C56_D_Dongfang_Zhou":
            is_zhou = (ln_l == "zhou" and fn_l in ("dongfang", "dong-fang", "dong fang"))
            if is_zhou and ("southern medical" in eff_affs or "pharmaceut" in eff_affs or "guangzhou" in eff_affs):
                matches.append((role_rank[role], role, f"{fn} {ln}"))
    if not matches:
        return False, "", ""
    matches.sort(key=lambda x: x[0], reverse=True)
    best_role = matches[0][1]
    names = " & ".join(dict.fromkeys(m[2] for m in matches))
    return True, best_role, names


def fetch_hub_records(spec: Dict[str, Any]) -> List[Dict[str, Any]]:
    with httpx.Client(timeout=30.0) as cli:
        pmids = c26.pubmed_esearch(cli, spec["query"], retmax=400)
    recs: List[Dict[str, Any]] = []
    with httpx.Client(timeout=35.0) as cli:
        for i in range(0, len(pmids), 80):
            batch = pmids[i : i + 80]
            xml_txt = ""
            for att in range(4):
                try:
                    r = cli.get(
                        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                        params={"db": "pubmed", "id": ",".join(batch), "retmode": "xml"},
                        headers={"User-Agent": c26.UA},
                    )
                    if r.status_code == 200 and "<PubmedArticleSet" in r.text:
                        xml_txt = r.text
                        break
                except Exception:
                    pass
                time.sleep(1.0 * (att + 1))
            if not xml_txt:
                continue
            root = ET.fromstring(xml_txt)
            for art in root.findall(".//PubmedArticle"):
                alist = art.findall(".//AuthorList/Author")
                matched, pi_role, pi_name = disambiguate_hub_author(spec["hub_id"], alist)
                if not matched:
                    continue
                pub_year = 0
                for yp in [".//JournalIssue/PubDate/Year", ".//JournalIssue/PubDate/MedlineDate", ".//ArticleDate/Year"]:
                    yt = art.findtext(yp)
                    if yt:
                        m = re.search(r"(20\d{2})", yt)
                        if m:
                            pub_year = int(m.group(1))
                            break
                if pub_year and pub_year < spec["year_min"]:
                    continue
                pmid = art.findtext(".//MedlineCitation/PMID") or ""
                pmcid, doi = "", ""
                for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                    tp = aid.attrib.get("IdType")
                    if tp == "pmc" and aid.text:
                        pmcid = aid.text.strip()
                    elif tp == "doi" and aid.text:
                        doi = aid.text.strip().lower()
                journal = art.findtext(".//Journal/Title") or ""
                title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
                abstract = " ".join("".join(ab.itertext()) for ab in art.findall(".//Abstract/AbstractText"))
                ptypes = [pt.text.lower() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
                has_err = any("erratum" in pt or "correction" in pt for pt in ptypes) or bool(art.findall(".//CommentsCorrections[@RefType='ErratumIn']"))
                is_ret = any("retracted" in pt for pt in ptypes) or bool(art.findall(".//CommentsCorrections[@RefType='RetractionIn']"))
                is_review = any(pt in ("review", "editorial", "comment", "published erratum", "retraction of publication", "letter") for pt in ptypes)
                names = [f"{(a.findtext('ForeName') or '').strip()} {(a.findtext('LastName') or '').strip()}".strip() for a in alist]
                last_a = names[-1] if names else ""
                pk = pmcid if pmcid else f"PMID{pmid}"
                recs.append({
                    "hub_id": spec["hub_id"],
                    "pmid": pmid,
                    "pmcid": pmcid,
                    "doi": doi,
                    "paper_key": pk,
                    "pub_year": pub_year,
                    "journal": journal,
                    "title": title,
                    "abstract": abstract[:1500],
                    "n_authors": len(names),
                    "last_author": last_a,
                    "authors_brief": names[:3] + (["..."] + names[-2:] if len(names) > 5 else names[3:]),
                    "pi_matched": pi_name,
                    "pi_role": pi_role,
                    "has_erratum": has_err,
                    "is_retracted_pubmed": is_ret,
                    "is_review_or_comment": is_review,
                })
            time.sleep(0.35)
    return recs


def discover_excel_and_zip_urls(rec: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Discover both direct .xlsx/.xls AND .zip URLs (from S3, Springer/Nature ESM, eLife, BioC)."""
    excel_urls = c26.discover_excel_urls(rec)
    zip_urls: List[Dict[str, Any]] = []
    seen_z = set()

    def _addz(url: str, src: str, sz: int = 0):
        fn = urllib.parse.unquote(url.split("?")[0].split("/")[-1])
        k = fn.lower()
        if not k.endswith(".zip") or k in seen_z:
            return
        seen_z.add(k)
        zip_urls.append({"url": url, "filename": fn, "source": src, "size": sz})

    pmcid = rec.get("pmcid") or ""
    doi = (rec.get("doi") or "").lower()
    with httpx.Client(timeout=18.0, follow_redirects=True) as cli:
        if pmcid:
            try:
                r = cli.get(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.")
                if r.status_code == 200 and "<Contents>" in r.text:
                    root = ET.fromstring(r.text)
                    ns = "{http://s3.amazonaws.com/doc/2006-03-01/}"
                    for c in root.findall(f".//{ns}Contents"):
                        k = c.findtext(f"{ns}Key") or ""
                        sz = int(c.findtext(f"{ns}Size") or "0")
                        if k.lower().endswith(".zip") and sz <= 25 * 1024 * 1024:
                            _addz(f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(k, safe='/')}", "pmc_s3_zip", sz)
            except Exception:
                pass
        if doi.startswith(("10.1038/", "10.1186/", "10.1007/", "10.15252/")):
            landing = f"https://www.nature.com/articles/{doi.split('/', 1)[1]}" if doi.startswith("10.1038/") else f"https://doi.org/{doi}"
            try:
                r = cli.get(landing, headers={"User-Agent": c26.BROWSER_UA})
                if r.status_code == 200:
                    for m in re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.zip', r.text, re.I):
                        _addz(m, "springer_esm_zip")
            except Exception:
                pass
    return excel_urls, zip_urls


def download_and_extract_zip(task: Tuple[str, str, Dict[str, Any], Path]) -> List[Dict[str, Any]]:
    hub_id, pk, item, xlsx_root = task
    extracted: List[Dict[str, Any]] = []
    max_zip = 25 * 1024 * 1024
    if item.get("size", 0) > max_zip:
        return extracted
    try:
        with httpx.Client(timeout=28.0, follow_redirects=True) as cli:
            r = cli.get(item["url"], headers={"User-Agent": c26.BROWSER_UA})
            if r.status_code != 200 or len(r.content) > max_zip:
                return extracted
            if not zipfile.is_zipfile(io.BytesIO(r.content)):
                return extracted
            with zipfile.ZipFile(io.BytesIO(r.content)) as zf:
                for zn in zf.namelist():
                    if zn.startswith("__MACOSX") or Path(zn).name.startswith("._"):
                        continue
                    if zn.lower().endswith((".xlsx", ".xlsm", ".xls")):
                        data = zf.read(zn)
                        if 400 <= len(data) <= 18 * 1024 * 1024:
                            fn = re.sub(r"[^A-Za-z0-9._-]+", "_", f"zip_{Path(zn).name}").strip("._")
                            dest = xlsx_root / hub_id / pk / fn
                            dest.parent.mkdir(parents=True, exist_ok=True)
                            dest.write_bytes(data)
                            extracted.append({"pool": hub_id, "paper_key": pk, "filename": fn, "path": str(dest), "size": len(data), "status": "extracted_from_zip", "url": item["url"]})
    except Exception:
        pass
    return extracted


def audit_workbook_9layer(fp_str: str) -> Dict[str, Any]:
    """Run C26's 7-layer per-workbook zero-timeout audit + Layer 8 Round-Ten Tail-Preserving Fabrication scan!"""
    out = c26.audit_single_workbook(fp_str)
    out["round10_tail_hits"] = []
    fp = Path(fp_str)
    if not zipfile.is_zipfile(fp) or fp.stat().st_size > 15 * 1024 * 1024:
        return out
    try:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        for sn in wb.sheetnames[:60]:
            ws = wb[sn]
            hits = []
            for ri, rv in enumerate(ws.iter_rows(max_row=220, max_col=45, values_only=True), 1):
                fmap = defaultdict(list)
                for ci, v in enumerate(rv, 1):
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)) and abs(float(v)) >= 5.0:
                        s = f"{float(v):.6f}".rstrip("0")
                        if "." in s and len(s.split(".")[1]) >= 3:
                            tail = s.split(".")[1][:4]
                            if tail not in ("000", "500", "250", "750", "333", "667", "3333", "6667", "125", "375", "625", "875"):
                                fmap[tail].append((openpyxl.utils.get_column_letter(ci), float(v)))
                for tail, items in fmap.items():
                    if len(items) >= 2:
                        for a_i in range(len(items)):
                            for b_i in range(a_i + 1, len(items)):
                                c1, v1 = items[a_i]
                                c2, v2 = items[b_i]
                                diff = round(v2 - v1, 6)
                                if abs(diff) >= 10.0 and abs(diff - round(diff / 10.0) * 10.0) < 1e-4:
                                    hits.append(f"R{ri}:{c1}({v1})vs{c2}({v2})Δ={diff}")
                                    if len(hits) >= 12:
                                        break
                            if len(hits) >= 12:
                                break
                if len(hits) >= 12:
                    break
            if len(hits) >= 3:
                out["round10_tail_hits"].append({"sheet": sn, "count": len(hits), "samples": hits[:8]})
        wb.close()
    except Exception:
        pass
    return out


def run_xml_statcheck_and_accessions(papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Check statcheck regex + live GEO (NCBI E-utils db=gds) / PRJNA / ProteomeXchange Central across OA PMC XMLs."""
    stat_re = re.compile(r"\b([tFr])\s*\(\s*(\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*(?:\.\d+)?(?:[eE][+-]?\d+)?)")
    acc_re = re.compile(r"\b(GSE\d{4,8}|PRJNA\d{5,9}|PXD\d{6}|CRA\d{6})\b")
    stat_hits = []
    acc_map: Dict[str, List[str]] = defaultdict(list)

    with httpx.Client(timeout=25.0) as cli:
        for p in papers:
            if not p.get("pmcid"):
                continue
            blob = p.get("abstract") or ""
            try:
                r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": p["pmcid"], "retmode": "xml"}, headers={"User-Agent": c26.UA})
                if r.status_code == 200 and "<article" in r.text:
                    blob += "\n" + re.sub(r"<[^>]+>", " ", r.text)
            except Exception:
                pass
            for acc in set(acc_re.findall(blob)):
                acc_map[acc].append(f"{p['hub_id']}::{p['paper_key']}")
            for m in stat_re.finditer(blob):
                if len(stat_hits) < 60:
                    stat_hits.append({"hub": p["hub_id"], "paper": p["paper_key"], "match": m.group(0)[:90]})
            time.sleep(0.18)

    # Verify unique accessions live via official APIs (NCBI E-utils db=gds/bioproject + ProteomeXchange Central)
    acc_results = []
    with httpx.Client(timeout=22.0) as cli:
        for acc, owners in sorted(acc_map.items())[:80]:
            status = "UNKNOWN"
            detail = ""
            try:
                if acc.startswith("GSE"):
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": "gds", "term": f"{acc}[Accession]", "retmode": "json"}, headers={"User-Agent": c26.UA})
                    cnt = int(r.json().get("esearchresult", {}).get("count", "0"))
                    status = "LIVE_GEO" if cnt > 0 else "NOT_FOUND_GEO"
                    detail = f"gds_count={cnt}"
                elif acc.startswith("PRJNA"):
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": "bioproject", "term": f"{acc}[PRJA]", "retmode": "json"}, headers={"User-Agent": c26.UA})
                    cnt = int(r.json().get("esearchresult", {}).get("count", "0"))
                    status = "LIVE_BIOPROJECT" if cnt > 0 else "NOT_FOUND_BIOPROJECT"
                    detail = f"bp_count={cnt}"
                elif acc.startswith("PXD"):
                    r = cli.get(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=JSON", headers={"User-Agent": c26.UA})
                    if r.status_code == 200:
                        status = "LIVE_PX"
                        detail = "ProteomeXchange HTTP 200"
                    else:
                        status = f"PX_HTTP_{r.status_code}"
                        detail = r.text[:160].replace("\n", " ")
                elif acc.startswith("CRA"):
                    status = "GSA_CRA_UNCHECKED_API"
            except Exception as e:
                status = f"ERR:{type(e).__name__}"
            acc_results.append({"accession": acc, "status": status, "detail": detail, "papers": sorted(set(owners))[:5]})
            time.sleep(0.2)
    return {"statcheck_matches": stat_hits, "accessions_checked": acc_results}


def check_rw_hubs(all_papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    out = {"paper_rw_hits": [], "hub_author_rw": {}}
    if not RW_DB.is_file():
        return out
    con = sqlite3.connect(str(RW_DB))
    cur = con.cursor()
    for p in all_papers:
        if p.get("doi"):
            rows = cur.execute("SELECT record_id, original_doi, retraction_date, reason FROM retractions WHERE lower(original_doi)=?", (p["doi"],)).fetchall()
            if rows:
                out["paper_rw_hits"].append({"hub": p["hub_id"], "paper_key": p["paper_key"], "doi": p["doi"], "rw": rows})
    for spec in HUB_SPECS:
        conds = " OR ".join(["lower(author) LIKE ?" for _ in spec["rw_author_likes"]])
        params = list(spec["rw_author_likes"]) + [spec["rw_inst_like"]]
        rows = cur.execute(f"SELECT record_id, original_doi, journal, retraction_date, reason FROM retractions WHERE ({conds}) AND lower(institution) LIKE ?", params).fetchall()
        out["hub_author_rw"][spec["hub_id"]] = {"count": len(rows), "records": rows[:10]}
    con.close()
    return out


def summarize_signals(wb_list: List[Dict[str, Any]]) -> List[str]:
    PRISM_HDRS = ("mean diff", "mean 1", "mean 2", "predicted (ls)", "df", "q", "t", "se of diff", "ci of diff", "below threshold", "95.00% ci", "mean rank")
    hits = []
    for x in wb_list:
        fn = x.get("file", "?")
        for k in ["ooxml_rng", "ooxml_offset_scale", "round10_tail_hits", "seq6_hits", "kbd2_decimal_sheets", "eq3_float_sheets", "sym_midpoint_sheets", "tail_splice_sheets", "proteomics_dup_rows"]:
            for h in x.get(k) or []:
                hits.append(f"[{k}] {fn}: {str(h)[:220]}")
        for vf in x.get("v11_interesting") or []:
            loc = vf.get("location") or {}
            ha = str(loc.get("header_a", "")).lower()
            hb = str(loc.get("header_b", "")).lower()
            if any(ph in ha or ph in hb for ph in PRISM_HDRS):
                continue
            ev = vf.get("evidence") or {}
            hits.append(f"[v11-{vf.get('category')}] {fn}: {loc} | va={(ev.get('raw_values_a') or [])[:5]} vb={(ev.get('raw_values_b') or [])[:5]}")
    return hits


def main() -> None:
    t0 = time.monotonic()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    excl = json.loads(EXCL_JSON.read_text(encoding="utf-8"))
    excl_dois = set(excl.get("dois") or [])
    excl_pmcs = set(excl.get("pmcids") or [])
    excl_pmids = set(excl.get("pmids") or [])
    print(f"[C56] Loaded exclusions: {len(excl_dois)} DOIs, {len(excl_pmcs)} PMCIDs, {len(excl_pmids)} PMIDs", flush=True)

    hub_papers_all: Dict[str, List[Dict[str, Any]]] = {}
    hub_papers_new: Dict[str, List[Dict[str, Any]]] = {}
    hub_excluded: Dict[str, List[Dict[str, Any]]] = {}
    seen_global = set()

    for spec in HUB_SPECS:
        hid = spec["hub_id"]
        recs = fetch_hub_records(spec)
        new_list, ex_list = [], []
        for r in recs:
            # Deduplicate across hubs if any co-authored paper appears in 2 hubs
            dedup_id = r["doi"] or r["pmcid"] or r["pmid"]
            if dedup_id in seen_global:
                continue
            seen_global.add(dedup_id)
            in_ex = (
                (r["doi"] and r["doi"] in excl_dois)
                or (r["pmcid"] and r["pmcid"] in excl_pmcs)
                or (r["pmid"] and r["pmid"] in excl_pmids)
            )
            if in_ex:
                ex_list.append({"paper_key": r["paper_key"], "doi": r["doi"], "year": r["pub_year"], "journal": r["journal"], "reason": "prior_cluster_exclusion"})
            elif r["is_retracted_pubmed"]:
                ex_list.append({"paper_key": r["paper_key"], "doi": r["doi"], "year": r["pub_year"], "journal": r["journal"], "reason": "retracted_pubmed"})
            elif r["is_review_or_comment"]:
                ex_list.append({"paper_key": r["paper_key"], "doi": r["doi"], "year": r["pub_year"], "journal": r["journal"], "reason": "review_or_editorial"})
            else:
                new_list.append(r)
        hub_papers_all[hid] = recs
        hub_papers_new[hid] = new_list
        hub_excluded[hid] = ex_list
        print(f"[C56] {hid}: raw_disambig={len(recs)} | NEW_original_unretracted={len(new_list)} | excluded(prior/ret/rev)={len(ex_list)}", flush=True)

    all_new = [r for lst in hub_papers_new.values() for r in lst]
    print(f"[C56] Probing {len(all_new)} NEW unretracted papers across 4 hubs for open Excel + ZIP URLs (10 threads)...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        fmap = {ex.submit(discover_excel_and_zip_urls, r): r for r in all_new}
        for fut in concurrent.futures.as_completed(fmap):
            r = fmap[fut]
            try:
                eu, zu = fut.result()
            except Exception:
                eu, zu = [], []
            r["excel_urls"] = eu
            r["zip_urls"] = zu

    xlsx_root = OUT_ROOT / "xlsx"
    dl_tasks = []
    zip_tasks = []
    for r in all_new:
        for item in r["excel_urls"][:14]:
            dl_tasks.append((r["hub_id"], r["paper_key"], item, xlsx_root))
        if not r["excel_urls"] and r["zip_urls"]:
            for zitem in r["zip_urls"][:3]:
                zip_tasks.append((r["hub_id"], r["paper_key"], zitem, xlsx_root))

    print(f"[C56] Downloading {len(dl_tasks)} direct Excel files + inspecting {len(zip_tasks)} ZIP archives...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        dl_res = list(ex.map(c26.download_excel_one, dl_tasks))
        zip_res_lists = list(ex.map(download_and_extract_zip, zip_tasks))
    ok_files = [d for d in dl_res if d.get("path")]
    for zl in zip_res_lists:
        ok_files.extend(zl)
    print(f"[C56] Total valid Excel workbooks ready for 9-layer audit: {len(ok_files)}", flush=True)

    wb_by_key: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(max_workers=6) as pex:
        fmap = {pex.submit(audit_workbook_9layer, d["path"]): d for d in ok_files}
        for fut in concurrent.futures.as_completed(fmap):
            d = fmap[fut]
            try:
                ares = fut.result()
            except Exception as e:
                ares = {"file": d["filename"], "error": str(e)}
            wb_by_key[f"{d['pool']}::{d['paper_key']}"].append(ares)

    # Cross-paper 4-gram matching within each hub
    cross_hits: Dict[str, List[Dict[str, Any]]] = {}
    for spec in HUB_SPECS:
        hid = spec["hub_id"]
        gmap: Dict[Tuple[float, ...], List[str]] = defaultdict(list)
        for k, xlist in wb_by_key.items():
            if not k.startswith(hid + "::"):
                continue
            pk = k.split("::", 1)[1]
            for x in xlist:
                for g, sn, loc in x.get("cross_4grams") or []:
                    gmap[tuple(g)].append(f"{pk}/{x['file']}::{sn}!{loc}")
        ch = []
        for g, locs in gmap.items():
            pks = {l.split("/")[0] for l in locs}
            if len(pks) >= 2:
                ch.append({"vals": list(g), "papers": sorted(pks), "locs": locs[:6]})
                if len(ch) >= 20:
                    break
        cross_hits[hid] = ch

    # PMC XML statcheck + live accession verification across all NEW OA papers (prioritizing those with PMCID)
    oa_new = [r for r in all_new if r.get("pmcid")]
    print(f"[C56] Running PMC XML statcheck + live GEO/PRJNA/PXD checks on {len(oa_new)} OA papers...", flush=True)
    xml_checks = run_xml_statcheck_and_accessions(oa_new)

    # Retraction Watch baseline
    rw_res = check_rw_hubs([r for lst in hub_papers_all.values() for r in lst])

    # Build need_institutional_pdf.csv for all NEW unretracted original papers with 0 audited Excel workbooks
    need_pdf_rows = []
    for r in all_new:
        k = f"{r['hub_id']}::{r['paper_key']}"
        xl = wb_by_key.get(k) or []
        r["xlsx_audited_count"] = len(xl)
        r["excel_urls_count"] = len(r.get("excel_urls") or [])
        r["zip_urls_count"] = len(r.get("zip_urls") or [])
        if len(xl) == 0:
            need_pdf_rows.append({
                "hub_id": r["hub_id"],
                "paper_key": r["paper_key"],
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "year": r["pub_year"],
                "journal": r["journal"],
                "pi_matched": r["pi_matched"],
                "pi_role": r["pi_role"],
                "last_author": r["last_author"],
                "reason": "oa_pmc_no_public_excel" if r["pmcid"] else "paywalled_or_no_pmc_excel",
                "title": r["title"][:140],
            })
        r.pop("excel_urls", None)
        r.pop("zip_urls", None)
        r.pop("abstract", None)

    need_csv = OUT_ROOT / "need_institutional_pdf.csv"
    if need_pdf_rows:
        with need_csv.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(need_pdf_rows[0].keys()))
            w.writeheader()
            w.writerows(need_pdf_rows)

    raw_out = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round(time.monotonic() - t0, 1),
        "hub_papers_new": hub_papers_new,
        "hub_excluded": hub_excluded,
        "workbook_audits": dict(wb_by_key),
        "cross_paper_4gram_hits": cross_hits,
        "xml_statcheck_and_accessions": xml_checks,
        "rw_baseline": rw_res,
        "need_institutional_pdf_count": len(need_pdf_rows),
    }
    (OUT_ROOT / "c56_full_audit_raw.json").write_text(json.dumps(raw_out, indent=2, ensure_ascii=False), encoding="utf-8")

    # Emit compact human-readable triage printout
    tlines = []
    def tlog(m=""):
        tlines.append(str(m))
        print(m, flush=True)

    tlog("=" * 95)
    tlog(f"CLUSTER C56 COMPLETE HARVEST & TRIAGE SUMMARY (elapsed={raw_out['elapsed_seconds']}s)")
    tlog("=" * 95)
    tlog(f"RW paper hits: {rw_res['paper_rw_hits']}")
    tlog(f"RW hub author totals: { {k: v['count'] for k, v in rw_res['hub_author_rw'].items()} }")
    tlog(f"Cross-paper 4-gram hits: { {k: len(v) for k, v in cross_hits.items()} }")
    for hid, ch in cross_hits.items():
        for item in ch[:5]:
            tlog(f"  [CROSS4 {hid}] {item}")
    bad_accs = [a for a in xml_checks["accessions_checked"] if not a["status"].startswith("LIVE") and a["status"] != "GSA_CRA_UNCHECKED_API"]
    tlog(f"XML Accessions checked: {len(xml_checks['accessions_checked'])} | Non-LIVE: {len(bad_accs)} -> {bad_accs[:10]}")
    tlog(f"XML Statcheck regex matches: {len(xml_checks['statcheck_matches'])}")

    for spec in HUB_SPECS:
        hid = spec["hub_id"]
        plist = hub_papers_new[hid]
        aud = [p for p in plist if p["xlsx_audited_count"] > 0]
        errs = [p for p in hub_papers_all[hid] if p.get("has_erratum")]
        rets = [p for p in hub_papers_all[hid] if p.get("is_retracted_pubmed")]
        tot_x = sum(p["xlsx_audited_count"] for p in aud)
        tlog(f"\n{'#'*25} {hid} {'#'*25}")
        tlog(f"  Raw={len(hub_papers_all[hid])} | NEW_unret={len(plist)} | Excel_Audited={len(aud)} ({tot_x} xlsx) | NeedPDF={len(plist)-len(aud)} | Errata={len(errs)} | PubMedRet={len(rets)}")
        for er in errs:
            tlog(f"  [ERRATUM] {er['paper_key']} ({er['pub_year']} {er['journal']}) {er['doi']}")
        for p in sorted(aud, key=lambda x: (-x["pub_year"], x["paper_key"])):
            k = f"{hid}::{p['paper_key']}"
            hits = summarize_signals(wb_by_key.get(k) or [])
            tag = f"SIGNALS={len(hits)}" if hits else "ZERO_SIGNALS (CLEAN)"
            tlog(f"\n  PAPER {p['paper_key']:12s} ({p['pub_year']} {p['journal'][:28]:28s}) | {p['doi']} | PI={p['pi_matched']} [{p['pi_role']}] | LAST={p['last_author']} | xlsx={p['xlsx_audited_count']:2d} | {tag}")
            for h in hits[:14]:
                tlog(f"      {h}")
            if len(hits) > 14:
                tlog(f"      ... (+{len(hits)-14} more signals)")

    (OUT_ROOT / "c56_triage_out.txt").write_text("\n".join(tlines), encoding="utf-8")
    print(f"\n[C56] DONE! Saved triage ({len(tlines)} lines) to {OUT_ROOT / 'c56_triage_out.txt'}", flush=True)


if __name__ == "__main__":
    main()

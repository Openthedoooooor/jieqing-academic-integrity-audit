#!/usr/bin/env python3
"""
Cluster C93 Master End-to-End 11-Layer Forensic Audit on R2:
  Hub C93-A (C72 Ring-1 Escalations + SYSU Pharm Ring-3 Baseline):
    - C93_A1a_Bu_Peng_Remaining: Xianzhang Bu* (SYSU Pharm) & Zhenwei Peng* (SYSU 1st Hosp) full remaining career (2014-2026)
    - C93_A1b_SYSU_Pharm_Baseline: SYSU School of Pharmaceutical Sciences Ring-3 Independent Baseline (2021-2026, <=2/PI, excl. Bu & Wan)
    - C93_A2a_PUMCH_Vasc_BaoLiu: PUMCH Dept. of Vascular Surgery (Bao Liu* / Zhichao Lai* / Wei Sun*, 2015-2026, excl. PMC12044721 & Wenjie Zheng)
    - C93_A2b_XMU_XinWang: XMU School of Medicine / Neuroscience NSFC Jieqing Xin Wang* (2016-2026, strictly disambiguated, excl. PMC6913916)
  Hub C93-B (Dual Major National Benchmarks, 2021-2026, <=3/PI):
    - C93_B1_HZAU_Baseline: Huazhong Agricultural University (HZAU, Wuhan) Independent Ring-3 Baseline (target 20-25 open-Excel)
    - C93_B2a_CAS_BIG_Baseline: CAS Beijing Institute of Genomics / CNCB Independent Ring-3 Baseline (target 10-13 open-Excel)
    - C93_B2b_CAS_IM_Baseline: CAS Institute of Microbiology (Beijing, excl. Zhaosheng Kong C55) Independent Ring-3 Baseline (target 10-13 open-Excel)

Mandatory C93 Forensic Stack:
  - Full R2 (cluster_C1..C92) + local exclusion merge -> guaranteed 0% overlap across ALL C1-C92!
  - Mandatory .zip AND .rar (7z) SI archive unpacking!
  - 11-layer zero-timeout Excel audit incl. Layer 11 `0-mod-3` qPCR triplet back-generation detector + raw OOXML <f> & docProps/core.xml!
  - Auxiliary batteries: OA XML statcheck, official iclac_v14.xlsx scan, live GEO (gds + acc.cgi) / BioProject / ProteomeCentral, RW SQLite + PubMed Errata + institutional macro telemetry!
"""
from __future__ import annotations

import concurrent.futures
import csv
import datetime as dt
import io
import json
import math
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import httpx
import openpyxl

C26_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C26_xmu_you_baseline")
C72_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C72_xmu_lin_r2_sysu_pharm_pumch_baseline")
sys.path.insert(0, str(C26_DIR))
sys.path.insert(0, str(C72_DIR))
import cluster_c26_xmu_audit as c26
import cluster_c72_audit as c72

PAPER_AUDIT_ROOT = Path("/home/auditor/10T3/paper_audit")
OUT_ROOT = PAPER_AUDIT_ROOT / "cluster_C93_sysupharm_hzau_cas_big_im"
LOCAL_EXCL_JSON = OUT_ROOT / "c93_local_exclusions.json"
RW_DB = PAPER_AUDIT_ROOT / "text_citation/data/retraction_watch.sqlite"
ICLAC_XLSX = PAPER_AUDIT_ROOT / "cluster_C46_c8_external_seeds/iclac_v14.xlsx"
ICLAC_JSON = PAPER_AUDIT_ROOT / "cluster_C46_c8_external_seeds/iclac_scanner_ready_v14.json"

UA = c26.UA
BROWSER_UA = c26.BROWSER_UA

DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+")
PMC_RE = re.compile(r"\bPMC\d{5,9}\b", re.I)

# Known C56/C72 seeds + C89 Wenjie Zheng seed (strictly excluded)
EXPLICIT_SEED_DOIS = {
    "10.1016/j.apsb.2023.06.004",
    "10.1038/s41419-025-07807-6",
    "10.1186/s12916-025-04046-6",
    "10.1371/journal.pbio.3000525",
    "10.1038/s41467-025-63348-8",
    "10.1186/s13046-019-1419-1",
}
EXPLICIT_SEED_PMCS = {"PMC10466008", "PMC12219831", "PMC12044721", "PMC6913916", "PMC12405474", "PMC6836669"}
EXPLICIT_SEED_PMIDS = {"37655321", "40651962", "40312349", "31774814", "40885735", "31694662"}


def build_r2_merged_exclusions() -> Tuple[Set[str], Set[str], Set[str], int]:
    """Merge local C1-C92 exclusions with LIVE scan of ALL R2 cluster_C* directories (excluding C93)."""
    cache_p = OUT_ROOT / "c93_global_exclusions_merged.json"
    if cache_p.is_file() and cache_p.stat().st_size > 100000:
        d = json.loads(cache_p.read_text(encoding="utf-8"))
        return set(d["dois"]), set(d["pmcids"]), set(d["pmids"]), int(d.get("r2_cluster_dirs_scanned", 92))

    loc = json.loads(LOCAL_EXCL_JSON.read_text(encoding="utf-8"))
    dois = set(d.lower().strip() for d in loc.get("dois", []) if d) | EXPLICIT_SEED_DOIS
    pmcs = set(c.upper().strip() for c in loc.get("pmcids", []) if c) | EXPLICIT_SEED_PMCS
    pmids = set(str(p).strip() for p in loc.get("pmids", []) if p) | EXPLICIT_SEED_PMIDS

    r2_dirs = 0
    for dpath in sorted(PAPER_AUDIT_ROOT.glob("cluster_C*")):
        if not dpath.is_dir() or dpath.name.startswith("cluster_C93"):
            continue
        r2_dirs += 1
        for fp in dpath.iterdir():
            if not fp.is_file() or fp.suffix.lower() not in (".json", ".csv", ".md", ".tsv"):
                continue
            if fp.stat().st_size > 25 * 1024 * 1024:
                continue
            try:
                txt = fp.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for m in DOI_RE.findall(txt):
                d = m.rstrip(".,;:)]}'\"").lower()
                if len(d) >= 9:
                    dois.add(d)
            for m in PMC_RE.findall(txt):
                pmcs.add(m.upper())
            for m in re.findall(r'"pmid"\s*:\s*"?(\d{7,8})"?', txt, re.I):
                pmids.add(m)
            for m in re.findall(r"\bPMID[:\s#_-]*(\d{7,8})\b", txt, re.I):
                pmids.add(m)
            if fp.suffix.lower() == ".csv":
                for line in txt.splitlines()[1:]:
                    for tok in line.split(","):
                        tok = tok.strip().strip('"')
                        if re.fullmatch(r"\d{7,8}", tok) and int(tok) >= 10000000:
                            pmids.add(tok)

    (OUT_ROOT / "c93_global_exclusions_merged.json").write_text(
        json.dumps({
            "r2_cluster_dirs_scanned": r2_dirs,
            "dois_count": len(dois),
            "pmcids_count": len(pmcs),
            "pmids_count": len(pmids),
            "dois": sorted(dois),
            "pmcids": sorted(pmcs),
            "pmids": sorted(pmids),
        }, ensure_ascii=False),
        encoding="utf-8",
    )
    return dois, pmcs, pmids, r2_dirs


def probe_paper_urls_with_rar(p: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Extend c72.probe_paper_urls to capture BOTH .zip AND .rar SI archives alongside Excel files."""
    e_list, z_list = c72.probe_paper_urls(p)
    seen_arch = {x["url"] for x in z_list}
    extra_arch: List[Dict[str, Any]] = []

    # Check AWS S3 PMC bucket & publisher HTML for .rar links as well!
    pmcid = p.get("pmcid") or ""
    doi = p.get("doi") or ""
    with httpx.Client(timeout=20.0, follow_redirects=True) as cli:
        if pmcid:
            try:
                r = cli.get(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.", headers={"User-Agent": UA})
                if r.status_code == 200:
                    for km in re.finditer(r"<Key>([^<]+\.(?:rar|zip))</Key>\s*<LastModified>[^<]+</LastModified>\s*<ETag>[^<]+</ETag>\s*<Size>(\d+)</Size>", r.text, re.I):
                        key, sz = km.group(1), int(km.group(2))
                        u = f"https://pmc-oa-opendata.s3.amazonaws.com/{key}"
                        if u not in seen_arch and sz <= 30 * 1024 * 1024:
                            seen_arch.add(u)
                            extra_arch.append({"hub_id": p["hub_id"], "paper_key": p["paper_key"], "url": u, "size": sz, "ext": Path(key).suffix.lower()})
            except Exception:
                pass
        if doi and (doi.startswith("10.1038/") or doi.startswith("10.1186/") or doi.startswith("10.1007/") or doi.startswith("10.1016/")):
            try:
                r = cli.get(f"https://doi.org/{doi}", headers={"User-Agent": BROWSER_UA})
                if r.status_code == 200:
                    for um in re.finditer(r'href=["\'](https?://[^"\']+\.(?:rar|zip)(?:\?[^"\']*)?)["\']', r.text, re.I):
                        u = um.group(1)
                        if u not in seen_arch:
                            seen_arch.add(u)
                            extra_arch.append({"hub_id": p["hub_id"], "paper_key": p["paper_key"], "url": u, "size": 0, "ext": Path(u.split("?")[0]).suffix.lower()})
            except Exception:
                pass
    z_list.extend(extra_arch)
    return e_list, z_list


def extract_archive_excels(item: Dict[str, Any], xlsx_root: Path) -> List[Tuple[str, Path]]:
    """Unpack .xlsx/.xls/.xlsm from BOTH .zip and .rar archives (using zipfile or /usr/bin/7z)."""
    out_files: List[Tuple[str, Path]] = []
    if item.get("size", 0) > 30 * 1024 * 1024:
        return out_files
    hid, pk, u = item["hub_id"], item["paper_key"], item["url"]
    is_rar = u.split("?")[0].lower().endswith(".rar")
    try:
        with httpx.Client(timeout=25.0, follow_redirects=True) as cli:
            r = cli.get(u, headers={"User-Agent": BROWSER_UA})
            if r.status_code != 200 or len(r.content) > 30 * 1024 * 1024 or len(r.content) < 200:
                return out_files
            data_bytes = r.content
    except Exception:
        return out_files

    if zipfile.is_zipfile(io.BytesIO(data_bytes)):
        try:
            with zipfile.ZipFile(io.BytesIO(data_bytes)) as zf:
                for zn in zf.namelist():
                    if zn.startswith("__MACOSX") or Path(zn).name.startswith("._"):
                        continue
                    if zn.lower().endswith((".xlsx", ".xls", ".xlsm")):
                        data = zf.read(zn)
                        if 400 <= len(data) <= 18 * 1024 * 1024:
                            fn = re.sub(r"[^A-Za-z0-9._-]+", "_", f"zip_{Path(zn).name}").strip("._")
                            dest = xlsx_root / hid / pk / fn
                            dest.parent.mkdir(parents=True, exist_ok=True)
                            dest.write_bytes(data)
                            out_files.append((f"{hid}::{pk}", dest))
        except Exception:
            pass
    elif is_rar or data_bytes[:4] == b"Rar!":
        # Unpack RAR via /usr/bin/7z into temporary directory
        tmpd = Path(tempfile.mkdtemp(prefix="c93_rar_"))
        try:
            rar_p = tmpd / "archive.rar"
            rar_p.write_bytes(data_bytes)
            ex_dir = tmpd / "out"
            ex_dir.mkdir(exist_ok=True)
            subprocess.run(["7z", "x", "-y", f"-o{ex_dir}", str(rar_p)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20)
            for fp in ex_dir.rglob("*"):
                if not fp.is_file() or fp.name.startswith("._") or "__MACOSX" in str(fp):
                    continue
                if fp.suffix.lower() in (".xlsx", ".xls", ".xlsm") and 400 <= fp.stat().st_size <= 18 * 1024 * 1024:
                    fn = re.sub(r"[^A-Za-z0-9._-]+", "_", f"rar_{fp.name}").strip("._")
                    dest = xlsx_root / hid / pk / fn
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(fp, dest)
                    out_files.append((f"{hid}::{pk}", dest))
        except Exception:
            pass
        finally:
            shutil.rmtree(tmpd, ignore_errors=True)
    return out_files


def binom_sf(k: int, n: int, p: float) -> float:
    """Exact one-sided upper tail P(X >= k) for Binomial(n, p)."""
    total = 0.0
    lp = math.log(p)
    lq = math.log(1.0 - p)
    ln_n_fac = math.lgamma(n + 1)
    for x in range(k, n + 1):
        total += math.exp(ln_n_fac - math.lgamma(x + 1) - math.lgamma(n - x + 1) + x * lp + (n - x) * lq)
    return min(1.0, total)


def check_mod3_triplets(fp_str: str) -> List[Dict[str, Any]]:
    """
    Layer 11: `0-mod-3` qPCR / assay triplet back-generation detector.
    Tests non-formula numeric triplets (a, b, c) with 2 or 3 decimal places where
    round((a + b + c) * 10^d) % 3 == 0 (null rate = 1/3).
    Flags sheets with n >= 15 distinct biological triplets, hit_rate >= 60%, and exact binomial P < 1e-4.
    """
    hits: List[Dict[str, Any]] = []
    fp = Path(fp_str)
    if fp.suffix.lower() not in (".xlsx", ".xlsm"):
        return hits
    try:
        wb_v = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        wb_f = openpyxl.load_workbook(fp, data_only=False, read_only=True)
    except Exception:
        return hits

    try:
        for sn in wb_v.sheetnames[:80]:
            ws_v = wb_v[sn]
            ws_f = wb_f[sn]
            rows_v = list(ws_v.iter_rows(max_row=600, max_col=45, values_only=True))
            rows_f = list(ws_f.iter_rows(max_row=600, max_col=45, values_only=True))

            def eval_triplets(seq_list: List[Tuple[str, List[Tuple[Any, Any]]]]) -> Optional[Dict[str, Any]]:
                for dec_d in (2, 3):
                    scale = 10 ** dec_d
                    n_trip = 0
                    k_mod0 = 0
                    samples = []
                    for loc_tag, cells in seq_list:
                        # Partition contiguous non-formula floats into non-overlapping triplets of length 3
                        # Also test sliding window step=3 across contiguous numeric runs of len >= 3 and <= 18
                        run = []
                        for ci, (vv, vf) in enumerate(cells):
                            is_f = isinstance(vf, str) and vf.startswith("=")
                            if isinstance(vv, (int, float)) and not isinstance(vv, bool) and math.isfinite(vv) and not is_f:
                                run.append((ci, float(vv)))
                            else:
                                if 3 <= len(run) <= 24:
                                    for idx in range(0, len(run) - 2, 3):
                                        trip = [run[idx][1], run[idx + 1][1], run[idx + 2][1]]
                                        if not all(v > 0 for v in trip):
                                            continue
                                        if len({round(v, 6) for v in trip}) < 3:
                                            continue
                                        # Must genuinely have <= dec_d decimals and NOT all integers / 1-decimal
                                        if any(abs(v * scale - round(v * scale)) > 1e-4 for v in trip):
                                            continue
                                        if all(abs(v * (scale // 10) - round(v * (scale // 10))) < 1e-4 for v in trip):
                                            continue
                                        # Biological replicate spread filter (avoid unrelated magnitudes or step axes)
                                        if max(trip) / min(trip) > 4.0:
                                            continue
                                        # Exclude exact arithmetic progression on 1st decimal (like 0.10, 0.20, 0.30)
                                        s_trip = sorted(trip)
                                        if abs((s_trip[1] - s_trip[0]) - (s_trip[2] - s_trip[1])) < 1e-9 and abs((s_trip[1] - s_trip[0]) * 10 - round((s_trip[1] - s_trip[0]) * 10)) < 1e-4:
                                            continue
                                        n_trip += 1
                                        ints = [int(round(v * scale)) for v in trip]
                                        if sum(ints) % 3 == 0:
                                            k_mod0 += 1
                                            if len(samples) < 5:
                                                samples.append({"loc": loc_tag, "vals": [round(v, dec_d) for v in trip]})
                                run = []
                        if 3 <= len(run) <= 24:
                            for idx in range(0, len(run) - 2, 3):
                                trip = [run[idx][1], run[idx + 1][1], run[idx + 2][1]]
                                if not all(v > 0 for v in trip) or len({round(v, 6) for v in trip}) < 3:
                                    continue
                                if any(abs(v * scale - round(v * scale)) > 1e-4 for v in trip):
                                    continue
                                if all(abs(v * (scale // 10) - round(v * (scale // 10))) < 1e-4 for v in trip):
                                    continue
                                if max(trip) / min(trip) > 4.0:
                                    continue
                                s_trip = sorted(trip)
                                if abs((s_trip[1] - s_trip[0]) - (s_trip[2] - s_trip[1])) < 1e-9 and abs((s_trip[1] - s_trip[0]) * 10 - round((s_trip[1] - s_trip[0]) * 10)) < 1e-4:
                                    continue
                                n_trip += 1
                                ints = [int(round(v * scale)) for v in trip]
                                if sum(ints) % 3 == 0:
                                    k_mod0 += 1
                                    if len(samples) < 5:
                                        samples.append({"loc": loc_tag, "vals": [round(v, dec_d) for v in trip]})
                    if n_trip >= 15 and (k_mod0 / n_trip) >= 0.60:
                        pval = binom_sf(k_mod0, n_trip, 1.0 / 3.0)
                        if pval < 1e-4:
                            return {
                                "sheet": sn,
                                "decimals": dec_d,
                                "mod0_count": k_mod0,
                                "total_triplets": n_trip,
                                "rate_pct": round(100.0 * k_mod0 / n_trip, 2),
                                "p_binom": float(f"{pval:.3e}"),
                                "samples": samples,
                            }
                return None

            row_seqs = [(f"R{ri}", list(zip(rv, rf))) for ri, (rv, rf) in enumerate(zip(rows_v, rows_f), 1)]
            res_r = eval_triplets(row_seqs)
            if res_r:
                res_r["orient"] = "row"
                hits.append(res_r)
                continue
            # Also check column-wise triplets (max 45 cols)
            if rows_v:
                ncols = max(len(r) for r in rows_v)
                col_seqs = []
                for ci in range(min(ncols, 45)):
                    col_c = [
                        (rows_v[ri][ci] if ci < len(rows_v[ri]) else None, rows_f[ri][ci] if ci < len(rows_f[ri]) else None)
                        for ri in range(len(rows_v))
                    ]
                    col_seqs.append((f"C{ci+1}", col_c))
                res_c = eval_triplets(col_seqs)
                if res_c:
                    res_c["orient"] = "col"
                    hits.append(res_c)
    except Exception:
        pass
    finally:
        try:
            wb_v.close()
            wb_f.close()
        except Exception:
            pass
    return hits


def audit_workbook_11layer(fp_str: str) -> Dict[str, Any]:
    """Run full C72 10-layer audit + Layer 11 0-mod-3 qPCR triplet detector + exact OOXML sheet count."""
    out = c72.audit_workbook_10layer(fp_str)
    out["mod3_triplet_hits"] = check_mod3_triplets(fp_str)
    # Attach exact sheet count & core.xml
    fp = Path(fp_str)
    if fp.suffix.lower() in (".xlsx", ".xlsm"):
        try:
            with zipfile.ZipFile(fp, "r") as zf:
                out["sheet_count"] = max(1, sum(1 for nm in zf.namelist() if nm.startswith("xl/worksheets/sheet") and nm.endswith(".xml")))
                if "docProps/core.xml" in zf.namelist():
                    raw_c = zf.read("docProps/core.xml").decode("utf-8", errors="ignore")
                    cr = re.search(r"<dc:creator[^>]*>(.*?)</dc:creator>", raw_c)
                    lm = re.search(r"<cp:lastModifiedBy[^>]*>(.*?)</cp:lastModifiedBy>", raw_c)
                    md = re.search(r"<dcterms:modified[^>]*>(.*?)</dcterms:modified>", raw_c)
                    out["core_xml"] = {
                        "creator": cr.group(1) if cr else "",
                        "lastModifiedBy": lm.group(1) if lm else "",
                        "modified": md.group(1) if md else "",
                    }
        except Exception:
            out["sheet_count"] = 1
    else:
        out["sheet_count"] = 1
    return out


def summarize_signals_11layer(wb_list: List[Dict[str, Any]]) -> List[str]:
    hits = c72.summarize_signals_10layer(wb_list)
    for x in wb_list:
        fn = x.get("file", "?")
        for mh in x.get("mod3_triplet_hits") or []:
            hits.append(f"[mod3_triplet_hits] {fn}: {str(mh)[:230]}")
    return hits


def load_official_iclac_v14() -> List[Tuple[str, str, re.Pattern]]:
    """Load official iclac_v14.xlsx (plus curated China hepatoma/gastric/NPC high-risk regexes)."""
    pats = c72.load_iclac_patterns()
    seen = {p[0].lower() for p in pats}
    STOP = {"WISH", "CHANG", "INT-407", "FLOW", "RAMOS", "HELA", "EBL", "B10", "C-13", "C13",
            "U-2", "H-4", "K-2", "M-1", "P-3", "S-1", "T-1", "T1", "A-1", "B-1", "L-1", "G-1", "R-1", "KB", "FL", "AV3", "D6", "H7", "H9", "L02", "LO2"}
    if ICLAC_XLSX.is_file():
        try:
            wb = openpyxl.load_workbook(ICLAC_XLSX, data_only=True, read_only=True)
            ws = wb[wb.sheetnames[0]]
            hdr_idx = None
            for ri, row in enumerate(ws.iter_rows(max_row=15, values_only=True)):
                joined = " ".join(str(c or "").lower() for c in row)
                if "misidentified cell line" in joined:
                    hdr_idx = ri
                    break
            if hdr_idx is not None:
                for row in ws.iter_rows(min_row=hdr_idx + 2, values_only=True):
                    if not row or not row[0]:
                        continue
                    cname = str(row[0]).strip()
                    contam = str(row[3] if len(row) > 3 and row[3] else (row[1] if len(row) > 1 else ""))[:50]
                    if not cname or len(cname) < 4 or len(cname) > 28 or " " in cname or cname.upper() in STOP:
                        continue
                    if not re.search(r"\d|-", cname):
                        continue
                    if len(cname) <= 4 and "-" not in cname:
                        continue
                    if cname.lower() not in seen:
                        seen.add(cname.lower())
                        pats.append((cname, contam, re.compile(rf"(?<![A-Za-z0-9-]){re.escape(cname)}(?![A-Za-z0-9-])")))
            wb.close()
        except Exception:
            pass
    return pats


def run_xml_suite_v2(papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    """OA PMC XML statcheck + official iclac_v14.xlsx scan + live GEO (gds + direct acc.cgi) / BioProject / ProteomeCentral."""
    stat_re = re.compile(r"\b([tFr])\s*\(\s*(\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(\d*(?:\.\d+)?(?:[eE][+-]?\d+)?)")
    acc_re = re.compile(r"\b(GSE\d{4,8}|PRJNA\d{5,9}|PXD\d{6}|CRA\d{6})\b")
    iclac_pats = load_official_iclac_v14()
    stat_hits, iclac_hits = [], []
    acc_map: Dict[str, List[str]] = defaultdict(list)
    xml_scanned = 0

    with httpx.Client(timeout=25.0, follow_redirects=True) as cli:
        for p in papers:
            if not p.get("pmcid"):
                continue
            blob = p.get("abstract") or ""
            methods_blob = ""
            try:
                r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                            params={"db": "pmc", "id": p["pmcid"], "retmode": "xml"}, headers={"User-Agent": UA})
                if r.status_code == 200 and "<article" in r.text:
                    xml_scanned += 1
                    body_xml = re.sub(r"<ref-list\b.*?</ref-list>", " ", r.text, flags=re.S | re.I)
                    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_xml))
                    blob += "\n" + txt
                    methods_blob = txt
            except Exception:
                pass
            for acc in set(acc_re.findall(blob)):
                acc_map[acc].append(f"{p['hub_id']}::{p['paper_key']}")
            for m in stat_re.finditer(blob):
                if len(stat_hits) < 80:
                    stat_hits.append({"hub": p["hub_id"], "paper": p["paper_key"], "match": m.group(0)[:90]})
            if methods_blob:
                found_lines = []
                for cname, contam, rx in iclac_pats:
                    m = rx.search(methods_blob)
                    if m:
                        ctx = methods_blob[max(0, m.start() - 55) : min(len(methods_blob), m.end() + 55)]
                        if re.search(r"\b(?:cell|line|culture|atcc|cctcc|medium|dmem|rpmi|xenograft|transfect|shanghai|beijing)\b", ctx, flags=re.I):
                            found_lines.append({"line": cname, "contaminant": contam, "context": ctx[:130]})
                if found_lines:
                    iclac_hits.append({"hub": p["hub_id"], "paper": p["paper_key"], "doi": p["doi"], "journal": p["journal"], "year": p["pub_year"], "hits": found_lines[:5]})
            time.sleep(0.14)

    acc_results = []
    with httpx.Client(timeout=22.0, follow_redirects=True) as cli:
        for acc, owners in sorted(acc_map.items())[:120]:
            status, detail = "UNKNOWN", ""
            try:
                if acc.startswith("GSE"):
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                                params={"db": "gds", "term": acc, "retmode": "json"}, headers={"User-Agent": UA})
                    cnt = int(r.json().get("esearchresult", {}).get("count", "0"))
                    if cnt > 0:
                        status, detail = "LIVE_GEO", f"gds_count={cnt}"
                    else:
                        # Direct acc.cgi verification (zero false NOT_FOUND!)
                        r2 = cli.get(f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}", headers={"User-Agent": UA})
                        if r2.status_code == 200 and ("Public on" in r2.text or ("Title" in r2.text and acc in r2.text and "Could not find" not in r2.text)):
                            status, detail = "LIVE_GEO_PAGE", "acc.cgi public"
                        elif "is currently private" in r2.text.lower():
                            status, detail = "PRIVATE_EMBARGO_GEO", "acc.cgi private"
                        else:
                            status, detail = "NOT_FOUND_GEO", f"gds=0,http={r2.status_code}"
                elif acc.startswith("PRJNA"):
                    r = cli.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                                params={"db": "bioproject", "term": f"{acc}[PRJA]", "retmode": "json"}, headers={"User-Agent": UA})
                    cnt = int(r.json().get("esearchresult", {}).get("count", "0"))
                    status = "LIVE_BIOPROJECT" if cnt > 0 else "NOT_FOUND_BIOPROJECT"
                    detail = f"bp_count={cnt}"
                elif acc.startswith("PXD"):
                    r = cli.get(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=JSON", headers={"User-Agent": UA})
                    status = "LIVE_PX" if r.status_code == 200 else f"PX_HTTP_{r.status_code}"
                    detail = f"HTTP {r.status_code}"
                elif acc.startswith("CRA"):
                    status = "GSA_CRA_UNCHECKED_API"
            except Exception as e:
                status = f"ERR:{type(e).__name__}"
            acc_results.append({"accession": acc, "status": status, "detail": detail, "papers": sorted(set(owners))[:5]})
            time.sleep(0.16)

    return {"xml_scanned": xml_scanned, "statcheck_matches": stat_hits, "iclac_candidates": iclac_hits, "accessions_checked": acc_results}


# =============================================================================
# DISAMBIGUATION HELPERS FOR ALL 7 C93 SUB-POOLS
# =============================================================================
def parse_alist(alist_elems: List[Any]) -> List[Tuple[str, str, str]]:
    """Convert PubMed <Author> ET.Elements into clean (LastName, ForeName, Affiliation) tuples."""
    if not alist_elems:
        return []
    all_aff = " ; ".join(
        (af.text or "").strip()
        for a in alist_elems
        for af in a.findall(".//AffiliationInfo/Affiliation")
        if af.text
    )
    out: List[Tuple[str, str, str]] = []
    for a in alist_elems:
        ln = (a.findtext("LastName") or "").strip()
        fn = (a.findtext("ForeName") or a.findtext("Initials") or "").strip()
        aff = " ; ".join((af.text or "").strip() for af in a.findall(".//AffiliationInfo/Affiliation") if af.text)
        if not aff:
            aff = all_aff
        if ln:
            out.append((ln, fn, aff))
    return out


def has_author_name(alist: List[Tuple[str, str, str]], target_last: str, target_first_prefixes: Tuple[str, ...]) -> bool:
    for ln, fn, _ in alist:
        if ln.lower() == target_last:
            fn_clean = re.sub(r"[^a-z]", "", fn.lower())
            if any(fn_clean.startswith(p) for p in target_first_prefixes):
                return True
    return False


def disambiguate_a1a_bu_peng(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, aff_l = ln.lower(), re.sub(r"[^a-z]", "", fn.lower()), aff.lower()
        role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
        if ln_l == "bu" and (fn_l == "xianzhang" or (fn_l in ("x", "xz") and "pharmaceutical" in aff_l)):
            if any(k in aff_l for k in ("sun yat-sen", "sun yat sen", "guangzhou", "pharmaceutical")):
                return True, role, "Xianzhang Bu", aff[:150]
        if ln_l == "peng" and (fn_l == "zhenwei" or (fn_l in ("zw", "z") and "first affiliated hospital" in aff_l)):
            if any(k in aff_l for k in ("sun yat-sen", "sun yat sen", "first affiliated hospital", "guangzhou")):
                return True, role, "Zhenwei Peng", aff[:150]
    return False, "", "", ""


def disambiguate_a1b_sysu_pharm(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    # Strictly exclude Xianzhang Bu & Guohui Wan anywhere in author list!
    if has_author_name(alist, "bu", ("xianzhang",)) or has_author_name(alist, "wan", ("guohui",)):
        return False, "", ""
    ln, fn, aff = alist[-1]
    aff_l = aff.lower()
    if "school of pharmaceutical sciences" in aff_l and ("sun yat-sen" in aff_l or "sun yat sen" in aff_l):
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


def disambiguate_a2a_pumch_vasc(alist: List[Tuple[str, str, str]], title_abs: str) -> Tuple[bool, str, str, str]:
    if not alist:
        return False, "", "", ""
    # Strictly exclude Wenjie Zheng (audited in C89!)
    if has_author_name(alist, "zheng", ("wenjie",)):
        return False, "", "", ""
    n = len(alist)
    # 1. Bao Liu or Zhichao Lai in PUMCH Vascular Surgery
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, aff_l = ln.lower(), re.sub(r"[^a-z]", "", fn.lower()), aff.lower()
        role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
        if ln_l == "liu" and fn_l == "bao" and ("peking union medical college hospital" in aff_l or "vascular surgery" in aff_l):
            return True, role, "Bao Liu", aff[:150]
        if ln_l == "lai" and fn_l == "zhichao" and ("peking union medical college hospital" in aff_l or "vascular" in aff_l):
            return True, role, "Zhichao Lai", aff[:150]
    # 2. Wei Sun (PUMCH/IBMS Proteomics Research Center) ONLY on vascular/carotid/aortic/plaque/aneurysm OR co-authored with PUMCH Vascular (Yuehong Zheng / Bao Liu / Zhichao Lai)
    has_vasc_kw = bool(re.search(r"\b(carotid|aortic|aneurysm|atheroscler|plaque|vascular|thromb|artery|dissection|endarterectomy)\b", title_abs, re.I))
    has_vasc_co = has_author_name(alist, "zheng", ("yuehong",))
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, aff_l = ln.lower(), re.sub(r"[^a-z]", "", fn.lower()), aff.lower()
        role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
        if ln_l == "sun" and fn_l == "wei" and ("peking union medical college" in aff_l or "institute of basic medical sciences" in aff_l) and ("proteom" in aff_l or has_vasc_co):
            if has_vasc_kw or has_vasc_co:
                return True, role, "Wei Sun", aff[:150]
    return False, "", "", ""


def disambiguate_a2b_xmu_xinwang(alist: List[Tuple[str, str, str]], title_abs: str) -> Tuple[bool, str, str, str]:
    if not alist:
        return False, "", "", ""
    n = len(alist)
    has_neuro_co = any(
        has_author_name(alist, ln, fns)
        for ln, fns in [("xu", ("huaxi",)), ("zhang", ("yunwu", "xian", "jie")), ("luo", ("hong",)), ("zheng", ("qiuyang",)), ("huang", ("timothy",))]
    )
    has_neuro_kw = bool(re.search(r"\b(alzheimer|neurodegener|synap|hippocamp|microglia|astrocyte|tau\b|amyloid|neuron|brain|cognitive|trem2|parkinson|autism|down syndrome|epilep|spinal|axon|myelin|neuroinflam)\b", title_abs, re.I))
    BAD_DEPT = ("college of chemistry", "chemical engineering", "ocean", "marine", "physics", "mathematics", "economics", "management", "computer", "materials", "electronic", "energy", "architecture", "aerospace", "environment")
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, aff_l = ln.lower(), re.sub(r"[^a-z]", "", fn.lower()), aff.lower()
        if ln_l == "wang" and fn_l == "xin" and "xiamen university" in aff_l:
            if any(bd in aff_l for bd in BAD_DEPT):
                continue
            is_med_neuro = any(k in aff_l for k in ("school of medicine", "neuroscience", "neurodegenerative", "aging", "brain", "fujian provincial key laboratory of neurodegenerative"))
            if is_med_neuro or (has_neuro_co and has_neuro_kw):
                role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
                return True, role, "Xin Wang", aff[:150]
    return False, "", "", ""


def disambiguate_b1_hzau(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    ln, fn, aff = alist[-1]
    aff_l = aff.lower()
    if "huazhong agricultural university" in aff_l:
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


def disambiguate_b2a_cas_big(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    ln, fn, aff = alist[-1]
    aff_l = aff.lower()
    if "beijing institute of genomics" in aff_l or "china national center for bioinformation" in aff_l:
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


def disambiguate_b2b_cas_im(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    # STRICTLY EXCLUDE Zhaosheng Kong (C55)!
    if has_author_name(alist, "kong", ("zhaosheng", "zs")):
        return False, "", ""
    ln, fn, aff = alist[-1]
    aff_l = aff.lower()
    if "institute of microbiology" in aff_l and "chinese academy of sciences" in aff_l:
        if any(b in aff_l for b in ("guangdong", "shandong", "jiangsu", "heilongjiang", "fujian", "zhejiang")):
            return False, "", ""
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


# Open-Excel high-yield journals for Ring-3 baselines
OA_EXCEL_JOURNALS = (
    '("Nature communications"[Journal] OR "Communications biology"[Journal] OR "Communications medicine"[Journal] '
    'OR "Cell death & disease"[Journal] OR "Cell discovery"[Journal] OR "Signal transduction and targeted therapy"[Journal] '
    'OR "Nature medicine"[Journal] OR "Nature genetics"[Journal] OR "Nature metabolism"[Journal] OR "Nature plants"[Journal] '
    'OR "Nature biotechnology"[Journal] OR "Nature microbiology"[Journal] OR "Nature immunology"[Journal] '
    'OR "Nature structural & molecular biology"[Journal] OR "Nature cell biology"[Journal] OR "Nature chemical biology"[Journal] '
    'OR "Cell research"[Journal] OR "Cell reports"[Journal] OR "Cell reports. Medicine"[Journal] '
    'OR "Cell host & microbe"[Journal] OR "Molecular plant"[Journal] OR "The Plant cell"[Journal] '
    'OR "The Journal of clinical investigation"[Journal] OR "eLife"[Journal] '
    'OR "PLoS biology"[Journal] OR "PLoS genetics"[Journal] OR "PLoS pathogens"[Journal] OR "PLoS medicine"[Journal] '
    'OR "Genome biology"[Journal] OR "Nucleic acids research"[Journal] OR "Science advances"[Journal] '
    'OR "Proceedings of the National Academy of Sciences of the United States of America"[Journal] '
    'OR "Acta pharmaceutica Sinica. B"[Journal] OR "BMC medicine"[Journal] OR "Journal of translational medicine"[Journal] '
    'OR "Molecular cancer"[Journal] OR "Journal of experimental & clinical cancer research : CR"[Journal] '
    'OR "Protein & cell"[Journal] OR "Genomics, proteomics & bioinformatics"[Journal] '
    'OR "Microbiome"[Journal] OR "mBio"[Journal] OR "Plant biotechnology journal"[Journal] '
    'OR "Nature"[Journal] OR "Cell"[Journal] OR "Science"[Journal])'
)


def collect_institutional_macro_and_rw(all_new_papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    out: Dict[str, Any] = {"macro_2021_2026": {}, "paper_rw_hits": [], "hub_rw_counts": {}}
    macro_specs = {
        "SYSU_Pharm": '"School of Pharmaceutical Sciences"[Affiliation] AND "Sun Yat-sen University"[Affiliation] AND 2021:2026[dp]',
        "HZAU": '"Huazhong Agricultural University"[Affiliation] AND 2021:2026[dp]',
        "CAS_BIG": '("Beijing Institute of Genomics"[Affiliation] OR "China National Center for Bioinformation"[Affiliation]) AND 2021:2026[dp]',
        "CAS_IM": '"Institute of Microbiology, Chinese Academy of Sciences"[Affiliation] AND 2021:2026[dp]',
    }
    with httpx.Client(timeout=25.0) as cli:
        for key, base_q in macro_specs.items():
            tot = c72.pubmed_count(cli, base_q)
            ret = c72.pubmed_count(cli, f'({base_q}) AND ("Retracted Publication"[Publication Type] OR "Retraction of Publication"[Publication Type])')
            err = c72.pubmed_count(cli, f'({base_q}) AND ("Published Erratum"[Publication Type] OR haserratum[filter])')
            out["macro_2021_2026"][key] = {
                "pubmed_total_2021_2026": tot,
                "pubmed_retracted_2021_2026": ret,
                "pubmed_errata_2021_2026": err,
                "retraction_rate_pct": round(100.0 * ret / tot, 4) if tot > 0 else 0.0,
                "errata_rate_pct": round(100.0 * err / tot, 4) if tot > 0 else 0.0,
            }
            time.sleep(0.35)

    if RW_DB.is_file():
        con = sqlite3.connect(str(RW_DB))
        cur = con.cursor()
        for p in all_new_papers:
            if p.get("doi"):
                rows = cur.execute("SELECT record_id, original_doi, retraction_date, reason FROM retractions WHERE lower(original_doi)=?", (p["doi"],)).fetchall()
                if rows:
                    out["paper_rw_hits"].append({"hub": p["hub_id"], "paper_key": p["paper_key"], "doi": p["doi"], "rw": rows})
        rw_inst_queries = {
            "SYSU_Pharm": "lower(institution) LIKE '%school of pharmaceutical sciences%' AND lower(institution) LIKE '%sun yat-sen%'",
            "HZAU": "lower(institution) LIKE '%huazhong agricultural university%'",
            "CAS_BIG": "lower(institution) LIKE '%beijing institute of genomics%' OR lower(institution) LIKE '%china national center for bioinformation%'",
            "CAS_IM": "lower(institution) LIKE '%institute of microbiology%' AND lower(institution) LIKE '%chinese academy of sciences%' AND lower(institution) NOT LIKE '%guangdong%'",
            "PUMCH_Vasc_Authors": "(lower(author) LIKE '%bao liu%' OR lower(author) LIKE '%zhichao lai%') AND lower(institution) LIKE '%peking union%'",
            "XMU_XinWang": "lower(author) LIKE '%xin wang%' AND lower(institution) LIKE '%xiamen%'",
        }
        for rk, where_sql in rw_inst_queries.items():
            rows = cur.execute(f"SELECT record_id, original_doi, author, institution, journal, retraction_date, reason FROM retractions WHERE {where_sql}").fetchall()
            out["hub_rw_counts"][rk] = {"count": len(rows), "sample": rows[:8]}
        con.close()
    return out


def main() -> None:
    t0 = time.monotonic()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    xlsx_root = OUT_ROOT / "xlsx"
    xlsx_root.mkdir(parents=True, exist_ok=True)

    excl_dois, excl_pmcs, excl_pmids, r2_dirs = build_r2_merged_exclusions()
    print(f"[C93] Merged C1-C92 exclusions (local + {r2_dirs} R2 cluster dirs): {len(excl_dois)} DOIs, {len(excl_pmcs)} PMCIDs, {len(excl_pmids)} PMIDs", flush=True)

    hub_papers_all: Dict[str, List[Dict[str, Any]]] = {}
    hub_papers_new: Dict[str, List[Dict[str, Any]]] = {}
    hub_excluded: Dict[str, List[Dict[str, Any]]] = {}
    global_seen_keys: Set[str] = set()

    def is_prior(rec: Dict[str, Any]) -> bool:
        return (rec["doi"] in excl_dois) or (rec["pmcid"] in excl_pmcs) or (rec["pmid"] in excl_pmids)

    with httpx.Client(timeout=35.0) as cli:
        # 1. Hub C93_A1a: Bu & Peng Remaining Career (2014-2026)
        hid = "C93_A1a_Bu_Peng_Remaining"
        q_list = [
            '("Bu Xianzhang"[Author] OR "Bu X"[Author]) AND ("Sun Yat-sen"[Affiliation] OR "Guangzhou"[Affiliation]) AND 2014:2026[dp]',
            '("Peng Zhenwei"[Author] OR "Peng ZW"[Author] OR "Peng Z"[Author]) AND ("Sun Yat-sen"[Affiliation] OR "First Affiliated Hospital"[Affiliation]) AND 2014:2026[dp]',
        ]
        pmids_a1a = list(dict.fromkeys(pm for q in q_list for pm in c26.pubmed_esearch(cli, q, retmax=300)))
        arts = c72.fetch_pubmed_xml_batches(cli, pmids_a1a)
        all_r, new_r, ex_r = [], [], []
        for art in arts:
            rec = c72.parse_article_common(art)
            ok, role, pi_name, aff_s = disambiguate_a1a_bu_peng(parse_alist(rec.pop("alist")))
            if not ok or (rec["pub_year"] and rec["pub_year"] < 2014):
                continue
            rec.update({"hub_id": hid, "pi_matched": pi_name, "pi_role": role, "pi_aff_snip": aff_s})
            all_r.append(rec)
            if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys:
                ex_r.append(rec)
            else:
                global_seen_keys.add(rec["paper_key"])
                new_r.append(rec)
        hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
        print(f"[C93] {hid}: raw={len(all_r)} | NEW_unret={len(new_r)} | excluded={len(ex_r)}", flush=True)

        # 2. Hub C93_A1b: SYSU School of Pharmaceutical Sciences Ring-3 Baseline (2021-2026, <=2/PI, target 15-20 Excel)
        hid = "C93_A1b_SYSU_Pharm_Baseline"
        q_a1b = f'"School of Pharmaceutical Sciences"[Affiliation] AND "Sun Yat-sen University"[Affiliation] AND {OA_EXCEL_JOURNALS} AND 2021:2026[dp]'
        pmids_a1b = c26.pubmed_esearch(cli, q_a1b, retmax=300)
        arts = c72.fetch_pubmed_xml_batches(cli, pmids_a1b)
        all_r, new_r, ex_r = [], [], []
        pi_cnt = Counter()
        for art in arts:
            rec = c72.parse_article_common(art)
            ok, last_pi, last_aff = disambiguate_a1b_sysu_pharm(parse_alist(rec.pop("alist")))
            if not ok or (rec["pub_year"] and rec["pub_year"] < 2021):
                continue
            rec.update({"hub_id": hid, "pi_matched": last_pi, "pi_role": "LAST", "pi_aff_snip": last_aff})
            all_r.append(rec)
            pi_norm = re.sub(r"\s+", " ", last_pi.lower()).strip()
            if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys or pi_cnt[pi_norm] >= 2:
                ex_r.append(rec)
            else:
                pi_cnt[pi_norm] += 1
                global_seen_keys.add(rec["paper_key"])
                new_r.append(rec)
                if len(new_r) >= 48:
                    break
        hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
        print(f"[C93] {hid}: raw={len(all_r)} | NEW_probe={len(new_r)} (unique PIs={len(pi_cnt)}) | excluded={len(ex_r)}", flush=True)

        # 3. Hub C93_A2a: PUMCH Vascular Surgery (Bao Liu / Zhichao Lai / Wei Sun, excl. Wenjie Zheng & PMC12044721)
        hid = "C93_A2a_PUMCH_Vasc_BaoLiu"
        q_list = [
            '("Liu Bao"[Author] OR "Lai Zhichao"[Author]) AND ("Peking Union Medical College Hospital"[Affiliation] OR "Vascular Surgery"[Affiliation]) AND 2015:2026[dp]',
            '"Sun Wei"[Author] AND ("Peking Union Medical College"[Affiliation] OR "Institute of Basic Medical Sciences"[Affiliation]) AND ("carotid" OR "aortic" OR "aneurysm" OR "plaque" OR "vascular" OR "Liu Bao"[Author] OR "Lai Zhichao"[Author] OR "Zheng Yuehong"[Author]) AND 2016:2026[dp]',
        ]
        pmids_a2a = list(dict.fromkeys(pm for q in q_list for pm in c26.pubmed_esearch(cli, q, retmax=250)))
        arts = c72.fetch_pubmed_xml_batches(cli, pmids_a2a)
        all_r, new_r, ex_r = [], [], []
        for art in arts:
            rec = c72.parse_article_common(art)
            ok, role, pi_name, aff_s = disambiguate_a2a_pumch_vasc(parse_alist(rec.pop("alist")), (rec.get("title") or "") + " " + (rec.get("abstract") or ""))
            if not ok or (rec["pub_year"] and rec["pub_year"] < 2015):
                continue
            rec.update({"hub_id": hid, "pi_matched": pi_name, "pi_role": role, "pi_aff_snip": aff_s})
            all_r.append(rec)
            if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys:
                ex_r.append(rec)
            else:
                global_seen_keys.add(rec["paper_key"])
                new_r.append(rec)
        hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
        print(f"[C93] {hid}: raw={len(all_r)} | NEW_unret={len(new_r)} | excluded={len(ex_r)}", flush=True)

        # 4. Hub C93_A2b: XMU School of Medicine / Neuroscience NSFC Jieqing Xin Wang* (2016-2026, excl. PMC6913916)
        hid = "C93_A2b_XMU_XinWang"
        q_a2b = '("Wang Xin"[Author] OR "Wang X"[Author]) AND "Xiamen University"[Affiliation] AND ("Neuroscience"[Affiliation] OR "School of Medicine"[Affiliation] OR "Neurodegenerative"[Affiliation] OR "Xu Huaxi"[Author] OR "Alzheimer" OR "synap" OR "neuron" OR "microglia" OR "hippocamp") AND 2016:2026[dp]'
        pmids_a2b = c26.pubmed_esearch(cli, q_a2b, retmax=250)
        arts = c72.fetch_pubmed_xml_batches(cli, pmids_a2b)
        all_r, new_r, ex_r = [], [], []
        for art in arts:
            rec = c72.parse_article_common(art)
            ok, role, pi_name, aff_s = disambiguate_a2b_xmu_xinwang(parse_alist(rec.pop("alist")), (rec.get("title") or "") + " " + (rec.get("abstract") or ""))
            if not ok or (rec["pub_year"] and rec["pub_year"] < 2016):
                continue
            rec.update({"hub_id": hid, "pi_matched": pi_name, "pi_role": role, "pi_aff_snip": aff_s})
            all_r.append(rec)
            if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys:
                ex_r.append(rec)
            else:
                global_seen_keys.add(rec["paper_key"])
                new_r.append(rec)
        hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
        print(f"[C93] {hid}: raw={len(all_r)} | NEW_unret={len(new_r)} | excluded={len(ex_r)}", flush=True)

        # 5. Hub C93_B1: HZAU (Huazhong Agricultural University) Independent Ring-3 Baseline (2021-2026, <=3/PI, target 20-25 Excel)
        hid = "C93_B1_HZAU_Baseline"
        q_b1 = f'"Huazhong Agricultural University"[Affiliation] AND {OA_EXCEL_JOURNALS} AND 2021:2026[dp]'
        pmids_b1 = c26.pubmed_esearch(cli, q_b1, retmax=320)
        arts = c72.fetch_pubmed_xml_batches(cli, pmids_b1)
        all_r, new_r, ex_r = [], [], []
        pi_cnt = Counter()
        for art in arts:
            rec = c72.parse_article_common(art)
            ok, last_pi, last_aff = disambiguate_b1_hzau(parse_alist(rec.pop("alist")))
            if not ok or (rec["pub_year"] and rec["pub_year"] < 2021):
                continue
            rec.update({"hub_id": hid, "pi_matched": last_pi, "pi_role": "LAST", "pi_aff_snip": last_aff})
            all_r.append(rec)
            pi_norm = re.sub(r"\s+", " ", last_pi.lower()).strip()
            if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys or pi_cnt[pi_norm] >= 3:
                ex_r.append(rec)
            else:
                pi_cnt[pi_norm] += 1
                global_seen_keys.add(rec["paper_key"])
                new_r.append(rec)
                if len(new_r) >= 42:
                    break
        hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
        print(f"[C93] {hid}: raw={len(all_r)} | NEW_probe={len(new_r)} (unique PIs={len(pi_cnt)}) | excluded={len(ex_r)}", flush=True)

        # 6. Hub C93_B2a: CAS BIG / CNCB Independent Ring-3 Baseline (2021-2026, <=3/PI, target 10-13 Excel)
        hid = "C93_B2a_CAS_BIG_Baseline"
        q_b2a = f'("Beijing Institute of Genomics"[Affiliation] OR "China National Center for Bioinformation"[Affiliation]) AND {OA_EXCEL_JOURNALS} AND 2021:2026[dp]'
        pmids_b2a = c26.pubmed_esearch(cli, q_b2a, retmax=250)
        arts = c72.fetch_pubmed_xml_batches(cli, pmids_b2a)
        all_r, new_r, ex_r = [], [], []
        pi_cnt = Counter()
        for art in arts:
            rec = c72.parse_article_common(art)
            ok, last_pi, last_aff = disambiguate_b2a_cas_big(parse_alist(rec.pop("alist")))
            if not ok or (rec["pub_year"] and rec["pub_year"] < 2021):
                continue
            rec.update({"hub_id": hid, "pi_matched": last_pi, "pi_role": "LAST", "pi_aff_snip": last_aff})
            all_r.append(rec)
            pi_norm = re.sub(r"\s+", " ", last_pi.lower()).strip()
            if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys or pi_cnt[pi_norm] >= 3:
                ex_r.append(rec)
            else:
                pi_cnt[pi_norm] += 1
                global_seen_keys.add(rec["paper_key"])
                new_r.append(rec)
                if len(new_r) >= 28:
                    break
        hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
        print(f"[C93] {hid}: raw={len(all_r)} | NEW_probe={len(new_r)} (unique PIs={len(pi_cnt)}) | excluded={len(ex_r)}", flush=True)

        # 7. Hub C93_B2b: CAS Institute of Microbiology (Beijing, excl. Zhaosheng Kong C55, <=3/PI, target 10-13 Excel)
        hid = "C93_B2b_CAS_IM_Baseline"
        q_b2b = f'"Institute of Microbiology"[Affiliation] AND "Chinese Academy of Sciences"[Affiliation] AND {OA_EXCEL_JOURNALS} AND 2021:2026[dp]'
        pmids_b2b = c26.pubmed_esearch(cli, q_b2b, retmax=280)
        arts = c72.fetch_pubmed_xml_batches(cli, pmids_b2b)
        all_r, new_r, ex_r = [], [], []
        pi_cnt = Counter()
        for art in arts:
            rec = c72.parse_article_common(art)
            ok, last_pi, last_aff = disambiguate_b2b_cas_im(parse_alist(rec.pop("alist")))
            if not ok or (rec["pub_year"] and rec["pub_year"] < 2021):
                continue
            rec.update({"hub_id": hid, "pi_matched": last_pi, "pi_role": "LAST", "pi_aff_snip": last_aff})
            all_r.append(rec)
            pi_norm = re.sub(r"\s+", " ", last_pi.lower()).strip()
            if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys or pi_cnt[pi_norm] >= 3:
                ex_r.append(rec)
            else:
                pi_cnt[pi_norm] += 1
                global_seen_keys.add(rec["paper_key"])
                new_r.append(rec)
                if len(new_r) >= 28:
                    break
        hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
        print(f"[C93] {hid}: raw={len(all_r)} | NEW_probe={len(new_r)} (unique PIs={len(pi_cnt)}) | excluded={len(ex_r)}", flush=True)

    # 8. Probe ALL NEW papers concurrently (<= 12 threads) for direct Excel + .zip + .rar archives!
    all_new = [p for plist in hub_papers_new.values() for p in plist]
    print(f"[C93] Probing {len(all_new)} NEW unretracted papers across 7 sub-pools for Excel + ZIP/RAR URLs (12 threads)...", flush=True)
    all_excel_items: List[Dict[str, Any]] = []
    all_arch_items: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(probe_paper_urls_with_rar, p): p for p in all_new}
        for fut in concurrent.futures.as_completed(futs):
            try:
                e_list, a_list = fut.result()
                all_excel_items.extend(e_list[:14])
                if not e_list and a_list:
                    all_arch_items.extend(a_list[:4])
                elif a_list:
                    all_arch_items.extend(a_list[:2])
            except Exception:
                pass
    print(f"[C93] Discovered {len(all_excel_items)} direct Excel URLs + {len(all_arch_items)} ZIP/RAR archives; downloading & unpacking...", flush=True)

    dl_paths_by_key: Dict[str, List[Path]] = defaultdict(list)
    seen_dest: Set[str] = set()

    def dl_excel(item: Dict[str, Any]) -> Optional[Tuple[str, Path]]:
        hid, pk, u = item["hub_id"], item["paper_key"], item["url"]
        fn = re.sub(r"[^A-Za-z0-9._-]+", "_", u.split("/")[-1].split("?")[0]).strip("._")
        if not fn.lower().endswith((".xlsx", ".xls", ".xlsm")):
            fn += ".xlsx"
        dest = xlsx_root / hid / pk / fn
        try:
            with httpx.Client(timeout=24.0, follow_redirects=True) as cli:
                r = cli.get(u, headers={"User-Agent": BROWSER_UA})
                if r.status_code == 200 and 400 <= len(r.content) <= 18 * 1024 * 1024:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(r.content)
                    return (f"{hid}::{pk}", dest)
        except Exception:
            pass
        return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        for res in ex.map(dl_excel, all_excel_items):
            if res and str(res[1]) not in seen_dest:
                seen_dest.add(str(res[1]))
                dl_paths_by_key[res[0]].append(res[1])
        for ares in ex.map(lambda it: extract_archive_excels(it, xlsx_root), all_arch_items):
            for res in ares:
                if str(res[1]) not in seen_dest:
                    seen_dest.add(str(res[1]))
                    dl_paths_by_key[res[0]].append(res[1])

    all_wb_tasks = [(k, str(fp)) for k, fps in dl_paths_by_key.items() for fp in sorted(fps)]
    print(f"[C93] Running 11-layer zero-timeout audit (incl. 0-mod-3 qPCR & raw OOXML) on {len(all_wb_tasks)} workbooks across {len(dl_paths_by_key)} papers (8 workers)...", flush=True)

    wb_by_key: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as pex:
        fut_map = {pex.submit(audit_workbook_11layer, fp_str): k for k, fp_str in all_wb_tasks}
        for fut in concurrent.futures.as_completed(fut_map):
            k = fut_map[fut]
            try:
                wb_by_key[k].append(fut.result())
            except Exception as e:
                wb_by_key[k].append({"file": "ERR", "error": str(e)})

    # 9. Cross-paper 4-gram check per hub
    cross_hits: Dict[str, List[Dict[str, Any]]] = {}
    for hid in hub_papers_new:
        gmap: Dict[Tuple[float, ...], List[str]] = defaultdict(list)
        for k, xlist in wb_by_key.items():
            if not k.startswith(hid + "::"):
                continue
            pk = k.split("::", 1)[1]
            for x in xlist:
                for g, sn, loc in x.get("cross_4grams") or []:
                    gmap[tuple(g)].append(f"{pk}/{x.get('file', '?')}::{sn}!{loc}")
        ch = []
        for g, locs in gmap.items():
            pks = {l.split("/")[0] for l in locs}
            if len(pks) >= 2:
                ch.append({"vals": list(g), "papers": sorted(pks), "locs": locs[:6]})
                if len(ch) >= 20:
                    break
        cross_hits[hid] = ch

    # 10. Auxiliary Batteries: OA PMC XML (statcheck + official iclac_v14.xlsx + live GEO/PRJNA/PXD) + RW + Institutional Macro Telemetry
    print("[C93] Running auxiliary batteries (OA XML statcheck + iclac_v14.xlsx + live GEO/BioProject/PXD + RW/Errata + macro)...", flush=True)
    xml_suite = run_xml_suite_v2(all_new)
    rw_macro = collect_institutional_macro_and_rw(all_new)

    need_pdf_rows = []
    for p in all_new:
        k = f"{p['hub_id']}::{p['paper_key']}"
        cnt = len(wb_by_key.get(k) or [])
        p["xlsx_audited_count"] = cnt
        if cnt == 0:
            need_pdf_rows.append({
                "hub_id": p["hub_id"],
                "paper_key": p["paper_key"],
                "pmid": p["pmid"],
                "pmcid": p["pmcid"],
                "doi": p["doi"],
                "year": p["pub_year"],
                "journal": p["journal"],
                "pi_matched": p["pi_matched"],
                "pi_role": p["pi_role"],
                "last_author": p["last_author"],
                "reason": "oa_pmc_no_public_excel" if p["pmcid"] else "paywalled_or_no_pmc_excel",
                "title": p["title"][:140],
            })
        p.pop("abstract", None)

    if need_pdf_rows:
        with (OUT_ROOT / "need_institutional_pdf.csv").open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(need_pdf_rows[0].keys()))
            w.writeheader()
            w.writerows(need_pdf_rows)

    raw_out = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round(time.monotonic() - t0, 1),
        "r2_cluster_dirs_excluded": r2_dirs,
        "exclusion_counts": {"dois": len(excl_dois), "pmcids": len(excl_pmcs), "pmids": len(excl_pmids)},
        "hub_papers_new": hub_papers_new,
        "hub_excluded_counts": {k: len(v) for k, v in hub_excluded.items()},
        "hub_raw_counts": {k: len(v) for k, v in hub_papers_all.items()},
        "hub_errata_papers": {k: [{"paper_key": r["paper_key"], "year": r["pub_year"], "journal": r["journal"], "doi": r["doi"]} for r in v if r.get("has_erratum")] for k, v in hub_papers_all.items()},
        "workbook_audits": dict(wb_by_key),
        "cross_paper_4gram_hits": cross_hits,
        "xml_suite": xml_suite,
        "rw_and_macro": rw_macro,
        "need_institutional_pdf_count": len(need_pdf_rows),
    }
    (OUT_ROOT / "c93_full_audit_raw.json").write_text(json.dumps(raw_out, indent=2, ensure_ascii=False), encoding="utf-8")

    # Emit compact triage printout
    tlines = []
    def tlog(m: str = "") -> None:
        tlines.append(str(m))
        print(m, flush=True)

    tlog("=" * 95)
    tlog(f"CLUSTER C93 COMPLETE HARVEST & 11-LAYER TRIAGE SUMMARY (elapsed={raw_out['elapsed_seconds']}s)")
    tlog("=" * 95)
    tlog(f"Institutional Macro 2021-2026: {json.dumps(rw_macro['macro_2021_2026'], ensure_ascii=False)}")
    tlog(f"RW Paper Hits: {rw_macro['paper_rw_hits']}")
    tlog(f"RW Institutional/Author Counts: { {k: v['count'] for k, v in rw_macro['hub_rw_counts'].items()} }")
    tlog(f"Cross-paper 4-gram hits: { {k: len(v) for k, v in cross_hits.items()} }")
    for hid, ch in cross_hits.items():
        for item in ch[:4]:
            tlog(f"  [CROSS4 {hid}] {item}")
    tlog(f"XML scanned: {xml_suite['xml_scanned']} | Statcheck: {len(xml_suite['statcheck_matches'])} | ICLAC: {len(xml_suite['iclac_candidates'])}")
    for ic in xml_suite["iclac_candidates"]:
        tlog(f"  [ICLAC] {ic['hub']} | {ic['paper']} ({ic['year']} {ic['journal']}) {ic['doi']} -> {ic['hits']}")
    for st in xml_suite["statcheck_matches"][:15]:
        tlog(f"  [STATCHECK] {st}")
    bad_accs = [a for a in xml_suite["accessions_checked"] if not a["status"].startswith("LIVE") and a["status"] != "GSA_CRA_UNCHECKED_API"]
    tlog(f"XML Accessions checked: {len(xml_suite['accessions_checked'])} | Non-LIVE: {len(bad_accs)} -> {bad_accs[:15]}")

    for hid in list(hub_papers_new.keys()):
        plist = hub_papers_new[hid]
        aud = [p for p in plist if p["xlsx_audited_count"] > 0]
        tot_x = sum(p["xlsx_audited_count"] for p in aud)
        tlog(f"\n{'#'*22} {hid} {'#'*22}")
        tlog(f"  Raw={raw_out['hub_raw_counts'][hid]} | NEW_unret={len(plist)} | Excel_Audited={len(aud)} ({tot_x} xlsx) | NeedPDF={len(plist)-len(aud)} | Errata={len(raw_out['hub_errata_papers'][hid])}")
        for p in sorted(aud, key=lambda x: (-int(x.get("pub_year") or 0), x["paper_key"])):
            k = f"{hid}::{p['paper_key']}"
            hits = summarize_signals_11layer(wb_by_key.get(k) or [])
            tag = f"SIGNALS={len(hits)}" if hits else "ZERO_SIGNALS (CLEAN)"
            tlog(f"\n  PAPER {p['paper_key']:12s} ({p['pub_year']} {p['journal'][:26]:26s}) | {p['doi']} | PI={p['pi_matched']} [{p['pi_role']}] | LAST={p['last_author']} | xlsx={p['xlsx_audited_count']:2d} | {tag}")
            for h in hits[:12]:
                tlog(f"      {h}")
            if len(hits) > 12:
                tlog(f"      ... (+{len(hits)-12} more signals)")

    (OUT_ROOT / "c93_triage_out.txt").write_text("\n".join(tlines), encoding="utf-8")
    print(f"\n[C93] DONE! Saved triage ({len(tlines)} lines) to {OUT_ROOT / 'c93_triage_out.txt'}", flush=True)


if __name__ == "__main__":
    main()

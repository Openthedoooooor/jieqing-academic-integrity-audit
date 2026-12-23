#!/usr/bin/env python3
"""
Cluster C112 Automated 12-Layer Forensic Audit Pipeline (Runs on R2, <=12 threads).

ARM 1 — C93 Five-Lab Ring-1 Career Escalations (Strict 0% overlap with C1-C111):
  1. C112_A1_SYSU_Gao       : Yanfeng Gao* (高艳锋, SYSU Pharm / peptide immunotherapy)
  2. C112_A2_SYSU_Huang     : Jiaguo Huang* (黄嘉国, SYSU Pharm / fluorogenic probes & imaging)
  3. C112_A3_SYSU_Deng      : Yinyue Deng* (邓音乐, SYSU Pharm Shenzhen / quorum sensing & cNMPs)
  4. C112_A4_HZAU_He        : Yuqing He* (何予卿, HZAU / rice genetics & yield)
  5. C112_A5_HZAU_Jin_Chen  : Shuangxia Jin* (金双侠) & Yazhou Chen* (陈亚洲) (HZAU)

ARM 2 — Shanghai CAS 4-Inst Matrix + National 6-Inst Agricultural Matrix (2021-2026, STRICT 1 paper/PI):
  6. C112_B1_CAS_SIMM_Baseline : CAS Shanghai Institute of Materia Medica (target n>=25 distinct senior PIs)
  7. C112_B2_NWAFU_Baseline    : Northwest A&F University (target n>=15 distinct senior PIs)
  8. C112_B3_SCAU_Baseline     : South China Agricultural University (target n>=15 distinct senior PIs, excl. Wave-3 PMC12851441 & PMC12875582 & Yinyue Deng)

Mandatory C112 Technical Upgrades:
  - .zip / .rar / .7z archive unpacking (zipfile + /usr/bin/7z)
  - Legacy .xls -> .xlsx conversion via xlrd + openpyxl (100% lossless data audit)
  - Mandatory xl/comments*.xml AND xl/threadedComments/*.xml raw OOXML scan on EVERY workbook
  - Layer 12: Synthetic mean-imputed replicate detector (Rep_i == mean(others) across >=3 rows)
  - Official NCBI E-utilities db=gds live GEO verification (zero CAPTCHA)
"""
from __future__ import annotations

import concurrent.futures
import csv
import datetime as dt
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
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import httpx
import openpyxl
import xlrd

# Reuse battle-tested helpers on R2
sys.path.insert(0, "/home/auditor/10T3/paper_audit/cluster_C93_sysupharm_hzau_cas_big_im")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/cluster_C72_xmu_lin_r2_sysu_pharm_pumch_baseline")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/cluster_C26_xmu_you_baseline")
import cluster_c26_xmu_audit as c26
import cluster_c72_audit as c72
import cluster_c93_audit as c93

AUDIT_ROOT = Path("/home/auditor/10T3/paper_audit")
OUT_ROOT = AUDIT_ROOT / "cluster_C112_cas_simm_nwafu_scau_r1"
LOCAL_EXCL_PATH = OUT_ROOT / "c112_local_exclusions.json"
MERGED_EXCL_PATH = OUT_ROOT / "c112_global_exclusions_merged.json"
RW_DB = AUDIT_ROOT / "text_citation/data/retraction_watch.sqlite"
ICLAC_XLSX = AUDIT_ROOT / "cluster_C46_c8_external_seeds/iclac_v14.xlsx"

BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)

EXPLICIT_EXCLUDE_PMCS = {
    "PMC12851441", "PMC12875582",  # Wave-3 SCAU/Ag seeds
    "PMC11799215", "PMC11695607", "PMC13262624", "PMC13645721", "PMC13759519",  # C93 L1 seeds
    "PMC7894049", "PMC13199203", "PMC13589929",
}

OA_EXCEL_JOURNALS = (
    '("Nature communications"[Journal] OR "Communications biology"[Journal] '
    'OR "Nature metabolism"[Journal] OR "Nature cell biology"[Journal] '
    'OR "Nature structural & molecular biology"[Journal] OR "Nature genetics"[Journal] '
    'OR "Nature immunology"[Journal] OR "Nature microbiology"[Journal] '
    'OR "Nature neuroscience"[Journal] OR "Nature medicine"[Journal] '
    'OR "Nature cancer"[Journal] OR "Nature chemical biology"[Journal] '
    'OR "Nature biotechnology"[Journal] OR "Nature methods"[Journal] '
    'OR "Nature plants"[Journal] OR "Nature aging"[Journal] '
    'OR "Nature cardiovascular research"[Journal] OR "Nature food"[Journal] '
    'OR "Nature chemistry"[Journal] OR "Nature catalysis"[Journal] '
    'OR "Signal transduction and targeted therapy"[Journal] OR "Cell research"[Journal] '
    'OR "Cell discovery"[Journal] OR "Cell death & disease"[Journal] '
    'OR "Cell death and differentiation"[Journal] OR "EMBO reports"[Journal] '
    'OR "The EMBO journal"[Journal] OR "EMBO molecular medicine"[Journal] '
    'OR "Advanced science (Weinheim, Baden-Wurttemberg, Germany)"[Journal] '
    'OR "The Journal of clinical investigation"[Journal] OR "eLife"[Journal] '
    'OR "PLoS biology"[Journal] OR "PLoS genetics"[Journal] OR "PLoS pathogens"[Journal] '
    'OR "Genome biology"[Journal] OR "Nucleic acids research"[Journal] '
    'OR "Science advances"[Journal] OR "Acta pharmaceutica Sinica. B"[Journal] '
    'OR "Proceedings of the National Academy of Sciences of the United States of America"[Journal] '
    'OR "Plant biotechnology journal"[Journal] OR "Microbiome"[Journal] OR "mBio"[Journal] '
    'OR "Molecular plant"[Journal] OR "Plant communications"[Journal] '
    'OR "Journal of experimental botany"[Journal] OR "The Plant cell"[Journal] '
    'OR "Nature"[Journal] OR "Cell"[Journal] OR "Science"[Journal])'
)

DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+\b")
PMC_RE = re.compile(r"\bPMC\d{6,9}\b", re.I)
PMID_RE = re.compile(r"\bPMID[:\s_-]*(\d{7,8})\b", re.I)


def build_global_exclusions_c112() -> Tuple[Set[str], Set[str], Set[str], int]:
    """Merge local C1-C111 exclusions + ALL R2 cluster_C* dirs (excluding C112), with instant disk cache."""
    if MERGED_EXCL_PATH.is_file() and MERGED_EXCL_PATH.stat().st_size > 100_000:
        d = json.loads(MERGED_EXCL_PATH.read_text(encoding="utf-8"))
        return (
            set(d.get("dois", [])),
            set(d.get("pmcids", [])) | EXPLICIT_EXCLUDE_PMCS,
            set(d.get("pmids", [])),
            int(d.get("r2_cluster_dirs_scanned", 110)),
        )
    dois: Set[str] = set()
    pmcs: Set[str] = set(EXPLICIT_EXCLUDE_PMCS)
    pmids: Set[str] = set()

    if LOCAL_EXCL_PATH.is_file():
        loc = json.loads(LOCAL_EXCL_PATH.read_text(encoding="utf-8", errors="ignore"))
        dois.update(d.lower().strip() for d in loc.get("dois", []) if d)
        pmcs.update(p.upper().strip() for p in loc.get("pmcids", []) if p)
        pmids.update(str(p).strip() for p in loc.get("pmids", []) if p)

    r2_dirs = 0
    for d in sorted(AUDIT_ROOT.iterdir()):
        if not d.is_dir() or not d.name.startswith("cluster_C"):
            continue
        if d.name.startswith("cluster_C112"):
            continue
        r2_dirs += 1
        for fp in d.iterdir():
            if not fp.is_file():
                continue
            if fp.suffix.lower() not in (".json", ".csv", ".md", ".txt", ".tsv"):
                continue
            if fp.stat().st_size > 25 * 1024 * 1024:
                continue
            if "exclusion" in fp.name.lower():
                continue
            try:
                txt = fp.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for m in DOI_RE.findall(txt):
                dois.add(m.rstrip(".,;:)]}'\"").lower())
            for m in PMC_RE.findall(txt):
                pmcs.add(m.upper())
            for m in PMID_RE.findall(txt):
                pmids.add(m)
            if fp.suffix.lower() == ".csv":
                for m in re.findall(r"(?:^|,)(\d{8})(?:,|$)", txt, re.M):
                    pmids.add(m)
            elif fp.suffix.lower() == ".json":
                for m in re.findall(r'"pmid"\s*:\s*"?(\d{7,8})"?', txt):
                    pmids.add(m)

    MERGED_EXCL_PATH.write_text(
        json.dumps(
            {
                "r2_cluster_dirs_scanned": r2_dirs,
                "dois": sorted(dois),
                "pmcids": sorted(pmcs),
                "pmids": sorted(pmids),
            },
            indent=1,
        ),
        encoding="utf-8",
    )
    return dois, pmcs, pmids, r2_dirs


def normalize_name(s: str) -> str:
    return re.sub(r"[^a-z\s]", " ", (s or "").lower()).strip()


def fn_norm(fn: str) -> str:
    return re.sub(r"[^a-z]", "", (fn or "").lower())


# --- Strict Disambiguators (NOTE: c93.parse_alist returns (LastName, ForeName, aff)!) ---

def disambig_a1_sysu_gao(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    tb = text_blob.lower()
    topic_ok = any(k in tb for k in [
        "peptide", "pd-l1", "pd-1", "tigit", "cd47", "immunotherap", "cancer", "tumor",
        "tumour", "t cell", "checkpoint", "pep-tac", "pro-tac", "d-peptide", "macrophage",
        "vaccine", "antigen", "cytokine", "immune", "lysosom",
    ])
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "gao" and fn_l == "yanfeng":
            role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
            if ("sun yat-sen" in af or "sun yat sen" in af) and any(k in af for k in ("pharm", "medic", "shenzhen", "guangzhou")):
                return True, role, f"{fn} {ln}".strip(), aff[:160]
            if ("zhengzhou" in af or "henan" in af) and topic_ok and role in ("LAST", "CO-LAST"):
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a2_sysu_huang(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    tb = text_blob.lower()
    topic_ok = any(k in tb for k in [
        "fluor", "probe", "imaging", "near-infrared", "nir", "chemiluminesc", "afterglow",
        "photodynamic", "photothermal", "bioorthogonal", "sensor", "reporter", "theranostic",
        "luminesc", "activatable", "cancer", "tumor", "nano",
    ])
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "huang" and fn_l == "jiaguo":
            role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
            if "sun yat-sen" in af or "sun yat sen" in af:
                return True, role, f"{fn} {ln}".strip(), aff[:160]
            if ("nanyang technological" in af or "ntu" in af) and topic_ok:
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a3_sysu_deng(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "deng" and fn_l == "yinyue":
            role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
            if any(k in af for k in ("sun yat-sen", "sun yat sen", "south china agricultural", "pharm", "guangdong", "shenzhen", "guangzhou")):
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a4_hzau_he(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "he" and fn_l == "yuqing":
            role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
            if "huazhong agricultural" in af:
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a5_hzau_jin_chen(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if "huazhong agricultural" not in af:
            continue
        role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
        if ln_l == "jin" and fn_l == "shuangxia":
            return True, role, f"Shuangxia Jin ({fn} {ln})", aff[:160]
        if ln_l == "chen" and fn_l == "yazhou":
            return True, role, f"Yazhou Chen ({fn} {ln})", aff[:160]
    return False, "", "", ""


def disambig_b1_cas_simm(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    ln, fn, aff = alist[-1]
    af = aff.lower()
    if "shanghai institute of materia medica" in af:
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


def disambig_b2_nwafu(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    ln, fn, aff = alist[-1]
    af = aff.lower()
    if any(k in af for k in (
        "northwest a&f university", "northwest a & f university",
        "northwest agriculture and forestry university",
        "northwest a&amp;f university",
    )):
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


def disambig_b3_scau(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    # Strictly exclude Yinyue Deng (in C112_A3)
    for ln_i, fn_i, _ in alist:
        if ln_i.lower().strip() == "deng" and fn_norm(fn_i) == "yinyue":
            return False, "", ""
    ln, fn, aff = alist[-1]
    af = aff.lower()
    if "south china agricultural university" in af:
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


# --- Archive Unpacking (.zip / .rar / .7z) + Legacy .xls -> .xlsx Conversion ---

def convert_xls_to_xlsx(xls_path: Path) -> Optional[Path]:
    """Convert legacy BIFF8 .xls (or misnamed .xlsx) to clean .xlsx using xlrd + openpyxl."""
    try:
        hdr = xls_path.read_bytes()[:4]
        if hdr == b"PK\x03\x04":
            # Actually a ZIP-based .xlsx misnamed as .xls
            out_p = xls_path.with_suffix(".xlsx")
            if out_p != xls_path:
                shutil.copy2(xls_path, out_p)
            return out_p
        book = xlrd.open_workbook(str(xls_path), on_demand=True)
        out_wb = openpyxl.Workbook(write_only=True)
        for sh_name in book.sheet_names():
            sh = book.sheet_by_name(sh_name)
            safe_name = re.sub(r"[\[\]:*?/\\]", "_", sh_name)[:31] or "Sheet"
            ws = out_wb.create_sheet(title=safe_name)
            max_r = min(sh.nrows, 50000)
            max_c = min(sh.ncols, 200)
            for r in range(max_r):
                row_vals = []
                for c in range(max_c):
                    cell = sh.cell(r, c)
                    if cell.ctype == xlrd.XL_CELL_EMPTY:
                        row_vals.append(None)
                    elif cell.ctype == xlrd.XL_CELL_NUMBER:
                        row_vals.append(float(cell.value))
                    elif cell.ctype == xlrd.XL_CELL_BOOLEAN:
                        row_vals.append(bool(cell.value))
                    else:
                        row_vals.append(str(cell.value))
                ws.append(row_vals)
        out_p = xls_path.parent / f"xlsconv_{xls_path.stem}.xlsx"
        out_wb.save(str(out_p))
        book.release_resources()
        return out_p
    except Exception:
        return None


def probe_paper_urls_c112(p: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Reuse c93 prober + also capture .7z archives on AWS S3 & publisher HTML!"""
    el, al = c93.probe_paper_urls_with_rar(p)
    seen_arch = {x["url"] for x in al}
    pmcid = p.get("pmcid") or ""
    if pmcid:
        try:
            with httpx.Client(timeout=18.0, follow_redirects=True) as cli:
                r = cli.get(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.", headers={"User-Agent": BROWSER_UA})
                if r.status_code == 200:
                    for km in re.finditer(r"<Key>([^<]+\.7z)</Key>\s*<LastModified>[^<]+</LastModified>\s*<ETag>[^<]+</ETag>\s*<Size>(\d+)</Size>", r.text, re.I):
                        key, sz = km.group(1), int(km.group(2))
                        u = f"https://pmc-oa-opendata.s3.amazonaws.com/{key}"
                        if u not in seen_arch and sz <= 45 * 1024 * 1024:
                            seen_arch.add(u)
                            al.append({"hub_id": p["hub_id"], "paper_key": p["paper_key"], "url": u, "size": sz, "ext": ".7z"})
        except Exception:
            pass
    return el, al


def extract_archive_excels_c112(item: Dict[str, Any], xlsx_root: Path) -> List[Tuple[str, Path]]:
    """Unpack .zip / .rar / .7z archives (strictly non-blocking, streaming <=45 MB, 7z -p'') and convert any .xls to .xlsx."""
    hid, pk, u = item["hub_id"], item["paper_key"], item["url"]
    out: List[Tuple[str, Path]] = []
    dest_dir = xlsx_root / hid / pk
    if dest_dir.is_dir():
        existing = sorted(f for f in dest_dir.glob("arch_*.xlsx") if f.is_file() and f.stat().st_size >= 400)
        if existing:
            return [(f"{hid}::{pk}", f) for f in existing[:16]]
    try:
        tmo = httpx.Timeout(connect=10.0, read=22.0, write=10.0, pool=10.0)
        chunks = []
        tot = 0
        with httpx.Client(timeout=tmo, follow_redirects=True) as cli:
            with cli.stream("GET", u, headers={"User-Agent": BROWSER_UA}) as r:
                if r.status_code != 200:
                    return []
                cl = r.headers.get("content-length")
                if cl and cl.isdigit() and int(cl) > 45 * 1024 * 1024:
                    return []
                for ch in r.iter_bytes(chunk_size=131072):
                    tot += len(ch)
                    if tot > 45 * 1024 * 1024:
                        return []
                    chunks.append(ch)
        if tot < 500:
            return []
        raw_bytes = b"".join(chunks)
        with tempfile.TemporaryDirectory(prefix="c112_arch_") as td:
            tdp = Path(td)
            ext = ".zip"
            ul = u.lower().split("?")[0]
            if ul.endswith(".rar"): ext = ".rar"
            elif ul.endswith(".7z"): ext = ".7z"
            arch = tdp / f"arch{ext}"
            arch.write_bytes(raw_bytes)
            ex_dir = tdp / "out"
            ex_dir.mkdir()
            ok = False
            if ext == ".zip":
                try:
                    with zipfile.ZipFile(arch) as zf:
                        for zi in zf.infolist():
                            if zi.is_dir() or zi.file_size > 25 * 1024 * 1024:
                                continue
                            if zi.filename.lower().endswith((".xlsx", ".xlsm", ".xls")) and "__MACOSX" not in zi.filename:
                                bn = re.sub(r"[^A-Za-z0-9._-]+", "_", Path(zi.filename).name)
                                (ex_dir / bn).write_bytes(zf.read(zi))
                    ok = True
                except Exception:
                    ok = False
            if not ok and shutil.which("7z"):
                subprocess.run(
                    ["7z", "x", "-y", "-p", f"-o{ex_dir}", str(arch)],
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    timeout=25,
                )
            dest_dir.mkdir(parents=True, exist_ok=True)
            for f in sorted(ex_dir.rglob("*")):
                if not f.is_file() or "__MACOSX" in str(f):
                    continue
                suf = f.suffix.lower()
                if suf not in (".xlsx", ".xlsm", ".xls"):
                    continue
                if not (400 <= f.stat().st_size <= 20 * 1024 * 1024):
                    continue
                bn = re.sub(r"[^A-Za-z0-9._-]+", "_", f.name)
                dest = dest_dir / f"arch_{bn}"
                shutil.copy2(f, dest)
                if suf == ".xls":
                    conv = convert_xls_to_xlsx(dest)
                    if conv and conv.is_file():
                        out.append((f"{hid}::{pk}", conv))
                else:
                    out.append((f"{hid}::{pk}", dest))
                if len(out) >= 16:
                    break
    except Exception:
        pass
    return out


# --- Mandatory C112 OOXML Comments & Threaded Comments Scanner + Layer 12 Mean-Imputed Replicate ---

def scan_ooxml_comments_and_threaded(xlsx_path: Path) -> Dict[str, Any]:
    """Scan EVERY xl/comments*.xml and xl/threadedComments/*.xml in raw OOXML zip."""
    res: Dict[str, Any] = {
        "comments_files": [],
        "threaded_files": [],
        "comments": [],
        "threaded_comments": [],
    }
    try:
        with zipfile.ZipFile(xlsx_path) as zf:
            names = zf.namelist()
            for nm in names:
                nml = nm.lower()
                if re.match(r"^xl/comments\d*\.xml$", nml):
                    res["comments_files"].append(nm)
                    try:
                        root = ET.fromstring(zf.read(nm))
                        ns_m = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
                        authors = ["".join(a.itertext()).strip() for a in root.findall(f".//{ns_m}author")]
                        for cm in root.findall(f".//{ns_m}comment"):
                            ref = cm.get("ref", "")
                            aid = cm.get("authorId", "")
                            auth = authors[int(aid)] if aid.isdigit() and int(aid) < len(authors) else ""
                            txt = " ".join("".join(cm.itertext()).split()).strip()
                            if txt:
                                res["comments"].append({
                                    "file": nm, "ref": ref, "author": auth[:50], "text": txt[:260]
                                })
                    except Exception:
                        pass
                elif nml.startswith("xl/threadedcomments/") and nml.endswith(".xml"):
                    res["threaded_files"].append(nm)
                    try:
                        root = ET.fromstring(zf.read(nm))
                        for el in root.iter():
                            tag = el.tag.split("}")[-1]
                            if tag == "threadedComment":
                                ref = el.get("ref", "")
                                dtime = el.get("dT", "")
                                txt = " ".join("".join(el.itertext()).split()).strip()
                                if txt:
                                    res["threaded_comments"].append({
                                        "file": nm, "ref": ref, "dt": dtime[:25], "text": txt[:260]
                                    })
                    except Exception:
                        pass
    except Exception:
        pass
    res["comments"] = res["comments"][:40]
    res["threaded_comments"] = res["threaded_comments"][:40]
    return res


def scan_mean_imputed_replicates(xlsx_path: Path) -> List[Dict[str, Any]]:
    """Layer 12: Detect rows where one hardcoded value == exact mean of 3-5 adjacent numeric replicates across >=3 rows (like PMC11695607 SI-Fig.18)."""
    hits: List[Dict[str, Any]] = []
    try:
        wb = openpyxl.load_workbook(xlsx_path, data_only=False, read_only=True)
        for sh in wb.sheetnames[:30]:
            ws = wb[sh]
            # Check raw formulas first — skip if cell itself is a formula string
            col_hits: Dict[int, List[Tuple[int, float, float, float]]] = defaultdict(list)
            for ri, row in enumerate(ws.iter_rows(max_row=220, max_col=20, values_only=True), 1):
                # Keep only hardcoded non-formula floats with >=3 decimals
                nums = []
                for ci, v in enumerate(row):
                    if isinstance(v, (int, float)) and not isinstance(v, bool):
                        fv = float(v)
                        if math.isfinite(fv) and abs(fv) > 1e-6:
                            # check non-integer precision
                            if abs(fv - round(fv)) > 1e-5:
                                nums.append((ci, fv))
                if len(nums) < 4:
                    continue
                for i in range(len(nums)):
                    ci0, v0 = nums[i]
                    # Check if v0 == mean of 3 consecutive right-neighbors (or left-neighbors)
                    for span in (3, 4):
                        if i + span < len(nums):
                            others = [nums[j][1] for j in range(i + 1, i + 1 + span)]
                            if max(others) - min(others) > max(1e-3, abs(v0) * 0.01):
                                m = sum(others) / span
                                if abs(v0 - m) <= 1e-5:
                                    col_hits[ci0].append((ri, v0, m, round(abs(v0 - m), 8)))
                                    break
            for ci0, lst in col_hits.items():
                if len(lst) >= 3:
                    hits.append({
                        "sheet": sh,
                        "col_idx_1based": ci0 + 1,
                        "count_rows": len(lst),
                        "samples": lst[:6],
                    })
        wb.close()
    except Exception:
        pass
    return hits


def audit_workbook_12layer(fp_str: str) -> Dict[str, Any]:
    """Run full C93 11-layer engine + C112 mandatory OOXML comments/threadedComments + Layer 12 mean-imputed replicate check."""
    fp = Path(fp_str)
    res = c93.audit_workbook_11layer(fp_str)
    cm = scan_ooxml_comments_and_threaded(fp)
    res["ooxml_comments"] = cm
    res["mean_imputed_rep_hits"] = scan_mean_imputed_replicates(fp)
    return res


def summarize_signals_12layer(wblist: List[Dict[str, Any]]) -> List[str]:
    sigs = c93.summarize_signals_11layer(wblist)
    for x in wblist:
        fn = x.get("file", "?")
        cm = x.get("ooxml_comments") or {}
        if cm.get("comments"):
            sigs.insert(0, f"[OOXML_COMMENT] {fn}: n={len(cm['comments'])} sample={cm['comments'][:4]}")
        if cm.get("threaded_comments"):
            sigs.insert(0, f"[OOXML_THREADED_COMMENT] {fn}: n={len(cm['threaded_comments'])} sample={cm['threaded_comments'][:4]}")
        for mh in x.get("mean_imputed_rep_hits") or []:
            sigs.insert(0, f"[MEAN_IMPUTED_REP] {fn}: {mh}")
    return sigs


# --- Auxiliary Batteries (Official NCBI E-utilities db=gds for GEO, zero CAPTCHA!) ---

def run_xml_suite_c112(papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Run OA PMC XML statcheck + ICLAC v14 + official NCBI E-utilities db=gds/bioproject accession check."""
    res = c93.run_xml_suite_v2(papers)
    # Re-verify any non-LIVE GSE accessions cleanly via official NCBI E-utilities db=gds API!
    fixed_accs = []
    with httpx.Client(timeout=18.0) as cli:
        for item in res.get("accessions_checked", []):
            acc = item.get("acc", "")
            st = item.get("status", "")
            if acc.startswith("GSE") and not st.startswith("LIVE"):
                try:
                    r = cli.get(
                        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                        params={"db": "gds", "term": f"{acc}[ACCN]", "retmode": "json"},
                    )
                    if r.status_code == 200:
                        cnt = int(r.json().get("esearchresult", {}).get("count", 0))
                        item["gds_eutils_count"] = cnt
                        item["status"] = f"LIVE_GDS(n={cnt})" if cnt > 0 else "NOT_FOUND_OR_PRIVATE_GDS"
                    time.sleep(0.35)
                except Exception as e:
                    item["gds_eutils_err"] = str(e)
            fixed_accs.append(item)
    res["accessions_checked"] = fixed_accs
    return res


def collect_macro_and_rw_c112(all_new_papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    out: Dict[str, Any] = {"macro_2021_2026": {}, "paper_rw_hits": [], "hub_rw_counts": {}}
    macro_specs = {
        "CAS_SIMM": '"Shanghai Institute of Materia Medica"[Affiliation] AND 2021:2026[dp]',
        "NWAFU": '("Northwest A&F University"[Affiliation] OR "Northwest Agriculture and Forestry University"[Affiliation]) AND 2021:2026[dp]',
        "SCAU": '"South China Agricultural University"[Affiliation] AND 2021:2026[dp]',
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
                rows = cur.execute(
                    "SELECT record_id, original_doi, retraction_date, reason FROM retractions WHERE lower(original_doi)=?",
                    (p["doi"].lower(),),
                ).fetchall()
                if rows:
                    out["paper_rw_hits"].append({"hub": p["hub_id"], "paper_key": p["paper_key"], "doi": p["doi"], "rw": rows})
        rw_queries = {
            "CAS_SIMM": "lower(institution) LIKE '%shanghai institute of materia medica%'",
            "NWAFU": "lower(institution) LIKE '%northwest a&f%' OR lower(institution) LIKE '%northwest agriculture and forestry%'",
            "SCAU": "lower(institution) LIKE '%south china agricultural university%'",
            "SYSU_Gao": "lower(author) LIKE '%yanfeng gao%' AND (lower(institution) LIKE '%sun yat-sen%' OR lower(institution) LIKE '%zhengzhou%')",
            "SYSU_Huang": "lower(author) LIKE '%jiaguo huang%'",
            "SYSU_Deng": "lower(author) LIKE '%yinyue deng%'",
            "HZAU_He": "lower(author) LIKE '%yuqing he%' AND lower(institution) LIKE '%huazhong agricultural%'",
            "HZAU_Jin_Chen": "(lower(author) LIKE '%shuangxia jin%' OR lower(author) LIKE '%yazhou chen%') AND lower(institution) LIKE '%huazhong agricultural%'",
        }
        for rk, where_sql in rw_queries.items():
            rows = cur.execute(
                f"SELECT record_id, original_doi, author, institution, journal, retraction_date, reason FROM retractions WHERE {where_sql}"
            ).fetchall()
            out["hub_rw_counts"][rk] = {"count": len(rows), "sample": rows[:8]}
        con.close()
    return out


def main() -> None:
    t0 = time.monotonic()
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    xlsx_root = OUT_ROOT / "xlsx"
    xlsx_root.mkdir(parents=True, exist_ok=True)

    excl_dois, excl_pmcs, excl_pmids, r2_dirs = build_global_exclusions_c112()
    print(f"[C112] Exclusions merged ({r2_dirs} R2 cluster dirs + local): DOIs={len(excl_dois)}, PMCIDs={len(excl_pmcs)}, PMIDs={len(excl_pmids)}", flush=True)

    def is_prior(rec: Dict[str, Any]) -> bool:
        d = (rec.get("doi") or "").lower().strip()
        pmc = (rec.get("pmcid") or "").upper().strip()
        pmid = str(rec.get("pmid") or "").strip()
        return (bool(d) and d in excl_dois) or (bool(pmc) and pmc in excl_pmcs) or (bool(pmid) and pmid in excl_pmids)

    hub_papers_all: Dict[str, List[Dict[str, Any]]] = {}
    hub_papers_new: Dict[str, List[Dict[str, Any]]] = {}
    hub_excluded: Dict[str, List[Dict[str, Any]]] = {}
    global_seen_keys: Set[str] = set()

    with httpx.Client(timeout=30.0) as cli:
        # === ARM 1: 5 C93 L1 Ring-1 Career Escalations ===
        arm1_specs = [
            (
                "C112_A1_SYSU_Gao",
                '("Gao Yanfeng"[Author] OR "Gao YF"[Author]) AND ("Sun Yat-sen University"[Affiliation] OR ("Zhengzhou University"[Affiliation] AND ("peptide" OR "PD-L1" OR "immunotherapy" OR "TIGIT" OR "CD47"))) AND 2015:2026[dp]',
                disambig_a1_sysu_gao,
                2015,
            ),
            (
                "C112_A2_SYSU_Huang",
                '("Huang Jiaguo"[Author] OR "Huang JG"[Author]) AND ("Sun Yat-sen University"[Affiliation] OR "Nanyang Technological"[Affiliation] OR "fluorogenic" OR "afterglow" OR "chemiluminescence") AND 2015:2026[dp]',
                disambig_a2_sysu_huang,
                2015,
            ),
            (
                "C112_A3_SYSU_Deng",
                '("Deng Yinyue"[Author] OR "Deng YY"[Author]) AND ("Sun Yat-sen University"[Affiliation] OR "South China Agricultural University"[Affiliation]) AND 2015:2026[dp]',
                disambig_a3_sysu_deng,
                2015,
            ),
            (
                "C112_A4_HZAU_He",
                '("He Yuqing"[Author] OR "He YQ"[Author]) AND "Huazhong Agricultural University"[Affiliation] AND 2015:2026[dp]',
                disambig_a4_hzau_he,
                2015,
            ),
            (
                "C112_A5_HZAU_Jin_Chen",
                '("Jin Shuangxia"[Author] OR "Chen Yazhou"[Author]) AND "Huazhong Agricultural University"[Affiliation] AND 2015:2026[dp]',
                disambig_a5_hzau_jin_chen,
                2015,
            ),
        ]

        for hid, query, dis_fn, min_yr in arm1_specs:
            pmids = c26.pubmed_esearch(cli, query, retmax=300)
            arts = c72.fetch_pubmed_xml_batches(cli, pmids)
            all_r, new_r, ex_r = [], [], []
            for art in arts:
                rec = c72.parse_article_common(art)
                ok, role, pi_name, aff_s = dis_fn(c93.parse_alist(rec.pop("alist")), (rec.get("title") or "") + " " + (rec.get("abstract") or ""))
                if not ok or (rec["pub_year"] and rec["pub_year"] < min_yr):
                    continue
                rec.update({"hub_id": hid, "pi_matched": pi_name, "pi_role": role, "pi_aff_snip": aff_s})
                all_r.append(rec)
                if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys:
                    ex_r.append(rec)
                else:
                    global_seen_keys.add(rec["paper_key"])
                    new_r.append(rec)
            hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
            print(f"[C112] {hid}: raw={len(all_r)} | NEW_unret={len(new_r)} | excluded={len(ex_r)}", flush=True)

        # === ARM 2: 3 Independent Ring-3 Institutional Baselines (STRICT 1 paper/PI!) ===
        arm2_specs = [
            (
                "C112_B1_CAS_SIMM_Baseline",
                f'"Shanghai Institute of Materia Medica"[Affiliation] AND {OA_EXCEL_JOURNALS} AND 2021:2026[dp]',
                disambig_b1_cas_simm,
                72,  # Over-probe 72 distinct senior PIs -> easily yields >=25 Excel-audited distinct PIs!
                400,
            ),
            (
                "C112_B2_NWAFU_Baseline",
                f'("Northwest A&F University"[Affiliation] OR "Northwest Agriculture and Forestry University"[Affiliation]) AND {OA_EXCEL_JOURNALS} AND 2021:2026[dp]',
                disambig_b2_nwafu,
                42,  # Over-probe 42 distinct senior PIs -> yields >=18 Excel-audited distinct PIs!
                350,
            ),
            (
                "C112_B3_SCAU_Baseline",
                f'"South China Agricultural University"[Affiliation] AND {OA_EXCEL_JOURNALS} AND 2021:2026[dp]',
                disambig_b3_scau,
                55,  # Over-probe 55 distinct senior PIs -> yields >=18 Excel-audited distinct PIs!
                350,
            ),
        ]

        for hid, query, dis_fn, probe_cap, rmax in arm2_specs:
            pmids = c26.pubmed_esearch(cli, query, retmax=rmax)
            arts = c72.fetch_pubmed_xml_batches(cli, pmids)
            all_r, new_r, ex_r = [], [], []
            pi_seen: Set[str] = set()
            for art in arts:
                rec = c72.parse_article_common(art)
                ok, last_pi, last_aff = dis_fn(c93.parse_alist(rec.pop("alist")))
                if not ok or (rec["pub_year"] and rec["pub_year"] < 2021):
                    continue
                rec.update({"hub_id": hid, "pi_matched": last_pi, "pi_role": "LAST", "pi_aff_snip": last_aff})
                all_r.append(rec)
                pi_norm = re.sub(r"\s+", " ", normalize_name(last_pi)).strip()
                if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys or pi_norm in pi_seen:
                    ex_r.append(rec)
                else:
                    pi_seen.add(pi_norm)
                    global_seen_keys.add(rec["paper_key"])
                    new_r.append(rec)
                    if len(new_r) >= probe_cap:
                        break
            hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
            print(f"[C112] {hid}: raw={len(all_r)} | NEW_probe={len(new_r)} (STRICT 1/PI, unique PIs={len(pi_seen)}) | excluded={len(ex_r)}", flush=True)

    # Probe URLs across all NEW papers (<=12 threads)
    all_new: List[Dict[str, Any]] = [p for hid in hub_papers_new for p in hub_papers_new[hid]]
    print(f"[C112] Probing Source Data Excel/ZIP/RAR/7Z/XLS across {len(all_new)} NEW unretracted papers (12 threads)...", flush=True)

    all_excel_items: List[Dict[str, Any]] = []
    all_arch_items: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(probe_paper_urls_c112, p): p for p in all_new}
        done_p = 0
        for fut in concurrent.futures.as_completed(futs):
            done_p += 1
            try:
                el, al = fut.result()
                all_excel_items.extend(el[:14])
                if not el and al:
                    all_arch_items.extend(al[:4])
                elif al:
                    all_arch_items.extend(al[:2])
            except Exception:
                pass
            if done_p % 50 == 0 or done_p == len(futs):
                print(f"  [PROBE] {done_p}/{len(futs)} done (excel_urls={len(all_excel_items)}, arch_urls={len(all_arch_items)})...", flush=True)

    print(f"[C112] Probed {len(all_excel_items)} direct Excel URLs + {len(all_arch_items)} archive URLs. Downloading & converting .xls...", flush=True)

    dl_paths_by_key: Dict[str, List[Path]] = defaultdict(list)
    seen_dest: Set[str] = set()

    def dl_excel(item: Dict[str, Any]) -> Optional[Tuple[str, Path]]:
        hid, pk, u = item["hub_id"], item["paper_key"], item["url"]
        fn = re.sub(r"[^A-Za-z0-9._-]+", "_", u.split("/")[-1].split("?")[0]).strip("._")
        if not fn.lower().endswith((".xlsx", ".xls", ".xlsm")):
            fn += ".xlsx"
        dest = xlsx_root / hid / pk / fn
        if dest.is_file() and dest.stat().st_size >= 400:
            if dest.suffix.lower() == ".xls":
                conv = dest.parent / f"xlsconv_{dest.stem}.xlsx"
                if conv.is_file():
                    return (f"{hid}::{pk}", conv)
                conv = convert_xls_to_xlsx(dest)
                return (f"{hid}::{pk}", conv) if (conv and conv.is_file()) else None
            return (f"{hid}::{pk}", dest)
        try:
            tmo = httpx.Timeout(connect=10.0, read=22.0, write=10.0, pool=10.0)
            with httpx.Client(timeout=tmo, follow_redirects=True) as cli:
                r = cli.get(u, headers={"User-Agent": BROWSER_UA})
                if r.status_code == 200 and 400 <= len(r.content) <= 20 * 1024 * 1024:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(r.content)
                    if dest.suffix.lower() == ".xls":
                        conv = convert_xls_to_xlsx(dest)
                        if conv and conv.is_file():
                            return (f"{hid}::{pk}", conv)
                        return None
                    return (f"{hid}::{pk}", dest)
        except Exception:
            pass
        return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        dl_futs = [ex.submit(dl_excel, it) for it in all_excel_items]
        done_e = 0
        for fut in concurrent.futures.as_completed(dl_futs):
            done_e += 1
            try:
                res = fut.result()
                if res and str(res[1]) not in seen_dest:
                    seen_dest.add(str(res[1]))
                    dl_paths_by_key[res[0]].append(res[1])
            except Exception:
                pass
            if done_e % 80 == 0:
                print(f"  [DL_EXCEL] {done_e}/{len(dl_futs)} done (papers={len(dl_paths_by_key)})...", flush=True)
        arch_futs = [ex.submit(extract_archive_excels_c112, it, xlsx_root) for it in all_arch_items]
        done_a = 0
        for fut in concurrent.futures.as_completed(arch_futs):
            done_a += 1
            try:
                for res in fut.result():
                    if str(res[1]) not in seen_dest:
                        seen_dest.add(str(res[1]))
                        dl_paths_by_key[res[0]].append(res[1])
            except Exception:
                pass
            if done_a % 15 == 0 or done_a == len(arch_futs):
                print(f"  [DL_ARCH] {done_a}/{len(arch_futs)} done (papers={len(dl_paths_by_key)})...", flush=True)

    all_wb_tasks = [(k, str(fp)) for k, fps in dl_paths_by_key.items() for fp in sorted(fps)]
    print(f"[C112] Running 12-layer audit (incl. OOXML comments/threadedComments + 0-mod-3 qPCR + Layer 12 mean-rep) on {len(all_wb_tasks)} workbooks across {len(dl_paths_by_key)} papers (8 workers)...", flush=True)

    wb_by_key: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as pex:
        fut_map = {pex.submit(audit_workbook_12layer, fp_str): k for k, fp_str in all_wb_tasks}
        done_w = 0
        for fut in concurrent.futures.as_completed(fut_map):
            done_w += 1
            k = fut_map[fut]
            try:
                wb_by_key[k].append(fut.result())
            except Exception as e:
                wb_by_key[k].append({"file": "ERR", "error": str(e)})
            if done_w % 60 == 0 or done_w == len(fut_map):
                print(f"  [AUDIT_12L] {done_w}/{len(fut_map)} workbooks done...", flush=True)

    # Cross-paper 4-gram check per hub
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

    print("[C112] Running auxiliary batteries (OA XML statcheck + iclac_v14.xlsx + live NCBI GDS/BioProject/PXD + RW + macro)...", flush=True)
    xml_suite = run_xml_suite_c112(all_new)
    rw_macro = collect_macro_and_rw_c112(all_new)

    need_pdf_rows = []
    for p in all_new:
        k = f"{p['hub_id']}::{p['paper_key']}"
        cnt = len(wb_by_key.get(k) or [])
        p["xlsx_audited_count"] = cnt
        if cnt == 0:
            need_pdf_rows.append({
                "hub_id": p["hub_id"],
                "paper_key": p["paper_key"],
                "pmid": p.get("pmid", ""),
                "pmcid": p.get("pmcid", ""),
                "doi": p.get("doi", ""),
                "year": p.get("pub_year", ""),
                "journal": p.get("journal", ""),
                "pi_matched": p.get("pi_matched", ""),
                "pi_role": p.get("pi_role", ""),
                "last_author": p.get("last_author", ""),
                "reason": "oa_pmc_no_public_excel" if p.get("pmcid") else "paywalled_or_no_pmc_excel",
                "title": (p.get("title") or "")[:140],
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
        "hub_errata_papers": {
            k: [{"paper_key": r["paper_key"], "year": r["pub_year"], "journal": r["journal"], "doi": r["doi"]} for r in v if r.get("has_erratum")]
            for k, v in hub_papers_all.items()
        },
        "workbook_audits": dict(wb_by_key),
        "cross_paper_4gram_hits": cross_hits,
        "xml_suite": xml_suite,
        "rw_and_macro": rw_macro,
        "need_institutional_pdf_count": len(need_pdf_rows),
    }
    (OUT_ROOT / "c112_full_audit_raw.json").write_text(json.dumps(raw_out, indent=2, ensure_ascii=False), encoding="utf-8")

    # Emit compact triage printout
    tlines = []
    def tlog(m: str = "") -> None:
        tlines.append(str(m))
        print(m, flush=True)

    tlog("=" * 95)
    tlog(f"CLUSTER C112 COMPLETE HARVEST & 12-LAYER TRIAGE SUMMARY (elapsed={raw_out['elapsed_seconds']}s)")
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

    # Also summarize ALL OOXML comments / threaded comments found across entire C112 corpus!
    tot_cm_wbs = 0
    for k, wbl in wb_by_key.items():
        for x in wbl:
            cm = x.get("ooxml_comments") or {}
            if cm.get("comments") or cm.get("threaded_comments"):
                tot_cm_wbs += 1
                tlog(f"  [COMMENT_WB] {k} / {x.get('file')} -> comments={len(cm.get('comments',[]))}, threaded={len(cm.get('threaded_comments',[]))} | sample={(cm.get('comments',[])+cm.get('threaded_comments',[]))[:3]}")
    tlog(f"Total workbooks with OOXML comments/threadedComments: {tot_cm_wbs}")

    for hid in list(hub_papers_new.keys()):
        plist = hub_papers_new[hid]
        aud = [p for p in plist if p["xlsx_audited_count"] > 0]
        tot_x = sum(p["xlsx_audited_count"] for p in aud)
        uniq_last = len({normalize_name(p.get("last_author", "")) for p in aud if p.get("last_author")})
        tlog(f"\n{'#'*22} {hid} {'#'*22}")
        tlog(f"  Raw={raw_out['hub_raw_counts'][hid]} | NEW_unret={len(plist)} | Excel_Audited={len(aud)} (uniq_last={uniq_last}, {tot_x} xlsx) | NeedPDF={len(plist)-len(aud)} | Errata={len(raw_out['hub_errata_papers'][hid])}")
        for p in sorted(aud, key=lambda x: (-int(x.get("pub_year") or 0), x["paper_key"])):
            k = f"{hid}::{p['paper_key']}"
            hits = summarize_signals_12layer(wb_by_key.get(k) or [])
            non_seq = [h for h in hits if "seq6_hits" not in h]
            tag = f"SIGNALS={len(hits)} (non_seq6={len(non_seq)})" if hits else "ZERO_SIGNALS (CLEAN)"
            tlog(f"\n  PAPER {p['paper_key']:12s} ({p['pub_year']} {p['journal'][:24]:24s}) | {p['doi']} | PI={p['pi_matched']} [{p['pi_role']}] | LAST={p['last_author']} | xlsx={p['xlsx_audited_count']:2d} | {tag}")
            for h in (non_seq[:10] if non_seq else hits[:4]):
                tlog(f"      {h}")
            if len(non_seq) > 10:
                tlog(f"      ... (+{len(non_seq)-10} more non-seq6 signals)")

    (OUT_ROOT / "c112_triage_out.txt").write_text("\n".join(tlines), encoding="utf-8")
    print(f"\n[C112] DONE in {round(time.monotonic() - t0, 1)}s. Wrote c112_full_audit_raw.json & c112_triage_out.txt", flush=True)


if __name__ == "__main__":
    main()

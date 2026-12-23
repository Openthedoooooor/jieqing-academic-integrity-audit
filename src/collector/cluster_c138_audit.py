#!/usr/bin/env python3
"""
Cluster C138 Automated 14-Layer Forensic Audit Pipeline (Runs on R2, <=12 threads).

ARM 1 — C112 Heavyweight New Hubs Full-Career Ring-1 Deep Dive (2015-2026, 0% overlap w/ C1-C137):
  1. C138_A1_NWAFU_JiangweiWu : Jiangwei Wu* / Jiang Wei Wu* (吴江维, NWAFU — 3-paper 2026 L1 repeat hub!)
  2. C138_A2_SCAU_HaoRen      : Hao Ren* (任昊, SCAU — C112 PLoS Pathog 2025 triple-mechanism L1)
  3. C138_A3_SCAU_XiaofengGuo : Xiaofeng Guo* (郭霄峰, SCAU — C112 Commun Biol 2026 12/12 OASL L1)
  4. C138_A4_HZAU_XiyanYang   : Xiyan Yang* (杨细燕, HZAU — C112 Nat Commun 2024 dual-figure KO L1)
  5. C138_A5_SIMM_HEricXu     : H Eric Xu* / Huaqiang Xu* (徐华强, CAS SIMM — objective career test)
  6. C138_A6_SIMM_BeiliWu     : Beili Wu* (吴蓓丽, CAS SIMM — objective career test, excl. C112/C114 PMID 42115176!)

ARM 2 — Complete National 7-Institution Agricultural & Plant Sciences Matrix (2021-2026, STRICT 1 paper/PI):
  7. C138_B1_SICAU_Baseline   : Sichuan Agricultural University (四川农业大学, n>=15 distinct senior PIs, strictly excl. C19/C44 Mingzhou Li!)

ARM 3 — Brand-New Track: National Dual Flagship Industrial Biotech / Synthetic Biology / Food & Fermentation Baselines (2021-2026, STRICT 1 paper/PI):
  8. C138_C1_Jiangnan_Baseline    : Jiangnan University (江南大学, Wuxi, main campus / food & fermentation, excl. Affiliated Hospital, n>=15 distinct senior PIs)
  9. C138_C2_NanjingTech_Baseline : Nanjing Tech University (南京工业大学, Nanjing, synthetic biology & biochem eng, n>=15 distinct senior PIs)

Mandatory C138 14-Layer Forensic Upgrades:
  - .zip/.rar/.7z archive unpacking + legacy .xls -> .xlsx conversion (xlrd 2.0.2)
  - C93/C112 12-layer engine (v1.1 + F1-F6 + raw OOXML <f> + docProps/core.xml + 0-mod-3 qPCR + xl/comments*.xml & threadedComments + Layer 12 mean-imputed replicate)
  - Layer 13: ImageJ IntDen / RawIntDen vs Area*Mean consistency & duplicated-measurement detector
  - Layer 14: Dual-table / cross-year paired-block tail-preserving offset & exact-float cloning detector
  - Official NCBI E-utilities db=gds/bioproject + iclac_v14.xlsx + statcheck + RW SQLite + 2021-2026 institutional macro telemetry
"""
from __future__ import annotations

import concurrent.futures
import csv
import datetime as dt
import json
import math
import re
import sqlite3
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import httpx
import openpyxl

# Reuse battle-tested helpers on R2
sys.path.insert(0, "/home/auditor/10T3/paper_audit/cluster_C112_cas_simm_nwafu_scau_r1")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/cluster_C93_sysupharm_hzau_cas_big_im")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/cluster_C72_xmu_lin_r2_sysu_pharm_pumch_baseline")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/cluster_C26_xmu_you_baseline")
import cluster_c26_xmu_audit as c26
import cluster_c72_audit as c72
import cluster_c93_audit as c93
import cluster_c112_audit as c112

AUDIT_ROOT = Path("/home/auditor/10T3/paper_audit")
OUT_ROOT = AUDIT_ROOT / "cluster_C138_c112r1_sicau_jiangnan_njtech"
LOCAL_EXCL_PATH = OUT_ROOT / "c138_local_exclusions.json"
MERGED_EXCL_PATH = OUT_ROOT / "c138_global_exclusions_merged.json"
RW_DB = AUDIT_ROOT / "text_citation/data/retraction_watch.sqlite"

BROWSER_UA = c112.BROWSER_UA

# Explicit seeds to guarantee 0% overlap even before disk-cache scan
EXPLICIT_EXCLUDE_PMCS = {
    "PMC13648969", "PMC13686457",  # C112 NWAFU Jiangwei Wu
    "PMC12774351", "PMC13554124",  # C112 SCAU Hao Ren & Xiaofeng Guo
    "PMC11231324", "PMC13159215", "PMC10248653", "PMC9132996",  # C112 ARM-1
    "PMC13376550", "PMC13095663", "PMC11237538",  # C112/C114 CAS SIMM (Beili Wu / Qiang Zhao / Bingqing Xia)
    "PMC13447107", "PMC12177050", "PMC13298417",
    "PMC12851441", "PMC12875582",  # Wave-3 SCAU
}
EXPLICIT_EXCLUDE_PMIDS = {
    "42115346",  # C112 H Eric Xu NSMB 2026
    "42115176",  # C112 & C114 Beili Wu Nat Commun 2026
    "42848794", "42873832",  # C112 Jiangwei Wu
    "41460948", "42249076",  # C112 Hao Ren & Xiaofeng Guo
    "38977687",  # C112 Xiyan Yang
}
EXPLICIT_EXCLUDE_DOIS = {
    "10.1038/s41594-026-01806-7",
    "10.1038/s41467-026-72728-7",
    "10.1371/journal.pgen.1012329",
    "10.1371/journal.pbio.3004061",
    "10.1371/journal.ppat.1013843",
    "10.1038/s42003-026-10391-w",
    "10.1038/s41467-024-50097-3",
}

OA_EXCEL_JOURNALS_C138 = (
    '("Nature communications"[Journal] OR "Communications biology"[Journal] '
    'OR "Communications chemistry"[Journal] OR "npj science of food"[Journal] '
    'OR "Nature metabolism"[Journal] OR "Nature cell biology"[Journal] '
    'OR "Nature structural & molecular biology"[Journal] OR "Nature genetics"[Journal] '
    'OR "Nature immunology"[Journal] OR "Nature microbiology"[Journal] '
    'OR "Nature neuroscience"[Journal] OR "Nature medicine"[Journal] '
    'OR "Nature cancer"[Journal] OR "Nature chemical biology"[Journal] '
    'OR "Nature biotechnology"[Journal] OR "Nature methods"[Journal] '
    'OR "Nature plants"[Journal] OR "Nature aging"[Journal] '
    'OR "Nature food"[Journal] OR "Nature chemistry"[Journal] '
    'OR "Nature catalysis"[Journal] OR "Nature synthesis"[Journal] '
    'OR "Nature chemical engineering"[Journal] OR "Nature sustainability"[Journal] '
    'OR "Signal transduction and targeted therapy"[Journal] OR "Cell research"[Journal] '
    'OR "Cell discovery"[Journal] OR "Cell death & disease"[Journal] '
    'OR "EMBO reports"[Journal] OR "The EMBO journal"[Journal] '
    'OR "Advanced science (Weinheim, Baden-Wurttemberg, Germany)"[Journal] '
    'OR "The Journal of clinical investigation"[Journal] OR "eLife"[Journal] '
    'OR "PLoS biology"[Journal] OR "PLoS genetics"[Journal] OR "PLoS pathogens"[Journal] '
    'OR "Genome biology"[Journal] OR "Nucleic acids research"[Journal] '
    'OR "Science advances"[Journal] OR "Acta pharmaceutica Sinica. B"[Journal] '
    'OR "Proceedings of the National Academy of Sciences of the United States of America"[Journal] '
    'OR "Plant biotechnology journal"[Journal] OR "Microbiome"[Journal] OR "mBio"[Journal] '
    'OR "Molecular plant"[Journal] OR "Plant communications"[Journal] '
    'OR "Microbial cell factories"[Journal] OR "Biotechnology for biofuels and bioproducts"[Journal] '
    'OR "Metabolic engineering"[Journal] OR "Nature"[Journal] OR "Cell"[Journal] OR "Science"[Journal])'
)

DOI_RE = c112.DOI_RE
PMC_RE = c112.PMC_RE
PMID_RE = c112.PMID_RE


def build_global_exclusions_c138() -> Tuple[Set[str], Set[str], Set[str], int]:
    """Merge local C1-C137 exclusions + ALL R2 cluster_C* dirs (excluding C138)."""
    if MERGED_EXCL_PATH.is_file() and MERGED_EXCL_PATH.stat().st_size > 100_000:
        d = json.loads(MERGED_EXCL_PATH.read_text(encoding="utf-8"))
        return (
            set(d.get("dois", [])) | EXPLICIT_EXCLUDE_DOIS,
            set(d.get("pmcids", [])) | EXPLICIT_EXCLUDE_PMCS,
            set(d.get("pmids", [])) | EXPLICIT_EXCLUDE_PMIDS,
            int(d.get("r2_cluster_dirs_scanned", 136)),
        )
    dois: Set[str] = set(EXPLICIT_EXCLUDE_DOIS)
    pmcs: Set[str] = set(EXPLICIT_EXCLUDE_PMCS)
    pmids: Set[str] = set(EXPLICIT_EXCLUDE_PMIDS)

    if LOCAL_EXCL_PATH.is_file():
        loc = json.loads(LOCAL_EXCL_PATH.read_text(encoding="utf-8", errors="ignore"))
        dois.update(d.lower().strip() for d in loc.get("dois", []) if d)
        pmcs.update(p.upper().strip() for p in loc.get("pmcids", []) if p)
        pmids.update(str(p).strip() for p in loc.get("pmids", []) if p)

    r2_dirs = 0
    for d in sorted(AUDIT_ROOT.iterdir()):
        if not d.is_dir() or not d.name.startswith("cluster_C"):
            continue
        if d.name.startswith("cluster_C138"):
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


def fn_norm(fn: str) -> str:
    return re.sub(r"[^a-z]", "", (fn or "").lower())


def pi_compact_key(full_name: str) -> str:
    """Collapse spaces/hyphens so 'Jiangwei Wu' == 'Jiang Wei Wu' -> 'jiangweiwu'."""
    return re.sub(r"[^a-z]", "", (full_name or "").lower())


# --- Strict Disambiguators (c93.parse_alist returns (LastName, ForeName, aff)) ---

def disambig_a1_nwafu_jiangwei_wu(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "wu" and fn_l == "jiangwei":
            if any(k in af for k in ("northwest a&f", "northwest a & f", "northwest agriculture", "yangling")):
                role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a2_scau_hao_ren(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "ren" and fn_l == "hao":
            if "south china agricultural" in af:
                role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a3_scau_xiaofeng_guo(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "guo" and fn_l == "xiaofeng":
            if "south china agricultural" in af:
                role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a4_hzau_xiyan_yang(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "yang" and fn_l == "xiyan":
            if "huazhong agricultural" in af:
                role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a5_simm_h_eric_xu(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "xu" and fn_l in ("heric", "huaqiang", "eric", "huaqiangeric", "h"):
            if fn_l == "h" and "shanghai institute of materia medica" not in af:
                continue
            if any(k in af for k in ("shanghai institute of materia medica", "van andel", "university of chinese academy of sciences")):
                if "shanghai institute of materia medica" in af or "van andel" in af or "gpcr" in text_blob.lower() or "receptor" in text_blob.lower():
                    role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
                    return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_a6_simm_beili_wu(alist: List[Tuple[str, str, str]], text_blob: str) -> Tuple[bool, str, str, str]:
    n = len(alist)
    for idx, (ln, fn, aff) in enumerate(alist):
        ln_l, fn_l, af = ln.lower().strip(), fn_norm(fn), aff.lower()
        if ln_l == "wu" and fn_l == "beili":
            if any(k in af for k in ("shanghai institute of materia medica", "shanghaitech", "chinese academy of sciences")):
                role = "LAST" if idx == n - 1 else ("CO-LAST" if idx >= n - 2 else ("FIRST" if idx == 0 else "MID"))
                return True, role, f"{fn} {ln}".strip(), aff[:160]
    return False, "", "", ""


def disambig_b1_sicau(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    # Strictly exclude Mingzhou Li (C19/C44) anywhere in author list!
    for ln_i, fn_i, _ in alist:
        if ln_i.lower().strip() == "li" and fn_norm(fn_i) == "mingzhou":
            return False, "", ""
    ln, fn, aff = alist[-1]
    af = aff.lower()
    if "sichuan agricultural university" in af:
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


def disambig_c1_jiangnan(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    ln, fn, aff = alist[-1]
    af = aff.lower()
    if "jiangnan university" in af and "affiliated hospital" not in af and "wuxi people" not in af and "wuxi no." not in af:
        return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


def disambig_c2_nanjing_tech(alist: List[Tuple[str, str, str]]) -> Tuple[bool, str, str]:
    if not alist:
        return False, "", ""
    ln, fn, aff = alist[-1]
    af = aff.lower()
    if any(k in af for k in ("nanjing tech university", "nanjing university of technology")):
        if "nanjing university of science and technology" not in af:
            return True, f"{fn} {ln}".strip(), aff[:160]
    return False, "", ""


# --- NEW C138 LAYER 13: ImageJ IntDen/RawIntDen vs Area*Mean Consistency ---

def scan_imagej_intden_consistency(xlsx_path: Path) -> List[Dict[str, Any]]:
    hits: List[Dict[str, Any]] = []
    try:
        wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
        for sh in wb.sheetnames[:25]:
            ws = wb[sh]
            rows = list(ws.iter_rows(max_row=250, max_col=20, values_only=True))
            if len(rows) < 5:
                continue
            # Find header row containing Area + Mean + (IntDen or RawIntDen)
            for h_idx, r in enumerate(rows[:10]):
                col_map = {}
                for ci, v in enumerate(r):
                    if isinstance(v, str):
                        vl = v.strip().lower()
                        if vl in ("area", "area(um2)", "area (μm2)"):
                            col_map["area"] = ci
                        elif vl in ("mean", "mean gray value"):
                            col_map["mean"] = ci
                        elif vl in ("intden", "integrated density"):
                            col_map["intden"] = ci
                        elif vl in ("rawintden",):
                            col_map["rawintden"] = ci
                if "area" in col_map and "mean" in col_map and ("intden" in col_map or "rawintden" in col_map):
                    mismatches = []
                    seen_triples = defaultdict(list)
                    id_key = "intden" if "intden" in col_map else "rawintden"
                    for ri, dr in enumerate(rows[h_idx + 1 :], h_idx + 2):
                        try:
                            a = float(dr[col_map["area"]])
                            m = float(dr[col_map["mean"]])
                            idv = float(dr[col_map[id_key]])
                        except Exception:
                            continue
                        if a > 0 and m > 0 and idv > 0:
                            exp = a * m
                            rel_err = abs(idv - exp) / max(exp, 1e-9)
                            # Allow constant pixel-scale factor ratio = idv / exp; check if non-constant ratio!
                            mismatches.append((ri, round(idv / exp, 6), a, m, idv))
                            seen_triples[(round(a, 4), round(m, 4), round(idv, 4))].append(ri)
                    # Check if ratio idv/(area*mean) varies erratically (median != row by >5% on >=3 rows)
                    if len(mismatches) >= 5:
                        ratios = sorted(x[1] for x in mismatches)
                        med = ratios[len(ratios) // 2]
                        bad = [x for x in mismatches if med > 0 and abs(x[1] - med) / med > 0.05]
                        if len(bad) >= 3:
                            hits.append({
                                "sheet": sh,
                                "type": "imagej_intden_ratio_break",
                                "median_ratio": med,
                                "bad_rows": len(bad),
                                "total_rows": len(mismatches),
                                "samples": bad[:5],
                            })
                    dup_triples = [(k, v) for k, v in seen_triples.items() if len(v) >= 2]
                    if len(dup_triples) >= 3:
                        hits.append({
                            "sheet": sh,
                            "type": "imagej_duplicate_triples",
                            "dup_groups": len(dup_triples),
                            "samples": dup_triples[:5],
                        })
                    break
        wb.close()
    except Exception:
        pass
    return hits


# --- NEW C138 LAYER 14: Dual-Table / Cross-Year Tail-Preserving Offset & Exact-Match Detector ---

def scan_paired_block_tail_preservation(xlsx_path: Path) -> List[Dict[str, Any]]:
    """Detect (a) stacked dual-table (same row ID appearing twice, e.g. 2023 vs 2022) with excessive exact or 0.1-multiple diffs,
    and (b) adjacent numeric columns with >=5 6-decimal bit-exact matches across >=25 rows (like Mol Breed 2015==2016)."""
    hits: List[Dict[str, Any]] = []
    try:
        wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
        for sh in wb.sheetnames[:25]:
            ws = wb[sh]
            rows = list(ws.iter_rows(max_row=650, max_col=16, values_only=True))
            if len(rows) < 16:
                continue
            # (a) Stacked dual-table by matching Col A string ID appearing exactly twice
            id_rows: Dict[str, List[Tuple[int, Tuple[Any, ...]]]] = defaultdict(list)
            for ri, r in enumerate(rows, 1):
                if r and isinstance(r[0], str):
                    k = r[0].strip()
                    if 2 <= len(k) <= 40 and not k.lower().startswith(("sample", "gene", "id", "name", "table", "fig", "group", "rep")):
                        id_rows[k].append((ri, r))
            paired_ids = [(k, v[0], v[1]) for k, v in id_rows.items() if len(v) == 2 and (v[1][0] - v[0][0]) >= 8]
            if len(paired_ids) >= 12:
                tot = exact = last2 = 0
                sample_pairs = []
                for k, (r1i, r1), (r2i, r2) in paired_ids:
                    for c in range(1, min(len(r1), len(r2), 14)):
                        a, b = r1[c], r2[c]
                        if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
                            fa, fb = float(a), float(b)
                            if math.isfinite(fa) and math.isfinite(fb) and abs(fa - round(fa, 1)) > 1e-4:
                                tot += 1
                                d_milli = abs(round(fa * 1000) - round(fb * 1000))
                                if abs(fa - fb) < 1e-9:
                                    exact += 1
                                if d_milli % 100 == 0:
                                    last2 += 1
                                    if len(sample_pairs) < 6:
                                        sample_pairs.append((k, r1i, r2i, c + 1, round(fa, 5), round(fb, 5)))
                if tot >= 40 and (last2 / tot >= 0.08 or exact / tot >= 0.08):
                    hits.append({
                        "sheet": sh,
                        "type": "stacked_dual_table_tail_clone",
                        "paired_ids": len(paired_ids),
                        "cells": tot,
                        "exact": exact,
                        "last2_mod01": last2,
                        "last2_pct": round(100.0 * last2 / tot, 2),
                        "samples": sample_pairs,
                    })

            # (b) Adjacent high-precision float columns (e.g. Year 2015 vs Year 2016) with >=5 6-dec bit-exact matches while >=50% differ
            ncol = min(max(len(r) for r in rows), 12)
            for c1 in range(ncol):
                for c2 in range(c1 + 1, min(c1 + 4, ncol)):
                    pairs = []
                    eq_hi = []
                    for ri, r in enumerate(rows, 1):
                        if c2 < len(r):
                            a, b = r[c1], r[c2]
                            if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
                                fa, fb = float(a), float(b)
                                if math.isfinite(fa) and math.isfinite(fb) and fa != 0 and fb != 0:
                                    pairs.append((ri, fa, fb))
                                    if abs(fa - fb) < 1e-12 and abs(fa - round(fa, 4)) > 1e-6:
                                        eq_hi.append((ri, fa))
                    if len(pairs) >= 25 and len(eq_hi) >= 6 and (len(eq_hi) / len(pairs)) <= 0.85:
                        hits.append({
                            "sheet": sh,
                            "type": "paired_col_highprec_clone",
                            "cols_1based": [c1 + 1, c2 + 1],
                            "paired_rows": len(pairs),
                            "exact_hi_prec": len(eq_hi),
                            "exact_pct": round(100.0 * len(eq_hi) / len(pairs), 2),
                            "samples": eq_hi[:5],
                        })
        wb.close()
    except Exception:
        pass
    return hits


def audit_workbook_14layer(fp_str: str) -> Dict[str, Any]:
    fp = Path(fp_str)
    res = c112.audit_workbook_12layer(fp_str)
    res["imagej_intden_hits"] = scan_imagej_intden_consistency(fp)
    res["dual_table_tail_hits"] = scan_paired_block_tail_preservation(fp)
    return res


def summarize_signals_14layer(wblist: List[Dict[str, Any]]) -> List[str]:
    sigs = c112.summarize_signals_12layer(wblist)
    for x in wblist:
        fn = x.get("file", "?")
        for ih in x.get("imagej_intden_hits") or []:
            sigs.insert(0, f"[IMAGEJ_INTDEN] {fn}: {ih}")
        for dh in x.get("dual_table_tail_hits") or []:
            sigs.insert(0, f"[DUAL_TABLE_TAIL] {fn}: {dh}")
    return sigs


def collect_macro_and_rw_c138(all_new_papers: List[Dict[str, Any]]) -> Dict[str, Any]:
    out: Dict[str, Any] = {"macro_2021_2026": {}, "paper_rw_hits": [], "hub_rw_counts": {}}
    macro_specs = {
        "SICAU": '"Sichuan Agricultural University"[Affiliation] AND 2021:2026[dp]',
        "JIANGNAN": '"Jiangnan University"[Affiliation] AND 2021:2026[dp]',
        "NANJING_TECH": '("Nanjing Tech University"[Affiliation] OR "Nanjing University of Technology"[Affiliation]) AND 2021:2026[dp]',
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
            "SICAU": "lower(institution) LIKE '%sichuan agricultural university%'",
            "JIANGNAN": "lower(institution) LIKE '%jiangnan university%'",
            "NANJING_TECH": "lower(institution) LIKE '%nanjing tech university%' OR lower(institution) LIKE '%nanjing university of technology%'",
            "NWAFU_JiangweiWu": "(lower(author) LIKE '%jiangwei wu%' OR lower(author) LIKE '%jiang wei wu%') AND lower(institution) LIKE '%northwest%'",
            "SCAU_HaoRen": "lower(author) LIKE '%hao ren%' AND lower(institution) LIKE '%south china agricultural%'",
            "SCAU_XiaofengGuo": "lower(author) LIKE '%xiaofeng guo%' AND lower(institution) LIKE '%south china agricultural%'",
            "HZAU_XiyanYang": "lower(author) LIKE '%xiyan yang%' AND lower(institution) LIKE '%huazhong agricultural%'",
            "SIMM_HEricXu": "(lower(author) LIKE '%eric xu%' OR lower(author) LIKE '%huaqiang xu%') AND (lower(institution) LIKE '%materia medica%' OR lower(institution) LIKE '%van andel%')",
            "SIMM_BeiliWu": "lower(author) LIKE '%beili wu%'",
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
    (OUT_ROOT / "xml").mkdir(parents=True, exist_ok=True)
    xlsx_root = OUT_ROOT / "xlsx"
    xlsx_root.mkdir(parents=True, exist_ok=True)
    # Strictly isolate any imported helper outputs to C138 workspace
    c93.OUT_ROOT = OUT_ROOT
    c112.OUT_ROOT = OUT_ROOT

    excl_dois, excl_pmcs, excl_pmids, r2_dirs = build_global_exclusions_c138()
    print(f"[C138] Exclusions merged ({r2_dirs} R2 cluster dirs + local): DOIs={len(excl_dois)}, PMCIDs={len(excl_pmcs)}, PMIDs={len(excl_pmids)}", flush=True)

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
        # === ARM 1: 6 C112 Heavyweight New Hubs Full-Career Ring-1 Escalations ===
        arm1_specs = [
            (
                "C138_A1_NWAFU_JiangweiWu",
                '("Wu Jiangwei"[Author] OR "Wu JW"[Author] OR "Wu Jiang Wei"[Author]) AND ("Northwest A&F University"[Affiliation] OR "Northwest Agriculture and Forestry University"[Affiliation]) AND 2015:2026[dp]',
                disambig_a1_nwafu_jiangwei_wu,
                2015,
                250,
            ),
            (
                "C138_A2_SCAU_HaoRen",
                '("Ren Hao"[Author] OR "Ren H"[Author]) AND "South China Agricultural University"[Affiliation] AND 2015:2026[dp]',
                disambig_a2_scau_hao_ren,
                2015,
                250,
            ),
            (
                "C138_A3_SCAU_XiaofengGuo",
                '("Guo Xiaofeng"[Author] OR "Guo XF"[Author]) AND "South China Agricultural University"[Affiliation] AND 2015:2026[dp]',
                disambig_a3_scau_xiaofeng_guo,
                2015,
                250,
            ),
            (
                "C138_A4_HZAU_XiyanYang",
                '("Yang Xiyan"[Author] OR "Yang XY"[Author]) AND "Huazhong Agricultural University"[Affiliation] AND 2015:2026[dp]',
                disambig_a4_hzau_xiyan_yang,
                2015,
                250,
            ),
            (
                "C138_A5_SIMM_HEricXu",
                '("Xu HE"[Author] OR "Xu H Eric"[Author] OR "Xu Huaqiang"[Author]) AND ("Shanghai Institute of Materia Medica"[Affiliation] OR "Van Andel"[Affiliation]) AND 2015:2026[dp]',
                disambig_a5_simm_h_eric_xu,
                2015,
                400,
            ),
            (
                "C138_A6_SIMM_BeiliWu",
                '("Wu Beili"[Author] OR "Wu BL"[Author]) AND ("Shanghai Institute of Materia Medica"[Affiliation] OR "ShanghaiTech"[Affiliation]) AND 2015:2026[dp]',
                disambig_a6_simm_beili_wu,
                2015,
                300,
            ),
        ]

        for hid, query, dis_fn, min_yr, rmax in arm1_specs:
            pmids = c26.pubmed_esearch(cli, query, retmax=rmax)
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
            print(f"[C138] {hid}: raw={len(all_r)} | NEW_unret={len(new_r)} | excluded={len(ex_r)}", flush=True)

        # === ARM 2 & ARM 3: 3 Independent Ring-3 Institutional Baselines (STRICT 1 paper/PI via compact key!) ===
        arm23_specs = [
            (
                "C138_B1_SICAU_Baseline",
                f'"Sichuan Agricultural University"[Affiliation] AND {OA_EXCEL_JOURNALS_C138} AND 2021:2026[dp]',
                disambig_b1_sicau,
                50,
                350,
            ),
            (
                "C138_C1_Jiangnan_Baseline",
                f'"Jiangnan University"[Affiliation] AND {OA_EXCEL_JOURNALS_C138} AND 2021:2026[dp]',
                disambig_c1_jiangnan,
                55,
                350,
            ),
            (
                "C138_C2_NanjingTech_Baseline",
                f'("Nanjing Tech University"[Affiliation] OR "Nanjing University of Technology"[Affiliation]) AND {OA_EXCEL_JOURNALS_C138} AND 2021:2026[dp]',
                disambig_c2_nanjing_tech,
                55,
                350,
            ),
        ]

        for hid, query, dis_fn, probe_cap, rmax in arm23_specs:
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
                pi_k = pi_compact_key(last_pi)
                if is_prior(rec) or rec["is_review"] or rec["is_retracted_pubmed"] or rec["paper_key"] in global_seen_keys or pi_k in pi_seen:
                    ex_r.append(rec)
                else:
                    pi_seen.add(pi_k)
                    global_seen_keys.add(rec["paper_key"])
                    new_r.append(rec)
                    if len(new_r) >= probe_cap:
                        break
            hub_papers_all[hid], hub_papers_new[hid], hub_excluded[hid] = all_r, new_r, ex_r
            print(f"[C138] {hid}: raw={len(all_r)} | NEW_probe={len(new_r)} (STRICT 1/PI, unique PIs={len(pi_seen)}) | excluded={len(ex_r)}", flush=True)

    # Probe URLs across all NEW papers (12 threads)
    all_new: List[Dict[str, Any]] = [p for hid in hub_papers_new for p in hub_papers_new[hid]]
    print(f"[C138] Probing Source Data Excel/ZIP/RAR/7Z/XLS across {len(all_new)} NEW unretracted papers (12 threads)...", flush=True)

    all_excel_items: List[Dict[str, Any]] = []
    all_arch_items: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(c112.probe_paper_urls_c112, p): p for p in all_new}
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

    print(f"[C138] Probed {len(all_excel_items)} direct Excel URLs + {len(all_arch_items)} archive URLs. Downloading & converting .xls...", flush=True)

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
                conv = c112.convert_xls_to_xlsx(dest)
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
                        conv = c112.convert_xls_to_xlsx(dest)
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
            if done_e % 100 == 0 or done_e == len(dl_futs):
                print(f"  [DL_EXCEL] {done_e}/{len(dl_futs)} done (papers={len(dl_paths_by_key)})...", flush=True)
        arch_futs = [ex.submit(c112.extract_archive_excels_c112, it, xlsx_root) for it in all_arch_items]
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
    print(f"[C138] Running 14-layer audit (incl. OOXML comments + ImageJ IntDen + Dual-Table tail + 0-mod-3 qPCR) on {len(all_wb_tasks)} workbooks across {len(dl_paths_by_key)} papers (8 workers)...", flush=True)

    wb_by_key: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as pex:
        fut_map = {pex.submit(audit_workbook_14layer, fp_str): k for k, fp_str in all_wb_tasks}
        done_w = 0
        for fut in concurrent.futures.as_completed(fut_map):
            done_w += 1
            k = fut_map[fut]
            try:
                wb_by_key[k].append(fut.result())
            except Exception as e:
                wb_by_key[k].append({"file": "ERR", "error": str(e)})
            if done_w % 80 == 0 or done_w == len(fut_map):
                print(f"  [AUDIT_14L] {done_w}/{len(fut_map)} workbooks done...", flush=True)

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

    print("[C138] Running auxiliary batteries (OA XML statcheck + iclac_v14.xlsx + live NCBI GDS/BioProject + RW + macro)...", flush=True)
    xml_suite = c112.run_xml_suite_c112(all_new)
    rw_macro = collect_macro_and_rw_c138(all_new)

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
    (OUT_ROOT / "c138_full_audit_raw.json").write_text(json.dumps(raw_out, indent=2, ensure_ascii=False), encoding="utf-8")

    # Emit compact triage printout
    tlines = []
    def tlog(m: str = "") -> None:
        tlines.append(str(m))
        print(m, flush=True)

    tlog("=" * 95)
    tlog(f"CLUSTER C138 COMPLETE HARVEST & 14-LAYER TRIAGE SUMMARY (elapsed={raw_out['elapsed_seconds']}s)")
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
        uniq_last = len({pi_compact_key(p.get("last_author", "")) for p in aud if p.get("last_author")})
        tlog(f"\n{'#'*22} {hid} {'#'*22}")
        tlog(f"  Raw={raw_out['hub_raw_counts'][hid]} | NEW_unret={len(plist)} | Excel_Audited={len(aud)} (uniq_last={uniq_last}, {tot_x} xlsx) | NeedPDF={len(plist)-len(aud)} | Errata={len(raw_out['hub_errata_papers'][hid])}")
        for p in sorted(aud, key=lambda x: (-int(x.get("pub_year") or 0), x["paper_key"])):
            k = f"{hid}::{p['paper_key']}"
            hits = summarize_signals_14layer(wb_by_key.get(k) or [])
            non_seq = [h for h in hits if "seq6_hits" not in h]
            tag = f"SIGNALS={len(hits)} (non_seq6={len(non_seq)})" if hits else "ZERO_SIGNALS (CLEAN)"
            tlog(f"\n  PAPER {p['paper_key']:12s} ({p['pub_year']} {p['journal'][:24]:24s}) | {p['doi']} | PI={p['pi_matched']} [{p['pi_role']}] | LAST={p['last_author']} | xlsx={p['xlsx_audited_count']:2d} | {tag}")
            for h in (non_seq[:10] if non_seq else hits[:4]):
                tlog(f"      {h}")
            if len(non_seq) > 10:
                tlog(f"      ... (+{len(non_seq)-10} more non-seq6 signals)")

    (OUT_ROOT / "c138_triage_out.txt").write_text("\n".join(tlines), encoding="utf-8")
    print(f"\n[C138] DONE in {round(time.monotonic() - t0, 1)}s. Wrote c138_full_audit_raw.json & c138_triage_out.txt", flush=True)


if __name__ == "__main__":
    main()

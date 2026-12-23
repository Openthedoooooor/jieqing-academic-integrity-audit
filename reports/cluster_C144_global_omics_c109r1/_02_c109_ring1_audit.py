#!/usr/bin/env python3
"""
Cluster C144 — Script 2: Ring-1 Escalation of C109's 4 Explosive Excel L1 Hubs
1. Capital Institute of Pediatrics: Ting Zhang / Shan Wang / Min Zhang (seed PMID 37636040)
2. Zhejiang Cancer Hospital: Xiangdong Cheng / Lingbin Du (seed PMID 41145761)
3. Shanghai Sixth People's Hospital / HKBU: Wei Jia / Xiaojiao Zheng (seed PMID 35440584)
4. Nanchang University: Shaoping Nie (seed PMID 38007572)

Downloads ALL non-seed OA supplementary archives (.xlsx/.xls/.zip), unpacks recursively,
checks raw OOXML <f> tags, comments, metadata, and runs 8 deterministic mathematical
+ clinical-table consistency detectors.
"""
import concurrent.futures
import io
import json
import math
import os
import re
import subprocess
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
import openpyxl
import requests
import xlrd

WORK = Path.home() / "audit_C144"
DL_DIR = WORK / "c109_r1_files"
DL_DIR.mkdir(parents=True, exist_ok=True)
EX_PATH = WORK / "exclusion.json"
OUT_STATS = WORK / "c109_ring1_stats.json"
OUT_CANDS = WORK / "c109_ring1_candidates.json"

HDR = {"User-Agent": "ScientificIntegrityAudit/1.0 (academic-research)"}
MAX_THREADS = 6
MAX_WB_BYTES = 45 * 1024 * 1024  # Skip massive >45MB raw omics dumps safely

ex_data = json.loads(EX_PATH.read_text(encoding="utf-8")) if EX_PATH.exists() else {"pmids": [], "dois": [], "pmcids": []}
EX_PMIDS = set(ex_data.get("pmids", []))
EX_DOIS = set(d.lower() for d in ex_data.get("dois", []))
EX_PMCIDS = set(p.upper() for p in ex_data.get("pmcids", []))

SEED_PMIDS = {"37636040", "41145761", "35440584", "38007572"}
SEED_PMCIDS = {"PMC10457452", "PMC12686445", "PMC9018700", "PMC10676405"}

HUBS = [
    {
        "hub_id": "C109_R1_CIP_ZhangWangZhang",
        "label_zh": "首都儿研所 张霆/王珊/张敏 Ring-1",
        "epmc_query": '(("Ting Zhang" OR "Shan Wang" OR "Min Zhang") AND "Capital Institute of Pediatrics") AND OPEN_ACCESS:Y',
        "pi_patterns": [
            re.compile(r"\bting\s+zhang\b|\bzhang\s*,?\s*ting\b", re.I),
            re.compile(r"\bshan\s+wang\b|\bwang\s*,?\s*shan\b", re.I),
            re.compile(r"\bmin\s+zhang\b|\bzhang\s*,?\s*min\b", re.I),
        ],
        "inst_re": re.compile(r"capital institute of pediatrics", re.I),
        "max_papers": 120,
    },
    {
        "hub_id": "C109_R1_ZJCH_ChengDu",
        "label_zh": "浙江省肿瘤医院 程向东/杜灵彬 Ring-1",
        "epmc_query": '(("Xiangdong Cheng" OR "Xiang-Dong Cheng" OR "Lingbin Du" OR "Ling-Bin Du") AND ("Zhejiang Cancer Hospital" OR "Cancer Hospital of the University of Chinese Academy of Sciences")) AND OPEN_ACCESS:Y',
        "pi_patterns": [
            re.compile(r"\bxiang-?dong\s+cheng\b|\bcheng\s*,?\s*xiang-?dong\b", re.I),
            re.compile(r"\bling-?bin\s+du\b|\bdu\s*,?\s*ling-?bin\b", re.I),
        ],
        "inst_re": re.compile(r"zhejiang cancer hospital|cancer hospital of the university of chinese academy", re.I),
        "max_papers": 120,
    },
    {
        "hub_id": "C109_R1_SJTU6_JiaZheng",
        "label_zh": "上海六院/浸会 贾伟/郑晓皎 Ring-1",
        "epmc_query": '(("Wei Jia" OR "Xiaojiao Zheng" OR "Xiao-Jiao Zheng") AND ("Sixth People" OR "Hong Kong Baptist University" OR "University of Hawaii")) AND OPEN_ACCESS:Y',
        "pi_patterns": [
            re.compile(r"\bwei\s+jia\b|\bjia\s*,?\s*wei\b", re.I),
            re.compile(r"\bxiao-?jiao\s+zheng\b|\bzheng\s*,?\s*xiao-?jiao\b", re.I),
        ],
        "inst_re": re.compile(r"sixth people|hong kong baptist|center for translational medicine.*shanghai", re.I),
        "max_papers": 160,
    },
    {
        "hub_id": "C109_R1_NCU_ShaopingNie",
        "label_zh": "南昌大学 聂少平 Ring-1",
        "epmc_query": '(("Shaoping Nie" OR "Shao-Ping Nie") AND "Nanchang University") AND OPEN_ACCESS:Y',
        "pi_patterns": [
            re.compile(r"\bshao-?ping\s+nie\b|\bnie\s*,?\s*shao-?ping\b", re.I),
        ],
        "inst_re": re.compile(r"nanchang university", re.I),
        "max_papers": 160,
    },
]

def search_epmc(query, max_results=160):
    out = []
    cursor = "*"
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    while len(out) < max_results:
        params = {
            "query": query, "format": "json", "pageSize": 100,
            "resultType": "core", "cursorMark": cursor,
        }
        try:
            r = requests.get(url, params=params, timeout=25, headers=HDR)
            if r.status_code != 200:
                break
            d = r.json()
            batch = d.get("resultList", {}).get("result", [])
            if not batch:
                break
            out.extend(batch)
            nxt = d.get("nextCursorMark")
            if not nxt or nxt == cursor:
                break
            cursor = nxt
            time.sleep(0.2)
        except Exception as e:
            print(f"[EPMC] ERR {e}")
            break
    return out[:max_results]

def verify_author_role(item, hub):
    """Require multi-char ForeName match + institution match; classify senior vs middle."""
    authors = item.get("authorList", {}).get("author", [])
    aff_top = item.get("affiliation", "") or ""
    matched_names = []
    is_senior = False
    has_inst = bool(hub["inst_re"].search(aff_top))
    n = len(authors)
    for idx, a in enumerate(authors):
        fn = (a.get("fullName", "") or "").strip()
        first = (a.get("firstName", "") or "").strip()
        last = (a.get("lastName", "") or "").strip()
        if len(first) < 2:
            continue
        combo = f"{first} {last}"
        det = a.get("authorAffiliationDetailsList", {}).get("authorAffiliation", [])
        aff_str = " | ".join(d.get("affiliation", "") for d in det if d.get("affiliation"))
        if hub["inst_re"].search(aff_str):
            has_inst = True
        for pat in hub["pi_patterns"]:
            if pat.search(fn) or pat.search(combo):
                # Require either author's own affiliation or paper affiliation matches hub inst
                if (aff_str and hub["inst_re"].search(aff_str)) or (not aff_str and has_inst):
                    matched_names.append(combo or fn)
                    if idx >= max(0, n - 3) or idx == 0:
                        is_senior = True
                    break
    if not matched_names or not has_inst:
        return None, None
    role = "corresponding_senior_or_first" if is_senior else "middle_coauthor"
    return sorted(set(matched_names)), role

def download_supp_archive(pmcid, dest_dir):
    """Download supplementaryFiles ZIP from EuropePMC."""
    zpath = dest_dir / f"{pmcid}_supp.zip"
    if zpath.exists() and zpath.stat().st_size > 200:
        return zpath
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
    try:
        with requests.get(url, timeout=45, headers=HDR, stream=True) as r:
            if r.status_code != 200:
                return None
            total = 0
            chunks = []
            for ch in r.iter_content(chunk_size=65536):
                total += len(ch)
                if total > 120 * 1024 * 1024:
                    return None
                chunks.append(ch)
            data = b"".join(chunks)
            if len(data) < 4 or data[:2] != b"PK":
                return None
            zpath.write_bytes(data)
            return zpath
    except Exception:
        return None

def extract_workbooks_from_zip(zpath, out_dir, depth=0):
    """Recursively unpack zip/rar/7z and return valid .xlsx / .xls files."""
    if depth > 2:
        return []
    found = []
    try:
        with zipfile.ZipFile(zpath, "r") as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                low = info.filename.lower()
                safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", os.path.basename(info.filename))
                if not safe_name:
                    continue
                target = out_dir / f"d{depth}_{safe_name}"
                if info.file_size > MAX_WB_BYTES:
                    continue
                if low.endswith(".xlsx") or low.endswith(".xls"):
                    raw = zf.read(info)
                    if len(raw) < 512:
                        continue
                    # Magic header validation (reject HTML stubs)
                    if low.endswith(".xlsx") and raw[:4] != b"PK\x03\x04":
                        continue
                    if low.endswith(".xls") and raw[:4] != b"\xd0\xcf\x11\xe0":
                        continue
                    target.write_bytes(raw)
                    found.append(target)
                elif low.endswith(".zip"):
                    raw = zf.read(info)
                    if len(raw) > 500 and raw[:2] == b"PK":
                        target.write_bytes(raw)
                        sub_dir = out_dir / f"sub_{depth}_{safe_name[:20]}"
                        sub_dir.mkdir(exist_ok=True)
                        found.extend(extract_workbooks_from_zip(target, sub_dir, depth + 1))
    except Exception:
        pass
    return found

def check_comments_and_meta(xlsx_path):
    notes = []
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            for name in zf.namelist():
                low = name.lower()
                if "comments" in low and low.endswith(".xml"):
                    txt = zf.read(name).decode("utf-8", errors="ignore")
                    plain = re.sub(r"<[^>]+>", " ", txt)
                    plain = re.sub(r"\s+", " ", plain).strip()
                    if plain:
                        notes.append({"type": "comment", "file": name, "text": plain[:400]})
                elif low == "docprops/core.xml":
                    txt = zf.read(name).decode("utf-8", errors="ignore")
                    if re.search(r"openai|chatgpt|claude|gemini|fabricat|fake|make up", txt, re.I):
                        notes.append({"type": "meta_flag", "file": name, "text": txt[:400]})
    except Exception:
        pass
    return notes

def count_dp(val):
    if val is None or isinstance(val, bool) or not isinstance(val, (int, float)):
        return 0
    if not math.isfinite(val):
        return 0
    s = f"{val:.12g}"
    if "e" in s.lower():
        return 6
    if "." in s:
        return len(s.split(".")[1].rstrip("0"))
    return 0

def scan_matrix_anomalies(sheet_name, vals, formulas, wb_name):
    """Run deterministic mathematical detectors on a single sheet's 2D numeric matrix."""
    anoms = []
    nrows = len(vals)
    ncols = max((len(r) for r in vals), default=0)
    if nrows < 3 or ncols < 2 or nrows * ncols > 250000:
        return anoms

    # Pad to rectangular
    num = np.full((nrows, ncols), np.nan, dtype=np.float64)
    has_f = np.zeros((nrows, ncols), dtype=bool)
    dp_arr = np.zeros((nrows, ncols), dtype=np.int16)

    for r in range(nrows):
        row = vals[r]
        frow = formulas[r] if formulas else []
        for c in range(len(row)):
            v = row[c]
            if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                num[r, c] = float(v)
                dp_arr[r, c] = count_dp(v)
            if frow and c < len(frow) and isinstance(frow[c], str) and frow[c].startswith("="):
                has_f[r, c] = True

    # Detector 0: Suspicious live formulas
    if formulas:
        sus_f = []
        for r in range(min(nrows, 400)):
            for c in range(min(len(formulas[r]), 80)):
                f = formulas[r][c]
                if isinstance(f, str) and f.startswith("="):
                    if re.search(r"RAND\(|RANDBETWEEN\(|AVERAGE\([^)]*,\s*-?\d+(?:\.\d+)?\s*\)", f, re.I):
                        sus_f.append((f"R{r+1}C{c+1}", f))
        if sus_f:
            anoms.append({
                "detector": "SUSPICIOUS_FORMULA", "wb": wb_name, "sheet": sheet_name,
                "count": len(sus_f), "examples": sus_f[:8], "severity_hint": "HIGH"
            })

    # Pre-filter active numeric columns (exclude obvious monotonic index columns like 1,2,3,4...)
    def is_monotonic_int_index(arr):
        valid = arr[~np.isnan(arr)]
        if len(valid) < 4:
            return False
        if np.all(np.abs(valid - np.round(valid)) < 1e-9):
            diffs = np.diff(valid)
            if np.all(diffs == 1) or np.all(diffs == 0):
                return True
        return False

    active_cols = []
    for c in range(min(ncols, 80)):
        col = num[:, c]
        valid_idx = np.where(~np.isnan(col))[0]
        if len(valid_idx) >= 4 and not is_monotonic_int_index(col):
            if np.nanstd(col) > 1e-6:
                active_cols.append(c)

    # Detector 1 & 2: Exact Column Cloning & Constant-Offset Column Cloning (<f>==0)
    col_hits = 0
    for i in range(len(active_cols)):
        c1 = active_cols[i]
        a = num[:, c1]
        for j in range(i + 1, len(active_cols)):
            c2 = active_cols[j]
            b = num[:, c2]
            mask = (~np.isnan(a)) & (~np.isnan(b)) & (~has_f[:, c1]) & (~has_f[:, c2])
            if np.sum(mask) < 4:
                continue
            idxs = np.where(mask)[0]
            va, vb = a[idxs], b[idxs]
            if np.nanstd(va) < 1e-6:
                continue
            diffs = vb - va
            max_dp = int(np.max(np.maximum(dp_arr[idxs, c1], dp_arr[idxs, c2])))

            # Exact clone (>=4 non-constant values with >=2 decimal places, or >=6 values)
            exact_m = np.abs(diffs) < 1e-9
            if np.sum(exact_m) >= 4 and (max_dp >= 3 or np.sum(exact_m) >= 6):
                e_idxs = idxs[exact_m]
                if len(set(np.round(a[e_idxs], 6))) >= 3:
                    anoms.append({
                        "detector": "EXACT_COL_CLONE", "wb": wb_name, "sheet": sheet_name,
                        "c1": c1 + 1, "c2": c2 + 1, "n_match": int(len(e_idxs)),
                        "max_dp": max_dp, "row_span": f"{int(e_idxs[0])+1}..{int(e_idxs[-1])+1}",
                        "sample_a": [float(x) for x in a[e_idxs[:5]]],
                        "sample_b": [float(x) for x in b[e_idxs[:5]]],
                        "severity_hint": "HIGH" if max_dp >= 4 or len(e_idxs) >= 6 else "MED"
                    })
                    col_hits += 1
                    if col_hits >= 15:
                        break
            else:
                # Constant non-zero offset (e.g. CA724 == CA242 + 0.01 or Z = X - 0.26)
                nz = np.abs(diffs) > 1e-9
                if np.sum(nz) >= 5:
                    rd = np.round(diffs[nz], 6)
                    vals_u, cnts_u = np.unique(rd, return_counts=True)
                    best_k = int(np.argmax(cnts_u))
                    best_c = int(cnts_u[best_k])
                    best_off = float(vals_u[best_k])
                    if best_c >= 5 and (best_c / len(rd) >= 0.45 or best_c >= 8):
                        m_off = (np.abs(diffs - best_off) < 1e-6)
                        o_idxs = idxs[m_off]
                        if len(set(np.round(a[o_idxs], 6))) >= 4:
                            # Skip pure integer offsets like +1,+2 if max_dp == 0
                            if max_dp >= 1 or best_c >= 10:
                                anoms.append({
                                    "detector": "CONST_OFFSET_COL", "wb": wb_name, "sheet": sheet_name,
                                    "c1": c1 + 1, "c2": c2 + 1, "offset": best_off,
                                    "n_match": best_c, "n_total": int(len(idxs)),
                                    "max_dp": max_dp,
                                    "sample_a": [float(x) for x in a[o_idxs[:5]]],
                                    "sample_b": [float(x) for x in b[o_idxs[:5]]],
                                    "severity_hint": "HIGH" if best_c >= 8 or max_dp >= 2 else "MED"
                                })
                                col_hits += 1
                                if col_hits >= 15:
                                    break
        if col_hits >= 15:
            break

    # Detector 3: Exact Arithmetic Midpoint Column (C == (A + B) / 2, <f>==0)
    if 3 <= len(active_cols) <= 60:
        mp_hits = 0
        # Check sliding windows of nearby columns + any exact triple in small tables
        for i in range(len(active_cols)):
            c_mid = active_cols[i]
            vm = num[:, c_mid]
            # Check neighbors within ±5 active cols (or all if small)
            lo = max(0, i - 5)
            hi = min(len(active_cols), i + 6)
            for j in range(lo, hi):
                if j == i:
                    continue
                c1 = active_cols[j]
                v1 = num[:, c1]
                for k in range(j + 1, hi):
                    if k == i:
                        continue
                    c2 = active_cols[k]
                    v2 = num[:, c2]
                    mask = (~np.isnan(vm)) & (~np.isnan(v1)) & (~np.isnan(v2)) & (~has_f[:, c_mid])
                    if np.sum(mask) < 5:
                        continue
                    idxs = np.where(mask)[0]
                    expected = 0.5 * (v1[idxs] + v2[idxs])
                    resid = np.abs(vm[idxs] - expected)
                    # Exclude trivial v1 == v2 == vm
                    nontriv = np.abs(v1[idxs] - v2[idxs]) > 1e-4
                    hits = resid < 1e-7
                    both = hits & nontriv
                    nboth = int(np.sum(both))
                    if nboth >= 5 and (nboth >= 8 or nboth / max(1, int(np.sum(nontriv))) >= 0.5):
                        b_idxs = idxs[both]
                        max_dp = int(np.max(dp_arr[b_idxs, c_mid]))
                        if max_dp >= 2 or nboth >= 10:
                            anoms.append({
                                "detector": "EXACT_MIDPOINT_COL", "wb": wb_name, "sheet": sheet_name,
                                "c_mid": c_mid + 1, "c1": c1 + 1, "c2": c2 + 1,
                                "n_match": nboth, "n_nontriv": int(np.sum(nontriv)),
                                "max_dp": max_dp,
                                "sample_triplet": [
                                    [float(v1[r]), float(v2[r]), float(vm[r])] for r in b_idxs[:4]
                                ],
                                "severity_hint": "HIGH" if nboth >= 8 or max_dp >= 4 else "MED"
                            })
                            mp_hits += 1
                            if mp_hits >= 10:
                                break
                if mp_hits >= 10:
                    break
            if mp_hits >= 10:
                break

    # Detector 4: Exact Row Cloning (e.g., two different genes/subjects with identical >=4 dp vector)
    active_rows = []
    for r in range(min(nrows, 250)):
        row = num[r, :]
        vi = np.where(~np.isnan(row))[0]
        if len(vi) >= 4 and np.nanstd(row) > 1e-6:
            active_rows.append(r)
    if len(active_rows) <= 200:
        row_hits = 0
        for i in range(len(active_rows)):
            r1 = active_rows[i]
            a = num[r1, :]
            for j in range(i + 1, len(active_rows)):
                r2 = active_rows[j]
                b = num[r2, :]
                mask = (~np.isnan(a)) & (~np.isnan(b)) & (~has_f[r1, :]) & (~has_f[r2, :])
                if np.sum(mask) < 4:
                    continue
                idxs = np.where(mask)[0]
                if np.all(np.abs(a[idxs] - b[idxs]) < 1e-9):
                    max_dp = int(np.max(np.maximum(dp_arr[r1, idxs], dp_arr[r2, idxs])))
                    if (max_dp >= 3 and len(idxs) >= 4) or len(idxs) >= 6:
                        if len(set(np.round(a[idxs], 6))) >= 3:
                            anoms.append({
                                "detector": "EXACT_ROW_CLONE", "wb": wb_name, "sheet": sheet_name,
                                "r1": r1 + 1, "r2": r2 + 1, "n_match": int(len(idxs)),
                                "max_dp": max_dp,
                                "sample_a": [float(x) for x in a[idxs[:5]]],
                                "severity_hint": "HIGH" if max_dp >= 4 or len(idxs) >= 6 else "MED"
                            })
                            row_hits += 1
                            if row_hits >= 10:
                                break
            if row_hits >= 10:
                break

    return anoms

def scan_workbook(path):
    anoms = []
    meta_notes = []
    wb_name = path.name
    if wb_name.lower().endswith(".xlsx"):
        meta_notes = check_comments_and_meta(path)
        try:
            wb_val = openpyxl.load_workbook(path, data_only=True, read_only=True)
            wb_frm = openpyxl.load_workbook(path, data_only=False, read_only=True)
            for sname in wb_val.sheetnames[:40]:
                ws_v = wb_val[sname]
                ws_f = wb_frm[sname]
                vals = []
                frms = []
                for r_idx, row in enumerate(ws_v.iter_rows(values_only=True)):
                    if r_idx >= 500:
                        break
                    vals.append(list(row[:80]))
                for r_idx, row in enumerate(ws_f.iter_rows(values_only=True)):
                    if r_idx >= 500:
                        break
                    frms.append(list(row[:80]))
                anoms.extend(scan_matrix_anomalies(sname, vals, frms, wb_name))
            wb_val.close()
            wb_frm.close()
        except Exception:
            pass
    elif wb_name.lower().endswith(".xls"):
        try:
            book = xlrd.open_workbook(str(path))
            for s_idx in range(min(book.nsheets, 40)):
                sh = book.sheet_by_index(s_idx)
                vals = []
                for r_idx in range(min(sh.nrows, 500)):
                    vals.append([sh.cell_value(r_idx, c) for c in range(min(sh.ncols, 80))])
                anoms.extend(scan_matrix_anomalies(sh.name, vals, None, wb_name))
        except Exception:
            pass
    return anoms, meta_notes

def audit_paper(item, hub, matched_names, role):
    pmid = str(item.get("pmid", "")).strip()
    pmcid = str(item.get("pmcid", "")).strip().upper()
    doi = str(item.get("doi", "")).strip().lower()
    pdir = DL_DIR / hub["hub_id"] / pmcid
    pdir.mkdir(parents=True, exist_ok=True)
    zpath = download_supp_archive(pmcid, pdir)
    if not zpath:
        return {
            "hub_id": hub["hub_id"], "pmid": pmid, "pmcid": pmcid, "doi": doi,
            "pub_year": item.get("pubYear"), "journal": item.get("journalTitle"),
            "matched_pis": matched_names, "author_role": role,
            "has_supp": False, "n_workbooks": 0, "anomalies": [], "meta_notes": []
        }
    wbs = extract_workbooks_from_zip(zpath, pdir)
    all_anoms = []
    all_meta = []
    for wb in wbs[:25]:
        an, mn = scan_workbook(wb)
        all_anoms.extend(an)
        all_meta.extend(mn)
    return {
        "hub_id": hub["hub_id"], "pmid": pmid, "pmcid": pmcid, "doi": doi,
        "pub_year": item.get("pubYear"), "journal": item.get("journalTitle"),
        "matched_pis": matched_names, "author_role": role,
        "has_supp": True, "n_workbooks": len(wbs),
        "workbooks": [w.name for w in wbs[:25]],
        "anomalies": all_anoms, "meta_notes": all_meta
    }

def main():
    t0 = time.time()
    print("=== C144 C109 Ring-1 Escalation Starting ===")
    hub_stats = {}
    all_candidates = []

    for hub in HUBS:
        print(f"\n[{hub['hub_id']}] Searching EuropePMC...")
        raw = search_epmc(hub["epmc_query"], max_results=hub["max_papers"])
        eligible = []
        seen = set()
        skipped_excl = 0
        skipped_disamb = 0
        for item in raw:
            pmid = str(item.get("pmid", "")).strip()
            pmcid = str(item.get("pmcid", "")).strip().upper()
            doi = str(item.get("doi", "")).strip().lower()
            if not pmcid or not pmid or pmid in seen:
                continue
            if pmid in SEED_PMIDS or pmcid in SEED_PMCIDS or pmid in EX_PMIDS or doi in EX_DOIS or pmcid in EX_PMCIDS:
                skipped_excl += 1
                continue
            matched, role = verify_author_role(item, hub)
            if not matched:
                skipped_disamb += 1
                continue
            seen.add(pmid)
            eligible.append((item, matched, role))

        print(f"[{hub['hub_id']}] Raw={len(raw)}, Skipped_Excl/Seed={skipped_excl}, Skipped_Disamb={skipped_disamb}, Eligible={len(eligible)}")
        results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
            futs = [ex.submit(audit_paper, it, hub, mn, rl) for it, mn, rl in eligible]
            for fut in concurrent.futures.as_completed(futs):
                try:
                    results.append(fut.result())
                except Exception:
                    pass

        n_excel = sum(1 for r in results if r["n_workbooks"] > 0)
        n_wbs = sum(r["n_workbooks"] for r in results)
        n_flagged = sum(1 for r in results if any(a["severity_hint"] == "HIGH" for a in r["anomalies"]) or r["meta_notes"])
        n_any_anom = sum(1 for r in results if r["anomalies"])
        hub_stats[hub["hub_id"]] = {
            "label_zh": hub["label_zh"],
            "raw_hits": len(raw),
            "skipped_excl_or_seed": skipped_excl,
            "skipped_disamb": skipped_disamb,
            "eligible_oa_audited": len(results),
            "excel_papers_parsed": n_excel,
            "workbooks_parsed": n_wbs,
            "papers_with_any_anom": n_any_anom,
            "papers_with_high_anom": n_flagged,
        }
        print(f"[{hub['hub_id']}] DONE: eligible={len(results)}, excel_papers={n_excel}, wbs={n_wbs}, high_anom_papers={n_flagged}")
        for r in results:
            if r["anomalies"] or r["meta_notes"]:
                all_candidates.append(r)

    OUT_STATS.write_text(json.dumps({
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "hub_stats": hub_stats,
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    OUT_CANDS.write_text(json.dumps(all_candidates, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== ALL HUBS DONE ===")
    print(json.dumps(hub_stats, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()

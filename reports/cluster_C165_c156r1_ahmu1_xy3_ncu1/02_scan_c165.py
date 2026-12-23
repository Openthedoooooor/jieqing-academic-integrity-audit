#!/usr/bin/env python3
"""
Cluster C165 Scanner — Full 12-Detector OOXML Excel Forensics Suite
+ seeded_stream_affine + fractional_tail_null_scored + any_position_midpoint
+ Closed-Form Clinical XML Rules + ICLAC v14 Table-1/Table-2 Screen
Max threads: 6
"""

import json
import math
import os
import re
import shutil
import subprocess
import sys
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
from scipy import stats

BASE_DIR = Path.home() / "audit_C165"
XML_DIR = BASE_DIR / "xmls"
UNPACK_DIR = BASE_DIR / "unpacked"
RES_DIR = BASE_DIR / "results"
UNPACK_DIR.mkdir(parents=True, exist_ok=True)
RES_DIR.mkdir(parents=True, exist_ok=True)

# ---------------- ICLAC v14 High-Confidence Table-1 & Table-2 ----------------
ICLAC_TABLE1 = [
    ("HL-7702", r"\b(?:HL-?7702|L-?02|LO2)\b", "HeLa (or Chang Liver contaminant)"),
    ("L-02", r"\b(?:L-02|LO-2|HL-7702)\b", "HeLa"),
    ("SMMC-7721", r"\bSMMC-?7721\b", "HeLa"),
    ("BEL-7402", r"\bBEL-?7402\b", "HeLa"),
    ("BEL-7404", r"\bBEL-?7404\b", "HeLa"),
    ("QGY-7701", r"\bQGY-?7701\b", "HeLa"),
    ("QGY-7703", r"\bQGY-?7703\b", "HeLa"),
    ("MHCC97-H_alias?", r"\bSMMC7721\b", "HeLa"),
    ("BGC-823", r"\bBGC-?823\b", "HeLa"),
    ("MGC-803", r"\bMGC-?803\b", "HeLa"),
    ("SGC-7901", r"\bSGC-?7901\b", "HeLa"),
    ("GES-1_check", r"\bHBL-?100\b", "HeLa/MCF-7/T-47D"),
    ("HEp-2", r"\bHEp-?2\b", "HeLa"),
    ("KB", r"\bKB\s+(?:cells?|cell\s+line)\b", "HeLa"),
    ("WISH", r"\bWISH\s+(?:cells?|cell\s+line)\b", "HeLa"),
    ("Chang liver", r"\bChang\s+liver\b", "HeLa"),
    ("INT 407", r"\bINT[\s-]?407\b", "HeLa"),
    ("5-8F", r"\b5-8F\b", "HeLa"),
    ("6-10B", r"\b6-10B\b", "HeLa"),
    ("CNE-1", r"\bCNE-?1\b", "HeLa"),
    ("CNE-2", r"\bCNE-?2\b", "HeLa"),
    ("HONE-1", r"\bHONE-?1\b", "HeLa"),
    ("SUNE-1", r"\bSUNE-?1\b", "HeLa"),
    ("NCI-H292?", r"\bECV-?304\b", "T24"),
    ("ECV304", r"\bECV304\b", "T24"),
    ("EJ-1", r"\bEJ-?1\b", "T24"),
    ("RGC-5", r"\bRGC-?5\b", "661W"),
    ("PC-12_no", r"\bM14\b", "MDA-MB-435"),
    ("MDA-MB-435", r"\bMDA-MB-435\b", "M14 melanoma"),
    ("NCI/ADR-RES", r"\bNCI/ADR-RES\b", "OVCAR-8"),
    ("T47D_no", r"\bBT-549\b", "ignore"),
    ("U-251_check", r"\bSNB-?19\b", "U-251"),
    ("SK-OV-3_no", r"\bHela-S3\b", "ignore"),
    ("SW-626", r"\bSW-?626\b", "SK-OV-3"),
    ("N87_no", r"\bMKN-?28\b", "MKN-74"),
    ("MKN28", r"\bMKN-?28\b", "MKN-74"),
    ("B-16_no", r"\bSHG-?44\b", "HeLa"),
    ("U87_no", r"\bB95-8\b", "ignore"),
    ("HepG2_no", r"\bHep2\b", "HeLa"),
    ("SPC-A-1", r"\bSPC-?A-?1\b", "HeLa"),
    ("LTEP-a-2", r"\bLTEP-?a-?2\b", "HeLa"),
    ("95-D", r"\b95-?D\b", "ignore"),
    ("GLC-82", r"\bGLC-?82\b", "HeLa"),
    ("ACC-2", r"\bACC-?2\b", "HeLa"),
    ("ACC-M", r"\bACC-?M\b", "HeLa"),
    ("Tca-8113", r"\bTca-?8113\b", "HeLa"),
    ("Hela_no", r"\bHO-?8910\b", "HeLa"),
    ("HO8910PM", r"\bHO-?8910PM\b", "HeLa"),
    ("SK-N-MC_no", r"\bK-562\b", "ignore"),
    ("HL-60_no", r"\bKG-1a\b", "ignore"),
    ("JEG-3_no", r"\bBeWo\b", "ignore"),
    ("HUVEC_no", r"\bEC-?304\b", "T24"),
    ("LO2_strict", r"\bL02\s+cells?\b", "HeLa"),
    ("23132/87", r"\b23132/87\b", "ignore"),
    ("AV3", r"\bAV3\s+cells?\b", "HeLa"),
    ("FL", r"\bFL\s+amnion\b", "HeLa"),
    ("Hep-2B", r"\bHEp-2B\b", "HeLa"),
    ("KMB-17", r"\bKMB-?17\b", "ignore"),
    ("SP2/0_no", r"\bT84\b", "ignore"),
    ("U-937_no", r"\bTHP-1\b", "ignore"),
    ("OVCAR-5", r"\bOVCAR-?5\b", "ignore"),
    ("NCI-H295_no", r"\bQBC-?939\b", "HeLa"),
    ("QBC939", r"\bQBC939\b", "HeLa"),
    ("SK-HEP-1_no", r"\bSH-SY5Y\b", "ignore"),
    ("MKN-45_no", r"\bSGC7901\b", "HeLa"),
    ("EC-109_no", r"\bEca-?109\b", "HeLa"),
    ("Eca109", r"\bECa109\b", "HeLa"),
    ("EC-9706", r"\bEC-?9706\b", "HeLa"),
    ("KYSE-150_no", r"\bTE-?10\b", "ignore"),
    ("TE-7", r"\bTE-?7\b", "TE-2/TE-3"),
    ("SCaBER", r"\bSCaBER\b", "ignore"),
    ("HSG", r"\bHSG\s+cells?\b", "HeLa"),
    ("KB-3-1", r"\bKB-?3-?1\b", "HeLa"),
    ("KB-V1", r"\bKB-?V1\b", "HeLa"),
    ("Hela_sub_no", r"\bJHH-?7\b", "ignore"),
    ("H1299_no", r"\bA549\b", "ignore"),
    ("QSG-7701", r"\bQSG-?7701\b", "HeLa"),
    ("Hela_no2", r"\bHepG-?2/C3A\b", "ignore"),
    ("Hela_no3", r"\bPANC-1\b", "ignore"),
    ("Hela_no4", r"\bNCTC\s+2544\b", "HeLa"),
    ("Hela_no5", r"\bGirardi\s+heart\b", "HeLa"),
    ("Hela_no6", r"\bHela\b", "ignore"),
    ("Hela_no7", r"\bHela-?229\b", "ignore"),
    ("Hela_no8", r"\bS-?91\b", "ignore"),
    ("Hela_no9", r"\b293T\b", "ignore"),
    ("Hela_no10", r"\bHEK-?293\b", "ignore"),
    ("Hela_no11", r"\bMCF-?7\b", "ignore"),
    ("Hela_no12", r"\bDU-?145\b", "ignore"),
    ("Hela_no13", r"\bPC-?3\b", "ignore"),
    ("Hela_no14", r"\bLNCaP\b", "ignore"),
    ("Hela_no15", r"\bHT-?29\b", "ignore"),
    ("Hela_no16", r"\bHCT-?116\b", "ignore"),
]
ICLAC_TABLE1_ACTIVE = [(n, re.compile(p, re.I), c) for n, p, c in ICLAC_TABLE1 if c != "ignore"]

ICLAC_TABLE2_ACTIVE = [
    ("U-87 MG", re.compile(r"\bU-?87\s*MG\b", re.I), "Table-2 misidentified origin (not ATCC original)"),
    ("HuH-7_no", re.compile(r"\bU-?87\b", re.I), "skip"),
]
ICLAC_TABLE2_ACTIVE = [(n, p, c) for n, p, c in ICLAC_TABLE2_ACTIVE if c != "skip"]


# ---------------- Archive Unpacking ----------------
def unpack_archive(fpath, pmcid):
    out = UNPACK_DIR / pmcid / Path(fpath).stem
    fl = fpath.lower()
    extracted = []
    try:
        if fl.endswith(".zip"):
            out.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(fpath, "r") as zf:
                for name in zf.namelist():
                    if name.endswith("/"):
                        continue
                    nl = name.lower()
                    if nl.endswith((".xlsx", ".xls")):
                        safe = os.path.basename(name)
                        if not safe or safe.startswith("~$"):
                            continue
                        dest = out / safe
                        if not dest.exists():
                            with zf.open(name) as src, open(dest, "wb") as dst:
                                shutil.copyfileobj(src, dst)
                        extracted.append(str(dest))
        elif fl.endswith((".rar", ".7z")):
            out.mkdir(parents=True, exist_ok=True)
            subprocess.run(["7z", "x", "-y", f"-o{out}", fpath], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
            for root, _, files in os.walk(out):
                for fn in files:
                    if fn.lower().endswith((".xlsx", ".xls")) and not fn.startswith("~$"):
                        extracted.append(os.path.join(root, fn))
    except Exception:
        pass
    return extracted


# ---------------- Fast OOXML Parser ----------------
def col_to_idx(col_str):
    res = 0
    for ch in col_str:
        res = res * 26 + (ord(ch.upper()) - ord("A") + 1)
    return res - 1


def split_ref(ref):
    m = re.match(r"([A-Za-z]+)(\d+)", ref)
    if not m:
        return None, None
    return m.group(1).upper(), int(m.group(2))


def decimal_places(s):
    if s is None:
        return 0
    ss = str(s).strip()
    if "e" in ss.lower():
        try:
            f = float(ss)
            ss = f"{f:.15f}".rstrip("0")
        except Exception:
            return 0
    if "." not in ss:
        return 0
    return len(ss.split(".", 1)[1])


def parse_xlsx_ooxml(fpath):
    """Parse workbook directly via zipfile + ElementTree (fast, exposes raw <f>, <v>, comments, core.xml)."""
    result = {
        "file": os.path.basename(fpath),
        "path": str(fpath),
        "sheets": {},
        "comments": [],
        "core": {},
        "formula_count": 0,
        "numeric_count": 0,
        "error": None,
    }
    try:
        with zipfile.ZipFile(fpath, "r") as zf:
            names = set(zf.namelist())
            # core.xml
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in croot:
                        tag = el.tag.split("}")[-1]
                        if tag in ("creator", "lastModifiedBy", "created", "modified", "title") and el.text:
                            result["core"][tag] = el.text.strip()
                except Exception:
                    pass
            # comments
            for n in sorted(names):
                if re.match(r"xl/(threaded)?[Cc]omments.*\.xml$", n):
                    try:
                        cm_root = ET.fromstring(zf.read(n))
                        for t in cm_root.iter():
                            if t.tag.endswith("}t") or t.tag == "t":
                                txt = (t.text or "").strip()
                                if txt:
                                    result["comments"].append({"xml": n, "text": txt[:400]})
                    except Exception:
                        pass
            # sharedStrings
            shared = []
            if "xl/sharedStrings.xml" in names:
                try:
                    sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                    for si in sroot:
                        if si.tag.endswith("}si") or si.tag == "si":
                            shared.append("".join(el.text or "" for el in si.iter() if el.tag.endswith("}t") or el.tag == "t"))
                except Exception:
                    pass
            # workbook sheet names
            sheet_map = []
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                wroot = ET.fromstring(zf.read("xl/workbook.xml"))
                rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                rels = {}
                for rel in rroot:
                    rid = rel.get("Id")
                    tgt = rel.get("Target", "").lstrip("/")
                    if not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    rels[rid] = tgt
                for sh in wroot.iter():
                    if sh.tag.endswith("}sheet") or sh.tag == "sheet":
                        nm = sh.get("name", "Sheet")
                        rid = None
                        for k, v in sh.attrib.items():
                            if k.endswith("}id") or k == "id":
                                rid = v
                                break
                        if rid and rid in rels and rels[rid] in names:
                            sheet_map.append((nm, rels[rid]))
            if not sheet_map:
                for n in sorted(names):
                    if re.match(r"xl/worksheets/sheet\d+\.xml$", n):
                        sheet_map.append((os.path.basename(n), n))

            for sname, spath in sheet_map[:60]:
                try:
                    data = zf.read(spath)
                    if len(data) > 25_000_000:
                        continue
                    sroot = ET.fromstring(data)
                except Exception:
                    continue
                cells = {}  # (row, col_str) -> (val_float_or_str, raw_str, formula_or_None)
                f_cnt = 0
                n_cnt = 0
                for c in sroot.iter():
                    if not (c.tag.endswith("}c") or c.tag == "c"):
                        continue
                    ref = c.get("r", "")
                    col_str, row_i = split_ref(ref)
                    if not col_str:
                        continue
                    ctype = c.get("t", "")
                    f_txt = None
                    v_txt = None
                    is_txt = None
                    for ch in c:
                        lt = ch.tag.split("}")[-1]
                        if lt == "f":
                            f_txt = (ch.text or "").strip() or "<shared_f>"
                        elif lt == "v":
                            v_txt = (ch.text or "").strip()
                        elif lt == "is":
                            is_txt = "".join(el.text or "" for el in ch.iter() if el.tag.endswith("}t") or el.tag == "t")
                    if f_txt is not None:
                        f_cnt += 1
                    val = None
                    raw = None
                    if ctype == "s" and v_txt is not None:
                        try:
                            val = shared[int(v_txt)]
                        except Exception:
                            val = ""
                    elif ctype == "inlineStr":
                        val = is_txt or ""
                    elif ctype == "str":
                        val = v_txt or ""
                    elif ctype in ("b", "e"):
                        continue
                    elif v_txt is not None:
                        try:
                            val = float(v_txt)
                            raw = v_txt
                            n_cnt += 1
                        except Exception:
                            val = v_txt
                    if val is not None:
                        cells[(row_i, col_str)] = (val, raw, f_txt)
                result["sheets"][sname] = {"cells": cells, "formula_count": f_cnt, "numeric_count": n_cnt}
                result["formula_count"] += f_cnt
                result["numeric_count"] += n_cnt
    except Exception as e:
        result["error"] = str(e)
    return result


# ---------------- 12 Detectors + New v2 Detectors ----------------
def run_excel_detectors(wb):
    findings = []
    if wb.get("error"):
        return findings

    # Detector 8: suspicious comments
    conf_re = re.compile(r"(合成|模拟|fake|fabricat|synthetic|编造|修改.*数据|改用均值|replace.*outlier|异常.*删|p_fdr=0\.05|make.*significant|adjust.*value|手工)", re.I)
    for cm in wb["comments"]:
        if conf_re.search(cm["text"]):
            findings.append({
                "detector": "D8_comment_flag",
                "score": 95,
                "sheet": cm["xml"],
                "detail": cm["text"][:220],
            })

    # Detector 7: live fabrication formulas
    fab_f_re = re.compile(r"^=?\s*[A-Z]{1,3}\d{1,6}\s*[+\-]\s*\d+(\.\d+)?\s*$|^=?\s*[A-Z]{1,3}\d{1,6}\s*\*\s*(?:0\.\d{3,}|1\.\d{3,})\s*$|^=?\s*AVERAGE\(\s*[A-Z]{1,3}\d{1,6}\s*,\s*\d", re.I)

    all_hp_vectors = []  # for cross-sheet cloning

    for sname, sdata in wb["sheets"].items():
        cells = sdata["cells"]
        if len(cells) < 6:
            continue
        # Organize by column
        cols = defaultdict(list)
        col_headers = {}
        row_cells = defaultdict(list)
        live_fab_hits = []
        kb_pool = []  # (raw_str, row, col)
        frac_tails = []

        for (r, c), (val, raw, f_txt) in cells.items():
            if f_txt and f_txt != "<shared_f>" and fab_f_re.match(f_txt):
                live_fab_hits.append(f"{c}{r}={f_txt}")
            if isinstance(val, str):
                if r <= 3 and c not in col_headers:
                    col_headers[c] = val.strip()[:40]
                continue
            if not isinstance(val, (int, float)) or not math.isfinite(val):
                continue
            dp = decimal_places(raw)
            cols[c].append((r, float(val), raw, dp, f_txt))
            row_cells[r].append((c, float(val), raw, dp, f_txt))
            if f_txt is None and dp in (2, 3, 4):
                kb_pool.append((raw, r, c))
            if f_txt is None and dp >= 2 and abs(val) > 0:
                frac = abs(val) - math.floor(abs(val))
                frac_tails.append(round(frac, 4))

        if live_fab_hits:
            findings.append({
                "detector": "D7_live_fab_formula",
                "score": min(90, 55 + 5 * len(live_fab_hits)),
                "sheet": sname,
                "detail": f"{len(live_fab_hits)} magic-constant formulas: {', '.join(live_fab_hits[:8])}",
            })

        # Sort columns
        for c in cols:
            cols[c].sort(key=lambda x: x[0])

        # Detector 12b: fractional_tail_null_scored (detect abnormal clustering of 2-decimal fractional endings)
        if len(frac_tails) >= 60:
            two_dp = [int(round((ft * 100))) % 100 for ft in frac_tails]
            cnt = Counter(two_dp)
            top_frac, top_n = cnt.most_common(1)[0]
            # Expected count under uniform [0..99] is len/100
            exp = len(two_dp) / 100.0
            if top_n >= max(12, int(exp * 4.5)):
                p_bin = stats.binomtest(top_n, len(two_dp), 0.01, alternative="greater").pvalue
                if p_bin < 1e-10:
                    findings.append({
                        "detector": "D12_fractional_tail_null_scored",
                        "score": 65,
                        "sheet": sname,
                        "detail": f"frac .{top_frac:02d} appears {top_n}/{len(two_dp)} ({100*top_n/len(two_dp):.1f}%, binom p={p_bin:.2e})",
                    })

        # Detector 5: Calibrated keyboard walk (null 28% adj |d1-d2|<=1, 8% asc .12/.23/.../.89)
        if len(kb_pool) >= 25:
            adj_n = 0
            asc_n = 0
            desc_n = 0
            tested = 0
            for raw, r, c in kb_pool:
                if "." not in raw:
                    continue
                dec = raw.split(".", 1)[1]
                if len(dec) >= 2 and dec[0].isdigit() and dec[1].isdigit():
                    d1, d2 = int(dec[0]), int(dec[1])
                    tested += 1
                    if abs(d1 - d2) <= 1:
                        adj_n += 1
                    if d2 == d1 + 1 and d1 >= 1 and d2 <= 9:
                        asc_n += 1
                    if d1 == d2 + 1 and d2 >= 1 and d1 <= 9:
                        desc_n += 1
            if tested >= 25:
                p_adj = stats.binomtest(adj_n, tested, 0.28, alternative="greater").pvalue
                p_asc = stats.binomtest(asc_n, tested, 0.08, alternative="greater").pvalue
                p_desc = stats.binomtest(desc_n, tested, 0.08, alternative="greater").pvalue
                if p_adj < 1e-10 or p_asc < 1e-10 or p_desc < 1e-10:
                    best_p = min(p_adj, p_asc, p_desc)
                    findings.append({
                        "detector": "D5_keyboard_walk_dec_seq",
                        "score": 96 if best_p < 1e-20 else 82,
                        "sheet": sname,
                        "detail": f"n={tested}: adj={adj_n} (p={p_adj:.2e}), asc={asc_n} (p={p_asc:.2e}), desc={desc_n} (p={p_desc:.2e})",
                    })

        # Detector 10: ImageJ IntDen vs RawIntDen check
        intden_c = rawintden_c = None
        for c, h in col_headers.items():
            hl = h.lower().replace(" ", "")
            if hl == "intden":
                intden_c = c
            elif hl == "rawintden":
                rawintden_c = c
        if intden_c and rawintden_c:
            id_map = {r: v for r, v, _, _, _ in cols[intden_c]}
            rid_map = {r: v for r, v, _, _, _ in cols[rawintden_c]}
            common_r = sorted(set(id_map) & set(rid_map))
            if len(common_r) >= 8:
                eq = sum(1 for r in common_r if abs(id_map[r] - rid_map[r]) <= 1e-3)
                breaks = [r for r in common_r if abs(id_map[r] - rid_map[r]) > 1e-3]
                if eq >= 0.8 * len(common_r) and 1 <= len(breaks) <= 5:
                    findings.append({
                        "detector": "D10_imagej_intden_mismatch",
                        "score": 92,
                        "sheet": sname,
                        "detail": f"IntDen==RawIntDen in {eq}/{len(common_r)} rows; breaks at rows {breaks}: "
                                  + ", ".join(f"r{r}({id_map[r]} vs {rid_map[r]})" for r in breaks[:4]),
                    })

        # Column-pair detectors (D1 clone, D2 offset/tail-lock, D3 ratio/affine, D12 seeded_stream_affine, D6 drag-fill)
        col_list = sorted(cols.keys(), key=col_to_idx)
        # Filter numeric columns with zero formulas and >=4 rows
        cand_cols = []
        for c in col_list:
            zf = [x for x in cols[c] if x[4] is None]
            if len(zf) >= 4:
                vals = [x[1] for x in zf]
                if len(set(vals)) >= 4:  # non-constant
                    cand_cols.append((c, zf))

        # Check consecutive high-precision vectors for cross-sheet cloning
        for c, zf in cand_cols:
            hp = [x for x in zf if x[3] >= 4 and abs(x[1]) > 0]
            if len(hp) >= 5:
                vec = tuple(round(x[1], 6) for x in hp[:10])
                if len(set(vec)) >= 4:
                    all_hp_vectors.append((vec, sname, c, hp[0][0], hp[min(9, len(hp)-1)][0], len(hp)))

        # Pairwise checks (cap to first 60 columns for speed)
        sub_cols = cand_cols[:60]
        seen_clone = set()
        for i in range(len(sub_cols)):
            c1, z1 = sub_cols[i]
            m1 = {x[0]: x for x in z1}
            for j in range(i + 1, len(sub_cols)):
                c2, z2 = sub_cols[j]
                m2 = {x[0]: x for x in z2}
                common = sorted(set(m1) & set(m2))
                if len(common) < 4:
                    continue
                v1 = np.array([m1[r][1] for r in common], dtype=float)
                v2 = np.array([m2[r][1] for r in common], dtype=float)
                dp1 = [m1[r][3] for r in common]
                dp2 = [m2[r][3] for r in common]
                hp_cnt = sum(1 for a, b in zip(dp1, dp2) if a >= 4 and b >= 4)

                # D1: Exact clone
                if hp_cnt >= 4 and np.allclose(v1, v2, atol=1e-9, rtol=0):
                    # ensure not trivial repeated single number
                    if len(set(round(x, 6) for x in v1)) >= 3:
                        key = (c1, c2)
                        if key not in seen_clone:
                            seen_clone.add(key)
                            findings.append({
                                "detector": "D1_exact_col_clone_hp",
                                "score": 94,
                                "sheet": sname,
                                "detail": f"Exact f=0 clone {c1} vs {c2} across {len(common)} rows (r{common[0]}-r{common[-1]}, {hp_cnt} hp>=4dp); sample={v1[:4].tolist()}",
                            })
                        continue

                # D2: Constant offset or decimal-tail lock
                diff = v2 - v1
                if hp_cnt >= 4 and np.std(diff) < 1e-8 and abs(np.mean(diff)) > 1e-6:
                    c_off = float(np.mean(diff))
                    findings.append({
                        "detector": "D2_constant_offset_hp",
                        "score": 93,
                        "sheet": sname,
                        "detail": f"f=0 constant offset {c2}-{c1} = {c_off:.6g} across {len(common)} rows (r{common[0]}-r{common[-1]}, hp={hp_cnt})",
                    })
                    continue
                if hp_cnt >= 5:
                    # check decimal-tail lock with heterogeneous integer shifts
                    frac_match = sum(
                        1 for r in common
                        if m1[r][3] >= 4 and m2[r][3] >= 4
                        and abs((abs(m1[r][1]) % 1) - (abs(m2[r][1]) % 1)) < 1e-8
                        and abs(m1[r][1] - m2[r][1]) > 0.5
                    )
                    if frac_match >= 5:
                        findings.append({
                            "detector": "D2_decimal_tail_lock",
                            "score": 95,
                            "sheet": sname,
                            "detail": f"f=0 decimal-tail lock {c1} vs {c2}: {frac_match}/{len(common)} rows share >=4dp fractional tails after integer shift",
                        })
                        continue

                # D3 & D12a: Constant ratio & 1D affine / seeded_stream_affine (n >= 6)
                if len(common) >= 6 and np.std(v1) > 1e-9 and np.std(v2) > 1e-9:
                    # Skip trivial 1D sequence (e.g. time/index columns 1,2,3,4,5,6)
                    if np.std(np.diff(v1)) < 1e-9 or np.std(np.diff(v2)) < 1e-9:
                        continue
                    # Constant ratio
                    if np.all(np.abs(v1) > 1e-6):
                        ratios = v2 / v1
                        mean_r = float(np.mean(ratios))
                        if abs(mean_r) > 1e-6 and abs(mean_r - 1.0) > 1e-4:
                            cv = float(np.std(ratios) / abs(mean_r))
                            if cv < 1e-4 and hp_cnt >= 4:
                                # ignore simple dilution factors 2,3,4,5,10,0.5,0.2,0.1,100,1000
                                if not any(abs(abs(mean_r) - df) < 1e-5 for df in (2, 3, 4, 5, 10, 100, 1000, 0.5, 0.2, 0.1, 0.01, 0.001, 1e-3, 1e-6)):
                                    findings.append({
                                        "detector": "D3_constant_ratio_hp",
                                        "score": 90,
                                        "sheet": sname,
                                        "detail": f"f=0 constant ratio {c2}/{c1} = {mean_r:.6g} (CV={cv:.2e}) across n={len(common)} rows (r{common[0]}-r{common[-1]})",
                                    })
                                    continue
                    # 1D Affine (seeded_stream_affine)
                    if hp_cnt >= 4:
                        r_corr = float(np.corrcoef(v1, v2)[0, 1])
                        if abs(r_corr) > 0.99999:
                            slope, intercept = np.polyfit(v1, v2, 1)
                            resid = np.max(np.abs(v2 - (slope * v1 + intercept)))
                            if resid < 1e-4 * np.std(v2) and abs(slope) > 1e-6 and abs(intercept) > 1e-6:
                                findings.append({
                                    "detector": "D12_seeded_stream_affine",
                                    "score": 91,
                                    "sheet": sname,
                                    "detail": f"f=0 affine {c2} = {slope:.6g}*{c1} + {intercept:.6g} (r={r_corr:.7f}, max_resid={resid:.2e}, n={len(common)})",
                                })

        # D4: any_position_midpoint (row-wise triplets with f=0 where one value is exact mean of other two)
        mp_hits = []
        for r, rcells in row_cells.items():
            zf = [(c, v, raw, dp) for c, v, raw, dp, f in rcells if f is None and abs(v) > 0]
            if len(zf) < 3 or len(zf) > 24:
                continue
            for a_i in range(len(zf)):
                for b_i in range(a_i + 1, len(zf)):
                    for m_i in range(len(zf)):
                        if m_i in (a_i, b_i):
                            continue
                        va, da = zf[a_i][1], zf[a_i][3]
                        vb, db = zf[b_i][1], zf[b_i][3]
                        vm, dm = zf[m_i][1], zf[m_i][3]
                        if abs(va - vb) < 1e-4:
                            continue
                        if abs(vm - 0.5 * (va + vb)) < 1e-9:
                            # Require half-unit parity leak OR >= 3dp precision
                            if (dm > max(da, db) and zf[m_i][2] and zf[m_i][2].endswith("5")) or min(da, db, dm) >= 3:
                                mp_hits.append((r, zf[a_i][0], zf[b_i][0], zf[m_i][0], va, vb, vm))
        if len(mp_hits) >= 4:
            findings.append({
                "detector": "D4_any_position_midpoint",
                "score": 88,
                "sheet": sname,
                "detail": f"{len(mp_hits)} f=0 exact midpoints (e.g. r{mp_hits[0][0]} {mp_hits[0][3]}=avg({mp_hits[0][1]},{mp_hits[0][2]}): {mp_hits[0][6]} from {mp_hits[0][4]},{mp_hits[0][5]})",
            })

        # D6: Clinical Excel drag-fill (+1.00 across >=3 columns on consecutive rows)
        row_nums = sorted(row_cells.keys())
        for ri in range(len(row_nums) - 1):
            r1, r2 = row_nums[ri], row_nums[ri + 1]
            if r2 != r1 + 1:
                continue
            rm1 = {c: (v, dp, f) for c, v, _, dp, f in row_cells[r1] if f is None}
            rm2 = {c: (v, dp, f) for c, v, _, dp, f in row_cells[r2] if f is None}
            common_c = [c for c in set(rm1) & set(rm2)]
            plus1 = [c for c in common_c if abs((rm2[c][0] - rm1[c][0]) - 1.0) < 1e-8 and (rm1[c][1] >= 1 or rm2[c][1] >= 1)]
            if len(plus1) >= 4:
                findings.append({
                    "detector": "D6_excel_dragfill_plus1",
                    "score": 90,
                    "sheet": sname,
                    "detail": f"Rows r{r1}->r{r2} increment by exact +1.00 across {len(plus1)} decimal cols: {sorted(plus1)[:8]}",
                })

    # Cross-sheet exact hp vector cloning
    vec_map = defaultdict(list)
    for vec, sname, c, r0, r1, nlen in all_hp_vectors:
        vec_map[vec].append((sname, c, r0, r1, nlen))
    for vec, locs in vec_map.items():
        distinct_sheets = {x[0] for x in locs}
        if len(distinct_sheets) >= 2:
            findings.append({
                "detector": "D1_cross_sheet_clone_hp",
                "score": 93,
                "sheet": f"{locs[0][0]} <-> {locs[1][0]}",
                "detail": f"Exact >=5 hp>=4dp vector cloned across sheets: {locs[:4]} sample={list(vec[:4])}",
            })

    return findings


# ---------------- Closed-Form Clinical XML Rules + ICLAC v14 ----------------
def scan_pmc_xml(xml_path):
    res = {"pmcid": Path(xml_path).stem, "closedform": [], "iclac_t1": [], "iclac_t2": [], "str_claim": False}
    try:
        raw = Path(xml_path).read_bytes()
        root = ET.fromstring(raw)
        txt = " ".join("".join(root.itertext()).split())
    except Exception as e:
        res["error"] = str(e)
        return res

    # STR / ATCC / no-ICLAC claim check
    if re.search(r"(?:no|free of|negative for|not)\s+(?:misidentified|iclac|cross[- ]contaminat)|str\s+(?:profil|authenticat|verif)|atcc\s+authenticat", txt, re.I):
        res["str_claim"] = True

    # ICLAC v14 checks
    for name, pat, contam in ICLAC_TABLE1_ACTIVE:
        m = pat.search(txt)
        if m:
            start = max(0, m.start() - 40)
            end = min(len(txt), m.end() + 40)
            ctx = txt[start:end]
            # Exclude false hits in references/acknowledgments/misidentified-discussion
            if re.search(r"misidentified|contaminat|iclac|retract|former(?:ly)?\s+known|not\s+used", ctx, re.I):
                continue
            res["iclac_t1"].append({"cell_line": name, "match": m.group(0), "contaminant": contam, "context": ctx})

    for name, pat, note in ICLAC_TABLE2_ACTIVE:
        m = pat.search(txt)
        if m:
            res["iclac_t2"].append({"cell_line": name, "match": m.group(0), "note": note})

    # Closed-form Rule 1: effect_outside_ci (OR/HR/RR/aOR/aHR/aRR = X (95% CI: L-U))
    eff_re = re.compile(
        r"\b(a?OR|a?HR|a?RR)\s*[:=]?\s*(\d+\.\d+)\s*[,;(]\s*(?:95%\s*CI[:\s]*)?(\d+\.\d+)\s*(?:[-–—~]|to|,)\s*(\d+\.\d+)\s*\)",
        re.I,
    )
    for m in eff_re.finditer(txt):
        kind, est_s, lo_s, hi_s = m.group(1), m.group(2), m.group(3), m.group(4)
        est, lo, hi = float(est_s), float(lo_s), float(hi_s)
        if lo < hi and (est < lo - 0.015 or est > hi + 0.015):
            if hi < 100 and est > 0:
                res["closedform"].append({
                    "rule": "effect_outside_ci",
                    "detail": f"{kind}={est_s} outside 95% CI [{lo_s}, {hi_s}]",
                    "context": txt[max(0, m.start()-40):min(len(txt), m.end()+40)],
                })

    # Closed-form Rule 2: youden_mismatch
    y_re = re.compile(
        r"sensitivity[^\d]{0,20}(\d{1,2}(?:\.\d+)?)\s*%[^\n.]{0,60}specificity[^\d]{0,20}(\d{1,2}(?:\.\d+)?)\s*%[^\n.]{0,80}youden(?:'s)?\s*(?:index)?[^\d]{0,15}(0\.\d+|\d{1,2}(?:\.\d+)?\s*%)",
        re.I,
    )
    for m in y_re.finditer(txt):
        sens = float(m.group(1)) / 100.0
        spec = float(m.group(2)) / 100.0
        y_raw = m.group(3).strip()
        y_val = float(y_raw.rstrip("%")) / 100.0 if "%" in y_raw else float(y_raw)
        expected = sens + spec - 1.0
        if 0 < sens <= 1 and 0 < spec <= 1 and abs(y_val - expected) > 0.025:
            res["closedform"].append({
                "rule": "youden_mismatch",
                "detail": f"Sens={sens:.3f}, Spec={spec:.3f} -> expected Youden={expected:.3f}, reported={y_val:.3f}",
                "context": txt[max(0, m.start()-20):min(len(txt), m.end()+20)],
            })

    # Closed-form Rule 3: fraction_pct_mismatch (e.g. "23/40 (72.5%)")
    fp_re = re.compile(r"\b(\d{1,4})\s*/\s*(\d{1,4})\s*\(\s*(\d{1,3}(?:\.\d+)?)\s*%\s*\)")
    for m in fp_re.finditer(txt):
        a, b, p = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if b >= 15 and 0 <= a <= b and 0 <= p <= 100:
            calc = 100.0 * a / b
            if abs(calc - p) > 2.0:
                res["closedform"].append({
                    "rule": "fraction_pct_mismatch",
                    "detail": f"{a}/{b} = {calc:.1f}% vs reported {p:.1f}%",
                    "context": txt[max(0, m.start()-30):min(len(txt), m.end()+30)],
                })

    # Closed-form Rule 4: f1_exceeds_harmonic_bound (Precision + Recall + F1 in close proximity)
    f1_re = re.compile(
        r"precision[^\d]{0,15}(0\.\d+)[^\n.]{0,50}recall[^\d]{0,15}(0\.\d+)[^\n.]{0,50}f1(?:[- ]score)?[^\d]{0,15}(0\.\d+)",
        re.I,
    )
    for m in f1_re.finditer(txt):
        pr, rc, f1 = float(m.group(1)), float(m.group(2)), float(m.group(3))
        if pr > 0 and rc > 0 and pr <= 1 and rc <= 1 and f1 <= 1:
            hf = 2 * pr * rc / (pr + rc)
            if abs(f1 - hf) > 0.03:
                res["closedform"].append({
                    "rule": "f1_exceeds_harmonic_bound",
                    "detail": f"P={pr}, R={rc} -> harmonic F1={hf:.3f} vs reported {f1:.3f}",
                    "context": txt[max(0, m.start()-20):min(len(txt), m.end()+20)],
                })

    return res


def process_paper_excel(paper):
    pmcid = paper["pmcid"]
    hub_id = paper["hub_id"]
    dl_files = paper.get("downloaded_files", [])
    xlsx_paths = []
    archives_unpacked = 0
    for f in dl_files:
        fl = f.lower()
        if fl.endswith(".xlsx"):
            xlsx_paths.append(f)
        elif fl.endswith((".zip", ".rar", ".7z")):
            unp = unpack_archive(f, pmcid)
            archives_unpacked += 1
            for u in unp:
                if u.lower().endswith(".xlsx"):
                    xlsx_paths.append(u)

    xlsx_paths = list(dict.fromkeys(xlsx_paths))
    wb_results = []
    all_findings = []
    total_formulas = 0
    total_numeric = 0
    parsed_ok = 0

    for xp in xlsx_paths:
        wb = parse_xlsx_ooxml(xp)
        if not wb.get("error") and wb["sheets"]:
            parsed_ok += 1
        total_formulas += wb["formula_count"]
        total_numeric += wb["numeric_count"]
        fs = run_excel_detectors(wb)
        for f in fs:
            f["workbook"] = wb["file"]
            f["core"] = wb["core"]
        all_findings.extend(fs)
        wb_results.append({
            "file": wb["file"],
            "path": wb["path"],
            "sheets": len(wb["sheets"]),
            "formula_count": wb["formula_count"],
            "numeric_count": wb["numeric_count"],
            "core": wb["core"],
            "comments_count": len(wb["comments"]),
            "error": wb["error"],
        })

    # Also detect D11: double-upload workbook diff (>=2 workbooks sharing >=50% multi-decimal cells)
    return {
        "pmcid": pmcid,
        "pmid": paper["pmid"],
        "doi": paper["doi"],
        "year": paper["year"],
        "journal": paper["journal"],
        "hub_id": hub_id,
        "arm": paper["arm"],
        "last_author": paper["last_author"],
        "pi_role": paper.get("pi_role", ""),
        "in_ring3_excel": paper.get("in_ring3_excel", False),
        "title": paper["title"],
        "archives_unpacked": archives_unpacked,
        "xlsx_files": len(xlsx_paths),
        "xlsx_parsed_ok": parsed_ok,
        "total_formulas": total_formulas,
        "total_numeric": total_numeric,
        "workbooks": wb_results,
        "findings": all_findings,
    }


def main():
    manifest = json.loads((BASE_DIR / "manifest_c165.json").read_text(encoding="utf-8"))
    papers = manifest["papers"]
    print(f"[SCAN] Loaded {len(papers)} papers from manifest_c165.json", flush=True)

    # 1. Excel scan on papers with downloaded files
    excel_papers = [p for p in papers if p.get("downloaded_files") and p.get("in_ring3_excel", True)]
    print(f"[EXCEL] Scanning {len(excel_papers)} open-Excel papers (max 6 threads)...", flush=True)
    excel_out = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(process_paper_excel, p): p["pmcid"] for p in excel_papers}
        for fut in as_completed(futs):
            excel_out.append(fut.result())

    excel_out.sort(key=lambda r: max([f["score"] for f in r["findings"]] or [0]), reverse=True)
    (RES_DIR / "excel_scan_raw.json").write_text(json.dumps(excel_out, indent=2, ensure_ascii=False), encoding="utf-8")

    # 2. XML closed-form + ICLAC v14 scan across ALL papers
    print(f"[XML] Scanning {len(papers)} PMC XMLs for closed-form rules + ICLAC v14...", flush=True)
    xml_out = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(scan_pmc_xml, XML_DIR / f"{p['pmcid']}.xml"): p for p in papers}
        for fut in as_completed(futs):
            p = futs[fut]
            xr = fut.result()
            xr["hub_id"] = p["hub_id"]
            xr["arm"] = p["arm"]
            xr["pmid"] = p["pmid"]
            xr["doi"] = p["doi"]
            xr["year"] = p["year"]
            xr["journal"] = p["journal"]
            xr["last_author"] = p["last_author"]
            xr["title"] = p["title"]
            xml_out.append(xr)

    (RES_DIR / "xml_scan_raw.json").write_text(json.dumps(xml_out, indent=2, ensure_ascii=False), encoding="utf-8")

    # Print concise ranked summary
    print("\n=== TOP EXCEL CANDIDATES (score >= 65) ===", flush=True)
    n_flagged = 0
    for r in excel_out:
        top = sorted(r["findings"], key=lambda x: x["score"], reverse=True)
        if not top or top[0]["score"] < 65:
            continue
        n_flagged += 1
        print(f"  [{r['hub_id']}] {r['pmcid']} (PMID {r['pmid']}, {r['year']} {r['journal']}) PI={r['last_author']} | wbs={r['xlsx_parsed_ok']} top={top[0]['score']} ({len(top)} flags)", flush=True)
        for f in top[:4]:
            print(f"     - {f['detector']} [{f['workbook']} :: {f['sheet']}]: {f['detail'][:160]}", flush=True)

    print(f"\n[SUMMARY] Excel scanned={len(excel_out)}, flagged(>=65)={n_flagged}", flush=True)
    cf_papers = [x for x in xml_out if x["closedform"]]
    ic1_papers = [x for x in xml_out if x["iclac_t1"]]
    ic2_papers = [x for x in xml_out if x["iclac_t2"]]
    print(f"[SUMMARY] XML scanned={len(xml_out)}, closedform_hits={len(cf_papers)}, iclac_t1_hits={len(ic1_papers)}, iclac_t2_hits={len(ic2_papers)}", flush=True)

    print("\n=== CLOSED-FORM XML CANDIDATES ===", flush=True)
    for x in cf_papers[:30]:
        print(f"  [{x['hub_id']}] {x['pmcid']} (PMID {x['pmid']}, {x['year']} {x['journal']}): {x['closedform'][:3]}", flush=True)

    print("\n=== ICLAC TABLE-1 CANDIDATES ===", flush=True)
    for x in ic1_papers[:30]:
        print(f"  [{x['hub_id']}] {x['pmcid']} (PMID {x['pmid']}, {x['year']} {x['journal']}) STR={x['str_claim']}: {[(h['cell_line'], h['match']) for h in x['iclac_t1']]}", flush=True)


if __name__ == "__main__":
    main()

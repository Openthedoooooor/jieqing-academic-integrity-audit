#!/usr/bin/env python3
"""
Step 4: Full Three-Ring Forensic Audit for Cluster C46 on R2:
  1. Source Data Excel Forensics (v1.1 vertical+horizontal exact/offset/linear + hidden/cache
     + raw OOXML <f> RNG & comments + FRAC_PRESERVE_INT_SHIFT + constant-ratio + midpoint + Copy+Jitter
     + Cross-Paper Excel high-precision tuple matching per sub-cluster)
  2. XML statcheck (APA/F/t/chi2/r/z decision-error & gross-inconsistency recomputation on JATS body)
  3. XML ICLAC v14 Misidentified Cell-Line Audit (v1.1 zero-FP guards, strictly excluding <ref-list>)
  4. XML Omics Data-Availability Compliance Audit (accessions vs new-omics claims & withheld-on-request)
Runs with ProcessPoolExecutor across R2 CPU cores (~12 workers) for maximum throughput.
"""
import hashlib
import json
import math
import os
import re
import signal
import sys
import time
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
import openpyxl

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C46_c8_external_seeds"
AUDIT_OUT = OUT / "audit_results"
AUDIT_OUT.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT / "vector_excel"))
sys.path.insert(0, str(ROOT / "omics_r2"))
sys.path.insert(0, str(OUT / "scripts"))

from excel_forensics import audit_excel_files
from stat_forensics import run_statcheck
from cell_line_scanner import ICLACScanner

ACCESSION_PATTERNS = [
    ("GEO", re.compile(r"\b(?:GSE|GSM|GPL|GDS)\d{4,}\b")),
    ("SRA_BIOPROJECT", re.compile(r"\b(?:PRJNA|PRJEB|PRJDB|SRP|SRR|SRX|SRS|ERP|ERR|DRP|DRR)\d{5,}\b")),
    ("GSA_NGDC", re.compile(r"\b(?:CRA|HRA|OMIX|PRJCA|GVM|GWH)\d{4,}\b")),
    ("PRIDE_IPROX", re.compile(r"\b(?:PXD\d{6}|IPX\d{7,}|MSV\d{9}|RPXD\d{6})\b")),
    ("METABOLIGHTS", re.compile(r"\b(?:MTBLS\d{2,}|ST\d{6})\b")),
    ("EGA_ARRAYEXPRESS", re.compile(r"\b(?:EGAS\d{11}|EGAD\d{11}|E-MTAB-\d{3,}|E-GEOD-\d{3,}|phs\d{6})\b")),
    ("NODE_CNGB", re.compile(r"\b(?:OEP\d{6}|OEX\d{6}|CNP\d{7})\b")),
    ("ZENODO_DRYAD_FIGSHARE", re.compile(r"(?:10\.5281/zenodo\.\d+|10\.5061/dryad\.[A-Za-z0-9]+|10\.6084/m9\.figshare\.\d+)", re.I)),
    ("GITHUB_CODE", re.compile(r"github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", re.I)),
]

def extract_accessions(text):
    found = []
    seen = set()
    for db, pat in ACCESSION_PATTERNS:
        for m in pat.finditer(text):
            acc = m.group(0)
            if acc not in seen:
                seen.add(acc)
                found.append({"db": db, "accession": acc})
    return found

# ------------------------------------------------------------------------------
# Prepare ICLAC v14 JSON in exact format expected by ICLACScanner
# ------------------------------------------------------------------------------
EXTRA_SYNONYMS = {
    "L-02": ["LO2", "L02", "L-O2", "HL-7702", "HL7702", "HL 7702"],
    "HL-7702": ["L-02", "LO2", "L02", "L-O2", "HL7702"],
    "SMMC-7721": ["SMMC7721", "SMMC 7721"],
    "BEL-7402": ["BEL7402", "BEL 7402"],
    "BEL-7404": ["BEL7404", "BEL 7404"],
    "BEL-7405": ["BEL7405", "BEL 7405"],
    "BGC-823": ["BGC823", "BGC 823"],
    "MGC-803": ["MGC803", "MGC 803"],
    "SGC-7901": ["SGC7901", "SGC 7901"],
    "QGY-7701": ["QGY7701", "QGY 7701"],
    "QGY-7703": ["QGY7703", "QGY 7703"],
    "QSG-7701": ["QSG7701", "QSG 7701"],
    "HEp-2": ["HEP2", "Hep-2", "HEp2", "Hep 2"],
    "ECV304": ["ECV-304", "ECV 304"],
    "ECV-304": ["ECV304", "ECV 304"],
    "Eca-109": ["ECA109", "Eca109", "EC109", "EC-109"],
    "INT 407": ["INT-407", "INT407", "Intestine 407", "Intestine-407"],
    "Chang liver": ["Chang-liver", "Chang Liver"],
    "MDA-MB-435": ["MDAMB435", "MDA-MB435", "MDA MB 435"],
}

def prepare_scanner_iclac_json():
    src = OUT / "iclac_register_v14.json"
    dst = OUT / "iclac_scanner_ready_v14.json"
    if dst.exists() and dst.stat().st_size > 10000:
        return str(dst)
    raw = json.loads(src.read_text(encoding="utf-8"))
    recs = []
    for e in raw.get("entries", []):
        cname = (e.get("misidentified_name") or "").strip()
        if not cname:
            continue
        variants = [cname] + list(e.get("synonyms") or [])
        for k, vals in EXTRA_SYNONYMS.items():
            if cname.lower() == k.lower():
                variants.extend(vals)
        tbl = (e.get("table") or "").lower()
        iclac_tbl = "authentic_stock_exists" if ("authentic" in tbl and "no known" not in tbl) else "no_authentic_stock"
        recs.append({
            "registration_id": e.get("iclac_id") or cname,
            "canonical_name": cname,
            "variants": list(dict.fromkeys(v for v in variants if v)),
            "iclac_table": iclac_tbl,
            "contaminating_cell_line": e.get("contaminating_cell_line") or "Unknown",
            "claimed_cell_type": e.get("claimed_tissue") or "",
            "actual_cell_type": e.get("actual_species") or "",
        })
    dst.write_text(json.dumps({"source_file": "Cross-Contaminations_v14_distribution.xlsx", "records": recs}, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(dst)

# ------------------------------------------------------------------------------
# Custom Deep Excel Detectors (OOXML <f>/comments, FRAC_PRESERVE_INT_SHIFT,
# Constant-Ratio, Exact Midpoint, Copy+Uniform-Jitter, Cross-Paper Signatures)
# ------------------------------------------------------------------------------
RNG_FORMULA_RE = re.compile(r"\b(RAND|RANDBETWEEN|RANDARRAY|NORMINV|NORM\.INV|NORMSINV|NORM\.S\.INV|LOGNORM\.INV)\s*\(", re.I)

def scan_ooxml_formulas_and_comments(xlsx_path: Path):
    rng_hits = []
    comments = []
    try:
        with zipfile.ZipFile(xlsx_path, "r") as z:
            ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
            for info in z.infolist():
                fn = info.filename
                if fn.startswith("xl/worksheets/sheet") and fn.endswith(".xml"):
                    if info.file_size > 8 * 1024 * 1024:
                        continue  # skip >8MB uncompressed giant bulk-omics sheet XML
                    data = z.read(fn)
                    if b"<f" not in data:
                        continue
                    try:
                        root = ET.fromstring(data)
                        for c in root.findall(".//m:c", ns):
                            fel = c.find("m:f", ns)
                            if fel is not None and fel.text and RNG_FORMULA_RE.search(fel.text):
                                rng_hits.append({"file": xlsx_path.name, "sheet_xml": fn, "cell": c.attrib.get("r", ""), "formula": fel.text[:160]})
                    except Exception:
                        pass
                elif "comments" in fn.lower() and fn.endswith(".xml") and info.file_size < 4 * 1024 * 1024:
                    try:
                        root = ET.fromstring(z.read(fn))
                        for cm in root.findall(".//m:comment", ns):
                            txt = "".join(cm.itertext()).strip()
                            if txt:
                                comments.append({"file": xlsx_path.name, "xml": fn, "ref": cm.attrib.get("ref", ""), "text": txt[:200]})
                    except Exception:
                        pass
    except Exception:
        pass
    return rng_hits, comments

def is_nontrivial_float(v):
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return False
    if not math.isfinite(v):
        return False
    return abs(v - round(v)) > 1e-4

def deep_sheet_detectors(xlsx_path: Path):
    """
    Fast per-sheet detectors targeting:
      1. FRAC_PRESERVE_INT_SHIFT (C46-A PMC6744433 signature: >=3 floats sharing exact >=2-dec fractional parts with non-zero integer offsets!)
      2. CONSTANT_RATIO (B = k * A, k != 1, 10^m, 100, non-trivial floats, len >= 4)
      3. EXACT_MIDPOINT (C = (A+B)/2 across len >= 4 non-trivial floats, non-formula!)
      4. COPY_UNIFORM_JITTER (diff std/mean signature: diff in narrow non-zero band with r > 0.999 on len >= 5 non-monotonic floats)
      5. Cross-paper high-precision 4-float signatures (for cross-paper check)
    """
    frac_hits = []
    ratio_hits = []
    midpoint_hits = []
    jitter_hits = []
    xpaper_sigs = []

    try:
        wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
        # Also detect formula cells quickly from raw XML so we NEVER flag live formulas!
        formula_cells_by_sheet = defaultdict(set)
        try:
            with zipfile.ZipFile(xlsx_path, "r") as z:
                ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
                wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
                rels = {r.attrib["Id"]: r.attrib["Target"] for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
                for sh in wb_xml.findall(".//m:sheet", ns):
                    sname = sh.attrib.get("name", "")
                    rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                    tgt = ("xl/" + rels.get(rid, "").lstrip("/")).replace("xl/xl/", "xl/")
                    if tgt in z.namelist():
                        raw = z.read(tgt)
                        if b"<f" in raw:
                            sroot = ET.fromstring(raw)
                            for c in sroot.findall(".//m:c", ns):
                                if c.find("m:f", ns) is not None:
                                    formula_cells_by_sheet[sname].add(c.attrib.get("r", ""))
        except Exception:
            pass

        for sname in wb.sheetnames:
            ws = wb[sname]
            fset = formula_cells_by_sheet.get(sname, set())
            rows = []
            for ri, r in enumerate(ws.iter_rows(values_only=True), 1):
                if ri > 400:
                    break
                rows.append(list(r[:40]))
            if not rows:
                continue
            nrows = len(rows)
            ncols = max(len(r) for r in rows)

            # Skip giant omics/gene tables (if >250 rows AND >12 cols, handle carefully via excel_forensics only)
            if nrows > 250 and ncols > 12:
                continue

            # Helper to get col letter
            def col_let(c0):
                s = ""
                n = c0 + 1
                while n:
                    n, rem = divmod(n - 1, 26)
                    s = chr(65 + rem) + s
                return s

            # Extract clean non-formula numeric columns & rows
            cols_data = []
            for ci in range(ncols):
                cl = col_let(ci)
                vals = {}
                for ri in range(nrows):
                    if ci < len(rows[ri]):
                        v = rows[ri][ci]
                        if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                            if f"{cl}{ri+1}" not in fset:
                                vals[ri + 1] = float(v)
                cols_data.append((cl, vals))

            rows_data = []
            for ri in range(nrows):
                vals = {}
                for ci in range(min(ncols, len(rows[ri]))):
                    v = rows[ri][ci]
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                        cl = col_let(ci)
                        if f"{cl}{ri+1}" not in fset:
                            vals[ci + 1] = float(v)
                rows_data.append((ri + 1, vals))

            # --- Detector 1A: Row-wise FRAC_PRESERVE_INT_SHIFT (like PMC6744433 Fig 3a!) ---
            if nrows <= 150:
                for i in range(nrows):
                    r1, m1 = rows_data[i]
                    if len(m1) < 3:
                        continue
                    for j in range(i + 1, nrows):
                        r2, m2 = rows_data[j]
                        common = sorted(set(m1) & set(m2))
                        if len(common) < 3:
                            continue
                        matches = []
                        nonzero_shifts = 0
                        for c in common:
                            v1, v2 = m1[c], m2[c]
                            # Require >= 2 non-zero decimal places (avoid .1/.2/.5 rounding!)
                            s1 = f"{v1:.6f}".rstrip("0")
                            s2 = f"{v2:.6f}".rstrip("0")
                            dp1 = len(s1.split(".")[1]) if "." in s1 else 0
                            dp2 = len(s2.split(".")[1]) if "." in s2 else 0
                            if dp1 >= 2 and dp2 >= 2:
                                d = v2 - v1
                                if abs(d - round(d)) < 1e-4:
                                    rd = int(round(d))
                                    if abs(rd) >= 1:
                                        nonzero_shifts += 1
                                    matches.append((col_let(c - 1), v1, v2, rd))
                        # Require >= 3 fractional-preserved matches AND >= 2 distinct non-zero integer shifts (or >=3 with >=1 shift & >=2 exact)
                        if len(matches) >= 3 and nonzero_shifts >= 2:
                            # Reject monotonic arithmetic sequences (e.g. uniform x-axis shifted by integer)
                            v1s = [x[1] for x in matches]
                            fracs = [round(x - math.floor(x), 4) for x in v1s]
                            if len(set(fracs)) >= 2:
                                frac_hits.append({
                                    "file": xlsx_path.name, "sheet": sname, "orient": "ROW",
                                    "loc_a": f"R{r1}", "loc_b": f"R{r2}",
                                    "n_match": len(matches), "n_int_shifts": nonzero_shifts,
                                    "sample": matches[:8],
                                })

            # --- Detector 1B: Col-wise FRAC_PRESERVE_INT_SHIFT & Constant-Ratio & Midpoint ---
            if ncols <= 35:
                for i in range(ncols):
                    c1, m1 = cols_data[i]
                    if len(m1) < 3:
                        continue
                    for j in range(i + 1, ncols):
                        c2, m2 = cols_data[j]
                        common = sorted(set(m1) & set(m2))
                        if len(common) < 3:
                            continue
                        # 1B: FRAC_PRESERVE_INT_SHIFT
                        matches = []
                        nonzero_shifts = 0
                        for r in common:
                            v1, v2 = m1[r], m2[r]
                            s1 = f"{v1:.6f}".rstrip("0")
                            s2 = f"{v2:.6f}".rstrip("0")
                            dp1 = len(s1.split(".")[1]) if "." in s1 else 0
                            dp2 = len(s2.split(".")[1]) if "." in s2 else 0
                            if dp1 >= 2 and dp2 >= 2:
                                d = v2 - v1
                                if abs(d - round(d)) < 1e-4:
                                    rd = int(round(d))
                                    if abs(rd) >= 1:
                                        nonzero_shifts += 1
                                    matches.append((r, v1, v2, rd))
                        if len(matches) >= 3 and nonzero_shifts >= 2:
                            fracs = [round(x[1] - math.floor(x[1]), 4) for x in matches]
                            if len(set(fracs)) >= 2:
                                frac_hits.append({
                                    "file": xlsx_path.name, "sheet": sname, "orient": "COL",
                                    "loc_a": f"Col {c1}", "loc_b": f"Col {c2}",
                                    "n_match": len(matches), "n_int_shifts": nonzero_shifts,
                                    "sample": matches[:8],
                                })

                        # 2: Constant-Ratio (B = k * A, len >= 4, non-trivial floats, k not 1 or 10^m or 100 or 0.01)
                        if len(common) >= 4:
                            nz = [(r, m1[r], m2[r]) for r in common if abs(m1[r]) > 1e-6 and abs(m2[r]) > 1e-6 and is_nontrivial_float(m1[r]) and is_nontrivial_float(m2[r])]
                            if len(nz) >= 4:
                                ratios = [x[2] / x[1] for x in nz]
                                med_k = float(np.median(ratios))
                                if abs(med_k) > 1e-5 and all(abs(med_k - std) > 1e-3 for std in (1.0, -1.0, 10.0, 0.1, 100.0, 0.01, 1000.0, 0.001, 2.0, 0.5, 1e6, 1e-6)):
                                    if all(abs(rk - med_k) / abs(med_k) < 1e-4 for rk in ratios):
                                        v1s = [x[1] for x in nz]
                                        if len(set(round(x, 4) for x in v1s)) >= 4:
                                            ratio_hits.append({
                                                "file": xlsx_path.name, "sheet": sname,
                                                "col_a": c1, "col_b": c2, "n": len(nz),
                                                "ratio_k": round(med_k, 6),
                                                "rows": [x[0] for x in nz[:6]],
                                                "sample_a": [round(x[1], 5) for x in nz[:5]],
                                                "sample_b": [round(x[2], 5) for x in nz[:5]],
                                            })

                        # 3: Copy + Tiny Uniform Jitter (len >= 5 non-monotonic floats, corr > 0.9995, nonzero diff with tiny range)
                        if len(common) >= 5:
                            arr1 = np.array([m1[r] for r in common], dtype=float)
                            arr2 = np.array([m2[r] for r in common], dtype=float)
                            if np.std(arr1) > 1e-4 and np.std(arr2) > 1e-4:
                                d1 = np.diff(arr1)
                                # Require non-monotonic (real experimental data, not x-axis)
                                if np.any(d1 > 0) and np.any(d1 < 0):
                                    diff = arr2 - arr1
                                    if np.count_nonzero(np.abs(diff) > 1e-6) >= 4 and np.std(diff) > 1e-6:
                                        rel_std = np.std(diff) / np.std(arr1)
                                        corr = float(np.corrcoef(arr1, arr2)[0, 1])
                                        if corr > 0.9995 and rel_std < 0.03 and np.mean(np.abs(diff)) / np.std(arr1) < 0.25:
                                            # Require non-trivial floats
                                            if sum(1 for x in arr1 if is_nontrivial_float(float(x))) >= 4:
                                                jitter_hits.append({
                                                    "file": xlsx_path.name, "sheet": sname,
                                                    "col_a": c1, "col_b": c2, "n": len(common),
                                                    "corr": round(corr, 6), "rel_std": round(float(rel_std), 5),
                                                    "sample_diffs": [round(float(x), 5) for x in diff[:6]],
                                                })

                # 4: Exact Midpoint (C = (A+B)/2 across len >= 4 non-formula floats)
                if ncols <= 20:
                    for k in range(ncols):
                        ck, mk = cols_data[k]
                        if len(mk) < 4:
                            continue
                        for i in range(ncols):
                            if i == k:
                                continue
                            ci, mi = cols_data[i]
                            for j in range(i + 1, ncols):
                                if j == k:
                                    continue
                                cj, mj = cols_data[j]
                                comm = sorted(set(mk) & set(mi) & set(mj))
                                if len(comm) < 4:
                                    continue
                                good = [r for r in comm if is_nontrivial_float(mi[r]) and is_nontrivial_float(mj[r]) and abs(mi[r] - mj[r]) > 1e-3]
                                if len(good) >= 4 and all(abs(mk[r] - 0.5 * (mi[r] + mj[r])) < 1e-4 for r in good):
                                    midpoint_hits.append({
                                        "file": xlsx_path.name, "sheet": sname,
                                        "col_mid": ck, "col_a": ci, "col_b": cj,
                                        "n": len(good), "rows": good[:6],
                                    })

            # 5: High-precision cross-paper 4-float signatures (require >=3 decimal places & non-monotonic/distinct!)
            for cl, m in cols_data:
                if len(m) < 4 or len(m) > 200:
                    continue
                rks = sorted(m.keys())
                # Keep contiguous chunks of >=4
                seq = [(r, m[r]) for r in rks]
                for idx in range(0, len(seq) - 3, 2):
                    chunk = seq[idx:idx+4]
                    vals = [c[1] for c in chunk]
                    # Require >= 4 distinct values, >= 3 with >= 3 significant decimal digits, not tiny p-values (<1e-3)
                    if len(set(round(v, 5) for v in vals)) < 4:
                        continue
                    if any(abs(v) < 1e-3 for v in vals):
                        continue
                    dp_ok = 0
                    for v in vals:
                        sv = f"{v:.6f}".rstrip("0")
                        if "." in sv and len(sv.split(".")[1]) >= 3:
                            dp_ok += 1
                    if dp_ok >= 3:
                        # Reject strictly linear grids
                        d1 = [vals[t+1] - vals[t] for t in range(3)]
                        if max(abs(d1[1]-d1[0]), abs(d1[2]-d1[1])) < 1e-4:
                            continue
                        sig = tuple(round(v, 5) for v in vals)
                        xpaper_sigs.append((sig, xlsx_path.name, sname, f"{cl}{chunk[0][0]}:{cl}{chunk[-1][0]}"))

        wb.close()
    except Exception:
        pass

    return frac_hits[:30], ratio_hits[:20], midpoint_hits[:15], jitter_hits[:20], xpaper_sigs[:400]

# ------------------------------------------------------------------------------
# XML Body Text Extractor (strictly excluding <ref-list>!) + Omics Compliance
# ------------------------------------------------------------------------------
NEW_OMICS_RE = re.compile(
    r"\b(?:RNA[\-\s]?seq(?:uencing)?|scRNA[\-\s]?seq|snRNA[\-\s]?seq|single[\-\s]cell\s+RNA|"
    r"ATAC[\-\s]?seq|ChIP[\-\s]?seq|CUT&Tag|CUT&RUN|whole[\-\s]exome\s+seq|whole[\-\s]genome\s+seq|"
    r"spatial\s+transcriptom\w*|16S\s+rRNA\s+seq|metagenom\w*\s+seq|shotgun\s+metagenom|"
    r"proteom\w*\s+(?:analysis|profil|data)|metabolom\w*\s+(?:analysis|profil|data)|"
    r"lipidom\w*|methylom\w*|bisulfite\s+seq|WGBS|RRBS|Hi[\-\s]?C|RIP[\-\s]?seq|CLIP[\-\s]?seq|m6A[\-\s]?seq|MeRIP)\b",
    re.I,
)
WITHHELD_RE = re.compile(
    r"(?:available\s+from\s+(?:the\s+)?(?:corresponding|lead)\s+author\w*\s+(?:up)?on\s+(?:reasonable\s+)?request|"
    r"data\s+(?:are|will\s+be)\s+available\s+(?:up)?on\s+(?:reasonable\s+)?request|"
    r"not\s+publicly\s+available\s+due\s+to)",
    re.I,
)
DATA_AVAIL_HDR_RE = re.compile(r"(?:data\s+availability|accession\s+code|code\s+availability|deposi)", re.I)

def parse_jats_xml_sections(xml_path: Path):
    """Return (body_text_no_refs, data_avail_text, full_text_no_refs)."""
    try:
        raw = xml_path.read_text(encoding="utf-8", errors="ignore")
        root = ET.fromstring(raw)
        # Remove <ref-list> and <ack> from a copy or skip them while iterating
        body_parts = []
        das_parts = []
        for elem in root.iter():
            tag = elem.tag.split("}")[-1].lower()
            if tag == "body":
                body_parts.append(" ".join("".join(elem.itertext()).split()))
            elif tag in ("notes", "sec", "fn-group"):
                sec_type = (elem.attrib.get("sec-type") or elem.attrib.get("notes-type") or "").lower()
                txt = " ".join("".join(elem.itertext()).split())
                if "data" in sec_type or "avail" in sec_type or DATA_AVAIL_HDR_RE.search(txt[:160]):
                    das_parts.append(txt)
        body_txt = "\n".join(body_parts)
        das_txt = "\n".join(dict.fromkeys(das_parts))
        full_no_refs = body_txt + "\n" + das_txt
        return body_txt, das_txt, full_no_refs
    except Exception:
        return "", "", ""

# Worker global for ICLAC scanner
_SCANNER = None

def _init_worker(iclac_path):
    global _SCANNER
    _SCANNER = ICLACScanner(iclac_path)

class _AuditTimeout(Exception):
    pass

def _alarm_handler(signum, frame):
    raise _AuditTimeout("per-file timeout exceeded")

def audit_one_paper(rec):
    global _SCANNER
    signal.signal(signal.SIGALRM, _alarm_handler)
    sub = rec["subcluster"]
    key = rec["key"]
    out = {
        "subcluster": sub,
        "ring": rec["ring"],
        "key": key,
        "pmid": rec["pmid"],
        "pmcid": rec["pmcid"],
        "doi": rec["doi"],
        "year": rec["year"],
        "journal": rec["journal"],
        "title": rec["title"],
        "matched_pis": rec["matched_pis"],
        "is_trigger_seed": rec["is_trigger_seed"],
        "in_prior_cluster_hits": rec["in_prior_cluster_hits"],
        "has_erratum": rec["has_erratum"],
        "unique_xlsx_files": [],
        "xls_skipped": 0,
        "has_xml": bool(rec["xml_files"]),
        "excel_v11_findings": [],
        "ooxml_rng_hits": [],
        "ooxml_comments": [],
        "frac_shift_hits": [],
        "ratio_hits": [],
        "midpoint_hits": [],
        "jitter_hits": [],
        "statcheck_decision_errors": [],
        "statcheck_gross": [],
        "iclac_hits": [],
        "omics_compliance": {},
        "xpaper_sigs": [],
    }

    # 1. Deduplicate .xlsx files by SHA-256 within this paper
    seen_sha = set()
    uniq_xlsx = []
    for sp in rec.get("xlsx_files", []):
        p = Path(sp)
        if not p.exists():
            continue
        if p.suffix.lower() == ".xls":
            out["xls_skipped"] += 1
            continue
        if p.suffix.lower() != ".xlsx":
            continue
        try:
            sha = hashlib.sha256(p.read_bytes()).hexdigest()
            if sha in seen_sha:
                continue
            seen_sha.add(sha)
            uniq_xlsx.append(p)
        except Exception:
            pass
    out["unique_xlsx_files"] = [p.name for p in uniq_xlsx]

    # Run v1.1 excel_forensics (cap single-file size <= 4 MB to avoid 50MB bulk scRNA-seq DOM stalls;
    # still run OOXML RNG/comments + read_only deep_sheet_detectors on <= 15 MB files!)
    if uniq_xlsx:
        v11_eligible = []
        giant_skipped = []
        for p in uniq_xlsx:
            sz = p.stat().st_size
            # Also check total uncompressed worksheet XML size inside zip (avoid zip-bombed 500MB omics tables!)
            uncomp_max = 0
            try:
                with zipfile.ZipFile(p, "r") as zf:
                    uncomp_max = max((i.file_size for i in zf.infolist() if i.filename.startswith("xl/worksheets/")), default=0)
            except Exception:
                pass
            if sz <= 3 * 1024 * 1024 and uncomp_max <= 3 * 1024 * 1024:
                v11_eligible.append(p)
            else:
                giant_skipped.append({"file": p.name, "size_mb": round(sz / (1024 * 1024), 2), "max_sheet_xml_mb": round(uncomp_max / (1024 * 1024), 2)})
        out["giant_omics_xlsx_skipped_from_v11"] = giant_skipped

        if v11_eligible:
            # If paper's eligible xlsx files are modest (<1.5MB total & <=10 files), audit together so cross-file duplicates are caught;
            # on timeout or larger sets, audit each file individually with hard 30s alarm!
            all_l12 = []
            tot_sz = sum(vp.stat().st_size for vp in v11_eligible)
            batch_done = False
            if len(v11_eligible) <= 10 and tot_sz <= int(1.5 * 1024 * 1024):
                try:
                    signal.alarm(40)
                    ef_res = audit_excel_files([str(vp) for vp in v11_eligible])
                    signal.alarm(0)
                    findings = ef_res.get("findings", []) if isinstance(ef_res, dict) else []
                    for f in findings:
                        if str(f.get("severity", f.get("tier", ""))).upper() in ("L1", "L2", "HIGH", "CRITICAL"):
                            all_l12.append(f)
                    batch_done = True
                except _AuditTimeout:
                    signal.alarm(0)
                except Exception:
                    signal.alarm(0)
            if not batch_done:
                for vp in v11_eligible:
                    try:
                        signal.alarm(25)
                        ef_res = audit_excel_files([str(vp)])
                        signal.alarm(0)
                        findings = ef_res.get("findings", []) if isinstance(ef_res, dict) else []
                        for f in findings:
                            if str(f.get("severity", f.get("tier", ""))).upper() in ("L1", "L2", "HIGH", "CRITICAL"):
                                all_l12.append(f)
                    except _AuditTimeout:
                        signal.alarm(0)
                        out.setdefault("excel_v11_timeouts", []).append(vp.name)
                    except Exception as e:
                        signal.alarm(0)
                        out["excel_v11_error"] = str(e)[:200]
            all_l12.sort(key=lambda x: (0 if str(x.get("severity", x.get("tier", ""))).upper() in ("L1", "CRITICAL") else 1))
            out["excel_v11_findings"] = all_l12[:120]
            out["excel_v11_total_l1_l2"] = len(all_l12)

        for xp in uniq_xlsx:
            rng_h, cmts = scan_ooxml_formulas_and_comments(xp)
            out["ooxml_rng_hits"].extend(rng_h)
            out["ooxml_comments"].extend(cmts[:15])
            if xp.stat().st_size <= 8 * 1024 * 1024:
                try:
                    signal.alarm(20)
                    fh, rh, mh, jh, sigs = deep_sheet_detectors(xp)
                    signal.alarm(0)
                    out["frac_shift_hits"].extend(fh)
                    out["ratio_hits"].extend(rh)
                    out["midpoint_hits"].extend(mh)
                    out["jitter_hits"].extend(jh)
                    out["xpaper_sigs"].extend(sigs)
                except _AuditTimeout:
                    signal.alarm(0)
                except Exception:
                    signal.alarm(0)

    # 2. XML Forensics: statcheck + ICLAC v14 + Omics compliance
    if rec.get("xml_files"):
        xp = Path(rec["xml_files"][0])
        if xp.exists():
            body_txt, das_txt, full_no_refs = parse_jats_xml_sections(xp)
            if body_txt:
                # 2A: statcheck
                try:
                    sc_res = run_statcheck(body_txt)
                    for item in sc_res:
                        if item.get("decision_error"):
                            out["statcheck_decision_errors"].append(item)
                        elif item.get("error"):
                            try:
                                if abs(float(item.get("p_recomputed", 0)) - float(item.get("p_reported", 0))) > 0.01:
                                    out["statcheck_gross"].append(item)
                            except Exception:
                                pass
                except Exception as e:
                    out["statcheck_error"] = str(e)[:150]

                # 2B: ICLAC v14 cell-line scan (strictly on body_txt, NO ref-list!)
                try:
                    chits = _SCANNER.scan_text(body_txt, source_file=xp.name)
                    for ch in chits:
                        d = ch.__dict__ if hasattr(ch, "__dict__") else dict(ch)
                        out["iclac_hits"].append(d)
                except Exception as e:
                    out["iclac_error"] = str(e)[:150]

                # 2C: Omics compliance check
                try:
                    accs = extract_accessions(full_no_refs)
                    acc_ids = sorted({a["accession"] for a in accs if a.get("accession")})
                    omics_mentions = sorted({m.group(0).lower() for m in NEW_OMICS_RE.finditer(body_txt)})
                    withheld = bool(WITHHELD_RE.search(das_txt or full_no_refs[-4000:]))
                    out["omics_compliance"] = {
                        "claims_omics": len(omics_mentions) > 0,
                        "omics_modalities": omics_mentions[:10],
                        "accession_count": len(acc_ids),
                        "accessions": acc_ids[:20],
                        "withheld_upon_request_phrase": withheld,
                        "missing_accession_flag": (len(omics_mentions) > 0 and len(acc_ids) == 0),
                        "withheld_without_accession": (len(omics_mentions) > 0 and len(acc_ids) == 0 and withheld),
                        "das_snippet": (das_txt[:350] if das_txt else ""),
                    }
                except Exception as e:
                    out["omics_error"] = str(e)[:150]

    return out

def main():
    t0 = time.time()
    iclac_ready = prepare_scanner_iclac_json()
    print(f"ICLAC scanner ready: {iclac_ready}", flush=True)

    manifest = json.loads((OUT / "harvest_manifest.json").read_text(encoding="utf-8"))
    recs = [r for r in manifest["records"] if r["xlsx_files"] or r["xml_files"]]
    print(f"Auditing {len(recs)} auditable papers across C46 (Excel + XML statcheck + ICLAC v14 + Omics)...", flush=True)

    results = []
    done = 0
    with ProcessPoolExecutor(max_workers=12, initializer=_init_worker, initargs=(iclac_ready,)) as ex:
        futs = {ex.submit(audit_one_paper, r): r for r in recs}
        for fut in as_completed(futs):
            done += 1
            try:
                results.append(fut.result())
            except Exception as e:
                r = futs[fut]
                print(f"[ERR] {r['subcluster']}/{r['key']}: {e}", flush=True)
            if done % 40 == 0 or done == len(recs):
                print(f"Progress {done}/{len(recs)} ({time.time()-t0:.1f}s)", flush=True)

    # Cross-paper Excel matching within each parent sub-cluster (including Ring 3!)
    sig_index = defaultdict(list)
    for r in results:
        parent = r["subcluster"].replace("_Ring3", "")
        for sig, fn, sh, rng in r.get("xpaper_sigs", []):
            sig_index[(parent, sig)].append((r["subcluster"], r["key"], r["doi"], fn, sh, rng))
        r.pop("xpaper_sigs", None)

    cross_paper_hits = []
    for (parent, sig), occs in sig_index.items():
        distinct_papers = {o[1] for o in occs}
        if len(distinct_papers) >= 2:
            cross_paper_hits.append({
                "parent_subcluster": parent,
                "values": list(sig),
                "n_papers": len(distinct_papers),
                "occurrences": occs[:10],
            })

    # Per-subcluster summary
    by_sub = defaultdict(lambda: {
        "papers_audited": 0, "papers_with_xlsx": 0, "unique_xlsx_files": 0, "xls_skipped": 0,
        "papers_with_xml": 0, "papers_excel_v11_raw": 0, "raw_excel_v11_total": 0,
        "raw_ooxml_rng": 0, "raw_ooxml_comments": 0, "raw_frac_shift": 0,
        "raw_ratio": 0, "raw_midpoint": 0, "raw_jitter": 0,
        "raw_statcheck_decision_err": 0, "raw_statcheck_gross": 0,
        "raw_iclac_papers": 0, "raw_iclac_hits": 0,
        "omics_claiming_papers": 0, "omics_with_accession": 0,
        "omics_missing_accession": 0, "omics_withheld_no_acc": 0,
    })
    for r in results:
        st = by_sub[r["subcluster"]]
        st["papers_audited"] += 1
        if r["unique_xlsx_files"]:
            st["papers_with_xlsx"] += 1
            st["unique_xlsx_files"] += len(r["unique_xlsx_files"])
        st["xls_skipped"] += r.get("xls_skipped", 0)
        if r["has_xml"]:
            st["papers_with_xml"] += 1
        n_ev = r.get("excel_v11_total_l1_l2", len(r["excel_v11_findings"]))
        if n_ev > 0:
            st["papers_excel_v11_raw"] += 1
            st["raw_excel_v11_total"] += n_ev
        st["raw_ooxml_rng"] += len(r["ooxml_rng_hits"])
        st["raw_ooxml_comments"] += len(r["ooxml_comments"])
        st["raw_frac_shift"] += len(r["frac_shift_hits"])
        st["raw_ratio"] += len(r["ratio_hits"])
        st["raw_midpoint"] += len(r["midpoint_hits"])
        st["raw_jitter"] += len(r["jitter_hits"])
        st["raw_statcheck_decision_err"] += len(r["statcheck_decision_errors"])
        st["raw_statcheck_gross"] += len(r["statcheck_gross"])
        if r["iclac_hits"]:
            st["raw_iclac_papers"] += 1
            st["raw_iclac_hits"] += len(r["iclac_hits"])
        oc = r.get("omics_compliance") or {}
        if oc.get("claims_omics"):
            st["omics_claiming_papers"] += 1
            if oc.get("accession_count", 0) > 0:
                st["omics_with_accession"] += 1
            else:
                st["omics_missing_accession"] += 1
                if oc.get("withheld_without_accession"):
                    st["omics_withheld_no_acc"] += 1

    payload = {
        "runtime_sec": round(time.time() - t0, 1),
        "summary_by_subcluster": dict(by_sub),
        "cross_paper_excel_hits": cross_paper_hits[:200],
        "cross_paper_total": len(cross_paper_hits),
        "paper_results": results,
    }
    out_json = AUDIT_OUT / "c46_raw_forensics.json"
    out_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\n=== STEP 4 FORENSIC AUDIT COMPLETE ({time.time()-t0:.1f}s) ===")
    print(f"Cross-paper high-precision Excel matches: {len(cross_paper_hits)}")
    for sc, st in sorted(by_sub.items()):
        print(f"  {sc:28s}: aud={st['papers_audited']:3d} | xlsx={st['papers_with_xlsx']:2d}({st['unique_xlsx_files']:3d}) | xml={st['papers_with_xml']:3d} | ev11={st['papers_excel_v11_raw']:2d}({st['raw_excel_v11_total']:4d}) | frac={st['raw_frac_shift']:2d} | rng={st['raw_ooxml_rng']} | cmt={st['raw_ooxml_comments']:2d} | ratio={st['raw_ratio']:2d} | mid={st['raw_midpoint']:2d} | jit={st['raw_jitter']:2d} | sc_err={st['raw_statcheck_decision_err']} | iclac={st['raw_iclac_papers']} | omics_miss={st['omics_missing_accession']}/{st['omics_claiming_papers']} (withheld={st['omics_withheld_no_acc']})")

if __name__ == "__main__":
    main()

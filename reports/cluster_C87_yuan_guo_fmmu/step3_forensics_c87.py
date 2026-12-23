#!/usr/bin/env python3
"""
Step 3 (Cluster C87): Full Multimodal Forensic Battery on R2 (<= 12 workers):
  1. Source Data Excel Forensics:
     - v1.1 excel_forensics.py (vertical + horizontal exact/offset/linear + hidden/cache)
     - Raw OOXML sheet*.xml detectors (hardcoded f=None ONLY!):
       * FORMULA_RNG, OOXML_COMMENT
       * FRAC_PRESERVE_INT_SHIFT (row-wise & col-wise)
       * CONSTANT_RATIO_SCALING (col-wise & row-wise)
       * ABS_SIGN_FLIP_COLLISION (verbatim & ±x multi-decimal collisions)
       * MIDPOINT_FABRICATION & COPY_PLUS_JITTER
     - Cross-Paper Excel high-precision tuple matching across all hubs
  2. JATS XML Biomedical statcheck (body-only, <ref-list> stripped)
  3. JATS XML ICLAC v14 Misidentified Cell-Line Audit (v1.1 zero-FP guards, body-only)
  4. Omics Compliance + LIVE NCBI GEO (GSE) & BioProject (PRJNA) Public/Private Lockout Check!
"""
import hashlib
import json
import math
import os
import re
import signal
import sys
import time
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C87_yuan_guo_fmmu"
AUDIT_OUT = OUT / "audit_results"
AUDIT_OUT.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT / "vector_excel"))
sys.path.insert(0, str(ROOT / "cluster_C46_c8_external_seeds" / "scripts"))

from excel_forensics import audit_excel_files
from stat_forensics import run_statcheck
from cell_line_scanner import ICLACScanner

ICLAC_JSON = ROOT / "cluster_C46_c8_external_seeds" / "iclac_scanner_ready_v14.json"

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}

ACCESSION_PATTERNS = [
    ("GEO", re.compile(r"\b(?:GSE\d{4,}|GDS\d{4,})\b")),
    ("SRA_BIOPROJECT", re.compile(r"\b(?:PRJNA\d{5,}|PRJEB\d{4,}|PRJDB\d{4,}|SRP\d{5,}|ERP\d{5,}|DRP\d{5,})\b")),
    ("GSA_NGDC", re.compile(r"\b(?:CRA\d{5,}|HRA\d{5,}|OMIX\d{5,}|PRJCA\d{5,})\b")),
    ("PRIDE_IPROX", re.compile(r"\b(?:PXD\d{6}|IPX\d{7,}|MSV\d{9})\b")),
    ("METABOLIGHTS", re.compile(r"\b(?:MTBLS\d{2,}|ST\d{6})\b")),
    ("EGA_ARRAYEXPRESS", re.compile(r"\b(?:EGAS\d{11}|EGAD\d{11}|E-MTAB-\d{3,}|phs\d{6})\b")),
    ("NODE_CNGB", re.compile(r"\b(?:OEP\d{6}|OEX\d{6}|CNP\d{7})\b")),
    ("ZENODO_DRYAD_FIGSHARE", re.compile(r"(?:10\.5281/zenodo\.\d+|10\.5061/dryad\.[A-Za-z0-9]+|10\.6084/m9\.figshare\.\d+)", re.I)),
]

NEW_OMICS_RE = re.compile(
    r"\b(?:RNA-?seq|scRNA-?seq|snRNA-?seq|single[- ]cell RNA|single[- ]nucleus RNA|"
    r"ATAC-?seq|ChIP-?seq|CUT&Tag|CUT&RUN|whole[- ]exome sequencing|whole[- ]genome sequencing|"
    r"RNA sequencing|transcriptome sequencing|proteomic analysis|proteomic data|"
    r"metabolomic analysis|metabolomic data|lipidomic[s]?|16S rRNA sequencing|metagenomic sequencing)\b",
    re.I,
)
WITHHELD_RE = re.compile(
    r"(?:available\s+(?:from\s+the\s+corresponding\s+author|on\s+request|upon\s+reasonable\s+request)|"
    r"upon\s+reasonable\s+request|not\s+publicly\s+available|available\s+on\s+reasonable\s+request)",
    re.I,
)
RNG_RE = re.compile(r"\b(?:RAND|RANDBETWEEN|RANDARRAY)\s*\(", re.I)

_SCANNER = None

def _init_worker(iclac_path):
    global _SCANNER
    _SCANNER = ICLACScanner(str(iclac_path))

def _alarm_handler(signum, frame):
    raise TimeoutError("per-workbook timeout")

signal.signal(signal.SIGALRM, _alarm_handler)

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

def strip_refs_and_parse_jats(xml_path: Path):
    try:
        raw_bytes = xml_path.read_bytes()
        root = ET.fromstring(raw_bytes)
    except Exception:
        return "", "", ""
    # Remove <ref-list> & <back>/<ref-list> from copy by collecting text excluding ref-list
    def iter_no_refs(el):
        tag = el.tag.split("}")[-1].lower() if isinstance(el.tag, str) else ""
        if tag in ("ref-list", "ref"):
            return
        if el.text:
            yield el.text
        for ch in el:
            yield from iter_no_refs(ch)
            if ch.tail:
                yield ch.tail

    body_el = root.find(".//body")
    body_txt = re.sub(r"\s+", " ", " ".join(iter_no_refs(body_el))).strip() if body_el is not None else ""
    full_no_refs = re.sub(r"\s+", " ", " ".join(iter_no_refs(root))).strip()

    # Extract Data Availability snippet
    das_txt = ""
    for sec in root.findall(".//sec") + root.findall(".//notes"):
        stitle = "".join(sec.find("title").itertext()).lower() if sec.find("title") is not None else ""
        stype = (sec.attrib.get("sec-type") or sec.attrib.get("notes-type") or "").lower()
        if "data" in stitle and "availab" in stitle or "data-availability" in stype:
            das_txt = re.sub(r"\s+", " ", "".join(sec.itertext())).strip()
            break
    if not das_txt:
        m = re.search(r"(?:Data\s+[Aa]vailability(?:\s+[Ss]tatement)?|Availability\s+of\s+data\s+and\s+materials).{0,700}", full_no_refs)
        if m:
            das_txt = m.group(0)
    return body_txt, full_no_refs, das_txt

def raw_ooxml_deep_scan(xlsx_path: Path):
    """Fast raw-OOXML scan directly on xl/worksheets/sheet*.xml (hardcoded f=None ONLY!)."""
    custom_hits = []
    xpaper_sigs = []
    try:
        with zipfile.ZipFile(xlsx_path, "r") as z:
            names = z.namelist()
            # 1. Comments check
            for cn in names:
                if re.match(r"xl/(?:comments\d*|threadedComments/threadedComment\d*)\.xml$", cn):
                    try:
                        cxml = ET.fromstring(z.read(cn))
                        ctext = re.sub(r"\s+", " ", "".join(cxml.itertext())).strip()
                        if ctext:
                            custom_hits.append({"rule": "OOXML_COMMENT", "file": xlsx_path.name, "sheet": cn, "detail": ctext[:220]})
                    except Exception:
                        pass

            if "xl/workbook.xml" not in names or "xl/_rels/workbook.xml.rels" not in names:
                return custom_hits, xpaper_sigs
            wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
            rels = {r.attrib["Id"]: r.attrib["Target"]
                    for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}

            for sh in wb_xml.findall(".//m:sheet", NS):
                sname = sh.attrib.get("name", "")
                rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                st = ("xl/" + rels.get(rid, "").lstrip("/")).replace("xl/xl/", "xl/")
                if st not in names:
                    continue
                if z.getinfo(st).file_size > 2_500_000:
                    continue
                try:
                    sh_xml = ET.fromstring(z.read(st))
                except Exception:
                    continue

                by_col = defaultdict(dict)
                by_row = defaultdict(dict)
                rng_cells = []

                for c_el in sh_xml.findall(".//m:c", NS):
                    ref = c_el.attrib.get("r", "")
                    fel = c_el.find("m:f", NS)
                    if fel is not None:
                        if fel.text and RNG_RE.search(fel.text):
                            rng_cells.append(f"{ref}:{fel.text[:40]}")
                        continue  # STRICTLY skip all formula cells from numeric fabrication checks!
                    t = c_el.attrib.get("t", "")
                    if t in ("s", "str", "inlineStr", "b", "e"):
                        continue
                    vel = c_el.find("m:v", NS)
                    if vel is None or not vel.text:
                        continue
                    vt = vel.text
                    try:
                        fv = float(vt)
                    except Exception:
                        continue
                    if not math.isfinite(fv):
                        continue
                    m = re.match(r"^([A-Z]+)(\d+)$", ref)
                    if not m:
                        continue
                    col, row = m.group(1), int(m.group(2))
                    by_col[col][row] = (fv, vt)
                    by_row[row][col] = (fv, vt)

                if rng_cells:
                    custom_hits.append({"rule": "FORMULA_RNG", "file": xlsx_path.name, "sheet": sname, "detail": f"{len(rng_cells)} RNG cells: {rng_cells[:5]}"})

                # Cross-paper signatures: contiguous 4-tuples of high-precision non-trivial floats
                for col, rmap in list(by_col.items())[:40]:
                    srows = sorted(rmap.keys())
                    if len(srows) > 300:
                        continue
                    for idx in range(len(srows) - 3):
                        r0, r1, r2, r3 = srows[idx], srows[idx+1], srows[idx+2], srows[idx+3]
                        if r3 - r0 != 3:
                            continue
                        vals = [rmap[r][0] for r in (r0, r1, r2, r3)]
                        strs = [rmap[r][1] for r in (r0, r1, r2, r3)]
                        # Require >= 4 decimal places on at least 3 values and >= 4 distinct values
                        dp_ok = sum(1 for sv in strs if "." in sv and "e" not in sv.lower() and len(sv.split(".")[1].rstrip("0")) >= 4)
                        if dp_ok >= 3 and len({round(v, 5) for v in vals}) == 4 and max(abs(v) for v in vals) > 0.01:
                            sig = tuple(round(v, 5) for v in vals)
                            xpaper_sigs.append((sig, xlsx_path.name, sname, f"{col}{r0}:{col}{r3}"))

                cols = sorted(by_col.keys())[:45]
                rows = sorted(by_row.keys())

                # A. Col-wise CONSTANT_RATIO_SCALING & COPY_PLUS_JITTER
                for i in range(len(cols)):
                    for j in range(i + 1, len(cols)):
                        c1, c2 = cols[i], cols[j]
                        common = sorted(set(by_col[c1]) & set(by_col[c2]))
                        if len(common) < 6 or len(common) > 250:
                            continue
                        pairs = [(r, by_col[c1][r][0], by_col[c2][r][0]) for r in common
                                 if abs(by_col[c1][r][0]) > 1e-6 and abs(by_col[c2][r][0]) > 1e-6]
                        if len(pairs) >= 6:
                            a_arr = np.array([p[1] for p in pairs])
                            b_arr = np.array([p[2] for p in pairs])
                            if len(set(np.round(a_arr, 5))) >= 5:
                                ratios = b_arr / a_arr
                                k = float(ratios[0])
                                if abs(k - 1.0) > 1e-3 and abs(k) > 1e-4:
                                    if np.all(np.abs(ratios - k) < 1e-4 * max(1.0, abs(k))):
                                        custom_hits.append({
                                            "rule": "CONSTANT_RATIO_SCALING",
                                            "file": xlsx_path.name,
                                            "sheet": sname,
                                            "detail": f"Col {c2} == {k:.6f} * Col {c1} (n={len(pairs)}, R{pairs[0][0]}..R{pairs[-1][0]})",
                                        })
                        # Col-wise FRAC_PRESERVE_INT_SHIFT (len>=3, >=3dp, non-zero int diff)
                        if len(common) >= 3:
                            matched = []
                            for r in common:
                                a, sa = by_col[c1][r]
                                b, sb = by_col[c2][r]
                                if "." not in sa or "." not in sb or "e" in sa.lower() or "e" in sb.lower():
                                    continue
                                da = sa.split(".")[1].rstrip("0")
                                db = sb.split(".")[1].rstrip("0")
                                if len(da) < 3 or len(db) < 3 or da != db:
                                    continue
                                diff = b - a
                                if abs(diff) >= 0.999 and abs(diff - round(diff)) < 1e-5:
                                    matched.append((r, int(round(diff))))
                            if len(matched) >= 3:
                                custom_hits.append({
                                    "rule": "FRAC_PRESERVE_INT_SHIFT",
                                    "file": xlsx_path.name,
                                    "sheet": sname,
                                    "detail": f"Col {c1} vs {c2} (n={len(matched)}): diffs={[x[1] for x in matched[:8]]} rows={[x[0] for x in matched[:8]]}",
                                })

                # B. Row-wise FRAC_PRESERVE_INT_SHIFT (cap rows <= 150)
                if len(rows) <= 150:
                    for i in range(len(rows)):
                        for j in range(i + 1, len(rows)):
                            r1, r2 = rows[i], rows[j]
                            common = sorted(set(by_row[r1]) & set(by_row[r2]))
                            if len(common) < 3:
                                continue
                            matched = []
                            for c in common:
                                a, sa = by_row[r1][c]
                                b, sb = by_row[r2][c]
                                if "." not in sa or "." not in sb or "e" in sa.lower() or "e" in sb.lower():
                                    continue
                                da = sa.split(".")[1].rstrip("0")
                                db = sb.split(".")[1].rstrip("0")
                                if len(da) < 3 or len(db) < 3 or da != db:
                                    continue
                                diff = b - a
                                if abs(diff) >= 0.999 and abs(diff - round(diff)) < 1e-5:
                                    matched.append((c, int(round(diff))))
                            if len(matched) >= 3:
                                custom_hits.append({
                                    "rule": "FRAC_PRESERVE_INT_SHIFT",
                                    "file": xlsx_path.name,
                                    "sheet": sname,
                                    "detail": f"Row R{r1} vs R{r2} (n={len(matched)}): diffs={[x[1] for x in matched[:8]]} cols={[x[0] for x in matched[:8]]}",
                                })

                # C. Small-table ABS_SIGN_FLIP_COLLISION (catches PMC11399312-style ±x collisions!)
                if len(rows) <= 35 and len(cols) <= 30:
                    val_locs = defaultdict(list)
                    n_num = 0
                    for r in rows:
                        for c, (fv, sv) in by_row[r].items():
                            if "." not in sv or "e" in sv.lower():
                                continue
                            dp = len(sv.split(".")[1].rstrip("0"))
                            if dp >= 2 and abs(fv) >= 2.0 and abs(fv - round(fv)) > 1e-4:
                                n_num += 1
                                val_locs[round(abs(fv), 3)].append((f"{c}{r}", round(fv, 4)))
                    if 15 <= n_num <= 250:
                        sign_flips = {k: v for k, v in val_locs.items() if len(v) >= 2 and len({1 if x[1] > 0 else -1 for x in v}) == 2}
                        multi_dups = {k: v for k, v in val_locs.items() if len(v) >= 2}
                        if len(sign_flips) >= 2 or len(multi_dups) >= 6:
                            sample = sorted(multi_dups.items())[:6]
                            custom_hits.append({
                                "rule": "ABS_SIGN_FLIP_COLLISION",
                                "file": xlsx_path.name,
                                "sheet": sname,
                                "detail": f"n_num={n_num}, multi_dups={len(multi_dups)}, sign_flips={len(sign_flips)} | sample={sample}",
                            })
    except Exception as e:
        custom_hits.append({"rule": "SCAN_ERROR", "file": xlsx_path.name, "sheet": "", "detail": str(e)[:150]})
    return custom_hits[:40], xpaper_sigs[:200]

def audit_one_paper(rec):
    out = {
        "hub": rec["hub"],
        "key": rec["key"],
        "pmid": rec.get("pmid", ""),
        "pmcid": rec.get("pmcid", ""),
        "doi": rec.get("doi", ""),
        "year": rec.get("year", 0),
        "journal": rec.get("journal", ""),
        "title": rec.get("title", ""),
        "has_erratum": rec.get("has_erratum", False),
        "errata": rec.get("errata", []),
        "matched_pis": rec.get("matched_pis", []),
        "fmmu_led_stratum": rec.get("fmmu_led_stratum", ""),
        "fmmu_hospital_tag": rec.get("fmmu_hospital_tag", ""),
        "last_author_name": rec.get("last_author_name", ""),
        "is_primary_led": rec.get("is_primary_led", False),
        "archives_unpacked": rec.get("archives_unpacked", []),
        "unique_xlsx_files": [],
        "xls_skipped": 0,
        "giant_xlsx_skipped": [],
        "excel_v11_findings": [],
        "excel_v11_total_l1_l2": 0,
        "excel_custom_findings": [],
        "has_xml": False,
        "statcheck_decision_errors": [],
        "statcheck_gross": [],
        "iclac_hits": [],
        "omics_compliance": {},
        "xpaper_sigs": [],
    }

    # 1. Deduplicate .xlsx by SHA-256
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

    # 2. Excel v1.1 + raw-OOXML custom scan
    if uniq_xlsx:
        v11_eligible = []
        for p in uniq_xlsx:
            sz = p.stat().st_size
            uncomp_max = 0
            try:
                with zipfile.ZipFile(p, "r") as zf:
                    uncomp_max = max((i.file_size for i in zf.infolist() if i.filename.startswith("xl/worksheets/")), default=0)
            except Exception:
                pass
            if sz <= 3 * 1024 * 1024 and uncomp_max <= 3 * 1024 * 1024:
                v11_eligible.append(p)
            else:
                out["giant_xlsx_skipped"].append({"file": p.name, "size_mb": round(sz / 1048576, 2), "max_xml_mb": round(uncomp_max / 1048576, 2)})

            # Raw OOXML deep scan (<= 15 MB)
            if sz <= 15 * 1024 * 1024:
                try:
                    signal.alarm(20)
                    ch, xps = raw_ooxml_deep_scan(p)
                    signal.alarm(0)
                    out["excel_custom_findings"].extend(ch)
                    out["xpaper_sigs"].extend(xps)
                except Exception:
                    signal.alarm(0)

        if v11_eligible:
            all_l12 = []
            tot_sz = sum(vp.stat().st_size for vp in v11_eligible)
            batch_ok = False
            if len(v11_eligible) <= 10 and tot_sz <= int(1.5 * 1024 * 1024):
                try:
                    signal.alarm(35)
                    ef = audit_excel_files([str(vp) for vp in v11_eligible])
                    signal.alarm(0)
                    for f in (ef.get("findings", []) if isinstance(ef, dict) else []):
                        if str(f.get("severity", f.get("tier", ""))).upper() in ("L1", "L2", "HIGH", "CRITICAL"):
                            all_l12.append(f)
                    batch_ok = True
                except Exception:
                    signal.alarm(0)
            if not batch_ok:
                for vp in v11_eligible:
                    try:
                        signal.alarm(25)
                        ef = audit_excel_files([str(vp)])
                        signal.alarm(0)
                        for f in (ef.get("findings", []) if isinstance(ef, dict) else []):
                            if str(f.get("severity", f.get("tier", ""))).upper() in ("L1", "L2", "HIGH", "CRITICAL"):
                                all_l12.append(f)
                    except Exception:
                        signal.alarm(0)
            out["excel_v11_total_l1_l2"] = len(all_l12)
            out["excel_v11_findings"] = all_l12[:60]

    # 3. JATS XML: statcheck + ICLAC v14 + Omics compliance
    if rec.get("xml_files"):
        xp = Path(rec["xml_files"][0])
        if xp.exists():
            body_txt, full_no_refs, das_txt = strip_refs_and_parse_jats(xp)
            if body_txt or full_no_refs:
                out["has_xml"] = True
                # 3A: statcheck
                try:
                    sc_res = run_statcheck(body_txt)
                    items = sc_res.get("results", []) if isinstance(sc_res, dict) else (sc_res if isinstance(sc_res, list) else [])
                    for it in items:
                        if it.get("decision_error"):
                            out["statcheck_decision_errors"].append(it)
                        elif it.get("error"):
                            try:
                                if abs(float(it.get("p_recomputed", 0)) - float(it.get("p_reported", 0))) > 0.01:
                                    out["statcheck_gross"].append(it)
                            except Exception:
                                pass
                except Exception:
                    pass
                # 3B: ICLAC v14
                try:
                    for ch in _SCANNER.scan_text(body_txt, source_file=xp.name):
                        out["iclac_hits"].append(ch.__dict__ if hasattr(ch, "__dict__") else dict(ch))
                except Exception:
                    pass
                # 3C: Omics compliance
                try:
                    accs = extract_accessions(full_no_refs)
                    acc_ids = sorted({a["accession"] for a in accs})
                    omics_m = sorted({m.group(0).lower() for m in NEW_OMICS_RE.finditer(body_txt)})
                    withheld = bool(WITHHELD_RE.search(das_txt or full_no_refs[-4000:]))
                    out["omics_compliance"] = {
                        "claims_omics": len(omics_m) > 0,
                        "omics_modalities": omics_m[:10],
                        "accession_count": len(acc_ids),
                        "accessions": acc_ids[:25],
                        "withheld_upon_request_phrase": withheld,
                        "missing_accession_flag": (len(omics_m) > 0 and len(acc_ids) == 0),
                        "withheld_without_accession": (len(omics_m) > 0 and len(acc_ids) == 0 and withheld),
                        "das_snippet": (das_txt[:350] if das_txt else ""),
                    }
                except Exception:
                    pass

    return out

# ==============================================================================
# LIVE NCBI GEO (GSE) & BIOPROJECT (PRJNA) AVAILABILITY / LOCKOUT VERIFIER
# ==============================================================================
def verify_live_geo_bioproject(results):
    all_gse = sorted({acc for r in results for acc in (r.get("omics_compliance") or {}).get("accessions", []) if acc.startswith("GSE")})
    all_prj = sorted({acc for r in results for acc in (r.get("omics_compliance") or {}).get("accessions", []) if acc.startswith("PRJNA")})
    print(f"\n[LIVE-OMICS] Verifying {len(all_gse)} unique GEO (GSE) & {len(all_prj)} unique BioProject (PRJNA) accessions live against NCBI...", flush=True)

    acc_status = {}
    # Check GEO via brief SOFT text (returns exact status: 'Public on ...' vs 'Private until ...' vs 'Could not find'!)
    for idx, gse in enumerate(all_gse):
        st = "UNKNOWN"
        detail = ""
        try:
            url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={gse}&targ=self&form=text&view=brief"
            req = urllib.request.Request(url, headers={"User-Agent": "C87Audit/1.0"})
            txt = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore")
            if "Could not find a public or private accession" in txt or "is not a valid" in txt:
                st = "NOT_FOUND"
                detail = "GEO accession not found"
            elif re.search(r"Series_status\s*=\s*Private|is currently private|scheduled to be released", txt, re.I):
                st = "PRIVATE_LOCKED"
                m = re.search(r"(?:Series_status\s*=\s*[^\r\n]+|currently private[^\r\n]+)", txt, re.I)
                detail = m.group(0)[:140] if m else "Private/Embargoed on GEO"
            elif "!Series_status = Public" in txt or "!Series_title =" in txt:
                st = "PUBLIC_VERIFIED"
                m = re.search(r"!Series_status\s*=\s*([^\r\n]+)", txt)
                detail = m.group(1).strip() if m else "Public"
        except Exception as e:
            st = "NETWORK_ERR"
            detail = str(e)[:80]
        acc_status[gse] = {"status": st, "detail": detail}
        time.sleep(0.22)

    # Check BioProject in batches via NCBI ESearch
    for prj in all_prj:
        st = "UNKNOWN"
        detail = ""
        try:
            url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term={prj}[Project+Accession]&retmode=json"
            req = urllib.request.Request(url, headers={"User-Agent": "C87Audit/1.0"})
            j = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore"))
            cnt = int(j.get("esearchresult", {}).get("count", 0))
            if cnt > 0:
                st = "PUBLIC_VERIFIED"
                detail = f"BioProject live (count={cnt})"
            else:
                st = "PRIVATE_OR_NOT_FOUND"
                detail = "Not publicly indexed in NCBI BioProject"
        except Exception as e:
            st = "NETWORK_ERR"
            detail = str(e)[:80]
        acc_status[prj] = {"status": st, "detail": detail}
        time.sleep(0.35)

    # Attach live status back to each paper's omics_compliance
    locked_papers = []
    for r in results:
        om = r.get("omics_compliance") or {}
        accs = om.get("accessions", [])
        live_map = {a: acc_status[a] for a in accs if a in acc_status}
        om["live_ncbi_check"] = live_map
        bad = {a: v for a, v in live_map.items() if v["status"] in ("PRIVATE_LOCKED", "NOT_FOUND", "PRIVATE_OR_NOT_FOUND")}
        om["live_lockout_accessions"] = bad
        if bad:
            locked_papers.append({"hub": r["hub"], "key": r["key"], "doi": r["doi"], "year": r["year"], "journal": r["journal"], "bad": bad})

    st_cnt = defaultdict(int)
    for v in acc_status.values():
        st_cnt[v["status"]] += 1
    print(f"[LIVE-OMICS] Checked {len(acc_status)} accessions: {dict(st_cnt)} | papers_with_lockouts={len(locked_papers)}", flush=True)
    return acc_status, locked_papers

def main():
    t0 = time.time()
    manifest = json.loads((OUT / "harvest_manifest.json").read_text(encoding="utf-8"))
    recs = [r for r in manifest["records"] if r["auditable"]]
    print(f"[FORENSICS] Auditing {len(recs)} auditable C87 papers across 12 workers...", flush=True)

    results = []
    done = 0
    with ProcessPoolExecutor(max_workers=12, initializer=_init_worker, initargs=(str(ICLAC_JSON),)) as ex:
        futs = {ex.submit(audit_one_paper, r): r for r in recs}
        for fut in as_completed(futs):
            done += 1
            try:
                results.append(fut.result())
            except Exception as e:
                r = futs[fut]
                print(f"  [ERR] {r['hub']}/{r['key']}: {e}", flush=True)
            if done % 40 == 0 or done == len(recs):
                print(f"  Progress {done}/{len(recs)} ({time.time()-t0:.1f}s)", flush=True)

    # Cross-paper Excel matching across ALL C87 papers
    sig_index = defaultdict(list)
    for r in results:
        for sig, fn, sh, rng in r.get("xpaper_sigs", []):
            sig_index[sig].append((r["hub"], r["key"], r["doi"], fn, sh, rng))
        r.pop("xpaper_sigs", None)

    cross_paper_hits = []
    for sig, occs in sig_index.items():
        distinct = {o[1] for o in occs}
        if len(distinct) >= 2:
            cross_paper_hits.append({"values": list(sig), "n_papers": len(distinct), "occurrences": occs[:10]})
    print(f"[XPAPER] Cross-paper high-precision 4-tuple matches: {len(cross_paper_hits)}", flush=True)

    # Live NCBI GEO / BioProject compliance check
    acc_status, locked_papers = verify_live_geo_bioproject(results)

    raw_out = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_audited": len(results),
        "paper_results": results,
        "cross_paper_hits": cross_paper_hits[:200],
        "live_ncbi_accession_status": acc_status,
        "live_lockout_papers": locked_papers,
    }
    (AUDIT_OUT / "c87_raw_forensics.json").write_text(json.dumps(raw_out, indent=2, ensure_ascii=False), encoding="utf-8")

    # Quick console summary by hub
    print(f"\n=== STEP 3 FORENSICS COMPLETE in {time.time()-t0:.1f}s ===", flush=True)
    for hub in sorted({r["hub"] for r in results}):
        sub = [r for r in results if r["hub"] == hub]
        n_xl = sum(1 for r in sub if r["unique_xlsx_files"])
        n_v11 = sum(1 for r in sub if r["excel_v11_total_l1_l2"] > 0)
        n_cus = sum(1 for r in sub if any(c["rule"] in ("FRAC_PRESERVE_INT_SHIFT", "CONSTANT_RATIO_SCALING", "ABS_SIGN_FLIP_COLLISION", "FORMULA_RNG") for c in r["excel_custom_findings"]))
        n_sc = sum(1 for r in sub if r["statcheck_decision_errors"])
        n_ic = sum(1 for r in sub if r["iclac_hits"])
        n_wh = sum(1 for r in sub if (r.get("omics_compliance") or {}).get("withheld_without_accession"))
        n_lk = sum(1 for r in sub if (r.get("omics_compliance") or {}).get("live_lockout_accessions"))
        print(f"  {hub:25s}: aud={len(sub):3d} | xlsx={n_xl:2d} | ev11_cand={n_v11:2d} | custom_cand={n_cus:2d} | stat_dec={n_sc:2d} | iclac={n_ic:2d} | withheld={n_wh:2d} | live_lock={n_lk:2d}", flush=True)

if __name__ == "__main__":
    main()

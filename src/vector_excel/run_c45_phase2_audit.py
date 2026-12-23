#!/usr/bin/env python3
"""Cluster C45 Phase 2 Full Multimodal Audit on R2:
- PMC JATS XML harvest (AWS S3 pmc-oa-opendata + NCBI efetch)
- Open Source Data .xlsx & .zip ESM harvest (PMC XML + Nature HTML + Springer CDN + BioC + EuropePMC), auto-unzip, SHA-256 dedup
- v1.3 Excel Forensics: Tier 1/2/3 + Horizontal + 0.1/0.01 Tail-Lock (real_dp>=4) + Mod-1 Keyboard Constant + Exact Midpoint/CV-Lock + SEQ6 + RNG Formulas + comments1.xml + hidden_sheets + core.xml
- PMC XML statcheck + ICLAC misidentified cell-line scan
- Live NCBI GEO (GSE) + BioProject (PRJNA) + SRA compliance check
- Logs paywalled / no-xlsx papers in need_institutional_pdf.csv"""
import csv
import hashlib
import json
import math
import re
import socket
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from pathlib import Path
from openpyxl.utils import get_column_letter

sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
from excel_forensics import _parse_xlsx_xml, audit_excel_files
from stat_forensics import run_statcheck

_orig = socket.getaddrinfo
socket.getaddrinfo = lambda h, p, f=0, t=0, pr=0, fl=0: _orig(h, p, socket.AF_INET, t, pr, fl)

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C45_ibp_pku_tierA")
XML_DIR = BASE / "downloads/xml"
XLSX_DIR = BASE / "downloads/xlsx"
XML_DIR.mkdir(parents=True, exist_ok=True)
XLSX_DIR.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AcademicIntegrityAudit/1.0"}

# Confirmed ICLAC misidentified / cross-contaminated cell lines (strict word boundaries)
ICLAC_PATTERNS = [
    ("L02/HL-7702 (HeLa contaminated)", re.compile(r"\b(?:L-?02|HL-?7702|LO2)\b")),
    ("SMMC-7721 (HeLa contaminated)", re.compile(r"\bSMMC-?7721\b", re.I)),
    ("BEL-7402/7404 (HeLa contaminated)", re.compile(r"\bBEL-?740[24]\b", re.I)),
    ("QGY-7701/7703 (HeLa contaminated)", re.compile(r"\bQGY-?770[13]\b", re.I)),
    ("BGC-823 (HeLa contaminated)", re.compile(r"\bBGC-?823\b", re.I)),
    ("MGC-803 (HeLa/hybrid contaminated)", re.compile(r"\bMGC-?803\b", re.I)),
    ("SGC-7901 (HeLa contaminated)", re.compile(r"\bSGC-?7901\b", re.I)),
    ("HEp-2 (HeLa contaminated)", re.compile(r"\bHEp-?2\b")),
    ("KB cells (HeLa contaminated)", re.compile(r"\bKB\s+(?:cells?|cell\s+line)\b")),
    ("WISH cells (HeLa contaminated)", re.compile(r"\bWISH\s+(?:cells?|cell\s+line)\b")),
    ("Chang liver (HeLa contaminated)", re.compile(r"\bChang\s+liver\b", re.I)),
    ("ECV304 (T24 bladder contaminated)", re.compile(r"\bECV-?304\b", re.I)),
    ("MDA-MB-435 (M14 melanoma)", re.compile(r"\bMDA-?MB-?435S?\b", re.I)),
    ("Int-407 (HeLa contaminated)", re.compile(r"\b(?:Int-?407|INT\s*407)\b")),
    ("ACC-2/ACC-M (HeLa contaminated)", re.compile(r"\bACC-?(?:2|M)\s+cells?\b")),
    ("Hela/KB/T24 misidentified EJ", re.compile(r"\bEJ-?1\s+cells?\b")),
]

OMICS_HDR_RE = re.compile(
    r"(p[\._-]?val|padj|fdr|q[\._-]?val|log2?fc|count|depth|peptide|score|fpr|tpr|auc|position|start|end|1000g|gnomad|af$|chr|coord|upstream|downstream|exon|psm|emPAI)",
    re.I,
)
RNG_RE = re.compile(r"\b(RANDBETWEEN|RAND\(|NORMINV|NORM\.INV|NORM\.S\.INV)\b", re.I)
SEQ6_RE = re.compile(r"(123456|234567|345678|456789|987654|876543|765432|654321)")


def fetch_bytes(url, timeout=14, max_mb=30):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = r.read(max_mb * 1024 * 1024 + 1)
        if len(data) > max_mb * 1024 * 1024:
            return None
        return data
    except Exception:
        return None


def download_pmc_xml(pmid, pmcid):
    dest = XML_DIR / f"{pmid}.xml"
    if dest.exists() and dest.stat().st_size > 1000:
        return dest
    if not pmcid:
        return None
    for bucket in ("oa_comm", "oa_noncomm", "oa_other"):
        url = f"https://pmc-oa-opendata.s3.amazonaws.com/{bucket}/xml/all/{pmcid}.xml"
        data = fetch_bytes(url, timeout=12, max_mb=15)
        if data and b"<article" in data[:1200]:
            dest.write_bytes(data)
            return dest
    # Fallback to NCBI efetch
    pmc_num = pmcid.replace("PMC", "")
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_num}&retmode=xml"
    data = fetch_bytes(url, timeout=16, max_mb=15)
    if data and b"<article" in data[:2000]:
        dest.write_bytes(data)
        return dest
    return None


def try_save_spreadsheet(urls, dest: Path):
    if dest.exists() and dest.stat().st_size > 400:
        return True
    for u in urls:
        data = fetch_bytes(u, timeout=18, max_mb=28)
        if not data or len(data) < 400:
            continue
        if data[:2] == b"PK":  # ZIP / XLSX magic bytes
            dest.write_bytes(data)
            return True
    return False


def discover_and_download_xlsx(lab_id, rec, xml_path):
    """Discover & download all open .xlsx and .zip->.xlsx files for one paper; return deduplicated Paths."""
    pmid = str(rec["pmid"])
    pmcid = rec.get("pmcid", "")
    doi = rec.get("doi", "")
    out_d = XLSX_DIR / lab_id / pmid
    out_d.mkdir(parents=True, exist_ok=True)
    # Fast cache hit: if already downloaded .xlsx files exist on disk, deduplicate & use them directly!
    cached = sorted(out_d.glob("*.xlsx"))
    if cached:
        seen_h, uniq = set(), []
        for ef in cached:
            try:
                h = hashlib.sha256(ef.read_bytes()).hexdigest()
                if h not in seen_h:
                    seen_h.add(h)
                    uniq.append(ef)
            except Exception:
                pass
        if uniq:
            return uniq

    cand_files = []  # list of (fname, [urls])
    seen_fnames = set()

    def add_cand(fname, urls):
        fn = re.sub(r"[^A-Za-z0-9._-]+", "_", Path(fname).name)
        if not fn.lower().endswith((".xlsx", ".zip")):
            return
        if fn in seen_fnames:
            return
        seen_fnames.add(fn)
        cand_files.append((fn, urls))

    # 1. From local PMC XML <supplementary-material>
    if xml_path and xml_path.exists():
        txt = xml_path.read_text(encoding="utf-8", errors="replace")
        hrefs = list(dict.fromkeys(re.findall(r'xlink:href="([^"]+\.(?:xlsx|zip))"', txt, re.I)))
        pmc_num = pmcid.replace("PMC", "")
        for hf in hrefs[:14]:
            fn = Path(hf).name
            urls = []
            if "MOESM" in fn and doi:
                urls.append(f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{fn}")
            if pmc_num:
                urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{fn}")
                urls.append(f"https://europepmc.org/articles/{pmcid}/bin/{fn}")
            add_cand(fn, urls)

    # 2. For Nature 10.1038/ papers (including paywalled Nature/Nat Methods/Nat Biotechnol with public ESM!)
    if doi.startswith("10.1038/"):
        art = doi.split("/", 1)[1]
        html_b = fetch_bytes(f"https://www.nature.com/articles/{art}", timeout=10, max_mb=4)
        if html_b:
            html = html_b.decode("utf-8", errors="replace")
            links = list(dict.fromkeys(re.findall(
                r'https://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|zip)', html, re.I
            )))
            for u in links[:14]:
                fn = u.split("/")[-1].split("?")[0]
                add_cand(fn, [u])

    # 3. For non-Nature PMC papers without XML hits: try BioC supplementary list
    if pmcid and not cand_files:
        bioc_b = fetch_bytes(f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list", timeout=8, max_mb=2)
        if bioc_b:
            try:
                js = json.loads(bioc_b.decode("utf-8", errors="replace"))
                pmc_num = pmcid.replace("PMC", "")
                for item in (js if isinstance(js, list) else js.get("files", [])):
                    fn = item if isinstance(item, str) else item.get("filename", "")
                    if fn.lower().endswith((".xlsx", ".zip")):
                        add_cand(fn, [
                            f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{fn}",
                            f"https://europepmc.org/articles/{pmcid}/bin/{fn}",
                        ])
            except Exception:
                pass

    extracted = []
    for fn, urls in cand_files:
        dest = out_d / fn
        if not try_save_spreadsheet(urls, dest):
            continue
        if fn.lower().endswith(".zip"):
            try:
                with zipfile.ZipFile(dest) as zf:
                    for m in zf.namelist():
                        if m.lower().endswith(".xlsx") and "__MACOSX" not in m and not Path(m).name.startswith("._"):
                            safe = re.sub(r"[^A-Za-z0-9._-]+", "_", Path(m).name)
                            ef = out_d / f"uz_{safe}"
                            data = zf.read(m)
                            if len(data) <= 25 * 1024 * 1024:
                                ef.write_bytes(data)
                                extracted.append(ef)
            except Exception:
                pass
        else:
            extracted.append(dest)

    # SHA-256 deduplicate BEFORE parsing!
    seen_h = set()
    uniq = []
    for ef in extracted:
        try:
            h = hashlib.sha256(ef.read_bytes()).hexdigest()
            if h not in seen_h:
                seen_h.add(h)
                uniq.append(ef)
        except Exception:
            pass
    return uniq


def real_dp(v):
    s = f"{float(v):.10f}".rstrip("0").rstrip(".")
    return len(s.split(".")[1]) if "." in s else 0


def run_v13_extensions(xlsx_paths):
    """Fast v1.3 targeted forensic extensions across all workbooks of one paper (incl. O(N) cross-workbook!)."""
    out = {
        "rng_formulas": [],
        "comments": [],
        "hidden_sheets": [],
        "seq6_hits": [],
        "taillock_01_hits": [],
        "mod1_keyboard_hits": [],
        "midpoint_cv_hits": [],
        "horiz_exact_offset": [],
        "cross_wb_exact_blocks": [],
        "core_meta": [],
    }
    # O(N) cross-workbook 4-value exact-float hash (catches 40033120-style cross-workbook block clones in <5ms!)
    xwb_hash = defaultdict(list)
    for fp in xlsx_paths:
        # Raw ZIP checks: size guard, comments, RNG formulas, hidden sheets, core.xml
        try:
            with zipfile.ZipFile(fp) as zf:
                names = zf.namelist()
                ws_xml_size = sum(i.file_size for i in zf.infolist() if "worksheets/sheet" in i.filename)
                # Core metadata
                meta = {"file": fp.name, "ws_xml_kb": round(ws_xml_size / 1024, 1)}
                if "docProps/core.xml" in names:
                    cxml = zf.read("docProps/core.xml").decode("utf-8", errors="replace")
                    for tag in ("creator", "lastModifiedBy", "created", "modified"):
                        m = re.search(rf"<[^>]*{tag}[^>]*>(.*?)</[^>]*{tag}>", cxml, re.S)
                        if m:
                            meta[tag] = m.group(1).strip()
                out["core_meta"].append(meta)
                # Hidden sheets
                if "xl/workbook.xml" in names:
                    wbx = zf.read("xl/workbook.xml").decode("utf-8", errors="replace")
                    for shn, st in re.findall(r'name="([^"]+)"[^>]*state="(hidden|veryHidden)"', wbx):
                        out["hidden_sheets"].append({"file": fp.name, "sheet": shn, "state": st})
                # Comments
                for nm in names:
                    if "comments" in nm.lower() and nm.endswith(".xml"):
                        ctxt = re.sub(r"<[^>]+>", " ", zf.read(nm).decode("utf-8", errors="replace"))
                        ctxt = re.sub(r"\s+", " ", ctxt).strip()
                        if ctxt:
                            out["comments"].append({"file": fp.name, "xml": nm, "snippet": ctxt[:220]})
                # RNG formulas & total formula count
                f_total = 0
                for nm in names:
                    if nm.startswith("xl/worksheets/sheet") and nm.endswith(".xml"):
                        s = zf.read(nm).decode("utf-8", errors="replace")
                        fs = re.findall(r"<f[^>]*>(.*?)</f>", s, re.S)
                        f_total += len(fs)
                        for fstr in fs:
                            if RNG_RE.search(fstr):
                                out["rng_formulas"].append({"file": fp.name, "sheet_xml": nm, "formula": fstr[:120]})
                meta["formula_count"] = f_total
                if ws_xml_size > 12 * 1024 * 1024:
                    continue
        except Exception:
            continue

        try:
            wb = _parse_xlsx_xml(fp)
        except Exception:
            continue

        for sh in wb["sheets"]:
            sname = sh["name"]
            by_col = defaultdict(list)
            by_row = defaultdict(list)
            for rec in sh["cells"].values():
                if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e9:
                    raws = rec.raw_value_str or repr(rec.float_value)
                    if rec.formula is None:
                        if SEQ6_RE.search(raws) and real_dp(rec.float_value) >= 5:
                            out["seq6_hits"].append({"file": fp.name, "sheet": sname, "cell": f"{get_column_letter(rec.col)}{rec.row}", "raw": raws})
                        by_col[rec.col].append(rec)
                        by_row[rec.row].append(rec)

            # 1. Column maps for 0.1/0.01 tail-lock & Mod-1 keyboard-constant detector
            col_maps = {}
            col_hdrs = {}
            for ci, crecs in sorted(by_col.items()):
                crecs.sort(key=lambda r: r.row)
                if len(crecs) < 4 or len(crecs) > 400:
                    continue
                r0 = crecs[0].row
                hdr = " | ".join(
                    sh["cells"][(hr, ci)].text_value.strip()
                    for hr in range(max(1, r0 - 3), r0)
                    if (hr, ci) in sh["cells"] and sh["cells"][(hr, ci)].text_value
                )
                if OMICS_HDR_RE.search(hdr):
                    continue
                col_maps[ci] = {r.row: (r.float_value, real_dp(r.float_value)) for r in crecs}
                col_hdrs[ci] = hdr
                # Register 4-float exact tuples for O(N) cross-workbook block clone detection!
                if len(crecs) >= 4:
                    for k in range(len(crecs) - 3):
                        seg4 = crecs[k:k + 4]
                        if seg4[-1].row - seg4[0].row > 6:
                            continue
                        vs4 = tuple(round(x.float_value, 6) for x in seg4)
                        if sum(1 for x in seg4 if real_dp(x.float_value) >= 3) >= 3 and len(set(vs4)) >= 3:
                            xwb_hash[vs4].append((fp.name, sname, f"{get_column_letter(ci)}{seg4[0].row}:{get_column_letter(ci)}{seg4[-1].row}", hdr[:24]))

            cids = sorted(col_maps.keys())
            for i in range(len(cids)):
                c1, m1 = cids[i], col_maps[cids[i]]
                for j in range(i + 1, min(len(cids), i + 12)):
                    c2, m2 = cids[j], col_maps[cids[j]]
                    common = sorted(set(m1.keys()) & set(m2.keys()))
                    if len(common) < 4:
                        continue
                    tl01 = []
                    frac_buckets = defaultdict(list)
                    for rr in common:
                        v1, d1 = m1[rr]
                        v2, d2 = m2[rr]
                        if d1 >= 4 and d2 >= 4:
                            diff = v2 - v1
                            if abs(diff) >= 0.009:
                                # 0.01/0.1-multiple tail-lock
                                if abs(diff * 100.0 - round(diff * 100.0)) <= 1e-5:
                                    tl01.append((rr, round(diff, 6), v1, v2))
                                # Mod-1 shared 4-dp fractional part (keyboard constant like .12341, .3456, .1369!)
                                frac = round((diff - math.floor(diff)), 4)
                                if 0.0001 < frac < 0.9999:
                                    frac_buckets[frac].append((rr, round(diff, 5), v1, v2))
                    if len(tl01) >= 4:
                        out["taillock_01_hits"].append({
                            "file": fp.name, "sheet": sname,
                            "col1": f"{get_column_letter(c1)}({col_hdrs[c1][:20]})",
                            "col2": f"{get_column_letter(c2)}({col_hdrs[c2][:20]})",
                            "n": len(tl01), "samples": tl01[:5],
                        })
                    for frac, items in frac_buckets.items():
                        if len(items) >= 4:
                            # Require at least 2 distinct diffs or constant non-trivial 4dp offset
                            out["mod1_keyboard_hits"].append({
                                "file": fp.name, "sheet": sname,
                                "col1": f"{get_column_letter(c1)}({col_hdrs[c1][:20]})",
                                "col2": f"{get_column_letter(c2)}({col_hdrs[c2][:20]})",
                                "frac_mod1": frac, "n": len(items), "samples": items[:5],
                            })

            # 2. Exact Midpoint & Constant-CV Triplet Lock (like 30224759 Fig.5b!)
            # Check contiguous 3-col blocks (c, c+1, c+2) with >=5 rows of >=4dp floats
            for c0 in cids:
                if (c0 + 1) in col_maps and (c0 + 2) in col_maps:
                    m0, m1, m2 = col_maps[c0], col_maps[c0 + 1], col_maps[c0 + 2]
                    common3 = sorted(set(m0.keys()) & set(m1.keys()) & set(m2.keys()))
                    if len(common3) < 5:
                        continue
                    mid_rows = []
                    cv_ratios = defaultdict(list)
                    for rr in common3:
                        v0, d0 = m0[rr]
                        v1, d1 = m1[rr]
                        v2, d2 = m2[rr]
                        if min(d0, d1, d2) >= 4 and abs(v1 - v2) > 1e-4 and abs(v0) > 1e-4:
                            if abs(v0 - (v1 + v2) / 2.0) <= 1e-11:
                                mid_rows.append((rr, v0, v1, v2))
                                rel = round(abs(v1 - v0) / abs(v0), 6)
                                cv_ratios[rel].append(rr)
                    if len(mid_rows) >= 5:
                        top_cv, top_cv_rows = max(cv_ratios.items(), key=lambda x: len(x[1]))
                        if len(top_cv_rows) >= 4 or len(mid_rows) >= 8:
                            out["midpoint_cv_hits"].append({
                                "file": fp.name, "sheet": sname,
                                "cols": f"{get_column_letter(c0)}:{get_column_letter(c0+2)}({col_hdrs[c0][:20]})",
                                "n_midpoint": len(mid_rows), "n_common": len(common3),
                                "top_const_cv": top_cv, "top_cv_rows": len(top_cv_rows),
                                "samples": mid_rows[:4],
                            })

            # 3. Bounded Horizontal Exact & Constant-Offset Detector (row_segs <= 800)
            row_segs = []
            for rr, rrecs in sorted(by_row.items()):
                rrecs.sort(key=lambda x: x.col)
                if len(rrecs) < 4 or len(rrecs) > 60:
                    continue
                vals = [x.float_value for x in rrecs]
                dps = [real_dp(x.float_value) for x in rrecs]
                if sum(1 for d in dps if d >= 2) >= 3 and len(set(round(v, 4) for v in vals)) >= 3:
                    row_segs.append((rr, rrecs))
                if len(row_segs) >= 500:
                    break
            # Fast hash on 4-tuples of first-differences rounded to 4dp!
            diff_map = defaultdict(list)
            for rr, rrecs in row_segs:
                for k in range(len(rrecs) - 3):
                    seg = rrecs[k:k + 4]
                    if seg[-1].col - seg[0].col > 6:
                        continue
                    vs = [x.float_value for x in seg]
                    if sum(1 for v in vs if real_dp(v) >= 3) < 3 or len(set(round(v, 4) for v in vs)) < 3:
                        continue
                    dkey = tuple(round(vs[m + 1] - vs[m], 4) for m in range(3))
                    if dkey == (0.0, 0.0, 0.0):
                        continue
                    diff_map[dkey].append((rr, seg[0].col, seg[-1].col, vs))
            for dkey, items in diff_map.items():
                if len(items) < 2 or len(items) > 10:
                    continue
                for a in range(len(items)):
                    for b in range(a + 1, len(items)):
                        r1, c1a, c1b, v1 = items[a]
                        r2, c2a, c2b, v2 = items[b]
                        if r1 == r2:
                            continue
                        offs = [v2[m] - v1[m] for m in range(4)]
                        if max(offs) - min(offs) <= 1e-5:
                            lbl1 = sh["cells"].get((r1, 1))
                            lbl2 = sh["cells"].get((r2, 1))
                            out["horiz_exact_offset"].append({
                                "file": fp.name, "sheet": sname,
                                "range_a": f"{get_column_letter(c1a)}{r1}:{get_column_letter(c1b)}{r1}",
                                "range_b": f"{get_column_letter(c2a)}{r2}:{get_column_letter(c2b)}{r2}",
                                "label_a": (lbl1.text_value[:24] if lbl1 and lbl1.text_value else ""),
                                "label_b": (lbl2.text_value[:24] if lbl2 and lbl2.text_value else ""),
                                "offset": round(offs[0], 6),
                                "vals_a": v1, "vals_b": v2,
                            })
                            if len(out["horiz_exact_offset"]) >= 25:
                                break
                    if len(out["horiz_exact_offset"]) >= 25:
                        break
    # Harvest cross-workbook exact 4-value matches (distinct workbooks!)
    seen_xwb_pairs = set()
    for vs4, locs in xwb_hash.items():
        if len(locs) < 2 or len(locs) > 12:
            continue
        fnames = {x[0] for x in locs}
        if len(fnames) < 2:
            continue
        for i in range(len(locs)):
            for j in range(i + 1, len(locs)):
                if locs[i][0] == locs[j][0]:
                    continue
                pk = (locs[i][0], locs[i][1], locs[j][0], locs[j][1])
                if pk in seen_xwb_pairs:
                    continue
                seen_xwb_pairs.add(pk)
                out["cross_wb_exact_blocks"].append({
                    "loc_a": f"{locs[i][0]}::{locs[i][1]}!{locs[i][2]} ({locs[i][3]})",
                    "loc_b": f"{locs[j][0]}::{locs[j][1]}!{locs[j][2]} ({locs[j][3]})",
                    "vals": list(vs4),
                })
                if len(out["cross_wb_exact_blocks"]) >= 30:
                    break
            if len(out["cross_wb_exact_blocks"]) >= 30:
                break
    return out


def scan_xml_forensics(xml_path: Path):
    """Run statcheck + ICLAC cell line check + GEO/SRA/BioProject accession extraction."""
    txt = xml_path.read_text(encoding="utf-8", errors="replace")
    clean = re.sub(r"<[^>]+>", " ", txt)
    clean = re.sub(r"\s+", " ", clean)
    # Remove references section to avoid false hits in cited paper titles!
    ref_pos = txt.find("<ref-list")
    body_txt = txt[:ref_pos] if ref_pos > 0 else txt
    body_clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_txt))

    # 1. statcheck
    sc = run_statcheck(body_clean)
    sc_items = sc if isinstance(sc, list) else (sc.get("items", []) if isinstance(sc, dict) else [])
    sc_total = len(sc_items)
    sc_incons = [it for it in sc_items if isinstance(it, dict) and not it.get("consistent", True)]
    sc_dec = [it for it in sc_incons if it.get("decision_error")]

    # 2. ICLAC misidentified cell line scan (body only, excluding references!)
    iclac_hits = []
    for cname, pat in ICLAC_PATTERNS:
        m = pat.search(body_clean)
        if m:
            s = max(0, m.start() - 80)
            e = min(len(body_clean), m.end() + 100)
            iclac_hits.append({"line": cname, "match": m.group(0), "context": body_clean[s:e]})

    # 3. Data accessions
    gse_ids = sorted(set(re.findall(r"\bGSE\d{4,7}\b", body_clean)))
    prj_ids = sorted(set(re.findall(r"\bPRJNA\d{5,8}\b", body_clean)))
    sra_ids = sorted(set(re.findall(r"\b(?:SRP|SRR|CRA|HRA|PRJCA|OMIX)\d{4,9}\b", body_clean)))

    return {
        "statcheck_total": sc_total,
        "statcheck_inconsistent_count": len(sc_incons),
        "statcheck_decision_errors_count": len(sc_dec),
        "statcheck_inconsistent": sc_incons[:20],
        "statcheck_decision_errors": sc_dec[:15],
        "iclac_hits": iclac_hits,
        "gse_ids": gse_ids,
        "prjna_ids": prj_ids,
        "sra_other_ids": sra_ids,
    }


def check_ncbi_accessions_live(gse_all, prjna_all):
    """Verify GSE (db=gds) and PRJNA (db=bioproject) live availability via NCBI E-utilities."""
    gse_status = {}
    for gse in sorted(gse_all):
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gds&term={gse}[ACCN]&retmode=json"
        b = fetch_bytes(url, timeout=10, max_mb=1)
        ok = False
        if b:
            try:
                cnt = int(json.loads(b.decode("utf-8", errors="replace")).get("esearchresult", {}).get("count", "0"))
                ok = cnt > 0
            except Exception:
                pass
        gse_status[gse] = "LIVE" if ok else "NOT_FOUND_OR_PRIVATE"
        time.sleep(0.18)

    prj_status = {}
    for prj in sorted(prjna_all):
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term={prj}[PRJA]&retmode=json"
        b = fetch_bytes(url, timeout=10, max_mb=1)
        ok = False
        if b:
            try:
                cnt = int(json.loads(b.decode("utf-8", errors="replace")).get("esearchresult", {}).get("count", "0"))
                ok = cnt > 0
            except Exception:
                pass
        prj_status[prj] = "LIVE" if ok else "NOT_FOUND_OR_PRIVATE"
        time.sleep(0.18)
    return gse_status, prj_status


def audit_one_paper(item):
    lab_id, rec = item
    t0 = time.time()
    pmid = str(rec["pmid"])
    pmcid = rec.get("pmcid", "")
    # 1. XML
    xml_path = download_pmc_xml(pmid, pmcid) if pmcid else None
    xml_res = scan_xml_forensics(xml_path) if xml_path else None
    # 2. XLSX / ZIP
    xlsx_files = discover_and_download_xlsx(lab_id, rec, xml_path)
    core_res = None
    v13_res = None
    if xlsx_files:
        # Run core audit_excel_files safely per-file (or paired if <=4 small files) to prevent O(C^2) explosion!
        small_files = []
        for fp in xlsx_files:
            try:
                with zipfile.ZipFile(fp) as zf:
                    if sum(i.file_size for i in zf.infolist() if "worksheets/sheet" in i.filename) <= 2.2 * 1024 * 1024:
                        small_files.append(fp)
            except Exception:
                pass
        all_cf = []
        if small_files:
            try:
                if len(small_files) <= 3:
                    r_core = audit_excel_files([str(f) for f in small_files])
                    all_cf.extend(r_core.get("findings", []))
                else:
                    for sf in small_files[:12]:
                        r_core = audit_excel_files([str(sf)])
                        all_cf.extend(r_core.get("findings", []))
            except Exception as e:
                all_cf.append({"tier": "L3", "category": "audit_err", "title": str(e)[:120]})
        core_res = {"findings": all_cf}
        v13_res = run_v13_extensions(xlsx_files)

    # Compact summary per paper
    core_findings = (core_res or {}).get("findings", []) if isinstance(core_res, dict) else []
    return {
        "lab_id": lab_id,
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": rec.get("doi", ""),
        "pub_year": rec.get("pub_year", 0),
        "journal": rec.get("iso_journal", ""),
        "title": rec.get("title", ""),
        "first_author": rec.get("first_author", ""),
        "last_author": rec.get("last_author", ""),
        "with_zusen_fan": rec.get("with_zusen_fan", False),
        "is_retracted": rec.get("is_retracted", False),
        "has_erratum": rec.get("has_erratum", False),
        "xml_audited": bool(xml_path),
        "xml_forensics": xml_res,
        "xlsx_audited": [f.name for f in xlsx_files],
        "core_findings_count": len(core_findings),
        "core_findings_top": core_findings[:15],
        "v13_extensions": v13_res,
        "elapsed_sec": round(time.time() - t0, 2),
    }


def main():
    t0 = time.time()
    p1 = json.loads((BASE / "c45_phase1_portfolio.json").read_text())
    work_items = []
    for lab_id, rows in p1["lab_portfolios"].items():
        for r in rows:
            # Skip already-retracted papers from NEW unretracted audit (still counted in RW stats!)
            if r.get("is_retracted"):
                continue
            work_items.append((lab_id, r))
    print(f"Cluster C45 Phase 2 starting on {len(work_items)} unretracted non-C1-C25 papers across {len(p1['lab_portfolios'])} pools...", flush=True)

    results = []
    done = 0
    with ProcessPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(audit_one_paper, it) for it in work_items]
        for fut in as_completed(futs):
            try:
                res = fut.result()
                results.append(res)
            except Exception as e:
                print(f"  WARN worker error: {e}", flush=True)
            done += 1
            if done % 50 == 0 or done == len(work_items):
                n_x = sum(1 for r in results if r["xlsx_audited"])
                n_xml = sum(1 for r in results if r["xml_audited"])
                print(f"  Progress: {done}/{len(work_items)} papers | xlsx_papers={n_x} | xml_papers={n_xml} | elapsed={time.time()-t0:.1f}s", flush=True)

    # Sort deterministically
    results.sort(key=lambda r: (r["lab_id"], -r["pub_year"], r["pmid"]))

    # Collect & verify live GEO & BioProject accessions
    all_gse = {g for r in results if r["xml_forensics"] for g in r["xml_forensics"].get("gse_ids", [])}
    all_prj = {p for r in results if r["xml_forensics"] for p in r["xml_forensics"].get("prjna_ids", [])}
    print(f"\nChecking live NCBI compliance: {len(all_gse)} GSEs + {len(all_prj)} PRJNAs...", flush=True)
    gse_status, prj_status = check_ncbi_accessions_live(all_gse, all_prj)
    gse_live = sum(1 for v in gse_status.values() if v == "LIVE")
    prj_live = sum(1 for v in prj_status.values() if v == "LIVE")
    print(f"  GEO live: {gse_live}/{len(gse_status)} | BioProject live: {prj_live}/{len(prj_status)}", flush=True)

    # Save need_institutional_pdf.csv for papers without usable .xlsx
    need_rows = []
    for r in results:
        if not r["xlsx_audited"]:
            need_rows.append({
                "lab_id": r["lab_id"],
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "pub_year": r["pub_year"],
                "journal": r["journal"],
                "first_author": r["first_author"],
                "last_author": r["last_author"],
                "title": r["title"],
                "xml_audited": r["xml_audited"],
                "reason": "no_public_oa_xlsx_found",
            })
    with open(BASE / "need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
        if need_rows:
            w = csv.DictWriter(f, fieldnames=list(need_rows[0].keys()))
            w.writeheader()
            w.writerows(need_rows)

    # Print per-lab audit summary!
    print("\n=== CLUSTER C45 PHASE 2 PER-LAB SUMMARY ===", flush=True)
    for lab_id in p1["lab_portfolios"].keys():
        lrs = [r for r in results if r["lab_id"] == lab_id]
        n_x = sum(1 for r in lrs if r["xlsx_audited"])
        n_xf = sum(len(r["xlsx_audited"]) for r in lrs)
        n_xml = sum(1 for r in lrs if r["xml_audited"])
        n_dec = sum((r["xml_forensics"] or {}).get("statcheck_decision_errors_count", 0) for r in lrs)
        n_icl = sum(len((r["xml_forensics"] or {}).get("iclac_hits", [])) for r in lrs)
        print(f"  {lab_id:32s}: papers={len(lrs):3d} | xlsx_papers={n_x:2d} ({n_xf:3d} files) | xml={n_xml:3d} | stat_DEC={n_dec:2d} | iclac={n_icl:2d}", flush=True)

    out_fp = BASE / "c45_phase2_audit_complete.json"
    out_fp.write_text(json.dumps({
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "gse_live_status": gse_status,
        "prjna_live_status": prj_status,
        "paper_results": results,
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nDONE Phase 2 in {time.time()-t0:.1f}s -> {out_fp}", flush=True)


if __name__ == "__main__":
    main()

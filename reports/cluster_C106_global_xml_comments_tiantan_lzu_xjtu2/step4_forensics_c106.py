#!/usr/bin/env python3
"""
Cluster C106 — Step 4: Full Multimodal Forensics on Arm 2 (5 Ring-1 Hubs) & Arm 3 (LZU + XJTU2 Ring-3).
Engines (12 workers, nice -n 10, OMP_NUM_THREADS=1):
  1. v1.1 excel_forensics.py (vertical + horizontal exact/offset/linear/hidden-sheet/cache-mismatch)
  2. Raw OOXML scanner:
     - FORMULA_RNG (RAND/RANDBETWEEN/NORM.INV)
     - OOXML_COMMENT / THREADED_COMMENT / REVISION_LOG (non-boilerplate!)
     - FRAC_PRESERVE_INT_SHIFT (fractional tail lock + integer prefix shift)
     - CONSTANT_RATIO_SCALING (B = k*A, k != 0, 1, -1, 10^n, len>=4)
     - ABS_SIGN_FLIP_COLLISION (|A| == |B| with opposite sign, len>=4)
  3. Cross-paper workbook numeric-segment fingerprinting (per hub!)
  4. JATS XML body-only biomedical statcheck (stat_forensics.py)
  5. JATS XML body-only ICLAC v14 misidentified cell-line scan
  6. Live NCBI GEO (GSE) & BioProject (PRJNA/PRJEB/PRJDB) compliance / lockout check
"""
import concurrent.futures
import json
import math
import os
import re
import signal
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path

class _WorkbookTimeout(Exception):
    pass

def _alarm_handler(signum, frame):
    raise _WorkbookTimeout("workbook_timeout")

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C106_global_xml_comments_tiantan_lzu_xjtu2"
sys.path.insert(0, str(ROOT / "vector_excel"))
sys.path.insert(0, str(ROOT / "cluster_C46_c8_external_seeds" / "scripts"))

import excel_forensics
import openpyxl
import stat_forensics
import cell_line_scanner

ICLAC_DB = str(ROOT / "cluster_C46_c8_external_seeds" / "iclac_scanner_ready_v14.json")

BOILER_CMT_RE = re.compile(
    r"KEGG数据库的通路|Enriched GO terms are clustered|metascape\.org|Classification of GO Terms|"
    r"GO term identifer|Log10\(P-value\)|Log10\(P\) is the p-value|Log10\(q\)|Width\(\d|InTerm_InList|"
    r"Tecan\.At\.Common|XLfit:|Association\(Below\)|^Term name\.$|^10090 is mouse|^Entrez Human Gene ID$",
    re.I,
)
RNG_RE = re.compile(r"\b(RAND|RANDBETWEEN|RANDARRAY|NORM\.?INV|NORMINV|NORMSINV)\s*\(", re.I)

def decimal_places(s: str):
    if "." not in s or "e" in s.lower():
        return 0
    frac = s.split(".", 1)[1].rstrip("0")
    return len(frac)

def frac_tail(v: float):
    # Fractional part with 4+ decimal precision signature
    av = abs(v)
    return round(av - math.floor(av), 6)

def scan_raw_ooxml(fp: str):
    """Inspect raw OOXML comments, threadedComments, revisions, RNG formulas, and specialized numeric anomalies."""
    findings = []
    # 1. ZIP-level XML scan (comments, threadedComments, revisions, RNG formulas)
    try:
        with zipfile.ZipFile(fp, "r") as zf:
            names = zf.namelist()
            # Comments
            for cn in [n for n in names if re.match(r"xl/comments\d*\.xml$", n, re.I)]:
                try:
                    root = ET.fromstring(zf.read(cn))
                    for cmt in root.findall(".//{*}comment"):
                        ref = cmt.attrib.get("ref", "")
                        txt = "".join(cmt.itertext()).strip()
                        if txt and not BOILER_CMT_RE.search(txt):
                            findings.append({"type": "OOXML_COMMENT", "file": os.path.basename(fp), "loc": f"{cn}:{ref}", "detail": txt[:300]})
                except Exception:
                    pass
            # Threaded comments
            for tn in [n for n in names if re.match(r"xl/threadedComments/.*\.xml$", n, re.I)]:
                try:
                    root = ET.fromstring(zf.read(tn))
                    for tc in root.findall(".//{*}threadedComment"):
                        ref = tc.attrib.get("ref", "")
                        dt = tc.attrib.get("dT", "")
                        txt = "".join(tc.itertext()).strip()
                        if txt:
                            findings.append({"type": "THREADED_COMMENT", "file": os.path.basename(fp), "loc": f"{tn}:{ref} ({dt})", "detail": txt[:300]})
                except Exception:
                    pass
            # Revision logs
            rev_files = [n for n in names if "xl/revisions/revisionlog" in n.lower() and n.endswith(".xml")]
            if rev_files:
                findings.append({"type": "REVISION_LOG", "file": os.path.basename(fp), "loc": f"{len(rev_files)} logs", "detail": ", ".join(rev_files[:5])})
            # RNG formulas inside worksheets
            for wn in [n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n, re.I)]:
                raw = zf.read(wn).decode("utf-8", "ignore")
                if "RAND" in raw.upper() or "NORMINV" in raw.upper() or "NORM.INV" in raw.upper():
                    try:
                        root = ET.fromstring(raw)
                        for c in root.findall(".//{*}c"):
                            f_el = c.find("{*}f")
                            if f_el is not None and f_el.text and RNG_RE.search(f_el.text):
                                findings.append({"type": "FORMULA_RNG", "file": os.path.basename(fp), "loc": f"{wn}:{c.attrib.get('r','')}", "detail": f"={f_el.text[:150]}"})
                                if sum(1 for x in findings if x["type"] == "FORMULA_RNG") >= 8:
                                    break
                    except Exception:
                        pass
    except Exception:
        pass

    # 2. Numeric matrix scan for FRAC_PRESERVE_INT_SHIFT, CONSTANT_RATIO_SCALING, ABS_SIGN_FLIP_COLLISION
    #    plus collect high-precision segment fingerprints for cross-paper matching!
    fingerprints = []
    try:
        wb_v = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        wb_f = openpyxl.load_workbook(fp, data_only=False, read_only=True)
        for sn in wb_v.sheetnames[:35]:
            ws_v = wb_v[sn]
            ws_f = wb_f[sn]
            rows_v = []
            rows_f = []
            for r_idx, (rv, rf) in enumerate(zip(ws_v.iter_rows(values_only=True), ws_f.iter_rows(values_only=True))):
                if r_idx >= 400:
                    break
                rows_v.append(rv[:40])
                rows_f.append(rf[:40])
            if not rows_v:
                continue
            nrows = len(rows_v)
            ncols = max((len(r) for r in rows_v), default=0)

            # Extract column-wise non-formula float vectors (with >=3 decimals for high specificity)
            col_vecs = []
            for c in range(ncols):
                vec = []
                for r in range(nrows):
                    v = rows_v[r][c] if c < len(rows_v[r]) else None
                    fv = rows_f[r][c] if c < len(rows_f[r]) else None
                    is_formula = isinstance(fv, str) and fv.startswith("=")
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and not is_formula:
                        s = f"{v:.12g}"
                        dp = decimal_places(s)
                        vec.append((r + 1, float(v), dp))
                    else:
                        if len(vec) >= 4:
                            col_vecs.append((c + 1, vec))
                        vec = []
                if len(vec) >= 4:
                    col_vecs.append((c + 1, vec))

            # Collect fingerprints (len>=5, >=3 distinct high-prec values, non-monotonic)
            for col_idx, vec in col_vecs:
                if len(vec) >= 5:
                    vals = [x[1] for x in vec]
                    high_dp = sum(1 for x in vec if x[2] >= 4)
                    if high_dp >= 4 and len(set(round(v, 5) for v in vals)) >= 4:
                        # check non-monotonic
                        diffs = [vals[i+1] - vals[i] for i in range(len(vals)-1)]
                        if not (all(d >= 0 for d in diffs) or all(d <= 0 for d in diffs)):
                            for i in range(0, min(len(vals) - 4, 25)):
                                seg = tuple(round(v, 5) for v in vals[i:i+5])
                                if len(set(seg)) >= 4 and all(abs(x) > 1e-6 for x in seg):
                                    fingerprints.append((seg, f"{os.path.basename(fp)}::{sn}!C{col_idx}R{vec[i][0]}:R{vec[i+4][0]}"))

            # Pairwise column checks within same sheet (capped at first 35 segments for speed)
            segs = col_vecs[:35]
            frac_hits = 0
            ratio_hits = 0
            sign_hits = 0
            for i in range(len(segs)):
                c1, v1 = segs[i]
                m1 = {r: (val, dp) for r, val, dp in v1}
                for j in range(i + 1, len(segs)):
                    c2, v2 = segs[j]
                    common = []
                    for r, val2, dp2 in v2:
                        if r in m1:
                            val1, dp1 = m1[r]
                            common.append((r, val1, dp1, val2, dp2))
                    if len(common) < 4:
                        continue
                    # 0. EXACT_DUPLICATE & CONSTANT_OFFSET (backup for mega-workbooks that exceed v1.1 timeout!)
                    high_eq = [(r, a, b) for r, a, dp1, b, dp2 in common if dp1 >= 3 and dp2 >= 3 and abs(a - b) < 1e-6]
                    if len(high_eq) >= 4 and len(set(round(x[1], 4) for x in high_eq)) >= 4:
                        vals_eq = [x[1] for x in high_eq]
                        diffs_eq = [vals_eq[t+1] - vals_eq[t] for t in range(len(vals_eq)-1)]
                        if not (all(d >= 0 for d in diffs_eq) or all(d <= 0 for d in diffs_eq)):
                            findings.append({
                                "type": "FAST_EXACT_DUP",
                                "file": os.path.basename(fp),
                                "loc": f"{sn}!C{c1} vs C{c2} (n={len(high_eq)})",
                                "detail": f"sample={high_eq[:4]}",
                            })
                    # A. FRAC_PRESERVE_INT_SHIFT (same >=3-dec fractional tail, different integer parts, non-constant shift!)
                    if frac_hits < 3:
                        fp_matches = []
                        shifts = set()
                        for r, a, dp1, b, dp2 in common:
                            if dp1 >= 3 and dp2 >= 3 and abs(a - b) >= 0.99:
                                diff = b - a
                                if abs(diff - round(diff)) < 1e-4 and abs(round(diff)) >= 1:
                                    fp_matches.append((r, a, b, int(round(diff))))
                                    shifts.add(int(round(diff)))
                        if len(fp_matches) >= 4 and len(shifts) >= 2:
                            frac_hits += 1
                            findings.append({
                                "type": "FRAC_PRESERVE_INT_SHIFT",
                                "file": os.path.basename(fp),
                                "loc": f"{sn}!C{c1} vs C{c2} ({len(fp_matches)} rows)",
                                "detail": f"shifts={sorted(shifts)[:8]} sample={fp_matches[:4]}",
                            })
                    # B. CONSTANT_RATIO_SCALING (B/A = const k, k not in {0, 1, -1, 0.01, 0.1, 10, 100, 1000, 1e-3, 1e6, 1e-6})
                    if ratio_hits < 3:
                        ratios = []
                        vals_a = []
                        for r, a, dp1, b, dp2 in common:
                            if abs(a) > 1e-5 and abs(b) > 1e-5 and (dp1 >= 3 or dp2 >= 3):
                                ratios.append((r, a, b, b / a))
                                vals_a.append(a)
                        if len(ratios) >= 5 and len(set(round(x, 4) for x in vals_a)) >= 4:
                            k0 = ratios[0][3]
                            trivial_ks = {1.0, -1.0, 10.0, 100.0, 1000.0, 0.1, 0.01, 0.001, 2.0, 0.5, 1e6, 1e-6, 1e4, 1e-4, 60.0, 1/60.0, 24.0, 3600.0}
                            if not any(abs(k0 - tk) / max(abs(tk), 1e-9) < 1e-3 for tk in trivial_ks):
                                if all(abs(x[3] - k0) / max(abs(k0), 1e-9) < 1e-4 for x in ratios):
                                    # non-monotonic check
                                    diffs_a = [vals_a[t+1] - vals_a[t] for t in range(len(vals_a)-1)]
                                    if not (all(d >= 0 for d in diffs_a) or all(d <= 0 for d in diffs_a)):
                                        ratio_hits += 1
                                        findings.append({
                                            "type": "CONSTANT_RATIO_SCALING",
                                            "file": os.path.basename(fp),
                                            "loc": f"{sn}!C{c1} vs C{c2} (n={len(ratios)})",
                                            "detail": f"k={k0:.6f} sample={[(x[1],x[2]) for x in ratios[:4]]}",
                                        })
                    # C. ABS_SIGN_FLIP_COLLISION (b == -a for >=4 high-prec values)
                    if sign_hits < 2:
                        flips = [(r, a, b) for r, a, dp1, b, dp2 in common if dp1 >= 3 and dp2 >= 3 and abs(a) > 1e-4 and abs(a + b) < 1e-5]
                        if len(flips) >= 4 and len(set(round(x[1], 4) for x in flips)) >= 4:
                            sign_hits += 1
                            findings.append({
                                "type": "ABS_SIGN_FLIP_COLLISION",
                                "file": os.path.basename(fp),
                                "loc": f"{sn}!C{c1} vs C{c2} (n={len(flips)})",
                                "detail": f"sample={flips[:4]}",
                            })
        wb_v.close()
        wb_f.close()
    except Exception:
        pass
    return findings, fingerprints

def extract_body_text_from_jats(xml_path: str):
    """Extract main body text ONLY (excluding <ref-list>, <back>, <table-wrap> refs) for zero-FP statcheck & ICLAC."""
    try:
        raw = Path(xml_path).read_text("utf-8", "ignore")
        # Remove <ref-list>...</ref-list>
        no_ref = re.sub(r"<ref-list\b.*?</ref-list>", " ", raw, flags=re.S | re.I)
        # Extract <body> if present, else abstract+body without back
        m = re.search(r"<body\b.*?</body>", no_ref, flags=re.S | re.I)
        body_xml = m.group(0) if m else re.sub(r"<back\b.*?</back>", " ", no_ref, flags=re.S | re.I)
        plain = re.sub(r"<[^>]+>", " ", body_xml)
        plain = re.sub(r"\s+", " ", plain).strip()
        # Also extract full text without ref-list for Data Availability / GEO / BioProject accession scanning!
        full_no_ref = re.sub(r"<[^>]+>", " ", no_ref)
        full_no_ref = re.sub(r"\s+", " ", full_no_ref).strip()
        return plain, full_no_ref
    except Exception:
        return "", ""

def audit_one_paper(paper):
    out = {
        "hub": paper["hub"],
        "arm": paper.get("arm", ""),
        "pmid": paper["pmid"],
        "pmcid": paper.get("pmcid", ""),
        "doi": paper.get("doi", ""),
        "year": paper.get("year", ""),
        "journal": paper.get("journal", ""),
        "title": paper.get("title", ""),
        "last_author": paper.get("last_author", ""),
        "leadership": paper.get("leadership", ""),
        "subunit": paper.get("subunit", ""),
        "n_xlsx": len(paper.get("xlsx_files", [])),
        "n_xls_raw": len(paper.get("xls_raw_files", [])),
        "n_archives": len(paper.get("archives_unpacked", [])),
        "has_xml": bool(paper.get("xml_path")),
        "v11_excel_findings": [],
        "raw_ooxml_findings": [],
        "statcheck_findings": [],
        "iclac_findings": [],
        "omics_accessions": [],
        "omics_on_request_flag": False,
        "fingerprints": [],
    }

    # 1. Excel Forensics (v1.1 per-workbook with 30s alarm guard + fast read_only raw OOXML & numeric scanner)
    xlsx_files = paper.get("xlsx_files", [])
    if xlsx_files:
        signal.signal(signal.SIGALRM, _alarm_handler)
        for fp in xlsx_files:
            fsize = os.path.getsize(fp) if os.path.exists(fp) else 0
            # Run v1.1 excel_forensics on each workbook individually with 30s timeout (skip >20MB single mega-sheets straight to fast read_only scanner)
            if fsize <= 20 * 1024 * 1024:
                try:
                    signal.alarm(30)
                    r = excel_forensics.audit_excel_files([fp])
                    signal.alarm(0)
                    for f in r.get("findings", []):
                        if not f.get("triage_only"):
                            out["v11_excel_findings"].append({
                                "tier": f.get("tier"),
                                "category": f.get("category"),
                                "title": f.get("title"),
                                "loc": f.get("location"),
                                "metrics": f.get("metrics"),
                            })
                except _WorkbookTimeout:
                    signal.alarm(0)
                    out.setdefault("v11_timeouts", []).append(os.path.basename(fp))
                except Exception as e:
                    signal.alarm(0)
                    out["v11_excel_error"] = str(e)
            else:
                out.setdefault("v11_timeouts", []).append(f"{os.path.basename(fp)}(>{fsize//1048576}MB)")

            # Fast read_only raw OOXML + exact/offset/frac/ratio/sign scanner (runs on EVERY file incl. >20MB!)
            try:
                signal.alarm(25)
                rf, fps = scan_raw_ooxml(fp)
                signal.alarm(0)
                out["raw_ooxml_findings"].extend(rf)
                if fps:
                    out["fingerprints"].extend(fps[:60])
            except _WorkbookTimeout:
                signal.alarm(0)
            except Exception:
                signal.alarm(0)

    # 2. JATS XML: statcheck + ICLAC v14 + Omics accession extraction
    xml_path = paper.get("xml_path")
    if xml_path and os.path.exists(xml_path):
        body_txt, full_txt = extract_body_text_from_jats(xml_path)
        if body_txt:
            # 2a. Statcheck
            try:
                sf = stat_forensics.audit_text_statistics(body_txt)
                for f in sf.get("findings", []):
                    if f.get("tier") in ("L1", "L2") or f.get("decision_error"):
                        out["statcheck_findings"].append(f)
            except Exception:
                pass
            # 2b. ICLAC v14
            try:
                ic = cell_line_scanner.scan_text(body_txt, ICLAC_DB)
                if ic:
                    out["iclac_findings"] = ic
            except Exception:
                pass
        if full_txt:
            # 2c. Extract GSE / PRJNA / PRJEB / PRJDB / HRA / CRA / OMIX accessions
            accs = set()
            for pat in [r"\bGSE\d{4,7}\b", r"\bPRJNA\d{5,8}\b", r"\bPRJEB\d{4,7}\b", r"\bPRJDB\d{4,7}\b"]:
                for m in re.findall(pat, full_txt):
                    accs.add(m.upper())
            out["omics_accessions"] = sorted(accs)
            # Check if new sequencing generated but "reasonable request" without accession
            has_seq = bool(re.search(r"\b(RNA-seq|scRNA-seq|single-cell RNA|ChIP-seq|ATAC-seq|whole-exome|whole-genome sequencing|16S rRNA sequencing)\b", body_txt, re.I))
            has_any_repo = bool(re.search(r"\b(GSE\d{4,}|PRJNA\d{5,}|PRJEB\d{4,}|SRP\d{5,}|SRA|CRA\d{6}|HRA\d{6}|OMIX\d{6}|E-MTAB-\d+|PXD\d{6}|EGAS\d{11}|dbGaP|phs\d{6})\b", full_txt, re.I))
            has_on_req = bool(re.search(r"(available\s+(?:from|upon)\s+(?:the\s+corresponding\s+author\s+)?(?:on\s+)?reasonable\s+request|upon\s+reasonable\s+request)", full_txt, re.I))
            if has_seq and has_on_req and not has_any_repo:
                out["omics_on_request_flag"] = True

    return out

def check_ncbi_accession_live(acc: str):
    """Live NCBI E-utilities verification for GSE / PRJNA / PRJEB / PRJDB."""
    db = "gds" if acc.startswith("GSE") else "bioproject"
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db={db}&retmode=json&term={acc}[ACCN]"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "C106OmicsCheck/1.0"})
            data = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", "ignore")
            j = json.loads(data)
            cnt = int(j.get("esearchresult", {}).get("count", 0))
            if cnt > 0:
                return (acc, "LIVE_PUBLIC", cnt)
            # For GSE, also double check geo/query/acc.cgi page to distinguish PRIVATE/EMBARGO vs NONEXISTENT!
            if acc.startswith("GSE"):
                gurl = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}"
                ghtml = urllib.request.urlopen(urllib.request.Request(gurl, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode("utf-8", "ignore")
                if "is currently private" in ghtml.lower() or "scheduled to be released" in ghtml.lower():
                    m = re.search(r"scheduled to be released on ([^<]+)", ghtml, re.I)
                    return (acc, "PRIVATE_EMBARGOED", m.group(1).strip() if m else "private")
                if "could not find" in ghtml.lower() or "does not exist" in ghtml.lower():
                    return (acc, "NOT_FOUND_INVALID", 0)
                if "status" in ghtml.lower() and "public on" in ghtml.lower():
                    return (acc, "LIVE_PUBLIC_WEB", 1)
            return (acc, "NOT_FOUND_OR_PRIVATE", 0)
        except Exception:
            time.sleep(1.0 + attempt)
    return (acc, "CHECK_ERROR", 0)

def main():
    t0 = time.time()
    manifest = json.loads((OUT / "harvest_manifest.json").read_text("utf-8"))
    papers = manifest["papers"]
    target_papers = [p for p in papers if p.get("xlsx_files") or p.get("xml_path")]
    print(f"[STEP 4] Auditing {len(target_papers)} papers ({sum(1 for p in target_papers if p.get('xlsx_files'))} with Excel, {sum(1 for p in target_papers if p.get('xml_path'))} with XML)...", flush=True)

    results = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(audit_one_paper, p) for p in target_papers]
        done = 0
        for f in concurrent.futures.as_completed(futs):
            results.append(f.result())
            done += 1
            if done % 60 == 0 or done == len(target_papers):
                print(f"  audited {done}/{len(target_papers)} ({time.time()-t0:.1f}s)", flush=True)

    # Cross-paper fingerprint matching within each hub (and globally across C106!)
    fp_map = defaultdict(list)
    for r in results:
        pid = r["pmcid"] or f"PMID_{r['pmid']}"
        for seg, loc in r.pop("fingerprints", []):
            fp_map[seg].append((r["hub"], pid, r["doi"], r["year"], loc))

    cross_paper_hits = []
    seen_pairs = set()
    for seg, occs in fp_map.items():
        pids = sorted(set(x[1] for x in occs))
        if len(pids) >= 2 and len(pids) <= 5:
            pair_key = tuple(pids)
            if pair_key not in seen_pairs:
                seen_pairs.add(pair_key)
                cross_paper_hits.append({
                    "papers": pids,
                    "segment_sample": list(seg),
                    "occurrences": occs[:8],
                })
    print(f"[STEP 4] Cross-paper numeric fingerprint collisions: {len(cross_paper_hits)}", flush=True)

    # Live NCBI GEO / BioProject verification
    all_accs = sorted(set(acc for r in results for acc in r["omics_accessions"]))
    print(f"[STEP 4] Verifying {len(all_accs)} unique GSE/BioProject accessions live at NCBI...", flush=True)
    acc_status = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for acc, st, info in ex.map(check_ncbi_accession_live, all_accs):
            acc_status[acc] = {"status": st, "info": info}

    locked_accs = {k: v for k, v in acc_status.items() if v["status"] in ("PRIVATE_EMBARGOED", "NOT_FOUND_INVALID", "NOT_FOUND_OR_PRIVATE")}
    print(f"[STEP 4] Live NCBI locked/invalid accessions: {len(locked_accs)} / {len(all_accs)}", flush=True)
    for k, v in list(locked_accs.items())[:20]:
        print(f"   LOCKED/INVALID: {k} -> {v}", flush=True)

    # Attach live omics status to each paper
    for r in results:
        r["omics_locked"] = [
            {"acc": a, **acc_status[a]}
            for a in r["omics_accessions"]
            if a in locked_accs
        ]

    # Print candidate summary per hub
    print("\n=== STEP 4 RAW CANDIDATE SUMMARY BY HUB ===")
    for h in sorted(set(r["hub"] for r in results)):
        sub = [r for r in results if r["hub"] == h]
        n_xl = sum(1 for r in sub if r["n_xlsx"] > 0)
        n_v11 = sum(1 for r in sub if r["v11_excel_findings"])
        n_raw = sum(1 for r in sub if r["raw_ooxml_findings"])
        n_st = sum(1 for r in sub if r["statcheck_findings"])
        n_ic = sum(1 for r in sub if r["iclac_findings"])
        n_om = sum(1 for r in sub if r["omics_locked"])
        print(f"  [{h:24s}] audited_xl={n_xl:2d} | v11_cand={n_v11:2d} | raw_ooxml={n_raw:2d} | statcheck={n_st:2d} | iclac={n_ic:2d} | omics_locked={n_om:2d}")

    out_obj = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "cross_paper_hits": cross_paper_hits,
        "ncbi_accession_status": acc_status,
        "papers": results,
    }
    (OUT / "forensics_c106_raw.json").write_text(json.dumps(out_obj, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n=== STEP 4 COMPLETE in {time.time()-t0:.1f}s ===", flush=True)

if __name__ == "__main__":
    main()

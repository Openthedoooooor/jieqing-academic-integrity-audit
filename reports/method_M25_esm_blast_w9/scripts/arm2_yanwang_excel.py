#!/usr/bin/env python3
"""
M25 Arm 2: OOXML 12-detector Excel Source Data forensics on all 131 verified
CHCAMS/State Key Lab of Molecular Oncology Yan Wang OA papers (2018-2026).
Downloads real .xlsx/.xls/.zip from PMC media and Springer Nature static-content ESM
(rejecting HTML stubs via magic bytes). Recursively unpacks .zip archives.
"""
import concurrent.futures
import io
import json
import math
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path.home() / "audit_M25_esm_blast_w9" / "arm2_yanwang"
MANIFEST_PATH = BASE / "manifest_yanwang.json"
WB_DIR = BASE / "workbooks"
WB_DIR.mkdir(parents=True, exist_ok=True)
OUT_CANDS = BASE / "yanwang_excel_candidates.json"
OUT_SUMMARY = BASE / "yanwang_excel_summary.json"

HEADERS = {"User-Agent": "Mozilla/5.0 ScientificIntegrityAudit/1.0"}


def fetch_url(url, retries=2, timeout=30):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception:
            if attempt + 1 < retries:
                time.sleep(1.0)
    return None


def is_valid_excel_or_zip(data):
    if not data or len(data) < 64:
        return False
    return data[:4] == b"PK\x03\x04" or data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"


def extract_excel_urls(xml_path, pmcid, doi):
    raw_hrefs = []
    try:
        root = ET.parse(xml_path).getroot()
    except Exception:
        return []
    for tag in ("supplementary-material", "media", "ext-link"):
        for el in root.findall(f".//{tag}"):
            for k, v in el.attrib.items():
                if k.endswith("href") and v:
                    vl = v.lower()
                    if any(ext in vl for ext in (".xlsx", ".xls", ".zip")) or "source" in vl or "moesm" in vl:
                        raw_hrefs.append(v.strip())
    urls = []
    for h in dict.fromkeys(raw_hrefs):
        hl = h.lower()
        if not any(ext in hl for ext in (".xlsx", ".xls", ".zip")):
            continue
        if h.startswith("http://") or h.startswith("https://"):
            urls.append((h, Path(urllib.parse.urlparse(h).path).name or "supp.xlsx"))
        elif h.startswith("//"):
            urls.append(("https:" + h, Path(urllib.parse.urlparse(h).path).name or "supp.xlsx"))
        else:
            fname = Path(h).name
            urls.append((f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{h}", fname))
            if doi.startswith("10.1038/") or doi.startswith("10.1186/"):
                urls.append((f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{h}", fname))
    # Deduplicate by URL
    seen = set()
    out = []
    for u, fn in urls:
        if u not in seen:
            seen.add(u)
            out.append((u, fn))
    return out


def scan_xlsx_bytes(data, wb_label):
    findings = []
    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
    except Exception:
        return findings
    names = zf.namelist()

    # 1. docProps/core.xml (AI metadata / author)
    if "docProps/core.xml" in names:
        try:
            core = zf.read("docProps/core.xml").decode("utf-8", errors="ignore")
            m = re.search(r"<dc:creator[^>]*>(.*?)</dc:creator>", core, re.S)
            creator = m.group(1).strip() if m else ""
            if any(kw in core.lower() for kw in ("openai", "chatgpt", "claude", "anthropic", "gpt-")):
                findings.append({"detector": "AI_METADATA_CORE", "severity": "L3_INFO", "wb": wb_label, "detail": f"AI token in core.xml: {creator[:80]}"})
        except Exception:
            pass

    # 2. xl/comments*.xml
    for cn in [n for n in names if re.match(r"xl/comments\d*\.xml$", n)]:
        try:
            ctxt = zf.read(cn).decode("utf-8", errors="ignore")
            texts = re.findall(r"<t[^>]*>(.*?)</t>", ctxt, re.S)
            joined = " | ".join(t.strip() for t in texts if t.strip())
            if joined and any(k in joined.lower() for k in ("adjust", "modify", "fake", "change", "replace", "delete", "wrong", "repeat", "copy", "p<", "p=", "outlier", "remove", "add ", "minus", "plus")):
                findings.append({"detector": "SUSPICIOUS_COMMENT", "severity": "CANDIDATE", "wb": wb_label, "sheet": cn, "detail": joined[:240]})
        except Exception:
            pass

    # 3. sharedStrings
    shared = []
    if "xl/sharedStrings.xml" in names:
        try:
            ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
            for si in ss_root.findall("s:si", ns):
                shared.append("".join(t.text or "" for t in si.findall(".//s:t", ns)))
        except Exception:
            pass

    # 4. Inspect worksheets
    sheets = sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
    block_hashes = {}
    ns_uri = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

    for sn in sheets:
        try:
            root = ET.fromstring(zf.read(sn))
        except Exception:
            continue

        cols = defaultdict(list)
        header_map = {}
        fab_formulas = []
        imagej_markers = 0

        for c in root.iter(f"{ns_uri}c"):
            ref = c.attrib.get("r", "")
            m = re.match(r"([A-Z]+)(\d+)", ref)
            if not m:
                continue
            col, rnum = m.group(1), int(m.group(2))
            t = c.attrib.get("t", "")
            f_el = c.find(f"{ns_uri}f")
            v_el = c.find(f"{ns_uri}v")
            has_f = f_el is not None and (f_el.text or "").strip() != ""
            f_txt = (f_el.text or "").strip() if has_f else ""
            if has_f:
                fc = f_txt.replace("$", "")
                if re.match(r"^[A-Z]+\d+\s*[+\-]\s*\d+(\.\d+)?$", fc):
                    fab_formulas.append((ref, f_txt))
                elif re.search(r"AVERAGE\([^)]*,\s*\d", f_txt, re.I):
                    fab_formulas.append((ref, f_txt))
                elif re.search(r"RAND(BETWEEN)?\s*\(", f_txt, re.I):
                    fab_formulas.append((ref, f_txt))
            if v_el is None or v_el.text is None:
                continue
            val_s = v_el.text.strip()
            if t == "s" and val_s.isdigit():
                idx = int(val_s)
                if idx < len(shared):
                    sv = shared[idx]
                    if rnum <= 4:
                        header_map[col] = sv[:40]
                    if re.search(r"\b(IntDen|RawIntDen|Mean Gray Value|ImageJ)\b", sv, re.I):
                        imagej_markers += 1
                continue
            try:
                fv = float(val_s)
                if math.isfinite(fv):
                    cols[col].append((rnum, fv, has_f, f_txt))
            except ValueError:
                pass

        if len(fab_formulas) >= 3:
            findings.append({
                "detector": "HARDCODED_FORMULA_OFFSET",
                "severity": "CANDIDATE",
                "wb": wb_label,
                "sheet": sn,
                "detail": f"{len(fab_formulas)} cells e.g. {fab_formulas[:5]}",
            })

        col_list = sorted(cols.items())
        for col, entries in col_list:
            non_f = [(r, v) for r, v, hf, _ in entries if not hf]
            if len(non_f) >= 5:
                vals = [v for _, v in non_f]
                non_int = [v for v in vals if abs(v - round(v)) > 1e-6]
                if len(non_int) >= 5 and len(set(round(v, 4) for v in non_int)) >= 4:
                    sig = tuple(round(v, 4) for v in non_int[:8])
                    if sig in block_hashes:
                        prev_s, prev_c = block_hashes[sig]
                        if (prev_s, prev_c) != (sn, col):
                            findings.append({
                                "detector": "EXACT_COL_CLONE",
                                "severity": "CANDIDATE",
                                "wb": wb_label,
                                "sheet": f"{prev_s}:{prev_c} == {sn}:{col}",
                                "detail": f"hdrs=({header_map.get(col,'')}) vals[:6]={list(sig[:6])}",
                            })
                    else:
                        block_hashes[sig] = (sn, col)

                if len(non_int) >= 5:
                    diffs = [round(non_int[i + 1] - non_int[i], 5) for i in range(len(non_int) - 1)]
                    top_d, top_cnt = Counter(diffs).most_common(1)[0]
                    if top_cnt >= 4 and abs(top_d) > 1e-4 and abs(top_d - round(top_d)) > 1e-4:
                        findings.append({
                            "detector": "CONST_DECIMAL_DIFF_ZERO_F",
                            "severity": "CANDIDATE",
                            "wb": wb_label,
                            "sheet": f"{sn}:{col}",
                            "detail": f"diff={top_d} repeated {top_cnt}x in {len(non_int)} non-int vals",
                        })

        for i in range(len(col_list)):
            c1, e1 = col_list[i]
            m1 = {r: v for r, v, hf, _ in e1 if not hf}
            if len(m1) < 4:
                continue
            for j in range(i + 1, min(i + 12, len(col_list))):
                c2, e2 = col_list[j]
                m2 = {r: v for r, v, hf, _ in e2 if not hf}
                common = sorted(set(m1) & set(m2))
                if len(common) < 4:
                    continue
                pairs = [(m1[r], m2[r]) for r in common if abs(m1[r] - round(m1[r])) > 1e-5 or abs(m2[r] - round(m2[r])) > 1e-5]
                if len(pairs) < 4 or len(set(round(a, 4) for a, _ in pairs)) < 3:
                    continue
                diffs = [round(b - a, 5) for a, b in pairs]
                top_d, top_cnt = Counter(diffs).most_common(1)[0]
                if top_cnt >= 4 and abs(top_d) > 1e-4 and abs(top_d - round(top_d)) > 1e-4:
                    findings.append({
                        "detector": "TAIL_LOCKED_OFFSET_PAIR",
                        "severity": "CANDIDATE",
                        "wb": wb_label,
                        "sheet": f"{sn}:{c1}->{c2}",
                        "detail": f"offset={top_d} matched {top_cnt}/{len(pairs)} rows, ex={pairs[:3]}",
                    })
                ratios = [round(b / a, 5) for a, b in pairs if abs(a) > 1e-6]
                if len(ratios) >= 4:
                    top_r, r_cnt = Counter(ratios).most_common(1)[0]
                    if r_cnt >= 4 and all(abs(top_r - x) > 0.001 for x in (1.0, 100.0, 0.01, 2.0, 0.5, 10.0, 0.1)):
                        findings.append({
                            "detector": "CONST_RATIO_PAIR_ZERO_F",
                            "severity": "CANDIDATE",
                            "wb": wb_label,
                            "sheet": f"{sn}:{c1}->{c2}",
                            "detail": f"ratio={top_r} matched {r_cnt}/{len(ratios)} rows, ex={pairs[:3]}",
                        })
    return findings


def process_paper(meta):
    pmcid = meta["pmcid"]
    doi = meta.get("doi", "")
    xml_path = meta.get("xml_path", "")
    urls = extract_excel_urls(xml_path, pmcid, doi)
    if not urls:
        return {"pmcid": pmcid, "urls_tried": 0, "workbooks_scanned": 0, "findings": []}

    seen_fnames = set()
    wbs_scanned = 0
    paper_findings = []
    for url, fname in urls:
        if fname in seen_fnames:
            continue
        data = fetch_url(url)
        if not is_valid_excel_or_zip(data):
            continue
        seen_fnames.add(fname)
        # Save workbook only if <= 25 MB
        if len(data) <= 25 * 1024 * 1024:
            out_p = WB_DIR / f"{pmcid}__{fname}"
            if not out_p.exists():
                out_p.write_bytes(data)
        if fname.lower().endswith(".xlsx"):
            wbs_scanned += 1
            for f in scan_xlsx_bytes(data, f"{pmcid}__{fname}"):
                f.update({"pmcid": pmcid, "pmid": meta.get("pmid", ""), "doi": doi, "year": meta.get("year", ""), "journal": meta.get("journal", ""), "author_role": meta.get("author_role", "")})
                paper_findings.append(f)
        elif fname.lower().endswith(".zip"):
            try:
                with zipfile.ZipFile(io.BytesIO(data)) as z:
                    for zn in z.namelist():
                        if zn.lower().endswith(".xlsx") and "__MACOSX" not in zn:
                            zb = z.read(zn)
                            if is_valid_excel_or_zip(zb):
                                wbs_scanned += 1
                                for f in scan_xlsx_bytes(zb, f"{pmcid}__{fname}::{Path(zn).name}"):
                                    f.update({"pmcid": pmcid, "pmid": meta.get("pmid", ""), "doi": doi, "year": meta.get("year", ""), "journal": meta.get("journal", ""), "author_role": meta.get("author_role", "")})
                                    paper_findings.append(f)
            except Exception:
                pass
    return {"pmcid": pmcid, "urls_tried": len(urls), "workbooks_scanned": wbs_scanned, "findings": paper_findings}


def main():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    print(f"Scanning Excel Source Data across {len(manifest)} verified CHCAMS Yan Wang papers (max_workers=6)...", flush=True)
    all_findings = []
    papers_with_links = 0
    papers_with_wb = 0
    total_wbs = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(process_paper, manifest):
            if res["urls_tried"] > 0:
                papers_with_links += 1
            if res["workbooks_scanned"] > 0:
                papers_with_wb += 1
                total_wbs += res["workbooks_scanned"]
            if res["findings"]:
                all_findings.extend(res["findings"])

    summary = {
        "papers_total": len(manifest),
        "papers_with_excel_links": papers_with_links,
        "papers_with_valid_xlsx": papers_with_wb,
        "total_xlsx_scanned": total_wbs,
        "raw_findings_total": len(all_findings),
        "unique_papers_with_findings": len({f["pmcid"] for f in all_findings}),
        "detector_counts": dict(Counter(f["detector"] for f in all_findings)),
    }
    OUT_CANDS.write_text(json.dumps(all_findings, ensure_ascii=False, indent=1), encoding="utf-8")
    OUT_SUMMARY.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()

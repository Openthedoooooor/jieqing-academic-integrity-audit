#!/usr/bin/env python3
"""
Cluster C161 Multi-Modal Scanner Runner (R2, max 6 threads)
1. Runs C149's full 12-detector OOXML Excel suite (incl. fractional_tail_null_scored,
   seeded_stream_affine, any_position_midpoint) across all C161 papers with workbooks.
2. Runs M1 v2 closed-form clinical/ML XML rules across ALL C161 PMC XMLs.
3. Runs high-precision ICLAC v14 Table-1 cell line scan across ALL C161 PMC XMLs.
"""
import concurrent.futures
import json
import os
import re
import sys
import time
from pathlib import Path

BASE = Path("/home/auditor/audit_C161_ophthalmology_top4")
RES_DIR = BASE / "results"
XML_DIR = BASE / "xmls"
UNPACK_DIR = BASE / "unpacked"
MAX_WORKERS = 6

# Reuse C149 12-detector OOXML scanner and M1 v2 closed-form XML scanner
sys.path.insert(0, "/home/auditor/audit_C149_natcommun_4domain/scripts")
sys.path.insert(0, "/home/auditor/audit_M1_closedform_clinical")

import scan_ooxml_12det as ooxml_mod
import m1_scan_v2 as m1_mod

# High-precision ICLAC v14 Table-1 (no_authentic_stock) patterns
ICLAC_TABLE1 = [
    ("RGC-5", r"\bRGC[- ]?5\b", "ICLAC-00018", "661W (mouse cone photoreceptor, misidentified as rat RGC)"),
    ("OCM-1", r"\bOCM[- ]?1A?\b", "ICLAC-00502", "M14 (skin melanoma, misidentified as uveal melanoma)"),
    ("MUM-2C", r"\bMUM[- ]?2C\b", "ICLAC-00504", "OCM-1 / M14"),
    ("L-02/HL-7702", r"\b(?:L[- ]?02|LO[- ]?2|HL[- ]?7702|HL7702)\b", "ICLAC-00575", "HeLa"),
    ("QSG-7701", r"\bQSG[- ]?7701\b", "ICLAC-00553", "HeLa"),
    ("SMMC-7721", r"\bSMMC[- ]?7721\b", "ICLAC-00554", "HeLa"),
    ("BEL-7402", r"\bBEL[- ]?7402\b", "ICLAC-00549", "HeLa / HCT-8"),
    ("BEL-7404", r"\bBEL[- ]?7404\b", "ICLAC-00550", "HeLa"),
    ("QGY-7701", r"\bQGY[- ]?7701\b", "ICLAC-00551", "HeLa"),
    ("QGY-7703", r"\bQGY[- ]?7703\b", "ICLAC-00552", "HeLa"),
    ("SGC-7901", r"\bSGC[- ]?7901\b", "ICLAC-00577", "HeLa"),
    ("BGC-823", r"\bBGC[- ]?823\b", "ICLAC-00570", "HeLa"),
    ("MGC-803", r"\bMGC[- ]?803\b", "ICLAC-00588", "HeLa / unknown hybrid"),
    ("EC9706", r"\bEC[- ]?9706\b", "ICLAC-00633", "HeLa"),
    ("MKN-28", r"\bMKN[- ]?28\b", "ICLAC-00328", "MKN74"),
    ("HBL-100", r"\bHBL[- ]?100\b", "ICLAC-00060", "Unknown male/Y-chromosome bearing"),
    ("Chang liver", r"\bChang\s+[Ll]iver\b", "ICLAC-00001", "HeLa"),
    ("WISH", r"\bWISH\b", "ICLAC-00013", "HeLa"),
    ("INT 407", r"\bINT[- ]?407\b", "ICLAC-00002", "HeLa"),
    ("ECV-304", r"\bECV[- ]?304\b", "ICLAC-00043", "T24"),
    ("HEp-2", r"\bHEp[- ]?2\b", "ICLAC-00007", "HeLa"),
    ("MDA-MB-435", r"\bMDA[- ]?MB[- ]?435\b", "ICLAC-00009", "M14"),
    ("Tca-8113", r"\bTca[- ]?8113\b", "ICLAC-00560", "HeLa"),
    ("CNE-1", r"\bCNE[- ]?1\b", "ICLAC-00563", "HeLa / unknown"),
    ("CNE-2", r"\bCNE[- ]?2\b", "ICLAC-00564", "HeLa / unknown"),
    ("HONE-1", r"\bHONE[- ]?1\b", "ICLAC-00078", "HeLa"),
    ("SPC-A-1", r"\bSPC[- ]?A[- ]?1\b", "ICLAC-00568", "HeLa"),
    ("NCI-ADR-RES", r"\bNCI[- /]?ADR[- /]?RES\b", "ICLAC-00045", "OVCAR-8"),
]
ICLAC_COMPILED = [(name, re.compile(pat), reg, contam) for name, pat, reg, contam in ICLAC_TABLE1]

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)

def adapt_excel_rec(r):
    pmcid = r["pmcid"]
    # scan_ooxml_12det expects r with 'unpacked_dir' or similar; check and map
    return {
        "pmcid": pmcid,
        "pmid": r.get("pmid", ""),
        "doi": r.get("doi", ""),
        "year": r.get("year", ""),
        "pub_year": r.get("year", ""),
        "journal": r.get("journal", ""),
        "title": r.get("title", ""),
        "domain": r.get("hub_id", ""),
        "domain_label": r.get("hub_id", ""),
        "setting": r.get("arm", ""),
        "pi_name": r.get("pi_name", ""),
        "institution": r.get("institution", ""),
        "author_role": r.get("author_role", ""),
        "workbooks": r.get("excel_files", []),
        "workbook_count": len(r.get("excel_files", [])),
        "excel_files": r.get("excel_files", []),
        "unpacked_dir": str(UNPACK_DIR / pmcid),
        "dir_name": pmcid,
    }

def scan_iclac_one(r):
    pmcid = r["pmcid"]
    xp = XML_DIR / f"{pmcid}.xml"
    if not xp.exists():
        return []
    txt = xp.read_text(encoding="utf-8", errors="ignore")
    # Strip tags simply
    plain = re.sub(r"<[^>]+>", " ", txt)
    plain = re.sub(r"\s+", " ", plain)
    # Remove references section to avoid citing old papers that used ICLAC lines
    ref_cut = re.split(r"\b(?:References|REFERENCES|Bibliography)\b", plain)
    if len(ref_cut) > 1 and len(ref_cut[0]) > 2000:
        body = ref_cut[0]
    else:
        body = plain
    hits = []
    for name, pat, reg, contam in ICLAC_COMPILED:
        # Special guard for WISH (common English word)
        if name == "WISH":
            matches = [m for m in pat.finditer(body) if any(k in body[max(0,m.start()-60):m.end()+60].lower() for k in ("cell", "line", "atcc", "str", "culture", "amnion"))]
        elif name == "L-02/HL-7702":
            matches = [m for m in pat.finditer(body) if any(k in body[max(0,m.start()-80):m.end()+80].lower() for k in ("cell", "hepat", "liver", "line", "culture", "atcc", "mtt", "cck"))]
        else:
            matches = list(pat.finditer(body))
        if matches:
            ctx = body[max(0, matches[0].start()-120):matches[0].end()+120]
            disclosed = bool(re.search(r"misidentif|contaminat|iclac|cross[- ]?contaminat", ctx, re.I))
            hits.append({
                "hub_id": r["hub_id"],
                "arm": r["arm"],
                "pmcid": pmcid,
                "pmid": r.get("pmid", ""),
                "doi": r.get("doi", ""),
                "year": r.get("year", ""),
                "journal": r.get("journal", ""),
                "pi_name": r.get("pi_name", ""),
                "author_role": r.get("author_role", ""),
                "cell_line": name,
                "reg_id": reg,
                "contaminant": contam,
                "count": len(matches),
                "disclosed": disclosed,
                "context": ctx,
            })
    return hits

def main():
    manifest = json.loads((RES_DIR / "manifest.json").read_text(encoding="utf-8"))
    # Include manually unpacked RAR5 workbooks (e.g., PMC12644131 for Shaochong Zhang)
    for r in manifest:
        if r.get("excel_count", 0) == 0:
            udir = UNPACK_DIR / r["pmcid"]
            if udir.exists():
                found = sorted(str(p) for p in udir.glob("*.xlsx"))
                if found:
                    r["excel_files"] = found
                    r["excel_count"] = len(found)
    log(f"Loaded manifest: {len(manifest)} total papers")

    # 1. OOXML 12-detector Excel scan
    excel_recs = [adapt_excel_rec(r) for r in manifest if r.get("excel_count", 0) > 0]
    log(f"Running 12-detector OOXML Excel scan on {len(excel_recs)} papers (max_workers={MAX_WORKERS})...")
    t0 = time.time()
    excel_results = []
    # Check analyze_paper's expected keys by patching UNPACK_DIR if module uses it
    if hasattr(ooxml_mod, "UNPACK_DIR"):
        ooxml_mod.UNPACK_DIR = UNPACK_DIR
    with concurrent.futures.ProcessPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = {ex.submit(ooxml_mod.analyze_paper, rec): rec for rec in excel_recs}
        for fut in concurrent.futures.as_completed(futs):
            rec = futs[fut]
            try:
                res = fut.result()
                res["hub_id"] = rec["domain"]
                res["arm"] = rec["setting"]
                res["pi_name"] = rec["pi_name"]
                res["author_role"] = rec["author_role"]
                excel_results.append(res)
            except Exception as e:
                log(f"OOXML ERR {rec['pmcid']}: {e}")
    excel_cands = sorted([r for r in excel_results if r.get("score", 0) > 0], key=lambda x: x.get("score", 0), reverse=True)
    (RES_DIR / "excel_scan_all.json").write_text(json.dumps(excel_results, ensure_ascii=False, indent=2), encoding="utf-8")
    (RES_DIR / "excel_candidates.json").write_text(json.dumps(excel_cands, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"OOXML DONE in {time.time()-t0:.1f}s | parsed_papers={len(excel_results)} | workbooks={sum(r.get('parsed_workbooks',0) for r in excel_results)} | score>0={len(excel_cands)}")

    # 2. Closed-form clinical/ML XML scan (m1_scan_v2)
    log(f"Running M1 v2 closed-form clinical XML scan on {len(manifest)} papers...")
    t1 = time.time()
    m1_inputs = [{
        "pmcid": r["pmcid"],
        "pmid": r.get("pmid", ""),
        "doi": r.get("doi", ""),
        "year": r.get("year", ""),
        "pub_year": r.get("year", ""),
        "journal": r.get("journal", ""),
        "arm": r.get("hub_id", ""),
        "institution_id": r.get("hub_id", ""),
        "institution": r.get("institution", ""),
        "xml_path": str(XML_DIR / f"{r['pmcid']}.xml"),
    } for r in manifest if (XML_DIR / f"{r['pmcid']}.xml").exists()]
    if hasattr(m1_mod, "XML_DIR"):
        m1_mod.XML_DIR = XML_DIR
    m1_findings = []
    m1_per_paper = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=MAX_WORKERS) as ex:
        for fut in concurrent.futures.as_completed([ex.submit(m1_mod.scan_one, rec) for rec in m1_inputs]):
            try:
                res = fut.result()
                m1_findings.extend(res.get("findings", []))
                m1_per_paper.append({k: v for k, v in res.items() if k != "findings"})
            except Exception as e:
                log(f"M1 ERR: {e}")
    (RES_DIR / "closedform_xml_findings.json").write_text(json.dumps(m1_findings, ensure_ascii=False, indent=2), encoding="utf-8")
    (RES_DIR / "closedform_xml_per_paper.json").write_text(json.dumps(m1_per_paper, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"M1 XML DONE in {time.time()-t1:.1f}s | papers={len(m1_per_paper)} | papers_with_raw_hits={sum(1 for p in m1_per_paper if p.get('n_raw_findings',0)>0)} | total_raw={len(m1_findings)}")

    # 3. ICLAC v14 Table-1 scan
    log(f"Running ICLAC v14 Table-1 scan on {len(manifest)} XMLs...")
    iclac_hits = []
    for r in manifest:
        iclac_hits.extend(scan_iclac_one(r))
    (RES_DIR / "iclac_hits.json").write_text(json.dumps(iclac_hits, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"ICLAC DONE | hits={len(iclac_hits)}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Cluster C172 Deep Raw-Evidence Verification Gate (0% FP):
  1. Dumps raw workbook headers, exact cloned/tail-locked/midpoint cells, and OOXML <f> tags
  2. Dumps full raw XML tables + footnotes for clinical XML math & row-clone candidates
  3. Dumps raw XML contexts & STR/ATCC sentences for all 3 ICLAC candidates
  4. Queries live PubMed esummary + Crossref API for retraction/errata status
"""
import json
import os
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
import openpyxl
import xlrd

BASE = Path(os.path.expanduser("~/audit_C172_tcm_big4"))
COHORTS = json.loads((BASE / "cohorts_C172.json").read_text(encoding="utf-8"))
OUT_TXT = BASE / "results" / "deep_verify_c172.txt"
OUT_LIVE = BASE / "results" / "live_status_c172.json"

ALL_CAND_PMCS = [
    # Excel (7)
    "PMC13314964", "PMC13136427", "PMC13195958", "PMC13591747",
    "PMC12958734", "PMC12822329", "PMC13339562",
    # XML math (2)
    "PMC13323394", "PMC12958640",
    # ICLAC (3)
    "PMC12866375", "PMC12918210", "PMC13106714",
    # Row clone (2)
    "PMC12918387", "PMC12914991",
]

PAPER_MAP = {}
for hid, info in COHORTS["hubs"].items():
    for p in info["papers"]:
        PAPER_MAP[p["pmcid"]] = p

lines = []


def log(s=""):
    lines.append(s)


def find_file(pmc, filename):
    for p in BASE.rglob(filename):
        if pmc in str(p) or p.name == filename:
            return p
    return None


def find_xml(pmc):
    for cand in [BASE / "xmls" / f"{pmc}.xml", BASE / "downloads" / pmc / f"{pmc}.xml"]:
        if cand.exists():
            return cand
    hits = list(BASE.rglob(f"{pmc}.xml"))
    return hits[0] if hits else None


def txt(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""


# 1. DEEP EXCEL VERIFICATION — PMC13314964 (SHUTCM Nat Commun 2026)
log("=" * 80)
log("EXCEL 1: PMC13314964 (SHUTCM, Nat Commun 2026, Weiwei Liu*) — 41467_2026_72044_MOESM4_ESM.xlsx")
p1 = find_file("PMC13314964", "41467_2026_72044_MOESM4_ESM.xlsx")
if p1:
    wb = openpyxl.load_workbook(p1, data_only=False)
    wbv = openpyxl.load_workbook(p1, data_only=True)
    log(f"  Path: {p1} | Sheets: {wb.sheetnames}")
    for sn in ["Figure 3", "Figure 7"]:
        if sn in wb.sheetnames:
            ws = wbv[sn]
            log(f"  --- Sheet: {sn} (rows={ws.max_row}, cols={ws.max_column}) ---")
            for r in range(1, min(12, ws.max_row + 1)):
                vals = [ws.cell(r, c).value for c in range(1, min(14, ws.max_column + 1))]
                if any(v is not None for v in vals):
                    log(f"    R{r}: {vals}")
    # Check exact cloned blocks reported by scanner
    checks = [
        ("Figure 3", "BQ", 1, 10, "BR", 1, 10),
        ("Figure 7", "B", 50, 62, "J", 34, 46),
        ("Figure 7", "C", 1, 12, "G", 1, 12),
        ("Figure 7", "D", 30, 42, "H", 30, 42),
    ]
    for sn, c1, r1a, r1b, c2, r2a, r2b in checks:
        if sn in wbv.sheetnames:
            ws = wbv[sn]
            col1 = openpyxl.utils.column_index_from_string(c1)
            col2 = openpyxl.utils.column_index_from_string(c2)
            log(f"  [BLOCK] {sn} {c1}{r1a}:{c1}{r1b} vs {c2}{r2a}:{c2}{r2b}")
            log(f"    hdr1: {ws.cell(1, col1).value} | {ws.cell(2, col1).value} | {ws.cell(3, col1).value}")
            log(f"    hdr2: {ws.cell(1, col2).value} | {ws.cell(2, col2).value} | {ws.cell(3, col2).value}")
            for i in range(r1b - r1a + 1):
                v1 = ws.cell(r1a + i, col1).value
                v2 = ws.cell(r2a + i, col2).value
                lbl1 = ws.cell(r1a + i, max(1, col1 - 1)).value
                lbl2 = ws.cell(r2a + i, max(1, col2 - 1)).value
                log(f"    r1={r1a+i}({lbl1}): {repr(v1)}  |  r2={r2a+i}({lbl2}): {repr(v2)}")
    # Also scan ALL sheets for any exact 4+ row high-dp clones and inspect raw OOXML formula count
    with zipfile.ZipFile(p1) as zf:
        f_cnt = 0
        for n in zf.namelist():
            if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"):
                f_cnt += zf.read(n).count(b"<f")
        log(f"  Raw OOXML <f tag count: {f_cnt}")
    # Print Figure 7 rows 33-42 cols A-K to understand panel structure
    if "Figure 7" in wbv.sheetnames:
        ws = wbv["Figure 7"]
        log("  --- Figure 7 panel headers (rows 1-4, 32-36, 52-56) ---")
        for r in [1, 2, 3, 4, 33, 34, 35, 36, 37, 38, 39, 40, 53, 54, 55, 56, 57, 58]:
            if r <= ws.max_row:
                log(f"    R{r}: {[ws.cell(r, c).value for c in range(1, min(14, ws.max_column + 1))]}")
    # Print Figure 3 BQ-BT headers
    if "Figure 3" in wbv.sheetnames:
        ws = wbv["Figure 3"]
        log("  --- Figure 3 cols BP..BU rows 1-10 ---")
        for r in range(1, 11):
            log(f"    R{r}: {[ws.cell(r, c).value for c in range(68, min(74, ws.max_column + 1))]}")

# 2. DEEP EXCEL VERIFICATION — PMC13136427 (GZUCM Nat Commun 2026)
log("\n" + "=" * 80)
log("EXCEL 2: PMC13136427 (GZUCM, Nat Commun 2026, Baojian Wu*) — 41467_2026_70424_MOESM4_ESM.xlsx")
p2 = find_file("PMC13136427", "41467_2026_70424_MOESM4_ESM.xlsx")
if p2:
    wb = openpyxl.load_workbook(p2, data_only=False)
    wbv = openpyxl.load_workbook(p2, data_only=True)
    log(f"  Path: {p2} | Sheets: {wb.sheetnames}")
    if "Fig.S8" in wb.sheetnames:
        ws_f = wb["Fig.S8"]
        ws_v = wbv["Fig.S8"]
        log("  --- Fig.S8 rows 1-30 cols A-K (formula / value) ---")
        for r in range(1, min(31, ws_v.max_row + 1)):
            row_v = [ws_v.cell(r, c).value for c in range(1, min(12, ws_v.max_column + 1))]
            row_f = [ws_f.cell(r, c).value for c in range(1, min(12, ws_f.max_column + 1))]
            if any(x is not None for x in row_v):
                if r in (1, 2, 3, 22, 23, 24, 25, 26, 27):
                    log(f"    R{r} VAL: {row_v}")
                    if any(isinstance(x, str) and x.startswith("=") for x in row_f):
                        log(f"    R{r} FRM: {row_f}")
    if "Fig.2" in wbv.sheetnames:
        ws_v = wbv["Fig.2"]
        ws_f = wb["Fig.2"]
        log("  --- Fig.2 R1-4 cols A-H ---")
        for r in range(1, 5):
            log(f"    R{r} VAL: {[ws_v.cell(r, c).value for c in range(1, 9)]}")
            log(f"    R{r} FRM: {[ws_f.cell(r, c).value for c in range(1, 9)]}")
        log("  --- Fig.2 R285-292 cols BO-BU (BQ:BS midpoint check) ---")
        for r in range(285, min(293, ws_v.max_row + 1)):
            log(f"    R{r}: {[ws_v.cell(r, c).value for c in range(67, min(74, ws_v.max_column + 1))]}")
        log("  --- Fig.2 headers for V, Y, AF, AH, AT, AU ---")
        for cl in ["V", "Y", "AF", "AH", "AT", "AU"]:
            ci = openpyxl.utils.column_index_from_string(cl)
            log(f"    {cl}: R1={ws_v.cell(1,ci).value} | R2={ws_v.cell(2,ci).value} | R3={ws_v.cell(3,ci).value}")

# 3. QUICK SAMPLE OF THE OTHER 5 EXCEL CANDIDATES
for pmc, fn in [
    ("PMC13195958", "13020_2026_1392_MOESM3_ESM.xlsx"),
    ("PMC13591747", "13020_2026_1490_MOESM2_ESM.xlsx"),
    ("PMC12958734", "13020_2026_1350_MOESM5_ESM.xlsx"),
    ("PMC12822329", "13020_2025_1289_MOESM1_ESM.xlsx"),
    ("PMC13339562", "12943_2026_2661_MOESM2_ESM.xls"),
]:
    log("\n" + "=" * 80)
    log(f"EXCEL OTHER: {pmc} — {fn}")
    fp = find_file(pmc, fn)
    if not fp:
        log("  FILE NOT FOUND")
        continue
    if fn.endswith(".xls"):
        bk = xlrd.open_workbook(fp)
        log(f"  Sheets: {bk.sheet_names()}")
        for sn in bk.sheet_names()[:6]:
            sh = bk.sheet_by_name(sn)
            if sh.nrows > 0:
                log(f"  [{sn}] ({sh.nrows}x{sh.ncols}) R0={sh.row_values(0)[:8]}")
                if sh.nrows > 1:
                    log(f"    R1={sh.row_values(1)[:8]}")
                if sh.nrows > 2:
                    log(f"    R2={sh.row_values(2)[:8]}")
    else:
        wbv = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        log(f"  Sheets: {wbv.sheetnames}")
        for sn in wbv.sheetnames[:4]:
            ws = wbv[sn]
            log(f"  [{sn}]")
            for i, row in enumerate(ws.iter_rows(min_row=1, max_row=6, max_col=12, values_only=True)):
                if any(v is not None for v in row):
                    log(f"    R{i+1}: {list(row)}")
        wbv.close()

# 4. XML CLINICAL TABLES: PMC13323394 (GZUCM Sci Rep 2026) & PMC12958640 (NJUCM BMC Cancer 2026)
for pmc, want_tabs in [("PMC13323394", ["Table 2", "Table 6"]), ("PMC12958640", ["Table 3"])]:
    log("\n" + "=" * 80)
    log(f"XML TABLE DUMP: {pmc}")
    xp = find_xml(pmc)
    if not xp:
        log("  XML NOT FOUND")
        continue
    root = ET.parse(xp).getroot()
    for tw in root.findall(".//table-wrap"):
        lbl = txt(tw.find("label"))
        if any(w.lower() in lbl.lower() for w in want_tabs):
            log(f"  === {lbl}: {txt(tw.find('caption'))} ===")
            for tr in tw.findall(".//thead/tr"):
                log("    HDR: " + " | ".join(txt(c) for c in tr))
            for tr in tw.findall(".//tbody/tr"):
                log("    ROW: " + " | ".join(txt(c) for c in tr))
            foot = txt(tw.find("table-wrap-foot"))
            if foot:
                log(f"    FOOT: {foot[:600]}")

# 5. ICLAC v14 RAW XML VERIFICATION
for pmc, target in [("PMC12866375", "L-02/LO2"), ("PMC12918210", "L-02/LO2"), ("PMC13106714", "SMMC-7721")]:
    log("\n" + "=" * 80)
    log(f"ICLAC RAW CHECK: {pmc} ({target})")
    xp = find_xml(pmc)
    if not xp:
        log("  XML NOT FOUND")
        continue
    root = ET.parse(xp).getroot()
    full = txt(root)
    rx = re.compile(r"\b(?:L[- ]?02|LO2)\b" if "L-02" in target else r"\bSMMC[- ]?7721\b", re.I)
    ms = list(rx.finditer(full))
    log(f"  Total mentions in full XML: {len(ms)}")
    for m in ms[:5]:
        log(f"    CTX: ...{full[max(0, m.start()-110):min(len(full), m.end()+110)]}...")
    str_rx = re.compile(r".{0,100}(?:short tandem repeat|STR\s+(?:profil|authenticat|verif|identif|analysis)|ATCC|mycoplasma|ICLAC|authenticated).{0,120}", re.I)
    sm = list(str_rx.finditer(full))
    log(f"  ATCC/STR/auth sentences found: {len(sm)}")
    for m in sm[:5]:
        log(f"    AUTH: {m.group(0)}")

# 6. LIVE PUBMED ESUMMARY + CROSSREF RETRACTION/ERRATA CHECK
log("\n" + "=" * 80)
log("LIVE STATUS CHECK (PubMed esummary + Crossref)")
live_status = {}
pmids = [PAPER_MAP[p]["pmid"] for p in ALL_CAND_PMCS if p in PAPER_MAP]
url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={','.join(pmids)}&retmode=json"
req = urllib.request.Request(url, headers={"User-Agent": "ScientificIntegrityAudit/C172"})
esum = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8")).get("result", {})

for pmc in ALL_CAND_PMCS:
    p = PAPER_MAP.get(pmc)
    if not p:
        continue
    pmid = p["pmid"]
    doi = p["doi"]
    rec = esum.get(pmid, {})
    pubtypes = rec.get("pubtype", [])
    refs = rec.get("references", [])
    pm_err = [r for r in refs if any(k in (r.get("reftype") or "").lower() for k in ("retract", "erratum", "corrigend", "expression", "comment"))]
    cr_updates = []
    if doi:
        try:
            cr_url = f"https://api.crossref.org/works/{urllib.request.quote(doi)}"
            cr_req = urllib.request.Request(cr_url, headers={"User-Agent": "ScientificIntegrityAudit/C172 (mailto:audit@example.org)"})
            cr_j = json.loads(urllib.request.urlopen(cr_req, timeout=20).read().decode("utf-8")).get("message", {})
            cr_updates = cr_j.get("updated-by", []) or cr_j.get("relation", {}).get("has-correction", [])
        except Exception as e:
            cr_updates = [{"error": str(e)}]
        time.sleep(0.25)
    st = {
        "pmcid": pmc,
        "pmid": pmid,
        "doi": doi,
        "pubtypes": pubtypes,
        "pubmed_err_ret_refs": pm_err,
        "crossref_updates": cr_updates,
        "retracted": any("retract" in x.lower() for x in pubtypes),
    }
    live_status[pmc] = st
    log(f"  {pmc} | pmid={pmid} | doi={doi} | retracted={st['retracted']} | pm_refs={len(pm_err)} | cr_upd={cr_updates}")

OUT_TXT.write_text("\n".join(lines), encoding="utf-8")
OUT_LIVE.write_text(json.dumps(live_status, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Wrote {OUT_TXT} ({len(lines)} lines) and {OUT_LIVE}")

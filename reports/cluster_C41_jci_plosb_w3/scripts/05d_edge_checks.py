#!/usr/bin/env python3
"""
05d_edge_checks.py
Targeted 15-second edge-case resolution on R2:
1) Exact panel/row check for PMC12875582 Panel I (where do 1.627604 & 2.812500 ratios hold?)
2) Full captions for PMC13537684 Fig 6, PMC13221233 Fig 2, PMC13528938 Fig 4, PMC13432146 Fig 7,
   PMC13795799 Fig 1, PMC13375009 Fig 2 & 6, PMC12827465 Methods (GC-MS wax)
3) Real metadata (PMID/DOI/Authors) from part1_c41_papers.json & part2_harvest_manifest.json
   for PMC9584821, PMC10761945, PMC12827465 + ALL finalists (fixing cited-ref DOI bug!)
4) PMC10761945 SFig2 vs SFig7 exact sheet dump
5) PMC13574146 Supplemental Figure 8 all exact duplicate rows
6) PMC13649122 Fig 7C rows 102..152 full count of sequential keyboard decimals
7) Quick inspection of ALL uninspected step4b ratio_hits so ZERO L1s are missed!
"""
import json, re, time, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
OUT = BASE / "results" / "verify_05d_edge_checks.txt"
lines = []
def log(s=""):
    print(s, flush=True)
    lines.append(s)

def find_dir(pid):
    for r in [BASE / "xlsx_part1", BASE / "xlsx_part2"]:
        for d in r.rglob(pid):
            if d.is_dir(): return d
    return None

def load_pmc_xml(pid):
    for p in list((BASE / "pmc_xml_part1").rglob(f"{pid}.xml")) + [BASE / "cache_pmc_xml" / f"{pid}.xml"]:
        if p.exists() and p.stat().st_size > 500:
            return p.read_text(encoding="utf-8", errors="replace")
    return ""

def get_full_caption(xml_txt, fig_substr):
    if not xml_txt: return []
    root = ET.fromstring(xml_txt)
    res = []
    for tag in ["fig", "supplementary-material"]:
        for el in root.findall(f".//{tag}"):
            lbl = " ".join("".join(el.find("label").itertext()).split()) if el.find("label") is not None else ""
            cap = " ".join("".join(el.find("caption").itertext()).split()) if el.find("caption") is not None else ""
            if fig_substr.lower() in lbl.lower():
                res.append((lbl, cap))
    return res

def fetch_pubmed_true(pmid):
    pmid = str(pmid).replace("PMID_", "").strip()
    cache = BASE / "cache_pubmed_xml" / f"{pmid}.xml"
    if cache.exists() and cache.stat().st_size > 200:
        txt = cache.read_text(encoding="utf-8", errors="replace")
    else:
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
        req = urllib.request.Request(url, headers={"User-Agent": "PaperAuditResearch/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            txt = resp.read().decode("utf-8", errors="replace")
        time.sleep(0.6)
        if "<PubmedArticle" in txt:
            cache.write_text(txt, encoding="utf-8")
    root = ET.fromstring(txt)
    art = root.find(".//PubmedArticle")
    title = "".join(art.find(".//ArticleTitle").itertext()).strip()
    journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
    year = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
    doi = ""; pmcid = ""
    for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
        if aid.attrib.get("IdType") == "doi": doi = (aid.text or "").strip()
        elif aid.attrib.get("IdType") == "pmc": pmcid = (aid.text or "").strip()
    authors = [f"{(a.findtext('ForeName') or '').strip()} {(a.findtext('LastName') or '').strip()}".strip()
               for a in art.findall(".//AuthorList/Author")]
    grants = [(g.findtext("GrantID") or "").strip() for g in art.findall(".//GrantList/Grant") if g.findtext("GrantID")]
    return {"pmid": pmid, "pmcid": pmcid, "doi": doi, "journal": journal, "year": year,
            "title": title, "authors_n": len(authors), "first2": authors[:2], "last4": authors[-4:], "grants": grants}

# 1) PMC12875582 Panel I deep check
log("=== 1. PMC12875582 Panel I (where do 1.627604 and 2.812500 hold?) ===")
d = find_dir("PMC12875582")
fn = d / "pbio.3003609.s022.xlsx"
wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
ws = wb["Panel I"]
rows = list(ws.iter_rows(values_only=True))
wb.close()
log(f"Total rows={len(rows)}, Header={rows[0]}")
# Segment ratio matches across chunks of 200 rows
for start in range(1, len(rows), 250):
    end = min(len(rows), start + 250)
    cb_ok = 0; db_ok = 0; valid = 0
    for r in rows[start:end]:
        b, c, dv = r[1], r[2], r[3]
        if all(isinstance(x, (int, float)) for x in (b, c, dv)) and abs(b) > 1e-5:
            valid += 1
            if abs(c/b - 1.627604) < 0.002: cb_ok += 1
            if abs(dv/b - 2.8125) < 0.002: db_ok += 1
    t0 = rows[start][0]; t1 = rows[end-1][0]
    log(f"  Rows {start+1:4d}-{end:4d} (Time {t0:6.2f}..{t1:6.2f}): C/B=1.6276: {cb_ok:3d}/{valid:3d} | D/B=2.8125: {db_ok:3d}/{valid:3d}")
# Find exact transition row!
for i in range(1, len(rows)):
    r = rows[i]
    b, c, dv = r[1], r[2], r[3]
    if all(isinstance(x, (int, float)) for x in (b, c, dv)) and abs(b) > 1e-5:
        if abs(c/b - 1.627604) > 0.005:
            log(f"  First divergence from C/B=1.6276 at Row {i+1} (Time={r[0]}): B={b}, C={c} (C/B={c/b:.6f}), D={dv} (D/B={dv/b:.6f})")
            for j in range(max(1, i-3), min(len(rows), i+8)):
                rr = rows[j]
                log(f"    R{j+1:04d} t={rr[0]}: B={rr[1]} C={rr[2]} D={rr[3]} E={rr[4]} F={rr[5]}")
            break
# Also check correlation / linear relation across ALL 3533 rows for B, C, D, E, F!
import numpy as np
arr = np.array([[float(r[k]) for k in range(1, 6)] for r in rows[1:] if all(isinstance(r[k], (int, float)) for k in range(1, 6))])
corr = np.corrcoef(arr.T)
log(f"  All-3533-row Pearson correlation matrix (B,C,D,E,F):\n{np.round(corr, 6)}")
# Check min values (peak inward currents!)
log(f"  Min (peak) per col (B..F): {np.round(arr.min(axis=0), 6)} at row indices {arr.argmin(axis=0)+2}")
# Check PMC caption for s022 / Panel I
xml_txt = load_pmc_xml("PMC12875582")
for lbl, cap in get_full_caption(xml_txt, "Fig"):
    if "7.8" in cap or "15.6" in cap or "31.2" in cap or "oocyte" in cap.lower() or "current" in cap.lower() or "s022" in cap.lower() or "(I)" in cap or "I," in cap:
        log(f"  PMC12875582 Caption [{lbl}]: {cap[:900]}")

# 2) Full captions for edge cases
log("\n=== 2. FULL CAPTIONS FOR EDGE CASES ===")
for pid, fsub in [
    ("PMC13537684", "Fig 6"),
    ("PMC13221233", "Figure 2"),
    ("PMC13528938", "Figure 4"),
    ("PMC13432146", "Fig 7"),
    ("PMC13795799", "Fig 1"),
    ("PMC13375009", "Fig 2"),
    ("PMC13375009", "Fig 6"),
]:
    xml_txt = load_pmc_xml(pid)
    for lbl, cap in get_full_caption(xml_txt, fsub):
        if lbl.lower() == fsub.lower() or lbl.lower().startswith(fsub.lower()):
            log(f"  [{pid} :: {lbl}]: {cap}")

# 2b) PMC12827465 Methods wax extraction/GC-MS text
log("\n=== 2b. PMC12827465 GC-MS WAX METHODS ===")
xml_w = load_pmc_xml("PMC12827465")
if xml_w:
    root = ET.fromstring(xml_w)
    for sec in root.findall(".//sec"):
        st = "".join(sec.find("title").itertext()) if sec.find("title") is not None else ""
        if any(k in st.lower() for k in ["wax", "gc-ms", "lipid", "cuticular"]):
            txt = " ".join("".join(sec.itertext()).split())
            log(f"  Sec [{st}]: {txt[:1200]}")

# 3) Real Part-1 metadata for PMC9584821, PMC10761945, PMC12827465 + check ALL finalists' TRUE DOIs
log("\n=== 3. TRUE METADATA (PMID/DOI/AUTHORS) FROM MANIFESTS & PUBMEDDATA ===")
p1 = json.loads((BASE / "metadata" / "part1_c41_papers.json").read_text())
p1_map = {}
for lab, lst in (p1.items() if isinstance(p1, dict) else [("all", p1)]):
    if isinstance(lst, list):
        for it in lst:
            if isinstance(it, dict):
                if it.get("pmcid"): p1_map[it["pmcid"]] = (lab, it)
                if it.get("pmid"): p1_map[f"PMID_{it['pmid']}"] = (lab, it)

p2 = json.loads((BASE / "metadata" / "part2_harvest_manifest.json").read_text())
p2_map = {}
def idx2(o):
    if isinstance(o, list):
        for x in o: idx2(x)
    elif isinstance(o, dict):
        if o.get("pmcid"): p2_map[o["pmcid"]] = o
        for v in o.values():
            if isinstance(v, (list, dict)): idx2(v)
idx2(p2)

check_ids = [
    "PMID_41419666", "PMID_42192197", "PMID_36203054",
    "PMID_41073667", "PMC9605972", "PMC10761945", "PMID_40781141",
    "PMID_29358703", "PMC9584821", "PMC12827465",
    "PMC13367968", "PMC13626824", "PMC13178652", "PMC13574151", "PMC13668642",
    "PMC13221233", "PMC13574146", "PMC13626821", "PMC13528938",
    "PMC12851441", "PMC13541193", "PMC13649122", "PMC13075795", "PMC12978566",
    "PMC13178990", "PMC13537684", "PMC12875582", "PMC13229367", "PMC13795799"
]
for cid in check_ids:
    pmid = ""
    if cid in p1_map:
        lab, it = p1_map[cid]
        pmid = str(it.get("pmid", ""))
    elif cid in p2_map:
        pmid = str(p2_map[cid].get("pmid", ""))
    elif cid.startswith("PMID_"):
        pmid = cid.replace("PMID_", "")
    if pmid:
        info = fetch_pubmed_true(pmid)
        log(f"  {cid:15s} | PMID={info['pmid']} | PMC={info['pmcid']} | DOI={info['doi']} | {info['journal']} {info['year']} | Last4={info['last4']} | Grants={info['grants'][:4]}")
    else:
        log(f"  {cid:15s} | NO PMID FOUND IN MANIFESTS")

# 4) PMC10761945 SFig2 vs SFig7 exact sheet dump
log("\n=== 4. PMC10761945 SFig2 vs SFig7 EXACT CELL DUMP ===")
d107 = find_dir("PMC10761945")
for fn in sorted(d107.rglob("*.xlsx")):
    wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
    log(f"  File {fn.name}: sheets={wb.sheetnames}")
    for sh in wb.sheetnames:
        if any(k in sh.lower() for k in ["sfig2", "sfig7", "sfig 2", "sfig 7", "supp", "fig. 2", "fig. 7"]):
            ws = wb[sh]
            for r_i, row in enumerate(ws.iter_rows(values_only=True), 1):
                if r_i <= 15 and any(x is not None for x in row):
                    vals = [f"C{c_i}={repr(v)[:24]}" for c_i, v in enumerate(row, 1) if v is not None][:12]
                    log(f"    {sh} R{r_i:02d}: " + " | ".join(vals))
    wb.close()

# 5) PMC13574146 Supplemental Figure 8 ALL duplicate rows
log("\n=== 5. PMC13574146 Supplemental Figure 8 DUPLICATE ROW CHECK ===")
d135 = find_dir("PMC13574146")
fn135 = list(d135.rglob("*.xlsx"))[0]
wb = openpyxl.load_workbook(fn135, data_only=True, read_only=True)
ws = wb["Supplemental Figure 8"]
rows8 = list(ws.iter_rows(values_only=True))
wb.close()
for i, r in enumerate(rows8, 1):
    # Print header rows or check exact match of B:I or N:V with any other row
    if r and r[0] and isinstance(r[0], str) and ("Supp" in r[0] or "Admin" in r[0]):
        log(f"  R{i:02d} HDR: {[x for x in r[:25] if x is not None]}")
for i in range(len(rows8)):
    for j in range(i + 1, len(rows8)):
        # Check left block (cols 1..12) and right block (cols 13..25)
        for blk_name, c1, c2 in [("Left(B:M)", 1, 13), ("Right(N:Z)", 13, 26)]:
            v1 = [rows8[i][c] for c in range(c1, min(c2, len(rows8[i]))) if isinstance(rows8[i][c], (int, float))]
            v2 = [rows8[j][c] for c in range(c1, min(c2, len(rows8[j]))) if isinstance(rows8[j][c], (int, float))]
            if len(v1) >= 6 and v1 == v2:
                log(f"  EXACT ROW DUP {blk_name}: R{i+1} (t={rows8[i][0]}) == R{j+1} (t={rows8[j][0]}), len={len(v1)}, vals={v1[:8]}")

# 6) PMC13649122 Fig 7C rows 102..152 full count
log("\n=== 6. PMC13649122 Fig 7C ROWS 102..155 KEYBOARD SEQUENCE COUNT ===")
d136 = find_dir("PMC13649122")
fn136 = d136 / "pbio.3004016.s027.xlsx"
wb = openpyxl.load_workbook(fn136, data_only=True, read_only=True)
ws = wb["Fig 7C"]
rows7c = list(ws.iter_rows(values_only=True))
wb.close()
seq_pats = ["1234", "2345", "3456", "4567", "5678", "6789", "7890", "8901", "9012",
            "9876", "8765", "7654", "6543", "5432", "4321", "3210", "2109", "1098", "0987"]
e_pre = 0; e_post = 0; e_post_tot = 0; b_post_4dec = 0
post_samples = []
for idx in range(2, len(rows7c)):
    r_num = idx + 1
    b, e = rows7c[idx][1], rows7c[idx][4]
    if isinstance(e, float):
        s = f"{e:.8f}".rstrip("0")
        has_seq = any(p in s for p in seq_pats)
        if r_num < 102:
            if has_seq: e_pre += 1
        else:
            e_post_tot += 1
            if has_seq:
                e_post += 1
                post_samples.append((r_num, rows7c[idx][0], e))
    if r_num >= 102 and isinstance(b, float):
        sb = f"{b:.8f}".rstrip("0")
        if "." in sb and len(sb.split(".")[1]) <= 4:
            b_post_4dec += 1
log(f"  Fig 7C Col E (nsif-1;elt-3): rows 3..101 (#1..#99) seq_hits={e_pre}/99 | rows 102..{len(rows7c)} (#100..#150) seq_hits={e_post}/{e_post_tot}!! Col B <=4 decimals in #100..#150: {b_post_4dec}/{e_post_tot}")
log(f"  Sample R131..R152 Col E: {[(x[0], x[2]) for x in post_samples if x[0] >= 131]}")

# 7) Inspect ALL unexamined step4b ratio_hits so ZERO L1s escape!
log("\n=== 7. AUDIT ALL UNEXAMINED STEP4B RATIO_HITS ===")
already = set(check_ids) | {"PMC6488588", "PMC13136490", "PMC9849336", "PMID_35318444", "PMC13089896", "PMC13132371"}
s4b = json.loads((BASE / "results" / "step4b_recovery_and_extra.json").read_text())
for item in s4b:
    pid = item.get("paper_id") or item.get("pmcid") or item.get("id")
    rh = item.get("ratio_hits", [])
    if rh and pid not in already:
        log(f"  UNEXAMINED RATIO PAPER: {pid} ({len(rh)} hits)")
        for h in rh[:5]:
            log(f"    {str(h)[:220]}")

OUT.write_text("\n".join(lines), encoding="utf-8")
log(f"\nDONE 05d! Saved {OUT}")

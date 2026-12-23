#!/usr/bin/env python3
"""
05c_final_xml_caption_proof.py
Deep raw-OOXML (<v>/<f>), full-block math proof, PubMed author/correction metadata,
Retraction Watch cross-check, and PMC XML figure caption extraction for ALL
Part-1 (Cluster C41) and Part-2 (Wave-3 JCI / PLOS Biology) finalists.
"""
import os, re, json, time, math, zipfile, sqlite3
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict
import urllib.request
import urllib.parse
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
RW_DB = Path("/home/auditor/10T3/paper_audit/retraction_watch.sqlite")
OUT_TXT = BASE / "results" / "verify_05c_final_proof.txt"
OUT_JSON = BASE / "results" / "verify_05c_final_proof.json"

out_lines = []
def log(s=""):
    print(s, flush=True)
    out_lines.append(s)

# ---------------------------------------------------------
# Helpers: NCBI PubMed / PMC XML fetching with polite rate limit
# ---------------------------------------------------------
PMC_CACHE = BASE / "cache_pmc_xml"
PMC_CACHE.mkdir(exist_ok=True)
PM_CACHE = BASE / "cache_pubmed_xml"
PM_CACHE.mkdir(exist_ok=True)

def http_get(url, retries=3, sleep_s=0.6):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "PaperAuditResearch/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read().decode("utf-8", errors="replace")
            time.sleep(sleep_s)
            return data
        except Exception as e:
            time.sleep(1.5 * (attempt + 1))
    return ""

def fetch_pubmed_meta(pmid):
    pmid = str(pmid).replace("PMID_", "").strip()
    cache = PM_CACHE / f"{pmid}.xml"
    if cache.exists() and cache.stat().st_size > 200:
        xml_txt = cache.read_text(encoding="utf-8", errors="replace")
    else:
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
        xml_txt = http_get(url)
        if xml_txt.startswith("<") and "<PubmedArticle" in xml_txt:
            cache.write_text(xml_txt, encoding="utf-8")
    info = {"pmid": pmid, "title": "", "journal": "", "year": "", "doi": "", "pmcid": "",
            "authors": [], "affiliations": [], "grants": [], "comments_corrections": [], "abstract": ""}
    if not xml_txt or "<PubmedArticle" not in xml_txt:
        return info
    try:
        root = ET.fromstring(xml_txt)
        art = root.find(".//PubmedArticle")
        if art is None:
            return info
        t = art.find(".//ArticleTitle")
        if t is not None:
            info["title"] = "".join(t.itertext()).strip()
        j = art.find(".//Journal/ISOAbbreviation")
        if j is None:
            j = art.find(".//Journal/Title")
        if j is not None:
            info["journal"] = (j.text or "").strip()
        y = art.find(".//Journal/JournalIssue/PubDate/Year")
        if y is None:
            y = art.find(".//Journal/JournalIssue/PubDate/MedlineDate")
        if y is not None:
            info["year"] = (y.text or "").strip()[:4]
        for aid in art.findall(".//ArticleId"):
            if aid.attrib.get("IdType") == "doi":
                info["doi"] = (aid.text or "").strip()
            elif aid.attrib.get("IdType") == "pmc":
                info["pmcid"] = (aid.text or "").strip()
        for au in art.findall(".//AuthorList/Author"):
            ln = (au.findtext("LastName") or "").strip()
            fn = (au.findtext("ForeName") or "").strip()
            name = f"{fn} {ln}".strip()
            affs = ["".join(a.itertext()).strip() for a in au.findall("AffiliationInfo/Affiliation")]
            info["authors"].append({"name": name, "affs": affs})
            for a in affs:
                if a and a not in info["affiliations"]:
                    info["affiliations"].append(a)
        for g in art.findall(".//GrantList/Grant"):
            gid = (g.findtext("GrantID") or "").strip()
            ag = (g.findtext("Agency") or "").strip()
            if gid:
                info["grants"].append(f"{gid} ({ag})" if ag else gid)
        for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            rt = cc.attrib.get("RefType", "")
            cp = (cc.findtext("PMID") or "").strip()
            rs = (cc.findtext("RefSource") or "").strip()
            info["comments_corrections"].append({"type": rt, "pmid": cp, "source": rs})
        abs_parts = ["".join(a.itertext()).strip() for a in art.findall(".//Abstract/AbstractText")]
        info["abstract"] = " ".join(abs_parts)[:800]
    except Exception as e:
        info["error"] = str(e)
    return info

def fetch_pmc_xml(pmcid):
    if not pmcid or not pmcid.startswith("PMC"):
        return ""
    # Check existing downloaded pmc_xml_part1 first
    for p in list((BASE / "pmc_xml_part1").rglob(f"{pmcid}.xml")) + [PMC_CACHE / f"{pmcid}.xml"]:
        if p.exists() and p.stat().st_size > 500:
            return p.read_text(encoding="utf-8", errors="replace")
    # Try AWS S3 OA bucket first (zero rate limit), fallback to NCBI efetch
    xml_txt = ""
    try:
        # List S3 prefix for .xml
        list_url = f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.1/{pmcid}.xml"
        # Simpler: NCBI efetch db=pmc
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml"
        xml_txt = http_get(url, sleep_s=0.65)
        if xml_txt.startswith("<") and "<article" in xml_txt[:2000]:
            (PMC_CACHE / f"{pmcid}.xml").write_text(xml_txt, encoding="utf-8")
            return xml_txt
    except Exception:
        pass
    return xml_txt

def extract_pmc_captions_and_authors(xml_txt, keywords=None):
    res = {"corresp": [], "funding": [], "captions": {}, "matched_paras": []}
    if not xml_txt or "<article" not in xml_txt[:3000]:
        return res
    try:
        root = ET.fromstring(xml_txt)
        for c in root.findall(".//corresp"):
            res["corresp"].append(" ".join("".join(c.itertext()).split()))
        for f in root.findall(".//funding-group"):
            res["funding"].append(" ".join("".join(f.itertext()).split())[:600])
        for fig in root.findall(".//fig"):
            lbl = " ".join("".join(fig.find("label").itertext()).split()) if fig.find("label") is not None else fig.attrib.get("id", "")
            cap = " ".join("".join(fig.find("caption").itertext()).split()) if fig.find("caption") is not None else ""
            if lbl or cap:
                res["captions"][lbl] = cap[:1200]
        for sm in root.findall(".//supplementary-material"):
            lbl = " ".join("".join(sm.find("label").itertext()).split()) if sm.find("label") is not None else sm.attrib.get("id", "")
            cap = " ".join("".join(sm.find("caption").itertext()).split()) if sm.find("caption") is not None else ""
            if lbl or cap:
                res["captions"][f"SUPP:{lbl}"] = cap[:800]
        if keywords:
            for p in root.findall(".//body//p"):
                txt = " ".join("".join(p.itertext()).split())
                for kw in keywords:
                    if kw.lower() in txt.lower():
                        res["matched_paras"].append(f"[{kw}] {txt[:700]}")
                        break
            res["matched_paras"] = res["matched_paras"][:12]
    except Exception as e:
        res["error"] = str(e)
    return res

def check_rw(pmid, doi):
    if not RW_DB.exists():
        return []
    hits = []
    try:
        con = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
        cur = con.cursor()
        tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
        tbl = tables[0]
        cols = [r[1] for r in cur.execute(f"PRAGMA table_info({tbl})").fetchall()]
        if pmid:
            p_clean = str(pmid).replace("PMID_", "").strip()
            for col in cols:
                if "pmid" in col.lower() and "orig" in col.lower():
                    rows = cur.execute(f"SELECT * FROM {tbl} WHERE CAST({col} AS TEXT)=?", (p_clean,)).fetchall()
                    for r in rows:
                        hits.append(dict(zip(cols, r)))
        if doi and not hits:
            for col in cols:
                if "doi" in col.lower() and "orig" in col.lower():
                    rows = cur.execute(f"SELECT * FROM {tbl} WHERE LOWER({col})=LOWER(?)", (doi,)).fetchall()
                    for r in rows:
                        hits.append(dict(zip(cols, r)))
        con.close()
    except Exception as e:
        return [{"error": str(e)}]
    return hits

# ---------------------------------------------------------
# Raw OOXML inspection: read EXACT <v> and <f> from .xlsx zip
# ---------------------------------------------------------
def inspect_raw_ooxml(xlsx_path, target_sheet=None, cell_refs=None):
    """Returns dict of sheet_name -> {cell_ref: (raw_v, raw_f)} for given sheet/cells, plus formula count."""
    xlsx_path = Path(xlsx_path)
    out = {"file": xlsx_path.name, "sheets": {}}
    if not xlsx_path.exists() or xlsx_path.suffix.lower() != ".xlsx":
        return out
    try:
        with zipfile.ZipFile(xlsx_path, "r") as z:
            # Map sheet name -> target xml path
            wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
            rels_xml = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
            rid_map = {r.attrib["Id"]: r.attrib["Target"] for r in rels_xml}
            ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                  "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
            for sh in wb_xml.findall(".//m:sheets/m:sheet", ns):
                sname = sh.attrib["name"]
                if target_sheet and sname.strip().lower() != target_sheet.strip().lower() and target_sheet.strip().lower() not in sname.strip().lower():
                    continue
                rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                tgt = rid_map.get(rid, "")
                if not tgt:
                    continue
                if tgt.startswith("/"):
                    xml_path = tgt.lstrip("/")
                elif tgt.startswith("xl/"):
                    xml_path = tgt
                else:
                    xml_path = "xl/" + tgt
                if xml_path not in z.namelist():
                    continue
                sroot = ET.fromstring(z.read(xml_path))
                n_formulas = 0
                sample_formulas = []
                cell_data = {}
                for c in sroot.findall(".//m:c", ns):
                    ref = c.attrib.get("r", "")
                    f_el = c.find("m:f", ns)
                    v_el = c.find("m:v", ns)
                    f_txt = f_el.text if f_el is not None else None
                    v_txt = v_el.text if v_el is not None else None
                    if f_el is not None:
                        n_formulas += 1
                        if len(sample_formulas) < 15:
                            sample_formulas.append((ref, f_txt, v_txt))
                    if cell_refs is None or ref in cell_refs:
                        if v_txt is not None or f_txt is not None:
                            cell_data[ref] = (v_txt, f_txt)
                out["sheets"][sname] = {
                    "total_formulas_in_sheet": n_formulas,
                    "sample_formulas": sample_formulas,
                    "cells": cell_data if cell_refs else {}
                }
    except Exception as e:
        out["error"] = str(e)
    return out

def find_paper_dir(paper_id):
    for root in [BASE / "xlsx_part1", BASE / "xlsx_part2"]:
        if not root.exists():
            continue
        for d in root.rglob(paper_id):
            if d.is_dir():
                return d
    return None

def resolve_sheet(wb, target):
    if target in wb.sheetnames:
        return target
    t_strip = target.strip().lower()
    for s in wb.sheetnames:
        if s.strip().lower() == t_strip:
            return s
    for s in wb.sheetnames:
        if t_strip in s.strip().lower() or s.strip().lower() in t_strip:
            return s
    # Token overlap match (e.g. 'S3B Fig' <-> 'Fig. S3B' or 'S3B')
    toks = [w for w in re.split(r'[^a-z0-9]+', t_strip) if w and w not in ('fig', 'figure', 'data', 'for', 'source')]
    for s in wb.sheetnames:
        sl = s.lower()
        if toks and all(t in sl for t in toks):
            return s
    raise KeyError(f"Sheet {target} not in {wb.sheetnames}")

def load_sheet_grid(xlsx_path, sheet_name):
    wb_v = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(xlsx_path, data_only=False, read_only=True)
    real_name = resolve_sheet(wb_v, sheet_name)
    ws_v = wb_v[real_name]
    ws_f = wb_f[real_name]
    grid_v = {}
    grid_f = {}
    for r_idx, row in enumerate(ws_v.iter_rows(values_only=True), 1):
        for c_idx, val in enumerate(row, 1):
            if val is not None:
                grid_v[(r_idx, c_idx)] = val
    for r_idx, row in enumerate(ws_f.iter_rows(values_only=True), 1):
        for c_idx, val in enumerate(row, 1):
            if isinstance(val, str) and val.startswith("="):
                grid_f[(r_idx, c_idx)] = val
    wb_v.close()
    wb_f.close()
    return grid_v, grid_f

def col_letter(c):
    s = ""
    while c > 0:
        c, r = divmod(c - 1, 26)
        s = chr(65 + r) + s
    return s

def dump_block(grid_v, grid_f, r1, r2, c1, c2, title=""):
    if title:
        log(f"  [{title}]")
    for r in range(r1, r2 + 1):
        parts = []
        for c in range(c1, c2 + 1):
            v = grid_v.get((r, c))
            if v is not None:
                cl = col_letter(c)
                if isinstance(v, float):
                    vs = f"{v:.8g}"
                else:
                    vs = repr(str(v)[:36])
                if (r, c) in grid_f:
                    vs += f"[F:{grid_f[(r,c)]}]"
                parts.append(f"{cl}={vs}")
        if parts:
            log(f"    R{r:03d}: " + " | ".join(parts))

# ---------------------------------------------------------
# First check if step4b_recovery_and_extra.json had ANY uninspected papers
# ---------------------------------------------------------
log("=" * 90)
log("SECTION 0: DOUBLE-CHECK STEP4B EXTRA ENGINE CANDIDATES NOT YET IN VERIFY DUMPS")
log("=" * 90)
s4b = json.loads((BASE / "results" / "step4b_recovery_and_extra.json").read_text())
if isinstance(s4b, list):
    log(f"  step4b is a list of {len(s4b)} entries")
    for item in s4b:
        if isinstance(item, dict):
            pid = item.get("paper_id") or item.get("pmcid") or item.get("id")
            ef_c = len(item.get("ef_recovered", [])) if isinstance(item.get("ef_recovered"), list) else 0
            r_c = len(item.get("ratio_hits", [])) if isinstance(item.get("ratio_hits"), list) else 0
            i_c = len(item.get("int_prefix_hits", [])) if isinstance(item.get("int_prefix_hits"), list) else 0
            d_c = len(item.get("intra_col_dup_hits", [])) if isinstance(item.get("intra_col_dup_hits"), list) else 0
            if ef_c + r_c + i_c + d_c > 0:
                log(f"    {pid}: ef={ef_c}, ratio={r_c}, int_pref={i_c}, intra_dup={d_c}")
elif isinstance(s4b, dict):
    for k, v in s4b.items():
        log(f"  step4b key '{k}': type={type(v).__name__}, len={len(v) if hasattr(v,'__len__') else 1}")

# Load manifests to map paper_id -> pmid/pmcid/doi/title
part1_meta = json.loads((BASE / "metadata" / "part1_c41_papers.json").read_text())
p1_by_id = {}
if isinstance(part1_meta, dict):
    for lab, papers in part1_meta.items():
        if isinstance(papers, list):
            for p in papers:
                if not isinstance(p, dict): continue
                pid = p.get("pmcid") or f"PMID_{p.get('pmid','')}"
                p["_lab"] = lab
                p1_by_id[pid] = p
                if p.get("pmid"):
                    p1_by_id[f"PMID_{p['pmid']}"] = p
                if p.get("pmcid"):
                    p1_by_id[p["pmcid"]] = p
elif isinstance(part1_meta, list):
    for p in part1_meta:
        if not isinstance(p, dict): continue
        pid = p.get("pmcid") or f"PMID_{p.get('pmid','')}"
        p1_by_id[pid] = p
        if p.get("pmid"): p1_by_id[f"PMID_{p['pmid']}"] = p
        if p.get("pmcid"): p1_by_id[p["pmcid"]] = p

part2_man = json.loads((BASE / "metadata" / "part2_harvest_manifest.json").read_text())
p2_by_id = {}
def _index_p2(obj):
    if isinstance(obj, list):
        for it in obj: _index_p2(it)
    elif isinstance(obj, dict):
        if obj.get("pmcid"):
            p2_by_id[obj["pmcid"]] = obj
        for vv in obj.values():
            if isinstance(vv, (list, dict)):
                _index_p2(vv)
_index_p2(part2_man)

def get_meta(pid):
    if pid in p1_by_id:
        return p1_by_id[pid]
    if pid in p2_by_id:
        return p2_by_id[pid]
    return {}

proof_records = {}

# =========================================================
# SECTION 1: PART 1 — CLUSTER C41 FINALISTS (10 PAPERS)
# =========================================================
log("\n" + "=" * 90)
log("SECTION 1: PART 1 — CLUSTER C41 DEEP CELL-BY-CELL + RAW XML + CORRECTION PROOF")
log("=" * 90)

# 1.1 Jie Zhang — PMID_41419666 (Nature Aging 2026)
def verify_41419666():
    pid = "PMID_41419666"
    log(f"\n>>> [C41_L1 Jie Zhang] {pid} (Nature Aging 2026)")
    pm = fetch_pubmed_meta("41419666")
    rw = check_rw("41419666", pm["doi"])
    log(f"  Title: {pm['title']}")
    log(f"  Journal/Year/DOI/PMC: {pm['journal']} {pm['year']} | DOI={pm['doi']} | PMC={pm['pmcid']} | RW={len(rw)}")
    log(f"  Authors ({len(pm['authors'])}): first={pm['authors'][:2] if pm['authors'] else []}, last3={[a['name'] for a in pm['authors'][-3:]]}")
    log(f"  Grants: {pm['grants']} | CC: {pm['comments_corrections']}")
    d = find_paper_dir(pid)
    f9 = d / "43587_2025_1026_MOESM9_ESM.xlsx"
    gv, gf = load_sheet_grid(f9, "ExData Fig. 3")
    dump_block(gv, gf, 49, 60, 6, 16, "MOESM9::ExData Fig. 3 (R49:60 C6:16 = ExData Fig.3k vs 3m)")
    # Exact cell-by-cell comparison G53:J58 vs L53:O58
    exact_cnt = 0
    int_shift_cnt = 0
    pairs = []
    cells_to_check = set()
    for r in range(53, 59):
        for off, (c1, c2) in enumerate([(7, 12), (8, 13), (9, 14), (10, 15)]):
            v1, v2 = gv.get((r, c1)), gv.get((r, c2))
            cells_to_check.add(f"{col_letter(c1)}{r}")
            cells_to_check.add(f"{col_letter(c2)}{r}")
            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                diff = v2 - v1
                if abs(diff) < 1e-9:
                    exact_cnt += 1
                    pairs.append((f"{col_letter(c1)}{r}->{col_letter(c2)}{r}", v1, v2, "EXACT(0)"))
                elif abs(diff - round(diff)) < 1e-4:
                    int_shift_cnt += 1
                    pairs.append((f"{col_letter(c1)}{r}->{col_letter(c2)}{r}", v1, v2, f"INT_SHIFT({round(diff):+d}, err={abs(diff-round(diff)):.2e})"))
                else:
                    pairs.append((f"{col_letter(c1)}{r}->{col_letter(c2)}{r}", v1, v2, f"DIFF({diff:+.6f})"))
    log(f"  ExData Fig.3k (G53:J58) vs ExData Fig.3m (L53:O58): total={len(pairs)}, EXACT={exact_cnt}, EXACT_INT_SHIFT={int_shift_cnt}")
    for pr in pairs:
        log(f"    {pr[0]}: {pr[1]} -> {pr[2]}  [{pr[3]}]")
    oox = inspect_raw_ooxml(f9, "ExData Fig. 3", cells_to_check)
    sh_info = oox["sheets"].get("ExData Fig. 3", {})
    log(f"  Raw OOXML formulas in ExData Fig. 3: {sh_info.get('total_formulas_in_sheet')} | sample cells: {list(sh_info.get('cells', {}).items())[:8]}")
    # Check ALL sheets of ALL workbooks of 41419666 for formula/extra anomalies
    proof_records[pid] = {"pm": pm, "rw": len(rw), "exact": exact_cnt, "int_shift": int_shift_cnt, "total": len(pairs), "formulas": sh_info.get("total_formulas_in_sheet")}

verify_41419666()

# 1.2 Jie Zhang — PMID_42192197 (Nature Neuroscience 2026)
def verify_42192197():
    pid = "PMID_42192197"
    log(f"\n>>> [C41_L1 Jie Zhang] {pid} (Nature Neuroscience 2026)")
    pm = fetch_pubmed_meta("42192197")
    rw = check_rw("42192197", pm["doi"])
    log(f"  Title: {pm['title']}")
    log(f"  Journal/Year/DOI/PMC: {pm['journal']} {pm['year']} | DOI={pm['doi']} | PMC={pm['pmcid']} | RW={len(rw)}")
    log(f"  Authors ({len(pm['authors'])}): last3={[a['name'] for a in pm['authors'][-3:]]}")
    log(f"  Grants: {pm['grants']} | CC: {pm['comments_corrections']}")
    d = find_paper_dir(pid)
    f14 = list(d.rglob("*MOESM14*"))[0]
    f15 = list(d.rglob("*MOESM15*"))[0]
    wb14 = openpyxl.load_workbook(f14, data_only=True, read_only=True)
    wb15 = openpyxl.load_workbook(f15, data_only=True, read_only=True)
    s14 = wb14.sheetnames[0]
    s15 = wb15.sheetnames[0]
    wb14.close(); wb15.close()
    gv14, gf14 = load_sheet_grid(f14, s14)
    gv15, gf15 = load_sheet_grid(f15, s15)
    dump_block(gv14, gf14, 73, 82, 1, 18, f"{f14.name}::{s14} R73:82")
    dump_block(gv15, gf15, 25, 38, 1, 18, f"{f15.name}::{s15} R25:38")
    # Compare MOESM14 R77:78 vs MOESM15 R30:31
    m1 = sum(1 for c in range(2, 17) if gv14.get((77, c)) == gv15.get((30, c)) and gv14.get((77, c)) is not None)
    m2 = sum(1 for c in range(2, 17) if gv14.get((78, c)) == gv15.get((31, c)) and gv14.get((78, c)) is not None)
    log(f"  EXACT match MOESM14 R77 (GPNMB+) == MOESM15 R30 (PS19+EVs-PS19): {m1}/15")
    log(f"  EXACT match MOESM14 R78 (GPNMB-) == MOESM15 R31 (PS19+EVs-PS19-CcKO): {m2}/14")
    # Compare MOESM15 R29 (PS19 Diameter) vs R34 (PS19 Branch Length)
    r29_diffs = []
    for c in range(2, 17):
        v1, v2 = gv15.get((29, c)), gv15.get((34, c))
        if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
            r29_diffs.append((col_letter(c), v1, v2, round(v2 - v1, 6)))
    log(f"  MOESM15 R29 (PS19 Diameter) vs R34 (PS19 Branch Length): {r29_diffs}")
    # Also check R30 vs R35 and R31 vs R36!
    for ra, rb, lbl in [(30, 35, "R30 vs R35"), (31, 36, "R31 vs R36")]:
        ds = [(col_letter(c), gv15.get((ra, c)), gv15.get((rb, c)), round(gv15.get((rb, c)) - gv15.get((ra, c)), 6))
              for c in range(2, 17) if isinstance(gv15.get((ra, c)), (int, float)) and isinstance(gv15.get((rb, c)), (int, float))]
        log(f"  MOESM15 {lbl}: {ds[:10]}")
    oox14 = inspect_raw_ooxml(f14, s14, {f"B77", "C77", "D77", "B78", "C78"})
    oox15 = inspect_raw_ooxml(f15, s15, {"B29", "C29", "B30", "C30", "B34", "C34"})
    log(f"  Raw OOXML formulas: MOESM14={oox14['sheets'].get(s14, {}).get('total_formulas_in_sheet')}, MOESM15={oox15['sheets'].get(s15, {}).get('total_formulas_in_sheet')}")
    log(f"  Raw XML sample MOESM14: {oox14['sheets'].get(s14, {}).get('cells')}")
    log(f"  Raw XML sample MOESM15: {oox15['sheets'].get(s15, {}).get('cells')}")
    proof_records[pid] = {"pm": pm, "rw": len(rw), "m1": m1, "m2": m2, "r29_r34": r29_diffs}

verify_42192197()

# 1.3 Jie Zhang — PMID_36203054 (Nature Metabolism 2022 + Correction 36241712)
def verify_36203054():
    pid = "PMID_36203054"
    log(f"\n>>> [C41_L1 Jie Zhang] {pid} (Nature Metabolism 2022)")
    pm = fetch_pubmed_meta("36203054")
    rw = check_rw("36203054", pm["doi"])
    log(f"  Title: {pm['title']}")
    log(f"  Journal/Year/DOI/PMC: {pm['journal']} {pm['year']} | DOI={pm['doi']} | PMC={pm['pmcid']} | RW={len(rw)}")
    log(f"  Authors ({len(pm['authors'])}): last3={[a['name'] for a in pm['authors'][-3:]]}")
    log(f"  CC: {pm['comments_corrections']}")
    for cc in pm["comments_corrections"]:
        if cc.get("pmid"):
            cpm = fetch_pubmed_meta(cc["pmid"])
            log(f"  -> Correction PMID {cc['pmid']}: {cpm['title']} | Abstract: {cpm['abstract'][:400]}")
    d = find_paper_dir(pid)
    f15 = list(d.rglob("*MOESM15*"))[0]
    wb = openpyxl.load_workbook(f15, data_only=True, read_only=True)
    log(f"  MOESM15 sheets: {wb.sheetnames}")
    wb.close()
    gv_n, gf_n = load_sheet_grid(f15, "5n")
    gv_o, gf_o = load_sheet_grid(f15, "5o")
    dump_block(gv_n, gf_n, 1, 13, 1, 15, f"{f15.name}::5n")
    dump_block(gv_o, gf_o, 1, 13, 1, 15, f"{f15.name}::5o")
    # Exact check 5n J5:M11 (cols 10..13) vs 5o F5:I11 (cols 6..9)
    exact_28 = 0
    for r in range(5, 12):
        for off in range(4):
            if gv_n.get((r, 10 + off)) == gv_o.get((r, 6 + off)) and gv_n.get((r, 10 + off)) is not None:
                exact_28 += 1
    log(f"  EXACT cross-drug match 5n Control+Lonidamine (J5:M11) == 5o Control+3_BP (F5:I11): {exact_28}/28")
    oox_n = inspect_raw_ooxml(f15, "5n", {"J5", "K5", "B8", "C8", "D8", "B9", "C9"})
    oox_o = inspect_raw_ooxml(f15, "5o", {"F5", "G5", "H5", "I5"})
    log(f"  Raw OOXML formulas: 5n={oox_n['sheets'].get('5n', {}).get('total_formulas_in_sheet')}, 5o={oox_o['sheets'].get('5o', {}).get('total_formulas_in_sheet')}")
    log(f"  Raw XML 5n sample: {oox_n['sheets'].get('5n', {}).get('cells')}")
    log(f"  Raw XML 5o sample: {oox_o['sheets'].get('5o', {}).get('cells')}")
    # Also check MOESM8::1m
    f8s = list(d.rglob("*MOESM8*"))
    if f8s:
        wb8 = openpyxl.load_workbook(f8s[0], data_only=True, read_only=True)
        if "1m" in wb8.sheetnames:
            wb8.close()
            gv8, gf8 = load_sheet_grid(f8s[0], "1m")
            dump_block(gv8, gf8, 1, 14, 1, 15, f"{f8s[0].name}::1m")
        else:
            wb8.close()
    proof_records[pid] = {"pm": pm, "rw": len(rw), "exact_cross_drug": exact_28}

verify_36203054()

# 1.4 Qiang Zou — PMID_41073667 (Nature Microbiology 2025 + Correction 41326739)
def verify_41073667():
    pid = "PMID_41073667"
    log(f"\n>>> [C41_L2 Qiang Zou] {pid} (Nature Microbiology 2025)")
    pm = fetch_pubmed_meta("41073667")
    rw = check_rw("41073667", pm["doi"])
    log(f"  Title: {pm['title']}")
    log(f"  Journal/Year/DOI/PMC: {pm['journal']} {pm['year']} | DOI={pm['doi']} | PMC={pm['pmcid']} | RW={len(rw)}")
    qz_pos = [(i+1, a["name"], a["affs"][:1]) for i, a in enumerate(pm["authors"]) if "zou" in a["name"].lower()]
    log(f"  Authors total={len(pm['authors'])}, last3={[a['name'] for a in pm['authors'][-3:]]}, Qiang Zou pos={qz_pos}")
    log(f"  CC: {pm['comments_corrections']}")
    for cc in pm["comments_corrections"]:
        if cc.get("pmid"):
            cpm = fetch_pubmed_meta(cc["pmid"])
            log(f"  -> Correction PMID {cc['pmid']}: {cpm['title']} | Abstract: {cpm['abstract'][:400]}")
    d = find_paper_dir(pid)
    for pat, sh in [("*MOESM4*", "Source Data for Fig.1j"), ("*MOESM10*", "Source Data for ED_Fig.1k")]:
        fs = list(d.rglob(pat))
        if fs:
            gv, gf = load_sheet_grid(fs[0], sh)
            dump_block(gv, gf, 1, 15, 1, 12, f"{fs[0].name}::{sh}")
            oox = inspect_raw_ooxml(fs[0], sh, {"C2", "E4", "F4", "G4", "H2", "I2", "H3", "I3"})
            log(f"  Raw OOXML {sh}: formulas={oox['sheets'].get(sh, {}).get('total_formulas_in_sheet')} cells={oox['sheets'].get(sh, {}).get('cells')}")
    f5s = list(d.rglob("*MOESM5*"))
    if f5s:
        wb5 = openpyxl.load_workbook(f5s[0], data_only=True, read_only=True)
        for sh in wb5.sheetnames:
            if any(x in sh for x in ["2c", "2m", "2n"]):
                gv, gf = load_sheet_grid(f5s[0], sh)
                dump_block(gv, gf, 1, 12, 1, 10, f"{f5s[0].name}::{sh}")
        wb5.close()
    proof_records[pid] = {"pm": pm, "rw": len(rw), "qz_pos": qz_pos}

verify_41073667()

# 1.5 Qiang Zou — PMC9605972 (Nature Communications 2022 + Correction 38693112)
def verify_PMC9605972():
    pid = "PMC9605972"
    log(f"\n>>> [C41_L2 Qiang Zou] {pid} (Nature Communications 2022, PMID 36289204)")
    pm = fetch_pubmed_meta("36289204")
    rw = check_rw("36289204", pm["doi"])
    qz_pos = [(i+1, a["name"], a["affs"][:1]) for i, a in enumerate(pm["authors"]) if "zou" in a["name"].lower()]
    log(f"  Title: {pm['title']}")
    log(f"  Authors total={len(pm['authors'])}, last3={[a['name'] for a in pm['authors'][-3:]]}, Qiang Zou pos={qz_pos}")
    log(f"  CC: {pm['comments_corrections']}")
    for cc in pm["comments_corrections"]:
        if cc.get("pmid"):
            cpm = fetch_pubmed_meta(cc["pmid"])
            log(f"  -> Correction PMID {cc['pmid']}: {cpm['title']} | Abstract: {cpm['abstract'][:400]}")
    pmc_xml = fetch_pmc_xml(pid)
    caps = extract_pmc_captions_and_authors(pmc_xml, ["Fig. 2i", "Fig. 2k", "Supplementary Fig. 2", "Supplementary Fig. 3"])
    log(f"  PMC corresp: {caps['corresp']}")
    for k, v in caps["captions"].items():
        if any(x in k for x in ["2", "Fig. 2"]):
            log(f"  Caption [{k}]: {v[:500]}")
    d = find_paper_dir(pid)
    for fn in sorted(d.rglob("*.xlsx")):
        if any(x in fn.name for x in ["S2", "Fig 2", "Fig2", "S3"]):
            wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
            log(f"  File {fn.name}: sheets={wb.sheetnames}")
            wb.close()
    # Dump exact Fig S2 and Fig 2 vs S3
    fs2 = [f for f in d.rglob("*.xlsx") if "S2" in f.name]
    if fs2:
        wb = openpyxl.load_workbook(fs2[0], data_only=True, read_only=True)
        for sh in wb.sheetnames:
            gv, gf = load_sheet_grid(fs2[0], sh)
            if "S2" in sh or len(wb.sheetnames) == 1:
                dump_block(gv, gf, 1, 70, 1, 10, f"{fs2[0].name}::{sh} R1:70")
                oox = inspect_raw_ooxml(fs2[0], sh, {"B49", "D49", "E49", "F49", "G49", "E50", "F50", "G50"})
                log(f"  Raw OOXML {sh}: formulas={oox['sheets'].get(sh, {}).get('total_formulas_in_sheet')} sample={oox['sheets'].get(sh, {}).get('cells')}")
        wb.close()
    # Check Fig 2k vs Fig S3i
    f2s = [f for f in d.rglob("*.xlsx") if "Fig 2" in f.name or "Fig2" in f.name]
    fs3s = [f for f in d.rglob("*.xlsx") if "S3" in f.name]
    if f2s and fs3s:
        wb2 = openpyxl.load_workbook(f2s[0], data_only=True, read_only=True)
        wb3 = openpyxl.load_workbook(fs3s[0], data_only=True, read_only=True)
        log(f"  Fig2 sheets: {wb2.sheetnames} | S3 sheets: {wb3.sheetnames}")
        for sh2 in wb2.sheetnames:
            if "2k" in sh2.lower() or "2i" in sh2.lower():
                gv, gf = load_sheet_grid(f2s[0], sh2)
                dump_block(gv, gf, 1, 22, 1, 10, f"{f2s[0].name}::{sh2}")
        for sh3 in wb3.sheetnames:
            if "3i" in sh3.lower() or "3g" in sh3.lower():
                gv, gf = load_sheet_grid(fs3s[0], sh3)
                dump_block(gv, gf, 1, 22, 1, 10, f"{fs3s[0].name}::{sh3}")
        wb2.close(); wb3.close()
    proof_records[pid] = {"pm": pm, "rw": len(rw), "qz_pos": qz_pos, "corresp": caps["corresp"]}

verify_PMC9605972()

# 1.6 Qiang Zou — PMC10761945 (Nature Communications 2024) & PMID_40781141 (NCB 2025)
def verify_zou_others():
    for pid, pmid_num in [("PMC10761945", "38167861"), ("PMID_40781141", "40781141")]:
        log(f"\n>>> [C41_L2 Qiang Zou] {pid}")
        pm = fetch_pubmed_meta(pmid_num)
        qz_pos = [(i+1, a["name"]) for i, a in enumerate(pm["authors"]) if "zou" in a["name"].lower()]
        log(f"  Title: {pm['title']} | Authors={len(pm['authors'])}, last3={[a['name'] for a in pm['authors'][-3:]]}, QZ={qz_pos}")
        d = find_paper_dir(pid)
        if pid == "PMC10761945":
            pmc_xml = fetch_pmc_xml(pid)
            caps = extract_pmc_captions_and_authors(pmc_xml, ["Supplementary Fig. 2", "Supplementary Fig. 7"])
            log(f"  Corresp: {caps['corresp']} | Matched paras: {caps['matched_paras'][:4]}")
            for fn in sorted(d.rglob("*.xlsx")):
                wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
                for sh in wb.sheetnames:
                    if sh.lower() in ["sfig2", "sfig7", "sfig 2", "sfig 7", "fig. s2", "fig. s7"] or "2" in sh or "7" in sh:
                        if any(k in sh.lower() for k in ["sfig2", "sfig7", "s2", "s7"]):
                            gv, gf = load_sheet_grid(fn, sh)
                            dump_block(gv, gf, 1, 20, 1, 12, f"{fn.name}::{sh}")
                wb.close()
        else:
            for fn in sorted(d.rglob("*.xlsx")):
                wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
                for sh in wb.sheetnames:
                    if "7" in sh:
                        gv, gf = load_sheet_grid(fn, sh)
                        dump_block(gv, gf, 1, 28, 1, 10, f"{fn.name}::{sh}")
                wb.close()

verify_zou_others()

# 1.7 Dawang Zhou — PMID_29358703 (NCB 2018 + Correction 38877086) & PMC9584821 (Nat Metab 2022)
def verify_zhou():
    pid = "PMID_29358703"
    log(f"\n>>> [C41_L3 Dawang Zhou] {pid} (Nature Cell Biology 2018)")
    pm = fetch_pubmed_meta("29358703")
    rw = check_rw("29358703", pm["doi"])
    dz_pos = [(i+1, a["name"]) for i, a in enumerate(pm["authors"]) if "zhou" in a["name"].lower()]
    log(f"  Title: {pm['title']} | RW={len(rw)} | Authors={len(pm['authors'])}, last3={[a['name'] for a in pm['authors'][-3:]]}, DZ={dz_pos}")
    log(f"  CC: {pm['comments_corrections']}")
    for cc in pm["comments_corrections"]:
        if cc.get("pmid"):
            cpm = fetch_pubmed_meta(cc["pmid"])
            log(f"  -> Correction PMID {cc['pmid']}: {cpm['title']} | Abstract: {cpm['abstract'][:500]}")
    d = find_paper_dir(pid)
    f_all = sorted(d.rglob("*.xlsx"))
    log(f"  Files: {[f.name for f in f_all]}")
    for fn in f_all:
        wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
        for sh in wb.sheetnames:
            if sh in ["Fig.2", "Fig.6", "Figure 2", "Figure 6", "Fig 2", "Fig 6"]:
                gv, gf = load_sheet_grid(fn, sh)
                if "2" in sh:
                    dump_block(gv, gf, 34, 60, 15, 30, f"{fn.name}::{sh} R34:60 C15:30")
                    # Exact V (22) vs Y (25) diffs
                    vy = [(r, gv.get((r, 22)), gv.get((r, 25)), round(gv.get((r, 25)) - gv.get((r, 22)), 6))
                          for r in range(35, 62) if isinstance(gv.get((r, 22)), (int, float)) and isinstance(gv.get((r, 25)), (int, float))]
                    log(f"  Fig.2 Col V vs Col Y ({len(vy)} rows): {vy}")
                    sab = [(r, gv.get((r, 19)), gv.get((r, 28)), round(gv.get((r, 28)) - gv.get((r, 19)), 6))
                           for r in range(35, 62) if isinstance(gv.get((r, 19)), (int, float)) and isinstance(gv.get((r, 28)), (int, float))]
                    log(f"  Fig.2 Col S vs Col AB ({len(sab)} rows): {sab}")
                    oox = inspect_raw_ooxml(fn, sh, {"V38", "Y38", "V39", "Y39", "S38", "AB38"})
                    log(f"  Raw OOXML {sh}: formulas={oox['sheets'].get(sh, {}).get('total_formulas_in_sheet')} sample={oox['sheets'].get(sh, {}).get('cells')}")
                if "6" in sh:
                    dump_block(gv, gf, 14, 34, 1, 18, f"{fn.name}::{sh} R14:34 C1:18")
                    dn = [(r, gv.get((r, 4)), gv.get((r, 14)), round(gv.get((r, 14)) - gv.get((r, 4)), 6))
                          for r in range(15, 35) if isinstance(gv.get((r, 4)), (int, float)) and isinstance(gv.get((r, 14)), (int, float))]
                    log(f"  Fig.6 Col D vs Col N ({len(dn)} rows): {dn}")
                    oox = inspect_raw_ooxml(fn, sh, {"D19", "N19", "D23", "N23"})
                    log(f"  Raw OOXML {sh}: formulas={oox['sheets'].get(sh, {}).get('total_formulas_in_sheet')} sample={oox['sheets'].get(sh, {}).get('cells')}")
        wb.close()

    pid2 = "PMC9584821"
    log(f"\n>>> [C41_L3 Dawang Zhou] {pid2} (Nature Metabolism 2022)")
    pm2 = fetch_pubmed_meta("36266544")
    rw2 = check_rw("36266544", pm2["doi"])
    dz_pos2 = [(i+1, a["name"]) for i, a in enumerate(pm2["authors"]) if "zhou" in a["name"].lower()]
    log(f"  Title: {pm2['title']} | RW={len(rw2)} | Authors={len(pm2['authors'])}, last3={[a['name'] for a in pm2['authors'][-3:]]}, DZ={dz_pos2}")
    pmc_xml = fetch_pmc_xml(pid2)
    caps = extract_pmc_captions_and_authors(pmc_xml, ["3h", "Huh7", "HepG2"])
    log(f"  Corresp: {caps['corresp']}")
    for k, v in caps["captions"].items():
        if "3" in k:
            log(f"  Caption [{k}]: {v[:600]}")
    d2 = find_paper_dir(pid2)
    f10 = list(d2.rglob("*MOESM10*"))[0]
    gv, gf = load_sheet_grid(f10, "3h")
    dump_block(gv, gf, 1, 22, 1, 10, f"{f10.name}::3h")
    exact_15 = sum(1 for r in range(5, 8) for c in range(3, 8) if gv.get((r, c)) == gv.get((r + 11, c)) and gv.get((r, c)) is not None)
    log(f"  EXACT match Huh7 (C5:G7) == HepG2 (C16:G18): {exact_15}/15")
    oox = inspect_raw_ooxml(f10, "3h", {"C5", "D5", "C16", "D16", "G7", "G18"})
    log(f"  Raw OOXML 3h: formulas={oox['sheets'].get('3h', {}).get('total_formulas_in_sheet')} sample={oox['sheets'].get('3h', {}).get('cells')}")

verify_zhou()

# 1.8 Jia-Wei Wang — PMC12827465 (Nature Communications 2025)
def verify_wang_12827465():
    pid = "PMC12827465"
    log(f"\n>>> [C41_L4 Jia-Wei Wang] {pid} (Nature Communications 2025)")
    m = get_meta(pid)
    pmid_num = str(m.get("pmid", ""))
    pm = fetch_pubmed_meta(pmid_num) if pmid_num else {}
    log(f"  Title: {pm.get('title')} | PMID={pmid_num} | DOI={pm.get('doi')} | Authors last3={[a['name'] for a in pm.get('authors', [])[-3:]]}")
    pmc_xml = fetch_pmc_xml(pid)
    caps = extract_pmc_captions_and_authors(pmc_xml, ["Fig. 3", "Dark to Blue", "NUV", "wax", "GC-MS"])
    log(f"  Corresp: {caps['corresp']}")
    for k, v in caps["captions"].items():
        if "3" in k:
            log(f"  Caption [{k}]: {v[:700]}")
    for p in caps["matched_paras"][:5]:
        log(f"  Text: {p[:400]}")
    d = find_paper_dir(pid)
    f11 = list(d.rglob("*MOESM11*"))[0]
    gv, gf = load_sheet_grid(f11, "Figure 3")
    dump_block(gv, gf, 1, 28, 1, 22, f"{f11.name}::Figure 3 (ALL ROWS C1:22)")
    # Exact ratios P/G (16/7), Q/H (17/8), R/I (18/9) across ALL numeric rows!
    for lbl, c1, c2 in [("P/G (rep1)", 7, 16), ("Q/H (rep2)", 8, 17), ("R/I (rep3)", 9, 18)]:
        ratios = []
        for r in range(3, 30):
            v1, v2 = gv.get((r, c1)), gv.get((r, c2))
            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)) and v1 != 0:
                ratios.append((r, gv.get((r, 2)) or gv.get((r, 1)), round(v2 / v1, 8)))
        log(f"  Ratios {lbl} ({len(ratios)} rows): {ratios}")
    oox = inspect_raw_ooxml(f11, "Figure 3", {"G5", "P5", "H5", "Q5", "I5", "R5", "G10", "P10"})
    log(f"  Raw OOXML Figure 3: formulas={oox['sheets'].get('Figure 3', {}).get('total_formulas_in_sheet')} sample={oox['sheets'].get('Figure 3', {}).get('cells')}")

verify_wang_12827465()

# =========================================================
# SECTION 2: PART 2A — WAVE-3 JCI FINALISTS (9 PAPERS)
# =========================================================
log("\n" + "=" * 90)
log("SECTION 2: PART 2A — WAVE-3 JCI DEEP VERIFICATION")
log("=" * 90)

jci_targets = [
    ("PMC13367968", "jci-136-198270-s184.xlsx", ["Figure 8"]),
    ("PMC13626824", None, ["Fig4 K", "Sfig2D-E"]),
    ("PMC13178652", None, ["Fig. S7A"]),
    ("PMC13574151", None, ["Fig. S4K"]),
    ("PMC13668642", None, ["supplementary Figure 5", "Figure 6"]),
    ("PMC13221233", None, ["Fig 2H"]),
    ("PMC13574146", None, ["Supplemental Figure 8", "Supplemental Figure 13B"]),
    ("PMC13626821", None, ["FigureS8B"]),
    ("PMC13528938", None, ["Fig.1E", "Fig.4N"]),
]

for pid, pref_fn, sh_targets in jci_targets:
    m = get_meta(pid)
    pmid_num = str(m.get("pmid", ""))
    pm = fetch_pubmed_meta(pmid_num) if pmid_num else {}
    rw = check_rw(pmid_num, pm.get("doi", ""))
    log(f"\n>>> [Wave-3 JCI] {pid} (PMID={pmid_num}, DOI={pm.get('doi')}, RW={len(rw)})")
    log(f"  Title: {pm.get('title')}")
    log(f"  Last3: {[a['name'] for a in pm.get('authors', [])[-3:]]} | Grants: {pm.get('grants')[:5]}")
    pmc_xml = fetch_pmc_xml(pid)
    caps = extract_pmc_captions_and_authors(pmc_xml)
    log(f"  Corresp: {caps['corresp'][:2]}")
    d = find_paper_dir(pid)
    excels = sorted(d.rglob("*.xls*"))
    log(f"  Files: {[f.name for f in excels]}")

    # Match relevant captions
    for sh_t in sh_targets:
        num = re.findall(r'\d+', sh_t)
        for ck, cv in caps["captions"].items():
            if num and any(n in ck for n in num[:1]):
                if ("s" in sh_t.lower() or "supp" in sh_t.lower()) == ("supp" in ck.lower() or "s" in ck.lower()):
                    log(f"  Caption [{ck}]: {cv[:450]}")

    for fn in excels:
        if fn.suffix.lower() != ".xlsx":
            continue
        wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
        for sh in wb.sheetnames:
            if any(st.lower() in sh.lower() or sh.lower() in st.lower() for st in sh_targets):
                gv, gf = load_sheet_grid(fn, sh)
                oox = inspect_raw_ooxml(fn, sh, None)
                f_cnt = oox["sheets"].get(sh, {}).get("total_formulas_in_sheet", 0)
                log(f"  Sheet '{fn.name}::{sh}' -> total_formulas={f_cnt}")

                if pid == "PMC13367968" and sh == "Figure 8":
                    # Count sequential fractional tails in R25:R40
                    seq_pats = {"1234", "2345", "3456", "4567", "5678", "6789", "7890", "8901", "9012",
                                "4321", "5432", "6543", "7654", "8765", "9876", "3210", "0123", "789"}
                    seq_hits = []
                    total_num = 0
                    for r in range(26, 36):
                        for c in range(2, 22):
                            v = gv.get((r, c))
                            if isinstance(v, float):
                                total_num += 1
                                s = f"{v:.6f}".rstrip("0")
                                frac = s.split(".")[1] if "." in s else ""
                                if any(p in frac for p in seq_pats):
                                    seq_hits.append((f"{col_letter(c)}{r}", v))
                    log(f"  Fig 8I (R26:35 C2:21): {len(seq_hits)}/{total_num} floats contain 4-digit keyboard runs! Sample: {seq_hits[:18]}")
                    # Check Fig 8A int-prefix edits
                    for lbl, c1, c2 in [("G vs J (Ctrl vs AGK2)", 7, 10), ("H vs M (AGK2 vs PD-1)", 8, 13), ("I vs Q (AGK2 vs PD-1)", 9, 17), ("L vs P (PD-1)", 12, 16)]:
                        ds = [(r, gv.get((r, c1)), gv.get((r, c2)), round(gv.get((r, c2)) - gv.get((r, c1)), 6))
                              for r in range(5, 13) if isinstance(gv.get((r, c1)), (int, float)) and isinstance(gv.get((r, c2)), (int, float))]
                        log(f"  Fig 8A {lbl}: {ds}")

                elif pid == "PMC13626824" and "fig4" in sh.lower():
                    dump_block(gv, gf, 1, 22, 1, 12, f"{fn.name}::{sh}")
                    fh = [(r, gv.get((r, 6)), gv.get((r, 8)), round(gv.get((r, 6)) - gv.get((r, 8)), 8))
                          for r in range(3, 21) if isinstance(gv.get((r, 6)), (int, float)) and isinstance(gv.get((r, 8)), (int, float))]
                    gi = [(r, gv.get((r, 7)), gv.get((r, 9)), round(gv.get((r, 7)) - gv.get((r, 9)), 8))
                          for r in range(3, 21) if isinstance(gv.get((r, 7)), (int, float)) and isinstance(gv.get((r, 9)), (int, float))]
                    log(f"  Fig4 K Mean F-H: {fh}")
                    log(f"  Fig4 K SD   G-I: {gi}")

                elif pid == "PMC13626824" and "sfig2" in sh.lower():
                    dump_block(gv, gf, 1, 12, 1, 12, f"{fn.name}::{sh}")
                    for lbl, c1, c2 in [("D/E", 4, 5), ("G/E", 7, 5), ("G/D", 7, 4)]:
                        rs = [(r, gv.get((r, c1)), gv.get((r, c2)), round(gv.get((r, c1)) / gv.get((r, c2)), 8))
                              for r in range(2, 10) if isinstance(gv.get((r, c1)), (int, float)) and isinstance(gv.get((r, c2)), (int, float)) and gv.get((r, c2)) != 0]
                        log(f"  Sfig2D-E ratio {lbl}: {rs}")

                elif pid == "PMC13178652" and "s7a" in sh.lower():
                    exact = 0; total = 0; diffs = []
                    for r in range(2, 12):
                        for off in range(12):
                            v1, v2 = gv.get((r, 26 + off)), gv.get((r, 44 + off)) # Z=26..AK=37, AR=44..BC=55
                            total += 1
                            if v1 == v2:
                                exact += 1
                            else:
                                diffs.append((r, col_letter(26+off), col_letter(44+off), v1, v2))
                    hdr1 = [gv.get((1, 26 + o)) for o in range(12)]
                    hdr2 = [gv.get((1, 44 + o)) for o in range(12)]
                    log(f"  Fig. S7A Z2:AK11 ({hdr1[0]}..{hdr1[-1]}) vs AR2:BC11 ({hdr2[0]}..{hdr2[-1]}): {exact}/{total} EXACT! diffs={diffs}")

                elif pid == "PMC13574151" and "s4k" in sh.lower():
                    dump_block(gv, gf, 1, 18, 1, 20, f"{fn.name}::{sh}")
                    qr = [(r, gv.get((r, 17)), gv.get((r, 18)), round(gv.get((r, 18)) - gv.get((r, 17)), 6))
                          for r in range(2, 18) if isinstance(gv.get((r, 17)), (int, float)) and isinstance(gv.get((r, 18)), (int, float))]
                    log(f"  Fig. S4K Col R - Col Q ({len(qr)} mice): {qr}")

                elif pid == "PMC13668642" and "5" in sh:
                    dump_block(gv, gf, 1, 12, 1, 32, f"{fn.name}::{sh} R1:12 C1:32")
                    d911 = [(col_letter(c), gv.get((6, c)), gv.get((7, c)), round(gv.get((7, c)) - gv.get((6, c)), 6))
                            for c in range(2, 35) if isinstance(gv.get((6, c)), (int, float)) and isinstance(gv.get((7, c)), (int, float))]
                    exact_p1 = sum(1 for x in d911 if abs(x[3] - 1.0) < 1e-6)
                    log(f"  SFig 5 R7(Day11)-R6(Day9): {exact_p1}/{len(d911)} EXACT +1.00!! Full: {d911}")

                elif pid == "PMC13668642" and "6" in sh:
                    dump_block(gv, gf, 1, 16, 1, 38, f"{fn.name}::{sh} R1:16")
                    # Count exact cell matches B5:P30 vs U5:AI30
                    exact_blk = 0; tot_blk = 0
                    for r in range(5, 50):
                        for off in range(15):
                            v1, v2 = gv.get((r, 2 + off)), gv.get((r, 21 + off))
                            if v1 is not None and v2 is not None:
                                tot_blk += 1
                                if v1 == v2:
                                    exact_blk += 1
                    # Also check L5:L26 vs L27:L48
                    l_dup = sum(1 for r in range(5, 27) if gv.get((r, 12)) == gv.get((r + 22, 12)) and gv.get((r, 12)) is not None)
                    log(f"  Fig 6D MDA5(B:P) vs RIGI(U:AI): {exact_blk}/{tot_blk} exact matches! Col L R5:26 == R27:48: {l_dup}/22")

                elif pid == "PMC13221233" and "2h" in sh.lower():
                    dump_block(gv, gf, 1, 22, 1, 12, f"{fn.name}::{sh}")

                elif pid == "PMC13574146":
                    dump_block(gv, gf, 1, 25, 1, 14, f"{fn.name}::{sh}")

                elif pid == "PMC13626821" and "s8b" in sh.lower():
                    dump_block(gv, gf, 1, 18, 1, 24, f"{fn.name}::{sh}")
                    m14_15 = [(col_letter(c), gv.get((14, c)), gv.get((15, c))) for c in range(2, 24) if gv.get((14, c)) is not None]
                    eq = sum(1 for x in m14_15 if x[1] == x[2])
                    log(f"  FigureS8B R14(W11) vs R15(W12): {eq}/{len(m14_15)} exact matches!")

                elif pid == "PMC13528938":
                    log(f"  Checking Fig 1E vs 4N caption overlap...")
                    for ck, cv in caps["captions"].items():
                        if any(k in ck for k in ["1", "4"]):
                            log(f"    Caption [{ck}]: {cv[:500]}")
        wb.close()

# =========================================================
# SECTION 3: PART 2B — WAVE-3 PLOS BIOLOGY FINALISTS (12 PAPERS)
# =========================================================
log("\n" + "=" * 90)
log("SECTION 3: PART 2B — WAVE-3 PLOS BIOLOGY DEEP VERIFICATION")
log("=" * 90)

plosb_targets = [
    ("PMC12851441", ["Fig. 5B", "S3B Fig"]),
    ("PMC13541193", ["Fig 1", "S2 Fig", "S3 Fig"]),
    ("PMC13649122", ["Fig 7C", "S6B", "S18A"]),
    ("PMC13075795", ["Fig. 2(A.B)", "Fig. 3"]),
    ("PMC12978566", ["S3 Fig", "Fig 6"]),
    ("PMC13178990", ["Figure 3"]),
    ("PMC13537684", ["6C"]),
    ("PMC12875582", ["Panel I"]),
    ("PMC13229367", ["Figure S1"]),
    ("PMC13795799", ["Fig 1. c", "Fig 1. g"]),
    ("PMC13623151", ["Sheet1"]),
    ("PMC13432146", ["Fig 7"]),
    ("PMC13375009", ["Figure 2", "Figure 6"]),
]

for pid, sh_targets in plosb_targets:
    m = get_meta(pid)
    pmid_num = str(m.get("pmid", ""))
    pm = fetch_pubmed_meta(pmid_num) if pmid_num else {}
    rw = check_rw(pmid_num, pm.get("doi", ""))
    log(f"\n>>> [Wave-3 PLOS Biol] {pid} (PMID={pmid_num}, DOI={pm.get('doi')}, RW={len(rw)})")
    log(f"  Title: {pm.get('title')}")
    log(f"  Last3: {[a['name'] for a in pm.get('authors', [])[-3:]]} | Grants: {pm.get('grants')[:5]}")
    pmc_xml = fetch_pmc_xml(pid)
    caps = extract_pmc_captions_and_authors(pmc_xml, ["Simulation1", "Simulation3", "SpatialGlue", "S3B", "Fig 5B", "Fig 6C", "WT3", "7.8", "15.6", "31.2", "Fig 7G", "Fig 7K", "Fig 7M", "control RNAi", "Fig 1g", "Fig 6J", "S1B", "S1D", "mir408"])
    log(f"  Corresp: {caps['corresp'][:2]}")
    d = find_paper_dir(pid)
    excels = sorted(d.rglob("*.xls*"))
    log(f"  Files ({len(excels)}): {[f.name for f in excels[:10]]}")

    if pid == "PMC12851441":
        for ck, cv in caps["captions"].items():
            if "5" in ck or "S3" in ck or "3" in ck:
                log(f"  Caption [{ck}]: {cv[:500]}")
        fn = d / "pbio.3003581.s009.xlsx"
        gv5, gf5 = load_sheet_grid(fn, "Fig. 5B")
        gv3, gf3 = load_sheet_grid(fn, "S3B Fig")
        log(f"  Fig.5B headers: {[gv5.get((1,c)) for c in range(1,6)]} | S3B Fig headers: {[gv3.get((1,c)) for c in range(1,6)]}")
        for lbl, c5, c3 in [("S3B A(Vector)/Fig5B B(OPTN)", 2, 1), ("S3B B(Dex)/Fig5B A(Vector)", 1, 2),
                            ("S3B D(DEX+OPTN MUT)/Fig5B C(Vec+JupKD)", 3, 4), ("S3B C(Dex+OPTN)/Fig5B D(OPTN+JupKD)", 4, 3)]:
            ratios = []
            for r in range(2, 60):
                v5, v3 = gv5.get((r, c5)), gv3.get((r, c3))
                if isinstance(v5, (int, float)) and isinstance(v3, (int, float)) and v5 != 0:
                    ratios.append((r, round(v3 / v5, 6), round(v3 - 0.480417 * v5, 6)))
            const_cnt = sum(1 for x in ratios if abs(x[1] - 0.480417) < 0.001)
            log(f"  {lbl}: {const_cnt}/{len(ratios)} rows match exact 0.480417x! First 8: {ratios[:8]} | Last 8: {ratios[-8:]}")
        oox5 = inspect_raw_ooxml(fn, "Fig. 5B", {"A2", "B2", "C2", "D2"})
        oox3 = inspect_raw_ooxml(fn, "S3B Fig", {"A2", "B2", "C2", "D2"})
        log(f"  Raw OOXML formulas: Fig.5B={oox5['sheets'].get('Fig. 5B',{}).get('total_formulas_in_sheet')}, S3B={oox3['sheets'].get('S3B Fig',{}).get('total_formulas_in_sheet')}")

    elif pid == "PMC13541193":
        fn = d / "pbio.3003975.s010.xlsx"
        for sh, cols_sets in [("Fig 1", [(17,18,19,"Control Q,R,S"), (20,21,22,"Diabetes T,U,V")]),
                              ("S2 Fig", [(10,11,12,"Prmt1 fl/fl J,K,L"), (13,14,15,"CAG-Cre M,N,O")])]:
            gv, gf = load_sheet_grid(fn, sh)
            oox = inspect_raw_ooxml(fn, sh, None)
            log(f"  {sh} formulas={oox['sheets'].get(sh,{}).get('total_formulas_in_sheet')}")
            for c1, c2, c3, lbl in cols_sets:
                ok = 0; tot = 0
                for r in range(1, 40):
                    v1, v2, v3 = gv.get((r, c1)), gv.get((r, c2)), gv.get((r, c3))
                    if all(isinstance(x, (int, float)) for x in (v1, v2, v3)) and v1 > 0:
                        tot += 1
                        if abs((v2 - v1) - 0.1) < 1e-6 and abs((v3 - v1) - 0.2) < 1e-6:
                            ok += 1
                log(f"    {sh} {lbl}: {ok}/{tot} rows have EXACT +0.1 / +0.2 synthetic triplicate steps!")
        gv3, gf3 = load_sheet_grid(fn, "S3 Fig")
        dump_block(gv3, gf3, 66, 90, 1, 6, f"{fn.name}::S3 Fig R66:90")

    elif pid == "PMC13649122":
        fn = d / "pbio.3004016.s027.xlsx"
        gv, gf = load_sheet_grid(fn, "Fig 7C")
        oox = inspect_raw_ooxml(fn, "Fig 7C", None)
        log(f"  Fig 7C formulas={oox['sheets'].get('Fig 7C',{}).get('total_formulas_in_sheet')}")
        dump_block(gv, gf, 1, 130, 1, 8, f"{fn.name}::Fig 7C (all non-empty rows R1:130)")
        for ck, cv in caps["captions"].items():
            if "7" in ck:
                log(f"  Caption [{ck}]: {cv[:500]}")

    elif pid == "PMC13075795":
        for ck, cv in caps["captions"].items():
            if "2" in ck or "3" in ck:
                log(f"  Caption [{ck}]: {cv[:500]}")
        fn = d / "pbio.3003750.s014.xlsx"
        gv, gf = load_sheet_grid(fn, "Fig. 2(A.B)")
        oox = inspect_raw_ooxml(fn, "Fig. 2(A.B)", {"AC30", "AC31", "AD171", "AD172"})
        log(f"  Fig. 2(A.B) formulas={oox['sheets'].get('Fig. 2(A.B)',{}).get('total_formulas_in_sheet')} headers: AC1={gv.get((1,29))}, AC2={gv.get((2,29))}, AD1={gv.get((1,30))}, AD2={gv.get((2,30))}")
        matches = [(r, gv.get((r, 29)), gv.get((r + 141, 30))) for r in range(28, 55)]
        exact = sum(1 for r in range(30, 50) if gv.get((r, 29)) == gv.get((r + 141, 30)))
        log(f"  AC30:AC49 vs AD171:AD190 EXACT={exact}/20! Context R28:54: {matches[:10]} ... {matches[-6:]}")

    elif pid == "PMC12978566":
        for ck, cv in caps["captions"].items():
            if "S3" in ck or "6" in ck:
                log(f"  Caption [{ck}]: {cv[:500]}")
        fn = d / "pbio.3003700.s007.xlsx"
        gv, gf = load_sheet_grid(fn, "S3 Fig")
        dump_block(gv, gf, 75, 108, 1, 10, f"{fn.name}::S3 Fig R75:108")
        eq_bc = sum(1 for r in range(88, 107) if gv.get((r, 2)) == gv.get((r, 3)) and gv.get((r, 2)) is not None)
        eq_bd = sum(1 for r in range(88, 107) if gv.get((r, 2)) == gv.get((r, 4)) and gv.get((r, 2)) is not None)
        log(f"  S3 Fig fat mass Gpc3fl B88:B106 == C88:C106: {eq_bc}/19 | == D88:D106: {eq_bd}/19")
        oox = inspect_raw_ooxml(fn, "S3 Fig", {"B88", "C88", "D88", "B106", "C106", "D106"})
        log(f"  Raw OOXML S3 Fig: formulas={oox['sheets'].get('S3 Fig',{}).get('total_formulas_in_sheet')} sample={oox['sheets'].get('S3 Fig',{}).get('cells')}")

    elif pid == "PMC13178990":
        for ck, cv in caps["captions"].items():
            if "3" in ck:
                log(f"  Caption [{ck}]: {cv[:600]}")
        fn = d / "pbio.3003796.s005.xlsx"
        gv, gf = load_sheet_grid(fn, "Figure 3")
        oox = inspect_raw_ooxml(fn, "Figure 3", {"H80", "I94", "H94", "N94"})
        log(f"  Figure 3 formulas={oox['sheets'].get('Figure 3',{}).get('total_formulas_in_sheet')} sample={oox['sheets'].get('Figure 3',{}).get('cells')}")
        dump_block(gv, gf, 76, 106, 7, 16, f"{fn.name}::Figure 3 R76:106 C7:16")
        r1 = [(r, gv.get((r, 8)), gv.get((r+14, 9)), round(gv.get((r+14, 9))/gv.get((r, 8)), 7))
              for r in range(80, 90) if isinstance(gv.get((r, 8)), (int, float)) and isinstance(gv.get((r+14, 9)), (int, float)) and gv.get((r, 8)) != 0]
        r2 = [(r, gv.get((r, 8)), gv.get((r, 14)), round(gv.get((r, 14))/gv.get((r, 8)), 7))
              for r in range(94, 104) if isinstance(gv.get((r, 8)), (int, float)) and isinstance(gv.get((r, 14)), (int, float)) and gv.get((r, 8)) != 0]
        log(f"  Ratio I94:I102 (Liver Ifn-a4 KO) / H80:H88 (Liver Ifn-b WT): {r1}")
        log(f"  Ratio N94:N101 (Lung Ifn-a4 WT) / H94:H101 (Liver Ifn-a4 WT): {r2}")

    elif pid == "PMC13537684":
        for ck, cv in caps["captions"].items():
            if "6" in ck:
                log(f"  Caption [{ck}]: {cv[:700]}")
        fn = d / "pbio.3003649.s013.xlsx"
        gv, gf = load_sheet_grid(fn, "6C")
        oox = inspect_raw_ooxml(fn, "6C", {"B3", "C3", "D3", "B10", "C10", "D10", "B18", "C18", "D18"})
        log(f"  6C formulas={oox['sheets'].get('6C',{}).get('total_formulas_in_sheet')} sample={oox['sheets'].get('6C',{}).get('cells')}")
        errs = []
        for r in range(3, 19):
            b, c, dv = gv.get((r, 2)), gv.get((r, 3)), gv.get((r, 4))
            mid = (b + c) / 2.0
            errs.append((r, b, c, dv, round(mid, 7), round(dv - mid, 7)))
        log(f"  6C WT3 vs (WT1+WT2)/2 across ALL 16 doses: max_abs_err={max(abs(x[5]) for x in errs):.7f}")
        for e in errs:
            log(f"    R{e[0]:02d}: WT1={e[1]}, WT2={e[2]}, (WT1+WT2)/2={e[4]}, WT3={e[3]}, diff={e[5]:+.7f}")
        # Scan ALL sheets in s013 for any other C=(A+B)/2!
        wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
        for sh in wb.sheetnames:
            if sh == "6C": continue
            gvs, gfs = load_sheet_grid(fn, sh)
            max_r = max((k[0] for k in gvs), default=0)
            max_c = max((k[1] for k in gvs), default=0)
            for c in range(1, max_c - 1):
                hits = 0; tot = 0
                for r in range(1, max_r + 1):
                    v1, v2, v3 = gvs.get((r, c)), gvs.get((r, c+1)), gvs.get((r, c+2))
                    if all(isinstance(x, float) for x in (v1, v2, v3)) and abs(v1 - v2) > 1e-4:
                        tot += 1
                        if abs(v3 - (v1 + v2)/2.0) < 1e-4:
                            hits += 1
                if tot >= 5 and hits / tot >= 0.8:
                    log(f"  EXTRA SYM TRIPLET in {sh} cols {col_letter(c)},{col_letter(c+1)},{col_letter(c+2)}: {hits}/{tot}")
        wb.close()

    elif pid == "PMC12875582":
        for ck, cv in caps["captions"].items():
            if any(x in ck for x in ["3", "4", "5", "6", "I"]):
                if "7.8" in cv or "15.6" in cv or "current" in cv.lower() or "tevc" in cv.lower() or "oocyte" in cv.lower() or "panel i" in cv.lower():
                    log(f"  Caption [{ck}]: {cv[:700]}")
        for p in caps["matched_paras"][:4]:
            log(f"  Text: {p[:450]}")
        fn = d / "pbio.3003609.s022.xlsx"
        gv, gf = load_sheet_grid(fn, "Panel I")
        oox = inspect_raw_ooxml(fn, "Panel I", {"B2", "C2", "D2", "E2", "F2", "B50", "C50", "D50"})
        log(f"  Panel I formulas={oox['sheets'].get('Panel I',{}).get('total_formulas_in_sheet')} sample={oox['sheets'].get('Panel I',{}).get('cells')}")
        max_r = max(k[0] for k in gv)
        r_cb = []; r_db = []; r_eb = []; r_fb = []
        for r in range(2, max_r + 1):
            b, c, dv, e, f = gv.get((r,2)), gv.get((r,3)), gv.get((r,4)), gv.get((r,5)), gv.get((r,6))
            if all(isinstance(x, (int, float)) for x in (b, c, dv)) and abs(b) > 1e-5:
                r_cb.append(c / b)
                r_db.append(dv / b)
                if isinstance(e, (int, float)): r_eb.append(e / b)
                if isinstance(f, (int, float)): r_fb.append(f / b)
        cb_exact = sum(1 for x in r_cb if abs(x - 1.627604) < 0.001)
        db_exact = sum(1 for x in r_db if abs(x - 2.8125) < 0.001)
        log(f"  Panel I total rows={max_r-1}, non-zero B={len(r_cb)}")
        log(f"    C(15.6 uM) / B(7.8 uM) == 1.627604 (±0.001): {cb_exact}/{len(r_cb)} (min={min(r_cb):.6f}, max={max(r_cb):.6f})")
        log(f"    D(31.2 uM) / B(7.8 uM) == 2.812500 (±0.001): {db_exact}/{len(r_db)} (min={min(r_db):.6f}, max={max(r_db):.6f})")
        # Check E and F min/max ratio too + check ALL other xlsx files in PMC12875582 for constant column ratios!
        if r_eb:
            log(f"    E(62.4 uM) / B(7.8 uM): min={min(r_eb):.4f}, max={max(r_eb):.4f}")
        if r_fb:
            log(f"    F(124.8 uM) / B(7.8 uM): min={min(r_fb):.4f}, max={max(r_fb):.4f}")
        # Scan all other xlsx files in PMC12875582 for exact constant ratios
        for ofn in excels:
            if ofn == fn or ofn.suffix.lower() != ".xlsx": continue
            wb = openpyxl.load_workbook(ofn, data_only=True, read_only=True)
            for sh in wb.sheetnames:
                gvo, _ = load_sheet_grid(ofn, sh)
                mr = max((k[0] for k in gvo), default=0)
                mc = max((k[1] for k in gvo), default=0)
                if mr >= 30 and mc >= 3:
                    for c1 in range(2, min(mc+1, 10)):
                        for c2 in range(c1+1, min(mc+1, 10)):
                            rs = [gvo[(r,c2)]/gvo[(r,c1)] for r in range(2, min(mr+1, 500))
                                  if isinstance(gvo.get((r,c1)), (int,float)) and isinstance(gvo.get((r,c2)), (int,float)) and abs(gvo[(r,c1)]) > 1e-5]
                            if len(rs) >= 20:
                                med = sorted(rs)[len(rs)//2]
                                if med != 0 and sum(1 for x in rs if abs(x - med)/abs(med) < 0.001) / len(rs) > 0.95:
                                    log(f"  EXTRA RATIO CLONE in {ofn.name}::{sh} Col {col_letter(c2)}/{col_letter(c1)} = {med:.6f} ({len(rs)} pts)")
            wb.close()

    elif pid == "PMC13229367":
        for ck, cv in caps["captions"].items():
            if "S1" in ck or "1" in ck:
                log(f"  Caption [{ck}]: {cv[:500]}")
        fn = d / "pbio.3003811.s016.xlsx"
        gv, gf = load_sheet_grid(fn, "Figure S1")
        oox = inspect_raw_ooxml(fn, "Figure S1", None)
        log(f"  Figure S1 formulas={oox['sheets'].get('Figure S1',{}).get('total_formulas_in_sheet')}")
        dump_block(gv, gf, 1, 16, 8, 22, f"{fn.name}::Figure S1 S1B (R1:16 C8:22)")
        dump_block(gv, gf, 28, 44, 8, 22, f"{fn.name}::Figure S1 S1D (R28:44 C8:22)")
        # Compare S1B J5:U9 vs S1D J32:U36
        eq_all = sum(1 for r in range(5, 10) for c in range(10, 22) if gv.get((r, c)) == gv.get((r+27, c)) and gv.get((r, c)) is not None)
        tot_all = sum(1 for r in range(5, 10) for c in range(10, 22) if gv.get((r, c)) is not None)
        log(f"  S1B (J5:U9) vs S1D (J32:U36) EXACT={eq_all}/{tot_all}")

    elif pid in ["PMC13795799", "PMC13623151", "PMC13432146", "PMC13375009"]:
        for ck, cv in caps["captions"].items():
            if any(x in ck for x in ["1", "2", "6", "7", "S"]):
                log(f"  Caption [{ck}]: {cv[:550]}")
        for p in caps["matched_paras"][:6]:
            log(f"  Text: {p[:450]}")

OUT_TXT.write_text("\n".join(out_lines), encoding="utf-8")
OUT_JSON.write_text(json.dumps(proof_records, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
log(f"\nDONE! Saved {OUT_TXT} ({OUT_TXT.stat().st_size} bytes)")

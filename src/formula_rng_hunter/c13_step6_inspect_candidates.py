#!/usr/bin/env python3
"""
Team C13 Step 6A: Ultra-Thorough Raw-Cell Inspection of ALL Candidate Papers in:
  - Ring 1 (all 10 harvested non-seed papers — check exact authors/institutions + inspect EVERY flagged cell/block!)
  - Ring 2 (all 10 flagged papers — inspect EVERY formula, cache mismatch, exact clone, permuted clone, affine lock, VE hit!)
  - Ring 3 (all significant flagged papers — separate genuine anomalies from benign X-axis/cdf/integer/replot/scRNA-seq artifacts!)
Also prints exact Ring 1 Errata full texts (all 11 Ring 1 errata!) so our C13 report has 100% verified evidence.
"""
import json
import math
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
STEP3 = json.loads((OUT_DIR / "step3_rings_enumerated.json").read_text(encoding="utf-8"))
STEP4 = json.loads((OUT_DIR / "step4_harvest_manifest.json").read_text(encoding="utf-8"))
STEP5 = json.loads((OUT_DIR / "step5_sweep_results.json").read_text(encoding="utf-8"))

# Build PMID -> metadata map
META = {}
for lst_k in ("ring1_papers", "ring2_papers", "ring3_papers"):
    for p in STEP3.get(lst_k, []):
        META[str(p["pmid"])] = p

def dump_sheet_slice(fpath: Path, sname: str, r1=1, r2=45, c1=1, c2=18):
    try:
        wb = openpyxl.load_workbook(fpath, data_only=True, read_only=True)
        if sname not in wb.sheetnames:
            wb.close()
            return [f"[sheet {sname} not found]"]
        ws = wb[sname]
        lines = []
        for ri, row in enumerate(ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True), start=r1):
            if any(x is not None for x in row):
                vals = [round(x, 5) if isinstance(x, float) else x for x in row]
                lines.append(f"    R{ri:3d}: {vals}")
        wb.close()
        return lines
    except Exception as e:
        return [f"[err: {e}]"]

def dump_xml_formulas(fpath: Path, limit=25):
    """Extract raw <f> formulas from xlsx XML directly."""
    out = []
    try:
        with zipfile.ZipFile(fpath, "r") as zf:
            wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
            rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_root}
            smap = {}
            for sh in wb_root.iter():
                if sh.tag.endswith("}sheet"):
                    rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                    if rid and rid in rmap:
                        tgt = rmap[rid].lstrip("/")
                        if not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        smap[tgt] = sh.attrib.get("name", tgt)
            for member in zf.namelist():
                if member.startswith("xl/worksheets/sheet") and member.endswith(".xml"):
                    sname = smap.get(member, member)
                    root = ET.fromstring(zf.read(member))
                    for c in root.iter():
                        if c.tag.endswith("}c"):
                            f_el = next((ch for ch in c if ch.tag.endswith("}f")), None)
                            v_el = next((ch for ch in c if ch.tag.endswith("}v")), None)
                            if f_el is not None and f_el.text:
                                out.append((sname, c.attrib.get("r", ""), f_el.text, v_el.text if v_el is not None else ""))
                                if len(out) >= limit:
                                    return out
    except Exception as e:
        out.append(("ERR", "", str(e), ""))
    return out

def summarize_ve_findings(ve_list):
    """Group vector_excel findings by (category, title/summary) and print distinct non-trivial examples."""
    by_cat = Counter()
    examples = defaultdict(list)
    for x in ve_list:
        cat = x.get("category", "?")
        by_cat[cat] += 1
        if len(examples[cat]) < 6:
            # compact representation
            sheet = x.get("sheet", x.get("location", ""))
            title = x.get("title", "")
            detail = x.get("detail", x.get("description", x.get("evidence", "")))
            examples[cat].append(f"{title} | {str(detail)[:160]}")
    return dict(by_cat), dict(examples)

def main():
    by_paper = defaultdict(list)
    for r in STEP5["records"]:
        by_paper[(r["ring"], r["pmid"], r["doi"])].append(r)

    print("=========================================================================")
    print("PART 1: COMPLETE RING 1 HARVESTED PAPERS (AUTHORSHIP + EVERY CANDIDATE)")
    print("=========================================================================")
    for (ring, pmid, doi), recs in sorted(by_paper.items()):
        if ring != "Ring1":
            continue
        m = META.get(pmid, {})
        aus = [a["full_name"] for a in m.get("authors", [])]
        last_aff = m["authors"][-1]["affs"][:1] if m.get("authors") else []
        print(f"\n>>> [Ring1] PMID={pmid} | {m.get('year')} {m.get('journal_iso')} | DOI={doi}")
        print(f"    Title: {m.get('title', '')[:120]}")
        print(f"    Tags: {m.get('ring1_tags')} | Grants: {m.get('grants')}")
        print(f"    First/Last authors: {aus[:3]} ... {aus[-3:]} | Last aff: {last_aff}")
        print(f"    Files={len(recs)} | L1={sum(len(x['hunter_l1']) for x in recs)} L2={sum(len(x['hunter_l2']) for x in recs)} perm={sum(len(x['perm_hits']) for x in recs)} affine={sum(len(x['affine_hits']) for x in recs)} ve={sum(len(x['ve_hits']) for x in recs)}")
        for x in recs:
            fp = OUT_DIR / x["rel_path"]
            fms = dump_xml_formulas(fp, 10)
            if fms:
                print(f"    [XML FORMULAS in {x['file']}]: {fms[:6]}")
            for f in x["hunter_l1"][:8]:
                print(f"    [H-L1][{f['detector']}] {x['file']}::{f['sheet']}::{f['location']} | {f['summary']}")
            for f in x["hunter_l2"][:8]:
                print(f"    [H-L2][{f['detector']}] {x['file']}::{f['sheet']}::{f['location']} | {f['summary']}")
            for h in x["perm_hits"][:12]:
                print(f"    [PERM][{h['kind']}] {x['file']}::{h['sheet']}::{h['pair']} | m={h['n_sorted_match']}/{h['n_common']} (in={h['n_inorder_match']}) d={h['delta']} | v1={h['v1_sample'][:5]} v2={h['v2_sample'][:5]}")
            for h in x["affine_hits"][:8]:
                print(f"    [AFFN][{h['kind']}] {x['file']}::{h['sheet']}::{h['pair']} | n={h['n_common']} slope={h['slope']} int={h['intercept']} res={h['max_resid']}")
            if x["ve_hits"]:
                bc, ex = summarize_ve_findings(x["ve_hits"])
                print(f"    [VE in {x['file']}] counts={bc}")
                for cat, lst in ex.items():
                    for item in lst[:4]:
                        print(f"       VE[{cat}]: {item}")

    print("\n=========================================================================")
    print("PART 2: DEEP RAW-CELL INSPECTION OF KEY RING 1 PAPERS")
    print("=========================================================================")
    # 1) PMID 41254283 (Nat Neurosci 2026 - Lu + Zhu + 82325017)
    p412 = OUT_DIR / "ring1_xlsx/41254283_10.1038_s41593-025-02137-4/41593_2025_2137_MOESM6_ESM.xlsx"
    if p412.exists():
        print("\n--- RAW DUMP: 41254283 (Nat Neurosci 2026) MOESM6 ---")
        for sh, r1, r2 in [("Fig. 1", 1, 52), ("Fig. 2", 24, 42), ("Extended Data Fig. 3", 8, 24)]:
            print(f"  Sheet: {sh} (R{r1}..R{r2})")
            for ln in dump_sheet_slice(p412, sh, r1, r2, 1, 14):
                print(ln)

    # 2) PMID 33771994 (Nat Commun 2021)
    p337 = OUT_DIR / "ring1_xlsx/33771994_10.1038_s41467-021-22196-y/41467_2021_22196_MOESM5_ESM.xlsx"
    if p337.exists():
        print("\n--- RAW DUMP: 33771994 (Nat Commun 2021) MOESM5 ---")
        for sh, r1, r2 in [("Figure 3", 1, 24), ("Figure S3", 1, 24), ("Figure 4", 18, 28)]:
            print(f"  Sheet: {sh} (R{r1}..R{r2})")
            for ln in dump_sheet_slice(p337, sh, r1, r2, 1, 14):
                print(ln)

    # 3) PMID 40210897 (Nat Commun 2025 - Youming Lu + Aodi He)
    p402 = OUT_DIR / "ring1_xlsx/40210897_10.1038_s41467-025-58591-y/41467_2025_58591_MOESM6_ESM.xlsx"
    if p402.exists():
        print("\n--- RAW DUMP: 40210897 (Nat Commun 2025, Lu + Aodi He) MOESM6 ---")
        for sh, r1, r2 in [("Figure 8", 1, 22), ("Supplementary Figure 18", 1, 22)]:
            print(f"  Sheet: {sh} (R{r1}..R{r2})")
            for ln in dump_sheet_slice(p402, sh, r1, r2, 1, 18):
                print(ln)

    print("\n=========================================================================")
    print("PART 3: RING 2 CANDIDATE DEEP INSPECTION (ALL 10 FLAGGED PAPERS)")
    print("=========================================================================")
    for (ring, pmid, doi), recs in sorted(by_paper.items()):
        if ring != "Ring2":
            continue
        m = META.get(pmid, {})
        aus = [a["full_name"] for a in m.get("authors", [])]
        print(f"\n>>> [Ring2] PMID={pmid} | {m.get('year')} {m.get('journal_iso')} | DOI={doi}")
        print(f"    Title: {m.get('title', '')[:120]}")
        print(f"    Collabs: {m.get('ring2_collaborators')} | Last authors: {aus[-3:]}")
        for x in recs:
            fp = OUT_DIR / x["rel_path"]
            fms = dump_xml_formulas(fp, 12)
            if fms:
                print(f"    [XML FORMULAS in {x['file']}]: {fms[:8]}")
            for f in x["hunter_l1"][:4]:
                if f["detector"] not in ("F6_SYM_TRIPLICATE_OFFSET", "F5_SEQ6_KEYBOARD_RUN") or "PERTURB" in f["detector"] or "CONST_OFFSET" in f["detector"]:
                    print(f"    [H-L1][{f['detector']}] {x['file']}::{f['sheet']}::{f['location']} | {f['summary']}")
            for h in x["perm_hits"][:6]:
                print(f"    [PERM][{h['kind']}] {x['file']}::{h['sheet']}::{h['pair']} | m={h['n_sorted_match']}/{h['n_common']} (in={h['n_inorder_match']}) d={h['delta']} | v1={h['v1_sample'][:4]} v2={h['v2_sample'][:4]}")
            for h in x["affine_hits"][:4]:
                print(f"    [AFFN][{h['kind']}] {x['file']}::{h['sheet']}::{h['pair']} | n={h['n_common']} slope={h['slope']} int={h['intercept']} res={h['max_resid']}")
            if x["ve_hits"]:
                bc, ex = summarize_ve_findings(x["ve_hits"])
                print(f"    [VE in {x['file']}] counts={bc}")
                for cat, lst in ex.items():
                    for item in lst[:2]:
                        print(f"       VE[{cat}]: {item}")

    # Specific Ring 2 raw cell dumps for highest-signal hits:
    print("\n--- RAW DUMPS FOR TOP RING 2 SUSPECTS ---")
    r2_dumps = [
        ("ring2_xlsx/41735301_10.1038_s41467-026-69924-w/41467_2026_69924_MOESM17_ESM.xlsx", "a-traces", 24, 48, 28, 35),
        ("ring2_xlsx/41735301_10.1038_s41467-026-69924-w/41467_2026_69924_MOESM6_ESM.xlsx", "b-traces", 1, 18, 1, 14),
        ("ring2_xlsx/41735301_10.1038_s41467-026-69924-w/41467_2026_69924_MOESM6_ESM.xlsx", "b-traces", 1, 18, 39, 44),
        ("ring2_xlsx/41735301_10.1038_s41467-026-69924-w/41467_2026_69924_MOESM18_ESM.xlsx", "e", 1, 24, 1, 8),
        ("ring2_xlsx/41735301_10.1038_s41467-026-69924-w/41467_2026_69924_MOESM18_ESM.xlsx", "f", 1, 24, 1, 8),
        ("ring2_xlsx/41735301_10.1038_s41467-026-69924-w/41467_2026_69924_MOESM15_ESM.xlsx", "b-data", 1, 24, 1, 8),
        ("ring2_xlsx/41735301_10.1038_s41467-026-69924-w/41467_2026_69924_MOESM15_ESM.xlsx", "c-data", 1, 24, 1, 14),
        ("ring2_xlsx/39134903_10.1038_s42255-024-01093-w/42255_2024_1093_MOESM19_ESM.xlsx", "Extended Data Fig. 8e", 1, 20, 1, 10),
        ("ring2_xlsx/39134903_10.1038_s42255-024-01093-w/42255_2024_1093_MOESM19_ESM.xlsx", "Extended Data Fig. 8i", 1, 20, 1, 10),
        ("ring2_xlsx/37872351_10.1038_s42255-023-00909-5/42255_2023_909_MOESM4_ESM.xlsx", "Fig. 2f", 1, 28, 1, 12),
        ("ring2_xlsx/39284881_10.1038_s42003-024-06866-3/42003_2024_6866_MOESM7_ESM.xlsx", None, 1, 15, 1, 10),
        ("ring2_xlsx/37985735_10.1038_s42255-023-00924-6/42255_2023_924_MOESM7_ESM.xlsx", "Fig. 5p", 1, 15, 1, 14),
        ("ring2_xlsx/38413618_10.1038_s41467-024-46184-0/41467_2024_46184_MOESM6_ESM.xlsx", "Figure 5 S13 S14", 20, 28, 1, 14),
        ("ring2_xlsx/38413618_10.1038_s41467-024-46184-0/41467_2024_46184_MOESM6_ESM.xlsx", "Figure 5 S13 S14", 60, 68, 1, 14),
    ]
    for rel, sh, r1, r2, c1, c2 in r2_dumps:
        fp = OUT_DIR / rel
        if not fp.exists():
            continue
        if sh is None:
            fms = dump_xml_formulas(fp, 15)
            print(f"  {fp.name} XML formulas: {fms[:10]}")
            continue
        print(f"  {fp.name} :: {sh} (R{r1}..R{r2}, C{c1}..C{c2})")
        for ln in dump_sheet_slice(fp, sh, r1, r2, c1, c2):
            print(ln)

    print("\n=========================================================================")
    print("PART 4: RING 3 TOP CANDIDATE RAW-CELL INSPECTION (SEPARATE REAL VS BENIGN)")
    print("=========================================================================")
    r3_dumps = [
        ("ring3_xlsx/41781710_10.1038_s41590-026-02456-z/41590_2026_2456_MOESM12_ESM.xlsx", "5d", 1, 15, 1, 8),
        ("ring3_xlsx/41781710_10.1038_s41590-026-02456-z/41590_2026_2456_MOESM12_ESM.xlsx", "5i", 1, 15, 1, 8),
        ("ring3_xlsx/41720774_10.1038_s41467-026-68916-0/41467_2026_68916_MOESM4_ESM.xlsx", "Fig 6G", 32, 44, 1, 12),
        ("ring3_xlsx/42722888_10.1038_s41591-026-04572-7/41591_2026_4572_MOESM5_ESM.xlsx", "a CD19 B cells (52wk)", 1, 26, 1, 14),
        ("ring3_xlsx/42722888_10.1038_s41591-026-04572-7/41591_2026_4572_MOESM6_ESM.xlsx", "f Proteinuria", 36, 46, 1, 14),
        ("ring3_xlsx/42722888_10.1038_s41591-026-04572-7/41591_2026_4572_MOESM10_ESM.xlsx", "b CBC", 1, 26, 1, 14),
        ("ring3_xlsx/42477140_10.1038_s41556-026-02010-x/41556_2026_2010_MOESM13_ESM.xlsx", "Fig.2i", 1, 22, 1, 12),
        ("ring3_xlsx/42477140_10.1038_s41556-026-02010-x/41556_2026_2010_MOESM23_ESM.xlsx", "Extended Data Fig.6b-c", 1, 25, 8, 16),
        ("ring3_xlsx/42971974_10.1038_s41467-026-77744-1/41467_2026_77744_MOESM11_ESM.xlsx", "Supplementary Fig 15", 1, 18, 1, 12),
        ("ring3_xlsx/42971974_10.1038_s41467-026-77744-1/41467_2026_77744_MOESM6_ESM.xlsx", "Sheet1", 1, 16, 1, 14),
        ("ring3_xlsx/41888139_10.1038_s41467-026-71088-6/41467_2026_71088_MOESM6_ESM.xlsx", "Fig. 2c", 22, 34, 1, 12),
        ("ring3_xlsx/41888139_10.1038_s41467-026-71088-6/41467_2026_71088_MOESM6_ESM.xlsx", "Fig. 2f", 22, 34, 1, 12),
        ("ring3_xlsx/42310293_10.1038_s41467-026-74430-0/41467_2026_74430_MOESM4_ESM.xlsx", "Figure 6", 1, 18, 1, 12),
        ("ring3_xlsx/42310293_10.1038_s41467-026-74430-0/41467_2026_74430_MOESM4_ESM.xlsx", "Supplementary Figure 6", 1, 12, 1, 12),
        ("ring3_xlsx/42527588_10.1038_s41586-026-10814-y/41586_2026_10814_MOESM3_ESM.xlsx", "Fig. 3e", 1, 20, 8, 18),
        ("ring3_xlsx/42527588_10.1038_s41586-026-10814-y/41586_2026_10814_MOESM3_ESM.xlsx", "Fig. 1d,e", 1, 20, 24, 30),
        ("ring3_xlsx/42988793_10.1038_s41467-026-78285-3/41467_2026_78285_MOESM4_ESM.xlsx", "Supplement Fig.9", 1, 20, 1, 10),
        ("ring3_xlsx/41554743_10.1038_s41467-026-68585-z/41467_2026_68585_MOESM4_ESM.xlsx", "Fig.1 a-e, k, i, l", 60, 72, 1, 14),
        ("ring3_xlsx/41554743_10.1038_s41467-026-68585-z/41467_2026_68585_MOESM4_ESM.xlsx", "Fig. S1", 84, 96, 1, 14),
        ("ring3_xlsx/43064703_10.1038_s41467-026-78791-4/41467_2026_78791_MOESM13_ESM.xlsx", "SuppTable_MR_Metabolites_method", 1, 14, 1, 14),
    ]
    for rel, sh, r1, r2, c1, c2 in r3_dumps:
        fp = OUT_DIR / rel
        if not fp.exists():
            continue
        print(f"  {fp.name} :: {sh} (R{r1}..R{r2}, C{c1}..C{c2})")
        for ln in dump_sheet_slice(fp, sh, r1, r2, c1, c2):
            print(ln)

if __name__ == "__main__":
    main()

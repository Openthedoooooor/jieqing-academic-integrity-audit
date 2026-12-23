#!/usr/bin/env python3
"""
Team C13 Step 6B: Surgical Raw-Cell, XML-Formula & Figure-Legend Verification of EVERY Final Suspect
across Ring 1, Ring 2, and Ring 3 + Retrieval of all 11 Ring 1 Erratum Notices.
"""
import json
import math
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import numpy as np
import openpyxl
import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
STEP3 = json.loads((OUT_DIR / "step3_rings_enumerated.json").read_text(encoding="utf-8"))
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"}

META = {}
for k in ("ring1_papers", "ring2_papers", "ring3_papers"):
    for p in STEP3.get(k, []):
        META[str(p["pmid"])] = p

def dump_rows(fpath: Path, sname: str, r1, r2, c1=1, c2=20):
    wb = openpyxl.load_workbook(fpath, data_only=True, read_only=True)
    ws = wb[sname]
    out = []
    for ri, row in enumerate(ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True), start=r1):
        if any(x is not None for x in row):
            out.append(f"  R{ri:3d}: {[round(x, 6) if isinstance(x, float) else x for x in row]}")
    wb.close()
    return out

def dump_formulas_for_sheet(fpath: Path, target_sheet: str):
    out = []
    with zipfile.ZipFile(fpath, "r") as zf:
        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_root}
        tgt = None
        for sh in wb_root.iter():
            if sh.tag.endswith("}sheet") and sh.attrib.get("name") == target_sheet:
                rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                if rid in rmap:
                    t = rmap[rid].lstrip("/")
                    tgt = t if t.startswith("xl/") else "xl/" + t
        if not tgt or tgt not in zf.namelist():
            return out
        root = ET.fromstring(zf.read(tgt))
        for c in root.iter():
            if c.tag.endswith("}c"):
                f_el = next((ch for ch in c if ch.tag.endswith("}f")), None)
                v_el = next((ch for ch in c if ch.tag.endswith("}v")), None)
                if f_el is not None:
                    ref = c.attrib.get("r", "")
                    ft = f_el.text or f"<shared si={f_el.attrib.get('si')} ref={f_el.attrib.get('ref')}>"
                    vt = v_el.text if v_el is not None else ""
                    # skip benign AVERAGE/STDEV/COUNT/SQRT
                    if not any(b in ft.upper() for b in ("AVERAGE(", "STDEV", "COUNT(", "SQRT(")):
                        out.append((ref, ft, vt))
    return out

def print_meta(pmid: str):
    m = META.get(pmid, {})
    print(f"META PMID={pmid} | {m.get('year')} {m.get('journal')} | DOI={m.get('doi')} | PMCID={m.get('pmcid')}")
    print(f"  Title: {m.get('title')}")
    print(f"  Grants: {m.get('grants')}")
    for i, a in enumerate(m.get("authors", []), 1):
        if i <= 3 or i >= len(m.get("authors", [])) - 3 or a["full_name"] in ("Hao Li", "Dan Liu", "Youming Lu", "Ling-Qiang Zhu", "Aodi He"):
            print(f"    [{i:2d}] {a['full_name']} | {'; '.join(a['affs'][:2])}")

def main():
    print("==========================================================================")
    print("1. RING 1 SUSPECT: PMID 40210897 (Nat Commun 2025, Youming Lu + Aodi He)")
    print("==========================================================================")
    print_meta("40210897")
    p402 = OUT_DIR / "ring1_xlsx/40210897_10.1038_s41467-025-58591-y/41467_2025_58591_MOESM6_ESM.xlsx"
    if p402.exists():
        wb = openpyxl.load_workbook(p402, data_only=True, read_only=True)
        print("  Sheets:", wb.sheetnames)
        # Check EVERY sheet for SEM == |Mean| / sqrt(N)!!
        print("  Checking ALL sheets of 40210897 for exact SEM == |Mean|/sqrt(N) (CV=100% lock):")
        for sn in wb.sheetnames:
            ws = wb[sn]
            mat = [list(r) for r in ws.iter_rows(min_row=1, max_row=220, max_col=25, values_only=True)]
            for r_i, row in enumerate(mat[:10]):
                for c_i, val in enumerate(row):
                    if isinstance(val, str) and val.strip().lower() == "mean":
                        # check next col is SEM and next is N
                        if c_i + 2 < len(row) and str(row[c_i + 1]).strip().lower() == "sem":
                            ratios = []
                            n_vals = []
                            zero_pairs = 0
                            for rr in range(r_i + 1, len(mat)):
                                if c_i + 2 < len(mat[rr]):
                                    mv, sv, nv = mat[rr][c_i], mat[rr][c_i + 1], mat[rr][c_i + 2]
                                    if isinstance(mv, (int, float)) and isinstance(sv, (int, float)) and isinstance(nv, (int, float)):
                                        if abs(mv) > 1e-6 and sv > 1e-9:
                                            ratios.append(abs(mv) / sv)
                                            n_vals.append(nv)
                                        elif abs(mv) == 0 and sv == 0:
                                            zero_pairs += 1
                            if len(ratios) >= 10:
                                arr_r = np.array(ratios)
                                arr_sqn = np.sqrt(np.array(n_vals))
                                exact_m = int(np.sum(np.abs(arr_r - arr_sqn) < 1e-2))
                                print(f"    Sheet '{sn}' Col {c_i+1}(Mean)/{c_i+2}(SEM)/{c_i+3}(N): n_pts={len(ratios)}, exact(|Mean|/SEM == sqrt(N))={exact_m}/{len(ratios)}, median_ratio={np.median(arr_r):.5f}, median_sqrtN={np.median(arr_sqn):.5f}, zero_pairs={zero_pairs}")
        wb.close()

        print("\n  40210897 Figure 1 (R1..R105, C1..C10):")
        for ln in dump_rows(p402, "Figure 1", 1, 105, 1, 10):
            print(ln)
        print("\n  40210897 Figure 4 (R15..R35, C1..C8):")
        for ln in dump_rows(p402, "Figure 4", 15, 35, 1, 8):
            print(ln)
        print("\n  40210897 Supplementary Figure 15 (R20..R40, C1..C8):")
        for ln in dump_rows(p402, "Supplementary Figure 15", 20, 40, 1, 8):
            print(ln)

    print("\n==========================================================================")
    print("2. RING 2 SUSPECT: PMID 41735301 (Nat Commun 2026, 10.1038/s41467-026-69924-w)")
    print("==========================================================================")
    print_meta("41735301")
    d417 = OUT_DIR / "ring2_xlsx/41735301_10.1038_s41467-026-69924-w"
    if d417.exists():
        # Check ALL non-benign formulas across ALL 15 workbooks of 41735301!
        print("  Checking ALL non-benign XML formulas across ALL 15 xlsx of 41735301:")
        for xp in sorted(d417.glob("*.xlsx")):
            wb = openpyxl.load_workbook(xp, read_only=True)
            snames = wb.sheetnames
            wb.close()
            for sn in snames:
                fms = dump_formulas_for_sheet(xp, sn)
                if fms:
                    print(f"    {xp.name} :: {sn} -> {len(fms)} non-benign formulas! First 10: {fms[:10]}")
        # Check MOESM17 a-traces headers!
        p17 = d417 / "41467_2026_69924_MOESM17_ESM.xlsx"
        if p17.exists():
            print("  MOESM17 a-traces R1..R5 C1..C45:")
            for ln in dump_rows(p17, "a-traces", 1, 5, 1, 45):
                print(ln)
        # Check MOESM7 e-traces Col AE vs AF (cols 31 vs 32)
        p7 = d417 / "41467_2026_69924_MOESM7_ESM.xlsx"
        if p7.exists():
            print("  MOESM7 e-traces R1..R60 C25..C38:")
            for ln in dump_rows(p7, "e-traces", 1, 5, 1, 40):
                print(ln)
            for ln in dump_rows(p7, "e-traces", 25, 55, 29, 34):
                print(ln)
        # Check MOESM6 b-traces R1..R4 C1..C45 (group headers of left block vs right block!)
        p6 = d417 / "41467_2026_69924_MOESM6_ESM.xlsx"
        if p6.exists():
            print("  MOESM6 b-traces R1..R4 C1..C45:")
            for ln in dump_rows(p6, "b-traces", 1, 4, 1, 45):
                print(ln)
        # Check MOESM16 e-traces R1..R15 C1..C20
        p16 = d417 / "41467_2026_69924_MOESM16_ESM.xlsx"
        if p16.exists():
            print("  MOESM16 e-traces R1..R15 C1..C16:")
            for ln in dump_rows(p16, "e-traces", 1, 15, 1, 16):
                print(ln)

    print("\n==========================================================================")
    print("3. RING 2 SUSPECT: PMID 39134903 (Nat Metab 2024, 10.1038/s42255-024-01093-w)")
    print("==========================================================================")
    print_meta("39134903")
    d391 = OUT_DIR / "ring2_xlsx/39134903_10.1038_s42255-024-01093-w"
    if d391.exists():
        print("  MOESM19 Extended Data Fig. 8i (R1..R36, C1..C8):")
        for ln in dump_rows(d391 / "42255_2024_1093_MOESM19_ESM.xlsx", "Extended Data Fig. 8i", 1, 36, 1, 8):
            print(ln)
        print("  MOESM13 Fig 1g (R1..R22, C1..C16):")
        for ln in dump_rows(d391 / "42255_2024_1093_MOESM13_ESM.xlsx", "Fig 1g", 1, 22, 1, 16):
            print(ln)
        print("  MOESM6 Fig 1a (R1..R20, C35..C56):")
        for ln in dump_rows(d391 / "42255_2024_1093_MOESM6_ESM.xlsx", "Fig 1a", 1, 20, 35, 56):
            print(ln)
        print("  MOESM21 Extended Data Fig. 9d (R1..R20, C1..C12 & C20..C32):")
        for ln in dump_rows(d391 / "42255_2024_1093_MOESM21_ESM.xlsx", "Extended Data Fig. 9d", 1, 20, 1, 12):
            print(ln)
        for ln in dump_rows(d391 / "42255_2024_1093_MOESM21_ESM.xlsx", "Extended Data Fig. 9d", 1, 20, 20, 32):
            print(ln)

    print("\n==========================================================================")
    print("4. RING 3 SUSPECT: PMID 41781710 (Nat Immunol 2026, 10.1038/s41590-026-02456-z)")
    print("==========================================================================")
    print_meta("41781710")
    # Fetch Nature HTML figure 5 caption!
    try:
        r = requests.get("https://www.nature.com/articles/s41590-026-02456-z", headers=HEADERS, timeout=30)
        m_cap = re.search(r"Fig\. 5:.*?</figcaption>", r.text, re.S)
        if m_cap:
            txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m_cap.group(0))).strip()
            print("  Fig. 5 Caption:", txt[:1200])
        else:
            # search around Fig. 5
            idx = r.text.find("Fig. 5")
            if idx != -1:
                print("  Fig. 5 snippet:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", r.text[idx:idx+1800]))[:1000])
    except Exception as e:
        print("  Nature caption err:", e)
    p4178 = OUT_DIR / "ring3_xlsx/41781710_10.1038_s41590-026-02456-z/41590_2026_2456_MOESM12_ESM.xlsx"
    if p4178.exists():
        wb = openpyxl.load_workbook(p4178, data_only=True, read_only=True)
        print("  MOESM12 sheets:", wb.sheetnames)
        wb.close()
        for sn in ("5d", "5i"):
            print(f"  MOESM12 :: {sn} (R1..R20):")
            for ln in dump_rows(p4178, sn, 1, 20, 1, 8):
                print(ln)

    print("\n==========================================================================")
    print("5. RING 3 SUSPECT: PMID 42722888 (Nat Med 2026, 10.1038/s41591-026-04572-7)")
    print("==========================================================================")
    print_meta("42722888")
    p4272 = OUT_DIR / "ring3_xlsx/42722888_10.1038_s41591-026-04572-7/41591_2026_4572_MOESM6_ESM.xlsx"
    if p4272.exists():
        print("  MOESM6 :: f Proteinuria (R1..R48, C1..C15):")
        for ln in dump_rows(p4272, "f Proteinuria", 1, 48, 1, 15):
            print(ln)
    p4272_8 = OUT_DIR / "ring3_xlsx/42722888_10.1038_s41591-026-04572-7/41591_2026_4572_MOESM8_ESM.xlsx"
    if p4272_8.exists():
        print("  MOESM8 :: b Fever (R35..R50, C1..C14):")
        for ln in dump_rows(p4272_8, "b Fever", 35, 50, 1, 14):
            print(ln)

    print("\n==========================================================================")
    print("6. RING 3 SUSPECT: PMID 42971974 (Nat Commun 2026, 10.1038/s41467-026-77744-1)")
    print("==========================================================================")
    print_meta("42971974")
    p4297 = OUT_DIR / "ring3_xlsx/42971974_10.1038_s41467-026-77744-1/41467_2026_77744_MOESM11_ESM.xlsx"
    if p4297.exists():
        print("  MOESM11 :: Fig 8f (R205..R225, C1..C14):")
        for ln in dump_rows(p4297, "Fig 8f", 205, 225, 1, 14):
            print(ln)
        print("  MOESM11 :: Supplementary Fig 6c (R1..R16, C1..C16):")
        for ln in dump_rows(p4297, "Supplementary Fig 6c", 1, 16, 1, 16):
            print(ln)

    print("\n==========================================================================")
    print("7. CHECK ALL 11 RING 1 ERRATA NOTICES VIA PUBMED EFETCH")
    print("==========================================================================")
    err_pmids = ["42386951", "40087265", "37189202", "38575681", "39945592", "33725427", "33707743", "28688002", "28279228", "41236543", "39971677"]
    time.sleep(0.5)
    r = requests.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        params={"db": "pubmed", "id": ",".join(err_pmids), "retmode": "xml"},
        timeout=45,
    )
    if r.status_code == 200:
        root = ET.fromstring(r.text)
        for art in root.findall(".//PubmedArticle"):
            ep = art.findtext(".//MedlineCitation/PMID", "")
            ti = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
            ab = " ".join("".join(x.itertext()) for x in art.findall(".//AbstractText"))
            jn = art.findtext(".//Journal/ISOAbbreviation", "")
            yr = art.findtext(".//JournalIssue/PubDate/Year", "")
            print(f"  ERRATUM PMID={ep} ({yr} {jn}): {ti[:100]}")
            if ab:
                print(f"     ABSTRACT: {ab[:320]}")

if __name__ == "__main__":
    main()

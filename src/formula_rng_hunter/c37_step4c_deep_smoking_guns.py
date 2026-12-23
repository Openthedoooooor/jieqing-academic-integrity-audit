#!/usr/bin/env python3
"""
Team C37 Step 4C: Ultra-Deep Raw-XML & Raw-Cell Verification of Top Smoking Guns & Edge Cases!
"""
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import openpyxl
import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_sweep_results.json").read_text(encoding="utf-8"))

META = {str(p["pmid"]): p for plist in S1["lab_papers"].values() for p in plist}


def get_docprops(fp: Path) -> dict:
    dp = {}
    with zipfile.ZipFile(fp, "r") as zf:
        if "docProps/core.xml" in zf.namelist():
            root = ET.fromstring(zf.read("docProps/core.xml"))
            for el in root.iter():
                t = el.tag.split("}")[-1]
                if t in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                    dp[t] = el.text.strip()
    return dp


def dump_formulas(fp: Path, sheet_idx_or_all=None):
    forms = []
    with zipfile.ZipFile(fp, "r") as zf:
        for nm in sorted(zf.namelist()):
            if re.match(r"xl/worksheets/sheet\d+\.xml$", nm):
                root = ET.fromstring(zf.read(nm))
                for c in root.iter():
                    if c.tag.endswith("}c"):
                        ref = c.attrib.get("r", "")
                        f_el = next((ch for ch in c if ch.tag.endswith("}f")), None)
                        v_el = next((ch for ch in c if ch.tag.endswith("}v")), None)
                        if f_el is not None and f_el.text:
                            forms.append((nm, ref, f_el.text, v_el.text if v_el is not None else ""))
    return forms


def main():
    print("================ 1. LAB 2 (PING LIU) PMID 32314960 (eLife 2020) ================")
    m323 = META["32314960"]
    print("  Authors:", [(a["full_name"], a["affs"][:1]) for a in m323["authors"]])
    d323 = next((XLSX_ROOT / "Lab2_PingLiu").glob("32314960*"))
    p_fig8 = d323 / "elife-53986-fig8-data1.xlsx"
    print("  Fig8 docProps:", get_docprops(p_fig8))
    forms8 = dump_formulas(p_fig8)
    print(f"  Fig8 total XML formulas: {len(forms8)} | samples: {forms8[:20]}")
    wb = openpyxl.load_workbook(p_fig8, data_only=True, read_only=True)
    ws = wb["Panel_ABC_bar graph"]
    print("  [Fig8 :: Panel_ABC_bar graph ALL COLS (A..AD) R1..R20]:")
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=22, min_col=1, max_col=32, values_only=True), 1):
        if any(x is not None for x in row):
            # Print col groups: 1..15 (wild type) and 16..32 (second group)
            g1 = [round(x, 5) if isinstance(x, float) else x for x in row[:15]]
            g2 = [round(x, 5) if isinstance(x, float) else x for x in row[15:32]]
            if any(x is not None for x in g1):
                print(f"    WT  R{ri:2d}: {g1}")
            if any(x is not None for x in g2):
                print(f"    MUT R{ri:2d}: {g2}")
    wb.close()
    # Also check ALL other eLife fig*.xlsx for formulas & docProps!
    for fp in sorted(d323.glob("*.xlsx")):
        fs = dump_formulas(fp)
        print(f"  {fp.name:30s}: formulas={len(fs):4d} | docProps={get_docprops(fp)}")
        if fs:
            print(f"      sample formulas: {fs[:6]}")

    print("\n================ 2. LAB 3 (NING WU) PMID 34413521 (Nat Immunol 2021) ================")
    m344 = META["34413521"]
    print("  Title:", m344["title"])
    print("  Last 3 authors:", [(a["full_name"], a["affs"][:1]) for a in m344["authors"][-3:]])
    print("  Errata:", m344["errata_in"])
    d344 = next((XLSX_ROOT / "Lab3_NingWu").glob("34413521*"))
    p19 = d344 / "41590_2021_996_MOESM19_ESM.xlsx"
    print("  MOESM19 docProps:", get_docprops(p19))
    wb = openpyxl.load_workbook(p19, data_only=True, read_only=True)
    ws = wb["ED_Fig10"]
    print("  [MOESM19 :: ED_Fig10 Fig S10,d ALL 35 ROWS (C88..C99 = CJ..CU)]:")
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=36, min_col=88, max_col=100, values_only=True), 1):
        if any(x is not None for x in row):
            fmt = [round(x, 5) if isinstance(x, float) else x for x in row]
            print(f"    R{ri:2d}: {fmt}")
    wb.close()

    # Check MOESM9 Fig. 7!BB1..BJ20 as well
    p9 = d344 / "41590_2021_996_MOESM9_ESM.xlsx"
    print("  MOESM9 docProps:", get_docprops(p9))
    wb = openpyxl.load_workbook(p9, data_only=True, read_only=True)
    ws = wb["Fig. 7"]
    print("  [MOESM9 :: Fig. 7 R1..R16, C52..C63 (AZ..BK)]:")
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=16, min_col=52, max_col=63, values_only=True), 1):
        if any(x is not None for x in row):
            fmt = [round(x, 4) if isinstance(x, float) else x for x in row]
            print(f"    R{ri:2d}: {fmt}")
    wb.close()

    # Fetch PubMed XML for BOTH errata of 34413521 (34608307 & 39117868) + EuropePMC fulltext XML!
    try:
        r = requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pubmed", "id": "34608307,39117868", "retmode": "xml"}, timeout=15)
        if r.status_code == 200:
            root = ET.fromstring(r.text)
            for art in root.findall(".//PubmedArticle"):
                ep = art.findtext(".//MedlineCitation/PMID")
                ti = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
                ab = " ".join("".join(x.itertext()) for x in art.findall(".//AbstractText"))
                pmcid = next((a.text for a in art.findall(".//ArticleId") if a.attrib.get("IdType") == "pmc"), "")
                print(f"  34413521 Erratum PMID={ep} (PMC={pmcid}): {ti} | {ab[:300]}")
                if pmcid:
                    re_pmc = requests.get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=15)
                    if re_pmc.status_code == 200:
                        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re_pmc.text))
                        print(f"    Erratum Fulltext: {txt[:600]}")
    except Exception as e:
        print("  Erratum fetch err:", e)

    print("\n================ 3. LAB 4 (BI-FENG LIU) PMID 42067625 (Nat Microbiol 2026) ================")
    m420 = META["42067625"]
    print("  Title:", m420["title"])
    print("  Authors:", [(a["full_name"], a["affs"][:1]) for a in m420["authors"] if a["full_name"] in ("Bi-Feng Liu", "Peng Chen") or a == m420["authors"][0] or a == m420["authors"][-1]])
    d420 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("42067625*"))
    p420_7 = d420 / "41564_2026_2351_MOESM7_ESM.xlsx"
    print("  MOESM7 docProps:", get_docprops(p420_7), "| formulas:", len(dump_formulas(p420_7)))
    wb = openpyxl.load_workbook(p420_7, data_only=True, read_only=True)
    ws = wb["Fig. 4e"]
    print("  [MOESM7 :: Fig. 4e ALL ROWS]:")
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=45, max_col=8, values_only=True), 1):
        if any(x is not None for x in row):
            print(f"    R{ri:2d}: {list(row)}")
    wb.close()
    # Check what hidden rows VE flagged in 42067625
    for r in S3["records"]:
        if r["pmid"] == "42067625":
            for h in r["ve_hits"]:
                if "hidden" in str(h.get("category", "")).lower():
                    print("  42067625 hidden finding:", r["file"], h)

    print("\n================ 4. LAB 4 (YU XUE) PMID 37198164 & 32483184 IDENTICAL GENE ROWS CHECK ================")
    d371 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("37198164*"))
    p371_6 = d371 / "41467_2023_38414_MOESM6_ESM.xlsx"
    wb = openpyxl.load_workbook(p371_6, data_only=True, read_only=True)
    print("  37198164 MOESM6 sheets:", wb.sheetnames)
    for sn in wb.sheetnames[:3]:
        ws = wb[sn]
        r1 = [list(r)[:10] for r in ws.iter_rows(min_row=1, max_row=3, max_col=10, values_only=True)]
        print(f"    {sn}: {r1}")
    # Inspect rows 20..24 and 105..109 of Supplementary Data 3c
    ws = wb["Supplementary Data 3c"]
    for r1, r2 in [(20, 23), (73, 76), (105, 108), (121, 124)]:
        print(f"    Data 3c R{r1}..R{r2}:")
        for ri, row in enumerate(ws.iter_rows(min_row=r1, max_row=r2, max_col=13, values_only=True), r1):
            print(f"      R{ri:3d}: {[round(x, 5) if isinstance(x, float) else x for x in row]}")
    wb.close()

    # Check 32483184 MOESM9 mRNAs rows 178..183 and 199..202
    d324 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("32483184*"))
    p324_9 = d324 / "41467_2020_16514_MOESM9_ESM.xlsx"
    wb = openpyxl.load_workbook(p324_9, data_only=True, read_only=True)
    ws = wb["mRNAs"]
    print("  32483184 MOESM9 mRNAs headers & R179..182:")
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=4, max_col=12, values_only=True), 1):
        print(f"    R{ri:3d}: {list(row)}")
    for ri, row in enumerate(ws.iter_rows(min_row=178, max_row=182, max_col=12, values_only=True), 178):
        print(f"    R{ri:3d}: {[round(x, 4) if isinstance(x, float) else x for x in row]}")
    wb.close()

    print("\n================ 5. LAB 4 PMID 41507229 (Fig1!B & Fig4!B) + LAB 1 PMID 41083534 NON-FPLC CHECK ================")
    p4150 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("41507229*/41467_2025_68209_MOESM4_ESM.xlsx"))
    wb = openpyxl.load_workbook(p4150, data_only=True, read_only=True)
    for sn in ("Figure1", "Figure 4"):
        ws = wb[sn]
        print(f"  41507229 {sn} A..E R1..R10:")
        for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=10, max_col=5, values_only=True), 1):
            print(f"    R{ri:2d}: {[round(x, 4) if isinstance(x, float) else x for x in row]}")
    wb.close()

    p410 = next((XLSX_ROOT / "Lab1_QiubaiLi_AnbinHuang").glob("41083534*/41467_2025_64149_MOESM4_ESM.xlsx"))
    wb = openpyxl.load_workbook(p410, data_only=True, read_only=True)
    print("  41083534 MOESM4 sheetnames:", wb.sheetnames)
    wb.close()
    for r in S3["records"]:
        if r["pmid"] == "41083534":
            sheets_hit = sorted({f.get("sheet", "") for f in r["frh_l1"] + r["frh_l2"]})
            print("  41083534 FRH hit sheets:", sheets_hit)
            ve_sheets = sorted({str(h.get("title", "")).split(":", 1)[-1][:40] for h in r["ve_hits"]})
            print("  41083534 VE hit samples:", ve_sheets[:10])


if __name__ == "__main__":
    main()

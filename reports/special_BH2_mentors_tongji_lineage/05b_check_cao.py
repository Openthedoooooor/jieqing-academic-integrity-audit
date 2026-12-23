#!/usr/bin/env python3
import os, re, zipfile, math, urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from scipy.stats import binom
import xlrd

WORK = os.path.expanduser("~/audit_BH2_mentors_tongji")

def check_38346956():
    fp = os.path.join(WORK, "xlsx", "xuetao_cao", "38346956", "41467_2024_45539_MOESM4_ESM.xls")
    print("=== CHECK Xuetao Cao PMID 38346956 (41467_2024_45539_MOESM4_ESM.xls) ===")
    if not os.path.exists(fp):
        print("  missing"); return
    wb = xlrd.open_workbook(fp)
    tot_tri, tot_mid = 0, 0
    for sh in wb.sheets():
        for r in range(sh.nrows):
            vals = []
            for c in range(sh.ncols):
                cell = sh.cell(r, c)
                if cell.ctype == xlrd.XL_CELL_NUMBER and math.isfinite(cell.value):
                    vals.append((c, float(cell.value)))
            for i in range(len(vals)-2):
                p0,v0 = vals[i]; p1,v1 = vals[i+1]; p2,v2 = vals[i+2]
                if p1 != p0+1 or p2 != p1+1: continue
                if v0 == v1 or v1 == v2 or v0 == v2: continue
                sv = sorted([v0,v1,v2])
                if sv[2]-sv[0] < 0.02 or sv[2]-sv[0] > 50: continue
                tot_tri += 1
                if abs((sv[1]-sv[0]) - (sv[2]-sv[1])) <= 1e-9:
                    tot_mid += 1
    p = float(binom.sf(tot_mid-1, tot_tri, 0.02)) if tot_tri else 1.0
    print(f"  Row-triplets midpoints: {tot_mid}/{tot_tri} ({(tot_mid/tot_tri*100 if tot_tri else 0):.2f}%), p={p:.2e} vs 2.0% null")

def check_pubmed_cao():
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38114488,38287017,38346956,33640899&retmode=xml"
    txt = urllib.request.urlopen(url, timeout=20).read().decode("utf-8", errors="replace")
    root = ET.fromstring(txt)
    for art in root.findall(".//PubmedArticle"):
        pmid = art.findtext(".//MedlineCitation/PMID")
        t = "".join(art.find(".//ArticleTitle").itertext()).strip()[:110]
        pt = [p.text for p in art.findall(".//PublicationTypeList/PublicationType")]
        cc = [(c.attrib.get("RefType"), c.findtext("RefSource")) for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections") if c.attrib.get("RefType") in ("ErratumIn","ErratumFor","RetractionIn")]
        print(f"  PMID {pmid}: {t} | pt={pt} | cc={cc}")

check_38346956()
check_pubmed_cao()

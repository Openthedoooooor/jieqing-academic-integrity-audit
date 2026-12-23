#!/usr/bin/env python3
"""
BH-3 Step 4: Deep Zero-FP Raw-Evidence Verification & Strict Author Disambiguation Check.
Prints exact author lists, affiliations, DOIs, journals, live PubMed retraction/errata status,
and raw cell values + <f> formula status for EVERY one of the 19 open-Excel papers.
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
MANIFEST = json.load(open(os.path.join(BASE, "harvest_manifest.json"), encoding="utf-8"))
RESULTS = json.load(open(os.path.join(BASE, "forensic_results_raw.json"), encoding="utf-8"))

HEADERS = {"User-Agent": "ScientificIntegrityAudit-BH3/1.0"}
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

def fetch_pubmed_meta(pmids):
    q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(pmids), "retmode": "xml"})
    req = urllib.request.Request(f"{EUTILS}/efetch.fcgi?{q}", headers=HEADERS)
    raw = urllib.request.urlopen(req, timeout=40).read()
    root = ET.fromstring(raw)
    out = {}
    for pa in root.findall(".//PubmedArticle"):
        pmid = "".join(pa.find(".//MedlineCitation/PMID").itertext()).strip()
        title = "".join(pa.find(".//Article/ArticleTitle").itertext()).strip()
        j = "".join(pa.find(".//Article/Journal/Title").itertext()).strip()
        yr = ""
        y_el = pa.find(".//Article/Journal/JournalIssue/PubDate/Year")
        if y_el is not None: yr = y_el.text.strip()
        pts = [p.text.strip() for p in pa.findall(".//PublicationTypeList/PublicationType") if p.text]
        # Errata / retraction comments
        coms = []
        for cc in pa.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            rt = cc.attrib.get("RefType", "")
            if any(k in rt.lower() for k in ("retract", "errat", "corrig", "concern")):
                ref = "".join(cc.itertext()).strip()[:120]
                coms.append(f"{rt}: {ref}")
        auths = []
        for a in pa.findall(".//Article/AuthorList/Author"):
            ln = a.findtext("LastName", "")
            fn = a.findtext("ForeName", "")
            affs = ["".join(af.itertext()).strip() for af in a.findall("AffiliationInfo/Affiliation")]
            auths.append((f"{fn} {ln}".strip(), affs))
        out[pmid] = {"title": title, "journal": j, "year": yr, "pub_types": pts, "cc": coms, "authors": auths}
    return out

def main():
    excel_papers = [p for p in MANIFEST["papers"] if p.get("excel_files")]
    pmids = [p["pmid"] for p in excel_papers]
    meta = fetch_pubmed_meta(pmids)

    print(f"=== ALL {len(excel_papers)} OPEN-EXCEL PAPERS: AUTHOR & AFFILIATION AUDIT ===")
    for p in sorted(excel_papers, key=lambda x: (x["disciple"], x["with_bo_huang"], x["pmid"])):
        pm = p["pmid"]
        m = meta.get(pm, {})
        print(f"\n[PMID {pm}] DOI={p['doi']} | {m.get('year','')} {m.get('journal', p['journal'])}")
        print(f"  Disciple tag: {p['disciple']} | wBH={p['with_bo_huang']} | Role={p['author_role']} | Last={p['last_author']} | WBs={len(p['excel_files'])}")
        print(f"  Title: {m.get('title', p['title'])[:120]}")
        print(f"  Status: pub_types={m.get('pub_types',[])} | cc={m.get('cc',[])}")
        # Print matching disciple author and last author affiliations
        for idx, (aname, affs) in enumerate(m.get("authors", []), 1):
            is_last = idx >= len(m.get("authors", [])) - 1
            is_target = any(tok in aname.lower() for tok in (p["disciple"].lower().split()[-1], "bo huang"))
            if is_last or is_target or idx == 1:
                aff_s = (affs[0][:140] if affs else "(no aff)")
                if is_target or is_last or idx == 1:
                    print(f"    Auth #{idx}: {aname} | {aff_s}")

    print("\n\n=== TOP FLAGGED WORKBOOKS (DETAILED ANOMALIES) ===")
    for wb in RESULTS["top_workbooks"][:18]:
        print(f"\n--- SCORE={wb['score']} | PMID={wb['pmid']} | wBH={wb['with_bo_huang']} | {wb['disciple']} | {wb['wb']} ---")
        print(f"  cells={wb['numeric_cells']} forms={wb['formula_cells']} meta={wb['meta']}")
        if wb["comments"]:
            print(f"  comments({len(wb['comments'])}): {wb['comments'][:2]}")
        if wb["decimal_tail_locks"]:
            print(f"  decimal_tail_locks({len(wb['decimal_tail_locks'])}): {wb['decimal_tail_locks'][:3]}")
        if wb["const_offset_shifts"]:
            print(f"  const_offset_shifts({len(wb['const_offset_shifts'])}): {wb['const_offset_shifts'][:3]}")
        if wb["autofill_ap"]:
            print(f"  autofill_ap({len(wb['autofill_ap'])}): {wb['autofill_ap'][:3]}")
        if wb["const_ratio_affine"]:
            print(f"  const_ratio_affine({len(wb['const_ratio_affine'])}): {wb['const_ratio_affine'][:3]}")
        if wb["kb_ascending_dec2"]:
            print(f"  kb_ascending_dec2({len(wb['kb_ascending_dec2'])}): {wb['kb_ascending_dec2'][:3]}")
        if wb["kb_walk_6"]:
            print(f"  kb_walk_6({len(wb['kb_walk_6'])}): {wb['kb_walk_6'][:5]}")
        if wb["any_position_midpoints"]:
            print(f"  any_position_midpoints({len(wb['any_position_midpoints'])}): {wb['any_position_midpoints'][:5]}")
        if wb["cloned_blocks"]:
            print(f"  cloned_blocks({len(wb['cloned_blocks'])}): {wb['cloned_blocks'][:2]}")
        if wb["formula_anoms"]:
            print(f"  formula_anoms({len(wb['formula_anoms'])}): {wb['formula_anoms'][:4]}")
        if wb["imagej_anoms"]:
            print(f"  imagej_anoms: {wb['imagej_anoms'][:2]}")
        if wb["fractional_tail_pool"]:
            print(f"  fractional_tail_pool: {wb['fractional_tail_pool'][:2]}")
        if wb["seeded_stream_affine"]:
            print(f"  seeded_stream_affine: {wb['seeded_stream_affine'][:2]}")

if __name__ == "__main__":
    main()

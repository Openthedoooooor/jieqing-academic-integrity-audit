#!/usr/bin/env python3
"""Quick R2 probe for Jieqing cohort abstract hits, XML dates, and PMC esearch/efetch behavior."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import requests

sys.path.insert(0, "/home/auditor/10T3/paper_audit/omics_r2")
import accession_auditor
import matrix_forensics

COHORT = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl")
records = [json.loads(ln) for ln in COHORT.open(encoding="utf-8") if ln.strip()]

acc_papers = 0
acc_counter = Counter()
tcga_papers = 0
sample_pmcids = []
for r in records:
    txt = f"{r.get('title', '')}\n{r.get('abstract', '')}"
    hits = accession_auditor.extract_accessions(txt)
    if hits:
        acc_papers += 1
        for h in hits:
            acc_counter[h["repository_type"]] += 1
    if re.search(r"\bTCGA\b", txt, re.I):
        tcga_papers += 1
    if r.get("pmcid") and len(sample_pmcids) < 20:
        sample_pmcids.append(r["pmcid"])

print(f"Total papers: {len(records)}")
print(f"Abstract/title accession papers: {acc_papers} | by repo: {dict(acc_counter)}")
print(f"Abstract/title TCGA mentions: {tcga_papers}")
print(f"Sample PMCIDs: {sample_pmcids[:5]}")

# Test PMC esearch filter on 20 real Jieqing PMCIDs
pmc_clause = " OR ".join(f"{p}[PMCID]" for p in sample_pmcids)
acc_clause = (
    '("GSE*"[Text Word] OR "PRJNA*"[Text Word] OR "PRJEB*"[Text Word] OR '
    '"PRJCA*"[Text Word] OR "CRA*"[Text Word] OR "PXD*"[Text Word] OR '
    '"MTBLS*"[Text Word] OR "SRP*"[Text Word] OR "TCGA"[Text Word])'
)
resp = requests.post(
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
    data={"db": "pmc", "term": f"({pmc_clause}) AND {acc_clause}", "retmode": "json", "retmax": 100},
    timeout=20,
)
print("PMC esearch status:", resp.status_code, "resp:", resp.text[:400])

# Test PMC efetch on first 5 PMCIDs
ids = ",".join(p.replace("PMC", "") for p in sample_pmcids[:5])
r2 = requests.post(
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
    data={"db": "pmc", "id": ids, "retmode": "xml"},
    timeout=30,
)
print("PMC efetch status:", r2.status_code, "bytes:", len(r2.text))
if r2.ok:
    found = accession_auditor.extract_accessions(r2.text)
    print("Accessions extracted from 5 PMC XMLs:", [(f["accession"], f["repository_type"]) for f in found])

# Check raw_pubmed_xml tags (PubDate, MeshHeading)
xml0 = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/raw_pubmed_xml/batch_0000.xml")
if xml0.exists():
    tree = ET.parse(xml0)
    root = tree.getroot()
    arts = root.findall(".//PubmedArticle")
    mesh_cnt = sum(1 for a in arts if a.find(".//MeshHeadingList") is not None)
    db_cnt = sum(1 for a in arts if a.find(".//DataBankList") is not None)
    ad_cnt = sum(1 for a in arts if a.find(".//ArticleDate") is not None)
    print(f"batch_0000.xml articles={len(arts)}, with_MeSH={mesh_cnt}, with_DataBank={db_cnt}, with_ArticleDate={ad_cnt}")

#!/usr/bin/env python3
"""Step 0: Fetch exact PubMed XML of the 5 Wave-2 seed papers for the 4 Cluster C41 PIs,
inspect stat_forensics.py API, and build the exhaustive global exclusion set of all prior
audited PMCIDs/PMIDs across R2 sweeps (strictly read-only)."""

import glob
import json
import os
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
AUDIT_ROOT = Path("/home/auditor/10T3/paper_audit")

SEED_PMIDS = {
    "36928253": ("Jie_Zhang_XMU", "PMC10019680", "81925010"),
    "40587559": ("Jie_Zhang_XMU", "PMC12233908", "81925010"),
    "37788092": ("Qiang_Zou_SJTU", "PMC10688989", "82225020"),
    "37843276": ("Dawang_Zhou_XMU", "PMC10575737", "81925016"),
    "38198526": ("JiaWei_Wang_CEMPS", "PMC10801921", "32025020"),
}

def curl_get(url: str, timeout: int = 25) -> str:
    res = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", str(timeout), url],
        capture_output=True, text=True, check=False
    )
    if res.returncode != 0:
        raise RuntimeError(f"curl failed rc={res.returncode}: {res.stderr[:200]}")
    return res.stdout

def parse_seed_xml():
    pmids_str = ",".join(SEED_PMIDS.keys())
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmids_str}&retmode=xml"
    xml_text = curl_get(url)
    root = ET.fromstring(xml_text)
    out = {}
    for art in root.findall(".//PubmedArticle"):
        pmid = art.findtext(".//MedlineCitation/PMID")
        title = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
        journal = art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or ""
        year = art.findtext(".//Journal/JournalIssue/PubDate/Year") or ""
        grants = [g.findtext("GrantID") for g in art.findall(".//Grant") if g.findtext("GrantID")]
        authors = []
        for au in art.findall(".//AuthorList/Author"):
            ln = au.findtext("LastName") or ""
            fn = au.findtext("ForeName") or ""
            ini = au.findtext("Initials") or ""
            affs = ["".join(a.itertext()).strip() for a in au.findall(".//Affiliation")]
            ids = [f"{i.attrib.get('Source','')}:{i.text}" for i in au.findall("Identifier") if i.text]
            authors.append({"last": ln, "fore": fn, "init": ini, "ids": ids, "affs": affs})
        out[pmid] = {
            "lab_tag": SEED_PMIDS.get(pmid, ("?", "?", "?"))[0],
            "seed_pmcid": SEED_PMIDS.get(pmid, ("?", "?", "?"))[1],
            "journal": journal, "year": year, "title": title,
            "grants": grants,
            "last_3_authors": authors[-3:],
            "matching_pi_authors": [
                a for a in authors
                if a["last"].lower() in {"zhang", "zou", "zhou", "wang"}
                and (a["init"].upper().startswith(("J", "Q", "D")))
            ]
        }
    (BASE / "metadata/seed_papers_xml_parsed.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("=== SEED PAPERS PI SIGNATURES ===")
    for pmid, d in out.items():
        print(f"\n[{d['lab_tag']}] PMID={pmid} ({d['seed_pmcid']}) {d['journal']} {d['year']}")
        print(f"  Grants: {d['grants']}")
        for a in d["last_3_authors"]:
            print(f"  Last3: {a['fore']} {a['last']} ({a['init']}) IDs={a['ids']}")
            for af in a["affs"]:
                print(f"    Aff: {af}")

def build_global_exclusions():
    """Scan all prior sweep/feeder/cluster dirs on R2 (read-only) to extract every audited PMCID."""
    pmcid_re = re.compile(r"\bPMC\d{6,9}\b")
    prior_sources = {}
    all_pmcids = set()
    # Explicitly scan sweep_*, s3_fast_feeder*, hunt_*, cohort_sourcedata*, cluster_C*
    patterns = [
        "sweep_*", "s3_fast_feeder*", "hunt_*", "cohort_sourcedata*", "cluster_C*"
    ]
    seen_dirs = set()
    for pat in patterns:
        for d in sorted(AUDIT_ROOT.glob(pat)):
            if not d.is_dir() or d.name == "cluster_C41_jci_plosb_w3":
                continue
            seen_dirs.add(d)
            d_pmcids = set()
            # 1. Check directory/file names (e.g. xlsx/PMCxxxx)
            for root_p, dirs, files in os.walk(d):
                # don't descend deeply into venv
                dirs[:] = [x for x in dirs if x not in {"venv", "__pycache__", ".git", "node_modules"}]
                for nm in dirs + files:
                    for m in pmcid_re.findall(nm):
                        d_pmcids.add(m)
                # 2. Scan manifest / summary / audit / csv / json files (<= 30MB)
                for fn in files:
                    if not (fn.endswith(".json") or fn.endswith(".csv") or fn.endswith(".jsonl") or fn.endswith(".txt")):
                        continue
                    fp = Path(root_p) / fn
                    try:
                        sz = fp.stat().st_size
                        if sz > 35_000_000:
                            continue
                        low = fn.lower()
                        if any(k in low for k in ["manifest", "audit", "summary", "hit", "paper", "audited", "pmc", "queue", "result", "sweep", "feeder", "ring", "stat"]):
                            txt = fp.read_text(encoding="utf-8", errors="ignore")
                            for m in pmcid_re.findall(txt):
                                d_pmcids.add(m)
                    except Exception:
                        pass
            if d_pmcids:
                prior_sources[d.name] = len(d_pmcids)
                all_pmcids.update(d_pmcids)

    # Also explicitly check if C6 or C26 mention Jia-Wei Wang, Dawang Zhou, Jie Zhang, Qiang Zou
    overlap_check = {}
    for cname in ["cluster_C6_tsinghua_cemps", "cluster_C26_xmu_you_baseline"]:
        cd = AUDIT_ROOT / cname
        if cd.exists():
            hits = []
            for fp in cd.rglob("*.md"):
                txt = fp.read_text(encoding="utf-8", errors="ignore")
                for kw in ["Jia-Wei Wang", "Wang JW", "32025020", "Dawang Zhou", "81925016", "Jie Zhang", "81925010", "Qiang Zou", "82225020"]:
                    if kw.lower() in txt.lower():
                        hits.append((fp.name, kw))
            overlap_check[cname] = hits

    excl = {
        "total_unique_prior_pmcids": len(all_pmcids),
        "per_dir_counts": prior_sources,
        "c6_c26_overlap_check": overlap_check,
        "pmcids": sorted(all_pmcids),
    }
    (BASE / "metadata/global_prior_pmcids.json").write_text(
        json.dumps(excl, indent=2), encoding="utf-8"
    )
    print(f"\n=== GLOBAL EXCLUSION SET: {len(all_pmcids)} unique prior PMCIDs across {len(prior_sources)} dirs ===")
    for k, v in sorted(prior_sources.items(), key=lambda x: -x[1])[:25]:
        print(f"  {k}: {v}")
    print("C6/C26 overlap check:", overlap_check)

def check_stat_forensics():
    sf = AUDIT_ROOT / "vector_excel/stat_forensics.py"
    if sf.exists():
        lines = sf.read_text(encoding="utf-8", errors="ignore").splitlines()
        print(f"\n=== stat_forensics.py ({len(lines)} lines) functions/classes ===")
        for i, l in enumerate(lines, 1):
            if l.startswith(("def ", "class ")):
                print(f"  L{i}: {l}")

if __name__ == "__main__":
    parse_seed_xml()
    build_global_exclusions()
    check_stat_forensics()

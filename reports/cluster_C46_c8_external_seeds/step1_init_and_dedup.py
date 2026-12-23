#!/usr/bin/env python3
"""
Step 1: Extract exact PI author/affiliation/email signatures from the 3 C8 trigger seed XMLs
and build a complete read-only deduplication index of all prior verified hits across C1-C45 & C8.
"""
import csv
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")
C8_HARV = ROOT / "cluster_C8_4errata_labs" / "harvest" / "C8_3_Dali_Li_ECNU"
OUT_DIR = ROOT / "cluster_C46_c8_external_seeds"

SEEDS = [
    ("C46_A_SINH_CAS", "PMC6744433", "10.1038/s41467-019-11839-w"),
    ("C46_B_Fudan_Brain", "PMC9592609", "10.1038/s41467-022-33932-3"),
    ("C46_C_PKU_CancerHosp", "PMC13470269", "10.1038/s43856-026-01598-3"),
]

seed_profiles = {}
for sub, pmcid, doi in SEEDS:
    xmls = list((C8_HARV / pmcid).glob("*.xml"))
    info = {"subcluster": sub, "pmcid": pmcid, "doi": doi, "authors": [], "emails": [], "affiliations": []}
    if xmls:
        txt = xmls[0].read_text(encoding="utf-8", errors="ignore")
        info["emails"] = sorted(set(re.findall(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", txt)))
        try:
            root = ET.fromstring(txt)
            for aff in root.findall(".//aff"):
                a_id = aff.attrib.get("id", "")
                a_txt = " ".join("".join(aff.itertext()).split())
                info["affiliations"].append({"id": a_id, "text": a_txt})
            for contrib in root.findall(".//contrib[@contrib-type='author']"):
                sn = contrib.findtext(".//surname") or ""
                gn = contrib.findtext(".//given-names") or ""
                corr = contrib.attrib.get("corresp", "")
                xrefs = [x.attrib.get("rid", "") for x in contrib.findall(".//xref")]
                info["authors"].append({"name": f"{gn} {sn}".strip(), "corresp": corr, "rids": xrefs})
        except Exception as e:
            info["parse_error"] = str(e)
    seed_profiles[sub] = info

# Build deduplication index across ALL cluster_C* directories (read-only)
dedup_dois = {}
dedup_pmcids = {}
dedup_pmids = {}
scanned_files = []

for cdir in sorted(ROOT.glob("cluster_C*")):
    if cdir.name == "cluster_C46_c8_external_seeds":
        continue
    for csvp in list(cdir.glob("*hits*.csv")) + list(cdir.glob("*verified*.csv")):
        scanned_files.append(str(csvp))
        try:
            with open(csvp, encoding="utf-8-sig", errors="ignore") as f:
                for row in csv.DictReader(f):
                    src = f"{cdir.name}/{csvp.name}"
                    for k, v in row.items():
                        if not v:
                            continue
                        kl = (k or "").lower().strip()
                        vs = v.strip()
                        if "doi" in kl and "10." in vs:
                            dedup_dois.setdefault(vs.lower(), []).append(src)
                        elif "pmcid" in kl and vs.upper().startswith("PMC"):
                            dedup_pmcids.setdefault(vs.upper(), []).append(src)
                        elif kl == "pmid" and vs.isdigit():
                            dedup_pmids.setdefault(vs, []).append(src)
        except Exception:
            pass

# Also check if ICLAC file exists anywhere on R2
iclas = [str(p) for p in ROOT.rglob("*ICLAC*")] + [str(p) for p in ROOT.rglob("*iclac*")]

out = {
    "seed_profiles": seed_profiles,
    "dedup_summary": {
        "scanned_hit_csv_files": len(scanned_files),
        "unique_prior_hit_dois": len(dedup_dois),
        "unique_prior_hit_pmcids": len(dedup_pmcids),
        "unique_prior_hit_pmids": len(dedup_pmids),
    },
    "prior_hit_dois": sorted(dedup_dois.keys()),
    "prior_hit_pmcids": sorted(dedup_pmcids.keys()),
    "prior_hit_pmids": sorted(dedup_pmids.keys()),
    "iclac_paths_on_r2": iclas[:20],
}

(OUT_DIR / "prior_clusters_dedup.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print("Seed profiles extracted:")
for sub, info in seed_profiles.items():
    print(f"\n=== {sub} ({info['pmcid']} / {info['doi']}) ===")
    print("  Emails:", info["emails"])
    print("  Last 5 authors:", info["authors"][-5:])
    for a in info["affiliations"]:
        print(f"  Aff [{a['id']}]: {a['text'][:140]}")
print("\nDedup summary:", out["dedup_summary"])
print("ICLAC files on R2:", iclas[:10])

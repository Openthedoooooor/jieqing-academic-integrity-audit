#!/usr/bin/env python3
import json
import os
import subprocess
import urllib.parse
import urllib.request

BASE = os.path.expanduser("~/audit_C166")

# 1. Homonym proof counts
queries = [
    ('TSINGHUA_GQ_CHEN_2018_2026', '("Chen, Guo-Qiang"[FAU] OR "Chen, George Guo-Qiang"[FAU] OR "Chen, Guoqiang"[FAU] OR "Guo-Qiang Chen"[Author]) AND Tsinghua[Affiliation] AND 2018:2026[DP]'),
    ('TSINGHUA_GQ_CHEN_PMC', '("Chen, Guo-Qiang"[FAU] OR "Chen, George Guo-Qiang"[FAU] OR "Chen, Guoqiang"[FAU]) AND Tsinghua[Affiliation] AND "pubmed pmc"[Filter] AND 2018:2026[DP]'),
    ('HNMU_GQ_CHEN_2018_2026', '("Chen, Guo-Qiang"[FAU] OR "Chen, Guoqiang"[FAU]) AND "Hainan Medical"[Affiliation] AND 2018:2026[DP]'),
    ('SJTUSM_GQ_CHEN_2018_2026', '("Chen, Guo-Qiang"[FAU] OR "Chen, Guoqiang"[FAU]) AND "Shanghai Jiao Tong University School of Medicine"[Affiliation] AND 2018:2026[DP]'),
]
proof = {}
for label, q in queries:
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=5&term=" + urllib.parse.quote(q)
    req = urllib.request.Request(url, headers={"User-Agent": "ScientificIntegrityAudit/C166"})
    d = json.loads(urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore"))
    cnt = int(d["esearchresult"]["count"])
    proof[label] = {"query": q, "count": cnt}
    print(f"HOMONYM_PROOF {label}: {cnt}")

# Verify zero overlap in cohorts_C166.json against exclusion_set_C166.json and Tsinghua!
cohorts = json.load(open(os.path.join(BASE, "cohorts_C166.json"), encoding="utf-8"))
excl = json.load(open(os.path.join(BASE, "exclusion_set_C166.json"), encoding="utf-8"))
ex_dois = set(x.lower() for x in excl["dois"])
ex_pmids = set(str(x) for x in excl["pmids"])
ex_pmcs = set(x.upper() for x in excl["pmcids"])

doi_ov = pmid_ov = pmc_ov = tsinghua_leak = 0
for hub_id, info in cohorts["hubs"].items():
    for p in info["papers"]:
        if p.get("doi", "").lower() in ex_dois: doi_ov += 1
        if str(p.get("pmid", "")) in ex_pmids: pmid_ov += 1
        if p.get("pmcid", "").upper() in ex_pmcs: pmc_ov += 1
        if hub_id == "C166_A1_HNMU_GuoQiangChen":
            aff = (p.get("matched_aff", "") + " " + p.get("title", "")).lower()
            if "tsinghua" in aff or "polyhydroxy" in aff or "halomonas" in aff:
                tsinghua_leak += 1

proof["assertions"] = {
    "doi_overlap": doi_ov,
    "pmid_overlap": pmid_ov,
    "pmc_overlap": pmc_ov,
    "tsinghua_leak_in_A1": tsinghua_leak,
}
print("ASSERTIONS:", json.dumps(proof["assertions"]))
assert doi_ov == 0 and pmid_ov == 0 and pmc_ov == 0 and tsinghua_leak == 0

a1 = cohorts["hubs"]["C166_A1_HNMU_GuoQiangChen"]
proof["A1_rejected_reasons"] = a1.get("rejected_reasons", {})
print("A1_REJECTED_REASONS:", json.dumps(proof["A1_rejected_reasons"]))
for p in a1["papers"][:5]:
    print(f"  A1_SAMPLE: {p['pmcid']} | {p['year']} | {p['author_role']} | {p['journal'][:35]} | {p['matched_aff'][:65]}")

# Save proof
with open(os.path.join(BASE, "homonym_disambiguation_proof.json"), "w", encoding="utf-8") as f:
    json.dump(proof, f, indent=2, ensure_ascii=False)

# Adapt 02_scan_c157.py -> 02_scan_c166.py
src = open(os.path.join(BASE, "02_scan_c157.py"), encoding="utf-8").read()
src = src.replace('WORK_DIR = os.path.expanduser("~/audit_C157")', 'WORK_DIR = os.path.expanduser("~/audit_C166")')
src = src.replace('C157 SCAN', 'C166 SCAN')
old_main_head = '''def main():
    # Merge arm1_cohorts.json + cohorts.json
    merged = {}
    for fn in ["cohorts.json", "arm1_cohorts.json"]:
        p = os.path.join(WORK_DIR, fn)
        if os.path.exists(p):
            d = json.load(open(p, encoding="utf-8"))
            for k, v in d.items():
                if v:
                    merged[k] = v'''
new_main_head = '''def main():
    data = json.load(open(os.path.join(WORK_DIR, "cohorts_C166.json"), encoding="utf-8"))
    merged = {}
    for hub_id, info in data["hubs"].items():
        lst = []
        for p in info["papers"]:
            q = dict(p)
            q["hub_id"] = hub_id
            q["matched_pi"] = p.get("pi_name", "")
            q["matched_role"] = p.get("author_role", "")
            q["last_aff_preview"] = p.get("matched_aff", "")
            lst.append(q)
        merged[hub_id] = lst'''
assert old_main_head in src, "old_main_head not found!"
src = src.replace(old_main_head, new_main_head)
out_scan = os.path.join(BASE, "02_scan_c166.py")
open(out_scan, "w", encoding="utf-8").write(src)
print(f"Wrote {out_scan} OK")

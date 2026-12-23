#!/usr/bin/env python3
"""Confirm exact XML/MGI/PI metadata for final verified M25 hits + per-journal denominators."""
import gzip
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path.home() / "audit_M25_esm_blast_w9"
DB_DIR = Path.home() / "audit_M10_blast_w7" / "db"

# 1. PMC11655884
t = (BASE / "downloads/PMC11655884.xml").read_text(encoding="utf-8", errors="ignore")
print("=== PMC11655884 (si-G3BP1) ===")
for m in re.finditer(r"CCCTATGGAAATCATTCCT", t, re.I):
    s = re.sub(r"<[^>]+>", " ", t[max(0, m.start() - 250) : m.end() + 250])
    print(" ", " ".join(s.split()))

# 2. PMC12775673
t2 = (BASE / "downloads/PMC12775673.xml").read_text(encoding="utf-8", errors="ignore")
print("=== PMC12775673 (HeyL) ===")
for m in re.finditer(r"TGCAGGAGGCGGTACAGTTC", t2, re.I):
    s = re.sub(r"<[^>]+>", " ", t2[max(0, m.start() - 250) : m.end() + 280])
    print(" ", " ".join(s.split()))

# 3. MGI aliases
print("=== MGI aliases ===")
with gzip.open(DB_DIR / "Mus_musculus.gene_info.gz", "rt", encoding="utf-8", errors="ignore") as f:
    for line in f:
        p = line.rstrip("\n").split("\t")
        if len(p) > 8 and p[2] in ("Slc27a3", "Slc27a6", "Acsl3", "Acsl6", "Nfe2l2", "Znrf2", "Heyl", "Hes5"):
            print(f"  GeneID={p[1]} Sym={p[2]} Aliases={p[4]} Desc={p[8]}")

# 4. Exact PI/DOI/PMID/Journal metadata for all verified Arm 1 + Arm 2 hits
m1 = {m["pmcid"]: m for m in json.loads((BASE / "manifest_m25.json").read_text(encoding="utf-8"))}
m2 = {m["pmcid"]: m for m in json.loads((BASE / "arm2_yanwang/manifest_yanwang.json").read_text(encoding="utf-8"))}

print("\n=== VERIFIED HITS METADATA ===")
for pmc in ["PMC11655884", "PMC11564727", "PMC11568276", "PMC13081163", "PMC9756499", "PMC12775673", "PMC11668853", "PMC13503898", "PMC11549220", "PMC10183566", "PMC9448807"]:
    m = m1.get(pmc) or m2.get(pmc) or {}
    print(f"  {pmc} | PMID={m.get('pmid')} | DOI={m.get('doi')} | {m.get('year')} | {m.get('journal')} | key={m.get('journal_key')} | PI={m.get('corresponding_author')} | role={m.get('author_role','corresponding/last author')} | Inst={m.get('institution','')[:100]}")

# 5. Exact per-journal denominators (Arm 1 + Arm 2)
oligo_pmcs_a1 = set()
oligo_path_a1 = BASE / "results/extracted_oligos_m25.jsonl"
if oligo_path_a1.exists():
    for line in oligo_path_a1.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            if rec.get("assay") in ("qPCR", "shRNA", "siRNA"):
                oligo_pmcs_a1.add(rec["pmcid"])

oligo_pmcs_a2 = set()
oligo_path_a2 = BASE / "arm2_yanwang/blast/results/extracted_oligos_yw.jsonl"
if oligo_path_a2.exists():
    for line in oligo_path_a2.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            if rec.get("assay") in ("qPCR", "shRNA", "siRNA"):
                oligo_pmcs_a2.add(rec["pmcid"])

by_j = defaultdict(lambda: {"scanned": 0, "seq_papers": 0, "years": set()})
for pmc, m in m1.items():
    jk = m.get("journal_key", "other")
    by_j[jk]["scanned"] += 1
    if pmc in oligo_pmcs_a1:
        by_j[jk]["seq_papers"] += 1
    if m.get("year"):
        by_j[jk]["years"].add(m["year"])

print("\n=== PER-JOURNAL DENOMINATORS (ARM 1) ===")
for jk, d in sorted(by_j.items()):
    print(f"  {jk:16s} | years={sorted(d['years'])} | scanned={d['scanned']:3d} | seq_papers={d['seq_papers']:3d}")
print(f"  TOTAL ARM 1      | scanned={len(m1):3d} | seq_papers={len(oligo_pmcs_a1):3d}")
print(f"  ARM 2 Yan Wang   | scanned={len(m2):3d} | seq_papers={len(oligo_pmcs_a2):3d} | corr_last={sum(1 for m in m2.values() if 'corresponding' in m.get('author_role','') or 'last' in m.get('author_role',''))}")

#!/usr/bin/env python3
"""Clone M10's battle-tested extractors + BLAST verifier for M20 (reusing M10 DB),
and extract exact PI profiles for the 7 Arm 2 seed labs from M10 XMLs."""
import json
import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path

M10 = Path.home() / "audit_M10_blast_w7"
M20 = Path.home() / "audit_M20_esm_blast_w8"
M20.mkdir(parents=True, exist_ok=True)
(M20 / "results").mkdir(parents=True, exist_ok=True)

# 1. Clone and adapt M10 extractor & BLAST scripts
replacements = [
    ("audit_M10_blast_w7", "audit_M20_esm_blast_w8"),
    ("manifest_m10.json", "manifest_m20.json"),
    ("extracted_oligos_m10.jsonl", "extracted_oligos_m20.jsonl"),
    ("extraction_stats_m10.json", "extraction_stats_m20.json"),
    ("blast_raw_hits_m10.json", "blast_raw_hits_m20.json"),
    ("blast_candidates_m10.json", "blast_candidates_m20.json"),
    ("blast_stats_m10.json", "blast_stats_m20.json"),
    ("m10_blast", "m20_blast"),
    ("M10 ", "M20 "),
    ("m10", "m20"),
]

for fname in ("03_extract_oligos.py", "03b_extract_supp_pdf.py", "03c_pdftotext_layout.py", "04_blast_and_verify.py"):
    src = M10 / fname
    txt = src.read_text(encoding="utf-8")
    for a, b in replacements:
        txt = txt.replace(a, b)
    # CRITICAL: point DB_DIR in 04_blast_and_verify.py back to M10's already-built RefSeq + gene_info DB!
    if fname == "04_blast_and_verify.py":
        txt = txt.replace(
            'DB_DIR = BASE / "db"',
            'DB_DIR = Path.home() / "audit_M10_blast_w7" / "db"'
        )
    dst = M20 / fname
    dst.write_text(txt, encoding="utf-8")
    print(f"Adapted {fname} -> {dst} ({len(txt)} chars)")

# 2. Extract exact PI profiles for M10's 7 new 2026 BLAST-L1 labs
seeds = [
    "PMC13848868",
    "PMC13371181",
    "PMC13360484",
    "PMC13796835",
    "PMC13771036",
    "PMC13816967",
    "PMC13870263",
]
dl = M10 / "downloads"
profiles = []
for pmcid in seeds:
    p = dl / f"{pmcid}.xml"
    if not p.exists():
        profiles.append({"pmcid": pmcid, "error": "xml_missing"})
        continue
    root = ET.parse(p).getroot()
    am = root.find(".//front/article-meta")
    title = " ".join("".join(am.find(".//title-group/article-title").itertext()).split()) if am is not None and am.find(".//title-group/article-title") is not None else ""
    journal = " ".join("".join(root.find(".//front/journal-meta/journal-title").itertext()).split()) if root.find(".//front/journal-meta/journal-title") is not None else ""
    doi = pmid = ""
    if am is not None:
        for aid in am.findall("article-id"):
            t = aid.attrib.get("pub-id-type", "")
            v = (aid.text or "").strip()
            if t == "doi": doi = v.lower()
            elif t == "pmid": pmid = v
    affs = {}
    for aff in root.findall(".//aff"):
        aid = aff.attrib.get("id", "")
        txt = " ".join("".join(aff.itertext()).split())
        txt = re.sub(r"^\s*\d+\s+(?:[0-9a-f]+\s+)*", "", txt).strip()
        affs[aid] = txt
    corresp_notes = [" ".join("".join(c.itertext()).split()) for c in root.findall(".//corresp")]
    authors = []
    for c in root.findall(".//contrib-group/contrib[@contrib-type='author']"):
        sn = (c.findtext(".//name/surname") or "").strip()
        gn = (c.findtext(".//name/given-names") or "").strip()
        is_cor = c.attrib.get("corresp") == "yes" or c.find("xref[@ref-type='corresp']") is not None
        rids = [x.attrib.get("rid", "") for x in c.findall("xref[@ref-type='aff']")]
        email = "".join(c.find(".//email").itertext()).strip() if c.find(".//email") is not None else ""
        authors.append({
            "surname": sn,
            "given": gn,
            "full": f"{gn} {sn}".strip(),
            "corresp": is_cor,
            "email": email,
            "affs": [affs.get(r, "") for r in rids if affs.get(r, "")],
        })
    profiles.append({
        "pmcid": pmcid,
        "pmid": pmid,
        "doi": doi,
        "journal": journal,
        "title": title,
        "corresp_authors": [a for a in authors if a["corresp"]],
        "last_author": authors[-1] if authors else {},
        "corresp_notes": corresp_notes,
        "all_affs_sample": list(affs.values())[:6],
    })

out_p = M20 / "arm2_excel" / "seed_pi_profiles.json"
out_p.parent.mkdir(parents=True, exist_ok=True)
out_p.write_text(json.dumps(profiles, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Saved {len(profiles)} Arm 2 PI profiles -> {out_p}")
for pr in profiles:
    cor = [a["full"] for a in pr.get("corresp_authors", [])]
    la = pr.get("last_author", {}).get("full", "")
    print(f"  {pr['pmcid']} ({pr['journal']}): corresp={cor} | last={la} | notes={len(pr.get('corresp_notes', []))}")

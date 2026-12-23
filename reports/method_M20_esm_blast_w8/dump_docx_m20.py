#!/usr/bin/env python3
"""Stdlib-only raw DOCX table dumper (zero python-docx dependency) for 0% FP verification."""
import zipfile, xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path.home() / "audit_M20_esm_blast_w8" / "esm"
TARGETS = [
    ("PMC13639025", ["Eif4e1b", "EIF4EBP1"]),
    ("PMC13601516", ["WTAP", "FTO"]),
    ("PMC13586256", ["Nrf2", "NF2", "NFE2L2"]),
    ("PMC12964867", ["RAB7A", "GGCAGTGACTTTCTTGGAT"]),
    ("PMC13713549", ["CASP7"]),
    ("PMC13247160", ["JAB1", "GAPDH"]),
    ("PMC12888490", ["H2-Q4"]),
    ("PMC12506269", ["ENO1"]),
    ("PMC12273286", ["KIF4A", "RNASEH2A", "UBE2S", "CDK1", "CDK2", "CDK4"]),
    ("PMC12867762", ["Tbkbp1", "TBKBP1"]),
    ("PMC12398038", ["NANOG"]),
    ("PMC12382293", ["TNF"]),
]
WNS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

for pmcid, kws in TARGETS:
    print(f"\n=== {pmcid} ===")
    for fp in sorted(BASE.glob(f"{pmcid}*.docx")):
        try:
            with zipfile.ZipFile(fp) as zf:
                root = ET.fromstring(zf.read("word/document.xml"))
        except Exception as e:
            print(f"  ERR {fp.name}: {e}")
            continue
        for ti, tbl in enumerate(root.iter(f"{WNS}tbl")):
            rows = []
            for tr in tbl.findall(f"{WNS}tr"):
                cells = []
                for tc in tr.findall(f"{WNS}tc"):
                    txt = "".join(t.text or "" for t in tc.iter(f"{WNS}t")).strip()
                    cells.append(" ".join(txt.split()))
                rows.append(" | ".join(cells))
            # Check header & matching rows
            matched = []
            for ri, r in enumerate(rows):
                if any(k.lower() in r.lower() for k in kws):
                    matched.append((ri, r))
            if matched:
                print(f"  [{fp.name} T{ti}] hdr={rows[0][:120] if rows else ''}")
                for ri, r in matched[:8]:
                    print(f"    R{ri}: {r[:180]}")

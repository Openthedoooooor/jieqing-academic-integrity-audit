#!/usr/bin/env python3
"""Dump exact raw PMC XML / ESM docx table rows for Arm 2 Yan Wang candidates."""
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

BASE = Path.home() / "audit_M25_esm_blast_w9" / "arm2_yanwang"
XML_DIR = BASE / "xml"
ESM_DIR = BASE / "blast" / "esm"


def dump_docx_tables(path, kw_re):
    print(f"\n  DOCX: {path.name}")
    with zipfile.ZipFile(path) as z:
        if "word/document.xml" not in z.namelist():
            return
        root = ET.fromstring(z.read("word/document.xml"))
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        for ti, tbl in enumerate(root.findall(".//w:tbl", ns)):
            rows = []
            for tr in tbl.findall("w:tr", ns):
                cells = []
                for tc in tr.findall("w:tc", ns):
                    txt = " ".join("".join(t.text or "" for t in tc.findall(".//w:t", ns)).split())
                    cells.append(txt)
                rows.append(cells)
            blob = "\n".join(" | ".join(r) for r in rows)
            if kw_re.search(blob):
                print(f"    --- Table {ti} ({len(rows)} rows) ---")
                for ri, r in enumerate(rows):
                    line = " | ".join(r)
                    if ri < 3 or kw_re.search(line):
                        print(f"      R{ri}: {line[:220]}")


# 1. PMC10183566 XML GAPDH
print("=== PMC10183566 (GAPDH F==R check) ===")
xp = XML_DIR / "PMC10183566.xml"
if xp.exists():
    txt = xp.read_text(encoding="utf-8", errors="ignore")
    for m in re.finditer(r"GTCAACGGATTTGGTCGTAT", txt, re.I):
        s = max(0, m.start() - 180)
        e = min(len(txt), m.end() + 260)
        print("  SNIPPET:", re.sub(r"<[^>]+>", " ", txt[s:e]).replace("\n", " "))
    # Also check table-wrap
    root = ET.fromstring(txt)
    for ti, tw in enumerate(root.findall(".//table-wrap")):
        t = " ".join("".join(tw.itertext()).split())
        if "GAPDH" in t or "GTCAAC" in t:
            print(f"  TABLE-WRAP {ti}: {t[:450]}")

# 2. PMC9448807 ESM docx (siNC / SPP1)
print("\n=== PMC9448807 (siNC check) ===")
for f in sorted(ESM_DIR.glob("PMC9448807*")):
    if f.suffix.lower() == ".docx":
        dump_docx_tables(f, re.compile(r"siNC|GCCATGACC|CGGTACTGG|SPP1|Mouse|Human|Primer", re.I))

# 3. PMC9613664 ESM docx (CAPS7 / CASP7 / species header)
print("\n=== PMC9613664 (CAPS7 / CASP7 check) ===")
for f in sorted(ESM_DIR.glob("PMC9613664*")):
    if f.suffix.lower() == ".docx":
        dump_docx_tables(f, re.compile(r"CAPS7|CASP7|TCCGAGTTGAT|CCAAGTGACCC|AGTGACAGGT|Mouse|Human|shMTA1", re.I))

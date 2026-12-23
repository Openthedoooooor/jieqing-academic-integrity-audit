#!/usr/bin/env python3
"""Raw-artifact verification dump for all strong Arm 1 M25 L1 candidates."""
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

BASE = Path.home() / "audit_M25_esm_blast_w9"
DL = BASE / "downloads"
ESM = BASE / "esm"
ESM_PDF = BASE / "esm_pdf"


def dump_docx(pmc, pat):
    rx = re.compile(pat, re.I)
    for f in sorted(ESM.glob(f"{pmc}*")):
        if f.suffix.lower() != ".docx":
            continue
        print(f"  [DOCX] {f.name}")
        with zipfile.ZipFile(f) as z:
            if "word/document.xml" not in z.namelist():
                continue
            root = ET.fromstring(z.read("word/document.xml"))
            ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
            for ti, tbl in enumerate(root.findall(".//w:tbl", ns)):
                rows = []
                for tr in tbl.findall("w:tr", ns):
                    cells = [" ".join("".join(t.text or "" for t in tc.findall(".//w:t", ns)).split()) for tc in tr.findall("w:tc", ns)]
                    rows.append(cells)
                blob = "\n".join(" | ".join(r) for r in rows)
                if rx.search(blob):
                    print(f"    Table {ti} ({len(rows)} rows):")
                    for ri, r in enumerate(rows):
                        line = " | ".join(r)
                        if ri < 2 or rx.search(line):
                            print(f"      R{ri}: {line[:220]}")
                            if ri >= 2 and ri + 1 < len(rows) and not rx.search(" | ".join(rows[ri+1])):
                                print(f"      R{ri+1} (next): {' | '.join(rows[ri+1])[:180]}")


def dump_pdf(pmc, pat):
    rx = re.compile(pat, re.I)
    pdfs = sorted(list(ESM_PDF.glob(f"{pmc}*")) + list(ESM.glob(f"{pmc}*.pdf")))
    seen = set()
    for f in pdfs:
        if f.name in seen or f.suffix.lower() != ".pdf":
            continue
        seen.add(f.name)
        print(f"  [PDF] {f.name}")
        try:
            out = subprocess.check_output(["pdftotext", "-layout", str(f), "-"], timeout=25, stderr=subprocess.DEVNULL).decode("utf-8", errors="ignore")
        except Exception as e:
            print(f"    pdftotext err: {e}")
            continue
        lines = out.splitlines()
        for idx, line in enumerate(lines):
            if rx.search(line):
                lo, hi = max(0, idx - 2), min(len(lines), idx + 3)
                print(f"    --- around L{idx} ---")
                for k in range(lo, hi):
                    print(f"      L{k}: {lines[k][:200]}")


def dump_xml(pmc, pat):
    rx = re.compile(pat, re.I)
    xp = DL / f"{pmc}.xml"
    if not xp.exists():
        return
    txt = xp.read_text(encoding="utf-8", errors="ignore")
    matches = list(rx.finditer(txt))
    print(f"  [XML] {pmc}.xml ({len(matches)} matches)")
    for m in matches[:4]:
        s = max(0, m.start() - 180)
        e = min(len(txt), m.end() + 220)
        snip = re.sub(r"<[^>]+>", " ", txt[s:e])
        snip = " ".join(snip.split())
        print(f"    SNIP: {snip[:360]}")


TARGETS = [
    ("PMC11655884", r"CCCTATGGAAATCATTCCT|G3BP1|BECN1", "xml"),
    ("PMC11564727", r"AGGAGAGGACTTCGACAACCG|CAGGTCCTTCCCATGCTTCC|GAPDH|HSPA6", "docx"),
    ("PMC11568276", r"TGCGTTGAGGAACTTGTGACTA|BRCA2", "xml"),
    ("PMC13081163", r"GCACTTGTTTGGAGGATTTAA|shNrf2|Znrf2", "xml"),
    ("PMC9756499", r"CAATTCCTGGCGATACCTCAG|GCACAACTCCGGTGACATCAA|CD206|TGFB", "docx"),
    ("PMC12775673", r"TGCAGGAGGCGGTACAGTTC|GCTGGAAGTGGTAAAGCAGC|HeyL|Hes5", "xml"),
    ("PMC11608370", r"GGTCCTATTTGATGATGAA|TTCATCATCAAATAGGACCGC|GEFT|GSDME", "pdf"),
    ("PMC11668853", r"CAGAAGAATGGTACAAATCCAAG|TRIB3|VIM", "pdf"),
    ("PMC11549220", r"ACCAAGCTCTCATGGTTCTG|TFBS3", "pdf"),
    ("PMC13503898", r"TTGCTTCTGGCATCTGTGAC|GCAACACTTCTGCTGGAACA|Fatp3|Fatp6|Acsl", "pdf"),
    ("PMC12972303", r"p21|CDKN1A|Mouse|Human|Primer", "docx"),
    ("PMC11603294", r"GSS|GPX4|Mouse|Human|Primer", "docx"),
]

for pmc, pat, mode in TARGETS:
    print(f"\n==================== {pmc} ({mode}) ====================")
    if mode == "xml":
        dump_xml(pmc, pat)
    elif mode == "docx":
        dump_docx(pmc, pat)
    elif mode == "pdf":
        dump_pdf(pmc, pat)

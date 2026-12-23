#!/usr/bin/env python3
"""Deep Zero-FP Raw-Evidence Verification for all C147 flagged candidates."""
import importlib.util
import json
import re
from pathlib import Path
import xml.etree.ElementTree as ET

BASE = Path.home() / "audit_C147"
spec = importlib.util.spec_from_file_location("s", str(BASE / "scripts/02_scan_c147.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def show_caption(pmcid, fig_terms):
    xp = BASE / "xml" / f"{pmcid}.xml"
    if not xp.exists():
        print("  [NO XML]")
        return
    txt = re.sub(r"\s+", " ", "".join(ET.fromstring(xp.read_text(errors="ignore")).itertext()))
    for term in fig_terms:
        hits = [m.start() for m in re.finditer(re.escape(term), txt, re.I)]
        print(f"  CAPTION [{term}] hits={len(hits)}")
        for pos in hits[:2]:
            print("   ", txt[max(0, pos - 60):min(len(txt), pos + 320)])

def show_sheet_snip(fpath, sheet_name, r1, r2, c1=1, c2=16):
    wb = mod.parse_xlsx_raw(fpath)
    print(f"  FILE={wb['file']} META={wb['metadata']} COMMENTS={len(wb['comments'])}")
    for sh in wb["sheets"]:
        if sh["name"] == sheet_name:
            print(f"  SHEET={sh['name']} (R{r1}..R{r2}, C{c1}..C{c2})")
            for r in range(r1, r2 + 1):
                vals = []
                for c in range(c1, c2 + 1):
                    cell = sh["cells"].get((r, c))
                    if cell:
                        ft = f" [f={cell['f']}]" if cell["f"] else ""
                        vals.append(f"{cell['ref']}={cell['raw_v']}{ft}")
                if vals:
                    print(f"    R{r}: " + " | ".join(vals[:12]))

print("=" * 72)
print("1. SDFMU PMC13554194 (PMID 42243457, Zhiming Lu*, Commun Biol 2026)")
f1 = list((BASE / "downloads/PMC13554194").glob("*.xlsx"))[0]
show_sheet_snip(f1, "Sheet1", 15, 36, 1, 14)
show_sheet_snip(f1, "Sheet1", 112, 120, 1, 18)

print("\n" + "=" * 72)
print("2. HEBMU PMC13402401 (PMID 42173988, Weijun Kang*, Sci Rep 2026)")
show_caption("PMC13402401", ["Youden"])

print("\n" + "=" * 72)
print("3. QDU PMC12436609 (PMID 40702315, Yu Zhou*, EMBO J 2025)")
show_caption("PMC12436609", ["Figure 8K", "Appendix Figure S9C", "Figure 2C"])
for nm in ["Figure 8K.xlsx", "Appendix Figure S9C.xlsx", "Figure 2C.xlsx"]:
    hits = list((BASE / "unpacked/PMC12436609").rglob(nm))
    if hits:
        print("  FOUND:", hits[0])
        if "8K" in nm:
            show_sheet_snip(hits[0], "Figure 8K", 1, 4, 1, 14)
            show_sheet_snip(hits[0], "Figure 8K", 44, 52, 8, 12)
            show_sheet_snip(hits[0], "Figure 8K", 71, 79, 1, 5)
        elif "S9C" in nm:
            show_sheet_snip(hits[0], "Appendix Figure S9C", 1, 5, 1, 16)
            show_sheet_snip(hits[0], "Appendix Figure S9C", 14, 19, 1, 16)
        elif "2C" in nm:
            show_sheet_snip(hits[0], "Figure 2C", 1, 12, 1, 15)

print("\n" + "=" * 72)
print("4. QDU PMC11484987 (PMID 39415032, Yu Zhou*, Commun Biol 2024)")
show_caption("PMC11484987", ["Figure 1", "Supplementary Fig. 1", "Fig. S1"])
f4 = list((BASE / "downloads/PMC11484987").glob("*.xlsx"))
if f4:
    wb4 = mod.parse_xlsx_raw(f4[0])
    print("  META:", wb4["metadata"], "SHEETS:", [s["name"] for s in wb4["sheets"]])

print("\n" + "=" * 72)
print("5. NNU PMC11217415 (PMID 38951487, He Huang*, Nat Commun 2024)")
show_caption("PMC11217415", ["Fig. 4", "Supplementary Fig. 36"])
f5 = list((BASE / "downloads/PMC11217415").glob("*.xlsx"))
if f5:
    show_sheet_snip(f5[0], "Fig. 4f", 1, 12, 1, 12)
    show_sheet_snip(f5[0], "Supplementary Fig. 36c", 1, 12, 1, 12)

print("\n" + "=" * 72)
print("6. HEBMU PMC13639083 (PMID 42834048, Qun Zhao*, Nat Commun 2026)")
show_caption("PMC13639083", ["Supplementary Fig. 5", "Supplementary Figure 5"])
f6 = list((BASE / "downloads/PMC13639083").glob("*.xlsx"))
if f6:
    show_sheet_snip(f6[0], "Supplementary Figure 5A", 1, 6, 1, 6)
    show_sheet_snip(f6[0], "Supplementary Figure 5B", 1, 6, 1, 6)

print("\n" + "=" * 72)
print("7. NNU PMC8568903 (PMID 34737317, Ya-Qian Lan*, Nat Commun 2021)")
show_caption("PMC8568903", ["Fig. 2", "Fig. 3"])
f7 = list((BASE / "downloads/PMC8568903").glob("*.xlsx"))
if f7:
    show_sheet_snip(f7[0], "Figure 2b", 1, 10, 1, 10)
    show_sheet_snip(f7[0], "Figure 3c", 1, 10, 1, 10)

print("\n" + "=" * 72)
print("8. SDFMU PMC13519002 (PMID 42649135, Ang Gao*, Nat Commun 2026)")
f8 = list((BASE / "downloads/PMC13519002").glob("*.xlsx"))
if f8:
    show_sheet_snip(f8[0], "Fig. S2f", 1, 10, 1, 12)

#!/usr/bin/env python3
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

W = Path.home() / "audit_M11_tcm_clinical_netpharm"
XML_DIR = W / "xmls"

def txt(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""

TARGET_TABLES = [
    ("PMC7203794", ["Table 4"]),
    ("PMC11738951", ["TABLE 4"]),
    ("PMC10289882", ["TABLE 1"]),
    ("PMC10904590", ["Table 1"]),
    ("PMC8104195", ["Table 5"]),
    ("PMC10579903", ["Table 1"]),
    ("PMC8558382", ["TABLE 4"]),
    ("PMC10823622", ["Table 2"]),
    ("PMC8971676", ["TABLE 1"]),
    ("PMC10693277", ["Table 4"]),
    ("PMC12677253", ["Table 1", "Table 5"]),
    ("PMC7836955", ["Table 1"]),
    ("PMC8414891", ["Table 3"]),
    ("PMC10869574", ["Table 1"]),
    ("PMC11557475", ["TABLE 3"]),
    ("PMC8519353", ["Table 1"]),
    ("PMC9035522", ["TABLE 1"]),
    ("PMC9907991", ["Table 1"]),
    ("PMC8161732", ["Table 2"]),
    ("PMC11231956", ["Table 5"]),
    ("PMC12767416", ["Table 1"]),
    ("PMC13313742", ["Table 5"]),
    ("PMC12676905", ["Table 5"]),
    ("PMC9361598", ["Table 1"]),
]

out = []
for pmc, labels in TARGET_TABLES:
    p = XML_DIR / f"{pmc}.xml"
    if not p.exists():
        continue
    root = ET.parse(p).getroot()
    for tw in root.findall(".//table-wrap"):
        lbl = txt(tw.find("label"))
        if not any(lbl.lower().startswith(x.lower()) for x in labels):
            continue
        cap = txt(tw.find("caption"))
        foot = txt(tw.find("table-wrap-foot"))
        out.append(f"\n===== {pmc} | {lbl} =====")
        out.append(f"CAPTION: {cap[:250]}")
        if foot:
            out.append(f"FOOT: {foot[:250]}")
        tbl = tw.find(".//table")
        if tbl is not None:
            for sec_name in ("thead", "tbody"):
                sec = tbl.find(sec_name)
                if sec is None:
                    continue
                for tr in sec.findall("tr")[:35]:
                    cells = [txt(c)[:35] for c in tr if c.tag in ("th", "td")]
                    out.append(f"  [{sec_name[0]}] " + " | ".join(cells))

# Also dump exact text snippets for statcheck/inline effect_outside_ci
for pmc, pat in [
    ("PMC11288905", r"7\.015"),
    ("PMC11060228", r"1\.89"),
    ("PMC12013170", r"11\.94"),
    ("PMC12104173", r"0\.50"),
    ("PMC10483224", r"3\.72"),
]:
    p = XML_DIR / f"{pmc}.xml"
    if not p.exists(): continue
    root = ET.parse(p).getroot()
    body = root.find(".//body")
    bt = txt(body)
    out.append(f"\n===== TEXT {pmc} =====")
    for m in re.finditer(pat, bt):
        s = max(0, m.start() - 180)
        e = min(len(bt), m.end() + 200)
        out.append("  CTX: " + bt[s:e])

(W / "raw_table_dump_m11.txt").write_text("\n".join(out), encoding="utf-8")
print(f"WROTE raw_table_dump_m11.txt ({len(out)} lines)")

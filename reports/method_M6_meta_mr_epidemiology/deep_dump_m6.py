#!/usr/bin/env python3
"""Dump exact raw XML table rows for priority adversarial verification candidates."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_DIR = Path.home() / "audit_M6_meta_mr_epi"
sys.path.insert(0, str(BASE_DIR))
from scan_m6 import parse_table_grid, text_of

TARGET_ARMA = [
    ("PMC13292545", "Table 3"),
    ("PMC13292545", "Table 4"),
    ("PMC13743938", "Table 1"),
    ("PMC13743938", "Table 2"),
    ("PMC13038522", "Table 4"),
    ("PMC13632383", "Table 3"),
    ("PMC12826240", "Table 3"),
    ("PMC12971251", "TABLE 3"),
    ("PMC13183108", "Table 2"),
    ("PMC13183147", "Table 2"),
    ("PMC13632949", "Table 3"),
    ("PMC13285962", "Table 3."),
    ("PMC13721340", "Table 3"),
    ("PMC12885724", "Table 3"),
    ("PMC13549635", "Table 2"),
    ("PMC13426189", "Table I"),
    ("PMC13529192", "Table 3"),
    ("PMC12503751", "Table 6."),
    ("PMC12662416", "Table 1"),
    ("PMC13401251", "Table 4"),
    ("PMC13645338", "Table 3."),
    ("PMC13667954", "Table 2"),
    ("PMC12927725", "Table 5"),
    ("PMC13201008", "Table 4"),
    ("PMC12642245", "Table 2"),
    ("PMC13049204", "Table 1"),
    ("PMC13078201", "Table 3."),
    ("PMC13200915", "Table 5"),
    ("PMC13280809", "Table 2"),
    ("PMC13651049", "Table 2"),
    ("PMC13651499", "Table 3"),
    ("PMC13672026", "Table 2"),
    ("PMC13720849", "Table 4."),
]

TARGET_ARMB = [
    ("PMC11249732", "Table 1."),
    ("PMC13770604", "Table 3"),
    ("PMC11111454", "Table 4"),
    ("PMC13655945", "Table 4"),
    ("PMC12936134", "Table 2"),
    ("PMC13643490", "Table 2"),
    ("PMC12301543", "Table 4"),
]

def dump(arm_sub, targets, out_path):
    out = []
    for pmcid, tbl_lbl in targets:
        xp = BASE_DIR / "xml" / arm_sub / f"{pmcid}.xml"
        if not xp.exists():
            continue
        art = ET.parse(xp).getroot()
        for t_idx, tw in enumerate(art.findall(".//table-wrap")):
            lbl = text_of(tw.find("./label")) or f"Table {t_idx+1}"
            if lbl.strip().lower().rstrip(".") != tbl_lbl.strip().lower().rstrip("."):
                continue
            cap = text_of(tw.find("./caption"))
            foot = text_of(tw.find("./table-wrap-foot"))
            tbl = tw.find(".//table")
            if tbl is None:
                continue
            hdrs, body = parse_table_grid(tbl)
            out.append(f"\n{'#'*85}\n{pmcid} | {lbl}\nCAP: {cap[:300]}\nFOOT: {foot[:250]}")
            out.append("HDR: " + " || ".join(f"[{i}]{h[:35]}" for i, h in enumerate(hdrs)))
            # Show up to 25 rows compactly (for huge tables show matching/first 12)
            for ri, r in enumerate(body[:30]):
                out.append(f"  R{ri:02d}: " + " | ".join(x[:28] for x in r))
            if len(body) > 30:
                out.append(f"  ... ({len(body)-30} more rows)")
    Path(out_path).write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {out_path} ({len(out)} lines)")

dump("armA", TARGET_ARMA, BASE_DIR / "deep_armA.txt")
dump("armB", TARGET_ARMB, BASE_DIR / "deep_armB.txt")

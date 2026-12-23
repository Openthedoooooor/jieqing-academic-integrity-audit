#!/usr/bin/env python3
"""
Dump raw XML table headers, footnotes, and rows for M13 candidates
so we can perform 0%-FP adversarial verification on every single candidate.
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

WORK_DIR = Path.home() / "audit_M17_elite_clinical_firewall"
XML_DIR = WORK_DIR / "xmls"
CAND_PATH = WORK_DIR / "m17_raw_candidates.json"
OUT_DUMP = WORK_DIR / "m17_raw_table_dump.txt"

def clean(s):
    return re.sub(r"\s+", " ", (s or "")).strip()

def elem_text(el):
    return clean("".join(el.itertext())) if el is not None else ""

def main():
    data = json.loads(CAND_PATH.read_text(encoding="utf-8"))
    by_paper = data.get("by_paper", {})
    lines = []
    lines.append(f"TOTAL FLAGGED PAPERS: {len(by_paper)} | TOTAL ROW ALERTS: {data.get('total_row_alerts', 0)}\n")

    # Sort papers by severity priority: C1 sign flip, P>1, >=2 rows, max ratio
    def score(item):
        pmcid, flist = item
        checks = {iss["check"] for f in flist for iss in f["issues"]}
        max_r = max((iss.get("ratio", 1) for f in flist for iss in f["issues"]), default=1)
        prio = 0
        if "C1_sign_flip_B_vs_OR" in checks: prio += 100
        if "C3_p_gt_1" in checks or "C3_ci_inverted" in checks or "C3_or_negative" in checks: prio += 80
        if "C3_effect_outside_ci" in checks: prio += 40
        if len(flist) >= 2: prio += 50
        return (prio, len(flist), min(max_r, 999))

    for pmcid, flist in sorted(by_paper.items(), key=score, reverse=True):
        f0 = flist[0]
        checks = sorted({iss["check"] for f in flist for iss in f["issues"]})
        lines.append("=" * 100)
        lines.append(f"PMCID={pmcid} | PMID={f0['pmid']} | DOI={f0['doi']} | ARM={f0['arm']} | YEAR={f0['year']} | JOURNAL={f0['journal_key']}")
        lines.append(f"INST={f0['institution']} | TITLE={f0['title']}")
        lines.append(f"ROWS_FLAGGED={len(flist)} | CHECKS={','.join(checks)}")
        for f in flist:
            lines.append(f"  [{f['table_label']} / {f['block_name']}] var='{f['variable']}' raw={f['raw_cells']}")
            for iss in f["issues"]:
                lines.append(f"     -> {iss['check']}: {iss['detail']}")

        # Dump actual raw header + footer of referenced tables
        xp = XML_DIR / f"{pmcid}.xml"
        if xp.exists():
            try:
                root = ET.fromstring(xp.read_bytes())
                ref_tabs = {f["table_label"] for f in flist}
                for tw in root.findall(".//table-wrap"):
                    lbl = elem_text(tw.find("./label"))
                    if lbl in ref_tabs:
                        cap = elem_text(tw.find("./caption"))[:800]
                        foot = elem_text(tw.find("./table-wrap-foot"))[:800]
                        lines.append(f"  --- RAW {lbl} CAPTION: {cap}")
                        if foot:
                            lines.append(f"  --- RAW {lbl} FOOT: {foot}")
                        th_rows = tw.findall(".//thead/tr")
                        for ti, tr in enumerate(th_rows[:3]):
                            cells = [f"{elem_text(c)}(cs={c.attrib.get('colspan','1')},rs={c.attrib.get('rowspan','1')})" for c in list(tr)]
                            lines.append(f"  --- HDR[{ti}]: " + " | ".join(cells))
            except Exception as e:
                lines.append(f"  [XML ERR] {e}")
        lines.append("")

    OUT_DUMP.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT_DUMP} ({len(lines)} lines)")

if __name__ == "__main__":
    main()

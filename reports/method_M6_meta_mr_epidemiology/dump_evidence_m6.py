#!/usr/bin/env python3
"""
Dump full raw XML table + header + caption + footnote context for every candidate
in ArmA (98 papers) and ArmB (30 papers) so we can perform 0%-FP adversarial verification.
"""
import json
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_DIR = Path.home() / "audit_M6_meta_mr_epi"
import sys
sys.path.insert(0, str(BASE_DIR))
from scan_m6 import parse_table_grid, text_of


def build_dossier(cand_jsonl, out_txt, arm_tag):
    lines = []
    recs = []
    with cand_jsonl.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                recs.append(json.loads(line))
    # Sort by priority: regression_exp_beta, repeated_stat_collision, pooled_outside_subgroups, effect_outside_ci, arm_sum_mismatch, fraction_pct_mismatch
    def prio(r):
        cks = set(r["checks"])
        s = 0
        if "regression_exp_beta" in cks: s += 100
        if "pooled_outside_subgroups" in cks: s += 90
        if "repeated_stat_collision" in cks: s += 80
        if "effect_outside_ci" in cks: s += 60
        if "arm_sum_mismatch" in cks: s += 20
        if "fraction_pct_mismatch" in cks: s += 10
        return (-s, -r["n_findings"], r["pmcid"])
    recs.sort(key=prio)

    lines.append(f"=== {arm_tag} VERIFICATION DOSSIER ({len(recs)} unique papers) ===\n")
    for idx, r in enumerate(recs, 1):
        lines.append(f"\n{'='*90}")
        lines.append(f"[{idx}/{len(recs)}] {r['pmcid']} | PMID:{r['pmid']} | DOI:{r['doi']} | {r['year']} | {r['subtype']} | {r['journal']}")
        lines.append(f"Title: {r['title']}")
        lines.append(f"Inst: {r['primary_institution']}")
        lines.append(f"Checks ({r['n_findings']} alerts): {', '.join(r['checks'])}")

        # Group findings by location
        by_loc = {}
        for fd in r["findings"]:
            by_loc.setdefault(fd["location"], []).append(fd)

        # Load XML once per paper
        xml_sub = "armA" if r["arm"] == "ArmA" else "armB"
        xml_path = BASE_DIR / "xml" / xml_sub / f"{r['pmcid']}.xml"
        tables_by_lbl = {}
        if xml_path.exists():
            try:
                art = ET.parse(xml_path).getroot()
                for t_idx, tw in enumerate(art.findall(".//table-wrap")):
                    lbl = text_of(tw.find("./label")) or f"Table {t_idx + 1}"
                    cap = text_of(tw.find("./caption"))
                    foot = text_of(tw.find("./table-wrap-foot"))
                    tbl = tw.find(".//table")
                    if tbl is not None:
                        hdrs, body = parse_table_grid(tbl)
                        tables_by_lbl[lbl] = (cap, foot, hdrs, body)
            except Exception:
                pass

        for loc, fds in by_loc.items():
            lines.append(f"  --- Location: {loc} ({len(fds)} alerts) ---")
            if loc in tables_by_lbl:
                cap, foot, hdrs, body = tables_by_lbl[loc]
                lines.append(f"  CAPTION: {cap[:400]}")
                lines.append(f"  HEADERS ({len(hdrs)}): " + " | ".join(f"[{i}]{h[:45]}" for i, h in enumerate(hdrs)))
                if foot:
                    lines.append(f"  FOOTNOTE: {foot[:350]}")
            for fd in fds[:10]:
                lines.append(f"    * {fd['check']} | row={fd.get('row_idx')} ({fd.get('row_label','')[:60]}) | raw={fd.get('raw','')[:120]} | detail={json.dumps(fd.get('detail',{}), ensure_ascii=False)[:220]}")
            if len(fds) > 10:
                lines.append(f"    ... (+{len(fds)-10} more alerts in {loc})")

    out_txt.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_txt} ({len(recs)} papers, {out_txt.stat().st_size} bytes)")


def main():
    build_dossier(BASE_DIR / "candidates_armA_china.jsonl", BASE_DIR / "dossier_armA.txt", "ARM_A_CHINA")
    build_dossier(BASE_DIR / "candidates_armB_useu.jsonl", BASE_DIR / "dossier_armB.txt", "ARM_B_USEU_CONTROL")


if __name__ == "__main__":
    main()

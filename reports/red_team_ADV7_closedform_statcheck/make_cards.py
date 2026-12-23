#!/usr/bin/env python3
import json, os, re, xml.etree.ElementTree as ET

BASE = "/tmp/adv7_closedform_statcheck"
with open(os.path.join(BASE, "fetched_meta_and_tables.json"), encoding="utf-8") as f:
    data = json.load(f)

def get_text(el):
    if el is None:
        return ""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()

def fmt_claim(item):
    lines = []
    for sr in item.get("source_records", [])[:3]:
        r = sr.get("row", {})
        if sr["file"] == "need_institutional_pdf.csv":
            continue
        interesting = {}
        for k, v in r.items():
            if k in ("tier", "modality", "mechanism", "detector", "detectors", "primary_rule", "all_rules", "rule",
                     "checks", "reason", "n_broken_rows", "max_ratio", "table_label", "row_label", "top_detector",
                     "observed", "expected", "diff", "reported_stat", "recomputed_stat", "exact_recomputed",
                     "error_summary", "discrepancy_summary", "summary_zh_or_en", "summary_en", "evidence",
                     "page_or_supp", "figure_panel"):
                interesting[k] = v
        if interesting:
            lines.append(f"  [{sr['dir']}/{sr['file']}] " + " | ".join(f"{k}={v}" for k, v in interesting.items()))
    return "\n".join(lines) if lines else "  (no detailed claim row found in source_records)"

def extract_sc_sentences(item):
    xp = item.get("xml_path", "")
    if not xp or not os.path.exists(xp):
        return []
    tree = ET.parse(xp)
    root = tree.getroot()
    body = root.find(".//body")
    txt = get_text(body) if body is not None else ""
    # Find sentences mentioning t(, t15, F(, chi2, p = 0.0215, etc.
    hits = []
    for m in re.finditer(r"(.{0,120}(?:t\s*\(?\s*\d+\s*\)?\s*=|t\d+\s*=|F\s*\(\s*\d+\s*,\s*\d+\s*\)\s*=|0\.0215|χ2|chi-square).{0,120})", txt, re.I):
        hits.append(m.group(1).strip())
        if len(hits) >= 12:
            break
    # Also check fig captions!
    for fig in root.findall(".//fig"):
        cap = get_text(fig.find("caption"))
        if re.search(r"t\s*\(?\s*\d+\s*\)?\s*=|0\.0215|F\s*\(\s*\d+\s*,\s*\d+\s*\)\s*=", cap, re.I):
            hits.append("[FIG CAPTION] " + cap[:500])
    return hits

def extract_table_summary(item):
    out = []
    # Collect keywords from claim to prioritize matching tables
    claim_txt = fmt_claim(item).lower()
    for t in item.get("tables", []):
        hdr = f"  TABLE: {t['label']} | cap={t['caption'][:180]}"
        foot = f"    FOOT: {t['foot'][:300]}" if t['foot'] else ""
        row_lines = []
        for r in t["rows"][:40]:
            cs = [c.replace("\n", " ").strip()[:60] for c in r["cells"]]
            if any(cs):
                row_lines.append("    | " + " | ".join(cs[:12]) + " |")
        if t["n_rows"] > 40:
            row_lines.append(f"    ... ({t['n_rows']-40} more rows omitted) ...")
        # Keep table if mentioned in claim OR <= 4 tables total
        lbl_low = t["label"].lower()
        keep = (item["n_tables"] <= 4) or (lbl_low and lbl_low in claim_txt) or any(k in claim_txt for k in ("table 1", "table 2", "table 3", "table 4", "table 5") if k in lbl_low)
        if keep:
            out.append(hdr)
            if foot:
                out.append(foot)
            out.extend(row_lines[:28])
    return "\n".join(out)

def write_cards(items, fn):
    with open(os.path.join(BASE, fn), "w", encoding="utf-8") as f:
        for it in items:
            f.write("="*100 + "\n")
            f.write(f"ID: {it['group']}#{it['rank_in_group']:02d} | DOI: {it['doi']} | PMID: {it['pmid']} | PMCID: {it['pmcid']} | {it['journal']} ({it['pub_year']}) | Tier={it['impact_tier']} Score={it['harm_impact_score']}\n")
            f.write(f"XML: {it['xml_src']} | Tables: {it['n_tables']} | Notices: {it['notice_flags']}\n")
            sf = {k: v for k, v in (it.get("stat_flags") or {}).items() if v}
            f.write(f"FLAGS: {list(sf.keys())}\n")
            f.write(f"CLAIM:\n{fmt_claim(it)}\n")
            if it["n_tables"] == 0 and it["xml_path"]:
                f.write("SENTENCES/CAPTIONS:\n")
                for s in extract_sc_sentences(it)[:8]:
                    f.write("  * " + s + "\n")
            else:
                f.write("RAW XML TABLES:\n")
                f.write(extract_table_summary(it) + "\n")

sc = [x for x in data if x["group"] == "STATCHECK"]
cf = [x for x in data if x["group"] == "CLOSED_FORM_TOP40"]

write_cards(sc, "cards_sc.txt")
write_cards(cf[:20], "cards_cf1.txt")
write_cards(cf[20:], "cards_cf2.txt")
print("Wrote cards_sc.txt, cards_cf1.txt, cards_cf2.txt")

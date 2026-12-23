#!/usr/bin/env python3
"""Batch B: Cell-by-cell + raw XML + formula + PMC XML figure-legend inspection
for the next 20 candidates across all engines (including F4a/F4c/F5/F6 & Tier-1/2/3)."""
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
from vector_excel import excel_forensics

BASE = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2")
XLSX_DIR = BASE / "xlsx"
MANIFEST = json.loads((BASE / "results/harvest_manifest.json").read_text(encoding="utf-8"))
RAW_AUDIT = {p["pmcid"]: p for p in json.loads((BASE / "results/wave2_raw_audit.json").read_text(encoding="utf-8"))["papers"]}
OUT = BASE / "results/verify_batchB.txt"

def col_str(idx):
    s = ""
    while idx > 0:
        idx, r = divmod(idx - 1, 26)
        s = chr(ord('A') + r) + s
    return s

def load_wb(pmcid, fname):
    p = XLSX_DIR / pmcid / fname
    wb = excel_forensics._parse_xlsx_xml(p)
    return {s["name"]: s for s in wb["sheets"]}

def get_sh(wb, name):
    if name in wb:
        return wb[name]
    for k, v in wb.items():
        if k.strip().lower() == name.strip().lower():
            return v
    return None

def dump_rect(sheet, r1, r2, c1, c2, title=""):
    if sheet is None:
        return [f"  --- DUMP {title}: SHEET NOT FOUND ---"]
    lines = [f"  --- DUMP {title} (rows {r1}..{r2}, cols {col_str(c1)}..{col_str(c2)}) ---"]
    cells = sheet["cells"]
    hdr = ["Row"] + [col_str(c) for c in range(c1, c2 + 1)]
    lines.append("  " + " | ".join(hdr))
    for r in range(r1, r2 + 1):
        row_vals = [str(r)]
        any_nonempty = False
        for c in range(c1, c2 + 1):
            coord = f"{col_str(c)}{r}"
            cr = cells.get(coord)
            if cr is None:
                row_vals.append("")
            else:
                any_nonempty = True
                if cr.formula:
                    val = f"={cr.formula}[{cr.raw_value_str}]"
                elif cr.float_value is not None:
                    val = cr.raw_value_str
                else:
                    val = (cr.raw_value_str or "").replace("\n", " ")[:40]
                row_vals.append(val)
        if any_nonempty:
            lines.append("  " + " | ".join(row_vals))
    return lines

def fetch_pmc_fig_legends(pmcid, fig_keywords=None):
    out = []
    try:
        list_url = f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}."
        xml_txt = urllib.request.urlopen(list_url, timeout=15).read().decode("utf-8", errors="replace")
        keys = re.findall(r"<Key>([^<]+)</Key>", xml_txt)
        xml_keys = [k for k in keys if k.endswith(".xml")]
        if not xml_keys:
            return [f"  [No S3 .xml found for {pmcid}]"]
        key = sorted(xml_keys)[0]
        art_xml = urllib.request.urlopen(f"https://pmc-oa-opendata.s3.amazonaws.com/{key}", timeout=20).read()
        root = ET.fromstring(art_xml)
        for fig in root.findall(".//fig"):
            lbl = "".join(fig.find("label").itertext()).strip() if fig.find("label") is not None else ""
            cap_el = fig.find("caption")
            cap = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
            if fig_keywords and not any(kw.lower() in (lbl + " " + cap[:220]).lower() for kw in fig_keywords):
                continue
            out.append(f"  [FIG {lbl}]: {cap[:380]}")
        for sm in root.findall(".//supplementary-material"):
            lbl = "".join(sm.find("label").itertext()).strip() if sm.find("label") is not None else ""
            cap_el = sm.find("caption")
            cap = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
            if fig_keywords and not any(kw.lower() in (lbl + " " + cap[:220]).lower() for kw in fig_keywords):
                continue
            if cap:
                out.append(f"  [SUPP {lbl}]: {cap[:340]}")
    except Exception as e:
        out.append(f"  [XML fetch err: {e}]")
    return out[:10]

def pheader(pmcid):
    m = MANIFEST["papers"][pmcid]
    return [
        "=" * 95,
        f"PAPER: {pmcid} | PMID={m.get('pmid')} | DOI={m.get('doi')}",
        f"Journal={m.get('journal')} ({m.get('pub_year')}) | Grants={m.get('nsfc_jieqing_grants')} | LastAuthor={m.get('last_author')}",
        f"Title: {m.get('title')}",
        "=" * 95,
    ]

out = []

# 1. PMC10575737 (JCI 2023)
pmcid = "PMC10575737"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 1", "Figure 8", "Figure 9", "Figure 10", "Supplemental Figure 2"])
wb = load_wb(pmcid, "jci-133-168888-s048.xlsx")
out += dump_rect(get_sh(wb, "Figure 1"), 1, 16, 1, 8, "Figure 1")
out += dump_rect(get_sh(wb, "Figure 8"), 1, 8, 1, 13, "Figure 8")
out += dump_rect(get_sh(wb, "Figure 9"), 1, 14, 1, 13, "Figure 9")
out += dump_rect(get_sh(wb, "Figure 10 "), 22, 30, 8, 16, "Figure 10")
out += dump_rect(get_sh(wb, "Supplementary Figure 2"), 1, 24, 1, 20, "Sup Fig 2")

# 2. PMC11648663 (PNAS 2024)
pmcid = "PMC11648663"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Fig. 2", "Fig. 4", "S1"])
wb1 = load_wb(pmcid, "pnas.2408303121.sd01.xlsx")
wb2 = load_wb(pmcid, "pnas.2408303121.sd02.xlsx")
out += dump_rect(get_sh(wb2, "Fig.4C data "), 1, 18, 1, 8, "sd02::Fig.4C data")
out += dump_rect(get_sh(wb2, "Fig.4D data"), 1, 18, 1, 8, "sd02::Fig.4D data")
out += dump_rect(get_sh(wb1, "Fig. S1A"), 1, 22, 1, 10, "sd01::Fig. S1A")
out += dump_rect(get_sh(wb2, "Fig.2 data"), 1, 10, 45, 58, "sd02::Fig.2 data AU..BF top")
out += dump_rect(get_sh(wb2, "Fig.2 data"), 200, 215, 45, 58, "sd02::Fig.2 data AU200..BF215")

# 3. PMC9071265 (eLife 2022)
pmcid = "PMC9071265"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 1", "Figure 2"])
wb1a = load_wb(pmcid, "elife-69219-fig1-data1.xlsx")
wb1s = load_wb(pmcid, "elife-69219-fig1-figsupp1-data1.xlsx")
wb2s = load_wb(pmcid, "elife-69219-fig2-figsupp1-data1.xlsx")
out += dump_rect(get_sh(wb1a, "Fig.1.A"), 1, 18, 1, 10, "Fig.1.A top")
out += dump_rect(get_sh(wb1a, "Fig.1.A"), 33, 45, 1, 10, "Fig.1.A rows 33-45")
out += dump_rect(get_sh(wb1s, "Fig.1S1.B"), 1, 6, 1, 12, "Fig.1S1.B hdr")
out += dump_rect(get_sh(wb1s, "Fig.1S1.B"), 57, 63, 1, 12, "Fig.1S1.B row 60")
out += dump_rect(get_sh(wb1s, "Fig.1S1.B"), 78, 84, 1, 12, "Fig.1S1.B row 81")
out += dump_rect(get_sh(wb2s, "Fig.2S1.A"), 44, 56, 1, 6, "Fig.2S1.A rows 44-56")

# 4. PMC12777978 (Briefings in Bioinformatics 2026)
pmcid = "PMC12777978"
out += pheader(pmcid)
wb = load_wb(pmcid, "table_s4_bbaf704.xlsx")
out += dump_rect(get_sh(wb, "Sheet1"), 1, 26, 1, 12, "table_s4::Sheet1")

# 5. PMC12135351 (Animal Microbiome 2025)
pmcid = "PMC12135351"
out += pheader(pmcid)
wb = load_wb(pmcid, "42523_2025_422_MOESM5_ESM.xlsx")
out += dump_rect(get_sh(wb, "Table S4"), 1, 35, 1, 13, "Table S4")

# 6. PMC12700547 (JCI 2025)
pmcid = "PMC12700547"
out += pheader(pmcid)
wb16 = load_wb(pmcid, "jci-135-180106-s116.xlsx")
wb15 = load_wb(pmcid, "jci-135-180106-s115.xlsx")
out.append(f"  s116 sheets: {list(wb16.keys())[:15]}")
out.append(f"  s115 sheets: {list(wb15.keys())[:15]}")
out += dump_rect(get_sh(wb16, "1D_Auranofin"), 1, 20, 1, 10, "s116::1D_Auranofin")
# Check exact rng_l1 on s115
for h in RAW_AUDIT[pmcid]["rng_l1_findings"][:5]:
    if h.get("file") == "jci-135-180106-s115.xlsx":
        out.append("  s115 rng_l1: " + json.dumps(h, ensure_ascii=False)[:350])
# Also dump s115 first sheet rows 1-5, 24-28, 199-203
first_s115 = list(wb15.values())[0]
out += dump_rect(first_s115, 1, 6, 1, 12, f"s115::{first_s115['name']} top")
out += dump_rect(first_s115, 24, 28, 1, 12, f"s115::{first_s115['name']} row 26")
out += dump_rect(first_s115, 199, 203, 1, 12, f"s115::{first_s115['name']} row 201")

# 7. PMC10786390 (PLoS Biol 2023)
pmcid = "PMC10786390"
out += pheader(pmcid)
wb = load_wb(pmcid, "pbio.3002433.s032.xlsx")
out += dump_rect(get_sh(wb, "Figure 3"), 78, 92, 1, 14, "Figure 3 rows 78-92")

# 8. PMC12541428 (PNAS 2025)
pmcid = "PMC12541428"
out += pheader(pmcid)
for h in RAW_AUDIT[pmcid]["rng_l1_findings"][:6]:
    out.append("  rng_l1: " + json.dumps(h, ensure_ascii=False)[:400])
    fn = h.get("file")
    sh = h.get("sheet")
    if fn and sh:
        wb_tmp = load_wb(pmcid, fn)
        out += dump_rect(get_sh(wb_tmp, sh), 1, 20, 1, 12, f"{fn}::{sh} top")
        break

# 9. PMC12357400 (BMC Biology 2025)
pmcid = "PMC12357400"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Fig. 3", "Fig. 4"])
wb = load_wb(pmcid, "12915_2025_2352_MOESM5_ESM.xlsx")
out += dump_rect(get_sh(wb, "Fig. 3F"), 1, 10, 1, 16, "Fig. 3F")
out += dump_rect(get_sh(wb, "Fig. 3G"), 1, 10, 1, 16, "Fig. 3G")
out += dump_rect(get_sh(wb, "Fig. 4A"), 1, 10, 1, 10, "Fig. 4A")
out += dump_rect(get_sh(wb, "Fig. 4B"), 1, 10, 1, 10, "Fig. 4B")

# 10. PMC11957691 (JCI 2025)
pmcid = "PMC11957691"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 1", "Supplemental Figure 1", "Supplemental Figure 3"])
wb = load_wb(pmcid, "jci-135-183559-s082.xlsx")
out += dump_rect(get_sh(wb, "Figure 1"), 1, 15, 1, 26, "Figure 1")
out += dump_rect(get_sh(wb, "Supplemental Figure 3"), 1, 15, 1, 8, "Sup Fig 3")
out += dump_rect(get_sh(wb, "Supplemental Figure 1"), 1, 14, 30, 40, "Sup Fig 1 cols AD..AN")

# 11. PMC12091770 (PLoS Biol 2025)
pmcid = "PMC12091770"
out += pheader(pmcid)
wb = load_wb(pmcid, "pbio.3003161.s015.xlsx")
out += dump_rect(get_sh(wb, "S5 Table"), 1, 15, 1, 14, "S5 Table")
out += dump_rect(get_sh(wb, "Fig 3"), 1, 15, 1, 12, "Fig 3")

# 12. PMC12867141 (JCI 2026)
pmcid = "PMC12867141"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 7", "Supplemental Figure 18"])
wb = load_wb(pmcid, "jci-136-191469-s368.xlsx")
out += dump_rect(get_sh(wb, "Figure 7"), 1, 14, 1, 12, "Figure 7")
out += dump_rect(get_sh(wb, "Figure S18"), 1, 14, 1, 12, "Figure S18")

# 13. PMC13212597 (Cell Discovery 2026 — chr scaling r=1.0000000!)
pmcid = "PMC13212597"
out += pheader(pmcid)
wb = load_wb(pmcid, "41421_2026_896_MOESM4_ESM.xlsx")
out += dump_rect(get_sh(wb, "Sheet1"), 1, 6, 1, 17, "MOESM4::Sheet1 hdr")
out += dump_rect(get_sh(wb, "Sheet1"), 350, 355, 1, 17, "MOESM4::Sheet1 row 352")
out += dump_rect(get_sh(wb, "Sheet1"), 1283, 1288, 1, 17, "MOESM4::Sheet1 row 1285")
out += dump_rect(get_sh(wb, "Sheet1"), 1137, 1142, 1, 17, "MOESM4::Sheet1 rows 1139-1140")

# 14. PMC12172457 (J Virol 2025 — MAGeCK-1/2/3 offset!)
pmcid = "PMC12172457"
out += pheader(pmcid)
wb = load_wb(pmcid, "jvi.00320-25-s0006.xlsx")
out += dump_rect(get_sh(wb, "IPEC-J2 PEDV 3rd MAGeCK-1"), 1, 5, 1, 10, "MAGeCK-1 hdr")
out += dump_rect(get_sh(wb, "IPEC-J2 PEDV 3rd MAGeCK-1"), 300, 307, 1, 10, "MAGeCK-1 rows 300-307")
out += dump_rect(get_sh(wb, "IPEC-J2 PEDV 3rd MAGeCK-2"), 300, 307, 1, 10, "MAGeCK-2 rows 300-307")

# 15. PMC13508433 (Genome Biol 2026 — SEQ6 + PLAAC), PMC13068320 (PLoS Biol 2026 — SEQ6), PMC12333285, PMC11093599, PMC11929459, PMC11870729
for pmcid in ("PMC13508433", "PMC13068320", "PMC12333285", "PMC11093599", "PMC11929459", "PMC11870729"):
    out += pheader(pmcid)
    pa = RAW_AUDIT[pmcid]
    for h in pa["rng_l1_findings"][:4]:
        out.append("  rng_l1: " + json.dumps(h, ensure_ascii=False)[:360])
    for h in pa["seq6_hits"][:3]:
        out.append("  seq6: " + json.dumps(h, ensure_ascii=False)[:360])
    for h in pa["ef_l1_findings"][:3]:
        out.append("  ef_l1: " + json.dumps(h, ensure_ascii=False)[:360])

OUT.write_text("\n".join(out), encoding="utf-8")
print(f"Wrote {len(out)} lines ({OUT.stat().st_size} bytes) to {OUT}")

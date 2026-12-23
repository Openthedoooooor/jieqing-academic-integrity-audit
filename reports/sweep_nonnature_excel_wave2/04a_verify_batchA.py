#!/usr/bin/env python3
"""Batch A: Ruthless cell-by-cell + raw XML + formula + PMC XML figure-legend inspection
for the top 14 non-Nature flagship L1 candidates."""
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
OUT = BASE / "results/verify_batchA.txt"

def col_idx(col_str):
    v = 0
    for c in col_str:
        v = v * 26 + (ord(c.upper()) - ord('A') + 1)
    return v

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
    """Fetch PMC XML from zero-rate-limit AWS S3 pmc-oa-opendata and extract article title + figure captions."""
    out = []
    try:
        # List prefix {pmcid}. on S3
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
            if fig_keywords:
                if not any(kw.lower() in (lbl + " " + cap[:200]).lower() for kw in fig_keywords):
                    continue
            out.append(f"  [FIG {lbl}]: {cap[:420]}")
        # Also supplementary-material captions!
        for sm in root.findall(".//supplementary-material"):
            lbl = "".join(sm.find("label").itertext()).strip() if sm.find("label") is not None else ""
            cap_el = sm.find("caption")
            cap = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
            if fig_keywords:
                if not any(kw.lower() in (lbl + " " + cap[:250]).lower() for kw in fig_keywords):
                    continue
            if cap:
                out.append(f"  [SUPP {lbl}]: {cap[:380]}")
    except Exception as e:
        out.append(f"  [XML fetch err: {e}]")
    return out[:12]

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

# --- 1. PMC10019680 (PLoS Biol 2023) ---
pmcid = "PMC10019680"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Fig 1", "Fig 2", "1t", "2o", "2n", "1r", "S1"])
wb13 = load_wb(pmcid, "pbio.3002033.s013.xlsx")
wb14 = load_wb(pmcid, "pbio.3002033.s014.xlsx")
out.append(f"  s013 sheets: {list(wb13.keys())}")
out.append(f"  s014 sheets: {list(wb14.keys())}")
out += dump_rect(wb13["1t"], 1, 20, 1, 14, "s013::1t top")
out += dump_rect(wb14["2o"], 1, 20, 1, 14, "s014::2o top")
out += dump_rect(wb14["2n"], 1, 15, 1, 12, "s014::2n top")
out += dump_rect(wb14["2n"], 114, 126, 1, 8, "s014::2n stats")
out += dump_rect(wb14["2o"], 118, 130, 1, 8, "s014::2o stats")
out += dump_rect(wb13["1r"], 1, 22, 1, 18, "s013::1r rows 1-22")
out += dump_rect(wb13["1r"], 55, 68, 1, 18, "s013::1r rows 55-68")
out += dump_rect(wb14["2g-2i"], 1, 25, 1, 12, "s014::2g-2i")

# --- 2. PMC12843542 (PLoS Biol 2026) ---
pmcid = "PMC12843542"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Fig 1", "Fig 4", "S1", "S2"])
wb7 = load_wb(pmcid, "pbio.3003603.s007.xlsx")
wb8 = load_wb(pmcid, "pbio.3003603.s008.xlsx")
out.append(f"  s007 sheets: {list(wb7.keys())}")
out.append(f"  s008 sheets: {list(wb8.keys())}")
out += dump_rect(wb7["Figure.1"], 24, 35, 12, 24, "s007::Figure.1 CD8+ vs CD8+GZMB+")
out += dump_rect(wb7["Figure.1"], 1, 20, 1, 14, "s007::Figure.1 top")
out += dump_rect(wb7["Figure.4"], 15, 25, 11, 20, "s007::Figure.4 M20:P20 area")
out += dump_rect(wb7["Figure.4"], 15, 25, 33, 42, "s007::Figure.4 AI20:AL20 area")
out += dump_rect(wb8["Figure S2"], 1, 22, 1, 22, "s008::Figure S2 sh#1 vs sh#2")
out += dump_rect(wb8["Figure S1"], 1, 12, 9, 18, "s008::Figure S1 K3:O3")
out += dump_rect(wb8["Figure S1"], 1, 12, 33, 42, "s008::Figure S1 AI3:AM3")

# --- 3. PMC13767634 (JCI 2026) ---
pmcid = "PMC13767634"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 6", "Figure S5", "Figure S6", "Supplemental Figure 5", "Supplemental Figure 6"])
wb61 = load_wb(pmcid, "jci-136-201621-s061.xlsx")
out.append(f"  s061 sheets: {list(wb61.keys())}")
out += dump_rect(wb61["Figure 6"], 15, 28, 1, 16, "s061::Figure 6 rows 15-28")
out += dump_rect(wb61["Figure S5"], 1, 12, 1, 10, "s061::Figure S5 top")
out += dump_rect(wb61["Figure S5"], 26, 35, 1, 14, "s061::Figure S5 rows 26-35")
out += dump_rect(wb61["Figure S6"], 1, 25, 1, 16, "s061::Figure S6 rows 1-25")

# --- 4. PMC10760972 (JCI 2024) ---
pmcid = "PMC10760972"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 4", "Figure 7", "Supplemental Figure 7", "S7"])
wb161 = load_wb(pmcid, "jci-134-172137-s161.xlsx")
out.append(f"  s161 sheets: {list(wb161.keys())}")
out += dump_rect(wb161["Figure 7E"], 1, 14, 1, 12, "s161::Figure 7E")
out += dump_rect(wb161["Figure S7H"], 1, 14, 1, 12, "s161::Figure S7H")
out += dump_rect(wb161["Figure 4A"], 1, 24, 1, 10, "s161::Figure 4A")

# --- 5. PMC10688989 (JCI 2023) ---
pmcid = "PMC10688989"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 6", "6B"])
wb12 = load_wb(pmcid, "jci-133-169365-s012.xlsx")
out += dump_rect(wb12["Fig.6B"], 1, 25, 1, 8, "s012::Fig.6B top")
out += dump_rect(wb12["Fig.6B"], 500, 512, 1, 8, "s012::Fig.6B rows 500-512")
out += dump_rect(wb12["Fig.6B"], 1500, 1512, 1, 8, "s012::Fig.6B rows 1500-1512")

# --- 6. PMC12233908 (PLoS Biol 2025) ---
pmcid = "PMC12233908"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Fig 1", "Fig 2", "Fig 3", "S5"])
wb9 = load_wb(pmcid, "pbio.3003259.s009.xlsx")
out += dump_rect(wb9["Fig1"], 55, 70, 1, 14, "s009::Fig1 Gnat2 vs Gng11")
out += dump_rect(wb9["Fig 2"], 35, 48, 1, 10, "s009::Fig 2 rows 35-48")
out += dump_rect(wb9["Fig 3"], 50, 62, 1, 10, "s009::Fig 3 rows 50-62")
out += dump_rect(wb9["Fig S5"], 12, 44, 1, 11, "s009::Fig S5")

# --- 7. PMC11473147 (JCI 2024) ---
pmcid = "PMC11473147"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 4", "Supplemental Figure 13", "Supplemental Figure 14", "S13"])
wb151 = load_wb(pmcid, "jci-134-177220-s151.xlsx")
out += dump_rect(wb151["FigureS13"], 1, 18, 1, 14, "s151::FigureS13 m+3 PEP vs PYR")

# --- 8. PMC12352892 (JCI 2025) ---
pmcid = "PMC12352892"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 4", "Figure 9", "Supplemental Figure 4", "Supplemental Figure 12"])
wb93 = load_wb(pmcid, "jci-135-188246-s093.xlsx")
out.append(f"  s093 sheets: {list(wb93.keys())}")
out += dump_rect(get_sh(wb93, "Figure 4"), 14, 32, 1, 18, "s093::Figure 4 rows 14-32")
out += dump_rect(get_sh(wb93, "Figure 9"), 1, 18, 1, 10, "s093::Figure 9")
out += dump_rect(get_sh(wb93, "Supplementary Figure 12"), 1, 18, 1, 10, "s093::Sup Fig 12")
out += dump_rect(get_sh(wb93, "Supplementary Figure 4 "), 1, 14, 1, 18, "s093::Sup Fig 4")
out += dump_rect(get_sh(wb93, "Figure 1"), 1, 18, 1, 14, "s093::Figure 1 (even digits check)")

# --- 9. PMC10866652 (JCI 2024) ---
pmcid = "PMC10866652"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 2", "Figure 5", "Supplemental Figure 4", "Supplemental Figure 5"])
wb101 = load_wb(pmcid, "jci-134-172802-s101.xlsx")
out.append(f"  s101 sheets: {list(wb101.keys())}")
out += dump_rect(wb101["fig2 "], 1, 18, 1, 10, "s101::fig2 ")
out += dump_rect(wb101["fig5"], 1, 24, 21, 32, "s101::fig5 cols U..AF")
out += dump_rect(wb101["sfig4"], 62, 82, 1, 10, "s101::sfig4 rows 62-82")
out += dump_rect(wb101["sfig5"], 28, 48, 1, 18, "s101::sfig5 rows 28-48")

# --- 10. PMC8809606 (PLoS Biol 2022) ---
pmcid = "PMC8809606"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Fig 6", "S1", "S3"])
wb11 = load_wb(pmcid, "pbio.3001522.s011.xlsx")
out += dump_rect(wb11["Figure S1"], 18, 34, 1, 14, "s011::Figure S1 Cpt1")
out += dump_rect(wb11["Figure 6"], 1, 22, 1, 12, "s011::Figure 6")
out += dump_rect(wb11["Figure S3"], 1, 22, 1, 12, "s011::Figure S3")

# --- 11. PMC10801921 (PNAS 2024) ---
pmcid = "PMC10801921"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Fig. 3", "3h", "3d", "S4"])
wb2 = load_wb(pmcid, "pnas.2319335121.sd02.xlsx")
out += dump_rect(wb2["Fig 3h"], 1, 34, 1, 13, "sd02::Fig 3h")
out += dump_rect(wb2["Fig 3d"], 1, 14, 1, 10, "sd02::Fig 3d")
out += dump_rect(wb2["Extended Fig 4c"], 1, 14, 1, 10, "sd02::Extended Fig 4c")

# --- 12. PMC11361732 (PLoS Biol 2024) ---
pmcid = "PMC11361732"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Fig 3", "Fig 6", "S5"])
wb21 = load_wb(pmcid, "pbio.3002615.s021.xlsx")
out += dump_rect(wb21["Figure 3D"], 1, 24, 1, 10, "s021::Figure 3D")
out += dump_rect(wb21["Figure S5F"], 1, 24, 1, 10, "s021::Figure S5F")
out += dump_rect(wb21["Figure 3J"], 1, 18, 1, 12, "s021::Figure 3J")
out += dump_rect(wb21["Figure 6C"], 1, 12, 1, 15, "s021::Figure 6C")

# --- 13. PMC13767643 (JCI 2026) ---
pmcid = "PMC13767643"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 2", "Figure 4", "Supplemental Figure 5"])
wb241 = load_wb(pmcid, "jci-136-202988-s241.xlsx")
out += dump_rect(wb241["Figure 2E"], 80, 96, 1, 32, "s241::Figure 2E rows 80-96")
out += dump_rect(wb241["Figure 2E"], 1, 10, 1, 16, "s241::Figure 2E top")

# --- 14. PMC10721146 (JCI 2023) ---
pmcid = "PMC10721146"
out += pheader(pmcid)
out += fetch_pmc_fig_legends(pmcid, ["Figure 1", "Figure 5", "Figure 6", "Supplemental Figure 1"])
wb105 = load_wb(pmcid, "jci-133-163470-s105.xlsx")
out += dump_rect(wb105["Fig1G"], 1, 15, 1, 10, "s105::Fig1G top")
out += dump_rect(wb105["Fig6F"], 1, 10, 1, 14, "s105::Fig6F top")
out += dump_rect(wb105["SupFig1C"], 1, 15, 1, 14, "s105::SupFig1C top")
out += dump_rect(wb105["SupFig1C"], 55, 65, 1, 5, "s105::SupFig1C A57:A61")
out += dump_rect(wb105["SupFig1C"], 95, 105, 1, 5, "s105::SupFig1C A97:A101")
out += dump_rect(wb105["Fig5B"], 1, 18, 1, 15, "s105::Fig5B")
out += dump_rect(wb105["Fig5C"], 1, 15, 1, 10, "s105::Fig5C")
out += dump_rect(wb105["Fig5D"], 1, 15, 1, 10, "s105::Fig5D")

OUT.write_text("\n".join(out), encoding="utf-8")
print(f"Wrote {len(out)} lines ({OUT.stat().st_size} bytes) to {OUT}")

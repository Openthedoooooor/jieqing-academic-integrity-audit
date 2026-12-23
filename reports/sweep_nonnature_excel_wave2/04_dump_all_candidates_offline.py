#!/usr/bin/env python3
"""Blazingly fast OFFLINE cell-by-cell + raw XML <v>/<f> dumper for ALL Batch A & Batch B candidates.
Zero network calls — runs in ~6 seconds on R2!"""
import json
import sys
from pathlib import Path

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
from vector_excel import excel_forensics

BASE = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2")
XLSX_DIR = BASE / "xlsx"
MANIFEST = json.loads((BASE / "results/harvest_manifest.json").read_text(encoding="utf-8"))
RAW_AUDIT = {p["pmcid"]: p for p in json.loads((BASE / "results/wave2_raw_audit.json").read_text(encoding="utf-8"))["papers"]}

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

def get_cell(cells, r, c):
    # Support BOTH (r, c) tuple keys AND "A1" string keys!
    cr = cells.get((r, c))
    if cr is not None:
        return cr
    return cells.get(f"{col_str(c)}{r}")

def fmt_cell(cr):
    if cr is None:
        return ""
    if getattr(cr, "formula", None):
        return f"={cr.formula}[{cr.raw_value_str}]"
    if getattr(cr, "float_value", None) is not None:
        return str(cr.raw_value_str)
    return (str(getattr(cr, "raw_value_str", "") or "")).replace("\n", " ")[:42]

def dump_rect(sheet, r1, r2, c1, c2, title=""):
    if sheet is None:
        return [f"  --- DUMP {title}: SHEET NOT FOUND ---"]
    cells = sheet["cells"]
    lines = [f"  --- DUMP {title} (rows {r1}..{r2}, cols {col_str(c1)}..{col_str(c2)}, total_cells={len(cells)}) ---"]
    hdr = ["Row"] + [col_str(c) for c in range(c1, c2 + 1)]
    lines.append("  " + " | ".join(hdr))
    for r in range(r1, r2 + 1):
        row_vals = [str(r)]
        any_nonempty = False
        for c in range(c1, c2 + 1):
            cr = get_cell(cells, r, c)
            s = fmt_cell(cr)
            if s != "":
                any_nonempty = True
            row_vals.append(s)
        if any_nonempty:
            lines.append("  " + " | ".join(row_vals))
    return lines

def pheader(pmcid):
    m = MANIFEST["papers"][pmcid]
    return [
        "=" * 95,
        f"PAPER: {pmcid} | PMID={m.get('pmid')} | DOI={m.get('doi')}",
        f"Journal={m.get('journal')} ({m.get('pub_year')}) | Grants={m.get('nsfc_jieqing_grants')} | LastAuthor={m.get('last_author')}",
        f"Title: {m.get('title')}",
        "=" * 95,
    ]

# ================= BATCH A =================
outA = []

# 1. PMC10019680 (PLoS Biol 2023)
pmcid = "PMC10019680"
outA += pheader(pmcid)
wb13 = load_wb(pmcid, "pbio.3002033.s013.xlsx")
wb14 = load_wb(pmcid, "pbio.3002033.s014.xlsx")
outA.append(f"  s013 sheets: {list(wb13.keys())}")
outA.append(f"  s014 sheets: {list(wb14.keys())}")
outA += dump_rect(get_sh(wb13, "1t"), 1, 14, 1, 14, "s013::1t top")
outA += dump_rect(get_sh(wb14, "2o"), 1, 14, 1, 14, "s014::2o top")
outA += dump_rect(get_sh(wb14, "2n"), 1, 12, 1, 12, "s014::2n top")
outA += dump_rect(get_sh(wb14, "2n"), 114, 124, 1, 8, "s014::2n stats")
outA += dump_rect(get_sh(wb14, "2o"), 118, 128, 1, 8, "s014::2o stats")
outA += dump_rect(get_sh(wb13, "1r"), 1, 20, 1, 18, "s013::1r rows 1-20")
outA += dump_rect(get_sh(wb13, "1r"), 57, 65, 1, 18, "s013::1r rows 57-65")
outA += dump_rect(get_sh(wb14, "2g-2i"), 1, 22, 1, 12, "s014::2g-2i")

# 2. PMC12843542 (PLoS Biol 2026)
pmcid = "PMC12843542"
outA += pheader(pmcid)
wb7 = load_wb(pmcid, "pbio.3003603.s007.xlsx")
wb8 = load_wb(pmcid, "pbio.3003603.s008.xlsx")
outA += dump_rect(get_sh(wb7, "Figure.1"), 24, 34, 13, 21, "s007::Figure.1 CD8+ vs CD8+GZMB+")
outA += dump_rect(get_sh(wb7, "Figure.1"), 1, 16, 1, 10, "s007::Figure.1 top")
outA += dump_rect(get_sh(wb7, "Figure.4"), 16, 24, 11, 18, "s007::Figure.4 M20:P20")
outA += dump_rect(get_sh(wb7, "Figure.4"), 16, 24, 33, 40, "s007::Figure.4 AI20:AL20")
outA += dump_rect(get_sh(wb8, "Figure S2"), 1, 20, 1, 21, "s008::Figure S2 sh#1 vs sh#2")
outA += dump_rect(get_sh(wb8, "Figure S1"), 1, 10, 9, 17, "s008::Figure S1 K3:O3")
outA += dump_rect(get_sh(wb8, "Figure S1"), 1, 10, 33, 41, "s008::Figure S1 AI3:AM3")

# 3. PMC13767634 (JCI 2026)
pmcid = "PMC13767634"
outA += pheader(pmcid)
wb61 = load_wb(pmcid, "jci-136-201621-s061.xlsx")
outA += dump_rect(get_sh(wb61, "Figure 6"), 15, 27, 1, 15, "s061::Figure 6 rows 15-27")
outA += dump_rect(get_sh(wb61, "Figure S5"), 1, 10, 1, 9, "s061::Figure S5 top")
outA += dump_rect(get_sh(wb61, "Figure S5"), 26, 33, 1, 12, "s061::Figure S5 rows 26-33")
outA += dump_rect(get_sh(wb61, "Figure S6"), 1, 22, 1, 15, "s061::Figure S6 rows 1-22")

# 4. PMC10760972 (JCI 2024)
pmcid = "PMC10760972"
outA += pheader(pmcid)
wb161 = load_wb(pmcid, "jci-134-172137-s161.xlsx")
outA += dump_rect(get_sh(wb161, "Figure 7E"), 1, 12, 1, 12, "s161::Figure 7E")
outA += dump_rect(get_sh(wb161, "Figure S7H"), 1, 12, 1, 12, "s161::Figure S7H")
outA += dump_rect(get_sh(wb161, "Figure 4A"), 1, 22, 1, 9, "s161::Figure 4A")

# 5. PMC10688989 (JCI 2023)
pmcid = "PMC10688989"
outA += pheader(pmcid)
wb12 = load_wb(pmcid, "jci-133-169365-s012.xlsx")
outA += dump_rect(get_sh(wb12, "Fig.6B"), 1, 18, 1, 6, "s012::Fig.6B top")
outA += dump_rect(get_sh(wb12, "Fig.6B"), 500, 508, 1, 6, "s012::Fig.6B rows 500-508")
outA += dump_rect(get_sh(wb12, "Fig.6B"), 1500, 1508, 1, 6, "s012::Fig.6B rows 1500-1508")

# 6. PMC12233908 (PLoS Biol 2025)
pmcid = "PMC12233908"
outA += pheader(pmcid)
wb9 = load_wb(pmcid, "pbio.3003259.s009.xlsx")
outA += dump_rect(get_sh(wb9, "Fig1"), 58, 68, 1, 14, "s009::Fig1 Gnat2 vs Gng11")
outA += dump_rect(get_sh(wb9, "Fig 2"), 36, 46, 1, 9, "s009::Fig 2")
outA += dump_rect(get_sh(wb9, "Fig 3"), 51, 61, 1, 9, "s009::Fig 3")
outA += dump_rect(get_sh(wb9, "Fig S5"), 12, 43, 1, 10, "s009::Fig S5")

# 7. PMC11473147 (JCI 2024)
pmcid = "PMC11473147"
outA += pheader(pmcid)
wb151 = load_wb(pmcid, "jci-134-177220-s151.xlsx")
outA += dump_rect(get_sh(wb151, "FigureS13"), 1, 15, 1, 13, "s151::FigureS13 m+3 PEP vs PYR")

# 8. PMC12352892 (JCI 2025)
pmcid = "PMC12352892"
outA += pheader(pmcid)
wb93 = load_wb(pmcid, "jci-135-188246-s093.xlsx")
outA += dump_rect(get_sh(wb93, "Figure 4"), 14, 31, 1, 17, "s093::Figure 4 rows 14-31")
outA += dump_rect(get_sh(wb93, "Figure 9"), 1, 17, 1, 9, "s093::Figure 9")
outA += dump_rect(get_sh(wb93, "Supplementary Figure 12"), 1, 17, 1, 9, "s093::Sup Fig 12")
outA += dump_rect(get_sh(wb93, "Supplementary Figure 4 "), 1, 13, 1, 17, "s093::Sup Fig 4")
outA += dump_rect(get_sh(wb93, "Figure 1"), 1, 16, 1, 12, "s093::Figure 1 (even digits)")

# 9. PMC10866652 (JCI 2024)
pmcid = "PMC10866652"
outA += pheader(pmcid)
wb101 = load_wb(pmcid, "jci-134-172802-s101.xlsx")
outA += dump_rect(get_sh(wb101, "fig2 "), 1, 15, 1, 8, "s101::fig2 ")
outA += dump_rect(get_sh(wb101, "fig5"), 1, 22, 22, 31, "s101::fig5 cols V..AE")
outA += dump_rect(get_sh(wb101, "sfig4"), 64, 80, 1, 8, "s101::sfig4 rows 64-80")
outA += dump_rect(get_sh(wb101, "sfig5"), 30, 46, 1, 18, "s101::sfig5 rows 30-46")

# 10. PMC8809606 (PLoS Biol 2022)
pmcid = "PMC8809606"
outA += pheader(pmcid)
wb11 = load_wb(pmcid, "pbio.3001522.s011.xlsx")
outA += dump_rect(get_sh(wb11, "Figure S1"), 20, 32, 1, 12, "s011::Figure S1 Cpt1")
outA += dump_rect(get_sh(wb11, "Figure 6"), 1, 21, 1, 12, "s011::Figure 6")
outA += dump_rect(get_sh(wb11, "Figure S3"), 1, 21, 1, 8, "s011::Figure S3")

# 11. PMC10801921 (PNAS 2024)
pmcid = "PMC10801921"
outA += pheader(pmcid)
wb2 = load_wb(pmcid, "pnas.2319335121.sd02.xlsx")
outA += dump_rect(get_sh(wb2, "Fig 3h"), 1, 32, 1, 12, "sd02::Fig 3h")
outA += dump_rect(get_sh(wb2, "Fig 3d"), 1, 12, 1, 8, "sd02::Fig 3d")
outA += dump_rect(get_sh(wb2, "Extended Fig 4c"), 1, 12, 1, 8, "sd02::Extended Fig 4c")

# 12. PMC11361732 (PLoS Biol 2024)
pmcid = "PMC11361732"
outA += pheader(pmcid)
wb21 = load_wb(pmcid, "pbio.3002615.s021.xlsx")
outA += dump_rect(get_sh(wb21, "Figure 3D"), 1, 22, 1, 8, "s021::Figure 3D")
outA += dump_rect(get_sh(wb21, "Figure S5F"), 1, 22, 1, 8, "s021::Figure S5F")
outA += dump_rect(get_sh(wb21, "Figure 3J"), 1, 15, 1, 10, "s021::Figure 3J")
outA += dump_rect(get_sh(wb21, "Figure 6C"), 1, 10, 1, 14, "s021::Figure 6C")

# 13. PMC13767643 (JCI 2026)
pmcid = "PMC13767643"
outA += pheader(pmcid)
wb241 = load_wb(pmcid, "jci-136-202988-s241.xlsx")
outA += dump_rect(get_sh(wb241, "Figure 2E"), 1, 8, 1, 14, "s241::Figure 2E top")
outA += dump_rect(get_sh(wb241, "Figure 2E"), 84, 92, 1, 28, "s241::Figure 2E rows 84-92")

# 14. PMC10721146 (JCI 2023)
pmcid = "PMC10721146"
outA += pheader(pmcid)
wb105 = load_wb(pmcid, "jci-133-163470-s105.xlsx")
outA += dump_rect(get_sh(wb105, "Fig1G"), 1, 12, 1, 9, "s105::Fig1G top")
outA += dump_rect(get_sh(wb105, "Fig6F"), 1, 8, 1, 13, "s105::Fig6F top")
outA += dump_rect(get_sh(wb105, "SupFig1C"), 1, 8, 1, 14, "s105::SupFig1C hdr")
outA += dump_rect(get_sh(wb105, "SupFig1C"), 56, 62, 1, 5, "s105::SupFig1C A57:A61")
outA += dump_rect(get_sh(wb105, "SupFig1C"), 96, 102, 1, 5, "s105::SupFig1C A97:A101")
outA += dump_rect(get_sh(wb105, "Fig5B"), 1, 12, 6, 15, "s105::Fig5B")
outA += dump_rect(get_sh(wb105, "Fig5C"), 1, 12, 1, 9, "s105::Fig5C")
outA += dump_rect(get_sh(wb105, "Fig5D"), 1, 12, 1, 9, "s105::Fig5D")

(BASE / "results/offline_batchA.txt").write_text("\n".join(outA), encoding="utf-8")
print(f"Batch A: {len(outA)} lines", flush=True)

# ================= BATCH B =================
outB = []

# 1. PMC10575737 (JCI 2023)
pmcid = "PMC10575737"
outB += pheader(pmcid)
wb = load_wb(pmcid, "jci-133-168888-s048.xlsx")
outB += dump_rect(get_sh(wb, "Figure 1"), 1, 16, 1, 8, "Figure 1")
outB += dump_rect(get_sh(wb, "Figure 8"), 1, 6, 1, 13, "Figure 8")
outB += dump_rect(get_sh(wb, "Figure 9"), 6, 12, 1, 13, "Figure 9")
outB += dump_rect(get_sh(wb, "Figure 10 "), 23, 28, 9, 15, "Figure 10")
outB += dump_rect(get_sh(wb, "Supplementary Figure 2"), 1, 22, 1, 20, "Sup Fig 2")

# 2. PMC11648663 (PNAS 2024)
pmcid = "PMC11648663"
outB += pheader(pmcid)
wb1 = load_wb(pmcid, "pnas.2408303121.sd01.xlsx")
wb2 = load_wb(pmcid, "pnas.2408303121.sd02.xlsx")
outB += dump_rect(get_sh(wb2, "Fig.4C data "), 1, 17, 1, 6, "sd02::Fig.4C data")
outB += dump_rect(get_sh(wb2, "Fig.4D data"), 1, 17, 1, 6, "sd02::Fig.4D data")
outB += dump_rect(get_sh(wb1, "Fig. S1A"), 1, 18, 1, 8, "sd01::Fig. S1A")
outB += dump_rect(get_sh(wb2, "Fig.2 data"), 1, 6, 46, 57, "sd02::Fig.2 data AT..BE hdr")
outB += dump_rect(get_sh(wb2, "Fig.2 data"), 201, 212, 46, 57, "sd02::Fig.2 data AU203/BD203")

# 3. PMC9071265 (eLife 2022)
pmcid = "PMC9071265"
outB += pheader(pmcid)
wb1a = load_wb(pmcid, "elife-69219-fig1-data1.xlsx")
wb1s = load_wb(pmcid, "elife-69219-fig1-figsupp1-data1.xlsx")
wb2s = load_wb(pmcid, "elife-69219-fig2-figsupp1-data1.xlsx")
outB += dump_rect(get_sh(wb1a, "Fig.1.A"), 1, 16, 1, 9, "Fig.1.A top")
outB += dump_rect(get_sh(wb1a, "Fig.1.A"), 34, 42, 1, 9, "Fig.1.A rows 34-42")
outB += dump_rect(get_sh(wb1s, "Fig.1S1.B"), 1, 5, 1, 12, "Fig.1S1.B hdr")
outB += dump_rect(get_sh(wb1s, "Fig.1S1.B"), 58, 62, 1, 12, "Fig.1S1.B row 60")
outB += dump_rect(get_sh(wb1s, "Fig.1S1.B"), 79, 83, 1, 12, "Fig.1S1.B row 81")
outB += dump_rect(get_sh(wb2s, "Fig.2S1.A"), 45, 53, 1, 6, "Fig.2S1.A rows 45-53")

# 4. PMC12777978 (Brief Bioinform 2026)
pmcid = "PMC12777978"
outB += pheader(pmcid)
wb = load_wb(pmcid, "table_s4_bbaf704.xlsx")
outB += dump_rect(get_sh(wb, "Sheet1"), 1, 25, 1, 10, "table_s4::Sheet1")

# 5. PMC12135351 (Animal Microbiome 2025)
pmcid = "PMC12135351"
outB += pheader(pmcid)
wb = load_wb(pmcid, "42523_2025_422_MOESM5_ESM.xlsx")
outB += dump_rect(get_sh(wb, "Table S4"), 1, 34, 1, 13, "Table S4")

# 6. PMC12700547 (JCI 2025)
pmcid = "PMC12700547"
outB += pheader(pmcid)
wb16 = load_wb(pmcid, "jci-135-180106-s116.xlsx")
outB += dump_rect(get_sh(wb16, "1D_Auranofin"), 1, 16, 1, 9, "s116::1D_Auranofin")
wb15 = load_wb(pmcid, "jci-135-180106-s115.xlsx")
outB += dump_rect(get_sh(wb15, "MaxQuant"), 1, 4, 1, 12, "s115::MaxQuant hdr")
outB += dump_rect(get_sh(wb15, "MaxQuant"), 24, 28, 1, 12, "s115::MaxQuant row 26")
outB += dump_rect(get_sh(wb15, "MaxQuant"), 199, 203, 1, 12, "s115::MaxQuant row 201")

# 7. PMC10786390 (PLoS Biol 2023)
pmcid = "PMC10786390"
outB += pheader(pmcid)
wb = load_wb(pmcid, "pbio.3002433.s032.xlsx")
outB += dump_rect(get_sh(wb, "Figure 3"), 80, 90, 1, 12, "Figure 3 rows 80-90")

# 8. PMC12541428 (PNAS 2025)
pmcid = "PMC12541428"
outB += pheader(pmcid)
wb = load_wb(pmcid, "pnas.2514823122.sd04.xlsx")
outB += dump_rect(get_sh(wb, "Sheet1"), 1, 4, 1, 14, "sd04::Sheet1 hdr")
outB += dump_rect(get_sh(wb, "Sheet1"), 63, 68, 1, 14, "sd04::Sheet1 rows 64 & 66")

# 9. PMC12357400 (BMC Biol 2025)
pmcid = "PMC12357400"
outB += pheader(pmcid)
wb = load_wb(pmcid, "12915_2025_2352_MOESM5_ESM.xlsx")
outB += dump_rect(get_sh(wb, "Fig. 3F"), 1, 8, 1, 16, "Fig. 3F")
outB += dump_rect(get_sh(wb, "Fig. 3G"), 1, 8, 1, 16, "Fig. 3G")
outB += dump_rect(get_sh(wb, "Fig. 4A"), 1, 9, 1, 9, "Fig. 4A")
outB += dump_rect(get_sh(wb, "Fig. 4B"), 1, 9, 1, 9, "Fig. 4B")

# 10. PMC11957691 (JCI 2025)
pmcid = "PMC11957691"
outB += pheader(pmcid)
wb = load_wb(pmcid, "jci-135-183559-s082.xlsx")
outB += dump_rect(get_sh(wb, "Figure 1"), 1, 14, 1, 25, "Figure 1")
outB += dump_rect(get_sh(wb, "Supplemental Figure 3"), 1, 14, 1, 7, "Sup Fig 3")
outB += dump_rect(get_sh(wb, "Supplemental Figure 1"), 1, 12, 32, 39, "Sup Fig 1 AF..AM")

# 11. PMC12091770 (PLoS Biol 2025)
pmcid = "PMC12091770"
outB += pheader(pmcid)
wb = load_wb(pmcid, "pbio.3003161.s015.xlsx")
outB += dump_rect(get_sh(wb, "S5 Table"), 1, 12, 1, 13, "S5 Table")
outB += dump_rect(get_sh(wb, "Fig 3"), 1, 14, 1, 10, "Fig 3")

# 12. PMC12867141 (JCI 2026)
pmcid = "PMC12867141"
outB += pheader(pmcid)
wb = load_wb(pmcid, "jci-136-191469-s368.xlsx")
outB += dump_rect(get_sh(wb, "Figure 7"), 1, 12, 1, 10, "Figure 7")
outB += dump_rect(get_sh(wb, "Figure S18"), 1, 12, 1, 10, "Figure S18")

# 13. PMC13212597 (Cell Discovery 2026)
pmcid = "PMC13212597"
outB += pheader(pmcid)
wb = load_wb(pmcid, "41421_2026_896_MOESM4_ESM.xlsx")
outB += dump_rect(get_sh(wb, "Sheet1"), 1, 4, 1, 17, "MOESM4::Sheet1 hdr")
outB += dump_rect(get_sh(wb, "Sheet1"), 351, 354, 1, 17, "MOESM4::Sheet1 row 352")
outB += dump_rect(get_sh(wb, "Sheet1"), 1284, 1287, 1, 17, "MOESM4::Sheet1 row 1285")
outB += dump_rect(get_sh(wb, "Sheet1"), 1138, 1141, 1, 17, "MOESM4::Sheet1 rows 1139-1140")

# 14. PMC12172457 (J Virol 2025)
pmcid = "PMC12172457"
outB += pheader(pmcid)
wb = load_wb(pmcid, "jvi.00320-25-s0006.xlsx")
outB += dump_rect(get_sh(wb, "IPEC-J2 PEDV 3rd MAGeCK-1"), 1, 4, 1, 9, "MAGeCK-1 hdr")
outB += dump_rect(get_sh(wb, "IPEC-J2 PEDV 3rd MAGeCK-1"), 301, 306, 1, 9, "MAGeCK-1 rows 301-306")
outB += dump_rect(get_sh(wb, "IPEC-J2 PEDV 3rd MAGeCK-2"), 301, 306, 1, 9, "MAGeCK-2 rows 301-306")

# 15. PMC11929459 (PNAS 2025) & PMC11870729 (JCI 2025) & PMC12333285 (BMC Genomics 2025)
pmcid = "PMC11929459"
outB += pheader(pmcid)
wb = load_wb(pmcid, "pnas.2419946122.sd01.xlsx")
outB += dump_rect(get_sh(wb, "Figure 3"), 1, 10, 1, 8, "Figure 3")
outB += dump_rect(get_sh(wb, "Figure S3"), 1, 10, 1, 8, "Figure S3")
outB += dump_rect(get_sh(wb, "Figure 4"), 35, 46, 1, 8, "Figure 4")

pmcid = "PMC11870729"
outB += pheader(pmcid)
wb = load_wb(pmcid, "jci-135-175233-s038.xlsx")
outB += dump_rect(get_sh(wb, "Fig.4D"), 1, 10, 11, 16, "Fig.4D")
outB += dump_rect(get_sh(wb, "Fig.6D"), 1, 10, 11, 16, "Fig.6D")
outB += dump_rect(get_sh(wb, "Fig.S6D"), 1, 14, 7, 13, "Fig.S6D")

pmcid = "PMC12333285"
outB += pheader(pmcid)
wb = load_wb(pmcid, "12864_2025_11909_MOESM1_ESM.xlsx")
outB += dump_rect(get_sh(wb, "Blood indicators"), 25, 38, 1, 21, "Blood indicators")

(BASE / "results/offline_batchB.txt").write_text("\n".join(outB), encoding="utf-8")
print(f"Batch B: {len(outB)} lines", flush=True)

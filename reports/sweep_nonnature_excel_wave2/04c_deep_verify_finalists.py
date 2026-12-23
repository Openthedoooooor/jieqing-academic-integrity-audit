#!/usr/bin/env python3
"""Deep cell-by-cell human-readable verification (resolved text headers via openpyxl + raw XML <v> + formulas)
AND PMC full-text figure-caption extraction via NCBI efetch (using requests) for ALL 13 finalist papers
+ 4 quick-check papers."""
import json
import re
import sqlite3
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2")
XLSX_DIR = BASE / "xlsx"
MANIFEST = json.loads((BASE / "results/harvest_manifest.json").read_text(encoding="utf-8"))
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
OUT = BASE / "results/deep_verify_finalists.txt"

def http_get(url, timeout=18):
    res = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", str(timeout), "-A", "Mozilla/5.0 PaperAuditForensics/1.0", url],
        capture_output=True,
    )
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode("utf-8", errors="replace")[:160])
    return res.stdout

def dump_openpyxl_rect(path, sheet_name, r1, r2, c1, c2, title=""):
    wb_v = openpyxl.load_workbook(path, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(path, data_only=False, read_only=True)
    # case-insensitive / strip fallback
    sn = sheet_name
    if sn not in wb_v.sheetnames:
        for k in wb_v.sheetnames:
            if k.strip().lower() == sheet_name.strip().lower():
                sn = k
                break
    if sn not in wb_v.sheetnames:
        wb_v.close(); wb_f.close()
        return [f"  [SHEET NOT FOUND: {sheet_name} in {path.name}; available={wb_v.sheetnames}]"]
    ws_v = wb_v[sn]
    ws_f = wb_f[sn]
    lines = [f"  --- {title} ({path.name}::{sn}, R{r1}:{r2} C{c1}:{c2}) ---"]
    rows_v = list(ws_v.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    rows_f = list(ws_f.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    hdr = ["Row"] + [openpyxl.utils.get_column_letter(c) for c in range(c1, c2 + 1)]
    lines.append("  " + " | ".join(hdr))
    for i, (rv, rf) in enumerate(zip(rows_v, rows_f), start=r1):
        cells_out = [str(i)]
        any_val = False
        for vv, vf in zip(rv, rf):
            if vv is None and vf is None:
                cells_out.append("")
                continue
            any_val = True
            if isinstance(vf, str) and vf.startswith("="):
                cells_out.append(f"{vf}[{vv}]")
            elif isinstance(vv, float):
                cells_out.append(f"{vv:.10g}")
            else:
                cells_out.append(str(vv).replace("\n", " ").strip()[:48])
        if any_val:
            lines.append("  " + " | ".join(cells_out))
    wb_v.close()
    wb_f.close()
    return lines

def fetch_pmc_legends_ncbi(pmcid, keywords=None):
    """Fetch PMC XML via NCBI E-utilities efetch (fast, reliable with requests!)."""
    out = []
    num_id = pmcid.replace("PMC", "")
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num_id}&retmode=xml"
    try:
        content = http_get(url, timeout=20)
        time.sleep(0.45)
        root = ET.fromstring(content)
        for fig in root.findall(".//fig"):
            lbl = "".join(fig.find("label").itertext()).strip() if fig.find("label") is not None else ""
            cap_el = fig.find("caption")
            cap = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
            if keywords and not any(kw.lower() in (lbl + " " + cap[:180]).lower() for kw in keywords):
                continue
            out.append(f"  [FIG {lbl}]: {cap[:600]}")
        for sm in root.findall(".//supplementary-material"):
            lbl = "".join(sm.find("label").itertext()).strip() if sm.find("label") is not None else ""
            cap_el = sm.find("caption")
            cap = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
            if keywords and not any(kw.lower() in (lbl + " " + cap[:220]).lower() for kw in keywords):
                continue
            if cap:
                out.append(f"  [SUPP {lbl}]: {cap[:450]}")
    except Exception as e:
        out.append(f"  [efetch err: {e}]")
    return out[:14]

def check_retraction_and_pubmed(pmcid):
    m = MANIFEST["papers"][pmcid]
    doi = (m.get("doi") or "").lower().strip()
    pmid = str(m.get("pmid") or "").strip()
    rw_hits = []
    try:
        conn = sqlite3.connect(RW_DB)
        cur = conn.cursor()
        if doi:
            cur.execute("SELECT Record_ID, RetractionNature, Reason, RetractionDate FROM retractions WHERE lower(OriginalPaperDOI)=?", (doi,))
            rw_hits.extend(cur.fetchall())
        if pmid:
            cur.execute("SELECT Record_ID, RetractionNature, Reason, RetractionDate FROM retractions WHERE OriginalPaperPubMedID=?", (pmid,))
            rw_hits.extend(cur.fetchall())
        conn.close()
    except Exception as e:
        rw_hits.append(("RW_ERR", str(e)))
    # Also check PubMed pubtype (retracted / erratum / expression of concern) via esummary
    pm_flags = []
    if pmid:
        try:
            raw_pm = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json", timeout=12)
            time.sleep(0.4)
            doc = json.loads(raw_pm.decode("utf-8", errors="replace")).get("result", {}).get(pmid, {})
            pt = doc.get("pubtype", [])
            refs = doc.get("references", [])
            for ref in refs:
                rt = str(ref.get("reftype", ""))
                if any(k in rt.lower() for k in ("erratum", "retract", "corrig", "concern", "comment")):
                    pm_flags.append(f"{rt}: {ref.get('source','')}")
            pm_flags.append(f"pubtype={pt}")
        except Exception as e:
            pm_flags.append(f"pm_err={e}")
    return f"  [STATUS] RW_hits={rw_hits} | PubMed={pm_flags}"

def pheader(pmcid):
    m = MANIFEST["papers"][pmcid]
    return [
        "\n" + "#" * 100,
        f"FINALIST: {pmcid} | PMID={m.get('pmid')} | DOI={m.get('doi')}",
        f"Journal={m.get('journal')} ({m.get('pub_year')}) | Grants={m.get('nsfc_jieqing_grants')} | LastAuthor={m.get('last_author')}",
        f"Title: {m.get('title')}",
        check_retraction_and_pubmed(pmcid),
        "#" * 100,
    ]

out = []

# ==============================================================================
# 1. PMC10688989 (JCI 2023) — Fig.6B 1,051-row exact -0.012991 constant offset!
# ==============================================================================
pmcid = "PMC10688989"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Figure 6", "polysome", "6B"])
p12 = XLSX_DIR / pmcid / "jci-133-169365-s012.xlsx"
out += dump_openpyxl_rect(p12, "Fig.6B", 1, 12, 1, 5, "Fig.6B header + top")
# Compute FULL row-by-row diff profile for Fig.6B!
wb = openpyxl.load_workbook(p12, data_only=True, read_only=True)
ws = wb["Fig.6B"]
diffs = []
for r_idx, row in enumerate(ws.iter_rows(min_row=3, min_col=1, max_col=3, values_only=True), start=3):
    x, b, c = row
    if isinstance(b, (int, float)) and isinstance(c, (int, float)):
        diffs.append((r_idx, x, b, c, round(c - b, 8)))
wb.close()
exact_matches = [d for d in diffs if abs(d[4] - (-0.012991)) < 1e-6]
out.append(f"  [Fig.6B FULL PROFILE] total numeric rows={len(diffs)}, rows with C - B == -0.012991 (±1e-6): {len(exact_matches)}")
if exact_matches:
    out.append(f"    First exact match: row {exact_matches[0][0]} (x={exact_matches[0][1]}): B={exact_matches[0][2]}, C={exact_matches[0][3]}, diff={exact_matches[0][4]}")
    out.append(f"    Last exact match:  row {exact_matches[-1][0]} (x={exact_matches[-1][1]}): B={exact_matches[-1][2]}, C={exact_matches[-1][3]}, diff={exact_matches[-1][4]}")
# Show transition zone around where exact match breaks!
first_break = None
for i, d in enumerate(diffs):
    if abs(d[4] - (-0.012991)) >= 1e-6:
        first_break = i
        break
if first_break is not None:
    out.append(f"    First break at index {first_break}, row {diffs[first_break][0]} (x={diffs[first_break][1]}):")
    for d in diffs[max(0, first_break - 5):min(len(diffs), first_break + 10)]:
        out.append(f"      row={d[0]:4d} x={d[1]} | B={d[2]:.6f} C={d[3]:.6f} | C-B={d[4]:+.6f}")
# Check if exact match resumes later!
runs = []
in_run = False
s_r = None
for d in diffs:
    ok = abs(d[4] - (-0.012991)) < 1e-6
    if ok and not in_run:
        in_run = True; s_r = d[0]
    elif not ok and in_run:
        in_run = False; runs.append((s_r, prev_r, prev_r - s_r + 1))
    prev_r = d[0]
if in_run:
    runs.append((s_r, prev_r, prev_r - s_r + 1))
out.append(f"    Contiguous -0.012991 runs (start_row, end_row, length): {runs[:15]}")

# ==============================================================================
# 2. PMC10760972 (JCI 2024) — Fig 7E vs S7H (1uM vs 5uM) AND Fig 4A (siCtrl -> siBRCA2+siNSFL1C)
# ==============================================================================
pmcid = "PMC10760972"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Figure 4", "Figure 7", "Supplemental Figure 7", "PP2A", "NSFL1C"])
p161 = XLSX_DIR / pmcid / "jci-134-172137-s161.xlsx"
out += dump_openpyxl_rect(p161, "Figure 7E", 1, 10, 1, 8, "Figure 7E")
out += dump_openpyxl_rect(p161, "Figure S7H", 1, 10, 1, 8, "Figure S7H")
out += dump_openpyxl_rect(p161, "Figure 4A", 1, 26, 1, 6, "Figure 4A")

# ==============================================================================
# 3. PMC10019680 (PLoS Biol 2023, Zhang J, 81925010) — Fig 1t == Fig 2o (108x16 cells!) & 2n==2o stats!
# ==============================================================================
pmcid = "PMC10019680"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Fig 1", "Fig 2", "ScKO", "AAV"])
p13 = XLSX_DIR / pmcid / "pbio.3002033.s013.xlsx"
p14 = XLSX_DIR / pmcid / "pbio.3002033.s014.xlsx"
out += dump_openpyxl_rect(p13, "1t", 1, 10, 1, 19, "s013::1t header + top")
out += dump_openpyxl_rect(p14, "2o", 1, 10, 1, 19, "s014::2o header + top")
out += dump_openpyxl_rect(p14, "2n", 1, 10, 1, 19, "s014::2n header + top")
out += dump_openpyxl_rect(p14, "2n", 114, 121, 1, 9, "s014::2n stats")
out += dump_openpyxl_rect(p14, "2o", 118, 125, 1, 9, "s014::2o stats")
# Count exact bit-for-bit cell matches between 1t (rows 5..112, cols B..R) and 2o (rows 5..112, cols B..R)
wb13 = openpyxl.load_workbook(p13, data_only=True)
wb14 = openpyxl.load_workbook(p14, data_only=True)
ws1t, ws2o, ws2n = wb13["1t"], wb14["2o"], wb14["2n"]
tot_num, eq_num = 0, 0
for r in range(5, 113):
    for c in range(2, 20):
        v1 = ws1t.cell(r, c).value
        v2 = ws2o.cell(r, c).value
        if isinstance(v1, (int, float)) or isinstance(v2, (int, float)):
            tot_num += 1
            if v1 == v2:
                eq_num += 1
st_tot, st_eq = 0, 0
for i in range(108):
    for c in range(2, 9):
        v1 = ws2n.cell(116 + i, c).value
        v2 = ws2o.cell(120 + i, c).value
        if isinstance(v1, (int, float)) or isinstance(v2, (int, float)):
            st_tot += 1
            if v1 == v2:
                st_eq += 1
# Also check 1s vs 2n!
ws1s = wb13["1s"]
s1_tot, s1_eq = 0, 0
for r in range(5, 113):
    for c in range(2, 20):
        v1 = ws1s.cell(r, c).value
        v2 = ws2n.cell(r, c).value
        if isinstance(v1, (int, float)) or isinstance(v2, (int, float)):
            s1_tot += 1
            if v1 == v2:
                s1_eq += 1
wb13.close(); wb14.close()
out.append(f"  [EXACT MATRIX COMPARE] 1t vs 2o (R5:112 C2:19): {eq_num}/{tot_num} identical numeric cells!")
out.append(f"  [EXACT STATS COMPARE]  2n(R116:223) vs 2o(R120:227): {st_eq}/{st_tot} identical stat cells!")
out.append(f"  [EXACT MATRIX COMPARE] 1s vs 2n (R5:112 C2:19): {s1_eq}/{s1_tot} identical numeric cells!")

# ==============================================================================
# 4. PMC12233908 (PLoS Biol 2025, SAME LAB Zhang J, 81925010!) — Fig1 Gnat2==Gng11 & Fig S5 SEM dup & Fig 2==3!
# ==============================================================================
pmcid = "PMC12233908"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Fig 1", "Fig 2", "Fig 3", "S5", "Gnat2", "Gng11"])
p9 = XLSX_DIR / pmcid / "pbio.3003259.s009.xlsx"
out += dump_openpyxl_rect(p9, "Fig1", 55, 69, 1, 14, "Fig1 rows 55-69 (Gnat2 vs Gng11)")
out += dump_openpyxl_rect(p9, "Fig S5", 1, 46, 1, 11, "Fig S5 FULL")
out += dump_openpyxl_rect(p9, "Fig 2", 36, 48, 1, 9, "Fig 2 rows 36-48")
out += dump_openpyxl_rect(p9, "Fig 3", 48, 63, 1, 9, "Fig 3 rows 48-63")

# ==============================================================================
# 5. PMC10575737 (JCI 2023) — Fig 8 vs Fig 9 decimal-tail-preserving edits!
# ==============================================================================
pmcid = "PMC10575737"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Figure 1", "Figure 8", "Figure 9", "Figure 10", "Supplemental Figure 2"])
p48 = XLSX_DIR / pmcid / "jci-133-168888-s048.xlsx"
out += dump_openpyxl_rect(p48, "Figure 8", 1, 18, 1, 14, "Figure 8 FULL")
out += dump_openpyxl_rect(p48, "Figure 9", 1, 20, 1, 14, "Figure 9 FULL")
out += dump_openpyxl_rect(p48, "Figure 1", 1, 14, 1, 8, "Figure 1 top")
out += dump_openpyxl_rect(p48, "Supplementary Figure 2", 1, 22, 1, 20, "Sup Fig 2 top")

# ==============================================================================
# 6. PMC10801921 (PNAS 2024) — Fig 3h intra-column sample duplication in 3 columns!
# ==============================================================================
pmcid = "PMC10801921"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Fig. 3", "3h", "3d", "ARR1"])
p2 = XLSX_DIR / pmcid / "pnas.2319335121.sd02.xlsx"
out += dump_openpyxl_rect(p2, "Fig 3h", 1, 42, 1, 14, "Fig 3h rows 1-42")
# Also check rows 43-65 for stats table & check EVERY column of Fig 3h for exact duplicated values!
out += dump_openpyxl_rect(p2, "Fig 3h", 43, 62, 1, 12, "Fig 3h stats rows 43-62")
out += dump_openpyxl_rect(p2, "Fig 3d", 1, 10, 1, 7, "Fig 3d")
out += dump_openpyxl_rect(p2, "Extended Fig 4c", 1, 10, 1, 7, "Extended Fig 4c")
wb2 = openpyxl.load_workbook(p2, data_only=True)
ws3h = wb2["Fig 3h"]
out.append("  [Fig 3h INTRA-COLUMN EXACT VALUE DUPLICATES CHECK]")
for col_c in range(1, 16):
    vals = []
    for r in range(6, 40):
        v = ws3h.cell(r, col_c).value
        if isinstance(v, (int, float)):
            vals.append((r, round(float(v), 6)))
    if not vals:
        continue
    seen = {}
    dups = []
    for r, v in vals:
        if v in seen:
            dups.append((seen[v], r, v))
        else:
            seen[v] = r
    hdr_txt = f"{ws3h.cell(4, col_c).value} | {ws3h.cell(5, col_c).value}"
    if dups:
        out.append(f"    Col {openpyxl.utils.get_column_letter(col_c)} ({hdr_txt}): n={len(vals)}, {len(dups)} dup values -> {dups[:15]}")
wb2.close()

# ==============================================================================
# 7. PMC11473147 (JCI 2024) — FigureS13 m+3 PEP == m+3 PYR (6/6 5-dec floats!)
# ==============================================================================
pmcid = "PMC11473147"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Supplemental Figure 13", "Figure S13", "PEP", "pyruvate", "tracing"])
p151 = XLSX_DIR / pmcid / "jci-134-177220-s151.xlsx"
out += dump_openpyxl_rect(p151, "FigureS13", 1, 16, 1, 13, "FigureS13 FULL")

# ==============================================================================
# 8. PMC10866652 (JCI 2024) — fig2 B==D, fig5 X = 0.5*sfig5 Q, sfig4==sfig5!
# ==============================================================================
pmcid = "PMC10866652"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Figure 2", "Figure 5", "Supplemental Figure 4", "Supplemental Figure 5"])
p101 = XLSX_DIR / pmcid / "jci-134-172802-s101.xlsx"
out += dump_openpyxl_rect(p101, "fig2 ", 1, 16, 1, 9, "fig2 top")
out += dump_openpyxl_rect(p101, "fig5", 1, 22, 21, 27, "fig5 cols U..AA")
out += dump_openpyxl_rect(p101, "sfig4", 63, 80, 1, 8, "sfig4 rows 63-80")
out += dump_openpyxl_rect(p101, "sfig5", 29, 46, 1, 18, "sfig5 rows 29-46")

# ==============================================================================
# 9. PMC12843542 (PLoS Biol 2026) — Fig 1 CD8+ == CD8+GZMB+, Fig S1 -17.0000 offset!
# ==============================================================================
pmcid = "PMC12843542"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Fig 1", "Fig 4", "S1", "CD8", "GZMB"])
p7 = XLSX_DIR / pmcid / "pbio.3003603.s007.xlsx"
p8 = XLSX_DIR / pmcid / "pbio.3003603.s008.xlsx"
out += dump_openpyxl_rect(p7, "Figure.1", 23, 33, 1, 24, "Figure.1 rows 23-33 cols A..X")
out += dump_openpyxl_rect(p8, "Figure S1", 1, 10, 1, 42, "Figure S1 rows 1-10")
out += dump_openpyxl_rect(p7, "Figure.4", 16, 23, 1, 40, "Figure.4 rows 16-23")

# ==============================================================================
# 10. PMC12352892 (JCI 2025) — Fig 4 Control/CSDS == Sup Fig 12 EYFP & Fig 9 CSDS+EYFP!
# ==============================================================================
pmcid = "PMC12352892"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Figure 4", "Figure 9", "Supplemental Figure 4", "Supplemental Figure 12"])
p93 = XLSX_DIR / pmcid / "jci-135-188246-s093.xlsx"
out += dump_openpyxl_rect(p93, "Figure 4", 1, 31, 10, 18, "Figure 4 cols J..R")
out += dump_openpyxl_rect(p93, "Figure 9", 1, 16, 1, 9, "Figure 9")
out += dump_openpyxl_rect(p93, "Supplementary Figure 12", 1, 16, 1, 9, "Sup Fig 12")
out += dump_openpyxl_rect(p93, "Supplementary Figure 4 ", 1, 12, 4, 17, "Sup Fig 4")

# ==============================================================================
# 11. PMC13767634 (JCI 2026) — Fig 6, Fig S5L, Fig S6 headers!
# ==============================================================================
pmcid = "PMC13767634"
out += pheader(pmcid)
out += fetch_pmc_legends_ncbi(pmcid, ["Figure 6", "Supplemental Figure 5", "Supplemental Figure 6", "Treg"])
p61 = XLSX_DIR / pmcid / "jci-136-201621-s061.xlsx"
out += dump_openpyxl_rect(p61, "Figure 6", 14, 26, 1, 15, "Figure 6 rows 14-26")
out += dump_openpyxl_rect(p61, "Figure S5", 25, 34, 1, 10, "Figure S5 rows 25-34")
out += dump_openpyxl_rect(p61, "Figure S6", 1, 21, 1, 15, "Figure S6 rows 1-21")

# ==============================================================================
# 12. PMC12777978 (Brief Bioinform 2026) — Table S4 FitHiC -0.01 offset headers!
# ==============================================================================
pmcid = "PMC12777978"
out += pheader(pmcid)
p_bib = XLSX_DIR / pmcid / "table_s4_bbaf704.xlsx"
out += dump_openpyxl_rect(p_bib, "Sheet1", 1, 26, 1, 11, "Table S4 FULL")

# ==============================================================================
# 13. Quick-checks: PMC8809606 (Fig S1 cols L..W + Fig 6 vs S3), PMC10786390 (Fig 3 Col E == Col I!),
#     PMC11361732 (Fig 3D vs S5F), PMC12357400 (Fig 3F/G & 4A/B), PMC9071265 (Fig 1A & 1S1B), PMC11957691
# ==============================================================================
for pmcid, checks in [
    ("PMC8809606", [("pbio.3001522.s011.xlsx", "Figure S1", 18, 32, 11, 24),
                    ("pbio.3001522.s011.xlsx", "Figure 6", 1, 10, 7, 13),
                    ("pbio.3001522.s011.xlsx", "Figure S3", 1, 10, 1, 9)]),
    ("PMC10786390", [("pbio.3002433.s032.xlsx", "Figure 3", 1, 10, 1, 13)]),
    ("PMC11361732", [("pbio.3002615.s021.xlsx", "Figure 3D", 1, 6, 1, 8),
                     ("pbio.3002615.s021.xlsx", "Figure S5F", 1, 6, 1, 5)]),
    ("PMC12357400", [("12915_2025_2352_MOESM5_ESM.xlsx", "Fig. 3F", 1, 6, 1, 6),
                     ("12915_2025_2352_MOESM5_ESM.xlsx", "Fig. 3G", 1, 6, 1, 6),
                     ("12915_2025_2352_MOESM5_ESM.xlsx", "Fig. 4A", 1, 9, 1, 8),
                     ("12915_2025_2352_MOESM5_ESM.xlsx", "Fig. 4B", 1, 9, 1, 8)]),
    ("PMC9071265", [("elife-69219-fig1-data1.xlsx", "Fig.1.A", 1, 16, 1, 8),
                    ("elife-69219-fig1-data1.xlsx", "Fig.1.A", 33, 40, 1, 8),
                    ("elife-69219-fig1-figsupp1-data1.xlsx", "Fig.1S1.B", 55, 62, 1, 6),
                    ("elife-69219-fig1-figsupp1-data1.xlsx", "Fig.1S1.B", 76, 83, 1, 6)]),
    ("PMC11957691", [("jci-135-183559-s082.xlsx", "Figure 1", 1, 8, 1, 25),
                     ("jci-135-183559-s082.xlsx", "Supplemental Figure 3", 1, 8, 1, 7)]),
]:
    out += pheader(pmcid)
    for fn, sh, r1, r2, c1, c2 in checks:
        out += dump_openpyxl_rect(XLSX_DIR / pmcid / fn, sh, r1, r2, c1, c2, f"{sh}")

OUT.write_text("\n".join(out), encoding="utf-8")
print(f"Wrote {len(out)} lines ({OUT.stat().st_size} bytes) to {OUT}", flush=True)

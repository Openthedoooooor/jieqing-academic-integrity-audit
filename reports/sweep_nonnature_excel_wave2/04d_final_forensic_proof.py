#!/usr/bin/env python3
"""Final court-grade forensic proof script for all 10 finalists + PMC10786390 check."""
import json
import re
import sqlite3
import subprocess
import time
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import numpy as np
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2")
XLSX_DIR = BASE / "xlsx"
MANIFEST = json.loads((BASE / "results/harvest_manifest.json").read_text(encoding="utf-8"))
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
OUT = BASE / "results/final_forensic_proof.txt"

def http_get(url, timeout=20):
    res = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", str(timeout), "-A", "Mozilla/5.0 PaperAuditForensics/1.0", url],
        capture_output=True,
    )
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode("utf-8", errors="replace")[:160])
    return res.stdout

out = []

# 1. Retraction Watch exact schema & verification for ALL finalists!
FINALISTS = [
    "PMC10688989", "PMC10760972", "PMC10801921", "PMC10575737",
    "PMC10019680", "PMC12233908", "PMC11473147", "PMC10866652",
    "PMC12352892", "PMC12843542", "PMC10786390",
]
conn = sqlite3.connect(RW_DB)
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [r[0] for r in cur.fetchall()]
out.append(f"=== RETRACTION WATCH VERIFICATION (tables={tables}) ===")
for tbl in tables:
    cur.execute(f"PRAGMA table_info({tbl})")
    cols = [r[1] for r in cur.fetchall()]
    out.append(f"  table {tbl}: cols={cols}")
if "retractions" in tables:
    cur.execute("PRAGMA table_info(retractions)")
    rcols = [r[1] for r in cur.fetchall()]
    doi_col = next((c for c in rcols if "doi" in c.lower() and "orig" in c.lower()), next((c for c in rcols if "doi" in c.lower()), None))
    pmid_col = next((c for c in rcols if "pubmed" in c.lower() and "orig" in c.lower()), next((c for c in rcols if "pmid" in c.lower() or "pubmed" in c.lower()), None))
    for pmcid in FINALISTS:
        m = MANIFEST["papers"][pmcid]
        doi = (m.get("doi") or "").lower().strip()
        pmid = str(m.get("pmid") or "").strip()
        hits = []
        if doi and doi_col:
            cur.execute(f"SELECT * FROM retractions WHERE lower({doi_col})=?", (doi,))
            hits.extend(cur.fetchall())
        if pmid and pmid_col:
            cur.execute(f"SELECT * FROM retractions WHERE CAST({pmid_col} AS TEXT)=?", (pmid,))
            hits.extend(cur.fetchall())
        out.append(f"  {pmcid} (PMID={pmid}, DOI={doi}): RW_hits={len(hits)} {hits[:2]}")
conn.close()

# 2. PMC10688989 — COMPLETE piecewise profile of Fig.6B across ALL 1,956 rows!
out.append("\n=== 2. PMC10688989 (JCI 2023) Fig.6B COMPLETE PIECEWISE DIFF PROFILE ===")
p12 = XLSX_DIR / "PMC10688989" / "jci-133-169365-s012.xlsx"
wb = openpyxl.load_workbook(p12, data_only=True, read_only=True)
ws = wb["Fig.6B"]
rows = []
for r_idx, row in enumerate(ws.iter_rows(min_row=3, min_col=1, max_col=3, values_only=True), start=3):
    x, b, c = row
    if isinstance(b, (int, float)) and isinstance(c, (int, float)):
        rows.append((r_idx, float(x), float(b), float(c), round(float(c) - float(b), 6)))
wb.close()
diff_counts = Counter(r[4] for r in rows)
out.append(f"  Total rows: {len(rows)}; Top 12 exact (C - B) offsets: {diff_counts.most_common(12)}")
# Group into contiguous constant-offset segments (tolerance 2e-6)!
segs = []
cur_start = 0
for i in range(1, len(rows)):
    if abs(rows[i][4] - rows[cur_start][4]) > 2e-6:
        segs.append((rows[cur_start][0], rows[i-1][0], i - cur_start, rows[cur_start][1], rows[i-1][1], rows[cur_start][4]))
        cur_start = i
segs.append((rows[cur_start][0], rows[-1][0], len(rows) - cur_start, rows[cur_start][1], rows[-1][1], rows[cur_start][4]))
big_segs = [s for s in segs if s[2] >= 10]
out.append(f"  Total segments={len(segs)}; Contiguous constant-offset segments of len >= 10:")
for s in big_segs:
    out.append(f"    rows {s[0]:4d}..{s[1]:4d} (n={s[2]:4d}, x={s[3]:.2f}..{s[4]:.2f} mm): exact C - B = {s[5]:+.6f}")
# Also show peak values of B and C across the polysome region (x > 40)
b_arr = np.array([r[2] for r in rows])
c_arr = np.array([r[3] for r in rows])
x_arr = np.array([r[1] for r in rows])
out.append(f"  Rows 1054..1958 (x=41.66..end): min(C-B)={np.min(c_arr[1051:]-b_arr[1051:]):.6f}, max(C-B)={np.max(c_arr[1051:]-b_arr[1051:]):.6f}")
# Print sample every 50 rows from 1050 to 1958
out.append("  Sample every 50 rows from row 1050..1958:")
for r in rows[1047::50]:
    out.append(f"    row={r[0]:4d} x={r[1]:5.2f} | B={r[2]:.6f} C={r[3]:.6f} | C-B={r[4]:+.6f} | C/B={r[3]/r[2] if r[2] else 0:.6f}")
# Check if C in non-constant zone is a shifted/scaled copy of B!
# Cross-correlate C[1100:] against B[1100:]
b_tail = b_arr[1051:]
c_tail = c_arr[1051:]
out.append(f"  Tail (rows 1054..1958, n={len(b_tail)}) Pearson r(B, C) = {np.corrcoef(b_tail, c_tail)[0,1]:.6f}")
# Also check exact row where second constant offset (+0.001299) ends!
for i in range(1051, len(rows)):
    if abs(rows[i][4] - 0.001299) > 2e-6:
        out.append(f"  Second constant offset (+0.001299) runs rows 1054..{rows[i-1][0]} (n={i-1051}, x=41.66..{rows[i-1][1]:.2f})")
        out.append("  Transition around end of +0.001299:")
        for r in rows[max(1051, i-3):min(len(rows), i+8)]:
            out.append(f"    row={r[0]:4d} x={r[1]:5.2f} | B={r[2]:.6f} C={r[3]:.6f} | C-B={r[4]:+.6f}")
        break

# 3. PMC10801921 (PNAS 2024) — Prove Fig 3h ANOVA used the 25 duplicated rows!
out.append("\n=== 3. PMC10801921 (PNAS 2024) Fig 3h ANOVA RECALCULATION WITH vs WITHOUT DUPLICATES ===")
p2 = XLSX_DIR / "PMC10801921" / "pnas.2319335121.sd02.xlsx"
wb2 = openpyxl.load_workbook(p2, data_only=True)
ws3h = wb2["Fig 3h"]
def get_col(ws, c, r1=6, r2=40):
    return [float(ws.cell(r, c).value) for r in range(r1, r2+1) if isinstance(ws.cell(r, c).value, (int, float))]

colA = get_col(ws3h, 1) # 0 nM Col
colB = get_col(ws3h, 2) # 0 nM ARR1-ovx-7 (has 8 dups at end rows 28..35)
colF = get_col(ws3h, 6) # 0 nM ARR1R294Aovx-9 (has 5 dups at end rows 26..30)
colI = get_col(ws3h, 9) # 10 nM Col
colJ = get_col(ws3h, 10) # 10 nM ARR1-ovx-7 (has 12 dups at end rows 19..30)

out.append(f"  0 nM Col (n={len(colA)}): mean={np.mean(colA):.6f}")
out.append(f"  0 nM ARR1-ovx-7 ALL (n={len(colB)}): mean={np.mean(colB):.6f} | MeanDiff(Col-B)={np.mean(colA)-np.mean(colB):.4f} (Published Table: 0.4982)")
out.append(f"  0 nM ARR1-ovx-7 DEDUP (n={len(colB)-8}, rows 6..27): mean={np.mean(colB[:-8]):.6f} | MeanDiff(Col-B_dedup)={np.mean(colA)-np.mean(colB[:-8]):.4f}")
out.append(f"  0 nM ARR1R294Aovx-9 ALL (n={len(colF)}): mean={np.mean(colF):.6f} | MeanDiff(Col-F)={np.mean(colA)-np.mean(colF):.4f} (Published Table: 1.572)")
out.append(f"  0 nM ARR1R294Aovx-9 DEDUP (n={len(colF)-5}, rows 6..25): mean={np.mean(colF[:-5]):.6f} | MeanDiff(Col-F_dedup)={np.mean(colA)-np.mean(colF[:-5]):.4f}")
out.append(f"  0 nM MeanDiff(B - F) ALL={np.mean(colB)-np.mean(colF):.4f} (Published: 1.074, p=0.0314*) vs DEDUP={np.mean(colB[:-8])-np.mean(colF[:-5]):.4f}")
out.append(f"  10 nM Col (n={len(colI)}): mean={np.mean(colI):.6f}")
out.append(f"  10 nM ARR1-ovx-7 ALL (n={len(colJ)}): mean={np.mean(colJ):.6f} | MeanDiff(Col-J)={np.mean(colI)-np.mean(colJ):.4f} (Published Table: -0.3645)")
out.append(f"  10 nM ARR1-ovx-7 DEDUP (n={len(colJ)-12}, rows 6..18): mean={np.mean(colJ[:-12]):.6f} | MeanDiff(Col-J_dedup)={np.mean(colI)-np.mean(colJ[:-12]):.4f}")
# Also check exact raw XML strings for B, F, J dups + check ALL other sheets of sd02 for intra-column dups!
out.append("  Scanning ALL sheets of pnas.2319335121.sd02.xlsx for intra-column exact >=4-dec duplications:")
for sname in wb2.sheetnames:
    ws = wb2[sname]
    for c in range(1, ws.max_column + 1):
        vals = []
        for r in range(1, min(ws.max_row + 1, 60)):
            v = ws.cell(r, c).value
            if isinstance(v, float) and abs(v - round(v, 2)) > 1e-5:
                vals.append((r, round(v, 6)))
        cnt = Counter(v for _, v in vals)
        dups = [(v, n) for v, n in cnt.items() if n >= 2]
        if len(dups) >= 3:
            out.append(f"    Sheet={sname} Col={openpyxl.utils.get_column_letter(c)}: {len(dups)} duplicated >=3-dec floats! sample={dups[:6]}")
wb2.close()

# 4. PMC12233908 (PLoS Biol 2025, Zhang J) — Full Fig 3 headers around G55:G63!
out.append("\n=== 4. PMC12233908 (PLoS Biol 2025) Fig 3 FULL BLOCK around G55:G63 ===")
p9 = XLSX_DIR / "PMC12233908" / "pbio.3003259.s009.xlsx"
wb9 = openpyxl.load_workbook(p9, data_only=True)
ws3 = wb9["Fig 3"]
for r in range(32, 65):
    vals = [ws3.cell(r, c).value for c in range(1, 12)]
    if any(v is not None for v in vals):
        out.append(f"  R{r:2d}: " + " | ".join("" if v is None else str(v)[:30] for v in vals))
wb9.close()

# 5. PMC10866652 (JCI 2024) — Full Fig 2B cols A..T & Fig 5 headers cols S..AF!
out.append("\n=== 5. PMC10866652 (JCI 2024) FULL Fig 2B & Fig 5 headers ===")
p101 = XLSX_DIR / "PMC10866652" / "jci-134-172802-s101.xlsx"
wb101 = openpyxl.load_workbook(p101, data_only=True)
ws2 = wb101["fig2 "]
out.append("  --- fig2 B (R1:14, C1:20) ---")
for r in range(1, 15):
    vals = [ws2.cell(r, c).value for c in range(1, 21)]
    if any(v is not None for v in vals):
        out.append(f"  R{r:2d}: " + " | ".join("" if v is None else (f"{v:.6g}" if isinstance(v, float) else str(v)[:16]) for v in vals))
ws5 = wb101["fig5"]
out.append("  --- fig5 headers (R1:10, C15:32) ---")
for r in range(1, 11):
    vals = [f"{openpyxl.utils.get_column_letter(c)}={ws5.cell(r, c).value}" for c in range(15, 33) if ws5.cell(r, c).value is not None]
    if vals:
        out.append(f"  R{r:2d}: " + " | ".join(vals))
wb101.close()

# 6. PMC12843542 (PLoS Biol 2026) — Check ALL regions in Figure.1 rows 24-32 for CD8+GZMB+ >= CD8+!
out.append("\n=== 6. PMC12843542 (PLoS Biol 2026) Figure.1 ALL REGIONS CD8+ vs CD8+GZMB+ ===")
p7 = XLSX_DIR / "PMC12843542" / "pbio.3003603.s007.xlsx"
wb7 = openpyxl.load_workbook(p7, data_only=True)
ws1 = wb7["Figure.1"]
eq_regs, gt_regs, tot_regs = [], [], 0
for c in range(4, ws1.max_column + 1):
    reg = ws1.cell(24, c).value
    cd8 = ws1.cell(27, c).value
    gzmb = ws1.cell(28, c).value
    if reg is None or not isinstance(cd8, (int, float)) or not isinstance(gzmb, (int, float)):
        continue
    tot_regs += 1
    if gzmb > cd8:
        gt_regs.append((openpyxl.utils.get_column_letter(c), str(reg), cd8, gzmb))
    elif gzmb == cd8 and cd8 > 0:
        eq_regs.append((openpyxl.utils.get_column_letter(c), str(reg), cd8, gzmb))
wb7.close()
out.append(f"  Total tumor regions={tot_regs} | IMPOSSIBLE (CD8+GZMB+ > CD8+): {len(gt_regs)} -> {gt_regs}")
out.append(f"  EXACT EQUAL (CD8+GZMB+ == CD8+ > 0): {len(eq_regs)} -> {eq_regs}")

# 7. PMC10786390 (PLoS Biol 2023) — Check Figure 3 rows 60-79 headers for Col E == Col I!
out.append("\n=== 7. PMC10786390 (PLoS Biol 2023) Figure 3 rows 55-82 headers ===")
p32 = XLSX_DIR / "PMC10786390" / "pbio.3002433.s032.xlsx"
wb32 = openpyxl.load_workbook(p32, data_only=True, read_only=True)
ws32 = wb32["Figure 3"]
for r_idx, row in enumerate(ws32.iter_rows(min_row=1, max_row=82, min_col=1, max_col=13, values_only=True), start=1):
    if r_idx < 15 or any(isinstance(v, str) for v in row if v is not None):
        if r_idx >= 12:
            out.append(f"  R{r_idx:2d}: " + " | ".join("" if v is None else str(v)[:24] for v in row))
wb32.close()

# 8. PMC10575737 (JCI 2023) — Check ALL sheets of s048.xlsx for cross-sheet identical-tail / near-duplicate rows!
out.append("\n=== 8. PMC10575737 (JCI 2023) Figure 8 & Figure 9 exact raw XML + cross-sheet check ===")
p48 = XLSX_DIR / "PMC10575737" / "jci-133-168888-s048.xlsx"
wb48 = openpyxl.load_workbook(p48, data_only=True)
out.append(f"  Sheets in s048: {wb48.sheetnames}")
# Also dump Figure 8 rows 19-35 and Figure 9 rows 20-35!
for sn, r1, r2 in [("Figure 8", 19, 36), ("Figure 9", 20, 36)]:
    ws = wb48[sn]
    out.append(f"  --- {sn} R{r1}:{r2} ---")
    for r in range(r1, r2+1):
        vals = [ws.cell(r, c).value for c in range(1, 15)]
        if any(v is not None for v in vals):
            out.append(f"  R{r:2d}: " + " | ".join("" if v is None else str(v)[:20] for v in vals))
wb48.close()

# 9. Fetch targeted PMC full-text paragraphs for PMC10760972 (Fig 7E/S7H), PMC10019680 (Fig 1t/2o),
#    PMC12352892 (Fig 4/9/S4/S12), PMC10866652 (Fig 2/5/S4/S5), PMC11473147 (Fig S13)
out.append("\n=== 9. PMC FULL-TEXT CONTEXT EXTRACTION FOR KEY FINALISTS ===")
for pmcid, terms in [
    ("PMC10760972", ["7E", "S7H", "Supplemental Figure 7", "5 μM", "1 μM"]),
    ("PMC10019680", ["1t", "2o", "2n", "Activity", "AAV-CAG-Cre"]),
    ("PMC12352892", ["Figure 4I", "Figure 9C", "Supplemental Figure 12", "Supplemental Figure 4"]),
    ("PMC10866652", ["Supplemental Figure 4", "Supplemental Figure 5", "S4I", "S5G", "Figure 2B", "OE-Syn2a"]),
    ("PMC11473147", ["Supplemental Figure 13", "S13B", "PEP", "pyruvate"]),
]:
    out.append(f"\n  --- PMC XML excerpts for {pmcid} ---")
    try:
        num_id = pmcid.replace("PMC", "")
        content = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num_id}&retmode=xml", timeout=20)
        time.sleep(0.45)
        root = ET.fromstring(content)
        hits = []
        for el in root.findall(".//p") + root.findall(".//caption"):
            txt = " ".join("".join(el.itertext()).split())
            for t in terms:
                if t.lower() in txt.lower():
                    idx = txt.lower().find(t.lower())
                    snip = txt[max(0, idx - 120):min(len(txt), idx + 280)]
                    hits.append(f"    [{t}] ...{snip}...")
                    break
        for h in hits[:10]:
            out.append(h)
    except Exception as e:
        out.append(f"    [err: {e}]")

OUT.write_text("\n".join(out), encoding="utf-8")
print(f"Wrote {len(out)} lines ({OUT.stat().st_size} bytes) to {OUT}", flush=True)

#!/usr/bin/env python3
"""
Step 5f: Ultra-fast (<5s) final lock script:
1) True Retraction Watch check across ALL tables of retraction_watch.sqlite for every finalist.
2) Exact author-linked affiliations (filtering out eLife editor <aff> tags!).
3) Full untruncated captions for 7 specific figures (cached locally in pmc_xml_finalists!).
4) Full Y93A vs R110A rows (PMC13372822), deduplicated p-val (PMC13649261),
   PMC13661043 sheet check, and PMC12700454 (Arm 1C Control) Fig Qa/Qb/Qc Rep1 vs Rep2 check!
"""
import os, glob, json, sqlite3, re
import xml.etree.ElementTree as ET
from collections import Counter
import openpyxl
from openpyxl.utils import get_column_letter
import scipy.stats as stats

BASE = "/home/auditor/10T3/paper_audit/cluster_C110_elife_embo_w4_ge_yang"
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
OUT = os.path.join(BASE, "results", "step5f_final_lock.txt")

out = []

# 1. Inspect ALL tables in RW_DB and build true RW lookup
conn = sqlite3.connect(RW_DB)
tbls = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
out.append(f"RW_DB tables: {tbls}")
rw_tbl = next((t for t in tbls if t != "metadata"), tbls[0])
rw_cols = [r[1] for r in conn.execute(f"PRAGMA table_info({rw_tbl})").fetchall()]
cnt_rw = conn.execute(f"SELECT count(*) FROM {rw_tbl}").fetchone()[0]
out.append(f"Using RW table '{rw_tbl}' ({cnt_rw} rows), cols={rw_cols}")

doi_col = next((c for c in rw_cols if "doi" in c.lower() and "orig" in c.lower()), next((c for c in rw_cols if "doi" in c.lower()), None))
pmid_col = next((c for c in rw_cols if "pmid" in c.lower() or "pubmed" in c.lower()), None)
nat_col = next((c for c in rw_cols if "nature" in c.lower()), None)
rsn_col = next((c for c in rw_cols if "reason" in c.lower()), None)

def check_rw(doi, pmid):
    hits = []
    if doi and doi_col:
        for r in conn.execute(f"SELECT {doi_col}, {nat_col or 'rowid'}, {rsn_col or 'rowid'} FROM {rw_tbl} WHERE lower({doi_col})=?", (doi.lower().strip(),)):
            hits.append(r)
    if pmid and str(pmid).isdigit() and pmid_col:
        for r in conn.execute(f"SELECT {pmid_col}, {nat_col or 'rowid'}, {rsn_col or 'rowid'} FROM {rw_tbl} WHERE cast({pmid_col} as text)=?", (str(pmid),)):
            if r not in hits: hits.append(r)
    return hits

def read_xml(pid):
    for p in [
        os.path.join(BASE, "results", "pmc_xml_finalists", f"{pid}.xml"),
        *glob.glob(os.path.join(BASE, "pmc_xml_arm2", "*", f"{pid}.xml")),
    ]:
        if os.path.exists(p):
            return open(p, encoding="utf-8", errors="replace").read()
    return None

def parse_author_affs(pid):
    xml = read_xml(pid)
    if not xml: return None
    root = ET.fromstring(xml)
    aff_by_id = {}
    for af in root.findall(".//article-meta//aff"):
        aid = af.attrib.get("id", "")
        txt = " ".join("".join(af.itertext()).split())
        aff_by_id[aid] = txt
    authors = []
    doi, pmid, journal, year, title = "", "", "", "", ""
    t_el = root.find(".//article-meta/title-group/article-title")
    if t_el is not None: title = " ".join("".join(t_el.itertext()).split())
    j_el = root.find(".//journal-meta/journal-title-group/journal-title")
    if j_el is not None: journal = " ".join("".join(j_el.itertext()).split())
    for aid in root.findall(".//article-meta/article-id"):
        if aid.attrib.get("pub-id-type") == "doi": doi = (aid.text or "").strip()
        if aid.attrib.get("pub-id-type") == "pmid": pmid = (aid.text or "").strip()
    for pd in root.findall(".//article-meta/pub-date"):
        y = pd.find("year")
        if y is not None and y.text: year = y.text.strip(); break
    for c in root.findall(".//article-meta/contrib-group/contrib[@contrib-type='author']"):
        gn = c.findtext("name/given-names") or ""; sn = c.findtext("name/surname") or ""
        name = f"{gn} {sn}".strip()
        if not name: continue
        is_corr = (c.attrib.get("corresp") == "yes") or any(x.attrib.get("ref-type") == "corresp" for x in c.findall("xref"))
        aids = [x.attrib.get("rid") for x in c.findall("xref[@ref-type='aff']")]
        c_affs = [aff_by_id.get(a, a) for a in aids]
        authors.append({"name": name, "corr": is_corr, "affs": c_affs})
    return {"title": title, "journal": journal, "year": year, "doi": doi, "pmid": pmid, "authors": authors, "root": root}

# 2. Check ALL candidate finalists: RW + exact senior author & TRUE author affiliation!
finalists = [
    ("Arm2_H1_BaoxueGe", "PMC12623739", "10.1038/s41467-025-65012-7", "41249793"),
    ("Arm2_H1_BaoxueGe", "PMC11222154", "10.1038/s41564-024-01701-1", "38806671"),
    ("Arm2_H3_ChengLu", "PMC11849186", "10.1186/s12915-025-02164-4", "39988660"),
    ("Arm2_H3_ChengLu", "PMC6668852", "10.1371/journal.ppat.1007942", "31323076"),
    ("Arm2_H4_BinLi", "PMC13778252", "10.1038/s42003-026-10730-x", "43045736"),
    ("Arm2_H4_BinLi", "PMC11735098", "10.1172/JCI180679", "39509336"),
    ("Arm1B_EMBO", "PMC13219678", "10.1038/s44319-026-00759-8", "41957187"),
    ("Arm1B_EMBO", "PMC13372822", "10.1038/s44318-026-00823-y", "42236546"),
    ("Arm1B_EMBO", "PMC13694719", "10.1038/s44319-026-00912-3", "42649273"),
    ("Arm1A_eLife", "PMC13707378", "10.7554/eLife.110514", "42932220"),
    ("Arm1A_eLife", "PMC12638048", "10.7554/eLife.101799", "41268902"),
    ("Arm1A_eLife", "PMC13167112", "10.7554/eLife.109297", "42116725"),
    ("Arm1A_eLife", "PMC13412320", "10.7554/eLife.109174", "42517344"),
    ("Arm1A_eLife", "PMC13649261", "10.7554/eLife.92608", "42848434"),
    ("Arm1A_eLife", "PMC13485305", "10.7554/eLife.99623", "42610232"),
    ("Arm1A_eLife", "PMC12726828", "10.7554/eLife.106184", "41431871"),
    ("Arm1A_eLife", "PMC13784772", "10.7554/eLife.101719", "43055340"),
    ("Arm1A_eLife", "PMC12726830", "10.7554/eLife.102874", "41432054"),
    ("Arm1A_eLife", "PMC13592816", "10.7554/eLife.110703", "42765984"),
    ("Arm1A_eLife", "PMC13585425", "10.7554/eLife.111251", "42752358"),
    ("Arm1A_eLife", "PMC12959881", "10.7554/eLife.108237", "41697238"),
    ("Arm1C_IntlCtrl_JCI", "PMC13367976", "10.1172/JCI197094", "42454498"),
    ("Arm1C_IntlCtrl_PLOSB", "PMC12700454", "10.1371/journal.pbio.3003521", "41385520"),
    ("Arm1C_IntlCtrl_JCI", "PMC13367961", "10.1172/JCI200628", "42084919"),
]
out.append("\n=== TRUE RW STATUS + AUTHOR-LINKED AFFILIATIONS ===")
parsed = {}
for grp, pid, doi, pmid in finalists:
    rw = check_rw(doi, pmid)
    info = parse_author_affs(pid)
    parsed[pid] = info
    if info:
        last = info["authors"][-1] if info["authors"] else {}
        corrs = [a["name"] for a in info["authors"] if a["corr"]]
        last_aff = "; ".join(last.get("affs", []))[:220]
        first = info["authors"][0]["name"] if info["authors"] else ""
        out.append(f"[{grp}] {pid} | RW={rw} | {info['journal']} ({info['year']}) | 1st={first} | Last={last.get('name')} | Corr={corrs}")
        out.append(f"   LastAff: {last_aff}")
    else:
        out.append(f"[{grp}] {pid} | RW={rw} | NO_XML")

# 3. Full untruncated specific figure captions!
out.append("\n=== FULL UNTRUNCATED CAPTIONS ===")
def dump_fig_cap(pid, label_sub):
    info = parsed.get(pid)
    if not info: return
    for fig in info["root"].findall(".//fig"):
        lbl = " ".join("".join(fig.find("label").itertext()).split()) if fig.find("label") is not None else ""
        if label_sub.lower() in lbl.lower():
            cap = " ".join("".join(fig.find("caption").itertext()).split()) if fig.find("caption") is not None else ""
            out.append(f"[{pid}] {lbl}: {cap}")

dump_fig_cap("PMC13592816", "Figure 2.")
dump_fig_cap("PMC13167112", "Figure 4—figure supplement 1")
dump_fig_cap("PMC13585425", "Figure 7")
dump_fig_cap("PMC13585425", "supplement 11")
dump_fig_cap("PMC13585425", "S11")
dump_fig_cap("PMC13367961", "Figure 4")
dump_fig_cap("PMC13367976", "Figure 1")
dump_fig_cap("PMC13707378", "Figure 4.")
dump_fig_cap("PMC12959881", "Figure 2.")
dump_fig_cap("PMC12959881", "Figure 5.")

# 4. PMC13372822 (H Eric Xu EMBO J 2026) FULL Y93A vs R110A rows!
out.append("\n=== PMC13372822 Fig 3H Y93A (W:Y) vs R110A (AC:AE) FULL ROWS ===")
p3h = glob.glob(os.path.join(BASE, "xlsx_arm1_embo", "*", "PMC13372822", "**", "*Fig._3H*xlsx"), recursive=True)
if p3h:
    wb = openpyxl.load_workbook(p3h[0], data_only=True)
    ws = wb["Sheet1"]
    for r in range(22, 42):
        wy = [ws.cell(r, c).value for c in [23, 24, 25]]
        ac = [ws.cell(r, c).value for c in [29, 30, 31]]
        if any(x is not None for x in wy + ac):
            out.append(f"  R{r:2d} | A={ws.cell(r,1).value} | B={ws.cell(r,2).value} | Y93A(W:Y)={wy} | R110A(AC:AE)={ac} | EQ={wy==ac}")
    # Also scan ALL 3-col mutant blocks across the 132 columns in R23..R35!
    out.append("  -- All mutant headers in R23 across 132 cols: --")
    out.append("  " + str([(get_column_letter(c), ws.cell(23, c).value) for c in range(1, ws.max_column+1) if ws.cell(23, c).value]))

# 5. PMC13649261 (Luoying Zhang HUST eLife 2026) deduplicated 4H p-value & full dup audit!
out.append("\n=== PMC13649261 4H DEDUPLICATED P-VALUE CHECK ===")
p4h = glob.glob(os.path.join(BASE, "xlsx_arm1_elife", "*", "PMC13649261", "**", "*fig4-data1*xlsx"), recursive=True)
if p4h:
    wb = openpyxl.load_workbook(p4h[0], data_only=True)
    ws = wb["4H"]
    f_all = [ws.cell(r, 6).value for r in range(3, 49) if isinstance(ws.cell(r, 6).value, (int, float))]
    g_all = [ws.cell(r, 7).value for r in range(3, 49) if isinstance(ws.cell(r, 7).value, (int, float))]
    # Remove duplicated second copy: F9:F14 (6 vals) and G12:G20 (8 vals)
    f_dedup = [ws.cell(r, 6).value for r in range(3, 49) if r not in range(9, 15) and isinstance(ws.cell(r, 6).value, (int, float))]
    g_dedup = [ws.cell(r, 7).value for r in range(3, 49) if r not in range(12, 21) and isinstance(ws.cell(r, 7).value, (int, float))]
    t_orig, p_orig = stats.ttest_ind(f_all, g_all, equal_var=False)
    t_dedup, p_dedup = stats.ttest_ind(f_dedup, g_dedup, equal_var=False)
    out.append(f"  Original F(n={len(f_all)}) vs G(n={len(g_all)}): Welch t={t_orig:.4f}, p={p_orig:.6f}")
    out.append(f"  Deduped  F(n={len(f_dedup)}) vs G(n={len(g_dedup)}): Welch t={t_dedup:.4f}, p={p_dedup:.6f}")

# 6. PMC13661043 quick check
out.append("\n=== PMC13661043 QUICK CHECK ===")
p66 = glob.glob(os.path.join(BASE, "xlsx_arm1_elife", "*", "PMC13661043", "**", "*.xlsx"), recursive=True)
if p66:
    wb = openpyxl.load_workbook(p66[0], data_only=True)
    out.append(f"  Sheets: {wb.sheetnames}")

# 7. PMC12700454 (Harvard David Z. Rudner PLOS Biol 2025, Arm 1C Control): ALL 3 growth-curve sheets Fig Qa, Qb, Qc (Rep1 vs Rep2)!
out.append("\n=== PMC12700454 (HARVARD CONTROL) Fig Qa / Qb / Qc FULL REPLICATE DIFF ANALYSIS ===")
ps1 = glob.glob(os.path.join(BASE, "xlsx_arm1_intl_ctrl", "*", "PMC12700454", "**", "*s001*xlsx"), recursive=True)
if ps1:
    wb = openpyxl.load_workbook(ps1[0], data_only=True)
    for sn in ["Fig Qa", "Fig Qb", "Fig Qc"]:
        if sn not in wb.sheetnames: continue
        ws = wb[sn]
        out.append(f"  --- Sheet '{sn}' ({ws.max_row}x{ws.max_column}) ---")
        # Find all 'technical replicates' columns
        tech_starts = []
        for c in range(1, ws.max_column+1):
            v5 = str(ws.cell(5, c).value or "").lower()
            if "technical" in v5:
                rep_lbl = ""
                for cc in range(c, 0, -1):
                    if ws.cell(2, cc).value: rep_lbl = str(ws.cell(2, cc).value); break
                strain = ""
                for cc in range(c, 0, -1):
                    if ws.cell(3, cc).value: strain = str(ws.cell(3, cc).value); break
                trt = str(ws.cell(4, c).value or "")
                tech_starts.append((c, f"{rep_lbl} | {strain} | {trt}"))
        for c0, lbl in tech_starts:
            # Check pairs (c0, c0+1) and (c0+1, c0+2)
            for dc1, dc2, pname in [(0, 1, "T1-T2"), (1, 2, "T2-T3")]:
                ca, cb = c0+dc1, c0+dc2
                diffs = []
                runs = []
                cur_d, cur_len, cur_s = None, 0, None
                for r in range(6, ws.max_row+1):
                    va, vb = ws.cell(r, ca).value, ws.cell(r, cb).value
                    if isinstance(va, (int, float)) and isinstance(vb, (int, float)):
                        d = round(vb - va, 5)
                        diffs.append(d)
                        if d == cur_d: cur_len += 1
                        else:
                            if cur_len >= 6: runs.append((cur_s, r-1, cur_len, cur_d))
                            cur_d, cur_len, cur_s = d, 1, r
                if cur_len >= 6: runs.append((cur_s, ws.max_row, cur_len, cur_d))
                if not diffs: continue
                in_runs = sum(x[2] for x in runs)
                max_run = max((x[2] for x in runs), default=0)
                if max_run >= 6 or "WT" in lbl:
                    out.append(f"    {lbl} [{pname} {get_column_letter(ca)}-{get_column_letter(cb)}] n={len(diffs)} | max_run={max_run} | pts_in_runs>=6={in_runs}/{len(diffs)} ({in_runs/len(diffs)*100:.1f}%) | runs={runs[:5]}")

open(OUT, "w", encoding="utf-8").write("\n".join(out))
print(f"DONE! {len(out)} lines ({os.path.getsize(OUT)} bytes)")

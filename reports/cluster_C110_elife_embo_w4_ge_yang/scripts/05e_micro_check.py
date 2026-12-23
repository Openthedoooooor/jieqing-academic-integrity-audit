#!/usr/bin/env python3
"""
Step 5e: Final microscopic verification of all ~16 remaining nuances, full sub-headers,
PMC XML captions/authors/affiliations, exact Retraction Watch DB lookup, and
PMC12700454 (Arm 1C Control) deep plate-reader vs piecewise-offset forensic check.
"""
import os, sys, json, re, glob, time, sqlite3, urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
import openpyxl
from openpyxl.utils import get_column_letter

BASE = "/home/auditor/10T3/paper_audit/cluster_C110_elife_embo_w4_ge_yang"
OUT_TXT = os.path.join(BASE, "results", "step5e_micro_check.txt")

# Exact Retraction Watch SQLite path on R2
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
if not os.path.exists(RW_DB):
    RW_DB = None

rw_conn = sqlite3.connect(RW_DB) if RW_DB else None
rw_tbl, rw_cols = None, set()
if rw_conn:
    tbls = [r[0] for r in rw_conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    if tbls:
        rw_tbl = tbls[0]
        rw_cols = {r[1] for r in rw_conn.execute(f"PRAGMA table_info({rw_tbl})").fetchall()}

def check_rw(doi, pmid):
    if not rw_conn or not rw_tbl:
        return "NO_DB"
    cur = rw_conn.cursor()
    doi_col = next((c for c in ["OriginalPaperDOI", "original_paper_doi", "doi", "DOI"] if c in rw_cols), None)
    pmid_col = next((c for c in ["OriginalPaperPubMedID", "original_paper_pubmed_id", "pmid", "PMID"] if c in rw_cols), None)
    id_col = next((c for c in ["RecordID", "record_id", "id"] if c in rw_cols), "rowid")
    nat_col = next((c for c in ["RetractionNature", "retraction_nature", "nature"] if c in rw_cols), "''")
    rsn_col = next((c for c in ["Reason", "reason"] if c in rw_cols), "''")
    hits = []
    if doi and doi_col:
        for r in cur.execute(f"SELECT {id_col},{nat_col},{rsn_col} FROM {rw_tbl} WHERE lower({doi_col})=?", (doi.lower().strip(),)):
            hits.append(r)
    if pmid and str(pmid).isdigit() and pmid_col:
        for r in cur.execute(f"SELECT {id_col},{nat_col},{rsn_col} FROM {rw_tbl} WHERE {pmid_col}=?", (str(pmid),)):
            if not any(h[0] == r[0] for h in hits):
                hits.append(r)
    return hits

class _Cell:
    __slots__ = ("value",)
    def __init__(self, v): self.value = v
class _MemSheet:
    def __init__(self, rows):
        self._rows = rows
        self.max_row = len(rows)
        self.max_column = max((len(r) for r in rows), default=0)
    def cell(self, r, c):
        if 1 <= r <= len(self._rows) and 1 <= c <= len(self._rows[r-1]):
            return _Cell(self._rows[r-1][c-1])
        return _Cell(None)
class _MemWB:
    def __init__(self, path, data_only):
        wb = openpyxl.load_workbook(path, data_only=data_only, read_only=True)
        self.sheetnames = list(wb.sheetnames)
        self._sheets = {sn: _MemSheet([list(row) for row in wb[sn].iter_rows(values_only=True)]) for sn in self.sheetnames}
        wb.close()
    def __getitem__(self, sn): return self._sheets[sn]

def open_pair(path):
    try:
        return openpyxl.load_workbook(path, data_only=True), openpyxl.load_workbook(path, data_only=False)
    except Exception:
        return _MemWB(path, True), _MemWB(path, False)

def find_paper_dir(pid):
    for root in ["xlsx_arm2_hubs", "xlsx_arm1_embo", "xlsx_arm1_elife", "xlsx_arm1_intl_ctrl"]:
        p = os.path.join(BASE, root)
        if not os.path.isdir(p): continue
        for sub in os.listdir(p):
            cand = os.path.join(p, sub, pid)
            if os.path.isdir(cand): return cand
        cand2 = os.path.join(p, pid)
        if os.path.isdir(cand2): return cand2
    return None

def list_xlsx(pid):
    pdir = find_paper_dir(pid)
    if not pdir: return []
    out = []
    for r, ds, fs in os.walk(pdir):
        for f in sorted(fs):
            if f.lower().endswith(".xlsx"):
                out.append(os.path.join(r, f))
    return out

def find_xlsx(pid, substr):
    ms = [x for x in list_xlsx(pid) if substr.lower() in os.path.basename(x).lower()]
    ms.sort(key=lambda x: (len(os.path.basename(x)), x))
    return ms[0] if ms else None

def fmt(v, f):
    if v is None and f is None: return ""
    sv = f"{v:.10g}" if isinstance(v, float) else (str(v) if v is not None else "None")
    if isinstance(f, str) and f.startswith("="): return f"{sv}[F:{f}]"
    return sv

def dump(wb_v, wb_f, sn, r1, r2, c1, c2, out, maxlen=55):
    ws_v, ws_f = wb_v[sn], wb_f[sn]
    r2 = min(r2, ws_v.max_row); c2 = min(c2, ws_v.max_column)
    out.append(f"  -- '{sn}' ({ws_v.max_row}x{ws_v.max_column}) R{r1}..R{r2} {get_column_letter(c1)}..{get_column_letter(c2)} --")
    out.append("  Row | " + " | ".join(get_column_letter(c) for c in range(c1, c2+1)))
    for r in range(r1, r2+1):
        vals = []
        anyv = False
        for c in range(c1, c2+1):
            s = fmt(ws_v.cell(r, c).value, ws_f.cell(r, c).value)
            if s: anyv = True
            if len(s) > maxlen: s = s[:maxlen-3] + "..."
            vals.append(s)
        if anyv:
            out.append(f"  R{r:<4d}| " + " | ".join(vals))

def fetch_pmc_xml(pmcid):
    for hit in glob.glob(os.path.join(BASE, "pmc_xml_arm2", "*", f"{pmcid}.xml")):
        return open(hit, encoding="utf-8", errors="replace").read()
    cdir = os.path.join(BASE, "results", "pmc_xml_finalists")
    os.makedirs(cdir, exist_ok=True)
    cp = os.path.join(cdir, f"{pmcid}.xml")
    if os.path.exists(cp) and os.path.getsize(cp) > 1000:
        return open(cp, encoding="utf-8", errors="replace").read()
    num = pmcid.replace("PMC", "")
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "C110PaperAudit/1.0"})
        with urllib.request.urlopen(req, timeout=25) as resp:
            txt = resp.read().decode("utf-8", errors="replace")
        if len(txt) > 1000:
            open(cp, "w", encoding="utf-8").write(txt)
        time.sleep(0.45)
        return txt
    except Exception as e:
        return f"FETCH_ERR:{e}"

def fetch_pubmed_meta(pmid):
    """Fallback to PubMed efetch for clean authors + affiliations + DOI when PMC XML is absent or embargoed."""
    cdir = os.path.join(BASE, "results", "pubmed_xml_finalists")
    os.makedirs(cdir, exist_ok=True)
    cp = os.path.join(cdir, f"PMID_{pmid}.xml")
    if os.path.exists(cp) and os.path.getsize(cp) > 500:
        txt = open(cp, encoding="utf-8", errors="replace").read()
    else:
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "C110PaperAudit/1.0"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                txt = resp.read().decode("utf-8", errors="replace")
            if len(txt) > 500: open(cp, "w", encoding="utf-8").write(txt)
            time.sleep(0.4)
        except Exception as e:
            return {"err": str(e)}
    try:
        root = ET.fromstring(txt)
    except Exception as e:
        return {"err": str(e)}
    auths, affs = [], []
    for au in root.findall(".//AuthorList/Author"):
        ln = au.findtext("LastName") or ""
        fn = au.findtext("ForeName") or ""
        if ln or fn: auths.append(f"{fn} {ln}".strip())
        for af in au.findall("AffiliationInfo/Affiliation"):
            if af.text and af.text not in affs:
                affs.append(af.text.strip())
    doi = ""
    for aid in root.findall(".//ArticleIdList/ArticleId"):
        if aid.attrib.get("IdType") == "doi": doi = (aid.text or "").strip()
    return {"authors": auths, "last_aff": affs[-1] if affs else "", "all_affs_tail": affs[-3:], "doi": doi}

def pmc_info(pmcid, pmid, fig_kws, out):
    xml = fetch_pmc_xml(pmcid)
    authors, affs, doi, caps = [], [], "", []
    if xml and not xml.startswith("FETCH_ERR"):
        try:
            root = ET.fromstring(xml)
            for aid in root.findall(".//article-meta/article-id"):
                if aid.attrib.get("pub-id-type") == "doi": doi = (aid.text or "").strip()
                if aid.attrib.get("pub-id-type") == "pmid" and not pmid: pmid = (aid.text or "").strip()
            for c in root.findall(".//article-meta/contrib-group/contrib[@contrib-type='author']"):
                gn = c.findtext("name/given-names") or ""; sn = c.findtext("name/surname") or ""
                if sn or gn: authors.append(f"{gn} {sn}".strip())
            for af in root.findall(".//article-meta//aff"):
                t = " ".join("".join(af.itertext()).split())
                if t: affs.append(t)
            for tag in ["fig", "supplementary-material", "table-wrap"]:
                for el in root.findall(f".//{tag}"):
                    lbl = " ".join("".join(el.find("label").itertext()).split()) if el.find("label") is not None else ""
                    cap = " ".join("".join(el.find("caption").itertext()).split()) if el.find("caption") is not None else ""
                    full = f"[{tag}] {lbl}: {cap}"
                    if fig_kws and any(k.lower() in full.lower() for k in fig_kws):
                        caps.append(full[:800])
        except Exception as e:
            out.append(f"  PMC_PARSE_WARN: {e}")
    if not authors and pmid:
        pm = fetch_pubmed_meta(pmid)
        authors = pm.get("authors", [])
        affs = pm.get("all_affs_tail", [])
        if not doi: doi = pm.get("doi", "")
    rw = check_rw(doi, pmid)
    a_str = ", ".join(authors) if len(authors) <= 8 else ", ".join(authors[:3]) + f" ... ({len(authors)}) ... " + ", ".join(authors[-3:])
    out.append(f"  META: DOI={doi} | PMID={pmid} | RW={rw}")
    out.append(f"  AUTHORS: {a_str}")
    if affs:
        out.append(f"  AFFS(tail): {' || '.join(a[:180] for a in affs[-2:])}")
    for c in caps[:5]:
        out.append(f"  CAPTION: {c}")

out = [f"RW_DB={RW_DB} | tbl={rw_tbl} | cols={sorted(rw_cols)}"]

# 1. PMC12623739 (Baoxue Ge Nat Commun 2025): MOESM4 & XML MOESM3 desc
out.append("\n=== 1. PMC12623739 (Baoxue Ge Nat Commun 2025) ===")
pmc_info("PMC12623739", "41249793", ["supplementary data", "moesm", "source data"], out)
p4 = find_xlsx("PMC12623739", "MOESM4")
if p4:
    wb_v, wb_f = open_pair(p4)
    out.append(f"  MOESM4 sheets ({len(wb_v.sheetnames)}): {wb_v.sheetnames}")

# 2. PMC11222154 (Baoxue Ge Nat Microbiol 2024): FULL cols U..AT of ED_Fig.1o + MOESM3 all sheets!
out.append("\n=== 2. PMC11222154 (Baoxue Ge Nat Microbiol 2024) ===")
pmc_info("PMC11222154", "38806671", ["extended data fig. 1", "ed_fig", "1o"], out)
p10 = find_xlsx("PMC11222154", "MOESM10")
if p10:
    wb_v, wb_f = open_pair(p10)
    sn = [s for s in wb_v.sheetnames if "1o" in s.lower()][0]
    dump(wb_v, wb_f, sn, 1, 13, 21, 46, out)
    # Check ALL identical column pairs across ALL 46 columns of ED_Fig.1o!
    ws = wb_v[sn]
    col_vecs = {}
    for c in range(2, ws.max_column+1):
        vec = tuple(round(float(ws.cell(r, c).value), 6) if isinstance(ws.cell(r, c).value, (int, float)) else None for r in range(4, 14))
        if sum(v is not None for v in vec) >= 8:
            col_vecs[c] = vec
    for c1 in sorted(col_vecs):
        for c2 in sorted(col_vecs):
            if c2 > c1 and col_vecs[c1] == col_vecs[c2]:
                out.append(f"  EXACT 10-METABOLITE COL CLONE in ED_Fig.1o: Col {get_column_letter(c1)} (R2={ws.cell(2,c1).value}, R3={ws.cell(3,c1).value}) == Col {get_column_letter(c2)} (R2={ws.cell(2,c2).value}, R3={ws.cell(3,c2).value})")
p3 = find_xlsx("PMC11222154", "MOESM3")
if p3:
    wb_v, wb_f = open_pair(p3)
    for sn in wb_v.sheetnames:
        ws = wb_v[sn]
        for r in range(1, ws.max_row+1):
            s = str(ws.cell(r, 1).value or "") + " " + str(ws.cell(r, 2).value or "")
            if "anhydroglucose" in s.lower() or "aconitic" in s.lower():
                out.append(f"  MOESM3[{sn}] R{r}: {[ws.cell(r, c).value for c in range(1, min(14, ws.max_column+1))]}")

# 3. Qifeng Yang: PMC12957787 & PMC11800637
out.append("\n=== 3. Qifeng Yang: PMC12957787 & PMC11800637 ===")
out.append(f"  PMC12957787 files: {[os.path.basename(x) for x in list_xlsx('PMC12957787')]}")
for xp in list_xlsx("PMC12957787"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        ws = wb_v[sn]
        if ws.max_row >= 176 and ws.max_column >= 4:
            if [ws.cell(r, 4).value for r in range(3, 8)] == [ws.cell(r, 4).value for r in range(90, 95)]:
                out.append(f"  FOUND PMC12957787 {os.path.basename(xp)} :: {sn}")
                dump(wb_v, wb_f, sn, 1, 10, 1, 8, out)
                dump(wb_v, wb_f, sn, 88, 96, 1, 8, out)
out.append(f"  PMC11800637 files: {[os.path.basename(x) for x in list_xlsx('PMC11800637')]}")
for xp in list_xlsx("PMC11800637"):
    if "moesm3" in os.path.basename(xp).lower():
        wb_v, wb_f = open_pair(xp)
        dump(wb_v, wb_f, wb_v.sheetnames[0], 1, 12, 1, 12, out)

# 4. Bin Li middle-author checks: PMC11735098, PMC13778252, PMC10901893
out.append("\n=== 4. Bin Li middle-author: PMC11735098, PMC13778252, PMC10901893 ===")
out.append("--- PMC11735098 ---")
pmc_info("PMC11735098", "39509336", ["figure 4", "figure 5", "fty720"], out)
out.append("--- PMC13778252 ---")
pmc_info("PMC13778252", "43045736", ["fig. 1", "figure 1", "mkn45"], out)
for xp in list_xlsx("PMC13778252"):
    wb_v, wb_f = open_pair(xp)
    if "fig1" in wb_v.sheetnames:
        dump(wb_v, wb_f, "fig1", 1, 12, 1, 35, out)
out.append("--- PMC10901893 ---")
pmc_info("PMC10901893", "38418488", ["supplementary fig", "annexin", "fig. 6", "fig. 8"], out)

# 5. Arm 1B EMBO: PMC13219678, PMC13365543 (MOESM12), PMC13372822 (3H), PMC13694719 (QC.RSD)
out.append("\n=== 5. Arm 1B EMBO: PMC13219678, PMC13365543, PMC13372822, PMC13694719 ===")
out.append("--- PMC13219678 (L1 symmetric triplicates) ---")
pmc_info("PMC13219678", "41957187", ["proliferation", "figure 1", "figure 2", "figure 3", "ev1"], out)
out.append("--- PMC13365543 MOESM12 ---")
out.append(f"  All files: {[os.path.basename(x) for x in list_xlsx('PMC13365543')]}")
p12 = find_xlsx("PMC13365543", "MOESM12")
if p12:
    wb_v, wb_f = open_pair(p12)
    out.append(f"  MOESM12 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames[:4]:
        dump(wb_v, wb_f, sn, 1, 18, 1, 12, out)
out.append("--- PMC13372822 (Fig 3H) ---")
pmc_info("PMC13372822", "42236546", ["figure 3", "fig. 3"], out)
out.append(f"  All files: {[os.path.basename(x) for x in list_xlsx('PMC13372822')]}")
for xp in list_xlsx("PMC13372822"):
    wb_v, wb_f = open_pair(xp)
    out.append(f"  {os.path.basename(xp)} -> {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        if "3h" in sn.lower() or "3h" in os.path.basename(xp).lower():
            dump(wb_v, wb_f, sn, 1, 30, 21, 34, out)
out.append("--- PMC13694719 (QC-3 == QC.RSD) ---")
p6 = find_xlsx("PMC13694719", "MOESM6")
if p6:
    wb_v, wb_f = open_pair(p6)
    ws = wb_v["all"]
    same = sum(1 for r in range(3, ws.max_row+1) if ws.cell(r, 29).value == ws.cell(r, 30).value)
    out.append(f"  MOESM6 :: all rows 3..{ws.max_row}: AC(QC-3) == AD(QC.RSD) in {same}/{ws.max_row-2} rows! R2 headers: AC={ws.cell(2,29).value}, AD={ws.cell(2,30).value}")

# 6. Arm 1A eLife finalists
out.append("\n=== 6. Arm 1A eLife Finalists ===")
for pid, pmid, kws in [
    ("PMC13707378", "42932220", ["figure 4"]),
    ("PMC12638048", "41268902", ["figure 11", "ajmegf6"]),
    ("PMC13167112", "42116725", ["figure 4", "figure supplement 1", "corazonin"]),
    ("PMC13412320", "42517344", ["supplementary file 3", "supplementary file 4", "body weight", "figure 1"]),
    ("PMC12726830", "41432054", ["figure 6", "figure 7"]),
    ("PMC13649261", "42848434", ["figure 4", "figure 5"]),
    ("PMC13086497", "41989269", ["figure 7"]),
    ("PMC13485305", "42610232", ["figure 4"]),
    ("PMC13592816", "42765984", ["figure 2"]),
    ("PMC12726828", "41431871", ["figure 2"]),
    ("PMC13585425", "42752358", ["figure 7", "figure supplement", "s11"]),
    ("PMC13784772", "43055340", ["figure 4"]),
    ("PMC12959881", "41697238", ["figure 2", "figure 5"]),
]:
    out.append(f"--- META/CAPTIONS {pid} ---")
    pmc_info(pid, pmid, kws, out)

# Deep checks on specific Arm 1A sheets:
out.append("--- PMC13649261 FULL 4H & 5J duplicate blocks ---")
p4h = find_xlsx("PMC13649261", "fig4-data1")
if p4h:
    wb_v, wb_f = open_pair(p4h)
    dump(wb_v, wb_f, "4H", 1, 62, 1, 7, out)
p5j = find_xlsx("PMC13649261", "fig5-data1")
if p5j:
    wb_v, wb_f = open_pair(p5j)
    ws = wb_v["5J"]
    # Check exact dup spans between B and C or within cols
    out.append(f"  5J R40..R62 B={[ws.cell(r,2).value for r in range(40,63)]}")
    out.append(f"  5J R40..R62 C={[ws.cell(r,3).value for r in range(40,63)]}")
    # Check count/mean rows at bottom of 4H and 5J
    dump(wb_v, wb_f, "5J", 75, ws.max_row, 1, 7, out)

out.append("--- PMC13086497 Fig. 7e & 7f Red vs Green diff profile ---")
p7e = find_xlsx("PMC13086497", "fig7-data1")
if p7e:
    wb_v, wb_f = open_pair(p7e)
    for sn in ["Fig. 7e", "Fig. 7f"]:
        ws = wb_v[sn]
        diffs = []
        int_diffs = 0
        nonint_pairs = 0
        for r in range(2, ws.max_row+1):
            a, b = ws.cell(r, 2).value, ws.cell(r, 3).value
            if isinstance(a, (int, float)) and isinstance(b, (int, float)):
                d = round(b - a, 4)
                diffs.append(d)
                if abs(a - round(a)) > 1e-4 and abs(b - round(b)) > 1e-4:
                    nonint_pairs += 1
                    if abs(d - round(d)) < 1e-3:
                        int_diffs += 1
        out.append(f"  {sn} ({ws.max_row-1} rows): nonint_both={nonint_pairs}, exact_int_diff_on_nonint={int_diffs} ({int_diffs/max(1,nonint_pairs)*100:.1f}%), top_diffs={Counter(diffs).most_common(10)}")
        out.append(f"    sample rows 25..45: {[(r, ws.cell(r,2).value, ws.cell(r,3).value, round(ws.cell(r,3).value-ws.cell(r,2).value,4)) for r in range(25, min(46, ws.max_row+1))]}")

out.append("--- PMC13485305 Figure_4 exact sub-headers above rows 75..81, 1..5, 200..209 ---")
p4a = find_xlsx("PMC13485305", "data1")
if p4a:
    wb_v, wb_f = open_pair(p4a)
    ws = wb_v["Figure_4"]
    for rr in [1, 2, 3, 76, 77, 78, 79, 205, 206, 207, 208]:
        nonempty = [(get_column_letter(c), ws.cell(rr, c).value) for c in range(1, ws.max_column+1) if ws.cell(rr, c).value is not None and not isinstance(ws.cell(rr, c).value, (int, float))]
        if nonempty:
            out.append(f"  Figure_4 R{rr} text cells: {nonempty[:25]}")
    # Print cols BH..BV rows 75..82
    dump(wb_v, wb_f, "Figure_4", 75, 82, 60, 74, out)

out.append("--- PMC12726828 scan ALL sheets of elife-106184-data1.xlsx ---")
p28 = find_xlsx("PMC12726828", "data1")
if p28:
    wb_v, wb_f = open_pair(p28)
    out.append(f"  elife-106184-data1.xlsx sheets: {wb_v.sheetnames}")

out.append("--- PMC13661043 files & sheets ---")
out.append(f"  PMC13661043 files: {[os.path.basename(x) for x in list_xlsx('PMC13661043')]}")

out.append("--- PMC13784772 Figure 4G ALL 40 cols exact column duplicate scan ---")
p4g = find_xlsx("PMC13784772", "fig4-data1")
if p4g:
    wb_v, wb_f = open_pair(p4g)
    ws = wb_v["Figure 4G"]
    out.append(f"  Figure 4G R2 headers: {[(get_column_letter(c), ws.cell(2,c).value) for c in range(1, ws.max_column+1) if ws.cell(2,c).value]}")
    cols = {}
    for c in range(2, ws.max_column+1):
        v = tuple(ws.cell(r, c).value for r in range(3, 21))
        if all(isinstance(x, (int, float)) for x in v):
            cols[c] = v
    for c1 in sorted(cols):
        for c2 in sorted(cols):
            if c2 > c1 and cols[c1] == cols[c2]:
                out.append(f"  EXACT 18-RADIUS NEURON CLONE in Figure 4G: Col {get_column_letter(c1)} == Col {get_column_letter(c2)}: {cols[c1]}")

out.append("--- PMC12768407 RawData row 3 headers ---")
p5d = find_xlsx("PMC12768407", "fig5-data1")
if p5d:
    wb_v, wb_f = open_pair(p5d)
    dump(wb_v, wb_f, "RawData", 1, 5, 1, 12, out)

# 7. Arm 1C US/EU Control (STRICTLY QUARANTINED!)
out.append("\n=== 7. Arm 1C US/EU CONTROL (QUARANTINED) ===")
out.append("--- PMC13367976 (Harvard Hotamisligil JCI 2026) ---")
pmc_info("PMC13367976", "42454498", ["figure 1", "1j", "1k", "vldl", "tyloxapol", "poloxamer", "triglyceride"], out)

out.append("--- PMC13367961 (JCI 2026 Fig 4G/4H/4I/4J) ---")
pmc_info("PMC13367961", "42084919", ["figure 4", "4g", "4h", "4i", "4j"], out)

out.append("--- PMC12700454 (Harvard David Z. Rudner PLOS Biol 2025 Fig Qb DEEP CHECK!) ---")
pmc_info("PMC12700454", "41385520", ["fig q", "qb", "growth", "lysozyme"], out)
pqb = find_xlsx("PMC12700454", "s001")
if pqb:
    wb_v, wb_f = open_pair(pqb)
    out.append(f"  s001 sheets: {wb_v.sheetnames}")
    ws = wb_v["Fig Qb"]
    # Print row 2..5 headers across ALL 64 cols
    for rr in [2, 3, 4, 5]:
        hdrs = [(get_column_letter(c), ws.cell(rr, c).value) for c in range(1, ws.max_column+1) if ws.cell(rr, c).value is not None]
        out.append(f"  Fig Qb R{rr}: {hdrs}")
    # Inspect C, D, E, F, G, H across ALL 257 rows (sampling every 20 rows + diff run-length analysis!)
    out.append("  -- Diff run-length analysis across ALL rows 6..257 of Fig Qb --")
    for name, c1, c2 in [
        ("Rep1 WT(-) C vs D", 3, 4), ("Rep1 WT(-) D vs E", 4, 5), ("Rep1 WT(-) C vs E", 3, 5),
        ("Rep1 WT(+) F vs G", 6, 7), ("Rep1 WT(+) G vs H", 7, 8), ("Rep1 WT(+) F vs H", 6, 8),
        ("Rep1 pdcF(-) L vs M", 12, 13), ("Rep1 pdcF(-) M vs N", 13, 14),
        ("Rep2 WT(-) next block", 22, 23),
    ]:
        if c2 > ws.max_column: continue
        diffs = []
        runs = []
        cur_d, cur_len, cur_start = None, 0, None
        five_dec = 0
        for r in range(6, ws.max_row+1):
            v1, v2 = ws.cell(r, c1).value, ws.cell(r, c2).value
            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                if abs(v1*10000 - round(v1*10000)) > 1e-3 or abs(v2*10000 - round(v2*10000)) > 1e-3:
                    five_dec += 1
                d = round(v2 - v1, 5)
                diffs.append((r, d, v1, v2))
                if d == cur_d:
                    cur_len += 1
                else:
                    if cur_len >= 5:
                        runs.append((cur_start, r-1, cur_len, cur_d))
                    cur_d, cur_len, cur_start = d, 1, r
        if cur_len >= 5:
            runs.append((cur_start, ws.max_row, cur_len, cur_d))
        top_d = Counter(x[1] for x in diffs).most_common(6)
        out.append(f"  {name} (n={len(diffs)}, >4dec={five_dec}): top_diffs={top_d} | runs(len>=5, count={len(runs)})={runs[:10]}")
    # Dump rows 60..80 and 120..135 of C..H to see exponential/stationary phase!
    dump(wb_v, wb_f, "Fig Qb", 60, 75, 2, 10, out)
    dump(wb_v, wb_f, "Fig Qb", 120, 135, 2, 10, out)

open(OUT_TXT, "w", encoding="utf-8").write("\n".join(out))
print(f"DONE! Wrote {len(out)} lines ({os.path.getsize(OUT_TXT)} bytes) to {OUT_TXT}")

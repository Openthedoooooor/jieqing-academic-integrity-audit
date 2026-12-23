#!/usr/bin/env python3
"""
Step 5B: Deep raw-OOXML (<v> & <f>) cell-by-cell & full-XML verification of ALL
Cluster C46 high-priority Excel, Cross-Paper, statcheck, ICLAC v14, and Omics-Withheld candidates
(plus full dump of C46_C PKU Cancer Hospital + Ring 3 & remaining top figure candidates!).
"""
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds")
HARVEST = OUT / "harvest"
RAW_JSON = OUT / "audit_results" / "c46_raw_forensics.json"
OUT_TXT = OUT / "audit_results" / "c46_step5b_deep_verify.txt"

data = json.loads(RAW_JSON.read_text(encoding="utf-8"))
papers_by_key = {(r["subcluster"], r["key"]): r for r in data["paper_results"]}
papers_by_only_key = {r["key"]: r for r in data["paper_results"]}

lines = []
def log(s=""):
    lines.append(str(s))

def get_raw_xml_range(xlsx_path: Path, sheet_name: str, rows_wanted, cols_wanted):
    """Read exact raw <v> and <f> XML text for a rectangular grid."""
    res = {}
    try:
        with zipfile.ZipFile(xlsx_path, "r") as z:
            ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                  "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
            wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
            rels = {r.attrib["Id"]: r.attrib["Target"] for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
            sheet_target = None
            for sh in wb_xml.findall(".//m:sheet", ns):
                if sh.attrib.get("name") == sheet_name:
                    rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                    sheet_target = ("xl/" + rels.get(rid, "").lstrip("/")).replace("xl/xl/", "xl/")
                    break
            if not sheet_target or sheet_target not in z.namelist():
                return {"_error": f"sheet '{sheet_name}' not found"}
            sst = []
            if "xl/sharedStrings.xml" in z.namelist():
                sst_xml = ET.fromstring(z.read("xl/sharedStrings.xml"))
                for si in sst_xml.findall(".//m:si", ns):
                    sst.append("".join(t.text or "" for t in si.findall(".//m:t", ns)))
            target_set = {f"{c}{r}" for c in cols_wanted for r in rows_wanted}
            sh_xml = ET.fromstring(z.read(sheet_target))
            for c in sh_xml.findall(".//m:c", ns):
                ref = c.attrib.get("r", "")
                if ref in target_set:
                    t = c.attrib.get("t", "")
                    vel = c.find("m:v", ns)
                    fel = c.find("m:f", ns)
                    vt = vel.text if vel is not None else None
                    ft = fel.text if fel is not None else None
                    if t == "s" and vt is not None and vt.isdigit():
                        vt = f"STR:{sst[int(vt)]}"
                    elif t == "inlineStr":
                        vt = "STR:" + "".join(c.itertext())
                    res[ref] = (vt, ft)
    except Exception as e:
        return {"_error": str(e)}
    return res

def find_file(sub, key, fname_substr):
    d = HARVEST / sub / key
    if not d.exists():
        return None
    for p in sorted(d.rglob("*.xlsx")):
        if fname_substr in p.name:
            return p
    return None

def dump_grid(xlsx_path, sheet_name, rows_list, cols_list, title=""):
    log(f"\n  [{title}] {xlsx_path.name} :: {sheet_name}")
    raw = get_raw_xml_range(xlsx_path, sheet_name, rows_list, cols_list)
    if "_error" in raw:
        log(f"    ERROR: {raw['_error']}")
        return
    for r in rows_list:
        parts = []
        any_val = False
        for c in cols_list:
            v, f = raw.get(f"{c}{r}", (None, None))
            if v is not None or f is not None:
                any_val = True
                if f:
                    parts.append(f"{c}={v}[f={f}]")
                else:
                    parts.append(f"{c}={v}")
        if any_val:
            log(f"    R{r:3d}: " + " | ".join(parts))

# ==============================================================================
# PART A: FULL DUMP OF ALL C46_C (PKU Cancer Hospital + Ring 3) EXCEL FINDINGS
#         + ANY NON-OMICS HIGH-SIGNAL FIGURE HITS IN PAPERS #56-107
# ==============================================================================
log("=" * 95)
log("PART A: ALL C46_C (PKU CANCER HOSP + RING3) RAW EXCEL FINDINGS + TOP REMAINING PAPERS")
log("=" * 95)
for r in data["paper_results"]:
    if r.get("is_trigger_seed"):
        continue
    if r["subcluster"].startswith("C46_C") and r.get("excel_v11_findings"):
        pis = "; ".join(f"{m['pi']}({m['role']})" for m in r.get("matched_pis", [])) or "RING3_BASELINE"
        log(f"\n[C46_C EXCEL raw={r.get('excel_v11_total_l1_l2')}] {r['subcluster']} | {r['key']} | {r['journal']} ({r['year']}) | {r['doi']} | {pis}")
        seen = set()
        shown = 0
        for f in r["excel_v11_findings"]:
            ev = f.get("evidence", {}) or {}
            la = str(ev.get("range_a", ev.get("loc_a", f.get("location", ""))))
            lb = str(ev.get("range_b", ev.get("loc_b", "")))
            pk = (f.get("tier"), la.split("!")[0], lb.split("!")[0])
            if pk in seen and shown >= 3:
                continue
            seen.add(pk)
            log(f"    [{f.get('tier')}] {la} vs {lb} | hdr=({ev.get('header_a')}, {ev.get('header_b')}) | {f.get('description','')[:160]}")
            shown += 1
            if shown >= 8:
                break

# Also print ALL remaining non-C46_C papers with raw Excel findings that had 'Fig' sheets and <= 50 raw hits (often cleanest real hits!)
log("\n--- COMPACT (<=40 raw hits) FIGURE-SHEET PAPERS ACROSS C46_A & C46_B ---")
for r in data["paper_results"]:
    if r.get("is_trigger_seed") or r["subcluster"].startswith("C46_C"):
        continue
    tot = r.get("excel_v11_total_l1_l2", len(r.get("excel_v11_findings", [])))
    if 1 <= tot <= 45:
        pis = "; ".join(f"{m['pi']}({m['role']})" for m in r.get("matched_pis", [])) or "RING3_BASELINE"
        log(f"\n[COMPACT raw={tot}] {r['subcluster']} | {r['key']} | {r['journal']} ({r['year']}) | {r['doi']} | {pis}")
        for f in r["excel_v11_findings"][:6]:
            ev = f.get("evidence", {}) or {}
            log(f"    [{f.get('tier')}|{f.get('rule_id','')}] {ev.get('range_a', ev.get('sheet',''))} vs {ev.get('range_b','')} | hdr=({ev.get('header_a','')}, {ev.get('header_b','')}) | {f.get('description','')[:140]}")

# ==============================================================================
# PART B: RAW-OOXML CELL-BY-CELL INSPECTION OF TOP 18 PRIORITY EXCEL CANDIDATES
# ==============================================================================
log("\n" + "=" * 95)
log("PART B: RAW-OOXML CELL-BY-CELL INSPECTION OF TOP PRIORITY EXCEL CANDIDATES")
log("=" * 95)

# 1. C46_A_SINH_CAS_Ring3 | PMC13243562 (Nat Commun 2026) — Figure2E R12 vs R20 [-30,-30,-30,-20,-20]!!
xf = find_file("C46_A_SINH_CAS_Ring3", "PMC13243562", "41467_2026_71581_MOESM4")
if xf:
    dump_grid(xf, "Figure2E", list(range(1, 26)), ["A","B","C","D","E","F","G","H"], "1. PMC13243562 Ring3 Figure2E")
    dump_grid(xf, "Figure 1C", list(range(1, 22)), ["A","B","C","D","E"], "1b. PMC13243562 Figure 1C")
    dump_grid(xf, "Figure 1F", list(range(1, 22)), ["A","B","C","D","E"], "1c. PMC13243562 Figure 1F")

# 2. C46_A_SINH_CAS_Ring3 | PMC13009470 (Nat Commun 2026) — Figure 2D (k=1.10) & Figure 2E (k=0.93)!!
xf = find_file("C46_A_SINH_CAS_Ring3", "PMC13009470", "41467_2026_69388_MOESM4")
if xf:
    dump_grid(xf, "Figure 2D", list(range(1, 18)), ["A","B","C","D","E","F","G","H","I","J","K","L"], "2a. PMC13009470 Ring3 Figure 2D")
    dump_grid(xf, "Figure 2E", list(range(1, 18)), ["A","B","C","D","E","F","G","H","I","J","K","L"], "2b. PMC13009470 Ring3 Figure 2E")
    dump_grid(xf, "Figure 2A", list(range(1, 16)), ["A","B","C","D","E","F","G","H","I"], "2c. PMC13009470 Ring3 Figure 2A")

# 3. C46_B_Fudan_Brain | PMC11638077 (Nat Struct Mol Biol 2024, Ti-Fei Yuan 15/16) — Figure5g R6 vs R14 [-2000,-1000,-2000]!!
xf = find_file("C46_B_Fudan_Brain", "PMC11638077", "41594_2024_1387_MOESM7")
if xf:
    dump_grid(xf, "Figure5g", list(range(1, 22)), ["A","B","C","D","E","F","G","H","I"], "3. PMC11638077 Ti-Fei Yuan Figure5g")

# 4. C46_A_SINH_CAS | PMC5965899 (PLoS Biol 2018, Hao Ying 20/20 + Haibing Zhang 12/20) — Fig.2 & Fig.6
xf = find_file("C46_A_SINH_CAS", "PMC5965899", "pbio.2004225.s010")
if xf:
    dump_grid(xf, "Fig.2", list(range(140, 185)), ["A","B","C","D","E"], "4a. PMC5965899 Hao Ying Fig.2")
    dump_grid(xf, "Fig.6", list(range(90, 104)), ["A","B","C","D","E"], "4b. PMC5965899 Hao Ying Fig.6")

# 5. C46_A_SINH_CAS | PMID_32694659 (Nat Metab 2020, Hao Ying 16/17) — MOESM4 & MOESM19
xf = find_file("C46_A_SINH_CAS", "PMID_32694659", "42255_2020_203_MOESM4")
if xf:
    dump_grid(xf, "工作表1", list(range(1, 32)), ["Q","R","S","T","U","V"], "5a. PMID_32694659 Hao Ying MOESM4")
xf = find_file("C46_A_SINH_CAS", "PMID_32694659", "42255_2020_203_MOESM19")
if xf:
    dump_grid(xf, "工作表1", list(range(35, 56)), ["I","J","K","L","R","S","T","U","V","W","X","Y"], "5b. PMID_32694659 Hao Ying MOESM19")

# 6. C46_A_SINH_CAS | PMC9613917 (Nat Commun 2022, Hao Ying 21/21) — Fig 2 vs 3, Fig 5 vs S5, Fig 8
xf = find_file("C46_A_SINH_CAS", "PMC9613917", "41467_2022_34258_MOESM8")
if xf:
    dump_grid(xf, "Fig 2", list(range(25, 38)), ["L","M","N","O","P"], "6a. PMC9613917 Hao Ying Fig 2")
    dump_grid(xf, "Fig 3", list(range(30, 44)), ["E","F","G","H","I"], "6b. PMC9613917 Hao Ying Fig 3")
    dump_grid(xf, "Fig S5", list(range(35, 52)) + list(range(105, 120)), ["A","B","C","D","G","H","I"], "6c. PMC9613917 Hao Ying Fig S5")
    dump_grid(xf, "Fig8", list(range(1, 12)) + list(range(35, 46)), ["A","B","C","D","E"], "6d. PMC9613917 Hao Ying Fig8")

# 7. C46_A_SINH_CAS | PMC8484272 (Nat Commun 2021, Hui Wang 11/11) — Fig1 vs Fig4 vs Sup F5 vs Sup F2
xf = find_file("C46_A_SINH_CAS", "PMC8484272", "41467_2021_25967_MOESM4")
if xf:
    dump_grid(xf, "Fig1", list(range(1, 20)), ["Z","AA","AB","AC","AD"], "7a. PMC8484272 Hui Wang Fig1")
    dump_grid(xf, "Fig4", list(range(1, 22)), ["T","U","V","W","X"], "7b. PMC8484272 Hui Wang Fig4")
    dump_grid(xf, "Sup F2", list(range(1, 13)), ["BQ","BR","BS","BT","DD","DE","DF","DG"], "7c. PMC8484272 Hui Wang Sup F2")

# 8. Cross-paper PMC8845155 (JCTH 2022) vs PMC8014155 (MedComm 2021) — Hui Wang LAST 3/3!
xf1 = find_file("C46_A_SINH_CAS", "PMC8845155", "JCTH-10-090-s004")
xf2 = find_file("C46_A_SINH_CAS", "PMC8014155", "MCO2-2-69-s001")
if xf1:
    dump_grid(xf1, "00001425-292350238", list(range(1, 15)), ["A","B","C","M","Q","R","S"], "8a. PMC8845155 hidden sheet")
    dump_grid(xf1, "Sheet1", list(range(1, 15)), ["A","B","C","D","E","F"], "8b. PMC8845155 Sheet1")
if xf2:
    dump_grid(xf2, "Final", list(range(1, 15)) + [34,35,36,37,58,59,61,63], ["A","B","C","H","I","J","K","L","M","N","O"], "8c. PMC8014155 Final")

# 9. C46_A_SINH_CAS | PMC13754795 (Nat Commun 2026, Hui Wang LAST 10/10) — Fig 1 & Fig 6
xf = find_file("C46_A_SINH_CAS", "PMC13754795", "41467_2026_78301_MOESM4")
if xf:
    dump_grid(xf, "Figure 1", list(range(1, 16)), ["A","B","C","D","E"], "9a. PMC13754795 Hui Wang Fig 1")
    dump_grid(xf, "Figure 6", list(range(1, 10)), ["A","B","C","D","E","F","G","H","I"], "9b. PMC13754795 Hui Wang Fig 6")

# 10. C46_A_SINH_CAS | PMID_36456724 (Nat Metab 2022, Hao Ying 14/17 + Hui Wang 2/17) — ED Fig 1d, 1e, 4l, 4m
xf = find_file("C46_A_SINH_CAS", "PMID_36456724", "42255_2022_687_MOESM10")
if xf:
    dump_grid(xf, "Extended Data Fig. 1d", [1,2,3,44,45,46,47,48,49], ["A","B","C","D","E","F","G"], "10a. PMID_36456724 ED Fig 1d")
    dump_grid(xf, "Extended Data Fig. 1e", list(range(1, 20)), ["A","B","C","D","E","F"], "10b. PMID_36456724 ED Fig 1e")
xf = find_file("C46_A_SINH_CAS", "PMID_36456724", "42255_2022_687_MOESM13")
if xf:
    dump_grid(xf, "Extended Data Fig. 4l", list(range(1, 12)), ["A","B","C","D","E"], "10c. PMID_36456724 ED Fig 4l")

# 11. C46_B_Fudan_Brain | PMC7281601 (Cancers 2020, Ying Mao 15/16) — Figure 4B vs Figure S2F
xf = find_file("C46_B_Fudan_Brain", "PMC7281601", "Opt_Densitometry_all_WB")
if xf:
    dump_grid(xf, "Figure 4B", list(range(1, 10)), ["A","B","C","D","E","F"], "11a. PMC7281601 Ying Mao Figure 4B")
    dump_grid(xf, "Figure S2F", list(range(1, 10)), ["A","B","C","D","E","F"], "11b. PMC7281601 Ying Mao Figure S2F")

# 12. C46_B_Fudan_Brain | PMC13221234 (JCI 2026, Ying Mao 12/14) — SFigure 10A/B/C & 15C/E
xf = find_file("C46_B_Fudan_Brain", "PMC13221234", "jci-136-199716-s025")
if xf:
    dump_grid(xf, "SFigure 10A", list(range(1, 10)), ["A","B","C","D","E","F","G","H"], "12a. PMC13221234 Ying Mao SFig 10A")
    dump_grid(xf, "SFigure 10B", list(range(1, 12)), ["L","M","N","O","P","Q","R","S","T"], "12b. PMC13221234 Ying Mao SFig 10B")
    dump_grid(xf, "SFigure 10C", list(range(1, 10)), ["A","B","C","D"], "12c. PMC13221234 Ying Mao SFig 10C")

# 13. C46_B_Fudan_Brain | PMC11399312 (Neuropsychopharm 2024, Ti-Fei Yuan 10/11) — Figure2E & FigureS2B/C
xf = find_file("C46_B_Fudan_Brain", "PMC11399312", "41386_2024_1869_MOESM1")
if xf:
    dump_grid(xf, "Figure2E", list(range(1, 28)), ["A","B","C","D","E","F","M","N","O","P","Q","R"], "13a. PMC11399312 Ti-Fei Yuan Fig2E")
xf = find_file("C46_B_Fudan_Brain", "PMC11399312", "41386_2024_1869_MOESM3")
if xf:
    dump_grid(xf, "FigureS2B", list(range(1, 8)), ["A","B","C","D","E","F","G","H","I"], "13b. PMC11399312 FigS2B")
    dump_grid(xf, "FigureS2C", list(range(1, 8)), ["A","B","C","D","E","F","G","H","I"], "13c. PMC11399312 FigS2C")

# 14. C46_B_Fudan_Brain | PMC8373378 (eLife 2021, Ti-Fei Yuan 12/13) — EEG & TMS
xf = find_file("C46_B_Fudan_Brain", "PMC8373378", "elife-65099-supp1")
if xf:
    dump_grid(xf, "EEG", [1,2,3] + list(range(58, 73)) + list(range(76, 91)), ["A","B","N","AS"], "14a. PMC8373378 Ti-Fei Yuan EEG")
    dump_grid(xf, "TMS", [1,2,3,4], ["A","B","C","D","E","F","G","T","U","V","W"], "14b. PMC8373378 Ti-Fei Yuan TMS")

# 15. C46_B_Fudan_Brain_Ring3 | PMC13385689 (Nat Commun 2026 Ring3) — Fig.2 WT vs Fam129c-mut!
xf = find_file("C46_B_Fudan_Brain_Ring3", "PMC13385689", "41467_2026_73358_MOESM4")
if xf:
    dump_grid(xf, "Fig.2", [1,2,3] + list(range(70, 82)) + list(range(100, 116)), ["A","B","C","D","E","F","G","H"], "15. PMC13385689 Fudan Ring3 Fig.2")

# 16. C46_B_Fudan_Brain_Ring3 | PMC13518220 (Nature 2026 Ring3) — ED 12e/12f/12g
xf = find_file("C46_B_Fudan_Brain_Ring3", "PMC13518220", "41586_2026_10705_MOESM5")
if xf:
    dump_grid(xf, "Extended figure 12f", [1,2,3,4,5,6,7,8,9,10,14,15,16,17,18,19,20], ["A","B","C","D","W","X","Y"], "16a. PMC13518220 Fudan Ring3 ED 12f")
    dump_grid(xf, "Extended figure 12g", list(range(1, 12)), ["M","N","O","P","Q","R"], "16b. PMC13518220 Fudan Ring3 ED 12g")

# 17. C46_A_SINH_CAS_Ring3 | PMC12847772 (Nat Commun 2025 Ring3) — Figure 3, 5, 6
xf = find_file("C46_A_SINH_CAS_Ring3", "PMC12847772", "41467_2025_67769_MOESM4")
if xf:
    dump_grid(xf, "Figure 5", [1,2,3] + list(range(92, 119)) + list(range(168, 195)), ["A","B","C","D"], "17a. PMC12847772 SINH Ring3 Fig 5")
    dump_grid(xf, "Figure 6", list(range(1, 14)), ["A","B","C","D","E","F","G","H","I","J"], "17b. PMC12847772 SINH Ring3 Fig 6")
    dump_grid(xf, "Figure 3", list(range(1, 14)), ["A","B","C","D","E","F","G","H","I","J","K","L","M"], "17c. PMC12847772 SINH Ring3 Fig 3")

# 18. C46_A_SINH_CAS_Ring3 | PMC13530117 (Nat Commun 2026 Ring3) — Fig2e & Fig2f
xf = find_file("C46_A_SINH_CAS_Ring3", "PMC13530117", "41467_2026_75574_MOESM9")
if xf:
    dump_grid(xf, "Fig2e", list(range(1, 16)) + list(range(30, 36)), ["A","B","C","D","E","F","G","H","I","J","K","L","M","N"], "18a. PMC13530117 SINH Ring3 Fig2e")
    dump_grid(xf, "Fig2f", [1,2,3] + list(range(27, 34)), ["A","B","C","D","E","F","G"], "18b. PMC13530117 SINH Ring3 Fig2f")

# 19. C46_B_Fudan_Brain | PMC10616086 (Nat Commun 2023, Ying Mao 6/8) — Figure 5c & 5d
xf = find_file("C46_B_Fudan_Brain", "PMC10616086", "41467_2023_42175_MOESM4")
if xf:
    dump_grid(xf, "Figure 5c", [1,2,3,4,34,35,40,49,60,64,76,80], ["A","B","F","H","I","K"], "19a. PMC10616086 Ying Mao Fig 5c")
    dump_grid(xf, "Figure 5d", [1,2,3,4,5,6,14,20,21], ["A","B","C","G","H","L"], "19b. PMC10616086 Ying Mao Fig 5d")

# 20. C46_A_SINH_CAS | PMC13771027 (Nat Commun 2026, Haibing Zhang 8/10) — Supp Figure 16b (ratio=400 & 0.0025!)
xf = find_file("C46_A_SINH_CAS", "PMC13771027", "41467_2026_78441_MOESM13")
if xf:
    dump_grid(xf, "Supp Figure 16b", [1,2,3,150,151,152,153,154,155], ["A","B","C","D","E","I","J"], "20. PMC13771027 Haibing Zhang Supp Fig 16b")

# 21. C46_B_Fudan_Brain_Ring3 | PMC13830138 (Nature 2026 Ring3) — ED 8i (ratio=0.192539) & ED 8h (midpoints)
xf = find_file("C46_B_Fudan_Brain_Ring3", "PMC13830138", "41586_2026_11177_MOESM16")
if xf:
    dump_grid(xf, "ED 8i", [1,2,3,4,5,6,7,8,9,10], ["A","B","F","G","H","M","N","O"], "21a. PMC13830138 Fudan Ring3 ED 8i")
    dump_grid(xf, "ED 8h", [1,2,3,4,5,6,7,8], ["A","B","C","D","E","F","G","H","I","J","K"], "21b. PMC13830138 Fudan Ring3 ED 8h")

# ==============================================================================
# PART C: VERIFY XML STATCHECK, ICLAC v14, AND ALL 15 OMICS-WITHHELD PAPERS
# ==============================================================================
log("\n" + "=" * 95)
log("PART C: FULL XML VERIFICATION OF STATCHECK (4), ICLAC v14 (2), AND OMICS-WITHHELD (15)")
log("=" * 95)

def get_xml_body_text(sub, key):
    d = HARVEST / sub / key
    xmls = list(d.glob("*.xml"))
    if not xmls:
        return ""
    raw = xmls[0].read_text(encoding="utf-8", errors="ignore")
    return " ".join(re.sub(r"<[^>]+>", " ", raw).split())

log("\n--- C1. XML STATCHECK DECISION ERRORS (FULL CONTEXT) ---")
for sub, key, pat in [
    ("C46_B_Fudan_Brain", "PMC9788760", r"2\.153|3\.697"),
    ("C46_B_Fudan_Brain", "PMC6994828", r"5\.135"),
    ("C46_B_Fudan_Brain", "PMC11265467", r"3\.828"),
    ("C46_B_Fudan_Brain_Ring3", "PMC13447106", r"-1\.76"),
]:
    txt = get_xml_body_text(sub, key)
    log(f"\n  [{sub} | {key}]")
    for m in re.finditer(pat, txt):
        log("    CTX: " + txt[max(0, m.start()-260):m.end()+260])

log("\n--- C2. XML ICLAC v14 CELL-LINE HITS (FULL CONTEXT) ---")
for sub, key, pat in [
    ("C46_A_SINH_CAS", "PMC13771027", r"\bAKI\b"),
    ("C46_A_SINH_CAS", "PMC8697348", r"BEL[\-\s]?7404"),
]:
    txt = get_xml_body_text(sub, key)
    log(f"\n  [{sub} | {key} | pat={pat}]")
    ms = list(re.finditer(pat, txt, re.I))
    log(f"    Total matches in XML: {len(ms)}")
    for m in ms[:6]:
        log("    CTX: " + txt[max(0, m.start()-180):m.end()+200])

log("\n--- C3. OMICS-WITHHELD PAPERS (VERIFY NEW GENERATION vs PUBLIC REUSE & DATA AVAILABILITY) ---")
for r in data["paper_results"]:
    oc = r.get("omics_compliance") or {}
    if oc.get("withheld_without_accession"):
        txt = get_xml_body_text(r["subcluster"], r["key"])
        # Search for any missed accession-like IDs or Methods phrases showing new sequencing
        new_gen = re.findall(r"(?:performed|conducted|generated|sequenced\s+on|Illumina|NovaSeq|HiSeq|BGISEQ|DNBSEQ|10x\s+Genomics|Orbitrap|Q\s*Exactive|LC[\-\s]?MS/MS|mass\s+spectrometr)[^.]{0,140}\.", txt, re.I)
        pub_ref = re.findall(r"(?:TCGA|GTEx|GEO|GSE\d+|CGGA|UK\s*Biobank|publicly\s+available\s+dataset)[^.]{0,120}\.", txt, re.I)
        # Check for GSA/CNCB/NGDC/iProX/CNGB/OSF/Mendeley/Figshare URLs or mentions
        alt_repo = re.findall(r"(?:GSA|NGDC|CNCB|iProX|CNGB|NODE|BioStudies|Mendeley|OSF|figshare|zenodo|synapse|dbGaP|EGA|PRIDE|MetaboLights|ArrayExpress|Sequence Read Archive)[^.]{0,120}", txt, re.I)
        pis = "; ".join(f"{m['pi']}({m['role']})" for m in r.get("matched_pis", []))
        log(f"\n  [WITHHELD] {r['subcluster']} | {r['key']} | {r['journal']} ({r['year']}) | {r['doi']} | {pis}")
        log(f"    Mods: {oc.get('omics_modalities')}")
        log(f"    DAS : {oc.get('das_snippet','')[:300]}")
        log(f"    New-gen clues ({len(new_gen)}): {new_gen[:2]}")
        log(f"    Alt-repo clues ({len(alt_repo)}): {alt_repo[:2]}")
        log(f"    Public-reuse clues ({len(pub_ref)}): {pub_ref[:1]}")

OUT_TXT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {OUT_TXT} ({len(lines)} lines, {OUT_TXT.stat().st_size:,} bytes)")

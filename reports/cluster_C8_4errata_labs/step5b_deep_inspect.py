"""
Step 5B: Deep Cell-by-Cell Raw XML/Openpyxl + Vector PDF + Cross-Paper High-Entropy Verification.
"""
import json
import re
from pathlib import Path
import openpyxl
try:
    import pymupdf
except ImportError:
    import fitz as pymupdf

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs")
CAND = json.load(open(OUT / "audit_results" / "c8_raw_forensic_candidates.json", encoding="utf-8"))
PORT = json.load(open(OUT / "c8_portfolios_and_errata.json", encoding="utf-8"))
MANI = json.load(open(OUT / "harvest_manifest.json", encoding="utf-8"))

by_key = {(p["lab_id"], p["paper_key"]): p for p in MANI["papers"]}
port_by_pmid = {}
for lid, pdata in PORT["portfolios"].items():
    for p in pdata["papers"]:
        port_by_pmid[(lid, str(p["pmid"]))] = p

print("=== 1. SANITY CHECK AUTHORSHIP OF SUSPECT NON-CORE JOURNALS (e.g. PMC13292672 Poultry Science) ===")
for lid, pdata in PORT["portfolios"].items():
    for p in pdata["papers"]:
        if "poultry" in p.get("journal", "").lower() or str(p.get("pmcid", "")) in ("PMC13292672", "PMC13470269", "PMC6744433", "PMC9592609", "PMC11724869", "PMC11811171", "PMC10349869", "PMC12909977", "PMC13031851", "PMC11695936", "PMC6677882", "PMC12519209"):
            aus = [a["name"] for a in p.get("authors", [])]
            pi = pdata["spec"]["pi_name"]
            idx = next((i + 1 for i, nm in enumerate(aus) if nm.lower() == pi.lower()), -1)
            print(f"  [{lid}] {p.get('pmcid') or p.get('pmid')} ({p.get('pub_year')}) {p.get('journal')} | PI pos={idx}/{len(aus)} | reason={p.get('disambiguation_reason')} | last_authors={aus[-3:]}")
            if "poultry" in p.get("journal", "").lower():
                print(f"    AFFS: {p.get('affiliations', [])[:4]}")

print("\n=== 2. HIGH-ENTROPY CROSS-PAPER EXCEL CHECK (EXCLUDING P-VALUES & 0/0.1/99.9/100 CRISPR BACKGROUND) ===")
for lid, hits in CAND["cross_paper_excel"].items():
    real_cross = []
    for h in hits:
        va = h["vals_a"]
        vb = h["vals_b"]
        # Exclude tiny p-values (<0.005)
        if max(abs(x) for x in va) < 0.005 or max(abs(x) for x in vb) < 0.005:
            continue
        # Exclude CRISPR unedited base-frequency rows made mostly of 0.0, 0.1, 0.2, 99.8, 99.9, 100.0
        def is_crispr_bg(vs):
            bg = sum(1 for x in vs if x <= 0.35 or x >= 99.65)
            return bg >= len(vs) - 1
        if is_crispr_bg(va) or is_crispr_bg(vb):
            continue
        # Require at least 4 distinct mid-range values with >=2 decimal places OR exact length >= 6
        if h["match_type"] == "CROSS_PAPER_EXACT" and h["length"] >= 5:
            if len(set(round(x, 3) for x in va)) >= 4:
                real_cross.append(h)
        elif h["match_type"] == "CROSS_PAPER_CONST_OFFSET" and h["length"] >= 6:
            # Must not be 1-decimal small numbers
            if max(abs(x) for x in va) > 1.0 and len(set(round(x, 3) for x in va)) >= 5:
                real_cross.append(h)
    print(f"\n[{lid}] High-entropy cross-paper candidates: {len(real_cross)} / {len(hits)}")
    for h in real_cross[:25]:
        print(f"  {h['match_type']} len={h['length']} off={h.get('offset',0)} | {h['paper_a']}::{h['loc_a']} ({h['header_a']}) <-> {h['paper_b']}::{h['loc_b']} ({h['header_b']})")
        print(f"    A={h['vals_a'][:8]} | B={h['vals_b'][:8]}")

print("\n=== 3. ALL 20 PAPERS WITH VECTOR PDF L1/L2 HITS + PAGE TEXT CONTEXT ===")
for pr in CAND["paper_results"]:
    if not pr["vector_l1_l2"]:
        continue
    prec = by_key.get((pr["lab_id"], pr["paper_key"]))
    pdf_path = prec["pdfs"][0] if (prec and prec.get("pdfs")) else None
    print(f"\n[{pr['lab_id']}] {pr['paper_key']} ({pr['pub_year']}) DOI={pr['doi']} erratum={pr['has_erratum']} | {pr['journal']} | n_vec={len(pr['vector_l1_l2'])}")
    print(f"  title: {pr['title']}")
    doc = None
    if pdf_path and Path(pdf_path).exists():
        try:
            doc = pymupdf.open(pdf_path)
        except Exception:
            doc = None
    for f in pr["vector_l1_l2"][:8]:
        loc = f.get("location", {})
        pg = loc.get("page") or (loc.get("curve_a", {}) or {}).get("page") or (loc.get("group_a", {}) or {}).get("page")
        print(f"  [{f['tier']}] {f['category']} | {f['title']} | pg={pg}")
        print(f"    metrics={f.get('metrics')}")
        print(f"    plot={f.get('evidence_plot')}")
        if doc and pg and 1 <= int(pg) <= len(doc):
            ptxt = " ".join(doc[int(pg) - 1].get_text("text").split())
            figs = re.findall(r"(?:Fig(?:ure|\.)\s*\d+[^.]{0,180}|Extended Data Fig\.\s*\d+[^.]{0,180})", ptxt)
            print(f"    page_fig_mentions: {figs[:3]}")
    if doc:
        doc.close()


def dump_sheet_region(xlsx_path, sheet_name, r1, r2, c1, c2, title=""):
    print(f"\n--- DUMP {title}: {Path(xlsx_path).name} :: {sheet_name} R{r1}..R{r2} C{c1}..C{c2} ---")
    wb_val = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    wb_frm = openpyxl.load_workbook(xlsx_path, data_only=False, read_only=True)
    if sheet_name not in wb_val.sheetnames:
        print(f"  Sheet not found! Available: {wb_val.sheetnames}")
        return
    ws_v = wb_val[sheet_name]
    ws_f = wb_frm[sheet_name]
    rows_v = list(ws_v.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    rows_f = list(ws_f.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    for idx, (rv, rf) in enumerate(zip(rows_v, rows_f), start=r1):
        cells = []
        for v, f in zip(rv, rf):
            if isinstance(f, str) and f.startswith("="):
                cells.append(f"{v} [F:{f}]")
            else:
                cells.append(repr(v) if v is not None else "")
        if any(cells):
            print(f"  R{idx:03d}: " + " | ".join(cells))
    wb_val.close()
    wb_frm.close()


print("\n=== 4. CELL-BY-CELL RAW INSPECTIONS OF TOP SOURCE DATA CANDIDATES ===")

def find_xlsx(lab_id, pkey, substr):
    prec = by_key.get((lab_id, pkey))
    if not prec:
        return None
    for x in prec.get("xlsxs", []):
        if substr.lower() in Path(x).name.lower():
            return x
    return None

# --- Yanan Du #1: PMC12909977 Figure 2D!B13:B18 == B33:B38 ---
x = find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC12909977", "68033_MOESM6")
if x:
    dump_sheet_region(x, "Figure 2D", 1, 45, 1, 8, "YananDu PMC12909977 NatComm2026 Fig 2D")

# --- Yanan Du #2: PMC13031851 Fig.3!R6:V6 vs R21:V21 ---
x = find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC13031851", "Source_Data_Statistical_Source_Data")
if x:
    dump_sheet_region(x, "Fig.3", 1, 28, 17, 24, "YananDu PMC13031851 NatComm2026 Fig.3 R..X")

# --- Yanan Du #3: PMC11695936 NatComm 2025 ---
x = find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC11695936", "55048_MOESM7")
if x:
    dump_sheet_region(x, "Fig. 2", 1, 15, 1, 8, "YananDu PMC11695936 Fig.2")
    dump_sheet_region(x, "Fig. S1", 1, 15, 1, 8, "YananDu PMC11695936 Fig.S1")
    dump_sheet_region(x, "Fig. 5", 1, 32, 13, 20, "YananDu PMC11695936 Fig.5 M..T")
    dump_sheet_region(x, "Fig. S5", 1, 38, 1, 8, "YananDu PMC11695936 Fig.S5")
    dump_sheet_region(x, "Fig. S12", 1, 38, 9, 15, "YananDu PMC11695936 Fig.S12 I..O")

# --- Yanan Du #4: PMID_40410557 Nat Biomed Eng 2025 Fig 6d ---
x = find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMID_40410557", "1381_MOESM10")
if x:
    dump_sheet_region(x, "Fig. 6d", 1, 25, 1, 10, "YananDu PMID_40410557 NBE2025 Fig.6d")
    dump_sheet_region(x, "Fig. 6h", 1, 40, 1, 8, "YananDu PMID_40410557 NBE2025 Fig.6h")

# --- Yanan Du #5: PMID_37037967 Nat Biomed Eng 2023 Fig 6b, 6d, ED 4c/4d ---
x = find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMID_37037967", "1019_MOESM11")
if x:
    dump_sheet_region(x, "Fig. 6b", 1, 15, 1, 12, "YananDu PMID_37037967 NBE2023 Fig.6b")
    dump_sheet_region(x, "ED_FIG. 4c", 1, 10, 1, 8, "YananDu PMID_37037967 NBE2023 ED4c")
    dump_sheet_region(x, "ED_FIG. 4d", 1, 10, 1, 8, "YananDu PMID_37037967 NBE2023 ED4d")

# --- Yanan Du #6: PMC10113370 NatComm 2023 Fig 4f,h & Fig 6e ---
x = find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC10113370", "37954_MOESM11")
if x:
    dump_sheet_region(x, "Fig. 4f,h", 1, 35, 1, 12, "YananDu PMC10113370 NatComm2023 Fig.4f,h")
    dump_sheet_region(x, "Fig. 6e", 1, 15, 1, 12, "YananDu PMC10113370 NatComm2023 Fig.6e")

# --- Yanan Du #7: PMC6677882 NatComm 2019 Sfigure23, Sfigure4a, Sfigure20a vs 22b ---
x = find_xlsx("C8_1_Yanan_Du_Tsinghua", "PMC6677882", "11397_MOESM13")
if x:
    dump_sheet_region(x, "Sfigure23", 1, 22, 1, 10, "YananDu PMC6677882 NatComm2019 Sfigure23")
    dump_sheet_region(x, "Sfigure4a", 1, 15, 1, 15, "YananDu PMC6677882 NatComm2019 Sfigure4a")
    dump_sheet_region(x, "Sfigure20a", 1, 12, 1, 10, "YananDu PMC6677882 NatComm2019 Sfigure20a")
    dump_sheet_region(x, "Sfigure22b", 1, 12, 1, 15, "YananDu PMC6677882 NatComm2019 Sfigure22b")

# --- Yang Yu #1: PMID_40087407 Nat Metab 2025 Fig 5h ---
x = find_xlsx("C8_2_Yang_Yu_PKU3H", "PMID_40087407", "1235_MOESM17")
if x:
    dump_sheet_region(x, "Fig. 5h", 1, 60, 1, 8, "YangYu PMID_40087407 NatMetab2025 Fig.5h")

# --- Yang Yu #2: PMC8803930 Cell Discov 2022 Concentrations ---
x = find_xlsx("C8_2_Yang_Yu_PKU3H", "PMC8803930", "361_MOESM3")
if x:
    dump_sheet_region(x, "Concentrations", 1, 55, 1, 5, "YangYu PMC8803930 CellDiscov2022 Concentrations")

# --- Dali Li #1: PMC13470269 Comm Med 2026 Fig S4.C & Fig 6.D-F ---
x = find_xlsx("C8_3_Dali_Li_ECNU", "PMC13470269", "1598_MOESM5")
if x:
    dump_sheet_region(x, "Fig S4.C", 1, 18, 1, 16, "DaliLi PMC13470269 CommMed2026 Fig S4.C")
    dump_sheet_region(x, "Fig 6.D-F", 30, 45, 1, 24, "DaliLi PMC13470269 CommMed2026 Fig 6.D-F R30..45")

# --- Dali Li #2: PMC6744433 NatComm 2019 Figure 3 & Figure 4 ---
x = find_xlsx("C8_3_Dali_Li_ECNU", "PMC6744433", "11839_MOESM4")
if x:
    dump_sheet_region(x, "Figure 3", 1, 35, 1, 10, "DaliLi PMC6744433 NatComm2019 Figure 3")
    dump_sheet_region(x, "Figure 4", 1, 15, 1, 10, "DaliLi PMC6744433 NatComm2019 Figure 4")

# --- Dali Li #3: PMC9592609 NatComm 2022 Figure 1d, 3c, 4f, 8d ---
x = find_xlsx("C8_3_Dali_Li_ECNU", "PMC9592609", "33932_MOESM4")
if x:
    dump_sheet_region(x, "Figure 1d", 1, 12, 1, 8, "DaliLi PMC9592609 Fig 1d")
    dump_sheet_region(x, "Figure 3c", 1, 12, 1, 8, "DaliLi PMC9592609 Fig 3c")
    dump_sheet_region(x, "Figure 4f", 1, 12, 1, 8, "DaliLi PMC9592609 Fig 4f")
    dump_sheet_region(x, "Figure 8d", 1, 18, 1, 5, "DaliLi PMC9592609 Fig 8d top")
    dump_sheet_region(x, "Figure 8d", 60, 72, 1, 5, "DaliLi PMC9592609 Fig 8d bot")

# --- Dali Li #4: PMID_35922667 Nat Med 2022 b. Lym, c. Neu, f. P2 Fe ---
x = find_xlsx("C8_3_Dali_Li_ECNU", "PMID_35922667", "1906_MOESM3")
if x:
    dump_sheet_region(x, "b. Lym", 1, 46, 1, 5, "DaliLi PMID_35922667 NatMed2022 b.Lym")
    dump_sheet_region(x, "c. Neu", 1, 46, 1, 5, "DaliLi PMID_35922667 NatMed2022 c.Neu")

# --- Dali Li #5: PMC10349869 NatComm 2023 Suppl Fig 1l!X15 & Fig 1a/1c/1e ---
x = find_xlsx("C8_3_Dali_Li_ECNU", "PMC10349869", "39943_MOESM15")
if x:
    dump_sheet_region(x, "Suppl. Fig. 1l", 1, 25, 20, 26, "DaliLi PMC10349869 Suppl.Fig.1l T..Z")
    dump_sheet_region(x, "Fig. 1a", 1, 20, 1, 6, "DaliLi PMC10349869 Fig.1a")
    dump_sheet_region(x, "Fig. 1c", 1, 20, 1, 6, "DaliLi PMC10349869 Fig.1c")

# --- Dali Li #6: PMID_40461783 Nat Biotech 2026 hidden cols Fig 3e ---
x = find_xlsx("C8_3_Dali_Li_ECNU", "PMID_40461783", "2685_MOESM7")
if x:
    dump_sheet_region(x, "Fig. 3e", 1, 12, 1, 18, "DaliLi PMID_40461783 NatBiotech2026 Fig.3e hidden cols")

# --- Dali Li #7: PMC9452296 Nature 2022 Fig 2g & 2h ---
x = find_xlsx("C8_3_Dali_Li_ECNU", "PMC9452296", "5140_MOESM12")
if x:
    dump_sheet_region(x, "Fig. 2g", 1, 15, 1, 12, "DaliLi PMC9452296 Nature2022 Fig.2g")

# --- Dali Li #8: PMC9984408 NatComm 2023 Supp Fig 7a!H52:J58 ---
x = find_xlsx("C8_3_Dali_Li_ECNU", "PMC9984408", "36887_MOESM6")
if x:
    dump_sheet_region(x, "Supplementary Fig. 7a", 45, 62, 1, 12, "DaliLi PMC9984408 NatComm2023 SuppFig7a R45..62")

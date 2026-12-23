"""
Step 5C: Exhaustive Figure Source Data Audit (ALL 70 XLSX papers, NOT just top-4!)
+ Full Fractional-Tail / Integer-Shift Fabrication Check + Manuscript Caption Cross-Check
+ Vector PDF Page Crops for Visual Verification.
"""
import json
import re
from collections import defaultdict
from pathlib import Path
import numpy as np
import openpyxl
try:
    import pymupdf
except ImportError:
    import fitz as pymupdf

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs")
CAND = json.load(open(OUT / "audit_results" / "c8_raw_forensic_candidates.json", encoding="utf-8"))
MANI = json.load(open(OUT / "harvest_manifest.json", encoding="utf-8"))
PORT = json.load(open(OUT / "c8_portfolios_and_errata.json", encoding="utf-8"))
by_key = {(p["lab_id"], p["paper_key"]): p for p in MANI["papers"]}
port_by_pmid = {(lid, str(p["pmid"])): p for lid, pd in PORT["portfolios"].items() for p in pd["papers"]}

OMICS_SHEET_RE = re.compile(
    r"(?:deg|diff|rna-?seq|snrna|scrna|bulk-?seq|go_|go |kegg|pathway|regulon|snp\.|off-?target|detect-?seq|"
    r"all hits|all samples|sequenced samples|tibetans|redoxome|acylcarnitine|metabolite|occupancy of ssg|"
    r"interacting protein|table s\d|supplementary data \d|sup tab|st_\d|output_sgrna|cas9_|abe_|pe3_|vegfa2_|"
    r"dif_sites|indel|ot\d|in vivo pathway|earlystage|late stage|global core|upregulated|downregulated|qc$|sheet\d$)",
    re.I,
)
OMICS_HDR_RE = re.compile(
    r"(?:p_?val|padj|fdr|benjamini|qvalue|q-value|p_smr|basemean|log2?fc|count|%|distance|time\s*\(|angle|"
    r"mouse id|length|coverage|start|end|probe_bp|expo1_bp|rin|myauc|power|nes|missmatch|number|peptides|psms|"
    r"clinical stages|concentration|pbs length|uep_mass|ext\d_mass)",
    re.I,
)


def is_figure_sourcedata_finding(f):
    """Filter strictly to Figure / Extended Data / Supp Fig experimental Source Data findings (not bulk omics)."""
    cat = f["category"]
    if cat in ("excel_formula_cache_mismatch", "excel_hidden_sheet_with_data"):
        return True
    loc = f.get("location", {})
    ra = str(loc.get("range_a", ""))
    rb = str(loc.get("range_b", ""))
    ha = str(loc.get("header_a", ""))
    hb = str(loc.get("header_b", ""))

    # Extract sheet names
    def get_sheet(rng):
        if "::" in rng and "!" in rng:
            return rng.split("::", 1)[1].split("!", 1)[0]
        return ""
    sa, sb = get_sheet(ra), get_sheet(rb)
    # Exclude obvious bulk omics sheets unless sheet name clearly says Fig/Figure/ED/Sfigure
    is_fig_sheet = bool(re.search(r"(?:^|\b)(?:fig|figure|ed_?fig|ext|extended|sfig|sup\.?\s*fig|supp)", sa + " " + sb, re.I))
    if not is_fig_sheet and (OMICS_SHEET_RE.search(sa) or OMICS_SHEET_RE.search(sb)):
        return False
    if OMICS_HDR_RE.search(ha) or OMICS_HDR_RE.search(hb):
        return False

    # Exclude Tier-3 linear on len=5 random gene-expression or CRISPR 0/0.1/99.9/100 rows
    ev = f.get("evidence", {}) or {}
    va = ev.get("values_a") or ev.get("sample_a") or []
    vb = ev.get("values_b") or ev.get("sample_b") or []
    if va:
        try:
            fa = [float(x) for x in va]
            if max(abs(x) for x in fa) < 0.005:
                return False
            # Exclude CRISPR unedited base-composition rows mostly <=0.3 or >=99.7
            bg = sum(1 for x in fa if x <= 0.35 or x >= 99.65)
            if bg >= max(3, len(fa) - 1):
                return False
            # Exclude 1-decimal tiny arrays in [0, 1.5] of len <= 5 (huge birthday collisions in base-editing tables!)
            if len(fa) <= 5 and max(abs(x) for x in fa) <= 1.5 and all(abs(x * 10 - round(x * 10)) < 1e-6 for x in fa):
                return False
            # Exclude 2-decimal tiny arrays in [0, 0.25] of len <= 5
            if len(fa) <= 5 and max(abs(x) for x in fa) <= 0.25 and all(abs(x * 100 - round(x * 100)) < 1e-6 for x in fa):
                return False
        except Exception:
            pass
    if cat == "excel_tier3_linear_duplicate":
        m = f.get("metrics", {}) or {}
        if int(m.get("length", 0)) < 6:
            return False
    return True


print("=== 1. EXHAUSTIVE HIGH-SIGNAL FIGURE SOURCE DATA CANDIDATES ACROSS ALL 70 XLSX PAPERS ===")
for pr in CAND["paper_results"]:
    if not pr["excel_l1_l2"]:
        continue
    kept = [f for f in pr["excel_l1_l2"] if is_figure_sourcedata_finding(f)]
    if not kept:
        continue
    # Group by (sheet_a, sheet_b, category) so we see EVERY distinct panel pair!
    by_pair = defaultdict(list)
    for f in kept:
        loc = f.get("location", {})
        ra, rb = str(loc.get("range_a", "")), str(loc.get("range_b", ""))
        sa = ra.split("::")[-1].split("!")[0] if "!" in ra else ""
        sb = rb.split("::")[-1].split("!")[0] if "!" in rb else ""
        by_pair[(f["category"], sa, sb)].append(f)

    # Sort: same-sheet first (highest anomaly probability!), then cross-sheet
    sorted_groups = sorted(by_pair.items(), key=lambda kv: (0 if kv[0][1] == kv[0][2] else 1, -len(kv[1])))
    pi_rec = port_by_pmid.get((pr["lab_id"], str(pr["pmid"])))
    pi_role = ""
    if pi_rec:
        aus = [a["name"] for a in pi_rec.get("authors", [])]
        pi_nm = PORT["portfolios"][pr["lab_id"]]["spec"]["pi_name"].lower()
        idx = next((i + 1 for i, nm in enumerate(aus) if nm.lower() == pi_nm), -1)
        pi_role = f"PI pos={idx}/{len(aus)}"
    print(f"\n[{pr['lab_id']}] {pr['paper_key']} ({pr['pub_year']}) DOI={pr['doi']} erratum={pr['has_erratum']} | {pi_role} | kept={len(kept)}/{len(pr['excel_l1_l2'])}")
    print(f"  title: {pr['title'][:110]}")
    for (cat, sa, sb), flist in sorted_groups[:15]:
        same_tag = "SAME_SHEET" if sa == sb else "CROSS_SHEET"
        ex0 = flist[0]
        ev = ex0.get("evidence", {}) or {}
        va = (ev.get("values_a") or ev.get("sample_a") or [])[:6]
        vb = (ev.get("values_b") or ev.get("sample_b") or [])[:6]
        loc = ex0.get("location", {})
        print(f"  [{same_tag} x{len(flist)}] {cat} | {ex0['title']}")
        print(f"     hdrA={loc.get('header_a','')} | hdrB={loc.get('header_b','')} | A={va} | B={vb}")


print("\n=== 2. DEEP VERIFICATION OF CONFIRMED/TOP CANDIDATES + PDF CAPTIONS ===")

def search_pdf_captions(lab_id, pkey, patterns):
    prec = by_key.get((lab_id, pkey))
    if not prec or not prec.get("pdfs"):
        print(f"  [No PDF for {pkey}]")
        return
    doc = pymupdf.open(prec["pdfs"][0])
    full = "\n".join(pg.get_text("text") for pg in doc)
    doc.close()
    for pat in patterns:
        ms = re.findall(pat, full, re.I)
        print(f"  PDF match `{pat}` ({len(ms)}): {[ ' '.join(m.split())[:260] for m in ms[:3] ]}")

# A. PMC12909977 (Yanan Du Nat Comm 2026) — check ALL sheets & Fig 2D caption!
print("\n>>> A. Yanan Du PMC12909977 (Nat Comm 2026, 10.1038/s41467-025-68033-4)")
search_pdf_captions("C8_1_Yanan_Du_Tsinghua", "PMC12909977", [r"Fig\.?\s*2[^\n]{0,200}(?:loss modulus|oxidation|2d|2D)[^\n]{0,300}", r"(?:loss modulus|storage modulus)[^\n]{0,250}"])
x = by_key[("C8_1_Yanan_Du_Tsinghua", "PMC12909977")]["xlsxs"][0]
wb = openpyxl.load_workbook(x, data_only=True, read_only=True)
print(f"  Sheets in {Path(x).name}: {wb.sheetnames}")
ws = wb["Figure 2D"]
rows = list(ws.iter_rows(values_only=True))
print(f"  Figure 2D total rows={len(rows)}, non-empty counts per col: A={sum(1 for r in rows[2:] if r[0] is not None)}, B={sum(1 for r in rows[2:] if len(r)>1 and r[1] is not None)}, C={sum(1 for r in rows[2:] if len(r)>2 and r[2] is not None)}")
wb.close()

# B. PMC13470269 (Dali Li co-author 19/28, Comm Med 2026) — dump ALL of Fig 6.D-F rows 1..42 + PDF captions!
print("\n>>> B. Dali Li co-author PMC13470269 (Comm Med 2026, 10.1038/s43856-026-01598-3)")
search_pdf_captions("C8_3_Dali_Li_ECNU", "PMC13470269", [r"Fig\.?\s*6[^\n]{0,350}", r"(?:Supplementary|Fig\.?)\s*S?4[^\n]{0,300}(?:SAHA|TSA|HDAC|DHL)"])
x = by_key[("C8_3_Dali_Li_ECNU", "PMC13470269")]["xlsxs"][0]
wb = openpyxl.load_workbook(x, data_only=True, read_only=True)
print(f"  Sheets in {Path(x).name}: {wb.sheetnames}")
ws = wb["Fig 6.D-F"]
for idx, r in enumerate(ws.iter_rows(min_row=1, max_row=42, min_col=1, max_col=23, values_only=True), 1):
    if any(v is not None for v in r):
        if idx <= 30 or idx >= 36:
            print(f"  Fig6.D-F R{idx:02d}: {[v for v in r[:23]]}")
wb.close()

# C. PMC6744433 (Dali Li co-author 10/14, Nat Comm 2019) — inspect ALL sheets for integer-shifted decimal copies!
print("\n>>> C. Dali Li co-author PMC6744433 (Nat Comm 2019, 10.1038/s41467-019-11839-w)")
search_pdf_captions("C8_3_Dali_Li_ECNU", "PMC6744433", [r"Fig\.?\s*3[^\n]{0,350}", r"Fig\.?\s*4[^\n]{0,350}"])
x = by_key[("C8_3_Dali_Li_ECNU", "PMC6744433")]["xlsxs"][0]
wb = openpyxl.load_workbook(x, data_only=True, read_only=True)
print(f"  Sheets in {Path(x).name}: {wb.sheetnames}")
for sh in wb.sheetnames:
    ws = wb[sh]
    rows = list(ws.iter_rows(values_only=True))
    # Check rows sharing fractional parts!
    row_fracs = []
    for ridx, r in enumerate(rows, 1):
        nums = [(cidx, float(v)) for cidx, v in enumerate(r, 1) if isinstance(v, (int, float)) and not isinstance(v, bool)]
        if len(nums) >= 4:
            row_fracs.append((ridx, r[0], r[1] if len(r) > 1 else None, nums))
    for i in range(len(row_fracs)):
        ri, l1a, l2a, na = row_fracs[i]
        for j in range(i + 1, len(row_fracs)):
            rj, l1b, l2b, nb = row_fracs[j]
            if len(na) == len(nb) and len(na) >= 4:
                # Compare fractional parts (mod 1) on non-integer values
                diffs = [nb[k][1] - na[k][1] for k in range(len(na))]
                # Count how many positions have exact integer difference (non-zero or zero) with non-zero fractional part
                frac_matches = sum(1 for k in range(len(na)) if abs(na[k][1] - round(na[k][1])) > 1e-4 and abs(diffs[k] - round(diffs[k])) < 1e-6)
                non_int_cnt = sum(1 for k in range(len(na)) if abs(na[k][1] - round(na[k][1])) > 1e-4)
                if non_int_cnt >= 3 and frac_matches >= max(3, non_int_cnt - 1):
                    # Skip exact all-0 shifts if both are time=0 / UT
                    if not (str(l2a) == "0" and str(l2b) == "0"):
                        print(f"  [FRAC-MATCH {sh}] R{ri}({l1a},{l2a}) vs R{rj}({l1b},{l2b}): frac_match={frac_matches}/{non_int_cnt} | A={[x[1] for x in na]} | B={[x[1] for x in nb]} | diff={[round(d,4) for d in diffs]}")
wb.close()

# D. PMC9452296 (Dali Li Nature 2022) — check authorship role & full Fig. 2g + Fig 2h vs ED Fig 4a!
print("\n>>> D. Dali Li PMC9452296 (Nature 2022, 10.1038/s41586-022-05140-y)")
p945 = port_by_pmid.get(("C8_3_Dali_Li_ECNU", "36045296"))
if p945:
    aus = [a["name"] for a in p945.get("authors", [])]
    print(f"  Authors ({len(aus)}): last 5 = {aus[-5:]}")
search_pdf_captions("C8_3_Dali_Li_ECNU", "PMC9452296", [r"Fig\.?\s*2[^\n]{0,350}(?:cytotox|kill|1:9|g,)"])

# E. PMC6677882 (Yanan Du Nat Comm 2019) — check Sfigure23, Sfigure20a, Sfigure22b context!
print("\n>>> E. Yanan Du PMC6677882 (Nat Comm 2019, 10.1038/s41467-019-11397-1)")
search_pdf_captions("C8_1_Yanan_Du_Tsinghua", "PMC6677882", [r"(?:Supplementary Fig|Fig\.)[^\n]{0,200}(?:23|endotoxin|20|22)[^\n]{0,200}"])

# F. PMC11695936 (Yanan Du Nat Comm 2025) — check Fig 2 vs Fig S1, Fig 5 vs Fig S5 vs Fig S12!
print("\n>>> F. Yanan Du PMC11695936 (Nat Comm 2025, 10.1038/s41467-024-55048-6)")
search_pdf_captions("C8_1_Yanan_Du_Tsinghua", "PMC11695936", [r"Fig\.?\s*2[^\n]{0,250}chive[^\n]{0,250}", r"Fig\.?\s*5[^\n]{0,250}(?:1\.5\s*h|autoclaved|modulus)[^\n]{0,250}", r"(?:Supplementary|Fig\.)\s*S?1[^\n]{0,200}chive[^\n]{0,200}"])


print("\n=== 3. RENDERING PDF PAGE PREVIEWS FOR TOP VECTOR CANDIDATES ===")
VIS_DIR = OUT / "visual_verify"
VIS_DIR.mkdir(exist_ok=True)
TARGETS_VIS = [
    ("C8_1_Yanan_Du_Tsinghua", "PMC12519209", [7, 4]),
    ("C8_1_Yanan_Du_Tsinghua", "PMID_37037967", [2, 4]),
    ("C8_1_Yanan_Du_Tsinghua", "PMID_40410557", [8, 9]),
    ("C8_1_Yanan_Du_Tsinghua", "PMC12909977", [5]),
    ("C8_3_Dali_Li_ECNU", "PMID_40164763", [8, 9]),
    ("C8_3_Dali_Li_ECNU", "PMID_40461783", [2]),
    ("C8_3_Dali_Li_ECNU", "PMC9984408", [7]),
    ("C8_3_Dali_Li_ECNU", "PMID_42486984", [3]),
    ("C8_3_Dali_Li_ECNU", "PMC13031901", [10]),
]
for lid, pkey, pages in TARGETS_VIS:
    prec = by_key.get((lid, pkey))
    if not prec or not prec.get("pdfs"):
        continue
    doc = pymupdf.open(prec["pdfs"][0])
    for pg in pages:
        if 1 <= pg <= len(doc):
            pix = doc[pg - 1].get_pixmap(dpi=130)
            outp = VIS_DIR / f"{pkey}_p{pg}.png"
            pix.save(str(outp))
    doc.close()
print(f"Rendered PDF page previews to {VIS_DIR}")

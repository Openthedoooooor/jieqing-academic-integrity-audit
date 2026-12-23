import json, os, re, fitz, collections

w1_dir = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser"
outdir = r"d:\coding\论文审查\reports\special_BH9_primers_w2_moesm"

# Check armB_wave2
b = json.load(open(os.path.join(outdir, "armB_wave2_summary.json"), encoding="utf-8"))
print("=== ARM B (Wave-2 Cancer Cell 2017/2016) ===")
print("counts:", b["status_counts"])
for m in b["mismatches"]:
    print(f"  {m['qid']} {m['file']} p{m['page']} | seq={m['seq']} | genes={m['top_genes']} | titles={m['top_titles'][:2]}")

# Load PDF texts lazily for armA_wave1
pdf_cache = {}
def get_page_text(fn, page_num):
    if fn not in pdf_cache:
        p = os.path.join(w1_dir, fn)
        if not os.path.exists(p):
            # recursive search
            found = None
            for root, dirs, files in os.walk(r"d:\coding\论文审查\data\bohuang_campus_downloads"):
                if fn in files:
                    found = os.path.join(root, fn)
                    break
            if not found:
                pdf_cache[fn] = {}
                return ""
            p = found
        doc = fitz.open(p)
        pdf_cache[fn] = {i+1: pg.get_text("text") for i, pg in enumerate(doc)}
    return pdf_cache[fn].get(int(page_num), "")

a = json.load(open(os.path.join(outdir, "armA_wave1_summary.json"), encoding="utf-8"))
print("\n=== ARM A (Wave-1 377 Primers) ===")
print("counts:", a["status_counts"])

# Manual/common alias expansions for quick 1st-pass triage on exact PDF line
extra_alias = {
    "ACTB": ["BETA-ACTIN", "B-ACTIN", "Β-ACTIN", "ACTIN", "ACTB"],
    "GAPDH": ["GAPDH", "G3PDH"],
    "HPRT1": ["HPRT", "HPRT1"],
    "HPRT": ["HPRT", "HPRT1"],
    "PLPP1": ["PPAP2A", "LPP1", "PLPP1"],
    "PLPP2": ["PPAP2C", "LPP2", "PLPP2"],
    "PLPP3": ["PPAP2B", "LPP3", "PLPP3"],
    "CD274": ["PD-L1", "PDL1", "CD274", "B7-H1"],
    "PDCD1": ["PD-1", "PD1", "CD279", "PDCD1"],
    "IFNG": ["IFN-Γ", "IFN-G", "IFNG", "IFN-GAMMA"],
    "TNFA": ["TNF-Α", "TNF-A", "TNF", "TNFA"],
    "TNF": ["TNF-Α", "TNF-A", "TNF", "TNFA"],
    "IL1B": ["IL-1Β", "IL-1B", "IL1B"],
    "IL6": ["IL-6", "IL6"],
    "IL10": ["IL-10", "IL10"],
    "IL12A": ["IL-12", "IL12A", "P35"],
    "IL12B": ["IL-12", "IL12B", "P40"],
    "NOS2": ["INOS", "NOS2"],
    "ARG1": ["ARG1", "ARG-1", "ARGINASE"],
    "PRF1": ["PERFORIN", "PRF1"],
    "GZMB": ["GRANZYME B", "GZMB"],
    "MKI67": ["KI67", "KI-67", "MKI67"],
    "TP53": ["P53", "TP53", "TRP53"],
    "TRP53": ["P53", "TP53", "TRP53"],
    "CDKN1A": ["P21", "CDKN1A"],
    "CDKN2A": ["P16", "CDKN2A", "ARF"],
    "MYC": ["C-MYC", "CMYC", "MYC"],
    "VEGFA": ["VEGF", "VEGFA", "VEGF-A"],
    "TGFB1": ["TGF-Β", "TGF-B", "TGFB1", "TGFB"],
    "GSDME": ["DFNA5", "GSDME"],
    "GSDMD": ["GSDMD"],
    "CASP1": ["CASPASE-1", "CASP1"],
    "CASP3": ["CASPASE-3", "CASP3"],
    "STAT1": ["STAT1"],
    "STAT3": ["STAT3"],
    "STAT5A": ["STAT5", "STAT5A"],
    "STAT5B": ["STAT5", "STAT5B"],
    "PCK1": ["PEPCK", "PCK1"],
    "G6PC": ["G6PC", "G6PASE"],
    "FASN": ["FAS", "FASN"],
    "SLC2A1": ["GLUT1", "SLC2A1"],
    "LDHA": ["LDHA", "LDH-A"],
    "PKM": ["PKM2", "PKM1", "PKM"],
    "HIF1A": ["HIF-1Α", "HIF-1A", "HIF1A"],
    "DDIT3": ["CHOP", "DDIT3"],
    "HSPA5": ["BIP", "GRP78", "HSPA5"],
    "EIF2AK3": ["PERK", "EIF2AK3"],
    "ERN1": ["IRE1", "ERN1"],
    "SQSTM1": ["P62", "SQSTM1"],
    "MAP1LC3B": ["LC3", "LC3B", "MAP1LC3B"],
    "BECN1": ["BECLIN", "BECN1"],
    "BIRC5": ["SURVIVIN", "BIRC5"],
    "BCL2": ["BCL-2", "BCL2"],
    "BCL2L1": ["BCL-XL", "BCL2L1"],
    "CXCL1": ["CXCL1", "KC"],
    "CXCL2": ["CXCL2", "MIP-2"],
    "CXCL5": ["CXCL5", "LIX"],
    "CXCL10": ["CXCL10", "IP-10"],
    "CCL2": ["CCL2", "MCP-1"],
    "CCL5": ["CCL5", "RANTES"],
    "TLR3": ["TLR3"],
    "TLR4": ["TLR4"],
    "KYNU": ["KYNU"],
    "IDO1": ["IDO", "IDO1"],
    "AHR": ["AHR"],
    "TRIB3": ["TRIB3", "TRB3"],
    "SOX2": ["SOX2"],
    "NANOG": ["NANOG"],
    "POU5F1": ["OCT4", "OCT-4", "POU5F1"],
    "KLF4": ["KLF4"],
    "CDH1": ["E-CADHERIN", "CDH1"],
    "CDH2": ["N-CADHERIN", "CDH2"],
    "VIM": ["VIMENTIN", "VIM"],
    "SNAI1": ["SNAIL", "SNAI1"],
    "SNAI2": ["SLUG", "SNAI2"],
    "TWIST1": ["TWIST", "TWIST1"],
    "ZEB1": ["ZEB1"],
    "ZEB2": ["ZEB2"],
    "FOXP3": ["FOXP3"],
    "RORC": ["RORGT", "RORC", "ROR-GT"],
    "TBX21": ["T-BET", "TBET", "TBX21"],
    "GATA3": ["GATA3"],
    "NR4A1": ["NUR77", "NR4A1"],
    "TOX": ["TOX"],
    "ENTPD1": ["CD39", "ENTPD1"],
    "NT5E": ["CD73", "NT5E"],
    "HAVCR2": ["TIM-3", "TIM3", "HAVCR2"],
    "LAG3": ["LAG-3", "LAG3"],
    "TIGIT": ["TIGIT"],
    "CTLA4": ["CTLA-4", "CTLA4"],
    "TCF7": ["TCF-1", "TCF1", "TCF7"],
    "LEF1": ["LEF1"],
    "SLAMF6": ["LY108", "SLAMF6"],
    "S1PR1": ["S1PR1"],
    "MXD4": ["MXD4", "MAD4"],
    "TBP": ["TBP"],
    "PPIA": ["PPIA", "CYCLOPHILIN"],
    "RPLP0": ["RPLP0", "36B4"],
    "UBC": ["UBC", "UBIQUITIN"],
    "B2M": ["B2M", "BETA-2-MICROGLOBULIN"],
    "RPS18": ["18S", "RPS18"],
    "RNA18S1": ["18S"],
}

def clean_sym_match(text_upper, hit_genes):
    for g in hit_genes:
        cands = {g.upper()} | set(extra_alias.get(g.upper(), []))
        for c in cands:
            if len(c) >= 2 and c in text_upper:
                return True, g, c
    return False, None, None

unmatched = []
matched_pdf = 0
for m in a["mismatches"]:
    fn = m["file"]
    pg_num = m["page"]
    seq = m["seq"]
    txt = get_page_text(fn, pg_num)
    if not txt:
        unmatched.append({**m, "pdf_ctx": "PDF_NOT_FOUND"})
        continue
    # Find seq in page text (ignoring whitespace/newlines)
    compact = re.sub(r"\s+", "", txt).upper()
    pos = compact.find(seq[:14].upper())
    # Grab window around raw seq in original text
    raw_idx = txt.upper().find(seq[:10].upper())
    if raw_idx >= 0:
        win = re.sub(r"\s+", " ", txt[max(0, raw_idx-160):min(len(txt), raw_idx+len(seq)+120)])
    else:
        win = re.sub(r"\s+", " ", txt[max(0, pos-180):min(len(txt), pos+180)]) if pos >= 0 else ""
    win_u = win.upper()
    # Also check same page if short table
    ok, g, via = clean_sym_match(win_u, m["top_genes"])
    if not ok:
        # Wider window (prev 350 chars for table rows spanning reverse/forward)
        if raw_idx >= 0:
            win2 = re.sub(r"\s+", " ", txt[max(0, raw_idx-320):min(len(txt), raw_idx+len(seq)+160)])
        else:
            win2 = re.sub(r"\s+", " ", txt[:1000])
        ok, g, via = clean_sym_match(win2.upper(), m["top_genes"])
        if ok:
            matched_pdf += 1
            continue
        # Check if full page mentions ANY of top_genes
        ok_pg, g_pg, via_pg = clean_sym_match(txt.upper(), m["top_genes"])
        unmatched.append({**m, "pdf_ctx": win, "hit_gene_anywhere_on_page": f"{g_pg}({via_pg})" if ok_pg else "NO"})
    else:
        matched_pdf += 1

print(f"After PDF row-window verification: matched_ok={matched_pdf}, remaining_to_inspect={len(unmatched)}")
with open(os.path.join(outdir, "armA_wave1_unmatched_strict.json"), "w", encoding="utf-8") as f:
    json.dump(unmatched, f, indent=2, ensure_ascii=False)

# Print the ones where hit_gene is NOT anywhere on the page FIRST (highest signal!)
high_sig = [u for u in unmatched if u.get("hit_gene_anywhere_on_page") == "NO"]
print(f"\n>>> HIGHEST-SIGNAL (hit gene NOT anywhere on PDF page!): {len(high_sig)}")
for u in high_sig[:40]:
    print(f"  {u['qid']} {u['file']} p{u['page']} | seq={u['seq']} | genes={u['top_genes'][:5]} | ctx={u['pdf_ctx'][:130]}")

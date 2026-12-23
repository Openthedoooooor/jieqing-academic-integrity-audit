#!/usr/bin/env python3
"""
Cluster C90 Step 4e: Final Surgical Verification of the Last 10 Questions (Zero Ambiguity, 0% FP).
"""
import json
import re
import subprocess
from pathlib import Path
import openpyxl
import numpy as np
from scipy import stats

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c90_sweep_results.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
WB_MAP = {(w["pmid"], w["file"]): Path(w["path"]) for w in S3["workbooks"]}

def find_wb(pmid, substr):
    for (pm, fn), p in WB_MAP.items():
        if pm == pmid and substr in fn:
            return p
    return None

def xml_text(pmid):
    xp = XML_DIR / f"{PMAP.get(pmid, {}).get('pmcid', '')}.xml"
    if not xp.exists():
        return ""
    return xp.read_text(encoding="utf-8", errors="ignore")

def xml_plain(pmid):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xml_text(pmid)))

def fetch_html(url):
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", "15", "-A", "Mozilla/5.0", url], capture_output=True, text=True)
    return r.stdout

def get_authors_affils_from_xml_or_html(pmid):
    p = PMAP.get(pmid, {})
    xtxt = xml_text(pmid)
    out = []
    if xtxt:
        affs = {}
        for m in re.finditer(r'<aff[^>]*id="([^"]+)"[^>]*>(.*?)</aff>', xtxt, re.S):
            affs[m.group(1)] = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(2))).strip()
        corresps = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1))).strip()
                    for m in re.finditer(r"<corresp[^>]*>(.*?)</corresp>", xtxt, re.S)]
        contribs = []
        for idx, m in enumerate(re.finditer(r'<contrib[^>]*contrib-type="author"[^>]*>(.*?)</contrib>', xtxt, re.S), 1):
            blk = m.group(1)
            sn = re.search(r"<surname>([^<]+)</surname>", blk)
            gn = re.search(r"<given-names>([^<]+)</given-names>", blk)
            nm = f"{gn.group(1) if gn else ''} {sn.group(1) if sn else ''}".strip()
            rids = re.findall(r'rid="([^"]+)"', blk)
            is_corr = ('corresp="yes"' in m.group(0)) or any("cor" in r.lower() for r in rids)
            a_strs = [affs[r] for r in rids if r in affs]
            contribs.append((idx, nm, is_corr, a_strs))
        return {"source": "PMC_XML", "n": len(contribs), "corresps": corresps, "contribs": contribs}
    # Fallback: PubMed efetch XML for affiliations
    r = subprocess.run(["curl", "-sSL", "--max-time", "15", f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"], capture_output=True, text=True)
    ptxt = r.stdout
    contribs = []
    for idx, m in enumerate(re.finditer(r"<Author[^>]*>(.*?)</Author>", ptxt, re.S), 1):
        blk = m.group(1)
        sn = re.search(r"<LastName>([^<]+)</LastName>", blk)
        gn = re.search(r"<ForeName>([^<]+)</ForeName>", blk)
        nm = f"{gn.group(1) if gn else ''} {sn.group(1) if sn else ''}".strip()
        affs = [re.sub(r"\s+", " ", a).strip() for a in re.findall(r"<Affiliation>([^<]+)</Affiliation>", blk)]
        contribs.append((idx, nm, "@" in " ".join(affs), affs))
    return {"source": "PUBMED_XML", "n": len(contribs), "corresps": [], "contribs": contribs}

# ==============================================================================
# 1. BOMBSHELL CHECK: PMID 41981336 (Nat Neurosci 2026, Min-Hua Luo*) - 1.50000x SEM!!
# ==============================================================================
print("==================== 1. PMID 41981336 (2026 Nat Neurosci, Min-Hua Luo*) 1.50000x SEM ====================")
wbp = find_wb("41981336", "MOESM2")
wb = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
ws = wb["Fig3"]
rows = [list(r) for r in ws.iter_rows(min_row=1, max_row=95, max_col=18, values_only=True)]
wb.close()
print("  Fig3 R1..R4 cols 11..16:", [[r[c] for c in range(10, 16)] for r in rows[:4]])
m_vals = [rows[r][12] for r in range(3, len(rows)) if len(rows[r]) > 12]
o_vals = [rows[r][14] for r in range(3, len(rows)) if len(rows[r]) > 14]
l_vals = [rows[r][11] for r in range(3, len(rows)) if len(rows[r]) > 11]
n_vals = [rows[r][13] for r in range(3, len(rows)) if len(rows[r]) > 13]
print(f"  total_rows={len(rows)} | Col L: {sum(x is not None for x in l_vals)}, M: {sum(x is not None for x in m_vals)}, N: {sum(x is not None for x in n_vals)}, O: {sum(x is not None for x in o_vals)}")
ratios = []
for k in range(min(61, len(rows) - 27)):
    mv = rows[27 + k][12] if len(rows[27 + k]) > 12 else None
    ov = rows[3 + k][14] if len(rows[3 + k]) > 14 else None
    if isinstance(mv, (int, float)) and isinstance(ov, (int, float)) and ov != 0:
        ratios.append((28 + k, 4 + k, mv, ov, mv / ov))
print(f"  M28:M88 / O4:O64 count={len(ratios)} | min_ratio={min(x[4] for x in ratios):.8f} | max_ratio={max(x[4] for x in ratios):.8f}")
for x in ratios[:5] + ratios[-5:]:
    print(f"    M{x[0]}={x[2]:.8f} / O{x[1]}={x[3]:.8f} = {x[4]:.8f}")
# Also check M4:M27!
print("  M4..M27:", [round(rows[r][12], 6) if len(rows[r]) > 12 and isinstance(rows[r][12], (int, float)) else None for r in range(3, min(27, len(rows)))])
print("  O65..end:", [round(rows[r][14], 6) if len(rows[r]) > 14 and isinstance(rows[r][14], (int, float)) else None for r in range(64, len(rows))])
# Check live HTML & authors/affils
html4198 = fetch_html("https://doi.org/10.1038/s41593-026-02254-8")
print("  41981336 retracted?", bool(re.search(r"Retraction Note|has been retracted", html4198, re.I)),
      "correction?", re.findall(r"(Author Correction|Publisher Correction)[^<]{0,80}", html4198, re.I)[:2],
      "corr:", list(dict.fromkeys(re.findall(r'Correspondence to\s*<[^>]+>([^<]+)<', html4198))))
au4198 = get_authors_affils_from_xml_or_html("41981336")
print("  41981336 ION/CEBSIT authors:", [(i, nm, ic, [a[:70] for a in af]) for i, nm, ic, af in au4198["contribs"] if any("Neuroscience" in a or "Brain Science" in a or "CEBSIT" in a for a in af) or i in (1, au4198["n"])])

# ==============================================================================
# 2. AUTHOR CORRECTION CHECKS: PMID 41339550 (Nature 2026) & PMID 40114026 (Nat Metab 2025)
# ==============================================================================
print("\n==================== 2. AUTHOR CORRECTION CHECKS (41339550 & 40114026) ====================")
for pm, doi in [("41339550", "10.1038/s41586-025-09831-0"), ("40114026", "10.1038/s42255-025-01252-7")]:
    html = fetch_html(f"https://doi.org/{doi}")
    links = re.findall(r'href="(/articles/[^"]+)"[^>]*>[^<]*(?:Author Correction|Publisher Correction)[^<]*<', html, re.I)
    if not links:
        links = re.findall(r'(https?://www\.nature\.com/articles/[^"\'<>]+|/articles/s\d+-\d+-\d+-[a-z0-9])', html)
        links = [l for l in links if doi.split("/")[-1] not in l]
    print(f"  PMID {pm} ({doi}) corr links:", links[:4])
    # Also search PubMed for Correction citing this paper
    r = subprocess.run(["curl", "-sSL", "--max-time", "12", f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={pm}[pmid]+OR+({doi}[lid])&retmode=json"], capture_output=True, text=True)
    # Grab snippet around "Author Correction" in HTML
    for m in re.finditer(r"Author Correction", html, re.I):
        snip = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html[max(0, m.start()-120):m.end()+300]))
        print(f"    HTML snippet: {snip[:280]}")
        break
    # If we found an /articles/s... link inside that snippet, fetch it!
    m2 = re.search(r'href="(/articles/s[^"]+)"', html[max(0, html.lower().find("author correction")-200):html.lower().find("author correction")+400])
    if m2:
        chtml = fetch_html("https://www.nature.com" + m2.group(1))
        ctext = re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", chtml, flags=re.S))
        pos = ctext.lower().find("correction to:")
        if pos >= 0:
            print(f"    CORRECTION FULL TEXT ({m2.group(1)}):", ctext[pos:pos+650])
        else:
            print(f"    CORRECTION PAGE ({m2.group(1)}):", ctext[:400])

# ==============================================================================
# 3. PMID 42660953 (Nat Commun 2026, Haishan Yao*) - Fig 4 R144 vs R199 & Supp 9 R250==R251
# ==============================================================================
print("\n==================== 3. PMID 42660953 (Haishan Yao*) Fig 4 & Supp 9 ====================")
wbp = find_wb("42660953", "MOESM4")
wb = openpyxl.load_workbook(wbp, data_only=True, read_only=False)
ws4 = wb["Figure 4"]
for r_idx in (1, 2, 143, 144, 145, 198, 199, 200):
    row = [ws4.cell(r_idx, c).value for c in range(1, 6)]
    print(f"  Fig 4 R{r_idx}: {row}")
ws9 = wb["Supplement 9"]
for r_idx in (1, 2, 3, 249, 250, 251, 252):
    row = [ws9.cell(r_idx, c).value for c in range(1, 12)]
    print(f"  Supp 9 R{r_idx}: {row}")
# Check ALL 102 columns of Supp 9 R250 vs R251
r250 = [ws9.cell(250, c).value for c in range(7, 110)]
r251 = [ws9.cell(251, c).value for c in range(7, 110)]
eq = sum(1 for a, b in zip(r250, r251) if a == b and a is not None)
print(f"  Supp 9 R250 (cell 97) vs R251 (cell 98): {eq}/{sum(x is not None for x in r250)} exact identical cells!")
wb.close()

# ==============================================================================
# 4. PMID 40835610 (Nat Commun 2025, Jiu-Lin Du*) - Fig5h 5-way columns
# ==============================================================================
print("\n==================== 4. PMID 40835610 (Jiu-Lin Du*) Fig5h ====================")
wbp = find_wb("40835610", "MOESM18")
wb = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
ws = wb["Fig5"]
for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=12, min_col=17, max_col=48, values_only=True), 1):
    vals = [round(v, 3) if isinstance(v, float) else (str(v) if v is not None else "") for v in row]
    if any(vals):
        print(f"  R{r_idx:2d}: {vals}")
wb.close()

# ==============================================================================
# 5. PMID 38514666 (Pingping Li / Liangyi Chen) Fig 1b vs Fig 1j + PMID 41387403 Fig 5c vs 5d
# ==============================================================================
print("\n==================== 5. PMID 38514666 Fig 1b/1j & PMID 41387403 Fig 5c/5d ====================")
t3851 = xml_plain("38514666")
for m in re.finditer(r"Fig\.\s*1\s*[:.]?\s*TMAO|Fig\.\s*1[^.]{0,300}j\b", t3851, re.I):
    print("  38514666 Fig1 legend:", t3851[m.start():m.start()+700])
    break
for m in re.finditer(r"\bj\s+[,A-Za-z0-9\s]{5,140}db/db|Fmo3|TMAO", t3851[t3851.find("Fig. 1"):t3851.find("Fig. 1")+2500] if "Fig. 1" in t3851 else ""):
    print("  38514666 Fig1 chunk:", m.group(0)[:180])
    break
# Direct search for 'Fig. 1' caption block in XML
x3851 = xml_text("38514666")
mfig1 = re.search(r'<fig[^>]*id="Fig1"[^>]*>.*?</fig>', x3851, re.S)
if mfig1:
    print("  38514666 <fig id=Fig1>:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", mfig1.group(0)))[:900])

x4138 = xml_text("41387403")
mfig5 = re.search(r'<fig[^>]*id="Fig5"[^>]*>.*?</fig>', x4138, re.S)
if mfig5:
    print("  41387403 <fig id=Fig5>:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", mfig5.group(0)))[:900])
# Compute Spearman r of Fig 5c & Fig 5d WITH vs WITHOUT duplicated bottom 73 rows!
wb5 = openpyxl.load_workbook(find_wb("41387403", "Fig5"), data_only=True, read_only=True)
c_pts = [(r[2], r[3]) for r in wb5["Figure 5c"].iter_rows(min_row=3, max_row=265, max_col=4, values_only=True) if isinstance(r[2], (int, float))]
d_pts = [(r[2], r[3]) for r in wb5["Figure 5d"].iter_rows(min_row=3, max_row=265, max_col=4, values_only=True) if isinstance(r[2], (int, float))]
wb5.close()
print(f"  41387403 Fig 5c n={len(c_pts)} Spearman={stats.spearmanr([x[0] for x in c_pts], [x[1] for x in c_pts]).statistic:.4f} | without last 73: {stats.spearmanr([x[0] for x in c_pts[:190]], [x[1] for x in c_pts[:190]]).statistic:.4f}")
print(f"  41387403 Fig 5d n={len(d_pts)} Spearman={stats.spearmanr([x[0] for x in d_pts], [x[1] for x in d_pts]).statistic:.4f} | without last 73: {stats.spearmanr([x[0] for x in d_pts[:190]], [x[1] for x in d_pts[:190]]).statistic:.4f}")

# ==============================================================================
# 6. PMID 38332012 (USTC Li Bai*) Fig 3k & Fig 8q + PMID 41547848 SF7b vs SF7c exact count
# ==============================================================================
print("\n==================== 6. PMID 38332012 Fig 3k & 8q + PMID 41547848 SF7b/7c ====================")
wb3 = openpyxl.load_workbook(find_wb("38332012", "Fig.3_source_data"), data_only=True, read_only=True)
ws3k = wb3["k"]
rows3k = [list(r) for r in ws3k.iter_rows(min_row=1, max_row=360, max_col=4, values_only=True)]
wb3.close()
print("  38332012 Fig3k R1:", rows3k[0])
match_len = 0
while 163 + match_len < len(rows3k) and 304 + match_len < len(rows3k) and rows3k[163+match_len][1] == rows3k[304+match_len][1] and rows3k[163+match_len][1] is not None:
    match_len += 1
print(f"  38332012 Fig3k Col B R164.. == R305.. exact consecutive length = {match_len} (first={rows3k[163][1]}, last={rows3k[163+match_len-1][1] if match_len else None})")
x3833 = xml_text("38332012")
mfig8 = re.search(r'<fig[^>]*id="Fig8"[^>]*>.*?</fig>', x3833, re.S)
if mfig8:
    print("  38332012 <fig id=Fig8>:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", mfig8.group(0)))[-600:])

# 41547848 SF7b vs SF7c exact column-by-column match count
wb41 = openpyxl.load_workbook(find_wb("41547848", "MOESM12"), data_only=True, read_only=True)
r7b = [list(r) for r in wb41["Supplementary Figure 7b"].iter_rows(min_row=1, max_row=15, max_col=60, values_only=True)]
r7c = [list(r) for r in wb41["Supplementary Figure 7c"].iter_rows(min_row=1, max_row=15, max_col=60, values_only=True)]
wb41.close()
eq_cols = []
for ci in range(1, min(len(r7b[1]), len(r7c[1]))):
    vb = [r7b[ri][ci] for ri in range(1, 13)]
    vc = [r7c[ri][ci] for ri in range(1, 13)]
    if all(x is not None for x in vb) and vb == vc:
        eq_cols.append((ci + 1, r7b[0][ci]))
print(f"  41547848 SF7b vs SF7c EXACT identical columns (all 12 timepoints): count={len(eq_cols)} cols={eq_cols}")

# ==============================================================================
# 7. EXACT AUTHOR AFFILIATIONS & CORRESPONDING ROLES FOR ALL KEY HIT PAPERS
# ==============================================================================
print("\n==================== 7. EXACT AUTHOR AFFILIATIONS & CORRESPONDING ROLES ====================")
for pm in ("42067188", "38332012", "40045031", "41547848", "38693121", "39003281", "41387403", "32989318",
           "41339550", "40664653", "39779911", "40877834", "40114026", "40595466", "41436871", "42711296", "38461326"):
    info = get_authors_affils_from_xml_or_html(pm)
    corrs = [f"#{i}:{nm}" for i, nm, ic, _ in info["contribs"] if ic]
    target_kws = ("Anhui", "Hefei", "USTC", "Science and Technology of China", "Neuroscience", "Brain Science", "CEBSIT", "Peking", "Liangyi", "Hua Wang", "Li Bai")
    matched = [(i, nm, ic, [a[:85] for a in af if any(k.lower() in a.lower() for k in target_kws)])
               for i, nm, ic, af in info["contribs"]
               if i in (1, info["n"]) or ic or any(k.lower() in (" ".join(af) + " " + nm).lower() for k in ("Anhui Medical", "Neuroscience", "CEBSIT", "Liangyi", "Hua Wang", "Li Bai"))]
    print(f"  PMID {pm} ({info['source']}, n={info['n']}) corrs={corrs} xml_corresp={info['corresps'][:1]}")
    for m in matched[:6]:
        print(f"    -> #{m[0]} {m[1]} (corr={m[2]}): {m[3][:1]}")

# ==============================================================================
# 8. CHECK 38461326 Fig 1 vs Fig 4k CAPTION + 42271064 10s bias vs -1 bias + 40595466 p-val recomputation
# ==============================================================================
print("\n==================== 8. FINAL CHECKS: 38461326, 42271064, 40595466 p-val ====================")
x3846 = xml_text("38461326")
for fid in ("Fig1", "Fig4"):
    mf = re.search(rf'<fig[^>]*id="{fid}"[^>]*>.*?</fig>', x3846, re.S)
    if mf:
        print(f"  38461326 {fid}:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", mf.group(0)))[:500])

# Check 42271064 Fig 2 / ED Fig legend for 10s bias vs -1 bias
h4227 = fetch_html("https://doi.org/10.1038/s41586-026-10623-3")
for m in re.finditer(r"10\s*s|inter-trial|bias", re.sub(r"<[^>]+>", " ", h4227), re.I):
    snip = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h4227[max(0, m.start()-60):m.end()+180]))
    if "10" in snip or "trial" in snip.lower():
        print("  42271064 HTML:", snip[:220])
        break

# Recompute 40595466 Fig 4s PLT/RBC Day 0 t-test!
veh_d0 = [0.582, 0.578, 0.579, 0.575, 0.635]
sb4_d0 = [0.592, 0.514, 0.589, 0.544, 0.566]
print("  40595466 Fig 4s Day 0 (PLT/RBC identical data) exact two-sample t-test p =", stats.ttest_ind(veh_d0, sb4_d0).pvalue, "(Sheet reports PLT P=0.1582, RBC P=0.8099!)")
# Also check Fig 4f Day 21 & Day 28 WBC vs RBC t-tests!
wb405 = openpyxl.load_workbook(find_wb("40595466", "MOESM17"), data_only=True, read_only=False)
ws4f = wb405["Fig.4f"]
print("  40595466 Fig 4f RBC p-values R46..R52:", [[ws4f.cell(r, c).value for c in range(2, 5)] for r in range(46, 53)])
wb405.close()

# ==============================================================================
# 9. CHECK HISTORICAL ERRATA KEYS IN STEP 1 JSON!
# ==============================================================================
print("\n==================== 9. HISTORICAL ERRATA IN STEP 1 ====================")
for hub, plist in S1["hub_papers"].items():
    for p in plist:
        if p.get("has_erratum") or p.get("errata") or p.get("erratum_pmids"):
            print(f"  [{hub[:20]}] PMID={p['pmid']} ({p['year']} {p['journal_iso']}) keys={[k for k in p if 'err' in k.lower()]} vals={(p.get('has_erratum'), p.get('errata'), p.get('erratum_pmids'))}")

print("\n=== STEP 4E DONE ===")

import json
import math
import os
import re
import zipfile
from collections import Counter
from xml.etree import ElementTree as ET
import numpy as np
import requests
from scipy import stats

WORK_DIR = os.path.expanduser("~/audit_C142")
with open(os.path.join(WORK_DIR, "02_workbooks_manifest.json"), "r", encoding="utf-8") as f:
    MAN = {r["pmcid"]: r for r in json.load(f)}

SESS = requests.Session()
SESS.headers.update({"User-Agent": "ScientificIntegrityAudit/C142 (academic research)"})


def check_live_status(pmcid):
    rec = MAN[pmcid]
    doi = rec["doi"]
    pmid = rec["pmid"]
    status = {"pmcid": pmcid, "doi": doi, "pmid": pmid, "retracted": False, "errata": []}
    # Crossref
    try:
        r = SESS.get(f"https://api.crossref.org/works/{doi}", timeout=20)
        if r.status_code == 200:
            msg = r.json().get("message", {})
            for upd in msg.get("update-to", []) or []:
                status["errata"].append(upd)
            if msg.get("is-referenced-by-count") is not None:
                status["cites"] = msg["is-referenced-by-count"]
            # Check Crossmark updated-by
            if msg.get("updated-by"):
                status["updated_by"] = msg["updated-by"]
            t = " ".join(msg.get("title") or [])
            if "retract" in t.lower():
                status["retracted"] = True
            status["journal_cr"] = " ".join(msg.get("container-title") or [])
    except Exception as e:
        status["cr_err"] = str(e)
    # PubMed esummary
    if pmid:
        try:
            r = SESS.get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
                params={"db": "pubmed", "id": pmid, "retmode": "json"},
                timeout=20,
            )
            if r.status_code == 200:
                res = r.json().get("result", {}).get(pmid, {})
                pts = [str(x) for x in res.get("pubtype", [])]
                status["pm_pubtype"] = pts
                if any("retract" in p.lower() for p in pts):
                    status["retracted"] = True
                refs = res.get("references", []) or []
                for rf in refs:
                    rt = str(rf.get("reftype", ""))
                    if any(k in rt.lower() for k in ["errat", "retract", "corrig", "correct"]):
                        status["errata"].append(rf)
        except Exception as e:
            status["pm_err"] = str(e)
    return status


def parse_ref(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref)
    c = 0
    for ch in m.group(1):
        c = c * 26 + (ord(ch) - 64)
    return int(m.group(2)) - 1, c - 1


def load_wb(path):
    sheets = {}
    with zipfile.ZipFile(path, "r") as zf:
        names = zf.namelist()
        shared = []
        if "xl/sharedStrings.xml" in names:
            root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root:
                if si.tag.endswith("}si"):
                    shared.append("".join(el.text for el in si.iter() if el.tag.endswith("}t") and el.text))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        r2t = {}
        for rel in rels:
            t = rel.attrib.get("Target", "").lstrip("/")
            if t and not t.startswith("xl/"):
                t = "xl/" + t
            r2t[rel.attrib.get("Id")] = t
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        smap = {}
        for sh in wb.iter():
            if sh.tag.endswith("}sheet"):
                rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
                if rid in r2t:
                    smap[r2t[rid]] = sh.attrib.get("name", "Sheet")
        for sf in sorted([n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n, re.I)]):
            sn = smap.get(sf, os.path.basename(sf))
            grid = {}
            root = ET.fromstring(zf.read(sf))
            for c_el in root.iter():
                if not c_el.tag.endswith("}c"):
                    continue
                ref = c_el.attrib.get("r", "")
                if not ref:
                    continue
                r, c = parse_ref(ref)
                ct = c_el.attrib.get("t", "")
                ft, vt, ist = None, None, None
                for ch in c_el:
                    tg = ch.tag.split("}")[-1]
                    if tg == "f" and ch.text:
                        ft = ch.text.strip()
                    elif tg == "v" and ch.text is not None:
                        vt = ch.text
                    elif tg == "is":
                        ist = "".join(e.text for e in ch.iter() if e.tag.endswith("}t") and e.text)
                val = None
                if ct == "s" and vt is not None:
                    val = shared[int(vt)] if int(vt) < len(shared) else vt
                elif ct == "inlineStr":
                    val = ist
                elif ct == "str":
                    val = vt
                elif vt is not None:
                    try:
                        val = float(vt)
                    except Exception:
                        val = vt
                if val is not None:
                    grid[(r, c)] = (val, ft)
            sheets[sn] = grid
    return sheets


def fetch_caption(pmcid, pattern):
    xp = MAN[pmcid].get("xml_path", "")
    if xp and os.path.exists(xp):
        txt = open(xp, encoding="utf-8", errors="ignore").read()
        plain = re.sub(r"<[^>]+>", " ", txt)
        plain = re.sub(r"\s+", " ", plain)
        ms = [plain[max(0, m.start() - 40) : m.end() + 260] for m in re.finditer(pattern, plain, re.I)]
        return ms[:2]
    # Try Nature HTML
    doi = MAN[pmcid]["doi"]
    if doi.startswith("10.1038/"):
        suf = doi.split("/", 1)[1]
        try:
            r = SESS.get(f"https://www.nature.com/articles/{suf}", timeout=20)
            if r.status_code == 200:
                plain = re.sub(r"<[^>]+>", " ", r.text)
                plain = re.sub(r"\s+", " ", plain)
                ms = [plain[max(0, m.start() - 40) : m.end() + 260] for m in re.finditer(pattern, plain, re.I)]
                return ms[:2]
        except Exception:
            pass
    return []


print("=== 1. LIVE STATUS CHECKS ===")
for pmc in ["PMC11880562", "PMC13376423", "PMC11176302", "PMC13043700", "PMC11393355", "PMC12391551"]:
    st = check_live_status(pmc)
    print(f"  {pmc} | {st['doi']} | journal={st.get('journal_cr','')} | retracted={st['retracted']} | errata={len(st['errata'])} | upd_by={len(st.get('updated_by',[]))}")
    if st.get("updated_by"):
        print("    updated_by:", st["updated_by"])
    if st["errata"]:
        print("    errata:", st["errata"])

print("\n=== 2. DEEP PROOF: HUBU PMC11880562 (Yi Liu) Figure S2 ===")
sheets = load_wb([p for p in MAN["PMC11880562"]["excel_files"] if p.endswith(".xlsx")][0])
s2 = sheets["Figure S2"]
# Compare O (Cas13a-F1), R (Cas13a-F10), U (Cas13a-F12), X (Cas13a-NTC) across ALL rows 12..105
for target_name, tc in [("Cas13a-F10 (R)", 17), ("Cas13a-F12 (U)", 20), ("Cas13a-NTC (X)", 23)]:
    exact_tail = 0
    exact_neg20 = 0
    total = 0
    int_diffs = Counter()
    for r in range(11, 200):
        vo = s2.get((r, 14), (None, None))[0]
        vt = s2.get((r, tc), (None, None))[0]
        if isinstance(vo, (int, float)) and isinstance(vt, (int, float)):
            total += 1
            d = vt - vo
            if abs((vo - math.floor(vo)) - (vt - math.floor(vt))) < 1e-6:
                exact_tail += 1
                if abs(d - round(d)) < 1e-6:
                    int_diffs[int(round(d))] += 1
            if abs(d + 20.0) < 1e-6:
                exact_neg20 += 1
    print(f"  O (Cas13a-F1) vs {target_name}: total={total}, exact_4dp_tail_match={exact_tail}, exact_(-20.000)={exact_neg20}, top_int_diffs={int_diffs.most_common(6)}")
# Also check exact cell match between Fig 3b and Fig 3c
s3b, s3c = sheets.get("Figure 3b", {}), sheets.get("Figure 3c", {})
n_eq_3bc, n_tot_3bc = 0, 0
for (r, c), (vb, _) in s3b.items():
    if isinstance(vb, (int, float)):
        vc = s3c.get((r, c), (None, None))[0]
        if isinstance(vc, (int, float)):
            n_tot_3bc += 1
            if abs(vb - vc) < 1e-9:
                n_eq_3bc += 1
print(f"  Figure 3b vs Figure 3c numeric overlap: {n_eq_3bc}/{n_tot_3bc} identical")
print("  Caption Fig S2:", fetch_caption("PMC11880562", r"Fig\.?\s*S2|Supplementary\s+Fig(?:ure)?\.?\s*2"))

print("\n=== 3. DEEP PROOF: NFU PMC13376423 (Xiaofei Yang) Supp Fig 27 vs 30 ===")
sheets = load_wb([p for p in MAN["PMC13376423"]["excel_files"] if p.endswith(".xlsx")][0])
s27, s30 = sheets["Supplementary Fig. 27"], sheets["Supplementary Fig. 30"]
# Check formulas specifically on those 2 sheets
f27 = sum(1 for (_, _), (_, f) in s27.items() if f is not None)
f30 = sum(1 for (_, _), (_, f) in s30.items() if f is not None)
print(f"  Formulas on Supp Fig 27={f27}, Supp Fig 30={f30}")
# Check ALL pairs between Supp27 (B..F) and Supp30 (B..D)
for c1 in range(1, 6):
    for c2 in range(1, 4):
        xs, ys = [], []
        for r in range(4, 700):
            v1 = s27.get((r, c1), (None, None))[0]
            v2 = s30.get((r, c2), (None, None))[0]
            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                xs.append(v1)
                ys.append(v2)
        if len(xs) >= 100:
            a, b = np.array(xs), np.array(ys)
            corr = float(np.corrcoef(a, b)[0, 1])
            if abs(corr) > 0.999:
                sl, it = np.polyfit(a, b, 1)
                res = b - (sl * a + it)
                print(f"  Supp27 col {c1} ({s27.get((2,c1),('',''))[0]}) vs Supp30 col {c2} ({s30.get((2,c2),('',''))[0]}): n={len(a)}, r={corr:.10f}, slope={sl:.8f}, int={it:.8f}, max_resid={np.max(np.abs(res)):.2e}")
print("  Caption Supp Fig 27/30:", fetch_caption("PMC13376423", r"Supplementary\s+Fig(?:ure)?\.?\s*(?:27|30)"))

print("\n=== 4. DEEP PROOF: JSU Huo/Yan PMC11176302 Fig 2e F vs H ===")
sheets = load_wb([p for p in MAN["PMC11176302"]["excel_files"] if p.endswith(".xlsx")][0])
s2e = sheets["Fig 2e"]
# Check distribution of fractional tails and integer diffs across F vs H
diffs_int = Counter()
n_tot, n_tail, n_even = 0, 0, 0
for r in range(0, 3000):
    vf = s2e.get((r, 5), (None, None))[0]
    vh = s2e.get((r, 7), (None, None))[0]
    if isinstance(vf, (int, float)) and isinstance(vh, (int, float)):
        n_tot += 1
        d = vh - vf
        if abs((vf - math.floor(vf)) - (vh - math.floor(vh))) < 1e-6:
            n_tail += 1
            if abs(d - round(d)) < 1e-6:
                di = int(round(d))
                diffs_int[di] += 1
                if di % 2 == 0:
                    n_even += 1
p_binom = stats.binomtest(n_tail, n_tot, 1e-4, alternative="greater").pvalue if n_tot else 1.0
print(f"  Fig 2e F vs H: total={n_tot}, exact_5dec_tail_match={n_tail}, even_int_diff={n_even}, p_vs_1e-4={p_binom:.2e}")
print(f"  Top integer diffs: {diffs_int.most_common(15)}")
print(f"  All sheets: {list(sheets.keys())}")
print("  Caption Fig 2e:", fetch_caption("PMC11176302", r"Fig\.?\s*2[a-f]|in.?situ|DRIFTS|Raman|XPS|XRD"))
# Also check exact pair F vs J and H vs J
for name, c1, c2 in [("F vs J", 5, 9), ("H vs J", 7, 9), ("B vs D", 1, 3)]:
    nt, nm = 0, 0
    for r in range(0, 3000):
        v1 = s2e.get((r, c1), (None, None))[0]
        v2 = s2e.get((r, c2), (None, None))[0]
        if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
            nt += 1
            if abs((v1 - math.floor(v1)) - (v2 - math.floor(v2))) < 1e-6:
                nm += 1
    print(f"  Control check Fig 2e {name}: exact_tail={nm}/{nt}")

print("\n=== 5. DEEP PROOF: Defu Zeng (China-coauth) PMC13043700 Fig.4!N95 ===")
sheets = load_wb([p for p in MAN["PMC13043700"]["excel_files"] if "MOESM6" in p][0])
f4 = sheets["Fig.4"]
print("  N64..N67:", [(r+1, f4.get((r, 13))) for r in range(63, 67)])
print("  N93..N98:", [(r+1, f4.get((r, 13))) for r in range(92, 98)])
print("  P93..P98:", [(r+1, f4.get((r, 15))) for r in range(92, 98)])
print("  Y170..Y175:", [(r+1, f4.get((r, 24))) for r in range(169, 175)])

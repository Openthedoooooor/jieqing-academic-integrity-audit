#!/usr/bin/env python3
import json, os, re, xml.etree.ElementTree as ET
from collections import Counter

BASE = os.path.expanduser("~/audit_C160")
res = json.load(open(os.path.join(BASE, "results", "forensic_results.json")))
manifest = json.load(open(os.path.join(BASE, "harvest_manifest.json")))

# 1. Clean high-signal Excel triage (strip IEEE-754 000x/999x & trivial x-axis clones)
AXIS_RE = re.compile(r"\b(angle|wavelength|2theta|2θ|time|freq|frequency|energy|voltage|potential|wavenumber|raman|binding|position|m/z|mass|sample|no\.|index|number|x-axis|temp|temperature|scan|step|frame|cycle|q\s*\(|field|magnetic|distance|depth|radius)\b", re.I)

def is_ieee_tail(detail):
    m = re.search(r"tail4='(\d{4})'", detail)
    if not m:
        return False
    t = int(m.group(1))
    return t <= 12 or t >= 9988 or t in (5000, 2500, 7500, 3333, 6667, 1250, 3750, 6250, 8750, 1000, 2000, 3000, 4000, 6000, 7000, 8000, 9000)

det_counts_raw = Counter()
det_counts_clean = Counter()
clean_cands = []

for r in res:
    kept = []
    for f in r["excel_findings"]:
        d = f["detector"]
        det_counts_raw[d] += 1
        det = f["detail"]
        if d == "fractional_tail_null_scored" and is_ieee_tail(det):
            continue
        if d == "exact_column_clone" and AXIS_RE.search(det):
            continue
        if d == "kb_ascending_dec2":
            # skip giant >2000-cell simulation/instrument dumps unless >15% ascending
            m = re.search(r"(\d+)/(\d+)\s*=\s*(\d+\.\d+)%", det)
            if m:
                cnt, tot, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
                if tot > 2000 and pct < 15.0:
                    continue
        if d in ("seeded_stream_constant_ratio", "seeded_stream_affine_1d"):
            # skip obvious KEGG/GSEA GeneRatio or Count/N
            if re.search(r"\b(KEGG|GSEA|GO|pathway)\b", det, re.I):
                continue
            # skip exact 2-digit simple slopes like 1000, 0.001, 100, 0.01, -1, 0.5, 2
            ms = re.search(r"y=([\-0-9\.e+]+)\*x", det)
            if ms:
                sl = abs(float(ms.group(1)))
                if any(abs(sl - k) < 1e-4 for k in (0.001, 0.01, 0.1, 0.5, 2.0, 10.0, 100.0, 1000.0, 1e6, 1e-6)):
                    continue
        det_counts_clean[d] += 1
        kept.append(f)
    if kept:
        clean_cands.append((r, kept))

print("=== RAW vs CLEAN DETECTOR COUNTS ===")
for k, v in det_counts_raw.most_common():
    print(f"  {k:32s}: raw={v:5d} -> clean={det_counts_clean[k]:4d}")

print(f"\n=== PAPERS WITH CLEAN CANDIDATES: {len(clean_cands)} ===")
# Sort by highest priority detectors
PRIO = {
    "decimal_tail_lock": 100,
    "constant_offset_shift": 95,
    "comment_suspicious": 95,
    "imagej_intden_mismatch": 90,
    "any_position_midpoint": 85,
    "row_cohort_duplication": 80,
    "live_formula_avg_literal": 80,
    "kb_ascending_dec2": 75,
    "exact_column_clone": 65,
    "seeded_stream_constant_ratio": 60,
    "seeded_stream_affine_1d": 60,
    "fractional_tail_null_scored": 45,
    "seq6_keyboard_walk": 40,
    "live_formula_offset": 30,
    "live_formula_magic_mult": 30,
}

clean_cands.sort(key=lambda x: -max(PRIO.get(f["detector"], 10) for f in x[1]))
for r, kept in clean_cands:
    top_p = max(PRIO.get(f["detector"], 10) for f in kept)
    # Show non-fractional-tail hits first, plus up to 2 fractional tail hits
    non_ft = [f for f in kept if f["detector"] != "fractional_tail_null_scored"]
    ft = [f for f in kept if f["detector"] == "fractional_tail_null_scored"]
    show = non_ft[:6] + (ft[:2] if not non_ft else [])
    if not show:
        continue
    print(f"\n[{r['hub_id']}] {r['pmcid']} ({r['year']} {r['journal']}) DOI={r['doi']} PI={r['author']} | prio={top_p} kept={len(kept)}")
    for f in show:
        print(f"   * {f['detector']:28s} | {f['wb']} | {f['detail'][:150]}")

# 2. Classic curated ICLAC v14 Table-1 body-only check across ALL 199 XMLs
CURATED_ICLAC = [
    ("SGC-7901", r"(?<![A-Za-z0-9])SGC[\-\s]?7901(?![A-Za-z0-9])", "HeLa"),
    ("BGC-823", r"(?<![A-Za-z0-9])BGC[\-\s]?823(?![A-Za-z0-9])", "HeLa"),
    ("MGC-803", r"(?<![A-Za-z0-9])MGC[\-\s]?803(?![A-Za-z0-9])", "HeLa"),
    ("SMMC-7721", r"(?<![A-Za-z0-9])SMMC[\-\s]?7721(?![A-Za-z0-9])", "HeLa"),
    ("BEL-7402", r"(?<![A-Za-z0-9])BEL[\-\s]?7402(?![A-Za-z0-9])", "HeLa"),
    ("BEL-7404", r"(?<![A-Za-z0-9])BEL[\-\s]?7404(?![A-Za-z0-9])", "HeLa"),
    ("L-02/L02", r"(?<![A-Za-z0-9])L[\-]?02(?![A-Za-z0-9])", "HeLa"),
    ("HL-7702", r"(?<![A-Za-z0-9])HL[\-\s]?7702(?![A-Za-z0-9])", "HeLa"),
    ("QSG-7701", r"(?<![A-Za-z0-9])QSG[\-\s]?7701(?![A-Za-z0-9])", "HeLa"),
    ("GES-1", r"(?<![A-Za-z0-9])GES[\-\s]?1(?![A-Za-z0-9])", "Note: Table 1 check"),
    ("HEp-2/Hep-2", r"(?<![A-Za-z0-9])HE[pP][\-]?2(?![A-Za-z0-9])", "HeLa"),
    ("ECV-304", r"(?<![A-Za-z0-9])ECV[\-\s]?304(?![A-Za-z0-9])", "T24"),
    ("SPC-A-1", r"(?<![A-Za-z0-9])SPC[\-\s]?A[\-\s]?1(?![A-Za-z0-9])", "HeLa"),
    ("HO-8910", r"(?<![A-Za-z0-9])HO[\-\s]?8910(?![A-Za-z0-9])", "HeLa"),
    ("SHG-44", r"(?<![A-Za-z0-9])SHG[\-\s]?44(?![A-Za-z0-9])", "U-87 MG?"),
    ("GLC-82", r"(?<![A-Za-z0-9])GLC[\-\s]?82(?![A-Za-z0-9])", "HeLa"),
    ("Chang liver", r"\bChang\s+[lL]iver\b", "HeLa"),
    ("WISH", r"(?<![A-Za-z0-9])WISH(?![A-Za-z0-9])", "HeLa"),
    ("MDA-MB-435", r"(?<![A-Za-z0-9])MDA[\-\s]?MB[\-\s]?435(?![A-Za-z0-9])", "M14 melanoma"),
    ("HBL-100", r"(?<![A-Za-z0-9])HBL[\-\s]?100(?![A-Za-z0-9])", "SV40 transformed"),
    ("M14", r"(?<![A-Za-z0-9])M14(?![A-Za-z0-9])", "MDA-MB-435"),
    ("QGY-7703", r"(?<![A-Za-z0-9])QGY[\-\s]?7703(?![A-Za-z0-9])", "HeLa"),
    ("QGY-7701", r"(?<![A-Za-z0-9])QGY[\-\s]?7701(?![A-Za-z0-9])", "HeLa"),
    ("MHCC97", r"(?<![A-Za-z0-9])MHCC[\-\s]?97(?![A-Za-z0-9])", "Check"),
    ("SCG-7901", r"(?<![A-Za-z0-9])SCG[\-\s]?7901(?![A-Za-z0-9])", "HeLa"),
    ("T-24/EJ", r"(?<![A-Za-z0-9])ECV304(?![A-Za-z0-9])", "T24"),
    ("KB cell", r"\bKB\s+(?:cell|line|carcinoma)", "HeLa"),
]

print("\n=== CURATED ICLAC v14 TABLE-1 BODY-ONLY HITS ===")
iclac_out = []
for grp in (manifest["arm1"], manifest["arm2"]):
    for hid, recs in grp.items():
        for rec in recs:
            xp = rec.get("xml_path", "")
            if not xp or not os.path.exists(xp): continue
            try:
                body = ET.parse(xp).getroot().find(".//body")
                if body is None: continue
                txt = re.sub(r"\s+", " ", "".join(body.itertext())).strip()
            except Exception:
                continue
            false_auth = bool(re.search(r"ATCC|STR.{0,20}(?:profil|authenticat|verif)|DNA fingerprint", txt, re.I))
            for cname, pat, orig in CURATED_ICLAC:
                ms = re.findall(pat, txt)
                if len(ms) >= 2:
                    m0 = re.search(pat, txt)
                    snip = txt[max(0, m0.start()-40):min(len(txt), m0.end()+60)]
                    print(f"  [{hid}] {rec['pmcid']} ({rec['year']} {rec['journal']}) DOI={rec['doi']} PI={rec['last_author']} | {cname} x{len(ms)} (orig={orig}, auth={false_auth}) | {snip}")
                    iclac_out.append({"hub_id": hid, "pmcid": rec["pmcid"], "pmid": rec.get("pmid",""), "doi": rec["doi"], "year": rec["year"], "journal": rec["journal"], "author": rec["last_author"], "cell_line": cname, "mentions": len(ms), "origin": orig, "false_auth": false_auth, "snippet": snip})

with open(os.path.join(BASE, "results", "curated_iclac_hits.json"), "w") as f:
    json.dump(iclac_out, f, indent=2)
print(f"TOTAL CURATED ICLAC HITS: {len(iclac_out)}")

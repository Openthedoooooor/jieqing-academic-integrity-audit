import json, re
from pathlib import Path

BASE = Path(r"d:\coding\论文审查\reports\cluster_C177_chem_wave2")
alerts_data = json.load(open(BASE / "alerts_C177.json", encoding="utf-8"))

X_WORDS = re.compile(r"\b(potential|voltage|time|strain|temperature|temp|current|binding energy|wavelength|wavenumber|raman|2theta|2\s*theta|angle|ppm|δ|r\s*\(nm\)|cycle|p/p0|frequency|z'|z\")\b", re.I)

def clean_label(s):
    s = str(s or "").strip()
    if ":" in s and " " in s.split(":", 1)[0]:
        pass
    return s

cands = []
for p in alerts_data:
    for a in p["alerts"]:
        h1 = str(a.get("h1") or "")
        h2 = str(a.get("h2") or "")
        # Skip obvious x-axis pairs
        if X_WORDS.search(h1) and X_WORDS.search(h2) and not re.search(r"intensity|counts|absorbance|transmittance|weight loss|heat flow|force|ce\s*\(|capacity|yield|selectivity|conversion|current density|y\b", h1 + " " + h2, re.I):
            continue
        # Score: prioritize exact_block_copy & cross_sheet_exact_copy with different headers, formulas==0
        t = a["type"]
        if t == "constant_offset_shift":
            prio = 2
        elif t in ("exact_block_copy", "cross_sheet_exact_copy"):
            prio = 4 if a.get("formulas_in_wb", -1) == 0 else 2
        elif t in ("constant_ratio", "affine_1d"):
            prio = 3 if a.get("formulas_in_wb", -1) == 0 else 1
        else:
            prio = 1
        # Bonus if headers differ meaningfully
        if h1.split(":")[-1].strip().lower() != h2.split(":")[-1].strip().lower():
            prio += 1
        cands.append({
            "prio": prio,
            "n": a["n"],
            "arm": p["arm"],
            "hub": p["hub"],
            "doi": p["doi"],
            "pi": p["pi_name"],
            "year": p["year"],
            "type": t,
            "wb": a["workbook"],
            "sheet": a["sheet"],
            "c1": a.get("c1"), "c2": a.get("c2"),
            "h1": h1[:45], "h2": h2[:45],
            "f": a.get("formulas_in_wb"),
            "extra": a.get("ratio", a.get("offset", a.get("slope", a.get("max_abs_diff", "")))),
            "sx": a.get("sample_x", [])[:4],
        })

cands.sort(key=lambda x: (-x["prio"], -x["n"]))
print(f"Total filtered candidates: {len(cands)}")
seen_pair = set()
shown = 0
for c in cands:
    key = (c["doi"], c["sheet"], c["type"])
    if key in seen_pair:
        continue
    seen_pair.add(key)
    print(f"P{c['prio']} | [{c['hub']}] {c['doi']} ({c['pi']}, {c['year']}) | {c['type']} | sh='{c['sheet']}' C{c['c1']}/C{c['c2']} n={c['n']} f={c['f']} k={c['extra']}")
    print(f"     H1='{c['h1']}'  vs  H2='{c['h2']}'  sx={c['sx']}")
    shown += 1
    if shown >= 50:
        break

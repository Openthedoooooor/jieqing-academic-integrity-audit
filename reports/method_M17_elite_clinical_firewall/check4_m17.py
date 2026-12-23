import xml.etree.ElementTree as ET
from pathlib import Path

def txt(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""

base = Path.home() / "audit_M17_elite_clinical_firewall/xmls"
targets = [
    ("PMC10335442", ("Table 3",), ("45", "65", "Age")),
    ("PMC8718410", ("Table 3", "Table 4"), ("SCCM",)),
    ("PMC12751522", ("Table 2",), ("12 m", "6 m")),
    ("PMC9980372", ("Table 5",), ("Medication", "Psychological")),
    ("PMC9486453", ("Table 2.", "Table 3."), ("N1", "N2", "Right", "Major")),
    ("PMC11077877", ("Table 3",), ("Subgroup", "Yes", "High", "Moderate")),
]
for pmc, tbls, kws in targets:
    p = base / f"{pmc}.xml"
    if not p.exists():
        print("MISSING", pmc)
        continue
    r = ET.fromstring(p.read_bytes())
    print(f"\n==================== {pmc} ====================")
    for tw in r.findall(".//table-wrap"):
        lbl = txt(tw.find("./label"))
        if lbl in tbls:
            print(f"[{lbl}] CAP: {txt(tw.find('./caption'))[:240]}")
            print(f"  FOOT: {txt(tw.find('./table-wrap-foot'))[:350]}")
            for tr in tw.findall(".//thead/tr")[:3]:
                print("  HDR:", [txt(c) for c in tr])
            shown = 0
            for tr in tw.findall(".//tbody/tr"):
                row = [txt(c) for c in tr]
                if any(k in " ".join(row) for k in kws):
                    print("  ROW:", row[:10])
                    shown += 1
                    if shown >= 5:
                        break

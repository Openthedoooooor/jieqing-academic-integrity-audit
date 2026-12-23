#!/usr/bin/env python3
"""
Focused Zero-FP Verification of C165 Smoking Guns & Borderline Candidates
"""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
from scipy import stats

import importlib.util
spec = importlib.util.spec_from_file_location("s2", Path.home() / "audit_C165" / "02_scan_c165.py")
s2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s2)

BASE_DIR = Path.home() / "audit_C165"
XML_DIR = BASE_DIR / "xmls"
RES_DIR = BASE_DIR / "results"


def main():
    excel_raw = json.loads((RES_DIR / "excel_scan_raw.json").read_text(encoding="utf-8"))
    by_pmc = {r["pmcid"]: r for r in excel_raw}

    # 1. SMOKING GUN: PMC12084612 (Cheng Xiao*, Nat Commun 2025)
    print("=" * 80)
    print("1. SMOKING GUN: PMC12084612 (Cheng Xiao*, Nat Commun 2025)")
    print("=" * 80)
    r = by_pmc["PMC12084612"]
    wp = r["workbooks"][0]["path"]
    wb = s2.parse_xlsx_ooxml(wp)
    print("Core XML:", wb["core"])
    print("Sheets:", list(wb["sheets"].keys()))
    sh4 = wb["sheets"]["Fig 4"]
    cells = sh4["cells"]
    print(f"Fig 4 formula_count={sh4['formula_count']}, numeric_count={sh4['numeric_count']}")
    cols_check = ["K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z","AA","AB","AC","AD","AE"]
    for row in range(1, 20):
        parts = []
        for c in cols_check:
            it = cells.get((row, c))
            if it is not None:
                v, raw, f = it
                ft = f"[f={f}]" if f else ""
                s = str(v)[:18] if not isinstance(v, float) else (raw[:12] if raw else f"{v:.6g}")
                parts.append(f"{c}:{s}{ft}")
        if parts:
            print(f"  r{row:02d}: " + " | ".join(parts[:16]))

    # Count exact matches M vs AA
    matches = 0
    total_pairs = 0
    m_vals, aa_vals = [], []
    m_f, aa_f = 0, 0
    for row in range(3, 25):
        it_m = cells.get((row, "M"))
        it_a = cells.get((row, "AA"))
        if it_m and it_a and isinstance(it_m[0], float) and isinstance(it_a[0], float):
            total_pairs += 1
            m_vals.append(it_m[0])
            aa_vals.append(it_a[0])
            if it_m[2]: m_f += 1
            if it_a[2]: aa_f += 1
            if abs(it_m[0] - it_a[0]) < 1e-12:
                matches += 1
    print(f"\n  EXACT MATCH M vs AA: {matches}/{total_pairs} rows | M formulas={m_f}, AA formulas={aa_f}")
    print(f"  M mean={np.mean(m_vals):.5f}, SD={np.std(m_vals, ddof=1):.5f}")

    # Also check ALL column pairs inside Fig 4 for any other clones!
    all_c = sorted({c for (row, c) in cells.keys()}, key=s2.col_to_idx)
    print("\n  Checking ALL column pairs inside Fig 4 (rows 3..25) for exact >=4 matches:")
    for i in range(len(all_c)):
        for j in range(i + 1, len(all_c)):
            c1, c2 = all_c[i], all_c[j]
            v1 = {row: cells[(row, c1)][0] for row in range(3, 40) if (row, c1) in cells and isinstance(cells[(row, c1)][0], float)}
            v2 = {row: cells[(row, c2)][0] for row in range(3, 40) if (row, c2) in cells and isinstance(cells[(row, c2)][0], float)}
            common = sorted(set(v1) & set(v2))
            if len(common) >= 4:
                eq = sum(1 for row in common if abs(v1[row] - v2[row]) < 1e-10)
                if eq >= 4 and len(set(round(v1[row], 5) for row in common if abs(v1[row] - v2[row]) < 1e-10)) >= 3:
                    h1 = cells.get((1, c1), ("",))[0]
                    h2 = cells.get((2, c1), ("",))[0]
                    k1 = cells.get((1, c2), ("",))[0]
                    k2 = cells.get((2, c2), ("",))[0]
                    print(f"    CLONE {c1}({h1}/{h2}) vs {c2}({k1}/{k2}): {eq}/{len(common)} exact matches!")

    # Read Fig 4 caption from XML
    root = ET.fromstring((XML_DIR / "PMC12084612.xml").read_bytes())
    for fig in root.findall(".//fig"):
        lbl = "".join(fig.find("label").itertext()) if fig.find("label") is not None else ""
        if "4" in lbl:
            cap = " ".join("".join(fig.itertext()).split())
            print(f"\n  XML [{lbl}] caption (first 600 chars): {cap[:600]}")
            break

    # 2. Check Fig 3 <-> Fig. S5 caption & headers
    sh3 = wb["sheets"]["Fig 3"]
    shs5 = wb["sheets"]["Fig. S5"]
    print("\n  Fig 3 header L1:N3:", [(c, r0, sh3["cells"].get((r0, c), ("",))[0]) for r0 in (1,2,3) for c in ("L","M","N")])
    print("  Fig. S5 header AU1:AW3:", [(c, r0, shs5["cells"].get((r0, c), ("",))[0]) for r0 in (1,2,3) for c in ("AU","AV","AW")])

    # 3. PMC11294352 (Mingzhen Yang*, AHMU1) — check P.Value == adj.P.Val in Table S3/S4/S5
    print("\n" + "=" * 80)
    print("2. PMC11294352 (Mingzhen Yang*, Sci Rep 2024, AHMU1)")
    print("=" * 80)
    r2 = by_pmc["PMC11294352"]
    wb2 = s2.parse_xlsx_ooxml(r2["workbooks"][0]["path"])
    for sn in ("Table S3", "Table S4", "Table S5"):
        if sn not in wb2["sheets"]:
            continue
        cs = wb2["sheets"][sn]["cells"]
        n_tot = n_eq = 0
        for row in range(3, 10000):
            e = cs.get((row, "E"))
            f = cs.get((row, "F"))
            if e and f and isinstance(e[0], float) and isinstance(f[0], float):
                n_tot += 1
                if abs(e[0] - f[0]) < 1e-15:
                    n_eq += 1
        print(f"  {sn}: E(P.Value) == F(adj.P.Val) in {n_eq}/{n_tot} rows ({100*n_eq/max(1,n_tot):.2f}%)")

    # 4. PMC11246510 (Zhengrong Li*, NCU1) — MOESM2 Sheet1 keyboard walk check
    print("\n" + "=" * 80)
    print("3. PMC11246510 (Zhengrong Li*, Sci Rep 2024, NCU1) — MOESM2 Sheet1")
    print("=" * 80)
    r3 = by_pmc["PMC11246510"]
    for winfo in r3["workbooks"]:
        if "MOESM2" in winfo["file"]:
            wb3 = s2.parse_xlsx_ooxml(winfo["path"])
            cs = wb3["sheets"]["Sheet1"]["cells"]
            vals = []
            for row in range(1, 20):
                parts = []
                for c in sorted({col for (rr, col) in cs if rr == row}, key=s2.col_to_idx)[:12]:
                    v, raw, f = cs[(row, c)]
                    parts.append(f"{c}:{raw if raw else str(v)[:14]}")
                if parts:
                    print(f"  r{row:02d}: " + " | ".join(parts))

    # 5. PMC9583573 (Chunxiang Qin*, XY3) — Table S3 vs Table S12 row labels
    print("\n" + "=" * 80)
    print("4. PMC9583573 (Chunxiang Qin*, J Transl Med 2022, XY3) — S3 vs S12")
    print("=" * 80)
    r4 = by_pmc["PMC9583573"]
    wb4 = s2.parse_xlsx_ooxml(r4["workbooks"][0]["path"])
    for sn in ("Table S3", "Table S12"):
        cs = wb4["sheets"][sn]["cells"]
        print(f"  [{sn}] title r1={cs.get((1,'A'),('',))[0]}")
        for row in range(5, 10):
            print(f"    r{row}: A={cs.get((row,'A'),('',))[0]} | B={cs.get((row,'B'),('',))[0]} | E={cs.get((row,'E'),('',))[0]}")

    # 6. PMC12528477 (Honghai Xu*, AHMU1) — top decimal tails in GSE189903-All_cell_diff
    print("\n" + "=" * 80)
    print("5. PMC12528477 (Honghai Xu*, Sci Rep 2025, AHMU1) — GSE189903")
    print("=" * 80)
    r5 = by_pmc["PMC12528477"]
    for winfo in r5["workbooks"]:
        if "MOESM3" in winfo["file"]:
            wb5 = s2.parse_xlsx_ooxml(winfo["path"])
            cs = wb5["sheets"]["GSE189903-All_cell_diff"]["cells"]
            for row in range(1, 8):
                parts = [f"{c}:{str(cs[(row,c)][0])[:16]}" for c in sorted({col for (rr,col) in cs if rr==row}, key=s2.col_to_idx)[:10]]
                print(f"  r{row}: " + " | ".join(parts))

    # 7. STR quotes for PMC12917288 (AHMU1) & PMC12869945 (NCU1)
    print("\n" + "=" * 80)
    print("6. STR AUTHENTICATION QUOTES (ICLAC PARADOX CHECK)")
    print("=" * 80)
    for pmcid in ("PMC12917288", "PMC12869945"):
        root = ET.fromstring((XML_DIR / f"{pmcid}.xml").read_bytes())
        txt = " ".join("".join(root.itertext()).split())
        hits = [m.group(0) for m in re.finditer(r"[^.]{0,90}(?:STR\s+(?:profil|authenticat|verif)|ATCC\s+authenticat|misidentified|ICLAC)[^.]{0,90}\.", txt, re.I)]
        print(f"  [{pmcid}]: {hits[:3]}")


if __name__ == "__main__":
    main()

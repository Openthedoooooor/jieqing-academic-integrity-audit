#!/usr/bin/env python3
"""Deep round-2 verification of all C25 hot leads + Nature.com correction checks + XML context."""
import json
import math
import re
import socket
import urllib.request
from collections import defaultdict
from pathlib import Path
import openpyxl
from openpyxl.utils import get_column_letter

_orig = socket.getaddrinfo
socket.getaddrinfo = lambda h, p, f=0, t=0, pr=0, fl=0: _orig(h, p, socket.AF_INET, t, pr, fl)

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu")
XLSX_ROOT = BASE / "downloads/xlsx"
XML_ROOT = BASE / "downloads/xml"


def fetch_url(url, timeout=12):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        return urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", errors="replace")
    except Exception as e:
        return f"ERR:{e}"


def check_nature_status(doi):
    if not doi.startswith("10.1038/"):
        return ("non-nature", "")
    art = doi.split("/", 1)[1]
    html = fetch_url(f"https://www.nature.com/articles/{art}", timeout=10)
    if html.startswith("ERR:"):
        return (html, "")
    flags = []
    for kw in ("Author Correction", "Publisher Correction", "Retraction Note", "Editor's Note", "Expression of Concern", "This article has been retracted"):
        if kw.lower() in html.lower():
            flags.append(kw)
    return (f"OK len={len(html)} flags={flags}", html)


def main():
    # =========================================================================
    # 1. PMID 35953472 (Zusen Fan & Nian Liu, Nat Commun 2022) - FULL WORKBOOK SCAN
    # =========================================================================
    print("=" * 95)
    print("1. PMID 35953472 (Zusen Fan & Nian Liu, Nat Commun 2022)")
    st, _ = check_nature_status("10.1038/s41467-022-32322-z")
    print("  Nature status:", st)
    fp = XLSX_ROOT / "C25A_ZusenFan_IBP/35953472/41467_2022_32322_MOESM4_ESM.xlsx"
    wb = openpyxl.load_workbook(fp, data_only=True)
    # Count exact 3-6 decimal tail matches between Fig. 4b (F3:H12) and Fig. S1e (F29:H38)
    ws4, wss1, wss4 = wb["Fig. 4"], wb["Fig. S1"], wb["Fig. S4"]
    print("\n  [A] Fig. 4b (F3:H12, circTmem241-/- 10 TFs) vs Fig. S1e (F29:H38, shcircRNA 10 circRNAs):")
    n_exact_a, n_tail_a = 0, 0
    for i in range(10):
        g4 = ws4.cell(3 + i, 2).value
        gs1 = wss1.cell(29 + i, 2).value
        diffs = []
        for ci in range(6, 9):
            v1 = float(ws4.cell(3 + i, ci).value)
            v2 = float(wss1.cell(29 + i, ci).value)
            d = round(v2 - v1, 6)
            if abs(d) < 1e-9:
                n_exact_a += 1
            if abs(d * 100 - round(d * 100)) < 1e-6:
                n_tail_a += 1
            diffs.append(f"{v1:.6f}->{v2:.6f} (d={d:+.6f})")
        print(f"    Row {i+1:2d}: {str(g4):8s} vs {str(gs1):14s} | " + " ; ".join(diffs))
    print(f"  => SUMMARY [A]: {n_exact_a}/30 exact identical, {n_tail_a}/30 exact 0.01-multiple tail-locked (incl exact)!")

    print("\n  [B] Fig. S1f (C41:H50, 10 parental genes) vs Fig. S4f (C18:H27, 10 TFs):")
    n_ctrl_eq, n_trt_tail = 0, 0
    for i in range(10):
        g1 = wss1.cell(41 + i, 2).value
        g4 = wss4.cell(18 + i, 2).value
        c_eq = 0
        for ci in range(3, 6):
            if abs(float(wss1.cell(41 + i, ci).value) - float(wss4.cell(18 + i, ci).value)) < 1e-12:
                c_eq += 1
                n_ctrl_eq += 1
        # Check treatment cells (allowing within-row permutation!)
        t1 = [float(wss1.cell(41 + i, ci).value) for ci in range(6, 9)]
        t4 = [float(wss4.cell(18 + i, ci).value) for ci in range(6, 9)]
        # Match each t1 to closest 0.01-multiple diff with t4
        used = set()
        pairs = []
        for x in t1:
            best = None
            for idx, y in enumerate(t4):
                if idx in used:
                    continue
                d = round(x - y, 6)
                if abs(d * 100 - round(d * 100)) < 1e-4:
                    best = (idx, y, d)
                    break
            if best:
                used.add(best[0])
                n_trt_tail += 1
                pairs.append(f"{best[1]:.6f}->{x:.6f}(d={best[2]:+.4f})")
            else:
                pairs.append(f"unmatched:{x:.6f}")
        print(f"    Row {i+1:2d}: {str(g1):10s} vs {str(g4):8s} | shCtrl_eq={c_eq}/3 | Trt: " + " ; ".join(pairs))
    print(f"  => SUMMARY [B]: shCtrl={n_ctrl_eq}/30 bit-for-bit identical (16dp); Trt={n_trt_tail}/30 exact 0.01/0.1-multiple tail-locked!")

    # Also check ALL OTHER sheets in 35953472 for any hidden exact/offset/tail-lock across 6dp numbers!
    tail_map = defaultdict(list)
    for sname in wb.sheetnames:
        ws = wb[sname]
        for r in range(1, ws.max_row + 1):
            for c in range(1, ws.max_column + 1):
                v = ws.cell(r, c).value
                if isinstance(v, float) and not isinstance(v, bool):
                    s = f"{v:.6f}"
                    if "." in s:
                        frac = s.split(".")[1]
                        if frac[-4:] != "0000" and frac[-3:] != "000":
                            tail_map[frac[-4:]].append((sname, f"{get_column_letter(c)}{r}", v))
    pair_counts = defaultdict(int)
    for tail, locs in tail_map.items():
        if len(locs) <= 8:
            sheets_seen = sorted({(x[0], x[1][0]) for x in locs})
            for i in range(len(locs)):
                for j in range(i + 1, len(locs)):
                    if locs[i][0] != locs[j][0]:
                        k = tuple(sorted([locs[i][0], locs[j][0]]))
                        pair_counts[k] += 1
    print("  Top cross-sheet 4-digit decimal-tail collision sheet pairs in 35953472:")
    for k, cnt in sorted(pair_counts.items(), key=lambda x: -x[1])[:8]:
        print(f"    {k}: {cnt} shared 4-digit tails")

    # =========================================================================
    # 2. PMID 30224759 (Zusen Fan & Pingping Zhu, Nat Cell Biol 2018) - Fig 5b!
    # =========================================================================
    print("\n" + "=" * 95)
    print("2. PMID 30224759 (Zusen Fan & Pingping Zhu, Nat Cell Biol 2018) - Fig 5b")
    st, html = check_nature_status("10.1038/s41556-018-0194-0")
    print("  Nature status:", st)
    if html and not html.startswith("ERR:"):
        clean = re.sub(r"<[^>]+>", " ", html)
        clean = re.sub(r"\s+", " ", clean)
        for pat in [r"Fig\.\s*5\b", r"Figure 5\b", r"Ehf KO"]:
            m = re.search(pat, clean)
            if m:
                print(f"  [Nature HTML '{pat}']: ...{clean[max(0, m.start()-50):m.end()+450]}...")
    fp = XLSX_ROOT / "C25A_ZusenFan_IBP/30224759/41556_2018_194_MOESM6_ESM.xlsx"
    wb = openpyxl.load_workbook(fp, data_only=True)
    ws5 = wb["Fig.5"]
    print("  Exact ratios & midpoint residuals in Fig.5!B2:J11:")
    for r in range(2, 12):
        vals = [float(ws5.cell(r, c).value) for c in range(2, 11)]
        b, c, d, e, f, g, h, i, j = vals
        print(
            f"    R{r:2d} | WT: C/B={c/b:.12f}, D/B={d/b:.12f}, mid_err={abs(b-(c+d)/2):.2e} "
            f"| KO1: mid_err={abs(e-(f+g)/2):.2e}, rel={(f-e)/e:.6f} "
            f"| KO2: mid_err={abs(h-(i+j)/2):.2e}, rel={(i-h)/h:.6f}"
        )

    # =========================================================================
    # 3. PMID 34158490 (Jian Zheng & Dongxin Lin, Nat Commun 2021) - FULL SEAHORSE DIFF
    # =========================================================================
    print("\n" + "=" * 95)
    print("3. PMID 34158490 (Jian Zheng & Dongxin Lin, Nat Commun 2021) - FULL SEAHORSE AUDIT")
    st, _ = check_nature_status("10.1038/s41467-021-23904-4")
    print("  Nature status:", st)
    fp = XLSX_ROOT / "C25B_JianZheng_DongxinLin_SYSUCC/34158490/41467_2021_23904_MOESM7_ESM.xlsx"
    wb = openpyxl.load_workbook(fp, data_only=True)
    # Dump headers for every affected table!
    for sname, r1, r2, c1, c2, lbl in [
        ("Fig 2", 68, 76, 1, 20, "Fig 2 Seahorse header (rows 68-76)"),
        ("Fig S3", 45, 53, 1, 14, "Fig S3 Seahorse header (rows 45-53)"),
        ("Fig S9", 29, 36, 14, 24, "Fig S9 Seahorse header (rows 29-36)"),
        ("Fig S10", 1, 9, 14, 25, "Fig S10 top Seahorse header (rows 1-9)"),
        ("Fig S10", 19, 26, 14, 25, "Fig S10 bottom Seahorse header (rows 19-26)"),
        ("Fig S12", 34, 42, 24, 36, "Fig S12 right Seahorse header (rows 34-42)"),
    ]:
        ws = wb[sname]
        print(f"  --- {lbl} ---")
        for r in range(r1, r2 + 1):
            items = [f"{get_column_letter(c)}={repr(ws.cell(r, c).value)[:35]}" for c in range(c1, c2 + 1) if ws.cell(r, c).value is not None]
            if items:
                print(f"    R{r:3d}: " + " | ".join(items))

    # Full block diff:
    # (a) Fig 2 (K73:Q84) vs Fig S10 (P22:V33) -> check ALL 12 rows x 7 cols!
    print("\n  [Block A] Fig 2 (rows 73-84, K..Q) vs Fig S10 (rows 22-33, P..V) diffs:")
    ws2, wss10 = wb["Fig 2"], wb["Fig S10"]
    for dr in range(12):
        r2, r10 = 73 + dr, 22 + dr
        ds = []
        for dc in range(7):
            v1 = ws2.cell(r2, 11 + dc).value
            v2 = wss10.cell(r10, 16 + dc).value
            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                ds.append(f"{v2 - v1:+9.5f}")
            else:
                ds.append(f"   NA    ")
        print(f"    r2={r2:2d}->r10={r10:2d}: " + " | ".join(ds))

    # (b) Fig S9 (Q34:U45) vs Fig S10 (Q6:W17) -> find exact col-to-col constant/tail-lock diffs!
    print("\n  [Block B] Fig S9 (rows 34-45, Q..U) vs Fig S10 (rows 6-17, Q..W) — diffs with same 4-dp tail:")
    wss9 = wb["Fig S9"]
    for c9 in range(17, 25):
        for c10 in range(17, 25):
            diffs = []
            for dr in range(12):
                v1 = wss9.cell(34 + dr, c9).value
                v2 = wss10.cell(6 + dr, c10).value
                if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                    diffs.append(round(v2 - v1, 5))
            if len(diffs) == 12:
                # check how many share the same fractional part mod 1!
                fracs = defaultdict(int)
                for d in diffs:
                    fracs[round(d - math.floor(d), 4)] += 1
                top_f, top_cnt = max(fracs.items(), key=lambda x: x[1])
                if top_cnt >= 4:
                    print(f"    FigS9!{get_column_letter(c9)}34:45 -> FigS10!{get_column_letter(c10)}6:17 | top_frac=.{int(round(top_f*10000)):04d} ({top_cnt}/12) | diffs={diffs}")

    # (c) Fig S3 (rows 50-61, C..I) vs Fig S12 (rows 38-49, Z..AF)
    print("\n  [Block C] Fig S3 (rows 50-61, C..I) vs Fig S12 (rows 38-49, Z..AF) diffs:")
    wss3, wss12 = wb["Fig S3"], wb["Fig S12"]
    for c3, c12 in [(3, 27), (4, 28), (5, 29), (6, 30), (7, 31), (8, 32)]:
        ds = []
        for dr in range(12):
            v1 = wss3.cell(50 + dr, c3).value
            v2 = wss12.cell(38 + dr, c12).value
            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                ds.append(round(v2 - v1, 5))
            else:
                ds.append(None)
        print(f"    FigS3!{get_column_letter(c3)}50:61 -> FigS12!{get_column_letter(c12)}38:49 | diffs={ds}")

    # (d) Fig S12 (rows 78-89, C..N) pairwise tail-locks!
    print("\n  [Block D] Fig S12 (rows 78-89) pairwise diffs with shared 4-dp tail:")
    for c1 in range(3, 18):
        for c2 in range(c1 + 1, 18):
            diffs = []
            for dr in range(12):
                v1 = wss12.cell(78 + dr, c1).value
                v2 = wss12.cell(78 + dr, c2).value
                if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                    diffs.append(round(v2 - v1, 5))
            if len(diffs) == 12:
                fracs = defaultdict(int)
                for d in diffs:
                    fracs[round(d - math.floor(d), 4)] += 1
                top_f, top_cnt = max(fracs.items(), key=lambda x: x[1])
                if top_cnt >= 3:
                    print(f"    FigS12!{get_column_letter(c1)}78:89 -> {get_column_letter(c2)}78:89 | top_frac={top_f:.4f} ({top_cnt}/12) | diffs={diffs}")

    # =========================================================================
    # 4. PMID 37069246 (Jian-Jun Yang co-author, Nat Commun 2023)
    # =========================================================================
    print("\n" + "=" * 95)
    print("4. PMID 37069246 (Jian-Jun Yang co-author, Nat Commun 2023)")
    st, _ = check_nature_status("10.1038/s41467-023-37968-x")
    print("  Nature status:", st)
    fp = XLSX_ROOT / "C25C1_JianJunYang_ZZU_Anesth/37069246/41467_2023_37968_MOESM3_ESM.xlsx"
    wb = openpyxl.load_workbook(fp, data_only=True)
    ws = wb["All Figures"]
    print("  Headers above G766:G805 (rows 745-767, cols A-K):")
    for r in range(745, 768):
        items = [f"{get_column_letter(c)}={repr(ws.cell(r, c).value)[:35]}" for c in range(1, 12) if ws.cell(r, c).value is not None]
        if items:
            print(f"    R{r:3d}: " + " | ".join(items))
    print("  Headers above Z652:Z691 (rows 635-654, cols V-AD):")
    for r in range(635, 655):
        items = [f"{get_column_letter(c)}={repr(ws.cell(r, c).value)[:35]}" for c in range(22, 31) if ws.cell(r, c).value is not None]
        if items:
            print(f"    R{r:3d}: " + " | ".join(items))
    # Check where exact sequence [1, 2.2, 5.2, 1.8, 0.6, 1.4, 0.4, 0.2, 0.4, 4.4] appears in individual sheets!
    target = [1.0, 2.2, 5.2, 1.8, 0.6, 1.4]
    for sname in wb.sheetnames:
        if sname == "All Figures":
            continue
        w = wb[sname]
        for c in range(1, w.max_column + 1):
            colv = [(r, w.cell(r, c).value) for r in range(1, w.max_row + 1)]
            for idx in range(len(colv) - 5):
                vals = [colv[idx + k][1] for k in range(6)]
                if all(isinstance(x, (int, float)) for x in vals):
                    if all(abs(vals[k] - target[k]) < 1e-6 for k in range(6)):
                        r0 = colv[idx][0]
                        hdrs = [w.cell(hr, c).value for hr in range(max(1, r0 - 5), r0) if w.cell(hr, c).value is not None]
                        print(f"  MATCH in sheet '{sname}' col {get_column_letter(c)} starting R{r0} | hdrs={hdrs}")

    # =========================================================================
    # 5. PMID 36906561 (Jian-Jun Yang co-author, J Neuroinflammation 2023)
    # =========================================================================
    print("\n" + "=" * 95)
    print("5. PMID 36906561 (Jian-Jun Yang co-author, J Neuroinflammation 2023) - ALL statcheck hits & authorship")
    p2 = json.loads((BASE / "c25_phase2_audit_complete.json").read_text())
    for pr in p2["paper_results"]:
        if str(pr["pmid"]) == "36906561":
            sc = pr.get("xml_statcheck", {})
            print(f"  statcheck summary: total={sc.get('total_stats')} incons={sc.get('inconsistencies')} dec_err={sc.get('decision_errors')}")
            for item in sc.get("items", []):
                if item.get("inconsistent"):
                    print("   ", item)
        if str(pr["pmid"]) == "37069246":
            sc = pr.get("xml_statcheck", {})
            print(f"  [37069246 statcheck]: total={sc.get('total_stats')} incons={sc.get('inconsistencies')} dec_err={sc.get('decision_errors')}")
            for item in sc.get("items", [])[:10]:
                if item.get("inconsistent"):
                    print("   ", item)
    # Check Jian-Jun Yang's role & corresponding authors in 36906561.xml
    xp = XML_ROOT / "36906561.xml"
    if xp.exists():
        txt = xp.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"<contrib-group>.*?</contrib-group>", txt, re.S)
        if m:
            print("  36906561 contrib-group:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0)))[:700])
        m2 = re.search(r"<author-notes>.*?</author-notes>", txt, re.S)
        if m2:
            print("  36906561 author-notes:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m2.group(0)))[:400])

    # =========================================================================
    # 6. PMID 38832035 (Jianxiang Shi / Keyan Wang, PeerJ 2024) - Cohort Overlap Check!
    # =========================================================================
    print("\n" + "=" * 95)
    print("6. PMID 38832035 (PeerJ 2024) - Cohort design in XML + All-sheet patient overlap")
    xp = XML_ROOT / "38832035.xml"
    if xp.exists():
        txt = xp.read_text(encoding="utf-8", errors="replace")
        clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt))
        for pat in [r"discovery phase", r"validation phase", r"evaluation phase", r"independent"]:
            ms = list(re.finditer(pat, clean, re.I))
            print(f"  [38832035 XML '{pat}': {len(ms)} hits]")
            for m in ms[:3]:
                print("   ", clean[max(0, m.start() - 100):m.end() + 260])

    # =========================================================================
    # 7. PMID 33033616 - NCBI SRA check for SRR5125489, SRR5125490, SRR807703
    # =========================================================================
    print("\n" + "=" * 95)
    print("7. PMID 33033616 - NCBI SRA metadata for SRR5125489, SRR5125490, SRR807703")
    for srr in ("SRR5125489", "SRR5125490", "SRR807703"):
        js = fetch_url(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term={srr}&retmode=json")
        try:
            ids = json.loads(js)["esearchresult"]["idlist"]
            if ids:
                es = fetch_url(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=sra&id={ids[0]}&retmode=json")
                ex = json.loads(es)["result"][ids[0]].get("expxml", "")
                print(f"  {srr}: {ex[:300]}")
        except Exception as e:
            print(f"  {srr}: ERR {e}")

    # =========================================================================
    # 8. Remaining statcheck DEC_ERR across ALL 325 C25 XMLs!
    # =========================================================================
    print("\n" + "=" * 95)
    print("8. ALL statcheck decision_errors across ALL 325 C25 XMLs:")
    for pr in p2["paper_results"]:
        sc = pr.get("xml_statcheck") or {}
        if sc.get("decision_errors", 0) > 0 or sc.get("inconsistencies", 0) >= 5:
            print(f"  [{pr['lab_id'][:10]}] PMID {pr['pmid']} ({pr['pub_year']} {pr['iso_journal']}): total={sc.get('total_stats')} incons={sc.get('inconsistencies')} dec_err={sc.get('decision_errors')}")
            for it in sc.get("items", []):
                if it.get("decision_error"):
                    print("    DEC_ERR:", it)

    # =========================================================================
    # 9. Quick check of 32796851 horizontal offsets, 42778550 FigS2, 34433965 hidden col
    # =========================================================================
    print("\n" + "=" * 95)
    print("9. Quick checks: 32796851 horiz offsets, 42778550 FigS2, 34433965 hidden col B")
    fp42 = XLSX_ROOT / "C25B_JianZheng_DongxinLin_SYSUCC/42778550/41467_2026_72594_MOESM4_ESM.xlsx"
    if fp42.exists():
        wb = openpyxl.load_workbook(fp42, data_only=True)
        for sn in wb.sheetnames:
            if "S2" in sn or "s2" in sn:
                ws = wb[sn]
                print(f"  42778550 {sn} header (rows 1-6, cols K-Q):")
                for r in range(1, 7):
                    items = [f"{get_column_letter(c)}={repr(ws.cell(r, c).value)[:25]}" for c in range(11, 18) if ws.cell(r, c).value is not None]
                    if items:
                        print(f"    R{r}: " + " | ".join(items))
    fp34 = XLSX_ROOT / "C25B_JianZheng_DongxinLin_SYSUCC/34433965/41586_2021_3836_MOESM12_ESM.xlsx"
    if fp34.exists():
        wb = openpyxl.load_workbook(fp34, data_only=True)
        ws = wb["p-value"]
        print("  34433965 p-value sheet rows 1-10:")
        for r in range(1, 11):
            items = [f"{get_column_letter(c)}={repr(ws.cell(r, c).value)[:20]}" for c in range(1, 10) if ws.cell(r, c).value is not None]
            if items:
                print(f"    R{r}: " + " | ".join(items))


if __name__ == "__main__":
    main()

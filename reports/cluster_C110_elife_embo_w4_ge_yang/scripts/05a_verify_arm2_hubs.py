#!/usr/bin/env python3
"""
05a_verify_arm2_hubs.py
Deep cell-by-cell + raw OOXML (<f>/<v>) + PMC XML verification of ALL non-noise
candidates across the 4 Arm-2 Ring-1 Hubs:
  - C110_H1_BaoxueGe_Tongji
  - C110_H2_QifengYang_QiluSDU
  - C110_H3_DaifengCheng_YongyueLu_SCAU (+ statcheck XML verification!)
  - C110_H4_BinLi_SJTU_Immuno
"""
import json, re, zipfile
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C110_elife_embo_w4_ge_yang")
META = BASE / "metadata"
RES = BASE / "results"

audit = json.loads((RES / "c110_raw_excel_audit.json").read_text(encoding="utf-8"))
a2_man = json.loads((META / "arm2_harvest_manifest.json").read_text(encoding="utf-8"))
meta_by_id = {}
for hid, lst in a2_man.items():
    for it in lst:
        meta_by_id[it["paper_id"]] = it

lines = []
def log(s=""):
    lines.append(s)

def col_to_idx(col_str):
    idx = 0
    for c in col_str:
        idx = idx * 26 + (ord(c.upper()) - ord('A') + 1)
    return idx

def parse_range(ref):
    # e.g. Sheet1!B450:B454 or 'Source Data'!C6:C15
    if "!" not in ref:
        return None, None
    sh, rng = ref.rsplit("!", 1)
    sh = sh.strip("'")
    m = re.match(r"([A-Z]+)(\d+):([A-Z]+)(\d+)", rng)
    if not m:
        m1 = re.match(r"([A-Z]+)(\d+)", rng)
        if m1:
            c1, r1 = col_to_idx(m1.group(1)), int(m1.group(2))
            return sh, (c1, r1, c1, r1)
        return sh, None
    return sh, (col_to_idx(m.group(1)), int(m.group(2)), col_to_idx(m.group(3)), int(m.group(4)))

def dump_range(wb_val, wb_f, sheet_name, coords, max_cells=25):
    if sheet_name not in wb_val.sheetnames:
        return f"  [sheet {sheet_name!r} not found]"
    ws_v = wb_val[sheet_name]
    ws_f = wb_f[sheet_name]
    c1, r1, c2, r2 = coords
    # Grab header context (rows 1..min(4, r1-1) at c1..min(c2,c1+2) and row labels at col 1..2)
    hdrs = []
    for hr in range(1, min(6, r1)):
        v = ws_v.cell(hr, c1).value
        if v is not None and str(v).strip():
            hdrs.append(f"R{hr}={str(v).strip()[:45]}")
    # If horizontal range (r1==r2), also grab row label from cols 1..3
    row_lbls = []
    for lc in range(1, min(4, c1)):
        v = ws_v.cell(r1, lc).value
        if v is not None and str(v).strip():
            row_lbls.append(f"C{lc}={str(v).strip()[:45]}")
    vals = []
    n_formulas = 0
    cnt = 0
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            v = ws_v.cell(r, c).value
            f = ws_f.cell(r, c).value
            if isinstance(f, str) and f.startswith("="):
                n_formulas += 1
            if cnt < max_cells:
                if isinstance(f, str) and f.startswith("="):
                    vals.append(f"{v} [F:{f[:35]}]")
                else:
                    vals.append(repr(v))
            cnt += 1
    # Also check first 3 row labels if vertical
    v_lbls = []
    if c1 == c2 and r2 > r1:
        for r in range(r1, min(r2 + 1, r1 + 5)):
            rl = [str(ws_v.cell(r, cc).value)[:25] for cc in range(1, min(3, c1)) if ws_v.cell(r, cc).value is not None]
            if rl:
                v_lbls.append(f"R{r}:{'/'.join(rl)}")
    return f"hdr={hdrs[:3]} row_lbl={row_lbls[:2]} v_lbl={v_lbls[:4]} n={cnt} formulas={n_formulas} vals={vals[:12]}"

def inspect_workbook_findings(paper_dir, rec):
    wb_cache = {}
    def get_wbs(fname):
        if fname not in wb_cache:
            p = paper_dir / fname
            if not p.exists():
                return None, None
            try:
                wb_v = openpyxl.load_workbook(p, data_only=True, read_only=False)
                wb_f = openpyxl.load_workbook(p, data_only=False, read_only=False)
                wb_cache[fname] = (wb_v, wb_f)
            except Exception as e:
                wb_cache[fname] = (None, None)
        return wb_cache[fname]

    # 1. Inspect W3 FRH L1_SMOKING_GUN & F4a
    for fobj in (rec.get("w3_frh_hits") or []):
        fn = fobj["file"]
        for h in (fobj.get("top") or []):
            det = h.get("detector", "")
            if any(k in det for k in ["F1", "F2", "F4c", "F5", "F6", "F4a"]):
                log(f"    [W3 {det} | {h.get('severity')}] {fn} :: sheet={h.get('sheet')} | {h.get('summary') or h.get('detail') or str(h)[:300]}")
                # Dump exact cells if evidence/cells given
                ev = h.get("evidence") or h.get("samples") or h.get("examples")
                if ev:
                    log(f"       evidence: {str(ev)[:360]}")

    # 2. Inspect W2 EF T1/T2/FMM (up to top 4 per file)
    for fobj in (rec.get("w2_ef_hits") or []):
        fn = fobj["file"]
        shown = 0
        for h in (fobj.get("top") or []):
            cat = h.get("category", "")
            if any(k in cat for k in ["tier1", "tier2", "formula_cache"]):
                if shown >= 4:
                    continue
                shown += 1
                title = h.get("title", "")
                log(f"    [W2 {h.get('finding_id')} | {cat}] {fn} (total_ef={fobj['n']}) :: {title}")
                if h.get("summary"):
                    log(f"       summary: {str(h['summary'])[:280]}")
                # Parse two ranges from title if present (A == B or A vs B)
                m = re.search(r":\s*(.+?)\s*(?:==|vs)\s*(.+)$", title)
                if m:
                    rA, rB = m.group(1).strip(), m.group(2).strip()
                    wb_v, wb_f = get_wbs(fn)
                    if wb_v:
                        shA, cA = parse_range(rA)
                        shB, cB = parse_range(rB)
                        if shA and cA:
                            log(f"       A({rA}): {dump_range(wb_v, wb_f, shA, cA)}")
                        if shB and cB:
                            log(f"       B({rB}): {dump_range(wb_v, wb_f, shB, cB)}")

    # 3. Inspect W4 direct non-keyb hits
    w4 = rec.get("w4_direct") or {}
    for k in ["formula_rng_direct", "midpoint_hits", "int_prefix_hits", "const_offset_hits", "ratio_hits", "cross_block_dups"]:
        for h in (w4.get(k) or [])[:5]:
            log(f"    [W4 {k}] {str(h)[:320]}")

    # Close cached wbs
    for wb_v, wb_f in wb_cache.values():
        if wb_v: wb_v.close()
        if wb_f: wb_f.close()

# SPECIAL DEEP DIVE: PMC12623739 (Baoxue Ge Nat Commun 2025 MOESM3 Proteins NC1/NC2/NC3 ratios!)
def special_check_pmc12623739():
    log("\n" + "="*96)
    log("SPECIAL DEEP CHECK: PMC12623739 (Baoxue Ge Nat Commun 2025) MOESM3 & MOESM4")
    log("="*96)
    pdir = BASE / "xlsx_arm2_hubs" / "C110_H1_BaoxueGe_Tongji" / "PMC12623739"
    for fn in sorted(pdir.glob("*.xlsx")):
        log(f"  FILE: {fn.name}")
        wb_v = openpyxl.load_workbook(fn, data_only=True)
        wb_f = openpyxl.load_workbook(fn, data_only=False)
        for sh in wb_v.sheetnames:
            ws_v, ws_f = wb_v[sh], wb_f[sh]
            log(f"    Sheet: {sh} ({ws_v.max_row}x{ws_v.max_column})")
            hdr = [ws_v.cell(1, c).value for c in range(1, min(ws_v.max_column+1, 25))]
            log(f"      Row1 headers: {hdr}")
            # Print rows 2..12 for cols 1..min(20, max_col)
            for r in range(2, min(12, ws_v.max_row+1)):
                row_v = [ws_v.cell(r, c).value for c in range(1, min(ws_v.max_column+1, 20))]
                log(f"      R{r}: {row_v}")
            # If Proteins sheet, check ratio distribution across ALL rows between NC1/NC2/NC3 and treatment cols!
            if sh == "Proteins":
                # Find columns with "Abundances" in row 1
                ab_cols = [(c, str(ws_v.cell(1, c).value)) for c in range(1, ws_v.max_column+1) if ws_v.cell(1, c).value and "abundance" in str(ws_v.cell(1, c).value).lower()]
                log(f"      ALL Abundance cols: {ab_cols}")
                # Check formulas in those cols
                f_cnt = sum(1 for c, _ in ab_cols for r in range(2, min(100, ws_v.max_row+1)) if isinstance(ws_f.cell(r, c).value, str) and ws_f.cell(r, c).value.startswith("="))
                log(f"      Formula count in abundance cols (first 100 rows): {f_cnt}")
                # Check pairwise ratios across ALL rows
                for i in range(len(ab_cols)):
                    for j in range(i+1, len(ab_cols)):
                        c1, h1 = ab_cols[i]
                        c2, h2 = ab_cols[j]
                        ratios = []
                        for r in range(2, ws_v.max_row+1):
                            v1, v2 = ws_v.cell(r, c1).value, ws_v.cell(r, c2).value
                            if isinstance(v1, (int, float)) and isinstance(v2, (int, float)) and v1 > 0 and v2 > 0:
                                ratios.append(round(v2 / v1, 5))
                        if ratios:
                            from collections import Counter
                            mc_val, mc_cnt = Counter(ratios).most_common(1)[0]
                            uniq = len(set(ratios))
                            # Also check within 0.1% of median
                            ratios_s = sorted(ratios)
                            med = ratios_s[len(ratios_s)//2]
                            near = sum(1 for x in ratios if abs(x - med)/med < 0.001)
                            if near / len(ratios) > 0.5:
                                log(f"      [RATIO HIT] C{c1}({h1}) vs C{c2}({h2}): n={len(ratios)} | med_ratio={med} | within_0.1%={near}/{len(ratios)} ({100*near/len(ratios):.1f}%) | exact_mode={mc_val} ({mc_cnt}) | uniq={uniq}")
        wb_v.close(); wb_f.close()

# Run through all 4 Arm-2 hubs
hub_order = [
    "C110_H1_BaoxueGe_Tongji",
    "C110_H2_QifengYang_QiluSDU",
    "C110_H3_DaifengCheng_YongyueLu_SCAU",
    "C110_H4_BinLi_SJTU_Immuno",
]

by_grp = {h: [] for h in hub_order}
for rec in audit:
    if rec["group_id"] in by_grp:
        by_grp[rec["group_id"]].append(rec)

for hid in hub_order:
    log("\n" + "="*96)
    log(f"HUB VERIFICATION: {hid} (n={len(by_grp[hid])})")
    log("="*96)
    for rec in by_grp[hid]:
        # Skip if zero W2/W3/W4 non-keyb hits
        w4 = rec.get("w4_direct") or {}
        has_w4 = any(w4.get(k) for k in ["formula_rng_direct", "midpoint_hits", "int_prefix_hits", "const_offset_hits", "ratio_hits", "cross_block_dups"])
        has_w2 = any(any(x in h.get("category","") for x in ["tier1","tier2","formula_cache"]) for f in (rec.get("w2_ef_hits") or []) for h in (f.get("top") or []))
        has_w3 = bool(rec.get("w3_frh_hits"))
        if not (has_w2 or has_w3 or has_w4):
            continue
        pid = rec["paper_id"]
        m = meta_by_id.get(pid, {})
        log(f"\n  --- {pid} | {m.get('journal')} {m.get('year')} | doi={m.get('doi')} | pos={m.get('target_author_pos')} sen={m.get('is_senior_pos')} | last={m.get('last_authors')} ---")
        log(f"      title: {m.get('title','')[:120]}")
        pdir = BASE / "xlsx_arm2_hubs" / hid / pid
        inspect_workbook_findings(pdir, rec)

special_check_pmc12623739()

# Verify Arm 2 statcheck mismatches directly in PMC XML!
log("\n" + "="*96)
log("ARM 2 STATCHECK XML CONTEXT VERIFICATION (Daifeng Cheng / Yongyue Lu)")
log("="*96)
for pmcid, kw in [("PMC11849186", "5.866"), ("PMC12631853", "11.07"), ("PMC6668852", "0.044"), ("PMC12108471", "2.34")]:
    xp = BASE / "pmc_xml_arm2" / "C110_H3_DaifengCheng_YongyueLu_SCAU" / f"{pmcid}.xml"
    if xp.exists():
        txt = re.sub(r"<[^>]+>", " ", xp.read_text(encoding="utf-8", errors="ignore"))
        txt = re.sub(r"\s+", " ", txt)
        m = re.search(re.escape(kw), txt)
        if m:
            s = max(0, m.start() - 250)
            e = min(len(txt), m.end() + 250)
            log(f"  [{pmcid}] match {kw!r}: ...{txt[s:e]}...")
        else:
            log(f"  [{pmcid}] kw {kw!r} not found in plain text")
    else:
        log(f"  [{pmcid}] XML not found at {xp}")

out = RES / "step5b_arm2_hubs_verify.txt"
out.write_text("\n".join(lines), encoding="utf-8")
print(f"WROTE {out} ({out.stat().st_size} bytes, {len(lines)} lines)")

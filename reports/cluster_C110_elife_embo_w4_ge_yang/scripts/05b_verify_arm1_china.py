#!/usr/bin/env python3
"""
05b_verify_arm1_china.py
Deep cell-by-cell + raw OOXML (<f>/<v>) verification of ALL non-noise
candidates across Arm 1A (eLife China, N=60) and Arm 1B (EMBO Press China, N=60).
"""
import json, re
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C110_elife_embo_w4_ge_yang")
META = BASE / "metadata"
RES = BASE / "results"

audit = json.loads((RES / "c110_raw_excel_audit.json").read_text(encoding="utf-8"))
a1_man = json.loads((META / "arm1_harvest_manifest.json").read_text(encoding="utf-8"))
meta_by_id = {}
for grp, lst in a1_man.items():
    for it in lst:
        meta_by_id[it["paper_id"]] = it

SUBDIR_MAP = {
    "Arm1A_eLife_China": BASE / "xlsx_arm1_elife",
    "Arm1B_EMBO_China": BASE / "xlsx_arm1_embo",
}

def col_to_idx(col_str):
    idx = 0
    for c in col_str:
        idx = idx * 26 + (ord(c.upper()) - ord('A') + 1)
    return idx

def parse_range(ref):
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

def dump_range(wb_val, wb_f, sheet_name, coords, max_cells=12):
    if sheet_name not in wb_val.sheetnames:
        return f"[sheet {sheet_name!r} not found]"
    ws_v, ws_f = wb_val[sheet_name], wb_f[sheet_name]
    c1, r1, c2, r2 = coords
    hdrs = [f"R{hr}={str(ws_v.cell(hr, c1).value).strip()[:40]}" for hr in range(1, min(6, r1)) if ws_v.cell(hr, c1).value is not None]
    rlbls = [f"C{lc}={str(ws_v.cell(r1, lc).value).strip()[:40]}" for lc in range(1, min(4, c1)) if ws_v.cell(r1, lc).value is not None]
    vals, nf, cnt = [], 0, 0
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            v, f = ws_v.cell(r, c).value, ws_f.cell(r, c).value
            if isinstance(f, str) and f.startswith("="):
                nf += 1
            if cnt < max_cells:
                vals.append(f"{v}[F:{f[:35]}]" if isinstance(f, str) and f.startswith("=") else repr(v))
            cnt += 1
    v_lbls = []
    if c1 == c2 and r2 > r1:
        for r in range(r1, min(r2 + 1, r1 + 4)):
            rl = [str(ws_v.cell(r, cc).value)[:25] for cc in range(1, min(3, c1)) if ws_v.cell(r, cc).value is not None]
            if rl:
                v_lbls.append(f"R{r}:{'/'.join(rl)}")
    return f"hdr={hdrs[:3]} rlbl={rlbls[:2]} vlbl={v_lbls[:3]} n={cnt} form={nf} vals={vals}"

def run_cohort(gid, out_path):
    lines = []
    def log(s=""):
        lines.append(s)

    recs = [r for r in audit if r["group_id"] == gid]
    log("="*96)
    log(f"CHINA WAVE-4 VERIFICATION: {gid} (n={len(recs)})")
    log("="*96)
    for rec in recs:
        w4 = rec.get("w4_direct") or {}
        has_w4 = any(w4.get(k) for k in ["formula_rng_direct", "midpoint_hits", "int_prefix_hits", "const_offset_hits", "ratio_hits", "cross_block_dups"])
        has_w2 = any(any(x in h.get("category","") for x in ["tier1","tier2","formula_cache"]) for f in (rec.get("w2_ef_hits") or []) for h in (f.get("top") or []))
        has_w3 = bool(rec.get("w3_frh_hits"))
        if not (has_w2 or has_w3 or has_w4):
            continue
        pid = rec["paper_id"]
        m = meta_by_id.get(pid, {})
        log(f"\n  --- {pid} | {m.get('journal')} {m.get('year')} | doi={m.get('doi')} | last={m.get('last_authors')} ---")
        log(f"      title: {m.get('title','')[:120]}")
        pdir = SUBDIR_MAP[gid] / pid
        wb_cache = {}
        def get_wbs(fn):
            if fn not in wb_cache:
                p = pdir / fn
                if p.exists() and p.stat().st_size < 15_000_000:
                    try:
                        wb_cache[fn] = (openpyxl.load_workbook(p, data_only=True), openpyxl.load_workbook(p, data_only=False))
                    except Exception:
                        wb_cache[fn] = (None, None)
                else:
                    wb_cache[fn] = (None, None)
            return wb_cache[fn]

        # W3 FRH
        for fobj in (rec.get("w3_frh_hits") or []):
            fn = fobj["file"]
            for h in (fobj.get("top") or [])[:5]:
                det = h.get("detector", "")
                if any(k in det for k in ["F1", "F2", "F4c", "F5", "F6", "F4a"]):
                    log(f"    [W3 {det} | {h.get('severity')}] {fn} (n={fobj['n']}) :: sheet={h.get('sheet')} | {str(h.get('summary') or h.get('detail') or h)[:320]}")
                    ev = h.get("evidence") or h.get("samples") or h.get("examples")
                    if ev:
                        log(f"       evidence: {str(ev)[:360]}")

        # W2 EF
        for fobj in (rec.get("w2_ef_hits") or []):
            fn = fobj["file"]
            shown = 0
            for h in (fobj.get("top") or []):
                cat = h.get("category", "")
                if any(k in cat for k in ["tier1", "tier2", "formula_cache"]):
                    if shown >= 4: continue
                    shown += 1
                    title = h.get("title", "")
                    log(f"    [W2 {h.get('finding_id')} | {cat}] {fn} (n={fobj['n']}) :: {title}")
                    if "formula_cache" in cat and h.get("summary"):
                        log(f"       FMM summary: {str(h['summary'])[:320]}")
                    m_r = re.search(r":\s*(.+?)\s*(?:==|vs)\s*(.+)$", title)
                    if m_r:
                        wb_v, wb_f = get_wbs(fn)
                        if wb_v:
                            shA, cA = parse_range(m_r.group(1).strip())
                            shB, cB = parse_range(m_r.group(2).strip())
                            if shA and cA: log(f"       A: {dump_range(wb_v, wb_f, shA, cA)}")
                            if shB and cB: log(f"       B: {dump_range(wb_v, wb_f, shB, cB)}")

        # W4 direct
        for k in ["formula_rng_direct", "midpoint_hits", "int_prefix_hits", "const_offset_hits", "ratio_hits", "cross_block_dups"]:
            for h in (w4.get(k) or [])[:4]:
                log(f"    [W4 {k}] {str(h)[:320]}")

        for wb_v, wb_f in wb_cache.values():
            if wb_v: wb_v.close()
            if wb_f: wb_f.close()

    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"WROTE {out_path} ({out_path.stat().st_size} bytes, {len(lines)} lines)", flush=True)

run_cohort("Arm1A_eLife_China", RES / "step5b_arm1a_elife_verify.txt")
run_cohort("Arm1B_EMBO_China", RES / "step5b_arm1b_embo_verify.txt")

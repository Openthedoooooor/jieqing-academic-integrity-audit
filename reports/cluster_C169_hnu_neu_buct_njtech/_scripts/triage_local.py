import json, re

d = json.load(open(r"d:\coding\论文审查\reports\cluster_C169_hnu_neu_buct_njtech\forensic_raw.json", encoding="utf-8"))

XAXIS_RE = re.compile(
    r"time|wave|2theta|theta|binding|raman|shift|potential|volt|freq|energy|temp|wavenum|degree|deg|position|pos|\bx\b|length|dist|nm|cm-1|kev|\bev\b|\bhz\b|\bmin\b|\bsec\b|hour|cycle|number|idx|index|scan|m/z|retention|mass|angle|ctrl|control|blank|mock|wt|vehicle|fit|sim|calc|theory|ref|standard|baseline|\bbg\b",
    re.I,
)

print("=== 1. DECIMAL TAIL LOCK (HETEROGENEOUS ROUND EDITS) ===")
for er in d["excel_results"]:
    for a in er.get("alerts", []):
        if a["detector"] == "const_offset_tail_lock":
            for s in a.get("sample", []):
                if s.get("type") == "decimal_tail_lock":
                    h1, h2 = str(s.get("h1", "")), str(s.get("h2", ""))
                    print(f"  {er['hub']} {er['pmcid']} ({er['pi_name']}, {er['year']}) | {er['file']} | {s['s1']} c{s['c1']}({h1[:24]}) vs {s['s2']} c{s['c2']}({h2[:24]}) | n_lock={s['n_locked']} deltas={s['sample_deltas']}")

print("\n=== 2. EXACT CONST OFFSET (non-x-axis) ===")
cnt = 0
for er in d["excel_results"]:
    for a in er.get("alerts", []):
        if a["detector"] == "const_offset_tail_lock":
            for s in a.get("sample", []):
                if s.get("type") == "exact_const_offset":
                    h1, h2 = str(s.get("h1", "")), str(s.get("h2", ""))
                    if XAXIS_RE.search(h1) or XAXIS_RE.search(h2):
                        continue
                    cnt += 1
                    if cnt <= 30:
                        print(f"  {er['hub']} {er['pmcid']} ({er['pi_name']}) | {er['file']} | {s['s1']} c{s['c1']}({h1[:24]}) vs {s['s2']} c{s['c2']}({h2[:24]}) | off={s['offset']} n={s['n_high_dp']}")
print(f"  (total non-xaxis exact_const_offset shown/total: {min(cnt,30)}/{cnt})")

print("\n=== 3. EXACT BLOCK CLONE (non-x-axis headers) ===")
cnt = 0
for er in d["excel_results"]:
    for a in er.get("alerts", []):
        if a["detector"] == "exact_block_clone":
            for s in a.get("sample", []):
                h1, h2 = str(s.get("h1", "")), str(s.get("h2", ""))
                if XAXIS_RE.search(h1) or XAXIS_RE.search(h2):
                    continue
                if h1 and h2 and h1.strip().lower() == h2.strip().lower() and s["s1"] != s["s2"]:
                    continue
                cnt += 1
                if cnt <= 35:
                    print(f"  {er['hub']} {er['pmcid']} ({er['pi_name']}) | {er['file']} | {s['s1']} c{s['c1']}({h1[:22]}) vs {s['s2']} c{s['c2']}({h2[:22]}) | eq={s['n_eq']}/{s['n_tot']} ex={s['sample_val']}")
print(f"  (total non-xaxis exact_block_clone shown/total: {min(cnt,35)}/{cnt})")

print("\n=== 4. AFFINE / CONST RATIO (non-trivial slope, non-x-axis) ===")
cnt = 0
TRIVIAL = {1.0, -1.0, 2.0, 0.5, 10.0, 0.1, 100.0, 0.01, 1000.0, 0.001, 1e6, 1e-6}
for er in d["excel_results"]:
    for a in er.get("alerts", []):
        if a["detector"] == "affine_or_const_ratio":
            for s in a.get("sample", []):
                h1, h2 = str(s.get("h1", "")), str(s.get("h2", ""))
                if XAXIS_RE.search(h1) or XAXIS_RE.search(h2):
                    continue
                sl = round(float(s.get("slope", 0)), 4)
                if any(abs(sl - t) < 1e-3 for t in TRIVIAL):
                    continue
                cnt += 1
                if cnt <= 30:
                    print(f"  {er['hub']} {er['pmcid']} ({er['pi_name']}) | {er['file']} | {s['s1']} c{s['c1']}({h1[:22]}) vs {s['s2']} c{s['c2']}({h2[:22]}) | sl={s['slope']} ic={s['intercept']} r={s['r']} n={s['n']} resid={s['max_resid']}")
print(f"  (total non-trivial affine shown/total: {min(cnt,30)}/{cnt})")

print("\n=== 5. LIVE FORMULA CONSTANT ===")
for er in d["excel_results"]:
    for a in er.get("alerts", []):
        if a["detector"] == "live_formula_constant":
            print(f"  {er['hub']} {er['pmcid']} ({er['pi_name']}) | {er['file']} | {a['sample']}")

print("\n=== 6. SEEDED STREAM AFFINE ===")
for er in d["excel_results"]:
    for a in er.get("alerts", []):
        if a["detector"] == "seeded_stream_affine":
            print(f"  {er['hub']} {er['pmcid']} ({er['pi_name']}) | {er['file']} | {a['sample'][:4]}")

print("\n=== 7. ANY POSITION MIDPOINT (ALL) ===")
for er in d["excel_results"]:
    for a in er.get("alerts", []):
        if a["detector"] == "any_position_midpoint":
            print(f"  {er['hub']} {er['pmcid']} ({er['pi_name']}) | {er['file']} | sheet={a['sheet']} n={a['count']} ex={a['sample'][:3]}")

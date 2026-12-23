import json
from collections import Counter
from pathlib import Path

d = json.loads(Path(r"D:\coding\论文审查\reports\cluster_C162_specialty_quartet\audit_raw_c162.json").read_text(encoding="utf-8"))

c = Counter()
for r in d["results"]:
    for f in r["excel_findings"]:
        c[f["detector"]] += 1

print("=== EXCEL FINDINGS BY DETECTOR ===")
for k, v in c.most_common():
    print(f"  {k}: {v}")

print("\n=== ICLAC RAW HITS ===")
for r in d["results"]:
    ih = r["xml_audit"].get("iclac_hits", [])
    if ih:
        print(f"[{r['hub_id']}] {r['pmcid']} ({r['year']} {r['journal']}) PI={r['last_author']}: {len(ih)} hits")
        for h in ih[:5]:
            print("   ", json.dumps(h, ensure_ascii=False)[:260])

priority_dets = [
    "D8_suspicious_comment",
    "D10_imagej_intden_mismatch",
    "D11_double_upload_diff",
    "D5_keyboard_digit_walk",
    "D2_constant_offset_tail_lock",
    "D2_het_int_shift_tail_lock",
    "D3_constant_ratio_zero_f",
    "D3_seeded_stream_affine",
    "D6_patient_row_clone",
    "D7_live_formula_offset",
    "D7_live_formula_mult",
    "D4_any_position_midpoint",
    "D1_exact_block_clone",
    "D12_fractional_tail_null",
]
for det in priority_dets:
    hits = [
        (r["hub_id"], r["pmcid"], r["year"], r["journal"], r["last_author"], f)
        for r in d["results"]
        for f in r["excel_findings"]
        if f["detector"] == det
    ]
    print(f"\n--- {det} ({len(hits)}) ---")
    # Group count by PMCID
    by_p = Counter(h[1] for h in hits)
    print(f"  unique papers={len(by_p)}: {dict(by_p.most_common(12))}")
    shown_p = set()
    shown = 0
    for hid, pmc, yr, j, pi, f in hits:
        if pmc in shown_p and shown >= 8:
            continue
        shown_p.add(pmc)
        print(f"  [{hid}] {pmc} ({yr} {j[:22]}, PI={pi}) | {f['file']} | {f.get('sheet','')} | {f['detail'][:190]}")
        shown += 1
        if shown >= 12:
            break

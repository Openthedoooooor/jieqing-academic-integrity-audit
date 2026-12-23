import json, os, re
from collections import defaultdict

p = r"d:\coding\论文审查\reports\special_BH2_mentors_tongji_lineage\forensic_results_pass1.json"
d = json.load(open(p, "r", encoding="utf-8"))
print(f"WBs={d['n_workbooks_scanned']}, XMLs={d['n_xmls_scanned']}, flagged_WBs={d['n_flagged_wbs']}")

by_paper = defaultdict(list)
for wb in d["flagged_wbs"]:
    m = re.search(r"/xlsx/([^/]+)/(\d+)/", wb["path"])
    if not m:
        continue
    hub, pmid = m.group(1), m.group(2)
    by_paper[(hub, pmid)].append(wb)

print(f"\nUnique flagged papers: {len(by_paper)}\n")
for (hub, pmid), wbs in sorted(by_paper.items()):
    det_counts = defaultdict(int)
    top_examples = []
    for wb in wbs:
        if wb.get("susp_comments"):
            det_counts["susp_comments"] += len(wb["susp_comments"])
            top_examples.append(f"COMMENT {wb['name']}: {wb['susp_comments'][0][:120]}")
        if wb.get("formula_anoms"):
            det_counts["formula_anoms"] += len(wb["formula_anoms"])
            fa = wb["formula_anoms"][0]
            top_examples.append(f"FORMULA {wb['name']} {fa['sheet']}!{fa['cell']}={fa['formula']}")
        for h in wb.get("hits", []):
            det = h["detector"]
            det_counts[det] += 1
            if det in ("constant_shift_tail_lock", "row_constant_shift_tail_lock", "hetero_int_shift_tail_lock", "any_position_midpoint", "kb_ascending_dec2", "keyboard_walk_seq5", "imagej_intden_mismatch", "fractional_tail_null_scored", "drag_fill_plus1", "exact_block_clone"):
                if len(top_examples) < 6:
                    if det == "any_position_midpoint":
                        top_examples.append(f"MIDPOINT {wb['name']} [{h['sheet']}] n={h['count']} ex={h['examples'][0]['vals']}")
                    elif "shift_tail_lock" in det:
                        top_examples.append(f"SHIFT {wb['name']} [{h['sheet']}] n={h['n_matched']} diffs={h['diffs'][:6]} ex={h['examples'][:2]}")
                    elif det == "kb_ascending_dec2":
                        top_examples.append(f"KB_ASC {wb['name']} [{h['sheet']}] {h['asc_count']}/{h['total_2dp']} ({h['frac']*100:.1f}%) p={h['p_value']:.2e}")
                    elif det == "keyboard_walk_seq5":
                        top_examples.append(f"SEQ5 {wb['name']} [{h['sheet']}] n={h['count']} ex={h['examples'][:3]}")
                    elif det == "fractional_tail_null_scored":
                        top_examples.append(f"TAIL4 {wb['name']} [{h['sheet']}] tail={h['top_tail4']} {h['count']}/{h['total_4dp']} p={h['p_value']:.2e}")
                    elif det == "imagej_intden_mismatch":
                        top_examples.append(f"IMAGEJ {wb['name']} [{h['sheet']}] {h['same_n']}/{h['total']} diffs={h['diffs'][:2]}")
                    elif det == "drag_fill_plus1":
                        top_examples.append(f"DRAG+1 {wb['name']} [{h['sheet']}] len={h['len']} ex={h['examples'][:5]}")
                    elif det == "exact_block_clone":
                        top_examples.append(f"CLONE {wb['name']} [{h['sheet']}] n={h['count']} sample={h['sample']}")
    print(f"=== {hub} | PMID {pmid} | flagged_wbs={len(wbs)} | {dict(det_counts)} ===")
    for ex in top_examples[:6]:
        print(f"   {ex}")

import json, re
from collections import defaultdict

m = json.load(open(r"d:\coding\论文审查\reports\special_BH2_mentors_tongji_lineage\harvest_manifest_bh2.json", "r", encoding="utf-8"))
f = json.load(open(r"d:\coding\论文审查\reports\special_BH2_mentors_tongji_lineage\forensic_results_pass2.json", "r", encoding="utf-8"))
by_pmid = {p["pmid"]: p for p in m["papers"]}

by_paper = defaultdict(list)
for wb in f["flagged_wbs"]:
    mm = re.search(r"/xlsx/([^/]+)/(\d+)/", wb["path"])
    if not mm: continue
    hub, pmid = mm.group(1), mm.group(2)
    if hub in ("shu_hsia_chen", "xuetao_cao"):
        by_paper[(hub, pmid)].append(wb)

print(f"Flagged papers in shu_hsia_chen + xuetao_cao: {len(by_paper)}\n")
for (hub, pmid), wbs in sorted(by_paper.items()):
    rec = by_pmid.get(pmid, {})
    dets = defaultdict(int)
    examples = []
    for wb in wbs:
        if wb.get("susp_comments"):
            dets["susp_comments"] += len(wb["susp_comments"])
            examples.append(f"COMMENT {wb['name']}: {wb['susp_comments'][0][:120]}")
        if wb.get("formula_anoms"):
            dets["formula_anoms"] += len(wb["formula_anoms"])
            fa = wb["formula_anoms"][0]
            examples.append(f"FORMULA {wb['name']} {fa['sheet']}!{fa['cell']}={fa['formula']}")
        for h in wb.get("hits", []):
            det = h["detector"]
            dets[det] += 1
            if det in ("constant_shift_tail_lock", "row_constant_shift_tail_lock", "hetero_int_shift_tail_lock", "any_position_midpoint", "kb_ascending_dec2", "keyboard_walk_seq5", "imagej_intden_mismatch", "fractional_tail_null_scored", "drag_fill_plus1", "exact_block_clone"):
                if len(examples) < 6:
                    if det == "any_position_midpoint":
                        examples.append(f"MIDPOINT {wb['name']} [{h['sheet']}] n={h['count']} ex={h['examples'][0]['vals']}")
                    elif "shift_tail_lock" in det:
                        examples.append(f"SHIFT {wb['name']} [{h['sheet']}] n={h['n_matched']} diffs={h['diffs'][:5]} ex={h['examples'][:2]}")
                    elif det == "kb_ascending_dec2":
                        examples.append(f"KB_ASC {wb['name']} [{h['sheet']}] {h['asc_count']}/{h['total_2dp']} p={h['p_value']:.2e}")
                    elif det == "keyboard_walk_seq5":
                        examples.append(f"SEQ5 {wb['name']} [{h['sheet']}] n={h['count']} ex={h['examples'][:3]}")
                    elif det == "fractional_tail_null_scored":
                        examples.append(f"TAIL4 {wb['name']} [{h['sheet']}] tail={h['top_tail4']} {h['count']}/{h['total_4dp']} p={h['p_value']:.2e}")
                    elif det == "imagej_intden_mismatch":
                        examples.append(f"IMAGEJ {wb['name']} [{h['sheet']}] {h['same_n']}/{h['total']} diffs={h['diffs'][:2]}")
                    elif det == "exact_block_clone":
                        examples.append(f"CLONE {wb['name']} [{h['sheet']}] n={h['count']} sample={h['sample']}")
    print(f"=== {hub} | PMID {pmid} | WBH={rec.get('with_bo_huang')} | PURE_US={rec.get('is_pure_us')} | {rec.get('year')} {rec.get('journal')} | {rec.get('author_role')} | {dict(dets)} ===")
    for ex in examples[:6]:
        print(f"   {ex}")

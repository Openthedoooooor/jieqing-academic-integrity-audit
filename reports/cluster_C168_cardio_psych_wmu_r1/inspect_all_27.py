import json
cands = json.load(open(r'd:\coding\论文审查\reports\cluster_C168_cardio_psych_wmu_r1\excel_candidates.json', encoding='utf-8'))
for i, c in enumerate(cands, 1):
    fd = c.get('findings') or {}
    if not isinstance(fd, dict): continue
    print(f"\n=== #{i} [{c.get('hub_id')}] {c.get('pmcid')} score={c.get('score')} wb={c.get('parsed_workbooks')} | {c.get('pi_name')} ===")
    for k in ('exact_clones', 'constant_offsets', 'constant_ratio_affine', 'midpoints', 'live_fab_formulas', 'comments', 'imagej', 'double_upload', 'patient_row_clones', 'keyboard_walks'):
        items = fd.get(k) or []
        if not items: continue
        if k == 'keyboard_walks':
            # Only print binomial keyboard walks (skip random single SEQ6 floats unless multiple)
            nonseq = [x for x in items if isinstance(x, dict) and x.get('kind') != 'SEQ6']
            if nonseq:
                print(f"  [{k}:binomial n={len(nonseq)}]")
                for x in nonseq[:4]:
                    print("    ", json.dumps(x, ensure_ascii=False)[:260])
            else:
                print(f"  [{k}:SEQ6_only n={len(items)}]")
        else:
            print(f"  [{k} n={len(items)}]")
            for x in items[:4]:
                print("    ", json.dumps(x, ensure_ascii=False)[:280])

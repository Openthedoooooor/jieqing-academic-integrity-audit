import json
cands = json.load(open(r'd:\coding\论文审查\reports\cluster_C168_cardio_psych_wmu_r1\excel_candidates.json', encoding='utf-8'))
print(f"Total score>0 Excel papers: {len(cands)}")
for i, c in enumerate(cands, 1):
    pmcid = c.get('pmcid','')
    hub = c.get('hub_id','')
    pi = c.get('pi_name','')
    sc = c.get('score',0)
    wb = c.get('parsed_workbooks',0)
    fc = c.get('total_formulas',0)
    fd = c.get('findings') or {}
    if isinstance(fd, dict):
        summary = {k: len(v) for k, v in fd.items() if v}
        print(f"{i:2d}. [{hub:14s}] {pmcid} score={sc:3d} wb={wb:2d} f={fc:4d} | {pi:20s} | {summary}")
        if i <= 16:
            for k, v in fd.items():
                if not v: continue
                items = v if isinstance(v, list) else [v]
                for it in items[:2]:
                    print(f"     [{k}] {str(it)[:200]}")
    else:
        print(f"{i:2d}. [{hub:14s}] {pmcid} score={sc:3d} wb={wb:2d} f={fc:4d} | {pi:20s} | {str(fd)[:120]}")

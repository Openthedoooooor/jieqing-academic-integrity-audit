import json
from pathlib import Path

OUT = Path(r"d:\coding\论文审查\reports\red_team_ADV9_nature_flagships_sample40")
dv = json.loads((OUT / "adv9_deep_verify.json").read_text(encoding="utf-8"))
lines = []
for aid in sorted(dv):
    d = dv[aid]
    lines.append(f"=== {aid} | {d['doi']} | xlsx:{d['total_xlsx']} | tot_f:{d['wb_total_f_all']} | hit_wbs:{d['hit_wbs']} ===")
    for w in d["workbooks"]:
        if not w["hits"] and not w["kw_2dp_walk"]:
            continue
        lines.append(f"  WB: {w['file']} (wb_f={w['wb_f']}, sheets={w['sheet_f_count']}, zero_f={w['sheets_zero_f']}, mod_by='{w['mod_by']}')")
        if w["kw_2dp_walk"]:
            tot, wh, ah = w["kw_2dp_walk"]
            lines.append(f"    KW_WALK: {wh}/{tot} ({wh/tot:.1%}), adj={ah}/{tot} ({ah/tot:.1%})")
        for sn, h in list(w["hits"].items())[:4]:
            if h["exact"]:
                for e in h["exact"][:2]:
                    lines.append(f"    [{sn} f={h['sheet_f']}] EXACT({e['orient']}) {e['n_eq']}/{e['n_common']} f_any={e['f_any']}: {e['a']} == {e['b']} sample={e['sample']}")
            if h["offset"]:
                for o in h["offset"][:2]:
                    lines.append(f"    [{sn} f={h['sheet_f']}] OFFSET {o['k']}/{o['n_common']} d={o['delta']} f_any={o['f_any']}: {o['a']} -> {o['b']}")
            if h["ratio"]:
                for r in h["ratio"][:2]:
                    lines.append(f"    [{sn} f={h['sheet_f']}] RATIO {r['k']}/{r['n']} x={r['ratio']} f_any={r['f_any']}: {r['a']} -> {r['b']}")

(OUT / "adv9_deep_summary.txt").write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote adv9_deep_summary.txt ({len(lines)} lines)")

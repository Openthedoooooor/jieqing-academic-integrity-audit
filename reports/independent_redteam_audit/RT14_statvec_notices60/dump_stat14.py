import json, math, re
from scipy import stats

d = json.load(open(r'd:\coding\论文审查\reports\independent_redteam_audit\RT14_statvec_notices60\stat14_parsed.json', encoding='utf-8'))
out = []
for p in d:
    out.append('='*80)
    out.append(f"{p['pmcid']} | {p['doi']} | {p['journal']} ({p['pub_year']})")
    kws = [f"{h['kw']}({h['count']})" for h in p['stat_methods_hits']]
    out.append("  METHODS KWS: " + ", ".join(kws))
    for lg in p['legends']:
        out.append(f"  LEGEND [{lg['needle']}]: {lg['ctx']}")
    for t in p['tables']:
        out.append(f"\n  [{t['label']}] {t['caption']}")
        if t['footnote']:
            out.append(f"    FOOT: {t['footnote']}")
        for r in t['rows'][:20]:
            out.append("    " + " | ".join(c[:26] for c in r[:12]))
open(r'd:\coding\论文审查\reports\independent_redteam_audit\RT14_statvec_notices60\stat14_dump.txt', 'w', encoding='utf-8').write('\n'.join(out))
print("WROTE", len(out), "lines")

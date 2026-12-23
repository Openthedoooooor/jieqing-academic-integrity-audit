import json
import os
import re

OUT_DIR = r'd:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census'
targets = json.load(open(os.path.join(OUT_DIR, 'adv14_targets_enriched.json'), encoding='utf-8'))
ev_list = json.load(open(os.path.join(OUT_DIR, 'adv14_r2_evidence.json'), encoding='utf-8'))

ev_by_doi = {e['doi'].lower().strip(): e for e in ev_list}

def pick_tables(claim, tables):
    """Pick table(s) referenced in claim, or first few tables."""
    if not tables:
        return []
    nums = set(re.findall(r'table\s*(\d+|[ivx]+)', claim, flags=re.I))
    # Roman numeral map
    rmap = {'i': '1', 'ii': '2', 'iii': '3', 'iv': '4', 'v': '5', 'vi': '6', 'vii': '7', 'viii': '8', 'ix': '9', 'x': '10'}
    norm_nums = set()
    for n in nums:
        nl = n.lower()
        norm_nums.add(rmap.get(nl, nl))
    picked = []
    for t in tables:
        lbl = (t.get('label') or '').lower()
        m = re.search(r'(\d+|[ivx]+)\b', lbl)
        if m:
            tn = rmap.get(m.group(1), m.group(1))
            if tn in norm_nums:
                picked.append(t)
    if not picked:
        picked = tables[:2]
    return picked[:3]

def fmt_table(t, max_rows=32):
    out = [f"  >> {t['label']} | {t['caption'][:180]} (rows={t['n_rows']}, cols={t['n_cols']})"]
    rows = t.get('rows', [])
    for ri, r in enumerate(rows[:max_rows]):
        out.append(f"    R{ri:02d}: " + " | ".join(c[:45] for c in r))
    if len(rows) > max_rows:
        out.append(f"    ... ({len(rows) - max_rows} more rows)")
    if t.get('footnote'):
        out.append(f"    FOOT: {t['footnote'][:280]}")
    return out

cards = []
print('=== LIVE STATUS NON-CLEAN OR XML MISSING ===')
for i, t in enumerate(targets, 1):
    ev = ev_by_doi.get(t['doi'].lower().strip(), {})
    ls = ev.get('live_status', 'UNKNOWN')
    xs = ev.get('xml_ev', {}).get('status', 'MISSING')
    if ls != 'CLEAN' or xs != 'OK':
        print(f"  #{i:2d} [{t['stream_bucket']}] {t['doi']} {t['pmcid']} live={ls} flags={ev.get('live_flags')} xml={xs}")
        if ls != 'CLEAN':
            print(f"      CR={ev.get('crossref',{}).get('notices')}")
            print(f"      PM={ev.get('pubmed',{}).get('comments')}")

    h = t['orig_hits'][0] if t.get('orig_hits') else {}
    rule = h.get('primary_rule') or h.get('check_type') or h.get('subtypes') or h.get('detector') or ''
    claim = (h.get('summary_en') or h.get('summary_zh_or_en') or h.get('evidence') or '').replace('\n', ' ')
    lines = [
        f"====================================================================",
        f"#{i:02d} [{t['stream_bucket']}] {t['doi']} | {t['pmcid']} | PMID={ev.get('pmid','')} | {t['source_streams'].split(';')[0]}",
        f"LIVE={ls} {ev.get('live_flags',[])} | XML={xs} (n_tables={ev.get('xml_ev',{}).get('n_tables',0)}) | RULE={rule}",
        f"TITLE: {ev.get('xml_ev',{}).get('article_title') or t['title']}",
        f"CLAIM: {claim}",
    ]
    if ls != 'CLEAN':
        lines.append(f"  CR_NOTICES: {ev.get('crossref',{}).get('notices')}")
        lines.append(f"  PM_COMMENTS: {ev.get('pubmed',{}).get('comments')}")

    xe = ev.get('xml_ev', {})
    if xe.get('status') == 'OK':
        if 'statcheck' in rule.lower():
            for pi, p in enumerate(xe.get('matched_paras', [])[:6]):
                lines.append(f"  PARA{pi}: {p}")
        else:
            pt = pick_tables(claim, xe.get('tables', []))
            for tb in pt:
                lines.extend(fmt_table(tb, max_rows=32))
            if xe.get('matched_paras') and ('f1' in rule.lower() or 'accuracy' in rule.lower()):
                for pi, p in enumerate(xe.get('matched_paras', [])[:4]):
                    lines.append(f"  PARA{pi}: {p}")
    cards.append('\n'.join(lines))

# Split into 3 chunks of ~19 cards each
for ci, start in enumerate([0, 19, 38], 1):
    chunk = cards[start:start+19]
    path = os.path.join(OUT_DIR, f'cards_part{ci}.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(chunk))
    print(f'Wrote {path}: {len(chunk)} cards, {os.path.getsize(path)/1024:.1f} KB')

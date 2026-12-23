#!/usr/bin/env python3
import json, os, re, subprocess, xml.etree.ElementTree as ET

CACHE = '/home/auditor/adv14_census/xml_cache'

def local_tag(t): return t.split('}')[-1] if '}' in t else t
def clean(s): return re.sub(r'\s+', ' ', (s or '')).strip()
def etext(el): return clean(''.join(el.itertext()))

def parse_tbl(t_el):
    grid, trs, max_c = {}, [], 0
    for c in t_el:
        lt = local_tag(c.tag).lower()
        if lt in ('thead', 'tbody', 'tfoot'):
            for sub in c:
                if local_tag(sub.tag).lower() == 'tr': trs.append(sub)
        elif lt == 'tr': trs.append(c)
    for ri, tr in enumerate(trs):
        ci = 0
        for cell in tr:
            if local_tag(cell.tag).lower() not in ('td', 'th'): continue
            while (ri, ci) in grid: ci += 1
            rs = max(1, min(50, int(cell.attrib.get('rowspan', '1') or 1)))
            cs = max(1, min(50, int(cell.attrib.get('colspan', '1') or 1)))
            txt = etext(cell)
            for dr in range(rs):
                for dc in range(cs):
                    grid[(ri+dr, ci+dc)] = txt if (dr==0 and dc==0) else ''
            ci += cs
            if ci > max_c: max_c = ci
    return [[grid.get((r, c), '') for c in range(max_c)] for r in range(len(trs))]

def show_tables(pmcid, label_match=None, grep=None):
    p = os.path.join(CACHE, f'{pmcid}.xml')
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        print(f'[{pmcid}] MISSING')
        return
    root = ET.parse(p).getroot()
    print(f'\n========== {pmcid} ==========')
    for tw in root.iter():
        if local_tag(tw.tag) != 'table-wrap': continue
        lbl = etext(next((c for c in tw if local_tag(c.tag) == 'label'), ET.Element('x')))
        cap = etext(next((c for c in tw if local_tag(c.tag) == 'caption'), ET.Element('x')))
        if label_match and not re.search(label_match, lbl, re.I): continue
        t_el = next((c for c in tw.iter() if local_tag(c.tag) == 'table'), None)
        if t_el is None: continue
        rows = parse_tbl(t_el)
        if grep:
            matched = [f'R{i:02d}: ' + ' | '.join(c[:40] for c in r) for i, r in enumerate(rows) if re.search(grep, ' '.join(r), re.I)]
            if matched:
                print(f'>> {lbl}: {cap[:120]}')
                print('   HDR:', ' | '.join(rows[0][:12]))
                for m in matched[:15]: print('  ', m)
        else:
            print(f'>> {lbl}: {cap[:120]} ({len(rows)} rows)')
            for i, r in enumerate(rows[:30]):
                print(f'  R{i:02d}: ' + ' | '.join(c[:40] for c in r))

# 1. Retry 3 SSL-EOF XMLs using curl
for pmc in ['PMC13217956', 'PMC13879278', 'PMC12486567']:
    out = os.path.join(CACHE, f'{pmc}.xml')
    if not os.path.exists(out) or os.path.getsize(out) < 1500:
        url1 = f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML'
        subprocess.run(['curl', '-sL', '--max-time', '40', url1, '-o', out])
        if not os.path.exists(out) or os.path.getsize(out) < 1500:
            num = pmc.replace('PMC', '')
            url2 = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml'
            subprocess.run(['curl', '-sL', '--max-time', '40', url2, '-o', out])
    print(f'RETRY {pmc}: {os.path.getsize(out) if os.path.exists(out) else 0} bytes')

# 2. Check #22 DOI lookup
epmc = subprocess.check_output(['curl', '-sL', '--max-time', '20', 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41467-025-59664-8&format=json']).decode('utf-8', 'replace')
try:
    d = json.loads(epmc)
    rl = d.get('resultList', {}).get('result', [])
    print('#22 EPMC:', [(r.get('pmcid'), r.get('pmid'), r.get('isOpenAccess'), r.get('inPMC')) for r in rl])
except Exception as e:
    print('#22 EPMC ERR:', e)

# 3. Inspect retry tables
show_tables('PMC13217956', label_match=r'1\b', grep=r'94|56|61|211|smok')
show_tables('PMC13879278', grep=r'0\.61|61\.|0\.67|0\.81|acc')
show_tables('PMC12486567', label_match=r'2\b', grep=r'Pakistan|Philippines|North Africa|France|Argentina')

# 4. Inspect remaining slices of #7, #9, #14, #39
show_tables('PMC13412478', label_match=r'1\b', grep=r'0\.66|0\.70.*3\.62|0\.121|0\.68.*0\.53|0\.53.*0\.88')
show_tables('PMC12927725', label_match=r'(5|7|9|10)\b', grep=r'40\.00|20\.00|140\.00|30\.00|1000\.00|370\.00')
show_tables('PMC11806823', label_match=r'2\b')
show_tables('PMC10251555', label_match=r'(5|7)\b')

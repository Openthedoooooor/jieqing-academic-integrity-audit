#!/usr/bin/env python3
"""
R2 Hostile Red-Team ADV-14 Fetcher:
For all 56 remaining Closed-Form L1 papers:
1. Live Crossref status check (retraction/correction/EOC)
2. Live PubMed E-utilities status check (pubtype + update/erratum/retraction links)
3. Full PMC/EuropePMC JATS XML download + rowspan/colspan-aware table extraction
   + relevant inline paragraph extraction for statcheck/ML claims.
Outputs compact JSON: adv14_r2_evidence.json
"""
import concurrent.futures
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

IN_JSON = os.path.join(os.path.dirname(__file__), 'adv14_targets_enriched.json')
OUT_JSON = os.path.join(os.path.dirname(__file__), 'adv14_r2_evidence.json')
XML_DIR = os.path.join(os.path.dirname(__file__), 'xml_cache')
os.makedirs(XML_DIR, exist_ok=True)

HEADERS = {
    'User-Agent': 'ScientificIntegrityAudit-ADV14/1.0 (mailto:audit@research.invalid)'
}

def http_get(url, timeout=25, retries=2):
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode('utf-8', errors='replace')
        except Exception as e:
            if attempt == retries:
                return f'__ERROR__:{e}'
            time.sleep(1.0 + attempt)
    return '__ERROR__:unknown'

def clean_text(s):
    s = re.sub(r'\s+', ' ', (s or '')).strip()
    return s

def elem_text(el):
    return clean_text(''.join(el.itertext()))

def local_tag(tag):
    return tag.split('}')[-1] if '}' in tag else tag

def parse_html_table(table_el):
    """Rowspan/colspan-aware parser for JATS/HTML <table>."""
    grid = {}  # (r, c) -> text
    sections = []
    for child in table_el:
        lt = local_tag(child.tag).lower()
        if lt in ('thead', 'tbody', 'tfoot'):
            sections.append(child)
        elif lt == 'tr':
            sections.append(None)
    # Build ordered list of tr elements
    trs = []
    for child in table_el:
        lt = local_tag(child.tag).lower()
        if lt in ('thead', 'tbody', 'tfoot'):
            for sub in child:
                if local_tag(sub.tag).lower() == 'tr':
                    trs.append((lt, sub))
        elif lt == 'tr':
            trs.append(('body', child))

    max_c = 0
    for r_idx, (sec, tr) in enumerate(trs):
        c_idx = 0
        for cell in tr:
            if local_tag(cell.tag).lower() not in ('td', 'th'):
                continue
            while (r_idx, c_idx) in grid:
                c_idx += 1
            try:
                rs = int(cell.attrib.get('rowspan', '1') or '1')
            except Exception:
                rs = 1
            try:
                cs = int(cell.attrib.get('colspan', '1') or '1')
            except Exception:
                cs = 1
            rs = max(1, min(rs, 50))
            cs = max(1, min(cs, 50))
            txt = elem_text(cell)
            for dr in range(rs):
                for dc in range(cs):
                    if dr == 0 and dc == 0:
                        grid[(r_idx + dr, c_idx + dc)] = txt
                    else:
                        # mark continuation so we know exact merged geometry
                        grid[(r_idx + dr, c_idx + dc)] = f'__SPAN({txt[:25]})__' if (rs > 1 or cs > 1) else ''
            c_idx += cs
            if c_idx > max_c:
                max_c = c_idx

    rows = []
    n_rows = len(trs)
    for r in range(n_rows):
        row = [grid.get((r, c), '') for c in range(max_c)]
        rows.append(row)
    return rows

def check_crossref(doi):
    if not doi:
        return {'status': 'NO_DOI'}
    url = f'https://api.crossref.org/works/{urllib.parse.quote(doi, safe="")}'
    raw = http_get(url, timeout=20)
    if raw.startswith('__ERROR__'):
        return {'status': 'ERROR', 'error': raw}
    try:
        msg = json.loads(raw).get('message', {})
    except Exception as e:
        return {'status': 'PARSE_ERR', 'error': str(e)}
    update_to = msg.get('update-to', []) or []
    updated_by = msg.get('updated-by', []) or []
    relation = msg.get('relation', {}) or {}
    title = (msg.get('title') or [''])[0]
    flags = []
    notices = []
    for u in (update_to + updated_by):
        utype = str(u.get('type', '')).lower()
        ulabel = str(u.get('label', '')).lower()
        udoi = u.get('DOI', '')
        if any(k in utype + ' ' + ulabel for k in ['retract', 'withdraw']):
            flags.append('RETRACTED')
        elif any(k in utype + ' ' + ulabel for k in ['concern', 'eoc']):
            flags.append('EOC')
        elif any(k in utype + ' ' + ulabel for k in ['correct', 'errat', 'corrig']):
            flags.append('CORRECTION')
        notices.append({'type': u.get('type'), 'label': u.get('label'), 'doi': udoi, 'date': u.get('updated', {}).get('date-parts')})
    for rk in ('is-retracted-by', 'has-expression-of-concern', 'is-corrected-by', 'is-erratum-for'):
        if rk in relation and relation[rk]:
            if 'retract' in rk:
                flags.append('RETRACTED')
            elif 'concern' in rk:
                flags.append('EOC')
            else:
                flags.append('CORRECTION')
            notices.append({'relation': rk, 'items': relation[rk]})
    return {
        'status': 'OK',
        'title': title,
        'flags': sorted(set(flags)),
        'notices': notices,
    }

def check_pubmed(pmid, doi):
    if not pmid and not doi:
        return {'status': 'NO_ID'}
    if not pmid and doi:
        url = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={urllib.parse.quote(doi)}[doi]&retmode=json'
        raw = http_get(url, timeout=15)
        if not raw.startswith('__ERROR__'):
            try:
                ids = json.loads(raw).get('esearchresult', {}).get('idlist', [])
                if ids:
                    pmid = ids[0]
            except Exception:
                pass
    if not pmid:
        return {'status': 'NOT_FOUND'}
    url = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml'
    raw = http_get(url, timeout=20)
    if raw.startswith('__ERROR__'):
        return {'status': 'ERROR', 'pmid': pmid, 'error': raw}
    try:
        root = ET.fromstring(raw)
    except Exception as e:
        return {'status': 'PARSE_ERR', 'pmid': pmid, 'error': str(e)}
    pubtypes = [clean_text(el.text) for el in root.findall('.//PublicationTypeList/PublicationType')]
    comments = []
    flags = []
    for cc in root.findall('.//CommentsCorrectionsList/CommentsCorrections'):
        reftype = cc.attrib.get('RefType', '')
        refsource = elem_text(cc.find('RefSource')) if cc.find('RefSource') is not None else ''
        pmid_ref = elem_text(cc.find('PMID')) if cc.find('PMID') is not None else ''
        rt_low = reftype.lower()
        if 'retractionin' in rt_low or 'retracted' in rt_low:
            flags.append('RETRACTED')
        elif 'expressionofconcernin' in rt_low:
            flags.append('EOC')
        elif 'erratumin' in rt_low:
            flags.append('CORRECTION')
        if any(k in rt_low for k in ['retract', 'errat', 'concern', 'corrig', 'update']):
            comments.append({'RefType': reftype, 'RefSource': refsource, 'PMID': pmid_ref})
    for pt in pubtypes:
        pl = pt.lower()
        if 'retracted publication' in pl:
            flags.append('RETRACTED')
        elif 'expression of concern' in pl:
            flags.append('EOC')
        elif 'published erratum' in pl:
            flags.append('CORRECTION')
    title_el = root.find('.//ArticleTitle')
    title = elem_text(title_el) if title_el is not None else ''
    return {
        'status': 'OK',
        'pmid': pmid,
        'title': title,
        'pubtypes': pubtypes,
        'flags': sorted(set(flags)),
        'comments': comments,
    }

def fetch_pmc_xml(pmcid):
    if not pmcid:
        return None, 'NO_PMCID'
    cache_path = os.path.join(XML_DIR, f'{pmcid}.xml')
    if os.path.exists(cache_path) and os.path.getsize(cache_path) > 1000:
        with open(cache_path, 'r', encoding='utf-8', errors='replace') as f:
            return f.read(), 'CACHE'
    # Try EuropePMC first (very reliable, full JATS XML)
    url1 = f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML'
    raw = http_get(url1, timeout=30)
    if not raw.startswith('__ERROR__') and len(raw) > 1500 and '<article' in raw:
        with open(cache_path, 'w', encoding='utf-8') as f:
            f.write(raw)
        return raw, 'EUROPEPMC'
    # Fallback to NCBI PMC efetch
    num = re.sub(r'^PMC', '', pmcid, flags=re.I)
    url2 = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml'
    raw2 = http_get(url2, timeout=30)
    if not raw2.startswith('__ERROR__') and len(raw2) > 1500 and '<article' in raw2:
        with open(cache_path, 'w', encoding='utf-8') as f:
            f.write(raw2)
        return raw2, 'NCBI_PMC'
    return None, f'FAIL({raw[:60]}|{raw2[:60]})'

def extract_xml_evidence(xml_str, target):
    try:
        root = ET.fromstring(xml_str)
    except Exception as e:
        return {'status': 'XML_PARSE_ERR', 'error': str(e)}

    tables = []
    for tw in root.iter():
        if local_tag(tw.tag) != 'table-wrap':
            continue
        label_el = next((c for c in tw if local_tag(c.tag) == 'label'), None)
        cap_el = next((c for c in tw if local_tag(c.tag) == 'caption'), None)
        foot_el = next((c for c in tw if local_tag(c.tag) == 'table-wrap-foot'), None)
        label = elem_text(label_el) if label_el is not None else ''
        caption = elem_text(cap_el) if cap_el is not None else ''
        footnote = elem_text(foot_el) if foot_el is not None else ''
        t_el = next((c for c in tw.iter() if local_tag(c.tag) == 'table'), None)
        rows = parse_html_table(t_el) if t_el is not None else []
        tables.append({
            'id': tw.attrib.get('id', ''),
            'label': label,
            'caption': caption[:500],
            'footnote': footnote[:600],
            'n_rows': len(rows),
            'n_cols': max((len(r) for r in rows), default=0),
            'rows': rows,
        })

    # Extract matching paragraphs for statcheck/ML/text claims
    h = target['orig_hits'][0] if target.get('orig_hits') else {}
    ev_text = (h.get('summary_en') or h.get('summary_zh_or_en') or h.get('evidence') or '')
    rule = (h.get('primary_rule') or h.get('check_type') or h.get('subtypes') or h.get('detector') or '').lower()

    matched_paras = []
    keywords = []
    if 'statcheck' in rule:
        # extract numbers like 1.340, 0.643, 7.015, 3.558, 0.841, 5.133
        keywords = re.findall(r'\d+\.\d{2,4}', ev_text)[:8]
    elif 'f1' in rule or 'accuracy' in rule or 'youden' in rule:
        keywords = ['youden', 'accuracy', 'f1', 'sensitivity', 'specificity']

    if keywords:
        for p in root.iter():
            if local_tag(p.tag) != 'p':
                continue
            ptxt = elem_text(p)
            pl = ptxt.lower()
            if 'statcheck' in rule:
                if any(k in ptxt for k in keywords) and any(z in ptxt for z in ['Z', 'z=', 'z =', 'Wald', 'χ', 'chi', 'P', 'p=', 'p =']):
                    matched_paras.append(ptxt[:700])
            else:
                if any(k in pl for k in keywords) and len(ptxt) < 1200:
                    matched_paras.append(ptxt[:400])
            if len(matched_paras) >= 8:
                break

    # Article title from XML
    art_title = ''
    for el in root.iter():
        if local_tag(el.tag) == 'article-title':
            art_title = elem_text(el)
            break

    return {
        'status': 'OK',
        'article_title': art_title,
        'n_tables': len(tables),
        'tables': tables,
        'matched_paras': matched_paras,
    }

def process_one(target):
    doi = target['doi']
    pmcid = target['pmcid']
    pmid = target['pmid']
    cr = check_crossref(doi)
    pm = check_pubmed(pmid, doi)
    xml_str, xml_src = fetch_pmc_xml(pmcid)
    xml_ev = extract_xml_evidence(xml_str, target) if xml_str else {'status': xml_src, 'n_tables': 0, 'tables': [], 'matched_paras': []}
    live_flags = sorted(set((cr.get('flags') or []) + (pm.get('flags') or [])))
    live_status = live_flags[0] if live_flags else 'CLEAN'
    return {
        'doi': doi,
        'pmcid': pmcid,
        'pmid': pm.get('pmid') or pmid,
        'stream_bucket': target['stream_bucket'],
        'source_streams': target['source_streams'],
        'live_status': live_status,
        'live_flags': live_flags,
        'crossref': cr,
        'pubmed': pm,
        'xml_src': xml_src,
        'xml_ev': xml_ev,
    }

def main():
    with open(IN_JSON, 'r', encoding='utf-8') as f:
        targets = json.load(f)
    print(f'Processing {len(targets)} ADV-14 targets on R2...', flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(process_one, t): i for i, t in enumerate(targets)}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            idx = futs[fut]
            try:
                res = fut.result()
            except Exception as e:
                res = {'doi': targets[idx]['doi'], 'pmcid': targets[idx]['pmcid'], 'error': str(e)}
            results.append((idx, res))
            done += 1
            if done % 10 == 0 or done == len(targets):
                print(f'  [{done}/{len(targets)}] fetched', flush=True)
    results.sort(key=lambda x: x[0])
    out = [r for _, r in results]
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False)
    n_xml = sum(1 for r in out if r.get('xml_ev', {}).get('status') == 'OK')
    n_flagged = sum(1 for r in out if r.get('live_status', 'CLEAN') != 'CLEAN')
    print(f'DONE! XML OK: {n_xml}/{len(out)}, Live flagged (CORR/EOC/RETR): {n_flagged}/{len(out)}', flush=True)
    print(f'Saved: {OUT_JSON} ({os.path.getsize(OUT_JSON)/1024/1024:.2f} MB)', flush=True)

if __name__ == '__main__':
    main()

import json, sys, urllib.request, urllib.parse, xml.etree.ElementTree as ET, time, re, html

def http_get(url, timeout=20, headers=None):
    hdrs = {'User-Agent': 'ScientificIntegrityAudit/1.0 (mailto:audit@example.org)'}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode('utf-8', errors='replace')

def crossref_lookup(doi):
    if not doi:
        return {}
    url = f'https://api.crossref.org/works/{urllib.parse.quote(doi)}'
    try:
        data = json.loads(http_get(url))
        msg = data.get('message', {})
        title = (msg.get('title') or [''])[0]
        container = (msg.get('container-title') or [''])[0]
        updated_by = msg.get('updated-by') or []
        relation = msg.get('relation') or {}
        year = None
        for k in ['published-print', 'published-online', 'issued', 'created']:
            dp = (msg.get(k) or {}).get('date-parts')
            if dp and dp[0]:
                year = dp[0][0]
                break
        updates = []
        for u in updated_by:
            updates.append({
                'type': u.get('type', ''),
                'label': u.get('label', ''),
                'doi': u.get('DOI', ''),
                'updated': u.get('updated', {}).get('date-time', ''),
            })
        return {
            'ok': True,
            'title': html.unescape(re.sub('<[^>]+>', '', title)),
            'journal': container,
            'year': year,
            'updated_by': updates,
            'relation': {k: v for k, v in relation.items() if k in ('is-updated-by', 'has-correction', 'is-retracted-by', 'has-expression-of-concern')},
        }
    except Exception as e:
        return {'ok': False, 'error': str(e)}

def pubmed_esearch_by_doi(doi):
    url = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={urllib.parse.quote(doi)}[doi]&retmode=json'
    try:
        data = json.loads(http_get(url))
        ids = data.get('esearchresult', {}).get('idlist', [])
        return ids[0] if ids else ''
    except Exception:
        return ''

def pubmed_esummary(pmid):
    if not pmid:
        return {}
    url = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json'
    try:
        data = json.loads(http_get(url))
        res = data.get('result', {}).get(str(pmid), {})
        pubtypes = res.get('pubtype', [])
        articleids = {a.get('idtype'): a.get('value') for a in res.get('articleids', [])}
        return {
            'ok': True,
            'title': res.get('title', ''),
            'source': res.get('source', ''),
            'pubdate': res.get('pubdate', ''),
            'pubtypes': pubtypes,
            'doi': articleids.get('doi', ''),
            'pmcid': articleids.get('pmc', ''),
        }
    except Exception as e:
        return {'ok': False, 'error': str(e)}

def pubmed_efetch_details(pmid):
    if not pmid:
        return {}
    url = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml'
    try:
        raw = http_get(url)
        root = ET.fromstring(raw)
        comments = []
        for cc in root.findall('.//CommentsCorrections'):
            reftype = cc.attrib.get('RefType', '')
            refsrc = cc.findtext('RefSource', '')
            pmid_ref = cc.findtext('PMID', '')
            comments.append({'RefType': reftype, 'RefSource': refsrc, 'PMID': pmid_ref})
        return {'ok': True, 'comments': comments}
    except Exception as e:
        return {'ok': False, 'error': str(e)}

def pubmed_fetch_notice_abstract(pmid):
    if not pmid:
        return ''
    url = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml'
    try:
        raw = http_get(url)
        root = ET.fromstring(raw)
        title = ''.join(root.find('.//ArticleTitle').itertext()) if root.find('.//ArticleTitle') is not None else ''
        abs_texts = [''.join(a.itertext()) for a in root.findall('.//AbstractText')]
        return (title + ' | ' + ' '.join(abs_texts)).strip()[:1200]
    except Exception:
        return ''

def pmc_fetch_captions(pmcid):
    if not pmcid:
        return []
    pmcid_clean = pmcid.strip().upper()
    if not pmcid_clean.startswith('PMC'):
        pmcid_clean = 'PMC' + pmcid_clean
    url = f'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid_clean}&retmode=xml'
    try:
        raw = http_get(url, timeout=25)
        root = ET.fromstring(raw)
        figs = []
        for fig in root.findall('.//fig'):
            fid = fig.attrib.get('id', '')
            label = ''.join(fig.find('label').itertext()).strip() if fig.find('label') is not None else ''
            cap_el = fig.find('caption')
            cap = ' '.join(''.join(cap_el.itertext()).split()) if cap_el is not None else ''
            figs.append({'id': fid, 'label': label, 'caption': cap[:1800]})
        return figs
    except Exception as e:
        return [{'error': str(e)}]

def main():
    papers = json.load(sys.stdin)
    out = []
    for p in papers:
        doi = (p.get('doi') or '').strip()
        pmid = (p.get('pmid') or '').strip()
        pmcid = (p.get('pmcid') or '').strip()
        cr = crossref_lookup(doi)
        time.sleep(0.08)
        api_pmid = pubmed_esearch_by_doi(doi) if doi else ''
        use_pmid = pmid or api_pmid
        pm_sum = pubmed_esummary(use_pmid) if use_pmid else {}
        pm_ef = pubmed_efetch_details(use_pmid) if use_pmid else {}
        time.sleep(0.1)

        # Determine status
        notices = []
        status_flags = set()
        for u in cr.get('updated_by', []):
            ut = (u.get('type', '') + ' ' + u.get('label', '')).lower()
            notices.append(f"CR:{u.get('type')}:{u.get('label')}:{u.get('doi')}")
            if 'retract' in ut:
                status_flags.add('RETRACTED')
            elif 'concern' in ut:
                status_flags.add('EOC')
            elif 'corrig' in ut or 'errat' in ut or 'correct' in ut or 'amend' in ut:
                status_flags.add('CORRECTION')
        for pt in pm_sum.get('pubtypes', []):
            ptl = pt.lower()
            if 'retracted publication' in ptl or 'retraction' in ptl:
                status_flags.add('RETRACTED')
            elif 'expression of concern' in ptl:
                status_flags.add('EOC')
            elif 'corrected and republished' in ptl:
                status_flags.add('CORRECTION')
        notice_abstracts = []
        for cc in pm_ef.get('comments', []):
            rt = cc.get('RefType', '')
            if rt in ('ErratumIn', 'RetractionIn', 'ExpressionOfConcernIn', 'PartialRetractionIn', 'UpdateIn'):
                notices.append(f"PM:{rt}:{cc.get('PMID')}:{cc.get('RefSource')}")
                if 'Retraction' in rt:
                    status_flags.add('RETRACTED')
                elif 'ExpressionOfConcern' in rt:
                    status_flags.add('EOC')
                elif 'Erratum' in rt:
                    status_flags.add('CORRECTION')
                if cc.get('PMID'):
                    notice_abstracts.append({
                        'type': rt,
                        'pmid': cc['PMID'],
                        'text': pubmed_fetch_notice_abstract(cc['PMID'])
                    })

        if 'RETRACTED' in status_flags:
            biblio_status = 'RETRACTED'
        elif 'EOC' in status_flags:
            biblio_status = 'EOC'
        elif 'CORRECTION' in status_flags:
            biblio_status = 'CORRECTION'
        else:
            biblio_status = 'CLEAN'

        use_pmcid = pmcid or pm_sum.get('pmcid', '')
        caps = pmc_fetch_captions(use_pmcid) if use_pmcid else []

        # Check DOI-PMID match
        pm_doi = (pm_sum.get('doi') or '').lower()
        doi_match = (pm_doi == doi.lower()) if (pm_doi and doi) else ('NO_PMID' if not use_pmid else 'UNKNOWN')

        rec = {
            'idx': p['idx'],
            'doi': doi,
            'input_pmid': pmid,
            'api_pmid': api_pmid,
            'resolved_pmid': use_pmid,
            'resolved_pmcid': use_pmcid,
            'doi_pmid_match': doi_match,
            'biblio_status': biblio_status,
            'cr_title': cr.get('title', ''),
            'cr_journal': cr.get('journal', ''),
            'cr_year': cr.get('year', ''),
            'pm_title': pm_sum.get('title', ''),
            'notices': notices,
            'notice_abstracts': notice_abstracts,
            'fig_count': len([c for c in caps if 'label' in c]),
            'captions': [c for c in caps if 'label' in c],
        }
        out.append(rec)
        sys.stderr.write(f"[{p['idx']:2d}/39] {doi} -> {biblio_status} | pmid={use_pmid} ({doi_match}) | figs={rec['fig_count']}\n")
    json.dump(out, sys.stdout, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    main()

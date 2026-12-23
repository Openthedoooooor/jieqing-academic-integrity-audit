from pathlib import Path
import pymupdf as pdf,re,requests,concurrent.futures
f=next(Path('../../data/bohuang_campus_downloads').rglob('*adr4458*mdar*.pdf'))
for p in pdf.open(f):
 s=' '.join(p.get_text().split())
 print(p.number+1, s[:64],re.findall('(?i).{0,50}(?:replicat|exclusion|sample size|5E).{0,110}',s)[:6])
 if 'replicat' in s.lower():p.get_pixmap(matrix=pdf.Matrix(1.1,1.1)).save('mdar'+str(p.number+1)+'.png')
for p in pdf.open(next(Path('出版社补充材料').glob('41589*MOESM1*'))):print(p.number+1,' '.join(p.get_text().split())[:88])
def check(d):
 try:
  r=requests.get('https://api.openalex.org/works/https://doi.org/'+d,timeout=8);j=r.json();print(d,r.status_code,j.get('open_access'),[(v.get('landing_page_url'),v.get('pdf_url')) for v in j.get('locations',[])])
 except Exception as e:print(e)
with concurrent.futures.ThreadPoolExecutor(3) as ex:list(ex.map(check,['10.1038/s41589-026-02161-w','10.1038/s41590-022-01365-1','10.1126/scitranslmed.adr4458']))

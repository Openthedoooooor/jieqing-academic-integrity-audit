from pathlib import Path
import csv,json,hashlib,zipfile,re,sys,xml.etree.ElementTree as ET
root=next(x for x in Path('..').glob('黄波全部造假证据包_独立AI复核') if x.is_dir())
rows=list(csv.DictReader(next(root.glob('00*21*csv')).open(encoding='utf-8-sig')))
def folder(i):return root/rows[int(i)-1]['子文件夹']
def save(name,lines):
 with open(name+'.csv','w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(lines)
if __name__=='__main__':
 import requests,concurrent.futures
 def check(r):
  n=r['序号'];d=r['DOI'];p=r['PMID']
  a=[n,d,p]
  for url in ['https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:'+p+'%20AND%20SRC:MED&format=json&resultType=core','https://api.crossref.org/works/'+d]:
   try:
    resp=requests.get(url,timeout=14);resp.raise_for_status();j=resp.json()
    if 'resultList' in j:
     v=j['resultList']['result'][0];a.extend([v.get('doi'),v.get('authorString'),str(v.get('commentCorrectionList','—')),v.get('title')])
    else:
     v=j['message'];a.extend([v.get('DOI'),str(v.get('updated-by','—')),str(v.get('update-to','—'))])
   except Exception as e:a.extend([str(e)[:70]]+['']*(3 if 'ebi' in url else 2))
  return a
 with concurrent.futures.ThreadPoolExecutor(5) as pool:save('records',[['ID','DOI','PMID','EPMC_DOI','authors','notices','title','Crossref_DOI','updated-by','update-to'],*pool.map(check,rows)])

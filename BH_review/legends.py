from base import *
import requests,concurrent.futures
from bs4 import BeautifulSoup
def get(pair):
 n,j=pair;doi=rows[n-1]['DOI'];u='https://www.nature.com/articles/'+doi.split('/')[1]+'/figures/'+str(j)
 try:
  r=requests.get(u,timeout=20);h=BeautifulSoup(r.content,'html.parser');v=' '.join(h.get_text(' ',strip=True).split())
  a=h.select_one('figcaption,.c-article-section__figure-description,.c-article-section__figure-caption')
  print(n,j,r.status_code,len(v),v[120:230]);Path(f'fig{n}_{j}.txt').write_text(v,encoding='utf8')
 except Exception as e:print(e)
with concurrent.futures.ThreadPoolExecutor(5) as p:list(p.map(get,[(1,6),(2,6),(2,15),(6,1),(9,5),(9,6),(9,1),(12,5),(12,6),(11,9)]))

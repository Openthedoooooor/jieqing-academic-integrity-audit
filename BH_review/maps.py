from peek import *
from bs4 import BeautifulSoup
for n in [1,2,6,9,12]:
 h=BeautifulSoup(next(folder(n).glob('*.html')).read_bytes(),'html.parser')
 for x in h.find_all('a',href=True):
  if 'MOESM' in x['href'] and 'xls' in x['href']:print(n,x['href'].split('MOESM')[-1],x.get_text(strip=True)[:65])
 if n in [9,12]:
  for x in h.select('a[href*="/figures/"]'):
   if 'Extended Data Fig. 5' in x.text:print(x['href'])
for n,regex in [(7,'f, Tumor|tumor volume|tumor size was'),(8,'non-R|nonresistant|non-resistant|DDP-resistant'),(11,'DMH'),(16,'relative mRNA levels'),(20,'fasted|fasting for|serial sections'),(4,'ECAR|extracellular acidification')]:
 s=Path('txt/'+str(n)+'.txt').read_text(encoding='utf8')
 for x in list(re.finditer(regex,s,re.I))[:3]:print(n,s[x.start()-70:x.end()+150])

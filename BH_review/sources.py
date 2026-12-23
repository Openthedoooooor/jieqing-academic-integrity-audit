from peek import *
import pymupdf as pdf
from bs4 import BeautifulSoup
for n in [3,4,5,10,13,17,18,19]:
 md=next(folder(n).glob('*.md')).read_text(encoding='utf-8-sig')
 seq=set(re.findall('[ACGTU]{15,}',md.upper()))
 pages={}
 if n==10:pages['table9']=str(db['10_2']['supp table9'])
 for f in folder(n).glob('*.pdf'):
  for p in pdf.open(f):pages[f.name[-14:]+' p'+str(p.number+1)]=p.get_text()
 print(n,len(seq),[(k,sum(v in re.sub('[^A-Z]','',s.upper()) for v in seq)) for k,s in pages.items() if any(v in re.sub('[^A-Z]','',s.upper()) for v in seq)])
 for k,s in pages.items():
  if n==18 and 'itgb3' in s.lower():print(k,re.findall('(?i)itgb3.{0,10}',s)[:3])
for i in [1,2,6,9]:
 f=next(folder(i).glob('*.html'));h=BeautifulSoup(f.read_bytes(),'html.parser');print(i,h.title.text,len(h.get_text()),[a.get_text()[:55] for a in h.select('figcaption')][:7])
for i in [4,17]:
 f=next(folder(i).glob('*.xml'));print(i,ET.parse(f).findtext('.//ArticleTitle'))
for f in folder(8).glob('*supp.pdf'):
 s=pdf.open(f)[16].get_text();print(s[-1250:])
print(list(db['16_3']))

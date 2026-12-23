from base import *
import pymupdf as pdf
from bs4 import BeautifulSoup
for i in range(1,22):
 texts=[]
 for f in sorted(folder(i).glob('*.pdf')):
  for p in pdf.open(f):
   s=' '.join(p.get_text().split()).replace('- ','');texts.append((f.name[-16:]+' p'+str(p.number+1),s))
 for f in folder(i).glob('*.html'):
  h=BeautifulSoup(f.read_bytes(),'html.parser')
  for x in h.select('section'):
   if not x.select_one('section') and not re.search('References|Cite this|recommend',x.get_text()[:100]):texts.append(('web',x.get_text(' ',strip=True)))
 for f in folder(i).glob('*全文XML*'):
  for x in ET.parse(f).findall('.//sec'):
   if not x.findall('sec'):texts.append(('XML',''.join(x.itertext())))
 Path('txt').mkdir(exist_ok=True);Path('txt/'+str(i)+'.txt').write_text('\n'.join(k+' '+v for k,v in texts),encoding='utf8')
 if i in [1,2,6,9,12]:print(i,[(k,len(s),s[:15]) for k,s in texts if len(s)>400])
 for k,v in texts:
  for x in re.finditer(r'(?i)shared control|same control|common control|same (?:image|field)|re[- ]?used (?:for|as)|same (?:mice|samples) (?:were|as)|interpolat|imput(?:ed|ation)|synthetic data|reconstruct(?:ed|ion) (?:from|of the data)|data (?:were |are )?offset',v):print(i,k,v[x.start()-55:x.end()+65])

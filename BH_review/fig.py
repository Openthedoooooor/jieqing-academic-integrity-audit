from peek import *
from bs4 import BeautifulSoup
for i,j in [(1,6),(2,6),(6,1),(9,5),(10,1),(11,1),(12,1)]:
 print(i,[x.name for x in folder(i).glob('原*')])
 for f in folder(i).glob('*.html'):
  h=BeautifulSoup(f.read_bytes(),'html.parser');print(h.select('figcaption')[j-1].get_text()[:300],len(h.select('#Sec1')), len(h.select('.c-article-section__content')), 'Methods' in h.get_text())
import pymupdf as pdf
for i,q in [(7,'f, '),(8,'(B) DRCs'),(15,'(i)'),(20,'(c) '),(16,'Fig. 2 ')]:
 p=pdf.open(next(folder(i).glob('原*.pdf')))[{7:6,8:10,15:8,20:1,16:3}[i]];s=' '.join(p.get_text().split());pos=s.rfind(q);print(i,s[pos-90:pos+430] if pos>=0 else s[-600:])
import xlrd,struct
w=xlrd.open_workbook(str(next(folder(9).glob('*MOESM12*'))),on_demand=True)
for t,pos in zip(w.sheet_names(),w._sh_abs_posn):
 while True:
  code,size=struct.unpack_from('<HH',w.mem,pos)
  if code==10:break
  if code==6:print(t,tuple(1+x for x in struct.unpack_from('<HH',w.mem,pos+4)))
  pos+=size+4
from scipy.stats import f_oneway
print(f_oneway(*[r[2:5] for r in db['14_3']['Figure 1'][103:110]]))

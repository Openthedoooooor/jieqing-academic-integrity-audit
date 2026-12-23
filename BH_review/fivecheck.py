from peek import *
from statistics import mean,stdev
import pymupdf as pdf
for i,pat in [(8,'PPP1R3A.G expression'),(4,'replicates'),(7,'tumor (?:size|volume|growth was measured)'),(8,'statistical analysis')]:
 s=Path('txt/'+str(i)+'.txt').read_text(encoding='utf8')
 for x in re.finditer(pat,s,re.I):
  p=x.start();print(i,s[s.rfind(chr(10),0,p)+1:][:22],s[p+1510:p+1900] if i==8 and pat.startswith('P') else s[p-60:p+80])
for p in pdf.open(next(folder(8).glob('*supp.pdf'))):
 if 'PPP1R3A' in p.get_text():print(p.number+1,p.get_text()[-550:])
for n,fn,pg in [(7,'原文*',7),(8,'原文*',11)]:
 p=pdf.open(next(folder(n).glob(fn+'.pdf')))[pg-1];p.get_pixmap(matrix=pdf.Matrix(.85,.85)).save(f'five/{n}.png')
for t,key in [('5b','09_21'),('1-i','09_3'),('1-j','09_3')]:
 print(t)
 for i,r in enumerate(db[key][t][2:17],3):
  if r[1]:print(i,*[round(r[j]-(r[j]+r[j+1])*r[j+2]/100,5) for j in [1,4]])
for i,r in enumerate(db['09_12']['6d'][8:14],9):print(i,[round(r[j+3]-r[j],7) for j in (2,3,4)])
for j in [3,11,19,27]:
 s=db['07_8']['Fig. 4f'][j-1:j+5]
 for a,b in zip(s,s[1:]):print(j,a[1],*[round(y-x,7) for x,y in zip(a[2:10],b[2:10])])

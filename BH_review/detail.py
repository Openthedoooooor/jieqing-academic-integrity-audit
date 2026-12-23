from peek import *
import pymupdf as pdf
for n,term in [(11,'DMH (10'),(16,'Fig. 2 Silencing'),(4,'Statistical'),(10,'Supplementary Table 9'),(19,'CXCL1')]:
 s=Path('txt/'+str(n)+'.txt').read_text(encoding='utf8');p=s.find(term)
 if n==11:print(s[p-900:p-470],s[p+590:p+950])
 if n==16:print(s[p+1400:p+2180])
 if n in [4,10,19]:print(n,[s[x.start()-65:x.end()+60] for x in list(re.finditer(term,s))[-4:]])
for i,r in enumerate(db['10_2']['supp table9'],1):
 if 'fli1' in str(r).lower() or 'runx1' in str(r).lower() or i<4:print(i,r[:2])
p=pdf.open(next(folder(8).glob('*supp.pdf')))[15];p.get_pixmap(matrix=pdf.Matrix(4,4),clip=pdf.Rect(88,531,282,626)).save('LM.png')
print('09',[(x[5],100*x[1]/sum(x[1:5]),x[10],100*x[6]/sum(x[6:10])) for x in db['09_21']['5c'][2:5]])
print('02',[(t,len(rs),len(rs[2])) for t,rs in db['02_11'].items()])

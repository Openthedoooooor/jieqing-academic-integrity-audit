from peek import *
import pymupdf as pdf
p=pdf.open(next(folder(21).glob('*.pdf')))[2];p.get_pixmap(matrix=pdf.Matrix(3,3),clip=pdf.Rect(284,53,515,220)).save('p21.png');print(p.get_text().split('Figure 1 |')[-1][-1350:])
for k,t in [('09_12','6d'),('06_2','Sheet1'),('14_3','Figure 1'),('16_3','Fig.S3'),('08_al','Figure 5'),('08_al','Supplementary Figure 5'),('02_11','Figure 6a')]:
 print(k,t)
 for i,r in enumerate(db[k][t],1):
  v='|'.join(str(x or '') for x in r).rstrip('|')
  if (k=='09_12' and 8<i<21 or k=='06_2' and re.search('1p|1q',v) or '30.45625' in v or '0.036343' in v or k=='08_al' and ('5B' in v or i<5) or k=='02_11' and i in [2,3,9,10]):print(i,v[:215])
for t,rs in db['12_18'].items():
 for i,r in enumerate(rs,1):
  if '65432' in str(r):print(t,i,str(r)[:110])

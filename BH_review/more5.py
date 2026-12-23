from peek import *
import pymupdf as pdf
from scipy.stats import ttest_ind
for n,pattern,page,b,name in [(8,'原文*',10,(25,35,565,206),'B'),(8,'*supp*',11,(45,50,550,193),'SB'),(7,'原文*',7,(350,130,453,226),'4f')]:
 p=pdf.open(next(folder(n).glob(pattern+'.pdf')))[page-1];p.get_pixmap(matrix=pdf.Matrix(2,2),clip=pdf.Rect(*b)).save('five/'+name+'.png')
print(pdf.open(next(folder(8).glob('*supp.pdf')))[11].get_text()[:520])
for t,j,i in [('Figure 5',2,2),('Supplementary Figure 5',3,3)]:
 for r in db['08_al'][t][i:i+7]:print(t,r[j-1],*[round(ttest_ind(r[j:j+k],r[j+3:j+3+k]).pvalue,8) for k in [3,2]])
print(Path('fig9_1.txt').read_text(encoding='utf8')[2130:3020])

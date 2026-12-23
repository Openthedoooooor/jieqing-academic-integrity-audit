from peek import *
from openpyxl.utils import get_column_letter as L
r=db['08_al']['Supplementary Figure 7']
for a,b in zip(r[254:265],r[274:285]):print(a[2],b[2],sum(x==y for x,y in zip(a[3:8],b[13:18])),b[13:18])
for k,t in [('02_11','Figure 6a'),('02_11','Figure 6b'),('02_27','Extended data Fig.9g'),('12_18','figure 5h '),('12_10','Figure 6g')]:
 for i,r in enumerate(db[k][t][:3]):print(t,i+1,[(L(j),x) for j,x in enumerate(r,1) if x!=None and (type(x)==str or i==1)][:25])
for n,term in [(8,'Drug resistance model in vivo'),(11,'DMH (10'),(16,'Fig. 2 Silencing'),(4,'Statistical analysis'),(3,'Table S5'),(5,'NANOG'),(10,'Supplementary Table 9'),(13,'mouse Aldh'),(18,'ITGB3'),(19,'Cxcl1')]:
 s=Path('txt/'+str(n)+'.txt').read_text(encoding='utf8');p=s.lower().find(term.lower());print(n,s[s.rfind('\n',0,p)+1:][:29],s[p-220:p+40] if p>=0 else '-')

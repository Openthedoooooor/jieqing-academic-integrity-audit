from peek import *
import statistics as st
from openpyxl.utils import get_column_letter as L
r=db['08_al']['Supplementary Figure 7']
out=[['S7M_day','Non-R','R-Ctrl','R-DDP','S7L_Ctrl_day','S7L_Ctrl_mean','S7L_DDP_day','S7L_DDP_mean','delta1','delta2','delta3','delta4','delta5']]
for i,a in enumerate(r[274:285]):
 b=r[254+i];c=r[265+i] if i<5 else None
 assert a[13:18]==b[3:8]
 out.append([a[2],*[st.mean(a[m:m+5]) for m in (3,8,13)],b[2],st.mean(b[3:8]),*([c[2],st.mean(c[8:13]),*[round(y-x,9) for x,y in zip(c[8:13],a[3:8])]] if c else ['']*7)])
save('JCI',out)
out=[['paper','sheet','cells','comparison','value','reference','difference']]
def diff(n,t,ref,a,b):
 for j,(x,y) in enumerate(zip(a,b)):out.append([n,t,ref,j+1,x,y,round(x-y,11)])
for i,r in enumerate(db['02_11']['Figure 6b'][2:13],3):
 for j in (8,14):diff('02','6b',L(j+1)+str(i)+' vs C'+str(i),r[j:j+6],r[2:8])
 diff('02','6a vs 6b','Y'+str(i)+' vs C'+str(i),db['02_11']['Figure 6a'][i-1][24:30],r[2:8])
for i,r in enumerate(db['04_s1']['Fig5'][:34],1):
 if 3<=i<=17 or 20<=i<=34:
  for j in (3,6,9,12):diff('04','Fig5',L(j+3)+str(i)+' vs midpoint',[r[j+2]],[(r[j]+r[j+1])/2])
for i in [3,15]:
 r=db['07_8']['Fig. 4f'];diff('07','4f',f'C:J row {i+1} vs {i}',r[i][2:10],r[i-1][2:10])
for i,r in enumerate(db['09_21']['5c'][2:8],3):
 for j in (1,6):diff('09','ED5c',L(j+5)+str(i)+' vs area %',[r[j+4]],[100*r[j+(i>=6)]/sum(r[j:j+4])])
save('differences',out)
for n,term in [(5,'human Gapdh'),(13,'mouse Aldh'),(17,'Primers used for RT-PCR'),(19,'Quantitative RT')]:
 s=Path('txt/'+str(n)+'.txt').read_text(encoding='utf8');p=s.find(term);print(n,s[s.rfind('\n',0,p)+1:][:26],s[p-70:p+45])
print('formula totals',sum(int(r['formulas']) for r in csv.DictReader(open('books.csv',encoding='utf-8-sig')) if r['formulas'].isdigit()))
print('09',max(abs(r[-1]) for r in out[1:] if r[0]=='09'))

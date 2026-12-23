from peek import *
import openpyxl,collections,pymupdf as pdf
from openpyxl.utils import get_column_letter as L
from scipy.stats import fisher_exact
print(fisher_exact([[10,18],[0,153]],alternative='greater'))
for n in [4,8,14]:
 w=openpyxl.load_workbook(next(folder(n).glob('*s1.xlsx' if n==4 else '*.xlsx')),read_only=True)
 for s in w:
  fs=[v.coordinate for r in s for v in r if v.data_type=='f']
  if fs:print(n,s.title,len(fs),fs[:3])
for p in pdf.open(next(folder(17).glob('*.pdf'))):
 if re.search('TGFB|TGF.β|primer',p.get_text(),re.I):print(p.number+1,re.findall('(?i).{0,16}(?:TGFB|TGF.β|primer).{0,26}',p.get_text())[:3])
s=pdf.open(next(folder(18).glob('*supp.pdf')))[14].get_text();print(re.findall('Itgb3[\\s\\S]{0,80}',s))
out=[['file','sheet','range','a','b','c','midpoint_error','midpoint_position']]
for k,ts in db.items():
 if k[:2] not in ('06','14','16'):continue
 for t,rs in ts.items():
  if k=='16_3' and ' Data' not in t:continue
  start=[];hits=[]
  for i,r in enumerate(rs,1):
   if k!='16_3':
    if any(str(x).lower().replace(' ','')=='exp1' for x in r):
     start=[j for j in range(len(r)-2) if [str(a).lower().replace(' ','') for a in r[j:j+3]]==['exp1','exp2','exp3'] and (j+3==len(r) or str(r[j+3]).lower().replace(' ','')!='exp4')]
     continue
    if not any(r):start=[]
   else:
    start=[m.start()+j for m in re.finditer('1+',''.join('1' if type(x) in (float,int) else '0' for x in r)) if len(m.group())%3==0 for j in range(0,len(m.group()),3)]
   for j in start:
    v=r[j:j+3]
    if len(v)!=3 or not all(type(x) in (float,int) for x in v) or len(set(v))<3:continue
    a,b,c=sorted(v);z=abs(b-(a+c)/2);hits.append(z);out.append([k,t,L(j+1)+str(i)+':'+L(j+3)+str(i),*v,z,v.index(b)+1])
  if hits:print(k,t,len(hits),*[sum(z<=tol for z in hits) for tol in (1e-9,1e-6,.005000001)])
save('groups',out)
for k in ['06','14','16']:
 v=[r for r in out[1:] if r[0][:2]==k];print(k,len(v),*[sum(r[-2]<=tol for r in v) for tol in (1e-9,1e-6,.005000001)],collections.Counter(r[-1] for r in v if r[-2]<=1e-9))
r=db['04_s1']['Fig5'];rr=r[2:17]+r[19:34]
for j in [3,6,9,12]:
 v=[a[j+2]-(a[j]+a[j+1])/2 for a in rr];print(j,sum(abs(z)<=.0000500001 for z in v),v[15:])
print(max(abs(a[12]-a[5]-10) for a in rr[:15]))
for t,i,j in [('Figure 5',2,2),('Supplementary Figure 5',3,3)]:
 print(t,max(abs(r[m+2]-(r[m]+r[m+1])/2) for r in db['08_al'][t][i:i+7] for m in (j,j+3)))
for a,b in zip(db['08_al']['Supplementary Figure 7'][265:270],db['08_al']['Supplementary Figure 7'][274:279]):print([y-x for x,y in zip(a[8:13],b[3:8])])
print('7',[y-x for x,y in zip(*[r[2:10] for r in db['07_8']['Fig. 4f'][14:16]])])

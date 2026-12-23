from peek import *
from openpyxl.utils import get_column_letter as L
import statistics as st,collections
def mid(v):
 a,b,c=sorted(v);return abs((a+c)/2-b)
out=[['book','sheet','range','v1','v2','v3','abs_midpoint_error']]
for k,ts in db.items():
 if k[:2] not in ['06','14','16']:continue
 for t,rs in ts.items():
  hits=[]
  for i,r in enumerate(rs,1):
   for m in re.finditer('1{3}',''.join('1' if type(x) in (float,int) else '0' for x in r)):
    j=m.start();v=r[j:j+3]
    if len(set(v))!=3:continue
    if k=='16_3' and any(abs(x-.036343)<1e-6 for x in v):print(t,i,v)
    if (j and type(r[j-1]) in (float,int)) or (len(r)>j+3 and type(r[j+3]) in (float,int)):continue
    hits.append(mid(v));out.append([k,t,L(j+1)+str(i)+':'+L(j+3)+str(i),*v,mid(v)])
  if hits:print(k,t,len(hits),*[sum(x<=p for x in hits) for p in [1e-9,1e-6,.00500001]])
save('triples',out)
for k in ['06','14','16']:
 a=[r[-1] for r in out[1:] if r[0][:2]==k];print(k,len(a),*[sum(x<=p for x in a) for p in [1e-9,1e-6,.00500001]])
for k in ['12_18','12_10','16_3']:
 for t,rs in db[k].items():
  for i,r in enumerate(rs,1):
   for j,x in enumerate(r,1):
    if str(x).startswith(('0.036343','0.031958')) or k[:2]=='12' and re.search('65432$|54321$|65421$|^1203.654$',str(x)):print(k,t,L(j)+str(i),x)
for i in [1,2]:
 for j in [1,2]:
  v=[r[1+j+3*(i-1)]/r[1+3*(i-1)] for r in db['01_8']['6a'][1:7]];print(i,j,st.mean(v),st.stdev(v)/st.mean(v))
for r in db['09_21']['5b'][2:8]:print([r[j+2]-100*r[j]/(r[j]+r[j+1]) for j in [1,4]])
for r,s in zip(db['02_11']['Figure 6b'][2:13],db['02_11']['Figure 6a'][2:13]):print(r[1],len(s[24:30]),[round(x-y,5) for x,y in zip(s[24:30],r[2:8]) if x])
print('9g',max(abs(r[7]-1.154*r[5]) for r in db['02_27']['Extended data Fig.9g'][2:27]))

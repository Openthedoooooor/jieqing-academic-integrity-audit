from pathlib import Path
import csv,statistics as st,math
from decimal import Decimal as D
def read(s):return list(csv.reader(open('逐项数据/'+s+'.csv',encoding='utf-8-sig')))[1:]
r=read('02_同位差')
for j in [4,5,6,7]:
 xs=[[D(y[j]) for y in r[i:i+6]] for i in range(0,66,6)]
 print(j,[sum(abs(x[k]-st.mean(x[:k]+x[k+1:]))<D('0.001') for x in xs) for k in range(6)],sum(st.mean(x) in x for x in xs))
l=read('04_全部三元组')
for group in ['Ctrl','MP','Succ','SMP']:
 for n in ['ECAR','OCR']:
  s=[x for x in l if x[0]==n and x[3]==group]
  print(group,n,sum(D(x[-1])==0 for x in s),sum(abs(D(x[-1]))<=D('.00005') for x in s))
r=read('09_双峰复算')
for i in range(0,24,2):
 x,y=r[i:i+2];print(x[1],round(D(y[5])-D(x[5]),9),round(D(y[6])-D(x[6]),9))

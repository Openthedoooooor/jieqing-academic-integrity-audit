from peek import *
from scipy.stats import ttest_ind
import xlrd,struct,pymupdf as pdf
for f in folder(9).glob('*.xls'):
 w=xlrd.open_workbook(str(f),on_demand=True);n=0
 for pos in w._sh_abs_posn:
  while True:
   code,size=struct.unpack_from('<HH',w.mem,pos);pos+=size+4
   if code==10:break
   if code in (6,518,1030):n+=1
 print(f.name,n)
r=db['14_3']['Figure 1']
for i in range(104,110):print(i+1,ttest_ind(r[103][2:5],r[i][2:5]).pvalue)
for n in [7,14]:
 doc=pdf.open(next(folder(n).glob('*.pdf')))
 s=' '.join(doc[6 if n==7 else 2].get_text().split());print(s[-1250:])
print('04',' '.join(pdf.open(next(folder(4).glob('*_sm.pdf')))[0].get_text().split())[:420])
print('06',[(x[0],x[2],x[-2]) for x in list(csv.reader(open('groups.csv',encoding='utf-8-sig'))) if x[0]=='06_2' and x[2].startswith(('D12','D13'))])
print('09',[(i,round(b[3]-a[6],9)) for i,(a,b) in enumerate(zip(db['09_3']['1-i'][2:17],db['09_3']['1-j'][2:17]),3) if a[6] and b[3]])
print('02',max(abs(r[7]/r[5]-1.154) for r in db['02_27']['Extended data Fig.9g'][2:27]))

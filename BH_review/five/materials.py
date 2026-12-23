import pymupdf as pdf,shutil,re
from pathlib import Path
out=Path('出版社补充材料');out.mkdir(exist_ok=True)
for stem in ['41589_2026_2161_MOESM1_ESM','41589_2026_2161_MOESM2_ESM','41590_2022_1365_MOESM1_ESM']:
 f=Path.home()/'Downloads'/(stem+'.pdf');doc=pdf.open(f);print(stem,len(doc),doc[0].get_text()[:120]);shutil.copy2(f,out/f.name)
 for p in doc:
  s=' '.join(p.get_text().split())
  if 'Data exclusions' in s:print(s[s.index('Data exclusions')-400:s.index('Data exclusions')+1050])
  for w in p.widgets():
   if w.field_value and len(w.field_value)>24 and re.search('sampl|exclu|replic|random|blind|animal',str(w.field_value),re.I):print(w.field_name,w.field_value[:220])
  if re.search('Fig. 6b|Extended Data Fig. 9g|tumor (size|growth|volume)',s,re.I): print(p.number+1,re.findall('(?i).{0,32}(?:Fig. 6b|Extended Data Fig. 9g|tumor (?:size|growth|volume)).{0,72}',s)[:3])

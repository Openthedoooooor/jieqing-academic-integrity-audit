from base import *
import openpyxl,xlrd,pymupdf as pdf,pickle
from openpyxl.utils import get_column_letter as col
files=[['path','bytes','sha256']];books=[['ID','file','sheets','formulas','comments_xml','creator','sharedStrings']];db={}
for f in sorted(root.rglob('*')):
 if not f.is_file():continue
 files.append([str(f.relative_to(root)),f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest()])
 n=f.relative_to(root).parts[0][:2]
 if n in ('00','99'):continue
 if f.suffix=='.pdf':
  doc=pdf.open(f)
  if n in ('15','20','21'):
   for p in doc:
    if sum(x['bbox'][3]-x['bbox'][1] for x in p.get_image_info())>90:
     p.get_pixmap(matrix=pdf.Matrix(.65,.65)).save(n+'_'+str(p.number+1)+'.png')
  continue
 if f.suffix not in ('.xls','.xlsx'):continue
 key=n+'_'+(re.findall('MOESM(\\d+)',f.name) or [f.stem[-2:]])[0]
 if f.suffix=='.xlsx':
  z=zipfile.ZipFile(f);ns=z.namelist()
  meta=[sum(len(ET.fromstring(z.read(x)).findall('.//{*}f')) for x in ns if re.match('xl/worksheets/sheet[0-9]+.xml',x)),sum('comment' in x.lower() and x.endswith('.xml') for x in ns),ET.fromstring(z.read('docProps/core.xml')).findtext('{*}creator') if 'docProps/core.xml' in ns else '', 'xl/sharedStrings.xml' in ns]
  w=openpyxl.load_workbook(f,read_only=True,data_only=True)
  tabs={s.title:[tuple(r) for r in s.values] for s in w}
 else:
  w=xlrd.open_workbook(str(f));tabs={s.name:[s.row_values(i) for i in range(s.nrows)] for s in w.sheets()};meta=['BIFF未计']*4
 books.append([key,f.name,len(tabs),*meta]);db[key]=tabs
 print(key,meta[0],','.join(tabs)[:85])
save('manifest',files);save('books',books);pickle.dump(db,open('cache.bin','wb'))

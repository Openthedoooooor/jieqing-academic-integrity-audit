from base import *
import pymupdf as pdf
from PIL import Image
def read(f):return list(csv.reader(open(f+'.csv',encoding='utf-8-sig')))
b=read('books')
for r in b:
 if r[1].endswith('.xls'):r[3]='15' if r[0]=='09_12' else '0'
save('workbooks',b)
p=read('pairs');p[0].append('comparison')
for x in p[1:]:x.append({'15':'6i Con / IgG, ECC','20':'1=PEPCK minus, 2=PEPCK plus, 3=G6Pase minus, 4=11beta-HSD1','21':'1e Control / 5a Control, failed alignment, ignore NCC'}[x[0]])
p.append(['21',1,2,371,189,1.476,0.6702,0.508,'1f Control / 5a Control, native PDF'])
save('registration',p)
m=Image.new('RGB',(600,6*130),'white')
for i,f in enumerate(sorted(Path().glob('20??.png'))):
 a=Image.open(f);a.thumbnail((600,130));m.paste(a,(0,130*i))
m.save('all.png')
assert len(read('逐篇复核表'))==22 and len(read('manifest'))==107
for f,n,h in read('manifest')[1:]:assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h
d=pdf.open('复核报告.pdf');print(len(d),sum(len(p.get_links()) for p in d),[len(p.get_text()) for p in d])
Path('说明.txt').write_text("""材料说明　2026-12-21
请从复核报告第 1 页开始。表中编号沿用原包，文件名里的 09_21 等表示第 09 篇的 MOESM21。
manifest 为原包相对路径、大小和 SHA-256。verified 以 DOI 为查询键，records 以旧 PMID 查询并附 Crossref DOI；两个文件不能互换。
workbooks 包含 OOXML 节点数与 BIFF 工作表公式记录数。groups 为机械分组全候选，非定案清单。differences 的 comparison 从 1 编号，value 减 reference 得 difference。JCI 的 delta 为 S7M 减 S7L，数值保持源表单位。
registration 使用第二张图的有效覆盖率。21 的 1e 行为失败对照，请勿引用其变换或相关系数。图片名由篇号及配对号构成，correct21 是正确图对，p21 是原图版的标签，LM 是 S7L、M。图版仅用于核查。
复算可在原包同级目录中新建文件夹，把 scripts 下的 .py 放在该文件夹运行。环境 Python 3.11，依赖 openpyxl、xlrd、pymupdf、numpy、scipy、opencv-python、requests、Pillow、beautifulsoup4。先运行 scan.py，再运行 audit.py、compare.py、confirm.py、count.py、extra.py。图像使用 plates.py、fix21.py、focus.py。后者依赖 contextual.py 及 legends.py 生成的辅助文本。base.py 与 lookup.py 直接执行会在线查询，结果可能更新。仅加载自己生成的 cache.bin。报告人工综合部分不会随脚本自动更新。""",encoding='utf-8-sig')
with zipfile.ZipFile('复核附件.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in '说明.txt 逐篇复核表.csv workbooks.csv verified.csv records.csv manifest.csv JCI.csv differences.csv groups.csv registration.csv'.split():z.write(f)
 for f in ['1512','correct21','p21','LM','labels']+[f.stem for f in Path().glob('20??.png')]:z.write(f+'.png','images/'+f+'.png')
 for f in 'base lookup scan peek audit compare confirm count extra contextual legends plates native fix21 focus'.split():z.write(f+'.py','scripts/'+f+'.py')
print(zipfile.ZipFile('复核附件.zip').testzip())

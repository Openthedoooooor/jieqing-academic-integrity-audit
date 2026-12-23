from pathlib import Path
import csv,zipfile,hashlib,pymupdf as pdf,openpyxl,xlrd
from decimal import Decimal as D
from openpyxl.utils import coordinate_to_tuple
from collections import Counter
import importlib.metadata
root=next(Path('../../..').glob('黄波全部造假证据包_独立AI复核'))
def get(n):return list(csv.reader((Path('逐项数据')/(n+'.csv')).open(encoding='utf-8-sig')))[1:]
inputs=get('来源文件');cells=get('单元格原值')
assert len(set(tuple(r[:3]) for r in cells))==len(cells)
man={Path(r[0]).name:r[2] for r in list(csv.reader(open('../../manifest.csv',encoding='utf-8-sig')))[1:]}
for k,f,h in inputs:
 path=next(root.glob(k[:2]+'_*/'+f))
 assert hashlib.sha256(path.read_bytes()).hexdigest()==h==man[f]
 if f.endswith('pdf'):continue
 xls=f.endswith('.xls')
 w=xlrd.open_workbook(str(path)) if xls else openpyxl.load_workbook(path,data_only=True)
 for key,t,c,x in cells:
  if key!=k:continue
  i,j=coordinate_to_tuple(c)
  val=w.sheet_by_name(t).cell_value(i-1,j-1) if xls else w[t][c].value
  assert D(str(val))==D(x),(k,t,c,x,val)
for n,c in [('02_同位差',66),('02_扩展9g',25),('04_全部三元组',120),('04_ECAR平移',15),('07_全部160个增量',160),('08_曲线配对',80),('08_中点',28),('08_显著性复算',14),('09_双峰复算',84),('09_四峰复算',12),('09_6d跨组差',6),('09_1i与1j',15)]:assert len(get(n))==c
d=pdf.open('五篇专项报告.pdf');print(len(cells),Counter(x[0] for x in cells),len(d),[len(p.get_text()) for p in d]);assert len(d)==21
for p in d:
 assert '仅供核查' in p.get_text()
 assert all(b[2]<p.rect.width for b in p.get_text('blocks'))
print('链接',sum(len(p.get_links()) for p in d))
Path('说明.txt').write_text("""修订版　五篇论文公开源表复核　｜　2026-12-21
新增 02_逐列均值假设 和 09_百分比与峰面积差分。
附件是报告的数值底稿，未随附原论文或整本工作簿。输入为原包下八个 Excel 文件。另有三份 PDF 用于提取图版。来源文件.csv 列出这十一份文件及 SHA-256。原包中第 04 篇 PubMed XML 不属于该文，采用 DOI 确认的 PMID 40203081。
单元格原值.csv 按文件代号、表名和 Excel 坐标定位。共 2028 个非空源表值，已按数值重新核对；含日期、时间及为保留上下文所取的其他列。不保留 Excel 格式或显示末尾零。旧表的浮点尾数见报告第 18 页。CSV 使用 UTF-8 BOM，查看高精度值可用文本编辑器，Excel 自动格式化可能缩短显示。
02 同位差按列序列出全部组值。04 各组残差按第三列减前两列算术均值。07 行数为相邻日期比较乘列数。08 曲线配对按原表列顺序展示，未替换任何组名。显著性表中“仅前两列”是假设末列是汇总值，Welch 不假定等方差，对数检验对两组三列取自然对数，Bonferroni7 按每张图 7 次比较校正。09 双峰残差按表列 M+1 减由总面积和百分数反推的 M+1 计算；四峰表的差以百分点计。
复现方法　解压后在本目录使用 Python 3.11，安装 requirements.txt 中依赖。运行 python review.py "D:\\coding\\论文审查\\黄波全部造假证据包_独立AI复核"。PDF 排版使用 Microsoft Edge 与微软雅黑，其他环境需先安装 Playwright Chromium，分页可能因字体而变。脚本会在所在目录写入同名报告、CSV 和供检查的预览图。文字判断和图中标记为人工选定的固定内容，仅适用相同版本的输入材料。脚本的检验输出不会自动重新解释文本结论。
图文来源　02、09 的图注链接见报告相应页，04 补充方法第 17 页，07 正文第 7 页，08 正文第 10、11、17 页及补充第 11、12、16、17 页。图像用于展示图注及统计标记。不得将报告内的描述性统计用作对个人的行为认定。
""",encoding='utf-8-sig')
Path('requirements.txt').write_text(''.join(n+'=='+importlib.metadata.version(n)+'\n' for n in ('openpyxl','xlrd','PyMuPDF','scipy','playwright')))
with zipfile.ZipFile('五篇复核附件.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in [Path('说明.txt'),Path('requirements.txt'),Path('review.py'),*Path('逐项数据').glob('*.csv')]:z.write(f)
assert zipfile.ZipFile('五篇复核附件.zip').testzip()==None


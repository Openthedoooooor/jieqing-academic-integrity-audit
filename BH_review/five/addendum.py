from pathlib import Path
import pymupdf as pdf,hashlib
from playwright.sync_api import sync_playwright
d=Path('出版社补充材料')
files=sorted(d.glob('*ESM.pdf'))
for f in files:print(f.name, len(pdf.open(f)))
a="""<!doctype html><meta charset="utf-8"><style>@page{size:A4;margin:20mm}body{font:15px/1.75 'Microsoft YaHei';color:#183449}h2{font-size:18px;color:#126a69;border-top:1px solid #cedde1;padding-top:15px}h1{font-size:26px}small{font-size:12px}b{color:#126a69}</style><small>五篇论文专项复核　 /　 2026.12.21　 /　 出版社补充材料</small><h1>研究设计报告对原有判断的影响</h1>
<p>本页补充原报告第 2–4、14–17 页。内置浏览器从 Nature 下载两篇 Reporting Summary 和第 02 篇 Supplementary Information。下列说明依据作者填报的研究设计，尚未取得这两篇的完整订阅正文。</p>
<h2>02　图 6b 的六列数据与五只小鼠</h2>
<p>Reporting Summary 第 2 页 Life sciences study design 写明样本量参考预实验估计，分析未排除数据。作者报告小鼠随机分组，体内研究采用盲法，除图注另作说明外，各项至少有三次生物学独立实验。</p>
<p><b>修订判断　</b>若假设每组六列都是已收集的动物观测、其中一只事后被排除，该假设与作者的无排除声明存在冲突。应优先核对六列中是否有辅助值、图注样本数是否误标，或源表是否与统计版本不同。不能仅凭列数认定实际使用了六只或排除了动物。</p>
<p>随机分组可以平衡组间基线，但其本身不会限定后续各行的列间差。设计报告未给出图 6b 的列定义，也没有解释扩展图 9g 的固定倍率。</p>
<h2>09　归一化与重复使用测量结果</h2>
<p>Reporting Summary 第 2 页称样本量参考既往研究和经验，分析未排除数据。作者区分体内随机分组与体外分组，体内实施盲法，其他实验的数据收集和分析未实施同样的盲法。</p>
<p><b>判断维持　</b>分组说明不能单独解释不同条件下固定的百分点差，未盲法本身也不能证明数据被调整。扩展图 5c 的两种比例可从同一组峰面积得到，这一点仍有数据支持。应继续核对图 1i、1j、6d 和扩展图 5b 的数据换算与校准记录。</p>
<h2>文件核对</h2><small>"""+'<br>'.join(f.name+'　'+str(len(pdf.open(f)))+' 页<br>SHA-256　'+hashlib.sha256(f.read_bytes()).hexdigest() for f in files)+'</small>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe');p=b.new_page();p.set_content(a);p.pdf(path=str(d/'研究设计补充核对.pdf'),prefer_css_page_size=True);b.close()
print(len(pdf.open(d/'研究设计补充核对.pdf')))

from base import *
import base64,html
from playwright.sync_api import sync_playwright
import pymupdf as pdf
v=list(csv.DictReader(open('verified.csv',encoding='utf-8-sig')))
cases=[x.replace('唐可','Ke Tang').split('|') for name in ['cases','cases2'] for x in Path(name+'.txt').read_text(encoding='utf-8-sig').splitlines() if x]
labels=dict(A='优先核查',B='限定保留',C='靶向待核',D='已有声明')
links={1:[6],2:[6,15],6:[1],9:[12,6,1],12:[12,6]}
notes={10:'10.1038/s41590-023-01699-4',17:'10.1016/j.immuni.2025.06.015',21:'10.1038/s41467-025-62941-1'}
def link(url,t):return f'<a href="{url}">{t}</a>'
def pic(n):return '<img src="data:image/png;base64,'+base64.b64encode(Path(n+'.png').read_bytes()).decode()+'">'
def table(head,rs):return '<table><tr>'+''.join('<th>'+x+'</th>' for x in head)+'</tr>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in r)+'</tr>' for r in rs)+'</table>'
pages=[]
def page(title,body):
 i=len(pages)+1;pages.append(f'<section><header>科研诚信复核　 /　 公开材料与数据一致性<span>2026.12.21　 ·　 内部审阅</span></header><h1>{title}</h1><main>{body}</main><footer>黄波署名论文　 /　 21 篇逐项审查　　　仅供核对，不作个人行为认定<span>{i:02}　 /　 11</span></footer></section>')
page('黄波署名论文证据包复核报告','''<div class="lead">原包将 21 篇统一列为“确证造假”，证据不足。<br>建议先核查 6 篇的数据来源、组别或图像归属。</div>
<p>复核以论文实际研究设计为起点。先查图注如何定义样本、分组和重复，再核对表内计算与图像。21 篇均按 DOI 重新匹配，均有 Bo Huang 署名。署名不证明谁生成了某份数据，公开文件也不足以判断主观意图。</p>'''+table(['处置建议','篇数','原包编号'],[[lab,sum(x[0]==k for x in cases),'　'.join(f'{i:02}' for i,x in enumerate(cases,1) if x[0]==k)] for k,lab in labels.items()])+'''<h2>最影响结论的发现</h2>
<p><b>08　时间重排有依据，组别仍需解释。</b> 方法描述约 30 天后出现耐药。重新绘制这段随访有合理性，但另有 55 个数据与不同表头整块对应，图例与表头可能对调。</p>
<p><b>09　同一份测量可用于两个比例。</b> 扩展图 5c 的设计和复算支持共用峰面积。应撤回这项指控，保留其他跨条件数值对应的查询。</p>
<p><b>20、21　图像证据须分开。</b> 第 20 篇不同禁食标签下可见大幅重叠。第 21 篇的图对已经期刊披露，原包还标错了子图。</p>
<h2>五条 PMID 需替换</h2>'''+table(['编号','原 PMID','正确 PMID','刊物'],[[r['ID'],r['old'],link('https://pubmed.ncbi.nlm.nih.gov/'+r['correct']+'/',r['correct']),rows[i]['期刊']] for i,r in enumerate(v) if r['old']!=r['correct']])+'''<p class="small">04、17 的包内 PubMed XML 也是无关文章。第 2–8 页按编号逐篇说明，第 9–10 页展示重点证据，第 11 页列方法与限制。分类按每篇最需处理的一项计数，不代表错误率。</p>''')
data=[['编号','论文','DOI','PMID','Bo Huang顺位','处置','事项','论文说明','复核','判断与请求','链接']]
for i,(r,(k,t,a,b,c)) in enumerate(zip(v,cases),1):
 if i%3==1:body=''
 d=r['DOI'];pub='https://pubmed.ncbi.nlm.nih.gov/'+r['correct']+'/'
 more=[('https://www.nature.com/articles/'+d.split('/')[1]+'/figures/'+str(j),{(2,15):'扩展图9',(9,12):'扩展图5',(12,12):'扩展图5'}.get((i,j),'图'+str(j))) for j in links.get(i,[])]
 if i in notes:more.append(('https://doi.org/'+notes[i],'期刊声明'))
 meta='　'.join([link('https://doi.org/'+d,d),link(pub,'PMID '+r['correct']),'署名 '+r['Bo Huang']]+[link(*m) for m in more])
 body+=f'<article><h3><em class="{k}">{labels[k]}</em>{i:02}　{t}</h3><div class="meta">{meta}</div><p><b>论文说明　</b>{a}</p><p><b>独立核对　</b>{b}</p><p><b>判断与取证　</b>{c}</p></article>'
 data.append([r['ID'],r['title'],d,r['correct'],r['Bo Huang'],labels[k],t,a,b,c,' '.join([pub]+[m[0] for m in more])])
 if i%3==0:page(f'逐篇核对　{i-2:02} – {i:02}',body)
save('逐篇复核表',data)
page('08　曲线可以重绘，组别如何对应？','''<p>原文 Methods 的 <i>Establishment of drug resistance model in vivo</i> 描述早期敏感、约 30 天后恢复增长，并与未处理对照比较。补充 PDF 第 16–17 页图例注明 L、M 各组 n＝5。若对齐肿瘤达到相仿大小后的增长速度，时间起点自然可以不同。</p><center>'''+pic('LM')+'''</center><div class="small">补图 S7L、M 局部。左图为完整随访，右图为从 0 天开始的三组比较。图中体积单位为 10³ mm³。</div>
<h2>按工作表标签逐列比对</h2>'''+table(['S7L 区域','S7M 区域','相等值','其他差值'],[['Ctrl　D255:H265','R-DDP　N275:R285','55 / 55','无'],['DDP　I266:M270','Non-R　D275:H279','20 / 25','第 4 天 ±100']])+'''<p>第一组对应 L 的第 8–28 天与 M 的第 0–20 天。第二组对应 L 的第 30–38 天与 M 的第 0–8 天。M 第 4 天减 L 第 34 天的五个差为 −100、+100、−100、+100、−100。重设时间本身不会改变单只动物的体积。</p>
<h2>图中颜色与表头可能有错位</h2>'''+table(['M 天数','表中 Non-R','表中 R-Ctrl','表中 R-DDP'],[[z[0],*[f'{float(x)/1000:.3f}' for x in z[1:4]]] for z in list(csv.reader(open('JCI.csv',encoding='utf-8-sig')))[1:][2::4]])+'''<p>第 4 天图中黑色 Non-R 点靠近 0.49，表中这一均值在 R-DDP 列组。第 20 天黑点也较低，与该列组的排序相符。这里是图面估读，不能据此自行交换标签。若两列组确实反置，则大块数据对应可由同组随访重绘解释。</p><div class="box">建议调取作图项目、鼠号、起点选择规则及第 34 天记录。先确认列顺序，再核实五处差值和误差条。原包的“跨独立实验克隆”表述应暂缓。</div>''')
page('图像复核　同一视野与实验归属','''<p class="small">每排从左到右为两张原图裁片、红青叠加、绝对灰度差放大 5 倍的伪彩图。显示时统一尺寸，黑色遮罩为未比较区域。相关系数只在配准重叠区计算，与行为性质无直接对应。</p><h2>20　Fig. 1c　PEPCK 禁食前后标签</h2>'''.replace('禁食前后','禁食与非禁食')+pic('2012')+'''<p>两图主要为平移关系。按图示顺序将 PEPCK−、PEPCK＋、G6Pase−、图 2c 的 11β-HSD1 肝癌图编号为 1–4，正负号表示禁食状态。配对 1–2、1–3、2–3 的相关分别为 0.889、0.880、0.906。另三对覆盖较小，证据权重相应降低。</p>
<h2>21　Fig. 1f 与 Fig. 5a　对照组</h2>'''+pic('correct21')+'''<p>从 PDF 嵌图 14 与 48 取左侧对照。相似变换后约覆盖第二图 51%，相关 0.670。变换尺度约 1.476。编辑部另提及的处理组不在本排比较内。'''+link('https://doi.org/'+notes[21],'查看编辑部关注声明')+'''</p><h2>15　Fig. 6i　Con 与 IgG</h2><center>'''+pic('1512')+'''</center><p>初次特征配准相关 0.881，允许仿射微调后为 0.944。参数优化会提高相似性，故两者同时报告。单个球形结构的辨识能力有限，仍须比较未裁剪的相邻视野。</p>''')
page('方法、统计边界与材料索引','''<h2>复核覆盖到哪里</h2><p>对原包 106 个文件生成 SHA-256 清单。主清单 21 个 DOI 去重，用 Crossref 核对 DOI，并以 Europe PMC 的 MED 记录反查题名、PMID、作者次序及通知。检出 10、17 的更正及 21 的关注声明，未见明确撤稿关系。数据库可能滞后。99 目录的其他作者和低等级项目未纳入逐篇结论。</p>
<p>逐项查阅相关图注、方法或补充表。01、02、06、09、12 主要依赖网页、出版社图注和源表，04、17 主要依赖补充材料。未能通读这些论文的全部付费正文。“未见说明”仅限已查材料。8 篇涉及序列的论文核对到公开文字、标签及用途，未重跑全库比对，也未验证实验所用试剂。</p>
<h2>数值与图像如何复算</h2><p>检查 36 本、273 张工作表。32 本 XLSX 的工作表 XML 共 3,087 个公式节点，另查 4 本 XLS 的 BIFF 记录。公式缺失可能来自粘贴数值，文档创建者也不能证明谁修改了数据。以 10⁻⁹ 为一般绝对容差，特别注明者除外。</p>
<p>探索性三元组筛查仅纳入三个互异数。06、14 从 Exp1–3 表头向下至空行，排除连续 Exp4。16 对 Data 页连续数值长度为 3 的倍数者从左分组。三数排序后比较中间值和两端均值。</p>'''+table(['编号','候选组','误差 ≤ 10⁻⁹','误差 ≤ 10⁻⁶'],[['06','196','9','9'],['14','903','58','68'],['16','560','310','311']])+'''<p class="small">这些是机械筛查计数，可能遗漏非标准表头，也可能包含汇总列、共享对照。不能替代逐组样本确认。15、20 用 PDF 432 dpi 渲染，21 用内嵌位图。SIFT、近邻比 0.78、RANSAC 配准，15 另做 ECC 微调。未进行独立人工盲评。</p>
<h2>为什么不引用原包的发生率和“零假阳性”</h2><p>原包列出 Excel 10/28 对 0/153。仅把该表当作既定计数，单侧 Fisher 精确检验为 1.625×10⁻⁹，与原报 6.2×10⁻¹⁰ 不符。原包没有逐篇给出完整对照、选择流程和独立真值，且各模态交叉。不能由此估计个人造假率、假阳性率或师承效应。</p><div class="box">复核附件含逐篇表、原表差值、三元组、图像指标、题录与文件哈希。所有优先级均为调取材料的顺序。任何进一步归责都需原始记录、版本历史、作者答复与独立调查。</div>''')
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#edf1f5;color:#1b3346;font:15px/1.64 "Microsoft YaHei",sans-serif}section{background:white;width:210mm;height:296.8mm;break-after:page;position:relative;margin:18px auto;padding:13mm 16mm 15mm}header,footer,.small,.meta{color:#536b7c;font-size:12px}header{border-bottom:2px solid #167671;padding-bottom:9px;letter-spacing:1px}span{float:right}footer{position:absolute;bottom:10mm;left:16mm;right:16mm;border-top:1px solid #bdcbd5;padding-top:7px}h1{font-size:26px;line-height:1.35;margin:16px 0}h2{font-size:17px;margin:16px 0 7px;color:#146965}h3{font-size:18px;margin:0 0 5px}article{border-top:1px solid #c9d6de;padding:12px 0 10px}p{margin:7px 0}b,a{color:#126c70}a{text-decoration:none}em{font-size:12px;float:right;font-style:normal;color:#265783;background:#e6eff7;padding:3px 9px}em.A{color:#944515;background:#fff0de}em.C{color:#605687;background:#f2effb}em.D{background:#e1f4ef;color:#10665a}.lead,.box{background:#eaf5f4;padding:12px 16px;border-left:4px solid #147875;margin:13px 0}.lead{font-size:19px;font-weight:bold}table{width:100%;border-collapse:collapse;font-size:13px;margin:10px 0}th,td{text-align:left;border-bottom:1px solid #d7e2e8;padding:5px 9px}th{background:#223f57;color:white}img{width:100%;display:block}center img{max-width:470px;margin:8px auto}.meta{font-family:Arial,"Microsoft YaHei"}@media print{body{background:white}section{margin:0}}'''
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless=True)
 p=br.new_page();p.emulate_media(media='print')
 for _ in range(8):
  doc='<html lang="zh"><meta charset="utf-8"><title>黄波署名论文证据包复核报告</title><style>'+css+'</style><body>'+''.join(pages)+'</body></html>';p.set_content(doc)
  gaps=p.evaluate("Array.from(document.querySelectorAll('section'),s=>s.querySelector('footer').getBoundingClientRect().top-s.querySelector('main').getBoundingClientRect().bottom)");print(gaps)
  if min(gaps)>9:break
  for j,g in enumerate(gaps,1):
   if g<10:css+=f'section:nth-child({j}) main{{font-size:{14.7-_*0.25}px;line-height:{1.59-_*0.025}}}'
 Path('复核报告.html').write_text(doc,encoding='utf8');p.pdf(path='复核报告.pdf',print_background=True,prefer_css_page_size=True);br.close()
d=pdf.open('复核报告.pdf');print(len(d));assert len(d)==11
for i in [0,1,8,9,10]:d[i].get_pixmap(matrix=pdf.Matrix(.55,.55)).save(f'review{i}.png')


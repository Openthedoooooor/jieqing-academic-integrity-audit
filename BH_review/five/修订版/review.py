from pathlib import Path
from decimal import Decimal as D
import sys,html,hashlib,base64,zipfile,csv,re,struct,collections,statistics,math
import openpyxl,xlrd,pymupdf as pdf
from scipy.stats import ttest_ind
from openpyxl.utils import get_column_letter as L
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent.parent.parent/'黄波全部造假证据包_独立AI复核'
out=here/'逐项数据';out.mkdir(exist_ok=True)
def save(f,h,rs):
 with (out/(f+'.csv')).open('w',encoding='utf-8-sig',newline='') as fp:csv.writer(fp).writerows([h,*rs])
def find(n,pat):return next(next(root.glob(n+'_*')).glob(pat))
def num(x):
 return D(str(x)) if type(x) in (int,float) else x
def fmt(x):
 if isinstance(x,D):return format(x.normalize(),'f') if x else '0'
 return str(x)
books={};meta=[];raw=[];forms=[]
def read(key,pat):
 f=find(key[:2],pat);h=hashlib.sha256(f.read_bytes()).hexdigest();books[key]={}
 if f.suffix=='.xls':
  w=xlrd.open_workbook(str(f),on_demand=True)
  for t,pos in zip(w.sheet_names(),w._sh_abs_posn):
   while True:
    code,size=struct.unpack_from('<HH',w.mem,pos)
    if code==10:break
    if code in (6,518,1030):
     i,j=struct.unpack_from('<HH',w.mem,pos+4);forms.append([key,t,L(j+1)+str(i+1)])
    pos+=4+size
   s=w.sheet_by_name(t);books[key][t]=[[num(a) for a in s.row_values(i)] for i in range(s.nrows)]
 else:
  w=openpyxl.load_workbook(f,read_only=True,data_only=False)
  for s in w:
   if s.title not in wanted[key]:continue
   arr=[]
   for rr in s:
    for c in rr:
     if c.data_type=='f':forms.append([key,s.title,c.coordinate])
    arr.append([num(c.value) for c in rr])
   books[key][s.title]=arr
  w.close()
 meta.append([key,f.name,h])
wanted={'02_11':['Figure 6a','Figure 6b'],'02_27':['Extended data Fig.9g'],'04_s1':['Fig5'],'07_8':['Fig. 4f'],'08_sd':['Figure 5','Supplementary Figure 5','Supplementary Figure 7'],'09_21':['5b','5c']}
for key in ['02_11','02_27','04_s1','07_8','08_sd','09_21','09_12','09_3']:
 read(key,{'04_s1':'*s1.xlsx','08_sd':'*.xlsx'}.get(key,'*MOESM'+key.split('_')[1]+'_ESM.xls*'))
def block(k,t,a,b,c,d):
 s=books[k][t];rs=[]
 for i in range(a,b+1):
  r=s[i-1][c-1:d];assert len(r)==d-c+1
  for j,x in enumerate(r,c):
   addr=L(j)+str(i);assert [k,t,addr] not in forms
   if x not in (None,''):raw.append([k,t,addr,fmt(x)])
  rs.append(r)
 return rs
def picture(n,pat,pg,rect,scale=2):
 f=find(n,pat);doc=pdf.open(f);b=doc[pg-1].get_pixmap(matrix=pdf.Matrix(scale,scale),clip=pdf.Rect(*rect)).tobytes()
 if not any(r[1]==f.name for r in meta):meta.append([n+'_PDF',f.name,hashlib.sha256(f.read_bytes()).hexdigest()])
 return '<img src="data:image/png;base64,'+base64.b64encode(b).decode()+'">'
titles={'02':('Nature Chemical Biology','10.1038/s41589-026-02161-w','41826762'),'04':('Science Translational Medicine','10.1126/scitranslmed.adr4458','40203081'),'07':('Nature Immunology','10.1038/s41590-023-01738-0','38263463'),'08':('Journal of Clinical Investigation','10.1172/JCI170753','38099490'),'09':('Nature Immunology','10.1038/s41590-022-01365-1','36471170')}
def link(u,t):return '<a href="'+u+'">'+t+'</a>'
def fig(n,j,t):return link('https://www.nature.com/articles/'+titles[n][1].split('/')[1]+'/figures/'+str(j),t)
def tbl(h,rs,cl=''):
 return '<table class="'+cl+'"><thead><tr>'+''.join('<th>'+t+'</th>' for t in h.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+fmt(x)+'</td>' for x in r)+'</tr>' for r in rs)+'</tbody></table>'
def checks(*pairs):return '<div class="checks">'+''.join('<p><b>'+a+'</b>　'+b+'</p>' for a,b in pairs)+'</div>'
def note(s):return '<aside>'+s+'</aside>'
def para(s):return '<p>'+s+'</p>'
def sub(s):return '<h2>'+s+'</h2>'
pages=[]
def page(n,title,desc,body):
 label='专项复核　 /　 '+n
 if n in titles:
  j,d,p=titles[n];label+='　 '+j;desc=link('https://doi.org/'+d,d)+'　 ·　 '+link('https://pubmed.ncbi.nlm.nih.gov/'+p+'/','PMID '+p)+'　 /　 '+desc
 pages.append(f'<section><header>{label}<span>科研数据一致性　　2026.12.21</span></header><h1>{title}</h1><div class="meta">{desc}</div><main>{body}</main><footer>黄波署名论文　 /　 公开源数据专项复核　　　仅供核查，不作个人行为认定<span>{len(pages)+1:02}　/　TOTAL</span></footer></section>')
page('修订版','五篇论文的数值规律与实验设计','核查对象为证据包 02、04、07、08、09　 ·　 按原包编号排列',
'<div class="lead">五篇均可复现特定的数值关系。哪些关系属于正常计算，关键取决于每列代表独立测量、汇总值，还是同一批数据的再次使用。</div>'+
para('本报告把公开源表中的存储值称作“源表值”。它们可能已做换算或整理，不能代替仪器文件和实验记录。所列争议数值区未检出活动公式。公式能够描述这些数字之间的关系，无法由此确定数据生成的工具、方向和原因。')+
tbl('篇号与页码|复算结果|最先需要核对的材料',[
['02　02–04','图 6b 的 132 对同位差均为整数。连续 9 行 WT 呈等差排列。','图注每组 5 只，源表各 6 列。核对纳入名单、列含义与作图项目。'],
['04　05–07','100/120 组三列值的末值接近前两列均值。15 个时间点另有近似固定平移。','仪器导出、板图及第三列定义。时间点不能作为独立样本。'],
['07　08–09','四组共 20 段相邻日期比较，3 段有至少 7 列近似等幅变化。','按动物编号核对体积计算与缺测处理，尤其是 +90、+300、+60。'],
['08　10–13','两段曲线存在时间平移。两幅表达图的 28 组三元数均有中点关系。','先核对组名与鼠号，再核查 n＝3 和显著性标记。'],
['09　14–17','部分比例相差固定百分点。扩展图 5c 的共用峰面积有合理依据。','同位素积分、归一化表与原始精度。共用峰面积不列为异常。']],'prose')+
sub('如何读这些证据')+para('每篇先标出论文的分组和重复定义，再报告数值、例外和可能的处理方式。列的排列仅按表格位置对应。未见样本编号时，不假定两列来自同一个体。没有作者说明支持的替代解释一律作为待验证假设。')+
note('这五篇是从原包中按既有疑点选择的样本。不能由命中比例推算总体发生率，也不能把数值相似度换算成“造假概率”。第 18 页列复核边界。第 19–21 页补查 02、04、09。三篇均未取得完整正文。'))
a=block('02_11','Figure 6a',3,13,2,30);b=block('02_11','Figure 6b',3,13,2,20)
def delta(x,y):return [i-j for i,j in zip(x,y)]
def join(xs):return ' / '.join(map(fmt,xs))
def compact(xs):return fmt(xs[0])+' × 6' if len(set(xs))==1 else join(xs)
z=[];stats=[]
for i,(x,y) in enumerate(zip(a,b),3):
 wt=y[1:7];step=delta(wt[1:],wt[:-1]);ds=[delta(g,wt) for g in [y[7:13],y[13:19],x[23:29]]]
 assert all(q==int(q) for r in ds for q in r)
 for j in range(6):z.append([i,y[0],x[0],j+1,wt[j],y[7+j],y[13+j],x[23+j],*[r[j] for r in ds]])
 stats.append([i,y[0],*[compact(r) for r in ds]])
z02=z.copy()
save('02_同位差','行 6b天 6a天 列序 WT KO1 KO2 1MT KO1减WT KO2减WT 1MT减WT'.split(),z)
page('02','图 6b 的六列如何变化','MOESM11　 /　 Figure 6b　B3:T13',
para(fig('02',6,'出版社图 6 图注')+'将 6b 定义为 WT 与 IDO1 敲除细胞形成的肿瘤生长比较，图示均值±标准差，标注每组 5 只小鼠。源表 WT 为 C:H，KO1 为 I:N，KO2 为 O:T。三组各有 6 列实数，表中无逐列鼠号。')+
sub('WT 全部 11 个时间点　·　源表值')+tbl('行|日|C|D|E|F|G|H',[[i,*r[:7]] for i,r in enumerate(b,3)])+
sub('同一行内相邻列相减')+tbl('行|天数|D−C|E−D|F−E|G−F|H−G',[[i,r[0],*delta(r[2:7],r[1:6])] for i,r in enumerate(b,3)])+
para('第 5–7 行相邻差均为 45.003，第 8–13 行均为 55.003。第 3、4 行出现反向跳变。原包所称“每天都等差”应缩小到 9/11 行。等差发生在同一日期的不同列之间，不是单只小鼠的时间趋势。')+
note('检验第六列是否为均值　H 列等于前五列均值的行数为 '+str(sum(statistics.mean(r[1:6])==r[6] for r in b))+'/11。这个结果排除了“WT 末列始终为前五列均值”的简单解释，仍需查是否另有备用动物或排除列。'))
page('02','跨基因型与跨药物组的平移','MOESM11　 /　 6b 第 3–13 行与 6a 同行对照',
para('每组从左到右与 WT 的 6 列配对。下表用“× 6”表示六列差值相同。6a 的 Y:AD 为 1-MT 50 mg/kg，时间从第 1 天开始，比同行 6b 晚 1 天。配对目的是检查源表结构，不代表个体匹配。')+
tbl('行|6b 日|KO1 − WT|KO2 − WT|6a 的 1-MT − WT',stats,'tiny')+
sub('抽看第 8 行　·　6b 第 10 天与 6a 第 11 天')+
tbl('列序|WT|KO1|KO2|1-MT|三项差值',[[r[3],*r[4:8],join(r[8:])] for r in z if r[0]==8])+
para('两个 KO 组的 132 对差值均为整数，其中 '+str(sum(x==0 for r in z for x in r[8:10]))+' 对为零。第 6–13 行各组在同一行内保持固定差，意味着同一行各组的离均差及标准差完全相同。1-MT 的 66 对差也均为整数。')+
checks(('共用对照或同一批动物','图注分别描述给药与基因型比较。即便共用 WT，也未说明两种 KO 和一个给药组为何保留同一列间偏差。'),('排序、单位换算与舍入','排序可产生递增，统一换算可改变尺度，均不要求 6 个数等间隔或同步保留小数部分。'),('预设模板或示意值','若这些列是由汇总量生成的作图辅助值，规律可以解释。需把真实个体值与作图文件对应后才能判别。'))+
note('需提供每一列的使用标记、两图的个体编号、原始测量与误差条计算。单凭六列不能断言统计时使用了六只。'))
g=block('02_27','Extended data Fig.9g',3,27,2,8)
gr=[[i,r[0],r[4],r[5],r[6],r[4]*D('1.154'),r[6]-r[4]*D('1.154')] for i,r in enumerate(g,3)]
save('02_扩展9g','行 时间 F G H 预测H 残差'.split(),gr)
page('02','扩展图 9g 的固定比例是否来自校准','MOESM27　 /　 Extended data Fig.9g　F3:H27',
para(fig('02',15,'扩展图 9g 图注')+'说明记录同步化细胞荧光，并称有 3 次独立生物学实验。源表 F:H 位于编号 2 下，表头没有逐列解释三列的生成过程。以下核对 H＝1.154 × F，G 原样列出。')+
tbl('行|小时|F|G|H|1.154 × F|H − 预测',gr,'tight')+
checks(('倍率与精度','25 行均有微小残差。最大绝对残差 '+fmt(max(abs(r[-1]) for r in gr))+'，H/F 距 1.154 最大约 1.87×10⁻⁷。与近似比例关系相符。'),('可能的校准','同一通道按常数校准、同一轨迹作两种换算或归一化，可产生这种模式。需查 F、H 是否真是独立样本以及是否共同参与误差条计算。'))+
note('另查 Figure 6a 的 Vehicle 组 C9:G10，两行数值均可写成两位小数。精度改变可能来自导出或舍入，不能仅凭小数位判定输入方式。'))
f4=block('04_s1','Fig5',3,17,3,15)+block('04_s1','Fig5',20,34,3,15)
names=['Ctrl','MP','Succ','SMP'];o=[];tol=D('0.00005')
for m,r in enumerate(f4):
 i=m+3 if m<15 else m+5
 for j,n in enumerate(names):
  a1,a2,a3=r[j*3+1:j*3+4];mid=(a1+a2)/2
  o.append(['ECAR' if m<15 else 'OCR',i,r[0],n,L(4+j*3)+str(i)+':'+L(6+j*3)+str(i),a1,a2,a3,mid,a3-mid])
save('04_全部三元组','指标 行 时间 组 坐标 甲 乙 丙 前两列均值 残差'.split(),o)
def counts(t):return [sum(abs(r[-1])<=t for r in o if r[3]==n) for n in names]
assert counts(tol)==[30,29,30,11]
page('04','Fig. 5E 的三列是否都是测量值','Data File S1　 /　 Fig5　D:O',
para('补充方法 PDF 第 17 页说明用 Seahorse XF24 测量 ECAR 和 OCR。表内每个时间点有 Ctrl、MP、Succ、SMP 四组，每组 3 列。各列没有逐列标示孔号或“均值”。补充第 44 页称 S1 为个体层面数据。主图 5E 完整图注仍待核对。')+
sub('检验第三列是否等于前两列的均值')+para('定义残差 e＝第三列 − (第一列＋第二列)/2。列组依次为 D:F、G:I、J:L、M:O。每组 15 个 ECAR 时点、15 个 OCR 时点，合计 120 个三元组。')+
tbl('绝对容差|Ctrl|MP|Succ|SMP|合计',[[fmt(t),*counts(t),sum(counts(t))] for t in map(D,['0','0.000005','0.00005','0.0001'])])+
sub('逐一列出两段的中点命中数')+tbl('指标|行号|Ctrl|MP|Succ|SMP|合计',[[k,rr,*[sum(abs(r[-1])<=tol for r in o if r[0]==k and r[3]==n) for n in names],sum(abs(r[-1])<=tol for r in o if r[0]==k)] for k,rr in [('ECAR','3–17'),('OCR','20–34')]])+
sub('第 3 行　·　ECAR 首个时间点')+tbl('组别|第一列|第二列|第三列|前两列均值|残差',[[r[3],*r[5:]] for r in o[:4]])+
checks(('末列是汇总值','这个解释可覆盖多数三元组，却不能按同一规则解释全部 SMP 和 MP。需核查各组是否混用了汇总与测量列。'),('仪器连续读数','同一孔反复读数可产生相关性。连续 15 个时点不能作为 15 次独立证据。单纯相关也不要求第三条轨迹逐点取均值。'),('统计上的影响','若第三值由前两值取均值得到，把它作为独立重复会保持均值不变，却把样本标准差缩小到原来的 1/√2。是否实际纳入统计仍待查。'))+
note('优先索取原始测量项目、孔位到列号的对应表、空白扣除与归一化设置。S1 全书有两处公式，位于 Fig4，争议区未检出公式。'))
e4=[[i,*r[:4],r[10],r[10]-r[3],r[10]-r[3]-10] for i,r in enumerate(f4[:15],3)]
save('04_ECAR平移','行 分钟 D E F M M减F 残差'.split(),e4)
page('04','ECAR　两组曲线的差几乎恒定','Ctrl 的 F 列与 SMP 的 M 列　 /　 C3:O17',
para('按同一个时间点比较，M−F 在全部 15 行都接近 10。下表保留源表小数位，最后一列是 M−F−10。列 C 表示分钟。')+
tbl('行|分钟|D|E|F|M|M−F|残差',e4,'tight')+
sub('核对同一时点的其他组')+tbl('组别|第三列相对第一、二列|最大绝对偏差',[[n,str(sum(abs(r[-1])<=tol for r in o[:60] if r[3]==n))+'/15 接近均值',max(abs(r[-1]) for r in o[:60] if r[3]==n)] for n in names])+
checks(('共同基线与固定加数','所有组统一扣除一个空白值不会改变组间差。若 M 和 F 共用一条原始曲线，再分别施加不同常数校正，就能解释固定差。'),('舍入和比例换算','最大残差 0.00004，容许存在导出精度差异。F 随时间大幅变化，M/F 并非常数，单独用固定倍数换算不能解释。'))+
note('M 是 SMP 的首列，F 是 Ctrl 的末列。即使 F 是 Ctrl 平均值，仍需解释另一组的第一列为何与该均值仅差常数。原表未提供列间换算说明。'))
page('04','OCR　找出不符合中点的五组','Fig5　第 20–34 行　 /　 全部 60 组残差',
para('以下按组列出第三值减前两值均值的结果。保留正负号，避免把约等于整数写成精确整数。')+
tbl('行|分钟|Ctrl|MP|Succ|SMP',[[o[j][1],o[j][2],*[r[-1] for r in o[j:j+4]]] for j in range(60,120,4)],'tight')+
sub('超过 0.00005 的全部记录')+
tbl('区域|第一列|第二列|第三列|均值|残差',[[r[4],*r[5:]] for r in o[60:] if abs(r[-1])>tol])+
checks(('舍入能否解释','五个例外与均值相差约 1–3，显著大于同表其余 OCR 的末位舍入量。如此差异无法由保留同样小数位的操作单独产生。'),('整段变动','其中四个例外集中于 SMP 最后四个时间点。应查是否在实验阶段切换时换过列、换过算法或采用单独校正。'),('解释的边界','缺少仪器导出时，不能把近似整数直接解读为人工加减。表格也不能证明这些三列都作为独立样本使用。'))+
note('附件逐行保留全部 120 个三元组，包含未命中的 20 组。没有将仪器重复时间点按独立试验相乘计算概率。'))
groups=['Vehicle','LC','CD8⁺ T + Vehicle','CD8⁺ T + LC'];seven=[];overview=[]
for j,start in enumerate([3,11,19,27]):
 rows=block('07_8','Fig. 4f',start,start+5,2,10)
 for i,(r,s) in enumerate(zip(rows,rows[1:]),start):
  ds=delta(s[1:],r[1:]);mode,cnt=collections.Counter(round(x,6) for x in ds).most_common(1)[0]
  # largest set within 1e-6 of one integer
  near=collections.Counter(round(x) for x in ds if abs(x-round(x))<=D('0.000001'))
  pm,k=near.most_common(1)[0] if near else (None,0)
  overview.append([groups[j],str(i)+'→'+str(i+1),str(r[0])+'→'+str(s[0]),min(ds),max(ds),str(pm)+' × '+str(k) if k>=2 else '—'])
  for col,x,y in zip('CDEFGHIJ',r[1:],s[1:]):seven.append([groups[j],i,r[0],s[0],col,x,y,y-x])
save('07_全部160个增量','组 首行 起始天 终止天 列 早期 晚期 增量'.split(),seven)
def s7(i):return tbl('列|早期值|晚期值|同列增量',[[*r[4:]] for r in seven if r[1]==i],'tight')
page('07','Fig. 4f　逐列复算两组肿瘤体积','MOESM8　 /　 Fig. 4f　C:J，体积单位 mm³',
para('原文 PDF 第 7 页 Fig. 4d–f 描述 OVA-B16 肿瘤随访，图注 f 标注 n＝8 只小鼠，均值±标准误。纵轴以 10³ mm³ 表示。以下沿用源表尺度。C:J 表示原表列序；是否始终按同一鼠号排列，需要分组表确认。')+
sub('Vehicle　第 7→9 天　／　C4:J4 减 C3:J3')+s7(3)+
sub('LC　第 15→17 天　／　C16:J16 减 C15:J15')+s7(15)+
para('Vehicle 为 8/8 同列差 90，因此两个时间点的列间标准差相同。LC 有 5 列精确增加 300，D、I 各多 0.0000005，G 下降 37.271744。以 0.000001 为容差才是 7/8。')+
note('同一动物重复测量可以解释数值相关。相同的绝对增量会保留任意两列之间的差值，这比通常所说的“曲线趋势相近”要求更严格。'))
page('07','全表排查发现另一段固定增量','四组 × 五段相邻日期 × 八列　 /　 160 个差值',
sub('CD8⁺ T + LC　第 9→11 天　／　C29:J29 减 C28:J28')+s7(28)+
para('除 F 列外，另外 7 列均增加 60。以每段 8 列中距同一整数不超过 0.000001 的最大列数扫描，四组的全部结果如下。横线表示没有至少两列同时接近同一整数。')+
tbl('组别|7→9 天|9→11 天|11→13 天|13→15 天|15→17 天',[[n,*[x[-1] for x in overview[j*5:j*5+5]]] for j,n in enumerate(groups)])+
'<div class="split"><div>'+picture('07','原文*.pdf',7,(350,130,453,226),4)+'</div><div>'+para('左图为出版 PDF 的 Fig. 4f。4 组中有 3 组各出现一段固定或近固定增量。图面只展示分组趋势和误差条，无法从图中识别单只动物的变化。')+'</div></div>'+
checks(('按大小排序','若各日都按大小排序，列序可能不对应同一小鼠。Vehicle 第 7、9 天均非单调排列，简单全行排序无法解释这两行。'),('测量精度与补值','同一量尺刻度可产生重复尾数。缺测后统一加值、按组整体平移或模板换算也能产生固定差，但所查图注和方法未说明采用了这些处理。'),('如何区分','逐只核对原始长短径、记录日期、体积计算和缺失值标记，尤其检查 LC 的 G 列及 CD8⁺ T + LC 的 F 列为何不同。'))+
note('这是一项针对相邻天、整数增量的事后筛查。没有把其他 17 段判定为无异常，也没有据此推算行为概率。'))
l=block('08_sd','Supplementary Figure 7',255,265,4,8);m=block('08_sd','Supplementary Figure 7',275,285,14,18)
assert l==m
l2=block('08_sd','Supplementary Figure 7',266,270,9,13);m2=block('08_sd','Supplementary Figure 7',275,279,4,8)
mc=block('08_sd','Supplementary Figure 7',275,285,4,18)
save('08_曲线配对','L行 M行 L列 M列 L值 M值 M减L'.split(),[[i+k,275+k,L(p+j),L(q+j),x,y,y-x] for u,v,i,p,q in [(l,m,255,4,14),(l2,m2,266,9,4)] for k,(aa,bb) in enumerate(zip(u,v)) for j,(x,y) in enumerate(zip(aa,bb))])
page('08','S7L 和 S7M　重设时间轴能解释什么','Supplementary Figure 7　 /　 Ctrl 与 R-DDP',
para('正文第 11 页介绍耐药模型。用药约 30 天后，肿瘤恢复增长，作者比较处理组和未处理组的生长动力学。补充 PDF 第 16–17 页说明 S7L 和 S7M 的各组 n＝5。把不同阶段的起点对齐有研究设计上的理由。')+
'<center>'+picture('08','*supp.pdf',16,(90,531,278,624),4)+'</center>'+
sub('第一段　S7L 的 Ctrl 与 S7M 表头的 R-DDP')+
tbl('L行/M行|天数 L/M|D=N|E=O|F=P|G=Q|H=R',[[str(255+i)+'/'+str(275+i),str(8+2*i)+'/'+str(i*2),*r] for i,r in enumerate(l)],'tight')+
para('D255:H265 和 N275:R285 的 55 个值逐项相同。上表将相等的两个值合并展示。S7L 的第 8–28 天对应 S7M 的第 0–20 天。仅改变时间原点就可复现整个数值块。')+
note('未解决的是组别。纸面上 Ctrl 与 R-DDP 指向不同处理，若 S7M 组名或列顺序对调，这一差异可能有排版解释。应先核对原始图例，不能把两图直接当成独立实验计数。'))
page('08','第二段曲线中有五个差值无法用日期解释','Supplementary Figure 7　 /　 DDP 与 Non-R',
para('S7L 的 I266:M270 代表第 30–38 天，S7M 的 D275:H279 代表第 0–8 天。以下五列依次对应 I/D、J/E、K/F、L/G、M/H。')+
tbl('图/行|天|第 1 列|第 2 列|第 3 列|第 4 列|第 5 列',[[s+str(i+k),day+k*2,*rr] for k in range(5) for s,i,day,rr in [('L ',266,30,l2[k]),('M ',275,0,m2[k])]],'tight')+
para('20/25 个数值相等。M 第 4 天减 L 第 34 天为 −100、+100、−100、+100、−100。其均值相差 −20。统一重设时间起点无法改变任何一只小鼠的体积，单一常数平移也不能产生正负交替。')+
sub('核对图例与三组源表均值　·　单位 10³ mm³')+
tbl('M 天数|D:H　Non-R|I:M　R-Ctrl|N:R　R-DDP',[[2*k,*[f'{statistics.mean(r[j:j+5])/1000:.3f}' for j in (0,5,10)]] for k,r in enumerate(mc)],'tight')+
checks(('表头可能对调','上一页图中第 4 天黑色 Non-R 点约为 0.49，第 20 天约为 1.66，位置更接近表中 N:R。该观察为图面估读，不能代替作图文件。'),('仍需核对','即使对调 D:H 和 N:R 可以解释两段曲线的组别，五个差值仍在。应调取第 34 天测量、鼠号、原始图表与更正记录。')))
q=[];tests=[]
for title,t,i,j in [('5B','Figure 5',3,3),('S5B','Supplementary Figure 5',4,4)]:
 rs=block('08_sd',t,i,i+6,j,j+5)
 for k,r in enumerate(rs):
  gene='ABCDEFG'[k]
  for h in [0,3]:
   x,y,z=r[h:h+3];q.append([title,gene,('Ctrl' if h==0 else ('DDP' if i==3 else '5-FU')),L(j+h)+str(i+k)+':'+L(j+h+2)+str(i+k),x,y,z,z-(x+y)/2])
  a1,a2=map(lambda z:list(map(float,z)),[r[:3],r[3:]])
  pv=[ttest_ind(u,v,equal_var=eq).pvalue for u,v,eq in [(a1,a2,True),(a1[:2],a2[:2],True),(a1,a2,False),(list(map(math.log,a1)),list(map(math.log,a2)),True)]]
  tests.append([title,gene,'***' if k==2 else 'NS',*pv,min(pv[0]*7,1)])
save('08_中点','图 基因 组 区域 第一 第二 第三 中点残差'.split(),q)
save('08_显著性复算','图 基因 原图 三列Student 前两列Student 三列Welch 对数Student 三列Bonferroni7'.split(),tests)
page('08','两幅表达图的 28 个三元组','Figure 5　C3:H9　 /　 Supplementary Figure 5　D4:I10',
para('主文第 10–11 页及补充第 11–12 页分别报告 DDP、5-FU 条件下 PPP1R3 家族表达。两图均注明 n＝3、均值±SD、双侧非配对 Student t 检验。末列给出“第三值减前两值均值”，单位为十亿分之一。')+
tbl('图|基因|组|区域|第一值|第二值|第三值|差 × 10⁹',[[*r[:-1],r[-1]*10**9] for r in q],'tight')+
para('28/28 组的绝对残差不超过 0.0000000005。表格没有明示末列是否属于汇总。两个数及其均值，或均值与两端误差值，都可能生成这种对称结构。排序无法证明哪一个值是计算结果。')+
note('论文画出三个点，图注标 n＝3，因此需要核实三个点各自对应的独立实验记录，以及统计究竟使用了哪份数据。'))
def mismatch(r):return (r[3]>=.001 if r[2]=='***' else r[3]<.05)
page('08','按发表图注复算显著性','图中 C 标 ***，其余标 NS　 /　 两幅图分别检验',
'<div class="twopics">'+picture('08','原文*.pdf',10,(197,48,470,182),3)+picture('08','*supp.pdf',11,(85,205,230,296),4)+'</div>'+
para('左为主图 5B，右为补图 S5B。按表头同一基因两组各三值，在表列尺度做双侧等方差非配对 t 检验，自由度 4。*** 表示 P＜0.001，NS 按 P≥0.05 判断。“不符”包含显著性等级不同。')+
tbl('图|基因|原图|三列 P|核对|仅前两列 P|三列 P × 7',[[*r[:3],f'{r[3]:.6f}','不符' if mismatch(r) else '相符',f'{r[4]:.6f}',f'{r[7]:.6f}'] for r in tests],'tight')+
para('三列复算有 '+str(sum(map(mismatch,tests)))+'/14 项与标记不符。主图 C 的 P＝0.002854，仍低于 0.01，但未达到图示 0.001。主图 G 的 P＝0.000251，图中标 NS。补图 G 的 P＝0.001367，也标 NS。')+
checks(('替代检验','最后一列按图内 7 项作 Bonferroni 校正，上限 1，两图 G 仍低于 0.05。仅取前两列是假设末列为均值的敏感性分析，不主张删点。'),('尚不能确定','若作者使用了归一化前的数据、其他尺度或不同的多重比较方法，结果可能改变。需提供原始重复与统计项目。附件另列 Welch 与对数变换结果。')))

r5=block('09_21','5b',3,14,2,7)
a5=block('09_21','5c',3,8,2,11)
r6=block('09_12','6d',2,14,3,8)
r1=block('09_3','1-i',3,17,2,7);s1=block('09_3','1-j',3,17,2,7)
areas=[]
for t,rs in [('ED5b',r5),('1-i',r1),('1-j',s1)]:
 for i,r in enumerate(rs,3):
  for j,group in [(0,'B:D'),(3,'E:G')]:
   x,y,p=r[j:j+3];areas.append([t,i,group,x,y,p,100*x/(x+y),x-(x+y)*p/100])
save('09_双峰复算','图 行 区域 M1 M0 源表百分比 面积反算百分比 峰面积残差'.split(),areas)
page('09','扩展图 5b　为什么恰好相差 3 个百分点','MOESM21　 /　 5b　B3:G14',
para(fig('09',12,'扩展图 5b 图注')+'说明对照组与 L-NMMA 处理组各报告同位素标记比例，n＝3 次独立实验。以下按工作表同一行相减，并不假定两组实验一一配对。')+
tbl('行|指标|Ctrl　D (%)|处理　G (%)|G−D（百分点）',[[i,['Cit','Arg-succ','Arg','Urea'][(i-3)//3],r[2],r[5],r[5]-r[2]] for i,r in enumerate(r5,3)])+
sub('回到同表的整数峰面积')+
tbl('行|Ctrl M+1|Ctrl M+0|处理 M+1|处理 M+0',[[i,r[0],r[1],r[3],r[4]] for i,r in enumerate(r5,3)],'tight')+
para('按 100 × M+1 / (M+1＋M+0) 反算比例。再用已列百分数乘以总面积反推 M+1，24 项与整数面积之差都小于 0.5。峰面积和比例相容，不能单从尾数判断哪一项先生成。')+
note('前两指标的 6 行同差，Arg 三行均不符合，Urea 分别差 1.5、1.4、1.0。统一的全表加 3 不成立。若有分指标背景补偿或校准，应提供换算记录。图注未说明两组采用固定差值。'))
area3=[]
for i,r in enumerate(a5):
 j=1 if i>=3 else 0
 for col,p in [(0,'Ctrl'),(5,'处理')]:
  xs=r[col:col+4];v=r[col+4];calc=100*xs[j]/sum(xs)
  area3.append([i+3,p,*xs,v,calc,v-calc])
assert all(r[0:4]+r[5:9]==s[0:4]+s[5:9] for r,s in zip(a5[:3],a5[3:]))
save('09_四峰复算','行 组 M3 M2 M1 M0 源表百分比 反算百分比 差'.split(),area3)
page('09','扩展图 5c　共用峰面积可以解释','MOESM21　 /　 5c　B3:K8',
para('图注明确同时报告同一样品中瓜氨酸 m+3 和 m+2 的比例。源表第 3–5 行对应 m+3，第 6–8 行对应 m+2。按同一组的四个峰作分母，按目标峰切换分子。')+
sub('两套比例共用的峰面积　·　相同行对合并展示')+
tbl('行对|组|M+3|M+2|M+1|M+0',[[str(r[0])+'/'+str(r[0]+3),*r[1:6]] for r in area3[:6]])+
sub('12 个百分比逐项核对')+tbl('行|组|分子|源表 (%)|复算 (%)|差（百分点）',[[r[0],r[1],'M+3' if r[0]<6 else 'M+2',r[6],f'{r[7]:.9f}',f'{r[8]:.9f}'] for r in area3],'tight')+
para('例如对照第 3 行与第 6 行，分母都为 6,745,567，分子分别为 570,774 和 171,337。反算结果约为 8.46147% 和 2.53999%。')+
note('24 项重复面积有一致的计算用途，最大偏差不足 0.000006 个百分点。撤回原包将这组共用峰面积解释为跨独立实验复制的指控。该判断只适用于本表 5c。'))
six=[[i,*r] for i,r in enumerate(r6,2)]
def short(x):return fmt(round(x,10))
r6diff=[[i,*[round(r[j+3]-r[j],8) for j in range(3)]] for i,r in enumerate(r6[7:],9)]
save('09_6d跨组差','行 F减C G减D H减E'.split(),r6diff)
page('09','图 6d　比较不同代谢物及处理组','MOESM12　 /　 6d　C:H，源表单位 ng/mg protein',
para(fig('09',6,'主图 6d')+'比较 Ctrl 与 OE-Cps1 条件下的代谢物。表中 C:E 和 F:H 各三列。先在同列比较两种物质，再比较同一物质在两组相应列的差值。旧版 XLS 数值按小数点后最多 10 位显示，以消除二进制浮点尾差。')+
tbl('列|组|蛋白浓度|Orn 第10行|Urea 第14行|Urea−Orn',[[L(j+3),'Ctrl' if j<3 else 'OE-Cps1',r6[0][j],short(r6[8][j]),short(r6[12][j]),short(r6[12][j]-r6[8][j])] for j in range(6)])+
sub('逐项检查 6 种物质的跨组差')+
tbl('行|物质|F−C|G−D|H−E',[[r[0],['CP','Orn','Cit','Arg-succ','Arg','Urea'][j],*[short(x) for x in r[1:]]] for j,r in enumerate(r6diff)])+
para('除 CP 的三项之外，其余 15 项均在 10⁻⁸ 的容差内为整数。跨组的三个位置没有个体配对依据，所以这里仅描述表格排列，不能据此选择配对检验。')+
sub('同一分母能否自动造成整数差？')+
tbl('列|Orn 峰面积|Urea 峰面积|蛋白浓度',[[L(j+3),int(r6[2][j]),int(r6[6][j]),r6[0][j]] for j in range(6)],'tight')+
note('两种物质按同一样本蛋白量归一化有设计依据，但共享分母不要求结果的小数部分完全相同。不同物质有各自的换算关系，缺少原始积分、标准曲线和单位换算表，不能从面积直接裁定浓度错误。'))
pairs=[[i,['CP','Cit','Arg-succ','Arg','Urea'][(i-3)//3],a[5],b[2],b[2]-a[5]] for i,(a,b) in enumerate(zip(r1,s1),3)]
save('09_1i与1j','行 物质 1i_G 1j_D 差'.split(),pairs)
page('09','图 1i 与 1j　共享对照能否解释尾数','MOESM3　 /　 1-i 的 G 列与 1-j 的 D 列',
para(fig('09',1,'主图 1 图注')+'说明 1i 比较两种细胞状态，1j 在其中一种状态下加入处理。两图在实验背景上有交集，因此必须考虑共用对照。按原有顺序比较 1i 的 IL-15 与 1j 的 Ctrl。')+
tbl('行|物质|1-i　G (%)|1-j　D (%)|差（百分点）',[[i,n,short(x),short(y),short(z)] for i,n,x,y,z in pairs],'tight')+
para('15 个差均为 0.1 的整数倍，其中 1 个为 0。差从 0 到 1.0 不等。两表中比例的高精度尾数相同，峰面积并不相同。例如第 3 行为 1,235,327 / 49,856,314 和 895,091 / 34,654,512（按 M+1、M+0 顺序）。')+
checks(('直接共用数据','同一组完整测量直接复用应当逐项相等，不能覆盖这里的 14 个非零差。不同批次使用共同基线或进行离散调整仍有可能。'),('面积导出精度','两张表 60 个比例乘以对应总面积后，均比表列 M+1 大，但差不足 1 个面积单位。与向下取整相容，不能由此确定计算顺序，也不能单独解释跨图的 0.1 阶梯。'),('还需查证','调取两图样本是否共用的清单、峰表的未取整版本和校正脚本。缺少这些材料，不能判断这些差值是预设校准、整理过程还是录入问题。'))+
note('本篇分开处理四项证据。扩展图 5c 的重复有合理解释，扩展图 5b、主图 6d、1i/1j 的数值对应仍需核查。'))
raw=list(dict.fromkeys(tuple(r) for r in raw))
save('单元格原值',['文件代号','工作表','坐标','值'],raw)
save('来源文件',['代号','文件名','SHA256'],meta)
page('复核方法','材料范围、复算规则与取证顺序','核查对象为本地证据包的八个工作簿　 /　 原文件只读',
tbl('编号|工作簿与依据|本次能判断的边界',[
['02','MOESM11、27；出版社图 6、扩展图 9。','查到图注、网页及源表，未覆盖全部正文方法。'],
['04','Data File S1；补充方法第 17 页。','原包 PMID 错误，按 DOI 更正为 40203081。缺主图完整图注。'],
['07','MOESM8；正文第 7 页图 4 和方法。','无逐只动物的原始测量与缺失记录。'],
['08','JCI170753.sdval；正文 10–11、17 页，补充 11–12、16–17 页。','能复算所列数值，不能确定作图项目使用的列顺序或统计输入。'],
['09','MOESM3、12、21；主图 1、6 与扩展图 5。','未覆盖全部正文方法。原始积分、校准与批次信息不可见。']],'prose')+
sub('复算口径')+para('PDF 页码按文件起始页计。XLSX 用 openpyxl 读取单元格并检查目标区公式，XLS 用 xlrd 读取并按工作表扫描 BIFF 公式记录。第 09 篇 MOESM12 的 15 个公式均在 6h。复核针对证据包副本，未将每份文件与出版社最新版本逐字节核对。')+
para('按数值读入后的最短十进制表示计算差值，去掉末尾零不改变数值。第 09 篇旧版表的整数或十分位判定容差为 10⁻⁸。第 04、07 篇另列容差。第 08 篇用 SciPy 对源表数值做假设检验；未将三列独立性当作已证事实。')+
sub('附件和复核建议')+para('《单元格原值》保留文件代号、工作表、坐标及值。《来源文件》记录输入文件哈希。各编号 CSV 提供逐行复算结果，列名与表内坐标相互对应。复算脚本及使用说明随附。')+
note('建议首先核对第 08 篇的统计项目、第 07 篇的逐只记录和第 02 篇的入组清单，再核对第 04 篇列定义、第 09 篇换算过程。上述疑点最多说明公开材料有待解释，不构成对任何作者行为的裁决。'))

new=[]
for j,n in enumerate(['WT','KO1','KO2','1-MT'],4):
 for i in range(11):
  vals=[r[j] for r in z02[6*i:6*i+6]]
  for k,x in enumerate(vals):
   rest=vals[:k]+vals[k+1:];avg=statistics.mean(rest)
   new.append([n,i+3,k+1,x,avg,x-avg,statistics.stdev(rest)])
save('02_逐列均值假设','组 行 候选位置 候选值 其余五列均值 差值 其余五列SD'.split(),new)
assert min(abs(r[5]) for r in new)>D('.001')
page('02','复查六列中是否含有汇总值','修订补页　 /　 依据出版社研究设计报告第 2 页与图 6a、6b',
para('作者称样本量参考预实验估计，分析未排除数据。小鼠随机分组，体内实验采用盲法。作者同时说明一般至少进行三次生物学独立实验，具体图注可另有规定。图 6b 的每组 5 只应按该图注理解。')+
sub('排查一　六列中的任意一列能否是另五列的均值？')+
para('对每个时间点轮流拿出一列，比较该列与另五列均值。以 0.001 为绝对容差，覆盖三位小数的舍入误差。WT、KO1、KO2 各 66 次比较都没有命中。图 6a 的 1-MT 50 mg/kg 组另做 66 次比较，也没有命中。各次比较相互关联，不作独立概率检验。')+
sub('排查二　任选五列能否改变判断？')+
para('以第 13 行为例。列数直接影响均值和样本标准差。以下把六种取五列的可能结果取最小和最大值，未假定实际删去任何动物。')+
tbl('组别|六列均值|六列 SD|五列均值范围|五列 SD 范围',[[n,f'{statistics.mean([x[3] for x in new if x[0]==n and x[1]==13]):.4f}',f'{statistics.stdev([x[3] for x in new if x[0]==n and x[1]==13]):.3f}',*[f'{min(rr):.3f}–{max(rr):.3f}' for rr in [[x[j] for x in new if x[0]==n and x[1]==13] for j in [4,6]]]] for n in ['WT','KO1','KO2','1-MT']])+
para('如果各组取相同五个列位置，第 6–13 行组间平移关系依然存在，标准差仍相同。若各组选取不同位置，误差条可能改变，不能仅凭源表六列计算值重建发表结果。')+
checks(('无排除声明的含义','假设六列均为纳入后的独立观测、其中一列事后剔除，与作者的无排除声明存在冲突。若表中有作图辅助值、样本数标注错误或导出版本差异，则不一定存在剔除。'),('图 9g 的比例','同步化能够使曲线趋势一致，但不会强制幅度之比恒定。若 F 和 H 是同一信号的校准前后值则可解释。研究设计报告没有给出通道映射。'))+
note('保留对列定义和跨组平移的查询。附表列出 264 次逐列复算。完整订阅正文尚未取得，以上仅针对已查图注、研究设计报告与源表。'))
page('04','个体层面数据的定义如何影响判断','修订补页　 /　 补充材料第 17、44 页与 MDAR 报告第 3–4 页',
para('补充材料第 44 页说明 Data File S1 提供主文中 n 小于 20 的图的个体层面数据。第 17 页说明测量平台。MDAR 报告将重复次数及技术或生物学重复的定义指向方法部分，表格本身没有指明 Fig. 5E 的列身份。')+
sub('按组拆开看　每格分母为 15 个时间点')+
tbl('组别|ECAR 完全相等|ECAR 容差内|OCR 完全相等|OCR 容差内',[[n,*[sum(abs(x[-1])<=t for x in o if x[0]==kind and x[3]==n) for kind in ['ECAR','OCR'] for t in [0,tol]]] for n in names])+
para('以源表存储值计算，43/120 组末值与前两列均值完全相同，另 57 组仅在 0.00005 容差内相符，20 组超过容差。因而不能使用“100 组精确相等”的表述。')+
sub('比较三个可检验的解释')+
checks(('每组固定由两孔和均值组成','Ctrl、Succ 符合这种近似结构。但 SMP 的 ECAR 全部 15 组均超过容差，OCR 有 4 组例外；MP 的 OCR 也有 1 组例外。全表统一的两孔加均值解释不充分。'),('个体值与汇总列混排','文件总说明没有禁止同表附上均值。假如每组三列中有汇总值，应提供列字典，说明哪些列参与计算以及每个点的 n。不能凭文件名把三列都视为独立生物学重复。'),('跨组共用信号后作基线校正','若 M 和 F 源于同一条信号而加上不同常数，固定差在数学上可解释。为什么 Ctrl 末列与 SMP 首列共用信号，仍需从仪器孔位和校正流程验证。'))+
note('核查重点是第三列的定义和是否参与误差条计算。缺少主文 Fig. 5E 全图注，现阶段不能认定样本量被放大，也不能确认数值是由软件公式产生的。'))
diff9=[]
for j in range(0,24,2):
 u,v=areas[j:j+2];diff9.append([u[1],v[5]-u[5],v[6]-u[6],v[6]-u[6]-v[5]+u[5]])
save('09_百分比与峰面积差分','行 表列百分点差 面积反算百分点差 两者之差'.split(),diff9)
page('09','整数峰面积能否复现精确的三点差值？','修订补页　 /　 研究设计报告第 2 页与扩展图 5b、5c',
para('研究设计报告称分析未排除数据。体内实验采用随机分组和盲法，其他实验的采集与分析没有采用同样的盲法。研究设计层面的分组说明没有定义每个代谢物的背景校正、峰面积取整或样本配对。')+
sub('按整数面积独立重算两组比例后再相减')+
para('对同一行的处理、对照分别计算 100 × M+1 / (M+1＋M+0)，再求处理减对照。最右列为反算差减表列差，所有差值单位均为百分点。')+
tbl('行|指标|源表比例之差|面积反算差|两者之差',[[r[0],['Cit','Arg-succ','Arg','Urea'][j//3],*[f'{v:.9f}' for v in r[1:]]] for j,r in enumerate(diff9)],'tight')+
checks(('精确相等发生在哪一层','第 3–8 行的源表比例差均为 3，但按整数面积重新计算，没有一行精确为 3。近似差值仍在，最大偏离约 0.000078 个百分点。'),('取整是否足以解释','全部 24 个比例反推的 M+1 与表列整数面积相差不足半个单位。未取整积分与整数导出可以相容。两组比例为何高精度地保持固定差，仍需未舍入峰表和完整换算过程。'))+
note('扩展图 5c 使用相同峰面积计算不同同位素比例的解释继续成立。不能把 5b 的比例规律外推成仪器原始信号被改写。主图 6d、1i 和 1j 的判断见第 16–17 页。'))

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#183449;background:#edf2f3;font:15px/1.64 'Microsoft YaHei',sans-serif}section{width:210mm;height:296.8mm;background:white;position:relative;break-after:page;margin:16px auto;padding:13mm 15mm}header,footer,.meta{color:#526c7e;font:12px/1.6 'Microsoft YaHei'}header{border-bottom:2px solid #167471;padding-bottom:9px}footer{position:absolute;bottom:10mm;left:15mm;right:15mm;border-top:1px solid #c4d6d9;padding-top:7px}span{float:right}h1{font-size:26px;margin:15px 0 2px}h2{margin:16px 0 6px;color:#126a69;font-size:17px}.meta{margin-bottom:15px}p{margin:8px 0}a,b{color:#076c69;text-decoration:none}table{border-collapse:collapse;width:100%;font:13.5px/1.42 Arial,'Microsoft YaHei';font-variant-numeric:tabular-nums;margin:10px 0 13px}tr:nth-child(even){background:#eff6f6}td,th{text-align:right;padding:5px 6px;border-bottom:1px solid #cfdee3;white-space:nowrap}th{color:white;background:#203f56;font-weight:500}td:first-child,th:first-child{text-align:left;font-weight:bold}table.prose td,table.prose th{text-align:left;white-space:normal;vertical-align:top;padding:10px 9px;line-height:1.7}table.prose td:first-child{width:15%}table.prose td:nth-child(2){width:43%}table.tight{font-size:13px}table.tight td,table.tight th{padding:3px 4px}table.tiny{font-size:11.6px}table.tiny td,table.tiny th{padding:5px 3px}aside,.lead{margin:14px 0;background:#eaf5f2;border-left:4px solid #167471;padding:11px 15px}aside{font-size:14px}.lead{font-size:18px;font-weight:bold;line-height:1.7}.checks{margin-top:15px;border-top:1px solid #92adaf;padding-top:3px}.split,.twopics{display:flex;gap:18px;align-items:center}.split div:first-child{flex:0 0 30%}.split img{width:100%}.twopics img{width:55%;height:155px;object-fit:contain}.twopics img+img{width:41%}center img{width:410px;display:block}@media print{section{margin:0}body{background:white}}"""
assert len(pages)==21
with sync_playwright() as pw:
 edge=Path('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe')
 br=pw.chromium.launch(headless=True,**({'executable_path':str(edge)} if edge.exists() else {}))
 p=br.new_page();p.emulate_media(media='print')
 for _ in range(12):
  doc='<html lang="zh"><meta charset="utf-8"><title>五篇论文的数值规律与实验设计</title><style>'+css+'</style><body>'+''.join(pages).replace('TOTAL','21')+'</body></html>';p.set_content(doc)
  sizes=p.evaluate("Array.from(document.querySelectorAll('section'),s=>[Math.round(s.querySelector('footer').getBoundingClientRect().top-s.querySelector('main').getBoundingClientRect().bottom),s.querySelector('main').scrollWidth-s.querySelector('main').clientWidth])")
  print(sizes)
  if all(g>12 and w<2 for g,w in sizes):break
  for i,(g,w) in enumerate(sizes,1):
   if g<13 or w>1:css+=f'section:nth-child({i}) main{{zoom:{.975-.02*_}}}'
 assert min(g for g,w in sizes)>8
 (here/'五篇专项报告.html').write_text(doc,encoding='utf8');p.pdf(path=str(here/'五篇专项报告.pdf'),print_background=True,prefer_css_page_size=True);br.close()
d=pdf.open(here/'五篇专项报告.pdf');assert len(d)==21
for i in [1,19,20,21]:d[i-1].get_pixmap(matrix=pdf.Matrix(.62,.62)).save(here/f'page{i}.png')
print('checks',len(raw),len(forms),len(tests),sum(map(mismatch,tests)),counts(D(0)))




import re,docx
from docx.shared import Pt,RGBColor,Cm
from docx.oxml.ns import qn
R='/home/user/ojedmksaemckdsokjmenjncdklerfml/'
t=open('骨架一.txt',encoding='utf-8').read(); old=open('骨架一_头稿.txt',encoding='utf-8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:30]); t=t.replace(a,b)
r('五个人拴一根绳，亮了走，拽一下；黑了停，拽两下。','五个人拴一根绳，谁也不许出声，全靠拽：拽一下，走；拽两下，停；拽三下，有人踩空了，一齐往前拉。')
r('拽一下，左；拽两下，右。她看不见，她信他。三招过去，严七明白了，那根绳，他手里也攥着一头。下一刀他先到了。苏衍手心里全是汗。他把绳拽了三下。三下，在铜器屋里，就是「拽」。钱满、陈队、老头谁也不晓得出了啥事，手比脑子快，一齐往前死命一拽，严七叫绳子扯得离了地。','绳往左一荡，人在左；往右一荡，人在右。她看不见，她信他。三招过去，严七明白了：绳子的末一头，就缠在他自己腕子上，绳往哪边荡，他也晓得。下一刀他先到了。苏衍手心里全是汗，忽然不荡了。他把绳拽了三下。钱满、陈队、老头谁也不晓得出了啥事，只当有人踩空了，手比脑子快，一齐往前死命一拉，严七叫自己腕子上的绳扯得离了地，摔在厚厚的白叶子里，一点响都没有。')
r('陈队拿一根竹签，坐下来，','陈队把苏衍从鼎上薅了下来，自己拿一根竹签，坐下，')
open('骨架一.txt','w',encoding='utf-8').write(t)
def secs(x):
    d={};k=None
    for l in x.split('\n'):
        if l.startswith('#'): k=re.sub(r'^#+ (\d+ )?','',l); d[k]=[]
        elif k and l.strip(): d[k].append(l)
    return d
O=secs(old); oldl={l for l in old.split('\n')}; BLUE=(0x1F,0x4E,0xD8); RED=(0xB0,0x20,0x20)
d=docx.Document(); s=d.sections[0]; s.left_margin=s.right_margin=Cm(2.3); s.top_margin=s.bottom_margin=Cm(2)
def f(run,z,b=False,c=None):
    run.font.size=Pt(z); run.bold=b; run._element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'宋体')
    if c: run.font.color.rgb=RGBColor(*c)
nb=0
for l in t.split('\n'):
    if not l.strip(): continue
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(4); p.paragraph_format.line_spacing=1.35
    ch=None if l in oldl else BLUE
    if l.startswith('# '): p.paragraph_format.space_before=Pt(16); p.paragraph_format.keep_with_next=True; f(p.add_run(l[2:]),17,True)
    elif l.startswith('## '):
        n=l[3:].split(' ')[0]; p.paragraph_format.space_before=Pt(8); p.paragraph_format.keep_with_next=True
        f(p.add_run(l[3:]),13,True,RED if n in {'14','18','26','30','31','36'} else None)
    else:
        nb+=bool(ch); x=('· '+l[2:]) if l.startswith('- ') else l
        if l.startswith('- '): p.paragraph_format.left_indent=Cm(0.6)
        f(p.add_run(x),12,False,ch)
d.save('第一卷_新骨架_第二稿.docx'); print('标蓝段',nb)
# 书脑
p=R+'九鼎镇气/书脑.md'; s=open(p,encoding='utf-8').read()
def q(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:40]); s=s.replace(a,b)
a=s.index('**骨架头一稿（1225'); m='**骨架里头我自己还不踏实的几处'; b=s.index('\n',s.index(m))
k=t.index('# 第一截'); out=[]; sec=''
for l in t[k:].split('\n'):
    if l.startswith('# '): out.append('\n**'+l[2:]+'**')
    elif l.startswith('## '): sec=l[3:]
    elif l.strip(): out.append('- **'+sec+'**：'+l)
s=s[:a]+'''**骨架第二稿（1225，令113、114；头一稿的中间那一段重搭过）**

> 全卷一问：正月廿七后晌四点半以前，他走不走得到它手心里，教不教得会它撒手。四个对头：塬底下那个活物，联络员，黎东来，赵阙（只露面）。五场硬仗五个味：14 瘆人带笑，18 静得喘不上气，26 黑里一场谁也不能出声的架，30—31 悲壮，36 解气。底稿在存底枝 `_在补/框架重造/加戏/子/骨架一.txt`。
'''+'\n'.join(out)+'''

**中间这一段靠啥把人的心提住**：一根线是钟点，廿七后晌四点半；一根线是严七，22 他端着碗放他们过去，24 他等的那句话叫苏衍说了出来，25 他摸到了绳上，26 动手；一根线是沈鸢那把刀，看的人比苏衍先觉出来，她原本是冲着他来的。一章推着一章：纸房子烧了，村里人信老苏头回来了，才有扮鬼；扮鬼听见了锁子的难处，才有「你喊」；十万块扣光了，才有末了的讨账；啃罐子招来严七，才有黑里那一架；掉了一根筷子，才有点名。

**还不踏实的几处（往下接着磨）**：①36 黎东来凭啥当场认账，要给他一个非认不可的缘故，还要想好他身边的人会咋样拦；②26 师兄妹这一架，跟后头九卷两个人碰面的说法要对一遍（〔人·严七〕、第042章那几句）；③那面罐子墙全黑了，后头几卷还用不用得着，要对一遍；④21 八个人里头混进一个沈鸢，天黑，蒙着脸，锁子晓得，旁的人咋样没有看出来。'''+s[b:]
q('**三十七章（先前四十五章，四场硬仗算在里头）**','**三十八章（先前四十五章，五场硬仗算在里头）**')
q('7. **四场硬仗，一场一个打法、一个场子，谁也不像谁','7. **五场硬仗，一场一个打法、一个场子，谁也不像谁')
q('   - **第三仗，白柏林：两千年没有人喊过收工（悲壮）**','''   - **中间一仗，白柏林：端着碗哩（1225 添，令114）**。严七有个死规矩，端起碗不动手，搁下碗才动手。林子里谁出一声，谁叫须子提走，师兄妹两个在黑里拼命，谁也不敢出一点声，刀磕向石头，自己伸手垫住。看得见的就苏衍一个（他看人身上那层亮），喊不得，拿手里的绳给沈鸢报左右；严七腕子上也缠着绳头，反拿这根绳听他报；苏衍就拽三下，前头三个人只当有人踩空，一齐死命一拉，把严七扯得离了地。饭盒掉出来，两个拼命的人一齐扑过去接，沈鸢把盖子给他扣上，他一低头，自己又端着碗了。末一根筷子没有人接住，喀，引出点名。**看的人盯住一样：别出声。主将沈鸢，跟苏衍两个头一回一条心。**
   - **第三仗，白柏林：两千年没有人喊过收工（悲壮）**''')
s=s.rstrip('\n')+'''
114. **先磨中间那十章（1225，作者点的）**：18 到箍窑当中重搭，添一场「端着碗哩」，纸房子、扮鬼、抬去换钱三章各换一个想不到的扣子，后头一章叫前头一章推着走。**所立**：改骨架以前先翻老稿子原来是咋写的。这回「三十一口」凭记性写成了趁他嚼饭听不见，把原来「端着碗不动手」那个好扣子写丢了，翻出来才换回去。
'''
open(p,'w',encoding='utf-8').write(s)
q2=R+'00_总章.md'; z=open(q2,encoding='utf-8').read(); x='**新骨架头一稿（三十七章、四场硬仗）1225 写好给作者看了'; assert z.count(x)==1
open(q2,'w',encoding='utf-8').write(z.replace(x,'**新骨架第二稿（三十八章、五场硬仗）1225 写好给作者看了'))

import re,docx
from docx.shared import Pt,RGBColor,Cm
from docx.oxml.ns import qn
R='/home/user/ojedmksaemckdsokjmenjncdklerfml/'
t=open('骨架一.txt',encoding='utf-8').read(); old=open('骨架一_三稿.txt',encoding='utf-8').read()
oldl=set(re.sub(r'^## \d+ ','## ',l) for l in old.split('\n')); BLUE=(0x1F,0x4E,0xD8); RED=(0xB0,0x20,0x20)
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
        f(p.add_run(l[3:]),13,True,RED if n in {'14','18','26','30','31','37'} else None)
    elif ch is None or l.startswith('- '):
        if l.startswith('- '): p.paragraph_format.left_indent=Cm(0.6)
        f(p.add_run(('· '+l[2:]) if l.startswith('- ') else l),12,False,ch)
    else:   # 一句一句标蓝
        nb+=1
        for x in re.findall(r'[^。？！]*[。？！]+[」]?|[^。？！]+$',l): f(p.add_run(x),12,False,None if x in old else BLUE)
d.save('第一卷_新骨架_第四稿.docx'); print('有改动的段',nb)
p=R+'九鼎镇气/书脑.md'; s=open(p,encoding='utf-8').read()
def q(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:40]); s=s.replace(a,b)
a=s.index('**骨架第三稿（1225'); b=s.index('**中间这一段靠啥把人的心提住**')
k=t.index('# 第一截'); out=[]; sec=''; first=True
for l in t[k:].split('\n'):
    if l.startswith('# '): out.append('\n**'+l[2:]+'**')
    elif l.startswith('## '): sec=l[3:]; first=True
    elif l.strip(): out.append(('- **'+sec+'**：' if first else '  - ')+l); first=False
s=s[:a]+'''**骨架第四稿（1225，令113—116；跟后头九卷对过一遍）**

> 全卷一问：正月廿七后晌四点半以前，他走不走得到它手心里，教不教得会它撒手。四个对头：塬底下那个活物，联络员，黎东来（不露脸，只有声），赵阙（只露面）。五场硬仗五个味：14 瘆人带笑，18 静得喘不上气，26 黑里一场谁也不能出声的架，30—31 悲壮，37 解气带笑。底稿跟对账单在存底枝 `_在补/框架重造/加戏/子/`：骨架一.txt，后卷要对.md。
'''+'\n'.join(out)+'\n\n'+s[b:]
a=s.index('**讨账那一场的理**'); b=s.index('\n',a)
s=s[:a]+'''**排队那一场的理（37）**：①黎东来为啥认账：他是算账的人，点误了，车上那二十张脸又叫家里人认下了，这二十个人他用不成了，留着是赔钱。②苏衍凭啥算得准：左手隔四个来钟头凉一回，他记了五天；黎东来没有准点，只能把人早早拉到坑口边上等。③为啥没有人能撵：人家在买票。④他没有输干净：丁家后生在西边，苏衍得往西走。⑤「我不走了，你等得起么」「搭台子念告示」「兑那十万」三样都是第153章的底牌，第一卷一样也不碰。

**跟后头九卷对过（令116）**：后九卷指回第一卷的扣子，一条一条过了，跟新骨架顶着的十来处，记在「后卷要对」那张单子上：一半是后头等着用、新骨架写漏了的，已经补进第四稿（扣锅歌，石门认血白的那一绺，沈鸢断的左肩，他渡给沈鸢的那一口气，严七后脖子上那一刀，根生，胶卷，钱满在宝鸡引走人，九股绳，蓝布）；一半是后头要改口的（48、72、153、154、274 几章跟悬赏的口径），**等他认了第一卷再动**。写第一卷每一章以前，先照单子第二节把那一章该埋的小扣子带上。'''+s[b:]
a=s.index('**还不踏实的几处（往下接着磨）**'); b=s.index('\n',a)
s=s[:a]+'''**还不踏实的几处（往下接着磨）**：①四十章，鼎吐了以后还有九章，先前读的人嫌的就是后头长，33、37 两场得把人拴牢，35、36 要短；②21 八个人里头混进一个沈鸢，天黑，蒙着脸，锁子晓得，旁的人咋样没有看出来；③30 几百个死人能顶住那只手多大一会儿，前头得先叫人见过一回他们的力气；④37 那面钟、那只凉手、那条队，三样得早早叫人看明白，一乱就不好看了。'''+s[b:]
q('**三十八章（先前四十五章，五场硬仗算在里头）**','**四十章（先前四十五章，五场硬仗算在里头）**')
a=s.index('   - **末一仗，兵马俑门口：讨账（解气）**'); b=s.index('\n',a)
s=s[:a]+'''   - **末一仗，兵马俑门口：排队（解气带笑）**。对头是黎东来，一根指头都不碰他，误他的点。一塬人搭着白毛巾在售票窗口排队买票，一毛一毛地数钱，游客也跟着往后站；苏衍算准了那头两点整翻身，叫一条长队往当中一收，把等着送人下坑的大轿车箍死在正中间。偏偏他自己叫老民警铐在岗亭里，只能拿右手在玻璃上敲三下。**看的人盯住一样：墙上那面钟。想不到的一下：他们排队不是为买票，是为误点。**「不急，叫他们一个一个来。」「……还人便宜。」赢完了，还剩一个来寻男人的女人，叫他晓得哪一句话欠着人命。**主将是当初抬着他去换钱的那些老百姓。**'''+s[b:]
s=s.rstrip('\n')+'''
116. **先对后头九卷（1225，作者令）**：对出来第三稿的讨账跟第153章几乎是同一场戏（搭台子、念告示、话筒对质、数十万块），第五卷那一场埋了四卷，留它；第一卷换成排队误点，那两笔好的挪给153章用。骨架补成第四稿，四十章；后头要改的列成单子，等他认了第一卷再动。**所立**：想出一个新点子，先拿它的几样要紧东西（在哪儿、拿啥赢、末了一句话）把全书搜一遍，搜过了再报给他，别把书里原有的当成新的。
'''
open(p,'w',encoding='utf-8').write(s)
q2=R+'00_总章.md'; z=open(q2,encoding='utf-8').read(); x='**新骨架第三稿（三十八章、五场硬仗）'; assert z.count(x)==1
open(q2,'w',encoding='utf-8').write(z.replace(x,'**新骨架第四稿（四十章、五场硬仗，跟后头九卷对过）'))

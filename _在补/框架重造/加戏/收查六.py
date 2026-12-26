import json,re
R=json.load(open('全书查_六.json'))
T={v:open('稿/卷%02d.md'%v).read() for v in range(1,11)}
章={}
for v,t in T.items():
    for m in re.finditer(r'^#### 第0*(\d+)章.*?(?=^#### |\Z)',t,re.M|re.S): 章[int(m.group(1))]=(v,m.group(0))
P=[];seen=[];bad=[]
跳=lambda ch,q:(章[ch][0]==1) or (ch==156 and '沉的那个先伸了手' in q)
选={ # 重了的挑一份
 (194,):'换得了手的，一年里头就那一夜',(277,):'再没有人躺得回那座台子',(280,):'黎东来那盏灯｜灯底下',(129,):'一次即闭'}
for r in R:
    for h in r['holes']+r['refs']:
        ch=int(h['ch']);q=h['quote'];f=h['fix']
        if ch not in 章: bad.append(('没章',ch,q));continue
        if 跳(ch,q): continue
        if '整段删去' in f or '（从第' in f: bad.append(('手',ch,q,f));continue
        if (ch,) in 选 and any(k in q for k in ('富余二十来天','坐在最高的那个角上','那盏头灯','坑、一块石头','去向：第302章')) and 选[(ch,)] not in f: continue
        x=章[ch][1]
        q2,f2=q,f
        if x.count(q)!=1:
            # 引号式样
            for a,b in (('『','「'),('』','」')):
                q2=q2.replace(a,b);f2=f2.replace(a,b)
        if x.count(q2)!=1: bad.append((x.count(q2),ch,q,f));continue
        if any(s[0]==ch and (s[1] in q2 or q2 in s[1]) for s in P): bad.append(('重',ch,q,f));continue
        P.append((ch,q2,f2))
open('改/改_查六.py','w').write('P='+repr(P).replace("), (","),\n("))
print(len(P));
for b in bad: print(b)

# 拆章、添章的家伙。单_卷NN.py 里写 章=[...]；每一项 dict：号, 接(在哪一号后；换掉原章的不写), 名, 记, 怕, 日, 数, 场(在场), 头(开篇), 戏=[('抄',章,第几场[,新题[,(原,换)...]]) 或 ('写',题,字数,正文)], 钩, 栏(从哪一章继承各栏；None＝新章)；只=[..]/非=[..]：埋兑物里只留/去掉含这些字的小条（只＝单行的栏不继承）；改={栏:整句}；加={栏:[小条]}
import re,os,sys,importlib.util
H=os.path.dirname(os.path.abspath(__file__))
def 读(v):
    t=open(f'{H}/定本/卷{v:02d}.md',encoding='utf8').read()
    return {int(m.group(1)):m.group(0) for m in re.finditer(r'^#### 第0*(\d+)章.*?(?=^#### |\Z)',t,re.M|re.S)}
def 场们(x):
    i=x.index('- **场次**'); j=re.search(r'^- \*\*(?!场次)',x[i+5:],re.M); b=x[i:i+5+j.start()]
    ls=re.split(r'^(?=  \d+(?:之[二三四])?\. )',b,flags=re.M)[1:]
    return [l.rstrip('\n') for l in ls]
def 栏们(x):
    d={}
    for n in ('揭示','埋','兑','物','能','长','章外之脉','情'):
        m=re.search(r'^- \*\*'+n+r'\*\*.*?(?=^- \*\*|\Z)',x,re.M|re.S)
        if m: d[n]=m.group(0).rstrip('\n')
    return d
def 造(v):
    ch=读(v); s=importlib.util.spec_from_file_location('单',f'{H}/单_卷{v:02d}.py'); d=importlib.util.module_from_spec(s); s.loader.exec_module(d); O=[]
    for c in d.章:
        w=[]; 
        if c.get('接') is not None: w.append(f"<!-- 接在{c['接']}后 -->")
        w.append(f"#### 第{c['号']}章 {c['名']} 〔章·{c['号']:03d}〕\n")
        if c.get('按'): w.append(c['按'])
        w.append(f"- **只记一件**：{c['记']}｜**怕的是**：{c['怕']}")
        w.append(f"- **日期**：{c['日']}｜**字数**：约 {c['数']}"); w.append(f"- **在场**：{c['场']}"); w.append(f"- **开篇**：{c['头']}"); w.append('- **场次**：')
        for k,z in enumerate(c['戏'],1):
            if z[0]=='写': w.append(f'  {k}. {z[1]}（约{z[2]}字）：{z[3]}')
            else:
                t=场们(ch[z[1]])[z[2]-1]; t=re.sub(r'^  \d+(?:之[二三四])?\. ',f'  {k}. ',t); r=z[3:]
                if r and isinstance(r[0],str): t=re.sub(r'^(  \d+\. )[^（：]*',lambda m:m.group(1)+r[0],t); r=r[1:]
                for a,b in r:
                    assert t.count(a)==1,(c['号'],z[1],z[2],t.count(a),a[:30]); t=t.replace(a,b)
                w.append(t)
        L=栏们(ch[c['栏']]) if c.get('栏') else {}
        改=c.get('改',{}); 加=c.get('加',{})
        for n in ('揭示','埋','兑','物','能','长','章外之脉','情'):
            t=改.get(n)
            if n in 改 and t is None: 改={k:v for k,v in 改.items() if k!=n}; t=None
            if t: t=f'- **{n}**：{t}'
            elif n in L:
                t=L[n]
                if n in ('埋','兑','物') and '\n' in t:
                    hd,*sb=re.split(r'\n(?=  - )',t)
                    for k in ('只','非'):
                        if k in c:
                            for q in c[k]: assert any(q in x for x in re.split(r'\n(?=  - )',L['埋']+'\n'+L.get('兑','')+'\n'+L.get('物',''))),(c['号'],k,q)
                    if '只' in c: sb=[x for x in sb if any(q in x for q in c['只'])]
                    if '非' in c: sb=[x for x in sb if not any(q in x for q in c['非'])]
                    t='\n'.join([hd]+sb) if sb else ''
                elif '只' in c: t=''
            if 加.get(n):
                t=(t or f'- **{n}**：')+''.join('\n  - '+x for x in 加[n])
            if t: w.append(t)
        w.append(f"- **钩**：{c['钩']}\n\n"); O.append('\n'.join(w))
    open(f'{H}/加_卷{v:02d}.md','w',encoding='utf8').write('\n'.join(O)); print('卷',v,'写了',[c['号'] for c in d.章],'字',sum(len(x) for x in O))
if __name__=='__main__': 造(int(sys.argv[1]))

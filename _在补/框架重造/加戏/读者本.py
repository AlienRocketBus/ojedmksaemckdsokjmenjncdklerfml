# 出 → 读者本/卷NN.txt：只留读的人看得到的（开篇、场次、钩），章号是新号；给盲看的人用
import re,os
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+'/读者本',exist_ok=True)
注=re.compile(r'（[^（）]*(?:第[0-9]+章|约[^（）]*字|读者|读的人|写成|章末|本章|这一章|卷[一二三四五六七八九十]|〔|留给|对账用|全书|十式|几何|立实|正文|只以|此卷|接第|伏|兑|场[0-9]|附页|页式|不解|不改|照做|全卷|本卷|三句之|内高潮|一笔)[^（）]*）')
def 去引(x):   # 只有整段是一句引文时才去掉两头的引号
    if not(x.startswith('「') and x.endswith('」')): return x
    d=0
    for i,c in enumerate(x):
        d+=(c=='「')-(c=='」')
        if d==0: return x[1:-1] if i==len(x)-1 else x
    return x
n=2
for v in range(1,11):
    t=open(f'{H}/出/卷{v:02d}.md',encoding='utf8').read(); out=[]
    for m in re.finditer(r'^#### 第0*(\d+)章 (.*?) *〔.*?\n(.*?)(?=^#### |\Z)',t,re.M|re.S):
        n+=1; x=m.group(3); 段=[]
        k=re.search(r'^- \*\*开篇\*\*：(.*)$',x,re.M)
        if k: 段.append(去引(k.group(1).strip()))
        k=re.search(r'^- \*\*场次\*\*：.*?\n(.*?)(?=^- \*\*)',x,re.M|re.S)
        for l in (k.group(1) if k else '').split('\n'):
            l=l.strip()
            if not l: continue
            l=re.sub(r'^\d+\. ?[^：。「」]{0,60}?(?:（[^）]*）)?[^：。「」]{0,20}：','',l,count=1) if re.match(r'\d+\. ',l) else l
            l=re.sub(r'^\d+\. ?','',l); 段.append(l)
        k=re.search(r'^- \*\*钩\*\*：(.*?)(?=^- \*\*|\Z)',x,re.M|re.S)
        if k: 段.append(re.sub(r'^主线之钩：','',k.group(1).strip()))
        s='\n'.join(段)
        for _ in range(3): s=注.sub('',s)
        s=re.sub(r'〔[^〕]*〕|\*\*','',s)
        s=re.sub(r'把第\d+章那句','把那句',s); s=re.sub(r'第\d+章(?:自己|里|那一回|上|立的|扣上去的)?','',s) 
        s=re.sub(r'（[^（）]*）','',s); s=re.sub(r'^无。.*$','',s,flags=re.M); s=s.replace('读者读过末那一页','').replace('读者读过','')
        out.append(f'第{n}章 {re.sub("（.*?）","",m.group(2)).strip()}\n\n{s}\n')
    open(f'{H}/读者本/卷{v:02d}.txt','w',encoding='utf8').write('\n\n'.join(out))
    print(v,len(out),n,sum(map(len,out)))

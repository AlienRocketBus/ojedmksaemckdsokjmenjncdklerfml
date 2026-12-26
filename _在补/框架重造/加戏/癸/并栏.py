import json,re,glob
import os
R=json.load(open('填栏_交稿.json',encoding='utf-8'))

C={}
for x in R:
    for c in x['chapters']: C[c['ch']]=c
    for u in x['unsure']: print('？',x['k'],u[:260])
need=[1,2]+list(range(503,548)); print('缺',[n for n in need if n not in C],'多',[n for n in C if n not in need])
book={}
for i in range(1,48):
    s=open(f'章_末稿/{i:02d}.txt',encoding='utf-8').read().replace('“','「').replace('”','」'); book[i if i<3 else 500+i]=re.sub(r'\s','',s)
allb=''.join(book[k] for k in sorted(book)); 坏=0
def 引(t,n,w):
    global 坏
    for q in re.findall(r'「([^「」]{5,})」',t):
        q2=re.sub(r'\s','',q).rstrip('。！？，…'); 
        if q2 not in allb:
            坏+=1; print('引✗',n,w,q[:50])
F=[('揭示','jieshi'),('埋','mai'),('兑','dui'),('物','wu'),('能','neng'),('长','zhang'),('章外之脉','mai_wai'),('情','qing'),('望气之验','wangqi')]
def 栏(c):
    o=[]
    for t,k in F:
        v=c[k]
        if isinstance(v,list):
            for y in v: 引(y,c['ch'],t)
            o.append(f'- **{t}**：'+('无' if not v else '\n'+'\n'.join('  - '+y.strip() for y in v)))
        else: 引(v,c['ch'],t); o.append(f'- **{t}**：{v.strip()}')
    return '\n'.join(o)
s=open('卷01_新.md',encoding='utf-8').read()
def f(m):
    n=int(m.group(1)); x=m.group(0)
    a=x.index('- **揭示**：待对'); b=x.index('- **钩**：')
    return x[:a]+栏(C[n])+'\n'+x[b:]
s=re.sub(r'^#### 第(\d+)章.*?(?=^#### |\Z)',f,s,flags=re.M|re.S)
open('../稿/卷01.md','w',encoding='utf-8').write(s)
json.dump({n:栏(C[n]) for n in (1,2)},open('头两章_栏.json','w'),ensure_ascii=False,indent=1)
print('引文不对',坏,'待对剩',s.count('待对'),'字',len(s))
# 码重
from collections import Counter
k=Counter(re.findall(r'^  - (〔(?:伏|兑)·\d+·\d+〕)',s,re.M)); print('重码',[a for a,b in k.items() if b>1][:10])

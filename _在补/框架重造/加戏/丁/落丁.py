import re,sys
B='../丙/'; C={}
for f in ['一','二','三','四','五','六','七']:
    d={}; exec(open(B+f+'.py',encoding='utf8').read(),d); C.update(d['C'])
bad=0
q={}; exec(open('句.py',encoding='utf8').read(),q)
整=[]
for f in ['甲','乙','丙']:
    d={}; exec(open(f+'.py',encoding='utf8').read(),d); C.update(d['C']); 整+=list(d['C'])
    for n,k,w in d.get('X',[]): C[n]['场次'][k-1]=w; 整.append((n,k))
C.pop(6,None)
for n,a,b in q['P']:
    c=C[n]; hit=0
    for k in ('只记','开篇','钩'):
        x=c[k].count(a)
        if x: c[k]=c[k].replace(a,b); hit+=x
    for i,z in enumerate(c['场次']):
        x=z.count(a)
        if x: c['场次'][i]=z.replace(a,b); hit+=x
    if hit!=1: print('✗',n,hit,a[:36]); bad+=1
次=[3,4,5,401,7,8,9,11,12,311,13,15,17,18,19,402,21,23,24,25,29,26,27,28,30]
assert set(次)==set(C),set(次)^set(C)
旧=open('../出_丙前/卷01.md',encoding='utf8').read(); 头=旧[:旧.index('#### 第3章')]
名={int(m.group(1)):m.group(2) for m in re.finditer(r'^#### 第0*(\d+)章 (.*?) *〔',旧,re.M)}
名.update({18:'料间',311:'鬼',401:'创可贴',402:'柏林',29:'另一头',27:'第二绺',9:'王家洼',17:'一口五毛',30:'二一样'})
out=[头]; tot=0
for n in 次:
    c=C[n]; tot+=len(c['开篇'])+sum(map(len,c['场次']))+len(c['钩'])
    x=f"#### 第{n}章 {名[n]} 〔章·{n:03d}〕\n\n- **只记一件**：{c['只记']}\n- **日期**：{c['日期']}\n- **在场**：{c['在场']}\n- **开篇**：{c['开篇']}\n- **场次**：\n"
    x+=''.join(f"  {i}. {z.strip()}\n" for i,z in enumerate(c['场次'],1))
    x+=''.join(f"- **{k}**：待对\n" for k in ('揭示','埋','兑','物','能','长','章外之脉','情','望气之验'))
    x+=f"- **钩**：{c['钩']}\n\n\n\n\n"; out.append(x)
print('✗',bad,'字',tot,'章',len(次)+2)
if not bad or '硬' in sys.argv: open('../稿/卷01.md','w',encoding='utf8').write(''.join(out))

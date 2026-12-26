# 把丙稿各章拼成 稿/卷01.md（栏先空着：待对）
import re,sys,glob
C={}
for f in ['一','二','三','四','五','六','七']:
    d={}; exec(open(f+'.py',encoding='utf8').read(),d); C.update(d['C'])
次=[3,4,5,6,401,7,8,9,11,12,311,13,15,17,18,19,402,21,23,24,25,29,26,27,28,30]
assert set(次)==set(C),set(次)^set(C)
旧=open('../出_丙前/卷01.md',encoding='utf8').read()
头=旧[:旧.index('#### 第3章')]
名={int(m.group(1)):m.group(2) for m in re.finditer(r'^#### 第0*(\d+)章 (.*?) *〔',旧,re.M)}
名.update({18:'料间',311:'鬼',401:'创可贴',402:'柏林',29:'另一头',27:'第二绺',9:'王家洼'})
out=[头]
for n in 次:
    c=C[n]; k=len(c['开篇'])+sum(map(len,c['场次']))+len(c['钩'])
    x=f"#### 第{n}章 {名[n]} 〔章·{n:03d}〕\n\n- **只记一件**：{c['只记']}\n- **日期**：{c['日期']}\n- **在场**：{c['在场']}\n- **开篇**：{c['开篇']}\n- **场次**：\n"
    x+=''.join(f"  {i}. {z.strip()}\n" for i,z in enumerate(c['场次'],1))
    x+="- **揭示**：待对\n- **埋**：待对\n- **兑**：待对\n- **物**：待对\n- **能**：待对\n- **长**：待对\n- **章外之脉**：待对\n- **情**：待对\n- **望气之验**：待对\n"
    x+=f"- **钩**：{c['钩']}\n\n\n\n\n"
    out.append(x)
open('../稿/卷01.md','w',encoding='utf8').write(''.join(out))
print(sum(len(c['开篇'])+sum(map(len,c['场次']))+len(c['钩']) for c in C.values()))
for n in 次: print(n,名[n],end=' ')

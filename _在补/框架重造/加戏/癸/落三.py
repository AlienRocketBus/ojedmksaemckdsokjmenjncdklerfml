import re
p='总谱三.md'; s=open('审/总谱三_三轮前.md',encoding='utf-8').read()
i=s.index('# 丙、一章一章'); A,C=s[:i],s[i:]
def chs(t):
    d={}; parts=re.split(r'(?m)^(?=## \d+ )',t)
    for x in parts[1:]: d[int(re.match(r'## (\d+) ',x).group(1))]=x.rstrip()+'\n\n'
    return parts[0],d
head,D=chs(C)
def a(x,y):
    global A
    if A.count(x)!=1: raise SystemExit(f'甲 {A.count(x)}处：{x[:60]}')
    A=A.replace(x,y)
def r(n,x,y,c=1):
    if D[n].count(x)!=c: raise SystemExit(f'{n}章 {D[n].count(x)}处：{x[:60]}')
    D[n]=D[n].replace(x,y)
def cut(n,b,e,y):
    "从 b 起到 e 以前，换成 y"
    t=D[n]
    if t.count(b)!=1: raise SystemExit(f'{n}章 起 {t.count(b)}处：{b[:40]}')
    i=t.index(b); j=t.index(e,i+len(b))
    D[n]=t[:i]+y+t[j:]
exec(open('落三_甲.py',encoding='utf-8').read())
exec(open('落三_丙.py',encoding='utf-8').read())
C=head+''.join(D[k] for k in sorted(D))
assert sorted(D)==list(range(1,52))
open(p,'w',encoding='utf-8').write(A+C); print(len(A+C))

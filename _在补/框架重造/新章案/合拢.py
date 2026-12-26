# 用法：python3 合拢.py   全书新章案：埋、兑、去向里指着的章号还在不在；有埋没兑、有兑没埋的跨卷号
import re
C={}
for v in range(1,11):
    s=open(f'卷{v:02d}.md',encoding='utf8').read()
    for m in re.finditer(r'^#### 第0*(\d+)章.*?(?=^#### |\Z)',s,re.M|re.S): C[int(m.group(1))]=(v,m.group(0))
have=set(C)|{1,2}; print('章数',len(C)); bad={}
for c,(v,x) in C.items():
    for l in x.split('\n'):
        if not re.search(r'〔伏·|〔兑·|去向',l): continue
        t=re.sub(r'〔[^〕]*〕','',l)
        for m in re.finditer(r'(?<![\d.])(\d{1,3})(?:[—–-](\d{1,3}))?(?=章|、|（|）|；|$|→)',t):
            a=int(m.group(1)); b=int(m.group(2) or a)
            if a<3 or b>288 or a>288: continue
            if re.search(r'(第|[→、（；，]|跨卷)\s*$',t[:m.start()]) is None: continue
            if a==b and a not in have or a!=b and not any(k in have for k in range(a,b+1)): bad.setdefault(a,[]).append((v,c,t.strip()[:110]))
n=0
for a in sorted(bad):
    for v,c,t in bad[a]: n+=1; print('没有这一章',a,'｜卷%d 第%d章｜%s'%(v,c,t))
print(n)

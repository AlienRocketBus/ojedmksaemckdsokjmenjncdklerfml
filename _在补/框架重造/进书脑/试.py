# 用法：python3 试.py   合出新书脑，放进试仓里：改挪了章的原话、重标一标两埋、补五问、出脉络、验
import re,os,subprocess,sys,shutil
H=os.path.dirname(os.path.abspath(__file__)); R='/home/user/ojedmksaemckdsokjmenjncdklerfml'
T='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/try/repo'
run=lambda *a,cwd=T: subprocess.run(a,cwd=cwd,capture_output=True,text=True)
for a in (['python3','换号.py'],['python3','换册.py'],['python3','合书脑.py']):
    r=run(*a,cwd=H); print(r.stdout.strip().split('\n')[-1][:200] if '合' in a[1] else '',r.stderr[-500:])
t=open(H+'/书脑_新.md',encoding='utf8').read()
def 章段(t): return {int(m.group(1)):(m.start(),m.end()) for m in re.finditer(r'^#### 第0*(\d+)章 [^\n]*〔章·\d+〕.*?(?=^#{2,4} |\Z)',t,re.M|re.S)}
# 一标两埋：后来的那个换个号
seen=set(); out=[]; pos=0; 段=章段(t); 用={}
for n,(a,b) in sorted(段.items(),key=lambda z:z[1]):
    x=t[a:b]
    for m in re.finditer(r'〔(伏|兑)·(\d{3})·(\d{2})〕',x): 用.setdefault((m.group(1),m.group(2)),set()).add(int(m.group(3)))
for n,(a,b) in sorted(段.items(),key=lambda z:z[1]):
    x=t[a:b]; out.append(t[pos:a]); pos=b
    m=re.search(r'^- \*\*埋\*\*.*?(?=^- \*\*|\Z)',x,re.M|re.S)
    if m:
        y=m.group(0)
        def f(k):
            tag=(k.group(2),k.group(3))
            if tag in seen:
                s=用[('伏',k.group(2))]; q=max(max(s),20)+1; s.add(q); print('重标',n,tag,'→',q); return k.group(1)+f'〔伏·{k.group(2)}·{q:02d}〕'
            seen.add(tag); return k.group(0)
        y=re.sub(r'((?:^|[-；;。｜]|- )\s*)〔伏·(\d{3})·(\d{2})〕',f,y,flags=re.M); x=x[:m.start()]+y+x[m.end():]
    out.append(x)
out.append(t[pos:]); t=''.join(out)
# 原话挪了章的，章号跟着改
净=lambda s: s
def 验(): 
    open(T+'/九鼎镇气/书脑.md','w',encoding='utf8').write(t); return run('python3','工具/同步核.py','--验').stdout
for 回 in range(4):
    o=验(); bad=re.findall(r'✗ 设定写了、那一章没有：第(\d+)章「(.*?)」（书脑:(\d+) ',o)
    if not bad: break
    段=章段(t); L=t.split('\n'); 改=0; 剩=[]
    for n,q,l in bad:
        n=int(n); l=int(l)-1; core=re.sub(r'[。！？，]$','',q)
        在=[c for c,(a,b) in 段.items() if core in t[a:b]]
        if not 在: 剩.append((n,q,L[l][:80])); continue
        c=min(在,key=lambda z:abs(z-n)); i=L[l].find(q)
        ms=[m for m in re.finditer(r'(?<!\d)%d(?!\d)'%n,L[l])]
        if i<0 or not ms: 剩.append((n,q,'找不着')); continue
        m=min(ms,key=lambda z:abs(z.start()-(i+len(q))) if z.start()>i else 60+abs(z.start()-i)); L[l]=L[l][:m.start()]+str(c)+L[l][m.end():]; 改+=1
    t='\n'.join(L); print('原话换章',改,'剩',len(剩)); 
    if not 改: print(*剩,sep='\n'); break
o=验(); print('\n'.join(x[:240] for x in o.split('\n') if '没有照五问' not in x)[:6000])
r=run('python3','工具/脉络.py'); print(r.stdout[-3500:],r.stderr[-300:])
open(H+'/书脑_成.md','w',encoding='utf8').write(t); print('成',len(t))

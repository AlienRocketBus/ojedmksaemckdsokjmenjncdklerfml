# 逐句改：改('章', 旧, 新) 旧句必须只有一处
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/章')
buf={}; bad=0
def 改(n,a,b,k=1):
    global bad
    f=f'{n:03d}.txt'
    s=buf.get(f) or open(f,encoding='utf8').read()
    c=s.count(a)
    if c!=k: print('✗',n,c,a[:40]); bad+=1; return
    buf[f]=s.replace(a,b)
def 存():
    print('坏',bad)
    if bad: sys.exit(1)
    for f,s in buf.items(): open(f,'w',encoding='utf8').write(s)
    print('存',sorted(buf))

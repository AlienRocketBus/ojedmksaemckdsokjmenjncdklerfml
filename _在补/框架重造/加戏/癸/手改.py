# 一个人改：从章三取原稿，改成章四。改不中就报错，不许糊弄。
import re,os
S='章三/';D='章四/'
class C:
    def __init__(s,*src):
        s.t='\n'.join(re.sub(r'\n+','\n',open(S+f'{n:02d}.txt').read()).strip().split('\n',2)[2] if i or True else '' for i,n in enumerate(src))
        s.src=src
    def e(s,a,b,n=1):
        c=s.t.count(a); assert c==n,(s.src,c,a[:40]); s.t=s.t.replace(a,b); return s
    def cut(s,a,b,new='',inc=True):
        assert s.t.count(a)==1,(s.src,'头',s.t.count(a),a[:40]); i=s.t.index(a); j=s.t.find(b,i); assert j>=0,(s.src,'尾',b[:40])
        s.t=s.t[:i]+new+s.t[j+(len(b) if inc else 0):]; s.t=re.sub(r'\n+','\n',s.t); return s
    def get(s,a,b,inc=True):
        assert s.t.count(a)==1,(s.src,'取',s.t.count(a),a[:40]); i=s.t.index(a); j=s.t.find(b,i); assert j>=0,(s.src,'取尾',b[:40])
        return s.t[i:j+(len(b) if inc else 0)]
def save(n,title,when,t):
    t=re.sub(r'\n+','\n',t.strip()); assert '\n---\n---' not in t
    open(D+f'{n:02d}.txt','w').write(f'第{n}章 {title}\n\n{when}\n\n'+t.replace('\n','\n\n')+'\n')
    print(n,title,len(re.sub(r'\s','',t)))

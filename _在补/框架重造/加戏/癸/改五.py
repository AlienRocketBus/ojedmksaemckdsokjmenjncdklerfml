import re
D='章五/'
def rd(n): return re.sub(r'\n+','\n',open(D+f'{n}.txt').read()).strip()
def wr(n,s): open(D+f'{n}.txt','w').write(re.sub(r'\n+','\n',s.strip()).replace('\n','\n\n')+'\n')
def e(n,a,b,k=1):
    s=rd(n); assert s.count(a)==k,(n,s.count(a),a[:40]); wr(n,s.replace(a,b))
def cut(n,a,z,b=''):
    """从 a 起到 z 止（含），换成 b"""
    s=rd(n); assert s.count(a)==1,(n,'a',s.count(a),a[:30]); i=s.index(a); j=s.index(z,i)+len(z); wr(n,s[:i]+b+s[j:])

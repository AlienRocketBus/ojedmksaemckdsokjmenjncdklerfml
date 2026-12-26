import re,glob
S='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/读六/'
F={f[-9:-4]:open(f).read().split('\n') for f in glob.glob(S+'r*.txt')}
D='章六/'
def G(k,a,b=None):
    """读本 k（如 '03_06'）第 a 到 b 行，原样"""
    b=b or a; return '\n'.join(F[k][a-1:b])
def rd(n): return re.sub(r'\n+','\n',open(D+'%02d.txt'%n).read()).strip()
def wr(n,s): open(D+'%02d.txt'%n,'w').write(re.sub(r'\n+','\n',s.strip()).replace('\n','\n\n')+'\n')
def e(n,a,b,k=1):
    s=rd(n); assert s.count(a)==k,(n,s.count(a),a[:40]); wr(n,s.replace(a,b))
def cut(n,a,z,b=''):
    s=rd(n); assert s.count(a)==1,(n,'a',s.count(a),a[:30]); i=s.index(a); j=s.index(z,i)+len(z); wr(n,s[:i]+b+s[j:])

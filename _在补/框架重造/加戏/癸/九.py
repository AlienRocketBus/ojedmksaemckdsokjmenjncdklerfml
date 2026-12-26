import re,glob
S='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/读六/'
F={f[-9:-4]:open(f).read().split('\n') for f in glob.glob(S+'r*.txt')}
def G(k,a,b=None): b=b or a; return '\n'.join(F[k][a-1:b])
def six(n): return [l for l in open('章六/%02d.txt'%n).read().split('\n') if l.strip()]
def P(n,a,b=None):
    """章六第 n 章：从含 a 的那一段，到含 b 的那一段"""
    L=six(n); I=[i for i,l in enumerate(L) if a in l]; assert I,(n,'无',a); i=I[0]
    if b is None: return L[i]
    J=[j for j in range(i,len(L)) if b in L[j]]; assert J,(n,'无止',b); return '\n'.join(L[i:J[0]+1])
def rd(n): return re.sub(r'\n+','\n',open('章九_工/%02d.txt'%n).read()).strip()
def wr(n,s,title=None,when=None):
    s=re.sub(r'\n+','\n',s.strip())
    if title: s='第%d章 %s\n%s\n'%(n,title,when)+s
    open('章九_工/%02d.txt'%n,'w').write(s.replace('\n','\n\n')+'\n')
def cp(new,old):
    L=six(old); L[0]=re.sub(r'^第\d+章','第%d章'%new,L[0]); wr(new,'\n'.join(L))
def e(n,a,b,k=1):
    s=rd(n); assert s.count(a)==k,(n,s.count(a),a[:40]); wr(n,s.replace(a,b))
def cut(n,a,z,b=''):
    s=rd(n); assert s.count(a)==1,(n,'a',s.count(a),a[:30]); i=s.index(a); j=s.index(z,i)+len(z); wr(n,s[:i]+b+s[j:])

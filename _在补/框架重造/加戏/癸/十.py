import re
O='章九_工/%02d.txt'; N='章九/%02d.txt'
def od(n): return re.sub(r'\n+','\n',open(O%n).read()).strip()
def rd(n): return re.sub(r'\n+','\n',open(N%n).read()).strip()
def wr(n,s,title=None,when=None):
    s=re.sub(r'\n+','\n',s.strip())
    if title: s='第%d章 %s\n%s\n'%(n,title,when)+s
    open(N%n,'w').write(s.replace('\n','\n\n')+'\n')
def cp(new,old):
    L=od(old).split('\n'); L[0]=re.sub(r'^第\d+章','第%d章'%new,L[0]); wr(new,'\n'.join(L))
def seg(n,a,b=None,src=od):
    L=src(n).split('\n'); I=[i for i,l in enumerate(L) if a in l]; assert I,(n,'无',a); i=I[0]
    if b is None: return L[i]
    J=[j for j in range(i,len(L)) if b in L[j]]; assert J,(n,'无止',b); return '\n'.join(L[i:J[0]+1])
def e(n,a,b,k=1):
    s=rd(n); assert s.count(a)==k,(n,s.count(a),a[:40]); wr(n,s.replace(a,b))
def cut(n,a,z,b=''):
    s=rd(n); assert s.count(a)==1,(n,'a',s.count(a),a[:30]); i=s.index(a); j=s.index(z,i)+len(z); wr(n,s[:i]+b+s[j:])
def rep(s,*ab):
    for a,b in ab:
        assert s.count(a)==1,(s.count(a),a[:40]); s=s.replace(a,b)
    return s
c=lambda n: len(re.sub(r'\s','',rd(n)))

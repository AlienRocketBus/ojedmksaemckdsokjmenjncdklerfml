import re,os,sys
R='/home/user/ojedmksaemckdsokjmenjncdklerfml/九鼎镇气/'
S=os.path.dirname(os.path.abspath(__file__))+'/'
if len(sys.argv)>1: open(S+'书脑快照.md','w',encoding='utf8').write(open(R+'书脑.md',encoding='utf8').read())
t=open(S+'书脑快照.md',encoding='utf8').read()
hs=[(m.start(),len(m.group(1)),m.group(2)) for m in re.finditer(r'^(#{2,5}) (.*)$',t,re.M)]
def sec(tag):
    for i,(s,l,h) in enumerate(hs):
        if tag in h:
            for j in range(i+1,len(hs)):
                if hs[j][1]<=l: return t[s:hs[j][0]]
            return t[s:]
    raise SystemExit('无 '+tag)
tags=['〔世·口径〕','〔世·一页之要〕','〔世·白话〕','〔世·几处易混之实〕','〔鼎·读法〕','〔气·读法〕','〔律·铜气之律〕','〔律·次序之律〕','〔律·吊之律〕','〔律·契与玉〕','〔律·望气之律〕','〔史·一页〕','〔人册·动机之图〕','〔时·丙戌年月历〕','〔时·逐卷之钟〕','〔时·身上九股之账〕']
b='\n\n'.join(sec(x) for x in tags); open(S+'必读.md','w',encoding='utf8').write(b); print('必读',len(b))
ch={int(m.group(1)):m.group(0) for m in re.finditer(r'^#### 第0*(\d+)章[^\n]*〔章·\d+〕.*?(?=^#{2,4} )',t,re.M|re.S)}
V=[(1,30),(31,58),(59,94),(95,124),(125,136),(137,162),(163,194),(195,224),(225,256),(257,288)]
def out(n,txt): open(S+n,'w',encoding='utf8').write(txt); return len(txt)
keep=re.compile(r'^(#### |- \*\*(只记一件|日期|在场|望气之验|开篇|场次|揭示|钩)|  )')
def lean(x):
    o=[];on=True
    for l in x.split('\n'):
        if l.startswith('#### '): on=True;o.append(l);continue
        if l.startswith('- **'): on=bool(re.match(r'- \*\*(只记一件|日期|在场|望气之验|开篇|场次|揭示|钩)',l))
        if on: o.append(l)
    return '\n'.join(o)
for i,(a,z) in enumerate(V,1):
    print(i,out('卷%d_场次.md'%i,'\n'.join(lean(ch[c]) for c in range(a,z+1))),end=' ')
    n=max(1,round((z-a+1)/12)); step=(z-a+1)/n
    for k in range(n):
        p=a+round(k*step); q=a+round((k+1)*step)-1
        p0=max(a,p-1); q0=min(z,q+1)
        print('块%d:%d-%d(%d)'%(k+1,p0,q0,out('卷%d_块%d_第%d-%d章.md'%(i,k+1,p0,q0),'\n'.join(ch[c] for c in range(p0,q0+1)))),end=' ')
    print()

# 细份：每份约两万四千字，首尾各带一章好接上
import glob
for f in glob.glob(S+'卷*_细*_第*章.md'): os.remove(f)
for i,(a,z) in enumerate(V,1):
    a1=max(a,3); tot=sum(len(ch[c]) for c in range(a1,z+1)); k=max(2,round(tot/22000)); cur=[];s=0;L=[]
    for c in range(a1,z+1):
        cur.append(c); s+=len(ch[c])
        if s>=tot*(len(L)+1)/k or c==z: L.append(cur); cur=[]
    print('细',i,' '.join(n for j,cs in enumerate(L,1) for n in ['卷%d_细%d_第%d-%d章.md'%(i,j,cs[0],cs[-1])] if out(n,'\n'.join(ch[c] for c in range(max(3,cs[0]-1),min(288,cs[-1]+1)+1)))))

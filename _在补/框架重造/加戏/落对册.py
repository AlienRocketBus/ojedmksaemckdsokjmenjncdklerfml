# 用法：python3 落对册.py 对册_二.json   把对册的单子落进 ../进书脑/册本/
import json,sys,os,glob,re
B='../进书脑/册本'; F={os.path.basename(p):open(p,encoding='utf8').read() for p in glob.glob(B+'/*.md')}
d=json.load(open(sys.argv[1],encoding='utf8')); 失=[]; ok=[0,0,0]
def 找(q):
    h=[n for n in F if F[n].count(q)==1]; return h[0] if len(h)==1 else None
for i,r in enumerate(d):
    for w in r['wrong']:
        n=找(w['quote'])
        if not n: 失.append(('wrong',i,w['quote'][:90],[F[k].count(w['quote']) for k in F])); continue
        F[n]=F[n].replace(w['quote'],w['fix']); ok[0]+=1
    for w in r['stale']:
        n=找(w['quote'])
        if not n: 失.append(('stale',i,w['quote'][:90],'')); continue
        t=F[n]; a=t.index(w['quote']); 
        ls=t.rfind('\n',0,a)+1; le=t.find('\n',a+len(w['quote'])); le=len(t) if le<0 else le
        F[n]=t[:ls]+t[le+1:] if t[ls:le].strip()==w['quote'].strip() else t.replace(w['quote'],''); ok[2]+=1
    for w in r['missing']:
        q=w['after'].split('\n')[-1].strip() or w['after'].strip(); hit=None
        for k in (q,q[:40],q[:24]):
            c=[(n,j) for n in F for j,l in enumerate(F[n].split('\n')) if k in l]
            if len(c)==1: hit=c[0]; break
        if not hit: 失.append(('missing',i,q[:90],'')); continue
        n,j=hit; L=F[n].split('\n'); L[j+1:j+1]=w['add'].strip('\n').split('\n'); F[n]='\n'.join(L); ok[1]+=1
print('换',ok[0],'添',ok[1],'删',ok[2],'没落',len(失)); 
for x in 失: print(x)
if '--写' in sys.argv:
    for n,t in F.items(): open(f'{B}/{n}','w',encoding='utf8').write(t)

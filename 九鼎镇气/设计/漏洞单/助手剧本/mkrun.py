# mkrun.py V WF BASE R N：把断在半路的一卷接上——从账里取出「拆出了毛病、还没改」的那几组，连剧情线的洞一起写进剧本 fix-res-vV.js
import json,sys,re,os
v,wf,B,r,N=int(sys.argv[1]),sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
Q=os.path.dirname(os.path.abspath(__file__))+'/'; P='/root/.claude/projects/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/'
lab={};R={}
for l in open(P+'subagents/workflows/%s/journal.jsonl'%wf,encoding='utf8'):
    o=json.loads(l)
    if o['type']=='started': lab[o['key']]=o.get('label')
    elif o['type']=='result':
        x=o['result']; x=json.loads(x) if isinstance(x,str) and x[:1] in '{[' else x
        if x: R[lab[o['key']]]=x
full=None
if r>1: # 这一轮的洞是上一轮重读核出来的：照剧本的次序重排，编号才对得上
    T=[]; i=1
    while '复核%d·%d'%(r-1,i) in R: T+=[x for x in R['复核%d·%d'%(r-1,i)]['verdicts'] if x['verdict'].startswith('真')]; i+=1
    if r==2 and v==2: T+=json.load(open(os.path.dirname(B.rstrip('/'))+'/fo1/卷2_extra.json',encoding='utf8'))
    full=[dict({k:x[k] for k in ('ch','verdict','reason','original','replacement','checked')},id=j+1) for j,x in enumerate(T)]; N=len(full)
gs=[g for g in R['归病根·%d'%r]['groups'] if g['holes']]; seen=set()
for g in gs: g['holes']=[h for h in g['holes'] if 1<=h<=N and h not in seen and not seen.add(h)]
for i,h in enumerate([h for h in range(1,N+1) if h not in seen]): gs[i%len(gs)]['holes'].append(h)
pend=[]
for k,g in enumerate(gs,1):
    q=0
    while any('%d轮组%d·拆%d%s'%(r,k,q+1,w) in R for w in ('读者','账房','常人')): q+=1
    if q and '%d轮组%d·重想%d'%(r,k,q) not in R:
        pr=[p for w in ('读者','账房','常人') for p in R.get('%d轮组%d·拆%d%s'%(r,k,q,w),{}).get('problems',[])]
        if pr: pend.append(dict(k=k,title=g['title'],holes=g['holes'],problems=pr,full=[h for h in full if h['id'] in g['holes']] if full else None))
    print('组%d 拆到第%d遍'%(k,q),'待改',len(pend[-1]['problems']) if pend and pend[-1]['k']==k else 0,g['title'][:30],len(g['holes']))
d=json.load(open(P.replace('/root/.claude/projects/','/tmp/claude-0/')+'tasks/whs1d2eme.output'))['result']; d=json.loads(d) if isinstance(d,str) else d
VV=[(1,30),(31,58),(59,94),(95,124),(125,136),(137,162),(163,194),(195,224),(225,256),(257,288)]; a,b=VV[v-1]
ex=[{k:x[k] for k in ('ch','verdict','reason','original','replacement','checked')} for x in d['T'] if a<=x['ch']<=b or (v==1 and x['ch']==0)]
s=open(Q+'fix-once2.js',encoding='utf8').read(); assert s.count('/*DATA*/const DATA = {}')==1
D=dict(v=v,root=os.path.dirname(B.rstrip('/')),base=B.rstrip('/'),tag='fv%d'%v,start='fix',n=N,rmax=5,pend=pend,extra=ex); D['from']=r
s=s.replace('/*DATA*/const DATA = {}','const DATA = '+json.dumps(D,ensure_ascii=False))
o=P+'workflows/scripts/fix-res-v%d.js'%v; open(o,'w',encoding='utf8').write(s); open(Q+'args_v%d.json'%v,'w').write('{}'); print(o,len(s),'待改组',[p['k'] for p in pend],'剧情线',len(ex),'洞',N)

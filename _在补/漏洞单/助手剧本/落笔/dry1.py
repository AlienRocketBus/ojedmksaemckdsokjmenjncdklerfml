import json,re,sys
src=open('/home/user/ojedmksaemckdsokjmenjncdklerfml/九鼎镇气/书脑.md').read()
G=json.load(open('/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/qi/panel1.json'))
allp=[]
for g in G:
    for i,p in enumerate(g['final']['patches']):
        allp.append((g['g'],i,p))
bad=0; spans=[]
for g,i,p in allp:
    o=p['original']; n=src.count(o)
    if n!=1:
        bad+=1; print('✗',g,i,'ch',p['ch'],'n=',n,o[:70].replace('\n','⏎'))
    else:
        a=src.index(o); spans.append((a,a+len(o),g,i,p))
spans.sort()
for x,y in zip(spans,spans[1:]):
    if y[0]<x[1]: print('重叠',x[2],x[3],y[2],y[3],'ch',x[4]['ch'],y[4]['ch'],x[4]['original'][:50],'|',y[4]['original'][:50])
print('总',len(allp),'坏',bad)

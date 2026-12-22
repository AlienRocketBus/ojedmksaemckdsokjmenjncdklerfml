# addplot.py BASE 写 ：把「剧情合不合理」二十五路核实的真漏洞并进各卷单子（卷四到十直接接在单子后头；卷一到三另存一份，等那一卷正在补的收了尾再补）
import json,re,sys,collections
S=sys.argv[1]+'/'; W=len(sys.argv)>2 and sys.argv[2]=='写'
d=json.load(open('/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/tasks/whs1d2eme.output'))['result']
if isinstance(d,str): d=json.loads(d)
VV=[(1,30),(31,58),(59,94),(95,124),(125,136),(137,162),(163,194),(195,224),(225,256),(257,288)]
vol=lambda c: next((i+1 for i,(a,b) in enumerate(VV) if a<=c<=b),0)
norm=lambda s: re.sub(r'[\s*「」『』“”（）()，。、：；！？]','',s)
by=collections.defaultdict(list)
for x in d['T']: by[vol(x['ch'])].append(x)
cross=lambda x,v: sorted({vol(int(c)) for c in re.findall(r'第(\d+)章',x['replacement'])}-{0,v})
for x in by.pop(0,[]):
    print('没写章号的：',x['original'][:120],'｜',x['replacement'][:300]); by[int(sys.argv[3]) if len(sys.argv)>3 else 10].append(x)
tot=0
for v in sorted(by):
    old=open(S+'卷%d_真漏洞.md'%v,encoding='utf8').read() if v>3 else ''
    oldq=[(int(m[1]),int(m[2]),norm(m[3])) for m in re.finditer(r'## (\d+)\.【第(\d+)章】.*?\n- 洞：.*?\n- 要改的原句：(.*?)\n- 复核人的改法',old,re.S)]
    n=max([a for a,_,_ in oldq] or [0]); add=[];q=[];dup=0;cr=0
    for x in sorted(by[v],key=lambda x:x['ch']):
        k=norm(x['original']); hit=[a for a,c,o in oldq if c==x['ch'] and len(k)>7 and len(o)>7 and (k[:24] in o or o[:24] in k)]
        n+=1; c=cross(x,v); cr+=bool(c)
        tail=('（与本单第%s条同一句，一并治）'%'、'.join(map(str,hit)) if hit else '')+('（两头都要动，牵到第%s卷）'%'、'.join(map(str,c)) if c else ''); dup+=bool(hit)
        add.append('## %d.【第%d章】%s（剧情线）%s\n- 洞：%s\n- 要改的原句：%s\n- 复核人的改法（只供参考）：%s\n- 复核人自查：%s'%(n,x['ch'],x['verdict'],tail,x['reason'],x['original'],x['replacement'],x['checked']))
        q.append('%d｜第%d章｜%s·剧情线%s｜原句「%s」｜%s'%(n,x['ch'],x['verdict'][2:],tail,x['original'][:70].replace('\n',' '),x['reason'].replace('\n',' ')[:330]))
    tot+=len(add); print('卷',v,'旧',len(oldq),'添',len(add),'硬',sum('硬' in x['verdict'] for x in by[v]),'同句',dup,'牵别卷',cr,'→',n)
    if W:
        if v>3:
            open(S+'卷%d_真漏洞.md'%v,'a',encoding='utf8').write('\n'.join(add)+'\n'); p=S+'卷%d_真漏洞_简.md'%v; s=open(p,encoding='utf8').read().rstrip('\n'); open(p,'w',encoding='utf8').write(s+'\n'+'\n'.join(q))
        else:
            open(S+'卷%d_剧情线.md'%v,'w',encoding='utf8').write('\n'.join(add)+'\n'); open(S+'卷%d_剧情线_简.md'%v,'w',encoding='utf8').write('\n'.join(q)+'\n')
print(tot)

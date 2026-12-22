# mkv2.py V 基目录 WF ：把复核过的真漏洞写成 卷V_真漏洞.md（全文）与 卷V_真漏洞_简.md（归病根用）
import json,re,sys,collections
v=int(sys.argv[1]); S=sys.argv[2]+'/'; WF=sys.argv[3]
J='/root/.claude/projects/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/subagents/workflows/%s/journal.jsonl'%WF
lab={};R={}
for l in open(J):
    o=json.loads(l)
    if o['type']=='started': lab[o['key']]=o.get('label')
    if o['type']=='result': r=o['result']; R[lab.get(o['key'])]=json.loads(r) if isinstance(r,str) and r[:1]=='{' else r
VV=[(1,30),(31,58),(59,94),(95,124),(125,136),(137,162),(163,194),(195,224),(225,256),(257,288)]
if WF=='wf_4bfa8b9d-9f3':
    order=[k for k in ['读者%d'%i for i in range(1,6)]+['账房1','账房2','账房3','改动甲','改动乙','改动丙','设定对账','反派之眼','物与人之链','知情之链','世界规律之链'] if k in R]; vk=lambda i:'复核%d'%i
else:
    n=max(int(re.search(r'(\d+)$',k)[1]) for k in R if re.match(r'卷%d·读者'%v,k))
    order=[x for i in range(1,n+1) for x in ('卷%d·读者%d'%(v,i),'卷%d·账房%d'%(v,i))]+['卷%d·长线'%v]; vk=lambda i:'复核·卷%d·%d'%(v,i)
fs=[dict(f,by=k) for k in order if k in R for f in R[k]['findings']]; fs.sort(key=lambda f:f['ch']); A={i+1:f for i,f in enumerate(fs)}
B=(len(fs)+21)//22; vs=[]
for i in range(1,B+1):
    if vk(i) not in R: print('复核未交',vk(i)); continue
    vs+=R[vk(i)]['verdicts']
print('条',len(fs),collections.Counter(x['verdict'] for x in vs),'覆盖',len({i for x in vs for i in x['ids']}))
T=sorted([x for x in vs if x['verdict'].startswith('真')],key=lambda x:x['ch'])
o=[];q=[]
for i,x in enumerate(T,1):
    o.append('## %d.【第%d章】%s\n- 洞：%s\n- 要改的原句：%s\n- 复核人的改法（只供参考）：%s\n- 复核人自查：%s'%(i,x['ch'],x['verdict'],x['reason'],x['original'],x['replacement'],x['checked']))
    for z in x['ids'][:3]:
        f=A.get(z)
        if f: o.append('  - 挑的人（%s）问：%s｜他的改法：%s'%(f['by'],f['ask'],f['fix']))
    q.append('%d｜第%d章｜%s｜原句「%s」｜%s'%(i,x['ch'],x['verdict'][2:],x['original'][:70].replace('\n',' '),x['reason'].replace('\n',' ')[:330]))
open(S+'卷%d_真漏洞.md'%v,'w').write('\n'.join(o)+'\n'); open(S+'卷%d_真漏洞_简.md'%v,'w').write('\n'.join(q))
print('真',len(T),'硬',sum('硬' in x['verdict'] for x in T),'全文字',len('\n'.join(o)),'简',len('\n'.join(q)))

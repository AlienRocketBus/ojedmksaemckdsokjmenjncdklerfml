# 五份整卷剧情 → 隐去名字，排成 甲乙丙丁戊 五个 md，给挑毛病的人看
import json,sys,os
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
J=sys.argv[1]; O=S0+'/比'; os.makedirs(O,exist_ok=True)
P={}
for l in open(J):
    o=json.loads(l); r=o.get('result')
    if isinstance(r,dict) and 'chapters' in r: P[len(P)]=r
P=list(P.values()); assert len(P)==4,len(P)
P.append(json.load(open(S0+'/壬料/主坐案.json')))
序=[3,4,0,2,1]   # 打乱
for 名,i in zip('甲乙丙丁戊',序):
    p=P[i]; o=[f'# {名}','','## 这一卷讲什么',p['spine'],'','## 拆了什么']+['- '+x for x in p['torn']]+['','## 一章一章']
    for c in p['chapters']:
        o+=[f"\n### 第{c['no']}章 {c['name']}",f"要什么：{c['want']}",'',c['events'],'',f"翻：{c['turn']}",f"收：{c['ending']}"]
    o+=['\n## 新造的大场面']+[f"\n**{s['name']}**（{s['where']}）\n{s['detail']}" for s in p['setpieces']]
    o+=['\n## 对头']+[f"- {f['who']}：要{f['wants']}｜腔：{f['voice']}｜赢：{f['wins']}｜栽：{f['fails']}" for f in p['foes']]
    o+=['\n## 规矩']+[f"- {r['rule']}｜头一回：{r['seen']}｜用在：{r['used']}" for r in p['rules']]
    o+=['\n## 自己问自己']+[f"- {q['ask']} → {q['answer']}" for q in p['selfcheck']]
    t='\n'.join(o); open(f'{O}/{名}.md','w').write(t); print(名,i,len(p['chapters']),len(t))
for f in ('必守.md','病账.md','嫌.md'): open(f'{O}/{f}','w').write(open(f'{S0}/造/{f}').read())

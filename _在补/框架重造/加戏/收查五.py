import json
p='/root/.claude/projects/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/subagents/workflows/wf_0087105d-60c/journal.jsonl'
R=[]
for l in open(p,encoding='utf8'):
    d=json.loads(l)
    if d.get('type')=='result':
        x=d['result']; R.append(json.loads(x) if isinstance(x,str) else x)
json.dump(R,open('逐卷查_五.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
n={'塌':0,'穿':0,'小':0}
for r in R:
    for h in r['holes']: n[h['level']]+=1
print(len(R),n,'refs',sum(len(r['refs']) for r in R),'open',sum(len(r['loops_open']) for r in R))

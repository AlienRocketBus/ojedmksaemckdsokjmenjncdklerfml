import json,sys
d=json.load(open(sys.argv[1])); s=''
for r in d:
    s+='######'+r['who']+'\n'
    for i,h in enumerate(r['holes']): s+=f"[{i}] ch{h['ch']} {h['level']}\n 原：{h['quote']}\n 顶：{h['against']}\n 因：{h['why']}\n 改：{h['fix']}\n"
    s+='悬着：'+'\n '.join(r['loops_open'] if isinstance(r['loops_open'],list) else [str(r['loops_open'])])+'\n'
a,b=int(sys.argv[2]),int(sys.argv[3]); print(len(s)); print(s[a:b])

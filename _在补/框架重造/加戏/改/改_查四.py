import json,os
H=os.path.dirname(os.path.abspath(__file__)); R=json.load(open(H+'/../逐卷查_四.json',encoding='utf8'))
手={274,284,313,314,205,212,277}   # 这几章里的另行动手
跳={(303,'墙塌了一截，缆松了，'),(135,'钱满说：「今年六回。」'),(397,'〔兑·397·01〕「你替谁看的？」（157、394）→两个电话'),(126,'第392章（泵由他出）'),(249,'〔伏·249·03〕孙拴住→跨卷以后（电话那头）')}
P=[]; 见=set()
for r in R:
    for h in r['holes']+r['refs']:
        k=(h['ch'],h['quote'])
        if h['ch'] in 手 and h in r['holes'] or k in 跳 or k in 见: continue
        if h['ch']==284: continue
        见.add(k); P.append((h['ch'],h['quote'],h['fix']))

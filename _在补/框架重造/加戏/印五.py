import json,sys
R=json.load(open('逐卷查_五.json',encoding='utf8'))
def key(r):
    c=[h['ch'] for h in r['holes']]; return min(c) if c else 999
if sys.argv[1]=='列':
    for i,r in enumerate(R): print(i,list(r)[:6],len(r['holes']),len(r['refs']),[ (h['ch'],h['level']) for h in r['holes']])
else:
    for i in map(int,sys.argv[1:]):
        r=R[i]; print('=====',i)
        for h in r['holes']:
            print(f"[{h['ch']} {h['level']}] 引:{h['quote']}\n  顶:{h['against']}\n  问:{h['why']}\n  改:{h['fix']}")

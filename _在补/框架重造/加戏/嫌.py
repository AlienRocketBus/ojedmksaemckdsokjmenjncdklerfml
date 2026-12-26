import json,re
d=json.load(open('盲看_三.json',encoding='utf8'))
o=[]
for r in d:
    o.append('===== '+r['who'])
    for k in ['put_down','confused','not_believed','repeats','fights','ending']:
        o.append('## '+k)
        v=r[k]
        if isinstance(v,list):
            for z in v: o.append('- '+(z if isinstance(z,str) else ' | '.join(str(a) for a in z.values())))
        else: o.append(str(v))
s='\n'.join(o); open('嫌_三.txt','w').write(s); print(len(s))

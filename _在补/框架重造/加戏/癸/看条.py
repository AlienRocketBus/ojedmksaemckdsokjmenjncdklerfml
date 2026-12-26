import re,sys
t=open('审/大减_一.txt').read()
P=dict((int(a),b) for a,b in re.findall(r'\n【(\d+)】(.*?)(?=\n【\d+】|\n#### 判)',t,re.S))
for i in map(int,sys.argv[1:]):
    s=P[i]; h=s.split('\n')[0].split('｜')[0]
    b=re.search(r'做法：(.*?)\n还的账：',s,re.S).group(1); q=re.search(r'牵连：(.*?)\n怕的是',s,re.S).group(1)
    print(f'【{i}】{h}\n{b}\n〔牵连〕{q}')
    for k,v in re.findall(r'〔(.{2,14}?)〕(.*?)(?=\n  〔|\Z)',s[s.index('\n判：'):],re.S):
        m=re.search(r'▶改：(.*)',v,re.S)
        if m: print(f'〔{k[-3:]}〕{m.group(1).strip()}')
    print()

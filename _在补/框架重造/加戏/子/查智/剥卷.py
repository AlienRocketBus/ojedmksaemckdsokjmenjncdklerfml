import re,os
S='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/查智'; os.makedirs(S,exist_ok=True)
L=open('九鼎镇气/书脑.md',encoding='utf-8').read().split('\n')
st=[7056,8068,9260,10117,10659,11369,12100,12749,13516,14487]
# 重新定位各卷起行
heads=[i for i,l in enumerate(L) if re.match(r'^### 第[一二三四五六七八九十]+卷 .*剧情已定',l)]; end=next(i for i,l in enumerate(L) if l.startswith('#### 第一卷（第1'))
heads.append(end)
tot=0
for v in range(1,10):
    seg=L[heads[v]:heads[v+1]]; out=[]; mode=None; n=0
    for l in seg:
        if l.startswith('#'):
            m=re.match(r'^#+ (第\d+章.*?)\s*〔',l)
            if m: out.append('\n## '+m.group(1)); n+=1; mode=None
            else: mode='外' if not out else None
            continue
        if re.match(r'^- \*\*(场次)\*\*',l): mode='场'; continue
        if re.match(r'^- \*\*(揭示)\*\*',l): out.append('【这一章叫人晓得了】'+re.sub(r'^- \*\*揭示\*\*[：:]','',l)); mode=None; continue
        if re.match(r'^- \*\*',l): mode=None; continue
        if mode=='场' and l.strip():
            x=re.sub(r'〔[^〕]*·[^〕]*〕','',l).replace('¶','\n').strip(); out.append(x)
    t='\n'.join(out).strip(); open(f'{S}/卷{v+1:02d}.txt','w',encoding='utf-8').write(t); tot+=len(t)
    print(v+1,'章',n,'字',len(t))
print(tot)

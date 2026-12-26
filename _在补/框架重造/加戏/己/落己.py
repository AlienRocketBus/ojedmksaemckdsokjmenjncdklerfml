# 戊/章/NNN.txt → 稿/卷01.md
import re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
次=[3,4,5,401,7,8,403,404,9,11,12,311,13,15,17,18,19,402,21,23,24,25,405,26,27,28,30]
名={3:'认钥',4:'规矩',5:'柏冢',401:'创可贴',7:'回压',8:'悬赏',403:'一样没少',404:'三下',9:'王家洼',11:'核图',12:'三锹土',311:'鬼',13:'第四架',15:'三十一口',17:'一口五毛',18:'料间',19:'读墙',402:'柏林',21:'鼎',23:'第七顶',24:'安',25:'当面',405:'往天上走',26:'那你起',27:'第二绺',29:'另一头',28:'骊山',30:'柜门'}
旧=open('../出_丙前/卷01.md',encoding='utf8').read(); 头=旧[:旧.index('#### 第3章')]
out=[头]; tot=0; bad=0
for n in 次:
    s=open(f'章/{n:03d}.txt',encoding='utf8').read().strip()
    head,*secs=re.split(r'^== ',s,flags=re.M)
    h=dict(re.findall(r'^(只记|日期|在场)：(.*)$',head,re.M)); assert len(h)==3,(n,h.keys())
    S=[]
    for z in secs:
        t,b=z.split('\n',1); b='¶'.join(x.strip() for x in b.strip().split('\n') if x.strip()); S.append((t.strip(),b))
    assert S[0][0]=='开篇' and S[-1][0]=='钩',n
    if '**怕的是**' not in h['只记']: print('缺怕的是',n)
    w=sum(len(b) for _,b in S); tot+=w
    x=f"#### 第{n}章 {名[n]} 〔章·{n:03d}〕\n\n- **只记一件**：{h['只记']}\n- **日期**：{h['日期']}\n- **在场**：{h['在场']}\n- **开篇**：{S[0][1]}\n- **场次**：\n"
    x+=''.join(f"  {i}. {t}（约{len(b)}字）：{b}\n" for i,(t,b) in enumerate(S[1:-1],1))
    x+=''.join(f"- **{k}**：待对\n" for k in ('揭示','埋','兑','物','能','长','章外之脉','情','望气之验'))
    x+=f"- **钩**：{S[-1][1]}\n\n\n\n\n"; out.append(x); print(n,名[n],w,end='  ')
print('\n字',tot,'章',len(次)+2)
open('../稿/卷01.md','w',encoding='utf8').write(''.join(out))

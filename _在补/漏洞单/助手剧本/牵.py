# 用法：python3 牵.py 64          要动哪一章，先看它牵着什么：本章的埋、兑、物、钩，和全书别处提到这一章的每一句
import re,sys,os
t=open(os.path.dirname(os.path.abspath(__file__))+'/书脑快照.md',encoding='utf8').read(); c=int(sys.argv[1])
m=re.search(r'^#### 第0*%d章[^\n]*〔章·%03d〕.*?(?=^#{2,4} |\Z)'%(c,c),t,re.M|re.S); x=m.group(0); on=False
print('【本章的埋、兑、物、能、长、钩】')
for l in x.split('\n'):
    if l.startswith('- **'): on=bool(re.match(r'- \*\*(埋|兑|物|能|长|钩|章外之脉|揭示)',l))
    if on: print(l)
print('【别处提到第%d章的句子】'%c); h='';k=0;pos=0
p=re.compile(r'第0*%d(?![\d—–-])章|第[\d、—–-]*(?<!\d)%d(?!\d)[\d、—–-]*章|〔(?:伏|兑)·%03d·\d+〕'%(c,c,c))
for l in t.split('\n'):
    s=pos; pos+=len(l)+1
    if re.match('#{2,5} ',l): h=l.strip('# ')[-30:]
    if m.start()<=s<m.end(): continue
    last=-999
    for q in p.finditer(l):
        if q.start()-last<120: continue
        last=q.start(); k+=1
        if k<=150: print('｜%s｜…%s…'%(h,l[max(0,q.start()-90):q.end()+90]))
print('共',k,'处')

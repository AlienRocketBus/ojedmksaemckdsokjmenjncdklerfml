# 用法：python3 册份.py 底子目录 份字数   把书脑里的册子（世界、人物、时地物、前史、大纲、联系账）切成几份，写进 底子/册/，一份管一类
import re,sys,os,json
S=sys.argv[1].rstrip('/')+'/'; lim=int(sys.argv[2]) if len(sys.argv)>2 else 80000
t=open(S+'书脑快照.md',encoding='utf8').read()
P=[m for m in re.finditer(r'^## [^\n]*〔部·([一二三四五六七八九])〕',t,re.M)]
part={m.group(1):t[m.start():(P[i+1].start() if i+1<len(P) else len(t))] for i,m in enumerate(P)}
os.makedirs(S+'册',exist_ok=True)
for f in os.listdir(S+'册'): os.remove(S+'册/'+f)
nm={'一':'世界与鼎','二':'人物','三':'时地物','四':'前史','五':'大纲','八':'联系账'}
out=[]
for k,n in nm.items():
    x=part[k]; b=[m.start() for m in re.finditer(r'^#{3} ',x,re.M)]; b=[0]+b+[len(x)]
    secs=[x[b[i]:b[i+1]] for i in range(len(b)-1) if x[b[i]:b[i+1]].strip()]
    cur='';j=0
    def put():
        global cur,j
        if cur.strip():
            j+=1; f='册_%s_%d.md'%(n,j); open(S+'册/'+f,'w',encoding='utf8').write(cur); out.append((f,len(cur),len(re.findall(r'^#{3,5} ',cur,re.M))))
        cur=''
    for s in secs:
        if cur and len(cur)+len(s)>lim: put()
        cur+=s
    put()
for o in out: print(*o)

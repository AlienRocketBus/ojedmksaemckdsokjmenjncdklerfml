# 用法：python3 筛份.py 底子目录 份字数  把书脑从头到尾切成份写进 底子/筛/（一行不漏），打出份单
import re,sys,os,json
S=sys.argv[1].rstrip('/')+'/'; lim=int(sys.argv[2]); t=open(S+'书脑快照.md',encoding='utf8').read()
os.makedirs(S+'筛',exist_ok=True); [os.remove(S+'筛/'+f) for f in os.listdir(S+'筛')]
b=[m.start() for m in re.finditer(r'^#{2,4} ',t,re.M)]; b=sorted(set([0]+b+[len(t)])); cur='';out=[];tot=''
def put():
    global cur
    if cur:
        h=re.findall(r'^#{2,4} [^\n]*〔([^〕]+)〕',cur,re.M); n='%02d.md'%(len(out)+1); open(S+'筛/'+n,'w',encoding='utf8').write(cur); out.append(['第%d份·%s到%s'%(len(out)+1,h[0] if h else '首',h[-1] if h else '尾'),n]); cur=''
for i in range(len(b)-1):
    x=t[b[i]:b[i+1]]; tot+=x
    if cur and len(cur)+len(x)>lim: put()
    cur+=x
put(); assert tot==t and ''.join(open(S+'筛/'+n,encoding='utf8').read() for _,n in out)==t
json.dump(out,open(S+'筛份.json','w',encoding='utf8'),ensure_ascii=False)
for o in out: print(o, os.path.getsize(S+'筛/'+o[1]))

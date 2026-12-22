# 用法：python3 合贴.py V 下一份目录名      把 补/卷V组*/定稿.txt 与 补/卷V统稿.txt 合到一起，生成一份全书都换好的新快照
# 统稿文件的写法：
#   === 撤 组2:5            （撤掉第2组第5条）
#   === 补 ch=64 holes=     （添一条，写法与 定稿.txt 一样）
import re,sys,os,glob,json,subprocess,shutil
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B)
T=__import__('贴')
v=int(sys.argv[1]); nx=sys.argv[2]; N=nx if nx.startswith('/') else os.path.join(os.path.dirname(B),nx)
t=open(B+'/书脑快照.md',encoding='utf8').read(); E=[]; A=[]; W=[]
drop=set(); tg=B+'/补/卷%d统稿.txt'%v
if os.path.exists(tg):
    x=open(tg,encoding='utf8').read(); drop={(int(a),int(b)) for a,b in re.findall(r'^===\s*撤\s*组(\d+)\s*[:：]\s*(\d+)',x,re.M)}
    x=re.sub(r'^===\s*撤[^\n]*\n(?:(?!===).*\n?)*','',x,flags=re.M); open(tg+'.补','w',encoding='utf8').write(x)
    P,S,e=T.parse(tg+'.补'); os.remove(tg+'.补'); E+=['统稿 '+z for z in e]; A+=[('统稿',i,p) for i,p in enumerate(P)]
gs=sorted(glob.glob(B+'/补/卷%d组*/定稿.txt'%v),key=lambda f:int(re.search(r'组(\d+)',f)[1]))
for f in gs:
    g=int(re.search(r'组(\d+)',f)[1]); P,S,e=T.parse(f); E+=['组%d '%g+z for z in e]
    A+=[('组%d'%g,i,p) for i,p in enumerate(P) if (g,i) not in drop]
sp=[]
for g,i,p in A:
    r,err=T.locate(t,p,i)
    if err: E.append(g+' '+err); continue
    if not (g=='统稿') or p['五问'].strip():
        q=[k for k in T.FIVE if not re.search(k+r'\s*[＝=:：]\s*\S{2,}',p['五问'])]
        if q: E.append('%s [%d] 五问缺 %s'%(g,i,q))
    else: E.append('统稿 [%d] 没有五问'%i)
    sp.append((r[0],r[1],g,i,p))
sp.sort(key=lambda z:(z[0],z[1]))
for x,y in zip(sp,sp[1:]):
    if y[0]<x[1]: E.append('叠在一起：%s:%d 与 %s:%d（第%s章／第%s章）\n    %s:%d 原：%s\n    %s:%d 原：%s'%(x[2],x[3],y[2],y[3],x[4]['ch'],y[4]['ch'],x[2],x[3],x[4]['原'][:80].replace('\n','⏎'),y[2],y[3],y[4]['原'][:80].replace('\n','⏎')))
o=['# 第%d卷各组改动合到一起，照章排（改在设定诸节的在最前）'%v]
for s,e,g,i,p in sorted(sp,key=lambda z:(z[4]['ch'],z[0])): o.append('## %s:%d 第%s章\n**原**：%s\n\n**换**：%s\n'%(g,i,p['ch'],t[s:e],p['换'] or '（整句删掉）'))
open(B+'/补/卷%d_改动合.md'%v,'w',encoding='utf8').write('\n'.join(o))
print('各组共',len(A),'条，撤',len(drop),'条；改动照章排好在 补/卷%d_改动合.md（%d 字）'%(v,len('\n'.join(o))))
for e in E: print('✗',e)
if E: print('✗ 还有 %d 处'%len(E)); sys.exit(1)
n=t
for s,e,g,i,p in reversed(sp): n=n[:s]+p['换']+n[e:]
os.makedirs(N,exist_ok=True)
json.dump([dict(ch=p['ch'],original=t[s:e],replacement=p['换'],holes=[[g,h] for h in p['holes']],why=p['好在'],check=p['五问'].replace('\n','｜'),src='%s:%d'%(g,i)) for s,e,g,i,p in sp],open(N+'/来_卷%d.json'%v,'w'),ensure_ascii=False,indent=1)
open(N+'/书脑快照.md','w',encoding='utf8').write(n)
for f in ('贴.py','合贴.py','查.py','章.py','牵.py','洞.py','备料2.py','已知待作者定.md'): shutil.copy(B+'/'+f,N+'/'+f)
for f in glob.glob(B+'/第00[12]章*.md'): shutil.copy(f,N)
print(subprocess.run(['python3',N+'/备料2.py'],capture_output=True,text=True).stdout.split('细 %d '%v)[-1].split('\n')[0])
# 改动照章切成几份，给下一拨人专查
L=o[1:]; k=max(1,round(sum(map(len,L))/45000)); tot=sum(map(len,L)); cur=[];s=0;j=1
for x in L:
    cur.append(x); s+=len(x)
    if s>=tot*j/k or x is L[-1]: open(N+'/改动_%d.md'%j,'w',encoding='utf8').write('\n'.join(cur)); cur=[]; j+=1
print('✓ 新的一份在',N,'｜改动切成',j-1,'份：改动_1.md…')

# 用法：python3 套.py 改_卷01a.py …   把一份改档套到 ../稿/ 上（稿 是现在唯一的活稿；套过的改档记在 套过.txt，不会套两回）
# 又有：I=[(章,插在第几场后,文)] DS=[(章,删第几场)]（先 C P S 再 I DS，插删完自动重编场号）
# 改档里：C={章:{'开篇':文,'场次':[文,…],'钩':文,'只记':文,'日期':文,'在场':文}}  P=[(章,原,换)]  N=[(接在哪章后,整章文)]  D=[删掉的章]
import re,os,sys,importlib.util
H=os.path.dirname(os.path.abspath(__file__)); G=H+'/../稿'
def 读(): return {v:open(f'{G}/卷{v:02d}.md',encoding='utf8').read() for v in range(1,11)}
段=lambda t,n: re.search(r'^#### 第0*%d章.*?(?=^#### |\Z)'%n,t,re.M|re.S)
def 套(p,试=False):
    s=importlib.util.spec_from_file_location('改',p); d=importlib.util.module_from_spec(s); s.loader.exec_module(d)
    T=读(); bad=0
    def 找(n):
        for v,t in T.items():
            m=段(t,n)
            if m: return v,m
        return None,None
    def 写(n,x):
        v,m=找(n); T[v]=T[v][:m.start()]+x+T[v][m.end():]
    for 后,x in getattr(d,'N',[]):
        v,m=找(后); x=x.strip('\n')+'\n\n\n\n'; T[v]=T[v][:m.end()].rstrip('\n')+'\n\n\n\n'+x+T[v][m.end():]
    for n,x in getattr(d,'W',{}).items():   # 整章换
        v,m=找(n); T[v]=T[v][:m.start()]+x.strip('\n')+'\n\n\n\n\n'+T[v][m.end():]
    for n,c in getattr(d,'C',{}).items():
        v,m=找(n)
        if not m: print('✗ 没有这一章',n); bad+=1; continue
        x=m.group(0)
        for k,w in c.items():
            if k=='场次':
                q=re.search(r'^- \*\*场次\*\*.*?(?=^- \*\*)',x,re.M|re.S); y='- **场次**：\n'+''.join(f'  {i}. {z.strip()}\n' for i,z in enumerate(w,1))
            elif k in('只记','只记一件'): q=re.search(r'^- \*\*只记一件\*\*.*\n',x,re.M); y=f'- **只记一件**：{w}\n'
            elif k=='名': q=re.search(r'^(#### 第0*\d+章) .*?( 〔)',x,re.M); y=f'{q.group(1)} {w}{q.group(2)}'
            else: q=re.search(r'^- \*\*%s\*\*：.*?(?=^- \*\*|^\s*$|\Z)'%re.escape(k),x,re.M|re.S); y=f'- **{k}**：'+(('\n'+''.join(f'  - {z}\n' for z in w)) if isinstance(w,list) else w.strip()+'\n')
            if not q: print('✗ 没有这一栏',n,k); bad+=1; continue
            x=x[:q.start()]+y+x[q.end():]
        写(n,x)
    for n,o,w in getattr(d,'P',[]):
        v,m=找(n); x=m.group(0) if m else ''
        if x.count(o)!=1: print('✗',n,x.count(o),o[:50]); bad+=1; continue
        写(n,x.replace(o,w))
    for n,号,w in getattr(d,'S',[]):   # 整场换：场号（1、2、3之二…）→ 新文
        v,m=找(n); x=m.group(0); q=re.findall(r'^  '+re.escape(str(号))+r'\. .*$',x,re.M)
        if len(q)!=1: print('✗ 场',n,号,len(q)); bad+=1; continue
        写(n,x.replace(q[0],f'  {号}. {w.strip()}'))
    def 场(n,f):   # 取场次列、改、重编号、写回
        v,m=找(n); x=m.group(0); q=re.search(r'^- \*\*场次\*\*.*?(?=^- \*\*|^\s*$|\Z)',x,re.M|re.S)
        L=[z.split('. ',1)[1] for z in re.findall(r'^  \S+?\. .*$',q.group(0),re.M)]; f(L)
        写(n,x[:q.start()]+'- **场次**：\n'+''.join(f'  {i}. {z.strip()}\n' for i,z in enumerate(L,1))+x[q.end():])
    for n,后,w in getattr(d,'I',[]):   # 插一场：接在第几场后（0＝头里）；从后往前插，场号照改前的算
        场(n,lambda L:L.insert(后,w))
    for n,号 in getattr(d,'DS',[]):   # 删一场（场号照插完以后的算）
        场(n,lambda L:L.pop(号-1))
    for n in getattr(d,'D',[]):
        v,m=找(n); T[v]=T[v][:m.start()]+T[v][m.end():]
    print(os.path.basename(p),'✗',bad)
    if not 试 and not bad:
        for v,t in T.items(): open(f'{G}/卷{v:02d}.md','w',encoding='utf8').write(t)
        open(H+'/套过.txt','a').write(os.path.basename(p)+'\n')
    return bad
if __name__=='__main__':
    过=open(H+'/套过.txt').read().split() if os.path.exists(H+'/套过.txt') else []
    for p in sys.argv[1:]:
        试=p.startswith('试:'); p=p[2:] if 试 else p
        if os.path.basename(p) in 过: print('套过了',p); continue
        if 套(p if os.path.isabs(p) else os.path.join(H,p),试): sys.exit(1)

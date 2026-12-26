# 册/ 里的章号是 247 章那一版的；换成现在的。用法：python3 换册.py → 册新/
import re,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import 号, 号_247
M247,od247=号_247.表(); M,od=号.表()
新=lambda n: M[od247[n-1]] if 1<=n<=len(od247) else n
样=[re.compile(x,re.M) for x in [r'(?<=\| )\d{1,3}(?:（[^（）|]*）)?(?:[、—，]\s*\d{1,3}(?:（[^（）|]*）)?)*(?= \|)',r'第\s*0?\d+(?:\s*[、—，和起至到/]\s*(?:第)?0?\d+)*\s*章',r'〔(?:伏|兑|章)·\d{3}(?:·\d+)?〕']]
def 换(s,log):
    ok=set()
    for p in 样:
        for m in p.finditer(s):
            for d in re.finditer(r'\d+',m.group(0)):
                if m.group(0).startswith('〔') and d.start()>5: continue
                ok.add(m.start()+d.start())
    def f(m):
        n=int(m.group(0))
        if m.start() not in ok:
            if 3<=n<=247: log.append(s[max(0,m.start()-16):m.end()+10].replace('\n','⏎'))
            return m.group(0)
        w=str(新(n)); return w.zfill(len(m.group(0))) if len(m.group(0))==3 or m.group(0).startswith('0') else w
    return re.sub(r'(?<![\d.])\d{1,3}(?!\d)',f,s)
os.makedirs(H+'/册新',exist_ok=True)
for n in sorted(os.listdir(H+'/册')):
    log=[]; s=open(f'{H}/册/{n}',encoding='utf8').read()
    if n.startswith('五_'):
        import 日子表
        新表=日子表.改(s); a=s.index('| 章 | 名 | 农历 |'); b=s.index('\n\n',a); a2=新表.index('| 章 | 名 | 农历 |'); b2=新表.index('\n\n',a2)
        out=换(s[:a],log)+新表[a2:b2]+换(s[b:],log)
    else: out=换(s,log)
    open(f'{H}/册新/{n}','w',encoding='utf8').write(out)
    print('==',n,len(log)); print('  '.join(log[:40]) if '-v' in sys.argv else '')

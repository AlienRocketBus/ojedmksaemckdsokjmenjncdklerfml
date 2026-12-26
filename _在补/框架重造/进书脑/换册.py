# 册本/ 里的章号是旧号（跟 加戏/出 用一个号）；换成现在的 1—N。用法：python3 换册.py → 册新/ ；改设定只改 册本/
# 五册里一章一行的表由 日子表.py 重出，册本/五 里那张表不用管
import re,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import 号,日子表
from 换册样 import 换
M,od=号.表(); 新=lambda n: M.get(n,n)
os.makedirs(H+'/册新',exist_ok=True)
for n in sorted(os.listdir(H+'/册本')):
    log=[]; s=open(f'{H}/册本/{n}',encoding='utf8').read()
    if n.startswith('五_'):
        t=日子表.改(open(f'{H}/册/{n}',encoding='utf8').read()); a=s.index('| 章 | 名 | 农历 |'); b=s.index('\n\n',a); a2=t.index('| 章 | 名 | 农历 |'); b2=t.index('\n\n',a2)
        out=换(s[:a],新,log)+t[a2:b2]+换(s[b:],新,log)
    else: out=换(s,新,log)
    open(f'{H}/册新/{n}','w',encoding='utf8').write(out)
    print('==',n,len(log)); print('  '.join(log[:40]) if '-v' in sys.argv else '')

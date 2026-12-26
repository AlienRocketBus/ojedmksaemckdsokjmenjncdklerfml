# 一回性：册/（247 号）→ 册本/（旧号，跟 加戏/出 用一个号）。以后改设定只改 册本/
import re,os,号_247
from 换册样 import 换
M,od=号_247.表()
os.makedirs('册本',exist_ok=True)
for n in sorted(os.listdir('册')):
    s=open('册/'+n,encoding='utf8').read()
    if n.startswith('十一_'): s=''
    open('册本/'+n,'w',encoding='utf8').write(换(s,lambda x: od[x-1] if 1<=x<=len(od) else x))

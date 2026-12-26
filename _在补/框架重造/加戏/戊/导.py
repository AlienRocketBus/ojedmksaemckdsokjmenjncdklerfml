# 把丁稿某几章倒成 章/NNN.txt
import sys,re,io,contextlib,os
os.chdir('/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造/加戏/丁')
src=open('落丁.py',encoding='utf8').read().split("旧=open(")[0]
g={}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
C=g['C']
for n in map(int,sys.argv[1:]):
    c=C[n]; o=f"只记：{c['只记']}\n日期：{c['日期']}\n在场：{c['在场']}\n== 开篇\n"+c['开篇'].replace('¶','\n')+'\n'
    for z in c['场次']:
        m=re.match(r'\s*([^：\n]*?)(?:（[^）]*）)?：(.*)',z.strip(),re.S)
        o+=f"== {m.group(1)}\n"+m.group(2).replace('¶','\n')+'\n'
    o+='== 钩\n'+c['钩'].replace('¶','\n')+'\n'
    open(f'../戊/章/{n:03d}.txt','w',encoding='utf8').write(o); print(n,len(o))

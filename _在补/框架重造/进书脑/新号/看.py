import re,sys
v=int(sys.argv[1]); t=open('/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造/进书脑/新号/卷%02d.md'%v).read()
d={int(m.group(1)):m.group(0) for m in re.finditer(r'^#### 第0*(\d+)章.*?(?=^#### |\Z)',t,re.M|re.S)}
mode=sys.argv[2]
for c in (list(map(int,sys.argv[3:])) or list(d)):
    x=d[c]; i=x.find('- **揭示**'); k=x.find('- **钩**')
    print('=====',c); print(x if mode=='全' else x[i:k] if mode=='栏' else x[:i]+x[k:])

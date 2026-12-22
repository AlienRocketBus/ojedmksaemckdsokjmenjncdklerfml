# 用法：python3 查.py '正则' [左右字数=60] [最多条数=60]
import re,sys,os
t=open(os.path.dirname(os.path.abspath(__file__))+'/书脑快照.md',encoding='utf8').read().split('\n')
p=re.compile(sys.argv[1]);w=int(sys.argv[2]) if len(sys.argv)>2 else 60;n=int(sys.argv[3]) if len(sys.argv)>3 else 60
h='';k=0
for i,l in enumerate(t,1):
    if re.match('#{2,5} ',l): h=l.strip('# ')[-34:]
    for m in p.finditer(l):
        k+=1
        if k<=n: print('%d｜%s｜…%s…'%(i,h,l[max(0,m.start()-w):m.end()+w]))
print('共',k,'处')

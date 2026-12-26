import re,sys
# 用法: 搜.py 起卷-止卷 宽 词...
a,b=map(int,sys.argv[1].split('-')); w=int(sys.argv[2])
for pat in sys.argv[3:]:
    print('######',pat)
    for v in range(a,b+1):
        t=open('稿/卷%02d.md'%v).read()
        for m in re.finditer(r'^#### 第0*(\d+)章 (\S+).*?(?=^#### |\Z)',t,re.M|re.S):
            for h in re.finditer(pat,m.group(0)):
                s=m.group(0); i,j=h.span()
                print(f'[{v}·{m.group(1)}]',s[max(0,i-w):j+w].replace('\n','⏎'))

import re,sys
v=int(sys.argv[1]); s=open(f'稿/卷{v:02d}.md').read()
d={int(m[1]):m[0] for m in re.finditer(r'^#### 第0*(\d+)章.*?(?=^#### |\Z)',s,re.M|re.S)}
for c in map(int,sys.argv[2:]):
    x=d[c]; print('=====',re.match(r'#### (.*?) 〔',x)[1])
    for k in ('只记一件','日期','开篇','场次','钩'):
        q=re.search(r'^- \*\*%s\*\*.*?(?=^- \*\*|^\s*$|\Z)'%k,x,re.M|re.S)
        if q: print(q[0].strip())

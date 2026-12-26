import sys
t=open('审/大改_一.txt').read()
def g(i):
    a=t.index(f'\n【{i}】（'); b=t.index(f'\n【{i+1}】（') if i<69 else t.index('\n#### 判：',a); return t[a:b]
s=''.join(g(int(i)) for i in sys.argv[1].split(',')); print(len(s)); print(s)

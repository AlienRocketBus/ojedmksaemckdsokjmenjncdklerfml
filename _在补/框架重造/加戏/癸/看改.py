import re,sys
t=open('审/大改_一.txt').read()
def get(i):
    a=t.index(f'\n【{i}】（'); m=re.search(r'\n【%d】（'%(i+1),t[a+5:]); b=a+5+m.start() if m else t.index('\n#### 判：',a)
    return t[a:b]
s=''.join(get(int(i)) for i in sys.argv[1].split(','))
o=int(sys.argv[2]) if len(sys.argv)>2 else 0
print(len(s)); print(s[o:o+9800])
